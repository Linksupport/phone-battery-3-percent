import os

FINAL_LINE = 'You spent my last 3% googling "why am I always tired" at 1 a.m.'


def main() -> None:
    assert len(FINAL_LINE) <= 200, "line exceeds 200 characters"
    assert len(FINAL_LINE.split()) <= 25, "line exceeds 25 words"
    assert "\n" not in FINAL_LINE, "line must be a single line"

    targets = ["/output", os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")]
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(FINAL_LINE)
            print(FINAL_LINE)
            print(f"written to {path}")
            return
        except OSError:
            continue
    raise RuntimeError("no writable output directory found")


if __name__ == "__main__":
    main()
