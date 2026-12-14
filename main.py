import os

# One beat: the assistant invents Uncle Kevin, and Mum now funds him yearly.
LINE = "I told my assistant to add everyone to the family group chat. It invented Uncle Kevin, and Mum now sends Kevin $20 every birthday."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back validation: fail loudly if the bytes on disk drift from LINE
    # or fall outside the 1-140 character gate.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not (1 <= len(written) <= 140):
        raise ValueError(
            f"entry.txt validation failed: len={len(written)}, "
            f"matches LINE: {written == LINE}"
        )


if __name__ == "__main__":
    main()
