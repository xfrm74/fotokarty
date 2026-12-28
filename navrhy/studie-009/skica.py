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

# ---- konstrukce (slabě) ----
for p in (ell(712,392,168,176,-200,175,24), ell(706,388,162,184,-60,285,22)): stroke(p,1.4,75,faint,3)
stroke([(690,222),(664,330),(660,430),(652,520),(668,600),(690,668)],1.3,95,faint)
for y,dx in ((442,0),(532,6),(584,10)):
    stroke([(548,y+8+dx*.3),(660,y-4),(760,y-6),(868,y-16)],1.2,80,faint)
stroke([(560,800),(700,752),(880,748),(1000,812)],1.2,70,faint)
stroke([(742,330),(748,560)],1,55,faint)
# ---- obličej ----
line([(603,338),(590,385),(586,418),(600,446),(588,488),(596,540),(622,596),(652,632),(684,650),(716,642)],3.2,225,3)
line([(716,642),(762,618),(806,578),(832,532),(841,500)],2.9,215,3)
line([(832,432),(856,420),(874,440),(870,478),(854,508),(836,518)],2.6,200)
line([(842,446),(860,450),(852,474),(846,494)],1.6,160,1)
line([(600,340),(636,308),(688,294),(712,290)],2.2,190)
line([(712,290),(760,304),(800,348),(824,398),(832,444)],2.4,200)
# obočí
for p in ([(597,420),(618,406),(652,412)],[(699,412),(734,397),(766,400),(788,414)]):
    line(p,3.4,200,3)
# oči
def oko(cx,cy,w):
    line([(cx-w/2,cy+3),(cx-w/5,cy-10),(cx+w/5,cy-9),(cx+w/2,cy+1)],3.6,240,2)
    stroke([(cx-w/2+4,cy-13),(cx,cy-21),(cx+w/2,cy-11)],1.6,150)
    stroke([(cx-w/2+5,cy+6),(cx,cy+11),(cx+w/2-5,cy+5)],1.7,160)
    d=ImageDraw.Draw(ink); r=w*.17
    d.ellipse([(cx-3-r)*S,(cy-8)*S,(cx-3+r)*S,(cy+8)*S],fill=225)
    d.ellipse([(cx-9)*S,(cy-6)*S,(cx-3)*S,cy*S],fill=0)
    hatch([(cx-w/2,cy-6),(cx,cy-12),(cx+w/2,cy-5),(cx,cy-2)],35,5,1,110,ln=(8,18))
oko(624,444,46); oko(741,442,62)
# nos
line([(668,428),(658,466),(640,506),(634,522),(642,535),(656,540)],2.6,205,2)
line([(656,540),(670,544),(684,532),(696,526),(696,512),(686,504)],2.4,200,2)
stroke([(662,536),(672,533),(680,536)],3,220)
# ústa
line([(636,584),(656,574),(669,579),(682,573),(700,577),(732,582)],2.4,205,2)
line([(636,584),(668,588),(690,586),(732,582)],3.2,225,2)
stroke([(652,602),(678,611),(708,600),(720,590)],2,170)
stroke([(664,626),(682,622),(700,625)],1.5,120)
# krk a ramena
line([(674,650),(678,700),(668,738),(646,766)],2.8,205)
line([(826,546),(808,612),(804,684),(818,730),(842,748)],2.8,205)
stroke([(716,668),(742,720),(752,770)],1.3,100)
line([(646,766),(590,780),(512,812),(448,858),(418,920),(404,1000)],3,195,3)
line([(842,748),(916,772),(982,806),(1036,856),(1060,920),(1070,1010)],3,195,3)
line([(646,766),(690,810),(742,842),(800,798),(842,748)],2.4,180)
for p in ([(560,860),(548,940),(556,1010)],[(930,850),(952,920),(944,1006)],[(640,812),(690,880),(708,960)],[(470,900),(520,870),(590,864)]):
    stroke(p,1.8,110)
# ---- vlasy ----
obrys=[[(712,206),(640,224),(590,274),(574,346),(586,372),(566,430),(560,500),(568,566),(544,636),(526,668),(556,704),(586,676)],
       [(712,206),(792,214),(856,260),(894,336),(906,424),(898,520),(912,600),(944,668),(924,724),(880,748),(858,700)]]
for p in obrys: line(p,3,200,3)
def pramen(p,n,s,w=1.6,a=140):
    for i in range(n):
        q=np.array(p,float)+rng.normal(0,s,2)+rng.normal(0,s*.45,(len(p),2))
        k=len(q); i0=rng.integers(0,max(1,k-2)); q=q[i0:i0+int(rng.integers(3,k+1))]
        stroke(q,w*rng.uniform(.6,1.4),a*rng.uniform(.6,1.2),ink,1.6,14)
pramen([(712,286),(660,262),(618,292),(592,344),(580,390)],22,10)
pramen([(714,286),(770,250),(838,286),(874,360),(882,440)],30,13)
pramen([(720,252),(800,262),(858,340),(870,420),(866,520),(884,610),(918,682)],34,14)
pramen([(590,372),(578,440),(580,520),(578,590),(556,660)],24,9)
pramen([(866,430),(880,540),(870,640),(880,720)],22,11,1.8,170)
pramen([(846,520),(838,610),(852,690)],16,9,2,190)
hatch([(836,540),(870,520),(890,640),(866,720),(834,690),(816,620)],78,6,1.8,190)
hatch([(586,400),(600,470),(588,560),(566,640),(560,560),(570,470)],100,8,1.4,120)
# ---- stíny (světlo zleva: Rembrandtův trojúhelník na bližší tváři) ----
tvar=[(676,424),(702,470),(697,522),(702,558),(726,552),(786,478),(724,462),(712,438),(760,420),(806,414),(828,450),(830,530),(804,580),(758,622),(716,640),(718,604),(734,582),(700,540),(686,500),(672,450)]
hatch(tvar,52,9,1.6,140)
hatch([(780,420),(828,450),(830,532),(792,590),(760,610),(792,520)],52,8,1.6,140)
hatch([(786,440),(828,470),(826,550),(788,590)],-30,11,1.1,90)
hatch([(668,430),(686,500),(692,528),(670,540),(660,520),(668,470)],60,6,1.2,120,ln=(10,30))
hatch([(642,540),(684,540),(690,556),(658,562)],55,6,1.3,130,ln=(10,22))
hatch([(640,584),(668,576),(700,578),(728,582),(690,590),(656,590)],40,5,1.2,140,ln=(10,24))
hatch([(658,616),(696,612),(700,624),(668,628)],40,6,1.1,100,ln=(8,20))
hatch([(682,654),(718,648),(770,620),(820,570),(808,660),(812,718),(772,706),(722,690),(684,672)],55,8,1.7,160)
hatch([(724,660),(806,614),(800,700),(760,700)],-28,10,1.2,100)
hatch([(600,412),(650,416),(652,432),(604,430)],50,6,1,90,ln=(8,20))
hatch([(694,416),(776,410),(784,428),(700,432)],50,7,1,100,ln=(8,20))
hatch([(930,800),(1030,860),(1064,960),(1060,1020),(980,930)],55,13,1.4,90,ln=(30,90))
# pozadí jen za stinnou stranou, ať světlá tvář vystoupí
hatch([(904,240),(1010,300),(1000,470),(1046,600),(960,660),(924,600),(916,420)],55,15,1.3,75,ln=(50,130))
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
    x,y=1100+i*140,878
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
for p in ([(1306,388),(1352,385),(1354,412),(1308,415),(1306,388)],[(1320,386),(1322,370),(1338,369),(1339,385)]): line(p,2.4,210,1)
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
    note((1062+i*140,978),a,32); note((1062+i*140,1012),b,30,RED if i==1 else INK)
note((64,1100),'M · f/5,6 · 1/250 · ISO auto do 6400 · 60–80 mm · AF-C na oko',44)
page.save('009-skica.jpg',quality=88)
