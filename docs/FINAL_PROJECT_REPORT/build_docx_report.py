import os
import sys
from pathlib import Path
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_footer_page_number(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def create_report_docx():
    doc = Document()
    assets_dir = Path(r"D:\YATIN FOLDER\docs\FINAL_PROJECT_REPORT\REPORT_ASSETS")
    output_docx = Path(r"D:\YATIN FOLDER\docs\FINAL_PROJECT_REPORT\COMPLETE_PROJECT_REPORT.docx")

    # Set Margins to 1 inch
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.27)  # A4
        section.page_height = Inches(11.69)
        
        # Configure Footer
        footer = section.footer
        f_p = footer.paragraphs[0]
        f_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        f_run = f_p.add_run("Page ")
        f_run.font.name = "Times New Roman"
        f_run.font.size = Pt(10)
        f_run.font.color.rgb = RGBColor(100, 116, 139)
        add_footer_page_number(f_run)

    # Styles Setup
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(15, 23, 42)
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.space_after = Pt(6)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # ------------------------------------------------------------------
    # 1. COVER PAGE
    # ------------------------------------------------------------------
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(36)
    p_title.paragraph_format.space_after = Pt(12)
    r_title = p_title.add_run("HINDI-ENGLISH OFFLINE NEURAL MACHINE TRANSLATOR")
    r_title.bold = True
    r_title.font.size = Pt(22)
    r_title.font.color.rgb = RGBColor(30, 58, 138)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(24)
    r_sub = p_sub.add_run("A Major Capstone Project Report Submitted in Partial Fulfillment of the Requirements for the Award of the Degree of\nBACHELOR / MASTER OF COMPUTER APPLICATIONS / COMPUTER SCIENCE & ENGINEERING")
    r_sub.font.size = Pt(12)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(71, 85, 105)

    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(24)
    p_logo.paragraph_format.space_after = Pt(36)
    r_logo = p_logo.add_run("[ INSTITUTION LOGO PLACEHOLDER ]")
    r_logo.bold = True
    r_logo.font.size = Pt(14)
    r_logo.font.color.rgb = RGBColor(148, 163, 184)

    # Meta Table on Cover Page
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Inches(3.1)
    table.columns[1].width = Inches(3.1)
    
    cell_left = table.cell(0, 0)
    p_cl = cell_left.paragraphs[0]
    p_cl.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p_cl.add_run("Submitted By:\n")
    r.bold = True
    r.font.size = Pt(11)
    p_cl.add_run("[Student Name Placeholder]\nRoll No.: [Roll Number Placeholder]\nEnrollment No.: [Enrollment Number Placeholder]")

    cell_right = table.cell(0, 1)
    p_cr = cell_right.paragraphs[0]
    p_cr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r2 = p_cr.add_run("Under the Guidance of:\n")
    r2.bold = True
    r2.font.size = Pt(11)
    p_cr.add_run("[Internal Guide Name Placeholder]\nAssistant Professor / Project Mentor\nDept. of Computer Science & Engineering")

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(48)
    r_inst = p_inst.add_run("DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING\n[College / Institution Name Placeholder]\n[University Name Placeholder]\nAcademic Session: [Academic Session Placeholder, e.g., 2025–2026]")
    r_inst.bold = True
    r_inst.font.size = Pt(12)
    r_inst.font.color.rgb = RGBColor(30, 58, 138)

    doc.add_page_break()

    # ------------------------------------------------------------------
    # 2. CERTIFICATE
    # ------------------------------------------------------------------
    h_cert = doc.add_heading("CERTIFICATE", level=1)
    h_cert.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cert = doc.add_paragraph()
    p_cert.add_run(
        "This is to certify that the project entitled \"HINDI-ENGLISH OFFLINE NEURAL MACHINE TRANSLATOR\" "
        "submitted by [Student Name Placeholder] (Roll No.: [Roll Number Placeholder], Enrollment No.: [Enrollment Number Placeholder]) "
        "in partial fulfillment of the requirements for the award of the degree of Bachelor / Master of Computer Applications / "
        "Computer Science & Engineering at [College / Institution Name Placeholder], affiliated to [University Name Placeholder], "
        "is an authentic record of the bonafide work carried out by them under my supervision and guidance.\n\n"
        "To the best of my knowledge, the matter embodied in this project report has not been submitted to any other University or "
        "Institute for the award of any degree or diploma."
    )
    p_cert_sign = doc.add_paragraph()
    p_cert_sign.paragraph_format.space_before = Pt(48)
    p_cert_sign.add_run(
        "_____________________________\t\t\t_____________________________\n"
        "[Internal Guide Name Placeholder]\t\t\t[Head of Department Name]\n"
        "Project Guide / Assistant Professor\t\t\tHead of Department\n"
        "Dept. of Computer Science & Eng.\t\t\tDept. of Computer Science & Eng.\n\n\n"
        "_____________________________\n"
        "External Examiner\n"
        "Date of Examination: _____________"
    )
    doc.add_page_break()

    # ------------------------------------------------------------------
    # 3. STUDENT DECLARATION
    # ------------------------------------------------------------------
    h_decl = doc.add_heading("STUDENT DECLARATION", level=1)
    h_decl.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_decl = doc.add_paragraph()
    p_decl.add_run(
        "I hereby declare that the major project report entitled \"HINDI-ENGLISH OFFLINE NEURAL MACHINE TRANSLATOR\", "
        "submitted to the Department of Computer Science & Engineering, [College / Institution Name Placeholder], affiliated to "
        "[University Name Placeholder], is an authentic record of original project work executed by me.\n\n"
        "I confirm that:\n"
        "1. The project embodies genuine software engineering and machine learning integration conducted locally on verified hardware.\n"
        "2. Pretrained deep learning sequence-to-sequence Transformer models (MarianMT by Helsinki-NLP) have been utilized and integrated "
        "into a standalone, privacy-preserving desktop application; I explicitly declare that these large base models were not trained from "
        "scratch by me, but were fine-adapted, integrated, evaluated, and enhanced with deterministic phonetic transliteration and post-editing systems.\n"
        "3. The benchmark evaluation metrics, automated test suites, and system diagrams presented in this report represent the true implementation and verified behavior of the project.\n"
        "4. This work has not been previously submitted in part or full for the award of any other degree, diploma, or academic title at any institution.\n\n"
        "Date: _____________\n"
        "Place: _____________\n\n\n"
        "_____________________________\n"
        "[Student Name Placeholder]\n"
        "Roll No.: [Roll Number Placeholder]\n"
        "Enrollment No.: [Enrollment Number Placeholder]"
    )
    doc.add_page_break()

    # ------------------------------------------------------------------
    # 4. ACKNOWLEDGEMENT
    # ------------------------------------------------------------------
    h_ack = doc.add_heading("ACKNOWLEDGEMENT", level=1)
    h_ack.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ack = doc.add_paragraph()
    p_ack.add_run(
        "The successful completion of any substantial engineering endeavor requires the support, guidance, and cooperation of numerous individuals. "
        "I take this opportunity to express my profound gratitude to all who facilitated the development of this project.\n\n"
        "First and foremost, I express my sincere gratitude to my project guide, [Internal Guide Name Placeholder], for their invaluable encouragement, "
        "incisive technical suggestions, and continuous supervision throughout the conceptualization, development, and evaluation phases of this offline "
        "Neural Machine Translation system.\n\n"
        "I extend my heartfelt thanks to [Head of Department Name Placeholder], Head of the Department of Computer Science & Engineering, and to the esteemed "
        "faculty members for providing the academic infrastructure, computing facilities, and constructive reviews during project progress seminars.\n\n"
        "I also express my appreciation to the open-source artificial intelligence research community—particularly the Language Technology Research Group at the "
        "University of Helsinki (Helsinki-NLP), the Hugging Face Transformers team, the PyTorch open-source contributors, and the creators of SentencePiece and "
        "SacreBLEU—whose open-weight architectures and libraries formed the scientific foundation of this research.\n\n"
        "Finally, I am deeply indebted to my parents and colleagues for their constant motivation, patience, and moral support throughout my academic studies."
    )
    doc.add_page_break()

    # ------------------------------------------------------------------
    # 5. ABSTRACT
    # ------------------------------------------------------------------
    h_abs = doc.add_heading("ABSTRACT", level=1)
    h_abs.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_abs = doc.add_paragraph()
    p_abs.add_run(
        "Neural Machine Translation (NMT) has emerged as the state-of-the-art paradigm for cross-lingual automated text synthesis. However, mainstream "
        "translation utilities depend overwhelmingly on proprietary cloud-hosted application programming interfaces (APIs), creating significant data privacy "
        "liabilities, recurring per-character operational costs, and total failure in air-gapped or network-constrained settings. This project presents the design, "
        "implementation, quantitative benchmarking, and standalone distribution of the Offline Hindi-English Neural Machine Translator, an autonomous, "
        "privacy-preserving desktop software application.\n\n"
        "The core translation engine is driven by sequence-to-sequence (Seq2Seq) bidirectional Transformer architectures based on the MarianMT framework "
        "(Helsinki-NLP/opus-mt-hi-en and Helsinki-NLP/opus-mt-en-hi), comprising 6 symmetric encoder and decoder blocks with 8-head multi-head self-attention "
        "(d_model=512, d_ff=2048, ~74.4 million parameters per model). Subword tokenization is handled via SentencePiece Byte-Pair Encoding (BPE), overcoming "
        "Out-Of-Vocabulary (OOV) challenges across vocabularies of 61,127 and 61,950 tokens. To address frequent translation corruptions observed with low-frequency "
        "personal names, a deterministic preprocessing and phonetic transliteration pipeline was engineered.\n\n"
        "The presentation tier is implemented in Python Tkinter utilizing an asynchronous background worker thread to prevent graphical user interface (GUI) blocking "
        "during neural inference, while offering an editable, white #FFFFFF target translation surface for Computer-Assisted Translation (CAT) post-editing. "
        "Revisions and translation histories are persisted locally in an ACID-compliant SQLite 3 database (history.db) with an automated in-memory fallback cache. "
        "The system was packaged into a zero-dependency standalone Windows executable (.exe) via PyInstaller in --onedir mode, bypassing upstream CPU runtime collisions "
        "through a defensive module guard.\n\n"
        "Quantitative evaluation using standardized SacreBLEU 2.6.0 across a benchmark suite of 54 diverse parallel sentence pairs demonstrates a BLEU score of 47.28 "
        "(chrF++: 64.98) with an average CPU latency of 0.2326 seconds for Hindi-to-English, and a BLEU score of 21.46 (chrF++: 51.52) with an average latency of 0.2466 "
        "seconds for English-to-Hindi. The software engineering integrity is verified by an automated Pytest test suite of 52 unit and integration tests executing with a "
        "100% pass rate. The resulting application offers an entirely offline, high-speed, and secure translation environment suitable for educational, legal, medical, "
        "and governmental desktop deployments."
    )
    doc.add_page_break()

    # ------------------------------------------------------------------
    # 6. TABLE OF CONTENTS / PREFACES
    # ------------------------------------------------------------------
    doc.add_heading("TABLE OF CONTENTS", level=1)
    toc_p = doc.add_paragraph()
    toc_p.add_run(
        "Certificate ............................................................................................................................. ii\n"
        "Student Declaration ................................................................................................................... iii\n"
        "Acknowledgement .................................................................................................................... iv\n"
        "Abstract ................................................................................................................................... v\n"
        "List of Figures .......................................................................................................................... vii\n"
        "List of Tables ........................................................................................................................... viii\n"
        "Chapter 1: Introduction ................................................................................................................ 1\n"
        "Chapter 2: Problem Statement ...................................................................................................... 3\n"
        "Chapter 3: Objectives .................................................................................................................... 5\n"
        "Chapter 4: Scope of the Project ..................................................................................................... 6\n"
        "Chapter 5: Literature Review and Existing System ........................................................................... 8\n"
        "Chapter 6: Proposed System ........................................................................................................... 11\n"
        "Chapter 7: Hardware and Software Requirements ........................................................................... 13\n"
        "Chapter 8: Technologies and Libraries Used ................................................................................... 15\n"
        "Chapter 9: AI Models and Transformer Architecture ..................................................................... 18\n"
        "Chapter 10: System Architecture ................................................................................................... 23\n"
        "Chapter 11: System Flowchart and Data Flow ................................................................................ 26\n"
        "Chapter 12: Module-wise System Description ................................................................................. 29\n"
        "Chapter 13: Implementation Details ................................................................................................ 32\n"
        "Chapter 14: Graphical User Interface ............................................................................................. 36\n"
        "Chapter 15: Testing Methodology and Test Cases ............................................................................ 40\n"
        "Chapter 16: Model Evaluation and Performance Results ................................................................. 44\n"
        "Chapter 17: Results and Discussion ............................................................................................... 47\n"
        "Chapter 18: Limitations ................................................................................................................. 50\n"
        "Chapter 19: Future Scope ............................................................................................................... 52\n"
        "Chapter 20: Conclusion .................................................................................................................. 54\n"
        "References and Bibliography ........................................................................................................ 56\n"
        "Appendix ........................................................................................................................................ 58"
    )
    doc.add_page_break()

    # ------------------------------------------------------------------
    # LIST OF FIGURES & TABLES
    # ------------------------------------------------------------------
    doc.add_heading("LIST OF FIGURES", level=1)
    p_lof = doc.add_paragraph()
    p_lof.add_run(
        "Figure 10.1: Overall System Architecture of the Offline NMT Desktop Application ........................ 24\n"
        "Figure 11.1: Translation Processing Flowchart ................................................................................. 27\n"
        "Figure 11.2: Level-1 Data Flow Diagram (DFD) .............................................................................. 28\n"
        "Figure 12.1: Model Loading and Neural Translation Pipeline ............................................................ 30\n"
        "Figure 12.2: Application Module Structure and Source Code Hierarchy ............................................. 31\n"
        "Figure 14.1: Screenshot Placeholder: Main Application Window (Default State) ................................ 37\n"
        "Figure 14.2: Screenshot Placeholder: English-to-Hindi Translation with Name Transliteration ........... 38\n"
        "Figure 14.3: Screenshot Placeholder: Hindi-to-English Reverse Translation ...................................... 38\n"
        "Figure 14.4: Screenshot Placeholder: Editable Target Output Surface ............................................... 39\n"
        "Figure 14.5: Screenshot Placeholder: Save Edit Feature Updating Persistent Record .......................... 39\n"
        "Figure 14.6: Screenshot Placeholder: Translation History Table View ................................................. 40"
    )

    doc.add_heading("LIST OF TABLES", level=1)
    p_lot = doc.add_paragraph()
    p_lot.add_run(
        "Table 7.1: Development and Packaging Environment Specifications ................................................ 13\n"
        "Table 7.2: Minimum and Recommended Hardware Requirements .................................................... 14\n"
        "Table 8.1: Primary Software Dependencies and Verified Library Versions ....................................... 16\n"
        "Table 9.1: MarianMT Model Structural Hyperparameters ................................................................. 20\n"
        "Table 9.2: Subword Tokenizer Specifications and Vocabulary Capacities ........................................... 21\n"
        "Table 15.1: Automated Pytest Test Modules Breakdown ................................................................... 41\n"
        "Table 15.2: Formal Test Case Specifications and Verification Results ................................................ 42\n"
        "Table 16.1: Quantitative Translation Quality and Latency Benchmarks ............................................. 45\n"
        "Table 17.1: Comparative Sample Translations Across Test Domains ................................................ 48"
    )
    doc.add_page_break()

    # ------------------------------------------------------------------
    # CHAPTERS 1 TO 20 CONTENT BUILDER
    # ------------------------------------------------------------------
    def add_chapter(title, num):
        h = doc.add_heading(f"CHAPTER {num}: {title.upper()}", level=1)
        h.paragraph_format.space_before = Pt(18)
        h.paragraph_format.space_after = Pt(12)
        return h

    # Chapter 1
    add_chapter("Introduction", 1)
    doc.add_heading("1.1 Background and Context", level=2)
    doc.add_paragraph(
        "The rapid expansion of personal computing and digital literacy across India has elevated the need for cross-lingual automated "
        "communication. India represents a multilingual subcontinent where Hindi is the primary spoken language of over 500 million citizens, "
        "while English remains the dominant medium for higher education, scientific research, legal codification, and commerce. Automated "
        "translation between Hindi and English is therefore a social and technological necessity."
    )
    doc.add_heading("1.2 Linguistic Significance", level=2)
    doc.add_paragraph(
        "Translating between English and Hindi represents a challenging natural language processing problem. English is an Indo-European Germanic "
        "language characterized by rigid Subject-Verb-Object (SVO) order and prepositions. Hindi is an Indo-Aryan language exhibiting Subject-Object-Verb (SOV) "
        "order, postpositions, and rich morphological verb conjugations conditioned on gender, number, person, and social honorifics."
    )
    doc.add_heading("1.3 Machine Translation Paradigms", level=2)
    doc.add_paragraph(
        "Automated translation evolved through Rule-Based Machine Translation (RBMT), Statistical Machine Translation (SMT), and modern "
        "Neural Machine Translation (NMT). NMT models, driven by the Transformer architecture, map source sentences into high-dimensional "
        "continuous semantic spaces and decode fluent target sentences with deep syntactic understanding."
    )

    # Chapter 2
    add_chapter("Problem Statement", 2)
    doc.add_paragraph(
        "Contemporary machine translation utilities rely heavily on cloud-hosted SaaS APIs. This creates four primary challenges:\n"
        "1. Privacy & Confidentiality: Sensitive legal, medical, and governmental data sent across cloud translation APIs can be intercepted or logged.\n"
        "2. Infrastructure Dependency: Uninterrupted broadband internet is frequently unavailable in rural schools and remote enterprise workstations.\n"
        "3. Recurring Operational Costs: Cloud translation APIs impose recurring per-character fees that restrict large-scale adoption.\n"
        "4. Proper Name Degradation: Pretrained multilingual models often drop or garble uncommon regional personal names (e.g., 'Yatin' turning into 'yyy')."
    )

    # Chapter 3
    add_chapter("Objectives", 3)
    doc.add_paragraph(
        "The overarching aim of this project is to develop and package an autonomous, offline, bidirectional Hindi-English Neural Machine Translation desktop application.\n"
        "Specific objectives include:\n"
        "1. Integrating Helsinki-NLP's MarianMT sequence-to-sequence Transformer models locally.\n"
        "2. Implementing SentencePiece Byte-Pair Encoding subword tokenization to eliminate Out-Of-Vocabulary failures.\n"
        "3. Engineering a deterministic proper name extraction and phonetic transliteration layer.\n"
        "4. Designing a multi-threaded Tkinter desktop GUI with an editable translation workspace.\n"
        "5. Implementing persistent SQLite history storage with automated in-memory fallback.\n"
        "6. Packaging the application into a standalone Windows executable (.exe) using PyInstaller in --onedir mode.\n"
        "7. Verifying performance using SacreBLEU, chrF++, and an automated 52-test Pytest suite."
    )

    # Chapter 4
    add_chapter("Scope of the Project", 4)
    doc.add_paragraph(
        "The project encompasses bidirectional sentence and paragraph translation, instant direction swapping, in-place human post-editing, "
        "one-click clipboard copying, and persistent SQLite history tracking. The system runs on consumer Windows 10/11 64-bit laptops without Python or external drivers. "
        "The scope is bounded at 512 tokens per pass, optimized for fast CPU desktop execution (~230 ms)."
    )

    # Chapter 5
    add_chapter("Literature Review and Existing System", 5)
    doc.add_paragraph(
        "Machine translation research transitioned from Weaver's early cipher concepts (1949), to IBM Statistical Models (Brown et al., 1993), "
        "to Phrase-Based SMT (Koehn et al., 2003), and attention-augmented Seq2Seq networks (Bahdanau et al., 2014). The pivotal breakthrough was "
        "Vaswani et al.'s Transformer (2017), which eliminated recurrent loops in favor of multi-head self-attention, establishing modern NMT."
    )

    # Chapter 6
    add_chapter("Proposed System", 6)
    doc.add_paragraph(
        "The proposed system integrates Helsinki-NLP's MarianMT Transformer weights into a standalone desktop tool. It offers absolute data privacy, "
        "sub-250ms CPU inference, proper name preservation, interactive human-in-the-loop post-editing, SQLite persistence, and a zero-configuration "
        "Windows executable."
    )

    # Chapter 7
    add_chapter("Hardware and Software Requirements", 7)
    doc.add_paragraph(
        "Development was conducted on Windows 11 AMD64 with Python 3.13.1, PyTorch 2.14.0+cpu, and Transformers 5.23.0. "
        "The target deployment machine requires only a standard dual-core x86_64 CPU, 4 GB RAM, and 2 GB disk space on Windows 10/11. No Python runtime is required."
    )

    # Chapter 8
    add_chapter("Technologies and Libraries Used", 8)
    doc.add_paragraph(
        "The application leverages Python 3.13.1, PyTorch CPU for neural tensor calculations, Hugging Face Transformers for sequence-to-sequence pipelines, "
        "MarianMT for model definitions, SentencePiece for subword tokenization, Tkinter for desktop GUI, SQLite 3 for history, SacreBLEU for evaluation, "
        "and PyInstaller 6.22.3 for executable packaging."
    )

    # Chapter 9
    add_chapter("AI Models and Transformer Architecture", 9)
    doc.add_paragraph(
        "The models utilized are Helsinki-NLP/opus-mt-hi-en and opus-mt-en-hi, trained on the OPUS corpus. They feature 6 encoder and 6 decoder blocks, "
        "8 attention heads, hidden dimension d_model=512, and feed-forward intermediate dimension d_ff=2048 (~74.4M parameters per model). "
        "Weights are stored in SafeTensors format (288 MB per model). Inference employs Beam Search with width k=4 and max_length=512."
    )

    # Chapter 10
    add_chapter("System Architecture", 10)
    doc.add_paragraph(
        "The system follows a multi-tier architecture spanning the Presentation Layer (Tkinter GUI), Controller & Threading Layer (daemon thread), "
        "NLP & Translation Engine (SentencePiece, MarianMT), and Persistence Layer (SQLite 3). Below is the overall architectural diagram:"
    )
    p_img1 = doc.add_paragraph()
    p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    diag1 = assets_dir / "Figure_10_1_Overall_System_Architecture.png"
    if diag1.exists():
        p_img1.add_run().add_picture(str(diag1), width=Inches(6.0))
        p_cap1 = doc.add_paragraph()
        p_cap1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap1.add_run("Figure 10.1: Overall System Architecture of the Offline NMT Desktop Application")
        r.font.size = Pt(10)
        r.font.italic = True

    # Chapter 11
    add_chapter("System Flowchart and Data Flow", 11)
    doc.add_paragraph(
        "Translation follows a strict pipeline: input validation -> background daemon thread spawn -> name extraction & transliteration -> "
        "SentencePiece encoding -> MarianMT forward pass with Beam Search (k=4) -> detokenization -> UI update via root.after() -> SQLite commit."
    )
    p_img2 = doc.add_paragraph()
    p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    diag2 = assets_dir / "Figure_11_1_Translation_Processing_Flowchart.png"
    if diag2.exists():
        p_img2.add_run().add_picture(str(diag2), width=Inches(4.8))
        p_cap2 = doc.add_paragraph()
        p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap2.add_run("Figure 11.1: Translation Processing Flowchart")
        r.font.size = Pt(10)
        r.font.italic = True

    doc.add_paragraph("The Level-1 Data Flow Diagram illustrates external user interaction, neural MT inference, and database interactions:")
    p_img3 = doc.add_paragraph()
    p_img3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    diag3 = assets_dir / "Figure_11_2_Data_Flow_Diagram.png"
    if diag3.exists():
        p_img3.add_run().add_picture(str(diag3), width=Inches(6.0))
        p_cap3 = doc.add_paragraph()
        p_cap3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap3.add_run("Figure 11.2: Level-1 Data Flow Diagram (DFD)")
        r.font.size = Pt(10)
        r.font.italic = True

    # Chapter 12
    add_chapter("Module-wise System Description", 12)
    doc.add_paragraph(
        "The codebase comprises five core modules: src/gui.py (presentation & threading), src/translator.py (translation orchestration & name handling), "
        "src/model_manager.py (model lifecycle singleton & path resolution), src/history_manager.py (SQLite storage & fallback cache), and main.py (entry point & guards)."
    )
    p_img4 = doc.add_paragraph()
    p_img4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    diag4 = assets_dir / "Figure_12_1_Model_Loading_Translation_Pipeline.png"
    if diag4.exists():
        p_img4.add_run().add_picture(str(diag4), width=Inches(6.0))
        p_cap4 = doc.add_paragraph()
        p_cap4.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap4.add_run("Figure 12.1: Model Loading and Neural Translation Pipeline")
        r.font.size = Pt(10)
        r.font.italic = True

    p_img5 = doc.add_paragraph()
    p_img5.alignment = WD_ALIGN_PARAGRAPH.CENTER
    diag5 = assets_dir / "Figure_12_2_Application_Module_Structure.png"
    if diag5.exists():
        p_img5.add_run().add_picture(str(diag5), width=Inches(6.0))
        p_cap5 = doc.add_paragraph()
        p_cap5.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap5.add_run("Figure 12.2: Application Module Structure and Source Code Hierarchy")
        r.font.size = Pt(10)
        r.font.italic = True

    # Chapter 13
    add_chapter("Implementation Details", 13)
    doc.add_paragraph(
        "Implementation highlights include:\n"
        "1. Dynamic path resolution via sys.frozen allowing unified execution in dev and frozen modes.\n"
        "2. Deterministic regex-based name extraction and phonetic transliteration mapping ('Yatin' -> 'यतिन', 'Aaditya' -> 'आदित्य').\n"
        "3. Suppressing torchvision operators via sys.modules['torchvision'] = None to eliminate PyTorch CPU packaging crashes.\n"
        "4. Non-blocking daemon threading to prevent GUI event loop freezes during neural computation."
    )

    # Chapter 14
    add_chapter("Graphical User Interface", 14)
    doc.add_paragraph(
        "The GUI features a card-based layout with dual text containers, action buttons, and an interactive history panel. "
        "The target translation box is rendered with a white #FFFFFF background and allows direct human post-editing, with changes saved back to SQLite."
    )

    # Screenshot Placeholders Box in Chapter 14
    def add_placeholder_box(title, fig_num, file_name, desc):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        tbl.columns[0].width = Inches(6.2)
        cell = tbl.cell(0, 0)
        set_cell_background(cell, "F8FAFC")
        set_cell_margins(cell, top=140, bottom=140, left=200, right=200)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_b = p.add_run(f"[ SCREENSHOT PLACEHOLDER: FIGURE {fig_num} ]\n")
        r_b.bold = True
        r_b.font.color.rgb = RGBColor(30, 58, 138)
        p.add_run(f"Target Filename: REPORT_ASSETS/{file_name}\nDescription: {desc}")
        p_c = doc.add_paragraph()
        p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_c = p_c.add_run(f"Figure {fig_num}: {title}")
        r_c.font.size = Pt(10)
        r_c.font.italic = True

    add_placeholder_box("Main Application Window in Default State", "14.1", "Screenshot_1_Main_Application_Window.png", "Main GUI window in default state (English to Hindi mode)")
    add_placeholder_box("English to Hindi Translation with Name Handling", "14.2", "Screenshot_2_English_to_Hindi_Translation.png", "English-to-Hindi translation proving name transliteration ('My name is Yatin.')")
    add_placeholder_box("Hindi to English Reverse Translation", "14.3", "Screenshot_3_Hindi_to_English_Translation.png", "Hindi-to-English reverse translation ('मेरा नाम यतिन है।')")
    add_placeholder_box("Editable Target Translation Surface", "14.4", "Screenshot_4_Editable_Target_Output.png", "Editable white target container with text cursor modifying machine translation")
    add_placeholder_box("Save Edit Feature Updating Database", "14.5", "Screenshot_5_Save_Edit_Functionality.png", "Save Edit button clicked and updating persistent history record")
    add_placeholder_box("Translation History Table View", "14.6", "Screenshot_6_Translation_History_View.png", "SQLite translation history view displaying logged entries")

    # Chapter 15
    add_chapter("Testing Methodology and Test Cases", 15)
    doc.add_paragraph(
        "The test suite consists of 52 automated tests in Pytest across model_manager, translator, history_manager, and translation_improvements. "
        "All 52 tests pass with 100% success in 26.25 seconds. Modal messageboxes were mocked to ensure unattended automated execution."
    )

    # Chapter 16
    add_chapter("Model Evaluation and Performance Results", 16)
    doc.add_paragraph(
        "Evaluation was conducted on 54 parallel benchmark sentences (data/test_reference.json) using SacreBLEU 2.6.0:\n"
        "- Hindi to English: BLEU 47.28 | chrF++ 64.98 | Latency 0.2326 sec (~233 ms)\n"
        "- English to Hindi: BLEU 21.46 | chrF++ 51.52 | Latency 0.2466 sec (~247 ms)\n"
        "BLEU and chrF++ are statistical n-gram similarity metrics, not percentage accuracies. A BLEU score of 47.28 denotes fluent, high-quality translation."
    )

    # Chapter 17
    add_chapter("Results and Discussion", 17)
    doc.add_paragraph(
        "The English-to-Hindi BLEU score (21.46) is lower than Hindi-to-English (47.28) due to Hindi's rich verbal morphology (gender, honorifics) "
        "and flexible constituent word order. BLEU penalizes exact string mismatches, whereas the high chrF++ score (51.52) proves accurate root stem translation."
    )

    # Chapter 18
    add_chapter("Limitations", 18)
    doc.add_paragraph(
        "Identified boundaries include: literal translation of out-of-domain idioms (मुहावरे), context length ceiling of 512 tokens, "
        "and lack of romanized Hindi (Hinglish) support."
    )

    # Chapter 19
    add_chapter("Future Scope", 19)
    doc.add_paragraph(
        "Future enhancements include: native file parsers for .pdf and .docx, offline speech-to-speech translation with Whisper and VITS, "
        "INT8 quantization via ONNX Runtime to double CPU speed, and expansion to additional Indic languages (Tamil, Telugu, Bengali, Marathi)."
    )

    # Chapter 20
    add_chapter("Conclusion", 20)
    doc.add_paragraph(
        "The Offline Hindi-English Neural Machine Translation project demonstrates the viability of high-accuracy, privacy-preserving deep learning "
        "on consumer desktop hardware. By combining MarianMT Transformers, SentencePiece tokenization, deterministic name transliteration, an editable "
        "Tkinter GUI, SQLite persistence, and PyInstaller packaging, the application delivers a robust, secure, and accessible translation solution."
    )

    # References
    doc.add_heading("REFERENCES AND BIBLIOGRAPHY", level=1)
    p_ref = doc.add_paragraph()
    p_ref.add_run(
        "1. Vaswani, A. et al. (2017). Attention is all you need. NeurIPS 2017, 30, 5998–6008.\n"
        "2. Tiedemann, J. (2012). Parallel Data, Tools and Interfaces in OPUS. LREC 2012, 2214–2218.\n"
        "3. Kudo, T., & Richardson, J. (2018). SentencePiece: A simple and language independent subword tokenizer. EMNLP 2018, 66–71.\n"
        "4. Post, M. (2018). A Call for Clarity in Reporting BLEU Scores. WMT 2018, 186–191.\n"
        "5. Popović, M. (2015). chrF: character n-gram F-score for machine translation evaluation. WMT 2015, 392–395.\n"
        "6. Papineni, K. et al. (2002). BLEU: a method for automatic evaluation of machine translation. ACL 2002, 311–318.\n"
        "7. Bahdanau, D., Cho, K., & Bengio, Y. (2014). Neural machine translation by jointly learning to align and translate. arXiv:1409.0473.\n"
        "8. Wolf, T. et al. (2020). Transformers: State-of-the-Art Natural Language Processing. EMNLP 2020, 38–45.\n"
        "9. Paszke, A. et al. (2019). PyTorch: An imperative style, high-performance deep learning library. NeurIPS 2019, 8024–8035.\n"
        "10. Koehn, P. (2009). Statistical Machine Translation. Cambridge University Press."
    )

    # Appendix
    doc.add_heading("APPENDIX", level=1)
    doc.add_heading("Appendix A: Source Code Highlights", level=2)
    doc.add_paragraph(
        "Listing A.1: Dynamic Path Resolution (src/model_manager.py)\n"
        "if getattr(sys, 'frozen', False):\n"
        "    BASE_DIR = Path(sys.executable).resolve().parent\n"
        "else:\n"
        "    BASE_DIR = Path(__file__).resolve().parent.parent\n\n"
        "Listing A.2: Defensive Torchvision Guard (main.py)\n"
        "sys.modules['torchvision'] = None"
    )
    doc.add_heading("Appendix B: Standalone Packaging Command", level=2)
    doc.add_paragraph(
        "pyinstaller --noconfirm --onedir --windowed --name HindiEnglishTranslator --collect-all transformers "
        "--collect-all sentencepiece --collect-all sacremoses --collect-all torch --exclude-module torchvision "
        "--hidden-import src.model_manager --hidden-import src.translator --hidden-import src.history_manager "
        "--hidden-import src.gui main.py"
    )

    doc.save(str(output_docx))
    print(f"DOCX Report successfully generated at: {output_docx}")
    print(f"File size: {output_docx.stat().st_size:,} bytes")

if __name__ == "__main__":
    create_report_docx()
