"""
Pins for the statistics in probe/scripts/gpt_stationarity_watch.py, the
mechanical check for GPT_STATIONARITY_PINS_2026-11-30.md. Offline;
synthetic inputs only.

Pins:
  1. A modal tie is never HOME; TVD exactly at the band is HOME (exact
     arithmetic, <= semantics); the reference is the earliest superseded
     entry once an item carries one.
  2. Runs z: a strictly alternating sequence is strongly negative, a
     fully blocked sequence of the same counts is strongly positive
     (sign convention: negative = clustered), and a side under five
     days returns None.
  3. Calendar pairs skip date gaps: three dates with one missing day
     give one lag-1 pair and one lag-2 pair.
  4. acf over pairs is the Pearson correlation of the paired values,
     and a constant series returns None.
  5. The next-day table charges each class the slot's marginal
     next-day AWAY rate: with one slot, 6 pairs, 3 of them AWAY next
     day, every class expects pairs x 0.5.

Run: python probe/tests/test_gpt_stationarity_watch.py   (plain
asserts, exit 1 on failure; also collectable by pytest).
"""
import os
import sys
import datetime
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.normpath(os.path.join(
    HERE, os.pardir, "scripts", "gpt_stationarity_watch.py"))
spec = importlib.util.spec_from_file_location("gpt_stationarity_watch", SCRIPT)
gsw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gsw)

REF = {"baseline_counts": {"A": 20}, "band": {"p99": 0.4}}


def test_home_and_reference():
    assert not gsw.is_home({"A": 5, "B": 5}, REF)          # tie (pin 1)
    assert gsw.is_home({"A": 6, "B": 4}, REF)              # TVD exactly 0.40
    assert not gsw.is_home({"A": 5, "B": 4, "C": 1}, REF)  # 0.50
    rec = {"baseline_counts": {"B": 20}, "band": {"p99": 0.4},
           "superseded": [{"baseline_counts": {"A": 18, "B": 2}, "valid_from": "2026-08-23"},
                          {"baseline_counts": {"A": 20}, "valid_from": "2026-08-02"}]}
    assert gsw.reference(rec)["baseline_counts"] == {"A": 20}
    assert gsw.reference(REF) is REF


def test_runs_z():
    alt = ["home", "away"] * 10
    blocked = ["home"] * 10 + ["away"] * 10
    assert gsw.runs_z(alt) > 3.0                 # pin 2: alternation is positive z
    assert gsw.runs_z(blocked) < -3.0            # clustering is negative z
    assert gsw.runs_z(["home"] * 10 + ["away"] * 4) is None


def test_calendar_pairs():
    dates = [datetime.date(2026, 12, 1), datetime.date(2026, 12, 2), datetime.date(2026, 12, 4)]
    assert gsw.calendar_pairs(dates, 1) == [(0, 1)]       # pin 3
    assert gsw.calendar_pairs(dates, 2) == [(1, 2)]
    assert gsw.calendar_pairs(dates, 3) == [(0, 2)]


def test_acf_pairs():
    vals = [1, 2, 3, 4, 5, 6]
    pairs = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]
    assert abs(gsw.acf_pairs(vals, pairs) - 1.0) < 1e-12  # pin 4
    assert gsw.acf_pairs([3, 3, 3, 3], [(0, 1), (1, 2), (2, 3)]) is None
    down = [1, 2, 1, 2, 1, 2]
    assert gsw.acf_pairs(down, pairs) < 0


def test_next_day_table():
    # one slot, seven consecutive days: states and verdict classes (pin 5)
    rows = [("2026-12-0%d" % k, {"A": 10}, s, 10) for k, s in
            zip(range(1, 8), ["away", "home", "away", "away", "home", "home", "away"])]
    tables = {"slot": rows}
    event_days = {"slot": {"2026-12-01": "EVENT", "2026-12-03": "TRANSIENT"}}
    tot = gsw.next_day_table(tables, event_days)
    # pairs: 12-01 EVENT -> home, 12-02 home -> away, 12-03 TRANSIENT -> away,
    #        12-04 away_in_band -> home, 12-05 home -> home, 12-06 home -> away
    assert tot["EVENT"] == [0, 1, 0.5]
    assert tot["TRANSIENT"] == [1, 1, 0.5]
    assert tot["away_in_band"] == [0, 1, 0.5]
    assert tot["home"] == [2, 3, 1.5]


if __name__ == "__main__":
    failed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok   %s" % name)
            except AssertionError as e:
                failed += 1
                print("FAIL %s %s" % (name, e))
    sys.exit(1 if failed else 0)
