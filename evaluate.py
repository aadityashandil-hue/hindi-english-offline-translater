"""
evaluate.py - Academic Benchmark & Evaluation Suite for Hindi <-> English Offline NMT.

Academic Level: Final-Year Project
Author: AI-Based Hindi-English Offline Translator Team

Core Metrics:
1. BLEU (Bilingual Evaluation Understudy): Measures n-gram precision against reference translations.
2. chrF++ (Character n-gram F-score with word n-grams): Evaluates character-level and morphologically
   rich language features (particularly important for Devanagari Hindi).

Key Capabilities:
- Evaluates both translation directions (Hindi -> English and English -> Hindi).
- Operates 100% offline using local MarianMT models (local_files_only=True).
- Records per-sentence predictions, categories, reference matches, and latency.
- Computes aggregate corpus BLEU and chrF++ via SacreBLEU.
- Saves structured results in `data/evaluation_results.json`.
- Outputs a formatted academic report suitable for college project presentation.
"""

import os
import sys
import json
import time
import argparse
from pathlib import Path
from typing import Dict, List, Any
import sacrebleu

from src.translator import (
    OfflineTranslator,
    DIRECTION_HI_TO_EN,
    DIRECTION_EN_TO_HI,
)
from src.model_manager import get_default_model_manager

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DEFAULT_TEST_FILE = DATA_DIR / "test_reference.json"
RESULTS_FILE = DATA_DIR / "evaluation_results.json"


def load_benchmark_dataset(file_path: Path) -> List[Dict[str, Any]]:
    """
    Load and validate the reference parallel dataset from JSON.
    
    Args:
        file_path: Path to the test_reference.json file.
        
    Returns:
        List of reference pairs.
    """
    if not file_path.is_file():
        raise FileNotFoundError(
            f"Reference dataset not found at: {file_path}\n"
            "Please ensure 'data/test_reference.json' exists."
        )

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"Corrupted or invalid JSON in {file_path}: {e}") from e

    if not isinstance(data, list) or len(data) == 0:
        raise ValueError(f"Dataset in {file_path} must be a non-empty list of sentence pairs.")

    # Validate schema
    valid_records = []
    for idx, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            continue
        hindi = item.get("hindi", "").strip()
        english = item.get("english", "").strip()
        category = item.get("category", "General")
        item_id = item.get("id", idx)

        if hindi and english:
            valid_records.append({
                "id": item_id,
                "category": category,
                "hindi": hindi,
                "english": english,
            })

    if not valid_records:
        raise ValueError(f"No valid bilingual records found in {file_path}.")

    return valid_records


def run_evaluation_direction(
    translator: OfflineTranslator,
    dataset: List[Dict[str, Any]],
    direction: str,
) -> Dict[str, Any]:
    """
    Run evaluation for a single translation direction.
    
    Args:
        translator: OfflineTranslator instance.
        dataset: List of parallel benchmark records.
        direction: 'hi-en' or 'en-hi'.
        
    Returns:
        Dictionary containing BLEU, chrF++, latency, and detailed sample outputs.
    """
    is_hi_to_en = (direction == DIRECTION_HI_TO_EN)
    dir_label = "Hindi -> English" if is_hi_to_en else "English -> Hindi"

    sources: List[str] = []
    references: List[str] = []
    hypotheses: List[str] = []
    latencies: List[float] = []
    detailed_samples: List[Dict[str, Any]] = []

    print(f"\n[Evaluating {dir_label}] ({len(dataset)} sentence pairs)...")

    for i, item in enumerate(dataset, start=1):
        if is_hi_to_en:
            src = item["hindi"]
            ref = item["english"]
        else:
            src = item["english"]
            ref = item["hindi"]

        # Perform offline inference
        res = translator.translate(src, direction=direction)
        hyp = res.translated_text
        lat = res.latency_seconds

        sources.append(src)
        references.append(ref)
        hypotheses.append(hyp)
        latencies.append(lat)

        detailed_samples.append({
            "id": item["id"],
            "category": item["category"],
            "source": src,
            "reference": ref,
            "hypothesis": hyp,
            "latency_seconds": round(lat, 4),
        })

        if i % 10 == 0 or i == len(dataset):
            print(f"  Processed {i}/{len(dataset)} sentences...")

    # Calculate corpus BLEU score (SacreBLEU standard)
    # sacrebleu expects references as a list of lists: [[ref1, ref2, ...]]
    bleu_result = sacrebleu.corpus_bleu(hypotheses, [references])
    bleu_score = round(bleu_result.score, 2)

    # Calculate corpus chrF++ score (character n-grams + word n-grams with word_order=2)
    chrf_result = sacrebleu.corpus_chrf(hypotheses, [references], word_order=2)
    chrf_score = round(chrf_result.score, 2)

    avg_latency = round(sum(latencies) / len(latencies), 4) if latencies else 0.0
    total_time = round(sum(latencies), 2)

    return {
        "direction": direction,
        "direction_label": dir_label,
        "total_evaluated": len(dataset),
        "bleu_score": bleu_score,
        "chrf_score": chrf_score,
        "average_latency_seconds": avg_latency,
        "total_inference_time_seconds": total_time,
        "device": str(translator.model_manager.get_device()),
        "samples": detailed_samples,
    }


def compute_category_breakdown(samples: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """
    Compute BLEU and chrF scores broken down by topical category.
    """
    categories: Dict[str, Dict[str, List[str]]] = {}
    for s in samples:
        cat = s["category"]
        if cat not in categories:
            categories[cat] = {"hyps": [], "refs": []}
        categories[cat]["hyps"].append(s["hypothesis"])
        categories[cat]["refs"].append(s["reference"])

    breakdown = {}
    for cat, data in categories.items():
        if len(data["hyps"]) > 0:
            b = sacrebleu.corpus_bleu(data["hyps"], [data["refs"]]).score
            c = sacrebleu.corpus_chrf(data["hyps"], [data["refs"]], word_order=2).score
            breakdown[cat] = {
                "count": len(data["hyps"]),
                "bleu": round(b, 2),
                "chrf": round(c, 2),
            }
    return breakdown


def print_academic_report(
    hi_en_results: Dict[str, Any],
    en_hi_results: Dict[str, Any],
    hi_en_categories: Dict[str, Dict[str, Any]],
    en_hi_categories: Dict[str, Dict[str, Any]],
):
    """
    Print a cleanly formatted academic evaluation report to the console.
    """
    print("\n" + "=" * 78)
    print("      AI-BASED HINDI-ENGLISH OFFLINE NMT — ACADEMIC EVALUATION REPORT")
    print("=" * 78)
    print(f"Hardware Compute Device: {hi_en_results.get('device', 'cpu').upper()}")
    print(f"Total Parallel Test Sentences: {hi_en_results['total_evaluated']}")
    print(f"Evaluation Methodology: SacreBLEU (Corpus BLEU & chrF++ with word_order=2)")
    print(f"Offline Execution Guarantee: local_files_only=True (Zero external APIs)")
    print("-" * 78)

    print("\nOVERALL METRIC SUMMARY:")
    print("-" * 78)
    print(f"{'Direction':<26} | {'Evaluated':<10} | {'BLEU Score':<12} | {'chrF++ Score':<14} | {'Avg Latency'}")
    print("-" * 78)
    print(
        f"{hi_en_results['direction_label']:<26} | "
        f"{hi_en_results['total_evaluated']:<10} | "
        f"{hi_en_results['bleu_score']:<12.2f} | "
        f"{hi_en_results['chrf_score']:<14.2f} | "
        f"{hi_en_results['average_latency_seconds']:.4f}s"
    )
    print(
        f"{en_hi_results['direction_label']:<26} | "
        f"{en_hi_results['total_evaluated']:<10} | "
        f"{en_hi_results['bleu_score']:<12.2f} | "
        f"{en_hi_results['chrf_score']:<14.2f} | "
        f"{en_hi_results['average_latency_seconds']:.4f}s"
    )
    print("-" * 78)

    print("\nCATEGORY-WISE BREAKDOWN (Hindi -> English):")
    print("-" * 78)
    print(f"{'Category':<26} | {'Count':<8} | {'BLEU':<10} | {'chrF++'}")
    print("-" * 78)
    for cat, vals in hi_en_categories.items():
        print(f"{cat:<26} | {vals['count']:<8} | {vals['bleu']:<10.2f} | {vals['chrf']:.2f}")
    print("-" * 78)

    print("\nSAMPLE TRANSLATION COMPARISONS:")
    print("-" * 78)
    for sample in hi_en_results["samples"][:3]:
        print(f"[{sample['category']}] ID #{sample['id']}")
        print(f"  Source (Hi):     {sample['source']}")
        print(f"  Reference (En):  {sample['reference']}")
        print(f"  Prediction (En): {sample['hypothesis']}")
        print(f"  Latency:         {sample['latency_seconds']}s\n")

    for sample in en_hi_results["samples"][:3]:
        print(f"[{sample['category']}] ID #{sample['id']}")
        print(f"  Source (En):     {sample['source']}")
        print(f"  Reference (Hi):  {sample['reference']}")
        print(f"  Prediction (Hi): {sample['hypothesis']}")
        print(f"  Latency:         {sample['latency_seconds']}s\n")
    print("=" * 78)


def main():
    parser = argparse.ArgumentParser(description="Academic evaluation for Hindi-English offline NMT.")
    parser.add_argument(
        "--dataset",
        type=Path,
        default=DEFAULT_TEST_FILE,
        help="Path to parallel test JSON dataset.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Limit number of sentences to evaluate (for quick dry-runs).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=RESULTS_FILE,
        help="Path to save evaluation results JSON.",
    )
    args = parser.parse_args()

    print(f"Loading benchmark dataset from: {args.dataset}")
    dataset = load_benchmark_dataset(args.dataset)

    if args.limit and args.limit > 0:
        dataset = dataset[:args.limit]
        print(f"[INFO] Limited evaluation to first {len(dataset)} records.")

    print(f"Initializing offline translator with local MarianMT models...")
    translator = OfflineTranslator()

    # Evaluate Hindi -> English
    hi_en_results = run_evaluation_direction(translator, dataset, DIRECTION_HI_TO_EN)
    hi_en_categories = compute_category_breakdown(hi_en_results["samples"])

    # Evaluate English -> Hindi
    en_hi_results = run_evaluation_direction(translator, dataset, DIRECTION_EN_TO_HI)
    en_hi_categories = compute_category_breakdown(en_hi_results["samples"])

    # Prepare structured results payload
    evaluation_payload = {
        "metadata": {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "dataset_file": str(args.dataset),
            "total_pairs": len(dataset),
            "framework": "MarianMT / Hugging Face Transformers",
            "metrics_engine": "SacreBLEU",
            "models": {
                "hi-en": "Helsinki-NLP/opus-mt-hi-en (local)",
                "en-hi": "Helsinki-NLP/opus-mt-en-hi (local)",
            },
            "device": str(translator.model_manager.get_device()),
            "offline_mode": True,
        },
        "hindi_to_english": {
            "bleu_score": hi_en_results["bleu_score"],
            "chrf_score": hi_en_results["chrf_score"],
            "average_latency_seconds": hi_en_results["average_latency_seconds"],
            "total_inference_time_seconds": hi_en_results["total_inference_time_seconds"],
            "category_breakdown": hi_en_categories,
            "samples": hi_en_results["samples"],
        },
        "english_to_hindi": {
            "bleu_score": en_hi_results["bleu_score"],
            "chrf_score": en_hi_results["chrf_score"],
            "average_latency_seconds": en_hi_results["average_latency_seconds"],
            "total_inference_time_seconds": en_hi_results["total_inference_time_seconds"],
            "category_breakdown": en_hi_categories,
            "samples": en_hi_results["samples"],
        },
    }

    # Save to JSON
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(evaluation_payload, f, indent=2, ensure_ascii=False)
    print(f"\n[SAVED] Comprehensive evaluation results saved to: {args.output}")

    # Display academic report
    print_academic_report(
        hi_en_results,
        en_hi_results,
        hi_en_categories,
        en_hi_categories,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

