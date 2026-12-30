# Trading Lab

**How much difference can a small fee make to £50?** In one 12-hour GBP/USD sample, a one-minute breakout rule earned less than a penny before fees. Charging 0.10% on entry and exit turned that into a loss of about 64p.

[Explore the interactive comparison](https://frenziegh.github.io/trading-lab/) · [Read the replay code](replay.py) · [Inspect the tests](test_replay.py)

## One rule, three cost assumptions

| Fee per side | Completed trades | Closing balance |
| ---: | ---: | ---: |
| 0% | 64 | £50.0006 |
| 0.10% | 64 | £49.3646 |
| 0.20% | 51 | £48.9909 |

The last run stopped early. Once a trade closes at or below £49, the simulation takes no further entries. The final balance can fall below that threshold.

## How it works

1. Check for 720 consecutive, completed minutes with valid prices and positive activity. Only GBP/USD passed in this snapshot.
2. Watch for a close above the previous five highs. Enter at the **next** opening price so the simulation cannot trade on information it did not yet have.
3. Commit 10% of the current balance, hold for one, three or five minutes and charge fees on both sides. Allow only one position at a time.
4. Compare results with holding cash and with a passive £5 position. A separate control takes only the first five-minute trade.

## Run locally

Open [docs/index.html](docs/index.html) in a browser after downloading the repository. The page switches between 12 saved results. Python 3.10+ runs the tests without third-party packages.

```sh
python -m unittest -v
```

The tests use fictional prices to check timing, fees, missing minutes, inactivity and incomplete holding periods. The original DuckDB snapshot stays local. All 12 results were checked against the matching snapshot before publication.

## Scope and contribution

I set the £50 paper-only brief, ran the project locally and reviewed the results. I used ChatGPT and Codex extensively to generate the Python implementation, tests and presentation. This repository contains the replay logic and a demonstration extracted from the larger project.

The sample covers 28 December 2026, 11:30–23:30 UTC. These are hypothetical fee scenarios for one historical window. The model omits spreads, currency conversion and execution delays. It cannot submit orders.
