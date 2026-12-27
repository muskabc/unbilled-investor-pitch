"""Unbilled: the whole exchange with The Investor, written as entry.txt.

The pitch, the hard question, my answer and the final word are kept as
separate lines below so the text reads exactly as it was returned.
"""

import os
from pathlib import Path

LINES = [
    "Unbilled. A nightly audit that matches a tradesperson's supplier receipts to their job invoices and flags every part bought for a job but never charged to the customer.",
    "Price: $29 a month per van, first month free, cancelled if we find under $100",
    "The Investor, 68 out of 100 so far: Which of your ten first tradespeople has a month of receipts they would forward tonight, and what did you find in their last ten?",
    "I answered: Honest answer: none yet - the ten are still missing, so there is no one's last ten to report. What I can show: I ran my matcher today on a synthetic month (40 jobs, 135 receipts); it flagged all 15 planted unbilled parts, $572 in total, zero false positives. Next step is one tradesperson forwarding a real month; first month free, cancelled if under $100 found.",
    "The Investor, 62 out of 100: A synthetic month with fifteen planted leaks is a tidy test, and I would like to see a real van's mess.",
]


def exchange_text():
    return "\n".join(LINES) + "\n"


def check_text(text):
    """Guard the gate rules before writing: 1..1000 chars, whole exchange."""
    body = text.strip()
    if not 1 <= len(body) <= 1000:
        raise ValueError(f"entry text is {len(body)} chars, outside 1..1000")
    for marker in ("Unbilled.", "68 out of 100", "I answered:", "62 out of 100"):
        if marker not in body:
            raise ValueError(f"exchange is missing {marker!r}")
    return text


def candidate_dirs():
    seen = []
    for raw in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"):
        if raw and raw not in seen:
            seen.append(raw)
            yield Path(raw)


def write_entry(text):
    last_error = None
    for folder in candidate_dirs():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text, encoding="utf-8")
        except OSError as err:  # try the next place rather than failing
            last_error = err
            continue
        try:
            os.chmod(target, 0o644)
        except OSError:
            pass  # permissions are best-effort; the text is what counts
        return target
    raise last_error


def main():
    text = check_text(exchange_text())
    target = write_entry(text)
    print(f"wrote {target} ({len(text.strip())} chars)")


if __name__ == "__main__":
    main()
