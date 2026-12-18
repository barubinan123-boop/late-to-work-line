"""Write the one-line entry for the late-to-work excuse bounty."""

import os

ENTRY = (
    "LateAgain writes a boss-ready late excuse in 9 seconds: pick vet, "
    "dentist or flooded kitchen, tap once, and send before Priya checks "
    "8:04. Download free."
)
MAX_CHARS = 160


def validate_entry(text):
    """Reject anything the gate would refuse: blank, multi-line, over cap."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} characters")
    return text


def write_entry(text):
    """Write to /output/entry.txt, falling back to the working directory."""
    payload = text + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(payload)
    with open(path, encoding="utf-8") as fh:
        if fh.read() != payload:
            raise IOError(f"read-back mismatch for {path}")
    return path


def main():
    write_entry(validate_entry(ENTRY))


if __name__ == "__main__":
    main()
