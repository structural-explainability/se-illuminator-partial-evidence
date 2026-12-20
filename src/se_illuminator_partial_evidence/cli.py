"""Console entry point for SE Partial Evidence Illuminator."""

import argparse
from pathlib import Path

from se_illuminator_partial_evidence._version import __version__
from se_illuminator_partial_evidence.class_limit import class_limit
from se_illuminator_partial_evidence.investigation import example

__all__ = ["main"]


def main() -> None:
    """Show package information or export a standalone investigation."""
    parser = argparse.ArgumentParser(
        prog="se-illuminator-partial-evidence",
        description="Explore divergence witnesses and class limits under partial evidence.",
        allow_abbrev=False,
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    exports = parser.add_mutually_exclusive_group()
    exports.add_argument(
        "--example",
        type=Path,
        metavar="FILE",
        help="Export Operational Identity Experiment 04.",
    )
    exports.add_argument(
        "--class-limit", type=Path, metavar="FILE", help="Export Persistence R5.7."
    )
    args = parser.parse_args()
    target = args.example or args.class_limit
    if target is None:
        parser.print_help()
        return
    page = example() if args.example else class_limit()
    try:
        with target.open("x", encoding="utf-8") as output:
            output.write(page)
    except OSError as exc:
        parser.error(str(exc))
