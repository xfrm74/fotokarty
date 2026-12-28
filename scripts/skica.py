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

    # --- prvky plánu světla -------------------------------------------
    def fotak(self, x, y, smer=-90, popis=None, dx=0, dy=48):
        """Foťák shora; smer = kam míří objektiv (0 vpravo, -90 nahoru)."""
        c, s = math.cos(math.radians(smer)), math.sin(math.radians(smer))
        t = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
        self.lomena([t(-12, -25), t(10, -25), t(10, 25), t(-12, 25)], closed=True, fill="#e8e2d6")
        self.lomena([t(10, -11), t(30, -13), t(30, 13), t(10, 11)], closed=True, fill="#d8d1c3")
        if popis:
            self.text(x + dx, y + dy, popis, 19, anchor="middle")

    def osoba(self, x, y, smer=90, r=17, fill="#efe6d6"):
        """Člověk shora; smer = kam se dívá."""
        c, s = math.cos(math.radians(smer)), math.sin(math.radians(smer))
        self.oval(x - 5 * c, y - 5 * s, r * 0.8, r * 1.8, rot=smer, fill=fill)
        self.oval(x, y, r, r, fill=fill)
        self.cara((x + r * c, y + r * s), (x + (r + 8) * c, y + (r + 8) * s), w=2.4)

    def pes_shora(self, x, y, smer=90, m=1.0):
        c, s = math.cos(math.radians(smer)), math.sin(math.radians(smer))
        t = lambda u, v: (x + (u * c - v * s) * m, y + (u * s + v * c) * m)
        self.oval(*t(-28, 0), 29 * m, 14 * m, rot=smer, fill="#e3d6c0")
        self.oval(*t(8, 0), 14 * m, 13 * m, rot=smer, fill="#e3d6c0")
        self.oval(*t(23, 0), 9 * m, 6 * m, rot=smer, fill="#e3d6c0")
        for v in (-13, 13):
            self.oval(*t(5, v), 8 * m, 4.5 * m, rot=smer + v * 2, fill="#c9b898")
        self.krivka([t(-56, 0), t(-68, 4), t(-76, -4)], w=3)

    def slunce(self, x, y, r=22, popis=None, dy=None):
        self.oval(x, y, r, r, SVETLO, 3, fill="#ffdf9c")
        for i in range(10):
            a = math.radians(36 * i + 8)
            self.cara((x + (r + 7) * math.cos(a), y + (r + 7) * math.sin(a)),
                      (x + (r + 17) * math.cos(a), y + (r + 17) * math.sin(a)), SVETLO, 2.6)
        if popis:
            self.text(x, y + (dy or r + 40), popis, 19, SVETLO, "middle")

    def blesk(self, x, y, smer=-90):
        c, s = math.cos(math.radians(smer)), math.sin(math.radians(smer))
        t = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
        self.lomena([t(-11, -14), t(9, -14), t(9, 14), t(-11, 14)], BLESK, 2.6, True, "#cfdcf5")
        for v in (-11, 0, 11):
            self.cara(t(16, v), t(29, v * 1.9), BLESK, 2.2)

    def deska(self, a, b, popis_bod=None, popis=None):
        """Odrazná deska mezi body a, b."""
        self.cara(a, b, TUZKA, 7)
        self.cara((a[0] + 3, a[1] + 3), (b[0] + 3, b[1] + 3), "#b8ad97", 2)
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
            + "\n".join(self.el) + "\n</svg>\n")

    def uloz(self, cesta):
        with open(cesta, "w", encoding="utf-8") as f:
            f.write(self.svg())
