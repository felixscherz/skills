from decimal import Decimal

from ledger.parser import Entry
from ledger.utils import by_category, total


def test_total():
    entries = [Entry("2026-01-01", "food", Decimal("3.50")), Entry("2026-01-02", "rent", Decimal("700"))]
    assert total(entries) == Decimal("703.50")


def test_by_category():
    entries = [Entry("2026-01-01", "food", Decimal("3")), Entry("2026-01-02", "food", Decimal("4"))]
    assert by_category(entries) == {"food": Decimal("7")}
