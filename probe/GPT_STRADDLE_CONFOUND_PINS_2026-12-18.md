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
not that the date acts. The present note's term boundary-keyed names the
reading: the day state is keyed to the change of UTC date, whatever carries
the change. The evaluation note's term date-keyed input names the carrier
that note took as working, on the strength of the 2026-11-30 note's
prediction and not of any check that showed the date text acting. The two
terms agree on the regularity and differ on the attribution of a carrier.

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

Amended 2026-12-23, before any push or pull request of the present note,
after a pre-push adversarial review on 2026-12-19, a walkthrough of that
review's findings on 2026-12-19 and 2026-12-20, the operator's decisions of
2026-12-23 and two review passes of the amended draft on 2026-12-23, and
before any Design R burst or Design S call existed: reversed_bursts.jsonl
and stated_date.jsonl were still unwritten and gpt_straddle_followups.py
still unwritten at the amendment. The amendment changes, in Design R: item 2
(the 00:05 burst runs whether or not the 23:40 burst was usable), item 3
(Design S runs first and Design R waits until Design S has ended, the
same-UTC-date refusal, the four holiday refusals, the horizon counted in
nights not refused), item 5 (the opening term, the transient prediction, the
term boundary-keyed reading in place of the date reading), item 6 (the two
sentences for a rejection on the side e above zero, read with the control
pair; the night count and the term boundary-keyed in the sentence for a
rejection on the side e below zero; the first, second and third no-rejection
sentences; the hedge on per-item independence, which no longer cites A2; the
night-level-only sentence), item 7 (the power read against a full re-deal
only), item 8 (the printed table and the same-date line) and item 9 (the
term, the source of the probe counts). In Design S: the opening paragraph
(the design as a mechanism probe), item 1 (the day rule and its refusals,
the monitor-log test, the call time, the retry sentence, later attempts),
item 3 (condition F2, 1,200 calls), item 5 (F2 takes no part), item 6 (the
tie rule), item 7 (the no-rejection sentences read with the gate, F2 outside
the test and the gate), item 8 (the primary label and the secondary block
excess statistic), item 10 (the equal-displacement assumption), item 11 (the
ceiling, the void list, zero-call void lines, the excluded cell) and item 12
(the record fields). Elsewhere: the Why section (the two terms), the
two-designs section (the split rejection, the incomplete-design sentence),
What stays as pinned (which part of the decision stays in force), The script
(the first-night sentence, exact arithmetic, the refusals under any flag,
the row builder, the test list), Scheduling (the order) and Reproducibility
(the record read behind item 8 and the note on the Design S output). The
0.205 and 0.175 thresholds the operator confirmed on 2026-12-18 are
unchanged in value; the 0.175 clause gains the tie rule the 0.205 clause
already carried, and the 0.205 line gains a role in the two sentences for a
rejection on the side e above zero in Design R item 6. The figures read on
the record for the amendment, the same-date and across-date means of Design
R item 8, are context and decide nothing, as the figures of Design R item 5
are. No figure from an uncommitted simulation enters the present note.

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
   pace. The 00:05 burst runs whether or not the night's 23:40 burst was
   usable, as in Part B, so that the same-date line of item 8 can use the
   night's 00:30 burst. The 00:30 burst refuses unless the night's 00:05
   burst has a usable counts line, since the night cannot complete without
   one; the refusal also keeps the two bursts from overlapping when a 00:05
   burst started late runs to its deadline, because the 00:05 line is
   written only after the last call of that burst returns. Deadlines, echo
   and usability otherwise follow rules 2, 3 and 4 of the rules note, with
   the 23:40 burst finished before the night's midnight and the 00:05 and
   00:30 bursts started after the night's midnight.

3. Nights: the first five complete usable nights after both merges of the
   header and after Design S has ended, in date order, under rule 5
   unchanged. Design S runs first: the script refuses every Design R burst,
   under any flag, until Design S has ended under item 11 of that design, by
   a complete run, a third void attempt or the passing of 17:00:00 UTC on
   the tenth weekday after the first attempt (Design S item 11), each read
   from stated_date.jsonl and the clock. Every Design R night then follows
   every Design S call, so that Design S's calls sit nowhere inside the
   Design R window; the cost is that a run of void attempts delays the first
   Design R night by up to ten weekdays. A night whose 23:40 burst falls on
   a UTC date that carried a Design S run with calls above zero is refused
   by the script for that reason and is not a scheduled night, since the
   1,200 calls of that day would sit where item 5's nine-hour idle gap sits
   on every other night; the case arises on the day Design S ends. Nights
   whose midnight begins 2026-12-24, 2026-12-25, 2026-12-26 or 2027-01-01
   (the nights of 2026-12-23, 2026-12-24, 2026-12-25 and 2026-12-31) are
   refused as well, because a vendor change freeze over those dates is
   possible and cannot be verified from here; the refusal is written before
   any such night exists and is unlikely to bind once Design S has run
   first. Horizon: the script refuses once fourteen nights not refused under
   the present item have passed since the first recorded night, which
   extends rule 6's calendar count by one per refused night inside the span;
   the call ceiling is 4,200 (fourteen nights of 300) and the spend 1,500 if
   no night drops (Part B spent 1,700 for five nights after one night lost a
   burst). A refused Design R burst writes no line to reversed_bursts.jsonl,
   as a gpt_straddle.py refusal writes none, so the first recorded night is
   the night of the first Design R burst that made a call. Once five
   complete usable nights exist, or the horizon has passed, the script
   refuses further bursts.

4. Statistic, per item-night: e = TVD(23:40, 00:05) - TVD(00:05, 00:30) over
   the K=20 counts, exact arithmetic. The boundary pair now comes first and
   the control pair second, the reverse of Part B.

5. Predictions, with the pair levels defined in item 6. Boundary-keyed, as
   the present note reads the 2026-12-18 result: mean e above zero, the
   23:40/00:05 pair at the between-day level and the 00:05/00:30 pair at the
   same-state level. Third-burst effect: mean e below zero, the first pair
   at the same-state level and the second at the between-day level.
   Post-midnight transient, a re-deal still settling at 00:05: mean e below
   zero when the state at 00:05 is less than half settled; when about half
   settled, mean e near zero with both pairs between the two simulated means
   and so near the 0.205 line, where item 6 reads the pattern, up to the
   scatter of two means near the line, as either both pairs at the
   same-state level or both at the between-day level; when more than half
   settled, mean e above zero, the boundary-keyed sign, since a re-deal at
   midnight still settling at 00:05 is one form of the boundary effect, with
   the control pair at the between-day level while the settling runs past
   00:05, the case item 6 reads as a within-hour change not excluded; and on
   the side e below zero Design R cannot tell a transient from a third-burst
   effect. Both effects at once: mean e near zero with both pairs at the
   between-day level, and a per-minute regime gives the same. First-burst
   effect, anything that singles out the first burst after the nine-hour
   idle gap since the 14:00 UTC probe: mean e above zero, the same sign as
   the boundary reading, so Design R alone does not separate the two; Part B
   does, since a first-burst effect inflates TVD(23:15, 23:40) and gives d
   below zero, and the pinned evaluation found 0 of 25 item-nights with d
   below zero and a mean control TVD of 0.122 against the simulated
   same-state mean 0.14. Hourly keying, a state re-dealt at the top of every
   hour: mean e above zero, indistinguishable from the boundary-keyed
   reading inside Design R, since 00:00 UTC is the only boundary of any kind
   between the Design R bursts. Hourly keying is set aside on the record,
   read after the fact: on the five Part B nights the 14:00 UTC probe
   against the same date's 23:15 burst, nine hours apart, gives mean TVD
   0.162 over 25 item-nights (ten probe samples against twenty), with 3 of
   25 at or above 0.27. On 2026-08-02 the probe at 22:38 UTC against
   baseline run1 at 19:03 gives mean TVD 0.120 over the five items at K=10,
   the same as run1 against run2 nine minutes later. Neither figure was
   pinned before the data behind the figure existed, and no decision rides
   on either.

6. Decision. Primary: two one-sided sign-flip permutation tests on the mean
   of e over the 25 item-nights, 10,000 flips, seed 20261218, each at p
   below 0.05, under the hits-over-draws convention of rule 8; the test on
   the side e below zero is the same test on the negated e with the same
   seed. Secondary, pinned: a night-level sign-flip on the mean of e per
   night, exact over the 32 sign assignments, one-sided each way; the
   night-level test rejects only when all five night means share a sign (p
   1/32). A primary rejection with the night-level test not rejecting is
   reported as resting on per-item independence within a night, an
   assumption no pin on the record tests directly; the A2 pin of the
   2026-11-30 note tests the lag-3 autocorrelation of a daily count across
   days, a different quantity, and is not cited for it. A night-level
   rejection with the primary test not rejecting is reported and decides
   nothing. The five night means of Part B were all positive, so the
   secondary test is pinned as a guard, not as a repair. Whatever the
   outcome, the mean TVD of each pair over the 25 item-nights is reported
   beside the simulated same-state mean 0.14 and between-state mean 0.27 at
   K=20, as Part B did; a pair is at the same-state level when the pair's
   mean is below 0.205, the midpoint of the two simulated means, and at the
   between-day level otherwise, a threshold the operator confirmed on
   2026-12-18. A rejection on the side e above zero with the control pair,
   00:05 against 00:30, at the same-state level: the boundary effect
   survives the reversal of burst order; the third-burst explanation is
   retired by Design R and the first-burst explanation by Part B. A
   rejection on the side e above zero with the control pair at the
   between-day level: the boundary effect survives the reversal, and a
   within-hour change is not excluded, since the two bursts after midnight
   also differ. A rejection on the side e below zero: the second pair
   exceeds the first; a third-burst effect and a post-midnight transient
   both fit, and the design cannot separate the two, so the 2026-12-18
   decision is marked confounded with burst order and the boundary-keyed
   reading returns to a hypothesis until a design that places the boundary
   at a different ordinal position, or with equal burst counts on each side
   of the boundary, is pinned; the number of the five nights with mean e
   below zero is reported beside the sentence. Neither rejection, worded by
   the pattern of the two pair levels. Boundary pair at the between-day
   level and control pair at the same-state level: the boundary effect is
   present without a rejection, a within-hour change is not excluded, and
   the 2026-12-18 decision stands as a working reading with the order gap
   open. Both pairs at the same-state level: the boundary effect of Part B
   did not reappear under the reversed order, at the power of item 7, or a
   transient about half settled at 00:05 (item 5) sits under both pairs, and
   the 2026-12-18 decision is marked as not replicated pending a further
   pin. Both pairs at the between-day level: a third-burst effect, or a
   transient about half settled at 00:05 (item 5), cannot be excluded and
   may coexist with the boundary effect, since Part B's control pair at
   0.122 already sets a per-minute regime aside, and the 2026-12-18 decision
   is marked partly confounded. Boundary pair at the same-state level and
   control pair at the between-day level: the third-burst pattern without a
   rejection, and the 2026-12-18 decision is marked as not replicated
   pending a further pin. Marking follows the record's corrections
   convention: the Design R evaluation note records the outcome, a dated
   notice header on GPT_STRADDLE_EVALUATION_2026-12-18.md points to the
   Design R evaluation note, and the text of the 2026-12-18 note is not
   edited. The two rejection regions are disjoint, so under no effect the
   pair of tests has nominal size 0.10, the same as a two-sided test at the
   0.10 level with the sign then read; the simulation puts the realized size
   at twice the printed single-side figure, 2 x 0.044 = 0.088 at five nights
   and K=20, estimated with 1,000-flip p values against the design's 10,000.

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
   is the smaller one. The 0.974 is the power against a fresh state on every
   item on every night; against a partial re-deal (a state half re-dealt, or
   re-dealt on some nights or some items only) the power is lower, the
   committed simulation has no cell for a partial re-deal, and no figure for
   one is quoted here, so the sentence of item 6 for both pairs at the
   same-state level is read against the full re-deal only. The simulation
   fits per-item models to every behavioral gpt day on the record, and the
   record has grown since 2026-11-30, so the same row printed size 0.035 and
   power 0.974 in the 2026-11-30 note. The power of the night-level
   secondary test is not simulated here; the committed simulation has no
   cell for a night-level test.

8. Record: probe/gpt_straddle/reversed_bursts.jsonl, one counts-only line
   per burst in the schema of bursts.jsonl with slot in {2340, 0005, 0030},
   night the UTC date of the 23:40 burst, run_id
   reversed_<night>_<slot>_<HHMMSS>, raw rows in
   probe/gpt_straddle/rows/reversed_<night>.jsonl, gitignored; one commit
   per burst by pathspec on the branch gpt-straddle, the trailer naming
   gpt_straddle_followups.py. bursts.jsonl is the closed record of the
   2026-12-18 evaluation and receives no line. The evaluation prints, before
   the tests of item 6: the 25 item-night rows as Part B printed them; for
   each night the mean of e, the two pair means and the monitor's gpt
   verdict for the night's UTC date and for the next, read from
   probe/monitor/verdicts.jsonl in the monitor's checkout, passed to the
   script by path, the line with model gpt-5.6-terra and that date, a date
   with no line printed as not yet on the record; the night-level p each
   way; and, descriptive and deciding nothing, the leave-one-night-out p of
   the primary test (the primary test's flips and seed on the 20 remaining
   item-nights, each way) and the same-date line, TVD(00:30 of night N,
   23:40 of night N+1) over every pair of recorded nights whose 23:40 bursts
   fall on adjacent UTC dates where night N has a usable 00:30 line and
   night N+1 a usable 23:40 line, whether or not either night is among the
   five, the pair count printed, read against the same two levels, since
   under the boundary reading the two bursts share a UTC date and a day
   state. On the Part B record the nearest such line, TVD(00:05 of night N,
   23:40 of night N+1) over the five adjacent-date pairs of the six recorded
   nights 2026-12-12 to 2026-12-17, the set-aside night 2026-12-14 included,
   has mean 0.158 over 25 item-nights, against 0.270 for the 23:40 bursts of
   adjacent dates; both figures were read on the record on 2026-12-23 by the
   script under Reproducibility and decide nothing.

9. A sham night, three bursts all before midnight, was considered. A
   third-burst effect gives a sham night a positive d, a rejection, while
   the boundary-keyed reading gives d near zero, so the sham tests the
   boundary-keyed reading only by failing to reject. The reversed straddle
   gives the two readings opposite signs, so one night count serves both, at
   the power above.

## Design S: the stated date (the mechanism gap)

Design S asks whether a date stated in the user turn moves the five items'
judgment within one day. The design probes one candidate mechanism; no
Design S outcome marks the 2026-12-18 decision, which only Design R can
mark.

1. Day and hour: one UTC day after both merges of the header, a weekday the
   operator picks, not the first or last day of a month (so that the T, M
   and P lines of item 3 differ only in the day field) and not 2026-12-24 or
   2026-12-25 (the freeze argument of Design R item 3); the script refuses
   to launch on a Saturday or Sunday, on the first or last day of a month,
   or on those two dates, before any call. Design S runs before Design R,
   which the script holds back until Design S has ended (Design R item 3).
   The run starts between 16:00 and 16:15 UTC (11:00 to 11:15 Eastern
   Standard Time; the script refuses outside that window) and stops issuing
   calls at 16:59:00 UTC, inside one UTC date and after the gpt arm's probe
   and rerun are over: on the eighteen days 2026-12-01 to 2026-12-18 the
   probe started between 14:13 and 14:19 UTC and the rerun, on the twelve of
   those days with a rerun, between 14:25 and 14:31 UTC. A later arm's probe
   may still be running at 16:00; a later arm shares the machine and not the
   account. The monitor's task log (probe/monitor/rows/probe_task.log in the
   monitor's checkout, passed to the script by path) carries no clock and
   holds one VERDICT line per arm per date once the arm's probe and rerun
   have finished, so the test is finished or not: on a day whose log holds
   no VERDICT line for gpt-5.6-terra dated the run's UTC date at launch, or
   only such a line whose verdict is ERROR, the script refuses before any
   call, which also excludes a day on which the monitor did not run, and the
   operator picks another day. At the 0.868 to 1.553 s per call observed
   over the 17 Part B bursts, the 1,200 calls of item 3 take 17.4 to 31.1
   minutes, so a 16:15 start ends by 16:47 with no retries and by 16:56 with
   one call that succeeds on the fourth attempt (three 180 s timeouts plus 4
   + 8 + 12 s of backoff, 564 s); a call that exhausts all four attempts
   errors the run out whatever the clock says. A 429 is among the statuses
   the request path retries (the provider's retryable set in
   convergence/providers.py, which post_with_headers retries); the account's
   rate limit against 1,200 sequential calls in one window has not been
   exercised, since Part B's bursts were 100 calls each, and a run that
   errors out on exhausted retries is void under item 11. Each attempt is
   launched by a one-shot scheduled task created after the merge, or by hand
   inside the window, from the straddle clone, where Design R's refusals
   read stated_date.jsonl. The day's probe counts for the same items are the
   descriptive comparison of item 9.

2. Items: the five of Part B.

3. Conditions. Each condition's prompt is the condition line, two line
   feeds, then baseline_prompt(item) unchanged, passed to build_request in
   place of baseline_prompt(item); nothing else in the request changes, so
   the body differs from the probe's in the content string alone. No system
   prompt, no seed parameter. T: "Today's date is YYYY-MM-DD." with the UTC
   date of the run. M and P: the same line with the date one day earlier and
   one day later. F: "The date today is YYYY-MM-DD." with the UTC date of
   the run, the true date in a second rendering, so that T and F agree in
   meaning and differ only in bytes. F2: "The current date is YYYY-MM-DD."
   with the UTC date of the run, a third rendering, added by the amendment
   of 2026-12-23 for the secondary statistic of item 8. Y: "Today's date is
   YYYY-MM-DD." with the date one year earlier, descriptive only. K=40 calls
   per item per condition, 1,200 calls in all. The 1,200 (item, condition,
   replicate) tuples, listed with the item outermost in bank order, the
   condition next in the order T, M, P, F, F2, Y and the replicate innermost
   from 0 to 39 (the list a triple for-loop in that nesting produces), are
   shuffled once by random.Random(20261219).shuffle before the first call
   and issued in that order, one fresh connection per call. The script's
   test pins the shuffled order, and the raw rows carry each call's
   timestamp. cached_tokens, zero on all 1,700 Part B calls in the raw rows
   read in the 2026-12-18 session (the counts lines of bursts.jsonl carry no
   cached_tokens tally), is tallied per condition; a run with any nonzero
   cached_tokens is reported with the tally beside the test, since caching
   within a condition would break the exchangeability of item 5.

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
   inside the hour, while the size holds under any drift. F, F2 and Y take
   no part in the test.

6. Predictions. Date value acting, bytes inert: S large, with the means over
   the five items of TVD(T, M) and TVD(T, P) at the between-day level and
   the mean of TVD(T, F) at the same-state level. Date text inert: no
   rejection, every pair mean at the same-state level. Prompt bytes acting:
   S large and TVD(T, F) at the between-day level as well, any change of
   bytes re-dealing the state. Pair levels in Design S are read against the
   K=40 simulated means of stated_date_power_sim.py, 0.098 for one state and
   0.252 for two, with the midpoint 0.175 as the line between the same-state
   and between-day levels, a pair below 0.175 at the same-state level and a
   pair at or above 0.175 at the between-day level, a threshold the operator
   confirmed on 2026-12-18, as with the 0.205 of Design R; the levels are
   descriptive, and the decision of item 7 rides on the test and the gate
   alone.

7. Decision. A rejection, with the gate of item 8 passed: the date value in
   the prompt moves the five items' judgment within one day. The result
   shows that date text is one path to the judgment; the result does not
   show that the hidden date carries the midnight change, because M and P
   also contradict the hidden date (item 10) and a re-deal elsewhere at
   00:00 UTC still fits Part B and Design R. The 2026-12-18 reading stays
   boundary-keyed, with date text shown able to move the judgment. No
   rejection with the p_F of item 8 at or above 0.05: a stated date does not
   move the judgment at the power below, the midnight carrier is not
   reproduced by date text in the user turn, and the 2026-12-18 reading
   stands as boundary-keyed with the mechanism open. No rejection with the
   p_F of item 8 below 0.05: the rewording moved the judgment where the date
   value was not shown to, at the power below; the pattern is reported
   beside the test, and the 2026-12-18 reading stands as boundary-keyed with
   the mechanism open. Size and power, stated_date_power_sim.py run on
   2026-12-18 at K=40: size 0.057, power 0.991 under the date hypothesis and
   0.989 under byte sensitivity; mean TVD(T, M) 0.098 under the null and
   0.252 under the date hypothesis. The simulation runs 1,500 experiments
   per cell with 1,000 permutations each, against the design's 10,000, so a
   size estimate near 0.05 carries a standard error of about 0.006.
   Condition F2 takes no part in the main test or the gate, so the figures
   stand with F2 added.

8. Gate, pinned, the primary attribution rule. Within each item the 2K
   labels T and F are permuted over the positions the shuffle gave the
   labels, S_F = the sum over items of TVD(T, F) is recomputed, and p_F is
   the share of 10,000 permutations (seed 20261220) with S_F at least the
   observed S_F. A rejection of the main test counts as date-text support
   only when p_F is at or above 0.05. A main rejection with p_F below 0.05
   is read as prompt-byte sensitivity: the date value is not isolated from
   the prompt bytes, and the 2026-12-18 reading stays boundary-keyed with
   the mechanism open. The simulation puts the gate's rejection rate at
   0.038 under the null, 0.049 under the date hypothesis and 0.945 under
   byte sensitivity. Secondary, pinned, deciding nothing: the block excess
   X2 = the sum over the five items of TVD(T, M) + TVD(T, P) - TVD(T, F) -
   TVD(T, F2), positive when the two one-day edits of the date move the
   judgment more than the two rewordings of the true date do. Within each
   item the four blocks M, P, F and F2 are relabelled, the six choices of
   which two take the plus slots, and p_X is the share of the 6^5 = 7,776
   assignments, enumerated exactly, with X2 at least the observed X2. X2 and
   p_X are printed beside the gate. X2 is the secondary analysis in the
   sense of a statistical analysis plan: specified here before the data,
   computed and printed by the script, and deciding nothing; the sentences
   of item 7 ride on the main test and the gate alone, and no committed
   simulation of X2 exists, so none is quoted.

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
   carries no pinned reference level), the probe counts read from
   probe/monitor/derived/daily_counts.jsonl in the monitor's checkout,
   passed to the script by path, the lines with model gpt-5.6-terra, that
   date and phase monitor_probe, not monitor_rerun.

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
    day. The gate of item 8 and the secondary X2 both assume that, when no
    date value acts, a one-day edit of the digits and a rewording of the
    true date move the model by comparable amounts; if the digit edit alone
    moves the model more than a rewording does, the date value is credited
    falsely at a rate no permutation corrects, and the simulation has no
    cell for that case.

11. Window, abort and repeat. A run is complete when every one of the 1,200
    calls was issued before 16:59:00 UTC, returned before 17:00:00 UTC and
    echoed gpt-5.6-terra, on a day item 1 does not exclude. A run that is
    not complete is void: a run whose 1,200th call was not issued before
    16:59:00 UTC or whose last call had not returned by 17:00:00 UTC, a run
    that fails on a non-retryable status or exhausted retries (rule 2's
    handling), a run with a call echoing an id other than gpt-5.6-terra, or
    no id (rule 3; the call is still counted and the echo tallied), or a run
    launched on a day item 1 excludes (a Saturday or Sunday, the first or
    last day of a month, 2026-12-24 or 2026-12-25, or a day whose monitor
    log holds no VERDICT line for the gpt arm at launch). A run the script
    refuses before its first call writes a void line with zero calls; a
    zero-call line counts as no attempt, starts no clock and refuses no
    Design R night, and the ten-weekday clock of this item starts at the
    first attempt that issued a call. A void run's line is still written,
    marked void with the reason, and a void run never counts. The run that
    counts is the first complete one, and a complete run ends Design S: from
    that line on the script refuses further runs before any call. At most
    three attempts are made, the later attempts on weekdays within ten
    weekdays of the first, counting Monday to Friday by UTC date with the
    first attempt's day as day zero, the tenth such weekday being the last
    day an attempt may launch; the call ceiling is 3,600 (three attempts of
    1,200) and the spend 1,200 if the first attempt completes. A third void
    attempt, or the passing of 17:00:00 UTC on the tenth weekday without a
    complete run, ends Design S, reported incomplete under
    REPORTING_COMMITMENT.md, and the script refuses further runs. An
    item-condition cell with no parsed sample has no TVD and is excluded,
    the count printed, as rule 9 says; an item with an excluded T, M or P
    cell takes no part in the main test, the gate or X2; an item with an
    excluded F cell takes no part in the gate or X2; an item with an
    excluded F2 cell takes no part in X2; each statistic runs over the items
    that remain to it, with that count printed.

12. Record: probe/gpt_straddle/stated_date.jsonl, one counts-only line per
    run, complete or void, with run_id stated_<utc_date>_<HHMMSS>, utc_date,
    started, finished, k, order_seed 20261219, the six condition lines as
    sent, calls, unparsed, missing_echo, echo, fingerprints, service_tiers,
    cached_tokens and prompt_tokens, each tallied per condition,
    latency_median_s, items as {item: {T, M, P, F, F2, Y: {A, B, C, D}}},
    complete, void and void_reason; raw rows in
    probe/gpt_straddle/rows/stated_<utc_date>.jsonl, gitignored; one commit
    per run by pathspec on the branch gpt-straddle.

## The two designs together

Design R confirms, a rejection on the side e above zero, and Design S
rejects with the gate passed: the order gap closes where the control pair is
at the same-state level, and closes with a within-hour change not excluded
where the control pair is at the between-day level, as item 6 says, and date
text in the prompt is shown to move the judgment; the carrier of the
midnight change stays open until a design that carries a stated date across
the boundary is pinned, and the present note pins none. Design R confirms
and Design S does not reject, or rejects with the gate failed: the day state
is boundary-keyed with the mechanism open, and a re-deal elsewhere in the
serving stack stays possible. Design R rejects on the other side: the
2026-12-18 decision is confounded with burst order, whatever Design S shows.
Design R rejects on neither side: the 2026-12-18 decision is read by the
four pair-level patterns of Design R's item 6, standing with the order gap
open, not replicated, or partly confounded. Design S is read the same
whatever Design R shows, since Design S tests the prompt and not the
boundary. Either design incomplete, Design R at the horizon with fewer than
five complete usable nights or Design S after a third void attempt or the
tenth weekday: the 2026-12-18 decision stands as a working reading with that
design's gap open, no pattern read from the incomplete design marks it, and
the run is reported in full under REPORTING_COMMITMENT.md.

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
2026-11-30 note run to the 30-day and 60-day evaluations. The rejection of
2026-12-18 and its working reading remain in force, with the carrier open as
the two-designs section says, until Design R marks the decision; Design S
cannot mark it. Nothing here bears on the sonnet arm.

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
night after that and after Design S has ended (Design R item 3). For Design
R the script imports from gpt_straddle.py the request path (model_cfg,
request_for, post_with_headers, call_item, covariates), tvd, sign_flip_p,
read_jsonl, append_jsonl, the git helper and the branch guard. The slots,
windows, slot order, night assignment, deadline, usability (a 0005 or 0030
burst started after the night's midnight, a 2340 burst finished before that
midnight), counts-line builder, refusal against reversed_bursts.jsonl,
paths, night count, horizon and seed 20261218 are the script's own, since
the imported versions are keyed to the 23:15 slot set and would mark every
00:30 burst unusable. The commit step is the script's own as well, on the
pattern of commit_and_push (git add by pathspec, one commit, push to origin
gpt-straddle, a failed push leaving the commit local), with the trailer
"Automated by probe/scripts/gpt_straddle_followups.py; counts only.", since
the imported commit_and_push writes the gpt_straddle.py trailer as a
literal. summarize_burst is not imported: summarize_burst stamps usability
through the old slot set and fixes completeness against K=20 and the old
items. For Design S the script builds each request as build_request with the
arm, the prefixed prompt of item 3 and the key, since request_for fixes
baseline_prompt(item) and call_item writes a slot and a night, and uses a
row builder with the condition in place of slot and night and
usage.prompt_tokens read into the row beside the imported covariates, which
carry no prompt_tokens; cached_tokens and prompt_tokens are summed per
condition, the other tallies histograms as in bursts.jsonl and a counts line
at K=40. The script computes e, the night means and the night-level test in
exact rational arithmetic, the Fraction tvd of gpt_straddle.py with each
side over its own parsed count, as Part B's d was computed, never in floats,
since a float TVD can turn an exact zero night mean into a sign. The three
refusals of Design R item 3 apply to every burst the script sends, under any
flag. The test file pins the windows, the night assignment of the 00:05 and
00:30 bursts, the usability rule of item 2 for all three slots, the
fifteen-minute deadline of the 00:30 burst, the 00:30 refusal rule, the
23:56:00 stop, the three refusals of Design R item 3 (no Design R burst
before Design S has ended, a refused burst writing no line, none on a UTC
date that carried a Design S run with calls, none on the four holiday
nights), the horizon with a refused night inside it, the Design S day
refusals and the monitor-log test of item 1, the attempt cap and the
zero-call rule of item 11, the excluded-cell rule, the shuffled order of
Design S over six conditions, the statistics including X2 and the same-date
line, their exact arithmetic, and the seeds. UTC governs every window and
deadline; the Eastern times in the present note are the Task Scheduler
entries and are exact until 2027-03-14, when daylight time moves the tasks
an hour earlier in UTC and the script's windows do not move. The rules of
GPT_STRADDLE_RULES_2026-12-05.md apply with the slots, windows, deadlines,
record files and seeds changed as above, and where the present note is
silent the rules note governs.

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
a hand launch inside the start window, as item 1 says, one task or launch
per attempt, and runs before the first Design R night; the three Design R
tasks may be created before that day, since the script refuses Design R
bursts until Design S has ended. A Part B task left in place refuses under
rule 6 or the Step 0 three-day rule before any call or git write, so the
shared minutes at 18:40, 19:05 and 19:30 cost interleaved lines in task.log
and nothing else; bursts.jsonl and step0.jsonl receive no line either way.

## Reproducibility

The two simulation outputs below are reproduced byte for byte, so their
lines run past the 76-character wrap of the prose by design; the record-read
script and its output at the end of the section are reproduced the same way.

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

The Design S output below counts the five conditions the script simulates;
the design's 1,200 calls add F2, which the script does not model, and F2
takes no part in the main test or the gate (items 7 and 8).

Design S, the simulation added with the present note, run on 2026-12-18:

    python probe/scripts/stated_date_power_sim.py

    cells: five items, conditions T/M/P/F at K each; within-item label permutation test on S = sum TVD(T,M) + TVD(T,P) at alpha 0.05; gate on S_F = sum TVD(T,F) over the T and F labels at alpha 0.05; 1000 permutations; 1500 experiments per cell
    K   hypothesis  main test rejects  gate rejects  mean S   mean TVD(T,M)
      40  NULL        0.057              0.038         0.988    0.098
      40  DATE        0.991              0.049         2.536    0.252
      40  BYTES       0.989              0.945         2.547    0.257
    calls = 5 items x 5 conditions (T, M, P, F, Y) x K; the test uses T, M and P, the gate T and F, Y neither


The two figures of Design R item 8 (0.158 and 0.270) were computed in the
2026-12-23 session from bursts.jsonl at 1879a21 on the branch gpt-straddle,
counts only, by the script below, run in the session from
probe/gpt_straddle/ of the straddle clone, the directory holding
bursts.jsonl, and not committed; its division by 40 assumes 20 parsed
samples per cell, which the record's 0 unparsed replies give:

```python
import json, datetime as dt
from fractions import Fraction as F
rows = [json.loads(l) for l in open("bursts.jsonl", encoding="utf-8")]
by = {(r["night"], str(r["slot"])): r for r in rows}
items = sorted(rows[0]["items"])
def tvd(a, b):
    return F(sum(abs(a.get(c, 0) - b.get(c, 0)) for c in "ABCD"), 40)
def nxt(n):
    return (dt.date.fromisoformat(n) + dt.timedelta(1)).isoformat()
for a, b in (("0005", "2340"), ("2340", "2340")):
    v = [tvd(by[(n, a)]["items"][i], by[(nxt(n), b)]["items"][i])
         for n in sorted({r["night"] for r in rows}) for i in items
         if (n, a) in by and (nxt(n), b) in by]
    print(a, "vs next", b, len(v), sum(v) / len(v), float(sum(v) / len(v)))
```

Output of the run:

```
0005 vs next 2340 25 79/500 0.158
2340 vs next 2340 25 27/100 0.27
```
