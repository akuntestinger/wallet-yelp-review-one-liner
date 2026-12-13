#!/usr/bin/env python3
"""Entry for make.fun: Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line, the wallet's one-star Yelp review of its owner, to
/output/entry.txt. Deterministic, stdlib only, no network, no randomness.
"""

import os

ENTRY = (
    "One star: I host his forgotten $12.99 Spanish app, used only to order "
    "tacos; the $29 sharpener he impulse-bought for butter knives; and $3 "
    "for emergencies he defines as snacks. Send help—still mine."
)


MAX_CHARS = 199


def check_entry(text: str) -> str:
    # The gate accepts 1..199 characters on a single line; fail loudly
    # here rather than silently handing the judge an invalid entry.
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..199 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main() -> None:
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program be smoke-tested locally without touching /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(check_entry(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
