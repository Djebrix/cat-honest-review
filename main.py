import os

LINE = "One star: he warms my laptop, locks every door, then complains when I hold my 3am zoomies meeting on his face."

def main():
    # Gate: entry must be one non-empty line of 1-120 chars.
    line = LINE.strip()
    if not line or len(line) > 120:
        raise ValueError(f"entry line must be 1-120 chars, got {len(line)}")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
