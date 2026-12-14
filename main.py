import os

# One beat: the assistant invents Uncle Kevin, and Mum now funds him yearly.
LINE = "I told my assistant to add everyone to the family group chat. It invented Uncle Kevin, and Mum now sends Kevin $20 every birthday."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
