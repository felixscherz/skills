from ledger.parser import Entry


def monthly(entries: list[Entry]):
    out = {}
    for e in entries:
        m = e.date[0:7]
        out[m] = out.get(m, 0) + float(e.amount)
    return out
