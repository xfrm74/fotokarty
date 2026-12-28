import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
rng=np.random.default_rng(5)
W,H,S=1500,1200,2
INK=(62,42,28); RED=(158,58,34)
src=open('draw.py').read()
exec(src[src.index('def blur'):src.index('def study')])
exec(src[src.index('# papír'):src.index('def put')])
ink=Image.new('L',(W*S,H*S),0); red=Image.new('L',(W*S,H*S),0); faint=Image.new('L',(W*S,H*S),0)
def spline(p,step=3.0):
    p=np.array(p,float)
    if len(p)==2: p=np.array([p[0],(p[0]+p[1])/2,p[1]])
    q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); out=[]
    for i in range(1,len(q)-2):
        p0,p1,p2,p3=q[i-1],q[i],q[i+1],q[i+2]; n=max(3,int(np.linalg.norm(p2-p1)/step))
        for t in np.linspace(0,1,n,endpoint=False):
            out.append(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    out.append(p[-1]); return np.array(out)
def stroke(p,w=2.4,a=215,lay=None,wob=1.4,over=9):
    """Jeden tah: špičatý na koncích, lehce se chvěje a přetahuje."""
    lay=ink if lay is None else lay; d=ImageDraw.Draw(lay); c=spline(p)
    for e,i,j in ((0,0,min(3,len(c)-1)),(-1,-1,-min(4,len(c)))):
        v=c[i]-c[j]; v/=np.linalg.norm(v)+1e-6; x=c[i]+v*rng.uniform(0,over)
        c=np.vstack([x,c]) if e==0 else np.vstack([c,x])
    n=len(c); t=np.linspace(0,1,n)
    nrm=np.gradient(c,axis=0)[:,::-1]*[-1,1]; nrm/=np.linalg.norm(nrm,axis=1,keepdims=True)+1e-6
    ph=rng.uniform(0,6,2)
    c=c+nrm*(wob*(np.sin(t*5+ph[0])*.8+np.sin(t*13+ph[1])*.3))[:,None]+rng.uniform(-1,1,2)
    width=w*(.25+.85*np.sin(np.pi*np.clip(t*.92+.04,0,1))**.7)*(1+.2*np.sin(t*7+ph[0]))
    for k in range(n-1):
        d.line([tuple(c[k]*S),tuple(c[k+1]*S)],fill=int(a*(.7+.3*np.sin(np.pi*t[k]))),width=max(1,int(round(width[k]*S))))
def line(p,w=2.4,a=215,times=2,lay=None):
    stroke(p,w,a,lay)
    for _ in range(times-1):
        q=np.array(p,float)+rng.normal(0,2.6,(len(p),2))
        if len(q)>3 and rng.random()<.6:
            i=rng.integers(0,len(q)-3); q=q[i:i+int(rng.integers(3,len(q)-i+1))]
        stroke(q,w*.55,a*.6,lay,2.0,18)
def hatch(poly,ang,gap=9,w=1.5,a=150,lay=None,bend=3,ln=(26,70)):
    """Rázné rovnoběžné šrafy v ploše (mírně přes okraj)."""
    poly=np.array(poly,float); u=np.array([np.cos(np.radians(ang)),np.sin(np.radians(ang))]); v=np.array([-u[1],u[0]])
    uv=np.stack([poly@u,poly@v],1)
    y=uv[:,1].min()+gap/2
    while y<uv[:,1].max():
        xs=[]
        for (x1,y1),(x2,y2) in zip(uv,np.roll(uv,-1,0)):
            if (y1<=y)!=(y2<=y): xs.append(x1+(y-y1)*(x2-x1)/(y2-y1))
        xs.sort()
        for x1,x2 in zip(xs[::2],xs[1::2]):
            x=x1-rng.uniform(0,7)
            while x<x2-4:
                L=min(rng.uniform(*ln),x2-x+rng.uniform(-3,9)); 
                if L<6: break
                yy=y+rng.normal(0,gap*.2)
                p0=u*x+v*yy; p1=u*(x+L)+v*(yy+rng.normal(0,2.5)); m=(p0+p1)/2+v*rng.uniform(0,bend)
                stroke([p0,m,p1],w*rng.uniform(.7,1.25),a*rng.uniform(.6,1.1),lay,.5,3)
                x+=L*rng.uniform(.75,1.05)
        y+=gap
def ell(cx,cy,rx,ry,a0=0,a1=360,n=14,rot=0):
    t=np.radians(np.linspace(a0,a1,n)); c,s=np.cos(np.radians(rot)),np.sin(np.radians(rot))
    x,y=rx*np.cos(t),ry*np.sin(t); return np.stack([cx+x*c-y*s,cy+x*s+y*c],1)

# ---- konstrukce (jen náznak) ----
stroke(ell(714,392,170,178,-205,30,22),1.3,60,faint,3)
stroke([(700,218),(676,300),(664,372)],1.1,55,faint); stroke([(668,664),(690,700),(700,752)],1.1,55,faint)
stroke([(540,452),(590,446)],1.1,60,faint); stroke([(846,434),(900,428)],1.1,60,faint)
stroke([(566,808),(700,760),(880,756),(1000,818)],1.1,55,faint)
# ---- obličej: měkký ovál ----
line([(606,352),(597,400),(596,428),(603,450),(597,478),(598,516),(610,562),(634,604),(662,634),(690,646),(716,640)],2.5,215,2)
line([(716,640),(752,622),(792,588),(820,548),(834,508),(838,478)],2.2,185,2)
# obočí: jemné, po chloupcích
for p,n in (([(603,420),(622,409),(650,413)],9),([(702,413),(732,399),(764,401),(790,417)],15)):
    q=spline(p,1)
    for i in range(n):
        j=int(i/n*(len(q)-8)); x,y=q[j]
        stroke([(x,y+2),(x+9,y-3+i/n*4)],1.7,int(185-60*i/n),ink,.3,2)
def oko(cx,cy,w,h,sk):
    L,R=(cx-w/2,cy+2),(cx+w/2,cy-sk)
    top=[L,(cx-w*.24,cy-h*.42),(cx+w*.06,cy-h*.5),(cx+w*.3,cy-h*.38),R]
    bot=[R,(cx+w*.2,cy+h*.3),(cx-w*.08,cy+h*.4),(cx-w*.3,cy+h*.26),L]
    m=Image.new('L',ink.size,0)
    ImageDraw.Draw(m).polygon([tuple(v*S) for v in np.vstack([spline(top),spline(bot)])],fill=255)
    ir=Image.new('L',ink.size,0); d=ImageDraw.Draw(ir)
    ix,iy,r=cx-w*.05,cy-h*.08,h*.5
    d.ellipse([(ix-r)*S,(iy-r)*S,(ix+r)*S,(iy+r)*S],fill=130,outline=215,width=3)
    d.ellipse([(ix-r*.45)*S,(iy-r*.45)*S,(ix+r*.45)*S,(iy+r*.45)*S],fill=235)
    d.ellipse([(ix-r*.62)*S,(iy-r*.62)*S,(ix-r*.14)*S,(iy-r*.14)*S],fill=0)
    ink.paste(Image.composite(ir,ink,ir.point(lambda v:255 if v>0 else 0)),(0,0),m)
    ImageDraw.Draw(ink).ellipse([(ix-r*.58)*S,(iy-r*.58)*S,(ix-r*.18)*S,(iy-r*.18)*S],fill=0)
    stroke(top,3.4,235,ink,.3,1); stroke([(cx+w*.2,cy-h*.55),R,(R[0]+7,R[1]-5)],2.4,210,ink,.2,1)
    stroke(bot,1.1,120,ink,.3,1)
    stroke([(cx-w*.42,cy-h*.55),(cx,cy-h*1.08),(cx+w*.46,cy-h*.66)],1.4,130,ink,.4,3)
oko(626,445,44,21,3); oko(742,441,62,25,4)
# nos: jen náznak hřbetu, špička a jedno křídlo
stroke([(666,436),(660,470),(648,500)],1.5,95,ink,.5,2)
line([(646,506),(636,522),(640,534),(652,538)],2,185,1)
stroke([(652,538),(662,543),(674,537)],2.2,195,ink,.4,3)
stroke([(678,516),(690,523),(687,535),(676,537)],1.8,160,ink,.4,3)
stroke([(656,533),(662,531),(667,534)],3,200,ink,.2,1)
# ústa: lehký úsměv
line([(636,580),(652,574),(664,569),(673,573),(683,569),(700,573),(724,576)],1.8,165,1)
line([(634,579),(652,583),(672,584),(696,583),(712,581),(726,574)],2.7,225,1)
stroke([(648,590),(664,601),(688,602),(708,592),(718,583)],1.6,140,ink,.4,3)
stroke([(724,570),(729,575),(727,581)],1.5,150,ink,.2,1)
stroke([(668,620),(682,617),(696,620)],1.2,90,ink,.3,2)
# ucho napůl pod vlasy
stroke([(840,452),(856,448),(864,468),(856,500),(842,512)],2,170); stroke([(845,466),(854,470),(847,492)],1.4,130)
# krk (asi čtvrtina výšky hlavy), trapézy, ramena a paže
line([(674,636),(677,672),(674,706),(662,732)],2.5,200,2)
line([(810,590),(802,636),(800,686),(812,720)],2.5,200,2)
line([(662,732),(628,754),(578,768),(530,782),(488,808),(460,848),(444,908),(432,980),(424,1058)],2.8,190,3)
line([(812,720),(846,748),(898,764),(950,780),(990,806),(1016,848),(1032,908),(1042,980),(1048,1058)],2.8,190,3)
line([(656,738),(680,774),(712,794),(742,798),(776,790),(806,768),(822,732)],2.4,180,2)
line([(552,900),(546,952),(538,1006),(540,1058)],2.2,160,2)
line([(930,896),(932,950),(940,1004),(936,1058)],2.2,160,2)
stroke([(552,900),(566,870),(590,850)],1.7,120); stroke([(930,896),(914,866),(890,846)],1.7,120)
stroke([(664,800),(690,810),(722,812)],1.2,80); stroke([(762,812),(794,806),(818,792)],1.2,80)
for p in ([(552,904),(586,920),(622,924)],[(928,898),(896,916),(862,920)],[(436,990),(470,976),(504,978)],[(1038,984),(1006,972),(976,976)]):
    stroke(p,1.4,95)
# pomocné osy trupu
stroke([(470,840),(600,796),(740,790),(880,794),(1010,838)],1.1,50,faint); stroke([(740,800),(744,930),(742,1056)],1.1,45,faint)
# ---- vlasy: od pěšinky ve volných pramenech ----
def pramen(p,n,s,w=1.5,a=135):
    for i in range(n):
        q=np.array(p,float); k=len(q)
        q=q+rng.normal(0,s)*np.array([1,.3])*np.linspace(.2,1,k)[:,None]+rng.normal(0,s*.18,(k,2))
        i0=rng.integers(0,max(1,k-3)); q=q[i0:i0+int(rng.integers(3,k-i0+1))]
        stroke(q,w*rng.uniform(.6,1.4),a*rng.uniform(.55,1.2),ink,1.2,12)
vlevo=[[(690,268),(640,288),(608,330),(596,380),(586,430),(572,500),(578,570),(562,640),(548,690)],
       [(690,250),(622,266),(580,320),(566,390),(560,470),(542,540),(540,620),(512,680)],
       [(694,234),(636,238),(586,280),(558,350),(548,430),(552,510),(536,580)]]
vpravo=[[(690,268),(742,284),(786,324),(816,378),(838,430),(852,500),(842,580),(856,660),(840,740),(850,800)],
        [(694,248),(766,258),(822,308),(854,380),(872,460),(876,550),(896,640),(884,720),(904,790)],
        [(698,230),(778,232),(850,284),(890,360),(898,450),(916,540),(912,620),(938,690)]]
for p in vlevo: line(p,2.1,175,2); pramen(p,34,13,1.3,125)
for p in vpravo: line(p,2.1,175,2); pramen(p,54,16,1.4,140)
pramen([(846,500),(838,580),(852,650),(842,720),(854,770)],16,9,1.9,165)
line([(694,234),(712,222),(752,226)],2,170,1); stroke([(692,236),(686,252),(690,270)],1.6,150)
for p in ([(620,250),(668,218),(730,212),(790,230)],[(548,600),(536,660),(504,706)],[(904,700),(930,740),(966,752)],[(600,330),(584,372),(590,420)]):
    stroke(p,1.2,110,ink,1.5,16)
for p,n in (([(692,240),(742,268),(790,306),(822,366),(846,450),(866,540),(868,640)],40),([(690,240),(650,262),(616,302),(596,356),(584,430)],18)):
    pramen(p,n,7,1.3,135)
hatch([(834,470),(866,520),(884,640),(866,730),(838,700),(826,600)],80,6,1.4,140,ln=(24,70))
for p,n in (([(692,240),(668,276),(636,306),(610,346),(598,396)],16),([(694,240),(730,272),(774,300),(808,340),(826,392),(836,444)],22)):
    line(p,1.8,160,1); pramen(p,n,8,1.3,140)
# ---- stín: lehké šrafy jen na odvrácené straně od okna ----
hatch([(794,400),(822,432),(836,500),(822,548),(792,588),(756,620),(722,636),(746,598),(776,548),(794,488),(786,436)],55,8,1.2,115,ln=(16,44))
hatch([(712,424),(770,412),(790,426),(764,434),(724,434)],55,7,.9,75,ln=(8,18))
hatch([(672,436),(682,480),(694,520),(678,524),(664,478)],58,6,.9,85,ln=(7,18))
hatch([(684,538),(712,544),(722,566),(696,556)],55,7,.9,70,ln=(8,16))
hatch([(682,656),(716,646),(770,618),(808,582),(800,640),(798,690),(766,678),(720,670),(688,662)],55,8,1.3,125,ln=(14,40))
hatch([(946,800),(1008,844),(1038,920),(1044,1040),(948,1040),(938,900)],55,13,1.3,80,ln=(24,70))
hatch([(914,250),(1012,310),(1002,470),(1044,600),(968,660),(930,600),(924,420)],55,16,1.2,65,ln=(50,130))
# ---- okno: pár tahů ----
for p in ([(92,214),(262,248)],[(262,248),(256,636)],[(256,636),(88,688)],[(88,688),(92,214)],[(176,230),(172,660)],[(90,450),(258,438)]):
    line(p,2.6,190,2)
line([(106,226),(102,682)],1.4,110,1)
hatch([(186,252),(250,264),(246,420),(184,426)],-50,17,1,80,ln=(30,80))
hatch([(100,470),(166,462),(162,640),(100,660)],-50,19,1,75,ln=(30,80))
for p in ([(292,322),(372,344),(470,388)],[(290,430),(378,436),(462,458)],[(290,540),(376,536),(456,540)]):
    stroke(p,2.4,210,red); q=p[-1]; o=p[-2]; u=np.arctan2(q[1]-o[1],q[0]-o[0])
    for dd in (2.7,-2.7): stroke([q,(q[0]+19*np.cos(u+dd),q[1]+19*np.sin(u+dd))],2.2,210,red,.5,2)
# ---- tři rychlé varianty ----
for i,(poly,ang) in enumerate(((None,0),(1,55),(2,70))):
    x,y=1122+i*134,878
    stroke(ell(x,y,42,52,-100,280,16),2,200); stroke(ell(x+2,y+2,45,50,20,240,10),1,100)
    stroke([(x-8,y-50),(x-14,y),(x-6,y+50)],1,110); stroke([(x-42,y-6),(x+40,y-10)],1,110)
    for ex in (-23,12): stroke([(x+ex-7,y-8),(x+ex,y-12),(x+ex+8,y-8)],2.6,220)
    stroke([(x-12,y-6),(x-19,y+14),(x-10,y+17)],1.6,180); stroke([(x-22,y+28),(x-10,y+30),(x+4,y+27)],2,200)
    stroke([(x-18,y+52),(x-16,y+76),(x-40,y+90)],2,180); stroke([(x+20,y+46),(x+18,y+74),(x+46,y+90)],2,180)
    hatch([(x-42,y-30),(x-20,y-52),(x+22,y-54),(x+46,y-22),(x+40,y-46),(x+10,y-66),(x-26,y-60)],40,4,1.4,190,ln=(10,30))
    if i==0: hatch([(x+30,y-10),(x+40,y+10),(x+22,y+40),(x+16,y+36)],55,8,1,90,ln=(8,20))
    if i==1: hatch([(x-4,y-30),(x+40,y-26),(x+42,y+10),(x+18,y+46),(x-4,y+50),(x+4,y+24),(x+26,y+2),(x-6,y+2)],55,5.5,1.3,170,ln=(10,34))
    if i==2:
        hatch([(x-6,y-48),(x+38,y-32),(x+42,y+10),(x+18,y+48),(x-8,y+50),(x-12,y)],62,4.5,1.6,210,ln=(12,40))
        hatch([(x-6,y-30),(x+38,y-20),(x+34,y+30),(x-6,y+40)],-35,7,1.2,150,ln=(10,30))
# ---- půdorys ----
line([(1226,200),(1230,378)],4,220,2); stroke(ell(1346,284,22,21,-80,300),2.4,220); stroke([(1328,298),(1304,318)],3,220)
line([(1298,394),(1362,392),(1364,416),(1300,418),(1298,394)],2.4,215,1)
line([(1316,393),(1318,368),(1346,367),(1348,392)],2.4,215,1); stroke([(1319,376),(1345,375)],1.5,170,ink,.2,1)
line([(1420,240),(1428,300),(1424,336)],3.6,210,2)
for p in ([(1240,240),(1314,274)],[(1240,336),(1312,298)]):
    stroke(p,2,200,red); q=np.array(p[1]); u=np.arctan2(p[1][1]-p[0][1],p[1][0]-p[0][0])
    for dd in (2.7,-2.7): stroke([q,q+14*np.array([np.cos(u+dd),np.sin(u+dd)])],1.8,200,red,.4,1)
for x in range(1372,1418,16): stroke([(x+8,283),(x,283)],1.6,170,red,.2,1)
for x in range(1234,1322,17): stroke([(x,340),(x+9,338)],1.4,150,ink,.2,1)
# šipka od poznámky k oku, čára pod nadpisem
stroke([(930,292),(884,346),(826,400),(786,430)],2,190); stroke([(786,430),(806,426)],2,190); stroke([(786,430),(790,410)],2,190)
stroke([(64,118),(420,112),(826,116)],3,210); stroke([(70,128),(660,120)],1.4,150)
for p in ([(1032,588),(900,556),(752,496)],[(752,496),(774,492)],[(752,496),(762,515)]):
    stroke(p,2,205,ink,.8,3)
# ---- složení: zrno tužky ----
def compose(lay,color,k=1.0):
    a=np.asarray(lay.resize((W,H),Image.LANCZOS),np.float32)/255
    g=blur(np.random.default_rng(9).random((H,W)),.8); g=(g-g.mean())/g.std()
    a=np.clip(a*(1+.28*g)*k,0,1)
    page.paste(Image.new('RGB',(W,H),color),(0,0),Image.fromarray((a*255).astype(np.uint8)))
compose(faint,(128,100,72)); compose(ink,INK,1.12); compose(red,RED,1.1)
dr=ImageDraw.Draw(page)
def note(xy,t,s=38,c=INK): dr.text(xy,t,font=ImageFont.truetype('font/caveat.bin',s),fill=c)
note((64,34),'009 · Portrét u okna — studie světla',66)
note((96,708),'velké okno,',40,RED); note((96,752),'bez přímého slunce',34,RED)
note((884,160),'bližší oko na třetinu,',36); note((884,198),'ostřit sem',36); note((884,236),'odlesk!',42,RED)
note((1040,560),'tady zůstane',34); note((1040,596),'světlý trojúhelník',34); note((1040,636),'(Rembrandt)',30,RED)
note((96,900),'pozadí klidné',36); note((96,940),'a tmavší',36)
note((1210,150),'shora:',36); note((1206,384),'okno',30,RED); note((1398,340),'deska',30); note((1286,420),'foťák',30); note((1250,340),'1 m',28)
note((1104,730),'kam dát okno?',44)
for i,(a,b) in enumerate((('zepředu','ploché'),('45°','ano!'),('z boku','drama'))):
    note((1088+i*134,978),a,32); note((1088+i*134,1012),b,30,RED if i==1 else INK)
note((64,1100),'M · f/5,6 · 1/250 · ISO auto do 6400 · 60–80 mm · AF-C na oko',44)
page.save('009-skica.jpg',quality=88)
