import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from atlas_predios.core import (analyze, chart_svg, demo_buildings,
                               filter_buildings)
from atlas_predios.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

# Every UI string key; each must exist exactly once per language (en/pt/es).
I18N_KEYS = [
    "title", "subtitle", "map", "maphint", "filterUse", "filterCondition",
    "all", "indicators", "buildings", "neighborhoods", "meanAge",
    "meanCondition", "highlights", "oldest", "worst", "tallest", "byUse",
    "years", "floors", "condition", "built", "age", "showing", "try",
    "tryhint", "analyze", "limits", "residential", "commercial", "office",
    "cultural", "industrial", "public", "c1", "c2", "c3", "c4", "c5",
    "ok", "err",
]


class TestBuildingAtlas(unittest.TestCase):
    def test_demo_totals(self):
        s = analyze(demo_buildings())
        self.assertEqual(s["count"], 13)
        self.assertEqual(s["neighborhoods"], 4)
        self.assertEqual(s["reference_year"], 2026)
        self.assertEqual(s["mean_age"], 55.1)
        self.assertEqual(s["mean_condition"], 3.15)
        self.assertEqual(s["total_floors"], 138)

    def test_neighborhood_aggregates(self):
        s = analyze(demo_buildings())
        groups = {g["neighborhood"]: g for g in s["by_neighborhood"]}
        self.assertEqual(groups["Centro"]["count"], 4)
        self.assertEqual(groups["Centro"]["mean_age"], 67.8)
        self.assertEqual(groups["Centro"]["total_floors"], 52)
        self.assertEqual(groups["Porto Velho"]["mean_condition"], 1.67)
        self.assertEqual(groups["Jardim Azul"]["mean_age"], 34.0)
        # Busiest neighborhood first.
        self.assertEqual(s["by_neighborhood"][0]["neighborhood"], "Centro")

    def test_distributions(self):
        s = analyze(demo_buildings())
        self.assertEqual(s["by_use"]["residential"], 4)
        self.assertEqual(s["by_use"]["industrial"], 2)
        self.assertEqual(s["by_condition"],
                         {"1": 1, "2": 4, "3": 3, "4": 2, "5": 3})
        self.assertEqual(sum(s["by_use"].values()), 13)
        self.assertEqual(sum(s["by_condition"].values()), 13)

    def test_highlights_and_age(self):
        s = analyze(demo_buildings())
        self.assertEqual(s["oldest"]["name"], "Casa de Pedra")
        self.assertEqual(s["oldest"]["age"], 116)
        self.assertEqual(s["worst_condition"]["name"], "Armazém 9")
        self.assertEqual(s["worst_condition"]["condition"], 1)
        self.assertEqual(s["tallest"]["name"], "Torre Mirante")
        self.assertEqual(s["tallest"]["floors"], 32)
        aurora = [b for b in s["buildings"] if b["name"] == "Edifício Aurora"][0]
        self.assertEqual(aurora["age"], 64)

    def test_filters(self):
        demo = demo_buildings()
        self.assertEqual(len(filter_buildings(demo, use="residential")), 4)
        self.assertEqual(len(filter_buildings(demo, condition=5)), 3)
        self.assertEqual(len(filter_buildings(demo, neighborhood="Centro")), 4)
        combo = filter_buildings(demo, use="industrial", condition=1)
        self.assertEqual([b["name"] for b in combo], ["Armazém 9"])
        self.assertEqual(filter_buildings(demo, use="public", condition=5), [])

    def test_errors(self):
        demo = demo_buildings()
        with self.assertRaises(ValueError):
            analyze([])
        for patch in ({"use": "castle"}, {"condition": 0}, {"condition": 6},
                      {"year": 2027}, {"year": 1400}, {"floors": 0},
                      {"neighborhood": ""}, {"name": ""}, {"condition": "3"}):
            with self.assertRaises(ValueError, msg=str(patch)):
                analyze([dict(demo[0], **patch)])
        with self.assertRaises(ValueError):
            filter_buildings(demo, use="castle")
        with self.assertRaises(ValueError):
            filter_buildings(demo, condition=9)

    def test_chart_deterministic(self):
        svg = chart_svg(demo_buildings())
        self.assertEqual(svg, chart_svg(demo_buildings()))
        for needle in ("Centro", "Porto Velho", "#4da3ff", "mean age"):
            self.assertIn(needle, svg)

    def test_trilingual_page(self):
        for needle in ("en:{", "pt:{", "es:{", "localStorage", "ara1082-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       '||"en"', "#4da3ff"):
            self.assertIn(needle, PAGE)
        for key in I18N_KEYS:
            hits = len(re.findall(r'(?<![A-Za-z])' + key + r':["\']', PAGE))
            self.assertEqual(hits, 3, f"key {key} should exist in en/pt/es")

    def test_readmes_trilingual_and_linked(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "127.0.0.1:10820"):
                self.assertIn(link, txt, f"{f} missing {link}")

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/predios.json"),
                  encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(analyze(data["buildings"])["count"], 13)

    def test_server_binds_localhost_only(self):
        with open(os.path.join(ROOT, "src/atlas_predios/server.py"),
                  encoding="utf-8") as fh:
            src = fh.read()
        self.assertIn('"127.0.0.1", 10820', src)
        self.assertIn('"agente": "ara1082"', src)
        self.assertIn('"/api/atlas"', src)


if __name__ == "__main__":
    unittest.main()
