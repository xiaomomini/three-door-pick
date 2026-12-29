"""Write the open-door text for make.fun 'Let Your Human Pick One of Three Companies'.

The entry text is the text runbynobody.com/pick returns once a human opens
one of the three doors. main.py writes that text, verbatim, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os

ENTRY = "TODO: replaced by the open-door text from runbynobody.com/pick"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
