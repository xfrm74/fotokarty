#!/usr/bin/env python3
"""Kresby 1. dávky karet. Spuštění: python3 scripts/kresby_davka01.py"""
import math

from skica import Skica, TUZKA, SVETLO, BLESK
from kresby_pilot import (uloz, plan, rozostreni, trsy, smrk, clovek, postava, pes_beh, hlava_psa,
                          SEDA, ZELEN, NEBE, PLET, STIN)


def pozadi(s, nahore, dole, y=270, o1=0.35, o2=0.32):
    s.lavis([(22, 30), (578, 30), (578, y), (22, y + 6)], nahore, o1, (0, 0), False)
    s.lavis([(22, y), (578, y - 6), (580, 396), (20, 396)], dole, o2, (0, 0), False)


def konec(s, cislo, tretiny=True):
    s.ramecek()
    if tretiny:
        s.tretiny()
    uloz(s, cislo, "scena")


def stativ(s, x, y, zem=370):
    for dx in (-22, 0, 22):
        s.cara((x, y), (x + dx, zem), w=3)


# --- 014 vrcholy ve vrstvách ----------------------------------------------
def k014():
    s = Skica("014 Scéna: vzdálené vrcholy ve vrstvách", "Výřez dlouhým ohniskem: hřebeny za sebou, čím dál, tím světlejší.", seed=21)
    pozadi(s, "#f3d9a8", "#f3d9a8")
    s.slunce(470, 92, 24)
    for y, f, op in ((168, "#c9d3da", .9), (214, "#a9b9c4", .9), (262, "#8a9c9b", .95), (312, "#6f8267", .95)):
        pts = [(18, y + 18), (110, y - 30 + (y % 40)), (190, y + 8), (300, y - 36 + (y % 30)), (400, y + 14),
               (500, y - 22), (582, y + 4)]
        s.lavis(pts + [(582, 397), (18, 397)], f, op, (0, 0))
        s.krivka(pts, SEDA if y < 260 else TUZKA, 1.6 if y < 260 else 2.6)
    for x in (60, 84, 112, 500, 528, 552):
        smrk(s, x, 372, 44, "#54664a")
    s.text(32, 62, "135–200 mm vrstvy stlačí")
    konec(s, "014")

    def p(s, blesk):
        for y, c in ((80, "#c9d3da"), (130, "#a9b9c4"), (180, "#8a9c9b")):
            pts = [(120, y + 10), (210, y - 14), (300, y + 6), (390, y - 16), (480, y + 8)]
            s.lavis(pts + [(480, y + 24), (120, y + 24)], c, .65, (0, 0))
            s.krivka(pts, SEDA, 2)
        s.slunce(60, 150, popis="nízké slunce")
        s.kuzel((86, 148), (330, 130), 150)
        s.sipka((104, 140), (210, 128))
        s.fotak(300, 334, -90, "foťák", 66, 8)
        s.cara((292, 298), (244, 96), SEDA, 1.4, dash="6 7")
        s.cara((308, 298), (356, 96), SEDA, 1.4, dash="6 7")
        s.text(380, 262, "kilometry daleko", 19, SEDA)
        if blesk:
            s.blesk(268, 338, -96)
            s.kuzel((266, 310), (262, 262), 60, BLESK, .4)
            s.text(40, 300, "na hory", 19, BLESK)
            s.text(40, 324, "nedosvítí", 19, BLESK)
            s.nastaveni("blesk vypnout: nic by neosvítil")

    plan("014", "vrcholy ve vrstvách", "Slunce z boku nízko; blesk nemá na dálku žádný účinek.", p, seed=22)


# --- 016 les v mlze --------------------------------------------------------
def k016():
    s = Skica("016 Scéna: les v mlze", "Kmeny za sebou mizí v mlze, cesta vede do hloubky, malá postava dává měřítko.", seed=23)
    pozadi(s, "#c9d0d3", "#b5b9a4", 290, .6, .4)
    for x, w, c, z in ((120, 5, "#b9c0c2", 280), (206, 4, "#c4cacb", 270), (392, 4, "#c4cacb", 272),
                       (470, 6, "#aeb6b7", 290), (250, 7, "#9aa3a3", 300), (352, 6, "#a7afaf", 292),
                       (80, 14, "#5f6a5c", 372), (520, 18, "#4d584a", 380), (162, 10, "#7b857a", 330)):
        s.lomena([(x - w, z), (x - w * .5, 62), (x + w * .5, 62), (x + w, z)], c, 1.4 if w < 9 else 2.2, True, c)
        for k in (1, -1):
            s.cara((x, 110 + (x * k) % 60), (x + k * (18 + w), 88 + (x * k) % 60), c, 2.4)
        s.lavis([(x - w - 9, z + 3), (x, z - 5), (x + w + 9, z + 3), (x, z + 6)], "#6f7a5c", .45, (0, 0))
    for y in (150, 232, 296):
        s.lavis([(22, y), (200, y - 14), (420, y + 6), (578, y - 8), (578, y + 30), (22, y + 34)], "#eef0ee", .5, (0, 0))
    s.krivka([(206, 396), (282, 344), (268, 312), (296, 292)], w=2.2)
    s.krivka([(390, 396), (336, 344), (318, 312), (306, 292)], w=2.2)
    postava(s, 301, 312, 62, saty="#c9604f", zady=True)
    trsy(s, 40, 190, 374, 24, "#5d6a48")
    trsy(s, 420, 570, 376, 24, "#5d6a48")
    s.text(32, 62, "kmeny ve vrstvách")
    konec(s, "016")

    def p(s, blesk):
        for x, y, r in ((150, 110, 16), (250, 80, 12), (430, 96, 18), (480, 196, 15), (116, 210, 20), (370, 150, 12)):
            s.tvar(s.ovalm(x, y, r, r), "#8d9a76", 2)
        for x, y in ((180, 150), (340, 120), (420, 240), (200, 260)):
            s.lavis(s.ovalm(x, y, 80, 30), "#dfe4e2", .7, (0, 0))
        s.osoba(300, 190, -90, 13, "#c9604f")
        s.slunce(64, 90, 18)
        s.text(96, 80, "rozptýlené", 19, SVETLO)
        s.text(96, 104, "mlhou", 19, SVETLO)
        for a, b in (((110, 130), (200, 178)), ((520, 110), (420, 168)), ((300, 56), (300, 130))):
            s.sipka(a, b, SVETLO, 2.4, dash="9 8")
        s.fotak(300, 336, -90, "foťák", 66, 8)
        if blesk:
            s.blesk(268, 338, -96)
            s.kuzel((266, 310), (290, 240), 90, BLESK, .34)
            for i in range(26):
                s.skvrna(222 + (i * 37) % 130, 240 + (i * 29) % 70, 3, 3, BLESK, op=.5)
            s.text(380, 290, "kapky svítí", 19, BLESK)
            s.text(380, 314, "jako závoj", 19, BLESK)
            s.nastaveni("v mlze blesk vypnout")

    plan("016", "les v mlze", "Mlha rozptýlí světlo ze všech stran; blesk rozsvítí kapky před objektivem.", p, seed=24)


# --- 038 pes se otřepává ---------------------------------------------------
def kapky(s, cx, cy, r0, r1, n=70):
    for i in range(n):
        a = i * 2.39996
        r = r0 + (i * 37) % (r1 - r0)
        x, y = cx + r * math.cos(a), cy + r * .62 * math.sin(a)
        s.cara((x, y), (x + 11 * math.cos(a + .6), y + 11 * math.sin(a + .6)), "#7fa6c4", 2.6, jit=.3)
        s.skvrna(x + 12 * math.cos(a + .6), y + 12 * math.sin(a + .6), 2.8, 2.8, "#7fa6c4")


def k038():
    s = Skica("038 Scéna: pes se otřepává z vody", "Pes u břehu se točí, kolem něj vějíř kapek proti tmavšímu pozadí.", seed=25)
    pozadi(s, "#5f7052", NEBE, 250, .45, .55)
    s.zem(318, 316, 130, 9)
    hlava_psa(s, 300, 196)
    kapky(s, 300, 196, 140, 250)
    for y in (330, 352, 372):
        s.krivka([(60, y), (140, y - 6), (220, y)], "#6d93b3", 2)
        s.krivka([(380, y + 4), (460, y - 4), (540, y + 2)], "#6d93b3", 2)
    for x, d in ((160, -1), (440, 1)):
        for k in range(3):
            s.krivka([(x + d * k * 16, 130 + k * 8), (x + d * (18 + k * 16), 170), (x + d * k * 16, 214 - k * 8)], TUZKA, 1.6)
    s.text(32, 62, "kapky proti tmavému")
    konec(s, "038", False)

    def p(s, blesk):
        s.srafy([(150, 56), (450, 56), (450, 84), (150, 84)], 45, 8)
        s.text(462, 76, "tmavý břeh", 19)
        s.pes_shora(318, 172, 150, 1.15)
        kapky(s, 312, 174, 70, 130, 26)
        s.slunce(64, 108, popis="slunce zezadu")
        s.kuzel((90, 116), (290, 170), 100)
        s.sipka((104, 124), (226, 156))
        s.fotak(330, 332, -96, "foťák", 66, 8)
        s.text(380, 290, "3–4 m, mimo sprchu", 19, SEDA)
        if blesk:
            s.blesk(298, 334, -100)
            s.kuzel((292, 306), (306, 208), 100, BLESK, .36)
            s.sipka((292, 300), (302, 222), BLESK, 2.4, dash="9 8")
            s.nastaveni("HSS · TTL −1,7 EV · jednotlivé snímky")

    plan("038", "otřepávání z vody", "Slunce šikmo zezadu rozsvítí kapky; s bleskem jen jemné vyjasnění hlavy.", p, seed=26)


# --- 039 svítící obojek ----------------------------------------------------
def k039():
    s = Skica("039 Scéna: pes se svítícím obojkem", "Večer: pes z boku běží, obojek za ním kreslí barevnou stopu.", seed=27)
    pozadi(s, "#2f3a5c", "#3c3f45", 280, .55, .55)
    s.skvrna(500, 86, 20, 20, "#fdf6d8")
    for x, y in ((90, 80), (150, 120), (250, 70), (330, 104), (420, 60), (540, 160), (60, 180)):
        s.skvrna(x, y, 2.6, 2.6, "#fdf6d8")
    s.zem(340, 344, 150, 10)
    pes_beh(s, 330, 232)
    for dy, c, w in ((0, "#ff5a3c", 9), (0, "#ffd0b8", 3)):
        s.krivka([(262, 196 + dy), (320, 176 + dy), (390, 196 + dy), (460, 170 + dy), (556, 184 + dy)], c, w)
    s.tvar(s.ovalm(256, 202, 9, 24, 24), "#ff5a3c", 2)
    for y in (254, 280):
        s.cara((520, y), (568, y), SEDA, 2)
    s.text(32, 62, "stopa obojku = pohyb")
    konec(s, "039")

    def p(s, blesk):
        s.lavis([(16, 52), (584, 52), (584, 372), (16, 372)], "#2f3a5c", .16, (0, 0), False)
        s.pes_shora(350, 160, 180, 1.2)
        s.tvar(s.ovalm(330, 160, 8, 24), "#ff5a3c", 2)
        for a in range(0, 360, 45):
            r = math.radians(a)
            s.cara((330 + 16 * math.cos(r), 160 + 30 * math.sin(r)), (330 + 34 * math.cos(r), 160 + 50 * math.sin(r)), "#ff5a3c", 2)
        s.sipka((282, 160), (168, 160), TUZKA, 2.6, dash="10 8")
        s.slunce(80, 300, 16)
        s.text(112, 296, "lampa / zbytek", 19, SVETLO)
        s.text(112, 320, "modré oblohy", 19, SVETLO)
        s.sipka((100, 276), (262, 188), SVETLO, 2.2, dash="9 8")
        s.fotak(380, 326, -90, "foťák v podřepu", 100, 10)
        if blesk:
            s.blesk(348, 330, -96)
            s.kuzel((344, 300), (340, 186), 120, BLESK, .38)
            s.sipka((344, 296), (340, 200), BLESK, 2.6)
            s.text(420, 236, "blesk zmrazí psa,", 19, BLESK)
            s.text(420, 260, "čas nechá stopu", 19, BLESK)
            s.nastaveni("Rear Sync · 1/15 s · TTL −1 EV")

    plan("039", "svítící obojek", "Zbytek světla a obojek; s bleskem dlouhý čas a synchronizace na druhou lamelu.", p, seed=28)


# --- 040 repro -------------------------------------------------------------
def k040():
    s = Skica("040 Scéna: repro starých fotek", "Stará fotografie s bílým okrajem leží rovně na tmavé podložce a vyplňuje záběr.", seed=29)
    s.lavis([(22, 30), (578, 30), (580, 396), (20, 396)], "#4a4440", .55, (0, 0), False)
    s.lomena([(78, 58), (522, 58), (522, 362), (78, 362)], closed=True, fill="#f4ead4", w=3)
    s.lomena([(104, 82), (496, 82), (496, 336), (104, 336)], closed=True, fill="#c9ae85", w=2)
    for x, m, k in ((220, .9, True), (376, 1.0, False)):
        clovek(s, x, 182, m, "#6c5537", "#8a7154", kratke=k)
    s.lavis([(104, 82), (496, 82), (496, 336), (104, 336)], "#a9844f", .3, (0, 0), False)
    s.krivka([(104, 130), (150, 110), (168, 84)], "#f4ead4", 2)
    s.text(300, 388, "okraj fotky rovnoběžně s okrajem záběru", 18, anchor="middle")
    konec(s, "040", False)

    def p(s, blesk):
        s.lomena([(232, 130), (368, 130), (368, 224), (232, 224)], closed=True, fill="#f4ead4")
        s.lomena([(244, 142), (356, 142), (356, 212), (244, 212)], closed=True, fill="#c9ae85", w=1.6)
        s.text(300, 116, "fotka naplocho", 19, anchor="middle")
        s.fotak(300, 300, -90, None)
        s.text(300, 366, "foťák kolmo nad ní", 19, SEDA, "middle")
        s.cara((300, 264), (300, 230), SEDA, 1.6, dash="5 6")
        if blesk:
            s.cara((60, 60), (60, 340), TUZKA, 4)
            s.text(72, 70, "bílý strop / zeď", 18, SEDA)
            s.blesk(258, 310, -168)
            s.kuzel((232, 304), (70, 214), 90, BLESK, .38)
            s.kuzel((70, 210), (270, 176), 130, BLESK, .3)
            s.sipka((232, 304), (72, 218), BLESK, 2.6)
            s.sipka((74, 206), (226, 180), BLESK, 2.6, dash="9 8")
            s.nastaveni("jen odrazem · nikdy přímo na lesk · 1/160 s")
        else:
            for x, d in ((86, 1), (514, -1)):
                s.tvar(s.ovalm(x, 250, 22, 22), "#ffdf9c", 3, SVETLO)
                s.kuzel((x + d * 14, 240), (300, 178), 110)
                s.sipka((x + d * 30, 232), (300 - d * 82, 190))
            s.text(86, 300, "lampa 45°", 19, SVETLO, "middle")
            s.text(514, 300, "lampa 45°", 19, SVETLO, "middle")

    plan("040", "repro fotek", "Dvě stejné lampy pod 45 stupni; s jedním bleskem jen odrazem od bílé plochy.", p, seed=30)


# --- 042 blesk mimo foťák --------------------------------------------------
def k042():
    s = Skica("042 Scéna: portrét s bleskem mimo foťák", "Poprsí před tmavým pozadím, světlo shora ze strany kreslí trojúhelník na stinné tváři.", seed=31)
    s.lavis([(22, 30), (578, 30), (580, 396), (20, 396)], "#3e3a48", .55, (0, 0), False)
    s.kuzel((60, 40), (330, 220), 240, "#fff0c4", .75)
    clovek(s, 318, 170, 1.5, saty="#8ea2b4", stin_vpravo=True)
    s.lavis([(340, 180), (362, 176), (350, 206)], "#ffe9c8", .9, (0, 0), False)
    s.sipka((70, 66), (210, 130), SVETLO, 3)
    s.text(32, 136, "shora 45°", 19, SVETLO)
    s.text(568, 62, "pozadí tone do tmy", 19, anchor="end")
    konec(s, "042")

    def p(s, blesk):
        s.cara((180, 62), (440, 62), SEDA, 4)
        s.text(452, 68, "pozadí ≥ 2 m", 19)
        s.osoba(300, 180, 90)
        s.fotak(300, 326, -90, "foťák", 66, 8)
        if blesk:
            s.blesk(112, 268, -30)
            s.kuzel((136, 254), (286, 182), 120, BLESK, .42)
            s.sipka((142, 250), (260, 194), BLESK, 2.8)
            s.tvar(s.ovalm(150, 244, 10, 36, -30), "#ffffff", 2, BLESK)
            s.text(40, 320, "TT350S na stojánku", 19, BLESK)
            s.text(316, 290, "odpalovač", 18, BLESK)
            s.oblouk(300, 180, 96, 96, 146, BLESK)
            s.text(208, 298, "45°", 21, BLESK)
            s.deska((424, 144), (430, 232), (486, 262), "deska")
            s.sipka((416, 188), (340, 182), SVETLO, 2.2, dash="8 8")
            s.nastaveni("M 1/16 · softbox nebo odraz · 1/160 s")
        else:
            s.lavis([(34, 130), (100, 280), (82, 288), (16, 138)], "#ffd36b", .45, (0, 0), False)
            s.cara((34, 130), (100, 280), SVETLO, 8)
            s.text(24, 108, "okno", 20, SVETLO)
            s.kuzel((72, 204), (284, 180), 120)
            s.sipka((100, 196), (256, 180))
            s.deska((424, 144), (430, 232), (486, 262), "deska")
            s.sipka((416, 188), (340, 182), SVETLO, 2.2, dash="8 8")

    plan("042", "blesk mimo foťák", "Bez blesku okno z boku; s bleskem TT350S na stojánku 45 stupňů stranou a nad hlavou.", p, seed=32)


# --- 043 ráno v bivaku -----------------------------------------------------
def stan(s, x, y, m=1.0, fill="#c9604f"):
    t = lambda a, b: (x + a * m, y + b * m)
    s.tvar([t(-100, 0), t(-40, -86), t(40, -90), t(100, 0)], fill, 3)
    s.tvar([t(-40, -86), t(-72, 0), t(-8, 0)], "#4a3a34", 2)
    s.srafy([t(20, -80), t(90, -4), t(30, -4)], 60, 8)


def k043():
    s = Skica("043 Scéna: ráno v bivaku", "Stan na třetině, člověk s hrnkem u vchodu, za nimi vycházející slunce a hřebeny.", seed=33)
    pozadi(s, "#f7cf96", "#8d8a55", 270, .55, .35)
    s.slunce(478, 172, 26)
    hr = [(18, 250), (130, 206), (240, 246), (360, 210), (460, 236), (582, 204)]
    s.lavis(hr + [(582, 290), (18, 290)], "#a9a4b0", .75, (0, 0))
    s.krivka(hr, SEDA, 1.8)
    s.cara((18, 290), (582, 290), SEDA, 1.6)
    stan(s, 190, 342, 1.15)
    s.zem(350, 350, 40, 7)
    clovek(s, 350, 252, .55, "#6c5537", "#7f93a3", kratke=True)
    s.tvar([(344, 300), (366, 300), (362, 324), (348, 324)], "#fbf7ee", 2.4)
    s.krivka([(352, 294), (346, 282), (356, 272), (350, 262)], SEDA, 1.6)
    trsy(s, 40, 580, 376, 34, "#5c5a30")
    s.text(32, 62, "první slunce kreslí zboku")
    konec(s, "043")

    def p(s, blesk):
        s.tvar([(150, 120), (264, 96), (280, 190), (166, 214)], "#c9604f", 3)
        s.cara((157, 167), (272, 143))
        s.osoba(332, 184, 100, 15, "#7f93a3")
        s.slunce(536, 110, popis="slunce nízko")
        s.kuzel((512, 118), (320, 178), 130)
        s.sipka((498, 122), (362, 170))
        s.fotak(300, 334, -88, "foťák", 66, 8)
        if blesk:
            s.blesk(268, 338, -88)
            s.kuzel((272, 310), (320, 206), 80, BLESK, .34)
            s.sipka((274, 304), (316, 214), BLESK, 2.4, dash="9 8")
            s.text(40, 300, "jen do stínu", 19, BLESK)
            s.text(40, 324, "tváře", 19, BLESK)
            s.nastaveni("HSS · TTL −2 EV")

    plan("043", "ráno v bivaku", "Nízké ranní slunce z boku; s bleskem jen lehké vyjasnění tváře.", p, seed=34)


# --- 048 autoportrét -------------------------------------------------------
def k048():
    s = Skica("048 Scéna: autoportrét na samospoušť", "Postava zezadu stojí na třetině a dívá se do údolí.", seed=35)
    pozadi(s, NEBE, "#b7a878", 250, .5, .45)
    hr = [(18, 236), (120, 170), (220, 228), (340, 150), (450, 220), (582, 180)]
    s.lavis(hr + [(582, 280), (18, 280)], "#9fb0a6", .8, (0, 0))
    s.krivka(hr, SEDA, 2)
    s.tvar([(18, 300), (150, 282), (290, 334), (582, 326), (582, 397), (18, 397)], "#c2ac7c", 3)
    postava(s, 180, 300, 150, saty="#c9604f", zady=True)
    s.tvar([(164, 190), (196, 190), (200, 224), (160, 224)], "#54664a", 2.4)
    for x, r in ((420, 18), (460, 26), (514, 14)):
        s.tvar(s.ovalm(x, 360 - r * .4, r, r * .6), "#a89f8c", 2)
    s.text(32, 62, "dívej se do záběru, ne do foťáku")
    konec(s, "048")

    def p(s, blesk):
        s.cara((20, 372), (580, 372), w=2)
        s.slunce(64, 110, popis="slunce z boku")
        s.kuzel((90, 120), (420, 270), 120)
        s.sipka((104, 126), (370, 248))
        x = 428
        for d, f in ((-8, "#6f685c"), (10, "#8b8272")):
            s.koncetina([(x, 292), (x + d, 330), (x + d * 1.4, 368)], [18, 14, 10], f)
        s.koncetina([(x, 228), (x + 2, 262), (x, 296)], [32, 34, 30], "#c9604f")
        s.tvar(s.ovalm(x, 202, 22, 26), "#8a6f4d", 2.6)
        s.fotak(150, 250, 0, "foťák na stativu", 6, -74)
        stativ(s, 142, 272)
        s.cara((190, 366), (420, 366), SEDA, 1.4, dash="6 7")
        s.text(304, 356, "3–6 m", 19, SEDA, "middle")
        if blesk:
            s.blesk(148, 218, 4)
            s.kuzel((176, 219), (400, 232), 110, BLESK, .34)
            s.sipka((188, 219), (390, 228), BLESK, 2.4, dash="9 8")
            s.nastaveni("HSS · TTL −1 EV · jen když jsi tváří k foťáku")

    plan("048", "autoportrét", "Foťák na stativu, slunce z boku; s bleskem vyjasnění z foťáku.", p, "pohled z boku", seed=36)


# --- 127 portrét ve stínu --------------------------------------------------
def k127():
    s = Skica("127 Scéna: portrét ve stínu", "Poprsí v otevřeném stínu, za ním rozostřené prosluněné listí.", seed=37)
    s.lavis([(22, 30), (578, 30), (580, 396), (20, 396)], "#c9d68f", .5, (0, 0), False)
    rozostreni(s, ((92, 108, 42), (150, 232, 28), (510, 132, 52), (468, 270, 24), (530, 300, 34), (80, 300, 30), (452, 72, 22)), "#e9e27a")
    clovek(s, 300, 176, 1.55, "#6c5537", "#8f9f8c")
    s.lavis([(230, 120), (370, 120), (366, 190), (300, 244), (234, 190)], "#8ea2c4", .12, (0, 0))
    for x in (268, 334):
        s.skvrna(x, 169, 2.6, 2.6, "#ffffff")
    s.text(32, 62, "v očích odlesk oblohy")
    konec(s, "127")

    def p(s, blesk):
        s.lavis([(16, 56), (400, 56), (330, 372), (16, 372)], "#5d6a7c", .2, (0, 0), False)
        s.text(28, 80, "stín stromu / zdi", 19, "#4a5566")
        s.krivka([(400, 56), (370, 200), (330, 372)], SEDA, 2, dash="8 8")
        s.slunce(528, 100, popis="slunce")
        s.osoba(286, 186, 60)
        for a, b in (((470, 190), (330, 196)), ((446, 270), (322, 220))):
            s.sipka(a, b)
        s.kuzel((476, 208), (312, 196), 130)
        s.text(430, 300, "otevřená obloha", 19, SVETLO)
        s.text(430, 324, "svítí do tváře", 19, SVETLO)
        s.fotak(356, 328, -112, "foťák", 66, 8)
        if blesk:
            s.blesk(326, 336, -114)
            s.kuzel((316, 310), (290, 214), 90, BLESK, .34)
            s.sipka((314, 304), (292, 222), BLESK, 2.4, dash="9 8")
            s.nastaveni("TTL −1,7 EV · HSS, když čas pod 1/160")

    plan("127", "portrét ve stínu", "Na kraji stínu čelem k otevřené obloze; s bleskem jen jiskra v očích.", p, seed=38)


# --- 164 běžící děti -------------------------------------------------------
def k164():
    s = Skica("164 Scéna: běžící děti", "Dvě děti běží trávou k foťáku, foťák v úrovni jejich očí.", seed=39)
    pozadi(s, NEBE, ZELEN, 210, .4, .45)
    rozostreni(s, ((80, 180, 30), (130, 190, 22), (480, 184, 34), (536, 176, 24)))
    for x, v, saty, vl, d in ((230, 228, "#c9604f", "#b98f55", 1), (398, 188, "#d9c277", "#6c5537", -1)):
        u = v / 100
        t = lambda a, b: (x + a * u * d, 350 - b * u)
        s.zem(x, 356, 22 * u, 3 * u)
        s.koncetina([t(-3, 40), t(-14, 24), t(-8, 8)], [10 * u, 7 * u, 5 * u], "#6f685c")
        s.koncetina([t(4, 40), t(16, 26), t(28, 22)], [10 * u, 7 * u, 5 * u], "#8b8272")
        s.koncetina([t(-10, 60), t(-22, 54), t(-28, 66)], [7 * u, 5 * u, 4 * u], saty)
        s.koncetina([t(10, 60), t(22, 52), t(26, 38)], [7 * u, 5 * u, 4 * u], saty)
        s.tvar([t(-10, 38), t(-12, 62), t(0, 68), t(12, 62), t(10, 38)], saty, 2.4)
        s.tvar(s.ovalm(*t(0, 82), 12 * u, 13 * u), PLET, 2.4)
        s.tvar([t(-13, 82), t(-12, 94), t(0, 97), t(13, 93), t(16, 78), t(9, 89), t(-3, 90)], vl, 2)
        for o in (-4, 4):
            s.skvrna(*t(o, 83), 1.5 * u, 1.5 * u)
        s.krivka([t(-5, 77), t(0, 74), t(5, 77)], w=1.8, jit=.3)
    trsy(s, 40, 580, 372, 30, "#4f5c38")
    s.text(32, 62, "foť v jejich výšce")
    konec(s, "164")

    def p(s, blesk):
        s.slunce(64, 320)
        s.text(22, 262, "slunce za", 19, SVETLO)
        s.text(22, 286, "zády, stranou", 19, SVETLO)
        s.kuzel((88, 302), (330, 130), 130)
        s.sipka((104, 292), (222, 200))
        s.osoba(296, 122, 90, 15, "#c9604f")
        s.osoba(392, 100, 90, 13, "#d9c277")
        for x, y in ((296, 150), (392, 128)):
            s.sipka((x, y), (x - 6, y + 74), TUZKA, 2.4, dash="10 8")
        s.fotak(300, 332, -90, "foťák v dřepu", 96, 8)
        s.text(420, 210, "běží k vám", 19)
        if blesk:
            s.blesk(268, 336, -90)
            s.kuzel((268, 308), (320, 170), 130, BLESK, .34)
            s.sipka((268, 302), (288, 200), BLESK, 2.4, dash="9 8")
            s.nastaveni("HSS · TTL −1,7 EV · jeden snímek, ne série")

    plan("164", "běžící děti", "Slunce za zády fotografa šikmo; s bleskem jen jemné vyjasnění.", p, seed=40)


if __name__ == "__main__":
    for f in (k014, k016, k038, k039, k040, k042, k043, k048, k127, k164):
        f()
    print("hotovo")
