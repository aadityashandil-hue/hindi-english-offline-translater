"""
test_history_manager.py - Unit tests for persistent JSON history tracking.
"""

import sys
from pathlib import Path
from src.history_manager import HistoryManager, get_default_history_file


def test_history_creation_and_add(tmp_path):
    """Verify adding records saves to JSON and assigns incremental IDs."""
    history_file = tmp_path / "test_history.json"
    manager = HistoryManager(history_file=history_file)

    assert manager.count() == 0
    assert manager.get_all() == []

    rec1 = manager.add_record(
        source_text="नमस्ते",
        translated_text="Hello",
        direction="hi-en",
        latency_seconds=0.25,
    )

    assert rec1["id"] == 1
    assert rec1["source_text"] == "नमस्ते"
    assert rec1["translated_text"] == "Hello"
    assert manager.count() == 1

    rec2 = manager.add_record(
        source_text="मेरा नाम राहुल है।",
        translated_text="My name is Rahul.",
        direction="hi-en",
        latency_seconds=0.30,
    )

    assert rec2["id"] == 2
    assert manager.count() == 2


def test_history_recent_and_ordering(tmp_path):
    """Verify get_recent returns items in newest-first order."""
    history_file = tmp_path / "test_history.json"
    manager = HistoryManager(history_file=history_file)

    manager.add_record("One", "एक", "en-hi")
    manager.add_record("Two", "दो", "en-hi")
    manager.add_record("Three", "तीन", "en-hi")

    recent = manager.get_recent(limit=2)
    assert len(recent) == 2
    assert recent[0]["source_text"] == "Three"
    assert recent[1]["source_text"] == "Two"


def test_clear_history(tmp_path):
    """Verify clearing history resets the store to empty."""
    history_file = tmp_path / "test_history.json"
    manager = HistoryManager(history_file=history_file)

    manager.add_record("Test", "परीक्षण", "en-hi")
    assert manager.count() == 1

    assert manager.clear_history() is True
    assert manager.count() == 0
    assert manager.get_all() == []


def test_corrupted_file_recovery(tmp_path):
    """Verify corrupted JSON gracefully initializes an empty list rather than crashing."""
    history_file = tmp_path / "corrupt_history.json"
    history_file.write_text("{ this is invalid json content !!! }", encoding="utf-8")

    manager = HistoryManager(history_file=history_file)
    assert manager.get_all() == []
    assert manager.count() == 0

    # Adding a record should overwrite the corrupted state cleanly
    rec = manager.add_record("Safe", "सुरक्षित", "en-hi")
    assert rec["id"] == 1
    assert manager.count() == 1


def test_default_history_file_unfrozen():
    """Verify default history file resolves to project_root/data/history.json when unfrozen."""
    history_file = get_default_history_file()
    expected = Path(__file__).resolve().parent.parent / "data" / "history.json"
    assert history_file == expected


def test_default_history_file_frozen(monkeypatch, tmp_path):
    """Verify default history file resolves next to sys.executable in PyInstaller frozen mode."""
    fake_exe = tmp_path / "dist" / "main.exe"
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "executable", str(fake_exe))

    history_file = get_default_history_file()
    assert history_file == tmp_path / "dist" / "data" / "history.json"

    manager = HistoryManager()
    assert manager.history_file == tmp_path / "dist" / "data" / "history.json"
    # Ensure the parent data/ directory was created
    assert (tmp_path / "dist" / "data").exists()

