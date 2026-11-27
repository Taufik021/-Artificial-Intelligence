import re
import pickle

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC


VALID_FILE = "dataset_valid.csv"
HOAX_FILE = "dataset_hoaks.csv"


def clean_text(text):
    text = "" if pd.isna(text) else str(text)
    text = text.lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"[^a-z0-9A-Z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


valid = pd.read_csv(VALID_FILE, encoding="utf-8-sig")
hoax = pd.read_csv(HOAX_FILE, encoding="utf-8-sig")

valid = valid.copy()
hoax = hoax.copy()
valid["label"] = "valid"
hoax["label"] = "hoaks"

dataset = pd.concat([valid, hoax], ignore_index=True)
dataset = dataset.drop_duplicates(subset=["link"])
dataset = dataset.dropna(subset=["judul", "isi"])
dataset["teks"] = (
    dataset["judul"].fillna("").astype(str)
    + " "
    + dataset["isi"].fillna("").astype(str)
)
dataset["teks_bersih"] = dataset["teks"].apply(clean_text)
dataset = dataset[
    (dataset["teks_bersih"].str.len() >= 100)
    & (dataset["teks_bersih"].str.split().str.len() >= 20)
]
dataset = dataset.drop_duplicates(subset=["teks_bersih"])

dataset.to_csv(
    "dataset_hoaks_valid_bersih.csv",
    index=False,
    encoding="utf-8-sig",
)

X = dataset["teks_bersih"]
y = dataset["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y,
)

pipeline = Pipeline(
    [
        (
            "tfidf",
            TfidfVectorizer(
                lowercase=True,
                ngram_range=(1, 2),
                max_df=0.95,
                min_df=2,
                sublinear_tf=True,
            ),
        ),
        ("svm", LinearSVC(random_state=42)),
    ]
)

pipeline.fit(X_train, y_train)
y_pred = pipeline.predict(X_test)

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
cv_scores = cross_val_score(pipeline, X_train, y_train, cv=cv, scoring="f1_macro")

labels = ["hoaks", "valid"]
report = classification_report(
    y_test,
    y_pred,
    labels=labels,
    digits=4,
    output_dict=True,
    zero_division=0,
)
matrix = confusion_matrix(y_test, y_pred, labels=labels)

metrics = {
    "accuracy": accuracy_score(y_test, y_pred),
    "precision_macro": precision_score(
        y_test, y_pred, average="macro", zero_division=0
    ),
    "recall_macro": recall_score(
        y_test, y_pred, average="macro", zero_division=0
    ),
    "f1_macro": f1_score(y_test, y_pred, average="macro", zero_division=0),
    "cv_f1_macro_mean": cv_scores.mean(),
    "cv_f1_macro_std": cv_scores.std(),
    "train_data": len(X_train),
    "test_data": len(X_test),
    "total_data": len(dataset),
}

pd.DataFrame([metrics]).to_csv(
    "hasil_evaluasi_svm.csv",
    index=False,
    encoding="utf-8-sig",
)

pd.DataFrame(report).T.to_csv(
    "classification_report_svm.csv",
    encoding="utf-8-sig",
)

pd.DataFrame(
    matrix,
    index=[f"aktual_{label}" for label in labels],
    columns=[f"prediksi_{label}" for label in labels],
).to_csv(
    "confusion_matrix_svm.csv",
    encoding="utf-8-sig",
)

test_predictions = pd.DataFrame(
    {
        "teks_bersih": X_test,
        "label_aktual": y_test,
        "label_prediksi": y_pred,
        "benar": y_test.values == y_pred,
    }
)
test_predictions.to_csv(
    "hasil_prediksi_data_uji.csv",
    index=False,
    encoding="utf-8-sig",
)

with open("model_svm_tfidf.pkl", "wb") as model_file:
    pickle.dump(pipeline, model_file)

print("Jumlah data bersih:", len(dataset))
print("Distribusi kelas:")
print(dataset["label"].value_counts().to_string())
print("Data latih:", len(X_train))
print("Data uji:", len(X_test))
print(pd.DataFrame([metrics]).to_string(index=False))
