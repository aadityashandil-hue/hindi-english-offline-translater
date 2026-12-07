"""
Setup script to download and verify pretrained MarianMT models for offline translation.

Academic Models:
1. Hindi to English: Helsinki-NLP/opus-mt-hi-en (~315 MB)
2. English to Hindi: Helsinki-NLP/opus-mt-en-hi (~315 MB)

Both models are saved locally into the `models/` directory so the application
can run 100% offline using `local_files_only=True`.
"""

import os
import sys
import shutil
import argparse
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).resolve().parent
MODELS_DIR = BASE_DIR / "models"
HI_EN_DIR = MODELS_DIR / "opus-mt-hi-en"
EN_HI_DIR = MODELS_DIR / "opus-mt-en-hi"

MODEL_MAP = {
    "hi-en": {
        "hub_id": "Helsinki-NLP/opus-mt-hi-en",
        "local_dir": HI_EN_DIR,
        "name": "Hindi -> English",
        "estimated_size_mb": 315
    },
    "en-hi": {
        "hub_id": "Helsinki-NLP/opus-mt-en-hi",
        "local_dir": EN_HI_DIR,
        "name": "English -> Hindi",
        "estimated_size_mb": 315
    }
}


def check_disk_space(required_mb=700):
    """Check available disk space in MB on the project drive."""
    total, used, free = shutil.disk_usage(BASE_DIR)
    free_mb = free / (1024 * 1024)
    free_gb = free / (1024 * 1024 * 1024)
    total_gb = total / (1024 * 1024 * 1024)
    print("=" * 60)
    print("DISK SPACE CHECK")
    print("=" * 60)
    print(f"Target Drive Location: {BASE_DIR}")
    print(f"Total Disk Capacity:   {total_gb:.2f} GB")
    print(f"Available Free Space:  {free_gb:.2f} GB ({free_mb:.0f} MB)")
    print(f"Estimated Required:    ~{required_mb} MB")

    if free_mb < required_mb:
        print(f"\n[ERROR] Insufficient disk space! Need at least {required_mb} MB, but only {free_mb:.0f} MB free.")
        return False, free_mb
    elif free_mb < 1500:
        print(f"\n[WARNING] Free space is relatively low ({free_gb:.2f} GB), but sufficient for the ~{required_mb} MB models.")
    else:
        print(f"\n[OK] Sufficient disk space is available for offline model storage.")
    return True, free_mb


def is_model_downloaded(local_dir):
    """Verify if the necessary files for a MarianMT model exist locally."""
    if not local_dir.exists():
        return False
    required_files = ["config.json", "vocab.json", "source.spm", "target.spm"]
    has_weights = (local_dir / "model.safetensors").exists() or (local_dir / "pytorch_model.bin").exists()
    all_aux = all((local_dir / f).exists() for f in required_files)
    return has_weights and all_aux


def download_and_save_model(model_key):
    """Download a single model from Hugging Face Hub and save locally."""
    meta = MODEL_MAP[model_key]
    hub_id = meta["hub_id"]
    local_dir = meta["local_dir"]
    name = meta["name"]

    print("\n" + "-" * 60)
    print(f"Processing: {name} [{hub_id}]")
    print(f"Destination: {local_dir}")
    print("-" * 60)

    if is_model_downloaded(local_dir):
        print(f"[INFO] Model '{name}' is already downloaded and verified in {local_dir}.")
        return True

    try:
        from transformers import MarianTokenizer, MarianMTModel
    except ImportError:
        print("[ERROR] 'transformers' is not installed. Please run: pip install -r requirements.txt")
        return False

    local_dir.mkdir(parents=True, exist_ok=True)

    print(f"Downloading tokenizer for {name}...")
    tokenizer = MarianTokenizer.from_pretrained(hub_id)
    tokenizer.save_pretrained(local_dir)
    print(f"Tokenizer saved to: {local_dir}")

    print(f"Downloading neural model weights for {name} (~300 MB)...")
    model = MarianMTModel.from_pretrained(hub_id)
    model.save_pretrained(local_dir)
    print(f"Model weights saved to: {local_dir}")

    print("Verifying offline loading with local_files_only=True...")
    offline_tok = MarianTokenizer.from_pretrained(local_dir, local_files_only=True)
    offline_mod = MarianMTModel.from_pretrained(local_dir, local_files_only=True)
    print(f"[SUCCESS] {name} successfully downloaded and verified for 100% offline use!")
    return True


def main():
    parser = argparse.ArgumentParser(description="Download and verify MarianMT models for offline NMT.")
    parser.add_argument("--check-only", action="store_true", help="Only check disk space and model status without downloading.")
    parser.add_argument("--force", action="store_true", help="Bypass interactive confirmation prompt.")
    args = parser.parse_args()

    sufficient, free_mb = check_disk_space(required_mb=700)

    print("\n" + "=" * 60)
    print("CURRENT LOCAL MODEL STATUS")
    print("=" * 60)
    for key, meta in MODEL_MAP.items():
        downloaded = is_model_downloaded(meta["local_dir"])
        status_text = "READY (Locally Available)" if downloaded else "MISSING (Needs Download)"
        print(f"- {meta['name']} ({meta['hub_id']}): {status_text}")

    if args.check_only:
        print("\n[INFO] Check-only mode completed. No models were downloaded.")
        return 0

    if not sufficient:
        print("\n[ERROR] Aborting download due to insufficient disk space.")
        return 1

    all_downloaded = all(is_model_downloaded(meta["local_dir"]) for meta in MODEL_MAP.values())
    if all_downloaded:
        print("\n[ALL SET] Both models are already present locally. Ready for offline inference!")
        return 0

    if not args.force:
        print("\n" + "=" * 60)
        print("CONFIRMATION REQUIRED")
        print("=" * 60)
        print("About to download ~630 MB of pretrained neural network weights from Hugging Face.")
        confirm = input("Do you want to proceed with downloading now? (y/N): ").strip().lower()
        if confirm != "y":
            print("[CANCELLED] Download cancelled by user. Models will not be downloaded.")
            return 0

    success = True
    for key in MODEL_MAP:
        if not download_and_save_model(key):
            success = False

    if success:
        print("\n" + "=" * 60)
        print("SETUP COMPLETE: Both models are saved locally and ready for offline use.")
        print("=" * 60)
        return 0
    else:
        print("\n[FAILURE] One or more models failed to download properly.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

