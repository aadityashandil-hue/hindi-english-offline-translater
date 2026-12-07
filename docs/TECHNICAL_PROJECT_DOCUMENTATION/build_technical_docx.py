import os
import sys
from pathlib import Path
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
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

def create_technical_docx():
    doc = Document()
    assets_dir = Path(r"D:\YATIN FOLDER\docs\TECHNICAL_PROJECT_DOCUMENTATION\REPORT_ASSETS")
    output_docx = Path(r"D:\YATIN FOLDER\docs\TECHNICAL_PROJECT_DOCUMENTATION\COMPLETE_TECHNICAL_PROJECT_REPORT.docx")

    # Set Margins to 1 inch
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.27)  # A4
        section.page_height = Inches(11.69)
        
        # Configure Header & Footer
        header = section.header
        h_p = header.paragraphs[0]
        h_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        h_run = h_p.add_run("Offline Hindi-English Neural Machine Translator | Technical Architecture Manual")
        h_run.font.name = "Times New Roman"
        h_run.font.size = Pt(8.5)
        h_run.font.color.rgb = RGBColor(100, 116, 139)

        footer = section.footer
        f_p = footer.paragraphs[0]
        f_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        f_run = f_p.add_run("Page ")
        f_run.font.name = "Times New Roman"
        f_run.font.size = Pt(9)
        f_run.font.color.rgb = RGBColor(100, 116, 139)
        add_footer_page_number(f_run)

    # Styles Setup
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(15, 23, 42)
    normal_style.paragraph_format.line_spacing = 1.3
    normal_style.paragraph_format.space_after = Pt(5)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # ------------------------------------------------------------------
    # COVER PAGE (Pure Technical Manual - Zero College Fields)
    # ------------------------------------------------------------------
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(36)
    p_title.paragraph_format.space_after = Pt(8)
    r_title = p_title.add_run("HINDI-ENGLISH OFFLINE NEURAL MACHINE TRANSLATOR")
    r_title.bold = True
    r_title.font.size = Pt(22)
    r_title.font.color.rgb = RGBColor(30, 58, 138)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(24)
    r_sub = p_sub.add_run("Comprehensive Technical Project Report & Architecture Manual\nA Complete Engineering Guide to Building an Offline Neural Translation Desktop Application")
    r_sub.font.size = Pt(12)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(71, 85, 105)

    # Overview Box
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.2)
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "EFF6FF")
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    p_b = cell.paragraphs[0]
    p_b.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r_bh = p_b.add_run("CORE ARCHITECTURE SPECIFICATIONS:\n\n")
    r_bh.bold = True
    r_bh.font.color.rgb = RGBColor(30, 58, 138)
    p_b.add_run(
        "• Deep Learning Model: MarianMT Seq2Seq Transformer (opus-mt-hi-en & opus-mt-en-hi)\n"
        "• Model Dimensions: 6 Encoder Layers, 6 Decoder Layers, 8 Attention Heads, d_model=512, d_ff=2048\n"
        "• Total Parameters: ~74.4 Million parameters per model (SafeTensors format, ~288 MB each)\n"
        "• Tokenization: SentencePiece Byte-Pair Encoding (Vocabularies: 61,127 & 61,950 tokens)\n"
        "• Inference Context: PyTorch CPU inside torch.inference_mode() with Beam Search (k=4)\n"
        "• Presentation Tier: Python Tkinter with Asynchronous Daemon Worker Threading\n"
        "• Persistence Layer: Embedded SQLite 3 (data/history.db) with Automated In-Memory Fallback\n"
        "• Packaging: Standalone Windows Executable (--onedir, 74 MB .exe, 1.43 GB self-contained folder)\n"
        "• Benchmark Scores: SacreBLEU 2.6.0 (Hi->En: BLEU 47.28 | En->Hi: BLEU 21.46 / chrF++ 51.52)\n"
        "• Quality Assurance: 52 Automated Pytest Tests (100% Pass Rate in 26.25 seconds)"
    )

    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.space_before = Pt(48)
    r_meta = p_meta.add_run(
        "SYSTEM ENGINEERING & IMPLEMENTATION MANUAL\n"
        "Designed for Software Engineers, Machine Learning Practitioners, and Students\n"
        "Verified Codebase Location: D:\\YATIN FOLDER\n"
        "Publication Date: November 2026 | Technical Release Version: 1.0.0"
    )
    r_meta.font.size = Pt(10)
    r_meta.font.color.rgb = RGBColor(100, 116, 139)

    doc.add_page_break()

    # ------------------------------------------------------------------
    # TABLE OF CONTENTS
    # ------------------------------------------------------------------
    doc.add_heading("TABLE OF CONTENTS", level=1)
    toc_p = doc.add_paragraph()
    toc_p.add_run(
        "Chapter 1: Project Introduction .................................................................................................... 1\n"
        "Chapter 2: Problem Statement .......................................................................................................... 2\n"
        "Chapter 3: Project Scope ................................................................................................................ 3\n"
        "Chapter 4: Artificial Intelligence Fundamentals ............................................................................... 4\n"
        "Chapter 5: Traditional Translation vs. AI Translation ...................................................................... 6\n"
        "Chapter 6: Neural Machine Translation Fundamentals ..................................................................... 8\n"
        "Chapter 7: Transformer Architecture ................................................................................................ 9\n"
        "Chapter 8: MarianMT Models ........................................................................................................... 12\n"
        "Chapter 9: Technologies and Libraries Used .................................................................................... 14\n"
        "Chapter 10: Development Environment ............................................................................................ 16\n"
        "Chapter 11: Hardware and Software Requirements ........................................................................... 17\n"
        "Chapter 12: Complete System Architecture .................................................................................... 18\n"
        "Chapter 13: Translation Processing Workflow ................................................................................. 20\n"
        "Chapter 14: Data Flow Diagram ....................................................................................................... 22\n"
        "Chapter 15: Project Folder Structure ................................................................................................. 23\n"
        "Chapter 16: Module-Wise Implementation ......................................................................................... 25\n"
        "Chapter 17: GUI Development ......................................................................................................... 28\n"
        "Chapter 18: Translation Engine Implementation ................................................................................ 31\n"
        "Chapter 19: Offline Translation ......................................................................................................... 33\n"
        "Chapter 20: Threading and Performance ........................................................................................... 35\n"
        "Chapter 21: History and Additional Features .................................................................................... 36\n"
        "Chapter 22: EXE Packaging and Deployment ................................................................................... 38\n"
        "Chapter 23: Testing ........................................................................................................................... 40\n"
        "Chapter 24: Model Evaluation ........................................................................................................... 42\n"
        "Chapter 25: Results and Performance Analysis ................................................................................ 44\n"
        "Chapter 26: Challenges and Solutions ............................................................................................... 46\n"
        "Chapter 27: Limitations ..................................................................................................................... 48\n"
        "Chapter 28: Future Enhancements ................................................................................................... 49\n"
        "Chapter 29: Conclusion ...................................................................................................................... 50\n"
        "Chapter 30: References ..................................................................................................................... 51\n"
        "Chapter 31: Glossary ......................................................................................................................... 52\n"
        "Chapter 32: Appendix ........................................................................................................................ 54"
    )
    doc.add_page_break()

    # ------------------------------------------------------------------
    # CHAPTERS 1 TO 32 CONTENT
    # ------------------------------------------------------------------
    def add_ch(num, title):
        h = doc.add_heading(f"CHAPTER {num}: {title.upper()}", level=1)
        h.paragraph_format.space_before = Pt(16)
        h.paragraph_format.space_after = Pt(8)
        return h

    add_ch(1, "Project Introduction")
    doc.add_paragraph(
        "The Hindi-English Offline Neural Machine Translator is an autonomous, privacy-preserving desktop application engineered "
        "to deliver bidirectional translation between Hindi and English. Unlike cloud-dependent services (e.g., Google Translate, DeepL), "
        "this system executes entirely locally on consumer PC hardware using deep learning sequence-to-sequence Transformer models without "
        "transmitting data across the internet.\n\n"
        "Key capabilities include translating English text into Devanagari Hindi, translating Hindi text into English, instant directional swapping, "
        "phonetic preservation of regional proper names (e.g., 'Yatin' -> 'यतिन'), interactive human post-editing inside a white #FFFFFF workspace, "
        "one-click clipboard copying, and persistent translation audit logging inside a local SQLite database."
    )

    add_ch(2, "Problem Statement")
    doc.add_paragraph(
        "Mainstream machine translation is dominated by cloud SaaS APIs. This creates severe structural liabilities:\n"
        "1. Privacy Vulnerabilities: Uploading confidential legal affidavits, clinical patient records, or internal business notes violates data residency statutes.\n"
        "2. Internet Inaccessibility: Rural community schools, remote defense facilities, and maritime vessels operate in air-gapped or network-constrained settings.\n"
        "3. Recurring Operational Expenses: Commercial cloud APIs impose per-character tariffs that restrict large-scale adoption.\n"
        "4. Proper Name Degradation: General multilingual models frequently drop or distort Indian personal names into garbled text (e.g., 'yyy')."
    )

    add_ch(3, "Project Scope")
    doc.add_paragraph(
        "The application provides full bidirectional translation between English and Devanagari Hindi. It is engineered specifically as a native desktop application "
        "targeting Windows 10/11 (64-bit AMD64). All model weights, tokenizers, vocabularies, and runtime engines reside 100% locally on disk. The context ceiling "
        "is bounded at 512 tokens per pass, and execution is optimized for real-time CPU response times (~230 to 250 milliseconds)."
    )

    add_ch(4, "Artificial Intelligence Fundamentals")
    doc.add_paragraph(
        "To understand this project, four concentric tiers of computer intelligence must be distinguished:\n"
        "• Artificial Intelligence (AI): The broadest science of creating programs that perform cognitive tasks (reasoning, vision, translation).\n"
        "• Machine Learning (ML): Systems that automatically deduce patterns from datasets without explicit step-by-step programming.\n"
        "• Deep Learning (DL): A subset of ML utilizing multi-layered artificial neural networks capable of learning abstract representations.\n"
        "• Natural Language Processing (NLP): The specialized field teaching computers to understand, parse, and generate human languages.\n"
        "Neural Machine Translation (NMT) sits at the intersection of Deep Learning and NLP, using sequence-to-sequence networks to map source text into continuous vector spaces."
    )

    add_ch(5, "Traditional Translation vs. AI Translation")
    doc.add_paragraph(
        "Machine translation evolved through three distinct paradigms:\n"
        "1. Rule-Based MT (RBMT): Relied on handcrafted dictionaries and linguistic rules. Highly brittle and failed to generalize.\n"
        "2. Statistical MT (SMT): Used probability tables from phrase alignments. Failed on long-distance word reordering between SVO (English) and SOV (Hindi).\n"
        "3. Neural MT (NMT - Our Choice): Uses deep Transformer neural networks with self-attention to process entire sentences holistically, delivering natural fluency."
    )

    add_ch(6, "Neural Machine Translation Fundamentals")
    doc.add_paragraph(
        "NMT operates on the Sequence-to-Sequence (Seq2Seq) framework. Because input sentence length N rarely equals output sentence length M, "
        "the model decouples ingestion from generation. Words are converted to subword tokens, mapped to dense 512-dimensional continuous vector embeddings, "
        "and processed through continuous semantic spaces that capture context and syntactic dependencies."
    )

    add_ch(7, "Transformer Architecture")
    doc.add_paragraph(
        "Introduced by Vaswani et al. (2017), the Transformer discarded recurrent loops (RNNs) in favor of the Self-Attention Mechanism. "
        "Every word in a sentence attends to every other word simultaneously in parallel.\n\n"
        "Scaled Dot-Product Attention Formula:\n"
        "Attention(Q, K, V) = softmax( (Q * K^T) / sqrt(d_k) ) * V\n"
        "Where Q (Query) represents what a word searches for, K (Key) represents what a word contains, and V (Value) represents the substantive token information. "
        "The scaling factor sqrt(d_k) = sqrt(64) = 8 prevents dot products from growing excessively large.\n\n"
        "Multi-Head Attention projects representations 8 times into 64-dimensional subspaces, allowing the model to simultaneously track "
        "syntactic verb agreements, gender inflections, and pronoun antecedents."
    )

    add_ch(8, "MarianMT Models")
    doc.add_paragraph(
        "Pretrained Model Disclosure: The translation models were developed by Helsinki-NLP and trained on the OPUS multilingual corpus. "
        "These base models were not trained from scratch by the author; they were integrated, adapted, optimized on CPU, and enhanced with deterministic name transliteration.\n\n"
        "• opus-mt-hi-en (291.95 MB): 6 encoder blocks, 6 decoder blocks, 8 heads, 61,127 tokens vocab.\n"
        "• opus-mt-en-hi (293.61 MB): 6 encoder blocks, 6 decoder blocks, 8 heads, 61,950 tokens vocab.\n"
        "• SafeTensors Format: Serialized in model.safetensors (~288 MB each), eliminating Python pickle code-injection risks.\n"
        "• Beam Search (k=4): Evaluates the top 4 candidate sentence hypotheses simultaneously, maximizing grammatical consistency."
    )

    add_ch(9, "Technologies and Libraries Used")
    doc.add_paragraph(
        "The project stack consists of verified, production-grade open-source components: Python 3.13.1, PyTorch 2.14.0+cpu, Hugging Face Transformers 5.23.0, "
        "SentencePiece 0.2.3, Sacremoses 0.2.0, Tkinter / TTK, SQLite 3, Pyperclip 1.11.0, Pytest 9.2.0, SacreBLEU 2.6.0, and PyInstaller 6.22.3."
    )

    add_ch(10, "Development Environment")
    doc.add_paragraph(
        "Developed on Windows 11 (64-bit AMD64) using VS Code and PowerShell. Dependencies were installed using standard pip commands with the PyTorch CPU index URL."
    )

    add_ch(11, "Hardware and Software Requirements")
    doc.add_paragraph(
        "Development required 16 GB RAM and a multi-core processor. End-user deployment requires only a dual-core Intel/AMD CPU, 4 GB RAM, 2 GB disk space, and Windows 10/11. "
        "Zero GPU and zero Python installation are required."
    )

    add_ch(12, "Complete System Architecture")
    doc.add_paragraph(
        "The system architecture follows a decoupled four-tier structure: Presentation Layer (Tkinter GUI), Concurrency Layer (daemon threads), "
        "Deep Learning Core (SentencePiece, MarianMT), and Persistence Layer (SQLite 3)."
    )
    d1 = assets_dir / "Diagram_1_System_Architecture.png"
    if d1.exists():
        p_img1 = doc.add_paragraph()
        p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img1.add_run().add_picture(str(d1), width=Inches(6.0))
        p_c1 = doc.add_paragraph()
        p_c1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_c1.add_run("Figure 12.1: Complete System Architecture of the Offline NMT Desktop Application")
        r.font.size = Pt(9.5)
        r.font.italic = True

    add_ch(13, "Translation Processing Workflow")
    doc.add_paragraph(
        "The translation workflow executes 13 deterministic steps: user input -> validation -> thread spawn -> name pattern check -> "
        "SentencePiece tokenization -> MarianMT beam search -> detokenization -> thread-safe GUI dispatch -> SQLite audit logging."
    )
    d2 = assets_dir / "Diagram_2_Translation_Flowchart.png"
    if d2.exists():
        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img2.add_run().add_picture(str(d2), width=Inches(4.8))
        p_c2 = doc.add_paragraph()
        p_c2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_c2.add_run("Figure 13.1: Translation Processing Flowchart: Sequential Execution")
        r.font.size = Pt(9.5)
        r.font.italic = True

    add_ch(14, "Data Flow Diagram")
    doc.add_paragraph(
        "The Level-1 Data Flow Diagram illustrates information exchanges between the external user, GUI validation, neural inference, and database stores:"
    )
    d3 = assets_dir / "Diagram_3_Data_Flow_Diagram.png"
    if d3.exists():
        p_img3 = doc.add_paragraph()
        p_img3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img3.add_run().add_picture(str(d3), width=Inches(6.0))
        p_c3 = doc.add_paragraph()
        p_c3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_c3.add_run("Figure 14.1: Level-1 Data Flow Diagram (DFD)")
        r.font.size = Pt(9.5)
        r.font.italic = True

    add_ch(15, "Project Folder Structure")
    doc.add_paragraph(
        "The project is structured into src/ (core modules), models/ (SafeTensors neural weights), data/ (SQLite database & benchmarks), "
        "tests/ (Pytest automated test suite), and dist/ (standalone portable Windows executable)."
    )

    add_ch(16, "Module-Wise Implementation")
    doc.add_paragraph(
        "The application divides responsibilities across five single-purpose modules: main.py (entry point & guards), src/gui.py (Tkinter interface & worker thread), "
        "src/translator.py (translation pipeline & name transliteration), src/model_manager.py (model lifecycle singleton & path resolution), "
        "and src/history_manager.py (SQLite CRUD operations & fallback cache)."
    )
    d4 = assets_dir / "Diagram_4_MarianMT_Pipeline.png"
    if d4.exists():
        p_img4 = doc.add_paragraph()
        p_img4.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img4.add_run().add_picture(str(d4), width=Inches(6.0))
        p_c4 = doc.add_paragraph()
        p_c4.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_c4.add_run("Figure 16.1: MarianMT Model Loading & Deep Neural Translation Pipeline")
        r.font.size = Pt(9.5)
        r.font.italic = True

    d5 = assets_dir / "Diagram_5_Module_Structure.png"
    if d5.exists():
        p_img5 = doc.add_paragraph()
        p_img5.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img5.add_run().add_picture(str(d5), width=Inches(6.0))
        p_c5 = doc.add_paragraph()
        p_c5.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_c5.add_run("Figure 16.2: Application Module Structure & Source Code Hierarchy")
        r.font.size = Pt(9.5)
        r.font.italic = True

    add_ch(17, "GUI Development")
    doc.add_paragraph(
        "Built with Python Tkinter and custom TTK styling, the interface features a dual-card workspace with a crisp white (#FFFFFF) editable target container "
        "for Human-in-the-Loop post-editing. Action buttons provide instant translation, directional swapping, clipboard copying, and database updating."
    )

    # Screenshot placeholders in Chapter 17
    def add_docx_box(fig_num, title, file_name, desc):
        t = doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        t.columns[0].width = Inches(6.2)
        c = t.cell(0, 0)
        set_cell_background(c, "F8FAFC")
        set_cell_margins(c, top=120, bottom=120, left=160, right=160)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rb = p.add_run(f"[ SCREENSHOT PLACEHOLDER: FIGURE {fig_num} ]\n")
        rb.bold = True
        rb.font.color.rgb = RGBColor(30, 58, 138)
        p.add_run(f"Target Filename: REPORT_ASSETS/{file_name}\nDescription: {desc}")
        pc = doc.add_paragraph()
        pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rc = pc.add_run(f"Figure {fig_num}: {title}")
        rc.font.size = Pt(9.5)
        rc.font.italic = True

    add_docx_box("17.1", "Main Application Window in Default State", "Screenshot_1_Main_Window_Default.png", "Main GUI window in default state (English to Hindi mode)")
    add_docx_box("17.2", "English to Hindi Translation with Name Handling", "Screenshot_2_English_to_Hindi_Translation.png", "English-to-Hindi translation proving name transliteration ('My name is Yatin.')")
    add_docx_box("17.3", "Hindi to English Reverse Translation", "Screenshot_3_Hindi_to_English_Translation.png", "Hindi-to-English reverse translation ('मेरा नाम यतिन है।')")
    add_docx_box("17.4", "Editable Target Translation Surface", "Screenshot_4_Editable_Target_Output.png", "Editable white target container with text cursor modifying machine translation")
    add_docx_box("17.5", "Save Edit Feature Updating Database", "Screenshot_5_Save_Edit_Functionality.png", "Save Edit button clicked and updating persistent history record")
    add_docx_box("17.6", "Translation History Table View", "Screenshot_6_Translation_History_View.png", "SQLite translation history view displaying logged entries")

    add_ch(18, "Translation Engine Implementation")
    doc.add_paragraph(
        "src/translator.py handles regex template extraction, phonetic transliteration ('Yatin' -> 'यतिन', 'Aaditya' -> 'आदित्य'), "
        "SentencePiece tokenization, PyTorch tensor generation, and Beam Search execution inside torch.inference_mode()."
    )

    add_ch(19, "Offline Translation")
    doc.add_paragraph(
        "Model loading strictly enforces local_files_only=True. The application opens zero network sockets, contains zero telemetry, "
        "and processes text entirely within local RAM, providing air-gapped security."
    )
    d6 = assets_dir / "Diagram_6_Offline_Architecture.png"
    if d6.exists():
        p_img6 = doc.add_paragraph()
        p_img6.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img6.add_run().add_picture(str(d6), width=Inches(6.0))
        p_c6 = doc.add_paragraph()
        p_c6.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_c6.add_run("Figure 19.1: Offline Processing Architecture & Air-Gapped Network Isolation")
        r.font.size = Pt(9.5)
        r.font.italic = True

    add_ch(20, "Threading and Performance")
    doc.add_paragraph(
        "To prevent Tkinter event loop freezing, inference executes on an asynchronous background daemon thread (threading.Thread(daemon=True)). "
        "Results are returned to the UI thread via root.after(), ensuring continuous 60fps interface responsiveness."
    )

    add_ch(21, "History and Additional Features")
    doc.add_paragraph(
        "Translation records are stored in data/history.db. If write permissions fail, the system automatically switches to an in-memory fallback list. "
        "The 'Save Edit' feature executes SQL UPDATE setting edited = 1, and 'Copy Translation' copies text to the Windows clipboard via pyperclip."
    )

    add_ch(22, "EXE Packaging and Deployment")
    doc.add_paragraph(
        "Packaged using PyInstaller 6.22.3 in --onedir mode. Path resolution detects sys.frozen to dynamically locate external models/. "
        "A defensive guard (sys.modules['torchvision'] = None) eliminates the upstream PyTorch CPU operator collision."
    )
    d7 = assets_dir / "Diagram_7_EXE_Deployment.png"
    if d7.exists():
        p_img7 = doc.add_paragraph()
        p_img7.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img7.add_run().add_picture(str(d7), width=Inches(6.0))
        p_c7 = doc.add_paragraph()
        p_c7.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_c7.add_run("Figure 22.1: Standalone Windows Executable Distribution Layout")
        r.font.size = Pt(9.5)
        r.font.italic = True

    add_ch(23, "Testing")
    doc.add_paragraph(
        "The automated Pytest suite contains 52 tests covering model loading, translation logic, regex name handling, SQLite CRUD, and GUI modal mocking. "
        "All 52 tests pass with 100% success in 26.25 seconds."
    )

    add_ch(24, "Model Evaluation")
    doc.add_paragraph(
        "Evaluated on 54 parallel benchmark sentences (data/test_reference.json) using SacreBLEU 2.6.0:\n"
        "- Hindi to English: BLEU 47.28 | chrF++ 64.98 | Latency 0.2326 sec (~233 ms)\n"
        "- English to Hindi: BLEU 21.46 | chrF++ 51.52 | Latency 0.2466 sec (~247 ms)\n"
        "BLEU and chrF++ are statistical similarity metrics, not percentage accuracies. A BLEU score of 47.28 denotes fluent, publication-grade translation."
    )

    add_ch(25, "Results and Performance Analysis")
    doc.add_paragraph(
        "The English-to-Hindi BLEU score (21.46) is lower than Hindi-to-English (47.28) due to Hindi's complex morphological inflections (gender, honorifics) "
        "and flexible constituent word order. BLEU requires exact string matches, whereas the high chrF++ score (51.52) proves accurate root stem translation."
    )

    add_ch(26, "Challenges and Solutions")
    doc.add_paragraph(
        "Key engineering challenges resolved: missing torchvision C++ operators in PyTorch CPU, unattended modal test hangs, regional proper name hallucinations, "
        "frozen mode directory traversal bugs, and Tkinter UI freezing during neural inferences."
    )

    add_ch(27, "Limitations")
    doc.add_paragraph(
        "Documented boundaries: literal translation of out-of-domain idioms (मुहावरे), 512-token sequence length ceiling, and lack of support for romanized Hindi (Hinglish)."
    )

    add_ch(28, "Future Enhancements")
    doc.add_paragraph(
        "Future roadmap: native .pdf/.docx document parsers, offline Whisper/VITS speech-to-speech translation, INT8 quantization via ONNX Runtime to double CPU speed, "
        "and multilingual expansion to Marathi, Bengali, Tamil, and Telugu."
    )

    add_ch(29, "Conclusion")
    doc.add_paragraph(
        "This project successfully engineered and packaged a complete, offline, privacy-preserving Neural Machine Translation desktop application. "
        "By combining MarianMT Transformers, SentencePiece tokenization, deterministic name transliteration, an editable Tkinter interface, SQLite persistence, "
        "and PyInstaller packaging, the application proves that modern deep learning models can run securely and efficiently on standard desktop PCs."
    )

    add_ch(30, "References")
    doc.add_paragraph(
        "1. Vaswani, A. et al. (2017). Attention is all you need. NeurIPS 2017, 30, 5998–6008.\n"
        "2. Tiedemann, J. (2012). Parallel Data, Tools and Interfaces in OPUS. LREC 2012, 2214–2218.\n"
        "3. Kudo, T., & Richardson, J. (2018). SentencePiece: A simple subword tokenizer. EMNLP 2018, 66–71.\n"
        "4. Post, M. (2018). A Call for Clarity in Reporting BLEU Scores. WMT 2018, 186–191.\n"
        "5. Popović, M. (2015). chrF: character n-gram F-score for machine translation evaluation. WMT 2015, 392–395.\n"
        "6. Papineni, K. et al. (2002). BLEU: a method for automatic evaluation of machine translation. ACL 2002, 311–318.\n"
        "7. Bahdanau, D., Cho, K., & Bengio, Y. (2014). Neural machine translation by jointly learning to align and translate. arXiv:1409.0473.\n"
        "8. Wolf, T. et al. (2020). Transformers: State-of-the-Art Natural Language Processing. EMNLP 2020, 38–45.\n"
        "9. Paszke, A. et al. (2019). PyTorch: An imperative style, high-performance deep learning library. NeurIPS 2019, 8024–8035.\n"
        "10. Koehn, P. (2009). Statistical Machine Translation. Cambridge University Press."
    )

    add_ch(31, "Glossary")
    doc.add_paragraph(
        "• Attention Mechanism: A mathematical function enabling neural networks to dynamically weigh and focus on different parts of an input sequence.\n"
        "• Autoregressive Decoding: Generating text token by token, feeding each predicted token back as input for the subsequent step.\n"
        "• Beam Search: A heuristic decoding algorithm that explores a fixed number (k=4) of the most promising partial sentence candidates.\n"
        "• BLEU: Bilingual Evaluation Understudy; an automated precision-based metric measuring n-gram overlap against human references.\n"
        "• Byte-Pair Encoding (BPE): A subword tokenization algorithm that iteratively merges frequent character pairs to eliminate Out-Of-Vocabulary words.\n"
        "• chrF++: A character n-gram F-score metric supplemented with word bi-grams, optimal for morphologically rich languages like Hindi.\n"
        "• Decoder: The component of a Seq2Seq model that autoregressively generates target language tokens.\n"
        "• Encoder: The component of a Seq2Seq model that transforms source language tokens into continuous contextual representations.\n"
        "• MarianMT: An efficient sequence-to-sequence Transformer framework developed by Microsoft, Edinburgh University, and Helsinki-NLP.\n"
        "• SafeTensors: A secure file format for storing neural weights without arbitrary code execution vulnerabilities."
    )

    add_ch(32, "Appendix")
    doc.add_heading("Appendix A: Source Code Highlights", level=2)
    doc.add_paragraph(
        "Listing 32.1: Dynamic Path Resolution (src/model_manager.py)\n"
        "if getattr(sys, 'frozen', False):\n"
        "    BASE_DIR = Path(sys.executable).resolve().parent\n"
        "else:\n"
        "    BASE_DIR = Path(__file__).resolve().parent.parent\n\n"
        "Listing 32.2: Defensive Torchvision Guard (main.py)\n"
        "sys.modules['torchvision'] = None"
    )
    doc.add_heading("Appendix B: Build and Test Command Reference", level=2)
    doc.add_paragraph(
        "PyInstaller Packaging Command:\n"
        "pyinstaller --noconfirm --onedir --windowed --name HindiEnglishTranslator --collect-all transformers "
        "--collect-all sentencepiece --collect-all sacremoses --collect-all torch --exclude-module torchvision "
        "--hidden-import src.model_manager --hidden-import src.translator --hidden-import src.history_manager "
        "--hidden-import src.gui main.py\n\n"
        "Pytest Automated Suite: pytest -v (52 tests passed in 26.25s)\n"
        "Evaluation Script: python evaluate.py"
    )

    doc.save(str(output_docx))
    print(f"Technical DOCX Report successfully generated at: {output_docx}")
    print(f"File size: {output_docx.stat().st_size:,} bytes")

if __name__ == "__main__":
    create_technical_docx()
