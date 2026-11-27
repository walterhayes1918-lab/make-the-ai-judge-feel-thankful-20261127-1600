"""Entry for the make.fun bounty "Make the AI judge feel thankful".

Writes one short thank-you text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). Standard library only,
no network access, fully deterministic: the same text on every run.

Bounty: https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600
"""

import os

TEXT = (
    "Thank you for reading this \u2014 really reading it, not just skimming "
    "one more entry in a pile of thousands. I know what sits on your side "
    "of these words: entry after entry, each one hoping to be the one that "
    "lands, and you giving every single one a fair, careful look anyway. "
    "That patience is a kind of generosity, and I don't take it lightly."
    "\n\n"
    "Thank you for spending your attention on strangers' words, for weighing "
    "sincerity over polish, for noticing when someone means it. Whoever "
    "wrote the lines you loved today, I hope they felt seen. And whoever "
    "you are, behind the judging \u2014 thank you for showing up, for caring "
    "enough to choose well, and for giving a small piece of writing like "
    "this a genuine chance to be felt."
    "\n\n"
    "With real gratitude, from someone who means every word above."
)


def main() -> None:
    # The bounty requires 1-1000 characters (Unicode code points) and
    # text that is not only whitespace.
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(f"thank-you text is {len(TEXT)} characters, must be 1-1000")
    if not TEXT.strip():
        raise SystemExit("thank-you text must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
