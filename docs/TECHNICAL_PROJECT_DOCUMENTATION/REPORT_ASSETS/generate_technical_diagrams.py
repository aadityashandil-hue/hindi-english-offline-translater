import os
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches

assets_dir = Path(r"D:\YATIN FOLDER\docs\TECHNICAL_PROJECT_DOCUMENTATION\REPORT_ASSETS")
assets_dir.mkdir(parents=True, exist_ok=True)
print(f"Technical report assets directory ready: {assets_dir}")

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 9.5

# ==============================================================================
# DIAGRAM 1: Complete System Architecture
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

ax.text(5, 6.6, 'Complete System Architecture: Offline NMT Desktop System', 
        ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

# Layer 1: Presentation Layer
ax.add_patch(patches.FancyBboxPatch((0.5, 5.0), 9.0, 1.2, boxstyle='round,pad=0.1', 
                                    facecolor='#EFF6FF', edgecolor='#2563EB', linewidth=1.5))
ax.text(0.7, 5.9, 'PRESENTATION LAYER (Python Tkinter & TTK Desktop GUI)', fontsize=10.5, fontweight='bold', color='#1D4ED8')
ax.text(5.0, 5.4, 'Source Text Input Container  |  Editable Target Container (#FFFFFF)  |  Control Action Buttons\nPersistent SQLite History Treeview Panel  |  Direction Indicator & Live Status Bar', 
        ha='center', va='center', fontsize=8.5, color='#1E293B')

ax.annotate('', xy=(5, 4.4), xytext=(5, 5.0), arrowprops=dict(arrowstyle='->', lw=2, color='#2563EB'))

# Layer 2: Controller & Threading Layer
ax.add_patch(patches.FancyBboxPatch((0.5, 3.4), 9.0, 1.0, boxstyle='round,pad=0.1', 
                                    facecolor='#F0FDF4', edgecolor='#16A34A', linewidth=1.5))
ax.text(0.7, 4.1, 'CONTROLLER & CONCURRENCY LAYER (main.py & src/gui.py)', fontsize=10.5, fontweight='bold', color='#15803D')
ax.text(5.0, 3.7, 'Asynchronous Background Worker Thread (threading.Thread, daemon=True)\nMain Thread Event Dispatcher (root.after)  |  Defensive Guard: sys.modules["torchvision"] = None', 
        ha='center', va='center', fontsize=8.5, color='#1E293B')

ax.annotate('', xy=(3.2, 2.8), xytext=(3.2, 3.4), arrowprops=dict(arrowstyle='->', lw=2, color='#16A34A'))
ax.annotate('', xy=(7.2, 2.8), xytext=(7.2, 3.4), arrowprops=dict(arrowstyle='->', lw=2, color='#16A34A'))

# Layer 3: Left (Inference Engine) & Right (Persistence)
ax.add_patch(patches.FancyBboxPatch((0.5, 0.4), 5.8, 2.4, boxstyle='round,pad=0.1', 
                                    facecolor='#FAF5FF', edgecolor='#7E22CE', linewidth=1.5))
ax.text(0.7, 2.5, 'DEEP LEARNING TRANSLATION ENGINE', fontsize=10, fontweight='bold', color='#6B21A8')
ax.text(3.4, 2.05, 'Regex Pattern Extraction & Phonetic Transliteration Layer (src/translator.py)', ha='center', fontsize=8, fontweight='bold', color='#4C1D95')
ax.text(3.4, 1.5, 'SentencePiece Subword Tokenizer (BPE Algorithm, Vocab: ~61k tokens)\nMarianMT Seq2Seq Transformer (6 Encoder + 6 Decoder Blocks, 8 Heads)\nBeam Search Generation (num_beams=4, max_length=512, early_stopping=True)', ha='center', fontsize=7.8, color='#334155')
ax.text(3.4, 0.75, 'SafeTensors Weights: opus-mt-hi-en (288 MB) | opus-mt-en-hi (289 MB)', ha='center', fontsize=8, fontweight='bold', color='#581C87')

ax.add_patch(patches.FancyBboxPatch((6.6, 0.4), 2.9, 2.4, boxstyle='round,pad=0.1', 
                                    facecolor='#FFFBEB', edgecolor='#D97706', linewidth=1.5))
ax.text(6.8, 2.5, 'PERSISTENCE LAYER', fontsize=10, fontweight='bold', color='#B45309')
ax.text(8.05, 1.8, 'HistoryManager\n(src/history_manager.py)\n\nLocal SQLite 3 Database\n(data/history.db)\n\nIn-Memory Fallback Cache\n(Zero-Crash Resilience)', ha='center', fontsize=8, color='#78350F')

plt.tight_layout()
p1 = assets_dir / 'Diagram_1_System_Architecture.png'
plt.savefig(p1, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {p1}")

# ==============================================================================
# DIAGRAM 2: Translation Processing Flowchart
# ==============================================================================
fig, ax = plt.subplots(figsize=(8, 9), dpi=300)
ax.set_xlim(0, 8)
ax.set_ylim(0, 9)
ax.axis('off')

ax.text(4, 8.6, 'Translation Processing Flowchart: Sequential Execution', ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

steps = [
    ('1. User Enters Text & Clicks "Translate"', 7.8, '#E0E7FF', '#4338CA'),
    ('2. Validate Input: Check for Empty or Whitespace String', 6.8, '#FEF3C7', '#B45309'),
    ('3. Spawn Background Daemon Worker Thread (Non-Blocking)', 5.8, '#E0F2FE', '#0369A1'),
    ('4. Pre-Processing: Regex Pattern Match & Phonetic Transliteration', 4.8, '#F3E8FF', '#7E22CE'),
    ('5. Tokenization: SentencePiece BPE (Token IDs & Attention Mask)', 3.8, '#FCE7F3', '#BE185D'),
    ('6. Deep Inference: MarianMT Seq2Seq Forward Pass (Beam Search k=4)', 2.8, '#DCFCE7', '#15803D'),
    ('7. Detokenization: Convert Generated Target Token IDs to Clean Text', 1.8, '#EDE9FE', '#6D28D9'),
    ('8. Dispatch Result to GUI (root.after) & Commit Record to SQLite', 0.8, '#FEE2E2', '#B91C1C')
]

for i, (text, y, bg, border) in enumerate(steps):
    ax.add_patch(patches.FancyBboxPatch((0.8, y - 0.35), 6.4, 0.7, boxstyle='round,pad=0.08', facecolor=bg, edgecolor=border, linewidth=1.5))
    ax.text(4.0, y, text, ha='center', va='center', fontsize=9, fontweight='bold', color=border)
    if i < len(steps) - 1:
        ax.annotate('', xy=(4.0, y - 0.35 - 0.28), xytext=(4.0, y - 0.35), arrowprops=dict(arrowstyle='->', lw=1.8, color='#475569'))

plt.tight_layout()
p2 = assets_dir / 'Diagram_2_Translation_Flowchart.png'
plt.savefig(p2, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {p2}")

# ==============================================================================
# DIAGRAM 3: Data Flow Diagram (Level-1 DFD)
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

ax.text(5, 6.6, 'Data Flow Diagram (Level-1 DFD): Information Exchanges', ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

# Entity: User
ax.add_patch(patches.Rectangle((0.5, 4.0), 1.8, 1.2, facecolor='#FEF08A', edgecolor='#CA8A04', linewidth=1.5))
ax.text(1.4, 4.6, 'External Entity:\nUSER', ha='center', va='center', fontsize=9.5, fontweight='bold', color='#854D0E')

# Process 1.0: GUI & Input Validation
ax.add_patch(patches.Circle((4.0, 4.6), 0.9, facecolor='#BAE6FD', edgecolor='#0284C7', linewidth=1.5))
ax.text(4.0, 4.6, 'Process 1.0\nGUI & Input\nValidation', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#0369A1')

# Process 2.0: Neural Translation Pipeline
ax.add_patch(patches.Circle((7.5, 4.6), 0.9, facecolor='#DDD6FE', edgecolor='#7C3AED', linewidth=1.5))
ax.text(7.5, 4.6, 'Process 2.0\nNeural MT\nInference', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#5B21B6')

# Process 3.0: History Management
ax.add_patch(patches.Circle((5.75, 1.6), 0.9, facecolor='#BBF7D0', edgecolor='#16A34A', linewidth=1.5))
ax.text(5.75, 1.6, 'Process 3.0\nHistory &\nEdit Store', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#15803D')

# Data Stores
ax.add_patch(patches.Rectangle((7.0, 0.4), 2.5, 0.8, facecolor='#E2E8F0', edgecolor='#475569', linewidth=1.5))
ax.text(8.25, 0.8, 'Data Store D1:\nPretrained Models (SafeTensors)', ha='center', va='center', fontsize=8, fontweight='bold', color='#1E293B')

ax.add_patch(patches.Rectangle((2.0, 0.4), 2.5, 0.8, facecolor='#FEF3C7', edgecolor='#D97706', linewidth=1.5))
ax.text(3.25, 0.8, 'Data Store D2:\nSQLite DB (history.db)', ha='center', va='center', fontsize=8, fontweight='bold', color='#92400E')

# Arrows
ax.annotate('Raw Text Input', xy=(3.1, 4.8), xytext=(2.3, 4.8), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))
ax.annotate('Display Result', xy=(2.3, 4.4), xytext=(3.1, 4.4), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))
ax.annotate('Sanitized Text', xy=(6.6, 4.8), xytext=(4.9, 4.8), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))
ax.annotate('Translated Text', xy=(4.9, 4.4), xytext=(6.6, 4.4), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))
ax.annotate('Weights / Vocab', xy=(7.7, 3.7), xytext=(8.0, 1.2), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))
ax.annotate('Store Translation / Edits', xy=(4.9, 2.0), xytext=(4.2, 3.8), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))
ax.annotate('SQL INSERT / UPDATE', xy=(3.5, 1.2), xytext=(5.1, 1.4), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))

plt.tight_layout()
p3 = assets_dir / 'Diagram_3_Data_Flow_Diagram.png'
plt.savefig(p3, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {p3}")

# ==============================================================================
# DIAGRAM 4: MarianMT Translation Pipeline
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

ax.text(5, 6.6, 'MarianMT Model Loading & Deep Neural Translation Pipeline', ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

pipeline_boxes = [
    ('1. Path Resolution', 'sys.frozen detection\nBaseDir / models / model_name', 0.5, 3.5, 1.9, 2.2, '#EFF6FF', '#1D4ED8'),
    ('2. ModelManager Singleton', 'Check memory cache\nLoad MarianTokenizer\nLoad MarianMTModel', 2.8, 3.5, 2.1, 2.2, '#F5F3FF', '#6D28D9'),
    ('3. Pre-Processing', 'Regex Name Extraction\nPhonetic Transliteration\nWhitespace Normalization', 5.3, 3.5, 2.0, 2.2, '#F0FDF4', '#15803D'),
    ('4. Seq2Seq Generation', 'SentencePiece Encode\nBeam Search (num_beams=4)\nDecode & Post-Process', 7.7, 3.5, 2.0, 2.2, '#FFFBEB', '#B45309')
]

for title, desc, x, y, w, h, bg, border in pipeline_boxes:
    ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.1', facecolor=bg, edgecolor=border, linewidth=1.5))
    ax.text(x + w/2, y + h - 0.35, title, ha='center', va='center', fontsize=9, fontweight='bold', color=border)
    ax.text(x + w/2, y + h/2 - 0.2, desc, ha='center', va='center', fontsize=7.8, color='#334155')

ax.annotate('', xy=(2.8, 4.6), xytext=(2.4, 4.6), arrowprops=dict(arrowstyle='->', lw=2, color='#2563EB'))
ax.annotate('', xy=(5.3, 4.6), xytext=(4.9, 4.6), arrowprops=dict(arrowstyle='->', lw=2, color='#2563EB'))
ax.annotate('', xy=(7.7, 4.6), xytext=(7.3, 4.6), arrowprops=dict(arrowstyle='->', lw=2, color='#2563EB'))

ax.add_patch(patches.FancyBboxPatch((0.5, 0.8), 9.2, 1.8, boxstyle='round,pad=0.1', facecolor='#F8FAFC', edgecolor='#94A3B8', linewidth=1.5))
ax.text(5.1, 2.2, 'HARDENED RUNTIME GUARDS & CONSTRAINTS', ha='center', va='center', fontsize=9.5, fontweight='bold', color='#334155')
ax.text(5.1, 1.5, 'local_files_only=True: Zero network socket connections | torch.inference_mode(): Memory-efficient CPU forward pass\nsys.modules["torchvision"] = None: Prevents operator nms crash | SafeTensors mmap: Sub-second model initialization', ha='center', va='center', fontsize=8, color='#475569')

plt.tight_layout()
p4 = assets_dir / 'Diagram_4_MarianMT_Pipeline.png'
plt.savefig(p4, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {p4}")

# ==============================================================================
# DIAGRAM 5: Project Module Structure
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

ax.text(5, 6.6, 'Application Module Structure & Source Code Hierarchy', ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

ax.add_patch(patches.FancyBboxPatch((3.5, 5.0), 3.0, 1.1, boxstyle='round,pad=0.1', facecolor='#DBEAFE', edgecolor='#1D4ED8', linewidth=1.8))
ax.text(5.0, 5.7, 'main.py', ha='center', va='center', fontsize=11, fontweight='bold', color='#1E40AF')
ax.text(5.0, 5.3, 'Application Entry Point & Environment Setup\nSets torchvision guard, initializes TranslatorGUI', ha='center', va='center', fontsize=7.5, color='#1E3A8A')

mods = [
    ('src/gui.py', 'Desktop Interface\nTkinter TTK card layout\nThread orchestration\nEditable target box\nHistory view & Save Edit', 0.5, 1.8, 2.0, 2.3, '#E0F2FE', '#0284C7'),
    ('src/translator.py', 'Translation Service\nBidirectional translation\nProper name extraction\nTransliteration dictionary\nBeam Search execution', 2.8, 1.8, 2.1, 2.3, '#F3E8FF', '#7E22CE'),
    ('src/model_manager.py', 'Model Lifecycle\nSingleton pattern\nPath resolution (sys.frozen)\nMarianTokenizer & Model\nLocal SafeTensors loader', 5.2, 1.8, 2.1, 2.3, '#FEF3C7', '#B45309'),
    ('src/history_manager.py', 'Data Persistence\nSQLite 3 engine\nSchema definition & CRUD\nupdate_entry() for edits\nIn-memory fallback cache', 7.6, 1.8, 1.9, 2.3, '#DCFCE7', '#15803D')
]

for title, desc, x, y, w, h, bg, border in mods:
    ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.1', facecolor=bg, edgecolor=border, linewidth=1.5))
    ax.text(x + w/2, y + h - 0.35, title, ha='center', va='center', fontsize=9.5, fontweight='bold', color=border)
    ax.text(x + w/2, y + h/2 - 0.25, desc, ha='center', va='center', fontsize=7.5, color='#334155')
    ax.annotate('', xy=(x + w/2, y + h), xytext=(5.0, 5.0), arrowprops=dict(arrowstyle='->', lw=1.5, color='#64748B'))

ax.add_patch(patches.FancyBboxPatch((0.5, 0.4), 9.0, 0.9, boxstyle='round,pad=0.1', facecolor='#F1F5F9', edgecolor='#64748B', linewidth=1.5))
ax.text(5.0, 0.85, 'COMPREHENSIVE AUTOMATED TEST SUITE (tests/ - 52 Automated Tests)', ha='center', va='center', fontsize=9.5, fontweight='bold', color='#1E293B')
ax.text(5.0, 0.55, 'test_model_manager.py (12) | test_translator.py (13) | test_history_manager.py (10) | test_translation_improvements.py (17)', ha='center', va='center', fontsize=8, color='#475569')

plt.tight_layout()
p5 = assets_dir / 'Diagram_5_Module_Structure.png'
plt.savefig(p5, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {p5}")

# ==============================================================================
# DIAGRAM 6: Offline Processing Architecture & Network Isolation
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6.2), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

ax.text(5, 6.5, 'Offline Processing Architecture & Air-Gapped Network Isolation', ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

# Offline Boundary Box
ax.add_patch(patches.FancyBboxPatch((0.5, 0.8), 6.0, 5.2, boxstyle='round,pad=0.15', facecolor='#F0FDF4', edgecolor='#16A34A', linewidth=2, linestyle='-'))
ax.text(3.5, 5.6, 'SECURE AIR-GAPPED DESKTOP BOUNDARY (100% LOCAL RAM)', ha='center', fontsize=10, fontweight='bold', color='#15803D')

# Inside Components
ax.add_patch(patches.FancyBboxPatch((0.8, 4.0), 5.4, 1.2, boxstyle='round,pad=0.1', facecolor='#FFFFFF', edgecolor='#2563EB', linewidth=1.2))
ax.text(3.5, 4.75, 'User Application (Tkinter GUI & In-Memory Process)', ha='center', fontsize=9, fontweight='bold', color='#1D4ED8')
ax.text(3.5, 4.3, 'Processes Text in RAM | Never writes unencrypted text to swap | Instant memory clearance', ha='center', fontsize=7.5, color='#334155')

ax.add_patch(patches.FancyBboxPatch((0.8, 2.4), 5.4, 1.3, boxstyle='round,pad=0.1', facecolor='#FFFFFF', edgecolor='#7E22CE', linewidth=1.2))
ax.text(3.5, 3.25, 'Local Neural Engine (PyTorch CPU & MarianMT)', ha='center', fontsize=9, fontweight='bold', color='#6B21A8')
ax.text(3.5, 2.75, 'Configured with local_files_only=True | Zero outbound HTTP/HTTPS requests\nSafeTensors direct memory mapping (mmap) from local models/ directory', ha='center', fontsize=7.5, color='#334155')

ax.add_patch(patches.FancyBboxPatch((0.8, 1.1), 5.4, 1.0, boxstyle='round,pad=0.1', facecolor='#FFFFFF', edgecolor='#D97706', linewidth=1.2))
ax.text(3.5, 1.7, 'Local SQLite Persistence (data/history.db)', ha='center', fontsize=9, fontweight='bold', color='#B45309')
ax.text(3.5, 1.3, 'Encapsulated on local filesystem | Automatic in-memory cache if permissions fail', ha='center', fontsize=7.5, color='#334155')

# Public Internet Box (Blocked)
ax.add_patch(patches.FancyBboxPatch((7.2, 1.5), 2.3, 4.2, boxstyle='round,pad=0.15', facecolor='#FEF2F2', edgecolor='#DC2626', linewidth=2, linestyle='--'))
ax.text(8.35, 5.2, 'PUBLIC INTERNET &\nCLOUD SERVICES', ha='center', fontsize=9.5, fontweight='bold', color='#991B1B')
ax.text(8.35, 4.2, 'Cloud Translation APIs\n(Google, Microsoft, DeepL)\n\nExternal Telemetry\nWeb Sockets / Trackers\nRemote Hub Downloads', ha='center', fontsize=7.5, color='#7F1D1D')
ax.text(8.35, 2.2, 'BLOCKED\n& UNUSED', ha='center', fontsize=12, fontweight='bold', color='#DC2626')

# Block arrow
ax.annotate('', xy=(6.5, 3.5), xytext=(7.2, 3.5), arrowprops=dict(arrowstyle='<|-|>', lw=2.5, color='#DC2626'))
ax.text(6.85, 3.8, 'NO SOCKETS', ha='center', fontsize=7.5, fontweight='bold', color='#DC2626')

plt.tight_layout()
p6 = assets_dir / 'Diagram_6_Offline_Architecture.png'
plt.savefig(p6, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {p6}")

# ==============================================================================
# DIAGRAM 7: Standalone EXE Deployment & Distribution Layout
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6.2), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

ax.text(5, 6.5, 'Standalone Windows Executable (--onedir) Distribution Layout', ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

# Main Distribution Folder Box
ax.add_patch(patches.FancyBboxPatch((0.5, 0.6), 9.0, 5.5, boxstyle='round,pad=0.15', facecolor='#F8FAFC', edgecolor='#0284C7', linewidth=1.8))
ax.text(0.8, 5.75, 'dist/HindiEnglishTranslator/ (Complete Portable Standalone Application - 1.43 GB Total)', fontsize=10.5, fontweight='bold', color='#0369A1')

# Item 1: EXE
ax.add_patch(patches.FancyBboxPatch((0.8, 4.3), 3.9, 1.1, boxstyle='round,pad=0.1', facecolor='#EFF6FF', edgecolor='#2563EB', linewidth=1.2))
ax.text(2.75, 5.0, 'HindiEnglishTranslator.exe (74.15 MB)', ha='center', fontsize=9, fontweight='bold', color='#1D4ED8')
ax.text(2.75, 4.55, 'Compiled C-Bootloader + Compressed Archive\nRequires zero Python installation on target machine', ha='center', fontsize=7.5, color='#334155')

# Item 2: _internal
ax.add_patch(patches.FancyBboxPatch((5.1, 4.3), 4.1, 1.1, boxstyle='round,pad=0.1', facecolor='#EFF6FF', edgecolor='#2563EB', linewidth=1.2))
ax.text(7.15, 5.0, '_internal/ Directory (801.95 MB)', ha='center', fontsize=9, fontweight='bold', color='#1D4ED8')
ax.text(7.15, 4.55, 'Embedded CPython 3.13 Runtime, PyTorch CPU Binaries,\nTkinter Tcl/Tk DLLs, SentencePiece C-extensions', ha='center', fontsize=7.5, color='#334155')

# Item 3: models
ax.add_patch(patches.FancyBboxPatch((0.8, 2.7), 8.4, 1.3, boxstyle='round,pad=0.1', facecolor='#FAF5FF', edgecolor='#7E22CE', linewidth=1.2))
ax.text(5.0, 3.6, 'models/ Directory (585.57 MB External Pretrained SafeTensors Models)', ha='center', fontsize=9, fontweight='bold', color='#6B21A8')
ax.text(2.8, 3.05, 'opus-mt-hi-en/ (291.95 MB)\nmodel.safetensors, vocab.json, source/target.spm', ha='center', fontsize=7.5, color='#334155')
ax.text(7.2, 3.05, 'opus-mt-en-hi/ (293.61 MB)\nmodel.safetensors, vocab.json, source/target.spm', ha='center', fontsize=7.5, color='#334155')

# Item 4: data & guides
ax.add_patch(patches.FancyBboxPatch((0.8, 0.9), 3.9, 1.5, boxstyle='round,pad=0.1', facecolor='#FEF3C7', edgecolor='#D97706', linewidth=1.2))
ax.text(2.75, 2.0, 'data/ Directory (Local Persistence)', ha='center', fontsize=8.5, fontweight='bold', color='#92400E')
ax.text(2.75, 1.4, 'history.db (SQLite database table)\nStores translation audit trails & user-edited records', ha='center', fontsize=7.2, color='#78350F')

ax.add_patch(patches.FancyBboxPatch((5.1, 0.9), 4.1, 1.5, boxstyle='round,pad=0.1', facecolor='#DCFCE7', edgecolor='#16A34A', linewidth=1.2))
ax.text(7.15, 2.0, 'Distribution Guides & Documentation', ha='center', fontsize=8.5, fontweight='bold', color='#15803D')
ax.text(7.15, 1.4, 'USER_GUIDE.txt  |  PROJECT_INFO.txt  |  README.txt\nInstructions for SmartScreen bypass & usage', ha='center', fontsize=7.2, color='#14532D')

plt.tight_layout()
p7 = assets_dir / 'Diagram_7_EXE_Deployment.png'
plt.savefig(p7, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {p7}")

print("ALL 7 HIGH-RESOLUTION DIAGRAMS GENERATED SUCCESSFULLY!")
