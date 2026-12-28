import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
rng=np.random.default_rng(11)
INK=(74,50,30); RED=(150,62,38)
def blur(a,r): return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
def study(name,dens=1.0):
    """Z vyrenderovaného modelu udělá kresbu perem: vrstva inkoustu 0..1 (2x rozlišení)."""
    z=np.load(name+'.npz'); img,n,alb,d,mat=z['img'],z['n'],z['alb'],z['d'],z['mat']
    H,W=img.shape; m=mat>=0
    tone=np.where(m,np.clip(img,0,1),1.0)
    tone=np.where(mat==2,.35+tone*.75,tone)
    dark=np.clip((.86-blur(tone,1.6))/.8,0,1)*m
    # oděv vytratit do papíru
    yy=np.arange(H)[:,None]/H
    if name=='main': dark*=np.where(mat==2,np.clip((1-yy)/.3,0,1),1)
    S=2; lay=Image.new('L',(W*S,H*S),0); dr=ImageDraw.Draw(lay)
    nx=blur(n[...,0]*.5+.5,4)*2-1; ny=blur(n[...,1]*.5+.5,4)*2-1
    def field(x,y,cross,base):
        # směr po povrchu (kolmo na průmět normály), jinak základní sklon
        u,v=ny[y,x],nx[y,x]; l=np.hypot(u,v)
        b=np.array([np.cos(base),np.sin(base)])
        if mat[y,x]==3:                      # vlasy: po proudu od pěšinky
            f=np.array([x-W*.56,y-H*.02]); f/=np.linalg.norm(f)+1e-6
            f=f+np.array([0,.9]); return f/np.linalg.norm(f)
        f=np.array([u,v])/(l+1e-6)
        if f@b<0: f=-f
        k=min(1,l*1.5); f=f*k+b*(1-k); f/=np.linalg.norm(f)+1e-6
        return np.array([-f[1],f[0]]) if cross else f
    for step,thr,cross,base,length,op in ((5,.10,False,-.85,17,120),(5,.38,False,.55,14,130),(4,.62,True,-.25,12,150)):
        for gy in range(0,H,step):
            for gx in range(0,W,step):
                x=int(gx+rng.uniform(-2,2)); y=int(gy+rng.uniform(-2,2))
                if not(0<=x<W and 0<=y<H) or not m[y,x]: continue
                k=dark[y,x]
                if k<thr or rng.random()>min(1,(k-thr)*1.9+.3)*dens: continue
                pts=[]
                for sgn in (-1,1):
                    px,py=float(x),float(y); seg=[]
                    for i in range(int(length/4)):
                        f=field(int(px),int(py),cross,base)
                        if seg and f@last<0: f=-f
                        last=f; px+=sgn*f[0]*2.2; py+=sgn*f[1]*2.2
                        if not(0<=px<W and 0<=py<H) or not m[int(py),int(px)]: break
                        seg.append((px*S,py*S))
                    pts=(seg[::-1]+[(x*S,y*S)]) if sgn<0 else pts+seg
                if len(pts)>2: dr.line(pts,fill=int(op*(.55+.45*k)),width=2 if k<.7 else 3,joint='curve')
    # obrysy z hloubky, normál a barvy
    def edge(a): 
        g=np.zeros((H,W),np.float32)
        g[1:]+=np.abs(a[1:]-a[:-1]); g[:,1:]+=np.abs(a[:,1:]-a[:,:-1]); return g
    ed=(edge(d)>.07)|(edge(mat.astype(np.float32))>0)
    ea=np.clip((edge(blur(alb,.8))-.035)*9,0,1)*np.where(mat==3,0,1)
    en=np.clip((edge(blur(n[...,0]*.5+.5,1.2))+edge(blur(n[...,1]*.5+.5,1.2))-.075)*5,0,1)*(mat!=3)
    line=np.clip(ed*.95+ea*.85+en*.55,0,1)
    if name=='main': line*=np.clip((1-yy)/.16,0,1)
    line=np.asarray(Image.fromarray((line*255).astype(np.uint8)).resize((W*S,H*S)).filter(ImageFilter.GaussianBlur(.9)),np.float32)/255
    hatch=np.asarray(lay.filter(ImageFilter.GaussianBlur(.6)),np.float32)/255
    wash=np.asarray(Image.fromarray((blur(dark,3)*255).astype(np.uint8)).resize((W*S,H*S)),np.float32)/255
    ink=1-(1-hatch*.9)*(1-np.clip(line*1.15,0,1))*(1-wash*.42)
    return np.clip(ink,0,1)
# papír
W,H=1500,1200
base=np.array([236,224,196],np.float32)
def noise(r,seed):
    a=np.random.default_rng(seed).random((H,W)); b=blur(a,r); return (b-b.mean())/(b.std()+1e-6)
paper=base+(noise(60,1)*7+noise(8,2)*2.5+noise(.6,3)*3.5)[...,None]
yy,xx=np.mgrid[0:H,0:W]
edge=np.clip((np.maximum(np.abs(xx-W/2)/(W/2),np.abs(yy-H/2)/(H/2))-.86)/.14,0,1)
paper-=edge[...,None]*np.array([26,30,34])
for _ in range(90):
    cx,cy,r=rng.integers(0,W),rng.integers(0,H),rng.uniform(.8,3.2)
    paper-=(((xx-cx)**2+(yy-cy)**2)<r*r)[...,None]*np.array([30,44,56])*rng.uniform(.3,.9)
page=Image.fromarray(np.clip(paper,0,255).astype(np.uint8))
def put(ink,xy,size,color=INK):
    a=Image.fromarray((ink*255).astype(np.uint8)).resize(size,Image.LANCZOS)
    page.paste(Image.new('RGB',size,color),xy,a)
def F(s): return ImageFont.truetype('font/caveat.bin',s)
dr=ImageDraw.Draw(page)
def pen(pts,w=2,color=INK,dash=False):
    out=[]
    for a,b in zip(pts,pts[1:]):
        n=max(2,int(np.hypot(b[0]-a[0],b[1]-a[1])/14))
        for i in range(n+1):
            t=i/n; out.append((a[0]+(b[0]-a[0])*t+rng.normal(0,.9),a[1]+(b[1]-a[1])*t+rng.normal(0,.9)))
    if dash:
        for i in range(0,len(out)-1,2): dr.line(out[i:i+2],fill=color,width=w)
    else: dr.line(out,fill=color,width=w,joint='curve')
def arrow(a,b,color=INK,w=3):
    pen([a,b],w,color); u=np.arctan2(b[1]-a[1],b[0]-a[0])
    for d in (2.65,-2.65): pen([b,(b[0]+18*np.cos(u+d),b[1]+18*np.sin(u+d))],w,color)
def note(xy,text,size=38,color=INK): dr.text(xy,text,font=F(size),fill=color)

note((64,34),'009 · Portrét u okna — studie světla',66)
pen([(66,116),(820,110)],3); pen([(70,124),(640,120)],1)
# hlavní studie
put(study('main'),(330,170),(765,935))
# okno jako náčrt
for r in (((86,210),(268,236),(262,640),(84,690)),):
    pen([*r,r[0]],3); pen([(176,223),(172,666)],2); pen([(85,452),(266,440)],2)
    pen([(96,222),(96,678)],1)
for i in range(34):
    y=250+i*12.6+rng.uniform(-4,4); pen([(100+rng.uniform(0,40),y+30),(170+rng.uniform(-30,80),y-24)],1,(176,140,96))
for a,b in (((286,330),(452,372)),((288,430),(442,466)),((284,540),(428,566))): arrow(a,b,RED,2)
note((96,708),'velké okno,',40,RED); note((96,752),'bez přímého slunce',34,RED)
# poznámky ke studii
note((862,165),'bližší oko na horní třetině,',36); note((862,203),'ostřit sem',36)
note((862,241),'+ musí v něm být odlesk!',36,RED); arrow((936,292),(820,472))
note((986,610),'stinná tvář měkká,',36); note((986,648),'ne černá: pomůže deska',36); arrow((980,640),(826,590))
note((86,880),'pozadí tmavší a klidné',36)
# půdorys
note((1210,150),'shora:',36)
pen([(1228,205),(1228,375)],6); dr.ellipse((1322,262,1364,304),outline=INK,width=3); pen([(1326,298),(1306,314)],3)
pen([(1312,380),(1344,378),(1346,404),(1314,406),(1312,380)],3); pen([(1320,378),(1322,366),(1336,366),(1336,378)],2)
pen([(1418,240),(1426,332)],5); arrow((1236,250),(1314,276),RED,2); arrow((1236,330),(1312,300),RED,2)
pen([(1416,284),(1372,282)],2,RED,True)
note((1208,380),'okno',30,RED); note((1396,336),'deska',30); note((1290,410),'foťák 45–90°',30)
pen([(1230,336),(1320,332)],1,INK,True); note((1244,338),'1 m',28)
# tři varianty
note((1120,720),'kam dát okno?',44); pen([(1122,775),(1320,772)],2)
for i,(nm,t1,t2) in enumerate((('a','zepředu','ploché'),('b','45°','tvar, ano!'),('c','z boku','dramatické'))):
    x=1055+i*142
    put(study(nm,.9),(x,800),(150,180))
    note((x+22,990),t1,32); note((x+22,1024),t2,30,RED if i==1 else INK)
pen([(1198,790),(1344,786),(1350,1068),(1196,1074),(1198,790)],2,RED)
note((64,1090),'M · f/5,6 · 1/250 s · ISO auto do 6400 · 60–80 mm · AF-C na oko',44)
pen([(66,1152),(900,1148)],2)
page.save('009-studie.jpg',quality=87)
