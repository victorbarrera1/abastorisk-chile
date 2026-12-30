from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def _number(value: str) -> float:
    """Parse ODEPA CSV's decimal-comma numeric representation."""
    value = (value or "").strip()
    if not value:
        raise ValueError("empty numeric field")
    # These files use comma as decimal mark and do not use grouping separators.
    return float(value.replace(".", "").replace(",", "."))


def load_rows(year: int, data_dir: Path = DATA) -> list[dict[str, str]]:
    path = data_dir / f"comex_importacion_{year}.csv"
    if not path.exists():
        raise FileNotFoundError(f"No existe el snapshot de importaciones {year}: {path}")
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def analyze(year: int = 2026, hs_prefix: str = "080440", through_month: int = 11,
            loss_percent: float = 10.0, data_dir: Path = DATA) -> dict:
    if not 1 <= through_month <= 12:
        raise ValueError("through_month debe estar entre 1 y 12")
    if not 0 <= loss_percent <= 100:
        raise ValueError("loss_percent debe estar entre 0 y 100")
    rows = load_rows(year, data_dir)
    volume = defaultdict(float)
    cif = defaultdict(float)
    units = set()
    codes = set()
    nrows = 0
    for row in rows:
        code = (row.get("Codigo producto") or "").strip()
        if not code.startswith(hs_prefix):
            continue
        try:
            month = int(row.get("Mes", ""))
        except ValueError:
            continue
        if not 1 <= month <= through_month:
            continue
        unit = (row.get("Unidad") or "").strip()
        units.add(unit)
        codes.add(code)
        if unit.casefold() != "kilo neto".casefold():
            # Never combine incomparable units in a physical-volume share.
            continue
        country = (row.get("Pais origen") or "").strip() or "(sin origen)"
        try:
            qty = _number(row.get("Volumen", ""))
            usd = _number(row.get("USD CIF", ""))
        except ValueError:
            continue
        if qty < 0 or usd < 0:
            raise ValueError("Se encontraron valores negativos en volumen/CIF")
        volume[country] += qty
        cif[country] += usd
        nrows += 1
    volume_total, cif_total = sum(volume.values()), sum(cif.values())
    if volume_total <= 0 or cif_total <= 0:
        raise ValueError("No hay filas válidas para el alcance solicitado")
    countries = sorted(set(volume) | set(cif), key=lambda c: volume.get(c, 0), reverse=True)
    origin_rows = [{"country": c, "volume_kg": volume[c], "cif_usd": cif[c],
                    "volume_share": volume[c] / volume_total,
                    "cif_share": cif[c] / cif_total} for c in countries]
    leader = origin_rows[0]
    loss = loss_percent / 100
    lost_kg = leader["volume_kg"] * loss
    return {
        "year": year, "hs_prefix": hs_prefix, "codes": sorted(codes),
        "months": [1, through_month], "through_month": through_month,
        "unit": "Kilo neto", "rows_used": nrows, "units_seen": sorted(units),
        "origins": origin_rows, "volume_total_kg": volume_total,
        "cif_total_usd": cif_total,
        "volume_hhi": sum(x["volume_share"] ** 2 for x in origin_rows) * 10000,
        "cif_hhi": sum(x["cif_share"] ** 2 for x in origin_rows) * 10000,
        "leader": leader["country"], "loss_percent": loss_percent,
        "lost_volume_kg": lost_kg,
        "remaining_volume_kg": volume_total - lost_kg,
        "scenario_basis": "Pérdida mecánica de esa fracción del volumen del origen líder; cero sustitución modelada.",
    }
