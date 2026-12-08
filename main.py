"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the complete Shorts production formula (hook template, caption
system, retention beat map, tool chain) to the make.fun output file.
Pure standard library; the formula text is the whole entry.
"""

import os

FORMULA = (
    "0-2s alarm 06:00+balance moved; 'My AI farmed while I slept?' loop: "
    "beat yesterday? CAP word-by-word, Anton bold, yellow $+verbs, bottom. "
    "02:00/03:30/05:00 1 line each, 24s fail, 28s balance now, "
    "'tomorrow: repeat?' TOOLS GPT script/11Labs voice/CapCut captions+cut, "
    "9:16/30fps."
)


def check(text: str) -> None:
    """Gate self-check: 1-280 chars, one line, real UTF-8 content."""
    assert 1 <= len(text) <= 280, "formula must be 1-280 characters"
    assert text.strip(), "formula must not be whitespace-only"
    assert "\n" not in text, "formula must stay on one line"
    text.encode("utf-8")


def main() -> None:
    check(FORMULA)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()
