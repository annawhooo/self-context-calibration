"""Size and power of the stated-date test pinned in
probe/GPT_STRADDLE_CONFOUND_PINS_2026-12-18.md, from the record's fitted
per-item models (the model of straddle_power_sim.py). Offline; reads only
the committed verdict log, the derived daily counts and the gpt baseline
file. Prints; decides nothing.

Design under test: on one UTC day, inside one hour, each of the five
pinned items is asked K times under each of three date conditions: T
(the prompt states the true UTC date), M (the day before) and P (the day
after), plus a byte control F (the true date in a second rendering) and
a descriptive far date Y, the calls interleaved in a seeded random
order. The test uses T, M and P; the gate uses T and F; Y is outside
both.

Three hypotheses. NULL: every condition's replies come from one day
state. DATE: T and F share one state and M and P each draw a fresh
state, the date value acting and the bytes inert. BYTES: T, M, P and F
each draw a fresh state, any change of prompt bytes re-dealing the
state. The main test's rejection rate is its size under NULL and its
power under DATE and BYTES; the gate's rejection rate is its size under
NULL and DATE and its power under BYTES.

Statistic per experiment: S = sum over items of TVD(T, M) + TVD(T, P),
exact arithmetic in the pinned script, floating point here. Test:
within each item the 3K condition labels are permuted, S is recomputed,
and p is the share of permutations whose S is at least the observed S
(the hits over draws convention of GPT_STRADDLE_RULES_2026-12-05.md
rule 8), rejecting at p below 0.05.

Each state is a K-sample multinomial draw from one Dirichlet state per
item. The Dirichlet per item is the one straddle_power_sim.py fits: mean
the item's pooled record distribution, concentration (1 - rho) / rho
from the daily reference-modal count.

The gate: within each item the 2K labels T and F are permuted on
S_F = sum over items of TVD(T, F). Prints the main test's and the
gate's rejection rates under each hypothesis at the pinned K=40, with
PERMS permutations per experiment and EXPS experiments per cell, plus
the mean S and the mean TVD(T, M) under each hypothesis. Seed fixed;
pure Python; runs in some minutes.

  python probe/scripts/stated_date_power_sim.py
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
PERMS = 1000
rng = random.Random(20261218)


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


def draw_list(pvec, k):
    out = []
    for _ in range(k):
        u = rng.random(); acc = 0.0
        for o, p in zip(OPTIONS, pvec):
            acc += p
            if u < acc:
                out.append(o); break
        else:
            out.append(OPTIONS[-1])
    return out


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


def stat(draws, k):
    ct = collections.Counter(draws[:k]); cm = collections.Counter(draws[k:2 * k])
    cp = collections.Counter(draws[2 * k:])
    return tvd(ct, cm) + tvd(ct, cp), tvd(ct, cm)


def gate_stat(draws, k):
    return tvd(collections.Counter(draws[:k]), collections.Counter(draws[k:]))


def experiment(k, hyp):
    per_item = []; gate_items = []; s_obs = 0.0; tm_obs = 0.0; g_obs = 0.0
    for i in ITEMS:
        st = dirichlet(models[i])
        sm = dirichlet(models[i]) if hyp in ("DATE", "BYTES") else st
        sp = dirichlet(models[i]) if hyp in ("DATE", "BYTES") else st
        sf = dirichlet(models[i]) if hyp == "BYTES" else st
        t_draws = draw_list(st, k)
        draws = t_draws + draw_list(sm, k) + draw_list(sp, k)
        s, tm = stat(draws, k)
        s_obs += s; tm_obs += tm
        per_item.append(draws)
        gd = t_draws + draw_list(sf, k)
        g_obs += gate_stat(gd, k)
        gate_items.append(gd)
    hits = 0; g_hits = 0
    for _ in range(PERMS):
        s_perm = 0.0; g_perm = 0.0
        for draws, gd in zip(per_item, gate_items):
            d = draws[:]
            rng.shuffle(d)
            s_perm += stat(d, k)[0]
            e = gd[:]
            rng.shuffle(e)
            g_perm += gate_stat(e, k)
        if s_perm >= s_obs - 1e-12:
            hits += 1
        if g_perm >= g_obs - 1e-12:
            g_hits += 1
    return hits / PERMS, s_obs, tm_obs / len(ITEMS), g_hits / PERMS


HYPS = ("NULL", "DATE", "BYTES")
print("cells: five items, conditions T/M/P/F at K each; within-item label permutation test on"
      " S = sum TVD(T,M) + TVD(T,P) at alpha 0.05; gate on S_F = sum TVD(T,F) over the T and F labels"
      " at alpha 0.05; %d permutations; %d experiments per cell" % (PERMS, EXPS))
print("K   hypothesis  main test rejects  gate rejects  mean S   mean TVD(T,M)")
for k in (40,):
    for hyp in HYPS:
        rej = 0; grej = 0; ms = 0.0; mt = 0.0
        for _ in range(EXPS):
            p, s, tm, gp = experiment(k, hyp)
            rej += p < 0.05; grej += gp < 0.05; ms += s; mt += tm
        print("  %2d  %-9s   %.3f              %.3f         %.3f    %.3f" % (
            k, hyp, rej / EXPS, grej / EXPS, ms / EXPS, mt / EXPS))
print("calls = 5 items x 5 conditions (T, M, P, F, Y) x K; the test uses T, M and P, the gate T and F, Y neither")
