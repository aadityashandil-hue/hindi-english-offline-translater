# Technology & Model Reference Specification
## Offline Hindi-English Neural Machine Translation System

> **Application Root:** `D:\YATIN FOLDER`  
> **Standalone Distribution:** `D:\YATIN FOLDER\dist\HindiEnglishTranslator`  
> **Target OS:** Windows 10 / Windows 11 (64-bit AMD64)  
> **Verification Status:** Fully Verified (52/52 Tests Passing)  

---

## 1. System Environment Specifications

| Component | Verified Version | Notes |
| :--- | :--- | :--- |
| **Operating System** | Windows 11 Home / Pro (64-bit) | AMD64 Architecture |
| **Python Runtime** | 3.13.1 (64-bit) | Embedded inside distribution |
| **Deep Learning Framework** | PyTorch 2.14.0+cpu | CPU-optimized binary (No CUDA required) |
| **NLP Library** | Hugging Face Transformers 5.23.0 | Sequence-to-sequence MarianMT support |
| **Tokenization Engine** | SentencePiece 0.2.3 | Byte-Pair Encoding subword tokenizer |
| **Morphological Preprocessor**| Sacremoses 0.2.0 | Moses-compatible text normalizer |
| **Evaluation Framework** | SacreBLEU 2.6.0 | Standardized BLEU & chrF++ calculation |
| **Clipboard Utility** | Pyperclip 1.11.0 | Cross-platform clipboard integration |
| **Packaging Framework** | PyInstaller 6.22.3 | Standalone `--onedir` execution |
| **Automated Testing** | Pytest 9.2.0 | 52 automated tests suite |
| **Database Engine** | SQLite 3 | Embedded zero-config relational storage |

---

## 2. Neural Machine Translation Model Specifications

### 2.1 Hindi-to-English Model (`opus-mt-hi-en`)
- **Model Identifier:** `Helsinki-NLP/opus-mt-hi-en`
- **Model Path (Dev):** `D:\YATIN FOLDER\models\opus-mt-hi-en`
- **Model Path (Dist):** `dist\HindiEnglishTranslator\models\opus-mt-hi-en`
- **Total Directory Size:** 291.95 MB (306,128,491 bytes) across 7 files
- **Weight File:** `model.safetensors` (288.02 MB / 302,007,816 bytes)
- **Architecture:** MarianMT (Symmetric Encoder-Decoder Transformer)
- **Encoder Blocks:** 6 layers
- **Decoder Blocks:** 6 layers
- **Attention Heads:** 8 heads per layer
- **Head Dimension ($d_k$):** 64 ($512 / 8$)
- **Embedding Dimension ($d_{\text{model}}$):** 512
- **Feed-Forward Dimension ($d_{\text{ff}}$):** 2048
- **Total Parameters:** Approximately 74,432,512 parameters
- **Vocabulary File:** `vocab.json` (61,127 tokens)
- **Source Tokenizer Model:** `source.spm` (SentencePiece Unigram/BPE)
- **Target Tokenizer Model:** `target.spm` (SentencePiece Unigram/BPE)

### 2.2 English-to-Hindi Model (`opus-mt-en-hi`)
- **Model Identifier:** `Helsinki-NLP/opus-mt-en-hi`
- **Model Path (Dev):** `D:\YATIN FOLDER\models\opus-mt-en-hi`
- **Model Path (Dist):** `dist\HindiEnglishTranslator\models\opus-mt-en-hi`
- **Total Directory Size:** 293.61 MB (307,872,015 bytes) across 7 files
- **Weight File:** `model.safetensors` (289.64 MB / 303,710,724 bytes)
- **Architecture:** MarianMT (Symmetric Encoder-Decoder Transformer)
- **Encoder Blocks:** 6 layers
- **Decoder Blocks:** 6 layers
- **Attention Heads:** 8 heads per layer
- **Head Dimension ($d_k$):** 64 ($512 / 8$)
- **Embedding Dimension ($d_{\text{model}}$):** 512
- **Feed-Forward Dimension ($d_{\text{ff}}$):** 2048
- **Total Parameters:** Approximately 74,475,520 parameters
- **Vocabulary File:** `vocab.json` (61,950 tokens)
- **Source Tokenizer Model:** `source.spm` (SentencePiece Unigram/BPE)
- **Target Tokenizer Model:** `target.spm` (SentencePiece Unigram/BPE)

---

## 3. Inference & Generation Hyperparameters

| Hyperparameter | Configured Value | Academic Rationale |
| :--- | :--- | :--- |
| **`num_beams`** | `4` | Explores 4 candidate paths; optimal trade-off between fluency and CPU latency. |
| **`max_length`** | `512` | Restricts generation length; prevents runaway loops and matches positional limit. |
| **`early_stopping`** | `True` | Halts beam expansion once all $k$ beams emit `</s>` (EOS token). |
| **`length_penalty`** | `1.0` | Balanced exponential penalty; neither unfairly prefers long nor short sentences. |
| **`local_files_only`** | `True` | Strictly prevents remote network queries to Hugging Face Hub. |
| **PyTorch Context** | `torch.inference_mode()` | Disables autograd tracking and intermediate tensor versioning. |

---

## 4. Benchmark Evaluation Results (`data/evaluation_results.json`)

Evaluated against human-annotated parallel corpus (`data/test_reference.json`) with **54 parallel sentence pairs**:

```json
{
  "dataset_size": 54,
  "hindi_to_english": {
    "bleu": 47.28,
    "chrf": 64.98,
    "avg_latency_sec": 0.2326,
    "metric_settings": {
      "metric": "sacrebleu",
      "version": "2.6.0"
    }
  },
  "english_to_hindi": {
    "bleu": 21.46,
    "chrf": 51.52,
    "avg_latency_sec": 0.2466,
    "metric_settings": {
      "metric": "sacrebleu",
      "version": "2.6.0"
    }
  }
}
```

---

## 5. Standalone Distribution File Structure & Sizes

| Path | File / Folder Name | Exact Size | Purpose |
| :--- | :--- | :--- | :--- |
| `dist/HindiEnglishTranslator/` | `HindiEnglishTranslator.exe` | 74.15 MB (77,753,491 bytes) | Standalone launcher & native bootloader |
| `dist/HindiEnglishTranslator/` | `_internal/` | 801.95 MB | Python runtime, PyTorch CPU, DLLs, libraries |
| `dist/HindiEnglishTranslator/` | `models/` | 585.57 MB | Pretrained SafeTensors models and vocabularies |
| `dist/HindiEnglishTranslator/` | `data/` | < 1 MB | Writable SQLite history database (`history.db`) |
| **Total Distribution Folder** | `dist/HindiEnglishTranslator/` | **1,461.67 MB (~1.43 GB)** | **Complete self-contained portable application** |

---

## 6. Official Commands Reference

### 6.1 Pytest Automated Test Execution
To run the complete automated test suite (52 tests):
```powershell
pytest -v
```
Quick summary run:
```powershell
pytest -q
```
Expected Output:
```
.................................................... [100%]
52 passed in 26.25s
```

### 6.2 Standalone PyInstaller Packaging Command
The exact command used to build the production executable:
```powershell
pyinstaller `
    --noconfirm `
    --onedir `
    --windowed `
    --name "HindiEnglishTranslator" `
    --collect-all transformers `
    --collect-all sentencepiece `
    --collect-all sacremoses `
    --collect-all torch `
    --exclude-module torchvision `
    --hidden-import "src.model_manager" `
    --hidden-import "src.translator" `
    --hidden-import "src.history_manager" `
    --hidden-import "src.gui" `
    main.py
```

### 6.3 Benchmark Evaluation Script
To run the full BLEU and chrF++ quantitative evaluation:
```powershell
python evaluate.py
```
This loads the 54 reference sentences, performs bidirectional inferences, records latency, and updates `data/evaluation_results.json`.
