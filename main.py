import os

PARTS = [
    "Sorry - I typed a brilliant reply in my head during my shower,",
    "applauded myself, and my brain filed it under 'sent'",
    "while my thumb was still drying off.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    text = " ".join(p.strip() for p in PARTS)
    assert len(text) <= 200
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
