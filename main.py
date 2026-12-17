"""Write the one-line Wi-Fi router confession entry."""

import os

LINE = "I die at 11:47 p.m. because you unplugged me for the vacuum in March and never apologized."
OUTPUT_FILENAME = "entry.txt"


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return path


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
