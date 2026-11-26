import os
import sys

ENTRY = "Ghosting"


def main():
    text = ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(text) <= 20 or not text.strip():
        print(f"LEN={len(text)}")
        sys.exit(1)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"LEN={len(text)}")


if __name__ == "__main__":
    main()
