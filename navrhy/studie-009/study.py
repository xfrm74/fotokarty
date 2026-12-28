import numpy as np, sys
from PIL import Image, ImageFilter
rng=np.random.default_rng(3)
W,H=1200,800
def V(*a): return np.array(a,np.float32)
def ell(p,c,r):
    q=(p-V(*c))/V(*r); k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/V(*r),axis=-1)
    return k0*(k0-1)/(k1+1e-9)
def sph(p,c,r): return np.linalg.norm(p-V(*c),axis=-1)-r
def cap(p,a,b,r1,r2=None):
    r2=r1 if r2 is None else r2; a,b=V(*a),V(*b); ab=b-a
    t=np.clip(((p-a)@ab)/(ab@ab),0,1)
    return np.linalg.norm(p-a-t[:,None]*ab,axis=-1)-(r1+(r2-r1)*t)
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def rot(p,yaw,pitch,roll,piv=(0,-.9,0)):
    q=p-V(*piv)
    for ang,i,j in ((yaw,0,2),(pitch,2,1),(roll,0,1)):
        c,s=np.cos(np.radians(ang)),np.sin(np.radians(ang))
        a=q[:,i].copy(); b=q[:,j].copy(); q=q.copy(); q[:,i]=c*a-s*b; q[:,j]=s*a+c*b
    return q+V(*piv)
YAW,PITCH,ROLL=15,-2,-4
def parts(pw):
    p=rot(pw,YAW,PITCH,ROLL)
    head=ell(p,(0,.22,-.08),(.76,.93,.88))
    head=smin(head,ell(p,(0,-.22,.1),(.58,.74,.66)),.28)
    head=smin(head,sph(p,(0,-.76,.46),.17),.22)
    m=p.copy(); m[:,0]=np.abs(m[:,0])
    head=smin(head,sph(m,(.36,-.16,.50),.19),.2)
    head=smin(head,cap(m,(0,.2,.72),(.45,.2,.55),.1,.07),.16)
    head=smax(head,-ell(m,(.27,.045,.88),(.17,.12,.17)),.11)
    eye=sph(m,(.27,.035,.63),.13)
    lidu=smax(sph(m,(.27,.035,.632),.149),-(m[:,1]-.075+(m[:,0]-.27)**2*1.6),.015)
    lidl=smax(sph(m,(.27,.035,.632),.142),(m[:,1]+.02-(m[:,0]-.27)**2*1.2),.015)
    head=smin(head,smin(lidu,lidl,.01),.045)
    nose=cap(p,(0,.14,.70),(0,-.24,.93),.055,.085)
    nose=smin(nose,sph(p,(0,-.265,.91),.095),.07)
    nose=smin(nose,sph(m,(.095,-.295,.81),.07),.06)
    nose=smax(nose,-sph(m,(.065,-.37,.89),.036),.02)
    head=smin(head,nose,.1)
    ul=smin(cap(m,(0,-.485,.765),(.2,-.52,.66),.034,.012),sph(p,(0,-.49,.765),.034),.03)
    ll=ell(p,(0,-.578,.722),(.15,.046,.075))
    lips=smin(ul,ll,.02)
    head=smin(head,lips,.06)
    head=smax(head,-cap(m,(0,-.538,.82),(.2,-.535,.69),.014,.006),.02)
    ear=ell(m,(.76,-.04,-.1),(.08,.22,.14))
    ear=smax(ear,-ell(m,(.83,-.03,-.07),(.05,.13,.08)),.03)
    head=smin(head,ear,.05)
    neck=cap(pw,(0,-.55,-.12),(0,-1.55,-.2),.33,.40)
    skin=smin(head,neck,.2)
    mm=pw.copy(); mm[:,0]=np.abs(mm[:,0])
    torso=cap(mm,(.1,-1.62,-.28),(1.12,-2.02,-.3),.34,.36)
    torso=smin(torso,cap(mm,(1.12,-2.02,-.3),(1.42,-3.4,-.3),.36,.3),.2)
    torso=smin(torso,ell(pw,(0,-2.6,-.18),(1.08,1.3,.66)),.38)
    torso=smax(torso,-cap(pw,(0,-1.3,.2),(0,-1.78,.52),.3,.04),.06)
    torso=torso+.007*np.sin(pw[:,0]*9+pw[:,1]*4)*np.sin(pw[:,1]*7)
    collar=cap(pw,(-.4,-1.42,-.02),(0,-1.62,.24),.07); collar=np.minimum(collar,cap(pw,(.4,-1.42,-.02),(0,-1.62,.24),.07))
    torso=np.minimum(torso,collar+.02)
    # vlasy
    hair=ell(p,(0,.33,-.16),(.89,1.03,1.0))
    sides=cap(m,(.64,.25,-.18),(.74,-1.15,-.22),.27,.2)
    back=cap(p,(0,.1,-.55),(0,-1.2,-.5),.62,.5)
    hair=smin(hair,np.minimum(sides,back),.25)
    part=p.copy(); part[:,0]-=.18
    face=ell(part,(-.16,-.36,.80),(.75,1.08,.80))
    hair=smax(hair,-face,.09)
    ang=np.arctan2(p[:,0]-.18,p[:,1]-1.2)
    hair=hair+0.011*np.sin(ang*55+3*np.sin(p[:,1]*5))+0.008*np.sin(ang*23+p[:,2]*9)
    return eye,skin,torso,hair*.85,p,m
def sdf(p):
    e,s,t,h,_,_=parts(p); return np.minimum(np.minimum(e,s),np.minimum(t,h))
def render(name,W,H,span,cy,light):
    # kamera
    cam=V(0,cy,9.0); fov=span/9.0   # výška záběru
    xs=(np.arange(W)+.5-W/2)/H*fov; ys=-(np.arange(H)+.5-H/2)/H*fov
    X,Y=np.meshgrid(xs,ys)   # motiv na pravé třetině
    D=np.stack([X,Y,-np.ones_like(X)],-1).reshape(-1,3).astype(np.float32)
    D/=np.linalg.norm(D,axis=1,keepdims=True)
    t=np.full(len(D),6.5,np.float32); hit=np.zeros(len(D),bool); alive=np.arange(len(D))
    for i in range(130):
        P=cam+D[alive]*t[alive,None]; d=sdf(P)
        h=d<.0025; hit[alive[h]]=True
        t[alive]+=np.where(h,0,d*.8)
        alive=alive[(~h)&(t[alive]<12)]
        if not len(alive): break
    idx=np.where(hit)[0]; P=cam+D[idx]*t[idx,None]
    e=.004
    N=np.stack([sdf(P+V(*o))-sdf(P-V(*o)) for o in ((e,0,0),(0,e,0),(0,0,e))],-1)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    L=V(*light); L/=np.linalg.norm(L)
    sh=np.ones(len(P),np.float32); s=np.full(len(P),.03,np.float32); act=np.arange(len(P))
    for i in range(60):
        d=sdf(P[act]+N[act]*.012+L*s[act,None])
        sh[act]=np.minimum(sh[act],np.clip(5.5*d/s[act],0,1)); s[act]+=np.clip(d,.025,.2)
        act=act[(s[act]<3.5)&(sh[act]>.02)]
    ao=np.zeros(len(P),np.float32)
    for k,dist in enumerate((.04,.1,.2,.34)):
        ao+=np.clip((dist-sdf(P+N*dist))/dist,0,1)*(.5**k)
    ao=np.clip(1-ao*.55,0,1)
    eye,skin,torso,hair,p,m=parts(P)
    mat=np.argmin(np.stack([eye,skin,torso,hair]),0)
    alb=np.select([mat==0,mat==1,mat==2,mat==3],[.66,.74,.44,.22]).astype(np.float32)
    # kresba detailů v materiálu
    ex=m[:,0]-.262; ey=m[:,1]-.03
    r=np.hypot(ex,ey)
    iris=(mat==0)&(r<.062)&(p[:,2]>.6); alb[iris]=.2; alb[(mat==0)&(r<.028)]=.05
    lash=(np.abs(m[:,1]-.078+(m[:,0]-.27)**2*1.9)<.017)&(np.abs(m[:,0]-.27)<.14)&(p[:,2]>.64); alb[lash]*=.3
    brow=np.exp(-((m[:,1]-.235+(m[:,0]-.32)**2*.9)/.033)**2)*((m[:,0]>.08)&(m[:,0]<.52)&(p[:,2]>.5))*(mat==1)
    alb*=1-.55*brow*(.7+.6*rng.random(len(P)).astype(np.float32))
    lipm=(np.abs(p[:,0])<.185*(1-((p[:,1]+.54)/.12)**2).clip(0,1)**.5)&(p[:,1]<-.455)&(p[:,1]>-.645)&(p[:,2]>.6)&(mat==1); alb[lipm]*=.68
    alb[(np.abs(p[:,1]+.535+m[:,0]**2*.05)<.009)&(m[:,0]<.21)&(p[:,2]>.62)]*=.35
    ang=np.arctan2(p[:,0]-.18,p[:,1]-1.2)
    alb=np.where(mat==3,alb*(1+.55*np.sin(ang*90+4*np.sin(p[:,1]*4))*np.sin(ang*37+p[:,2]*6)+.25*np.sin(ang*210)),alb)
    alb=np.where(mat==2,alb*(1+.08*np.sin(P[:,0]*160)),alb)
    ndl=N@L
    diff=np.clip((ndl+.18)/1.18,0,1)*(.12+.88*sh)
    fill=np.clip(N@V(.8,-.1,.6),0,1)*.2
    col=alb*(1.25*diff+.16*ao+fill*ao)
    Hf=L+V(0,0,1); Hf/=np.linalg.norm(Hf)
    spec=np.clip(N@Hf,0,1)**30*sh
    col+=spec*np.select([mat==0,mat==1,mat==3],[.0,.09,.07],0)
    # odlesk v oku
    for sx in (-1,1):
        g=(mat==0)&(np.hypot(p[:,0]-sx*.27+.035,p[:,1]-.06)<.02)&(p[:,2]>.6); col[g]=1.0
    img=np.zeros(W*H,np.float32); img[idx]=col
    nm=np.zeros((W*H,3),np.float32); nm[idx]=N
    al=np.zeros(W*H,np.float32); al[idx]=alb
    dp=np.zeros(W*H,np.float32); dp[idx]=t[idx]
    mt=np.full(W*H,-1,np.int8); mt[idx]=mat
    np.savez(name,img=img.reshape(H,W),n=nm.reshape(H,W,3),alb=al.reshape(H,W),d=dp.reshape(H,W),mat=mt.reshape(H,W))

render('main',900,1100,4.5,-.62,(-.82,.36,.45))
render('a',300,360,2.7,-.1,(-.05,.3,1))
render('b',300,360,2.7,-.1,(-.75,.45,.55))
render('c',300,360,2.7,-.1,(-1,.15,-.02))
