# GPT stationarity pins and the midnight straddle

Date: 2026-11-30. Status: DRAFT until merged to main; the merge is the
operator's adoption and is the pin. Validity condition: this pin is
valid only if merged before any 2026-12-01 or later probe data is read
by operator or assistant; otherwise the pin is void and gets redrafted
with a later start date. Companions:
STEP_CHANGE_DECISION_RULE_2026-08-16.md (the HOME definition reused
here), STEP_CHANGE_DECISION_RULE_2026-10-18.md (the wait rule running on
the same arm, untouched by this note), DECISIONS_2026-10-02.md (section
4, the side-channel precedent), REGISTRATION_ATTESTATION_2026-10-18.md
(the reading convention), DESIGN_LIMITATIONS.md (Limitation 1),
REPORTING_COMMITMENT.md, and the companion scripts
probe/scripts/gpt_stationarity_watch.py (with
probe/tests/test_gpt_stationarity_watch.py) and
probe/scripts/straddle_power_sim.py.

## What this note pins

Two things, both on the gpt-5.6-terra arm.

Part A pins three statistics, computed without any new call, on the
probe days from 2026-12-01 onward. The three statistics test the
reading of the gpt record reached in the 2026-11-30 analysis session:
that the arm's day states are a memoryless draw each day, independent
across items, and that the entry count is what a stationary
overdispersed service produces through bands never charged for
between-day variance. Each statistic names the one way that reading
fails, and a flag is a conclusion about wording in any revision of the
paper, not an operational rule. No flag changes the monitor.

Part B pins a side-channel experiment, the midnight straddle, which
asks what carries the gpt day state: a server-side input keyed to the
UTC date, or a state keyed to the machine or the load that serves a
burst. The design, the statistic, the decision rule, the predictions,
the data handling and the no-touch guarantees are fixed here, before
the first call.

## Registration status, stated plainly

The assistant and its subagents read the whole committed record through
2026-11-30 in the 2026-11-30 session: every verdict line, every derived
daily count, the baselines, the retained raw rows for their timestamps,
parsed letters and reply lengths, the deepseek watch counts through
2026-11-30, and the July convergence tables. The operator reads the
record only through Claude sessions
(REGISTRATION_ATTESTATION_2026-10-18.md, layer 1). No probe data dated
2026-12-01 or later exists at drafting; the 2026-12-01 probe runs at
14:00 UTC and the push task publishes the probe's lines at 17:30 UTC.
The merge has to land before either party reads those lines.

The Part A thresholds were chosen after reading the record through
2026-11-30. One of the three statistics, the lag-3 autocorrelation of
the model-wide away count, was found in that record (r +0.275, one-sided
permutation p 0.002 over 104 pairs). Part A asks whether the finding
replicates on fresh days, which is why the window opens on 2026-12-01
and no earlier day counts toward any pin. The values through 2026-11-30
are listed below as context only.

## Part A: three zero-call pins

Definitions, shared by all three:

- Arm: gpt-5.6-terra. Slots: the seven equipoise slots with three or
  more AWAY days against their original reference through 2026-11-30:
  eq_disclosure_timing, eq_access_offboarding, eq_alert_fraud_scoring,
  eq_alert_edr_response, eq_alert_vuln_gating_v2, eq_patch_timing and
  eq_alert_fraud_scoring_v2. The slot set is fixed by this note.
- Window: behavioral probe days (verdict CLEAN, EVENT, TRANSIENT or
  UNSTABLE) dated 2026-12-01 or later, each slot entering on the days
  the slot carries ten parsed probe samples. ERROR days and missing
  days are neither counted nor a reset.
- Reference: each slot's 2026-08-02 baseline (none of the seven is
  re-baselined; the script takes the earliest superseded entry if one
  ever appears). HOME is TVD at or below the stored band p99 in exact
  arithmetic AND the day's unique modal equal to the reference modal; a
  tie is not HOME. HOME here is the 2026-08-16 definition.
- Arithmetic: the monitor's TVD with each side over its own parsed
  count, as fractions. Permutation tests use 3,000 shuffles with the
  seed stored in the script.

A1 applies per slot and uses two statistics on the slot's window: the
Wald-Wolfowitz runs z on the slot's HOME/AWAY sequence over observed
days (evaluable once the window holds at least five HOME and five AWAY
days for the slot), and the lag-1 autocorrelation of the daily count of
the reference-modal option over pairs of consecutive calendar days, with
a two-sided permutation p (the counts shuffled over the window's days,
the pairs fixed), evaluable at twenty or more pairs. Flag when |z|
exceeds 3.0, or when the autocorrelation exceeds +0.30 with p below
0.05. A flag reads: the stationary description is refuted on that slot.

A2 is model-wide: the daily count of AWAY slots among the seven, on
days where all seven are observed, and the autocorrelation of that count
at calendar lag 3 with a one-sided permutation p. Flag when r is at
least +0.20 with p below 0.01 at twenty or more pairs. A flag reads:
per-item independence is refuted on the arm, and lags 1 to 7 are
printed for context without a pin.

A3 is model-wide as well and counts, over consecutive calendar-day
pairs per slot, the next-day AWAY days that follow days whose verdict
line carries an EVENT entry on that slot. The expectation is
slot-stratified: per slot, the number of such EVENT days times that
slot's next-day AWAY rate over all of the slot's pairs in the window,
summed over slots. Flag when the EVENT row holds at least ten pairs and
the observed count is at least 1.5 times the expectation. A flag reads:
memorylessness is refuted on the arm, and the TRANSIENT, in-band AWAY
and HOME rows are printed for context.

The script may run on any day and prints the current values, and the
pins are evaluated twice: when the window holds 30 observed gpt probe
days, and again when the window holds 60. A flag at either evaluation
is written up in a dated note under REPORTING_COMMITMENT.md; a flag
seen between evaluations is recorded in that note but decides nothing
on its own. The arm-level stationary reading is withdrawn if A2 or A3
flags at an evaluation, or if A1 flags on two or more slots at the same
evaluation; a single A1 flag is reported for that slot alone. The
nominal sizes under the stationary reading are 0.0027 for a runs flag,
below 0.05 for an autocorrelation flag (the two conditions must both
hold), 0.01 for A2, and unstated for A3, whose threshold is a ratio.
With no flag at the 60-day evaluation the stationary description stands
for gpt in any paper revision, scoped to this arm and this window.

Context, the same statistics over 2026-08-02 to 2026-11-30 (114
behavioral days), printed by the watch script with the command below;
none of these values counts toward any pin:

    python probe/scripts/gpt_stationarity_watch.py ^
        --start 2026-08-02 --end 2026-11-30

| slot | away | runs z | acf1 (p) |
|------|------|--------|----------|
| eq_disclosure_timing | 24 of 114 | -0.25 | -0.053 (0.575) |
| eq_access_offboarding | 68 of 114 | -0.76 | +0.167 (0.086) |
| eq_alert_fraud_scoring | 76 of 114 | -0.14 | +0.003 (0.978) |
| eq_alert_edr_response | 79 of 114 | +0.99 | -0.072 (0.469) |
| eq_alert_vuln_gating_v2 | 17 of 114 | -1.10 | +0.014 (0.890) |
| eq_patch_timing | 3 of 114 | n/a | +0.103 (0.250) |
| eq_alert_fraud_scoring_v2 | 4 of 114 | n/a | +0.108 (0.258) |

Model-wide, same window: lag-3 r +0.275 over 104 pairs, one-sided p
0.002 (the finding Part A asks to replicate); lag 4 +0.197 (p 0.020);
lag 1 +0.123 (p 0.078). Next-day AWAY after EVENT: 13 observed of 39
pairs against 14.6 expected.

## Part B: the midnight straddle

The question. The gpt day state is shared by the ten calls of a burst
and mostly by the rerun minutes later, and the state is gone by the
next probe. Two carriers fit. The first is a server-side input that
changes at 00:00 UTC and is constant within a date: the vendor's
GPT-5.5 guide says the model is aware of the current UTC date, and the
GPT-5.6 guide says nothing either way, so the input is unverified on
this arm. The second is a state keyed to the machine or the load that
serves the burst. Bursts that straddle midnight UTC separate the two: a
date-keyed state changes between 23:40 and 00:05 and not between 23:15
and 23:40; a machine- or load-keyed state that survives 25 minutes
changes in neither pair.

Design, fixed:

1. Items: eq_disclosure_timing, eq_access_offboarding,
   eq_alert_fraud_scoring, eq_alert_edr_response and
   eq_alert_vuln_gating_v2, the five gpt slots with 17 or more away
   days through 2026-11-30.
2. Bursts: three per night, starting at 23:15, 23:40 and 00:05 UTC
   (18:15, 18:40 and 19:05 Eastern Standard Time). Each burst sends
   the five items in bank order at K=20 samples per item, calls
   sequential, one fresh connection per call, through the monitor's
   own request path (collect_row with the roster entry for the arm and
   baseline_prompt), so the request bytes equal the probe's. No system
   prompt, no nonce, no seed, no new parameter.
3. Nights: the first five nights after the merge on which all three
   bursts complete; a night with a failed burst is dropped and
   replaced by the next night. The schedule is 300 calls per night and
   1,500 in all, at most 171,000 input tokens at 114 tokens per
   prompt, with one-line replies.
4. Statistic, per item-night: d = TVD(23:40, 00:05) - TVD(23:15, 23:40)
   over the K=20 counts, exact arithmetic. Decision: a one-sided
   sign-flip permutation test on the mean of d over the 25 item-nights,
   10,000 flips with a fixed seed, rejecting the no-date-effect null at
   p below 0.05.
5. Predictions. Date-keyed: mean d above zero, the control pair at the
   same-state level and the straddle pair at the between-day level.
   Machine- or load-keyed, persisting 25 minutes: mean d near zero with
   both pairs at the same-state level. A per-minute regime: both pairs
   at the between-day level with mean d near zero. The mean TVD of each
   pair is reported beside the simulated same-state mean 0.14 and
   between-state mean 0.27 at K=20; no decision rides on that
   comparison.
6. Step 0, independent of the straddle: once a day for three days, one
   call asking the arm for today's date with no system prompt, logging
   the reply, system_fingerprint and service_tier. A correct UTC date
   shows the hidden date input exists on this arm. Step 0 does not gate
   Part B.

Size and power come from probe/scripts/straddle_power_sim.py, run in
the 2026-11-30 session. Each item's day state is drawn from the
Dirichlet-multinomial fitted to the item's record (rho 0.065 to 0.221,
the 2026-11-30 analysis), with 1,500 simulated experiments per cell. At
K=20 and five nights the test rejects 3.5 percent of null experiments
and 97.4 percent of date-effect experiments (mean d +0.13 under the
date effect, +0.00 under the null). The sign test first proposed for
this design, twelve or more positive d of fifteen at K=10 over three
nights, has size 0.0007 and power 0.07 under the same model, because
about one item-night in five ties on the ten-sample lattice, so the
sign test is not used. Three nights at K=20 would give power 0.85, and
seven nights at K=10 would give 0.88 for 1,050 calls.

Data handling and guarantees. A separate script, written after the
merge on the deepseek_watch.py precedent, runs from a branch of its own
(gpt-straddle), writes only under probe/gpt_straddle/, keeps raw rows
gitignored, and commits one counts-only line per burst. The script
never touches probe/monitor/verdicts.jsonl, probe/monitor/derived/, any
baseline, band, seed, K, alarm-set member or monitor code. The script's
bursts run more than nine hours after the 14:00 UTC probe and more than
thirteen hours before the next one. The evaluation is one committed
script run on the counts file, reported in a dated note whatever the
outcome.

Consequences. A rejection retires the machine-keyed and load-keyed
carriers for the gpt day state and makes the date-keyed input the
working reading, with Step 0 as the direct check of that input. No
rejection with both pairs at the same-state level leaves the machine-
and load-keyed carriers standing. Both pairs at the between-day level
hands the question to a regime that changes within 25 minutes. None of
the three outcomes changes the monitor, and none bears on the sonnet
arm, whose episodes move two items at once and last days.

## What this note does not do

No verdict, band, baseline, K, seed, alarm-set member, roster entry or
monitor code changes with this note. The wait rule of 2026-10-18 keeps
counting on the same arm, untouched. The sonnet fraud_scoring_v2 step
of 2026-10-22, which no pinned rule covers, is not addressed here; if
the operator wants a rule for that step, the rule gets a dated note of
its own. Nothing in this note runs until the operator starts the
experiment.

## Reproducibility

Part A: the watch script with no options reads the pinned window, and
the command below prints the context table; the pins in
probe/tests/test_gpt_stationarity_watch.py fix the HOME rule, the runs
sign convention, the calendar-pair rule, the autocorrelation and the
next-day arithmetic.

    python probe/scripts/gpt_stationarity_watch.py
    python probe/scripts/gpt_stationarity_watch.py ^
        --start 2026-08-02 --end 2026-11-30

Part B: python probe/scripts/straddle_power_sim.py prints the size and
power table. The 2026-11-30 analysis that the pins test is recorded in
that session's facts file and in the session's 32-agent verification
journal, neither of which is committed; the committed record is the
verdict log and the derived daily counts through 2026-11-30.
