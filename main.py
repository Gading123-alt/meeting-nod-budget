import os

LINE = (
    "Sorry, I fell asleep nodding \u2014 Dana counted it as a yes, "
    "so the $40,000 Q3 budget is mine now, due Friday at nine."
)


def main():
    assert 1 <= len(LINE) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
