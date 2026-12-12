import os
import re

# Wi-Fi excuse: one line, 1-200 characters (kit gate). Original line.
MAX_CHARS = 200

ENTRY = "The Wi-Fi isn't down — it's in a committed relationship with the router and they need space."


def validate(text):
    text = text.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if re.search(r"\s{2,}", text):
        raise ValueError("entry must not contain double spaces")
    if "http" in text.lower():
        raise ValueError("entry must not contain links")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
