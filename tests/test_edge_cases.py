"""
test_edge_cases.py - Comprehensive edge case and robustness tests for offline NMT.
"""

import pytest
from src.translator import (
    OfflineTranslator,
    DIRECTION_HI_TO_EN,
    DIRECTION_EN_TO_HI,
)
from src.history_manager import HistoryManager


@pytest.fixture(scope="module")
def translator():
    """Shared OfflineTranslator fixture."""
    return OfflineTranslator()


def test_edge_case_empty_and_whitespace(translator):
    """Verify empty string and various whitespace inputs return safely without crashing."""
    empty_variants = ["", "   ", "\t\t", "\n\n\n", " \t \n "]
    for text in empty_variants:
        res_hi = translator.translate_hi_to_en(text)
        assert res_hi.translated_text == ""
        assert res_hi.latency_seconds == 0.0

        res_en = translator.translate_en_to_hi(text)
        assert res_en.translated_text == ""
        assert res_en.latency_seconds == 0.0


def test_edge_case_very_long_input(translator):
    """Verify that very long inputs are truncated safely without CUDA/CPU memory overflow."""
    long_hindi = "यह एक बहुत लंबा वाक्य है जो बार-बार दोहराया जा रहा है। " * 50
    res = translator.translate_hi_to_en(long_hindi, max_length=128)
    assert len(res.translated_text) > 0
    assert res.latency_seconds > 0


def test_edge_case_hindi_punctuation_and_symbols(translator):
    """Verify Hindi sentences with danda (।), question marks, quotes, and commas."""
    sample = '“क्या आप जानते हैं?” उसने पूछा, “समय बहुत मूल्यवान है!”।'
    res = translator.translate_hi_to_en(sample)
    assert len(res.translated_text) > 0
    # Must produce valid English text without crashing
    assert any(c.isalpha() for c in res.translated_text)


def test_edge_case_english_punctuation_and_symbols(translator):
    """Verify English text with special symbols (@, #, $, %, &, *)."""
    sample = "Discount is 50% for all #students at $25 only! Is it true?"
    res = translator.translate_en_to_hi(sample)
    assert len(res.translated_text) > 0
    # Output should contain Hindi characters
    assert any('\u0900' <= c <= '\u097F' for c in res.translated_text)


def test_edge_case_numbers_and_code_mixed_text(translator):
    """Verify mixed Hindi-English (Hinglish/Code-mixed) and numerical text."""
    mixed_input = "मैं 25 तारीख को AI conference के लिए जा रहा हूँ।"
    res = translator.translate_hi_to_en(mixed_input)
    assert len(res.translated_text) > 0
    # Ensure numbers are preserved or handled
    assert "25" in res.translated_text or "twenty" in res.translated_text.lower()
    assert "ai" in res.translated_text.lower() or "conference" in res.translated_text.lower()


def test_edge_case_repeated_translations_idempotency(translator):
    """Verify translating the identical sentence 3 times produces consistent output."""
    sentence = "सत्यमेव जयते।"
    first = translator.translate_hi_to_en(sentence).translated_text
    second = translator.translate_hi_to_en(sentence).translated_text
    third = translator.translate_hi_to_en(sentence).translated_text

    assert first == second == third
    assert len(first) > 0


def test_edge_case_history_special_characters(tmp_path):
    """Verify that history manager preserves Hindi Devanagari and complex unicode characters."""
    hist_file = tmp_path / "unicode_history.json"
    manager = HistoryManager(history_file=hist_file)

    complex_hindi = "कम्प्यूटर, सॉफ़्टवेयर & कृत्रिम बुद्धिमत्ता (AI) @ 2026!"
    complex_english = "Computer, software & Artificial Intelligence (AI) @ 2026!"

    rec = manager.add_record(complex_hindi, complex_english, "hi-en", 0.15)
    assert rec["id"] == 1

    loaded = manager.get_all()
    assert len(loaded) == 1
    assert loaded[0]["source_text"] == complex_hindi
    assert loaded[0]["translated_text"] == complex_english

