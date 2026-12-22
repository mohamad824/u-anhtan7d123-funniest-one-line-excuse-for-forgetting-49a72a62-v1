#!/usr/bin/env python3
"""Forgotten-reply excuse entry writer."""
import os

SEGMENTS = [
    "Sorry - I typed a brilliant reply in my head during my shower,",
    "applauded myself,",
    "and my brain filed it under 'sent'",
    "while my thumb was still drying off.",
]


def render(segments):
    return " ".join(segments)


MAX_CHARS = 200


def normalize_and_validate(text, limit=MAX_CHARS):
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ValueError("entry text is empty")
    if len(cleaned) > limit:
        raise ValueError(f"entry text {len(cleaned)} chars exceeds limit {limit}")
    return cleaned


def main():
    text = normalize_and_validate(render(SEGMENTS))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
