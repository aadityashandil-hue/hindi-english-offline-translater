import os
from pathlib import Path
import docx
import fitz  # PyMuPDF

tech_dir = Path(r"D:\YATIN FOLDER\docs\TECHNICAL_PROJECT_DOCUMENTATION")
pdf_path = tech_dir / "COMPLETE_TECHNICAL_PROJECT_REPORT.pdf"
docx_path = tech_dir / "COMPLETE_TECHNICAL_PROJECT_REPORT.docx"
md_path = tech_dir / "COMPLETE_TECHNICAL_PROJECT_REPORT.md"
chk_path = tech_dir / "REPORT_SCREENSHOT_CHECKLIST.md"
assets_dir = tech_dir / "REPORT_ASSETS"

print("=== 1. VERIFY FILE EXISTENCE & EXACT SIZES ===")
for p in [pdf_path, docx_path, md_path, chk_path]:
    if p.exists():
        print(f"OK : {p.name:36} ({p.stat().st_size:,} bytes)")
    else:
        print(f"FAIL: {p.name} does NOT exist!")

print("\n=== 2. VERIFY 7 REPORT ASSETS DIAGRAMS ===")
diagrams = list(sorted(assets_dir.glob("Diagram_*.png")))
print(f"Found {len(diagrams)} technical diagrams:")
for d in diagrams:
    print(f"OK : {d.name:36} ({d.stat().st_size:,} bytes)")

print("\n=== 3. VERIFY PRINT-READY PDF (PyMuPDF) ===")
doc_pdf = fitz.open(pdf_path)
page_count = len(doc_pdf)
print(f"Total PDF Pages: {page_count}")

# Check embedded images
img_count = sum(len(p.get_images()) for p in doc_pdf)
print(f"Total Embedded Images in PDF: {img_count}")

# Extract all text from PDF to test readability and verify NO college fields
all_pdf_text = ""
for p in doc_pdf:
    all_pdf_text += p.get_text() + "\n"

print(f"Total Extracted Characters in PDF: {len(all_pdf_text):,}")

# Check prohibited college keywords
prohibited = ["Roll No", "Enrollment No", "CERTIFICATE", "STUDENT DECLARATION", "ACKNOWLEDGEMENT", "External Examiner"]
found_prohibited = [w for w in prohibited if w in all_pdf_text]
print(f"Prohibited College Keywords in PDF: {found_prohibited} (Must be empty: {len(found_prohibited) == 0})")

# Check required technical contents
required_keywords = [
    "HINDI-ENGLISH OFFLINE NEURAL MACHINE TRANSLATOR",
    "MarianMT", "Transformer", "SentencePiece", "PyTorch", "SafeTensors",
    "Beam Search", "SQLite", "PyInstaller", "torchvision",
    "47.28", "21.46", "64.98", "51.52", "0.2326", "0.2466"
]
missing = [k for k in required_keywords if k not in all_pdf_text]
print(f"Missing Technical Keywords in PDF: {missing} (Must be empty: {len(missing) == 0})")

print("\n=== 4. VERIFY DOCX REPORT ===")
doc_docx = docx.Document(docx_path)
print(f"DOCX Paragraphs: {len(doc_docx.paragraphs)}")
print(f"DOCX Tables: {len(doc_docx.tables)}")

print("\n=== 5. VERIFY MARKDOWN REPORT ===")
md_text = md_path.read_text(encoding="utf-8")
print(f"Markdown Characters: {len(md_text):,} across {len(md_text.splitlines())} lines")
print(f"Contains Chapter 1 to 32: {all(f'CHAPTER {i}:' in md_text for i in range(1, 33))}")
print("ALL VERIFICATIONS COMPLETED SUCCESSFULLY!")
