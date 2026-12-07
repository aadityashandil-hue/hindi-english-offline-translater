# AI-Based Hindi-English Offline Language Translator

**Academic Project Category:** Final-Year B.Tech / B.E. / MCA Project  
**Core Domain:** Natural Language Processing (NLP) & Neural Machine Translation (NMT)  
**Architecture:** Pretrained Sequence-to-Sequence MarianMT (Transformer-based)  
**Execution Mode:** 100% Offline (Local Model Inference via PyTorch & Hugging Face Transformers)  
**GUI Framework:** Python Tkinter (Windows 11 High-DPI Aware)  

---

## 1. Project Introduction & Objectives

Language barriers are a major impediment to education, commerce, and communication in multilingual nations like India. While web-based translation systems (such as Google Translate) are widely available, they require continuous high-speed internet connectivity, incur API subscription costs or strict rate limits, and transmit sensitive user text to external cloud servers.

### Objectives:
1. **100% Offline Execution:** Run inference entirely on local consumer hardware without sending a single byte over the network.
2. **True Bidirectional NMT:** Provide high-quality neural translation between **Hindi $\rightarrow$ English** and **English $\rightarrow$ Hindi**.
3. **Responsive Desktop GUI:** Implement a clean, modern Python Tkinter interface with asynchronous multi-threading, clipboard integration, and persistent history logging.
4. **Academic Evaluation:** Quantitatively evaluate translation quality using standardized NLP metrics (**BLEU** and **chrF++** via `sacrebleu`) on a 54-sentence multi-domain benchmark dataset.
5. **Robustness & Edge-Case Resilience:** Gracefully handle empty inputs, long text sequences, numbers, code-mixed text, and Hindi punctuation.

---

## 2. Problem Statement & Proposed Solution

### The Problem:
* Existing translation solutions depend heavily on cloud infrastructure.
* In academic examination centers, defense installations, remote schools, and data-sensitive organizations, internet connectivity is either unavailable or restricted for security reasons.
* Existing online translation APIs are either paid, enforce strict daily quotas, or breach user privacy.

### The Proposed Solution:
An open-source, Python-only desktop application deploying local pretrained **MarianMT sequence-to-sequence Transformer models** (`Helsinki-NLP/opus-mt-hi-en` and `Helsinki-NLP/opus-mt-en-hi`). The models run under PyTorch with strict offline enforcement (`local_files_only=True`). An asynchronous Tkinter interface communicates with the inference engine via a thread-safe queue, ensuring that the interface remains completely responsive during translation.

---

## 3. Academic Attribution & Disclaimer

In accordance with academic standards and ethics:
* **Pretrained Models:** This project implements and evaluates **pretrained MarianMT foundational models** fine-tuned on the multilingual OPUS corpus by the [Helsinki-NLP project](https://github.com/Helsinki-NLP/Opus-MT) (Jörg Tiedemann and Santhosh Thottingal).
* **No Training from Scratch:** Training state-of-the-art bidirectional neural translation models requires millions of bilingual sentence pairs and high-end multi-GPU clusters running for several weeks.
* **Our Project Contribution:**
  1. Designing and building an offline runtime architecture on Windows 11.
  2. Implementing thread-safe desktop user experience using Python Tkinter.
  3. Verifying socket-level network isolation (0 outbound calls).
  4. Building an academic evaluation suite calculating BLEU and chrF++ across 8 topical categories.
  5. Conducting comprehensive edge-case hardening and automated testing (32 unit tests).

---

## 4. System Requirements & Technology Stack

### System Requirements:
* **Operating System:** Windows 11 (64-bit) / Windows 10
* **Python Runtime:** Python `3.13.1` (or Python `3.11` / `3.12`)
* **RAM:** Minimum 8 GB (16 GB recommended)
* **Disk Space:** ~4 GB total drive space (~614 MB for both model checkpoints)
* **Processor:** Modern Intel Core i5/i7 or AMD Ryzen; optional NVIDIA GPU with CUDA

### Libraries & Frameworks:
* **Core Neural Engine:** `torch` ($\ge 2.14.0$, CPU/CUDA)
* **Transformer Architecture:** `transformers` ($\ge 4.45.0$)
* **Subword Tokenizer:** `sentencepiece` ($\ge 0.2.1$) & `sacremoses` ($\ge 0.2.0$)
* **Evaluation Metrics:** `sacrebleu` ($\ge 2.4.0$)
* **Desktop Interface:** `tkinter` & `tkinter.ttk` (Standard Library)
* **Clipboard Utility:** `pyperclip` ($\ge 1.9.0$)
* **Automated Testing:** `pytest` ($\ge 8.0.0$)

---

## 5. Project Folder Structure

```text
Hindi_English_Offline_Translator/
│
├── main.py                     # Desktop application entry point
├── setup_models.py             # One-time model downloader & disk space validator
├── evaluate.py                 # Academic evaluation script (BLEU & chrF++ benchmarks)
├── requirements.txt            # Dependency specification
├── README.md                   # Complete project documentation
│
├── models/                     # Offline storage for neural model weights
│   ├── opus-mt-hi-en/          # MarianMT Hindi -> English weights & tokenizer (~306 MB)
│   └── opus-mt-en-hi/          # MarianMT English -> Hindi weights & tokenizer (~307 MB)
│
├── data/
│   ├── test_reference.json     # 54 parallel bilingual benchmark sentence pairs
│   ├── evaluation_results.json # Quantitative evaluation output (BLEU, chrF++, latency)
│   └── history.json            # Local translation session history
│
├── src/
│   ├── __init__.py             # Python package marker
│   ├── model_manager.py        # Local model loading & hardware device routing (CPU/CUDA)
│   ├── translator.py           # NMT beam search inference pipeline
│   ├── history_manager.py      # JSON history tracker
│   └── gui.py                  # Tkinter user interface with background threading
│
├── tests/
│   ├── __init__.py             # Python test package marker
│   ├── test_model_manager.py   # Model loading, caching & device tests
│   ├── test_translator.py      # Functional translation & edge case tests
│   ├── test_history_manager.py # JSON persistence & corruption recovery tests
│   ├── test_evaluation.py      # Evaluation dataset & metrics calculation tests
│   ├── test_offline_isolation.py # Socket monkeypatch tests verifying 0 network calls
│   └── test_edge_cases.py      # Edge case, punctuation & code-mixing tests
│
└── docs/                       # Academic submission preparation materials
    ├── PROJECT_REPORT.md       # Comprehensive academic project report
    ├── VIVA_QUESTIONS.md       # In-depth viva questions and answers
    ├── PRESENTATION_OUTLINE.md # 14-slide defense presentation outline
    └── TESTING_REPORT.md       # Detailed QA and test verification report
```

---

## 6. System Architecture & Offline Working Mechanism

The application is engineered into four decoupled layers:

```text
+--------------------------------------------------------------------------+
|                     1. Presentation Layer (src/gui.py)                   |
|   - Tkinter GUI with Windows 11 high-DPI scaling (Nirmala UI font)       |
|   - Dual text editors, swap button, copy button, status indicators        |
|   - Thread-safe queue.Queue and root.after() polling loop                |
+------------------------------------+-------------------------------------+
                                     |
                                     v
+--------------------------------------------------------------------------+
|                   2. Translation Service Layer (src/translator.py)       |
|   - SentencePiece tokenization with truncation safeguards (max_length=512)|
|   - PyTorch inference under torch.no_grad()                              |
|   - Beam Search generation (num_beams=4, early_stopping=True)             |
|   - Latency measurement using high-resolution time.perf_counter()        |
+------------------------------------+-------------------------------------+
                                     |
                                     v
+--------------------------------------------------------------------------+
|                3. Model & Hardware Manager (src/model_manager.py)        |
|   - Local file integrity validator                                       |
|   - Strict offline loading: local_files_only=True                        |
|   - In-memory model caching (lazy singleton)                             |
|   - Hardware detection: torch.device('cuda' if available else 'cpu')     |
+------------------------------------+-------------------------------------+
                                     |
                                     v
+--------------------------------------------------------------------------+
|               4. Persistence & Benchmark Layer (src/history_manager.py)  |
|   - data/history.json (UTF-8 persistent translation session history)     |
|   - data/test_reference.json (54 bilingual benchmark sentence pairs)     |
|   - data/evaluation_results.json (SacreBLEU / chrF++ evaluation output)  |
+--------------------------------------------------------------------------+
```

### Offline Enforcement:
* Models are loaded exclusively via:
  ```python
  tokenizer = MarianTokenizer.from_pretrained(local_path, local_files_only=True)
  model = MarianMTModel.from_pretrained(local_path, local_files_only=True)
  ```
* In `tests/test_offline_isolation.py`, network sockets were monkeypatched to prove that **0 outbound network calls** are made.

---

## 7. Installation & Execution Guide

### Step 1: Install Dependencies
```bash
cd "D:\YATIN FOLDER"
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Step 2: Download Models for Offline Use (One-Time)
```bash
python setup_models.py
```
*(Validates disk space, requests confirmation, saves ~614 MB of weights into `models/`, and verifies local loading.)*

### Step 3: Launch Desktop Application
```bash
python main.py
```

### Step 4: Run Automated Tests
```bash
python -m pytest tests/ -v
```

### Step 5: Run Academic Benchmark Evaluation
```bash
python evaluate.py
```

---

## 8. Academic Evaluation Results (SacreBLEU)

Evaluated 100% offline on CPU using [evaluate.py](file:///d:/YATIN%20FOLDER/evaluate.py) on the 54 curated bilingual sentence pairs in [data/test_reference.json](file:///d:/YATIN%20FOLDER/data/test_reference.json):

| Translation Direction | Sentences Evaluated | Corpus BLEU | Corpus chrF++ | Average Inference Time (CPU) |
| :--- | :---: | :---: | :---: | :---: |
| **Hindi $\rightarrow$ English** | **54** | **47.28** | **64.98** | **0.2326 s** |
| **English $\rightarrow$ Hindi** | **54** | **21.46** | **51.52** | **0.2466 s** |

### Category-Wise Performance (Hindi $\rightarrow$ English):
* **Travel:** BLEU `69.57` | chrF++ `80.36`
* **General Conversation:** BLEU `56.86` | chrF++ `64.69`
* **Daily Life:** BLEU `52.96` | chrF++ `65.43`
* **Common Questions:** BLEU `51.15` | chrF++ `70.56`
* **Science:** BLEU `43.21` | chrF++ `63.30`
* **Robotics:** BLEU `37.10` | chrF++ `64.98`
* **Education:** BLEU `32.53` | chrF++ `59.35`
* **Technology:** BLEU `31.38` | chrF++ `55.28`

Detailed output records are archived in [data/evaluation_results.json](file:///d:/YATIN%20FOLDER/data/evaluation_results.json).

---

## 9. Quality Assurance & Automated Test Summary

The project includes **32 unit tests** in the `tests/` directory:
* `tests/test_model_manager.py` (5 tests): Device selection, file checking, `local_files_only=True` loading, in-memory caching.
* `tests/test_translator.py` (6 tests): Empty strings, translation accuracy, latency measurement, long text truncation.
* `tests/test_history_manager.py` (4 tests): History logging, chronological retrieval, UTF-8 preservation, corruption recovery.
* `tests/test_evaluation.py` (4 tests): Benchmark dataset verification, category balancing, subset evaluation.
* `tests/test_gui.py` (5 tests): Headless GUI initialization, language swap logic, character counting, input clearing, history viewer.
* `tests/test_offline_isolation.py` (1 test): Socket interception demonstrating 0 network calls.
* `tests/test_edge_cases.py` (7 tests): Whitespace, danda punctuation, symbols, code-mixed text, repeated translations.

**Test Results:** **32 Passed / 32 Total (100% Pass Rate)**

---

## 10. Limitations & Future Scope

### Limitations:
1. **Discourse & Honorific Ambiguity:** Isolated English sentences (*"You should go"*) lack social context to infer whether `आप`, `तुम`, or `तू` is intended.
2. **Local Storage Overhead:** Storing both model checkpoints requires ~614 MB of drive space.
3. **Colloquial Hinglish Slang:** Highly informal slang may be translated literally.

### Future Scope:
1. **INT8 Model Quantization:** Compress model checkpoints from 300 MB to ~80 MB and accelerate CPU inference by 2–3x.
2. **Offline Speech-to-Speech:** Combine with offline Whisper ASR and VITS speech synthesis.
3. **Domain Fine-Tuning:** Fine-tune on specialized legal and medical parallel corpora.
