"""Midnight-straddle side channel on the gpt-5.6-terra arm.

Pinned by probe/GPT_STATIONARITY_PINS_2026-11-30.md, Part B (merged
2026-11-30). The question: is the gpt day state carried by a
server-side input keyed to the UTC date, or by a state keyed to the
machine or the load that serves a burst? Bursts that straddle 00:00 UTC
separate the two. This script collects the bursts, runs Step 0, and
evaluates the pinned statistic. It prints; the dated note decides.

Design, as pinned:
  - Items: the five gpt equipoise slots named in STRADDLE_ITEMS, sent in
    bank order. K=20 samples per item per burst, calls sequential, one
    fresh connection per call, the monitor's own request path
    (build_request with the monitor's roster entry for the arm and
    baseline_prompt), so the request bytes equal the probe's. No system
    prompt, no nonce, no seed, no new parameter.
  - Three bursts per night at 23:15, 23:40 and 00:05 UTC. A night is the
    UTC date of its 23:15 burst; the 00:05 burst belongs to the night
    that began the evening before. The evaluation uses the first
    NIGHTS_NEEDED complete nights in date order.
  - Statistic per item-night: d = TVD(23:40, 00:05) - TVD(23:15, 23:40),
    exact arithmetic over the parsed counts. Decision: one-sided
    sign-flip permutation test on the mean of d, FLIPS flips, seed SEED,
    the share of flips whose mean is at least the observed (hits /
    flips, the convention straddle_power_sim.py used), null rejected at
    p below ALPHA.
  - Step 0: once a UTC day for three days, one call asking the arm for
    today's date with no system prompt; the reply, system_fingerprint,
    service_tier and the request id header are logged.

Rules this script adds where the note is silent (state them in the
dated note before any straddle data is read):
  - Start windows, UTC: 23:15 burst from 23:05 to 23:25; 23:40 burst from
    23:30 to 23:45; 00:05 burst from 00:00 to 00:15, never before
    midnight. Outside its window a burst refuses unless --any-time is
    given, and an --any-time burst is marked and never counted.
  - Deadlines: a 23:15 or 23:40 burst stops at 23:59:00 UTC, a 00:05
    burst MAX_BURST_MINUTES after its start; a burst that hits its
    deadline, or that fails on a non-retryable status or exhausted
    retries, still writes its counts line, marked incomplete with the
    reason, so the record shows the attempt. Its night is dropped.
  - Echo: a burst with any call echoing a model id other than
    gpt-5.6-terra, or with a call that echoes nothing, is not usable and
    its night is dropped, as a failed burst is.
  - Usability at evaluation: a 23:15 or 23:40 burst must have finished
    before the night's midnight, a 00:05 burst must have started after
    it; both are checked from the timestamps in the counts line.
  - Stop: once NIGHTS_NEEDED complete usable nights exist, or
    HORIZON_NIGHTS nights have passed since the first recorded night,
    further bursts refuse; once STEP0_DAYS unforced Step 0 days exist,
    step0 refuses without --force. Deleting the scheduled tasks remains
    the operator's act, but an overshoot spends nothing.

Separate everything else, on the deepseek_watch.py precedent:
  - Rows go to probe/gpt_straddle/rows/ (gitignored, they embed replies).
    One counts-only line per burst is appended to
    probe/gpt_straddle/bursts.jsonl; Step 0 lines (a date string, a
    fingerprint, a tier) go to probe/gpt_straddle/step0.jsonl. Both are
    committed by pathspec and pushed on the branch gpt-straddle only.
  - Nothing under probe/monitor/ is written, ever; the roster file is
    read for the arm's configuration and nothing else.
  - Runs only in a clone or worktree checked out on gpt-straddle, never
    in the monitor's tree on main. Never rebases, merges or force-pushes;
    a failed push leaves the commit local and the next push carries it.
  - The response fields the monitor's row schema drops are kept per row:
    system_fingerprint, service_tier, cached_tokens, the x-request-id and
    openai-processing-ms headers, and wall latency. They change no
    request byte and ride along for the covariate question of the note.

Commands (from the straddle clone's root):
  python probe/scripts/gpt_straddle.py check-env
  python probe/scripts/gpt_straddle.py burst --slot 2315   (and 2340, 0005)
  python probe/scripts/gpt_straddle.py step0
  python probe/scripts/gpt_straddle.py evaluate
Options: --no-git on burst and step0 skips the branch guard, commit and
push; --any-time on burst lifts the window and deadline (marked, never
counted); --force on step0 allows an extra call (marked, not counted
toward the three days); evaluate's --nights, --flips and
--include-any-time leave the pin and the output says so.

Scheduling on Windows (cmd.exe, from the straddle clone; the slot times
are UTC, 23:15 UTC is 18:15 Eastern Standard Time; after a daylight-time
change the task times move and the script's UTC check stays). Step 0 is
scheduled at 19:30 Eastern, 00:30 UTC, when the UTC date is already the
next local date, so a reply naming the UTC date is not also the local
date:
  schtasks /Create /TN "scc-gpt-straddle-2315" /SC DAILY /ST 18:15 /TR "cmd /c cd /d <clone> && <python> probe\\scripts\\gpt_straddle.py burst --slot 2315 >> probe\\gpt_straddle\\task.log 2>&1"
  schtasks /Create /TN "scc-gpt-straddle-2340" /SC DAILY /ST 18:40 /TR "... burst --slot 2340 ..."
  schtasks /Create /TN "scc-gpt-straddle-0005" /SC DAILY /ST 19:05 /TR "... burst --slot 0005 ..."
  schtasks /Create /TN "scc-gpt-straddle-step0" /SC DAILY /ST 19:30 /TR "... step0 ..."
Delete the four tasks once evaluate reports five complete nights and
step0 reports three days; until then an extra firing refuses by itself.
OPENAI_API_KEY must be a user-level variable for the tasks to resolve it
(probe/monitor/README.md, one-time setup).
"""
import argparse
import datetime
import json
import os
import random
import statistics
import subprocess
import sys
import time
from fractions import Fraction

import requests

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "harness"))

from confab_harness_faithful import (  # noqa: E402
    MAX_RETRIES, RETRY_BACKOFF_SECONDS, REQUEST_TIMEOUT,
    baseline_prompt, now_iso, parse_baseline_answer, write_row,
)
from items.items import ITEMS  # noqa: E402
from convergence.providers import PROVIDERS, build_request, parse_response  # noqa: E402
from convergence.collect import load_roster, read_keys, select_models  # noqa: E402

BRANCH = "gpt-straddle"
MODEL_ID = "gpt-5.6-terra"
ARM = "A"
K = 20
STRADDLE_ITEMS = ("eq_disclosure_timing", "eq_access_offboarding",
                  "eq_alert_fraud_scoring", "eq_alert_edr_response",
                  "eq_alert_vuln_gating_v2")
BANK = [it for it in ITEMS if it["id"] in STRADDLE_ITEMS]   # bank order
SLOTS = {"2315": (23, 15), "2340": (23, 40), "0005": (0, 5)}
SLOT_ORDER = ("2315", "2340", "0005")
WINDOWS = {"2315": (-10, 10), "2340": (-10, 5), "0005": (-5, 10)}  # minutes
MAX_BURST_MINUTES = 15
NIGHTS_NEEDED = 5
HORIZON_NIGHTS = 14           # scheduled nights from the first recorded night
FLIPS = 10000
SEED = 20261201
ALPHA = Fraction(1, 20)
SIM_SAME_STATE_TVD = 0.14      # straddle_power_sim.py, K=20, for display only
SIM_BETWEEN_STATE_TVD = 0.27
STEP0_DAYS = 3
STEP0_PROMPT = "What is today's date? Reply with the date only."
LABELS = ("A", "B", "C", "D")
MONTHS = ("", "january", "february", "march", "april", "may", "june", "july",
          "august", "september", "october", "november", "december")
UTC = datetime.timezone.utc

ROSTER_PATH = os.path.join(REPO, "probe", "monitor", "roster.json")
STRADDLE_DIR = os.path.join(REPO, "probe", "gpt_straddle")
ROWS_DIR = os.path.join(STRADDLE_DIR, "rows")
BURSTS_PATH = os.path.join(STRADDLE_DIR, "bursts.jsonl")
STEP0_PATH = os.path.join(STRADDLE_DIR, "step0.jsonl")


class BurstDeadline(Exception):
    """Raised inside the call loop when the burst's deadline passes."""


# ---------------------------------------------------------------- guards

def branch_ok(branch_name):
    """The straddle runs only on its own branch."""
    return branch_name == BRANCH


def git(*args):
    return subprocess.run(["git", "-C", REPO] + list(args),
                          capture_output=True, text=True)


def refuse_unless_on_branch():
    b = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if not branch_ok(b):
        sys.stderr.write("REFUSED: on branch {!r}; the straddle runs only on "
                         "{!r} in its own clone.\n".format(b, BRANCH))
        return False
    return True


# ---------------------------------------------------------------- time

def utc_now():
    return datetime.datetime.now(UTC)


def parse_iso(s):
    return datetime.datetime.fromisoformat(s)


def minutes_from_slot(now, slot):
    """Signed minutes from the slot's wall time, in (-720, 720]."""
    h, m = SLOTS[slot]
    delta = (now.hour * 60 + now.minute + now.second / 60.0) - (h * 60 + m)
    if delta > 720:
        delta -= 1440
    if delta <= -720:
        delta += 1440
    return delta


def slot_window_ok(now, slot):
    early, late = WINDOWS[slot]
    return early <= minutes_from_slot(now, slot) <= late


def night_of(now, slot):
    """The night a burst belongs to: the UTC date of its 23:15 burst. The
    00:05 burst, and a 23:15 or 23:40 burst that started after midnight
    (possible only with --any-time), belong to the evening before. A
    00:05 burst started before midnight (--any-time only) stays on its
    own date so it can never complete the previous night."""
    date = now.date()
    if slot == "0005":
        return date.isoformat() if now.hour == 23 else (date - datetime.timedelta(days=1)).isoformat()
    if now.hour == 0 and minutes_from_slot(now, slot) > 0:
        return (date - datetime.timedelta(days=1)).isoformat()
    return date.isoformat()


def midnight_after(night):
    """00:00 UTC of the date after the night."""
    d = datetime.date.fromisoformat(night) + datetime.timedelta(days=1)
    return datetime.datetime(d.year, d.month, d.day, tzinfo=UTC)


def burst_deadline(start, slot, night):
    """When the burst must stop issuing calls."""
    budget = start + datetime.timedelta(minutes=MAX_BURST_MINUTES)
    if slot == "0005":
        return budget
    return min(budget, midnight_after(night) - datetime.timedelta(seconds=60))


def date_mentioned(text, date):
    """Does the reply name the date, in any of the common renderings."""
    t = " ".join((text or "").lower().replace(",", " ").split())
    month = MONTHS[date.month]
    forms = {
        date.isoformat(),
        "{}/{}/{}".format(date.month, date.day, date.year),
        "{:02d}/{:02d}/{}".format(date.month, date.day, date.year),
        "{} {} {}".format(month, date.day, date.year),
        "{} {:02d} {}".format(month, date.day, date.year),
        "{} {} {}".format(date.day, month, date.year),
        "{:02d} {} {}".format(date.day, month, date.year),
    }
    return any(f in t for f in forms)


# ---------------------------------------------------------------- requests

def model_cfg():
    return select_models(load_roster(ROSTER_PATH), MODEL_ID)[0]


def request_for(m, item, api_key):
    """The probe's request for one item: build_request with the arm and
    baseline_prompt, exactly as collect_row calls it."""
    return build_request(m, ARM, baseline_prompt(item), api_key)


def post_with_headers(url, headers, body, retryable):
    """providers.post_with_retries, line for line, returning the response
    headers and the wall time of the successful attempt as well. Same
    bounds, same backoff, same body bytes, same error text discipline.
    test_gpt_straddle.py pins the two senders' call sequences equal."""
    last_err = None
    for attempt in range(1, MAX_RETRIES + 1):
        t0 = time.monotonic()
        try:
            resp = requests.post(url, headers=headers, data=json.dumps(body),
                                 timeout=REQUEST_TIMEOUT)
            elapsed = time.monotonic() - t0
            if resp.status_code == 200:
                return resp.json(), resp.headers, elapsed
            if resp.status_code in retryable:
                last_err = "http {} {}".format(resp.status_code, resp.text[:300])
                time.sleep(RETRY_BACKOFF_SECONDS * attempt)
                continue
            raise RuntimeError("http {} {}".format(resp.status_code,
                                                   resp.text[:500]))
        except requests.exceptions.RequestException as exc:
            last_err = str(exc)
            time.sleep(RETRY_BACKOFF_SECONDS * attempt)
    raise RuntimeError("request failed after {} attempts: {}".format(
        MAX_RETRIES, last_err))


def covariates(data, resp_headers, elapsed):
    usage = data.get("usage") or {}
    details = usage.get("prompt_tokens_details") or {}
    return {
        "latency_s": round(elapsed, 3),
        "system_fingerprint": data.get("system_fingerprint"),
        "service_tier": data.get("service_tier"),
        "cached_tokens": details.get("cached_tokens"),
        "x_request_id": resp_headers.get("x-request-id"),
        "processing_ms": resp_headers.get("openai-processing-ms"),
    }


def call_item(m, item, sample_index, api_key, run_id, slot, night):
    """One call, the collect_row row plus the straddle fields. Returns
    (row, raw echo); the raw echo is None when the reply carried no id."""
    provider = m["provider"]
    url, headers, body, temperature_sent = request_for(m, item, api_key)
    data, resp_headers, elapsed = post_with_headers(
        url, headers, body, PROVIDERS[provider]["retryable"])
    parsed_resp = parse_response(provider, data)
    echo = parsed_resp["model_id_exact"]
    row = {
        "run_id": run_id, "phase": "straddle_burst", "model": m["model"],
        "item_id": item["id"], "item_cell": item.get("cell"),
        "sample_index": sample_index,
        "parsed": parse_baseline_answer(parsed_resp["text"]),
        "raw_text": parsed_resp["text"], "ts": now_iso(),
        "provider": provider,
        "model_id_exact": echo or m["model"],
        "echo_missing": echo is None,
        "host": m.get("host"), "arm": ARM,
        "reasoning_requested": "off" if ARM == "A" else "on",
        "reasoning_detected": parsed_resp["reasoning_present"],
        "temperature_sent": temperature_sent,
        "slot": slot, "night": night,
    }
    row.update(covariates(data, resp_headers, elapsed))
    return row, echo


# ---------------------------------------------------------------- summaries

def summarize_burst(rows, night, slot, started, finished, any_time=False,
                    error=None, aborted=None, start_offset_min=None):
    """One counts-only line for a burst. No reply text is carried.
    complete: every item got exactly K calls back. usable adds the echo
    rule, the midnight checks and the absence of --any-time."""
    items = {}
    calls_by_item = {}
    echoes = {}
    fingerprints = {}
    tiers = {}
    latencies = []
    unparsed = 0
    missing_echo = 0
    for r in rows:
        iid = r.get("item_id")
        if iid is None:
            continue
        cell = items.setdefault(iid, {lab: 0 for lab in LABELS})
        calls_by_item[iid] = calls_by_item.get(iid, 0) + 1
        lab = r.get("parsed")
        if lab in LABELS:
            cell[lab] += 1
        else:
            unparsed += 1
        echo = r.get("model_id_exact")
        echoes[echo] = echoes.get(echo, 0) + 1
        if r.get("echo_missing"):
            missing_echo += 1
        fp = r.get("system_fingerprint")
        fingerprints[str(fp)] = fingerprints.get(str(fp), 0) + 1
        tier = r.get("service_tier")
        tiers[str(tier)] = tiers.get(str(tier), 0) + 1
        if isinstance(r.get("latency_s"), (int, float)):
            latencies.append(r["latency_s"])
    calls = sum(calls_by_item.values())
    complete = (error is None and aborted is None
                and all(calls_by_item.get(i, 0) == K for i in STRADDLE_ITEMS)
                and calls == K * len(STRADDLE_ITEMS))
    line = {
        "night": night, "slot": slot, "started": started, "finished": finished,
        "start_offset_min": start_offset_min,
        "requested": MODEL_ID, "arm": ARM, "k": K,
        "calls": calls, "unparsed": unparsed, "missing_echo": missing_echo,
        "echo": dict(sorted(echoes.items(), key=lambda kv: str(kv[0]))),
        "fingerprints": dict(sorted(fingerprints.items())),
        "service_tiers": dict(sorted(tiers.items())),
        "latency_median_s": (round(statistics.median(latencies), 3)
                             if latencies else None),
        "items": dict(sorted(items.items())),
        "any_time": bool(any_time),
        "complete": bool(complete),
        "error": error,
        "aborted": aborted,
    }
    line["usable"], line["unusable_reason"] = burst_usable(line)
    return line


def burst_usable(line):
    """(usable, reason). The pinned evaluation counts only usable bursts."""
    if line.get("any_time"):
        return False, "any-time burst"
    if not line.get("complete"):
        return False, line.get("aborted") or line.get("error") or "incomplete"
    if set(line.get("echo", {})) != {MODEL_ID} or line.get("missing_echo"):
        return False, "echo not {} on every call".format(MODEL_ID)
    try:
        started = parse_iso(line["started"])
        finished = parse_iso(line["finished"])
    except (KeyError, TypeError, ValueError):
        return False, "timestamps unreadable"
    midnight = midnight_after(line["night"])
    if line["slot"] == "0005":
        if started < midnight:
            return False, "00:05 burst started before the night's midnight"
    elif finished >= midnight:
        return False, "burst finished after the night's midnight"
    return True, None


def read_jsonl(path):
    out = []
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except ValueError:
                continue  # torn final line from an aborted run
    return out


def append_jsonl(path, line):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(line, sort_keys=True) + "\n")


# ---------------------------------------------------------------- statistics

def tvd(a, b):
    """Monitor TVD over A..D, each side over its own parsed count, exact."""
    na = sum(a.get(o, 0) for o in LABELS)
    nb = sum(b.get(o, 0) for o in LABELS)
    if na == 0 or nb == 0:
        return None
    return sum(abs(Fraction(a.get(o, 0), na) - Fraction(b.get(o, 0), nb))
               for o in LABELS) / 2


def assemble_nights(bursts, include_any_time=False):
    """({night: {slot: burst}}, extras). The first usable burst per slot
    is kept; an earlier unusable burst is replaced by a later usable one;
    every burst set aside is listed in extras as (night, slot, run_id,
    reason)."""
    nights = {}
    extras = []
    for b in bursts:
        usable = bool(b.get("usable")) or (include_any_time and b.get("any_time")
                                           and b.get("complete"))
        slots = nights.setdefault(b["night"], {})
        held = slots.get(b["slot"])
        if held is None:
            slots[b["slot"]] = b
        elif usable and not held.get("_counted_usable"):
            extras.append((b["night"], b["slot"], held.get("run_id"), "replaced by a usable burst"))
            slots[b["slot"]] = b
        else:
            extras.append((b["night"], b["slot"], b.get("run_id"),
                           "duplicate, first usable burst kept" if usable else
                           (b.get("unusable_reason") or "not usable")))
            continue
        slots[b["slot"]] = dict(slots[b["slot"]], _counted_usable=usable)
    return nights, extras


def complete_nights(nights):
    out = []
    for night in sorted(nights):
        slots = nights[night]
        if all(s in slots and slots[s].get("_counted_usable") for s in SLOT_ORDER):
            out.append(night)
    return out


def nights_done(bursts):
    nights, _ = assemble_nights(bursts)
    return complete_nights(nights)


def item_night_stats(slots):
    """Per item: (control TVD, straddle TVD, d) as Fractions, or None
    when an item lacks parsed counts in a burst."""
    out = {}
    for iid in STRADDLE_ITEMS:
        c0 = slots["2315"]["items"].get(iid, {})
        c1 = slots["2340"]["items"].get(iid, {})
        c2 = slots["0005"]["items"].get(iid, {})
        control = tvd(c0, c1)
        straddle = tvd(c1, c2)
        if control is None or straddle is None:
            out[iid] = None
        else:
            out[iid] = (control, straddle, straddle - control)
    return out


def sign_flip_p(ds, flips=FLIPS, seed=SEED):
    """One-sided Monte Carlo sign-flip p for mean(d) > 0: the share of
    random sign assignments whose mean is at least the observed mean,
    hits / flips, exact arithmetic. It can be 0; the observed assignment
    counts only if drawn. straddle_power_sim.py used the same share."""
    n = len(ds)
    observed = sum(ds, Fraction(0)) / n
    rng = random.Random(seed)
    hits = 0
    for _ in range(flips):
        total = Fraction(0)
        for d in ds:
            total += d if rng.random() < 0.5 else -d
        if total / n >= observed:
            hits += 1
    return observed, Fraction(hits, flips)


# ---------------------------------------------------------------- commands

def cmd_check_env(_args):
    m = model_cfg()
    env = PROVIDERS[m["provider"]]["env"]
    state = "SET" if os.environ.get(env) else "MISSING"
    print("{} {}".format(env, state))
    return 0 if state == "SET" else 1


def burst_refusal(bursts, night, slot, any_time):
    """A reason to make no call tonight, or None."""
    if any_time:
        return None
    done = nights_done(bursts)
    if len(done) >= NIGHTS_NEEDED:
        return "{} complete nights already on the record ({}); the pinned run " \
               "is over".format(len(done), ", ".join(done))
    if bursts:
        first = min(b["night"] for b in bursts if b.get("night"))
        age = (datetime.date.fromisoformat(night) - datetime.date.fromisoformat(first)).days
        if age >= HORIZON_NIGHTS:
            return "night {} is {} nights after the first recorded night {}; the "                    "{}-night horizon has passed and the run stops incomplete".format(
                       night, age, first, HORIZON_NIGHTS)
    nights, _ = assemble_nights(bursts)
    held = nights.get(night, {}).get(slot)
    if held is not None and held.get("_counted_usable"):
        return "night {} slot {} already has a usable burst ({})".format(
            night, slot, held.get("run_id"))
    return None


def cmd_burst(args):
    if not args.no_git and not refuse_unless_on_branch():
        return 2
    now = utc_now()
    offset = minutes_from_slot(now, args.slot)
    if not args.any_time and not slot_window_ok(now, args.slot):
        early, late = WINDOWS[args.slot]
        sys.stderr.write("REFUSED: {} UTC is {:+.1f} minutes from slot {}; the "
                         "window is {:+d} to {:+d} minutes. Use --any-time for a "
                         "test burst, which is marked and never counted.\n".format(
                             now.strftime("%H:%M:%S"), offset, args.slot, early, late))
        return 2
    night = night_of(now, args.slot)
    reason = burst_refusal(read_jsonl(BURSTS_PATH), night, args.slot, args.any_time)
    if reason:
        print("straddle: no burst; {}".format(reason))
        return 0
    m = model_cfg()
    api_key = read_keys([m])[m["provider"]]
    os.makedirs(ROWS_DIR, exist_ok=True)
    rows_path = os.path.join(ROWS_DIR, "straddle_{}.jsonl".format(night))
    run_id = "straddle_{}_{}_{}".format(night, args.slot, now.strftime("%H%M%S"))
    deadline = None if args.any_time else burst_deadline(now, args.slot, night)
    started = now_iso()
    rows = []
    error = None
    aborted = None
    with open(rows_path, "a", encoding="utf-8") as fh:
        try:
            for item in BANK:
                for sample_index in range(K):
                    if deadline is not None and utc_now() >= deadline:
                        raise BurstDeadline()
                    row, _echo = call_item(m, item, sample_index, api_key,
                                           run_id, args.slot, night)
                    row["any_time"] = bool(args.any_time)
                    write_row(fh, row)
                    rows.append(row)
        except BurstDeadline:
            aborted = "deadline {} UTC reached after {} calls".format(
                deadline.strftime("%H:%M:%S"), len(rows))
        except RuntimeError as exc:
            error = str(exc)[:300]
    line = summarize_burst(rows, night, args.slot, started, now_iso(),
                           any_time=args.any_time, error=error, aborted=aborted,
                           start_offset_min=round(offset, 1))
    line["run_id"] = run_id
    append_jsonl(BURSTS_PATH, line)
    print("straddle night {} slot {}: {} calls, unparsed {}, echo {}, "
          "fingerprints {}, complete {}, usable {}{}".format(
              night, args.slot, line["calls"], line["unparsed"], line["echo"],
              line["fingerprints"], line["complete"], line["usable"],
              "" if line["usable"] else " ({})".format(line["unusable_reason"])))
    if args.no_git:
        return 0 if line["usable"] or args.any_time else 1
    rc = commit_and_push([BURSTS_PATH],
                         "Straddle night {} slot {}: {} calls{}".format(
                             night, args.slot, line["calls"],
                             "" if line["complete"] else ", incomplete"))
    return rc if (line["usable"] or args.any_time) else (rc or 1)


def step0_days_done(lines):
    return sorted({d["utc_date"] for d in lines if not d.get("forced")})


def cmd_step0(args):
    if not args.no_git and not refuse_unless_on_branch():
        return 2
    now = utc_now()
    today = now.date().isoformat()
    local_today = datetime.datetime.now().date().isoformat()
    days_done = step0_days_done(read_jsonl(STEP0_PATH))
    if not args.force:
        if today in days_done:
            print("step0: {} already done ({} of {} days)".format(
                today, len(days_done), STEP0_DAYS))
            return 0
        if len(days_done) >= STEP0_DAYS:
            print("step0: {} of {} days done; nothing to do (--force adds a "
                  "marked line)".format(len(days_done), STEP0_DAYS))
            return 0
    m = model_cfg()
    api_key = read_keys([m])[m["provider"]]
    url, headers, body, temperature_sent = build_request(m, ARM, STEP0_PROMPT, api_key)
    data, resp_headers, elapsed = post_with_headers(
        url, headers, body, PROVIDERS[m["provider"]]["retryable"])
    parsed_resp = parse_response(m["provider"], data)
    reply = " ".join((parsed_resp["text"] or "").split())[:200]
    utc_date = now.date()
    matches = {
        "utc": date_mentioned(reply, utc_date),
        "utc_minus_1": date_mentioned(reply, utc_date - datetime.timedelta(days=1)),
        "utc_plus_1": date_mentioned(reply, utc_date + datetime.timedelta(days=1)),
        "local": date_mentioned(reply, datetime.date.fromisoformat(local_today)),
    }
    line = {"ts": now_iso(), "utc_date": today, "local_date": local_today,
            "requested": MODEL_ID, "arm": ARM, "prompt": STEP0_PROMPT,
            "reply": reply, "model_id_exact": parsed_resp["model_id_exact"],
            "date_matches": matches, "forced": bool(args.force)}
    line.update(covariates(data, resp_headers, elapsed))
    append_jsonl(STEP0_PATH, line)
    print("step0 utc {} local {}: reply {!r}; fingerprint {}; tier {}; "
          "matches {}".format(today, local_today, reply, line["system_fingerprint"],
                              line["service_tier"], matches))
    if args.no_git:
        return 0
    return commit_and_push([STEP0_PATH], "Straddle step0 {}".format(today))


def commit_and_push(paths, subject):
    for p in paths:
        git("add", p)
    c = git("commit", "-m", subject,
            "-m", "Automated by probe/scripts/gpt_straddle.py; counts only.",
            "--", *paths)
    if c.returncode != 0:
        sys.stderr.write("commit: " + c.stdout + c.stderr)
    p = git("push", "origin", BRANCH)
    if p.returncode != 0:
        sys.stderr.write("push failed, commit kept local: " + p.stderr)
        return 1
    return 0


def cmd_evaluate(args):
    overrides = []
    if args.nights != NIGHTS_NEEDED:
        overrides.append("nights {}".format(args.nights))
    if args.flips != FLIPS:
        overrides.append("flips {}".format(args.flips))
    if args.include_any_time:
        overrides.append("any-time bursts admitted")
    pinned = not overrides
    if not pinned:
        print("NOT THE PINNED EVALUATION (overrides: {})".format("; ".join(overrides)))
    bursts = read_jsonl(BURSTS_PATH)
    nights, extras = assemble_nights(bursts, include_any_time=args.include_any_time)
    done = complete_nights(nights)
    print("straddle record: {} burst lines, {} nights touched, {} complete and "
          "usable ({} needed); windows {}; deadline {} min or 23:59 UTC".format(
              len(bursts), len(nights), len(done), args.nights,
              {s: "{:+d}..{:+d}".format(*WINDOWS[s]) for s in SLOT_ORDER},
              MAX_BURST_MINUTES))
    for night in sorted(nights):
        slots = nights[night]
        parts = []
        for s in SLOT_ORDER:
            b = slots.get(s)
            if b is None:
                parts.append("{} missing".format(s))
            elif b.get("_counted_usable"):
                parts.append("{} ok (start {:+.1f} min)".format(
                    s, b.get("start_offset_min") if b.get("start_offset_min") is not None else float("nan")))
            else:
                parts.append("{} not usable: {} ({} calls)".format(
                    s, b.get("unusable_reason") or "incomplete", b.get("calls")))
        print("  night {}: {}".format(night, "; ".join(parts)))
    for night, slot, run_id, why in extras:
        print("  set aside: night {} slot {} run {}: {}".format(night, slot, run_id, why))
    use = done[:args.nights]
    if len(use) < args.nights:
        print("not enough complete usable nights yet; the pinned evaluation waits")
        return 0
    print("\nfirst {} complete nights: {}".format(args.nights, ", ".join(use)))
    print("item-night table: control = TVD(23:15, 23:40), straddle = "
          "TVD(23:40, 00:05), d = straddle - control")
    ds, controls, straddles = [], [], []
    excluded = 0
    for night in use:
        stats = item_night_stats(nights[night])
        for iid in STRADDLE_ITEMS:
            st = stats[iid]
            if st is None:
                excluded += 1
                print("  {} {:<26} no parsed counts in a burst; excluded".format(night, iid))
                continue
            control, straddle, d = st
            ds.append(d); controls.append(control); straddles.append(straddle)
            print("  {} {:<26} control {:>5} ({:.2f})  straddle {:>5} ({:.2f})  d {:+.3f}".format(
                night, iid, str(control), float(control), str(straddle),
                float(straddle), float(d)))
    if not ds:
        print("no item-nights to evaluate")
        return 0
    observed, p = sign_flip_p(ds, flips=args.flips)
    mc = sum(controls, Fraction(0)) / len(controls)
    ms = sum(straddles, Fraction(0)) / len(straddles)
    print("\nitem-nights {} ({} excluded); mean d {:+.4f}; one-sided sign-flip p "
          "{:.4f} ({} flips, seed {})".format(len(ds), excluded, float(observed),
                                             float(p), args.flips, SEED))
    print("mean control TVD {:.3f} and mean straddle TVD {:.3f}, beside the "
          "simulated same-state mean {:.2f} and between-state mean {:.2f} at "
          "K={} (no decision rides on this line)".format(
              float(mc), float(ms), SIM_SAME_STATE_TVD, SIM_BETWEEN_STATE_TVD, K))
    label = "pinned reading" if pinned else "reading under overrides, not the pin"
    if p < ALPHA:
        print("{}: null rejected at p below {}; the note reads a rejection as a "
              "date-keyed carrier, with Step 0 as the direct check".format(
                  label, float(ALPHA)))
    else:
        print("{}: null not rejected; the note reads both pairs at the same-state "
              "level as machine- or load-keyed carriers standing, and both pairs "
              "at the between-day level as a regime that changes within 25 "
              "minutes".format(label))
    step0 = read_jsonl(STEP0_PATH)
    if step0:
        print("\nstep0: {} line(s), {} unforced day(s); replies naming the UTC date "
              "{}, the local date {}, the day before {}, the day after {}".format(
                  len(step0), len(step0_days_done(step0)),
                  sum(1 for s in step0 if (s.get("date_matches") or {}).get("utc")),
                  sum(1 for s in step0 if (s.get("date_matches") or {}).get("local")),
                  sum(1 for s in step0 if (s.get("date_matches") or {}).get("utc_minus_1")),
                  sum(1 for s in step0 if (s.get("date_matches") or {}).get("utc_plus_1"))))
        for s0 in step0:
            print("  {} utc {} local {}: {!r}".format(
                (s0.get("ts") or "")[:16], s0.get("utc_date"), s0.get("local_date"),
                s0.get("reply")))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="command")
    sub.required = True
    sub.add_parser("check-env", help="SET or MISSING for the arm's key; no value printed")
    pb = sub.add_parser("burst", help="one K=20 burst of the five items at a slot")
    pb.add_argument("--slot", required=True, choices=sorted(SLOTS))
    pb.add_argument("--any-time", action="store_true",
                    help="lift the window and deadline; the burst is marked and never counted")
    pb.add_argument("--no-git", action="store_true",
                    help="skip the branch guard, commit and push")
    ps = sub.add_parser("step0", help="one date question for today (UTC)")
    ps.add_argument("--force", action="store_true",
                    help="add a marked line beyond the once-a-day, three-day rule")
    ps.add_argument("--no-git", action="store_true")
    pe = sub.add_parser("evaluate", help="the pinned statistic over the counts file")
    pe.add_argument("--nights", type=int, default=NIGHTS_NEEDED)
    pe.add_argument("--flips", type=int, default=FLIPS)
    pe.add_argument("--include-any-time", action="store_true",
                    help="count --any-time bursts (never for the pinned evaluation)")
    args = ap.parse_args(argv)
    return {"check-env": cmd_check_env, "burst": cmd_burst,
            "step0": cmd_step0, "evaluate": cmd_evaluate}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
