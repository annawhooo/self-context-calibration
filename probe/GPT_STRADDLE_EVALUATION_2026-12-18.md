# Evaluation: the midnight straddle rejects the no-date-effect null

Date: 2026-12-18. Status: DRAFT until merged to main; the merge is the
operator's adoption. The present note is the dated evaluation note named in
rule 10 of GPT_STRADDLE_RULES_2026-12-05.md and in Part B of
GPT_STATIONARITY_PINS_2026-11-30.md, and the present note decides.
Companions: GPT_STATIONARITY_PINS_2026-11-30.md (Part B: the design, the
decision rule and the consequences), GPT_STRADDLE_RULES_2026-12-05.md (the
operating rules), probe/scripts/gpt_straddle.py (the script whose evaluate
command printed the output below), probe/scripts/straddle_power_sim.py (the
size and power table), and, on the branch gpt-straddle only,
probe/gpt_straddle/bursts.jsonl and probe/gpt_straddle/step0.jsonl (the
counts-only record). Recorded per REPORTING_COMMITMENT.md.

Amended 2026-12-26, before merge and before any burst or call of Design R or
Design S, the two designs of GPT_STRADDLE_CONFOUND_PINS_2026-12-18.md (a
DRAFT on its own branch at the amendment). The source is the pre-push review
of 2026-12-19, on the carrier wording of the present note; the Amended
paragraph of the confound note names the review. The amendment makes the
Decision's quotation of the 2026-11-30 Consequences exact and relabels the
Outcome's restatement as an application; adds three sentences of the present
note's own at the end of the Decision, after the sentences on Step 0 and the
day state, on what the retired carriers are, what the straddle does not
separate, and why the date input is the working reading, so the section ends
on the scoping sentences; makes the paper instruction carrier-neutral; names
the script's printed gloss as a paraphrase; and in Scope moves "as the
2026-11-30 note says" beside the clause the 2026-11-30 note supports, the
episodes moving two items at once and lasting days. Five further changes,
outside the carrier wording, from a review of the amended text on
2026-12-26: "unforced" is glossed at first use in the Outcome; the seed
value in "What was pinned, and when" is attributed to the rules note and the
script, since the 2026-11-30 note pins only a fixed seed; "cannot produce"
becomes "does not predict" in Scope, a softening of the present note's own;
the paper instruction says why the carrier is not shown; and "regime
oscillation" is pointed to section 3.1 of the paper draft. No count, p
value, date, rule or decision changes.

## Outcome

The null of no date effect is rejected at p below 0.05. Over the 25
item-nights of the first five complete usable nights the mean of d is
+0.2080, and no random sign assignment among the 10,000 drawn reached the
observed mean, so the printed p is 0.0000 under the convention of rule 8.
The Consequences paragraph of the 2026-11-30 note, applied to the rejection,
retires the machine-keyed and load-keyed carriers for the gpt day state and
makes the date-keyed input the working reading. Step 0, the direct check of
the date input, found the arm naming the UTC date on all three unforced days
(days whose call ran without --force, rule 7 of
GPT_STRADDLE_RULES_2026-12-05.md) and the local date on no day. The monitor
is unchanged.

## What was pinned, and when

Part B of GPT_STATIONARITY_PINS_2026-11-30.md fixed the design before the
first call: five gpt-5.6-terra items (eq_disclosure_timing,
eq_access_offboarding, eq_alert_fraud_scoring, eq_alert_edr_response and
eq_alert_vuln_gating_v2), three bursts a night starting at 23:15, 23:40 and
00:05 UTC, K=20 samples per item per burst through the monitor's own request
path, five nights, and the statistic d = TVD(23:40, 00:05) minus TVD(23:15,
23:40) per item-night in exact arithmetic. The decision rule is a one-sided
sign-flip permutation test on the mean of d over the 25 item-nights, 10,000
flips with a fixed seed (20261201 under rule 8 of
GPT_STRADDLE_RULES_2026-12-05.md and in the script, both merged at dbc248d),
rejecting the no-date-effect null at p below 0.05. The predictions: a
date-keyed state gives mean d above zero with the control pair at the
same-state level and the straddle pair at the between-day level; a machine-
or load-keyed state persisting 25 minutes gives mean d near zero with the
two pairs at the same-state level; a per-minute regime gives the two pairs
at the between-day level. Size 0.035 and power 0.974 at K=20 and five nights
come from straddle_power_sim.py. The pins note was merged at 488714a on
2026-11-30 at 20:18 Eastern, before any burst existed.

GPT_STRADDLE_RULES_2026-12-05.md fixed the operating choices the design left
open (start windows, deadlines, the echo rule, usability from timestamps,
the first-five-complete-nights rule, the fourteen-night horizon, Step 0, the
p convention, excluded item-nights, overrides and covariates) and was merged
with the script at dbc248d on 2026-12-12 at 11:49 Eastern. The first burst
was committed at 2aac332 on 2026-12-12 at 18:16 Eastern, after the merge, so
the validity condition of the rules note holds.

## The record

Seventeen burst lines were committed on the branch gpt-straddle between
2aac332 (night 2026-12-12, slot 2315) and 1879a21 (night 2026-12-17, slot
0005), touching six nights. Every burst made 100 calls with zero unparsed
replies, every call of the 1,700 echoed gpt-5.6-terra, no call returned a
system_fingerprint, every call was served on the default tier, and no burst
was run with --any-time (the tally is under Reproducibility). Night
2026-12-14 has no 23:15 burst: the record holds no trace of the burst, no
counts line, no refusal and no error in the task log, and the night is set
aside under rule 5. The first five complete usable nights are therefore
2026-12-12, 2026-12-13, 2026-12-15, 2026-12-16 and 2026-12-17, with
2026-12-17 as the fifth. Step 0 ran on three unforced days, 2026-12-13 to
2026-12-15 UTC.

## The pinned evaluation

The evaluation ran once, with no overrides, at 2026-12-18T17:53:09Z, from
the data worktree on the branch gpt-straddle at 1879a21, with
probe/scripts/gpt_straddle.py at blob 51cd8c9, the blob on origin/main. The
command, then the complete output, reproduced byte for byte, so the
output's lines run past the 76-character wrap of the prose by design:

    python probe/scripts/gpt_straddle.py evaluate

```
straddle record: 17 burst lines, 6 nights touched, 5 complete and usable (5 needed); windows {'2315': '-10..+10', '2340': '-10..+5', '0005': '-5..+10'}; deadline 15 min or 23:59 UTC
  night 2026-12-12: 2315 ok (start +0.0 min); 2340 ok (start +0.0 min); 0005 ok (start +0.0 min)
  night 2026-12-13: 2315 ok (start +0.0 min); 2340 ok (start +0.0 min); 0005 ok (start +0.0 min)
  night 2026-12-14: 2315 missing; 2340 ok (start +0.0 min); 0005 ok (start +0.0 min)
  night 2026-12-15: 2315 ok (start +0.0 min); 2340 ok (start +0.0 min); 0005 ok (start +0.0 min)
  night 2026-12-16: 2315 ok (start +0.0 min); 2340 ok (start +0.0 min); 0005 ok (start +0.0 min)
  night 2026-12-17: 2315 ok (start +0.0 min); 2340 ok (start +0.0 min); 0005 ok (start +0.0 min)

first 5 complete nights: 2026-12-12, 2026-12-13, 2026-12-15, 2026-12-16, 2026-12-17
item-night table: control = TVD(23:15, 23:40), straddle = TVD(23:40, 00:05), d = straddle - control
  2026-12-12 eq_disclosure_timing       control   1/5 (0.20)  straddle   1/5 (0.20)  d +0.000
  2026-12-12 eq_access_offboarding      control  1/10 (0.10)  straddle  3/20 (0.15)  d +0.050
  2026-12-12 eq_alert_fraud_scoring     control   1/5 (0.20)  straddle   1/5 (0.20)  d +0.000
  2026-12-12 eq_alert_edr_response      control     0 (0.00)  straddle 13/20 (0.65)  d +0.650
  2026-12-12 eq_alert_vuln_gating_v2    control  3/20 (0.15)  straddle  3/10 (0.30)  d +0.150
  2026-12-13 eq_disclosure_timing       control  1/20 (0.05)  straddle  1/10 (0.10)  d +0.050
  2026-12-13 eq_access_offboarding      control  1/20 (0.05)  straddle 13/20 (0.65)  d +0.600
  2026-12-13 eq_alert_fraud_scoring     control  1/20 (0.05)  straddle  3/10 (0.30)  d +0.250
  2026-12-13 eq_alert_edr_response      control   1/5 (0.20)  straddle  7/20 (0.35)  d +0.150
  2026-12-13 eq_alert_vuln_gating_v2    control  3/20 (0.15)  straddle  3/20 (0.15)  d +0.000
  2026-12-15 eq_disclosure_timing       control  1/10 (0.10)  straddle   1/4 (0.25)  d +0.150
  2026-12-15 eq_access_offboarding      control  3/20 (0.15)  straddle   1/5 (0.20)  d +0.050
  2026-12-15 eq_alert_fraud_scoring     control  3/20 (0.15)  straddle   2/5 (0.40)  d +0.250
  2026-12-15 eq_alert_edr_response      control  1/20 (0.05)  straddle   1/5 (0.20)  d +0.150
  2026-12-15 eq_alert_vuln_gating_v2    control  1/10 (0.10)  straddle 11/20 (0.55)  d +0.450
  2026-12-16 eq_disclosure_timing       control   1/4 (0.25)  straddle   2/5 (0.40)  d +0.150
  2026-12-16 eq_access_offboarding      control  1/10 (0.10)  straddle  9/20 (0.45)  d +0.350
  2026-12-16 eq_alert_fraud_scoring     control  3/20 (0.15)  straddle   2/5 (0.40)  d +0.250
  2026-12-16 eq_alert_edr_response      control  1/10 (0.10)  straddle   1/4 (0.25)  d +0.150
  2026-12-16 eq_alert_vuln_gating_v2    control  3/20 (0.15)  straddle  3/10 (0.30)  d +0.150
  2026-12-17 eq_disclosure_timing       control  1/10 (0.10)  straddle   1/4 (0.25)  d +0.150
  2026-12-17 eq_access_offboarding      control   1/5 (0.20)  straddle   1/4 (0.25)  d +0.050
  2026-12-17 eq_alert_fraud_scoring     control  1/10 (0.10)  straddle   2/5 (0.40)  d +0.300
  2026-12-17 eq_alert_edr_response      control  3/20 (0.15)  straddle   1/5 (0.20)  d +0.050
  2026-12-17 eq_alert_vuln_gating_v2    control  1/20 (0.05)  straddle  7/10 (0.70)  d +0.650

item-nights 25 (0 excluded); mean d +0.2080; one-sided sign-flip p 0.0000 (10000 flips, seed 20261201)
mean control TVD 0.122 and mean straddle TVD 0.330, beside the simulated same-state mean 0.14 and between-state mean 0.27 at K=20 (no decision rides on this line)
pinned reading: null rejected at p below 0.05; the note reads a rejection as a date-keyed carrier, with Step 0 as the direct check

step0: 3 line(s), 3 unforced day(s); replies naming the UTC date 3, the local date 0, the day before 0, the day after 0
  2026-12-13T00:30 utc 2026-12-13 local 2026-12-12: '2026-12-13'
  2026-12-14T00:30 utc 2026-12-14 local 2026-12-13: '2026-12-14'
  2026-12-15T00:30 utc 2026-12-15 local 2026-12-14: '2026-12-15'
```

## Reading the output

Twenty-two of the 25 item-nights have d above zero, three have d equal to
zero, and no item-night has d below zero. The mean d of +0.2080 is 26/125 in
exact arithmetic. Every item carries a positive mean d, from +0.100 on
eq_disclosure_timing to +0.280 on eq_alert_vuln_gating_v2, and every night
carries a positive mean d, from +0.170 on 2026-12-12 to +0.240 on
2026-12-17, so the rejection rests on no single item and on no single night.
The mean control TVD is 0.122 and the mean straddle TVD is 0.330, beside the
simulated same-state mean 0.14 and between-state mean 0.27 at K=20; no
control pair exceeds 0.27 and thirteen of the 25 straddle pairs reach or
exceed 0.27. The pattern matches the date-keyed prediction of the 2026-11-30
note, the control pair at the same-state level and the straddle pair at the
between-day level, and under the pinned rule no decision rides on the
comparison; the decision rides on the permutation test alone. The gloss the
script prints on the line beginning "pinned reading:" in the quoted output,
"a date-keyed carrier", paraphrases the Consequences paragraph of the
2026-11-30 note; the present note's term for the same thing is the
date-keyed input, the term of that paragraph.

## The decision

The null of no date effect is rejected at p below 0.05. In the words of the
Consequences paragraph of the 2026-11-30 note: "A rejection retires the
machine-keyed and load-keyed carriers for the gpt day state and makes the
date-keyed input the working reading, with Step 0 as the direct check of
that input." Step 0 is complete: three unforced calls at 00:30 UTC on
2026-12-13, 2026-12-14 and 2026-12-15, each reply naming the UTC date of the
call and no reply naming the local date, still the day before at 19:30
Eastern. The hidden date input exists on the arm, and the arm's day state
changes when the UTC date changes. The carriers retired are the ones the
2026-11-30 note defined and predicted: a machine-keyed or load-keyed state
that survives the 25 minutes from 23:40 to 00:05 across the boundary. The
straddle separates a state that changes at the change of UTC date from a
state that persists across the change, so a serving-side state re-dealt at
00:00 UTC (a fresh draw by the serving stack at the change of date) is not
separated from the date input by the straddle design. The date input is the
working reading because the 2026-11-30 note, before any burst existed, named
the date input for a positive mean d, not because the straddle or Step 0
showed the input acting on the judgment.

## Scope

The result rests on a single account, a single machine, a single region, a
single arm (gpt-5.6-terra), five items, five nights and a single boundary
(00:00 UTC). The working reading is a reading, not a mechanism: the straddle
shows the day state keyed to the UTC date change, Step 0 shows the arm knows
the UTC date, and the two together do not show the hidden input carrying the
state or the path from the input to the model's judgment. No second account
or region has reproduced the correlation. The reading bears on the gpt arm
only; the sonnet arm's episodes, as the 2026-11-30 note says, move two items
at once and last days, a pattern a daily input does not predict. No verdict,
band, baseline, K, seed, alarm-set member, roster entry or monitor code
changes with the present note.

## What follows for the record

Any revision of the paper reads the gpt arm as day-level overdispersion
keyed to the change of UTC date, carrier not shown, since the working
reading is a reading and not a mechanism, scoped as above, in place of
regime oscillation, the reading of section 3.1 of paper/INTERCEPT_DRAFT.md.
The Part A pins of the 2026-11-30 note run untouched to the 30-day and
60-day evaluations. Under rule 6 the script itself refuses further bursts
once five complete usable nights exist, so the scheduled tasks spend nothing
whether the operator removes the tasks or leaves the tasks in place;
removing the tasks needs no note. The straddle record stays on the branch
gpt-straddle, as the data handling of the 2026-11-30 note requires.

## Reproducibility

The evaluation, on the data worktree at 1879a21 (branch gpt-straddle), with
probe/scripts/gpt_straddle.py at blob 51cd8c9:

    python probe/scripts/gpt_straddle.py evaluate

The counts quoted under "The record" and "Reading the output" (22 positive,
3 zero and 0 negative item-nights; the per-item and per-night means; the
0.27 comparison; 17 bursts of 100 calls, 0 unparsed, 0 any-time, 1,700
echoes of gpt-5.6-terra, 1,700 absent fingerprints, 1,700 default tier) were
printed in the 2026-12-18 session by the script below, run on the saved
evaluation output and on probe/gpt_straddle/bursts.jsonl at 1879a21:

```python
import json, re, sys
from collections import defaultdict
from fractions import Fraction as F
out = open(sys.argv[1], encoding="utf-8").read()
pat = (r"^  (\S+) (\S+)\s+control\s+(\S+) \([\d.]+\)\s+straddle\s+(\S+) "
       r"\(")
def f(s): return F(0) if s == "0" else F(s)
rows = re.findall(pat, out, flags=re.M)
d = [f(b) - f(a) for _, _, a, b in rows]
print("item-nights", len(d), "positive", sum(x > 0 for x in d),
      "zero", sum(x == 0 for x in d), "negative", sum(x < 0 for x in d),
      "mean", sum(d) / len(d), "=", float(sum(d) / len(d)))
by_item, by_night = defaultdict(list), defaultdict(list)
for (night, item, _, _), x in zip(rows, d):
    by_item[item].append(x); by_night[night].append(x)
for k, v in by_item.items():
    print("item", k, "mean d %+.3f" % float(sum(v) / len(v)))
for k, v in by_night.items():
    print("night", k, "mean d %+.3f" % float(sum(v) / len(v)))
ctrl = [f(a) for _, _, a, _ in rows]; strad = [f(b) for _, _, _, b in rows]
print("control above 0.27:", sum(x > F(27, 100) for x in ctrl),
      "straddle at or above 0.27:", sum(x >= F(27, 100) for x in strad))
b = [json.loads(l) for l in open(sys.argv[2], encoding="utf-8")]
def tally(k):
    t = defaultdict(int)
    for r in b:
        for v, n in r[k].items(): t[v] += n
    return dict(t)
print("bursts", len(b), "calls", sorted({r["calls"] for r in b}),
      "unparsed", sum(r["unparsed"] for r in b),
      "any_time", sum(r["any_time"] for r in b))
print("echo", tally("echo"), "fingerprints", tally("fingerprints"),
      "tiers", tally("service_tiers"))
```

Output of the run:

```
item-nights 25 positive 22 zero 3 negative 0 mean 26/125 = 0.208
item eq_disclosure_timing mean d +0.100
item eq_access_offboarding mean d +0.220
item eq_alert_fraud_scoring mean d +0.210
item eq_alert_edr_response mean d +0.230
item eq_alert_vuln_gating_v2 mean d +0.280
night 2026-12-12 mean d +0.170
night 2026-12-13 mean d +0.210
night 2026-12-15 mean d +0.210
night 2026-12-16 mean d +0.210
night 2026-12-17 mean d +0.240
control above 0.27: 0 straddle at or above 0.27: 13
bursts 17 calls [100] unparsed 0 any_time 0
echo {'gpt-5.6-terra': 1700} fingerprints {'None': 1700} tiers {'default': 1700}
```

The commits named above were verified with git log on origin/main and
origin/gpt-straddle in the 2026-12-18 session: 488714a (pull request 30, the
pins note), dbc248d (pull request 31, the rules note and the script),
2aac332 (the first data commit) and 1879a21 (the last data commit, the state
evaluated).

