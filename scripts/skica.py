"""Malá knihovna pro kresby ve stylu skici (SVG, jen standardní knihovna).

Barvy: tužka = motiv, teplá oranžová = přirozené a umělé světlo, modrá = blesk.
Kresby mají vlastní světlé pozadí, takže jsou čitelné i v tmavém režimu.
"""
import math
import random
from xml.sax.saxutils import escape

TUZKA = "#2e2a27"
SVETLO = "#d97c14"
BLESK = "#2463c9"
PAPIR = "#fbf7ee"


class Skica:
    def __init__(self, nazev, popis, sirka=600, vyska=420, seed=1):
        self.nazev, self.popis = nazev, popis
        self.w, self.h = sirka, vyska
        self.r = random.Random(seed)
        self.el = []
        self.defs = []

    # --- základní tahy -------------------------------------------------
    def _j(self, v, a):
        return v + self.r.uniform(-a, a)

    def _catmull(self, pts, closed):
        n = len(pts)
        if closed:
            get = lambda i: pts[i % n]
            last = n
        else:
            get = lambda i: pts[max(0, min(n - 1, i))]
            last = n - 1
        d = "M%.1f %.1f" % get(0)
        for i in range(last):
            p0, p1, p2, p3 = get(i - 1), get(i), get(i + 1), get(i + 2)
            c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
            d += "C%.1f %.1f %.1f %.1f %.1f %.1f" % (*c1, *c2, *p2)
        return d + ("Z" if closed else "")

    def _path(self, d, barva, w, op=1.0, fill="none", dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.el.append(
            f'<path d="{d}" fill="{fill}" stroke="{barva}" stroke-width="{w}" '
            f'stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round"{extra}/>')

    def krivka(self, pts, barva=TUZKA, w=2.4, closed=False, fill=None, jit=1.3, dash=None):
        """Hladká křivka body; kreslí se dvakrát s drobným chvěním."""
        base = [(self._j(x, jit), self._j(y, jit)) for x, y in pts]
        if fill:
            self._path(self._catmull(base, closed), "none", 0, fill=fill)
        self._path(self._catmull(base, closed), barva, w, 0.95, dash=dash)
        if not dash:
            druha = [(self._j(x, jit * 1.4), self._j(y, jit * 1.4)) for x, y in pts]
            self._path(self._catmull(druha, closed), barva, w * 0.45, 0.6)

    def cara(self, a, b, barva=TUZKA, w=2.4, jit=1.2, dash=None):
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        self.krivka([a, m, b], barva, w, jit=jit, dash=dash)

    def lomena(self, pts, barva=TUZKA, w=2.4, closed=False, fill=None):
        if fill:
            d = "M" + "L".join("%.1f %.1f" % p for p in pts) + "Z"
            self._path(d, "none", 0, fill=fill)
        seq = list(pts) + ([pts[0]] if closed else [])
        for a, b in zip(seq, seq[1:]):
            self.cara(a, b, barva, w)

    def ovalm(self, cx, cy, rx, ry, rot=0, n=10):
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        out = []
        for i in range(n):
            t = 2 * math.pi * i / n
            x, y = rx * math.cos(t), ry * math.sin(t)
            out.append((cx + x * c - y * s, cy + x * s + y * c))
        return out

    def oval(self, cx, cy, rx, ry, barva=TUZKA, w=2.4, rot=0, fill=None, dash=None):
        self.krivka(self.ovalm(cx, cy, rx, ry, rot), barva, w, closed=True,
                    fill=fill, jit=min(1.3, rx / 12), dash=dash)

    def skvrna(self, cx, cy, rx, ry, barva=TUZKA, rot=0, op=1.0):
        d = self._catmull(self.ovalm(cx, cy, rx, ry, rot), True)
        self.el.append(f'<path d="{d}" fill="{barva}" fill-opacity="{op}"/>')

    def srafy(self, pts, uhel=45, krok=9, barva=TUZKA, w=1.1, op=0.55):
        """Šrafování uvnitř mnohoúhelníku (stín)."""
        a = math.radians(uhel)
        c, s = math.cos(a), math.sin(a)
        rot = [(x * c + y * s, -x * s + y * c) for x, y in pts]
        ys = [p[1] for p in rot]
        y = min(ys) + krok / 2
        while y < max(ys):
            xs = []
            for (x1, y1), (x2, y2) in zip(rot, rot[1:] + rot[:1]):
                if (y1 <= y) != (y2 <= y):
                    xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
            xs.sort()
            for x1, x2 in zip(xs[::2], xs[1::2]):
                p = (x1 * c - y * s, x1 * s + y * c)
                q = (x2 * c - y * s, x2 * s + y * c)
                self._path("M%.1f %.1fL%.1f %.1f" % (
                    self._j(p[0], 1.5), self._j(p[1], 1.5),
                    self._j(q[0], 1.5), self._j(q[1], 1.5)), barva, w, op)
            y += krok

    def sipka(self, a, b, barva=SVETLO, w=3.2, dash=None, hrot=13):
        self.cara(a, b, barva, w, dash=dash)
        u = math.atan2(b[1] - a[1], b[0] - a[0])
        for d in (2.6, -2.6):
            self.cara(b, (b[0] + hrot * math.cos(u + d), b[1] + hrot * math.sin(u + d)), barva, w)

    def oblouk(self, cx, cy, r, od, do, barva=SVETLO, w=2.0, dash=None):
        pts = [(cx + r * math.cos(math.radians(od + (do - od) * i / 8)),
                cy + r * math.sin(math.radians(od + (do - od) * i / 8))) for i in range(9)]
        self.krivka(pts, barva, w, jit=0.6, dash=dash)

    def text(self, x, y, s, size=21, barva=TUZKA, anchor="start", tucne=False):
        b = ' font-weight="bold"' if tucne else ""
        self.el.append(
            f'<text x="{x}" y="{y}" font-size="{size}" fill="{barva}" text-anchor="{anchor}"'
            f' stroke="{PAPIR}" stroke-width="5" paint-order="stroke"{b}>{escape(s)}</text>')

    # --- malířské prvky -------------------------------------------------
    def lavis(self, pts, barva, op=0.5, posun=(3, 4), hladce=True):
        """Lehce posunutá barevná skvrna pod kresbou, jako akvarel."""
        base = [(self._j(x + posun[0], 2.5), self._j(y + posun[1], 2.5)) for x, y in pts]
        d = self._catmull(base, True) if hladce else "M" + "L".join("%.1f %.1f" % p for p in base) + "Z"
        self.el.append(f'<path d="{d}" fill="{barva}" fill-opacity="{op}"/>')

    def tvar(self, pts, fill, w=2.5, barva=TUZKA, stin=None):
        """Uzavřený tvar s výplní, obrysem a volitelným akvarelovým stínem."""
        self.krivka(pts, barva, w, closed=True, fill=fill, jit=0.9)
        if stin:
            self.lavis(pts, stin, 0.22, (0, 0))

    def koncetina(self, pts, sirky, fill="#dccbab", w=2.2, barva=TUZKA):
        """Zužující se tvar podél osy (noha, ocas, paže)."""
        leva, prava = [], []
        for i, (x, y) in enumerate(pts):
            ax, ay = pts[max(0, i - 1)]
            bx, by = pts[min(len(pts) - 1, i + 1)]
            d = math.hypot(bx - ax, by - ay) or 1
            nx, ny = -(by - ay) / d, (bx - ax) / d
            h = sirky[i] / 2
            leva.append((x + nx * h, y + ny * h))
            prava.append((x - nx * h, y - ny * h))
        self.tvar(leva + prava[::-1], fill, w, barva)

    def kuzel(self, a, b, sirka=90, barva=SVETLO, op=0.42):
        """Světelný kužel od zdroje a k cíli b, slábne se vzdáleností."""
        u = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2
        c, s = math.cos(u) * sirka / 2, math.sin(u) * sirka / 2
        gid = f"g{len(self.defs)}"
        self.defs.append(
            f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{a[0]:.0f}" y1="{a[1]:.0f}" '
            f'x2="{b[0]:.0f}" y2="{b[1]:.0f}"><stop offset="0" stop-color="{barva}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{barva}" stop-opacity="0.04"/></linearGradient>')
        self.el.append(
            f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0] + c:.1f} {b[1] + s:.1f}'
            f'Q{b[0] + (b[0] - a[0]) * 0.07:.1f} {b[1] + (b[1] - a[1]) * 0.07:.1f} '
            f'{b[0] - c:.1f} {b[1] - s:.1f}Z" fill="url(#{gid})"/>')

    def zem(self, x, y, rx, ry=7):
        """Vržený stín na zemi."""
        self.skvrna(x, y, rx, ry, "#6e6450", op=0.16)
        self.srafy(self.ovalm(x, y, rx, ry), 20, 4.5, w=0.9, op=0.4)

    def stitek(self, blesk):
        """Záhlaví plánu světla."""
        barva = BLESK if blesk else SVETLO
        popis = "S BLESKEM" if blesk else "BEZ BLESKU"
        w = 158 if blesk else 168
        self.el.append(f'<rect x="14" y="12" width="{w}" height="34" rx="17" fill="{barva}"/>')
        self.el.append(f'<text x="{14 + w / 2}" y="36" font-size="19" font-weight="bold" '
                       f'fill="#ffffff" text-anchor="middle">{popis}</text>')

    def nastaveni(self, radek):
        """Spodní pruh s nastavením blesku."""
        self.el.append(f'<rect x="14" y="380" width="{self.w - 28}" height="30" rx="8" '
                       f'fill="{BLESK}" fill-opacity="0.1"/>')
        self.text(self.w / 2, 401, radek, 19, BLESK, "middle")

    # --- prvky plánu světla -------------------------------------------
    def _t(self, x, y, smer, m=1.0):
        c, s = math.cos(math.radians(smer)), math.sin(math.radians(smer))
        return lambda u, v: (x + (u * c - v * s) * m, y + (u * s + v * c) * m)

    def fotak(self, x, y, smer=-90, popis=None, dx=0, dy=48):
        """Foťák shora; smer = kam míří objektiv (0 vpravo, -90 nahoru)."""
        t = self._t(x, y, smer)
        self.lavis([t(-14, -29), t(34, -20), t(34, 20), t(-14, 29)], "#6e6450", 0.18, (4, 5), False)
        self.lomena([t(-13, -28), t(8, -28), t(11, -22), t(11, 22), t(8, 28), t(-13, 28)],
                    closed=True, fill="#4d4740", w=2)
        self.lomena([t(11, -13), t(34, -15), t(34, 15), t(11, 13)], closed=True, fill="#6d665c", w=2)
        for u in (18, 27):
            self.cara(t(u, -13), t(u, 13), "#d8d1c3", 1.4, jit=0.3)
        self.skvrna(*t(-2, -18), 3.5, 3.5, "#d8d1c3")
        self.lomena([t(-11, -6), t(3, -6), t(3, 8), t(-11, 8)], closed=True, fill="#8b8272", w=1.6)
        if popis:
            self.text(x + dx, y + dy, popis, 19, anchor="middle")

    def osoba(self, x, y, smer=90, r=17, fill="#c9bda6", vlasy="#8a6f4d"):
        """Člověk shora; smer = kam se dívá."""
        t = self._t(x, y, smer, r / 17)
        self.lavis([t(-22, -34), t(8, -28), t(8, 28), t(-22, 34)], "#6e6450", 0.18, (5, 6))
        self.tvar([t(2, -32), t(10, -20), t(8, 0), t(10, 20), t(2, 32), t(-14, 30), t(-18, 0), t(-14, -30)], fill)
        self.tvar([t(14, -5), t(22, 0), t(14, 5)], "#f3e3cc", 1.8)
        self.tvar([t(17 * math.cos(a / 8 * 6.283), 16 * math.sin(a / 8 * 6.283)) for a in range(8)], vlasy, 2.2)
        for v in (-6, 3):
            self.krivka([t(-12, v * 0.4), t(-2, v), t(12, v * 0.7)], "#5c4932", 1, jit=0.4)

    def pes_shora(self, x, y, smer=90, m=1.0, fill="#d8c29c", tmava="#a98d63"):
        t = self._t(x, y, smer, m)
        self.lavis([t(-50, -18), t(20, -16), t(30, 0), t(20, 16), t(-50, 18)], "#6e6450", 0.18, (5, 6))
        self.koncetina([t(-50, 0), t(-64, 3), t(-76, -3), t(-84, -12)], [11 * m, 9 * m, 7 * m, 3 * m], fill)
        for u, v in ((-40, -15), (-40, 15), (-4, -15), (-4, 15)):
            self.tvar([t(u - 4, v - 3), t(u + 9, v), t(u + 4, v + 4), t(u - 6, v + 2)], tmava, 1.6)
        self.tvar([t(-52, 0), t(-44, -14), t(-26, -12), t(-6, -16), t(8, -9), t(8, 9), t(-6, 16),
                   t(-26, 12), t(-44, 14)], fill)
        self.tvar([t(6, -10), t(16, -12), t(25, -6), t(36, -4), t(36, 4), t(25, 6), t(16, 12), t(6, 10)], fill, 2.2)
        for z in (-1, 1):
            self.tvar([t(12, z * 9), t(5, z * 19), t(-1, z * 17), t(5, z * 8)], tmava, 2)
        self.skvrna(*t(36, 0), 3.4 * m, 3.4 * m)
        for z in (-4, 4):
            self.skvrna(*t(23, z), 1.7 * m, 1.7 * m)

    def slunce(self, x, y, r=22, popis=None, dy=None):
        self.skvrna(x, y, r * 1.9, r * 1.9, "#ffd36b", op=0.22)
        self.oval(x, y, r, r, SVETLO, 3, fill="#ffdf9c")
        for i in range(12):
            a = math.radians(30 * i + 8)
            d = r + (18 if i % 2 else 13)
            self.cara((x + (r + 7) * math.cos(a), y + (r + 7) * math.sin(a)),
                      (x + d * math.cos(a), y + d * math.sin(a)), SVETLO, 2.4)
        if popis:
            self.text(x, y + (dy or r + 40), popis, 19, SVETLO, "middle")

    def blesk(self, x, y, smer=-90):
        t = self._t(x, y, smer)
        self.lomena([t(-20, -9), t(-4, -9), t(-4, 9), t(-20, 9)], BLESK, 2.2, True, "#aebfe0")
        self.lomena([t(-4, -16), t(11, -16), t(11, 16), t(-4, 16)], BLESK, 2.6, True, "#cfdcf5")
        self.cara(t(7, -13), t(7, 13), BLESK, 4, jit=0.3)
        for v in (-11, 0, 11):
            self.cara(t(18, v), t(30, v * 1.9), BLESK, 2.2)

    def deska(self, a, b, popis_bod=None, popis=None):
        """Odrazná deska mezi body a, b."""
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        nx, ny = -(b[1] - a[1]) / d * 5, (b[0] - a[0]) / d * 5
        self.lavis([a, b, (b[0] + nx, b[1] + ny), (a[0] + nx, a[1] + ny)], "#6e6450", 0.2, (4, 5), False)
        self.lomena([(a[0] - nx, a[1] - ny), (b[0] - nx, b[1] - ny), (b[0] + nx, b[1] + ny),
                     (a[0] + nx, a[1] + ny)], TUZKA, 2, True, "#ffffff")
        if popis:
            self.text(*popis_bod, popis, 19, anchor="middle")

    def ramecek(self, m=18):
        """Okraj záběru 3:2 ve scéně."""
        h = (self.w - 2 * m) * 2 / 3
        y = (self.h - h) / 2
        self.lomena([(m, y), (self.w - m, y), (self.w - m, y + h), (m, y + h)],
                    TUZKA, 3, True)

    def tretiny(self, m=18):
        h = (self.w - 2 * m) * 2 / 3
        y = (self.h - h) / 2
        for i in (1, 2):
            x = m + (self.w - 2 * m) * i / 3
            self._path(f"M{x:.0f} {y:.0f}V{y + h:.0f}", "#9a917f", 1.1, 0.7, dash="3 8")
            yy = y + h * i / 3
            self._path(f"M{m} {yy:.0f}H{self.w - m}", "#9a917f", 1.1, 0.7, dash="3 8")

    # --- uložení -------------------------------------------------------
    def svg(self):
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w}" height="{self.h}" role="img" '
            f'font-family="system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif">\n'
            f'<title>{escape(self.nazev)}</title>\n<desc>{escape(self.popis)}</desc>\n'
            f'<rect width="{self.w}" height="{self.h}" rx="10" fill="{PAPIR}"/>\n'
            + (f'<defs>{"".join(self.defs)}</defs>\n' if self.defs else "")
            + "\n".join(self.el) + "\n</svg>\n")

    def uloz(self, cesta):
        with open(cesta, "w", encoding="utf-8") as f:
            f.write(self.svg())
