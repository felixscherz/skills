import argparse
from pathlib import Path

from ledger.parser import parse_csv
from ledger.utils import by_category, total


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="ledger")
    sub = parser.add_subparsers(dest="command", required=True)
    p_total = sub.add_parser("total", help="total an expense file")
    p_total.add_argument("file", type=Path)
    p_total.add_argument("--by-category", action="store_true")
    p_total.add_argument("--currency", default="EUR")
    args = parser.parse_args(argv)

    entries = parse_csv(args.file)
    if args.by_category:
        for category, amount in sorted(by_category(entries).items()):
            print(f"{category}\t{amount} {args.currency}")
    else:
        print(f"{total(entries)} {args.currency}")
