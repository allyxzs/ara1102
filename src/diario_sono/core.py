"""Core of ARA 1102 Healthy Sleep Diary.

A personal, local sleep diary: it records nights (date, bedtime, wake time,
self-rated quality, symptoms/notes as personal records) and computes sleep
duration, averages, regularity, trend/evolution, nights below a personal
goal and a symptom summary. It does not diagnose anything and does not
replace a health professional.
"""
import math
from collections import Counter
from datetime import date

MAX_DURATION_MIN = 18 * 60  # sanity bound for one recorded night


def parse_time(value):
    """'HH:MM' -> minutes since midnight (int)."""
    if not isinstance(value, str):
        raise ValueError(f"bad time: {value!r}")
    parts = value.strip().split(":")
    if len(parts) != 2:
        raise ValueError(f"bad time: {value!r}")
    try:
        h, m = int(parts[0]), int(parts[1])
    except ValueError:
        raise ValueError(f"bad time: {value!r}")
    if not (0 <= h <= 23 and 0 <= m <= 59):
        raise ValueError(f"bad time: {value!r}")
    return h * 60 + m


def duration_minutes(bedtime, wake):
    """Minutes between bedtime and wake time, crossing midnight if needed."""
    start, end = parse_time(bedtime), parse_time(wake)
    if start == end:
        raise ValueError("bedtime and wake time are identical")
    dur = end - start
    if dur < 0:
        dur += 24 * 60
    if dur > MAX_DURATION_MIN:
        raise ValueError(f"implausible sleep duration: {dur} min")
    return dur


def _anchored(minutes):
    """Minutes since 18:00, so 23:50 and 00:10 stay close for regularity."""
    return (minutes - 18 * 60) % (24 * 60)


def _stdev(values):
    if len(values) < 2:
        return 0.0
    mean = sum(values) / len(values)
    return math.sqrt(sum((v - mean) ** 2 for v in values) / len(values))


def validate(entries):
    if not entries:
        raise ValueError("no nights recorded")
    seen = set()
    for e in entries:
        try:
            d = date.fromisoformat(str(e["date"]))
        except (KeyError, ValueError):
            raise ValueError(f"bad date: {e.get('date')!r}")
        if d.isoformat() in seen:
            raise ValueError(f"duplicate date: {d.isoformat()}")
        seen.add(d.isoformat())
        duration_minutes(e.get("bedtime"), e.get("wake"))  # validates times
        q = e.get("quality")
        if not isinstance(q, int) or isinstance(q, bool) or not 1 <= q <= 5:
            raise ValueError(f"quality must be an integer 1-5: {q!r}")
        symptoms = e.get("symptoms", [])
        if not isinstance(symptoms, list) or not all(
                isinstance(s, str) and s.strip() for s in symptoms):
            raise ValueError("symptoms must be a list of non-empty strings")
        if "notes" in e and not isinstance(e["notes"], str):
            raise ValueError("notes must be a string")


def analyze(entries, goal_hours=8.0):
    """Summarize a sleep diary. goal_hours is the user's personal goal."""
    validate(entries)
    if not (0 < float(goal_hours) <= 16):
        raise ValueError(f"bad goal_hours: {goal_hours!r}")
    goal_min = round(float(goal_hours) * 60)
    nights = []
    for e in sorted(entries, key=lambda x: str(x["date"])):
        dur = duration_minutes(e["bedtime"], e["wake"])
        nights.append({
            "date": str(e["date"]), "bedtime": e["bedtime"], "wake": e["wake"],
            "quality": e["quality"],
            "symptoms": [s.strip() for s in e.get("symptoms", [])],
            "notes": e.get("notes", ""),
            "duration_min": dur, "duration_h": round(dur / 60, 2),
            "below_goal": dur < goal_min,
        })
    durations = [n["duration_min"] for n in nights]
    avg_min = round(sum(durations) / len(durations), 1)
    ordered = sorted(durations)
    mid = len(ordered) // 2
    median_min = ordered[mid] if len(ordered) % 2 else (ordered[mid - 1] + ordered[mid]) / 2
    # regularity: spread of bed/wake times (anchored at 18:00 / midnight)
    bed_sd = _stdev([_anchored(parse_time(n["bedtime"])) for n in nights])
    wake_sd = _stdev([parse_time(n["wake"]) for n in nights])
    regularity = max(0, round(100 - (bed_sd + wake_sd) / 2))
    # trend/evolution: second half vs first half
    half = len(nights) // 2
    if half:
        first = durations[:half]
        second = durations[len(durations) - half:]
        trend_min = round(sum(second) / len(second) - sum(first) / len(first), 1)
        q_first = [n["quality"] for n in nights[:half]]
        q_second = [n["quality"] for n in nights[len(nights) - half:]]
        quality_trend = round(sum(q_second) / len(q_second) - sum(q_first) / len(q_first), 2)
    else:
        trend_min, quality_trend = 0.0, 0.0
    direction = "up" if trend_min >= 10 else "down" if trend_min <= -10 else "stable"
    below = [n["date"] for n in nights if n["below_goal"]]
    streak = 0
    for n in reversed(nights):
        if n["below_goal"]:
            break
        streak += 1
    counts = Counter(s for n in nights for s in n["symptoms"])
    symptoms = [{"symptom": s, "nights": c,
                 "pct": round(100 * c / len(nights), 1)}
                for s, c in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))]
    best = max(nights, key=lambda n: (n["quality"], n["duration_min"]))
    worst = min(nights, key=lambda n: (n["quality"], n["duration_min"]))
    return {
        "agent": "ara1102", "date": "2026-12-17", "count": len(nights),
        "goal_hours": float(goal_hours), "goal_min": goal_min,
        "avg_duration_min": avg_min, "avg_duration_h": round(avg_min / 60, 2),
        "median_duration_min": median_min,
        "min_duration_min": min(durations), "max_duration_min": max(durations),
        "avg_quality": round(sum(n["quality"] for n in nights) / len(nights), 2),
        "regularity_score": regularity,
        "bedtime_spread_min": round(bed_sd, 1), "wake_spread_min": round(wake_sd, 1),
        "trend_min": trend_min, "trend_direction": direction,
        "quality_trend": quality_trend,
        "below_goal_count": len(below), "below_goal_dates": below,
        "goal_met_pct": round(100 * (len(nights) - len(below)) / len(nights), 1),
        "goal_streak": streak,
        "symptoms": symptoms,
        "best_night": {"date": best["date"], "quality": best["quality"],
                       "duration_min": best["duration_min"]},
        "worst_night": {"date": worst["date"], "quality": worst["quality"],
                        "duration_min": worst["duration_min"]},
        "nights": nights,
    }


def demo_entries():
    """Deterministic fictional diary: two weeks of gradually earlier nights."""
    rows = [
        ("2026-12-03", "00:40", "06:20", 2, ["woke at night", "morning headache"], "Late screen time."),
        ("2026-12-04", "00:25", "06:30", 2, ["woke at night"], ""),
        ("2026-12-05", "00:10", "06:35", 3, ["dry mouth"], ""),
        ("2026-12-06", "23:55", "06:40", 3, [], "Read before bed."),
        ("2026-12-07", "23:50", "06:45", 3, ["snoring"], ""),
        ("2026-12-08", "23:40", "06:50", 4, [], ""),
        ("2026-12-09", "23:35", "06:55", 4, ["woke at night"], ""),
        ("2026-12-10", "23:30", "07:00", 4, [], "No coffee after 16:00."),
        ("2026-12-11", "23:25", "07:00", 4, ["dry mouth"], ""),
        ("2026-12-12", "23:20", "07:05", 5, [], ""),
        ("2026-12-13", "23:15", "07:10", 5, [], "Woke up before the alarm."),
        ("2026-12-14", "23:10", "07:10", 5, ["snoring"], ""),
        ("2026-12-15", "23:05", "07:15", 5, [], ""),
        ("2026-12-16", "23:00", "07:20", 5, [], "Best morning in weeks."),
    ]
    return [{"date": d, "bedtime": b, "wake": w, "quality": q,
             "symptoms": s, "notes": n} for d, b, w, q, s, n in rows]


def chart_svg(entries, goal_hours=8.0):
    """Deterministic bar chart: sleep duration per night vs personal goal."""
    s = analyze(entries, goal_hours)
    nights = s["nights"]
    top, bottom, left, right = 90, 390, 70, 840
    max_min = max(max(n["duration_min"] for n in nights), s["goal_min"]) * 1.15
    slot = (right - left) / len(nights)
    bar_w = min(38.0, slot * 0.62)

    def y(minutes):
        return bottom - minutes / max_min * (bottom - top)

    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" '
           'aria-label="Sleep duration per night">',
           '<rect width="880" height="460" fill="#04222b"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" '
           'fill="#e6fff6">ARA 1102 — Sleep duration per night (goal '
           f'{s["goal_hours"]:g} h)</text>']
    for i, n in enumerate(nights):
        cx = left + slot * i + slot / 2
        color = "#fbbf24" if n["below_goal"] else "#34d399"
        out.append(f'<rect x="{cx - bar_w / 2:.1f}" y="{y(n["duration_min"]):.1f}" '
                   f'width="{bar_w:.1f}" height="{bottom - y(n["duration_min"]):.1f}" '
                   f'rx="6" fill="{color}"/>')
        out.append(f'<text x="{cx:.1f}" y="{y(n["duration_min"]) - 8:.1f}" text-anchor="middle" '
                   f'font-family="monospace" font-size="12" fill="#a7f3d0">{n["duration_h"]:g}h</text>')
        out.append(f'<text x="{cx:.1f}" y="416" text-anchor="middle" font-family="monospace" '
                   f'font-size="12" fill="#99d8cf">{n["date"][5:]}</text>')
    gy = y(s["goal_min"])
    out.append(f'<line x1="{left}" y1="{gy:.1f}" x2="{right}" y2="{gy:.1f}" '
               'stroke="#5eead4" stroke-width="2" stroke-dasharray="8 6"/>')
    out.append(f'<text x="{right}" y="{gy - 10:.1f}" text-anchor="end" font-family="monospace" '
               f'font-size="13" fill="#5eead4">goal {s["goal_hours"]:g} h</text>')
    out.append(f'<line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" '
               'stroke="#155e6b" stroke-width="2"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
