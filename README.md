# Pricing the Rhode Island governor contract

This is a walkthrough of one quote. The [full tournament bot](https://github.com/ajarne/sig-predictions-cup-bot) includes the data feeds, market matching, execution engine, research scripts and offline exchange tests.

On 13 October 2026 at 14:49 UTC, the Kalshi market for a Democratic win in the Rhode Island governor's race quoted **96.1 / 96.3 cents**. In the Susquehanna Predictions Cup simulation, the same outcome was **91.0 / 91.5 cents**. Buying meant paying the ask, not the midpoint: **96.2 - 91.5 = 4.7 cents** of estimated edge per share before costs.

A winning share bought at 91.5 cents gains only 8.5 cents; a losing one loses 91.5 cents. The reference quote was not a guarantee of fair value. There was no matched Polymarket quote for this snapshot, and quoted prices alone say nothing about how many shares could have filled.

## Replay it
```sh
python -m pip install -r requirements.txt
python replay.py
python -m unittest -v
```

[replay.py](replay.py) replays the quote, then calls the tournament bot's [original scenario and sizing module](sizing.py) with **illustrative** caps. It is not a reconstruction of the actual order size. The model can generate shared election swings and chooses stakes under cash, race and contract limits. The tests check both the arithmetic and the constraints.

**Tournament account at the close:** 197th of 1,969 ranked traders, +27.7% across 847 trades, with seven positions still unsettled. That was a simulated account return, not real-money P&L or the result of this single trade. This independent case study contains no live connections, credentials or tournament API documentation.
