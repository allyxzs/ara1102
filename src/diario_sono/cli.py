import argparse, json, sys
from .core import analyze, chart_svg, demo_entries
from .server import serve

TEXT = {
    "en": {"title": "ARA 1102 — Healthy Sleep Diary (demo, 2026-12-17)",
           "nights": "nights", "avg": "avg", "regularity": "regularity",
           "trend": "trend", "below": "below goal", "quality": "avg quality",
           "symptoms": "symptoms", "min": "min"},
    "pt": {"title": "ARA 1102 — Diário de Sono Saudável (demo, 2026-12-17)",
           "nights": "noites", "avg": "média", "regularity": "regularidade",
           "trend": "tendência", "below": "abaixo da meta", "quality": "qualidade média",
           "symptoms": "sintomas", "min": "min"},
    "es": {"title": "ARA 1102 — Diario de Sueño Saludable (demo, 2026-12-17)",
           "nights": "noches", "avg": "media", "regularity": "regularidad",
           "trend": "tendencia", "below": "bajo la meta", "quality": "calidad media",
           "symptoms": "síntomas", "min": "min"},
}


def show(summary, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    for n in summary["nights"]:
        mark = "!" if n["below_goal"] else " "
        sym = ", ".join(n["symptoms"])
        print(f"- {n['date']}  {n['bedtime']}->{n['wake']}  {n['duration_h']:>5g} h  "
              f"q{n['quality']}{mark} {sym}")
    print(f"{summary['count']} {t['nights']} · {t['avg']} {summary['avg_duration_h']} h · "
          f"{t['regularity']} {summary['regularity_score']}/100 · "
          f"{t['trend']} {summary['trend_min']:+g} {t['min']} · "
          f"{summary['below_goal_count']} {t['below']} ({summary['goal_hours']:g} h) · "
          f"{t['quality']} {summary['avg_quality']}/5")
    if summary["symptoms"]:
        print(t["symptoms"] + ": " + ", ".join(
            f"{s['symptom']} ×{s['nights']}" for s in summary["symptoms"]))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1102 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1102")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "diario", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--goal", type=float, default=8.0,
                    help="personal sleep goal in hours (default 8)")
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_entries(), a.goal), a.lang)
        return 0
    if a.cmd == "diario":
        if not a.arg:
            print("usage: ara1102 diario exemplo/noites.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["entries"], data.get("goal_hours", a.goal)), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_entries(), a.goal))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
