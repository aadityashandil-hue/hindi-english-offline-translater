import os
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches

assets_dir = Path(r"D:\YATIN FOLDER\docs\FINAL_PROJECT_REPORT\REPORT_ASSETS")
assets_dir.mkdir(parents=True, exist_ok=True)
print(f"Assets directory ready: {assets_dir}")

# Set global styles
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 10

# -------------------------------------------------------------
# DIAGRAM 1: Overall System Architecture
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

# Title
ax.text(5, 6.6, 'Overall System Architecture: Offline NMT Desktop System', 
        ha='center', va='center', fontsize=14, fontweight='bold', color='#0F172A')

# Layer 1: Presentation Layer
ax.add_patch(patches.FancyBboxPatch((0.5, 5.0), 9.0, 1.2, boxstyle='round,pad=0.1', 
                                    facecolor='#EFF6FF', edgecolor='#3B82F6', linewidth=1.5))
ax.text(0.7, 5.9, 'PRESENTATION LAYER (Desktop GUI - Python Tkinter & TTK)', fontsize=11, fontweight='bold', color='#1D4ED8')
ax.text(5.0, 5.4, 'Source Text Input Card   |   Target Translation Card (Editable #FFFFFF)   |   Control Action Buttons\nHistory View Panel (List of Past Translations)   |   Status Bar & Direction Indicator', 
        ha='center', va='center', fontsize=9, color='#1E293B')

# Down Arrow
ax.annotate('', xy=(5, 4.4), xytext=(5, 5.0), arrowprops=dict(arrowstyle='->', lw=2, color='#2563EB'))

# Layer 2: Controller & Threading Layer
ax.add_patch(patches.FancyBboxPatch((0.5, 3.4), 9.0, 1.0, boxstyle='round,pad=0.1', 
                                    facecolor='#F0FDF4', edgecolor='#22C55E', linewidth=1.5))
ax.text(0.7, 4.1, 'CONTROLLER & APPLICATION DISPATCH LAYER (main.py & gui.py)', fontsize=11, fontweight='bold', color='#15803D')
ax.text(5.0, 3.7, 'Asynchronous Background Worker Thread (threading.Thread, daemon=True)\nMain Thread Event Dispatcher (root.after)   |   Defensive Import Guard', 
        ha='center', va='center', fontsize=9, color='#1E293B')

# Down Arrow
ax.annotate('', xy=(3, 2.8), xytext=(3, 3.4), arrowprops=dict(arrowstyle='->', lw=2, color='#16A34A'))
ax.annotate('', xy=(7, 2.8), xytext=(7, 3.4), arrowprops=dict(arrowstyle='->', lw=2, color='#16A34A'))

# Layer 3: Left (Inference Engine) & Right (Data Persistence)
# Left: NMT Engine
ax.add_patch(patches.FancyBboxPatch((0.5, 0.4), 5.5, 2.4, boxstyle='round,pad=0.1', 
                                    facecolor='#FAF5FF', edgecolor='#A855F7', linewidth=1.5))
ax.text(0.7, 2.5, 'TRANSLATION ENGINE & DEEP LEARNING CORE', fontsize=10, fontweight='bold', color='#7E22CE')
ax.text(3.25, 2.0, 'Pre/Post-Processing Pipeline (Name Extraction & Transliteration)', ha='center', fontsize=8.5, fontweight='bold', color='#4C1D95')
ax.text(3.25, 1.45, 'SentencePiece Tokenizer (Byte-Pair Encoding, Vocab: ~61k tokens)\nMarianMT Seq2Seq Transformer (6 Encoder + 6 Decoder Blocks, 8 Heads)\nBeam Search Decoding (num_beams=4, max_length=512, early_stopping=True)', ha='center', fontsize=8, color='#334155')
ax.text(3.25, 0.7, 'SafeTensors Weights: opus-mt-hi-en (288 MB) | opus-mt-en-hi (289 MB)', ha='center', fontsize=8, fontweight='bold', color='#6B21A8')

# Right: Persistence
ax.add_patch(patches.FancyBboxPatch((6.3, 0.4), 3.2, 2.4, boxstyle='round,pad=0.1', 
                                    facecolor='#FFFBEB', edgecolor='#F59E0B', linewidth=1.5))
ax.text(6.5, 2.5, 'PERSISTENCE LAYER', fontsize=10, fontweight='bold', color='#B45309')
ax.text(7.9, 1.8, 'HistoryManager (history_manager.py)\n\nLocal SQLite 3 Database\n(data/history.db)\n\nIn-Memory Fallback Cache\n(Zero-Crash Resilience)', ha='center', fontsize=8.5, color='#78350F')

plt.tight_layout()
diag1_path = assets_dir / 'Figure_10_1_Overall_System_Architecture.png'
plt.savefig(diag1_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {diag1_path}")

# -------------------------------------------------------------
# DIAGRAM 2: Translation Processing Flowchart
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 9), dpi=300)
ax.set_xlim(0, 8)
ax.set_ylim(0, 9)
ax.axis('off')

ax.text(4, 8.6, 'Translation Processing Flowchart', ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

steps = [
    ('User Enters Text & Clicks "Translate"', 7.8, '#E0E7FF', '#4338CA'),
    ('Validate Input: Check Empty or Whitespace', 6.8, '#FEF3C7', '#B45309'),
    ('Spawn Background Worker Thread (Daemon)', 5.8, '#E0F2FE', '#0369A1'),
    ('Inspect Name Patterns & Apply Transliteration', 4.8, '#F3E8FF', '#7E22CE'),
    ('Tokenize Text via SentencePiece (Token IDs & Attention Mask)', 3.8, '#FCE7F3', '#BE185D'),
    ('Execute MarianMT Forward Pass with Beam Search (k=4)', 2.8, '#DCFCE7', '#15803D'),
    ('Detokenize Generated Token IDs into Clean Output Text', 1.8, '#EDE9FE', '#6D28D9'),
    ('Dispatch to GUI (root.after) & Commit Record to SQLite', 0.8, '#FEE2E2', '#B91C1C')
]

for i, (text, y, bg, border) in enumerate(steps):
    ax.add_patch(patches.FancyBboxPatch((1.0, y - 0.35), 6.0, 0.7, boxstyle='round,pad=0.08', facecolor=bg, edgecolor=border, linewidth=1.5))
    ax.text(4.0, y, text, ha='center', va='center', fontsize=9.5, fontweight='bold', color=border)
    if i < len(steps) - 1:
        ax.annotate('', xy=(4.0, y - 0.35 - 0.28), xytext=(4.0, y - 0.35), arrowprops=dict(arrowstyle='->', lw=1.8, color='#475569'))

plt.tight_layout()
diag2_path = assets_dir / 'Figure_11_1_Translation_Processing_Flowchart.png'
plt.savefig(diag2_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {diag2_path}")

# -------------------------------------------------------------
# DIAGRAM 3: Data Flow Diagram (Level 1 DFD)
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

ax.text(5, 6.6, 'Data Flow Diagram (Level 1 DFD): Offline NMT System', ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

# External Entity: User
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

# Data Store D1: Models
ax.add_patch(patches.Rectangle((7.0, 0.4), 2.5, 0.8, facecolor='#E2E8F0', edgecolor='#475569', linewidth=1.5))
ax.text(8.25, 0.8, 'Data Store D1:\nPretrained Models (SafeTensors)', ha='center', va='center', fontsize=8, fontweight='bold', color='#1E293B')

# Data Store D2: SQLite DB
ax.add_patch(patches.Rectangle((2.0, 0.4), 2.5, 0.8, facecolor='#FEF3C7', edgecolor='#D97706', linewidth=1.5))
ax.text(3.25, 0.8, 'Data Store D2:\nSQLite DB (history.db)', ha='center', va='center', fontsize=8, fontweight='bold', color='#92400E')

# Connecting Arrows
ax.annotate('Raw Text Input', xy=(3.1, 4.8), xytext=(2.3, 4.8), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))
ax.annotate('Display Result', xy=(2.3, 4.4), xytext=(3.1, 4.4), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))

ax.annotate('Sanitized Text', xy=(6.6, 4.8), xytext=(4.9, 4.8), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))
ax.annotate('Translated Text', xy=(4.9, 4.4), xytext=(6.6, 4.4), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))

ax.annotate('Model Weights / Vocab', xy=(7.7, 3.7), xytext=(8.0, 1.2), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))
ax.annotate('Store Translation / Edits', xy=(4.9, 2.0), xytext=(4.2, 3.8), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))
ax.annotate('SQL INSERT / UPDATE', xy=(3.5, 1.2), xytext=(5.1, 1.4), arrowprops=dict(arrowstyle='->', lw=1.5, color='#475569'))

plt.tight_layout()
diag3_path = assets_dir / 'Figure_11_2_Data_Flow_Diagram.png'
plt.savefig(diag3_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {diag3_path}")

# -------------------------------------------------------------
# DIAGRAM 4: Model Loading and Translation Pipeline
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

ax.text(5, 6.6, 'Model Loading & Neural Translation Pipeline', ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

pipeline_boxes = [
    ('1. Path Resolution', 'sys.frozen detection\nBaseDir / models / model_name', 0.5, 3.5, 1.9, 2.2, '#EFF6FF', '#1D4ED8'),
    ('2. ModelManager Singleton', 'Check memory cache\nLoad MarianTokenizer\nLoad MarianMTModel', 2.8, 3.5, 2.1, 2.2, '#F5F3FF', '#6D28D9'),
    ('3. Pre-Processing', 'Regex Name Extraction\nPhonetic Transliteration\nWhitespace Normalization', 5.3, 3.5, 2.0, 2.2, '#F0FDF4', '#15803D'),
    ('4. Seq2Seq Generation', 'SentencePiece Encode\nBeam Search (num_beams=4)\nDecode & Post-Process', 7.7, 3.5, 2.0, 2.2, '#FFFBEB', '#B45309')
]

for title, desc, x, y, w, h, bg, border in pipeline_boxes:
    ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.1', facecolor=bg, edgecolor=border, linewidth=1.5))
    ax.text(x + w/2, y + h - 0.35, title, ha='center', va='center', fontsize=9.5, fontweight='bold', color=border)
    ax.text(x + w/2, y + h/2 - 0.2, desc, ha='center', va='center', fontsize=8, color='#334155')

# Connecting Arrows
ax.annotate('', xy=(2.8, 4.6), xytext=(2.4, 4.6), arrowprops=dict(arrowstyle='->', lw=2, color='#2563EB'))
ax.annotate('', xy=(5.3, 4.6), xytext=(4.9, 4.6), arrowprops=dict(arrowstyle='->', lw=2, color='#2563EB'))
ax.annotate('', xy=(7.7, 4.6), xytext=(7.3, 4.6), arrowprops=dict(arrowstyle='->', lw=2, color='#2563EB'))

# Lower Details Banner
ax.add_patch(patches.FancyBboxPatch((0.5, 0.8), 9.2, 1.8, boxstyle='round,pad=0.1', facecolor='#F8FAFC', edgecolor='#94A3B8', linewidth=1.5))
ax.text(5.1, 2.2, 'HARDENED RUNTIME GUARDS & CONSTRAINTS', ha='center', va='center', fontsize=10, fontweight='bold', color='#334155')
ax.text(5.1, 1.5, 'local_files_only=True: Zero network socket connections | torch.inference_mode(): Memory-efficient CPU forward pass\nsys.modules["torchvision"] = None: Prevents operator nms crash | SafeTensors mmap: Sub-second model initialization', ha='center', va='center', fontsize=8.5, color='#475569')

plt.tight_layout()
diag4_path = assets_dir / 'Figure_12_1_Model_Loading_Translation_Pipeline.png'
plt.savefig(diag4_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {diag4_path}")

# -------------------------------------------------------------
# DIAGRAM 5: Application Module Structure
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

ax.text(5, 6.6, 'Application Module Structure & Source Code Hierarchy', ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

# main.py Box
ax.add_patch(patches.FancyBboxPatch((3.5, 5.0), 3.0, 1.1, boxstyle='round,pad=0.1', facecolor='#DBEAFE', edgecolor='#1D4ED8', linewidth=1.8))
ax.text(5.0, 5.7, 'main.py', ha='center', va='center', fontsize=11, fontweight='bold', color='#1E40AF')
ax.text(5.0, 5.3, 'Application Entry Point & Environment Setup\nSets torchvision guard, initializes TranslatorGUI', ha='center', va='center', fontsize=7.5, color='#1E3A8A')

# src modules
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
    # Arrow from main.py
    ax.annotate('', xy=(x + w/2, y + h), xytext=(5.0, 5.0), arrowprops=dict(arrowstyle='->', lw=1.5, color='#64748B'))

# Test Suite Banner
ax.add_patch(patches.FancyBboxPatch((0.5, 0.4), 9.0, 0.9, boxstyle='round,pad=0.1', facecolor='#F1F5F9', edgecolor='#64748B', linewidth=1.5))
ax.text(5.0, 0.85, 'COMPREHENSIVE AUTOMATED TEST SUITE (tests/ - 52 Automated Tests)', ha='center', va='center', fontsize=9.5, fontweight='bold', color='#1E293B')
ax.text(5.0, 0.55, 'test_model_manager.py (12) | test_translator.py (13) | test_history_manager.py (10) | test_translation_improvements.py (17)', ha='center', va='center', fontsize=8, color='#475569')

plt.tight_layout()
diag5_path = assets_dir / 'Figure_12_2_Application_Module_Structure.png'
plt.savefig(diag5_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {diag5_path}")

print("ALL 5 DIAGRAMS SUCCESSFULLY GENERATED!")
