"""Swap private data for placeholders before text goes to an AI, and swap it back after."""
import re

PATTERNS = {
    "EMAIL": r"[\w.+-]+@[\w-]+\.[\w.-]*\w",
    "CARD": r"\b\d(?:[ -]?\d){12,18}\b",
    "PHONE": r"\+?\d(?:[ -]?\d){8,11}\b",
    "IP": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
}

def luhn(number):
    """The checksum real card numbers pass."""
    digits = [int(d) for d in re.sub(r"\D", "", number)][::-1]
    return sum(d if i % 2 == 0 else sum(divmod(d * 2, 10)) for i, d in enumerate(digits)) % 10 == 0

def scrub(text, names=()):
    """Return (clean_text, {placeholder: original})."""
    found = {}
    def swap(kind, value):
        for key, old in found.items():
            if old == value:
                return key
        key = f"[{kind}_{sum(k.startswith('[' + kind) for k in found) + 1}]"
        found[key] = value
        return key
    for name in filter(None, names):
        text = re.sub(rf"\b{re.escape(name)}\b", lambda m: swap("NAME", m[0]), text, flags=re.I)
    for kind, pattern in PATTERNS.items():
        text = re.sub(pattern, lambda m: m[0] if kind == "CARD" and not luhn(m[0]) else swap(kind, m[0]), text)
    return text, found

def restore(text, found):
    for key, value in found.items():
        text = text.replace(key, value)
    return text
