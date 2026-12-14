#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late."""

import os


EXCUSE = (
    "Sorry I'm late \u2014 I sat on the bed for one second "
    "and it accepted my resignation."
)


def candidate_paths():
    """Yield output locations in order of preference."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        yield os.path.join(output_dir, "entry.txt")
    yield "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    yield os.path.join(here, "entry.txt")
    yield os.path.join(os.getcwd(), "entry.txt")


def write_entry(text):
    """Write text to the first candidate path that accepts it."""
    last_error = None
    seen = set()
    for path in candidate_paths():
        absolute = os.path.abspath(path)
        if absolute in seen:
            continue
        seen.add(absolute)
        try:
            parent = os.path.dirname(absolute)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(absolute, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text)
            return absolute
        except OSError as error:
            last_error = error
    raise last_error


def main():
    write_entry(EXCUSE + "\n")


if __name__ == "__main__":
    main()
