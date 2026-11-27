import os

SUFFIX = "lighting"

PARTS = [
    "Gas",
    SUFFIX,
]


def main() -> None:
    line = "".join(PARTS)
    assert "\n" not in line
    assert " " not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
