"""Run-length encoding."""

from __future__ import annotations


def encode_rle(text: str) -> str:
    """Encode consecutive repeated characters as count+char."""
    if not text:
        return ""
    parts: list[str] = []
    count = 1
    for prev, curr in zip(text, text[1:]):
        if prev == curr:
            count += 1
        else:
            parts.append(f"{count}{prev}")
            count = 1
    parts.append(f"{count}{text[-1]}")
    return "".join(parts)
