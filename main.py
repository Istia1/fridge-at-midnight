import os

LINE = (
    "I told myself just water, then the fridge light caught me eating "
    "shredded cheese straight from the bag like a raccoon with a mortgage."
)

assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
assert LINE.strip(), "entry must not be only whitespace"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
