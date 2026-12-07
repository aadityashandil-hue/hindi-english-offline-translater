"""
test_evaluation.py - Unit tests for academic evaluation metrics and dataset loader.
"""

import pytest
from pathlib import Path
from evaluate import (
    load_benchmark_dataset,
    compute_category_breakdown,
    run_evaluation_direction,
    DEFAULT_TEST_FILE,
)
from src.translator import OfflineTranslator, DIRECTION_HI_TO_EN


def test_load_benchmark_dataset():
    """Verify that the parallel reference dataset loads correctly."""
    dataset = load_benchmark_dataset(DEFAULT_TEST_FILE)
    assert len(dataset) >= 50

    # Verify all expected categories are present
    expected_categories = {
        "General conversation",
        "Daily life",
        "Education",
        "Technology",
        "Robotics",
        "Science",
        "Travel",
        "Common questions",
    }
    dataset_categories = {item["category"] for item in dataset}
    assert expected_categories.issubset(dataset_categories)

    # Check structure of the first item
    first = dataset[0]
    assert "id" in first
    assert "hindi" in first and len(first["hindi"]) > 0
    assert "english" in first and len(first["english"]) > 0


def test_missing_dataset_raises_error(tmp_path):
    """Verify missing file raises FileNotFoundError."""
    nonexistent = tmp_path / "does_not_exist.json"
    with pytest.raises(FileNotFoundError):
        load_benchmark_dataset(nonexistent)


def test_corrupted_dataset_raises_error(tmp_path):
    """Verify invalid JSON raises ValueError."""
    bad_file = tmp_path / "bad.json"
    bad_file.write_text("{ not json", encoding="utf-8")
    with pytest.raises(ValueError):
        load_benchmark_dataset(bad_file)


def test_evaluation_execution_on_subset():
    """Verify evaluation runs cleanly on a small subset of sentence pairs."""
    translator = OfflineTranslator()
    mini_dataset = [
        {
            "id": 1,
            "category": "General conversation",
            "hindi": "नमस्ते, आप कैसे हैं?",
            "english": "Hello, how are you?",
        },
        {
            "id": 2,
            "category": "Education",
            "hindi": "मेरा नाम राहुल है।",
            "english": "My name is Rahul.",
        },
    ]

    results = run_evaluation_direction(translator, mini_dataset, DIRECTION_HI_TO_EN)
    assert results["total_evaluated"] == 2
    assert results["bleu_score"] >= 0.0
    assert results["chrf_score"] >= 0.0
    assert results["average_latency_seconds"] > 0.0
    assert len(results["samples"]) == 2

    # Check category breakdown
    breakdown = compute_category_breakdown(results["samples"])
    assert "General conversation" in breakdown
    assert "Education" in breakdown

