"""
gui.py - Modern Python Tkinter Desktop Interface for Offline Hindi-English Translation.

Academic Level: Final-Year Project
Author: AI-Based Hindi-English Offline Translator Team

Key Capabilities:
1. Clean, professional desktop interface with Windows 11 high-DPI scaling.
2. Dual language selector with instant language swap (Hindi <-> English).
3. Large Devanagari-compatible source input and translated output text areas.
4. Non-blocking asynchronous inference using Python threading and thread-safe queue.Queue.
5. Copy-to-clipboard integration via pyperclip with visual toast feedback.
6. Translation history browser with one-click reloading of past translations.
7. Real-time latency tracking and model compute status badge (CPU/CUDA).
8. 100% offline operation reusing existing modular components.
"""

import queue
import threading
import time
from typing import Optional, List, Dict, Any
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

try:
    import pyperclip
    HAS_PYPERCLIP = True
except ImportError:
    HAS_PYPERCLIP = False

from src.translator import (
    OfflineTranslator,
    TranslationResult,
    DIRECTION_HI_TO_EN,
    DIRECTION_EN_TO_HI,
)
from src.model_manager import (
    ModelManager,
    get_default_model_manager,
)
from src.history_manager import (
    HistoryManager,
    get_default_history_manager,
)

# Color Scheme: Slate & Modern Blue Palette
COLOR_BG = "#F8FAFC"          # Slate 50
COLOR_CARD = "#FFFFFF"        # White
COLOR_HEADER = "#0F172A"      # Slate 900
COLOR_TEXT_MAIN = "#0F172A"   # Slate 900
COLOR_TEXT_MUTED = "#64748B"  # Slate 500
COLOR_BORDER = "#E2E8F0"      # Slate 200
COLOR_PRIMARY = "#2563EB"     # Blue 600
COLOR_PRIMARY_HOVER = "#1D4ED8" # Blue 700
COLOR_SUCCESS = "#16A34A"     # Green 600
COLOR_ACCENT = "#0EA5E9"      # Sky 500

# Typography Settings
FONT_TITLE = ("Segoe UI", 13, "bold")
FONT_SUBTITLE = ("Segoe UI", 9)
FONT_HEADING = ("Segoe UI", 10, "bold")
FONT_TEXT = ("Nirmala UI", 11)   # Excellent Windows support for Hindi Devanagari and English
FONT_META = ("Segoe UI", 9)
FONT_BUTTON = ("Segoe UI", 9, "bold")


class TranslatorGUI:
    """
    Main Tkinter Desktop Graphical User Interface for the Offline Translator.
    """

    def __init__(
        self,
        root: tk.Tk,
        translator: Optional[OfflineTranslator] = None,
        history_manager: Optional[HistoryManager] = None,
    ):
        self.root = root
        self.translator = translator or OfflineTranslator()
        self.history_manager = history_manager or get_default_history_manager()

        # Thread-safe queue for background translation results
        self.result_queue: queue.Queue = queue.Queue()
        self.is_translating = False
        self.active_history_id: Optional[int] = None

        # Current direction state: 'hi-en' or 'en-hi'
        self.current_direction = DIRECTION_HI_TO_EN

        # Setup window properties
        self._setup_window()

        # Build UI layout
        self._build_header()
        self._build_control_bar()
        self._build_translation_panels()
        self._build_history_section()
        self._build_status_bar()

        # Populate initial history and start polling queue
        self._refresh_history_list()
        self._poll_result_queue()

    def _setup_window(self):
        """Configure main window size, title, and grid weights."""
        self.root.title("Hindi-English Language Translator — Offline NMT")
        self.root.geometry("1020x760")
        self.root.minsize(880, 650)
        self.root.configure(bg=COLOR_BG)

        # Configure root grid weights for responsive resizing
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(2, weight=3) # Translation panels expand
        self.root.rowconfigure(3, weight=2) # History expands

    def _build_header(self):
        """Build top navigation header with project title and status badge."""
        header_frame = tk.Frame(self.root, bg=COLOR_HEADER, height=65)
        header_frame.grid(row=0, column=0, sticky="ew")
        header_frame.columnconfigure(0, weight=1)

        inner_frame = tk.Frame(header_frame, bg=COLOR_HEADER)
        inner_frame.pack(fill="x", padx=20, pady=12)

        # Title and Subtitle
        title_box = tk.Frame(inner_frame, bg=COLOR_HEADER)
        title_box.pack(side="left")

        title_lbl = tk.Label(
            title_box,
            text="Hindi English Translator",
            font=FONT_TITLE,
            fg="#FFFFFF",
            bg=COLOR_HEADER,
        )
        title_lbl.pack(anchor="w")

        subtitle_lbl = tk.Label(
            title_box,
            text="Academic Final-Year Project • Pretrained MarianMT Architecture • 100% Offline",
            font=FONT_SUBTITLE,
            fg="#94A3B8",
            bg=COLOR_HEADER,
        )
        subtitle_lbl.pack(anchor="w")

        # Hardware & Offline Badge
        device_str = str(self.translator.model_manager.get_device()).upper()
        badge_text = f"Device: {device_str} | Offline: ACTIVE"
        badge_lbl = tk.Label(
            inner_frame,
            text=badge_text,
            font=("Segoe UI", 9, "bold"),
            fg="#38BDF8",
            bg="#1E293B",
            padx=12,
            pady=4,
            relief="flat",
        )
        badge_lbl.pack(side="right")

    def _build_control_bar(self):
        """Build toolbar for language direction selection and swap button."""
        bar_frame = tk.Frame(self.root, bg=COLOR_CARD, relief="solid", bd=1)
        bar_frame.grid(row=1, column=0, sticky="ew", padx=18, pady=(14, 8))

        content_box = tk.Frame(bar_frame, bg=COLOR_CARD)
        content_box.pack(fill="x", padx=16, pady=10)

        # Source Language Label/Badge
        self.lbl_src_lang = tk.Label(
            content_box,
            text="Source: Hindi (हिन्दी)",
            font=FONT_HEADING,
            fg=COLOR_PRIMARY,
            bg="#EFF6FF",
            padx=12,
            pady=6,
        )
        self.lbl_src_lang.pack(side="left")

        # Swap Button
        self.btn_swap = tk.Button(
            content_box,
            text="⇄ Swap Languages",
            font=FONT_BUTTON,
            bg=COLOR_CARD,
            fg=COLOR_TEXT_MAIN,
            activebackground="#F1F5F9",
            bd=1,
            relief="solid",
            padx=14,
            pady=4,
            cursor="hand2",
            command=self.swap_languages,
        )
        self.btn_swap.pack(side="left", padx=16)

        # Target Language Label/Badge
        self.lbl_tgt_lang = tk.Label(
            content_box,
            text="Target: English",
            font=FONT_HEADING,
            fg=COLOR_SUCCESS,
            bg="#F0FDF4",
            padx=12,
            pady=6,
        )
        self.lbl_tgt_lang.pack(side="left")

        # Right side: Character counter & Clear All
        self.lbl_char_count = tk.Label(
            content_box,
            text="0 characters",
            font=FONT_META,
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_CARD,
        )
        self.lbl_char_count.pack(side="right", padx=10)

    def _build_translation_panels(self):
        """Build side-by-side card layout for source input and target translation."""
        panels_container = tk.Frame(self.root, bg=COLOR_BG)
        panels_container.grid(row=2, column=0, sticky="nsew", padx=18, pady=6)
        panels_container.columnconfigure(0, weight=1)
        panels_container.columnconfigure(1, weight=1)
        panels_container.rowconfigure(0, weight=1)

        # ================= LEFT CARD: SOURCE INPUT =================
        left_card = tk.Frame(panels_container, bg=COLOR_CARD, relief="solid", bd=1)
        left_card.grid(row=0, column=0, sticky="nsew", padx=(0, 8), pady=4)
        left_card.rowconfigure(1, weight=1)
        left_card.columnconfigure(0, weight=1)

        # Left Header
        left_header = tk.Frame(left_card, bg="#F8FAFC")
        left_header.grid(row=0, column=0, sticky="ew", padx=10, pady=8)
        self.lbl_source_card_title = tk.Label(
            left_header,
            text="Enter Hindi Text:",
            font=FONT_HEADING,
            fg=COLOR_TEXT_MAIN,
            bg="#F8FAFC",
        )
        self.lbl_source_card_title.pack(side="left")

        # Left Text Editor
        self.txt_source = scrolledtext.ScrolledText(
            left_card,
            wrap="word",
            font=FONT_TEXT,
            bg="#FFFFFF",
            fg=COLOR_TEXT_MAIN,
            bd=0,
            padx=10,
            pady=10,
            height=7,
        )
        self.txt_source.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 6))
        self.txt_source.bind("<KeyRelease>", self._on_source_text_change)

        # Left Footer Actions
        left_footer = tk.Frame(left_card, bg=COLOR_CARD)
        left_footer.grid(row=2, column=0, sticky="ew", padx=10, pady=8)

        btn_clear = tk.Button(
            left_footer,
            text="Clear",
            font=FONT_META,
            bg="#F1F5F9",
            fg=COLOR_TEXT_MAIN,
            bd=1,
            relief="solid",
            padx=10,
            pady=3,
            cursor="hand2",
            command=self.clear_inputs,
        )
        btn_clear.pack(side="left", padx=(0, 6))

        btn_paste = tk.Button(
            left_footer,
            text="Paste",
            font=FONT_META,
            bg="#F1F5F9",
            fg=COLOR_TEXT_MAIN,
            bd=1,
            relief="solid",
            padx=10,
            pady=3,
            cursor="hand2",
            command=self.paste_to_source,
        )
        btn_paste.pack(side="left")

        # Translate Action Button (Prominent)
        self.btn_translate = tk.Button(
            left_footer,
            text="⚡ Translate",
            font=FONT_BUTTON,
            bg=COLOR_PRIMARY,
            fg="#FFFFFF",
            activebackground=COLOR_PRIMARY_HOVER,
            activeforeground="#FFFFFF",
            bd=0,
            padx=18,
            pady=5,
            cursor="hand2",
            command=self.start_translation,
        )
        self.btn_translate.pack(side="right")

        # ================= RIGHT CARD: TRANSLATED OUTPUT =================
        right_card = tk.Frame(panels_container, bg=COLOR_CARD, relief="solid", bd=1)
        right_card.grid(row=0, column=1, sticky="nsew", padx=(8, 0), pady=4)
        right_card.rowconfigure(1, weight=1)
        right_card.columnconfigure(0, weight=1)

        # Right Header
        right_header = tk.Frame(right_card, bg="#F8FAFC")
        right_header.grid(row=0, column=0, sticky="ew", padx=10, pady=8)
        self.lbl_target_card_title = tk.Label(
            right_header,
            text="English Translation (Editable):",
            font=FONT_HEADING,
            fg=COLOR_TEXT_MAIN,
            bg="#F8FAFC",
        )
        self.lbl_target_card_title.pack(side="left")

        self.lbl_latency_badge = tk.Label(
            right_header,
            text="Latency: --",
            font=FONT_META,
            fg=COLOR_TEXT_MUTED,
            bg="#F8FAFC",
        )
        self.lbl_latency_badge.pack(side="right")

        # Right Text Viewer (Editable)
        self.txt_target = scrolledtext.ScrolledText(
            right_card,
            wrap="word",
            font=FONT_TEXT,
            bg="#FFFFFF",
            fg=COLOR_TEXT_MAIN,
            insertbackground=COLOR_TEXT_MAIN,
            bd=1,
            relief="solid",
            highlightthickness=1,
            highlightbackground=COLOR_BORDER,
            highlightcolor=COLOR_PRIMARY,
            padx=10,
            pady=10,
            height=7,
        )
        self.txt_target.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 6))

        # Right Footer Actions
        right_footer = tk.Frame(right_card, bg=COLOR_CARD)
        right_footer.grid(row=2, column=0, sticky="ew", padx=10, pady=8)

        self.btn_copy = tk.Button(
            right_footer,
            text="📋 Copy Translation",
            font=FONT_BUTTON,
            bg="#EFF6FF",
            fg=COLOR_PRIMARY,
            activebackground="#DBEAFE",
            bd=1,
            relief="solid",
            padx=12,
            pady=4,
            cursor="hand2",
            command=self.copy_translation,
        )
        self.btn_copy.pack(side="left")

        self.btn_save_edit = tk.Button(
            right_footer,
            text="💾 Save Edit",
            font=FONT_BUTTON,
            bg="#F0FDF4",
            fg=COLOR_SUCCESS,
            activebackground="#DCFCE7",
            activeforeground=COLOR_SUCCESS,
            bd=1,
            relief="solid",
            padx=12,
            pady=4,
            cursor="hand2",
            command=self.save_edited_translation,
        )
        self.btn_save_edit.pack(side="left", padx=(8, 0))

        # Progress bar (Indeterminate, hidden until translating)
        self.progress_bar = ttk.Progressbar(right_footer, mode="indeterminate", length=140)

    def _build_history_section(self):
        """Build bottom collapsible/expandable translation history list."""
        history_frame = tk.Frame(self.root, bg=COLOR_CARD, relief="solid", bd=1)
        history_frame.grid(row=3, column=0, sticky="nsew", padx=18, pady=(4, 10))
        history_frame.rowconfigure(1, weight=1)
        history_frame.columnconfigure(0, weight=1)

        # History Header
        h_header = tk.Frame(history_frame, bg="#F8FAFC")
        h_header.grid(row=0, column=0, sticky="ew", padx=10, pady=6)

        lbl_hist_title = tk.Label(
            h_header,
            text="Translation History",
            font=FONT_HEADING,
            fg=COLOR_TEXT_MAIN,
            bg="#F8FAFC",
        )
        lbl_hist_title.pack(side="left")

        lbl_hist_hint = tk.Label(
            h_header,
            text="(Double-click any entry to reload)",
            font=FONT_META,
            fg=COLOR_TEXT_MUTED,
            bg="#F8FAFC",
        )
        lbl_hist_hint.pack(side="left", padx=8)

        btn_clear_hist = tk.Button(
            h_header,
            text="Clear History",
            font=FONT_META,
            bg="#FEE2E2",
            fg="#DC2626",
            activebackground="#FECACA",
            bd=1,
            relief="solid",
            padx=8,
            pady=2,
            cursor="hand2",
            command=self.clear_history,
        )
        btn_clear_hist.pack(side="right")

        btn_refresh = tk.Button(
            h_header,
            text="Refresh",
            font=FONT_META,
            bg="#F1F5F9",
            fg=COLOR_TEXT_MAIN,
            bd=1,
            relief="solid",
            padx=8,
            pady=2,
            cursor="hand2",
            command=self._refresh_history_list,
        )
        btn_refresh.pack(side="right", padx=6)

        # Treeview Table for History
        columns = ("id", "time", "direction", "source", "translation", "latency")
        self.tree_history = ttk.Treeview(
            history_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            height=4,
        )
        self.tree_history.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 6))

        # Column Headings
        self.tree_history.heading("id", text="#")
        self.tree_history.heading("time", text="Timestamp")
        self.tree_history.heading("direction", text="Direction")
        self.tree_history.heading("source", text="Source Text")
        self.tree_history.heading("translation", text="Translated Text")
        self.tree_history.heading("latency", text="Latency")

        # Column Widths
        self.tree_history.column("id", width=40, anchor="center")
        self.tree_history.column("time", width=130, anchor="center")
        self.tree_history.column("direction", width=90, anchor="center")
        self.tree_history.column("source", width=280, anchor="w")
        self.tree_history.column("translation", width=280, anchor="w")
        self.tree_history.column("latency", width=70, anchor="center")

        # History Scrollbar
        scroll_y = ttk.Scrollbar(history_frame, orient="vertical", command=self.tree_history.yview)
        self.tree_history.configure(yscrollcommand=scroll_y.set)
        scroll_y.grid(row=1, column=1, sticky="ns", pady=(0, 6))

        # Double click to reload entry into editor
        self.tree_history.bind("<Double-1>", self._on_history_double_click)

    def _build_status_bar(self):
        """Build bottom footer status bar."""
        status_frame = tk.Frame(self.root, bg="#E2E8F0", height=24)
        status_frame.grid(row=4, column=0, sticky="ew")

        self.lbl_status = tk.Label(
            status_frame,
            text="Ready • All MarianMT models loaded offline",
            font=FONT_META,
            fg=COLOR_TEXT_MAIN,
            bg="#E2E8F0",
            padx=12,
        )
        self.lbl_status.pack(side="left")

        lbl_credit = tk.Label(
            status_frame,
            text="PyTorch • Transformers • SacreBLEU • Tkinter",
            font=FONT_META,
            fg=COLOR_TEXT_MUTED,
            bg="#E2E8F0",
            padx=12,
        )
        lbl_credit.pack(side="right")

    # ================= EVENT HANDLERS & LOGIC =================

    def swap_languages(self):
        """Swap source and target translation direction and labels."""
        if self.current_direction == DIRECTION_HI_TO_EN:
            self.current_direction = DIRECTION_EN_TO_HI
            self.lbl_src_lang.config(text="Source: English", fg=COLOR_SUCCESS, bg="#F0FDF4")
            self.lbl_tgt_lang.config(text="Target: Hindi (हिन्दी)", fg=COLOR_PRIMARY, bg="#EFF6FF")
            self.lbl_source_card_title.config(text="Enter English Text:")
            self.lbl_target_card_title.config(text="Hindi Translation (Editable):")
        else:
            self.current_direction = DIRECTION_HI_TO_EN
            self.lbl_src_lang.config(text="Source: Hindi (हिन्दी)", fg=COLOR_PRIMARY, bg="#EFF6FF")
            self.lbl_tgt_lang.config(text="Target: English", fg=COLOR_SUCCESS, bg="#F0FDF4")
            self.lbl_source_card_title.config(text="Enter Hindi Text:")
            self.lbl_target_card_title.config(text="English Translation (Editable):")

        # Also swap text contents if translation exists
        src_text = self.txt_source.get("1.0", tk.END).strip()
        tgt_text = self.txt_target.get("1.0", tk.END).strip()

        if tgt_text:
            self.txt_source.delete("1.0", tk.END)
            self.txt_source.insert("1.0", tgt_text)
            self.txt_target.delete("1.0", tk.END)
            self.txt_target.insert("1.0", src_text)
            self._update_char_count()

    def start_translation(self):
        """Initiate background translation thread safely."""
        if self.is_translating:
            return

        text = self.txt_source.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Empty Input", "Please enter some text to translate.")
            return

        # Update UI to translating state
        self.is_translating = True
        self.btn_translate.config(state="disabled", text="Translating...")
        self.progress_bar.pack(side="right", padx=10)
        self.progress_bar.start(10)
        self.lbl_status.config(text="Translating offline using MarianMT sequence-to-sequence model...")

        direction = self.current_direction

        # Background worker thread
        def worker():
            try:
                res = self.translator.translate(text, direction=direction)
                # Persist to history
                rec = self.history_manager.add_record(
                    source_text=res.source_text,
                    translated_text=res.translated_text,
                    direction=res.direction,
                    latency_seconds=res.latency_seconds,
                )
                self.result_queue.put(("SUCCESS", (res, rec.get("id"))))
            except Exception as e:
                self.result_queue.put(("ERROR", str(e)))

        threading.Thread(target=worker, daemon=True).start()

    def _poll_result_queue(self):
        """Check the thread-safe result queue via root.after()."""
        try:
            while not self.result_queue.empty():
                msg_type, payload = self.result_queue.get_nowait()
                self._handle_translation_result(msg_type, payload)
        finally:
            # Poll every 100 milliseconds
            self.root.after(100, self._poll_result_queue)

    def _handle_translation_result(self, msg_type: str, payload: Any):
        """Update GUI widgets on the main thread after background translation completes."""
        self.is_translating = False
        self.btn_translate.config(state="normal", text="⚡ Translate")
        self.progress_bar.stop()
        self.progress_bar.pack_forget()

        if msg_type == "SUCCESS":
            res, history_id = payload
            self.active_history_id = history_id
            self.txt_target.delete("1.0", tk.END)
            self.txt_target.insert("1.0", res.translated_text)
            self.lbl_latency_badge.config(text=f"Latency: {res.latency_seconds:.3f}s")
            self.lbl_status.config(
                text=f"Translated in {res.latency_seconds:.3f}s ({res.direction}) • Saved to history (Record #{history_id})"
            )
            self._refresh_history_list()
        else:
            error_msg = str(payload)
            self.lbl_status.config(text=f"Translation Error: {error_msg}")
            messagebox.showerror("Translation Error", f"Failed to translate text:\n\n{error_msg}")

    def save_edited_translation(self):
        """Save the user's manual edits in the output text area to the active history record."""
        edited_text = self.txt_target.get("1.0", tk.END).strip()
        if not edited_text:
            messagebox.showwarning("Save Edit", "Cannot save an empty translation.")
            return

        if self.active_history_id is None:
            messagebox.showinfo(
                "Save Edit",
                "No active translation record to update.\nPlease translate a sentence first or select a record from history.",
            )
            return

        success = self.history_manager.update_record(self.active_history_id, edited_text)
        if success:
            self._refresh_history_list()
            self.lbl_status.config(
                text=f"✓ Updated history record #{self.active_history_id} with edited translation."
            )
            original_text = self.btn_save_edit.cget("text")
            self.btn_save_edit.config(text="✓ Saved!")
            self.root.after(1500, lambda: self.btn_save_edit.config(text=original_text))
        else:
            messagebox.showerror(
                "Save Edit Error",
                f"Could not find history record #{self.active_history_id} to update.",
            )

    def copy_translation(self):
        """Copy translated text to system clipboard via pyperclip."""
        text = self.txt_target.get("1.0", tk.END).strip()
        if not text:
            messagebox.showinfo("Clipboard", "No translated text available to copy.")
            return

        if HAS_PYPERCLIP:
            try:
                pyperclip.copy(text)
                self._show_copy_feedback()
                return
            except Exception:
                pass

        # Fallback to Tkinter clipboard
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.root.update()
        self._show_copy_feedback()

    def _show_copy_feedback(self):
        """Provide brief visual confirmation when text is copied."""
        original_text = self.btn_copy.cget("text")
        self.btn_copy.config(text="✓ Copied!", fg=COLOR_SUCCESS)
        self.lbl_status.config(text="Translation copied to clipboard successfully.")
        self.root.after(1500, lambda: self.btn_copy.config(text=original_text, fg=COLOR_PRIMARY))

    def clear_inputs(self):
        """Clear source and target text areas."""
        self.txt_source.delete("1.0", tk.END)
        self.txt_target.delete("1.0", tk.END)
        self.active_history_id = None
        self.lbl_latency_badge.config(text="Latency: --")
        self._update_char_count()
        self.lbl_status.config(text="Cleared text fields.")

    def paste_to_source(self):
        """Paste clipboard contents into the source text editor."""
        try:
            if HAS_PYPERCLIP:
                content = pyperclip.paste()
            else:
                content = self.root.clipboard_get()
            if content:
                self.txt_source.insert(tk.INSERT, content)
                self._update_char_count()
        except Exception as e:
            messagebox.showwarning("Paste", f"Could not paste clipboard content: {e}")

    def _on_source_text_change(self, event=None):
        """Update character count dynamically on typing."""
        self._update_char_count()

    def _update_char_count(self):
        """Calculate and display length of current input."""
        text = self.txt_source.get("1.0", tk.END).rstrip("\n")
        self.lbl_char_count.config(text=f"{len(text)} characters")

    def _refresh_history_list(self):
        """Reload translation history from data/history.json into Treeview."""
        for item in self.tree_history.get_children():
            self.tree_history.delete(item)

        recent_records = self.history_manager.get_recent(limit=30)
        for rec in recent_records:
            self.tree_history.insert(
                "",
                "end",
                values=(
                    rec.get("id", ""),
                    rec.get("timestamp", ""),
                    rec.get("direction", ""),
                    rec.get("source_text", "").replace("\n", " "),
                    rec.get("translated_text", "").replace("\n", " "),
                    f"{rec.get('latency_seconds', 0.0):.3f}s",
                ),
            )

    def _on_history_double_click(self, event):
        """Reload selected history item back into source and target text boxes."""
        selected_item = self.tree_history.selection()
        if not selected_item:
            return

        values = self.tree_history.item(selected_item[0], "values")
        if len(values) >= 5:
            try:
                self.active_history_id = int(values[0])
            except (ValueError, TypeError):
                self.active_history_id = None
            direction = values[2]
            src_text = values[3]
            tgt_text = values[4]

            # Adjust direction if necessary
            if direction != self.current_direction:
                self.swap_languages()

            self.txt_source.delete("1.0", tk.END)
            self.txt_source.insert("1.0", src_text)
            self.txt_target.delete("1.0", tk.END)
            self.txt_target.insert("1.0", tgt_text)
            self._update_char_count()
            self.lbl_status.config(text=f"Loaded history record #{values[0]}")

    def clear_history(self):
        """Clear all saved history records with user confirmation."""
        if self.history_manager.count() == 0:
            messagebox.showinfo("History", "Translation history is already empty.")
            return

        confirm = messagebox.askyesno(
            "Clear History",
            "Are you sure you want to clear all translation history records?",
        )
        if confirm:
            self.history_manager.clear_history()
            self._refresh_history_list()
            self.lbl_status.config(text="Translation history cleared.")

