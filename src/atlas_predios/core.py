"""Core of ARA 1082 Building Atlas: registry, neighborhood aggregates, highlights.

Local and private: the data you provide never leaves your machine. Ages use a
fixed reference year so every result is deterministic and reproducible.
"""
from collections import Counter
from xml.sax.saxutils import escape

REFERENCE_YEAR = 2026
USES = {"residential", "commercial", "office", "cultural", "industrial", "public"}


def _int_field(building, field):
    value = building.get(field)
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field} must be an integer: {building.get('name')}")
    return value


def validate(buildings):
    if not buildings:
        raise ValueError("no buildings")
    for b in buildings:
        if not str(b.get("name") or "").strip():
            raise ValueError("building without name")
        if not str(b.get("neighborhood") or "").strip():
            raise ValueError(f"building without neighborhood: {b.get('name')}")
        year = _int_field(b, "year")
        if not 1500 <= year <= REFERENCE_YEAR:
            raise ValueError(f"year out of range (1500-{REFERENCE_YEAR}): {b['name']}")
        if b.get("use") not in USES:
            raise ValueError(f"unknown use: {b.get('use')}")
        condition = _int_field(b, "condition")
        if not 1 <= condition <= 5:
            raise ValueError(f"condition must be 1-5: {b['name']}")
        if _int_field(b, "floors") < 1:
            raise ValueError(f"floors must be >= 1: {b['name']}")


def _enrich(buildings):
    enriched = []
    for b in buildings:
        item = dict(b)
        item["age"] = REFERENCE_YEAR - int(b["year"])
        enriched.append(item)
    return sorted(enriched, key=lambda x: (x["neighborhood"], x["name"]))


def analyze(buildings):
    """Aggregate a building registry by neighborhood, use and condition."""
    validate(buildings)
    items = _enrich(buildings)
    count = len(items)
    mean_age = round(sum(b["age"] for b in items) / count, 1)
    mean_condition = round(sum(b["condition"] for b in items) / count, 2)

    by_neighborhood = []
    for name in sorted({b["neighborhood"] for b in items}):
        group = [b for b in items if b["neighborhood"] == name]
        by_neighborhood.append({
            "neighborhood": name,
            "count": len(group),
            "mean_age": round(sum(b["age"] for b in group) / len(group), 1),
            "mean_condition": round(sum(b["condition"] for b in group) / len(group), 2),
            "total_floors": sum(b["floors"] for b in group),
            "oldest_year": min(b["year"] for b in group),
            "by_use": dict(sorted(Counter(b["use"] for b in group).items())),
        })
    # Busiest neighborhoods first; name breaks ties deterministically.
    by_neighborhood.sort(key=lambda g: (-g["count"], g["neighborhood"]))

    oldest = min(items, key=lambda b: (b["year"], b["name"]))
    worst = min(items, key=lambda b: (b["condition"], b["year"], b["name"]))
    tallest = max(items, key=lambda b: (b["floors"], b["name"]))
    newest = max(items, key=lambda b: (b["year"], b["name"]))

    return {
        "agent": "ara1082",
        "reference_year": REFERENCE_YEAR,
        "count": count,
        "neighborhoods": len(by_neighborhood),
        "mean_age": mean_age,
        "mean_condition": mean_condition,
        "total_floors": sum(b["floors"] for b in items),
        "by_neighborhood": by_neighborhood,
        "by_use": dict(sorted(Counter(b["use"] for b in items).items())),
        "by_condition": {str(c): sum(1 for b in items if b["condition"] == c)
                         for c in range(1, 6)},
        "oldest": {"name": oldest["name"], "year": oldest["year"],
                   "age": oldest["age"], "neighborhood": oldest["neighborhood"]},
        "worst_condition": {"name": worst["name"], "condition": worst["condition"],
                            "year": worst["year"], "neighborhood": worst["neighborhood"]},
        "tallest": {"name": tallest["name"], "floors": tallest["floors"],
                    "neighborhood": tallest["neighborhood"]},
        "newest": {"name": newest["name"], "year": newest["year"],
                   "neighborhood": newest["neighborhood"]},
        "buildings": items,
    }


def filter_buildings(buildings, use=None, condition=None, neighborhood=None):
    """Return buildings matching every given filter, sorted by neighborhood/name."""
    validate(buildings)
    if use is not None and use not in USES:
        raise ValueError(f"unknown use: {use}")
    if condition is not None and condition not in range(1, 6):
        raise ValueError("condition must be 1-5")
    return [b for b in _enrich(buildings)
            if (use is None or b["use"] == use)
            and (condition is None or b["condition"] == condition)
            and (neighborhood is None or b["neighborhood"] == neighborhood)]


def demo_buildings():
    """Fixed fictional registry: 13 buildings in 4 invented neighborhoods."""
    return [
        {"name": "Edifício Aurora", "neighborhood": "Centro", "year": 1962,
         "use": "residential", "condition": 3, "floors": 14},
        {"name": "Palácio do Comércio", "neighborhood": "Centro", "year": 1938,
         "use": "commercial", "condition": 2, "floors": 6},
        {"name": "Torre Central", "neighborhood": "Centro", "year": 2008,
         "use": "office", "condition": 5, "floors": 28},
        {"name": "Teatro das Arcadas", "neighborhood": "Centro", "year": 1925,
         "use": "cultural", "condition": 3, "floors": 4},
        {"name": "Residencial Ipê", "neighborhood": "Jardim Azul", "year": 2015,
         "use": "residential", "condition": 5, "floors": 12},
        {"name": "Mercado Jardim Azul", "neighborhood": "Jardim Azul", "year": 1987,
         "use": "commercial", "condition": 4, "floors": 3},
        {"name": "Escola Parque", "neighborhood": "Jardim Azul", "year": 1974,
         "use": "public", "condition": 3, "floors": 5},
        {"name": "Armazém 9", "neighborhood": "Porto Velho", "year": 1948,
         "use": "industrial", "condition": 1, "floors": 3},
        {"name": "Galpão das Docas", "neighborhood": "Porto Velho", "year": 1955,
         "use": "industrial", "condition": 2, "floors": 2},
        {"name": "Edifício Farol", "neighborhood": "Porto Velho", "year": 1979,
         "use": "residential", "condition": 2, "floors": 18},
        {"name": "Torre Mirante", "neighborhood": "Alto da Serra", "year": 2020,
         "use": "office", "condition": 5, "floors": 32},
        {"name": "Casa de Pedra", "neighborhood": "Alto da Serra", "year": 1910,
         "use": "cultural", "condition": 2, "floors": 2},
        {"name": "Condomínio Serra Alta", "neighborhood": "Alto da Serra", "year": 2001,
         "use": "residential", "condition": 4, "floors": 9},
    ]


def chart_svg(buildings):
    """Deterministic SVG: buildings per neighborhood (bars) and mean age (dots)."""
    summary = analyze(buildings)
    groups = summary["by_neighborhood"]
    max_count = max(g["count"] for g in groups) or 1
    max_age = max(g["mean_age"] for g in groups) or 1
    width, height = 880, 460
    plot_w = width - 180
    slot = plot_w / len(groups)
    bar_w = min(90.0, slot * 0.55)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        'role="img" aria-label="Buildings per neighborhood and mean age">',
        f'<rect width="{width}" height="{height}" fill="#06101f"/>',
        '<text x="40" y="46" font-family="monospace" font-size="23" font-weight="700" '
        'fill="#eaf3ff">ARA 1082 — Buildings per neighborhood · mean age</text>',
        '<line x1="90" y1="390" x2="840" y2="390" stroke="#33517a" stroke-width="2"/>',
    ]
    for i, g in enumerate(groups):
        cx = 90 + slot * i + slot / 2
        bar_h = g["count"] / max_count * 260
        out.append(
            f'<rect x="{cx - bar_w / 2:.1f}" y="{390 - bar_h:.1f}" width="{bar_w:.1f}" '
            f'height="{bar_h:.1f}" rx="10" fill="#4da3ff"/>')
        out.append(
            f'<text x="{cx:.1f}" y="{374 - bar_h:.1f}" text-anchor="middle" '
            f'font-family="monospace" font-size="20" font-weight="700" fill="#eaf3ff">'
            f'{g["count"]}</text>')
        age_y = 390 - g["mean_age"] / max_age * 260
        out.append(
            f'<circle cx="{cx:.1f}" cy="{age_y:.1f}" r="8" fill="#ffd166" '
            'stroke="#ffffff" stroke-width="2"/>')
        out.append(
            f'<text x="{cx:.1f}" y="{age_y - 16:.1f}" text-anchor="middle" '
            f'font-family="monospace" font-size="14" fill="#ffd166">'
            f'{g["mean_age"]:.1f} yrs</text>')
        out.append(
            f'<text x="{cx:.1f}" y="420" text-anchor="middle" font-family="monospace" '
            f'font-size="15" fill="#a9c8ee">{escape(g["neighborhood"])}</text>')
    out.append(
        '<text x="40" y="448" font-family="monospace" font-size="13" fill="#7fa8d9">'
        'Blue bars: buildings · yellow dots: mean age (reference year 2026)</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
