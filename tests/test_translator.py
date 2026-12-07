"""
test_translator.py - Unit tests for the offline NMT inference interface.
"""

import pytest
from src.translator import (
    OfflineTranslator,
    TranslationResult,
    DIRECTION_HI_TO_EN,
    DIRECTION_EN_TO_HI,
)


@pytest.fixture(scope="module")
def translator():
    """Shared OfflineTranslator fixture for testing."""
    return OfflineTranslator()


def test_empty_input(translator):
    """Verify empty and whitespace inputs return clean empty results without error."""
    res1 = translator.translate("", DIRECTION_HI_TO_EN)
    assert res1.translated_text == ""
    assert res1.latency_seconds == 0.0

    res2 = translator.translate("   \n\t  ", DIRECTION_EN_TO_HI)
    assert res2.translated_text == ""
    assert res2.latency_seconds == 0.0


def test_invalid_direction_raises(translator):
    """Verify unsupported direction raises ValueError."""
    with pytest.raises(ValueError, match="Unsupported direction"):
        translator.translate("Hello", direction="spanish-german")


def test_hindi_to_english_translation(translator):
    """Verify Hindi to English translation accuracy and metadata."""
    result = translator.translate_hi_to_en("नमस्ते, आप कैसे हैं?")
    assert isinstance(result, TranslationResult)
    assert len(result.translated_text) > 0
    assert "Hello" in result.translated_text or "how are you" in result.translated_text.lower()
    assert result.direction == DIRECTION_HI_TO_EN
    assert result.latency_seconds > 0.0


def test_english_to_hindi_translation(translator):
    """Verify English to Hindi translation accuracy and metadata."""
    result = translator.translate_en_to_hi("Hello, how are you?")
    assert isinstance(result, TranslationResult)
    assert len(result.translated_text) > 0
    assert result.direction == DIRECTION_EN_TO_HI
    assert result.latency_seconds > 0.0


def test_long_input_handling(translator):
    """Verify that long texts are safely truncated without crashing."""
    long_en_text = "This is a computer science project. " * 30
    result = translator.translate_en_to_hi(long_en_text, max_length=64)
    assert len(result.translated_text) > 0
    assert result.latency_seconds > 0.0


def test_batch_translate(translator):
    """Verify batch translation over a list of sentences."""
    sentences = ["Good morning.", "Thank you."]
    results = translator.batch_translate(sentences, direction=DIRECTION_EN_TO_HI)
    assert len(results) == 2
    for r in results:
        assert len(r.translated_text) > 0

