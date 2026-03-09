"""
Language Detection & Translation Module
Supports major Indian languages using langdetect + deep-translator
"""

from typing import Optional

# ─────────────────────────────────────────────
# Supported Languages
# ─────────────────────────────────────────────
SUPPORTED_LANGUAGES = {
    "en": "English",
    "hi": "हिंदी (Hindi)",
    "te": "తెలుగు (Telugu)",
    "ta": "தமிழ் (Tamil)",
    "bn": "বাংলা (Bengali)",
    "mr": "मराठी (Marathi)",
    "gu": "ગુજરાતી (Gujarati)",
    "kn": "ಕನ್ನಡ (Kannada)",
    "ml": "മലയാളം (Malayalam)",
    "pa": "ਪੰਜਾਬੀ (Punjabi)",
    "ur": "اردو (Urdu)",
    "or": "ଓଡ଼ିଆ (Odia)",
}


def detect_language(text: str) -> str:
    """
    Detect the language of the input text.
    Returns ISO 639-1 language code (e.g. 'en', 'hi', 'te').
    Falls back to 'en' if detection fails.
    """
    try:
        from langdetect import detect
        detected = detect(text)
        # Normalize to our supported set
        if detected in SUPPORTED_LANGUAGES:
            return detected
        # Handle variants
        if detected.startswith("zh"):
            return "en"  # not supported, fallback
        return detected  # pass through even unsupported ones
    except Exception:
        return "en"


def translate_text(text: str, src: str = "auto", dest: str = "en") -> str:
    """
    Translate text from src language to dest language.
    Uses deep-translator (GoogleTranslator) as backend.
    Falls back to original text on failure.
    """
    if src == dest:
        return text

    try:
        from deep_translator import GoogleTranslator
        translator = GoogleTranslator(source=src, target=dest)
        result = translator.translate(text)
        return result if result else text
    except ImportError:
        # Try googletrans as fallback
        try:
            from googletrans import Translator
            translator = Translator()
            result = translator.translate(text, src=src, dest=dest)
            return result.text if result and result.text else text
        except Exception:
            return text
    except Exception:
        # Translation failed; return original so app doesn't break
        return text


def get_language_name(code: str) -> str:
    """Return human-readable name for a language code."""
    return SUPPORTED_LANGUAGES.get(code, code.upper())


def is_indian_language(code: str) -> bool:
    """Check if a language code is a supported Indian language (not English)."""
    return code in SUPPORTED_LANGUAGES and code != "en"
