import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
rng=np.random.default_rng(4)
W,H,S=1500,1200,2
sk=open('skica.py').read(); ink=Image.new('L',(W*S,H*S),0)
exec(sk[sk.index('def spline'):sk.index('def line(')])
tu=open('tus.py').read()
def T(p): return [(float(x),float(y)) for x,y in p]
exec(tu[tu.index('def wash'):tu.index('def t(p,w=3.2')])
page=Image.new('RGB',(W*S,H*S),(249,247,244))
# ---- kánon: U = výška hlavy (temeno–brada) ----
U=430.0; cx,top=690.0,170.0; E=.70*U/5        # E = šířka oka
TILT=np.radians(-3.5); PIV=np.array([cx,top+U])
def P(u,v):
    """u = vodorovně od osy, v = od temene dolů, obojí v násobcích U; hlava lehce nakloněná."""
    q=np.array([cx+u*U,top+v*U])-PIV; c,s=np.cos(TILT),np.sin(TILT)
    return tuple(PIV+[c*q[0]-s*q[1],s*q[0]+c*q[1]])
def B(u,v): return (cx+u*U, top+v*U)          # tělo bez náklonu
def t(pts,w=3.0,a=245,again=0,over=8): 
    stroke(pts,w,a,ink,.45,over)
    for _ in range(again):
        r=np.array(pts)+rng.normal(0,2.5,(len(pts),2)); stroke(r,w*.4,a*.7,ink,1,18)
def h(uv,*a,**k): t([P(*p) for p in uv],*a,**k)
def hw(uv,col,al,soft=3): wash([P(*p) for p in uv],col,al,soft)
def b(uv,*a,**k): t([B(*p) for p in uv],*a,**k)
def bw(uv,col,al,soft=3): wash([B(*p) for p in uv],col,al,soft)
def mir(uv,s): return [(s*u,v) for u,v in uv]
e=E/U
# ---- vlasy vzadu (podklad) ----
HAIR=(178,150,122)
obrys_L=[(-.02,-.07),(-.22,-.04),(-.36,.10),(-.43,.34),(-.44,.58),(-.49,.82),(-.46,1.04),(-.55,1.26),(-.50,1.48),(-.56,1.66)]
obrys_R=[(-.02,-.07),(.20,-.05),(.36,.09),(.43,.32),(.45,.56),(.51,.80),(.47,1.02),(.57,1.24),(.53,1.46),(.60,1.62)]
hw(obrys_L+[(-.36,1.62),(-.30,1.20),(-.28,.80),(-.33,.46),(-.28,.22),(-.02,.08)],HAIR,120)
hw(obrys_R+[(.40,1.60),(.33,1.20),(.29,.80),(.33,.46),(.27,.22),(-.02,.08)],HAIR,130)
# ---- krk a ramena (2,5 šířky hlavy) ----
for s in (-1,1):
    b([(s*.175,.86),(s*.162,1.04),(s*.19,1.18),(s*.30,1.25),(s*.52,1.31),(s*.72,1.39),(s*.83,1.52),(s*.875,1.74),(s*.89,2.02),(s*.90,2.14)],3.6)
    b([(s*.55,1.78),(s*.545,1.98),(s*.56,2.14)],2.4,220)
# tričko a sako
bw([(-.19,1.17),(-.30,1.25),(-.52,1.31),(-.72,1.39),(-.83,1.52),(-.875,1.74),(-.89,2.02),(-.90,2.15),(-.20,2.15),(-.22,1.75),(-.24,1.45)],(84,90,108),150)
bw([(.19,1.17),(.30,1.25),(.52,1.31),(.72,1.39),(.83,1.52),(.875,1.74),(.89,2.02),(.90,2.15),(.20,2.15),(.22,1.75),(.24,1.45)],(70,76,94),170)
for s in (-1,1):
    b([(s*.19,1.19),(s*.235,1.40),(s*.215,1.66),(s*.19,1.92),(s*.185,2.14)],3.2)
    b([(s*.215,1.30),(s*.31,1.46),(s*.25,1.52),(s*.30,1.57),(s*.195,1.82)],2.2,220)
b([(-.19,1.19),(-.12,1.31),(0,1.36),(.12,1.31),(.19,1.19)],2.8)
b([(-.14,1.245),(-.05,1.28),(-.01,1.285)],1.3,120); b([(.14,1.245),(.05,1.28),(.01,1.285)],1.3,120)
# stín pod bradou a na odvrácené straně krku
SH=(152,128,132)
hw([(-.12,.95),(0,.995),(.12,.95),(.20,.87),(.17,1.04),(.175,1.12),(.05,1.10),(-.06,1.03)],SH,88,4)
# ---- obličej ----
oval_L=[(-.345,.36),(-.350,.52),(-.335,.66),(-.295,.79),(-.215,.895),(-.115,.975),(0,1.0)]
h(oval_L,3.4); h([(u*-1,v) for u,v in oval_L],4.6)
# světlo zleva: měkký stín vpravo
hw([(.345,.30),(.350,.52),(.335,.66),(.295,.79),(.215,.895),(.115,.975),(.07,.985),(.17,.86),(.235,.70),(.25,.55),(.29,.40),(.27,.28)],SH,72,5)
hw([(.075*.0+.012,.50),(.035,.62),(.075,.695),(.05,.715),(.03,.695),(.012,.60)],SH,70,3)
for s,sh in ((-1,False),(1,True)):
    # obočí ve výši 0,43
    br=mir([(.42*e,.438),(.95*e,.408),(1.45*e,.405),(1.95*e,.435)],s)
    h(br,6.2,235); h([(u,v+.008) for u,v in br[:3]],2.4,190)
    # oči v polovině hlavy, mezera jedno oko
    ex=s*e; o=lambda du,dv:(ex+du*e*s,.505+dv*e)
    top_lid=[o(-.50,.04),o(-.22,-.17),o(.10,-.22),o(.36,-.14),o(.52,-.02)]
    ring=[P(*p) for p in top_lid]+[P(*o(du,dv)) for du,dv in ((.25,.16),(-.05,.19),(-.32,.12))]
    m=Image.new('L',page.size,0); ImageDraw.Draw(m).polygon([tuple(v*S) for v in spline(ring+ring[:1],1)],fill=255)
    d=ImageDraw.Draw(page); d.polygon([tuple(v*S) for v in spline(ring+ring[:1],1)],fill=(253,252,250))
    ir=page.copy(); di=ImageDraw.Draw(ir); c=np.array(P(ex,.505-.03*e))*S; r=.245*E*S
    di.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r],fill=(104,116,100),outline=(34,30,30),width=4)
    di.ellipse([c[0]-r*.45,c[1]-r*.45,c[0]+r*.45,c[1]+r*.45],fill=(20,18,20))
    di.ellipse([c[0]-r*.6,c[1]-r*.55,c[0]-r*.15,c[1]-r*.1],fill=(255,255,255))
    page.paste(ir,(0,0),m)
    h(top_lid,6.4,250,over=3); h([o(.30,-.17),o(.52,-.02),o(.70,-.13)],3.2,245,over=2)
    for du,dv in ((.34,-.15),(.46,-.08)): h([o(du,dv),o(du+.10,dv-.10),o(du+.22,dv-.16)],1.8,230,over=0)
    h([o(-.34,.14),o(-.05,.20),o(.28,.16),o(.48,.05)],1.7,160,over=2)
    h([o(-.42,-.20),o(-.02,-.40),o(.45,-.28)],1.8,170,over=3)
# nos: šířka jedno oko, spodek v 0,713
h([(.022,.52),(.030,.60),(.048,.665),(.058,.690)],2.0,190,over=2)
h([(-.050,.680),(-.066,.700),(-.050,.714),(-.034,.708)],2.4,220,over=1)
h([(.052,.678),(.070,.699),(.054,.715),(.036,.708)],2.8,235,over=1)
h([(-.030,.708),(0,.724),(.030,.709)],2.6,230,over=1)
# rty: střed ve 0,81, koutky pod vnitřní půlkou zorniček
M=.812; k=.82*e
up=[(-k,M),(-.55*k,M-.022),(-.22*k,M-.038),(0,M-.026),(.22*k,M-.038),(.55*k,M-.022),(k,M-.004)]
low=[(k,M-.004),(.6*k,M+.034),(.2*k,M+.052),(-.2*k,M+.052),(-.6*k,M+.033),(-k,M)]
hw(up+low[1:-1],(202,34,52),240,1)
hw([(-.25*k,M+.022),(0,M+.017),(.28*k,M+.021),(0,M+.034)],(255,184,184),170,2)
h([(-k,M),(-.4*k,M+.002),(0,M+.008),(.4*k,M+.001),(k,M-.004)],3.0,245,over=4)
h(up,1.8,200,over=1); h(low[1:-1],1.8,180,over=1)
h([(-.035,.905),(0,.912),(.035,.904)],1.4,110)
# ---- vlasy vpředu: pěšinka a velké oblouky kolem tváře ----
h(obrys_L,4.2,again=2); h(obrys_R,4.6,again=2)
for s in (-1,1):
    rim=[(-.02,.085),(s*.17,.13),(s*.27,.24),(s*.325,.40),(s*.335,.55),(s*.30,.74),(s*.315,.92),(s*.38,1.10),(s*.34,1.32),(s*.40,1.52),(s*.37,1.68)]
    h(rim,3.6,again=1)
    for dx,w,i0,i1 in ((.035,2.2,0,7),(.065,3.0,1,11),(.095,1.8,0,9),(.02,1.6,4,11),(.11,1.5,3,11)):
        pts=[(u+s*dx*(1 if v<.9 else 1.25),v-(.05 if v<.3 else 0)) for u,v in rim[i0:i1]]
        h(pts,w,220,over=16)
    h([(-.02,-.02),(s*.20,.03),(s*.33,.18),(s*.38,.40)],2.0,210,over=14)
h([(-.02,-.07),(-.026,.02),(-.018,.085)],2.6)
# ---- okno ----
for u0 in (-1.36,-.86): t([(cx+u0*U,150),(cx+(u0+.02)*U,760)],3.2,220,1)
for v0 in (150,455,760): t([(cx-1.36*U,v0),(cx-.85*U,v0+6)],2.8,210,1)
for i in range(9): t([(132+i*9,420-i*24),(180+i*13,360-i*24)],1.3,90,0,4)
page.paste(Image.new('RGB',page.size,(24,21,24)),(0,0),ink)
page=page.resize((W,H),Image.LANCZOS); dr=ImageDraw.Draw(page)
def note(xy,s,sz=36,c=(40,34,34)): dr.text(xy,s,font=ImageFont.truetype('font/caveat.bin',sz),fill=c)
RD=(190,30,48)
def sip(p,c=(40,34,34)):
    dr.line(p,fill=c,width=3); q=np.array(p[-1]); o=np.array(p[-2]); u=np.arctan2(*(q-o)[::-1])
    for d in (2.65,-2.65): dr.line([tuple(q),tuple(q+15*np.array([np.cos(u+d),np.sin(u+d)]))],fill=c,width=3)
note((40,26),'009 · Portrét u okna',60)
for y in (300,390,480): sip([(356,y),(462,y+34)],RD)
note((90,800),'velké okno z boku',38,RD); note((90,844),'bez přímého slunce',34,RD)
note((1090,210),'oči na horní třetině,',36); note((1090,248),'ostřit na bližší',36); sip([(1080,240),tuple(np.array(P(1.6*e,.50))+[8,-4])])
note((1090,480),'stinná strana',36); note((1090,518),'od okna',36); sip([(1080,505),tuple(np.array(P(.31,.66)))])
note((1120,760),'shora:',38)
K=(30,28,30)
dr.line([(1140,830),(1146,1010)],fill=K,width=7); dr.ellipse([1250,890,1296,934],outline=K,width=4); dr.line([(1256,924),(1230,944)],fill=K,width=4)
for y0,y1 in ((866,896),(970,924)): sip([(1152,y0),(1238,y1)],RD)
dr.rounded_rectangle([1246,1010,1306,1038],6,outline=K,width=3); dr.rectangle([1262,984,1290,1010],outline=K,width=3)
dr.line([(1372,860),(1376,966)],fill=K,width=5)
note((1118,1016),'okno',30,RD); note((1386,900),'deska',30); note((1246,1046),'foťák',30)
note((40,1140),'M · f/5,6 · 1/250 · ISO auto do 6400 · 60–80 mm · AF-C na oko',40)
page.save('009-kanon.jpg',quality=92)
