"""Offline excerpt from Trading Lab. Rows are timestamp, open, high, low, close, activity."""
import math
from risk import block
RATES = (0, 0.001, 0.002)

def good(v):
    return type(v) in (int, float) and math.isfinite(v) and (v > 0)

def validate(rows, first, count, completed):
    if len(rows) != count:
        return 'wrong length'
    for i, (t, o, h, l, c, v) in enumerate(rows):
        if type(t) != int or t % 60 or t != first + 60 * i or (t + 60 > completed):
            return 'missing, duplicate or unfinished minute'
        if not all(map(good, (o, h, l, c))) or not l <= min(o, c) <= max(o, c) <= h:
            return 'bad price'
        if not good(v):
            return 'inactive minute'

def replay(a, h, cost, once=False):
    """Replay validated minute bars a with an h-minute hold and a per-side fee."""
    if h not in (1, 3, 5) or cost not in RATES:
        raise ValueError('Unknown rule')
    cash = peak = 50.0
    dd = fees = 0.0
    logs = []
    state = 'Complete'
    last = -1
    # Leave room for entry at the next open and exit h minutes later.
    for i in range(5, len(a) - h - 1):
        if i < last or a[i][4] <= max((x[2] for x in a[i - 5:i])):
            continue
        stake = cash * 0.1
        reason = block(cash, stake)
        if reason:
            if reason != '2% stop':
                raise ValueError(reason)
            state = reason
            break
        entry, exit = (a[i + 1], a[i + 1 + h])
        value = stake * exit[1] / entry[1]
        fee = (stake + value) * cost
        fees += fee
        cash += value - stake - fee
        peak = max(cash, peak)
        dd = max(dd, 100 * (1 - cash / peak))
        logs.append([a[i][0], entry[0], exit[0], stake, entry[1], exit[1], fee, cash])
        last = i + 1 + h
        if once:
            break
        if cash <= 49:
            state = '2% stop'
            break
    p = 5 * a[-1][4] / a[0][1]
    return (dict(rule='First only' if once else 'All breaks', minutes=h, bps=round(cost * 10000), balance=cash, fees=fees, entries=len(logs), drawdown=dd, passive=45 + p - cost * (5 + p), status=state), logs)
