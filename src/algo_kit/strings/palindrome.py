"""Alphanumeric palindrome check."""

from __future__ import annotations


def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome ignoring case and non-alphanumerics."""
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]
