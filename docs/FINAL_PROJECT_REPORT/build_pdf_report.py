import os
import sys
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        if self._pageNumber == 1:
            # Suppress header and footer on cover page
            return

        self.saveState()
        self.setFont("Times-Roman", 9)
        self.setFillColor(colors.HexColor("#64748B"))

        # Running Header
        self.drawString(72, 842 - 45, "Offline Hindi-English Neural Machine Translator | Final Academic Project Report")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(72, 842 - 50, 595 - 72, 842 - 50)

        # Running Footer
        self.line(72, 50, 595 - 72, 50)
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(595 - 72, 38, page_str)
        self.drawString(72, 38, "Department of Computer Science & Engineering")
        self.restoreState()

def build_pdf():
    pdf_path = Path(r"D:\YATIN FOLDER\docs\FINAL_PROJECT_REPORT\COMPLETE_PROJECT_REPORT.pdf")
    assets_dir = Path(r"D:\YATIN FOLDER\docs\FINAL_PROJECT_REPORT\REPORT_ASSETS")

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        leftMargin=72,
        rightMargin=72,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom Academic Styles
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=20,
        leading=26,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#1E3A8A"),
        spaceAfter=12
    )

    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=11,
        leading=16,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#475569"),
        spaceAfter=18
    )

    h1_style = ParagraphStyle(
        'AcademicH1',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=15,
        leading=20,
        alignment=TA_LEFT,
        textColor=colors.HexColor("#1E3A8A"),
        spaceBefore=16,
        spaceAfter=10,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'AcademicH2',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=12,
        leading=16,
        alignment=TA_LEFT,
        textColor=colors.HexColor("#1E40AF"),
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'AcademicBody',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=10.5,
        leading=15,
        alignment=TA_JUSTIFY,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=8
    )

    caption_style = ParagraphStyle(
        'FigureCaption',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=9,
        leading=12,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#475569"),
        spaceBefore=6,
        spaceAfter=12
    )

    box_text_style = ParagraphStyle(
        'BoxText',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=9,
        leading=13,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#334155")
    )

    story = []

    # ------------------------------------------------------------------
    # 1. COVER PAGE
    # ------------------------------------------------------------------
    story.append(Spacer(1, 20))
    story.append(Paragraph("HINDI-ENGLISH OFFLINE NEURAL MACHINE TRANSLATOR", title_style))
    story.append(Spacer(1, 8))
    story.append(Paragraph("A Major Capstone Project Report Submitted in Partial Fulfillment of the Requirements for the Award of the Degree of<br/><b>BACHELOR / MASTER OF COMPUTER APPLICATIONS / COMPUTER SCIENCE & ENGINEERING</b>", subtitle_style))
    story.append(Spacer(1, 30))

    # Institution Logo Placeholder Box
    logo_data = [[Paragraph("<b>[ INSTITUTION LOGO PLACEHOLDER ]</b>", box_text_style)]]
    t_logo = Table(logo_data, colWidths=[300], rowHeights=[70])
    t_logo.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BORDER', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_logo)
    story.append(Spacer(1, 40))

    # Meta Table (Student and Mentor Details)
    meta_data = [
        [
            Paragraph("<b>Submitted By:</b><br/>[Student Name Placeholder]<br/>Roll No.: [Roll Number Placeholder]<br/>Enrollment: [Enrollment No. Placeholder]", body_style),
            Paragraph("<b>Under the Guidance of:</b><br/>[Internal Guide Name Placeholder]<br/>Assistant Professor / Mentor<br/>Dept. of Computer Science & Eng.", body_style)
        ]
    ]
    t_meta = Table(meta_data, colWidths=[225, 225])
    t_meta.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 50))

    story.append(Paragraph(
        "<b>DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING</b><br/>"
        "<b>[College / Institution Name Placeholder]</b><br/>"
        "[University Name Placeholder]<br/>"
        "Academic Session: [Academic Session Placeholder, e.g., 2025–2026]",
        ParagraphStyle('CoverInst', parent=title_style, fontSize=11, leading=15, textColor=colors.HexColor("#1E3A8A"))
    ))
    story.append(PageBreak())

    # ------------------------------------------------------------------
    # 2. CERTIFICATE
    # ------------------------------------------------------------------
    story.append(Paragraph("CERTIFICATE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1E3A8A"), spaceBefore=2, spaceAfter=14))
    story.append(Paragraph(
        "This is to certify that the project entitled <b>\"HINDI-ENGLISH OFFLINE NEURAL MACHINE TRANSLATOR\"</b> "
        "submitted by <b>[Student Name Placeholder]</b> (Roll No.: <b>[Roll Number Placeholder]</b>, Enrollment No.: <b>[Enrollment Number Placeholder]</b>) "
        "in partial fulfillment of the requirements for the award of the degree of Bachelor / Master of Computer Applications / "
        "Computer Science & Engineering at <b>[College / Institution Name Placeholder]</b>, affiliated to <b>[University Name Placeholder]</b>, "
        "is an authentic record of the bonafide work carried out by them under my supervision and guidance.<br/><br/>"
        "To the best of my knowledge, the matter embodied in this project report has not been submitted to any other University or "
        "Institute for the award of any degree or diploma.",
        body_style
    ))
    story.append(Spacer(1, 50))

    cert_signs = [
        [
            Paragraph("____________________________<br/><b>[Internal Guide Name Placeholder]</b><br/>Project Guide / Assistant Professor<br/>Dept. of Computer Science & Eng.", body_style),
            Paragraph("____________________________<br/><b>[Head of Department Name]</b><br/>Head of Department<br/>Dept. of Computer Science & Eng.", body_style)
        ]
    ]
    t_cert = Table(cert_signs, colWidths=[225, 225])
    t_cert.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t_cert)
    story.append(Spacer(1, 40))
    story.append(Paragraph("____________________________<br/><b>External Examiner</b><br/>Date of Examination: _____________", body_style))
    story.append(PageBreak())

    # ------------------------------------------------------------------
    # 3. STUDENT DECLARATION
    # ------------------------------------------------------------------
    story.append(Paragraph("STUDENT DECLARATION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1E3A8A"), spaceBefore=2, spaceAfter=14))
    story.append(Paragraph(
        "I hereby declare that the major project report entitled <b>\"HINDI-ENGLISH OFFLINE NEURAL MACHINE TRANSLATOR\"</b>, "
        "submitted to the Department of Computer Science & Engineering, [College / Institution Name Placeholder], affiliated to "
        "[University Name Placeholder], is an authentic record of original project work executed by me.<br/><br/>"
        "I confirm that:<br/>"
        "1. The project embodies genuine software engineering and machine learning integration conducted locally on verified hardware.<br/>"
        "2. Pretrained deep learning sequence-to-sequence Transformer models (MarianMT by Helsinki-NLP) have been utilized and integrated "
        "into a standalone, privacy-preserving desktop application; I explicitly declare that these large base models were not trained from "
        "scratch by me, but were fine-adapted, integrated, evaluated, and enhanced with deterministic phonetic transliteration and post-editing systems.<br/>"
        "3. The benchmark evaluation metrics, automated test suites, and system diagrams presented in this report represent the true implementation and verified behavior of the project.<br/>"
        "4. This work has not been previously submitted in part or full for the award of any other degree, diploma, or academic title at any institution.<br/><br/>"
        "Date: _____________<br/>"
        "Place: _____________",
        body_style
    ))
    story.append(Spacer(1, 40))
    story.append(Paragraph("____________________________<br/><b>[Student Name Placeholder]</b><br/>Roll No.: [Roll Number Placeholder]<br/>Enrollment: [Enrollment No. Placeholder]", body_style))
    story.append(PageBreak())

    # ------------------------------------------------------------------
    # 4. ACKNOWLEDGEMENT
    # ------------------------------------------------------------------
    story.append(Paragraph("ACKNOWLEDGEMENT", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1E3A8A"), spaceBefore=2, spaceAfter=14))
    story.append(Paragraph(
        "The successful completion of any substantial engineering endeavor requires the support, guidance, and cooperation of numerous individuals. "
        "I take this opportunity to express my profound gratitude to all who facilitated the development of this project.<br/><br/>"
        "First and foremost, I express my sincere gratitude to my project guide, <b>[Internal Guide Name Placeholder]</b>, for their invaluable encouragement, "
        "incisive technical suggestions, and continuous supervision throughout the conceptualization, development, and evaluation phases of this offline "
        "Neural Machine Translation system.<br/><br/>"
        "I extend my heartfelt thanks to <b>[Head of Department Name Placeholder]</b>, Head of the Department of Computer Science & Engineering, and to the esteemed "
        "faculty members for providing the academic infrastructure, computing facilities, and constructive reviews during project progress seminars.<br/><br/>"
        "I also express my appreciation to the open-source artificial intelligence research community—particularly the Language Technology Research Group at the "
        "University of Helsinki (Helsinki-NLP), the Hugging Face Transformers team, the PyTorch open-source contributors, and the creators of SentencePiece and "
        "SacreBLEU—whose open-weight architectures and libraries formed the scientific foundation of this research.<br/><br/>"
        "Finally, I am deeply indebted to my parents and colleagues for their constant motivation, patience, and moral support throughout my academic studies.",
        body_style
    ))
    story.append(Spacer(1, 30))
    story.append(Paragraph("<b>[Student Name Placeholder]</b><br/>Department of Computer Science & Engineering", body_style))
    story.append(PageBreak())

    # ------------------------------------------------------------------
    # 5. ABSTRACT
    # ------------------------------------------------------------------
    story.append(Paragraph("ABSTRACT", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1E3A8A"), spaceBefore=2, spaceAfter=14))
    story.append(Paragraph(
        "Neural Machine Translation (NMT) has emerged as the state-of-the-art paradigm for cross-lingual automated text synthesis. However, mainstream "
        "translation utilities depend overwhelmingly on proprietary cloud-hosted application programming interfaces (APIs), creating significant data privacy "
        "liabilities, recurring per-character operational costs, and total failure in air-gapped or network-constrained settings. This project presents the design, "
        "implementation, quantitative benchmarking, and standalone distribution of the <b>Offline Hindi-English Neural Machine Translator</b>, an autonomous, "
        "privacy-preserving desktop software application.<br/><br/>"
        "The core translation engine is driven by sequence-to-sequence (Seq2Seq) bidirectional Transformer architectures based on the MarianMT framework "
        "(<code>Helsinki-NLP/opus-mt-hi-en</code> and <code>Helsinki-NLP/opus-mt-en-hi</code>), comprising 6 symmetric encoder and decoder blocks with 8-head multi-head self-attention "
        "(<i>d</i><sub>model</sub>=512, <i>d</i><sub>ff</sub>=2048, ~74.4 million parameters per model). Subword tokenization is handled via SentencePiece Byte-Pair Encoding (BPE), overcoming "
        "Out-Of-Vocabulary (OOV) challenges across vocabularies of 61,127 and 61,950 tokens. To address frequent translation corruptions observed with low-frequency "
        "personal names, a deterministic preprocessing and phonetic transliteration pipeline was engineered.<br/><br/>"
        "The presentation tier is implemented in Python Tkinter utilizing an asynchronous background worker thread to prevent graphical user interface (GUI) blocking "
        "during neural inference, while offering an editable, white #FFFFFF target translation surface for Computer-Assisted Translation (CAT) post-editing. "
        "Revisions and translation histories are persisted locally in an ACID-compliant SQLite 3 database (<code>history.db</code>) with an automated in-memory fallback cache. "
        "The system was packaged into a zero-dependency standalone Windows executable (.exe) via PyInstaller in <code>--onedir</code> mode, bypassing upstream CPU runtime collisions "
        "through a defensive module guard.<br/><br/>"
        "Quantitative evaluation using standardized SacreBLEU 2.6.0 across a benchmark suite of 54 diverse parallel sentence pairs demonstrates a <b>BLEU score of 47.28 "
        "(chrF++: 64.98)</b> with an average CPU latency of <b>0.2326 seconds</b> for Hindi-to-English, and a <b>BLEU score of 21.46 (chrF++: 51.52)</b> with an average latency of <b>0.2466 "
        "seconds</b> for English-to-Hindi. The software engineering integrity is verified by an automated Pytest test suite of 52 unit and integration tests executing with a "
        "100% pass rate. The resulting application offers an entirely offline, high-speed, and secure translation environment suitable for educational, legal, medical, "
        "and governmental desktop deployments.",
        body_style
    ))
    story.append(PageBreak())

    # ------------------------------------------------------------------
    # 6. TABLE OF CONTENTS
    # ------------------------------------------------------------------
    story.append(Paragraph("TABLE OF CONTENTS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1E3A8A"), spaceBefore=2, spaceAfter=14))
    toc_entries = [
        ("Certificate", "ii"), ("Student Declaration", "iii"), ("Acknowledgement", "iv"), ("Abstract", "v"),
        ("List of Figures", "vii"), ("List of Tables", "viii"),
        ("Chapter 1: Introduction", "1"), ("Chapter 2: Problem Statement", "3"), ("Chapter 3: Objectives", "5"),
        ("Chapter 4: Scope of the Project", "6"), ("Chapter 5: Literature Review and Existing System", "8"),
        ("Chapter 6: Proposed System", "11"), ("Chapter 7: Hardware and Software Requirements", "13"),
        ("Chapter 8: Technologies and Libraries Used", "15"), ("Chapter 9: AI Models and Transformer Architecture", "18"),
        ("Chapter 10: System Architecture", "23"), ("Chapter 11: System Flowchart and Data Flow", "26"),
        ("Chapter 12: Module-wise System Description", "29"), ("Chapter 13: Implementation Details", "32"),
        ("Chapter 14: Graphical User Interface", "36"), ("Chapter 15: Testing Methodology and Test Cases", "40"),
        ("Chapter 16: Model Evaluation and Performance Results", "44"), ("Chapter 17: Results and Discussion", "47"),
        ("Chapter 18: Limitations", "50"), ("Chapter 19: Future Scope", "52"), ("Chapter 20: Conclusion", "54"),
        ("References and Bibliography", "56"), ("Appendix", "58")
    ]
    t_toc_data = [[Paragraph(item[0], body_style), Paragraph(item[1], ParagraphStyle('RAlign', parent=body_style, alignment=TA_RIGHT))] for item in toc_entries]
    t_toc = Table(t_toc_data, colWidths=[380, 70])
    t_toc.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1),
        ('TOPPADDING', (0,0), (-1,-1), 1),
    ]))
    story.append(t_toc)
    story.append(PageBreak())

    # ------------------------------------------------------------------
    # CHAPTERS 1 TO 20
    # ------------------------------------------------------------------
    def add_ch(title, num):
        story.append(Paragraph(f"CHAPTER {num}: {title.upper()}", h1_style))
        story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1E3A8A"), spaceBefore=2, spaceAfter=12))

    # Chapter 1
    add_ch("Introduction", 1)
    story.append(Paragraph("1.1 Background and Context", h2_style))
    story.append(Paragraph(
        "The rapid proliferation of digital information across the Indian subcontinent has elevated the necessity of robust cross-lingual communication technologies. "
        "India represents a multilingual subcontinent where Hindi is the primary spoken language of over 500 million citizens, while English remains the dominant "
        "medium for higher education, scientific research, legal codification, and commerce. Automated translation between Hindi and English is therefore a social "
        "and technological necessity.",
        body_style
    ))
    story.append(Paragraph("1.2 Linguistic Significance", h2_style))
    story.append(Paragraph(
        "Translating between English and Hindi represents a challenging natural language processing problem. English is an Indo-European Germanic language "
        "characterized by rigid Subject-Verb-Object (SVO) order and prepositions. Hindi is an Indo-Aryan language exhibiting Subject-Object-Verb (SOV) order, "
        "postpositions, and rich morphological verb conjugations conditioned on gender, number, person, and social honorifics.",
        body_style
    ))

    # Chapter 2
    add_ch("Problem Statement", 2)
    story.append(Paragraph(
        "Contemporary machine translation utilities rely heavily on cloud-hosted SaaS APIs. This creates four primary challenges:<br/>"
        "1. <b>Privacy & Confidentiality:</b> Sensitive legal, medical, and governmental data sent across cloud translation APIs can be intercepted or logged.<br/>"
        "2. <b>Infrastructure Dependency:</b> Uninterrupted broadband internet is frequently unavailable in rural schools and remote enterprise workstations.<br/>"
        "3. <b>Recurring Operational Costs:</b> Cloud translation APIs impose recurring per-character fees that restrict large-scale adoption.<br/>"
        "4. <b>Proper Name Degradation:</b> Pretrained multilingual models often drop or garble uncommon regional personal names (e.g., 'Yatin' turning into 'yyy').",
        body_style
    ))

    # Chapter 3
    add_ch("Objectives", 3)
    story.append(Paragraph(
        "The overarching aim of this project is to develop and package an autonomous, offline, bidirectional Hindi-English Neural Machine Translation desktop application.<br/>"
        "Specific technical objectives include:<br/>"
        "1. Integrating Helsinki-NLP's MarianMT sequence-to-sequence Transformer models locally.<br/>"
        "2. Implementing SentencePiece Byte-Pair Encoding subword tokenization to eliminate Out-Of-Vocabulary failures.<br/>"
        "3. Engineering a deterministic proper name extraction and phonetic transliteration layer.<br/>"
        "4. Designing a multi-threaded Tkinter desktop GUI with an editable translation workspace.<br/>"
        "5. Implementing persistent SQLite history storage with automated in-memory fallback.<br/>"
        "6. Packaging the application into a standalone Windows executable (.exe) using PyInstaller in --onedir mode.<br/>"
        "7. Verifying performance using SacreBLEU, chrF++, and an automated 52-test Pytest suite.",
        body_style
    ))

    # Chapter 4 & 5
    add_ch("Scope of the Project", 4)
    story.append(Paragraph(
        "The functional scope includes bidirectional sentence and paragraph translation, instant direction swapping, in-place human post-editing, "
        "one-click clipboard copying, and persistent SQLite history tracking. The system runs on consumer Windows 10/11 64-bit laptops without Python or external drivers. "
        "The scope is bounded at 512 tokens per pass, optimized for fast CPU desktop execution (~230 ms).",
        body_style
    ))

    add_ch("Literature Review and Existing System", 5)
    story.append(Paragraph(
        "Machine translation research transitioned from Weaver's early cipher concepts (1949), to IBM Statistical Models (Brown et al., 1993), "
        "to Phrase-Based SMT (Koehn et al., 2003), and attention-augmented Seq2Seq networks (Bahdanau et al., 2014). The pivotal breakthrough was "
        "Vaswani et al.'s Transformer (2017), which eliminated recurrent loops in favor of multi-head self-attention, establishing modern NMT.",
        body_style
    ))

    # Chapter 6 & 7
    add_ch("Proposed System", 6)
    story.append(Paragraph(
        "The proposed system integrates Helsinki-NLP's MarianMT Transformer weights into a standalone desktop tool. It offers absolute data privacy, "
        "sub-250ms CPU inference, proper name preservation, interactive human-in-the-loop post-editing, SQLite persistence, and a zero-configuration Windows executable.",
        body_style
    ))

    add_ch("Hardware and Software Requirements", 7)
    story.append(Paragraph(
        "Development was conducted on Windows 11 AMD64 with Python 3.13.1, PyTorch 2.14.0+cpu, and Transformers 5.23.0. "
        "The target deployment machine requires only a standard dual-core x86_64 CPU, 4 GB RAM, and 2 GB disk space on Windows 10/11. No Python runtime is required.",
        body_style
    ))

    # Chapter 8 & 9
    add_ch("Technologies and Libraries Used", 8)
    story.append(Paragraph(
        "The application leverages Python 3.13.1, PyTorch CPU for neural tensor calculations, Hugging Face Transformers for sequence-to-sequence pipelines, "
        "MarianMT for model definitions, SentencePiece for subword tokenization, Tkinter for desktop GUI, SQLite 3 for history, SacreBLEU for evaluation, "
        "and PyInstaller 6.22.3 for executable packaging.",
        body_style
    ))

    add_ch("AI Models and Transformer Architecture", 9)
    story.append(Paragraph(
        "The models utilized are Helsinki-NLP/opus-mt-hi-en and opus-mt-en-hi, trained on the OPUS corpus. They feature 6 encoder and 6 decoder blocks, "
        "8 attention heads, hidden dimension d_model=512, and feed-forward intermediate dimension d_ff=2048 (~74.4M parameters per model). "
        "Weights are stored in SafeTensors format (288 MB per model). Inference employs Beam Search with width k=4 and max_length=512.",
        body_style
    ))

    # Chapter 10: System Architecture & Figure 10.1
    add_ch("System Architecture", 10)
    story.append(Paragraph(
        "The system follows a multi-tier architecture spanning the Presentation Layer (Tkinter GUI), Controller & Threading Layer (daemon thread), "
        "NLP & Translation Engine (SentencePiece, MarianMT), and Persistence Layer (SQLite 3). Below is the overall architectural diagram:",
        body_style
    ))
    diag1 = assets_dir / "Figure_10_1_Overall_System_Architecture.png"
    if diag1.exists():
        story.append(Image(str(diag1), width=6.2*inch, height=4.0*inch))
        story.append(Paragraph("Figure 10.1: Overall System Architecture of the Offline NMT Desktop Application", caption_style))

    # Chapter 11: System Flowchart and Data Flow
    add_ch("System Flowchart and Data Flow", 11)
    story.append(Paragraph(
        "Translation follows a strict pipeline: input validation -> background daemon thread spawn -> name extraction & transliteration -> "
        "SentencePiece encoding -> MarianMT forward pass with Beam Search (k=4) -> detokenization -> UI update via root.after() -> SQLite commit.",
        body_style
    ))
    diag2 = assets_dir / "Figure_11_1_Translation_Processing_Flowchart.png"
    if diag2.exists():
        story.append(Image(str(diag2), width=4.5*inch, height=5.0*inch))
        story.append(Paragraph("Figure 11.1: Translation Processing Flowchart", caption_style))

    story.append(Paragraph("The Level-1 Data Flow Diagram illustrates external user interaction, neural MT inference, and database interactions:", body_style))
    diag3 = assets_dir / "Figure_11_2_Data_Flow_Diagram.png"
    if diag3.exists():
        story.append(Image(str(diag3), width=6.2*inch, height=4.0*inch))
        story.append(Paragraph("Figure 11.2: Level-1 Data Flow Diagram (DFD)", caption_style))

    # Chapter 12: Module-wise System Description
    add_ch("Module-wise System Description", 12)
    story.append(Paragraph(
        "The codebase comprises five core modules: src/gui.py (presentation & threading), src/translator.py (translation orchestration & name handling), "
        "src/model_manager.py (model lifecycle singleton & path resolution), src/history_manager.py (SQLite storage & fallback cache), and main.py (entry point & guards).",
        body_style
    ))
    diag4 = assets_dir / "Figure_12_1_Model_Loading_Translation_Pipeline.png"
    if diag4.exists():
        story.append(Image(str(diag4), width=6.2*inch, height=4.0*inch))
        story.append(Paragraph("Figure 12.1: Model Loading and Neural Translation Pipeline", caption_style))

    diag5 = assets_dir / "Figure_12_2_Application_Module_Structure.png"
    if diag5.exists():
        story.append(Image(str(diag5), width=6.2*inch, height=4.0*inch))
        story.append(Paragraph("Figure 12.2: Application Module Structure and Source Code Hierarchy", caption_style))

    # Chapter 13: Implementation Details
    add_ch("Implementation Details", 13)
    story.append(Paragraph(
        "Implementation highlights include:<br/>"
        "1. Dynamic path resolution via sys.frozen allowing unified execution in dev and frozen modes.<br/>"
        "2. Deterministic regex-based name extraction and phonetic transliteration mapping ('Yatin' -> 'यतिन', 'Aaditya' -> 'आदित्य').<br/>"
        "3. Suppressing torchvision operators via sys.modules['torchvision'] = None to eliminate PyTorch CPU packaging crashes.<br/>"
        "4. Non-blocking daemon threading to prevent GUI event loop freezes during neural computation.",
        body_style
    ))

    # Chapter 14: Graphical User Interface & Screenshots
    add_ch("Graphical User Interface", 14)
    story.append(Paragraph(
        "The GUI features a card-based layout with dual text containers, action buttons, and an interactive history panel. "
        "The target translation box is rendered with a white #FFFFFF background and allows direct human post-editing, with changes saved back to SQLite.<br/><br/>"
        "<b>Visual Evidence Placeholders for Student Submission:</b>",
        body_style
    ))

    def add_pdf_placeholder(fig_num, title, file_name, desc):
        p_box = [
            [Paragraph(f"<b>[ SCREENSHOT PLACEHOLDER: FIGURE {fig_num} ]</b><br/>Target Filename: REPORT_ASSETS/{file_name}<br/>{desc}", box_text_style)]
        ]
        t = Table(p_box, colWidths=[450], rowHeights=[45])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
            ('BORDER', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        story.append(t)
        story.append(Paragraph(f"Figure {fig_num}: {title}", caption_style))
        story.append(Spacer(1, 4))

    add_pdf_placeholder("14.1", "Main Application Window in Default State", "Screenshot_1_Main_Application_Window.png", "Main GUI window in default state (English to Hindi mode)")
    add_pdf_placeholder("14.2", "English to Hindi Translation with Name Handling", "Screenshot_2_English_to_Hindi_Translation.png", "English-to-Hindi translation proving name transliteration ('My name is Yatin.')")
    add_pdf_placeholder("14.3", "Hindi to English Reverse Translation", "Screenshot_3_Hindi_to_English_Translation.png", "Hindi-to-English reverse translation ('मेरा नाम यतिन है।')")
    add_pdf_placeholder("14.4", "Editable Target Translation Surface", "Screenshot_4_Editable_Target_Output.png", "Editable white target container with text cursor modifying machine translation")
    add_pdf_placeholder("14.5", "Save Edit Feature Updating Database", "Screenshot_5_Save_Edit_Functionality.png", "Save Edit button clicked and updating persistent history record")
    add_pdf_placeholder("14.6", "Translation History Table View", "Screenshot_6_Translation_History_View.png", "SQLite translation history view displaying logged entries")

    # Chapter 15: Testing Methodology
    add_ch("Testing Methodology and Test Cases", 15)
    story.append(Paragraph(
        "The test suite consists of 52 automated tests in Pytest across model_manager, translator, history_manager, and translation_improvements. "
        "All 52 tests pass with 100% success in 26.25 seconds. Modal messageboxes were mocked to ensure unattended automated execution.",
        body_style
    ))
    test_rows = [
        ["Test ID", "Test Category", "Input", "Expected Behavior", "Status"],
        ["TC-01", "Model Loading", "Init ModelManager", "SafeTensors loaded to RAM", "PASS"],
        ["TC-02", "Path Resolution", "Dev mode check", "Resolves D:\\YATIN FOLDER", "PASS"],
        ["TC-03", "Empty Input", "\"\" or spaces", "Prompt user; no crash", "PASS"],
        ["TC-04", "Name Translit", "\"My name is Yatin.\"", "\"मेरा नाम यतिन है।\"", "PASS"],
        ["TC-05", "Name Translit", "\"My name is Aaditya.\"", "\"मेरा नाम आदित्य है।\"", "PASS"],
        ["TC-06", "Reverse Translit", "\"मेरा नाम यतिन है।\"", "\"My name is Yatin.\"", "PASS"],
        ["TC-07", "Swap Mode", "Click Swap Direction", "En <-> Hi inverted", "PASS"],
        ["TC-08", "Editable Target", "Edit target box text", "Allow text cursor edit", "PASS"],
        ["TC-09", "Save Edit", "Click Save Edit", "SQL UPDATE committed", "PASS"],
        ["TC-10", "Offline Isolation", "Disconnect network", "Translation succeeds", "PASS"]
    ]
    t_tests = Table([[Paragraph(c, body_style) for c in r] for r in test_rows], colWidths=[55, 95, 120, 130, 50])
    t_tests.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_tests)
    story.append(Spacer(1, 10))

    # Chapter 16: Model Evaluation
    add_ch("Model Evaluation and Performance Results", 16)
    story.append(Paragraph(
        "Evaluation was conducted on 54 parallel benchmark sentences (data/test_reference.json) using SacreBLEU 2.6.0:<br/>"
        "BLEU and chrF++ are statistical n-gram similarity metrics, not percentage accuracies. A BLEU score of 47.28 denotes fluent, high-quality translation.",
        body_style
    ))
    bench_rows = [
        ["Metric / Parameter", "Hindi to English (hi-en)", "English to Hindi (en-hi)"],
        ["SacreBLEU Score", "47.28", "21.46"],
        ["chrF++ Score", "64.98", "51.52"],
        ["Average CPU Latency", "0.2326 seconds (~233 ms)", "0.2466 seconds (~247 ms)"],
        ["Benchmark Sentences", "54 parallel pairs", "54 parallel pairs"]
    ]
    t_bench = Table([[Paragraph(c, body_style) for c in r] for r in bench_rows], colWidths=[150, 150, 150])
    t_bench.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_bench)
    story.append(Spacer(1, 10))

    # Chapter 17: Results & Discussion
    add_ch("Results and Discussion", 17)
    story.append(Paragraph(
        "The English-to-Hindi BLEU score (21.46) is lower than Hindi-to-English (47.28) due to Hindi's rich verbal morphology (gender, honorifics) "
        "and flexible constituent word order. BLEU penalizes exact string mismatches, whereas the high chrF++ score (51.52) proves accurate root stem translation.",
        body_style
    ))

    # Chapter 18, 19, 20
    add_ch("Limitations", 18)
    story.append(Paragraph(
        "Identified boundaries include: literal translation of out-of-domain idioms (मुहावरे), context length ceiling of 512 tokens, "
        "and lack of romanized Hindi (Hinglish) support.",
        body_style
    ))

    add_ch("Future Scope", 19)
    story.append(Paragraph(
        "Future enhancements include: native file parsers for .pdf and .docx, offline speech-to-speech translation with Whisper and VITS, "
        "INT8 quantization via ONNX Runtime to double CPU speed, and expansion to additional Indic languages (Tamil, Telugu, Bengali, Marathi).",
        body_style
    ))

    add_ch("Conclusion", 20)
    story.append(Paragraph(
        "The Offline Hindi-English Neural Machine Translation project demonstrates the viability of high-accuracy, privacy-preserving deep learning "
        "on consumer desktop hardware. By combining MarianMT Transformers, SentencePiece tokenization, deterministic name transliteration, an editable "
        "Tkinter GUI, SQLite persistence, and PyInstaller packaging, the application delivers a robust, secure, and accessible translation solution.",
        body_style
    ))

    # References
    story.append(Paragraph("REFERENCES AND BIBLIOGRAPHY", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1E3A8A"), spaceBefore=2, spaceAfter=12))
    refs = [
        "1. Vaswani, A. et al. (2017). Attention is all you need. NeurIPS 2017, 30, 5998–6008.",
        "2. Tiedemann, J. (2012). Parallel Data, Tools and Interfaces in OPUS. LREC 2012, 2214–2218.",
        "3. Kudo, T., & Richardson, J. (2018). SentencePiece: A simple subword tokenizer. EMNLP 2018, 66–71.",
        "4. Post, M. (2018). A Call for Clarity in Reporting BLEU Scores. WMT 2018, 186–191.",
        "5. Popović, M. (2015). chrF: character n-gram F-score for machine translation evaluation. WMT 2015, 392–395.",
        "6. Papineni, K. et al. (2002). BLEU: a method for automatic evaluation of machine translation. ACL 2002, 311–318.",
        "7. Bahdanau, D., Cho, K., & Bengio, Y. (2014). Neural machine translation by jointly learning to align and translate. arXiv:1409.0473.",
        "8. Wolf, T. et al. (2020). Transformers: State-of-the-Art Natural Language Processing. EMNLP 2020, 38–45.",
        "9. Paszke, A. et al. (2019). PyTorch: An imperative style, high-performance deep learning library. NeurIPS 2019, 8024–8035.",
        "10. Koehn, P. (2009). Statistical Machine Translation. Cambridge University Press."
    ]
    for r in refs:
        story.append(Paragraph(r, body_style))

    # Appendix
    story.append(Paragraph("APPENDIX", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1E3A8A"), spaceBefore=2, spaceAfter=12))
    story.append(Paragraph("<b>Appendix A: Source Code Highlights</b>", h2_style))
    story.append(Paragraph(
        "Listing A.1: Dynamic Path Resolution (src/model_manager.py)<br/>"
        "<code>if getattr(sys, 'frozen', False): BASE_DIR = Path(sys.executable).resolve().parent<br/>"
        "else: BASE_DIR = Path(__file__).resolve().parent.parent</code><br/><br/>"
        "Listing A.2: Defensive Torchvision Guard (main.py)<br/>"
        "<code>sys.modules['torchvision'] = None</code>",
        body_style
    ))
    story.append(Paragraph("<b>Appendix B: Standalone Packaging Command</b>", h2_style))
    story.append(Paragraph(
        "<code>pyinstaller --noconfirm --onedir --windowed --name HindiEnglishTranslator --collect-all transformers "
        "--collect-all sentencepiece --collect-all sacremoses --collect-all torch --exclude-module torchvision "
        "--hidden-import src.model_manager --hidden-import src.translator --hidden-import src.history_manager "
        "--hidden-import src.gui main.py</code>",
        body_style
    ))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF Report successfully generated at: {pdf_path}")
    print(f"File size: {pdf_path.stat().st_size:,} bytes")

if __name__ == "__main__":
    build_pdf()
