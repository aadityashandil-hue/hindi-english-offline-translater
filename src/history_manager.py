"""
history_manager.py - Persistent JSON-based storage for translation logs.

Academic Level: Final-Year Project
Author: AI-Based Hindi-English Offline Translator Team

Key Responsibilities:
1. Store translation records (source text, translated text, direction, timestamp, latency).
2. Save records into `data/history.json` with UTF-8 encoding (ensuring Hindi characters display properly).
3. Gracefully handle missing, empty, or corrupted JSON history files.
4. Provide methods to add, retrieve, filter, and clear history.
"""

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional, Any


def get_default_history_file() -> Path:
    """
    Resolve the default path for the translation history JSON file.

    When running in PyInstaller frozen mode (executable mode):
        Resolves to '<executable_dir>/data/history.json', ensuring runtime history
        is stored in a writable external directory adjacent to the executable,
        rather than inside PyInstaller's private temporary or _internal folder.

    When running in standard Python development mode:
        Resolves to '<project_root>/data/history.json'.

    Returns:
        Path to the history JSON file.
    """
    if getattr(sys, "frozen", False):
        base_dir = Path(sys.executable).resolve().parent
    else:
        base_dir = Path(__file__).resolve().parent.parent
    return base_dir / "data" / "history.json"


class HistoryManager:
    """
    Manages translation session history persisted in a local JSON file.
    """

    def __init__(self, history_file: Optional[Path] = None):
        """
        Initialize HistoryManager with a target JSON file path.
        
        Args:
            history_file: Optional Path to the JSON history file.
                          Defaults to '<project_root>/data/history.json' or
                          '<exe_dir>/data/history.json' when frozen.
        """
        if history_file is None:
            self.history_file = get_default_history_file()
        else:
            self.history_file = Path(history_file)

        # Ensure parent directory (data/) exists
        self.history_file.parent.mkdir(parents=True, exist_ok=True)

    def _read_raw(self) -> List[Dict[str, Any]]:
        """
        Read and parse the JSON history file.
        Safely returns an empty list if file is missing, empty, or corrupt.
        """
        if not self.history_file.exists():
            return []

        try:
            with open(self.history_file, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if not content:
                    return []
                data = json.loads(content)
                if isinstance(data, list):
                    return data
                return []
        except (json.JSONDecodeError, OSError) as e:
            # In case of corruption, safely fall back to an empty list
            print(f"[WARNING] History file corrupted or unreadable ({e}). Initializing empty history.")
            return []

    def _write_raw(self, records: List[Dict[str, Any]]) -> bool:
        """
        Write the list of records to the JSON history file with UTF-8 encoding.
        """
        try:
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump(records, f, indent=2, ensure_ascii=False)
            return True
        except OSError as e:
            print(f"[ERROR] Failed to write history file: {e}")
            return False

    def add_record(
        self,
        source_text: str,
        translated_text: str,
        direction: str,
        latency_seconds: float = 0.0,
    ) -> Dict[str, Any]:
        """
        Add a new translation record to history.
        
        Args:
            source_text: The original text.
            translated_text: The output translated text.
            direction: Translation direction ('hi-en' or 'en-hi').
            latency_seconds: Translation inference time.
            
        Returns:
            The created record dict.
        """
        # Skip saving empty records
        if not source_text.strip() and not translated_text.strip():
            return {}

        records = self._read_raw()

        # Compute next incremental ID
        next_id = (records[-1].get("id", 0) + 1) if records else 1

        record = {
            "id": next_id,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "source_text": source_text.strip(),
            "translated_text": translated_text.strip(),
            "direction": direction,
            "latency_seconds": round(latency_seconds, 4),
        }

        records.append(record)
        self._write_raw(records)
        return record

    def update_record(self, record_id: int, new_translated_text: str) -> bool:
        """
        Update the translated text of an existing history record by ID.
        
        Args:
            record_id: Unique record ID to update.
            new_translated_text: The user-edited translation text.
            
        Returns:
            True if the record was found and updated, False otherwise.
        """
        if not new_translated_text or not new_translated_text.strip():
            return False

        records = self._read_raw()
        updated = False
        for rec in records:
            if rec.get("id") == record_id:
                rec["translated_text"] = new_translated_text.strip()
                rec["is_edited"] = True
                rec["last_edited"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                updated = True
                break

        if updated:
            self._write_raw(records)
        return updated

    def get_record(self, record_id: int) -> Optional[Dict[str, Any]]:
        """Retrieve a single history record by its ID."""
        for rec in self._read_raw():
            if rec.get("id") == record_id:
                return rec
        return None

    def get_all(self) -> List[Dict[str, Any]]:
        """Return all translation history records, oldest first."""
        return self._read_raw()

    def get_recent(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Return the most recent translation records, newest first."""
        records = self._read_raw()
        records.reverse()
        return records[:limit]

    def clear_history(self) -> bool:
        """Clear all stored history records."""
        return self._write_raw([])

    def count(self) -> int:
        """Return the total number of translation records."""
        return len(self._read_raw())


# Global singleton instance for application-wide sharing
_GLOBAL_HISTORY_MANAGER: Optional[HistoryManager] = None


def get_default_history_manager() -> HistoryManager:
    """Return the shared global HistoryManager instance."""
    global _GLOBAL_HISTORY_MANAGER
    if _GLOBAL_HISTORY_MANAGER is None:
        _GLOBAL_HISTORY_MANAGER = HistoryManager()
    return _GLOBAL_HISTORY_MANAGER

