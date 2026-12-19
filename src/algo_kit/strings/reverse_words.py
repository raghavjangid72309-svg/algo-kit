"""Reverse whitespace-delimited words."""

from __future__ import annotations


def reverse_words(text: str) -> str:
    """Return words in reverse order separated by single spaces."""
    return " ".join(reversed(text.split()))
