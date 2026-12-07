"""
test_gui.py - Unit tests for Tkinter GUI components and event handlers.
"""

import tkinter as tk
import pytest
from src.gui import TranslatorGUI
from src.translator import OfflineTranslator, DIRECTION_HI_TO_EN, DIRECTION_EN_TO_HI
from src.history_manager import HistoryManager


@pytest.fixture(scope="module")
def shared_root():
    """Create a single withdrawn Tkinter root window for the module."""
    root = tk.Tk()
    root.withdraw()
    yield root
    try:
        root.destroy()
    except Exception:
        pass


@pytest.fixture
def gui_instance(shared_root, tmp_path):
    """Fixture providing an initialized TranslatorGUI instance."""
    hist_file = tmp_path / "gui_history.json"
    history_mgr = HistoryManager(history_file=hist_file)
    translator = OfflineTranslator()

    app = TranslatorGUI(root=shared_root, translator=translator, history_manager=history_mgr)
    yield app, shared_root

    # Clean up state for next test
    app.clear_inputs()


def test_gui_initial_state(gui_instance):
    """Verify default initial GUI state and controls."""
    app, root = gui_instance
    assert app.current_direction == DIRECTION_HI_TO_EN
    assert "Hindi" in app.lbl_src_lang.cget("text")
    assert "English" in app.lbl_tgt_lang.cget("text")
    assert app.txt_source.get("1.0", tk.END).strip() == ""
    assert app.txt_target.get("1.0", tk.END).strip() == ""


def test_gui_swap_languages(gui_instance):
    """Verify that swap button inverts direction and updates labels."""
    app, root = gui_instance
    assert app.current_direction == DIRECTION_HI_TO_EN

    # Trigger swap
    app.swap_languages()
    assert app.current_direction == DIRECTION_EN_TO_HI
    assert "English" in app.lbl_src_lang.cget("text")
    assert "Hindi" in app.lbl_tgt_lang.cget("text")

    # Swap back
    app.swap_languages()
    assert app.current_direction == DIRECTION_HI_TO_EN


def test_gui_clear_inputs(gui_instance):
    """Verify clear button empties both source and target editors."""
    app, root = gui_instance
    app.txt_source.insert("1.0", "परीक्षण पाठ")
    app.txt_target.insert("1.0", "Test text")

    assert len(app.txt_source.get("1.0", tk.END).strip()) > 0
    app.clear_inputs()

    assert app.txt_source.get("1.0", tk.END).strip() == ""
    assert app.txt_target.get("1.0", tk.END).strip() == ""
    assert app.lbl_char_count.cget("text") == "0 characters"


def test_gui_character_counter(gui_instance):
    """Verify character count updates dynamically."""
    app, root = gui_instance
    app.txt_source.insert("1.0", "Hello World")
    app._update_char_count()
    assert "11 characters" in app.lbl_char_count.cget("text")


def test_gui_history_integration(gui_instance):
    """Verify history list populates correctly from HistoryManager."""
    app, root = gui_instance
    app.history_manager.add_record("नमस्ते", "Hello", "hi-en", 0.20)
    app._refresh_history_list()

    items = app.tree_history.get_children()
    assert len(items) >= 1
    values = app.tree_history.item(items[0], "values")
    assert values[3] == "नमस्ते"
    assert values[4] == "Hello"
