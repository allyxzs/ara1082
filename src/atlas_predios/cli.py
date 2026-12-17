import argparse
import json
import sys

from .core import analyze, chart_svg, demo_buildings
from .server import serve

TEXT = {
    "en": {
        "title": "ARA 1082 — Building Atlas (demo, reference year 2026)",
        "summary": "{count} buildings · {neighborhoods} neighborhoods · mean age "
                   "{mean_age} yrs · mean condition {mean_condition}/5 · "
                   "{total_floors} floors",
        "oldest": "Oldest: {name} ({year}, {age} yrs, {neighborhood})",
        "worst": "Worst condition: {name} ({condition}/5, {year}, {neighborhood})",
        "tallest": "Tallest: {name} ({floors} floors, {neighborhood})",
        "usage": "usage: ara1082 atlas exemplo/predios.json",
    },
    "pt": {
        "title": "ARA 1082 — Atlas de Prédios (demo, ano de referência 2026)",
        "summary": "{count} prédios · {neighborhoods} bairros · idade média "
                   "{mean_age} anos · estado médio {mean_condition}/5 · "
                   "{total_floors} andares",
        "oldest": "Mais antigo: {name} ({year}, {age} anos, {neighborhood})",
        "worst": "Pior estado: {name} ({condition}/5, {year}, {neighborhood})",
        "tallest": "Mais alto: {name} ({floors} andares, {neighborhood})",
        "usage": "uso: ara1082 atlas exemplo/predios.json",
    },
    "es": {
        "title": "ARA 1082 — Atlas de Edificios (demo, año de referencia 2026)",
        "summary": "{count} edificios · {neighborhoods} barrios · edad media "
                   "{mean_age} años · estado medio {mean_condition}/5 · "
                   "{total_floors} plantas",
        "oldest": "Más antiguo: {name} ({year}, {age} años, {neighborhood})",
        "worst": "Peor estado: {name} ({condition}/5, {year}, {neighborhood})",
        "tallest": "Más alto: {name} ({floors} plantas, {neighborhood})",
        "usage": "uso: ara1082 atlas ejemplo/predios.json",
    },
}


def show(summary, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    for b in summary["buildings"]:
        print(f"- {b['name']:<24} {b['neighborhood']:<14} {b['year']}  "
              f"{b['use']:<12} {b['condition']}/5  {b['floors']:>2} floors  "
              f"age {b['age']}")
    print(t["summary"].format(**summary))
    print(t["oldest"].format(**summary["oldest"]))
    print(t["worst"].format(**summary["worst_condition"]))
    print(t["tallest"].format(**summary["tallest"]))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1082 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1082")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "atlas", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_buildings()), a.lang)
        return 0
    if a.cmd == "atlas":
        if not a.arg:
            print(TEXT[a.lang]["usage"], file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        buildings = data.get("buildings") or data.get("predios") or []
        show(analyze(buildings), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_buildings()))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
