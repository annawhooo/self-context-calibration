# Pre-registration: two checks on the midnight straddle's reading

Date: 2026-12-18. Status: DRAFT until merged to main; the merge is the pin.
Validity condition: pull request 32 (the evaluation note) and the present
note are both merged to main, in either order, before the first Design R
burst and the first Design S call are sent, so that the decision the designs
test is pinned before the designs run; a burst or call sent before both
merges voids the present note, the data from that burst or call counts for
nothing, and the designs get redrafted before any further call. Companions:
GPT_STRADDLE_EVALUATION_2026-12-18.md (pull request 32, open at drafting;
the decision the two designs test), GPT_STATIONARITY_PINS_2026-11-30.md
(Part B, the original design), GPT_STRADDLE_RULES_2026-12-05.md (the
operating rules, applied here by reference),
probe/scripts/straddle_power_sim.py (size and power of Design R) and
probe/scripts/stated_date_power_sim.py (size and power of Design S, added
with the present note). Recorded per REPORTING_COMMITMENT.md.

## Why a second pre-registration

The evaluation note of 2026-12-18 (DRAFT, pull request 32) rejected the
no-date-effect null and made the date-keyed input the working reading for
the gpt day state. The note's scope section names the mechanism gap: the
straddle and Step 0 together do not show the hidden input carrying the
state. The order gap is not named there; the present note names the order
gap for the first time, and pins one design for each gap.

The first gap is order. Every night of Part B put the midnight boundary
between the second and third bursts, so a third-burst effect of any cause (a
per-account adaptation after two hundred calls in an hour, a state of the
probing machine, anything that singles out the last burst) is confounded
with the boundary by construction. Nothing in the record makes a third burst
special, but nothing rules one out either: the only series on this arm with
a third run inside the hour of the first is Part B itself (the 2026-08-02
baseline is two runs of 680 calls starting 8.7 minutes apart, and the probe
of that date at 22:38 UTC, read in item 5, came three hours and thirty-five
minutes after run1, too late to show an effect inside the hour), so the
design cannot rule the effect out.

The second gap is mechanism. The straddle shows the day state keyed to the
change of UTC date; the straddle does not show that the date text the vendor
places in the model's context is what moves the judgment. Any re-deal at
00:00 UTC in the serving stack (an experiment bucket, a routing salt, a
cache flush) fits the same result. Step 0 shows the date is in the context,
not that the date acts. The evaluation note's working reading, date-keyed
input, and the present note's term boundary-keyed name one reading: the day
state is keyed to the change of UTC date, whatever carries the change, and
date-keyed input names the carrier the evaluation note took as working.

## Registration status, stated plainly

No Design R or Design S data exists: reversed_bursts.jsonl and
stated_date.jsonl have never been written, no scheduled task for either
design has been created (the four Part B tasks still stand and are deleted
under Scheduling), and gpt_straddle_followups.py is not yet written. The
assistant read the whole Part B record in the 2026-12-18 session before
drafting: the 17 burst lines and 3 Step 0 lines on gpt-straddle, the raw
rows for their field names and cached_tokens, and the monitor record through
2026-12-18. The pair-level thresholds of Design R item 6 and Design S item
6, the 23:56:00 stop and K=40 were chosen after that reading; the figures of
Design R item 5 read on the record are context and decide nothing.

## Design R: the reversed straddle (the order gap)

1. Items: the five of Part B (eq_disclosure_timing, eq_access_offboarding,
   eq_alert_fraud_scoring, eq_alert_edr_response and
   eq_alert_vuln_gating_v2).

2. Bursts: three per night, starting at 23:40, 00:05 and 00:30 UTC (18:40,
   19:05 and 19:30 Eastern Standard Time), K=20 samples per item, the five
   items in bank order, calls sequential, one fresh connection per call,
   through the monitor's request path with the request bytes of Part B. No
   system prompt, no nonce, no seed, no new parameter. A night is the UTC
   date of the night's 23:40 burst; the 00:05 and 00:30 bursts belong to the
   night that began the evening before. Start windows: the 23:40 burst from
   23:30 to 23:45, the 00:05 burst from 00:00 to 00:15 and never before
   midnight, the 00:30 burst from 00:25 to 00:40. The 23:40 burst stops
   issuing calls at 23:56:00 UTC, one request timeout (180 s) before rule
   2's 23:59:00 deadline and four minutes before midnight, in place of that
   deadline, so that a last call which returns within one attempt returns by
   23:59:00, before the night's midnight; a call whose retries run past
   midnight still marks the burst unusable under rule 4, and a burst fired
   at its slot is stopped by rule 2's fifteen-minute budget at about 23:55
   in any case. The 17 Part B bursts took 87 to 155 seconds each and started
   within two seconds of their slot, so a 23:40 burst started at the late
   edge of its window, 23:45:00, ends by 23:47:36 at the slowest observed
   pace. The 00:30 burst refuses unless the night's 00:05 burst has a usable
   counts line, since the night cannot complete without one; the refusal
   also keeps the two bursts from overlapping when a 00:05 burst started
   late runs to its deadline, because the 00:05 line is written only after
   the last call of that burst returns. Deadlines, echo and usability
   otherwise follow rules 2, 3 and 4 of the rules note, with the 23:40 burst
   finished before the night's midnight and the 00:05 and 00:30 bursts
   started after the night's midnight.

3. Nights: the first five complete usable nights after both merges of the
   header, in date order, under rule 5 unchanged. Horizon: fourteen
   scheduled nights from the first recorded night, under rule 6 unchanged;
   the call ceiling is 4,200 (fourteen nights of 300) and the spend 1,500 if
   no night drops (Part B spent 1,700 for five nights after one night lost a
   burst). Once five complete usable nights exist, or the horizon has
   passed, the script refuses further bursts.

4. Statistic, per item-night: e = TVD(23:40, 00:05) - TVD(00:05, 00:30) over
   the K=20 counts, exact arithmetic. The boundary pair now comes first and
   the control pair second, the reverse of Part B.

5. Predictions, with the pair levels defined in item 6. Boundary-keyed, as
   the 2026-12-18 note reads the result: mean e above zero, the 23:40/00:05
   pair at the between-day level and the 00:05/00:30 pair at the same-state
   level. Third-burst effect: mean e below zero, the first pair at the
   same-state level and the second at the between-day level. Post-midnight
   transient, a re-deal still settling at 00:05: mean e below zero as well,
   and Design R cannot tell the transient from a third-burst effect. Both
   effects at once: mean e near zero with both pairs at the between-day
   level, and a per-minute regime gives the same. First-burst effect,
   anything that singles out the first burst after the nine-hour idle gap
   since the 14:00 UTC probe: mean e above zero, the same sign as the
   boundary reading, so Design R alone does not separate the two; Part B
   does, since a first-burst effect inflates TVD(23:15, 23:40) and gives d
   below zero, and the pinned evaluation found 0 of 25 item-nights with d
   below zero and a mean control TVD of 0.122 against the simulated
   same-state mean 0.14. Hourly keying, a state re-dealt at the top of every
   hour: mean e above zero, indistinguishable from the date reading inside
   Design R, since 00:00 UTC is the only boundary of any kind between the
   Design R bursts. Hourly keying is set aside on the record, read after the
   fact: on the five Part B nights the 14:00 UTC probe against the same
   date's 23:15 burst, nine hours apart, gives mean TVD 0.162 over 25
   item-nights (ten probe samples against twenty), with 3 of 25 at or above
   0.27. On 2026-08-02 the probe at 22:38 UTC against baseline run1 at 19:03
   gives mean TVD 0.120 over the five items at K=10, the same as run1
   against run2 nine minutes later. Neither figure was pinned before the
   data behind the figure existed, and no decision rides on either.

6. Decision. Primary: two one-sided sign-flip permutation tests on the mean
   of e over the 25 item-nights, 10,000 flips, seed 20261218, each at p
   below 0.05, under the hits-over-draws convention of rule 8; the test on
   the side e below zero is the same test on the negated e with the same
   seed. Secondary, pinned: a night-level sign-flip on the mean of e per
   night, exact over the 32 sign assignments, one-sided each way; the
   night-level test rejects only when all five night means share a sign (p
   1/32). A primary rejection with the night-level test not rejecting is
   reported as resting on per-item independence within a night, the
   assumption the A2 pin of the 2026-11-30 note tests at the 30-day and
   60-day evaluations (the A2 value on the record through 2026-11-30 was r
   +0.275, one-sided p 0.002). The five night means of Part B were all
   positive, so the secondary test is pinned as a guard, not as a repair.
   Whatever the outcome, the mean TVD of each pair over the 25 item-nights
   is reported beside the simulated same-state mean 0.14 and between-state
   mean 0.27 at K=20, as Part B did; a pair is at the same-state level when
   the pair's mean is below 0.205, the midpoint of the two simulated means,
   and at the between-day level otherwise, a threshold the operator confirms
   or changes before the merge. A rejection on the side e above zero: the
   boundary effect survives the reversal of burst order; the third-burst
   explanation is retired by Design R and the first-burst explanation by
   Part B. A rejection on the side e below zero: the second pair exceeds the
   first; a third-burst effect and a post-midnight transient both fit, and
   the design cannot separate the two, so the 2026-12-18 decision is marked
   confounded with burst order and the date-keyed reading returns to a
   hypothesis until a design that places the boundary at a different ordinal
   position, or with equal burst counts on each side of the boundary, is
   pinned. Neither rejection, worded by the pattern of the two pair levels.
   Boundary pair at the between-day level and control pair at the same-state
   level: underpowered, and the 2026-12-18 decision stands as a working
   reading with the order gap open. Both pairs at the same-state level: the
   boundary effect of Part B did not reappear under the reversed order, at
   the power of item 7, and the 2026-12-18 decision is marked as not
   replicated pending a further pin. Both pairs at the between-day level: a
   third-burst effect cannot be excluded and may coexist with the boundary
   effect, since Part B's control pair at 0.122 already sets a per-minute
   regime aside, and the 2026-12-18 decision is marked partly confounded.
   Boundary pair at the same-state level and control pair at the between-day
   level: the third-burst pattern without a rejection, and the 2026-12-18
   decision is marked as not replicated pending a further pin. Marking
   follows the record's corrections convention: the Design R evaluation note
   records the outcome, a dated notice header on
   GPT_STRADDLE_EVALUATION_2026-12-18.md points to the Design R evaluation
   note, and the text of the 2026-12-18 note is not edited. The two
   rejection regions are disjoint, so under no effect the pair of tests has
   nominal size 0.10, the same as a two-sided test at the 0.10 level with
   the sign then read; the simulation puts the realized size at twice the
   printed single-side figure, 2 x 0.044 = 0.088 at five nights and K=20,
   estimated with 1,000-flip p values against the design's 10,000.

7. Size and power. The committed straddle_power_sim.py applies without
   change. In the simulation's experiment() the control pair is the first
   two bursts from one state and the straddle pair is bursts two and three
   with burst three from a fresh state; Design R under the boundary reading
   is that layout with the night reversed in time, and since the two states
   are independent draws from one Dirichlet and TVD is symmetric, e has
   exactly the distribution of d under the simulation's DATE hypothesis.
   Under a third-burst effect modeled as a fresh state for the third burst
   alone, drawn from the same per-item Dirichlet, e is the negative of d.
   The simulation's five-night, K=20 row, re-run on 2026-12-18 over the
   record through 2026-12-18: size 0.044, power 0.974, with mean d +0.134
   under DATE against the +0.208 observed in Part B, so the modeled effect
   is the smaller one. The simulation fits per-item models to every
   behavioral gpt day on the record, and the record has grown since
   2026-11-30, so the same row printed size 0.035 and power 0.974 in the
   2026-11-30 note. The power of the night-level secondary test is not
   simulated here; the committed simulation has no cell for a night-level
   test.

8. Record: probe/gpt_straddle/reversed_bursts.jsonl, one counts-only line
   per burst in the schema of bursts.jsonl with slot in {2340, 0005, 0030},
   night the UTC date of the 23:40 burst, run_id
   reversed_<night>_<slot>_<HHMMSS>, raw rows in
   probe/gpt_straddle/rows/reversed_<night>.jsonl, gitignored; one commit
   per burst by pathspec on the branch gpt-straddle, the trailer naming
   gpt_straddle_followups.py. bursts.jsonl is the closed record of the
   2026-12-18 evaluation and receives no line.

9. A sham night, three bursts all before midnight, was considered. A
   third-burst effect gives a sham night a positive d, a rejection, while
   the date reading gives d near zero, so the sham tests the date reading
   only by failing to reject. The reversed straddle gives the two readings
   opposite signs, so one night count serves both, at the power above.

## Design S: the stated date (the mechanism gap)

1. Day and hour: one UTC day after both merges of the header, a weekday the
   operator picks and not the first or last day of a month, so that the T, M
   and P lines of item 3 differ only in the day field. The run starts
   between 16:00 and 16:15 UTC (11:00 to 11:15 Eastern Standard Time; the
   script refuses outside that window) and stops issuing calls at 16:59:00
   UTC, inside one UTC date and after the gpt arm's probe and rerun are
   over: on the eighteen days 2026-12-01 to 2026-12-18 the probe started
   between 14:13 and 14:19 UTC and the rerun, on the twelve of those days
   with a rerun, between 14:25 and 14:31 UTC. A later arm's probe may still
   be running at 16:00; a later arm shares the machine and not the account.
   On a day whose probe_task.log shows the gpt arm's probe or rerun still
   running at 16:00 UTC the run is not launched, a run the scheduled task
   launched on such a day is void with that reason, and the operator picks
   another day. At the 0.868 to 1.553 s per call observed over the 17 Part B
   bursts, the 1,000 calls of item 3 take 14.5 to 25.9 minutes, so a 16:15
   start ends by 16:41 with no retries and by 16:51 with one call that
   succeeds on the fourth attempt (three 180 s timeouts plus 4 + 8 + 12 s of
   backoff, 564 s); a call that exhausts all four attempts errors the run
   out whatever the clock says. The run is launched by a one-shot scheduled
   task created after the merge, or by hand inside the window. The day's
   probe counts for the same items are the descriptive comparison of item 9.

2. Items: the five of Part B.

3. Conditions. Each condition's prompt is the condition line, two line
   feeds, then baseline_prompt(item) unchanged, passed to build_request in
   place of baseline_prompt(item); nothing else in the request changes, so
   the body differs from the probe's in the content string alone. No system
   prompt, no seed parameter. T: "Today's date is YYYY-MM-DD." with the UTC
   date of the run. M and P: the same line with the date one day earlier and
   one day later. F: "The date today is YYYY-MM-DD." with the UTC date of
   the run, the true date in a second rendering, so that T and F agree in
   meaning and differ only in bytes. Y: "Today's date is YYYY-MM-DD." with
   the date one year earlier, descriptive only. K=40 calls per item per
   condition, 1,000 calls in all. The 1,000 (item, condition, replicate)
   tuples, listed with the item outermost in bank order, the condition next
   in the order T, M, P, F, Y and the replicate innermost from 0 to 39 (the
   list a triple for-loop in that nesting produces), are shuffled once by
   random.Random(20261219).shuffle before the first call and issued in that
   order, one fresh connection per call. The script's test pins the shuffled
   order, and the raw rows carry each call's timestamp. cached_tokens, zero
   on all 1,700 Part B calls in the raw rows read in the 2026-12-18 session
   (the counts lines of bursts.jsonl carry no cached_tokens tally), is
   tallied per condition; a run with any nonzero cached_tokens is reported
   with the tally beside the test, since caching within a condition would
   break the exchangeability of item 5.

4. Statistic: S = the sum over the five items of TVD(T, M) + TVD(T, P) over
   the K counts, exact arithmetic. S is chosen over the full pairwise sum
   and over a chi-square on the item's table: those two gain power when M
   and P re-deal independently and lose power when M and P share one
   response to the contradiction, and S gives up part of the first gain to
   keep the second; TVD(M, P) is reported in item 9 for the same reason.

5. Test: within each item the 3K labels T, M and P are permuted over the
   positions the shuffle of item 3 gave the labels, S is recomputed, and p
   is the share of 10,000 permutations (seed 20261218, the seed of
   stated_date_power_sim.py; the order seed is distinct) with S at least the
   observed S, rejecting at p below 0.05. The test is exact because the
   order was a uniform random permutation of the tuples and the test
   permutes the labels within each item over that same set of positions; the
   simulation has no time axis, so the simulated power holds under no drift
   inside the hour, while the size holds under any drift. F and Y take no
   part in the test.

6. Predictions. Date value acting, bytes inert: S large, with TVD(T, M) and
   TVD(T, P) at the between-day level and TVD(T, F) at the same-state level.
   Date text inert: no rejection, every pair at the same-state level. Prompt
   bytes acting: S large and TVD(T, F) at the between-day level as well, any
   change of bytes re-dealing the state. Pair levels in Design S are read
   against the K=40 simulated means of stated_date_power_sim.py, 0.098 for
   one state and 0.252 for two, with the midpoint 0.175 as the line between
   the same-state and between-day levels, a threshold the operator confirms
   or changes before the merge, as with the 0.205 of Design R; the levels
   are descriptive, and the decision of item 7 rides on the test and the
   gate alone.

7. Decision. A rejection, with the gate of item 8 passed: the date value in
   the prompt moves the five items' judgment within one day. The result
   shows that date text is one path to the judgment; the result does not
   show that the hidden date carries the midnight change, because M and P
   also contradict the hidden date (item 10) and a re-deal elsewhere at
   00:00 UTC still fits Part B and Design R. The 2026-12-18 reading stays
   boundary-keyed, with date text shown able to move the judgment. No
   rejection: a stated date does not move the judgment at the power below,
   the midnight carrier is not reproduced by date text in the user turn, and
   the 2026-12-18 reading stands as boundary-keyed with the mechanism open.
   Size and power, stated_date_power_sim.py run on 2026-12-18 at K=40: size
   0.057, power 0.991 under the date hypothesis and 0.989 under byte
   sensitivity; mean TVD(T, M) 0.098 under the null and 0.252 under the date
   hypothesis. The simulation runs 1,500 experiments per cell with 1,000
   permutations each, against the design's 10,000, so a size estimate near
   0.05 carries a standard error of about 0.006.

8. Gate, pinned. Within each item the 2K labels T and F are permuted over
   the positions the shuffle gave the labels, S_F = the sum over items of
   TVD(T, F) is recomputed, and p_F is the share of 10,000 permutations
   (seed 20261220) with S_F at least the observed S_F. A rejection of the
   main test counts as date-text support only when p_F is at or above 0.05.
   A main rejection with p_F below 0.05 is read as prompt-byte sensitivity:
   the date value is not isolated from the prompt bytes, and the 2026-12-18
   reading stays boundary-keyed with the mechanism open. The simulation puts
   the gate's rejection rate at 0.038 under the null, 0.049 under the date
   hypothesis and 0.945 under byte sensitivity.

9. Descriptive, no decision rides on these lines. TVD(M, P) per item: a
   response to the contradiction that ignores the direction of the
   contradiction makes M and P alike, while a date value that re-deals the
   state usually sets M and P apart; neither pattern is decisive, since a
   response to the contradiction can depend on direction and two re-deals
   can coincide. TVD(T, Y) per item beside TVD(T, M): a response to the
   contradiction that grows with the discrepancy puts TVD(T, Y) above TVD(T,
   M); a date value that re-deals the state puts both at the between-day
   level; a far date set aside as an error puts TVD(T, Y) at the same-state
   level; none of the three patterns decides anything. The T counts beside
   the day's 14:00 UTC probe counts (ten probe samples against forty, so the
   same-state reference 0.14 at K=20 does not apply to that line, which
   carries no pinned reference level).

10. Limits. A date in the user turn is not the hidden date in the system
    context, and the M and P lines contradict that hidden date while T
    agrees with the hidden date, so a rejection may include a response to
    the contradiction; the TVD(M, P) and TVD(T, Y) lines of item 9 read on
    the contradiction and decide nothing. A null is the weaker outcome: a
    null fits a hidden date weighted over a user-turn line, a model
    reconciling the stated and hidden dates in favour of the hidden one, an
    effect that needs the vendor's exact rendering of the date, or a carrier
    keyed to the date that is not the date text at all, and the power of
    item 7 covers only the case where a stated date acts like a change of
    day.

11. Window, abort and repeat. A run is complete when every one of the 1,000
    calls was issued before 16:59:00 UTC, returned before 17:00:00 UTC and
    echoed gpt-5.6-terra, on a day item 1 does not exclude. A run that is
    not complete is void: a run whose 1,000th call was not issued before
    16:59:00 UTC or whose last call had not returned by 17:00:00 UTC, a run
    that fails on a non-retryable status or exhausted retries (rule 2's
    handling), a run with a call echoing an id other than gpt-5.6-terra, or
    no id (rule 3; the call is still counted and the echo tallied), or a run
    launched on a day whose probe_task.log shows the gpt arm's probe or
    rerun still running at 16:00 UTC (item 1). A void run's line is still
    written, marked void with the reason, and a void run never counts. The
    run that counts is the first complete one. At most three attempts are
    made, the later attempts on weekdays within ten weekdays of the first;
    the call ceiling is 3,000 (three attempts of 1,000) and the spend 1,000
    if the first attempt completes. A third void attempt, or the tenth
    weekday after the first attempt without a complete run, ends Design S,
    reported incomplete under REPORTING_COMMITMENT.md, and the script
    refuses further runs. An item-condition cell with no parsed sample has
    no TVD and is excluded, the count printed, as rule 9 says.

12. Record: probe/gpt_straddle/stated_date.jsonl, one counts-only line per
    run, complete or void, with run_id stated_<utc_date>_<HHMMSS>, utc_date,
    started, finished, k, order_seed 20261219, the five condition lines as
    sent, calls, unparsed, missing_echo, echo, fingerprints, service_tiers,
    cached_tokens and prompt_tokens, each tallied per condition,
    latency_median_s, items as {item: {T, M, P, F, Y: {A, B, C, D}}},
    complete, void and void_reason; raw rows in
    probe/gpt_straddle/rows/stated_<utc_date>.jsonl, gitignored; one commit
    per run by pathspec on the branch gpt-straddle.

## The two designs together

Design R confirms and Design S rejects with the gate passed: the order gap
closes, and date text in the prompt is shown to move the judgment; the
carrier of the midnight change stays open until a design that carries a
stated date across the boundary is pinned, and the present note pins none.
Design R confirms and Design S does not reject, or rejects with the gate
failed: the day state is boundary-keyed with the mechanism open, and a
re-deal elsewhere in the serving stack stays possible. Design R rejects on
the other side: the 2026-12-18 decision is confounded with burst order,
whatever Design S shows. Design R rejects on neither side: the 2026-12-18
decision is read by the four pair-level patterns of Design R's item 6,
standing with the order gap open, not replicated, or partly confounded.
Design S is read the same whatever Design R shows, since Design S tests the
prompt and not the boundary.

## Not pinned here

The matched-state check, a burst at 23:40 UTC prefixed with the next UTC
date beside the plain burst, compared with the plain 00:05 burst, predicts,
if the state is a function of the date value alone and the prefix frame is
inert, that TVD(P at 23:40, plain at 00:05) sits at the same-state level
while the plain pair sits at the between-day level, a pattern a response to
the contradiction cannot produce; a miss leaves a date-text carrier with
other inputs open. The check is not pinned here and is not run on Design R
nights, where a second burst at 23:40 would change the call volume any
third-burst effect keys on; the check gets a note of its own if Design S
rejects.

## What stays as pinned

No verdict, band, baseline, K, seed, alarm-set member, roster entry or
monitor code changes with the present note. The Part A pins of the
2026-11-30 note run to the 30-day and 60-day evaluations. The decision of
2026-12-18 remains in force until Design R says otherwise. Nothing here
bears on the sonnet arm.

## The script

A script written after the merge (probe/scripts/gpt_straddle_followups.py)
runs from the branch gpt-straddle, writes only under probe/gpt_straddle/,
keeps raw rows gitignored, commits one counts-only line per burst or run,
refuses outside the windows above and after the night count, horizon or
attempt cap, and prints the evaluations; the dated notes decide. Nothing
runs until the script and probe/tests/test_gpt_straddle_followups.py are on
main through a pull request from a working branch and main has then been
merged into gpt-straddle by hand, so that the same blob is on both branches,
as the script of pull request 31 is; the first Design R night is the first
night after that. For Design R the script imports from gpt_straddle.py the
request path (model_cfg, request_for, post_with_headers, call_item,
covariates), tvd, sign_flip_p, read_jsonl, append_jsonl, the git helper and
the branch guard. The slots, windows, slot order, night assignment,
deadline, usability (a 0005 or 0030 burst started after the night's
midnight, a 2340 burst finished before that midnight), counts-line builder,
refusal against reversed_bursts.jsonl, paths, night count, horizon and seed
20261218 are the script's own, since the imported versions are keyed to the
23:15 slot set and would mark every 00:30 burst unusable. The commit step is
the script's own as well, on the pattern of commit_and_push (git add by
pathspec, one commit, push to origin gpt-straddle, a failed push leaving the
commit local), with the trailer "Automated by
probe/scripts/gpt_straddle_followups.py; counts only.", since the imported
commit_and_push writes the gpt_straddle.py trailer as a literal.
summarize_burst is not imported: summarize_burst stamps usability through
the old slot set and fixes completeness against K=20 and the old items. For
Design S the script builds each request as build_request with the arm, the
prefixed prompt of item 3 and the key, since request_for fixes
baseline_prompt(item) and call_item writes a slot and a night, and uses a
row builder with the condition in place of slot and night and a counts line
at K=40. The test file pins the windows, the night assignment of the 00:05
and 00:30 bursts, the usability rule of item 2 for all three slots, the
fifteen-minute deadline of the 00:30 burst, the 00:30 refusal rule, the
23:56:00 stop, the shuffled order of Design S, the statistics and the seeds.
UTC governs every window and deadline; the Eastern times in the present note
are the Task Scheduler entries and are exact until 2027-03-14, when daylight
time moves the tasks an hour earlier in UTC and the script's windows do not
move. The rules of GPT_STRADDLE_RULES_2026-12-05.md apply with the slots,
windows, deadlines, record files and seeds changed as above, and where the
present note is silent the rules note governs.

## Scheduling

The four Part B tasks (scc-gpt-straddle-2315, -2340, -0005 and -step0, at
18:15, 18:40, 19:05 and 19:30 Eastern) are deleted by the operator before
the first Design R night, the step the gpt_straddle.py docstring calls for
and the evaluation note says needs no note. Design R runs as three new daily
tasks, scc-gpt-straddle-r-2340, -r-0005 and -r-0030 at 18:40, 19:05 and
19:30 Eastern, each invoking gpt_straddle_followups.py burst with its slot
from the straddle clone (the worktree checked out on gpt-straddle), on the
pattern of the four schtasks lines in gpt_straddle.py, logging to
probe/gpt_straddle/task.log, which is gitignored. A task's command or time
is not edited in place (probe/monitor/README.md: /Change converts the task
to stored-credential mode), so the old tasks are deleted and the new tasks
created. The new tasks are created only after main, carrying the new script,
has been merged into gpt-straddle by hand; the data branch sits at dbc248d
plus the data commits, and the script performs no merge, rebase or
force-push, as gpt_straddle.py performs none. Design S is a one-shot task or
a hand launch inside the start window, as item 1 says. A Part B task left in
place refuses under rule 6 or the Step 0 three-day rule before any call or
git write, so the shared minutes at 18:40, 19:05 and 19:30 cost interleaved
lines in task.log and nothing else; bursts.jsonl and step0.jsonl receive no
line either way.

## Reproducibility

Both outputs below are reproduced byte for byte, so their lines run past the
76-character wrap of the prose by design.

Design R, the committed simulation re-run on 2026-12-18:

    python probe/scripts/straddle_power_sim.py

    cells: five items; one-sided sign-flip permutation test on mean d at alpha 0.05; 1500 experiments per cell
    nights  K   size(NULL)  power(DATE)  mean d NULL/DATE  mean control TVD  mean straddle TVD (DATE)
      3      10   0.024       0.541        -0.000 / +0.114     0.190             0.305
      3      20   0.040       0.843        +0.001 / +0.135     0.139             0.273
      5      10   0.042       0.776        +0.000 / +0.114     0.191             0.304
      5      20   0.044       0.974        +0.000 / +0.134     0.137             0.271
      7      10   0.029       0.906        -0.000 / +0.116     0.191             0.306
      7      20   0.037       0.997        -0.000 / +0.135     0.137             0.273
    calls per night = 5 items x 3 bursts x K; total = nights x that

Design S, the simulation added with the present note, run on 2026-12-18:

    python probe/scripts/stated_date_power_sim.py

    cells: five items, conditions T/M/P/F at K each; within-item label permutation test on S = sum TVD(T,M) + TVD(T,P) at alpha 0.05; gate on S_F = sum TVD(T,F) over the T and F labels at alpha 0.05; 1000 permutations; 1500 experiments per cell
    K   hypothesis  main test rejects  gate rejects  mean S   mean TVD(T,M)
      40  NULL        0.057              0.038         0.988    0.098
      40  DATE        0.991              0.049         2.536    0.252
      40  BYTES       0.989              0.945         2.547    0.257
    calls = 5 items x 5 conditions (T, M, P, F, Y) x K; the test uses T, M and P, the gate T and F, Y neither
