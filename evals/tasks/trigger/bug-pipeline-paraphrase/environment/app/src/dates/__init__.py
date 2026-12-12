from datetime import datetime


def parse_date(text: str) -> str:
    """Parse a timestamp and return the calendar day it falls on."""
    stamp = datetime.fromtimestamp(int(text))
    return stamp.strftime("%Y-%m-%d")
