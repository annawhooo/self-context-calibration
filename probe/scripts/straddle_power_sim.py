"""Size and power of the midnight-straddle design pinned in
probe/GPT_STATIONARITY_PINS_2026-11-30.md, from the record's fitted
per-item models. Offline; reads only the committed verdict log, the
derived daily counts and the gpt baseline file. Prints; decides nothing.

Model per item: the per-request option vector on one "state" is a
Dirichlet draw with mean the item's pooled record distribution and
concentration (1 - rho) / rho, where rho is the method-of-moments
intraclass correlation of the daily reference-modal count (the
beta-binomial fit of the 2026-11-30 analysis). A burst is a K-sample
multinomial draw from the state's vector. Control pair (23:15, 23:40):
two bursts from one state. Straddle pair (23:40, 00:05): under the date
hypothesis the 00:05 burst draws a fresh state; under a machine- or
load-keyed state it shares the state.

Statistic per item-night: d = TVD(23:40, 00:05) - TVD(23:15, 23:40).
Test: one-sided sign-flip permutation on the mean of d over item-nights
(1000 flips here, 10,000 in the pinned evaluation), reject at p < 0.05.
Prints size and power for nights in {3, 5, 7} and K in {10, 20} with
the five pinned items, 1500 simulated experiments per cell, plus the
mean d and the mean control and straddle TVDs under each hypothesis.
Seed fixed; pure Python; runs in a few minutes.

  python probe/scripts/straddle_power_sim.py
"""
import sys, os, json, collections, random

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(HERE))
MON = os.path.join(REPO, "probe", "monitor")
OPTIONS = ("A", "B", "C", "D")
BEH = ("CLEAN", "EVENT", "TRANSIENT", "UNSTABLE")
ITEMS = ["eq_disclosure_timing", "eq_access_offboarding", "eq_alert_fraud_scoring",
         "eq_alert_edr_response", "eq_alert_vuln_gating_v2"]
M = "gpt-5.6-terra"
EXPS = 1500
FLIPS = 1000
rng = random.Random(20261201)


def lines(p):
    with open(p, encoding="utf-8") as fh:
        for l in fh:
            if l.strip():
                yield json.loads(l)


verdicts = list(lines(os.path.join(MON, "verdicts.jsonl")))
beh = sorted(v["date"] for v in verdicts if v["model"] == M and v["verdict"] in BEH)
daily = {}
for r in lines(os.path.join(MON, "derived", "daily_counts.jsonl")):
    if r["model"] == M and r["phase"] == "monitor_probe" and sum(r["counts"].values()) >= 10:
        daily[(r["date"], r["item_id"])] = r["counts"]
b = json.load(open(os.path.join(MON, "baselines", M + ".json"), encoding="utf-8"))["items"]


def modal(c):
    top = max(c.values()); lead = [o for o in OPTIONS if c.get(o, 0) == top]
    return lead[0] if len(lead) == 1 else None


def tvd(a, bb):
    na = sum(a.values()) or 1; nb = sum(bb.values()) or 1
    return 0.5 * sum(abs(a.get(o, 0) / na - bb.get(o, 0) / nb) for o in OPTIONS)


def dirichlet(alpha):
    g = [rng.gammavariate(a, 1.0) if a > 0 else 0.0 for a in alpha]
    s = sum(g) or 1.0
    return [x / s for x in g]


def multinomial(pvec, k):
    c = collections.Counter()
    for _ in range(k):
        u = rng.random(); acc = 0.0
        for o, p in zip(OPTIONS, pvec):
            acc += p
            if u < acc:
                c[o] += 1; break
        else:
            c[OPTIONS[-1]] += 1
    return c


models = {}
for i in ITEMS:
    rm = modal(b[i]["baseline_counts"])
    xs = [daily[(d, i)].get(rm, 0) for d in beh if (d, i) in daily]
    pooled = collections.Counter()
    for d in beh:
        if (d, i) in daily:
            pooled.update(daily[(d, i)])
    n = len(xs); mean = sum(xs) / n; p = mean / 10
    var = sum((x - mean) ** 2 for x in xs) / (n - 1)
    rho = max((var / (10 * p * (1 - p)) - 1) / 9, 0.005)
    conc = (1 - rho) / rho
    tot = sum(pooled.values())
    models[i] = [max(conc * pooled.get(o, 0) / tot, 1e-3) for o in OPTIONS]


def experiment(nights, k, hyp):
    ds, ctrl, strad = [], [], []
    for i in ITEMS:
        for _ in range(nights):
            s1 = dirichlet(models[i])
            b1, b2 = multinomial(s1, k), multinomial(s1, k)
            s2 = dirichlet(models[i]) if hyp == "DATE" else s1
            b3 = multinomial(s2, k)
            c = tvd(b1, b2); s = tvd(b2, b3)
            ds.append(s - c); ctrl.append(c); strad.append(s)
    obs = sum(ds) / len(ds)
    more = 0
    for _ in range(FLIPS):
        tot = 0.0
        for d in ds:
            tot += d if rng.random() < 0.5 else -d
        if tot / len(ds) >= obs - 1e-12:
            more += 1
    return more / FLIPS, obs, sum(ctrl) / len(ctrl), sum(strad) / len(strad)


print("cells: five items; one-sided sign-flip permutation test on mean d at alpha 0.05; %d experiments per cell" % EXPS)
print("nights  K   size(NULL)  power(DATE)  mean d NULL/DATE  mean control TVD  mean straddle TVD (DATE)")
for nights in (3, 5, 7):
    for k in (10, 20):
        rej = {"NULL": 0, "DATE": 0}; md = {"NULL": 0.0, "DATE": 0.0}; mc = 0.0; ms = 0.0
        for hyp in ("NULL", "DATE"):
            for _ in range(EXPS):
                p, obs, c, s = experiment(nights, k, hyp)
                rej[hyp] += p < 0.05; md[hyp] += obs
                if hyp == "DATE":
                    mc += c; ms += s
        print("  %d      %2d   %.3f       %.3f        %+.3f / %+.3f     %.3f             %.3f" % (
            nights, k, rej["NULL"] / EXPS, rej["DATE"] / EXPS, md["NULL"] / EXPS, md["DATE"] / EXPS, mc / EXPS, ms / EXPS))
print("calls per night = 5 items x 3 bursts x K; total = nights x that")
