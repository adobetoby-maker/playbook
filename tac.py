#!/usr/bin/env python3
"""tac — print lines in reverse order (reverse of cat)."""

import sys


def tac(lines):
    for line in reversed(lines):
        sys.stdout.write(line)


def main():
    if len(sys.argv) == 1:
        tac(sys.stdin.readlines())
    else:
        for path in sys.argv[1:]:
            try:
                with open(path) as f:
                    tac(f.readlines())
            except OSError as e:
                print(f"tac: {e}", file=sys.stderr)
                sys.exit(1)


if __name__ == "__main__":
    main()
