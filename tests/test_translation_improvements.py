"""
test_translation_improvements.py - Regression tests for proper name handling,
sentence quality normalization, editable output, and history record updates.
"""

import tkinter as tk
import pytest
from pathlib import Path

from src.translator import (
    OfflineTranslator,
    DIRECTION_EN_TO_HI,
    DIRECTION_HI_TO_EN,
    COMMON_NAMES_EN_TO_HI,
    transliterate_name_en_to_hi,
    transliterate_name_hi_to_en,
)
from src.history_manager import HistoryManager
from src.gui import TranslatorGUI


@pytest.fixture(scope="module")
def translator_instance():
    """Shared OfflineTranslator instance."""
    return OfflineTranslator()


# ================= PHASE 1: NAME HANDLING TESTS =================

def test_name_yatin_english_to_hindi(translator_instance):
    """Verify 'My name is Yatin.' translates to 'मेरा नाम यतिन है।'."""
    res = translator_instance.translate("My name is Yatin.", direction=DIRECTION_EN_TO_HI)
    assert "यतिन" in res.translated_text
    assert "मेरा नाम" in res.translated_text
    assert "यिटी" not in res.translated_text
    assert "Yant" not in res.translated_text


def test_name_aaditya_english_to_hindi(translator_instance):
    """Verify 'My name is Aaditya.' translates to 'मेरा नाम आदित्य है।'."""
    res = translator_instance.translate("My name is Aaditya.", direction=DIRECTION_EN_TO_HI)
    assert "आदित्य" in res.translated_text
    assert "मेरा नाम" in res.translated_text
    assert "स्थिरा" not in res.translated_text


def test_i_am_yatin_english_to_hindi(translator_instance):
    """Verify 'I am Yatin.' translates to 'मैं यतिन हूँ।' without gender hallucination."""
    res = translator_instance.translate("I am Yatin.", direction=DIRECTION_EN_TO_HI)
    assert "यतिन" in res.translated_text
    assert "हूँ" in res.translated_text
    assert "लड़की" not in res.translated_text  # ensure no "I am a girl" hallucination


def test_hello_my_name_is_yatin(translator_instance):
    """Verify 'Hello, my name is Yatin.' preserves greeting and name."""
    res = translator_instance.translate("Hello, my name is Yatin.", direction=DIRECTION_EN_TO_HI)
    assert "यतिन" in res.translated_text
    assert "मेरा नाम" in res.translated_text


def test_hindi_to_english_name_yatin(translator_instance):
    """Verify 'मेरा नाम यतिन है।' translates back to 'My name is Yatin.'."""
    res = translator_instance.translate("मेरा नाम यतिन है।", direction=DIRECTION_HI_TO_EN)
    assert "Yatin" in res.translated_text
    assert "My name" in res.translated_text
    assert "Yin" not in res.translated_text


def test_hindi_to_english_name_aaditya(translator_instance):
    """Verify 'मेरा नाम आदित्य है।' translates back to 'My name is Aaditya.'."""
    res = translator_instance.translate("मेरा नाम आदित्य है।", direction=DIRECTION_HI_TO_EN)
    assert "Aaditya" in res.translated_text or "Aditya" in res.translated_text
    assert "firstborn" not in res.translated_text  # ensure no literal root translation


def test_unknown_name_fallback(translator_instance):
    """Verify an unknown foreign name is preserved safely without corrupting into nonsense."""
    res = translator_instance.translate("My name is Zaphod.", direction=DIRECTION_EN_TO_HI)
    assert "Zaphod" in res.translated_text
    assert "मेरा नाम" in res.translated_text


def test_transliterate_helpers():
    """Verify transliteration lookup helpers for known and unknown names."""
    assert transliterate_name_en_to_hi("Yatin") == "यतिन"
    assert transliterate_name_en_to_hi("Rahul") == "राहुल"
    assert transliterate_name_hi_to_en("यतिन") == "Yatin"
    assert transliterate_name_hi_to_en("राहुल") == "Rahul"


# ================= PHASE 2: SENTENCE QUALITY TESTS =================

def test_what_is_your_name_no_windows_live(translator_instance):
    """Verify 'What is your name?' produces natural Hindi and eliminates Windows Live hallucination."""
    res = translator_instance.translate("What is your name?", direction=DIRECTION_EN_TO_HI)
    assert "Windows Live" not in res.translated_text
    assert "कूटशब्द" not in res.translated_text
    assert "नाम" in res.translated_text
    assert "क्या" in res.translated_text


# ================= PHASE 3 & 4: HISTORY & GUI TESTS =================

def test_history_update_record(tmp_path):
    """Verify update_record correctly modifies an existing history entry."""
    hist_file = tmp_path / "test_hist.json"
    mgr = HistoryManager(history_file=hist_file)

    rec = mgr.add_record(
        source_text="My name is Yatin.",
        translated_text="मेरा नाम यतिन है।",
        direction="en-hi",
        latency_seconds=0.25,
    )
    rec_id = rec["id"]

    # Perform update
    success = mgr.update_record(rec_id, "मेरा नाम यतिन है। (संशोधित)")
    assert success is True

    updated_rec = mgr.get_record(rec_id)
    assert updated_rec is not None
    assert updated_rec["translated_text"] == "मेरा नाम यतिन है। (संशोधित)"
    assert updated_rec.get("is_edited") is True
    assert "last_edited" in updated_rec
    # Ensure source text and metadata remained intact
    assert updated_rec["source_text"] == "My name is Yatin."
    assert updated_rec["direction"] == "en-hi"


def test_history_update_record_invalid_id(tmp_path):
    """Verify update_record returns False for a nonexistent record ID."""
    hist_file = tmp_path / "test_hist.json"
    mgr = HistoryManager(history_file=hist_file)
    assert mgr.update_record(999, "Some text") is False


def test_history_update_record_empty_text(tmp_path):
    """Verify update_record rejects empty or whitespace-only edited text."""
    hist_file = tmp_path / "test_hist.json"
    mgr = HistoryManager(history_file=hist_file)
    rec = mgr.add_record("Hello", "नमस्ते", "en-hi")
    assert mgr.update_record(rec["id"], "   ") is False


@pytest.fixture(scope="module")
def gui_shared_root():
    """Create a single withdrawn Tkinter root window for GUI tests."""
    root = tk.Tk()
    root.withdraw()
    yield root
    try:
        root.destroy()
    except Exception:
        pass


def test_gui_editable_target_and_save_edit(gui_shared_root, tmp_path, monkeypatch):
    """Verify GUI target area is editable, Copy reads edited text, and Save Edit updates history."""
    # Mock tkinter messageboxes so automated tests do not open modal dialog popups
    monkeypatch.setattr("tkinter.messagebox.showinfo", lambda *a, **k: None)
    monkeypatch.setattr("tkinter.messagebox.showwarning", lambda *a, **k: None)
    monkeypatch.setattr("tkinter.messagebox.showerror", lambda *a, **k: None)

    hist_file = tmp_path / "gui_edit_test.json"
    mgr = HistoryManager(history_file=hist_file)
    translator = OfflineTranslator()

    app = TranslatorGUI(root=gui_shared_root, translator=translator, history_manager=mgr)

    # 1. Simulate completed translation payload
    fake_rec = mgr.add_record("My name is Yatin.", "मेरा नाम यतिन है।", "en-hi", 0.22)
    fake_payload = (
        type("Result", (), {
            "source_text": "My name is Yatin.",
            "translated_text": "मेरा नाम यतिन है।",
            "direction": "en-hi",
            "latency_seconds": 0.22,
        })(),
        fake_rec["id"],
    )
    app._handle_translation_result("SUCCESS", fake_payload)

    # Verify active history ID was recorded
    assert app.active_history_id == fake_rec["id"]
    assert "मेरा नाम यतिन है।" in app.txt_target.get("1.0", tk.END)

    # 2. Simulate manual user edit in the target box
    app.txt_target.delete("1.0", tk.END)
    app.txt_target.insert("1.0", "मेरा नाम यतिन शांडिल्य है।")

    # 3. Test Save Edit
    app.save_edited_translation()

    # Verify history file was updated
    updated_rec = mgr.get_record(fake_rec["id"])
    assert updated_rec["translated_text"] == "मेरा नाम यतिन शांडिल्य है।"
    assert updated_rec["is_edited"] is True

    # 4. Test Save Edit when no active record exists
    app.clear_inputs()
    assert app.active_history_id is None
    # Calling save_edited_translation should handle gracefully without crashing
    app.txt_target.insert("1.0", "Some random text")
    app.save_edited_translation()
