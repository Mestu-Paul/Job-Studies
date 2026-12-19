#!/usr/bin/env python3
"""Estimate study time from Claude Code chat history and write Study-Plan/05-Study-Time-Log.md.

How the estimate works (rough, not exact):
- Every message the user typed to Claude in this repo is one "activity" time.
- Messages less than GAP_MIN minutes apart belong to the same study session.
- A session lasts from its first message to its last message, plus
  EXTRA_MIN minutes for reading after the last answer.
- Time spent reading without asking Claude anything is not seen, so the real
  number is usually a bit higher.

Run: python3 tools/study_time.py
"""
import glob, json, os
from collections import defaultdict
from datetime import datetime, timedelta, timezone, date

GAP_MIN = 45      # a longer silence than this ends a session
EXTRA_MIN = 15    # reading time added after the last message of a session
TZ = timezone(timedelta(hours=6))   # Bangladesh time
PLAN_START = date(2026, 12, 13)     # Sunday, week 1 of the 12-week plan
WEEK_TARGET_H = 29

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_DIR = os.path.expanduser(
    "~/.claude/projects/" + REPO.replace("/", "-").replace(" ", "-"))
OUT = os.path.join(REPO, "Study-Plan", "05-Study-Time-Log.md")
# Claude Code deletes chat history after 30 days, so the message times are also
# kept here (times only, no message text) and merged on every run.
DATA = os.path.join(REPO, "Study-Plan", "study-time-data.json")


def typed_by_user(d):
    if d.get("type") != "user" or d.get("isMeta") or d.get("isCompactSummary") or d.get("isSidechain"):
        return False
    c = d.get("message", {}).get("content")
    if isinstance(c, str):
        text = c
    elif isinstance(c, list):
        if any(b.get("type") == "tool_result" for b in c):
            return False
        text = " ".join(b.get("text", "") for b in c if b.get("type") == "text")
    else:
        return False
    text = text.strip()
    return bool(text) and not text.startswith(("<command-", "<local-command", "<system-reminder"))


def load_times():
    times = set()
    for f in glob.glob(os.path.join(PROJECT_DIR, "*.jsonl")):
        with open(f, encoding="utf-8") as fh:
            for line in fh:
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if typed_by_user(d) and d.get("timestamp"):
                    t = datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00"))
                    times.add(t.astimezone(TZ).replace(microsecond=0))
    if os.path.exists(DATA):
        with open(DATA, encoding="utf-8") as fh:
            times |= {datetime.fromisoformat(x) for x in json.load(fh)}
    times = sorted(times)
    with open(DATA, "w", encoding="utf-8") as fh:
        json.dump([t.isoformat() for t in times], fh, indent=0)
        fh.write("\n")
    return times


def sessions(times):
    out = []
    for t in times:
        if out and t - out[-1][1] <= timedelta(minutes=GAP_MIN):
            out[-1][1] = t
        else:
            out.append([t, t])
    return [(s, e + timedelta(minutes=EXTRA_MIN)) for s, e in out]


def hm(minutes):
    return f"{int(minutes) // 60}h {int(minutes) % 60:02d}m"


def main():
    if not os.path.isdir(PROJECT_DIR):
        print(f"No chat history folder at {PROJECT_DIR}; using saved data only")
    sess = sessions(load_times())
    per_day = defaultdict(float)
    for s, e in sess:
        per_day[s.date()] += (e - s).total_seconds() / 60   # a session counts on the day it started

    lines = [
        "# Study Time Log",
        "",
        "Estimated automatically by `tools/study_time.py` from the times of the messages sent to Claude in this repo. "
        f"Messages less than {GAP_MIN} minutes apart count as one session, and {EXTRA_MIN} minutes of reading are added "
        "after the last message of each session. Reading without asking Claude anything is not counted, so the real time "
        "is usually a bit higher. Times are Bangladesh time.",
        "",
        "## By week",
        "",
        f"| Plan week | Dates | Estimated time | Target |",
        "|---|---|---|---|",
    ]
    weeks = defaultdict(float)
    for d, m in per_day.items():
        weeks[(d - PLAN_START).days // 7 + 1] += m
    for w in sorted(weeks):
        ws = PLAN_START + timedelta(days=7 * (w - 1))
        we = ws + timedelta(days=6)
        label = str(w) if w >= 1 else "before plan"
        lines.append(f"| {label} | {ws:%d %b} – {we:%d %b %Y} | {hm(weeks[w])} | {WEEK_TARGET_H}h |")

    lines += ["", "## By day", "", "| Date | Day | Sessions | Estimated time |", "|---|---|---|---|"]
    for d in sorted(per_day, reverse=True):
        day_sess = [f"{s:%H:%M}–{e:%H:%M}" for s, e in sess if s.date() == d]
        lines.append(f"| {d:%d %b %Y} | {d:%a} | {', '.join(day_sess)} | {hm(per_day[d])} |")
    lines.append(f"\n**Total:** {hm(sum(per_day.values()))}\n")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"Wrote {OUT}: {len(sess)} sessions, total {hm(sum(per_day.values()))}")


if __name__ == "__main__":
    main()
