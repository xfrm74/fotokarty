#!/usr/bin/env python3
"""Vygeneruje README.md (obsah po tématech). Použití: python3 scripts/obsah.py"""
from spolecne import KOREN, sceny, hlavicka, karty

STAVY = {"navrh": "📝 návrh", "zkontrolovano": "🔎 zkontrolováno", "vyzkouseno": "✅ vyzkoušeno"}


def obsah():
    hotove = {p.name[:3]: (p, hlavicka(p.read_text(encoding="utf-8")) or {}) for p in karty()}
    vsech = sum(len(s) for _, s in sceny())
    out = [
        "# Fotopříručka", "",
        "Karty scén do terénu pro Sony A7C II, Sigma 20–200 mm a blesk Godox TT350S.",
        "Hodnoty jsou výchozí bod, ne záruka.", "",
        f"Hotovo **{len(hotove)} z {vsech}** karet. Stav: {', '.join(STAVY.values())}.", "",
        "**Základy:** [expozice](zaklady/expozice.md) · [ostření](zaklady/ostreni.md) · "
        "[světlo](zaklady/svetlo.md) · [blesk](zaklady/blesk.md)", "",
        "[Šablona](SABLONA.md) · [Zdroje](ZDROJE.md) · Tisk na A4: PDF u každé hotové karty.", "",
    ]
    for tema, polozky in sceny():
        n = sum(c in hotove for c, _ in polozky)
        out += [f"## {tema} ({n}/{len(polozky)})", ""]
        for c, nazev in sorted(polozky):
            if c in hotove:
                p, h = hotove[c]
                tisk = f" · [PDF](tisk/{p.stem}.pdf)" if (KOREN / "tisk" / f"{p.stem}.pdf").exists() else ""
                out.append(f"- [{c} {nazev}](karty/{p.name}) · {STAVY.get(h.get('stav'), '?')}{tisk}")
        zbytek = [f"{c} {n_}" for c, n_ in sorted(polozky) if c not in hotove]
        if zbytek:
            out += ["", "Připravujeme: " + "; ".join(zbytek)]
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    (KOREN / "README.md").write_text(obsah(), encoding="utf-8")
    print("README.md vygenerováno")
