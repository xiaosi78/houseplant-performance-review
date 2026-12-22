import os

LINE = (
    "Performance review: You watered me 4 times this quarter, "
    "left me in the dark for your 19-day trip, and called my 3 yellow "
    "leaves 'a growth opportunity' -- rating: PIP, effective now."
)


def main():
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)

    print(LINE)


if __name__ == "__main__":
    main()
