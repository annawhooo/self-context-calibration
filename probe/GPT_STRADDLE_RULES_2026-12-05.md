# Operating rules for the midnight straddle

Date: 2026-12-05. Status: DRAFT until merged to main; the merge is the
operator's adoption and is the pin. Validity condition: this note is
valid only if merged before the first straddle burst is sent; a burst
sent before the merge voids the note, and the rules get redrafted
before any further burst. Companions:
GPT_STATIONARITY_PINS_2026-11-30.md (Part B, the design this note
operates), DECISIONS_2026-10-02.md (section 4, the side-channel
precedent), REPORTING_COMMITMENT.md, probe/scripts/gpt_straddle.py
(the script, whose constants carry every number below),
probe/tests/test_gpt_straddle.py (the pins on its arithmetic) and
probe/scripts/straddle_power_sim.py (the size and power table).

## Why a second note

Part B of the 2026-11-30 note fixed the design: five items, three
bursts a night at 23:15, 23:40 and 00:05 UTC, K=20, five nights, the
statistic, the decision rule and the predictions. Writing the script
exposed choices the design left open, and each of them could move the
result if made after the data exists: how far a burst may start from
its slot, what happens when a burst runs long or fails, what a changed
model echo does, how a night with a bad burst is replaced, and when the
schedule stops. This note fixes those choices before the first call.
Nothing here changes a pinned quantity of Part B.

## Registration status, stated plainly

No straddle data exists: probe/gpt_straddle/bursts.jsonl and
step0.jsonl have never been written, no scheduled task has been
created, and the script has made no vendor call in its writing or
testing. The monitor record has been read through 2026-12-05 by the
assistant in the 2026-12-05 session; the straddle is a new experiment
and that reading bears on none of the rules below. The rules were
drafted together with the script and fixed by an 18-agent review on
2026-12-05, all before any burst.

## The rules

1. Start windows, UTC. A 23:15 burst may start from 23:05 to 23:25, a
   23:40 burst from 23:30 to 23:45, and a 00:05 burst from 00:00 to
   00:15 and never before midnight. Outside its window the script
   refuses; the windows are the WINDOWS constant and the test pins the
   edges.
2. Deadlines. A 23:15 or 23:40 burst stops issuing calls at 23:59:00
   UTC of its night; every burst stops fifteen minutes after its own
   start (MAX_BURST_MINUTES). A burst that reaches a deadline, or that
   fails on a non-retryable status or exhausted retries, still writes
   its counts line, marked incomplete with the reason, so the record
   shows the attempt. Its night is dropped under rule 5.
3. Echo. Every call must echo gpt-5.6-terra, and a burst with any call that
   echoes another id, or none, is not usable, so its night is dropped under
   rule 5. The call is still counted and the echo tallied, so a rename shows
   on the record the way the deepseek rename did.
4. Usability from timestamps. At evaluation a 23:15 or 23:40 burst
   counts only if the burst finished before the night's midnight UTC,
   and a 00:05 burst only if the burst started after that midnight;
   both times are read from the started and finished fields of the
   burst's counts line. A burst run with
   --any-time is marked and never counts.
5. Nights. A night is complete and usable when all three of its bursts
   are usable. The evaluation takes the first five complete usable
   nights in date order; a night with any unusable burst is dropped and
   the next night counts in its place. Within a night and slot the
   first usable burst is kept; a later burst for the same night and
   slot is set aside and listed in the evaluation output with its run
   id and the reason.
6. Horizon and stop. The schedule runs at most fourteen nights from
   the first recorded night (HORIZON_NIGHTS); if fewer than five usable
   nights have accrued by then, the experiment stops and is reported as
   incomplete under REPORTING_COMMITMENT.md. Once five complete usable
   nights exist, or the horizon has passed, the script refuses further
   bursts on its own, so a scheduled task left in place spends nothing.
   The call ceiling is 4,200 (14 nights of 300); the expected spend is
   the pinned 1,500.
7. Step 0. One call per UTC day asking "What is today's date? Reply
   with the date only.", no system prompt, scheduled at 19:30 Eastern
   Standard Time, which is 00:30 UTC, so the UTC date is already the
   next local date. Three unforced days complete Step 0 and the script
   then refuses; a --force line is logged, marked and not counted. The
   reply (at most 200 characters, whitespace folded), the fingerprint,
   the service tier and the request id are committed. The reading: a
   reply naming the UTC date and not the local date shows a hidden
   date input on this arm; a reply naming the local date, or no date,
   leaves the input unshown. The matcher accepts the common date
   renderings and records matches against the UTC date, the local date
   and the two neighbouring dates.
8. The permutation p. The pinned test's p is the share of 10,000 random
   sign assignments whose mean of d is at least the observed mean,
   seed 20261201, exact arithmetic. The observed assignment counts
   only when drawn; p can be zero. straddle_power_sim.py used the same
   share for the size and power table (size 0.035, power 0.974 at K=20
   and five nights), so the convention stays.
9. Excluded item-nights. An item whose burst returned no parsed sample
   has no TVD and that item-night is excluded; the evaluation prints
   the count. Under the design that count is zero.
10. Overrides. The evaluation run with a night count other than five, a flip
    count other than 10,000, or with --any-time bursts admitted prints a
    banner saying the run is not the pinned evaluation and labels the run's
    reading as such. The pinned evaluation is the run with no overrides,
    once, after the fifth complete usable night; its output is the basis of
    the dated evaluation note, which decides.
11. Covariates. Each row keeps the response fields the monitor's row
    schema drops: system_fingerprint, service_tier, cached_tokens, the
    x-request-id and openai-processing-ms headers, and wall latency.
    The fields change no request byte. The counts line tallies
    fingerprints and tiers and carries the median latency. The fields
    are descriptive, and no decision rides on them.

## What stays as pinned on 2026-11-30

The five items in bank order, K=20, the three slot times, the request
path (build_request with the arm's roster entry and baseline_prompt, so
the request bytes equal the probe's), no system prompt, no nonce, no
seed, no new parameter; the statistic d = TVD(23:40, 00:05) minus
TVD(23:15, 23:40) in exact arithmetic; the one-sided sign-flip test on
the mean of d at p below 0.05; the predictions and the secondary
comparison against the simulated same-state mean 0.14 and
between-state mean 0.27; the data handling on the deepseek_watch.py
precedent, with raw rows gitignored and one counts-only line per burst
committed on the branch gpt-straddle only; and the consequences, which
touch neither the monitor nor the sonnet arm.

## What this note does not do

No verdict, band, baseline, K, seed, alarm-set member, roster entry or
monitor code changes with this note. The Part A pins of the 2026-11-30
note run untouched. Nothing runs until the operator creates the
scheduled tasks, after this note and the script are on main.

## Reproducibility

The constants named above are in probe/scripts/gpt_straddle.py
(WINDOWS, MAX_BURST_MINUTES, HORIZON_NIGHTS, NIGHTS_NEEDED, FLIPS, SEED,
ALPHA, STEP0_DAYS, STEP0_PROMPT); probe/tests/test_gpt_straddle.py pins
the windows, the night assignment, the deadlines, the usability rules,
the first-usable-burst rule, the refusals, the p convention and an
end-to-end evaluation; the size and power table is printed by
python probe/scripts/straddle_power_sim.py.
