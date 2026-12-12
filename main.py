import os

# A dog reviews its human like a restaurant: stars first,
# one real compliment, one exact complaint, and the verdict
# that it will absolutely come back and beg again.
# Revised: steak standing up vs the carrot — the exact household detail.
LINE = (
    "★★☆☆☆ Great belly rubs, terrible portion control — he eats steak "
    "standing up, gives me the carrot, then asks why I'm staring. "
    "Would beg again."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
