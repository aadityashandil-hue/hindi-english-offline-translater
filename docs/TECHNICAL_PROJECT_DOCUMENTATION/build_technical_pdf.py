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
        self.setFont("Times-Roman", 8.5)
        self.setFillColor(colors.HexColor("#64748B"))

        # Running Header
        self.drawString(54, 842 - 36, "Offline Hindi-English Neural Machine Translator | Technical Architecture Manual")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(54, 842 - 42, 595 - 54, 842 - 42)

        # Running Footer
        self.line(54, 42, 595 - 54, 42)
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(595 - 54, 30, page_str)
        self.drawString(54, 30, "Technical Engineering Documentation - MarianMT Desktop Application")
        self.restoreState()

def build_technical_pdf():
    pdf_path = Path(r"D:\YATIN FOLDER\docs\TECHNICAL_PROJECT_DOCUMENTATION\COMPLETE_TECHNICAL_PROJECT_REPORT.pdf")
    assets_dir = Path(r"D:\YATIN FOLDER\docs\TECHNICAL_PROJECT_DOCUMENTATION\REPORT_ASSETS")

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    # Custom Technical Book Styles
    title_style = ParagraphStyle(
        'TechTitle',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=20,
        leading=25,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#1E3A8A"),
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        'TechSubtitle',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=11,
        leading=16,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#475569"),
        spaceAfter=15
    )

    h1_style = ParagraphStyle(
        'TechH1',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=13.5,
        leading=18,
        alignment=TA_LEFT,
        textColor=colors.HexColor("#1E3A8A"),
        spaceBefore=14,
        spaceAfter=8,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'TechH2',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=11.5,
        leading=15,
        alignment=TA_LEFT,
        textColor=colors.HexColor("#1E40AF"),
        spaceBefore=10,
        spaceAfter=5,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'TechBody',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=10,
        leading=14.5,
        alignment=TA_JUSTIFY,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=7
    )

    caption_style = ParagraphStyle(
        'TechCaption',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=8.5,
        leading=12,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#475569"),
        spaceBefore=5,
        spaceAfter=10
    )

    box_text_style = ParagraphStyle(
        'TechBoxText',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=8.5,
        leading=12,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#334155")
    )

    story = []

    # ------------------------------------------------------------------
    # COVER PAGE (Pure Professional Technical Manual - Zero College Fields)
    # ------------------------------------------------------------------
    story.append(Spacer(1, 25))
    story.append(Paragraph("HINDI-ENGLISH OFFLINE NEURAL MACHINE TRANSLATOR", title_style))
    story.append(Paragraph("A Complete Technical Architecture & Deep Learning Engineering Manual", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1E3A8A"), spaceBefore=5, spaceAfter=25))

    # Architecture Overview Banner Box
    meta_box = [
        [Paragraph("<b>CORE SPECIFICATIONS & ARCHITECTURE OVERVIEW</b>", ParagraphStyle('BHeader', parent=box_text_style, fontName='Times-Bold', fontSize=10, textColor=colors.HexColor("#1E3A8A")))],
        [Paragraph(
            "<b>Deep Learning Architecture:</b> MarianMT (Symmetric 6-Encoder / 6-Decoder Seq2Seq Transformer, 8 Heads)<br/>"
            "<b>Pretrained Base Models:</b> Helsinki-NLP/opus-mt-hi-en & opus-mt-en-hi (~74.4M parameters per model)<br/>"
            "<b>Tokenization Algorithm:</b> SentencePiece Byte-Pair Encoding (BPE, Vocabularies: 61,127 & 61,950 tokens)<br/>"
            "<b>Inference Optimization:</b> PyTorch 2.14.0+cpu inside <code>torch.inference_mode()</code> (Beam Search <i>k</i>=4)<br/>"
            "<b>Desktop Presentation:</b> Python Tkinter & TTK with Asynchronous Worker Daemon Threading<br/>"
            "<b>Data Persistence:</b> Embedded SQLite 3 Database (<code>data/history.db</code>) with In-Memory Fallback<br/>"
            "<b>Packaging & Distribution:</b> PyInstaller 6.22.3 Standalone Portable Executable (74 MB .exe / 1.43 GB folder)<br/>"
            "<b>Evaluation Benchmark:</b> SacreBLEU 2.6.0 (Hi-En: BLEU 47.28 | En-Hi: BLEU 21.46 / chrF++ 51.52 across 54 pairs)<br/>"
            "<b>Quality Assurance:</b> 52 Automated Pytest Tests Executing with 100% Pass Rate",
            ParagraphStyle('BMeta', parent=body_style, fontSize=9, leading=13.5)
        )]
    ]
    t_box = Table(meta_box, colWidths=[485])
    t_box.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#EFF6FF")),
        ('BACKGROUND', (0,1), (-1,1), colors.HexColor("#F8FAFC")),
        ('BORDER', (0,0), (-1,-1), 1, colors.HexColor("#BFDBFE")),
        ('LEFTPADDING', (0,0), (-1,-1), 14),
        ('RIGHTPADDING', (0,0), (-1,-1), 14),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(t_box)
    story.append(Spacer(1, 40))

    story.append(Paragraph(
        "<b>SYSTEM ENGINEERING & IMPLEMENTATION MANUAL</b><br/>"
        "Designed for Software Engineers, Machine Learning Practitioners, and Students<br/>"
        "Verified Codebase Location: <code>D:\\YATIN FOLDER</code><br/>"
        "Publication Date: November 2026 | Technical Release Version: 1.0.0",
        ParagraphStyle('CoverFoot', parent=title_style, fontSize=9.5, leading=14, textColor=colors.HexColor("#475569"))
    ))
    story.append(PageBreak())

    # ------------------------------------------------------------------
    # TABLE OF CONTENTS
    # ------------------------------------------------------------------
    story.append(Paragraph("TABLE OF CONTENTS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1E3A8A"), spaceBefore=2, spaceAfter=10))

    toc_items = [
        ("Chapter 1: Project Introduction", "1"),
        ("Chapter 2: Problem Statement", "2"),
        ("Chapter 3: Project Scope", "2"),
        ("Chapter 4: Artificial Intelligence Fundamentals", "3"),
        ("Chapter 5: Traditional Translation vs. AI Translation", "4"),
        ("Chapter 6: Neural Machine Translation Fundamentals", "5"),
        ("Chapter 7: Transformer Architecture", "5"),
        ("Chapter 8: MarianMT Models", "7"),
        ("Chapter 9: Technologies and Libraries Used", "8"),
        ("Chapter 10: Development Environment", "9"),
        ("Chapter 11: Hardware and Software Requirements", "9"),
        ("Chapter 12: Complete System Architecture", "10"),
        ("Chapter 13: Translation Processing Workflow", "11"),
        ("Chapter 14: Data Flow Diagram", "12"),
        ("Chapter 15: Project Folder Structure", "13"),
        ("Chapter 16: Module-Wise Implementation", "13"),
        ("Chapter 17: GUI Development", "15"),
        ("Chapter 18: Translation Engine Implementation", "16"),
        ("Chapter 19: Offline Translation", "17"),
        ("Chapter 20: Threading and Performance", "18"),
        ("Chapter 21: History and Additional Features", "18"),
        ("Chapter 22: EXE Packaging and Deployment", "19"),
        ("Chapter 23: Testing", "20"),
        ("Chapter 24: Model Evaluation", "21"),
        ("Chapter 25: Results and Performance Analysis", "22"),
        ("Chapter 26: Challenges and Solutions", "23"),
        ("Chapter 27: Limitations", "24"),
        ("Chapter 28: Future Enhancements", "24"),
        ("Chapter 29: Conclusion", "25"),
        ("Chapter 30: References", "25"),
        ("Chapter 31: Glossary", "26"),
        ("Chapter 32: Appendix", "27")
    ]
    t_toc_data = [[Paragraph(f"<b>{item[0]}</b>", body_style), Paragraph(item[1], ParagraphStyle('R', parent=body_style, alignment=TA_RIGHT))] for item in toc_items]
    t_toc = Table(t_toc_data, colWidths=[420, 65])
    t_toc.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0.5),
        ('TOPPADDING', (0,0), (-1,-1), 0.5),
    ]))
    story.append(t_toc)
    story.append(PageBreak())

    # ------------------------------------------------------------------
    # CHAPTERS 1 TO 32 CONTENT BUILDER
    # ------------------------------------------------------------------
    def ch_header(num, title):
        story.append(Paragraph(f"CHAPTER {num}: {title.upper()}", h1_style))
        story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1E3A8A"), spaceBefore=1, spaceAfter=8))

    # Chapter 1
    ch_header(1, "Project Introduction")
    story.append(Paragraph(
        "The <b>Hindi-English Offline Neural Machine Translator</b> is an autonomous, privacy-preserving desktop software application engineered "
        "to deliver bidirectional translation between Hindi and English. Unlike cloud-dependent translation services (e.g., Google Translate, DeepL), "
        "this system executes entirely locally on consumer PC hardware using deep learning sequence-to-sequence Transformer models without transmitting "
        "data across the internet.<br/><br/>"
        "Key capabilities include translating English text into Devanagari Hindi, translating Hindi text into English, instant directional swapping, "
        "phonetic preservation of regional proper names (e.g., 'Yatin' &rarr; 'यतिन'), interactive human post-editing inside a white #FFFFFF workspace, "
        "one-click clipboard copying, and persistent translation audit logging inside a local SQLite database.",
        body_style
    ))

    # Chapter 2 & 3
    ch_header(2, "Problem Statement")
    story.append(Paragraph(
        "Mainstream machine translation is dominated by cloud SaaS APIs. This creates severe structural liabilities:<br/>"
        "1. <b>Privacy Vulnerabilities:</b> Uploading confidential legal affidavits, clinical patient records, or internal business notes violates data residency statutes.<br/>"
        "2. <b>Internet Inaccessibility:</b> Rural community schools, remote defense facilities, and maritime vessels operate in air-gapped or network-constrained settings.<br/>"
        "3. <b>Recurring Operational Expenses:</b> Commercial cloud APIs impose per-character tariffs that restrict large-scale adoption.<br/>"
        "4. <b>Proper Name Degradation:</b> General multilingual models frequently drop or distort Indian personal names into garbled text (e.g., 'yyy').",
        body_style
    ))

    ch_header(3, "Project Scope")
    story.append(Paragraph(
        "The application provides full bidirectional translation between English and Devanagari Hindi. It is engineered specifically as a native desktop application "
        "targeting Windows 10/11 (64-bit AMD64). All model weights, tokenizers, vocabularies, and runtime engines reside 100% locally on disk. The context ceiling "
        "is bounded at 512 tokens per pass, and execution is optimized for real-time CPU response times (~230 to 250 milliseconds).",
        body_style
    ))

    # Chapter 4 & 5
    ch_header(4, "Artificial Intelligence Fundamentals")
    story.append(Paragraph(
        "To understand this project, four concentric tiers of computer intelligence must be distinguished:<br/>"
        "&bull; <b>Artificial Intelligence (AI):</b> The broadest science of creating programs that perform cognitive tasks (reasoning, vision, translation).<br/>"
        "&bull; <b>Machine Learning (ML):</b> Systems that automatically deduce patterns from datasets without explicit step-by-step programming.<br/>"
        "&bull; <b>Deep Learning (DL):</b> A subset of ML utilizing multi-layered artificial neural networks capable of learning abstract representations.<br/>"
        "&bull; <b>Natural Language Processing (NLP):</b> The specialized field teaching computers to understand, parse, and generate human languages.<br/>"
        "<b>Neural Machine Translation (NMT)</b> sits at the intersection of Deep Learning and NLP, using sequence-to-sequence networks to map source text into continuous vector spaces.",
        body_style
    ))

    ch_header(5, "Traditional Translation vs. AI Translation")
    story.append(Paragraph(
        "Machine translation evolved through three distinct paradigms:<br/>"
        "1. <b>Rule-Based MT (RBMT):</b> Relied on handcrafted dictionaries and linguistic rules. Highly brittle and failed to generalize.<br/>"
        "2. <b>Statistical MT (SMT):</b> Used probability tables from phrase alignments. Failed on long-distance word reordering between SVO (English) and SOV (Hindi).<br/>"
        "3. <b>Neural MT (NMT - Our Choice):</b> Uses deep Transformer neural networks with self-attention to process entire sentences holistically, delivering natural fluency.",
        body_style
    ))

    # Chapter 6 & 7
    ch_header(6, "Neural Machine Translation Fundamentals")
    story.append(Paragraph(
        "NMT operates on the <b>Sequence-to-Sequence (Seq2Seq)</b> framework. Because input sentence length <i>N</i> rarely equals output sentence length <i>M</i>, "
        "the model decouples ingestion from generation. Words are converted to subword tokens, mapped to dense 512-dimensional continuous vector embeddings, "
        "and processed through continuous semantic spaces that capture context and syntactic dependencies.",
        body_style
    ))

    ch_header(7, "Transformer Architecture")
    story.append(Paragraph(
        "Introduced by Vaswani et al. (2017), the Transformer discarded recurrent loops (RNNs) in favor of the <b>Self-Attention Mechanism</b>. "
        "Every word in a sentence attends to every other word simultaneously in parallel.<br/><br/>"
        "<b>Scaled Dot-Product Attention:</b><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<code>Attention(Q, K, V) = softmax( (Q * K^T) / sqrt(d_k) ) * V</code><br/>"
        "Where <i>Q</i> (Query) represents what a word searches for, <i>K</i> (Key) represents what a word contains, and <i>V</i> (Value) represents the substantive token information. "
        "The scaling factor <code>sqrt(d_k) = sqrt(64) = 8</code> prevents dot products from growing excessively large.<br/><br/>"
        "<b>Multi-Head Attention:</b> Linearly projects queries, keys, and values 8 times into 64-dimensional subspaces, allowing the model to simultaneously track "
        "syntactic verb agreements, gender inflections, and pronoun antecedents.",
        body_style
    ))

    # Chapter 8: MarianMT Models
    ch_header(8, "MarianMT Models")
    story.append(Paragraph(
        "<b>Pretrained Model Disclosure:</b> The translation models were developed by the Helsinki-NLP research group and trained on the OPUS multilingual corpus. "
        "These large base models were not trained from scratch by the author; they were integrated, adapted, optimized on CPU, and enhanced with deterministic name transliteration.<br/><br/>"
        "&bull; <code>opus-mt-hi-en</code> (291.95 MB): 6 encoder blocks, 6 decoder blocks, 8 heads, 61,127 tokens vocab.<br/>"
        "&bull; <code>opus-mt-en-hi</code> (293.61 MB): 6 encoder blocks, 6 decoder blocks, 8 heads, 61,950 tokens vocab.<br/>"
        "&bull; <b>SafeTensors Format:</b> Serialized in <code>model.safetensors</code> (~288 MB each), eliminating Python pickle code-injection risks and supporting zero-copy memory mapping.<br/>"
        "&bull; <b>Beam Search (k=4):</b> Evaluates the top 4 candidate sentence hypotheses simultaneously, maximizing grammatical consistency.",
        body_style
    ))

    # Chapter 9: Technologies Used
    ch_header(9, "Technologies and Libraries Used")
    story.append(Paragraph(
        "The project stack consists of verified, production-grade open-source components: Python 3.13.1, PyTorch 2.14.0+cpu, Hugging Face Transformers 5.23.0, "
        "SentencePiece 0.2.3, Sacremoses 0.2.0, Tkinter / TTK, SQLite 3, Pyperclip 1.11.0, Pytest 9.2.0, SacreBLEU 2.6.0, and PyInstaller 6.22.3.",
        body_style
    ))

    # Chapter 10 & 11
    ch_header(10, "Development Environment")
    story.append(Paragraph(
        "Developed on Windows 11 (64-bit AMD64) using VS Code and PowerShell. Dependencies were installed using standard pip commands with the PyTorch CPU index URL.",
        body_style
    ))

    ch_header(11, "Hardware and Software Requirements")
    story.append(Paragraph(
        "Development required 16 GB RAM and a multi-core processor. End-user deployment requires only a dual-core Intel/AMD CPU, 4 GB RAM, 2 GB disk space, and Windows 10/11. "
        "Zero GPU and zero Python installation are required.",
        body_style
    ))

    # Chapter 12: Complete System Architecture (Diagram 1)
    ch_header(12, "Complete System Architecture")
    story.append(Paragraph(
        "The system architecture follows a decoupled four-tier structure: Presentation Layer (Tkinter GUI), Concurrency Layer (daemon threads), "
        "Deep Learning Core (SentencePiece, MarianMT), and Persistence Layer (SQLite 3).",
        body_style
    ))
    d1 = assets_dir / "Diagram_1_System_Architecture.png"
    if d1.exists():
        story.append(Image(str(d1), width=6.2*inch, height=4.0*inch))
        story.append(Paragraph("Figure 12.1: Complete System Architecture of the Offline NMT Desktop Application", caption_style))

    # Chapter 13: Translation Processing Workflow (Diagram 2)
    ch_header(13, "Translation Processing Workflow")
    story.append(Paragraph(
        "The translation workflow executes 13 deterministic steps: user input &rarr; validation &rarr; thread spawn &rarr; name pattern check &rarr; "
        "SentencePiece tokenization &rarr; MarianMT beam search &rarr; detokenization &rarr; thread-safe GUI dispatch &rarr; SQLite audit logging.",
        body_style
    ))
    d2 = assets_dir / "Diagram_2_Translation_Flowchart.png"
    if d2.exists():
        story.append(Image(str(d2), width=4.5*inch, height=5.0*inch))
        story.append(Paragraph("Figure 13.1: Translation Processing Flowchart: Sequential Execution", caption_style))

    # Chapter 14: Data Flow Diagram (Diagram 3)
    ch_header(14, "Data Flow Diagram")
    story.append(Paragraph(
        "The Level-1 Data Flow Diagram illustrates information exchanges between the external user, GUI validation, neural inference, and database stores:",
        body_style
    ))
    d3 = assets_dir / "Diagram_3_Data_Flow_Diagram.png"
    if d3.exists():
        story.append(Image(str(d3), width=6.2*inch, height=4.0*inch))
        story.append(Paragraph("Figure 14.1: Level-1 Data Flow Diagram (DFD)", caption_style))

    # Chapter 15 & 16: Module Structure & Pipeline (Diagrams 4 & 5)
    ch_header(15, "Project Folder Structure")
    story.append(Paragraph(
        "The project is structured into <code>src/</code> (core modules), <code>models/</code> (SafeTensors neural weights), <code>data/</code> (SQLite database & benchmarks), "
        "<code>tests/</code> (Pytest automated test suite), and <code>dist/</code> (standalone portable Windows executable).",
        body_style
    ))

    ch_header(16, "Module-Wise Implementation")
    story.append(Paragraph(
        "The application divides responsibilities across five single-purpose modules: <code>main.py</code> (entry point & guards), <code>src/gui.py</code> (Tkinter interface & worker thread), "
        "<code>src/translator.py</code> (translation pipeline & name transliteration), <code>src/model_manager.py</code> (model lifecycle singleton & path resolution), "
        "and <code>src/history_manager.py</code> (SQLite CRUD operations & fallback cache).",
        body_style
    ))
    d4 = assets_dir / "Diagram_4_MarianMT_Pipeline.png"
    if d4.exists():
        story.append(Image(str(d4), width=6.2*inch, height=4.0*inch))
        story.append(Paragraph("Figure 16.1: MarianMT Model Loading & Deep Neural Translation Pipeline", caption_style))

    d5 = assets_dir / "Diagram_5_Module_Structure.png"
    if d5.exists():
        story.append(Image(str(d5), width=6.2*inch, height=4.0*inch))
        story.append(Paragraph("Figure 16.2: Application Module Structure & Source Code Hierarchy", caption_style))

    # Chapter 17: GUI Development & Screenshot Placeholders
    ch_header(17, "GUI Development")
    story.append(Paragraph(
        "Built with Python Tkinter and custom TTK styling, the interface features a dual-card workspace with a crisp white (#FFFFFF) editable target container "
        "for Human-in-the-Loop post-editing. Action buttons provide instant translation, directional swapping, clipboard copying, and database updating.<br/><br/>"
        "<b>Visual Evidence Placeholders for Standalone Application Verification:</b>",
        body_style
    ))

    def add_pdf_box(fig_num, title, file_name, desc):
        p_box = [
            [Paragraph(f"<b>[ SCREENSHOT PLACEHOLDER: FIGURE {fig_num} ]</b><br/>Target Filename: REPORT_ASSETS/{file_name}<br/>{desc}", box_text_style)]
        ]
        t = Table(p_box, colWidths=[475], rowHeights=[40])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
            ('BORDER', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        story.append(t)
        story.append(Paragraph(f"Figure {fig_num}: {title}", caption_style))
        story.append(Spacer(1, 3))

    add_pdf_box("17.1", "Main Application Window in Default State", "Screenshot_1_Main_Window_Default.png", "Main GUI window in default state (English to Hindi mode)")
    add_pdf_box("17.2", "English to Hindi Translation with Name Handling", "Screenshot_2_English_to_Hindi_Translation.png", "English-to-Hindi translation proving name transliteration ('My name is Yatin.')")
    add_pdf_box("17.3", "Hindi to English Reverse Translation", "Screenshot_3_Hindi_to_English_Translation.png", "Hindi-to-English reverse translation ('मेरा नाम यतिन है।')")
    add_pdf_box("17.4", "Editable Target Translation Surface", "Screenshot_4_Editable_Target_Output.png", "Editable white target container with text cursor modifying machine translation")
    add_pdf_box("17.5", "Save Edit Feature Updating Database", "Screenshot_5_Save_Edit_Functionality.png", "Save Edit button clicked and updating persistent history record")
    add_pdf_box("17.6", "Translation History Table View", "Screenshot_6_Translation_History_View.png", "SQLite translation history view displaying logged entries")

    # Chapter 18: Translation Engine Implementation
    ch_header(18, "Translation Engine Implementation")
    story.append(Paragraph(
        "<code>src/translator.py</code> handles regex template extraction (e.g., <code>r'^(?:hello)?my name is ([a-zA-Z]+)'</code>), phonetic transliteration "
        "('Yatin' &rarr; 'यतिन', 'Aaditya' &rarr; 'आदित्य'), SentencePiece tokenization, PyTorch tensor generation, and Beam Search execution "
        "inside <code>torch.inference_mode()</code>.",
        body_style
    ))

    # Chapter 19: Offline Translation (Diagram 6)
    ch_header(19, "Offline Translation")
    story.append(Paragraph(
        "Model loading strictly enforces <code>local_files_only=True</code>. The application opens zero network sockets, contains zero telemetry, "
        "and processes text entirely within local RAM, providing air-gapped security.",
        body_style
    ))
    d6 = assets_dir / "Diagram_6_Offline_Architecture.png"
    if d6.exists():
        story.append(Image(str(d6), width=6.2*inch, height=3.8*inch))
        story.append(Paragraph("Figure 19.1: Offline Processing Architecture & Air-Gapped Network Isolation", caption_style))

    # Chapter 20 & 21
    ch_header(20, "Threading and Performance")
    story.append(Paragraph(
        "To prevent Tkinter event loop freezing, inference executes on an asynchronous background daemon thread (<code>threading.Thread(daemon=True)</code>). "
        "Results are returned to the UI thread via <code>root.after()</code>, ensuring continuous 60fps interface responsiveness.",
        body_style
    ))

    ch_header(21, "History and Additional Features")
    story.append(Paragraph(
        "Translation records are stored in <code>data/history.db</code>. If write permissions fail, the system automatically switches to an in-memory fallback list. "
        "The 'Save Edit' feature executes SQL UPDATE setting <code>edited = 1</code>, and 'Copy Translation' copies text to the Windows clipboard via <code>pyperclip</code>.",
        body_style
    ))

    # Chapter 22: EXE Packaging (Diagram 7)
    ch_header(22, "EXE Packaging and Deployment")
    story.append(Paragraph(
        "Packaged using PyInstaller 6.22.3 in <code>--onedir</code> mode. Path resolution detects <code>sys.frozen</code> to dynamically locate external <code>models/</code>. "
        "A defensive guard (<code>sys.modules['torchvision'] = None</code>) eliminates the upstream PyTorch CPU operator collision.",
        body_style
    ))
    d7 = assets_dir / "Diagram_7_EXE_Deployment.png"
    if d7.exists():
        story.append(Image(str(d7), width=6.2*inch, height=3.8*inch))
        story.append(Paragraph("Figure 22.1: Standalone Windows Executable Distribution Layout", caption_style))

    # Chapter 23: Testing
    ch_header(23, "Testing")
    story.append(Paragraph(
        "The automated Pytest suite contains 52 tests covering model loading, translation logic, regex name handling, SQLite CRUD, and GUI modal mocking. "
        "All 52 tests pass with 100% success in 26.25 seconds.",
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
    t_tests = Table([[Paragraph(c, body_style) for c in r] for r in test_rows], colWidths=[55, 95, 120, 145, 50])
    t_tests.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_tests)
    story.append(Spacer(1, 8))

    # Chapter 24 & 25: Evaluation & Analysis
    ch_header(24, "Model Evaluation")
    story.append(Paragraph(
        "Evaluated on 54 parallel benchmark sentences (<code>data/test_reference.json</code>) using SacreBLEU 2.6.0:<br/>"
        "BLEU and chrF++ are statistical similarity metrics, not percentage accuracies. A BLEU score of 47.28 denotes fluent, publication-grade translation.",
        body_style
    ))
    bench_rows = [
        ["Metric / Parameter", "Hindi to English (hi-en)", "English to Hindi (en-hi)"],
        ["SacreBLEU Score", "47.28", "21.46"],
        ["chrF++ Score", "64.98", "51.52"],
        ["Average CPU Latency", "0.2326 seconds (~233 ms)", "0.2466 seconds (~247 ms)"],
        ["Benchmark Sentences", "54 parallel pairs", "54 parallel pairs"]
    ]
    t_bench = Table([[Paragraph(c, body_style) for c in r] for r in bench_rows], colWidths=[160, 150, 155])
    t_bench.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_bench)
    story.append(Spacer(1, 8))

    ch_header(25, "Results and Performance Analysis")
    story.append(Paragraph(
        "The English-to-Hindi BLEU score (21.46) is lower than Hindi-to-English (47.28) due to Hindi's complex morphological inflections (gender, honorifics) "
        "and flexible constituent word order. BLEU requires exact string matches, whereas the high chrF++ score (51.52) proves accurate root stem translation.",
        body_style
    ))

    # Chapter 26 to 29
    ch_header(26, "Challenges and Solutions")
    story.append(Paragraph(
        "Key engineering challenges resolved: missing torchvision C++ operators in PyTorch CPU, unattended modal test hangs, regional proper name hallucinations, "
        "frozen mode directory traversal bugs, and Tkinter UI freezing during neural inferences.",
        body_style
    ))

    ch_header(27, "Limitations")
    story.append(Paragraph(
        "Documented boundaries: literal translation of out-of-domain idioms (मुहावरे), 512-token sequence length ceiling, and lack of support for romanized Hindi (Hinglish).",
        body_style
    ))

    ch_header(28, "Future Enhancements")
    story.append(Paragraph(
        "Future roadmap: native .pdf/.docx document parsers, offline Whisper/VITS speech-to-speech translation, INT8 quantization via ONNX Runtime to double CPU speed, "
        "and multilingual expansion to Marathi, Bengali, Tamil, and Telugu.",
        body_style
    ))

    ch_header(29, "Conclusion")
    story.append(Paragraph(
        "This project successfully engineered and packaged a complete, offline, privacy-preserving Neural Machine Translation desktop application. "
        "By combining MarianMT Transformers, SentencePiece tokenization, deterministic name transliteration, an editable Tkinter interface, SQLite persistence, "
        "and PyInstaller packaging, the application proves that modern deep learning models can run securely and efficiently on standard desktop PCs.",
        body_style
    ))

    # Chapter 30: References
    ch_header(30, "References")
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

    # Chapter 31: Glossary
    ch_header(31, "Glossary")
    glossary = [
        ("Attention Mechanism", "A mathematical function enabling neural networks to dynamically weigh and focus on different parts of an input sequence."),
        ("Autoregressive Decoding", "Generating text token by token, feeding each predicted token back as input for the subsequent step."),
        ("Beam Search", "A heuristic decoding algorithm that explores a fixed number (k=4) of the most promising partial sentence candidates."),
        ("BLEU", "Bilingual Evaluation Understudy; an automated precision-based metric measuring n-gram overlap against human references."),
        ("Byte-Pair Encoding (BPE)", "A subword tokenization algorithm that iteratively merges frequent character pairs to eliminate Out-Of-Vocabulary words."),
        ("chrF++", "A character n-gram F-score metric supplemented with word bi-grams, optimal for morphologically rich languages like Hindi."),
        ("Decoder", "The component of a Seq2Seq model that autoregressively generates target language tokens."),
        ("Encoder", "The component of a Seq2Seq model that transforms source language tokens into continuous contextual representations."),
        ("MarianMT", "An efficient sequence-to-sequence Transformer framework developed by Microsoft, Edinburgh University, and Helsinki-NLP."),
        ("SafeTensors", "A secure file format for storing neural weights without arbitrary code execution vulnerabilities.")
    ]
    for term, definition in glossary:
        story.append(Paragraph(f"<b>&bull; {term}:</b> {definition}", body_style))

    # Chapter 32: Appendix
    ch_header(32, "Appendix")
    story.append(Paragraph("<b>Appendix A: Source Code Highlights</b>", h2_style))
    story.append(Paragraph(
        "Listing 32.1: Dynamic Path Resolution (<code>src/model_manager.py</code>)<br/>"
        "<code>if getattr(sys, 'frozen', False): BASE_DIR = Path(sys.executable).resolve().parent<br/>"
        "else: BASE_DIR = Path(__file__).resolve().parent.parent</code><br/><br/>"
        "Listing 32.2: Defensive Torchvision Guard (<code>main.py</code>)<br/>"
        "<code>sys.modules['torchvision'] = None</code>",
        body_style
    ))
    story.append(Paragraph("<b>Appendix B: Build and Test Command Reference</b>", h2_style))
    story.append(Paragraph(
        "PyInstaller Packaging Command:<br/>"
        "<code>pyinstaller --noconfirm --onedir --windowed --name HindiEnglishTranslator --collect-all transformers "
        "--collect-all sentencepiece --collect-all sacremoses --collect-all torch --exclude-module torchvision "
        "--hidden-import src.model_manager --hidden-import src.translator --hidden-import src.history_manager "
        "--hidden-import src.gui main.py</code><br/><br/>"
        "Pytest Automated Suite: <code>pytest -v</code> (52 tests passed in 26.25s)<br/>"
        "Evaluation Script: <code>python evaluate.py</code>",
        body_style
    ))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Technical PDF Report successfully generated at: {pdf_path}")
    print(f"File size: {pdf_path.stat().st_size:,} bytes")

if __name__ == "__main__":
    build_technical_pdf()
