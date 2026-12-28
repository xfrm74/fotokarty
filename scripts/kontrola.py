#!/usr/bin/env python3
"""Kontrola karet. Použití: python3 scripts/kontrola.py (návratový kód 1 = chyby)."""
import re
import sys
import xml.etree.ElementTree as ET

from spolecne import KOREN, sceny, hlavicka, karty
from obsah import obsah

POLE = ["cislo", "nazev", "tema", "rezim", "clona", "cas", "iso", "ohnisko", "ostreni", "svetlo", "stav"]
STAVY = {"navrh", "zkontrolovano", "vyzkouseno"}
ODDILY = ["## Nastavení", "## Postup", "## Nejde to?", "## Tip"]
# Sigma 20–200 mm: nejnižší clonové číslo od daného ohniska
SVETELNOST = [(83, 6.3), (51, 5.6), (38, 5.0), (28, 4.5), (22, 4.0), (20, 3.5)]


def max_clona(mm):
    return next(f for od, f in SVETELNOST if mm >= od)


def cisla(s):
    return [float(x.replace(",", ".")) for x in re.findall(r"\d+(?:,\d+)?", s)]


def objektiv(h):
    mm = cisla(h["ohnisko"])
    f = cisla(h["clona"])
    if not mm or not f:
        return []
    ch = []
    if min(mm) < 20 or max(mm) > 200:
        ch.append(f"ohnisko {h['ohnisko']} je mimo 20–200 mm")
    elif min(f) < max_clona(min(mm)) or max(f) < max_clona(max(mm)):
        ch.append(f"clonu {h['clona']} objektiv na {h['ohnisko']} neumí")
    return ch


def odkazy(soubor, text):
    for cil in re.findall(r"\]\(([^)#]+)\)|<img[^>]*src=\"([^\"]+)\"", text):
        c = cil[0] or cil[1]
        if "://" not in c and not (soubor.parent / c).exists():
            yield f"chybí soubor {c}"


def main():
    chyby = []
    seznam = {c: (n, t) for t, p in sceny() for c, n in p}
    for p in karty():
        text = p.read_text(encoding="utf-8")
        h = hlavicka(text)
        e = []
        if not re.fullmatch(r"\d{3}-[a-z0-9-]+\.md", p.name):
            e.append("název souboru má být 123-nazev-bez-diakritiky.md")
        if h is None:
            e.append("chybí hlavička")
        else:
            e += [f"chybí pole {k}" for k in POLE if not h.get(k)]
            if not e:
                c = h["cislo"]
                if c != p.name[:3]:
                    e.append("číslo neodpovídá názvu souboru")
                if seznam.get(c) != (h["nazev"], h["tema"]):
                    e.append("název nebo téma neodpovídá scripts/sceny.txt")
                if h["stav"] not in STAVY:
                    e.append(f"neznámý stav {h['stav']}")
                e += objektiv(h)
                for druh in ("scena", "svetlo", "blesk"):
                    pripony = ("svg", "jpg") if druh == "scena" else ("svg",)  # scéna smí být i kresba podle fotky
                    if not any(f"../kresby/{c}-{druh}.{x}" in text for x in pripony):
                        e.append(f"karta neodkazuje na kresbu {druh}")
        e += [f"chybí oddíl {o}" for o in ODDILY if o not in text]
        e += odkazy(p, text)
        chyby += [f"{p.name}: {x}" for x in e]
    for p in [KOREN / "README.md", KOREN / "ZDROJE.md", *sorted((KOREN / "zaklady").glob("*.md"))]:
        chyby += [f"{p.name}: {x}" for x in odkazy(p, p.read_text(encoding="utf-8"))]
    for p in sorted((KOREN / "kresby").glob("*.svg")):
        try:
            ET.parse(p)
        except ET.ParseError as err:
            chyby.append(f"{p.name}: vadné SVG ({err})")
    if (KOREN / "README.md").read_text(encoding="utf-8") != obsah():
        chyby.append("README.md není aktuální (spusť python3 scripts/obsah.py)")
    print("\n".join(chyby) if chyby else f"OK: {len(karty())} karet bez chyb")
    return 1 if chyby else 0


if __name__ == "__main__":
    sys.exit(main())
