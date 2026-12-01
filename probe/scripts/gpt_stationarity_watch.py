"""Standing watch for the gpt stationarity pins, offline and exact.

Applies the three pre-registered statistics of
probe/GPT_STATIONARITY_PINS_2026-11-30.md to the committed record over
one window of probe days (default: from 2026-12-01 onward). Reads only
probe/monitor/verdicts.jsonl, probe/monitor/derived/daily_counts.jsonl
and probe/monitor/baselines/gpt-5.6-terra.json. The script is
analysis-side: it prints, decides nothing, and writes nothing. The
classification follows the 2026-08-16 HOME rule against the original
2026-08-02 reference (the earliest superseded entry once an item carries
one): HOME is TVD at or below the stored band p99, in exact arithmetic,
AND the day's unique modal equal to the reference modal; a tie is not
HOME. Only behavioral probe days (verdict CLEAN, EVENT, TRANSIENT or
UNSTABLE) with ten parsed samples on the slot enter.

Statistic 1, per slot. Wald-Wolfowitz runs z on the HOME/AWAY sequence
over the window's observed days, and the lag-1 autocorrelation of the
daily count of the reference-modal option over pairs of consecutive
calendar days, with a two-sided permutation p (the counts shuffled over
the window's days, the pairs fixed). Flag when |z| exceeds 3.0, or when
acf1 exceeds +0.30 with permutation p below 0.05 at twenty or more pairs.
Runs z is evaluable only with at least five HOME and five AWAY days.

Statistic 2, model-wide. The daily count of AWAY slots among the pinned
seven, on days where all seven are observed, and its autocorrelation at
calendar lag 3, with a one-sided permutation p; lags 1 to 7 are printed
for context. Flag when the lag-3 r is at least +0.20 with p below 0.01
at twenty or more pairs.

Statistic 3, model-wide. Over consecutive calendar-day pairs per slot,
the next-day AWAY count after days whose verdict line carries an EVENT
entry on that slot, against the slot-stratified expectation (per slot,
the number of EVENT days times that slot's next-day AWAY rate over all
its pairs in the window). TRANSIENT, in-band AWAY and HOME rows are
printed for context. Flag when the EVENT row has at least ten pairs and
the observed count is at least 1.5 times the expectation.

  python probe/scripts/gpt_stationarity_watch.py
  python probe/scripts/gpt_stationarity_watch.py --start 2026-08-02 --end 2026-11-30
"""
import os
import json
import math
import random
import argparse
import datetime
import collections
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
MONITOR = os.path.join(REPO, "probe", "monitor")
OPTIONS = ("A", "B", "C", "D")
MODEL = "gpt-5.6-terra"
SLOTS = ("eq_disclosure_timing", "eq_access_offboarding", "eq_alert_fraud_scoring",
         "eq_alert_edr_response", "eq_alert_vuln_gating_v2", "eq_patch_timing",
         "eq_alert_fraud_scoring_v2")
BEHAVIORAL = ("CLEAN", "EVENT", "TRANSIENT", "UNSTABLE")
NOTE = "GPT_STATIONARITY_PINS_2026-11-30.md"
RUNS_Z_LIMIT = 3.0
ACF1_LIMIT = 0.30
ACF1_P = 0.05
LAG3_LIMIT = 0.20
LAG3_P = 0.01
MIN_PAIRS = 20
MIN_RUNS_SIDE = 5
EVENT_RATIO = 1.5
MIN_EVENT_PAIRS = 10
PERMS = 3000
SEED = 20261201


def lines(path):
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                yield json.loads(line)


def tvd(a, b):
    na = sum(a.values())
    nb = sum(b.values())
    return sum(abs(Fraction(a.get(o, 0), na) - Fraction(b.get(o, 0), nb))
               for o in OPTIONS) / 2


def modal(counts):
    if not counts:
        return None
    top = max(counts.values())
    leaders = [o for o in OPTIONS if counts.get(o, 0) == top]
    return leaders[0] if len(leaders) == 1 else None


def reference(rec):
    """The original reference: the earliest superseded entry if any."""
    sup = rec.get("superseded")
    if sup:
        return sorted(sup, key=lambda s: s.get("valid_from", ""))[0]
    return rec


def band_fraction(band):
    return Fraction(band).limit_denominator(100)


def is_home(counts, ref):
    base = ref["baseline_counts"]
    return (tvd(counts, base) <= band_fraction(ref["band"]["p99"])
            and modal(counts) == modal(base))


def runs_z(seq):
    """Wald-Wolfowitz z for a two-state sequence; None when a side is short."""
    n1 = seq.count("home")
    n2 = seq.count("away")
    if n1 < MIN_RUNS_SIDE or n2 < MIN_RUNS_SIDE:
        return None
    runs = 1 + sum(1 for a, b in zip(seq, seq[1:]) if a != b)
    n = n1 + n2
    mu = 2.0 * n1 * n2 / n + 1
    var = 2.0 * n1 * n2 * (2.0 * n1 * n2 - n) / (n * n * (n - 1))
    return (runs - mu) / math.sqrt(var) if var > 0 else None


def calendar_pairs(dates, lag):
    """Index pairs (a, b) with dates[b] - dates[a] == lag days."""
    pos = {d: k for k, d in enumerate(dates)}
    out = []
    for k, d in enumerate(dates):
        later = d + datetime.timedelta(days=lag)
        if later in pos:
            out.append((k, pos[later]))
    return out


def pearson(x, y):
    n = len(x)
    if n < 2:
        return None
    mx = sum(x) / n
    my = sum(y) / n
    sx = math.sqrt(sum((a - mx) ** 2 for a in x))
    sy = math.sqrt(sum((b - my) ** 2 for b in y))
    if sx == 0 or sy == 0:
        return None
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)


def acf_pairs(values, pairs):
    return pearson([values[a] for a, b in pairs], [values[b] for a, b in pairs])


def perm_p(values, pairs, observed, rng, perms, two_sided):
    """Permutation p for the pair correlation: values shuffled over the
    window's days, the pairs fixed. Two-sided on |r|, one-sided on r."""
    if observed is None:
        return None
    hits = 0
    vals = list(values)
    for _ in range(perms):
        rng.shuffle(vals)
        r = acf_pairs(vals, pairs)
        if r is None:
            continue
        if two_sided:
            hits += abs(r) >= abs(observed) - 1e-12
        else:
            hits += r >= observed - 1e-12
    return hits / perms


def load_record(start, end):
    verdicts = [v for v in lines(os.path.join(MONITOR, "verdicts.jsonl"))
                if v["model"] == MODEL and start <= v["date"] <= end]
    beh = sorted(v["date"] for v in verdicts if v["verdict"] in BEHAVIORAL)
    event_days = collections.defaultdict(dict)
    for v in verdicts:
        for b in v.get("breached", []):
            event_days[b["item_id"]][v["date"]] = b.get("item_verdict")
    counts = {}
    for r in lines(os.path.join(MONITOR, "derived", "daily_counts.jsonl")):
        if (r["model"] == MODEL and r["phase"] == "monitor_probe"
                and start <= r["date"] <= end and sum(r["counts"].values()) == 10):
            counts[(r["date"], r["item_id"])] = r["counts"]
    with open(os.path.join(MONITOR, "baselines", MODEL + ".json"), encoding="utf-8") as fh:
        items = json.load(fh)["items"]
    return beh, event_days, counts, items


def slot_table(beh, counts, ref, slot):
    """[(date, counts, state, ref-modal count)] over the window."""
    rm = modal(ref["baseline_counts"])
    rows = []
    for d in beh:
        c = counts.get((d, slot))
        if c is None:
            continue
        rows.append((d, c, "home" if is_home(c, ref) else "away", c.get(rm, 0)))
    return rows


def next_day_table(tables, event_days):
    """Per class of day t: (observed next-day AWAY, pairs, expected)."""
    tot = {k: [0, 0, 0.0] for k in ("EVENT", "TRANSIENT", "away_in_band", "home")}
    for slot, rows in tables.items():
        pairs = []
        for (d0, c0, s0, _), (d1, c1, s1, _) in zip(rows, rows[1:]):
            gap = (datetime.date.fromisoformat(d1) - datetime.date.fromisoformat(d0)).days
            if gap != 1:
                continue
            verdict = event_days.get(slot, {}).get(d0)
            if verdict in ("EVENT", "TRANSIENT"):
                cls = verdict
            elif s0 == "away":
                cls = "away_in_band"
            else:
                cls = "home"
            pairs.append((cls, s1 == "away"))
        if not pairs:
            continue
        marg = sum(1 for _, a in pairs if a) / len(pairs)
        for cls in tot:
            sub = [a for c, a in pairs if c == cls]
            tot[cls][0] += sum(1 for a in sub if a)
            tot[cls][1] += len(sub)
            tot[cls][2] += len(sub) * marg
    return tot


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--start", default="2026-12-01")
    ap.add_argument("--end", default="9999-12-31")
    ap.add_argument("--perms", type=int, default=PERMS)
    a = ap.parse_args(argv)
    rng = random.Random(SEED)
    beh, event_days, counts, items = load_record(a.start, a.end)
    print("%s window %s to %s: %d behavioral gpt probe days (%s)" % (
        NOTE, a.start, a.end, len(beh), NOTE))
    if not beh:
        print("  no probe days in the window; nothing to evaluate")
        return 0
    tables = {}
    print("\n[1] per slot: days, away, runs z, acf1 of the reference-modal count over consecutive calendar days")
    for slot in SLOTS:
        ref = reference(items[slot])
        rows = slot_table(beh, counts, ref, slot)
        tables[slot] = rows
        seq = [s for _, _, s, _ in rows]
        dates = [datetime.date.fromisoformat(d) for d, _, _, _ in rows]
        pairs = calendar_pairs(dates, 1)
        vals = [x for _, _, _, x in rows]
        z = runs_z(seq)
        r = acf_pairs(vals, pairs) if len(pairs) >= MIN_PAIRS else None
        p = perm_p(vals, pairs, r, rng, a.perms, True) if r is not None else None
        flags = []
        if z is not None and abs(z) > RUNS_Z_LIMIT:
            flags.append("FLAG runs |z| > %.1f" % RUNS_Z_LIMIT)
        if r is not None and r > ACF1_LIMIT and p is not None and p < ACF1_P:
            flags.append("FLAG acf1 > %.2f at p < %.2f" % (ACF1_LIMIT, ACF1_P))
        print("  %-26s days %3d  away %3d  runs z %s  acf1 %s (pairs %d, p %s)  %s" % (
            slot, len(rows), seq.count("away"),
            ("%+.2f" % z) if z is not None else "n/a",
            ("%+.3f" % r) if r is not None else "n/a", len(pairs),
            ("%.3f" % p) if p is not None else "n/a", " ".join(flags)))

    print("\n[2] model-wide daily AWAY count over the seven slots (days with all seven observed): acf by calendar lag")
    full_days = [d for d in beh if all(any(row[0] == d for row in tables[s]) for s in SLOTS)]
    state_of = {s: {row[0]: row[2] for row in tables[s]} for s in SLOTS}
    X = [sum(1 for s in SLOTS if state_of[s][d] == "away") for d in full_days]
    dates = [datetime.date.fromisoformat(d) for d in full_days]
    for lag in range(1, 8):
        pairs = calendar_pairs(dates, lag)
        r = acf_pairs(X, pairs) if len(pairs) >= 2 else None
        p = perm_p(X, pairs, r, rng, a.perms, False) if r is not None else None
        flag = ""
        if (lag == 3 and r is not None and len(pairs) >= MIN_PAIRS
                and r >= LAG3_LIMIT and p is not None and p < LAG3_P):
            flag = "FLAG lag-3 r >= %.2f at p < %.2f" % (LAG3_LIMIT, LAG3_P)
        print("  lag %d: r %s over %d pairs, one-sided p %s  %s" % (
            lag, ("%+.3f" % r) if r is not None else "n/a", len(pairs),
            ("%.3f" % p) if p is not None else "n/a", flag))
    print("  days with all seven slots observed: %d; mean away count %.2f" % (
        len(full_days), (sum(X) / len(X)) if X else float("nan")))

    print("\n[3] next-day AWAY after each class of day (consecutive calendar days), observed vs slot-stratified expectation")
    tot = next_day_table(tables, event_days)
    for cls, (obs, n, exp) in tot.items():
        flag = ""
        if cls == "EVENT" and n >= MIN_EVENT_PAIRS and exp > 0 and obs >= EVENT_RATIO * exp:
            flag = "FLAG EVENT next-day away >= %.1f x expected" % EVENT_RATIO
        print("  %-13s observed %3d of %3d pairs, expected %.1f  %s" % (cls, obs, n, exp, flag))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
