"""Entry for make.fun: writes the approved robot vacuum bio to entry.txt.

One dating-app bio, as a robot vacuum would post it: well-rounded,
romantic about shorelines, honest about the hands situation.
Standard library only.
"""
import os

MAX_CHARS = 160

TEXT = "Single, well-rounded, loves long rolls along the shore of your living room; I will sweep you off your feet — literally, I have no hands."


def get_text():
    return TEXT


def validate(text):
    """The gate wants 1..MAX_CHARS characters and not only white space."""
    if not text.strip() or len(text) > MAX_CHARS:
        raise ValueError("entry text must be non-empty and within the char cap")
    return text


def main():
    text = validate(get_text())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
