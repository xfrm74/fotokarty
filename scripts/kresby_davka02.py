#!/usr/bin/env python3
"""Kresby 2. dávky karet. Spuštění: python3 scripts/kresby_davka02.py"""
from skica import Skica, TUZKA, SVETLO, BLESK
from kresby_pilot import uloz, plan, rozostreni, trsy, smrk, clovek, postava, hlava_psa, SEDA, ZELEN, NEBE, PLET
from kresby_davka01 import pozadi, konec, stativ

VODA = "#6d93b3"


def obdelnik(s, x0, y0, x1, y1, fill, w=2.4):
    s.lomena([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, fill=fill, w=w)


def kamen(s, x, y, rx, ry, fill="#a89f8c"):
    s.tvar(s.ovalm(x, y, rx, ry), fill, 2.4)


def vypnuty(s, x, y, tx, ty, r1, r2, pruh):
    s.blesk(x, y, -90)
    s.text(tx, ty, r1, 19, BLESK)
    s.text(tx, ty + 24, r2, 19, BLESK)
    s.nastaveni(pruh)


def vyjasneni(s, x, y, cx, cy, pruh):
    s.blesk(x, y, -90)
    s.kuzel((x, y - 28), (cx, cy), 80, BLESK, .34)
    s.sipka((x, y - 34), (cx, cy + 14), BLESK, 2.4, dash="9 8")
    s.nastaveni(pruh)


def k017():
    s = Skica("017 Scéna: potok a hedvábná voda", "Potok teče mezi kameny od horního okraje k divákovi, voda je hladký závoj.", seed=41)
    pozadi(s, "#7d8f66", "#66745a", 170, .5, .45)
    for x, v in ((60, 90), (110, 70), (480, 80), (540, 100)):
        smrk(s, x, 170, v, "#54664a")
    proud = [(270, 130), (330, 130), (350, 200), (300, 260), (420, 396), (150, 396), (240, 260), (290, 200)]
    s.lavis(proud, "#e8f0f4", .95, (0, 0))
    for dx in (-50, -18, 16, 46):
        s.krivka([(296 + dx * .2, 136), (318 + dx * .4, 200), (272 + dx, 262), (288 + dx * 2, 390)], "#a9c2d2", 2)
    for x, y, rx, ry in ((150, 330, 66, 34), (452, 340, 74, 40), (214, 236, 40, 22), (398, 238, 48, 26), (248, 168, 26, 14), (366, 172, 30, 15), (318, 300, 26, 14)):
        kamen(s, x, y, rx, ry)
        s.lavis(s.ovalm(x, y - ry * .5, rx * .7, ry * .4), "#7f9a58", .6, (0, 0))
    s.text(32, 62, "kameny ostré, voda hladká")
    konec(s, "017")

    def p(s, blesk):
        proud = [(240, 56), (360, 56), (384, 190), (340, 280), (230, 280), (270, 180)]
        s.lavis(proud, VODA, .35, (0, 0))
        for x, y in ((262, 120), (350, 156), (300, 226)):
            kamen(s, x, y, 22, 16)
        s.text(398, 110, "potok", 19, SEDA)
        s.slunce(64, 90, 20)
        s.text(102, 86, "zataženo", 19, SVETLO)
        for a, b in (((120, 120), (232, 160)), ((500, 180), (388, 200))):
            s.sipka(a, b, SVETLO, 2.4, dash="9 8")
        s.fotak(300, 340, -90, "foťák na stativu", 106, 8)
        if blesk:
            vypnuty(s, 262, 344, 40, 250, "blesk by vodu", "zmrazil", "blesk vypnout")

    plan("017", "potok", "Zatažená obloha svítí měkce, foťák na stativu pod potokem.", p, seed=42)


def destnik(s, x, y, r):
    pts = [(x - r, y), (x - r * .7, y - r * .5), (x, y - r * .68), (x + r * .7, y - r * .5), (x + r, y),
           (x + r * .5, y - 12), (x, y), (x - r * .5, y - 12)]
    s.tvar(pts, "#c9604f", 3)
    for dx in (-r * .5, 0, r * .5):
        s.krivka([(x, y - r * .68), (x + dx * .7, y - r * .4), (x + dx, y - 9)], TUZKA, 1.4)


def k018():
    s = Skica("018 Scéna: focení v dešti pod deštníkem", "Člověk s červeným deštníkem na třetině, kolem šikmé čáry deště a mokrá cesta.", seed=43)
    pozadi(s, "#8d98a2", "#6f747a", 270, .55, .45)
    for x, v in ((60, 120), (116, 96), (500, 110), (548, 130)):
        smrk(s, x, 278, v, "#6f7d6c")
    postava(s, 396, 346, 200, saty="#d9c277")
    s.cara((396, 196), (430, 100), TUZKA, 3)
    destnik(s, 414, 130, 100)
    s.lavis(s.ovalm(396, 368, 70, 12), "#c9d6e0", .7, (0, 0))
    for i in range(90):
        x, y = 40 + (i * 131) % 520, 40 + (i * 71) % 330
        if not (310 < x < 520 and y > 100):
            s.cara((x, y), (x - 7, y + 20), "#dbe6ee", 1.8, jit=.3)
    s.text(32, 62, "barva proti šedé")
    konec(s, "018")

    def p(s, blesk):
        s.tvar(s.ovalm(330, 156, 60, 56), "#c9604f", 2.6)
        s.osoba(330, 190, 100, 14, "#d9c277")
        s.text(404, 140, "deštník", 19)
        s.slunce(64, 120, 20)
        s.text(30, 170, "světlá obloha", 19, SVETLO)
        s.kuzel((90, 130), (310, 194), 100)
        s.sipka((108, 138), (270, 186))
        s.fotak(300, 334, -88, "foťák v sáčku", 92, 8)
        if blesk:
            vyjasneni(s, 268, 338, 320, 198, "do 3 m · 1/160 s · TTL −1,7 EV · kapky bíle")

    plan("018", "v dešti", "Světlo z volné oblohy zboku; blesk jen lehce a rozsvítí i kapky.", p, seed=44)


def hrnec(s, x, y):
    for i in range(9):
        s.tvar([(x - 40 + i * 10, y + 56), (x - 36 + i * 10, y + 34), (x - 30 + i * 10, y + 56)], "#6fa8e0", 1)
    obdelnik(s, x - 52, y + 56, x + 52, y + 68, "#6f685c")
    obdelnik(s, x - 26, y + 68, x + 26, y + 100, "#c9604f")
    obdelnik(s, x - 46, y - 18, x + 46, y + 34, "#c8ced2", 3)
    s.cara((x + 46, y - 6), (x + 92, y - 16), TUZKA, 5)
    for dx in (-18, 4, 24):
        s.krivka([(x + dx, y - 26), (x + dx - 12, y - 56), (x + dx + 8, y - 82), (x + dx - 4, y - 112)], "#ffffff", 4)


def k044():
    s = Skica("044 Scéna: vaření na vařiči", "Hrnec na vařiči s modrým plamenem v popředí, za ním rozostřený kuchař u stanu.", seed=45)
    pozadi(s, "#56628a", "#5f5a44", 250, .5, .5)
    rozostreni(s, ((90, 120, 30), (520, 160, 40), (470, 90, 22)), "#c9a878")
    clovek(s, 420, 180, .95, "#6c5537", "#7f93a3", kratke=True)
    obdelnik(s, 30, 362, 570, 396, "#8a7a54")
    hrnec(s, 220, 262)
    s.text(32, 62, "pára proti tmavému")
    konec(s, "044")

    def p(s, blesk):
        s.tvar(s.ovalm(300, 176, 26, 26), "#c8ced2", 3)
        s.tvar(s.ovalm(300, 176, 11, 11), "#6fa8e0", 2)
        s.cara((324, 166), (362, 150), TUZKA, 5)
        s.osoba(300, 100, 90, 15, "#7f93a3")
        s.slunce(64, 110, 20)
        s.text(30, 160, "zbytek světla", 19, SVETLO)
        s.kuzel((90, 118), (296, 170), 100)
        s.sipka((106, 122), (262, 160))
        s.fotak(330, 320, -96, "foťák nízko", 88, 8)
        if blesk:
            vypnuty(s, 296, 324, 40, 270, "blesk přebije", "plamen i náladu", "raději vypnout")

    plan("044", "vaření", "Večerní obloha z boku a plamen; blesk náladu zničí.", p, seed=46)


def k045():
    s = Skica("045 Scéna: detail výbavy", "Pohled shora na výbavu srovnanou na zemi: boty, mapa, kompas, čelovka a hrnek.", seed=47)
    pozadi(s, "#a38c66", "#a38c66", 210, .5, .5)
    obdelnik(s, 196, 92, 404, 252, "#efe6cc")
    for y, c in ((130, "#9cae7c"), (176, "#c9604f"), (214, VODA)):
        s.krivka([(204, y), (260, y - 24), (330, y + 10), (396, y - 14)], c, 2.4)
    for x, sm in ((84, 1), (152, -1)):
        s.tvar(s.ovalm(x, 196, 30, 78, sm * 4), "#7d5a38", 3)
        for k in range(4):
            s.cara((x - 12, 150 + k * 16), (x + 12, 156 + k * 16), "#e9bd52", 2.4)
    s.tvar(s.ovalm(468, 118, 42, 42), "#c8ced2", 3)
    s.tvar([(468, 88), (478, 118), (468, 148), (458, 118)], "#c9604f", 2)
    s.tvar(s.ovalm(498, 236, 38, 38), "#54664a", 3)
    s.tvar(s.ovalm(498, 236, 24, 24), "#5c3d20", 2)
    obdelnik(s, 236, 300, 352, 340, "#3c3a36")
    s.tvar(s.ovalm(294, 320, 17, 17), "#e9bd52", 2)
    s.krivka([(236, 316), (180, 300), (210, 356), (300, 368), (388, 340), (352, 320)], "#d97c14", 5)
    s.text(32, 62, "srovnej do mřížky")
    konec(s, "045", False)

    def p(s, blesk):
        for b in ((236, 140, 364, 232),):
            obdelnik(s, *b, "#efe6cc")
        s.tvar(s.ovalm(262, 190, 12, 30), "#7d5a38", 2)
        s.tvar(s.ovalm(330, 172, 18, 18), "#c8ced2", 2)
        s.text(300, 122, "výbava na zemi", 19, anchor="middle")
        s.slunce(64, 110, 20)
        s.text(30, 160, "měkké zboku", 19, SVETLO)
        s.kuzel((90, 122), (300, 184), 110)
        s.sipka((108, 130), (228, 170))
        s.deska((470, 140), (472, 232), (474, 262), "bílý papír")
        s.sipka((458, 188), (372, 188), SVETLO, 2.2, dash="8 8")
        s.fotak(300, 330, -90, "foťák kolmo shora", 118, 8)
        if blesk:
            vyjasneni(s, 262, 336, 292, 236, "přímo jen −1,7 EV · 1/160 s")

    plan("045", "výbava", "Měkké světlo z boku a papír naproti; blesk jen lehce.", p, seed=48)


def k046():
    s = Skica("046 Scéna: přechod brodu", "Člověk s batohem a holemi přechází po kamenech zleva doprava, před ním volné místo.", seed=49)
    pozadi(s, "#b9cfe0", "#6d93b3", 230, .4, .55)
    for x, v in ((50, 100), (100, 130), (150, 90), (470, 120), (530, 150)):
        smrk(s, x, 236, v, "#6f8060")
    for y in (268, 300, 344, 374):
        s.krivka([(40, y), (140, y - 7), (230, y + 2)], "#dbe6ee", 2.4)
        s.krivka([(360, y + 4), (450, y - 6), (566, y)], "#dbe6ee", 2.4)
    for x, y, r in ((130, 342, 46), (232, 330, 38), (344, 336, 40), (452, 324, 44)):
        kamen(s, x, y, r, r * .42)
    postava(s, 236, 326, 170, saty="#c9604f")
    s.tvar([(188, 196), (214, 190), (218, 246), (190, 250)], "#54664a", 2.4)
    for x in (178, 300):
        s.cara((236 + (x - 236) * .4, 252), (x, 348), TUZKA, 2.6)
    for x, y in ((232, 352), (250, 358), (214, 356)):
        s.krivka([(x, y), (x + 8, y - 12), (x + 18, y)], "#ffffff", 2.4)
    s.sipka((330, 130), (470, 130), TUZKA, 2.4)
    s.text(330, 108, "nech místo, kam jde")
    konec(s, "046")

    def p(s, blesk):
        s.lavis([(30, 110), (570, 110), (570, 210), (30, 210)], VODA, .35, (0, 0), False)
        for x in (130, 220, 310, 400, 490):
            kamen(s, x, 160, 24, 18)
        s.osoba(220, 160, 0, 15, "#c9604f")
        s.sipka((248, 132), (330, 132), TUZKA, 2.4)
        s.slunce(64, 310, popis="slunce", dy=48)
        s.kuzel((90, 298), (220, 178), 100)
        s.sipka((102, 288), (188, 196))
        s.fotak(380, 330, -124, "foťák na břehu", 102, 8)
        if blesk:
            vypnuty(s, 340, 334, 400, 254, "na 5 m v HSS", "nedosvítí", "blesk vypnout")

    plan("046", "brod", "Slunce za zády a z boku, foťák stojí na břehu.", p, seed=50)


def k047():
    s = Skica("047 Scéna: rozcestník a mapa", "Rozcestník se šipkami vlevo, vpravo ruce s rozloženou mapou.", seed=51)
    pozadi(s, NEBE, ZELEN, 260, .4, .45)
    hr = [(18, 262), (140, 196), (260, 250), (400, 184), (582, 244)]
    s.lavis(hr + [(582, 290), (18, 290)], "#9fb0a6", .7, (0, 0))
    s.krivka(hr, SEDA, 1.8)
    s.cara((170, 380), (170, 76), "#7d5a38", 14)
    for y, d in ((104, 1), (156, -1), (208, 1)):
        x = 170
        s.lomena([(x - 80, y - 18), (x + 70, y - 18), (x + 96, y + 1), (x + 70, y + 20), (x - 80, y + 20)] if d > 0 else
                 [(x + 80, y - 18), (x - 70, y - 18), (x - 96, y + 1), (x - 70, y + 20), (x + 80, y + 20)], closed=True, fill="#fbf1c8", w=2.4)
        s.cara((x - 56, y - 4), (x + 40, y - 4), TUZKA, 3)
        s.cara((x - 56, y + 8), (x + 10, y + 8), "#c9604f", 3)
    obdelnik(s, 340, 270, 540, 370, "#efe6cc")
    for y, c in ((298, "#9cae7c"), (324, "#c9604f"), (348, VODA)):
        s.krivka([(350, y), (400, y - 18), (470, y + 8), (530, y - 10)], c, 2.4)
    for x in (340, 540):
        s.tvar(s.ovalm(x, 330, 20, 28), PLET, 2.4)
    s.text(300, 62, "nápis celý a rovně")
    konec(s, "047")

    def p(s, blesk):
        s.cara((230, 150), (370, 150), "#7d5a38", 10)
        s.text(300, 128, "cedule", 19, anchor="middle")
        s.slunce(64, 270, popis="slunce zboku", dy=50)
        s.kuzel((88, 260), (290, 162), 100)
        s.sipka((106, 252), (256, 172))
        s.fotak(300, 320, -90, "foťák čelem", 88, 8)
        if blesk:
            vyjasneni(s, 262, 326, 292, 176, "jen ve stínu · −2 EV · odrazivá plocha svítí")

    plan("047", "rozcestník", "Světlo šikmo, aby cedule neodrážela; blesk opatrně.", p, seed=52)


def k041():
    s = Skica("041 Scéna: věci na prodej", "Hrnek a lampička na velkém bílém papíru, který přechází z podlahy na stěnu.", seed=53)
    pozadi(s, "#efece2", "#e4dfd0", 280, .9, .9)
    s.krivka([(60, 40), (62, 220), (90, 290), (150, 322), (560, 326)], SEDA, 1.6)
    s.zem(312, 334, 110, 12)
    obdelnik(s, 236, 200, 356, 330, "#c9604f", 3)
    s.krivka([(356, 228), (402, 236), (400, 290), (356, 304)], "#c9604f", 14)
    s.tvar(s.ovalm(296, 200, 60, 12), "#8e3f32", 2.4)
    s.sipka((60, 130), (200, 200), SVETLO, 3)
    s.text(70, 108, "okno", 19, SVETLO)
    s.text(560, 62, "jedna věc, čisté pozadí", 19, anchor="end")
    konec(s, "041")

    def p(s, blesk):
        obdelnik(s, 200, 70, 400, 240, "#ffffff", 2)
        s.text(300, 96, "bílý papír", 19, SEDA, "middle")
        s.tvar(s.ovalm(300, 180, 28, 28), "#c9604f", 2.6)
        s.lavis([(30, 130), (48, 130), (48, 250), (30, 250)], "#ffd36b", .6, (0, 0), False)
        s.cara((30, 130), (30, 250), SVETLO, 10)
        s.text(44, 112, "okno", 19, SVETLO)
        s.kuzel((36, 190), (284, 182), 130)
        s.sipka((60, 188), (262, 182))
        s.deska((474, 140), (476, 232), (452, 262), "deska")
        s.sipka((462, 188), (340, 182), SVETLO, 2.2, dash="8 8")
        s.fotak(300, 330, -90, "foťák", 66, 8)
        if blesk:
            vyjasneni(s, 262, 336, 270, 250, "do stropu · ISO 400 · 1/160 s")

    plan("041", "věci na prodej", "Okno z boku a deska naproti; s bleskem odraz od stropu.", p, seed=54)


def k125():
    s = Skica("125 Scéna: blesk o strop", "Místnost z boku: blesk míří do stropu, světlo se od něj vrací na sedícího člověka.", seed=55)
    pozadi(s, "#e8dfc8", "#b99a70", 330, .6, .5)
    s.cara((30, 56), (570, 56), TUZKA, 5)
    s.kuzel((130, 190), (280, 62), 110, BLESK, .34)
    s.kuzel((290, 64), (430, 250), 210, BLESK, .24)
    s.fotak(110, 232, 8, None)
    s.blesk(110, 198, -60)
    stativ(s, 104, 254, 372)
    s.sipka((130, 178), (276, 68), BLESK, 2.8)
    s.sipka((296, 70), (412, 204), BLESK, 2.8, dash="9 8")
    clovek(s, 438, 236, .9, "#8a6f4d", "#8f9f8c")
    s.text(320, 90, "strop = velké okno", 19, BLESK)
    konec(s, "125", False)

    def p(s, blesk):
        s.osoba(300, 140, 90)
        s.lomena([(150, 60), (450, 60), (450, 300), (150, 300)], SEDA, 1.6)
        s.text(162, 84, "místnost", 19, SEDA)
        s.fotak(300, 334, -90, "foťák", 66, 8)
        if blesk:
            s.blesk(268, 338, -90)
            s.tvar(s.ovalm(300, 224, 62, 40), "#cfdcf2", 2, BLESK)
            s.text(372, 228, "skvrna na stropě", 19, BLESK)
            s.sipka((270, 304), (288, 244), BLESK, 2.6)
            s.sipka((300, 200), (300, 170), BLESK, 2.6, dash="9 8")
            s.nastaveni("před člověka, ne za něj · ISO 800 · TTL")
        else:
            s.lavis([(150, 100), (168, 100), (168, 210), (150, 210)], "#ffd36b", .6, (0, 0), False)
            s.cara((150, 100), (150, 210), SVETLO, 10)
            s.text(60, 130, "okno", 19, SVETLO)
            s.sipka((170, 150), (270, 142))

    plan("125", "blesk o strop", "Blesk míří do stropu mezi foťák a člověka, světlo se vrací shora zepředu.", p, seed=56)


def k137():
    s = Skica("137 Scéna: mazlíček u lampy", "Pes v teplém světle stolní lampy, okolí tone v šeru.", seed=57)
    pozadi(s, "#4a3f55", "#5a4438", 300, .65, .6)
    s.kuzel((492, 116), (270, 300), 260, "#ffb52e", .6)
    s.cara((500, 110), (512, 330), TUZKA, 4)
    s.tvar([(462, 62), (530, 62), (548, 118), (444, 118)], "#f0a13f", 3)
    obdelnik(s, 480, 330, 548, 344, "#6f685c")
    s.tvar(s.ovalm(282, 350, 200, 36), "#8f6a7a", 3)
    hlava_psa(s, 270, 232)
    s.text(32, 62, "nech šero šerem")
    konec(s, "137")

    def p(s, blesk):
        s.pes_shora(286, 176, 20, 1.2)
        s.tvar(s.ovalm(470, 122, 24, 24), "#f0a13f", 3)
        s.text(440, 80, "lampa", 19, SVETLO)
        s.kuzel((452, 136), (306, 180), 110)
        s.sipka((446, 138), (338, 170))
        s.fotak(250, 326, -80, "foťák na zemi", -96, 8)
        if blesk:
            s.blesk(282, 330, -76)
            s.kuzel((292, 298), (360, 76), 90, BLESK, .34)
            s.kuzel((360, 76), (290, 168), 120, BLESK, .26)
            s.sipka((292, 296), (356, 84), BLESK, 2.6)
            s.sipka((352, 84), (300, 150), BLESK, 2.6, dash="9 8")
            s.nastaveni("do stropu · TTL −1,7 EV · nikdy do očí")

    plan("137", "mazlíček u lampy", "Lampa šikmo ze strany; s bleskem jen slabý odraz od stropu.", p, seed=58)


def k165():
    s = Skica("165 Scéna: portrét na cestách", "Člověk ve dveřích domu, rám dveří ho obklopuje a za ním je tma.", seed=59)
    pozadi(s, "#d9b48a", "#d9b48a", 250, .6, .6)
    obdelnik(s, 170, 44, 430, 396, "#7a5a3c", 3)
    obdelnik(s, 196, 70, 404, 396, "#38302b", 2.4)
    for x, y in ((60, 90), (90, 200), (500, 130), (520, 270), (70, 320)):
        obdelnik(s, x, y, x + 46, y + 20, "#c29a70", 1.4)
    clovek(s, 300, 186, 1.2, "#a39a8c", "#54664a", kratke=True)
    s.text(32, 62, "dveře = rám", 19)
    konec(s, "165")

    def p(s, blesk):
        s.cara((150, 110), (240, 110), "#7a5a3c", 12)
        s.cara((360, 110), (450, 110), "#7a5a3c", 12)
        s.lavis([(240, 56), (360, 56), (360, 108), (240, 108)], "#38302b", .7, (0, 0))
        s.osoba(300, 140, 90)
        s.slunce(64, 210, 22)
        s.text(30, 262, "světlo z ulice", 19, SVETLO)
        s.kuzel((92, 208), (286, 148), 100)
        s.sipka((108, 204), (258, 156))
        s.fotak(300, 320, -90, "foťák 2 m", 82, 8)
        if blesk:
            vyjasneni(s, 262, 326, 292, 170, "do 3 m · 1/160 s bez HSS · TTL −1,7 EV")

    plan("165", "portrét na cestách", "Člověk na prahu čelem ke světlu, za ním tma místnosti.", p, seed=60)


if __name__ == "__main__":
    for f in (k017, k018, k041, k044, k045, k046, k047, k125, k137, k165):
        f()
    print("hotovo")
