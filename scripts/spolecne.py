"""Společné čtení seznamu scén a karet (jen standardní knihovna)."""
import re
from pathlib import Path

KOREN = Path(__file__).resolve().parent.parent


def sceny():
    """[(téma, [(číslo, název), ...]), ...] ze scripts/sceny.txt."""
    out = []
    for radek in (KOREN / "scripts" / "sceny.txt").read_text(encoding="utf-8").splitlines():
        if radek.startswith("# "):
            out.append((radek[2:].strip(), []))
        elif radek.strip():
            for polozka in radek.split(";"):
                cislo, nazev = polozka.strip().split(" ", 1)
                out[-1][1].append((cislo, nazev))
    return out


def hlavicka(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    pole = {}
    for radek in m.group(1).splitlines():
        if ":" in radek:
            k, v = radek.split(":", 1)
            pole[k.strip()] = v.split(" #")[0].strip().strip('"')
    return pole


def karty():
    return sorted((KOREN / "karty").glob("*.md"))
