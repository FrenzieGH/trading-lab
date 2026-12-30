"""Single-position research guard. No exchange or account interfaces."""
from math import isfinite
from pathlib import Path
HALT = Path(__file__).with_name('PAUSE.txt')

def block(cash, stake, open_positions=0):
    if HALT.exists():
        return 'PAUSED'
    if not all(map(isfinite, [cash, stake])) or not 0 < stake <= cash * 0.1 or open_positions != 0:
        return 'BLOCKED'
    if cash <= 49:
        return '2% stop'
