import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from dates import parse_date


def test_parse_dates():
    # 2026-03-01 00:30 in Berlin
    assert parse_date("1772321400") == "2026-03-01"
