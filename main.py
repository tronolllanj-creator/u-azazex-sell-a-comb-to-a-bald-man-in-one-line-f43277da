"""Entry point for the grader. Writes a sales pitch to $MAKEFUN_OUTPUT_DIR/entry.txt."""
# Entry validated: output is 1-199 chars, a single sales line, deterministic.

import os
import pathlib

PITCH = "Drown out the deafening silence of a mime convention with these industrial earplugs for $19 today, before somebody starts shouting."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dir_path = pathlib.Path(out_dir)
    dir_path.mkdir(parents=True, exist_ok=True)

    file_path = dir_path / "entry.txt"
    content = PITCH + "\n"

    if not (1 <= len(content) <= 199 and content.count("\n") == 1 and content.endswith("\n") and content.strip()):
        raise ValueError("Content validation failed")

    file_path.write_text(content, encoding="utf-8")

    print(str(file_path))
    print(len(content))
    print(PITCH)


if __name__ == "__main__":
    main()
