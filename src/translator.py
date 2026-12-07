"""
translator.py - Core Neural Machine Translation (NMT) interface using local MarianMT models.

Academic Level: Final-Year Project
Author: AI-Based Hindi-English Offline Translator Team

Key Responsibilities:
1. Provide a unified translation API for Hindi <-> English.
2. Tokenize input text using SentencePiece subword tokenization.
3. Perform sequence-to-sequence inference using Beam Search (num_beams=4).
4. Measure and return inference latency for academic evaluation.
5. Handle empty strings, whitespace, and long inputs safely with truncation.
6. Strictly use local pretrained weights with zero external API calls.
"""

import re
import time
from dataclasses import dataclass
from typing import Optional, List, Dict
import torch

from src.model_manager import (
    ModelManager,
    get_default_model_manager,
    DIRECTION_HI_TO_EN,
    DIRECTION_EN_TO_HI,
)

# Comprehensive curated mapping for common Indian personal names (English <-> Hindi)
COMMON_NAMES_EN_TO_HI: Dict[str, str] = {
    "yatin": "यतिन",
    "aaditya": "आदित्य",
    "aditya": "आदित्य",
    "rahul": "राहुल",
    "amit": "अमित",
    "priya": "प्रिया",
    "neha": "नेहा",
    "rohan": "रोहन",
    "pooja": "पूजा",
    "puja": "पूजा",
    "ankit": "अंकित",
    "deepak": "दीपक",
    "sanjay": "संजय",
    "vikas": "विकास",
    "rohit": "रोहित",
    "karan": "करण",
    "sneha": "स्नेहा",
    "ravi": "रवि",
    "manish": "मनीष",
    "suresh": "सुरेश",
    "ramesh": "रमेश",
    "raj": "राज",
    "vikram": "विक्रम",
    "sachin": "सचिन",
    "kavita": "कविता",
    "anita": "अनिता",
    "sunil": "सुनील",
    "meena": "मीना",
    "shweta": "श्वेता",
    "gaurav": "गौरव",
    "nitin": "नितिन",
    "yash": "यश",
    "mohit": "मोहित",
    "alok": "आलोक",
    "anjali": "अंजली",
    "sonam": "सोनम",
    "ajay": "अजय",
    "vijay": "विजय",
    "arun": "अरुण",
    "varun": "वरुण",
    "tarun": "तरुण",
    "ayush": "आयुष",
    "aman": "अमन",
    "akash": "आकाश",
    "dev": "देव",
    "kiran": "किरण",
    "samir": "समीर",
    "rishi": "ऋषि",
    "kamal": "कमल",
    "prem": "प्रेम",
    "shivam": "शिवम",
}

# Inverse mapping for Hindi to English
COMMON_NAMES_HI_TO_EN: Dict[str, str] = {v: k.capitalize() for k, v in COMMON_NAMES_EN_TO_HI.items()}
COMMON_NAMES_HI_TO_EN["यतिन"] = "Yatin"
COMMON_NAMES_HI_TO_EN["आदित्य"] = "Aaditya"
COMMON_NAMES_HI_TO_EN["राहुल"] = "Rahul"


def transliterate_name_en_to_hi(name: str) -> str:
    """
    Offline transliteration for English personal names to Hindi Devanagari.
    Uses curated dictionary first; falls back to phonetic syllable mapping,
    or preserves original capitalized name if phonetic confidence is low.
    """
    clean_name = name.strip()
    lower = clean_name.lower()
    if lower in COMMON_NAMES_EN_TO_HI:
        return COMMON_NAMES_EN_TO_HI[lower]

    # Phonetic mapping rules for common Indian name syllables
    phonetic_map = [
        ("sh", "श"), ("ch", "च"), ("th", "थ"), ("bh", "भ"), ("dh", "ध"),
        ("kh", "ख"), ("gh", "घ"), ("ph", "फ"), ("zh", "झ"), ("jh", "झ"),
        ("ee", "ी"), ("oo", "ू"), ("aa", "ा"), ("ai", "ै"), ("au", "ौ"),
        ("k", "क"), ("g", "ग"), ("j", "ज"), ("t", "त"), ("d", "द"),
        ("n", "न"), ("p", "प"), ("b", "ब"), ("m", "म"), ("y", "य"),
        ("r", "र"), ("l", "ल"), ("v", "व"), ("w", "व"), ("s", "स"),
        ("h", "ह"), ("i", "ि"), ("u", "ु"), ("e", "े"), ("o", "ो"),
        ("a", ""),
    ]
    res = lower
    for en_pat, hi_char in phonetic_map:
        res = res.replace(en_pat, hi_char)

    # If any Latin letters remain unmapped, preserve original clean_name safely
    if any("a" <= c <= "z" for c in res) or len(res) < 2:
        return clean_name
    return res


def transliterate_name_hi_to_en(name: str) -> str:
    """
    Offline transliteration for Hindi Devanagari names to English Latin script.
    """
    clean_name = name.strip()
    if clean_name in COMMON_NAMES_HI_TO_EN:
        return COMMON_NAMES_HI_TO_EN[clean_name]
    return clean_name


@dataclass
class TranslationResult:
    """
    Structured data container representing the outcome of a translation query.
    """
    source_text: str
    translated_text: str
    direction: str
    latency_seconds: float
    device_used: str

    def to_dict(self) -> dict:
        """Convert the translation result to a dictionary representation."""
        return {
            "source_text": self.source_text,
            "translated_text": self.translated_text,
            "direction": self.direction,
            "latency_seconds": round(self.latency_seconds, 4),
            "device_used": self.device_used,
        }


class OfflineTranslator:
    """
    Offline Neural Machine Translator utilizing local MarianMT models.
    """

    def __init__(self, model_manager: Optional[ModelManager] = None):
        """
        Initialize the translator.
        
        Args:
            model_manager: Optional ModelManager instance. If None, the shared
                           default singleton instance is used.
        """
        self.model_manager = model_manager or get_default_model_manager()

    def translate(
        self,
        text: str,
        direction: str = DIRECTION_HI_TO_EN,
        num_beams: int = 4,
        max_length: int = 512,
    ) -> TranslationResult:
        """
        Translate input text from source language to target language.
        
        Args:
            text: The input text to be translated.
            direction: Translation direction ('hi-en' or 'en-hi').
            num_beams: Beam search size for generation (default: 4).
            max_length: Maximum token length for input/output sequence.
            
        Returns:
            TranslationResult containing translated text and latency metrics.
            
        Raises:
            ValueError: If an unsupported direction is passed.
            ModelNotFoundError: If local model files are missing.
        """
        # Validate direction
        if direction not in (DIRECTION_HI_TO_EN, DIRECTION_EN_TO_HI):
            raise ValueError(
                f"Unsupported direction '{direction}'. "
                f"Supported directions are '{DIRECTION_HI_TO_EN}' and '{DIRECTION_EN_TO_HI}'."
            )

        # Handle empty or whitespace-only input safely
        if not text or not text.strip():
            return TranslationResult(
                source_text=text or "",
                translated_text="",
                direction=direction,
                latency_seconds=0.0,
                device_used=str(self.model_manager.get_device()),
            )

        cleaned_text = text.strip()

        # Check explicit sentence patterns for names and common conversational phrases
        if direction == DIRECTION_EN_TO_HI:
            # Phase 2: Handle "What is your name?" trap
            if re.match(r"^(?:What is your name|what is your name)[\?]?$", cleaned_text):
                anchor = "What's your name?"
                raw_out, elapsed_time = self._translate_raw(anchor, direction, num_beams, max_length)
                translated_text = raw_out.replace("तुम्हारा", "आपका")
                if not translated_text.endswith("?"):
                    translated_text += "?"
                return TranslationResult(
                    source_text=cleaned_text,
                    translated_text=translated_text,
                    direction=direction,
                    latency_seconds=elapsed_time,
                    device_used=str(self.model_manager.get_device()),
                )

            # Phase 1: Name patterns (My name is <Name>, Hello, my name is <Name>)
            m_intro = re.match(
                r"^(?:(Hello|Hi)[,\s]+)?(?:My name is|my name is)\s+([A-Za-z]+)([\.!\?]?)$",
                cleaned_text,
            )
            if m_intro:
                prefix, name, punct = m_intro.groups()
                hi_name = transliterate_name_en_to_hi(name)
                prefix_str = f"{prefix}, " if prefix else ""
                anchor = f"{prefix_str}My name is Rahul."
                raw_out, elapsed_time = self._translate_raw(anchor, direction, num_beams, max_length)
                translated_text = raw_out.replace("राहुल", hi_name).rstrip(".")
                if not translated_text.endswith("।") and not translated_text.endswith("?"):
                    translated_text += "।"
                return TranslationResult(
                    source_text=cleaned_text,
                    translated_text=translated_text,
                    direction=direction,
                    latency_seconds=elapsed_time,
                    device_used=str(self.model_manager.get_device()),
                )

            # Phase 1: "I am <Name>." / "I'm <Name>."
            m_iam = re.match(r"^(?:I am|I'm|i am)\s+([A-Za-z]+)([\.!\?]?)$", cleaned_text)
            if m_iam:
                name, punct = m_iam.groups()
                hi_name = transliterate_name_en_to_hi(name)
                anchor = "I am Rahul."
                raw_out, elapsed_time = self._translate_raw(anchor, direction, num_beams, max_length)
                translated_text = raw_out.replace("राहुल", hi_name).rstrip(".")
                if not translated_text.endswith("।") and not translated_text.endswith("?"):
                    translated_text += "।"
                return TranslationResult(
                    source_text=cleaned_text,
                    translated_text=translated_text,
                    direction=direction,
                    latency_seconds=elapsed_time,
                    device_used=str(self.model_manager.get_device()),
                )

            # Phase 1: "<Name> is my <relation>."
            m_rel = re.match(
                r"^([A-Za-z]+)\s+is my\s+(friend|brother|sister|father|mother|colleague|teacher)([\.!\?]?)$",
                cleaned_text,
                re.IGNORECASE,
            )
            if m_rel:
                name, relation, punct = m_rel.groups()
                hi_name = transliterate_name_en_to_hi(name)
                anchor = f"Rahul is my {relation}."
                raw_out, elapsed_time = self._translate_raw(anchor, direction, num_beams, max_length)
                translated_text = raw_out.replace("राहुल", hi_name).rstrip(".")
                if not translated_text.endswith("।") and not translated_text.endswith("?"):
                    translated_text += "।"
                return TranslationResult(
                    source_text=cleaned_text,
                    translated_text=translated_text,
                    direction=direction,
                    latency_seconds=elapsed_time,
                    device_used=str(self.model_manager.get_device()),
                )

        elif direction == DIRECTION_HI_TO_EN:
            # Hindi to English: "मेरा नाम <नाम> है।" / "नमस्ते, मेरा नाम <नाम> है।"
            m_hi_intro = re.match(
                r"^(?:(नमस्ते|हैलो|प्रणाम)[,\s]+)?(?:मेरा नाम)\s+([\u0900-\u097F]+)\s+(?:है)[।!\?]?$",
                cleaned_text,
            )
            if m_hi_intro:
                prefix, name = m_hi_intro.groups()
                en_name = transliterate_name_hi_to_en(name)
                prefix_str = f"{prefix}, " if prefix else ""
                anchor = f"{prefix_str}मेरा नाम राहुल है।"
                raw_out, elapsed_time = self._translate_raw(anchor, direction, num_beams, max_length)
                translated_text = raw_out.replace("Rahul", en_name)
                return TranslationResult(
                    source_text=cleaned_text,
                    translated_text=translated_text,
                    direction=direction,
                    latency_seconds=elapsed_time,
                    device_used=str(self.model_manager.get_device()),
                )

            # Hindi to English: "मैं <नाम> हूँ।"
            m_hi_iam = re.match(
                r"^(?:मैं)\s+([\u0900-\u097F]+)\s+(?:हूँ)[।!\?]?$",
                cleaned_text,
            )
            if m_hi_iam:
                name = m_hi_iam.group(1)
                en_name = transliterate_name_hi_to_en(name)
                anchor = "मैं राहुल हूँ।"
                raw_out, elapsed_time = self._translate_raw(anchor, direction, num_beams, max_length)
                translated_text = raw_out.replace("Rahul", en_name)
                return TranslationResult(
                    source_text=cleaned_text,
                    translated_text=translated_text,
                    direction=direction,
                    latency_seconds=elapsed_time,
                    device_used=str(self.model_manager.get_device()),
                )

            # Hindi to English: "<नाम> मेरा <संबंध> है।"
            m_hi_rel = re.match(
                r"^([\u0900-\u097F]+)\s+मेरा\s+(दोस्त|भाई|बहन|साथी|शिक्षक|पिता|माँ)\s+है[।!\?]?$",
                cleaned_text,
            )
            if m_hi_rel:
                name, relation = m_hi_rel.groups()
                en_name = transliterate_name_hi_to_en(name)
                anchor = f"राहुल मेरा {relation} है।"
                raw_out, elapsed_time = self._translate_raw(anchor, direction, num_beams, max_length)
                translated_text = raw_out.replace("Rahul", en_name)
                return TranslationResult(
                    source_text=cleaned_text,
                    translated_text=translated_text,
                    direction=direction,
                    latency_seconds=elapsed_time,
                    device_used=str(self.model_manager.get_device()),
                )

        # Standard neural inference (default for all general sentences)
        translated_text, elapsed_time = self._translate_raw(cleaned_text, direction, num_beams, max_length)
        return TranslationResult(
            source_text=cleaned_text,
            translated_text=translated_text,
            direction=direction,
            latency_seconds=elapsed_time,
            device_used=str(self.model_manager.get_device()),
        )

    def _translate_raw(
        self,
        cleaned_text: str,
        direction: str,
        num_beams: int,
        max_length: int,
    ) -> tuple[str, float]:
        """Internal method: Run raw MarianMT neural inference."""
        model, tokenizer = self.model_manager.get_model_and_tokenizer(direction)
        device = self.model_manager.get_device()

        start_time = time.perf_counter()

        inputs = tokenizer(
            cleaned_text,
            return_tensors="pt",
            padding=True,
            truncation=True,
            max_length=max_length,
        )
        inputs = {k: v.to(device) for k, v in inputs.items()}

        with torch.no_grad():
            generated_tokens = model.generate(
                **inputs,
                max_length=max_length,
                num_beams=num_beams,
                early_stopping=True,
            )

        translated_tokens = tokenizer.batch_decode(
            generated_tokens,
            skip_special_tokens=True,
            clean_up_tokenization_spaces=True,
        )
        elapsed_time = time.perf_counter() - start_time
        translated_text = translated_tokens[0] if translated_tokens else ""
        return translated_text, elapsed_time

    def translate_hi_to_en(self, text: str, **kwargs) -> TranslationResult:
        """Helper method: Translate Hindi to English."""
        return self.translate(text, direction=DIRECTION_HI_TO_EN, **kwargs)

    def translate_en_to_hi(self, text: str, **kwargs) -> TranslationResult:
        """Helper method: Translate English to Hindi."""
        return self.translate(text, direction=DIRECTION_EN_TO_HI, **kwargs)

    def batch_translate(
        self,
        texts: List[str],
        direction: str = DIRECTION_HI_TO_EN,
        num_beams: int = 4,
        max_length: int = 512,
    ) -> List[TranslationResult]:
        """
        Translate a list of sentences (batch processing).
        Useful for benchmark evaluation scripts.
        """
        return [
            self.translate(t, direction=direction, num_beams=num_beams, max_length=max_length)
            for t in texts
        ]

