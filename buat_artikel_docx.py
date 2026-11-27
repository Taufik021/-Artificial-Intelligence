from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH


document = Document()
section = document.sections[0]
section.top_margin = 650000
section.bottom_margin = 650000
section.left_margin = 650000
section.right_margin = 650000

title = document.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title_run = title.add_run(
    "Deteksi Berita Hoaks Berbahasa Indonesia Menggunakan "
    "TF-IDF dan Support Vector Machine"
)
title_run.bold = True
title_run.font.size = 360000

with open("artikel_uts_hoaks.md", "r", encoding="utf-8") as article_file:
    lines = article_file.readlines()

index = 0
while index < len(lines):
    line = lines[index].rstrip()

    if not line:
        index += 1
        continue
    if line.startswith("# ") and not line.startswith("## "):
        index += 1
        continue
    if line.startswith("## "):
        document.add_heading(line[3:], level=1)
        index += 1
        continue
    if line.startswith("### "):
        document.add_heading(line[4:], level=2)
        index += 1
        continue
    if line.startswith("|") and line.count("|") >= 2:
        table_lines = []
        while index < len(lines):
            current = lines[index].rstrip()
            if not current.startswith("|"):
                break
            table_lines.append(current)
            index += 1

        rows = [
            [cell.strip() for cell in table_line.strip("|").split("|")]
            for table_line in table_lines
            if not all(set(cell.strip()) <= {"-", ":"} for cell in table_line.strip("|").split("|"))
        ]
        if rows:
            table = document.add_table(rows=1, cols=len(rows[0]))
            table.style = "Table Grid"
            for column, text in enumerate(rows[0]):
                table.rows[0].cells[column].text = text
            for row_data in rows[1:]:
                row = table.add_row()
                for column, text in enumerate(row_data):
                    row.cells[column].text = text
        continue
    if line.startswith("```"):
        index += 1
        continue

    document.add_paragraph(line)
    index += 1

document.save("artikel_uts_hoaks.docx")
print("Artikel tersimpan: artikel_uts_hoaks.docx")
