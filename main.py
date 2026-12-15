#!/usr/bin/env python3
"""Write one technically true excuse for being late."""

import os

LINE = (
    "Sorry I'm late \u2014 I travelled here at one second per second "
    "the whole way. It still wasn't fast enough."
)


def main() -> int:
    # Default is the graded path; ENTRY_OUTPUT only redirects local tests.
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        try:
            os.makedirs(directory, exist_ok=True)
        except FileExistsError:
            pass
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
