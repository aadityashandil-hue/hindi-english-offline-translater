"""
test_quality_regression.py - Regression tests on linguistic phenomena dataset.
"""

import json
from pathlib import Path
import pytest
from src.translator import OfflineTranslator

REGRESSION_FILE = Path(__file__).resolve().parent.parent / "data" / "quality_regression.json"


@pytest.fixture(scope="module")
def translator():
    return OfflineTranslator()


def test_quality_regression_dataset_integrity():
    """Verify quality regression dataset contains at least 20 valid items."""
    assert REGRESSION_FILE.exists()
    with open(REGRESSION_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert len(data) >= 20
    for item in data:
        assert "hindi" in item and len(item["hindi"]) > 0
        assert "english" in item and len(item["english"]) > 0
        assert "category" in item
        assert "tested_phenomena" in item


def test_observed_case_1_translation(translator):
    """
    Verify Case 1: 'मुझे आज स्कूल जाना है।'
    Expected meaning: 'I have to go to school today.'
    Ensures 'today' and complete grammar ('go to school') are present.
    """
    res = translator.translate_hi_to_en("मुझे आज स्कूल जाना है।")
    text_lower = res.translated_text.lower()
    assert "today" in text_lower, f"Missing 'today' in: {res.translated_text}"
    assert "school" in text_lower, f"Missing 'school' in: {res.translated_text}"
    assert "go to school" in text_lower or "have to go" in text_lower, (
        f"Incomplete grammar in: {res.translated_text}"
    )


def test_observed_case_2_translation(translator):
    """
    Verify Case 2: 'I am going to school today.'
    Expected meaning: 'मैं आज स्कूल जा रहा हूँ।'
    Ensures 'आज' and present continuous ('जा रहा हूँ') are present.
    """
    res = translator.translate_en_to_hi("I am going to school today.")
    text = res.translated_text
    assert "आज" in text, f"Missing 'आज' (today) in: {text}"
    assert "स्कूल" in text, f"Missing 'स्कूल' (school) in: {text}"
    assert "जा रहा" in text, f"Expected continuous aspect 'जा रहा' in: {text}"

