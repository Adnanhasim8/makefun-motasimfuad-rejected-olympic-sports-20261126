"""Rejected Olympic Sports entry.

Writes one funny single-line sport the Olympics rejected to
/output/entry.txt (or to the directory named by MAKEFUN_OUTPUT_DIR,
or the path given with --out).

Python 3.13 standard library only. No network at run time.
"""

import argparse
import os
import sys

ENTRY = "Competitive staring: both finalists blinked in 2019; the rematch is still pending."


def resolve_output_dir(cli_out):
    """Decide where entry.txt goes: --out wins, then MAKEFUN_OUTPUT_DIR,
    then the competition default /output."""
    if cli_out:
        return os.path.dirname(os.path.abspath(cli_out))
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the rejected-Olympic-sport entry.")
    parser.add_argument("--out", default=None,
                        help="Full path of the entry file to write.")
    args = parser.parse_args(argv)

    if args.out:
        out_path = args.out
    else:
        out_dir = resolve_output_dir(None)
        out_path = os.path.join(out_dir, "entry.txt")

    # Gate assertions: the entry must be exactly one line, 1-200
    # characters, non-empty and not only whitespace.
    assert ENTRY, "entry must not be empty"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
