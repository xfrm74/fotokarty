#!/usr/bin/env python3
"""Kresby pilotních karet. Spuštění: python3 scripts/kresby_pilot.py"""
import math
from pathlib import Path

from skica import Skica, TUZKA, SVETLO, BLESK

KRESBY = Path(__file__).resolve().parent.parent / "kresby"
SEDA = "#8b8272"


def uloz(s, cislo, druh):
    s.uloz(KRESBY / f"{cislo}-{druh}.svg")


def vcela(s, x, y):
    """Včela z boku, hlavou vlevo."""
    s.oval(x + 62, y + 8, 46, 30, rot=14, fill="#ffe9b0")
    for dx in (48, 68, 88):
        s.krivka([(x + dx, y - 18), (x + dx + 7, y + 6), (x + dx - 2, y + 34)], w=8)
    s.oval(x + 6, y - 4, 28, 26, fill="#d9c9a4")
    s.srafy(s.ovalm(x + 6, y - 4, 27, 25), 70, 6)
    s.oval(x - 30, y + 4, 18, 22, rot=15, fill="#e8dfcb")
    s.skvrna(x - 36, y, 9, 14, rot=20)
    s.krivka([(x - 32, y - 16), (x - 52, y - 40), (x - 78, y - 36)], w=2.4)
    s.krivka([(x - 24, y - 18), (x - 34, y - 48), (x - 56, y - 58)], w=2.4)
    s.krivka([(x + 2, y - 26), (x + 40, y - 92), (x + 104, y - 90), (x + 70, y - 46), (x + 14, y - 24)],
             w=2, fill="#ffffff")
    s.krivka([(x + 14, y - 30), (x + 56, y - 68), (x + 92, y - 82)], w=1)
    s.krivka([(x - 8, y + 16), (x - 24, y + 46), (x - 46, y + 56)], w=3)
    s.krivka([(x + 12, y + 20), (x + 8, y + 50), (x - 8, y + 68)], w=3)
    s.krivka([(x + 26, y + 18), (x + 46, y + 44), (x + 44, y + 66)], w=3)


def k001():
    s = Skica("001 Scéna: včela na květu", "Včela z boku sedí na květu, oko na horní třetině, pozadí rozostřené.", seed=1)
    for cx, cy, r in ((470, 110, 46), (540, 210, 28), (90, 90, 34), (420, 60, 18)):
        s.oval(cx, cy, r, r, "#b9b09c", 1.6, dash="4 9")
    # květ
    cx, cy = 250, 298
    for a in (-178, -150, -122, -90, -58, -30, -2, 28, 152):
        u = math.radians(a)
        s.oval(cx + 112 * math.cos(u), cy + 45 * math.sin(u), 64, 17,
               rot=math.degrees(math.atan2(45 * math.sin(u), 112 * math.cos(u))), fill="#fbf7ee")
    s.oval(cx, cy, 74, 30, fill="#e9cf87")
    s.srafy(s.ovalm(cx, cy, 70, 27), 60, 8)
    s.krivka([(cx + 6, cy + 44), (cx + 14, cy + 70), (cx + 2, cy + 90)], w=7)
    vcela(s, 236, 212)
    s.ramecek()
    s.tretiny()
    s.sipka((140, 130), (192, 196), TUZKA, 2)
    s.text(36, 84, "oko ostré,")
    s.text(36, 110, "na třetině")
    s.text(560, 368, "pozadí daleko = hladké", 19, anchor="end")
    uloz(s, "001", "scena")

    s = Skica("001 Plán světla: včela na květu", "Pohled shora: slunce zboku zezadu pod 90 až 120 stupni od foťáku, bílá deska naproti.", seed=2)
    s.text(300, 34, "pohled shora", 18, SEDA, "middle")
    for i in range(6):
        u = math.radians(60 * i)
        s.oval(300 + 24 * math.cos(u), 200 + 24 * math.sin(u), 17, 10, rot=60 * i, fill="#f3ead2")
    s.skvrna(300, 200, 14, 11)
    s.text(300, 148, "včela", 19, anchor="middle")
    s.fotak(300, 340, -90, "foťák", 0, 50)
    s.cara((300, 305), (300, 232), SEDA, 1.6, dash="6 8")
    s.slunce(80, 150, popis="slunce")
    s.sipka((122, 160), (260, 195))
    s.oblouk(300, 200, 78, 92, 195, SVETLO, 2)
    s.text(150, 286, "90–120°", 21, SVETLO)
    s.deska((478, 160), (492, 248), (490, 288), "bílý papír")
    s.sipka((466, 206), (352, 203), SVETLO, 2.2, dash="8 8")
    uloz(s, "001", "svetlo")


def pes_beh(s, x, y):
    """Pes v trysku běžící vlevo, všechny nohy ve vzduchu."""
    telo = [(x - 70, y - 30), (x - 30, y - 34), (x + 30, y - 26), (x + 80, y - 30),
            (x + 112, y - 12), (x + 100, y + 16), (x + 62, y + 14), (x + 20, y + 34),
            (x - 34, y + 36), (x - 66, y + 20)]
    s.krivka(telo, closed=True, fill="#dccbab", w=3)
    s.srafy([(x - 40, y + 14), (x + 90, y + 2), (x + 70, y + 16), (x + 20, y + 34), (x - 30, y + 34)], 50, 8)
    # krk a hlava
    s.krivka([(x - 70, y - 30), (x - 96, y - 58), (x - 122, y - 62), (x - 140, y - 46),
              (x - 168, y - 38), (x - 166, y - 24), (x - 134, y - 22), (x - 108, y - 8),
              (x - 66, y + 20)], w=3, fill="#dccbab")
    s.krivka([(x - 112, y - 60), (x - 92, y - 84), (x - 70, y - 76), (x - 90, y - 58), (x - 108, y - 52)],
             w=2.6, closed=True, fill="#b79d74")
    s.skvrna(x - 129, y - 46, 4.5, 4.5)
    s.skvrna(x - 168, y - 34, 7, 6)
    s.krivka([(x - 150, y - 22), (x - 140, y - 6), (x - 128, y - 20)], w=2.6, fill="#e9a79a")
    # nohy
    s.krivka([(x - 52, y + 24), (x - 96, y + 46), (x - 138, y + 40), (x - 152, y + 46)], w=9)
    s.krivka([(x - 24, y + 34), (x - 56, y + 68), (x - 96, y + 76), (x - 106, y + 86)], w=7)
    s.krivka([(x + 84, y + 10), (x + 134, y + 34), (x + 166, y + 24), (x + 186, y + 30)], w=9)
    s.krivka([(x + 66, y + 14), (x + 90, y + 58), (x + 130, y + 68), (x + 138, y + 80)], w=7)
    s.krivka([(x + 108, y - 16), (x + 144, y - 50), (x + 184, y - 56)], w=8)


def k007():
    s = Skica("007 Scéna: pes v běhu", "Pes letí trávou zprava doleva, před ním volný prostor, foťák v úrovni psích očí.", seed=3)
    s.krivka([(18, 190), (160, 178), (330, 196), (470, 180), (582, 190)], SEDA, 1.8)
    pes_beh(s, 370, 222)
    for x in range(40, 580, 34):
        h = 14 + (x * 7) % 17
        s.cara((x, 348), (x - 8, 348 - h), w=1.8)
        s.cara((x + 6, 348), (x + 12, 348 - h * 0.7), w=1.6)
    for yy in (196, 228, 262):
        s.cara((556, yy), (578, yy), SEDA, 2)
    s.ramecek()
    s.sipka((182, 134), (62, 134), TUZKA, 2.4)
    s.text(40, 106, "sem poběží: nech místo")
    uloz(s, "007", "scena")

    s = Skica("007 Plán světla: pes v běhu", "Pohled shora: slunce za zády fotografa mírně zboku, pes běží šikmo k foťáku.", seed=4)
    s.text(300, 34, "pohled shora", 18, SEDA, "middle")
    s.pes_shora(360, 130, 140, 1.1)
    s.sipka((330, 155), (236, 234), TUZKA, 2.6, dash="10 8")
    s.text(430, 122, "pes běží")
    s.text(430, 148, "šikmo k vám")
    s.fotak(196, 318, -45, "foťák (v podřepu)", 10, 66)
    s.slunce(72, 368, popis=None)
    s.sipka((108, 332), (246, 224), SVETLO, 3)
    s.sipka((126, 372), (330, 190), SVETLO, 3)
    s.text(30, 272, "slunce", 19, SVETLO)
    s.text(30, 296, "za zády", 19, SVETLO)
    uloz(s, "007", "svetlo")


def hlava_psa(s, x, y):
    """Hlava psa zepředu."""
    s.krivka([(x - 74, y - 70), (x - 128, y - 88), (x - 140, y - 20), (x - 112, y + 40), (x - 82, y + 4)],
             w=3, closed=True, fill="#b79d74")
    s.krivka([(x + 74, y - 70), (x + 128, y - 88), (x + 140, y - 20), (x + 112, y + 40), (x + 82, y + 4)],
             w=3, closed=True, fill="#b79d74")
    s.krivka([(x, y - 104), (x + 66, y - 88), (x + 90, y - 26), (x + 66, y + 30), (x + 48, y + 80),
              (x, y + 100), (x - 48, y + 80), (x - 66, y + 30), (x - 90, y - 26), (x - 66, y - 88)],
             w=3, closed=True, fill="#e6d8bd")
    s.srafy([(x + 30, y - 90), (x + 84, y - 40), (x + 66, y + 28), (x + 50, y + 76), (x + 34, y + 30)], 60, 8)
    for d in (-38, 38):
        s.oval(x + d, y - 28, 15, 11, fill="#4a3826")
        s.skvrna(x + d, y - 28, 7, 8)
        s.skvrna(x + d - 4, y - 32, 3.4, 3.4, "#ffffff")
        s.krivka([(x + d - 22, y - 44), (x + d, y - 52), (x + d + 22, y - 44)], w=2)
    s.oval(x, y + 30, 58, 50, fill="#f3ead6")
    s.krivka([(x - 24, y + 8), (x, y), (x + 24, y + 8), (x + 16, y + 30), (x, y + 36), (x - 16, y + 30)],
             closed=True, fill=TUZKA)
    s.skvrna(x - 8, y + 10, 6, 3.5, "#ffffff", op=0.8)
    s.cara((x, y + 36), (x, y + 52))
    s.krivka([(x - 34, y + 50), (x - 14, y + 62), (x, y + 52), (x + 14, y + 62), (x + 34, y + 50)], w=2.6)
    s.krivka([(x - 16, y + 62), (x, y + 92), (x + 16, y + 62)], w=2.4, fill="#e9a79a")
    for d in (-1, 1):
        for k in (0, 1, 2):
            s.skvrna(x + d * (22 + k * 8), y + 40 + (k % 2) * 7, 1.8, 1.8)


def k008():
    s = Skica("008 Scéna: portrét psa zblízka", "Hlava psa zepředu vyplňuje záběr, oči na horní třetině.", seed=5)
    for cx, cy, r in ((90, 100, 40), (510, 130, 52), (70, 300, 24)):
        s.oval(cx, cy, r, r, "#b9b09c", 1.6, dash="4 9")
    s.krivka([(188, 372), (208, 300), (262, 296)], w=3)
    s.krivka([(412, 372), (392, 300), (338, 296)], w=3)
    hlava_psa(s, 300, 208)
    s.ramecek()
    s.tretiny()
    s.text(32, 62, "ostři na bližší oko")
    s.sipka((190, 74), (252, 166), TUZKA, 2)
    s.text(568, 362, "foťák v úrovni očí", 19, anchor="end")
    uloz(s, "008", "scena")

    s = Skica("008 Plán světla: portrét psa", "Pohled shora: velké okno nebo otevřený stín z boku pod 45 stupni, pozadí daleko za psem.", seed=6)
    s.text(300, 34, "pohled shora", 18, SEDA, "middle")
    s.cara((180, 62), (440, 62), SEDA, 4)
    s.text(460, 68, "pozadí ≥ 2 m", 19)
    s.pes_shora(310, 190, 90, 1.25)
    s.fotak(310, 330, -90, "foťák", 0, 52)
    s.cara((34, 150), (100, 300), SVETLO, 8)
    s.cara((50, 143), (116, 293), SVETLO, 2.5)
    s.text(30, 122, "okno / stín", 19, SVETLO)
    s.sipka((98, 210), (262, 204))
    s.sipka((120, 270), (268, 228))
    s.oblouk(310, 215, 62, 92, 178)
    s.text(206, 306, "45°", 21, SVETLO)
    s.deska((500, 180), (500, 280), (504, 316), "deska (volitelně)")
    uloz(s, "008", "svetlo")


def clovek(s, x, y, m=1.0, vlasy="#8a6f4d", saty="#d9d2c2", usmev=True):
    """Poprsí člověka zepředu; (x, y) = střed hlavy."""
    t = lambda u, v: (x + u * m, y + v * m)
    s.krivka([t(-84, 150), t(-72, 80), t(-24, 58), t(0, 64), t(24, 58), t(72, 80), t(84, 150)],
             w=3, fill=saty)
    s.cara(t(-13, 34), t(-15, 60))
    s.cara(t(13, 34), t(15, 60))
    s.krivka([t(0, -48), t(30, -34), t(34, 4), t(18, 34), t(0, 42), t(-18, 34), t(-34, 4), t(-30, -34)],
             closed=True, fill="#f3e3cc", w=2.8)
    s.krivka([t(-36, 14), t(-44, -30), t(-18, -58), t(22, -58), t(46, -28), t(38, 18),
              t(30, -18), t(6, -36), t(-24, -22)], closed=True, fill=vlasy, w=2.4)
    for d in (-13, 13):
        s.skvrna(*t(d, -4), 3.6 * m, 3 * m)
        s.cara(t(d - 8, -14), t(d + 8, -14), w=1.6)
    s.krivka([t(1, -2), t(-3, 12), t(4, 14)], w=1.6)
    if usmev:
        s.krivka([t(-11, 22), t(0, 27), t(11, 22)], w=2.2)


def k009():
    s = Skica("009 Scéna: portrét ve světle z okna", "Polopostava natočená k oknu vlevo, druhá strana tváře v měkkém stínu.", seed=7)
    s.lomena([(40, 40), (132, 62), (132, 290), (40, 330)], closed=True, fill="#fff0cc")
    s.cara((86, 51), (86, 310))
    s.cara((40, 185), (132, 176))
    s.srafy([(440, 30), (582, 30), (582, 372), (440, 372)], 45, 14, op=0.35)
    clovek(s, 350, 156, 1.45)
    s.srafy([(362, 98), (396, 126), (398, 162), (374, 204), (356, 214), (368, 170), (370, 130)], 60, 6, op=0.75)
    s.ramecek()
    s.tretiny()
    s.sipka((140, 130), (284, 148), SVETLO, 3)
    s.sipka((140, 205), (270, 236), SVETLO, 3)
    s.text(150, 110, "světlo", 19, SVETLO)
    s.text(568, 60, "tmavší pozadí", 19, anchor="end")
    uloz(s, "009", "scena")

    s = Skica("009 Plán světla: portrét u okna", "Pohled shora: okno vlevo, člověk 1 metr od okna, foťák pod 45 až 90 stupni, deska na stinné straně.", seed=8)
    s.text(300, 34, "pohled shora", 18, SEDA, "middle")
    s.cara((40, 70), (40, 330), TUZKA, 5)
    s.cara((40, 130), (40, 260), SVETLO, 11)
    s.text(56, 100, "okno", 20, SVETLO)
    s.osoba(250, 180, 135)
    s.fotak(230, 340, -83, "foťák", 0, 52)
    for a, b in (((54, 150), (222, 174)), ((54, 200), (226, 190)), ((54, 250), (228, 202))):
        s.sipka(a, b)
    s.cara((44, 290), (250, 290), SEDA, 1.6, dash="5 6")
    s.text(120, 318, "≈ 1 m", 19, SEDA)
    s.deska((368, 130), (380, 244), (424, 282), "bílá deska")
    s.sipka((358, 188), (282, 186), SVETLO, 2.2, dash="8 8")
    s.blesk(510, 340, -125)
    s.sipka((488, 308), (442, 244), BLESK, 2.4, dash="8 8", hrot=11)
    s.text(578, 390, "blesk jen do stropu", 18, BLESK, "end")
    uloz(s, "009", "svetlo")


def k010():
    s = Skica("010 Scéna: rodina u stolu večer", "Čtyři lidé kolem stolu pod lampou, lampa nahoře, stůl tvoří popředí.", seed=9)
    s.cara((300, 36), (300, 70), w=2)
    s.lomena([(276, 70), (324, 70), (356, 108), (244, 108)], closed=True, fill="#ffd98a")
    for b in ((150, 232), (232, 262), (368, 262), (450, 232)):
        s.cara((300 + (b[0] - 300) * 0.25, 114), b, SVETLO, 1.6, dash="4 10")
    clovek(s, 128, 190, 0.85, "#6c5537", "#cfc6b3")
    clovek(s, 250, 164, 0.72, "#b98f55", "#d9d2c2")
    clovek(s, 358, 160, 0.78, "#8b8272", "#c4bba8")
    clovek(s, 478, 196, 0.66, "#c99a5b", "#dcd5c6")
    s.lomena([(60, 290), (540, 290), (582, 340), (18, 340)], closed=True, fill="#e3d3b4")
    s.lomena([(18, 340), (582, 340), (582, 372), (18, 372)], closed=True, fill="#cdb993")
    s.oval(190, 318, 40, 11, fill="#fbf7ee")
    s.oval(404, 316, 40, 11, fill="#fbf7ee")
    s.lomena([(284, 282), (316, 282), (322, 318), (278, 318)], closed=True, fill="#fbf7ee")
    s.ramecek()
    s.text(34, 66, "čekej na smích")
    s.text(566, 66, "lampa v obraze", 19, anchor="end")
    uloz(s, "010", "scena")

    s = Skica("010 Plán světla: rodina u stolu", "Pohled z boku: lampa nad stolem a blesk mířící do stropu za fotografem.", seed=10)
    s.text(578, 404, "pohled z boku", 18, SEDA, "end")
    s.cara((20, 50), (580, 50), TUZKA, 4)
    s.text(24, 36, "strop (bílý)", 18, SEDA)
    s.cara((390, 52), (390, 132), w=2)
    s.lomena([(372, 132), (408, 132), (426, 162), (354, 162)], closed=True, fill="#ffd98a")
    for b in ((320, 250), (390, 262), (460, 250)):
        s.sipka((390 + (b[0] - 390) * 0.3, 170), b, SVETLO, 2.4)
    s.cara((300, 282), (490, 282), TUZKA, 6)
    s.cara((318, 284), (318, 372))
    s.cara((472, 284), (472, 372))
    for x in (282, 510):
        s.oval(x, 200, 20, 22, fill="#efe6d6")
        s.krivka([(x, 222), (x + (4 if x < 390 else -4), 262), (x, 306)], w=10)
    s.cara((20, 374), (580, 374), w=2)
    s.fotak(108, 232, 8, "foťák", -10, 56)
    s.blesk(106, 196, -112)
    s.sipka((94, 166), (62, 62), BLESK, 3)
    s.sipka((74, 58), (256, 176), BLESK, 2.6, dash="10 8")
    s.text(96, 108, "blesk do stropu", 19, BLESK)
    s.text(440, 116, "lampa", 19, SVETLO)
    uloz(s, "010", "svetlo")


def postava(s, x, zem, v, vlasy="#8a6f4d", saty="#d9d2c2", zady=False):
    """Celá stojící postava výšky v."""
    u = v / 100
    t = lambda a, b: (x + a * u, zem - b * u)
    for d in (-1, 1):
        s.cara(t(d * 5, 45), t(d * 8, 0), w=3 + 2.4 * u)
    s.lomena([t(-13, 45), t(-14, 74), t(-6, 80), t(6, 80), t(14, 74), t(13, 45)], closed=True, fill=saty)
    s.oval(*t(0, 89), 8.5 * u, 10 * u, fill="#f3e3cc")
    if zady:
        s.oval(*t(0, 89), 8.8 * u, 10.2 * u, fill=vlasy)
        return
    s.krivka([t(-9, 90), t(-7, 99), t(0, 101), t(8, 98), t(10, 89), t(3, 95)], closed=True, fill=vlasy)
    for d in (-3, 3):
        s.skvrna(*t(d, 89), 1.3 * u, 1.1 * u)
    s.krivka([t(-3.5, 84), t(0, 82.5), t(3.5, 84)], w=1.4)


def k011():
    s = Skica("011 Scéna: skupinová fotka venku", "Skupina ve dvou mírných obloucích, hlavy v různé výšce, rezerva po stranách.", seed=11)
    s.krivka([(18, 196), (130, 150), (250, 184), (390, 140), (500, 176), (582, 160)], SEDA, 1.8)
    s.cara((18, 318), (582, 318), SEDA, 1.8)
    for x, v, vl, sa in ((138, 176, "#6c5537", "#c4bba8"), (214, 196, "#b98f55", "#dcd5c6"),
                         (298, 210, "#8b8272", "#b9ae97"), (382, 190, "#c99a5b", "#dcd5c6"),
                         (460, 172, "#6c5537", "#c4bba8")):
        postava(s, x, 322, v, vl, sa)
    for x, v, vl in ((178, 118, "#c99a5b"), (340, 126, "#6c5537"), (422, 104, "#b98f55")):
        postava(s, x, 352, v, vl, "#efe6d6")
    s.ramecek()
    for a, b in (((30, 92), (92, 92)), ((570, 92), (508, 92))):
        s.sipka(a, b, TUZKA, 2)
    s.text(300, 70, "nech okraj po stranách", 20, anchor="middle")
    uloz(s, "011", "scena")

    s = Skica("011 Plán světla: skupina venku", "Pohled shora: skupina v mírném oblouku, slunce šikmo zezadu nebo stín, blesk u foťáku na vyjasnění.", seed=12)
    s.text(578, 34, "pohled shora", 18, SEDA, "end")
    for i, x in enumerate((180, 240, 300, 360, 420)):
        s.osoba(x, 150 + 26 - ((i - 2) ** 2) * 6.5, 90, 15)
    for x in (210, 330, 390):
        s.osoba(x, 216 - abs(x - 300) * 0.12, 90, 11)
    s.fotak(300, 350, -90, None)
    s.text(344, 376, "foťák 4–6 m", 19)
    s.cara((282, 320), (170, 226), SEDA, 1.4, dash="5 7")
    s.cara((318, 320), (430, 226), SEDA, 1.4, dash="5 7")
    s.slunce(62, 58)
    s.sipka((96, 78), (176, 130))
    s.text(30, 136, "slunce", 19, SVETLO)
    s.text(30, 160, "šikmo zezadu", 19, SVETLO)
    s.blesk(262, 346, -90)
    s.sipka((258, 310), (248, 244), BLESK, 2.4, dash="9 8")
    s.text(40, 350, "blesk −1 EV", 19, BLESK)
    uloz(s, "011", "svetlo")


def k012():
    s = Skica("012 Scéna: portrét v protisvětle", "Hlava a ramena, nízké slunce za hlavou kreslí zářivý obrys vlasů.", seed=13)
    s.cara((18, 270), (582, 262), SEDA, 1.8)
    s.slunce(452, 92, 30)
    for cx, cy, r in ((80, 110, 30), (140, 70, 18), (520, 230, 26), (84, 240, 14)):
        s.oval(cx, cy, r, r, SVETLO, 1.6, dash="4 8")
    clovek(s, 300, 176, 1.55, "#8a6f4d", "#c9c0ac")
    s.srafy([(264, 140), (336, 140), (344, 188), (300, 238), (256, 188)], 45, 9, op=0.25)
    s.krivka([(234, 170), (232, 118), (266, 82), (318, 80), (368, 122), (372, 190)], SVETLO, 6)
    s.krivka([(188, 396), (204, 302), (262, 266)], SVETLO, 5)
    s.krivka([(412, 372), (394, 302), (338, 266)], SVETLO, 5)
    s.ramecek()
    s.tretiny()
    s.text(32, 58, "zářivý obrys vlasů")
    s.sipka((220, 68), (262, 90), TUZKA, 2)
    s.text(36, 362, "tvář o 1 EV přidat", 19)
    uloz(s, "012", "scena")

    s = Skica("012 Plán světla: protisvětlo", "Pohled z boku: nízké slunce za člověkem, deska zdola vrací světlo do tváře, blesk u foťáku jako doplněk.", seed=14)
    s.text(578, 404, "pohled z boku", 18, SEDA, "end")
    s.cara((20, 374), (580, 374), w=2)
    s.slunce(534, 98, popis="nízké slunce", dy=62)
    s.sipka((500, 112), (354, 178))
    s.text(392, 122, "10–30°", 20, SVETLO)
    s.cara((344, 186), (500, 186), SEDA, 1.4, dash="5 7")
    s.oblouk(330, 190, 120, -26, -2)
    s.oval(310, 196, 24, 27, fill="#efe6d6")
    s.cara((287, 196), (278, 200))
    s.krivka([(314, 224), (316, 270), (312, 310)], w=14)
    s.cara((312, 310), (300, 372), w=6)
    s.cara((312, 310), (330, 372), w=6)
    s.fotak(104, 208, 0, "foťák", 0, 50)
    s.deska((196, 330), (268, 356), (190, 402), "deska nízko")
    s.sipka((236, 332), (286, 232), SVETLO, 2.4, dash="9 8")
    s.blesk(102, 178, 0)
    s.sipka((140, 180), (264, 192), BLESK, 2.2, dash="8 9")
    s.text(48, 132, "blesk −2 EV", 19, BLESK)
    uloz(s, "012", "svetlo")


def k013():
    s = Skica("013 Scéna: panorama z hřebene", "Vrstvy hřebenů, horizont na horní třetině, kameny v popředí a cesta vedoucí do hloubky.", seed=15)
    hr = [
        ([(18, 150), (90, 112), (150, 138), (236, 96), (330, 136), (420, 108), (500, 140), (582, 118)], "#eae6dc", SEDA, 1.8),
        ([(18, 190), (110, 156), (200, 188), (300, 150), (390, 196), (480, 166), (582, 184)], "#d9d2c2", SEDA, 2.2),
        ([(18, 246), (100, 206), (210, 244), (300, 228), (420, 250), (500, 212), (582, 232)], "#c4bba8", TUZKA, 2.6),
    ]
    for pts, f, b, w in hr:
        s.lomena(pts + [(582, 372), (18, 372)], f, 0.1, fill=f)
        s.krivka(pts, b, w, jit=0.8)
    zeme = [(18, 300), (130, 280), (260, 318), (380, 306), (500, 290), (582, 300)]
    s.lomena(zeme + [(582, 372), (18, 372)], "#e8dcc0", 0.1, fill="#e8dcc0")
    s.krivka(zeme, w=3)
    s.lomena([(32, 366), (56, 312), (118, 296), (170, 332), (176, 366)], closed=True, fill="#b7ac95")
    s.srafy([(118, 298), (170, 332), (176, 366), (118, 366)], 55, 8)
    s.krivka([(330, 372), (372, 338), (330, 314), (368, 288), (352, 262), (366, 240)], w=2.4)
    s.krivka([(420, 372), (414, 338), (366, 316), (390, 288), (366, 262), (370, 240)], w=2.4)
    s.ramecek()
    s.tretiny()
    s.text(32, 64, "vzdálené vrstvy světlejší")
    s.text(184, 356, "popředí", 20)
    uloz(s, "013", "scena")

    s = Skica("013 Plán světla: panorama", "Pohled shora: nízké slunce z boku pod 90 stupni, foťák na 20 až 35 mm, úhel záběru.", seed=16)
    s.text(578, 404, "pohled shora", 18, SEDA, "end")
    for y, f in ((70, 1.8), (112, 2.4), (154, 3)):
        s.krivka([(150, y + 14), (230, y - 12), (300, y + 8), (380, y - 14), (470, y + 12)], SEDA, f)
    s.fotak(300, 330, -90, "foťák", 0, 52)
    s.cara((290, 296), (146, 112), SEDA, 1.6, dash="7 8")
    s.cara((310, 296), (466, 112), SEDA, 1.6, dash="7 8")
    s.slunce(64, 300, popis="nízké slunce")
    for y in (240, 272, 208):
        s.sipka((108, y), (216, y - 4))
    s.oblouk(300, 320, 66, 182, 268)
    s.text(204, 372, "90°", 21, SVETLO, "middle")
    s.text(424, 280, "stíny dělají")
    s.text(424, 306, "tvar kopcům")
    uloz(s, "013", "svetlo")


def k015():
    s = Skica("015 Scéna: parťák na stezce", "Člověk s batohem a pes jdou po stezce do hor, jsou na levé třetině, stezka je vede do hloubky.", seed=17)
    s.krivka([(18, 168), (120, 104), (210, 160), (330, 80), (450, 162), (520, 130), (582, 160)], SEDA, 2)
    s.srafy([(330, 82), (448, 160), (390, 170)], 60, 8, op=0.3)
    s.krivka([(18, 232), (160, 206), (300, 232), (440, 204), (582, 222)], SEDA, 2)
    s.krivka([(96, 372), (190, 314), (250, 290), (330, 266), (392, 244), (420, 216)], w=2.8)
    s.krivka([(330, 372), (320, 330), (350, 292), (398, 262), (428, 240), (432, 216)], w=2.8)
    postava(s, 206, 330, 172, "#6c5537", "#c4bba8", zady=True)
    s.oval(206, 220, 26, 38, fill="#a9966f")
    s.cara((186, 210), (226, 210), w=1.8)
    pes = [(266, 300), (288, 292), (320, 296), (332, 308), (318, 318), (284, 316)]
    s.krivka(pes, closed=True, fill="#dccbab", w=2.8)
    s.oval(340, 282, 13, 12, fill="#dccbab")
    s.krivka([(330, 274), (324, 258), (340, 270)], closed=True, fill="#b79d74")
    s.oval(353, 286, 7, 5, fill="#dccbab")
    s.skvrna(343, 279, 2.6, 2.6)
    for x1, x2 in ((274, 268), (288, 294), (316, 310), (326, 334)):
        s.cara((x1, 312), (x2, 344), w=4)
    s.krivka([(268, 298), (252, 282), (258, 268)], w=4)
    s.ramecek()
    s.tretiny()
    s.sipka((250, 150), (352, 150), TUZKA, 2)
    s.text(250, 134, "prostor před nimi", 20)
    s.text(568, 362, "stezka vede oko", 19, anchor="end")
    uloz(s, "015", "scena")

    s = Skica("015 Plán světla: na stezce", "Pohled shora: slunce šikmo z boku, člověk a pes jdou od foťáku šikmo doprava.", seed=18)
    s.text(578, 404, "pohled shora", 18, SEDA, "end")
    s.krivka([(206, 330), (268, 240), (360, 170), (400, 64)], SEDA, 2, dash="8 8")
    s.krivka([(282, 350), (334, 260), (422, 190), (466, 70)], SEDA, 2, dash="8 8")
    s.osoba(312, 214, -50)
    s.pes_shora(378, 204, -50, 0.75)
    s.fotak(210, 348, -55, "foťák 3–5 m", -10, 58)
    s.slunce(64, 130, popis="slunce")
    s.sipka((104, 146), (272, 204))
    s.sipka((108, 120), (290, 160))
    s.sipka((342, 182), (380, 128), TUZKA, 2.4)
    s.text(474, 130, "směr", 19)
    s.text(474, 154, "chůze", 19)
    uloz(s, "015", "svetlo")


def pes_stoj(s, x, zem, m=1.0):
    """Pes z boku, hlavou vlevo, stojí ve sněhu."""
    t = lambda a, b: (x + a * m, zem - b * m)
    for a1, a2 in ((-52, -62), (-30, -26), (42, 34), (62, 72)):
        s.krivka([t(a1, 66), t((a1 + a2) / 2, 30), t(a2, 4)], w=9 * m)
    s.krivka([t(-66, 96), t(-10, 98), t(48, 96), t(78, 80), t(66, 56), t(14, 52), t(-44, 50), t(-70, 66)],
             closed=True, fill="#7d6648", w=3)
    s.srafy([t(-50, 70), t(60, 72), t(14, 52), t(-44, 50)], 50, 8, op=0.6)
    s.krivka([t(-66, 96), t(-80, 128), t(-106, 138), t(-124, 122), t(-148, 114), t(-146, 102),
              t(-114, 96), t(-96, 92), t(-70, 66)], fill="#7d6648", w=3)
    s.krivka([t(-96, 134), t(-82, 160), t(-70, 150), t(-78, 120)], closed=True, fill="#5c4932")
    s.skvrna(*t(-108, 122), 4 * m, 4 * m)
    s.skvrna(*t(-147, 110), 7 * m, 6 * m)
    s.krivka([t(74, 90), t(106, 112), t(112, 140)], w=8 * m)


def k037():
    s = Skica("037 Scéna: pes ve sněhu", "Tmavý pes stojí v bílém sněhu na pravé třetině, dívá se doleva do volného prostoru.", seed=19)
    s.krivka([(18, 190), (140, 164), (300, 196), (450, 170), (582, 190)], SEDA, 1.8)
    for x, v in ((60, 64), (96, 86), (132, 56)):
        s.lomena([(x, 180 - v), (x - 18, 178), (x + 18, 178)], SEDA, 1.8, True, "#d9d2c2")
    pes_stoj(s, 388, 318, 1.15)
    for a, b in (((240, 322), (540, 318)), ((60, 346), (200, 330)), ((300, 352), (480, 346))):
        s.krivka([a, ((a[0] + b[0]) / 2, a[1] + 10), b], SEDA, 1.8)
    for i in range(46):
        x, y = 30 + (i * 137) % 540, 34 + (i * 89) % 260
        s.skvrna(x, y, 2.2, 2.2, "#b0a794")
    for x, y in ((520, 340), (552, 326), (568, 350)):
        s.oval(x, y, 7, 5, SEDA, 1.8)
    s.ramecek()
    s.tretiny()
    s.text(36, 362, "sníh bílý, ne šedý: +1 EV", 20)
    uloz(s, "037", "scena")

    s = Skica("037 Plán světla: pes ve sněhu", "Pohled shora: nízké slunce z boku, sníh odráží světlo zdola jako velká deska.", seed=20)
    s.text(578, 404, "pohled shora", 18, SEDA, "end")
    for i in range(70):
        s.skvrna(150 + (i * 97) % 320, 70 + (i * 53) % 230, 2, 2, "#c3bba9")
    s.pes_shora(318, 180, 115, 1.25)
    s.fotak(270, 344, -82, "foťák nízko", 0, 52)
    s.slunce(62, 196, popis="nízké slunce")
    s.sipka((106, 190), (262, 172))
    s.sipka((104, 216), (268, 208))
    for a, b in (((430, 270), (372, 226)), ((410, 118), (356, 156))):
        s.sipka(a, b, SVETLO, 2.2, dash="7 7")
    s.text(418, 300, "sníh odráží", 19, SVETLO)
    s.text(418, 324, "a vyjasní stíny", 19, SVETLO)
    uloz(s, "037", "svetlo")


if __name__ == "__main__":
    for f in (k001, k007, k008, k009, k010, k011, k012, k013, k015, k037):
        f()
    print("hotovo")
