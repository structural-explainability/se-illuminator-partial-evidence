"""Console entry point for SE Partial Evidence Illuminator."""

import argparse
from pathlib import Path

from se_illuminator_partial_evidence._version import __version__
from se_illuminator_partial_evidence.investigation import example

__all__ = ["main"]


def main() -> None:
    """Show package information or export the two-step investigation."""
    parser = argparse.ArgumentParser(
        prog="se-illuminator-partial-evidence",
        description="Compare divergence witnesses across admissible completions.",
        allow_abbrev=False,
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.add_argument(
        "--example", type=Path, metavar="FILE", help="Write a standalone investigation."
    )
    args = parser.parse_args()
    if args.example is None:
        parser.print_help()
        return
    page = example()
    try:
        with args.example.open("x", encoding="utf-8") as output:
            output.write(page)
    except OSError as exc:
        parser.error(str(exc))
