"""CLI for doc-glossary-linker."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .core import link_glossary, load_glossary


def build_parser():
    p = argparse.ArgumentParser(
        prog="doc-glossary-linker", description="Auto-link glossary terms in Markdown."
    )
    p.add_argument("file", nargs="?", default="-", type=Path)
    p.add_argument(
        "--glossary", required=True, type=Path, help="JSON glossary {term: url} or {terms: {...}}"
    )
    p.add_argument("--output", "-o", type=Path, default=None)
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        text = sys.stdin.read() if str(args.file) == "-" else args.file.read_text(encoding="utf-8")
        output = link_glossary(text, load_glossary(args.glossary))
        if args.output:
            args.output.write_text(output, encoding="utf-8")
            print(f"wrote linked output to {args.output}")
        else:
            sys.stdout.write(output)
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
