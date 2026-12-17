import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from diario_sono.core import analyze, chart_svg, demo_entries, duration_minutes
from diario_sono.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


def entry(date, bed, wake, q=4, symptoms=None):
    return {"date": date, "bedtime": bed, "wake": wake, "quality": q,
            "symptoms": symptoms or [], "notes": ""}


class TestDiario(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_entries())
        self.assertEqual(s["count"], 14)
        self.assertEqual(s["avg_duration_h"], 7.26)
        self.assertEqual(s["regularity_score"], 77)
        self.assertEqual(s["trend_min"], 76.4)
        self.assertEqual(s["trend_direction"], "up")
        self.assertEqual(s["below_goal_count"], 11)
        self.assertEqual(s["avg_quality"], 3.86)
        self.assertEqual(s["goal_streak"], 3)
        self.assertEqual(s["best_night"]["date"], "2026-12-16")
        self.assertEqual(s["worst_night"]["date"], "2026-12-03")

    def test_duration_crosses_midnight(self):
        self.assertEqual(duration_minutes("23:00", "07:20"), 500)
        self.assertEqual(duration_minutes("00:40", "06:20"), 340)
        self.assertEqual(duration_minutes("22:00", "22:30"), 30)

    def test_symptoms_summary(self):
        s = analyze(demo_entries())
        self.assertEqual(s["symptoms"][0],
                         {"symptom": "woke at night", "nights": 3, "pct": 21.4})
        names = [x["symptom"] for x in s["symptoms"]]
        self.assertEqual(names, ["woke at night", "dry mouth", "snoring",
                                 "morning headache"])

    def test_custom_goal_and_regular_schedule(self):
        entries = [entry(f"2026-12-{d:02d}", "23:00", "07:00", 5)
                   for d in range(1, 8)]
        s = analyze(entries, goal_hours=7.5)
        self.assertEqual(s["below_goal_count"], 0)
        self.assertEqual(s["goal_met_pct"], 100.0)
        self.assertEqual(s["regularity_score"], 100)
        self.assertEqual(s["trend_direction"], "stable")
        self.assertEqual(s["median_duration_min"], 480)

    def test_declining_trend(self):
        entries = [entry("2026-12-01", "22:00", "07:00"),
                   entry("2026-12-02", "22:00", "07:00"),
                   entry("2026-12-03", "01:00", "06:00"),
                   entry("2026-12-04", "01:00", "06:00")]
        s = analyze(entries)
        self.assertEqual(s["trend_min"], -240.0)
        self.assertEqual(s["trend_direction"], "down")

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze([])
        with self.assertRaises(ValueError):  # identical times
            analyze([entry("2026-12-01", "23:00", "23:00")])
        with self.assertRaises(ValueError):  # bad quality
            analyze([entry("2026-12-01", "23:00", "07:00", q=9)])
        with self.assertRaises(ValueError):  # duplicate date
            analyze([entry("2026-12-01", "23:00", "07:00"),
                     entry("2026-12-01", "22:00", "06:00")])
        with self.assertRaises(ValueError):  # bad time
            analyze([entry("2026-12-01", "25:00", "07:00")])
        with self.assertRaises(ValueError):  # bad date
            analyze([entry("01/12/2026", "23:00", "07:00")])
        with self.assertRaises(ValueError):  # bad goal
            analyze(demo_entries(), goal_hours=0)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_entries()), chart_svg(demo_entries()))
        svg = chart_svg(demo_entries())
        self.assertIn("goal 8 h", svg)
        self.assertIn("12-16", svg)

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1102-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       'document.documentElement.lang']:
            self.assertIn(needle, PAGE)
        # same i18n key set in the three dictionaries
        dicts = {}
        for lang in ("en", "pt", "es"):
            m = re.search(lang + r":\{(.+?)\}(?:,|\};)", PAGE, re.S)
            self.assertIsNotNone(m, lang)
            dicts[lang] = set(re.findall(r'(?<![A-Za-z])([a-z]+):"', m.group(1)))
        self.assertEqual(dicts["en"], dicts["pt"])
        self.assertEqual(dicts["en"], dicts["es"])
        self.assertGreaterEqual(len(dicts["en"]), 30)
        # honest health limits present in all three languages
        for phrase in ["does not replace a health professional",
                       "não substitui um profissional de saúde",
                       "no sustituye a un profesional de la salud"]:
            self.assertIn(phrase, PAGE)

    def test_readmes(self):
        limits = {"README.md": "does **not** replace a health professional",
                  "README.pt-BR.md": "não substitui um profissional de saúde",
                  "README.es.md": "no sustituye a un profesional de la salud"}
        for f, phrase in limits.items():
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "assets/logo.svg"]:
                self.assertIn(link, txt, f)
            self.assertIn(phrase, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/noites.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        s = analyze(data["entries"], data["goal_hours"])
        self.assertEqual(s["count"], 14)
        self.assertEqual(s["avg_duration_h"], 7.26)


if __name__ == "__main__":
    unittest.main()
