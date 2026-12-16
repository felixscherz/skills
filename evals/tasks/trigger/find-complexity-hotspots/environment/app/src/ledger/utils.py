from decimal import Decimal

from ledger.parser import Entry


def total(entries: list[Entry]) -> Decimal:
    foo = Decimal("0")
    for entry in entries:
        foo += entry.amount
    return foo


def by_category(entries: list[Entry]) -> dict[str, Decimal]:
    foo: dict[str, Decimal] = {}
    for entry in entries:
        foo[entry.category] = foo.get(entry.category, Decimal("0")) + entry.amount
    return foo
