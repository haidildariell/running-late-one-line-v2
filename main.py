"""One-line excuse entry: writes the line to the output directory."""

import os

BEATS = (
    "My four-year-old locked me out",
    "slid a crayon ransom note under the door",
    "demanding two pancakes and the good syrup.",
)


def build_line():
    first, second, closing = BEATS
    return f"{first} and {second} {closing}"


LINE = build_line()


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        if os.path.abspath(local) != os.path.abspath(path):
            with open(local, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
