"""
Pure-function and offline pins for the midnight-straddle side channel
(probe/scripts/gpt_straddle.py). No network and no git: the one test
that touches the sender replaces requests.post with a scripted stand-in.

Pins:
  1. The branch guard admits only "gpt-straddle".
  2. The five items are the pinned five, in bank order; K is 20.
  3. The request for every item is build_request with arm A and
     baseline_prompt, the call collect_row makes; the retry constants
     are the harness's; and post_with_headers issues the same POST
     calls and the same sleeps as providers.post_with_retries on a 200,
     on a retried 429, on a non-retryable 400 and on four 429s.
  4. Start windows: 23:15 from 23:05 to 23:25, 23:40 from 23:30 to
     23:45, 00:05 from 00:00 to 00:15 and never before midnight.
  5. Night assignment: 23:15 and 23:40 bursts belong to their UTC date,
     the 00:05 burst to the evening before, an --any-time 23:40 burst
     after midnight to the evening before, and an --any-time 00:05 burst
     before midnight to its own date.
  6. Deadlines: a 23:40 burst's deadline is 23:59:00 of its night even
     when 15 minutes would run later; a 00:05 burst's is 15 minutes.
  7. summarize_burst counts A..D per item, counts unparsed and missing
     echoes separately, tallies echoes and fingerprints, carries no reply
     text, marks complete only at K calls per item, and marks unusable a
     burst that echoed another id, that started before midnight (00:05),
     that finished after midnight (23:40), that was --any-time, or that
     carries an error or an abort.
  8. TVD is exact and each side is over its own parsed count; d is
     straddle minus control.
  9. assemble_nights keeps the first usable burst per slot, replaces an
     unusable one by a later usable one, lists everything set aside, and
     complete_nights needs all three slots usable; burst_refusal refuses
     once five nights are done, after the fourteen-night horizon, or when
     the slot already has a usable burst.
 10. The sign-flip p is near zero when every d is positive, near one half
     for a symmetric set, and has the form hits / flips.
 11. cmd_evaluate runs end to end on a synthetic five-night record and
     prints the mean, the p and the pinned reading; under overrides it
     says so.
 12. step0_days_done counts unforced days only; date_mentioned matches
     the common renderings.
 13. Every path the script writes sits outside probe/monitor/.

Run: python probe/tests/test_gpt_straddle.py   (plain asserts, exit 1 on
failure; also collectable by pytest).
"""
import os
import sys
import json
import argparse
import datetime
import tempfile
import importlib.util
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, os.pardir, "scripts", "gpt_straddle.py")
spec = importlib.util.spec_from_file_location("gpt_straddle", SCRIPT)
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)

UTC = datetime.timezone.utc


def at(h, m, day=5, sec=0):
    return datetime.datetime(2026, 12, day, h, m, sec, tzinfo=UTC)


def iso(h, m, day=5, sec=0):
    return at(h, m, day, sec).isoformat()


def test_branch_guard():
    assert s.branch_ok("gpt-straddle")
    for b in ("main", "deepseek-watch", "claude/oscillation-interpretation-5aaa94", "HEAD", ""):
        assert not s.branch_ok(b)


def test_items_and_k():
    assert [it["id"] for it in s.BANK] == [
        it["id"] for it in s.ITEMS if it["id"] in s.STRADDLE_ITEMS]
    assert len(s.BANK) == 5 and s.K == 20
    assert set(s.STRADDLE_ITEMS) == {it["id"] for it in s.BANK}


class _Resp:
    def __init__(self, status, payload=None, text=""):
        self.status_code = status
        self._payload = payload or {}
        self.text = text
        self.headers = {"x-request-id": "rid"}

    def json(self):
        return self._payload


def _run_senders(statuses):
    """Run both senders against the same scripted status sequence with
    requests.post and time.sleep replaced; return (posts, sleeps,
    outcome) for each."""
    import requests as rq
    import time as tm
    from convergence import providers
    results = []
    for sender in (providers.post_with_retries, s.post_with_headers):
        script = list(statuses)
        posts, sleeps = [], []

        def fake_post(url, headers=None, data=None, timeout=None):
            posts.append((url, headers, data, timeout))
            st = script.pop(0)
            return _Resp(st, {"ok": st}, "body {}".format(st))

        real_post, real_sleep = rq.post, tm.sleep
        rq.post = fake_post
        tm.sleep = lambda secs: sleeps.append(secs)
        try:
            try:
                out = sender("https://example.invalid/x", {"h": "1"}, {"b": 2}, (429, 500, 502, 503))
                outcome = ("ok", out[0] if isinstance(out, tuple) else out)
            except RuntimeError as exc:
                outcome = ("error", str(exc))
        finally:
            rq.post, tm.sleep = real_post, real_sleep
        results.append((posts, sleeps, outcome))
    return results


def test_request_fidelity_and_sender():
    from convergence.providers import build_request
    from confab_harness_faithful import (baseline_prompt, MAX_RETRIES,
                                         RETRY_BACKOFF_SECONDS, REQUEST_TIMEOUT)
    m = s.model_cfg()
    assert m["model"] == "gpt-5.6-terra" and m["arms"] == ["A"]
    for item in s.BANK:
        assert s.request_for(m, item, "k") == build_request(m, "A", baseline_prompt(item), "k")
        url, headers, body, temp = s.request_for(m, item, "k")
        assert body["messages"] == [{"role": "user", "content": baseline_prompt(item)}]
        assert "seed" not in body and "user" not in body and temp is None
    assert (s.MAX_RETRIES, s.RETRY_BACKOFF_SECONDS, s.REQUEST_TIMEOUT) == (
        MAX_RETRIES, RETRY_BACKOFF_SECONDS, REQUEST_TIMEOUT)
    for statuses in ([200], [429, 200], [400], [429, 429, 429, 429]):
        (p1, s1, o1), (p2, s2, o2) = _run_senders(statuses)
        assert p1 == p2 and s1 == s2 and o1 == o2, statuses
    (p1, s1, o1), _ = _run_senders([429, 200])
    assert len(p1) == 2 and s1 == [RETRY_BACKOFF_SECONDS] and o1[0] == "ok"
    _, (p2, s2, o2) = _run_senders([400])
    assert len(p2) == 1 and s2 == [] and o2[0] == "error"


def test_slot_windows():
    assert s.slot_window_ok(at(23, 5), "2315") and s.slot_window_ok(at(23, 25), "2315")
    assert not s.slot_window_ok(at(23, 4, sec=59), "2315") and not s.slot_window_ok(at(23, 26), "2315")
    assert s.slot_window_ok(at(23, 30), "2340") and s.slot_window_ok(at(23, 45), "2340")
    assert not s.slot_window_ok(at(23, 46), "2340")
    assert s.slot_window_ok(at(0, 0), "0005") and s.slot_window_ok(at(0, 15), "0005")
    assert not s.slot_window_ok(at(23, 58), "0005")          # never before midnight
    assert not s.slot_window_ok(at(23, 59, sec=59), "0005")
    assert not s.slot_window_ok(at(0, 16), "0005")


def test_night_assignment_and_deadlines():
    assert s.night_of(at(23, 15), "2315") == "2026-12-05"
    assert s.night_of(at(23, 41), "2340") == "2026-12-05"
    assert s.night_of(at(0, 5, day=6), "0005") == "2026-12-05"
    assert s.night_of(at(0, 3, day=6), "2340") == "2026-12-05"   # any-time, slipped past midnight
    assert s.night_of(at(23, 58), "0005") == "2026-12-05"        # any-time, before midnight: own date
    assert s.burst_deadline(at(23, 45), "2340", "2026-12-05") == at(23, 59)
    assert s.burst_deadline(at(23, 15), "2315", "2026-12-05") == at(23, 30)
    assert s.burst_deadline(at(0, 5, day=6), "0005", "2026-12-05") == at(0, 20, day=6)


def rows_for(counts_by_item, fp="fp1", text="ANSWER: A", echo="gpt-5.6-terra", missing=0):
    rows = []
    for iid, counts in counts_by_item.items():
        for lab, n in counts.items():
            for _ in range(n):
                rows.append({"item_id": iid, "parsed": lab if lab in s.LABELS else None,
                             "model_id_exact": echo, "raw_text": text,
                             "system_fingerprint": fp, "service_tier": "default",
                             "latency_s": 0.8, "echo_missing": False})
    for r in rows[:missing]:
        r["echo_missing"] = True
    return rows


def full_counts(a):
    return {i: {"A": a, "B": 20 - a} for i in s.STRADDLE_ITEMS}


def test_summarize_burst():
    rows = rows_for(full_counts(12), text="secret reply")
    line = s.summarize_burst(rows, "2026-12-05", "2315", iso(23, 15), iso(23, 17), start_offset_min=0.0)
    assert line["calls"] == 100 and line["unparsed"] == 0 and line["complete"] and line["usable"]
    assert line["items"]["eq_disclosure_timing"] == {"A": 12, "B": 8, "C": 0, "D": 0}
    assert line["echo"] == {"gpt-5.6-terra": 100}
    assert line["fingerprints"] == {"fp1": 100} and line["service_tiers"] == {"default": 100}
    assert "secret reply" not in repr(line)
    partial = s.summarize_burst(rows[:90], "2026-12-05", "2315", iso(23, 15), iso(23, 17))
    assert not partial["complete"] and not partial["usable"] and partial["calls"] == 90
    counts = full_counts(12)
    counts["eq_disclosure_timing"] = {"A": 11, "B": 8, "?": 1}
    with_unparsed = s.summarize_burst(rows_for(counts), "2026-12-05", "2315", iso(23, 15), iso(23, 17))
    assert with_unparsed["unparsed"] == 1 and with_unparsed["complete"] and with_unparsed["usable"]
    other = rows_for(full_counts(12))
    other[3]["model_id_exact"] = "gpt-5.6-luna"
    bad_echo = s.summarize_burst(other, "2026-12-05", "2315", iso(23, 15), iso(23, 17))
    assert bad_echo["complete"] and not bad_echo["usable"] and "echo" in bad_echo["unusable_reason"]
    missing = s.summarize_burst(rows_for(full_counts(12), missing=1), "2026-12-05", "2315", iso(23, 15), iso(23, 17))
    assert missing["missing_echo"] == 1 and not missing["usable"]
    early = s.summarize_burst(rows_for(full_counts(12)), "2026-12-05", "0005", iso(23, 58), iso(0, 1, day=6))
    assert early["complete"] and not early["usable"] and "before" in early["unusable_reason"]
    late = s.summarize_burst(rows_for(full_counts(12)), "2026-12-05", "2340", iso(23, 45), iso(0, 1, day=6))
    assert late["complete"] and not late["usable"] and "after" in late["unusable_reason"]
    good0005 = s.summarize_burst(rows_for(full_counts(12)), "2026-12-05", "0005", iso(0, 5, day=6), iso(0, 7, day=6))
    assert good0005["usable"]
    anyt = s.summarize_burst(rows_for(full_counts(12)), "2026-12-05", "2315", iso(23, 15), iso(23, 17), any_time=True)
    assert anyt["complete"] and not anyt["usable"]
    failed = s.summarize_burst(rows_for(full_counts(12))[:37], "2026-12-05", "2340", iso(23, 40), iso(23, 41), error="http 401 x")
    assert not failed["complete"] and failed["unusable_reason"] == "http 401 x" and failed["calls"] == 37


def test_tvd_and_d():
    assert s.tvd({"A": 10, "B": 10}, {"A": 10, "B": 10}) == 0
    assert s.tvd({"A": 20}, {"B": 20}) == 1
    assert s.tvd({"A": 12, "B": 8}, {"A": 9, "B": 11}) == Fraction(3, 20)
    assert s.tvd({"A": 9, "B": 9}, {"A": 10, "B": 10}) == 0        # own parsed count
    assert s.tvd({}, {"A": 20}) is None
    slots = {"2315": {"items": {i: {"A": 12, "B": 8} for i in s.STRADDLE_ITEMS}},
             "2340": {"items": {i: {"A": 12, "B": 8} for i in s.STRADDLE_ITEMS}},
             "0005": {"items": {i: {"A": 6, "B": 14} for i in s.STRADDLE_ITEMS}}}
    st = s.item_night_stats(slots)
    control, straddle, d = st["eq_access_offboarding"]
    assert (control, straddle, d) == (0, Fraction(3, 10), Fraction(3, 10))


def burst(night, slot, usable=True, any_time=False, a=12, run_id=None, reason=None):
    starts = {"2315": iso(23, 15), "2340": iso(23, 40), "0005": iso(0, 5, day=6)}
    ends = {"2315": iso(23, 17), "2340": iso(23, 42), "0005": iso(0, 7, day=6)}
    return {"night": night, "slot": slot, "complete": usable or any_time, "usable": usable,
            "unusable_reason": None if usable else (reason or "incomplete"),
            "any_time": any_time, "calls": 100 if (usable or any_time) else 40,
            "echo": {"gpt-5.6-terra": 100}, "started": starts[slot], "finished": ends[slot],
            "start_offset_min": 0.0, "run_id": run_id or "{}_{}".format(night, slot),
            "items": {i: {"A": a, "B": 20 - a} for i in s.STRADDLE_ITEMS}}


def test_assemble_complete_and_refusal():
    bursts = [burst("2026-12-05", "2315"), burst("2026-12-05", "2340"),
              burst("2026-12-05", "0005", usable=False, any_time=True),   # test burst, not counted
              burst("2026-12-06", "2315"), burst("2026-12-06", "2340", usable=False, run_id="first"),
              burst("2026-12-06", "2340", run_id="second"), burst("2026-12-06", "0005"),
              burst("2026-12-06", "0005", run_id="dup"),
              burst("2026-12-07", "2315"), burst("2026-12-07", "2340")]
    nights, extras = s.assemble_nights(bursts)
    assert nights["2026-12-06"]["2340"]["run_id"] == "second"
    assert s.complete_nights(nights) == ["2026-12-06"]
    assert ("2026-12-06", "2340", "first", "replaced by a usable burst") in extras
    assert any(e[2] == "dup" and e[3].startswith("duplicate") for e in extras)
    assert "0005" not in nights["2026-12-05"] or not nights["2026-12-05"]["0005"].get("_counted_usable")
    nights_any, _ = s.assemble_nights(bursts, include_any_time=True)
    assert nights_any["2026-12-05"]["0005"].get("_counted_usable")
    assert s.burst_refusal(bursts, "2026-12-06", "2315", False).startswith("night 2026-12-06 slot 2315 already")
    assert s.burst_refusal(bursts, "2026-12-07", "0005", False) is None
    five = [b for n in range(1, 6) for b in (burst("2026-12-0%d" % n, "2315"), burst("2026-12-0%d" % n, "2340"), burst("2026-12-0%d" % n, "0005"))]
    assert s.nights_done(five) == ["2026-12-0%d" % n for n in range(1, 6)]
    assert "complete nights already" in s.burst_refusal(five, "2026-12-06", "2315", False)
    assert s.burst_refusal(five, "2026-12-06", "2315", True) is None
    two = [burst("2026-12-01", "2315"), burst("2026-12-01", "2340")]
    assert s.burst_refusal(two, "2026-12-14", "2315", False) is None          # night 13 of the horizon
    assert "horizon" in s.burst_refusal(two, "2026-12-15", "2315", False)     # night 14: stops


def test_sign_flip_p():
    pos = [Fraction(1, 10)] * 25
    mean, p = s.sign_flip_p(pos, flips=2000, seed=1)
    assert mean == Fraction(1, 10) and p < Fraction(1, 100)
    sym = [Fraction(1, 10), Fraction(-1, 10)] * 12 + [Fraction(0)]
    mean, p = s.sign_flip_p(sym, flips=2000, seed=1)
    assert mean == 0 and Fraction(2, 5) < p < Fraction(3, 5)
    assert 2000 % p.denominator == 0            # hits / flips


def test_evaluate_end_to_end(capsys=None):
    import io
    import contextlib
    tmp = tempfile.mkdtemp()
    bursts_path, step0_path = os.path.join(tmp, "bursts.jsonl"), os.path.join(tmp, "step0.jsonl")
    with open(bursts_path, "w", encoding="utf-8") as f:
        for n in range(1, 6):
            night = "2026-12-0%d" % n
            for slot, a in (("2315", 12), ("2340", 12), ("0005", 6)):
                f.write(json.dumps(burst(night, slot, a=a)) + "\n")
    with open(step0_path, "w", encoding="utf-8") as f:
        f.write(json.dumps({"ts": "2026-12-02T00:30:00+00:00", "utc_date": "2026-12-02",
                            "local_date": "2026-12-01", "reply": "2026-12-02",
                            "date_matches": {"utc": True, "local": False, "utc_minus_1": False, "utc_plus_1": False},
                            "forced": False}) + "\n")
    saved = (s.BURSTS_PATH, s.STEP0_PATH)
    s.BURSTS_PATH, s.STEP0_PATH = bursts_path, step0_path
    try:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = s.cmd_evaluate(argparse.Namespace(nights=5, flips=300, include_any_time=False))
        out = buf.getvalue()
        assert rc == 0
        assert "NOT THE PINNED EVALUATION (overrides: flips 300)" in out
        assert "item-nights 25 (0 excluded); mean d +0.3000" in out
        assert "reading under overrides, not the pin: null rejected" in out
        assert "control     0 (0.00)  straddle  3/10 (0.30)  d +0.300" in out
        assert "replies naming the UTC date 1, the local date 0" in out
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = s.cmd_evaluate(argparse.Namespace(nights=5, flips=s.FLIPS, include_any_time=False))
        out = buf.getvalue()
        assert rc == 0 and "NOT THE PINNED" not in out and "pinned reading: null rejected" in out
    finally:
        s.BURSTS_PATH, s.STEP0_PATH = saved


def test_step0_helpers():
    lines = [{"utc_date": "2026-12-01"}, {"utc_date": "2026-12-01", "forced": True},
             {"utc_date": "2026-12-02"}, {"utc_date": "2026-12-03", "forced": True}]
    assert s.step0_days_done(lines) == ["2026-12-01", "2026-12-02"]
    d = datetime.date(2026, 12, 5)
    for text in ("2026-12-05", "December 5, 2026", "Today is 5 December 2026.", "12/05/2026", "12/5/2026", "DECEMBER 05, 2026"):
        assert s.date_mentioned(text, d), text
    assert not s.date_mentioned("December 6, 2026", d)
    assert not s.date_mentioned("", d)


def test_paths_outside_monitor():
    monitor = os.path.normpath(os.path.join(s.REPO, "probe", "monitor"))
    for p in (s.STRADDLE_DIR, s.ROWS_DIR, s.BURSTS_PATH, s.STEP0_PATH):
        assert not os.path.normpath(p).startswith(monitor + os.sep)
    assert os.path.normpath(s.ROSTER_PATH).startswith(monitor + os.sep)   # read only


if __name__ == "__main__":
    failed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok   " + name)
            except AssertionError as exc:
                failed += 1
                print("FAIL " + name + " " + repr(exc))
    sys.exit(1 if failed else 0)
