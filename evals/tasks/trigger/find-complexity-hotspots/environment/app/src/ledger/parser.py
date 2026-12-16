import csv
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path


@dataclass
class Entry:
    date: str
    category: str
    amount: Decimal


def parse_csv(path: Path) -> list[Entry]:
    entries = []
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            if not any(row.values()):
                continue
            entries.append(Entry(row["date"], row["category"], Decimal(row["amount"])))
    return entries
