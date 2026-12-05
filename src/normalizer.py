
import re
import unicodedata


def normalize_text(text: str) -> str:
    """
    Normalize Unicode, casing and whitespace.
    """
    if not isinstance(text, str):
        raise TypeError("Transcript text must be a string.")

    text = unicodedata.normalize("NFKC", text)
    text = text.casefold()
    text = re.sub(r"\s+", " ", text)

    return text.strip()
