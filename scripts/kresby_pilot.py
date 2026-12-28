#!/usr/bin/env python3
"""Kresby pilotních karet. Spuštění: python3 scripts/kresby_pilot.py

Každá karta má scénu a dva plány světla: bez blesku (-svetlo) a s bleskem (-blesk).
"""
import math
from pathlib import Path

from skica import Skica, TUZKA, SVETLO, BLESK

KRESBY = Path(__file__).resolve().parent.parent / "kresby"
SEDA = "#8b8272"
ZELEN, NEBE, PLET, STIN = "#9cae7c", "#b9cfe0", "#f3dfc4", "#6e6450"


def uloz(s, cislo, druh):
    s.uloz(KRESBY / f"{cislo}-{druh}.svg")


def plan(cislo, nazev, popis, kresli, pohled="pohled shora", seed=1):
    """Vytvoří obě varianty plánu světla."""
    for blesk in (False, True):
        s = Skica(f"{cislo} Plán světla {'s bleskem' if blesk else 'bez blesku'}: {nazev}", popis, seed=seed)
        kresli(s, blesk)
        s.stitek(blesk)
        s.text(586, 34, pohled, 17, SEDA, "end")
        uloz(s, cislo, "blesk" if blesk else "svetlo")


def rozostreni(s, kruhy, barva=ZELEN):
    for cx, cy, r in kruhy:
        s.skvrna(cx, cy, r, r, barva, op=0.22)
        s.oval(cx, cy, r, r, "#b9b09c", 1.2, dash="3 9")


def trsy(s, x0, x1, y, krok=26, barva=TUZKA):
    for i, x in enumerate(range(x0, x1, krok)):
        h = 13 + (i * 11) % 17
        for dx, d in ((-7, 0.8), (0, 1.0), (7, 0.7)):
            s.krivka([(x, y), (x + dx * 0.5, y - h * d * 0.6), (x + dx, y - h * d)], barva, 1.6, jit=0.6)


# --- 001 včela ------------------------------------------------------------
def platek(s, cx, cy, uhel, delka, sirka, fill="#fdfaf2"):
    c, n = math.cos(uhel), math.sin(uhel)
    t = lambda u, v: (cx + (u * c - v * n), cy + (u * n + v * c) * 0.55)
    s.tvar([t(30, -6), t(delka * 0.62, -sirka), t(delka, -sirka * 0.3), t(delka - 8, 0),
            t(delka, sirka * 0.5), t(delka * 0.6, sirka), t(30, 6)], fill, 2.1)
    for v in (-4, 5):
        s.krivka([t(40, v * 0.4), t(delka * 0.6, v), t(delka * 0.85, v)], SEDA, 1, jit=0.5)


def vcela(s, x, y):
    """Včela z boku, hlavou vlevo."""
    s.zem(x + 20, y + 76, 76, 9)
    zadek = [(x + 24, y - 10), (x + 58, y - 24), (x + 96, y - 10), (x + 118, y + 22), (x + 96, y + 38),
             (x + 58, y + 38), (x + 26, y + 20)]
    s.tvar(zadek, "#f4cf6e")
    for dx in (48, 70, 92):
        s.koncetina([(x + dx - 4, y - 22 + (dx - 48) / 4), (x + dx + 6, y + 6), (x + dx - 4, y + 37)],
                    [9, 13, 8], "#4a3826", 1.2)
    s.srafy([(x + 30, y + 16), (x + 108, y + 24), (x + 80, y + 36), (x + 40, y + 32)], 35, 5)
    hrud = s.ovalm(x + 6, y - 4, 29, 27)
    s.tvar(hrud, "#bfa66f")
    for i in range(34):
        a = i * 0.55
        r = 27 + (i % 3) * 3
        s.cara((x + 6 + 25 * math.cos(a), y - 4 + 23 * math.sin(a)),
               (x + 6 + (r + 5) * math.cos(a), y - 4 + (r + 3) * math.sin(a)), "#7a6236", 1.2, jit=0.5)
    s.tvar([(x - 34, y - 18), (x - 14, y - 12), (x - 12, y + 10), (x - 22, y + 28), (x - 40, y + 28),
            (x - 50, y + 8)], "#8d7652")
    s.tvar(s.ovalm(x - 36, y + 1, 10, 16, 22), "#2e2a27")
    s.skvrna(x - 40, y - 7, 3.6, 4.6, "#ffffff")
    s.krivka([(x - 32, y - 16), (x - 50, y - 40), (x - 80, y - 34)], w=2.6)
    s.krivka([(x - 22, y - 16), (x - 32, y - 50), (x - 58, y - 60)], w=2.6)
    s.krivka([(x - 40, y + 26), (x - 46, y + 40), (x - 38, y + 52)], w=2.4)
    for kridlo, op in (([(x + 6, y - 24), (x + 34, y - 82), (x + 90, y - 106), (x + 116, y - 92),
                         (x + 90, y - 58), (x + 34, y - 24)], 0.75),
                       ([(x + 16, y - 20), (x + 66, y - 46), (x + 128, y - 50), (x + 126, y - 32),
                         (x + 76, y - 18)], 0.6)):
        s.lavis(kridlo, "#ffffff", op, (0, 0))
        s.krivka(kridlo, TUZKA, 1.8, closed=True)
        s.krivka([kridlo[0], kridlo[2], kridlo[3]], SEDA, 1, jit=0.5)
        s.krivka([kridlo[0], kridlo[1], kridlo[2]], SEDA, 0.8, jit=0.5)
    for nohy in ([(x - 6, y + 18), (x - 26, y + 44), (x - 22, y + 62), (x - 40, y + 70)],
                 [(x + 14, y + 22), (x + 8, y + 50), (x - 4, y + 68), (x - 18, y + 76)],
                 [(x + 30, y + 20), (x + 56, y + 42), (x + 48, y + 66), (x + 62, y + 78)]):
        s.koncetina(nohy, [9, 7, 4.5, 2.5], "#3c3026", 1.2)
    s.tvar(s.ovalm(x + 52, y + 48, 8, 12, -20), "#e79b2b", 1.8)


def k001():
    s = Skica("001 Scéna: včela na květu", "Včela z boku sedí na květu, oko na horní třetině, pozadí rozostřené.", seed=1)
    s.lavis([(30, 60), (570, 50), (575, 340), (25, 345)], ZELEN, 0.16, (0, 0))
    rozostreni(s, ((470, 110, 46), (540, 210, 30), (90, 92, 36), (418, 62, 19), (58, 210, 22)))
    cx, cy = 250, 298
    s.koncetina([(cx + 4, cy + 20), (cx + 16, cy + 56), (cx + 2, cy + 80)], [12, 11, 10], ZELEN)
    for a in (-168, -134, -102, -74, -46, -14):
        platek(s, cx, cy, math.radians(a), 128, 17, "#f4efe2")
    for a in (14, 44, 82, 124, 162):
        platek(s, cx, cy, math.radians(a), 140, 20)
    s.tvar(s.ovalm(cx, cy, 74, 30), "#e9bd52")
    s.srafy(s.ovalm(cx + 14, cy + 6, 54, 20), 60, 6)
    for i in range(60):
        r, a = math.sqrt((i + 0.5) / 60), i * 2.4
        s.skvrna(cx + 66 * r * math.cos(a), cy + 25 * r * math.sin(a), 2.6, 2.2, "#8a5f1d", op=0.75)
    vcela(s, 236, 208)
    s.ramecek()
    s.tretiny()
    s.sipka((140, 128), (190, 198), TUZKA, 2)
    s.text(36, 84, "oko ostré,")
    s.text(36, 110, "na třetině")
    s.text(560, 368, "pozadí daleko = hladké", 19, anchor="end")
    uloz(s, "001", "scena")

    def p(s, blesk):
        kvet = (300, 196)
        s.slunce(80, 150, popis="slunce")
        s.kuzel((104, 156), (kvet[0] - 6, kvet[1]), 78)
        s.zem(346, 208, 44, 14)
        for i in range(7):
            u = math.radians(360 / 7 * i)
            s.tvar(s.ovalm(300 + 25 * math.cos(u), 196 + 25 * math.sin(u), 19, 9, 360 / 7 * i), "#fdfaf2", 1.8)
        s.tvar(s.ovalm(300, 196, 15, 14), "#e9bd52", 2)
        s.skvrna(298, 194, 10, 7, "#3c3026", rot=25)
        s.text(300, 140, "včela", 19, anchor="middle")
        s.sipka((122, 160), (254, 190))
        s.fotak(300, 316, -90, "foťák", -66, 6)
        s.cara((300, 280), (300, 232), SEDA, 1.6, dash="6 8")
        if blesk:
            s.blesk(322, 318, -100)
            s.kuzel((318, 292), (302, 204), 70, BLESK, 0.34)
            s.deska((296, 252), (350, 246))
            s.text(362, 252, "papírový difuzor", 18, BLESK)
            s.sipka((322, 288), (308, 214), BLESK, 2.4, dash="8 7", hrot=11)
            s.text(400, 318, "blesk na", 19, BLESK)
            s.text(400, 342, "foťáku", 19, BLESK)
            s.nastaveni("HSS zapnuto · TTL −1 EV · hlava mírně dolů")
        else:
            s.deska((478, 156), (492, 244), (490, 284), "bílý papír")
            s.sipka((466, 204), (354, 200), SVETLO, 2.2, dash="8 8")
            s.oblouk(300, 196, 78, 92, 192)
            s.text(150, 282, "90–120°", 21, SVETLO)

    plan("001", "včela na květu", "Slunce z boku zezadu; bez blesku odrazí bílý papír, s bleskem přisvětlí TT350S přes difuzor.", p, seed=2)


# --- 007 pes v běhu -------------------------------------------------------
def pes_beh(s, x, y):
    """Pes v trysku běžící vlevo, všechny nohy ve vzduchu."""
    srst, tm = "#d8bd8e", "#a5855a"
    s.koncetina([(x - 40, y + 22), (x - 82, y + 46), (x - 118, y + 42), (x - 150, y + 52)], [34, 20, 13, 11], tm)
    s.koncetina([(x + 78, y + 2), (x + 122, y + 34), (x + 156, y + 24), (x + 190, y + 34)], [40, 20, 12, 10], tm)
    s.koncetina([(x + 100, y - 18), (x + 136, y - 46), (x + 166, y - 58), (x + 192, y - 52)], [20, 17, 13, 3], srst)
    s.tvar([(x - 74, y - 30), (x - 34, y - 38), (x + 26, y - 24), (x + 80, y - 32), (x + 114, y - 14),
            (x + 104, y + 14), (x + 70, y + 18), (x + 26, y + 16), (x - 20, y + 36), (x - 58, y + 32),
            (x - 82, y + 6)], srst, 3)
    s.lavis([(x - 66, y + 12), (x - 20, y + 30), (x + 34, y + 10), (x + 96, y + 8), (x + 60, y - 2), (x - 30, y + 4)],
            STIN, 0.26, (0, 0))
    s.srafy([(x - 50, y + 18), (x + 0, y + 26), (x + 20, y + 12), (x - 20, y + 6)], 50, 7)
    s.koncetina([(x - 56, y + 14), (x - 84, y + 52), (x - 120, y + 66), (x - 136, y + 84)], [34, 19, 13, 11], srst)
    s.koncetina([(x + 66, y - 2), (x + 80, y + 44), (x + 122, y + 58), (x + 134, y + 86)], [44, 22, 13, 11], srst)
    s.tvar([(x - 66, y - 32), (x - 94, y - 56), (x - 118, y - 66), (x - 140, y - 52), (x - 172, y - 42),
            (x - 170, y - 28), (x - 140, y - 20), (x - 112, y - 12), (x - 80, y + 12), (x - 56, y - 6)], srst, 3)
    s.tvar([(x - 114, y - 62), (x - 98, y - 88), (x - 66, y - 84), (x - 72, y - 66), (x - 96, y - 52)], tm, 2.6)
    s.tvar([(x - 156, y - 28), (x - 142, y - 2), (x - 130, y - 4), (x - 132, y - 22)], "#e9968a", 2)
    s.tvar(s.ovalm(x - 128, y - 47, 6, 4.5, -10), "#3c2a18", 1.6)
    s.skvrna(x - 130, y - 49, 1.8, 1.8, "#ffffff")
    s.skvrna(x - 170, y - 37, 7.5, 6.5)
    for dx in range(-60, 100, 17):
        s.cara((x + dx, y - 27), (x + dx + 9, y - 21), "#8a6f4d", 1.2, jit=0.5)


def k007():
    s = Skica("007 Scéna: pes v běhu", "Pes letí trávou zprava doleva, před ním volný prostor, foťák v úrovni psích očí.", seed=3)
    s.lavis([(22, 58), (578, 58), (578, 190), (300, 204), (22, 188)], NEBE, 0.3, (0, 0))
    s.lavis([(22, 188), (300, 204), (578, 190), (580, 396), (20, 396)], ZELEN, 0.3, (0, 0))
    s.krivka([(18, 190), (160, 176), (330, 198), (470, 178), (582, 190)], SEDA, 1.8)
    for x, r in ((80, 24), (116, 32), (152, 20), (470, 26), (508, 36), (544, 22)):
        s.tvar(s.ovalm(x, 184 - r * 0.7, r, r * 0.9), "#c6cfb2", 1.4, SEDA)
    s.zem(372, 342, 150, 10)
    pes_beh(s, 366, 218)
    trsy(s, 40, 580, 360, 30, "#4f5c38")
    for yy, x in ((168, 540), (238, 562), (268, 548)):
        s.cara((x - 20, yy), (x + 24, yy), SEDA, 2)
    s.ramecek()
    s.sipka((182, 120), (62, 120), TUZKA, 2.4)
    s.text(40, 98, "sem poběží: nech místo")
    uloz(s, "007", "scena")

    def p(s, blesk):
        s.slunce(64, 330)
        s.kuzel((88, 312), (350, 140), 120)
        s.text(22, 262, "slunce", 19, SVETLO)
        s.text(22, 286, "za zády", 19, SVETLO)
        s.pes_shora(382, 124, 140, 1.15)
        s.sipka((346, 154), (262, 226), TUZKA, 2.6, dash="10 8")
        s.text(440, 134, "pes běží")
        s.text(440, 160, "šikmo k vám")
        s.sipka((112, 300), (246, 208))
        s.fotak(206, 312, -40, "foťák v podřepu", 62, 46)
        if blesk:
            s.blesk(196, 280, -40)
            s.kuzel((214, 265), (350, 152), 100, BLESK, 0.36)
            s.sipka((216, 263), (330, 168), BLESK, 2.6, dash="9 8")
            s.text(352, 236, "dosah jen", 19, BLESK)
            s.text(352, 260, "pár metrů", 19, BLESK)
            s.nastaveni("HSS · TTL −1,7 EV · jeden snímek, ne série")

    plan("007", "pes v běhu", "Slunce za zády fotografa; s bleskem jen jemné vyjasnění v HSS z foťáku.", p, seed=4)


# --- 008 portrét psa ------------------------------------------------------
def hlava_psa(s, x, y):
    """Hlava psa zepředu."""
    srst, tm, sv = "#d9bd8d", "#9c7a4e", "#f6eddc"
    for z in (-1, 1):
        s.tvar([(x + z * 66, y - 76), (x + z * 112, y - 98), (x + z * 142, y - 52), (x + z * 136, y + 18),
                (x + z * 112, y + 46), (x + z * 92, y + 22), (x + z * 80, y - 30)], tm, 3)
        s.srafy([(x + z * 90, y - 60), (x + z * 132, y - 40), (x + z * 126, y + 20), (x + z * 100, y + 14)],
                70, 8)
    s.tvar([(x, y - 104), (x + 58, y - 94), (x + 90, y - 44), (x + 82, y + 14), (x + 56, y + 52),
            (x + 44, y + 90), (x, y + 104), (x - 44, y + 90), (x - 56, y + 52), (x - 82, y + 14),
            (x - 90, y - 44), (x - 58, y - 94)], srst, 3)
    s.lavis([(x + 40, y - 92), (x + 86, y - 40), (x + 74, y + 20), (x + 46, y + 80), (x + 30, y + 20)],
            STIN, 0.24, (0, 0))
    s.tvar([(x, y - 98), (x + 11, y - 56), (x + 16, y - 6), (x + 50, y + 24), (x + 46, y + 60), (x, y + 80),
            (x - 46, y + 60), (x - 50, y + 24), (x - 16, y - 6), (x - 11, y - 56)], sv, 1.2, SEDA)
    for z in (-1, 1):
        ox, oy = x + z * 42, y - 30
        s.tvar([(ox - 18, oy + 1), (ox - 6, oy - 12), (ox + 10, oy - 11), (ox + 18, oy), (ox + 5, oy + 11),
                (ox - 9, oy + 10)], "#8a5a26", 2.6)
        s.skvrna(ox, oy, 8, 9)
        s.skvrna(ox - 4, oy - 4, 3.8, 3.8, "#ffffff")
        s.skvrna(ox + 4, oy + 4, 1.6, 1.6, "#ffffff", op=0.8)
        s.krivka([(ox - 24, oy - 14), (ox - 4, oy - 26), (ox + 22, oy - 16)], w=2.2)
    s.tvar([(x - 26, y + 14), (x - 8, y + 4), (x + 8, y + 4), (x + 26, y + 14), (x + 16, y + 34),
            (x, y + 40), (x - 16, y + 34)], "#2e2a27")
    s.skvrna(x - 9, y + 12, 8, 3.6, "#ffffff", op=0.55)
    s.tvar([(x - 18, y + 62), (x, y + 56), (x + 18, y + 62), (x + 15, y + 92), (x, y + 104),
            (x - 15, y + 92)], "#e9968a", 2.4)
    s.cara((x, y + 66), (x, y + 92), "#b55e55", 1.6)
    s.cara((x, y + 40), (x, y + 56))
    s.krivka([(x - 36, y + 52), (x - 18, y + 66), (x, y + 56), (x + 18, y + 66), (x + 36, y + 52)], w=2.8)
    for z in (-1, 1):
        for k in (0, 1, 2):
            s.skvrna(x + z * (24 + k * 8), y + 40 + (k % 2) * 7, 1.8, 1.8)
            s.krivka([(x + z * (28 + k * 7), y + 44 + k * 4), (x + z * (62 + k * 10), y + 46 + k * 9),
                      (x + z * (86 + k * 10), y + 56 + k * 12)], SEDA, 0.9, jit=0.6)
    for i in range(16):
        a = math.radians(200 + i * 9)
        s.cara((x + 70 * math.cos(a), y - 20 + 66 * math.sin(a)),
               (x + 82 * math.cos(a), y - 20 + 78 * math.sin(a)), tm, 1.3, jit=0.6)


def k008():
    s = Skica("008 Scéna: portrét psa zblízka", "Hlava psa zepředu vyplňuje záběr, oči na horní třetině.", seed=5)
    s.lavis([(22, 30), (578, 30), (580, 396), (20, 396)], ZELEN, 0.18, (0, 0))
    rozostreni(s, ((92, 108, 42), (510, 132, 52), (72, 300, 26), (528, 290, 30)))
    s.tvar([(176, 376), (198, 312), (250, 268), (350, 268), (402, 312), (424, 376)], "#c9a878", 3)
    s.tvar([(266, 320), (300, 300), (334, 320), (320, 372), (280, 372)], "#f6eddc", 1.6, SEDA)
    s.koncetina([(232, 312), (300, 336), (368, 312)], [11, 13, 11], "#b5473a")
    s.tvar(s.ovalm(300, 350, 10, 12), "#e9bd52", 2)
    hlava_psa(s, 300, 204)
    s.ramecek()
    s.tretiny()
    s.text(32, 62, "ostři na bližší oko")
    s.sipka((190, 74), (248, 162), TUZKA, 2)
    s.text(568, 362, "foťák v úrovni očí", 19, anchor="end")
    uloz(s, "008", "scena")

    def p(s, blesk):
        s.cara((188, 62), (432, 62), SEDA, 4)
        s.srafy([(188, 62), (432, 62), (432, 78), (188, 78)], 45, 8)
        s.text(444, 68, "pozadí ≥ 2 m", 19)
        s.lavis([(34, 150), (100, 300), (82, 308), (16, 158)], "#ffd36b", 0.45, (0, 0), False)
        s.cara((34, 150), (100, 300), SVETLO, 8)
        s.cara((48, 144), (114, 294), SVETLO, 2.5)
        s.text(24, 126, "okno / stín", 19, SVETLO)
        s.kuzel((72, 224), (290, 196), 120)
        s.pes_shora(310, 186, 90, 1.3)
        s.sipka((100, 214), (258, 202))
        s.sipka((118, 268), (266, 226))
        s.fotak(310, 320, -90, "foťák", -68, 6)
        if blesk:
            s.blesk(336, 322, -74)
            s.kuzel((346, 292), (420, 130), 80, BLESK, 0.4)
            s.kuzel((420, 130), (320, 206), 110, BLESK, 0.3)
            s.sipka((348, 290), (416, 138), BLESK, 2.6)
            s.sipka((408, 132), (334, 188), BLESK, 2.6, dash="9 8")
            s.text(440, 134, "odraz od", 19, BLESK)
            s.text(440, 158, "stropu / zdi", 19, BLESK)
            s.nastaveni("TTL −0,7 EV · 1/160 s · nikdy přímo zblízka do očí")
        else:
            s.oblouk(310, 210, 70, 92, 176)
            s.text(196, 306, "45°", 21, SVETLO)
            s.deska((500, 172), (500, 272), (500, 308), "deska (volitelně)")
            s.sipka((490, 216), (366, 208), SVETLO, 2.2, dash="8 8")

    plan("008", "portrét psa", "Okno nebo stín pod 45 stupni; s bleskem odraz od stropu jako doplněk.", p, seed=6)


# --- lidé -----------------------------------------------------------------
def clovek(s, x, y, m=1.0, vlasy="#8a6f4d", saty="#d9d2c2", stin_vpravo=False, kratke=False):
    """Poprsí člověka zepředu; (x, y) = střed hlavy."""
    t = lambda u, v: (x + u * m, y + v * m)
    s.tvar([t(-86, 152), t(-78, 92), t(-52, 68), t(-18, 56), t(0, 66), t(18, 56), t(52, 68), t(78, 92),
            t(86, 152)], saty, 3)
    for z in (-1, 1):
        s.krivka([t(z * 56, 96), t(z * 50, 124), t(z * 54, 150)], SEDA, 1.4, jit=0.5)
    s.tvar([t(-14, 26), t(14, 26), t(16, 58), t(0, 68), t(-16, 58)], PLET, 2.4)
    s.lavis([t(-14, 30), t(14, 30), t(6, 48)], STIN, 0.28, (0, 0))
    if not kratke:
        s.tvar([t(-40, -30), t(-18, -60), t(24, -60), t(46, -30), t(44, 14), t(34, 36), t(26, -10),
                t(-28, -10), t(-34, 36), t(-44, 14)], vlasy, 2.4)
    for z in (-1, 1):
        s.tvar(s.ovalm(*t(z * 34, 0), 5.5 * m, 8 * m), PLET, 1.8)
    s.tvar([t(0, -48), t(26, -40), t(33, -8), t(28, 18), t(13, 38), t(0, 43), t(-13, 38), t(-28, 18),
            t(-33, -8), t(-26, -40)], PLET, 2.6)
    if stin_vpravo:
        s.lavis([t(8, -40), t(30, -18), t(29, 18), t(12, 38), t(4, 26), t(14, 2)], "#8a5f3c", 0.36, (0, 0))
    s.tvar([t(-34, -18), t(-26, -48), t(4, -58), t(30, -44), t(36, -18), t(18, -36), t(-4, -32),
            t(-20, -26)], vlasy, 2.2)
    for u in (-26, -12, 2, 16):
        s.krivka([t(u, -52), t(u + 8, -42), t(u + 12, -32)], "#5c4932", 1, jit=0.4)
    for d in (-13, 13):
        s.tvar([t(d - 8, -3), t(d, -8), t(d + 8, -3), t(d, 1)], "#ffffff", 1.4)
        s.skvrna(*t(d, -3.4), 3.4 * m, 3.6 * m, "#3c2a18")
        s.skvrna(*t(d - 1.2, -5), 1.2 * m, 1.2 * m, "#ffffff")
        s.krivka([t(d - 9, -13), t(d, -17), t(d + 9, -13)], "#5c4932", 2.2, jit=0.4)
    s.krivka([t(2, -4), t(5, 11), t(-4, 14)], w=1.6, jit=0.4)
    s.tvar([t(-13, 23), t(-5, 20), t(0, 22), t(5, 20), t(13, 23), t(0, 30)], "#d29a86", 1.3)


def k009():
    s = Skica("009 Scéna: portrét ve světle z okna", "Polopostava natočená k oknu vlevo, druhá strana tváře v měkkém stínu.", seed=7)
    s.lavis([(150, 24), (578, 24), (578, 376), (150, 376)], "#7d7160", 0.3, (0, 0), False)
    s.srafy([(440, 26), (578, 26), (578, 372), (440, 372)], 45, 11, op=0.3)
    s.kuzel((92, 170), (420, 230), 260)
    s.lomena([(40, 40), (134, 62), (134, 292), (40, 334)], closed=True, fill="#fff0c4")
    s.cara((86, 51), (86, 312))
    s.cara((40, 187), (134, 177))
    s.lomena([(134, 56), (152, 66), (160, 200), (150, 296), (134, 292)], closed=True, fill="#e8dcc4", w=1.8)
    s.cara((144, 64), (148, 292), SEDA, 1.2)
    clovek(s, 350, 158, 1.45, saty="#9fb0b4", stin_vpravo=True)
    s.ramecek()
    s.tretiny()
    s.sipka((164, 120), (280, 140), SVETLO, 3)
    s.sipka((166, 222), (264, 250), SVETLO, 3)
    s.text(170, 104, "světlo", 19, SVETLO)
    s.text(568, 60, "tmavší pozadí", 19, anchor="end")
    uloz(s, "009", "scena")

    def p(s, blesk):
        s.cara((40, 62), (40, 340), TUZKA, 5)
        s.lavis([(40, 130), (58, 130), (58, 260), (40, 260)], "#ffd36b", 0.6, (0, 0), False)
        s.cara((40, 130), (40, 260), SVETLO, 11)
        s.text(56, 100, "okno", 20, SVETLO)
        s.kuzel((46, 195), (262, 182), 170)
        s.osoba(250, 180, 135)
        for a, b in (((54, 150), (218, 170)), ((54, 196), (214, 188)), ((54, 244), (222, 208))):
            s.sipka(a, b)
        s.fotak(232, 322, -83, "foťák", -66, 6)
        s.cara((50, 300), (232, 236), SEDA, 1.6, dash="5 6")
        s.text(70, 322, "≈ 1 m", 19, SEDA)
        if blesk:
            s.cara((566, 60), (566, 356), TUZKA, 4)
            s.text(556, 60, "bílá zeď", 18, SEDA, "end")
            s.blesk(268, 336, -18)
            s.kuzel((296, 326), (556, 248), 90, BLESK, 0.38)
            s.kuzel((562, 244), (286, 196), 150, BLESK, 0.3)
            s.sipka((300, 325), (550, 252), BLESK, 2.6)
            s.sipka((548, 240), (292, 196), BLESK, 2.6, dash="9 8")
            s.nastaveni("blesk do zdi nebo stropu · TTL −1 EV · 1/160 s")
        else:
            s.deska((368, 128), (382, 244), (426, 282), "bílá deska")
            s.sipka((358, 188), (284, 186), SVETLO, 2.2, dash="8 8")

    plan("009", "portrét u okna", "Okno jako hlavní světlo; bez blesku deska, s bleskem odraz od zdi na stinné straně.", p, seed=8)


def k010():
    s = Skica("010 Scéna: rodina u stolu večer", "Čtyři lidé kolem stolu pod lampou, lampa nahoře, stůl tvoří popředí.", seed=9)
    s.lavis([(20, 24), (580, 24), (580, 396), (20, 396)], "#5d5468", 0.2, (0, 0), False)
    s.lomena([(430, 120), (548, 120), (548, 220), (430, 220)], closed=True, fill="#8fa3bd", w=2)
    s.cara((489, 120), (489, 220), w=1.6)
    s.kuzel((300, 96), (300, 330), 520, "#ffb52e", 0.55)
    s.cara((300, 30), (300, 68), w=2)
    s.tvar([(280, 68), (320, 68), (360, 108), (300, 116), (240, 108)], "#e9913a")
    s.skvrna(300, 112, 40, 7, "#fff2b8")
    clovek(s, 128, 188, 0.85, "#6c5537", "#8f9f8c", kratke=True)
    clovek(s, 252, 164, 0.72, "#b98f55", "#b9786a")
    clovek(s, 358, 160, 0.78, "#a39a8c", "#8ea2b4", kratke=True)
    clovek(s, 476, 200, 0.62, "#c99a5b", "#d9c277")
    s.lomena([(60, 290), (540, 290), (582, 342), (18, 342)], closed=True, fill="#d2ab74", w=3)
    s.lomena([(18, 342), (582, 342), (582, 397), (18, 397)], closed=True, fill="#a57e4e")
    for x in (80, 210, 390, 500):
        s.krivka([(x, 300), (x + 30, 318), (x + 20, 336)], "#8a6432", 1.1)
    for x in (190, 408):
        s.tvar(s.ovalm(x, 320, 44, 13), "#fbf7ee", 2.2)
        s.tvar(s.ovalm(x, 318, 22, 6), "#d98d4a", 1.4)
    s.tvar([(286, 278), (314, 278), (326, 300), (318, 322), (282, 322), (274, 300)], "#c8d8dc", 2.2)
    for x in (142, 462):
        s.tvar([(x, 292), (x + 20, 292), (x + 16, 322), (x + 4, 322)], "#dbe6e8", 1.8)
    s.ramecek()
    s.text(34, 66, "čekej na smích")
    s.text(566, 66, "lampa v obraze", 19, anchor="end")
    uloz(s, "010", "scena")

    def p(s, blesk):
        s.cara((20, 66), (580, 66), TUZKA, 4)
        s.text(578, 92, "bílý strop", 17, SEDA, "end")
        s.kuzel((390, 156), (390, 300), 230)
        s.cara((390, 68), (390, 132), w=2)
        s.tvar([(374, 132), (406, 132), (428, 160), (390, 166), (352, 160)], "#f0a13f")
        for b in ((322, 244), (390, 262), (458, 244)):
            s.sipka((390 + (b[0] - 390) * 0.3, 172), b, SVETLO, 2.4)
        s.zem(396, 372, 150, 7)
        for x, z, f in ((282, 1, "#8f9f8c"), (512, -1, "#b9786a")):
            s.koncetina([(x, 300), (x + z * 34, 302), (x + z * 38, 368)], [20, 16, 11], "#8b8272")
            s.koncetina([(x - z * 2, 222), (x, 262), (x, 300)], [30, 32, 26], f)
            s.tvar(s.ovalm(x + z * 3, 200, 19, 22), PLET, 2.4)
            s.tvar([(x - 16 * z, 198), (x - 10 * z, 176), (x + 12 * z, 176), (x + 22 * z, 190), (x, 188),
                    (x - 8 * z, 206)], "#8a6f4d", 2)
            s.koncetina([(x + z * 4, 236), (x + z * 24, 268), (x + z * 56, 276)], [14, 11, 8], f)
        s.lomena([(300, 280), (494, 280), (494, 290), (300, 290)], closed=True, fill="#d2ab74")
        for x in (318, 476):
            s.cara((x, 290), (x, 370), w=5)
        s.cara((20, 374), (580, 374), w=2)
        s.fotak(108, 232, 8, "foťák", -56, 6)
        s.cara((100, 262), (86, 370), w=3)
        s.cara((108, 262), (132, 370), w=3)
        s.text(440, 118, "lampa", 19, SVETLO)
        if blesk:
            s.blesk(108, 196, -112)
            s.kuzel((94, 170), (112, 74), 76, BLESK, 0.45)
            s.kuzel((112, 74), (310, 230), 180, BLESK, 0.3)
            s.sipka((94, 168), (84, 76), BLESK, 2.8)
            s.sipka((96, 76), (270, 190), BLESK, 2.6, dash="9 8")
            s.sipka((120, 74), (232, 108), BLESK, 2.2, dash="7 8")
            s.text(130, 130, "odraz shora", 19, BLESK)
            s.nastaveni("hlava do stropu · TTL −1 EV · oranžový filtr")
        else:
            s.text(106, 152, "jen lampa", 19, SVETLO, "middle")
            s.text(106, 176, "ISO nahoru", 19, SEDA, "middle")

    plan("010", "rodina u stolu", "Lampa nad stolem; s bleskem odraz od stropu za fotografem.", p, "pohled z boku", seed=10)


def postava(s, x, zem, v, vlasy="#8a6f4d", saty="#d9d2c2", zady=False, kalhoty="#6f685c"):
    """Celá stojící postava výšky v."""
    u = v / 100
    t = lambda a, b: (x + a * u, zem - b * u)
    s.zem(x, zem + 1, 17 * u, 2.6 * u)
    for d in (-1, 1):
        s.koncetina([t(d * 5.5, 46), t(d * 6.5, 24), t(d * 7.5, 2)], [10 * u, 7.5 * u, 5.5 * u], kalhoty, 1.6)
        s.tvar(s.ovalm(*t(d * 8.5, 1), 4.6 * u, 2.4 * u), "#3c342c", 1.2)
    for d in (-1, 1):
        s.koncetina([t(d * 12, 74), t(d * 17, 60), t(d * 16, 46)], [7 * u, 5.5 * u, 4 * u], saty, 1.6)
    s.tvar([t(-10, 44), t(-12, 60), t(-14, 74), t(-6, 80), t(6, 80), t(14, 74), t(12, 60), t(10, 44)], saty, 2)
    s.lavis([t(2, 46), t(12, 46), t(13, 72), t(4, 74)], STIN, 0.22, (0, 0))
    s.tvar(s.ovalm(*t(0, 89), 8.2 * u, 9.8 * u), PLET, 1.8)
    if zady:
        s.tvar(s.ovalm(*t(0, 90), 9 * u, 10 * u), vlasy, 1.8)
        return
    s.tvar([t(-9, 88), t(-8.5, 97), t(0, 101), t(8.5, 97), t(9.5, 88), t(5, 94), t(-3, 95)], vlasy, 1.6)
    for d in (-3, 3):
        s.skvrna(*t(d, 89), 1.2 * u, 1.1 * u)
    s.krivka([t(-3.5, 84.5), t(0, 83), t(3.5, 84.5)], w=1.3, jit=0.3)


def k011():
    s = Skica("011 Scéna: skupinová fotka venku", "Skupina ve dvou mírných obloucích, hlavy v různé výšce, rezerva po stranách.", seed=11)
    s.lavis([(22, 50), (578, 50), (578, 180), (22, 190)], NEBE, 0.35, (0, 0), False)
    s.lavis([(22, 310), (578, 310), (580, 396), (20, 396)], ZELEN, 0.35, (0, 0), False)
    kopec = [(18, 196), (130, 150), (250, 184), (390, 140), (500, 176), (582, 160)]
    s.lavis(kopec + [(578, 312), (22, 312)], ZELEN, 0.22, (0, 0))
    s.krivka(kopec, SEDA, 1.8)
    s.cara((18, 312), (582, 312), SEDA, 1.8)
    for x, v, vl, sa in ((138, 178, "#6c5537", "#8f9f8c"), (214, 196, "#b98f55", "#b9786a"),
                         (298, 208, "#a39a8c", "#8ea2b4"), (382, 190, "#c99a5b", "#d9c277"),
                         (462, 174, "#6c5537", "#a58ca6")):
        postava(s, x, 320, v, vl, sa)
    for x, v, vl, sa in ((178, 118, "#c99a5b", "#d9c277"), (340, 126, "#6c5537", "#c9604f"),
                         (424, 104, "#b98f55", "#7fa6a0")):
        postava(s, x, 352, v, vl, sa, kalhoty="#8b8272")
    trsy(s, 40, 130, 362, 26, "#4f5c38")
    trsy(s, 490, 580, 362, 26, "#4f5c38")
    s.ramecek()
    for a, b in (((30, 92), (92, 92)), ((570, 92), (508, 92))):
        s.sipka(a, b, TUZKA, 2)
    s.text(300, 70, "nech okraj po stranách", 20, anchor="middle")
    uloz(s, "011", "scena")

    def p(s, blesk):
        s.slunce(64, 94)
        s.kuzel((88, 110), (290, 190), 130)
        s.text(22, 160, "slunce", 19, SVETLO)
        s.text(22, 184, "šikmo zezadu", 19, SVETLO)
        s.sipka((100, 114), (156, 150))
        s.fotak(300, 326, -90, None)
        s.cara((282, 294), (168, 196), SEDA, 1.4, dash="5 7")
        s.cara((318, 294), (432, 196), SEDA, 1.4, dash="5 7")
        if blesk:
            s.blesk(268, 330, -92)
            s.kuzel((266, 300), (300, 170), 250, BLESK, 0.34)
            for x in (212, 300, 388):
                s.sipka((272 + (x - 300) * 0.2, 290), (x, 226), BLESK, 2.2, dash="9 8", hrot=10)
        for i, x in enumerate((172, 236, 300, 364, 428)):
            s.osoba(x, 164 - ((i - 2) ** 2) * 7, 90, 17,
                    ("#8f9f8c", "#b9786a", "#8ea2b4", "#d9c277", "#a58ca6")[i])
        for x, f in ((206, "#d9c277"), (332, "#c9604f"), (394, "#7fa6a0")):
            s.osoba(x, 208 - abs(x - 300) * 0.14, 90, 12, f)
        s.text(344, 350, "foťák 4–6 m", 19)
        if blesk:
            s.text(96, 312, "blesk na", 19, BLESK)
            s.text(96, 336, "foťáku", 19, BLESK)
            s.nastaveni("TTL −1 EV · f/11 a 1/160, nebo HSS")

    plan("011", "skupina venku", "Slunce šikmo zezadu nebo stín; s bleskem vyjasnění tváří z foťáku.", p, seed=12)


def k012():
    s = Skica("012 Scéna: portrét v protisvětle", "Hlava a ramena, nízké slunce za hlavou kreslí zářivý obrys vlasů.", seed=13)
    s.lavis([(22, 30), (578, 30), (578, 270), (22, 276)], "#ffc25c", 0.3, (0, 0), False)
    s.lavis([(22, 270), (578, 262), (580, 396), (20, 396)], "#8d8a55", 0.32, (0, 0), False)
    s.cara((18, 270), (582, 262), SEDA, 1.8)
    s.skvrna(448, 96, 120, 100, "#fff0b0", op=0.55)
    s.slunce(448, 96, 30)
    for cx, cy, r in ((80, 112, 30), (140, 70, 18), (520, 232, 26), (84, 240, 14), (500, 300, 18)):
        s.skvrna(cx, cy, r, r, "#ffd36b", op=0.35)
        s.oval(cx, cy, r, r, SVETLO, 1.2, dash="4 8")
    clovek(s, 300, 176, 1.55, "#8a6f4d", "#7f93a3")
    s.lavis([(250, 130), (350, 130), (346, 200), (300, 244), (254, 200)], STIN, 0.16, (0, 0))
    for pts, w in (([(230, 176), (230, 118), (266, 82), (318, 80), (366, 120), (372, 190)], 7),
                   ([(172, 392), (182, 322), (222, 282), (268, 262)], 5),
                   ([(428, 392), (418, 322), (378, 282), (332, 262)], 5)):
        s.krivka(pts, "#ffb52e", w)
        s.krivka(pts, "#fff3c4", w * 0.35)
    for i in range(22):
        a = math.radians(190 + i * 7.6)
        x, y = 300 + 70 * math.cos(a), 160 + 80 * math.sin(a)
        s.cara((x, y), (x + 11 * math.cos(a - 0.5), y + 11 * math.sin(a - 0.5)), "#ffb52e", 1.3)
    s.ramecek()
    s.tretiny()
    s.text(32, 58, "zářivý obrys vlasů")
    s.sipka((220, 68), (262, 90), TUZKA, 2)
    s.text(36, 362, "tvář o 1 EV přidat", 19)
    uloz(s, "012", "scena")

    def p(s, blesk):
        s.cara((20, 372), (580, 372), w=2)
        s.slunce(534, 108, popis="nízké slunce", dy=62)
        s.kuzel((510, 118), (300, 200), 110)
        s.cara((344, 188), (500, 188), SEDA, 1.4, dash="5 7")
        s.oblouk(330, 192, 124, -26, -2)
        s.text(408, 138, "10–30°", 20, SVETLO)
        s.sipka((500, 122), (356, 180))
        s.zem(268, 372, 110, 6)
        for d, f in ((-10, "#6f685c"), (14, "#8b8272")):
            s.koncetina([(312, 286), (312 + d, 328), (312 + d * 1.6, 368)], [20, 15, 10], f)
        s.koncetina([(310, 222), (314, 256), (312, 290)], [34, 36, 30], "#7f93a3")
        s.tvar(s.ovalm(308, 194, 25, 29), PLET, 2.6)
        s.tvar([(290, 172), (308, 160), (334, 170), (340, 196), (328, 220), (320, 200), (310, 178)],
               "#8a6f4d", 2.2)
        s.cara((283, 196), (275, 204))
        s.krivka([(318, 162), (338, 178), (342, 206)], "#ffb52e", 5)
        s.koncetina([(308, 232), (300, 262), (282, 282)], [14, 11, 8], "#7f93a3")
        s.fotak(104, 208, 0, "foťák", -54, 6)
        s.cara((96, 232), (82, 368), w=3)
        s.cara((106, 232), (128, 368), w=3)
        if blesk:
            s.blesk(102, 176, 0)
            s.kuzel((128, 176), (290, 194), 80, BLESK, 0.34)
            s.sipka((140, 178), (266, 190), BLESK, 2.4, dash="8 9")
            s.text(92, 128, "jen dotek světla", 19, BLESK)
            s.nastaveni("HSS · TTL −2 EV · blesk na foťáku")
        else:
            s.deska((196, 322), (268, 352), (192, 400), "bílá deska nízko")
            s.kuzel((232, 334), (292, 206), 70)
            s.sipka((236, 326), (286, 230), SVETLO, 2.4, dash="9 8")

    plan("012", "protisvětlo", "Nízké slunce za člověkem; bez blesku deska zdola, s bleskem jemné doplnění.", p, "pohled z boku", seed=14)


# --- krajina a výlety ------------------------------------------------------
def smrk(s, x, zem, v, fill="#8d9a76"):
    for i, k in enumerate((1.0, 0.76, 0.52)):
        y = zem - v * 0.28 * i
        s.tvar([(x - v * 0.26 * k, y), (x, y - v * 0.46), (x + v * 0.26 * k, y), (x, y - v * 0.07)], fill, 1.4)


def k013():
    s = Skica("013 Scéna: panorama z hřebene", "Vrstvy hřebenů, horizont na horní třetině, kameny v popředí a cesta vedoucí do hloubky.", seed=15)
    s.lavis([(22, 30), (578, 30), (578, 140), (22, 150)], NEBE, 0.45, (0, 0), False)
    for x, y, r in ((420, 62, 26), (446, 56, 34), (480, 66, 24), (140, 84, 20), (164, 80, 26)):
        s.skvrna(x, y, r, r * 0.5, "#ffffff", op=0.85)
    hr = [
        ([(18, 150), (90, 112), (150, 138), (236, 96), (330, 136), (420, 108), (500, 140), (582, 118)], "#c9d3da", "#97a4ad", 1.6),
        ([(18, 190), (110, 156), (200, 188), (300, 150), (390, 196), (480, 166), (582, 184)], "#aab8ad", "#77857b", 2),
        ([(18, 246), (100, 206), (210, 244), (300, 228), (420, 250), (500, 212), (582, 232)], "#8fa078", TUZKA, 2.6),
    ]
    for pts, f, b, w in hr:
        s.lomena(pts + [(582, 397), (18, 397)], f, 0.1, fill=f)
        s.krivka(pts, b, w, jit=0.8)
    for x, z, v in ((60, 248, 34), (84, 246, 26), (108, 232, 30), (470, 250, 28), (496, 240, 40), (524, 246, 30), (552, 250, 36)):
        smrk(s, x, z, v, "#6f8060")
    zem = [(18, 300), (130, 280), (260, 318), (380, 306), (500, 290), (582, 300)]
    s.lomena(zem + [(582, 397), (18, 397)], "#dcc590", 0.1, fill="#dcc590")
    s.krivka(zem, w=3)
    s.lavis([(330, 372), (372, 338), (330, 314), (368, 288), (356, 268), (370, 268), (394, 290), (370, 316),
             (416, 338), (420, 372)], "#f2e6c4", 0.95, (0, 0))
    s.krivka([(330, 372), (372, 338), (330, 314), (368, 288), (354, 266), (364, 246)], w=2.4)
    s.krivka([(420, 372), (414, 338), (368, 316), (390, 288), (368, 264), (368, 246)], w=2.4)
    s.lomena([(32, 368), (50, 320), (92, 300), (128, 292), (170, 330), (182, 368)], closed=True, fill="#a89f8c")
    s.lomena([(128, 292), (118, 334), (92, 300)], w=1.6)
    s.srafy([(128, 294), (170, 330), (182, 368), (116, 366), (118, 334)], 55, 6)
    trsy(s, 196, 320, 362, 22, "#7a6a38")
    trsy(s, 450, 580, 356, 24, "#7a6a38")
    s.ramecek()
    s.tretiny()
    s.text(32, 64, "vzdálené vrstvy světlejší")
    s.text(194, 350, "popředí", 20)
    uloz(s, "013", "scena")

    def p(s, blesk):
        for y, f, c in ((78, 1.8, "#c9d3da"), (118, 2.4, "#aab8ad"), (158, 3, "#8fa078")):
            pts = [(150, y + 14), (230, y - 12), (300, y + 8), (380, y - 14), (470, y + 12)]
            s.lavis(pts + [(470, y + 30), (150, y + 30)], c, 0.6, (0, 0))
            s.krivka(pts, SEDA, f)
        s.slunce(64, 270, popis="nízké slunce")
        s.kuzel((90, 262), (320, 170), 180)
        for y in (238, 210, 182):
            s.sipka((108, y + 16), (214, y - 8))
        s.fotak(300, 340, -90, "foťák", 66, 8)
        s.cara((290, 304), (146, 112), SEDA, 1.6, dash="7 8")
        s.cara((310, 304), (466, 112), SEDA, 1.6, dash="7 8")
        s.tvar([(300, 228), (324, 220), (344, 234), (336, 252), (310, 252)], "#a89f8c")
        s.srafy([(324, 222), (344, 234), (336, 250), (322, 246)], 50, 5)
        if blesk:
            s.blesk(270, 344, -78)
            s.kuzel((278, 314), (318, 236), 70, BLESK, 0.45)
            s.sipka((280, 310), (310, 258), BLESK, 2.6, dash="8 7", hrot=11)
            s.text(362, 246, "osvítí jen kámen", 19, BLESK)
            s.text(362, 270, "do 2–3 m", 19, BLESK)
            s.text(440, 190, "hory nedosvítí", 18, SEDA)
            s.nastaveni("TTL −2 EV · 1/160 s · jen popředí")
        else:
            s.oblouk(300, 340, 66, 182, 268)
            s.text(206, 370, "90°", 21, SVETLO, "middle")
            s.text(414, 262, "boční stíny")
            s.text(414, 288, "dělají tvar")

    plan("013", "panorama", "Nízké slunce z boku; blesk dosvítí pouze blízké popředí.", p, seed=16)


def k015():
    s = Skica("015 Scéna: parťák na stezce", "Člověk s batohem a pes jdou po stezce do hor, jsou na levé třetině, stezka je vede do hloubky.", seed=17)
    s.lavis([(22, 30), (578, 30), (578, 160), (22, 170)], NEBE, 0.4, (0, 0), False)
    hory = [(18, 168), (120, 104), (210, 160), (330, 80), (450, 162), (520, 130), (582, 160)]
    s.lomena(hory + [(582, 260), (18, 260)], "#b9c4c4", 0.1, fill="#b9c4c4")
    s.lomena([(300, 100), (330, 80), (362, 102), (344, 98), (330, 108), (316, 96)], closed=True, fill="#ffffff", w=1.4)
    s.krivka(hory, SEDA, 2)
    s.srafy([(330, 82), (448, 160), (390, 170)], 60, 7, op=0.3)
    les = [(18, 232), (160, 206), (300, 232), (440, 204), (582, 222)]
    s.lomena(les + [(582, 397), (18, 397)], "#b7bd8e", 0.1, fill="#b7bd8e")
    s.krivka(les, SEDA, 2)
    for x, z, v in ((44, 248, 56), (72, 250, 42), (470, 238, 46), (500, 244, 66), (536, 236, 50), (562, 250, 40)):
        smrk(s, x, z, v)
    stezka = [(96, 372), (190, 314), (250, 290), (330, 266), (392, 244), (420, 216), (432, 216), (428, 240),
              (398, 262), (350, 292), (320, 330), (330, 372)]
    s.lavis(stezka, "#ecdcae", 1.0, (0, 0))
    s.krivka(stezka[:6], w=2.8)
    s.krivka(stezka[6:], w=2.8)
    postava(s, 206, 332, 176, "#6c5537", "#c9604f", zady=True)
    s.tvar([(180, 196), (206, 186), (232, 196), (236, 240), (226, 258), (186, 258), (176, 240)], "#6f8a8a")
    s.tvar([(190, 232), (222, 232), (220, 252), (192, 252)], "#5a7474", 1.8)
    s.koncetina([(184, 190), (206, 182), (228, 190)], [13, 15, 13], "#d9c277")
    s.zem(302, 344, 46, 6)
    for x1, x2, f in ((284, 278, "#a5855a"), (326, 334, "#a5855a"), (274, 266, "#d8bd8e"), (314, 312, "#d8bd8e")):
        s.koncetina([(x1, 304), (x1 - 2, 324), (x2, 343)], [13, 8, 6], f, 1.4)
    s.koncetina([(270, 300), (252, 284), (256, 266)], [10, 8, 3], "#d8bd8e")
    s.tvar([(264, 298), (286, 288), (320, 292), (336, 302), (322, 318), (290, 314), (270, 316)], "#d8bd8e", 2.6)
    s.tvar([(322, 294), (330, 274), (348, 270), (356, 280), (368, 284), (366, 292), (348, 294), (336, 304)], "#d8bd8e", 2.4)
    s.tvar([(332, 276), (326, 256), (342, 268)], "#a5855a", 2)
    s.skvrna(348, 278, 2.6, 2.6)
    s.skvrna(367, 286, 3.6, 3.2)
    trsy(s, 40, 100, 366, 22, "#5e6a3a")
    trsy(s, 370, 580, 362, 28, "#5e6a3a")
    s.ramecek()
    s.tretiny()
    s.sipka((250, 150), (352, 150), TUZKA, 2)
    s.text(250, 136, "prostor před nimi", 20)
    s.text(568, 362, "stezka vede oko", 19, anchor="end")
    uloz(s, "015", "scena")

    def p(s, blesk):
        stez = [(196, 372), (262, 250), (352, 180), (398, 64), (468, 66), (424, 196), (338, 262), (290, 372)]
        s.lavis(stez, "#ecdcae", 0.7, (0, 0))
        s.krivka(stez[:4], SEDA, 2, dash="8 8")
        s.krivka(stez[4:], SEDA, 2, dash="8 8")
        s.slunce(64, 130, popis="slunce")
        s.kuzel((90, 140), (340, 215), 130)
        s.sipka((104, 146), (268, 204))
        s.sipka((108, 120), (288, 160))
        s.osoba(312, 214, -50, 19, "#c9604f")
        s.pes_shora(384, 196, -50, 0.82)
        s.fotak(212, 334, -55, "foťák 3–5 m", -82, 30)
        s.sipka((352, 160), (384, 112), TUZKA, 2.4)
        s.text(478, 132, "směr", 19)
        s.text(478, 156, "chůze", 19)
        if blesk:
            s.blesk(182, 318, -55)
            s.kuzel((200, 292), (340, 206), 110, BLESK, 0.36)
            s.sipka((204, 290), (292, 232), BLESK, 2.6, dash="9 8")
            s.text(372, 296, "blesk vyjasní", 19, BLESK)
            s.text(372, 320, "stíny zezadu", 19, BLESK)
            s.nastaveni("TTL −1,7 EV · na slunci HSS")

    plan("015", "na stezce", "Slunce šikmo z boku; s bleskem jemné vyjasnění postav z foťáku.", p, seed=18)


def pes_stoj(s, x, zem, m=1.0):
    """Pes z boku, hlavou vlevo, stojí ve sněhu."""
    t = lambda a, b: (x + a * m, zem - b * m)
    k = lambda pts, w, f: s.koncetina([t(*p) for p in pts], [i * m for i in w], f)
    tm, tm2 = "#6a5136", "#4b3a27"
    k([(-32, 70), (-24, 42), (-32, 22), (-26, 3)], [20, 12, 10, 10], tm2)
    k([(46, 70), (32, 42), (46, 22), (40, 3)], [30, 14, 10, 10], tm2)
    k([(70, 88), (98, 104), (112, 126), (108, 148)], [18, 16, 12, 3], tm)
    s.tvar([t(-70, 98), t(-36, 102), t(4, 94), t(48, 100), t(78, 86), t(74, 62), t(50, 54), t(10, 62),
            t(-30, 46), t(-60, 52), t(-76, 72)], tm, 3)
    k([(-54, 66), (-58, 38), (-64, 16), (-68, 3)], [28, 14, 11, 12], tm)
    k([(60, 76), (80, 46), (66, 22), (66, 3)], [38, 17, 11, 12], tm)
    s.tvar([t(-58, 94), t(-76, 120), t(-94, 140), t(-114, 134), t(-128, 122), t(-150, 118), t(-150, 104),
            t(-128, 98), t(-102, 92), t(-84, 70), t(-66, 56)], tm, 3)
    s.tvar([t(-70, 64), t(-52, 68), t(-42, 48), t(-62, 50)], "#e8dcc2", 1.4)
    s.tvar([t(-102, 136), t(-90, 166), t(-72, 154), t(-76, 122), t(-92, 120)], tm2, 2.6)
    s.tvar(s.ovalm(*t(-108, 122), 5 * m, 4 * m), "#1d140c", 1.6)
    s.skvrna(*t(-110, 123.5), 1.6 * m, 1.6 * m, "#ffffff")
    s.skvrna(*t(-150, 113), 7 * m, 6.5 * m)
    s.krivka([t(-146, 104), t(-128, 103), t(-116, 108)], w=2)
    s.koncetina([t(-92, 104), t(-74, 84), t(-60, 82)], [9 * m, 8 * m, 8 * m], "#b5473a")
    for a in range(-40, 62, 15):
        s.krivka([t(a, 92), t(a + 8, 84), t(a + 18, 82)], "#a98a62", 1.3, jit=0.4)
    for a in (-68, -26, 40, 66):
        s.tvar(s.ovalm(*t(a, 0), 13 * m, 4.5 * m), "#ffffff", 1.4, "#a9b6c4")


def k037():
    s = Skica("037 Scéna: pes ve sněhu", "Tmavý pes stojí v bílém sněhu na pravé třetině, dívá se doleva do volného prostoru.", seed=19)
    s.lavis([(22, 30), (578, 30), (578, 186), (22, 186)], NEBE, 0.5, (0, 0), False)
    kopec = [(18, 190), (140, 164), (300, 196), (450, 170), (582, 190)]
    s.lomena(kopec + [(582, 397), (18, 397)], "#ffffff", 0.1, fill="#ffffff")
    s.krivka(kopec, "#8d9aab", 1.8)
    for x, v in ((60, 70), (96, 92), (134, 58), (540, 46), (564, 62)):
        smrk(s, x, 186, v, "#8ea29a")
    s.lavis([(330, 322), (520, 316), (566, 336), (420, 350)], "#8fa9cc", 0.35, (0, 0))
    pes_stoj(s, 388, 318, 1.15)
    for a, b in (((30, 262), (200, 250)), ((60, 342), (220, 326)), ((300, 356), (500, 350))):
        s.krivka([a, ((a[0] + b[0]) / 2, a[1] + 8), b], "#9fb0c6", 1.8)
    for i in range(70):
        x, y = 30 + (i * 137) % 540, 34 + (i * 89) % 150
        s.skvrna(x, y, 2.6, 2.6, "#ffffff")
        s.oval(x, y, 2.8, 2.8, "#9fb0c6", 0.8)
    for x, y in ((500, 340), (536, 326), (560, 352)):
        s.tvar(s.ovalm(x, y, 9, 5), "#c6d3e4", 1.2, "#8d9aab")
    s.ramecek()
    s.tretiny()
    s.text(36, 362, "sníh bílý, ne šedý: +1 EV", 20)
    uloz(s, "037", "scena")

    def p(s, blesk):
        s.lavis([(150, 66), (470, 60), (500, 300), (120, 304)], "#cddbee", 0.45, (0, 0))
        for i in range(70):
            s.skvrna(150 + (i * 97) % 320, 74 + (i * 53) % 220, 2, 2, "#9fb0c6")
        s.slunce(62, 186, popis="nízké slunce")
        s.kuzel((90, 188), (320, 176), 130)
        s.sipka((106, 176), (256, 164))
        s.sipka((104, 208), (262, 204))
        s.pes_shora(318, 172, 115, 1.3, "#8a6d4a", "#5c4932")
        s.fotak(270, 326, -82, "foťák nízko", -96, 8)
        for a, b in (((430, 262), (366, 214)), ((412, 108), (354, 148))):
            s.sipka(a, b, SVETLO, 2.2, dash="7 7")
        s.text(420, 292, "sníh odráží", 19, SVETLO)
        s.text(420, 316, "do stínů", 19, SVETLO)
        if blesk:
            s.blesk(294, 328, -80)
            s.kuzel((300, 298), (318, 190), 90, BLESK, 0.4)
            s.sipka((301, 296), (312, 226), BLESK, 2.6, dash="8 7", hrot=11)
            s.text(350, 350, "jen lesk do očí", 19, BLESK)
            s.nastaveni("HSS · TTL −2 EV · ne, když sněží")

    plan("037", "pes ve sněhu", "Nízké slunce z boku a odraz sněhu; s bleskem jen jemný lesk do očí.", p, seed=20)


if __name__ == "__main__":
    for f in (k001, k007, k008, k009, k010, k011, k012, k013, k015, k037):
        f()
    print("hotovo")
