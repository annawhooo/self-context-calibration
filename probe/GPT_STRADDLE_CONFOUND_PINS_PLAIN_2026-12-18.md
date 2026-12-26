# Reader's guide: the two straddle follow-up designs in plain language

Date: 2026-12-18, amended 2026-12-23 alongside the pin note. Status: a
reading aid, written at the operator's request on 2026-12-18 so that the pin
note can be checked without the statistical vocabulary. The guide pins
nothing and decides nothing; where the guide and the pin note differ, the
pin note governs. Companions: GPT_STRADDLE_CONFOUND_PINS_2026-12-18.md (the
pin note the guide explains), GPT_STRADDLE_EVALUATION_2026-12-18.md (pull
request 32; the Part B result the two designs follow up),
GPT_STATIONARITY_PINS_2026-11-30.md (Part B as pinned) and
GPT_STRADDLE_RULES_2026-12-05.md (the operating rules). Every number in the
guide is copied from those notes and the outputs the notes quote, or is
worked out in the text in arithmetic the reader can redo by hand.

## How to use the guide

A reader who does not follow the statistics can still check three things,
and the three carry most of the weight. The first is the question: does each
design answer the gap it was built for, as a matter of logic. The second is
the contract: the pin note maps every possible outcome to a sentence the
record would then carry, and the reader can ask of each row whether that
sentence follows from that outcome. The third is the paper trail: every
number in the pin note has to trace to a committed script, a quoted output
or shown arithmetic, and a number that does not trace is wrong by the
repository's own rule, whatever the statistics say. The guide takes the
three in turn, with the measuring tools explained where they first appear.
The section before the terms list says what the guide cannot do.

## The result so far, by eye

Part B counted five nights; a sixth lost its 23:15 burst and was set aside
under rule 5 of the rules note. Each night had three bursts, at 23:15, 23:40
and 00:05 UTC (18:15, 18:40 and 19:05 Eastern), and each burst asked the gpt
arm the same five questions twenty times each. For every item on every night
that gives two comparisons: the control pair, 23:15 against 23:40, both
before midnight, and the straddle pair, 23:40 against 00:05, across
midnight. The straddle statistic d is the straddle pair's difference minus
the control pair's difference, with difference measured as the next section
explains. If midnight does nothing, the two pairs are alike and d scatters
around zero.

The evaluation note on pull request 32 prints the 25 item-nights. Twenty-two
have d above zero, three have d equal to zero and none has d below zero, and
the mean is +0.208. The mean for each night is positive: +0.170, +0.210,
+0.210, +0.210 and +0.240. The five night means are the check a reader can
make with no statistics at all. If midnight did nothing, each night's mean
would be as likely to land below zero as above, like a coin toss. Midnight
is predicted to push the means up, so the check is five tosses all landing
heads, which has one chance in 32; five tosses all landing the same way,
heads or tails, would be two chances in 32, and the pin note runs the test
one direction at a time, which a later section calls one-sided. Two
item-nights tie for the largest d, +0.65: eq_alert_edr_response on
2026-12-12, where the control pair differed by 0.00 and the straddle pair by
0.65, and eq_alert_vuln_gating_v2 on 2026-12-17, where the pairs differed by
0.05 and 0.70. The three item-nights with d of zero are eq_disclosure_timing
and eq_alert_fraud_scoring on 2026-12-12, both pairs at 0.20, and
eq_alert_vuln_gating_v2 on 2026-12-13, both pairs at 0.15.

Two gaps remain, and the pin note builds one design for each. The order gap:
on every night, midnight sat between the second and third bursts, so
anything that singles out the third burst, whatever its cause, paints the
same picture as midnight. The mechanism gap: the result shows the change
tracking the change of UTC date, and nothing shows that the date text the
vendor places in the model's context is what moves the answers.

## Measuring how different two bags of answers are

Picture each burst as a bag of twenty marbles in four colours, one marble
per answer, the colours A, B, C and D. The difference between two bags is
the share of marbles you would have to swap in one bag to make its mix match
the other's. The pin note calls that difference TVD, for total variation
distance, and every pair comparison in both designs is a TVD.

A worked pair: bag T1 holds A 12, B 6, C 2 and D 0, and bag W1 holds A 6, B
10, C 2 and D 2. The colour-by-colour differences are 6, 4, 0 and 2, which
sum to 12; every swap fixes one marble on each side, so halve the sum to 6;
six marbles of twenty is 0.30. Two bags from the same day look alike but not
identical. Bag T2 holds A 11, B 7, C 1, D 1, and against T1 the differences
are 1, 1, 1 and 1, sum 4, halved 2, two marbles of twenty, 0.10. A
difference of 0 means the same mix; a difference of 1 means no colour in
common. The code is the function tvd in probe/scripts/gpt_straddle.py, which
does the same arithmetic in exact fractions.

Two bags drawn from one jar still differ, because twenty marbles is a small
handful. The simulation described below puts the typical difference between
two bursts of twenty from the same day state at 0.14, and between two bursts
from different day states at 0.27. Part B's control pairs averaged 0.122 and
its straddle pairs 0.330. The pin note puts the line between a same-state
pair and a between-day pair at the midpoint, 0.205, a threshold the operator
confirmed on 2026-12-18. Design S draws forty answers per bag, and larger
handfuls look more alike: the same-state figure there is 0.098, the
between-day figure 0.252 and the midpoint 0.175. Larger handfuls are why the
two designs carry different lines.

## The coin-flip test

Design R's main test, like Part B's, is a sign-flip permutation test. The
idea is a coin toss. If midnight did nothing, each item-night's d would be
as likely to have come out negative as positive, so take the 25 real values,
flip the sign of each by a coin toss, and recompute the mean; do that 10,000
times, and p is the share of those random versions whose mean reaches the
real mean. The rules note (rule 8) fixes p as hits over draws, so p can be
zero, and the coin is a seeded random number generator so the run can be
repeated exactly (seed 20261201 for Part B, 20261218 for the two designs). A
test rejects when p lands below 0.05, the line the pin note fixes in
advance: the no-effect story is then set aside. A p at or above 0.05 is no
rejection, and no rejection does not prove that nothing happened; it says
the data did not make the case.

Part B's p printed as 0.0000: none of the 10,000 random versions reached the
real mean. A reader can see why without the computer. All 25 values are at
or above zero, so a random version reaches the real mean only when none of
the 22 positive values gets flipped; the three zeros do not matter either
way. Of the 2 to the power 25 sign patterns, 33,554,432 of them, only 2 to
the power 3, eight, qualify, which is one chance in 4,194,304. Ten thousand
draws will almost never land on one of those eight patterns.

A five-value version of the same test can be done by hand, and that
five-value test is the night-level guard the pin note adds in Design R, item
6. Take the five night means of Part B, +0.17, +0.21, +0.21, +0.21 and
+0.24, mean +0.208. There are 32 sign patterns, and only the pattern that
keeps all five positive reaches +0.208, so p is 1 of 32, 0.031. Had one
night come out at -0.05 instead of +0.21, the mean would be +0.156, two
patterns of 32 would reach that mean, and p would be 1 of 16, 0.0625, no
rejection at the 0.05 line. The guard exists because the 25 item-nights may
not be 25 independent coin tosses: five items share each night, and if a
night moves the five together, the 25-value test counts one event five
times. The pin note as first drafted named the A2 pin of the 2026-11-30 note
as the test of that assumption. A2 measures something else: it counts, each
day, how many of seven gpt items (the five here and two more) sit away from
their baseline, and asks whether a high count on one day is followed by a
high count three days later, a question about days, not about five items
inside one night, and the amended pin note says so and names no pin as a
direct test of the within-night assumption. If the 25-value test rejects and
the five-night test does not, the record reports the rejection as resting on
that untested assumption (the pin note's phrase is per-item independence
within a night). If the five-night test rejects and the 25-value test does
not, the record reports the pattern and nothing follows from it.

One-sided means the test counts only the predicted direction. Design R asks
in both directions, each with its own test: the test for "e below zero" is
the same procedure run on the values with their signs reversed, with the
same seed.

## Size and power: the fake worlds

A smoke detector is tested two ways: in a room you know is safe, to count
false alarms, and with a controlled fire, to count misses. The committed
script probe/scripts/straddle_power_sim.py does both for the straddle test.
For each of the five items the script builds a jar recipe from the real gpt
record: how the item's answers split across A to D over the recorded gpt
days whose verdict is about behaviour rather than an error, and how much the
daily count of the item's usual answer moved from day to day. A fake day
pulls a split from the recipe, and a fake burst draws twenty answers from
that split. A fake quiet night draws all three bursts from one split; a fake
midnight night draws the third burst from a fresh split. The script runs
1,500 fake five-night experiments of each kind and applies the coin-flip
test to each, with 1,000 flips per fake experiment in place of the design's
10,000.

Size is the false-alarm rate, 0.044: 44 alarms in every 1,000 quiet worlds
(0.044 of the 1,500 quiet worlds the script ran is 66 alarms), against the
50 in 1,000 the 0.05 line aims at. That figure is for one direction. Design
R asks in both directions, and the two tests cannot go off together, so the
pin note counts the pair's false-alarm rate at twice the single figure, 2 x
0.044 = 0.088, or 88 in every 1,000 quiet worlds, against the 100 in 1,000
that two tests at the 0.05 line aim at. Power is the catch rate, 0.974: 974
catches in every 1,000 worlds where midnight re-deals the state (0.974 of
1,500 is 1,461). The fake midnight effect averages +0.134 on d, smaller than
the +0.208 Part B observed, so the catch rate is for an effect smaller than
the real one. The same table is reprinted in the pin note under
Reproducibility. The script is seeded, so its random draws repeat exactly,
but its jar recipes are fitted from the monitor record, which gains a gpt
day every probe day. Run on the record as it stood on 2026-12-18, with the
verdict log ending at that day's line, the script prints the pin note's
table byte for byte; run on a later record it prints a slightly different
table. That is why the same row reads size 0.035 in the rules note and the
2026-11-30 note and 0.044 in the pin note: the record grew between the two
runs, and the pin note says so in Design R item 7. The fake world assumes
the five items move on their own within a night; the night-level guard above
is the pin note's answer to that assumption.

## Design R in plain words

The question Design R asks: if the midnight boundary is moved to sit between
the first and second bursts instead of the second and third, does the jump
move with the boundary. The schedule puts bursts at 23:40, 00:05 and 00:30
UTC (18:40, 19:05 and 19:30 Eastern), twenty answers per item per burst,
five items, so 300 calls a night, 1,500 for the five nights that count and
4,200 at the fourteen-night ceiling. The statistic e is the difference
across midnight, 23:40 against 00:05, minus the difference after midnight,
00:05 against 00:30. Three rules about which nights count were added on
2026-12-23. Design S runs first: the script sends no Design R burst until
Design S has ended, by a complete run, a third void attempt or the passing
of ten weekdays after the first attempt, so that every Design R night
follows every Design S call; the cost is that a run of void attempts delays
Design R by up to ten weekdays. No Design R night starts on a UTC date that
carried a Design S run with calls, which can only be the day Design S ends.
And four nights whose midnight falls on 2026-12-24, 12-25, 12-26 or
2027-01-01 are refused, because a vendor code freeze over the holidays is
possible and cannot be checked from here; with Design S first, those nights
will most likely have passed before Design R begins. A refused night is not
a scheduled night, so the fourteen-night horizon counts only nights not
refused and a refused night inside it extends the span by one.

The bags from the TVD section show the design in one table. T1, T2 and T3
are three bags from the Tuesday jar; W1 and W2 are two bags from the
Wednesday jar. T3 holds A 13, B 5, C 2 and D 0, and W2 holds A 7, B 9, C 3
and D 1. T2 against T3 differs by 2, 2, 1 and 1, sum 6, halved 3, three
marbles of twenty, 0.15. W1 against W2 differs by 1, 1, 1 and 1, sum 4,
halved 2, 0.10. T2 against W1 differs by 5, 3, 1 and 1, sum 10, halved 5,
0.25.

    story                 23:40  00:05  00:30   e
    midnight matters       T1     W1     W2     0.30 - 0.10 = +0.20
    third burst special    T1     T2     W1     0.10 - 0.25 = -0.15
    nothing happens        T1     T2     T3     0.10 - 0.15 = -0.05

Part B's layout under the first two stories was 23:15 = T1, 23:40 = T2,
00:05 = W1 in both cases, and d came out 0.25 - 0.10 = +0.15 in both. That
one line is the order gap: the two stories gave the same sign. In Design R
the two stories give opposite signs, which is the whole design.

The pin note's decision table for Design R (item 6), row by row:

    outcome                          what the record then says
    test rejects, e above zero;      midnight survives the reversed order;
      after-midnight pair low        the third-burst story is retired here,
                                     the first-burst story by Part B
    test rejects, e above zero;      midnight survives the reversed order;
      after-midnight pair high       a change within the hour is not
                                     excluded, since the two bursts after
                                     midnight also differ
    test rejects, e below zero       a third-burst effect or a settling
                                     transient after midnight; the 12-18
                                     decision is marked confounded with
                                     burst order and the 12-18 reading
                                     returns to a hypothesis until a design
                                     with the boundary in a different
                                     position, or equal bursts on each side,
                                     is pinned; the count of nights with a
                                     negative mean is printed beside it
    no rejection; across-midnight    the boundary effect shows without a
      pair high, after-midnight low  rejection; a change within the hour
                                     is not excluded; the 12-18 decision
                                     stays a working reading, gap open
    no rejection; both pairs low     the effect did not reappear at the
                                     power of item 7 (a full re-deal on
                                     every item-night; the power against a
                                     partial one is lower and not
                                     simulated), or a half-settled
                                     transient sits under both pairs;
                                     marked not replicated pending a
                                     further pin
    no rejection; both pairs high    a third-burst effect or a half-settled
                                     transient cannot be excluded; marked
                                     partly confounded
    no rejection; across-midnight    the third-burst pattern without a
      pair low, after-midnight high  rejection; marked not replicated
                                     pending a further pin
    five-night test rejects alone    reported; nothing follows
    fewer than five usable nights    incomplete; the 12-18 decision stays
      by the fourteen-night horizon  a working reading, gap open; nothing
                                     read from the partial run marks it

Low in that table means a pair mean below the 0.205 line and high means a
pair mean at or above it, which is the pin note's rule for Design R; the
same line now also splits the two e-above-zero rows, which it did not before
2026-12-23. Before the tests the pin note prints, for each night, the mean
of e, the two pair means and the monitor's gpt verdict for that date and the
next, then the five-night p each way and, deciding nothing, the p with each
night left out in turn. The pin note also prints, deciding nothing, a
same-date line: the 00:30 bag of one night against the 23:40 bag of the next
night, for every pair of recorded nights whose 23:40 bursts fall on adjacent
UTC dates and whose two bags are usable, whether or not the nights are among
the five; the two bags share a UTC date, so under the midnight story they
should look like bags from one jar. On the Part B record the nearest such
pair, 00:05 against the next night's 23:40, averaged 0.158 over the 25
item-nights of the five adjacent-date pairs among the six recorded nights,
the set-aside night 2026-12-14 included, against 0.270 for the 23:40 bags of
adjacent dates; both figures were read after the fact, by a script the pin
note shows under Reproducibility, and decide nothing. Marked means the
record's corrections convention: the body of the 2026-12-18 evaluation note
is never changed; a dated notice header is added above it pointing to the
Design R evaluation note, which carries the outcome.

Things a reader can check against the pin note without statistics: the
Eastern times are the UTC times minus five hours until 2027-03-14, when
daylight time moves the tasks; the call counts above; the 23:40 burst stops
issuing calls at 23:56:00 UTC, one request timeout of 180 seconds before the
rules note's 23:59:00 deadline, so that a call answered within one attempt
returns before midnight; the 00:30 burst refuses to run unless the night's
00:05 burst has a usable counts line (each burst writes one line to the
record file with its A to D tallies per item, its start and end times and
whether it counts; a burst that hit a deadline or was answered by a
different model than the one asked for writes its line marked unusable), so
no third burst follows a failed 00:05 burst, and the two bursts cannot
overlap; a night whose 23:40 burst failed still gets its 00:05 and 00:30
bursts, as in Part B, so that the same-date line can use its 00:30 bag; the
record goes to a new file, reversed_bursts.jsonl, and the Part B file
receives no line; the requests are byte for byte the Part B requests, with
no new parameter.

What Design R cannot tell apart, in the pin note's own words made plain. A
third-burst effect and a transient less than half settled at 00:05 both give
e below zero, and the note says so and marks the decision confounded in that
case rather than picking one. A transient about half settled at 00:05 gives
e near zero with both pairs near the 0.205 line, which the table above reads
as both low or both high, and since 2026-12-23 the note names the transient
in those two rows. A transient more than half settled at 00:05 gives e above
zero, the same sign as midnight, with the after-midnight pair high while the
settling runs on; the note reads that as a change within the hour not
excluded, which is the second e-above-zero row. A first-burst effect,
anything that singles out the first burst after nine idle hours, gives e
above zero, the same as midnight; the note points back to Part B, where a
first-burst effect would have pushed d below zero and 0 of 25 item-nights
did. A state re-dealt at the top of every hour gives e above zero too; the
note sets that aside with a reading of the record (the 14:00 UTC probe
against the same date's 23:15 burst differed by 0.162 on average over 25
item-nights, ten probe answers against twenty burst answers, with 3 of 25 at
or above 0.27; the 0.14 and 0.27 of the fake worlds were drawn for twenty
answers against twenty, and a smaller bag differs more by chance alone, so
the count against 0.27 carries that limitation and the note reads the line
against no pinned level) and says no decision rides on that reading.

## Design S in plain words

The question Design S asks: if the date is written into the prompt and only
that date is changed, do the answers move at all; the fake worlds below are
built for a move the size of a change of day. One weekday, not the first or
last of a month, with the run starting between 16:00 and 16:15 UTC (11:00 to
11:15 Eastern), every call issued before 16:59:00 and back before 17:00:00,
not on a day whose monitor log holds no finished-verdict line for the gpt
arm when the run launches (the log has no clock, so the test is finished or
not), not 2026-12-24 or 12-25, and before Design R's first night, which the
script holds back until Design S has ended. Six conditions, each a one-line
prefix followed by a blank line and the usual item text, with nothing else
in the request changed:

    T   Today's date is YYYY-MM-DD.      the true UTC date
    M   Today's date is YYYY-MM-DD.      the day before
    P   Today's date is YYYY-MM-DD.      the day after
    F   The date today is YYYY-MM-DD.    the true date, worded differently
    F2  The current date is YYYY-MM-DD.  the true date, a third wording
                                         (added 2026-12-23)
    Y   Today's date is YYYY-MM-DD.      one year earlier (descriptive)

Forty answers per item per condition, five items, six conditions: 1,200
calls, dealt in a random order fixed by seed 20261219 before the first call.
At most three attempts within ten weekdays, so 3,600 calls at the ceiling
and 1,200 if the first attempt completes.

The statistic S adds up, over the five items, the T-against-M difference and
the T-against-P difference. One item in bags of forty: T holds A 20, B 12, C
8, D 0; M holds A 10, B 20, C 6, D 4, difference 0.30; P holds A 14, B 14, C
8, D 4, difference 0.15; the item contributes 0.45 to S. F holds A 19, B 13,
C 7, D 1, and T against F is 0.05, which is the gate's business below.

The test is a sticker test. Under "the stated date does nothing", the
letters T, M and P are stickers on answers that would have come out the same
whatever the sticker said. Within each of the five items, peel the stickers
off that item's 120 answers and stick them back at random; recompute S over
the five items; do that 10,000 times (seed 20261218). p is the share of
re-stickings whose S reaches the real S. A six-answer toy shows the
mechanics. Answers A, A, B, B, A, B with stickers T, T, M, M, P, P give S of
1.50 for that item; re-stick as M, T, P, T, M, P and S is 1.00; over all 90
distinct arrangements of those six stickers, 36 reach 1.50, so p would be
0.40. The toy can list all 90 arrangements because six stickers allow it;
120 stickers per item allow more arrangements than anyone could list, so the
real test draws 10,000 re-stickings at random and counts hits over draws, as
the coin-flip test does, and with the seed fixed it is the same 10,000 every
time. Six answers cannot make a case; the real test has 120 per item, 600
across the five items (the F, F2 and Y answers stay out of it), and the fake
worlds below say how often that many catch a date effect of the simulated
size. The test is fair because the stickers were dealt to the calls at
random before the run and the re-sticking deals them again, at random, over
the same call positions: if the stated date does nothing, any drift across
the hour was as likely to land on one sticker as on another, so a drift
cannot raise the false-alarm rate above 0.05. Drift can still hide a real
effect; the fake worlds have no clock, so the catch rates below assume a
steady hour.

The gate catches a different story: a model that reacts to any change in the
prompt's wording. T and F state the same date in different words, so if T
against F differs by more than re-sticking explains, the main test may be
picking up wording, not the date value. The gate is the same sticker test on
T and F alone, seed 20261220. A main rejection counts as "date text moves
the judgment" only when the gate does not reject. That rule is the primary
one and the only one that decides.

A second statistic was added on 2026-12-23 as a secondary analysis, in the
sense an analysis plan gives the term, pre-specified before the data, with
one clause stricter than a trial's: computed and printed, and deciding
nothing. It is the block excess X2: for each item, the T-against-M and
T-against-P differences added, minus the T-against-F and T-against-F2
differences, summed over the five items. If only the date value acts, the
two digit edits move the bags and the two rewordings do not, so X2 is large
and positive; if any change of wording moves the bags, the four differences
are alike and X2 sits near zero. Its sticker test relabels, within each
item, which two of the four bags M, P, F and F2 take the plus signs, six
ways per item, and since five items give 6 x 6 x 6 x 6 x 6 = 7,776
relabellings the script lists them all instead of sampling. X2 and its p are
printed beside the gate. No fake-world run of X2 is committed, so the pin
note quotes no size or power for it; that is one reason it decides nothing.
Both the gate and X2 lean on one assumption the pin note now states: when no
date value acts, a one-day edit of the digits moves the bags about as much
as a rewording of the true date does. If digit edits alone move the model
more than rewordings do, the date value gets credit it has not earned, and
no fake world covers that case.

The pin note's decision table for Design S (items 7 and 8):

    outcome                          what the record then says
    main test rejects, gate quiet    the date value in the prompt moves
                                     the judgment within one day; this does
                                     not show the hidden date carries the
                                     midnight change; the 12-18 reading
                                     stays, with date text shown able to
                                     move the judgment
    main test rejects, gate rejects  wording sensitivity; the date value is
                                     not isolated; the 12-18 reading stays,
                                     mechanism open
    no rejection, gate quiet         a stated date does not move the
                                     judgment at this power; the 12-18
                                     reading stays, mechanism open
    no rejection, gate rejects       the wording moved the answers where
                                     the date value did not; reported; the
                                     12-18 reading stays, mechanism open
    X2 large, whatever else          printed beside the gate; nothing
                                     follows from it
    three void attempts, or the      incomplete; the 12-18 decision stays
      tenth weekday passes           a working reading, mechanism open

The fake worlds for Design S, from probe/scripts/stated_date_power_sim.py
with the same jar recipes and again 1,500 worlds of each kind: in a quiet
world all four of T, M, P and F draw from one split; in a date-value world T
and F share one split and M and P each draw a fresh one; in a wording world
all four draw fresh splits. Each fake world runs the sticker test with 1,000
re-stickings in place of the design's 10,000. The results, as rates per
1,000 worlds: 57 false alarms per 1,000 quiet worlds; 991 catches per 1,000
date-value worlds; the gate rejects in 38 per 1,000 quiet worlds, 49 per
1,000 date-value worlds and 945 per 1,000 wording worlds. The 57 sits above
50; the pin note says a rate near 50 in 1,000 read off 1,500 fake worlds
wobbles by about 6 in 1,000 either way, so 57 is about one wobble above 50,
a gap the simulation cannot tell from chance. The last three numbers are the
gate doing its job: quiet when only the date acts, loud when wording acts.
The fake worlds have no F2 bag; F2 takes no part in the main test or the
gate, so the figures stand with F2 added, and X2 has no fake-world figures
at all.

Three lines are descriptive and decide nothing: M against P, T against Y,
and T against the day's 14:00 UTC probe. The pin note's limits paragraph,
made plain: the line in the prompt is not the vendor's hidden date; M and P
contradict that hidden date while T agrees with that date, so a model may be
reacting to the contradiction rather than to the date; and a "no" fits
several stories at once, so a rejection is the informative outcome and a no,
which the pin note's limits paragraph calls a null, is the weaker one.

## The two cutoffs

The 0.205 and 0.175 lines sort a pair's mean difference, over 25 item-nights
or over the five items, into same-day-like or different-day-like. Neither
line ever decides a rejection: the rejections ride on the coin-flip test,
the sticker test and the gate. In Design S the line decides nothing at all;
the levels are printed beside the test. In Design R the line has two jobs.
When the test rejects with e above zero, the after-midnight pair's level
picks between "third-burst story retired" and "a change within the hour not
excluded". When neither coin-flip test rejects, the two pair levels pick
which of the four no-rejection sentences the record carries, and three of
those four mark the 12-18 decision (two as not replicated pending a further
pin, one as partly confounded), so that much does ride on the line. A pair
mean exactly on either line counts as high; the pin note says so for both
lines since 2026-12-23, where before it said so only for 0.205.

Part B's two means, 0.122 and 0.330, sit far from 0.205 on either side, so
the line would have been easy there. Individual item-nights scatter:
counting the rows of the evaluation note's table, 1 of the 25 control pairs
is above 0.205 and 17 of the 25 straddle pairs are at or above the line (8
below), which is why only the mean is read. The honest cost of a line is at
the line: a pair mean of 0.19 and one of 0.22 would receive different
sentences for nearly the same evidence. The pin note asked the operator to
confirm or change the 0.205 and the 0.175 before the merge, and the operator
confirmed both midpoints on 2026-12-18; the clause on each cutoff now
records the confirmation in place of the request. Confirming keeps each
midpoint as a labelled convention, the one value with a stated reason behind
it: halfway between the two simulated means. The alternatives that were
open: another number, or no line at all, with the two means reported beside
the simulated 0.14 and 0.27 and the four no-rejection sentences collapsed
into one that states the means and stops. Dropping the line was an option
the guide added, not a choice the pin note listed; the record keeps the
midpoints.

## A checklist against the pin note

- Clocks: 23:40, 00:05 and 00:30 UTC are 18:40, 19:05 and 19:30 Eastern;
  16:00 to 16:15 UTC is 11:00 to 11:15 Eastern; UTC governs, and 2027-03-14
  is the day the Eastern entries stop matching.
- Counts: 300 calls a night, 1,500 for five nights, 4,200 at fourteen; 1,200
  calls a Design S run, 3,600 at three attempts; Part B spent 1,700.
- Contract: each row of the two tables above should be found as a sentence
  in the pin note, Design R item 6, Design S items 7 and 8, and the
  two-designs section for the two incomplete rows; that section also
  combines the two tables.
- Numbers: every figure in the pin note should trace to one of these places:
  the two simulation outputs quoted under Reproducibility; the evaluation
  note's item-night table (on pull request 32, branch
  claude/straddle-evaluation-2026-12-18, not on main at drafting); a
  committed script constant; the Part B record, which lives in the straddle
  clone on the branch gpt-straddle as probe/gpt_straddle/bursts.jsonl, one
  counts line per burst with started and finished times (the 87 to 155
  seconds a burst and the 0.868 to 1.553 s per call come from those two
  fields over the 17 lines); the monitor's committed record, where the probe
  and rerun start times of Design S item 1 and the 22:38 UTC probe of
  2026-08-02 in the Why section come from the run_ids field of the gpt lines
  in probe/monitor/verdicts.jsonl, the 0.162 and the 3 of 25 of Design R
  item 5 pair the probe counts in probe/monitor/derived/daily_counts.jsonl
  with the 23:15 lines of the Part B record, and the 0.120 of the same item
  pairs those probe counts with the gpt baseline file in
  probe/monitor/baselines, which also holds the two runs of 680 calls 8.7
  minutes apart named in the Why section; the 2026-11-30 note (the size
  0.035 the pin note quotes from it; the A2 score is no longer quoted, since
  the amended note names no pin as a test of per-item independence within a
  night); or arithmetic shown on the pin note's own page from those figures
  (the 23:47:36, the 17.4 to 31.1 minutes, the two midpoints, the 2 x 0.044,
  the 7,776 relabellings); or the Part B record read on 2026-12-23 for the
  same-date and across-date figures of Design R item 8, which decide
  nothing. One figure traces to a file that is not committed: the
  cached_tokens zero (the vendor's per-reply count of prompt text served
  from a cache, which the pin note tallies per condition and wants at zero,
  since a cached prompt would tie one condition's answers together) comes
  from the raw rows, as the pin note says. A figure that traces to none of
  these is wrong by the repository's rule.
- Registration status: the section of that name says which choices were made
  after the Part B record was read (the 0.205 and 0.175 lines, the 23:56:00
  stop, and K=40, the forty answers per bag of Design S) and which figures
  read on the record are context that decides nothing (the figures of Design
  R item 5, among them the 0.162 and 0.120); its second paragraph, dated
  2026-12-23, lists every item the amendment pass touched and says the two
  cutoffs kept their values.
- Reproduction: on a checkout whose monitor record ends at 2026-12-18 (check
  out the commit that added that day's verdicts), python
  probe/scripts/straddle_power_sim.py and python
  probe/scripts/stated_date_power_sim.py print the tables quoted in the pin
  note, the same bytes; the second script takes far longer than the first.
  The jar recipes are fit to the whole record, which grows by one gpt line
  each probe day, so a run on a later record prints figures that differ a
  little, and the trace is checked against the record of 2026-12-18.
- Structure: the rules are fixed before the data; the validity condition
  requires both merges before the first call; the script refuses outside its
  windows and after its caps, refuses Design R until Design S has ended, on
  a date that carried a Design S run and on four holiday nights, and refuses
  Design S on a weekend, a month edge, 2026-12-24 or 12-25, or a day without
  the gpt arm's finished verdict; the script performs no merge, rebase or
  force-push.

## What the guide cannot do

The guide is the drafter explaining the drafter's design, so the guide
shares the design's blind spots. The second verification pass, which checked
the committed pin note on 2026-12-18 (three checkers, each adversarially
verified, in the words of the commit that applied the pass; the first pass,
on the uncommitted draft, left no trace in the record), caught slips (a
wrong gloss, a run that could be neither complete nor void, a helper that
did not fit), and the verifiers refuted two of the checkers' findings. In
the drafter's judgment such a pass does not catch a framing that is off,
because the agents share the framing; that judgment is the drafter's, and
the record does not show it either way. An outside reader with statistics
can read the two designs of the pin note in about an hour, and the
repository is public, so there is nothing to send.

## Terms, one line each

TVD: the share of marbles you would swap in one bag to match the other's
mix; 0 is identical, 1 is nothing in common. Same-state level and
between-day level: a difference below the line, or at or above it (0.205 at
twenty answers a bag, 0.175 at forty), set halfway between what two bags
from one day and two bags from different days typically show in the fake
worlds. Item-night: one item on one night, the unit the straddle counts;
Part B had 25. Pair: two bursts compared by TVD. d and e: the straddle
statistic of Part B and of Design R, each a difference of two pair
differences. Sign-flip test: the coin-flip test on the signs of d or e.
One-sided: counting only the predicted direction. p: the share of random
versions that reach the real result; small is strong. Rejection: p below
0.05; the no-effect story is set aside. No rejection: p at or above 0.05;
the no-effect story is not set aside, and nothing is proven either way.
Null: the pin note's word for the no-effect story a test can reject (the
no-date-effect null; the quiet worlds the simulation tables mark NULL) and,
in the limits paragraph of Design S, for a no from a test. Counts line: the
one line a burst writes to the record file, with its tallies, its times and
whether it counts. Size: false alarms per thousand quiet worlds. Power:
catches per thousand worlds where the effect is real. K: answers per item
per burst or condition, 20 in Design R and 40 in Design S. Jar recipe: the
fitted per-item model the simulations draw fake days from. Sticker test: the
within-item label permutation test of Design S. Gate: the sticker test on T
and F that separates the date value from the wording; the primary
attribution rule. Secondary analysis: a statistic written down before the
data, computed and printed, deciding nothing; in Design S, the block excess
X2. Primary: the rule that decides; in Design S, the main test with the
gate.
