import os
from pathlib import Path
import docx
import fitz  # PyMuPDF

report_dir = Path(r"D:\YATIN FOLDER\docs\FINAL_PROJECT_REPORT")
docx_path = report_dir / "COMPLETE_PROJECT_REPORT.docx"
pdf_path = report_dir / "COMPLETE_PROJECT_REPORT.pdf"
md_path = report_dir / "COMPLETE_PROJECT_REPORT.md"
checklist_path = report_dir / "REPORT_SCREENSHOT_CHECKLIST.md"
assets_dir = report_dir / "REPORT_ASSETS"

print("=== 1. FILE EXISTENCE & SIZES ===")
for p in [docx_path, pdf_path, md_path, checklist_path]:
    if p.exists():
        print(f"OK : {p.name:32} ({p.stat().st_size:,} bytes)")
    else:
        print(f"FAIL: {p.name} does NOT exist!")

print("\n=== 2. REPORT ASSETS DIAGRAMS ===")
for d in sorted(assets_dir.glob("*.png")):
    print(f"OK : {d.name:45} ({d.stat().st_size:,} bytes)")

print("\n=== 3. PDF VERIFICATION (PyMuPDF) ===")
doc_pdf = fitz.open(pdf_path)
page_count = len(doc_pdf)
print(f"PDF Total Pages: {page_count}")

# Sample check text across pages
p1_text = doc_pdf[0].get_text()
print(f"Cover Page contains title: {'HINDI-ENGLISH OFFLINE' in p1_text}")
p2_text = doc_pdf[1].get_text()
print(f"Page 2 contains Certificate: {'CERTIFICATE' in p2_text}")
p5_text = doc_pdf[4].get_text()
print(f"Page 5 contains Abstract: {'ABSTRACT' in p5_text}")

# Check images embedded in PDF
img_count = 0
for i, page in enumerate(doc_pdf):
    imgs = page.get_images()
    img_count += len(imgs)
print(f"Total embedded images in PDF: {img_count}")

print("\n=== 4. DOCX VERIFICATION (python-docx) ===")
doc_docx = docx.Document(docx_path)
print(f"DOCX Paragraphs: {len(doc_docx.paragraphs)}")
print(f"DOCX Tables: {len(doc_docx.tables)}")

print("\n=== 5. MARKDOWN VERIFICATION ===")
md_text = md_path.read_text(encoding="utf-8")
print(f"Markdown Length: {len(md_text):,} characters / {len(md_text.splitlines())} lines")
print(f"Contains Chapter 1 to 20: {all(f'CHAPTER {i}:' in md_text for i in range(1, 21))}")
print(f"Contains Verified BLEU 47.28: {'47.28' in md_text}")
print(f"Contains Verified BLEU 21.46: {'21.46' in md_text}")
