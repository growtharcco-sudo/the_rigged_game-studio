"""095: Weird Poker, Five Card Draw. The Wild West at sunset: a skeleton gunslinger, a ghost train, and the number you say out loud."""
from west import *
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import shade
from shots_086 import ci,ease,sm
from shots_088 import burst,halo,GLD,RED,CYN
from shots_094 import hand2,basis,bigc_,pulse
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','095_weird_poker_five_card_draw')
DEAD=[ci(1,'s'),ci(1,'c'),ci(8,'s'),ci(8,'c'),ci(12,'h')]; H1=[(13,'s'),(13,'d'),(9,'c'),(5,'h'),(2,'s')]; HRT=[(1,'h'),(11,'h'),(8,'h'),(4,'h'),(9,'c')]
FARM=np.concatenate([MESA,TOWN])
def sc(o,cp,tg,t,fov=62,roll=0,f_=12,ap=.003,L=(),parts=(),k=1,key=1,rim=1,sh=0,d=1,fog=WF,ex=1.1,ek=1): cp=np.asarray(cp,float)+V3(math.sin(t*88),0,math.cos(t*73))*sh; return dict(prims=np.concatenate([x for x in o if x is not None and len(x)]),cam=cam(cp,tg,fov,roll=roll),focus=f_,aperture=ap,lights=wl(k,key,rim)+list(L),env=wenv(ek),floor=WFL,fog=fog,parts=np.concatenate([dust_(t,k=d)]+[p for p in parts if len(p)]),exposure=ex,bloom=.55,vignette=.5)
SEAT_=(V3(0,-5.05,1.5),V3(0,8,2.05))
def table(t,moods=(0,0),looks=(0,0)): return [wtable(),player('leo',-2.25,.95,PI/2-.15,t,moods[0],looks[0]),player('max',2.25,.95,-PI/2+.15,t+2,moods[1],looks[1])]
def blinkf(t): return max(0,1-abs(((t*.27+.2)%1)-.5)*30)
# ---- A: the dead man's hand (0 to 3.95)
def shotA(t):
    q=float(eio(np.clip((t+.12)/1.5,0,1))); fl=[ease(t,.40+.12*k,.62+.12*k) if k<2 else ease(t,1.38+.12*(k-2),1.60+.12*(k-2)) if k<4 else 0 for k in range(5)]; cp=lerp(V3(.7,2.3,3.9),V3(-.35,-2.4,2.3),q); tg=lerp(V3(0,8,3.95),V3(0,8,1.72),q); dd=ease(t,2.9,3.15); o=[sun(),FARM,gunman(t,DEAD,fl,lean=.25*dd,narrow=.4+.6*dd,glow=.4+.6*float(eo(t/.3))+.5*dd,jaw=.5*dd*abs(math.sin(t*9)),blink=1-float(eo((t+.05)/.16)))]
    return sc(o,cp,tg,t,54,.02-.03*q,lerp(5.6,8.2,q),.004,[light((0,1.5,2.4),.5,(1,.35,.12),12*dd+.01,shadow=False)],[],sh=.03*max(0,1-abs(t-2.95)*4))
# ---- B: the legend, an empty chair in the saloon (3.95 to 9.75)
def saloon():
    o=[]; 
    for k in range(-14,15): o.append(B_x((k*.52,3,WZ+.03),(.245,9,.05),WOOD if k%2 else tuple(v*.8 for v in WOOD),.55,co=.15))
    o+=[B_x((0,8.6,4.1),(8,.2,2.6),(.105,.040,.020),.8),B_x((-5.0,8.6,0),(3.4,.2,3.2),(.105,.040,.020),.8),B_x((5.0,8.6,0),(3.4,.2,3.2),(.105,.040,.020),.8),B_x((-7.6,3,2),(.2,9,5),(.085,.032,.018),.8),B_x((7.6,3,2),(.2,9,5),(.085,.032,.018),.8)]
    for s in(-1,1): o+=[B_x((s*1.62,8.4,.1),(.13,.24,1.95),WOOD2,.5,co=.4)]
    o.append(B_x((0,8.4,2.05),(1.85,.26,.15),WOOD2,.5,co=.4))
    for s in(-1,1):
        for z in np.arange(-.95,.75,.20): o.append(B_x((s*.80,8.3+.10,z),(.62,.035,.065),WOOD,.5,R=rot('z',np.array(s*.30))@rot('x',np.array(.5))))
    for k in range(5): o.append(cards([[(-1)**k*(3.0+.9*(k//2)),8.36,2.1+.5*(k%2)]],RX[None],[k*9+3],1.0,.03)); o[-1][:,27:30]=(.8,.55,.32)
    return np.concatenate(o)
SAL=saloon()
def chair(p,yaw=0,tip=0): o=[C_((0,0,.62),(.44,.44,.045),WOOD,.35,co=.5)]+[limb((x,y,0),(x*.8,y*.8,.6),.045,.045,WOOD2,.4,0,6) for x in(-.36,.36) for y in(-.36,.36)]+[limb((x,.36,.62),(x*1.05,.50,1.75),.045,.040,WOOD2,.4,0,9) for x in(-.36,-.12,.12,.36)]+[B_x((0,.50,1.72),(.46,.05,.12),WOOD,.35,co=.5,r=.04)]; return shift(turn(np.concatenate(o),rot('z',np.array(float(yaw)))@rot('x',np.array(float(tip)))),p)
def shotB(t):
    s=(t-3.95)/5.8; sh_=t-6.50; sw=.10*math.sin(t*1.9)+(.42*math.exp(-sh_*.8)*math.sin(sh_*5.2) if sh_>0 else 0); piv=V3(0,.6,5.6); Lp=piv+V3(math.sin(sw)*3.0,0,-math.cos(sw)*3.0); tip=ease(t,6.5,6.95); o=[SAL,wtable(),chair(V3(0,3.05+.55*tip,WZ+.08+.16*tip),0,-1.36*tip),limb(piv,Lp+V3(0,0,.35),.02,.02,(.05,.03,.02),.5,0,14),C_(Lp+V3(0,0,.30),(.30,.30,.05),GO_,.3,1),E_(Lp,(.17,.17,.24),(1,.55,.15),.5,0,2.6),C_(Lp-V3(0,0,.27),(.22,.22,.05),GO_,.3,1),sun(4,9,60,1.7)]
    for k in range(5):
        a=(k-2)*-.16; p=V3((k-2)*.50,.72-.05*(k-2)**2,.028+.008*k); R=rot('z',np.array(a+PI*0))@(np.eye(3) if k<4 else rot('y',np.array(PI))); c=cards([p],R[None],[DEAD[k]],.92,.010); o.append(c)
    for x,y,n,c in((-1.25,.1,5,RCH),(1.30,.25,7,GCH),(1.0,-.25,3,RCH),(-1.0,1.35,4,GCH)): o.append(chips(np.array([[x+.02*math.sin(k*3),y,.035+.062*k] for k in range(n)]),c,None,.22,.058))
    cp=lerp(V3(-2.6,-3.9,3.6),V3(.9,-3.8,3.1),eio(s)); tg=lerp(V3(0,1.4,.35),V3(0,2.0,.45),s); fl=.9+.1*math.sin(t*17)*math.sin(t*7)
    g=np.random.default_rng(3); pr=[pts(np.stack([g.uniform(-3,3,240),g.uniform(-1,7,240),(g.uniform(0,5,240)-t*.12)%5-1],1),.010,np.array([1.4,.8,.35])*.35)]
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,58,roll=.03*math.sin(t*.8)),focus=5.2,aperture=.004,lights=[light(tuple(Lp-V3(0,0,.42)),.18,(1,.66,.28),13*fl),light((0,14,3.4),.8,(1,.36,.10),700,(0,2,-1),16,7,.012),light((-3,-5,5),.6,(.55,.45,1),75),light((5,2,4.5),.6,(1,.45,.2),60),light((0,1.0,5.2),.5,(1,.62,.30),60,(0,3.6,-1),38,20)],env=env((.012,.007,.006),(.020,.009,.005),[((0,1,.1),20,(1.2,.4,.1),.3)],1),floor=gloss((.06,.03,.015),.1,WZ-.05,.4),fog=(.012,(.05,.018,.010),(.03,.012,.010)),parts=np.concatenate(pr),exposure=1.2,bloom=.55,vignette=.6)
RCH=(.72,.02,.03); GCH=(.90,.52,.08)
# ---- C: the ghost train and the title (9.75 to 12.65), then five hidden cards (12.65 to 15.6)
def shotC(t):
    if t<12.65: s=(t-9.75)/2.9; x=-9+15.5*s; cp=lerp(V3(7.4,-7.5,-.9),V3(4.6,-10.5,.2),s); tg=lerp(V3(-3.5,8,2.4),V3(0,8,5.2),ease(t,9.9,11.6)); return sc([sun(15,30),MESA,shift(train(x,t,4),(0,7,0)),smoke(x,t,60,5.3,7),cactus(-2.8,2.5,2.2),B_x((0,6.0,WZ+.05),(60,.06,.07),(.2,.16,.14),.3,1),B_x((0,8.0,WZ+.05),(60,.06,.07),(.2,.16,.14),.3,1)],cp,tg,t,62,-.05+.04*s,14,.0015,[],[],sh=.018,d=1.6)
    pk=ease(t,14.0,14.35); cp,tg=SEAT_; o=[sun(),FARM,gunman(t,DEAD,0,lean=.55*pk,look=.0,narrow=.3+.5*pk,blink=blinkf(t),yaw=.05*math.sin(t*2),fs=.95,lift=-.1)]+table(t,(0,0),(1,-1)); n=[float(eo((t-13.0-.10*k)/.32)) for k in range(5)]
    for k in range(5):
        if n[k]>0: o.append(hcard5(cp,tg,k,H1[k],up=n[k]))
    return sc(o,cp,tg,t,66,.015*math.sin(t),11,.003)
def hcard5(cp,tg,k,c,up=1,dz=-.40,s=.50,sp=.27,g=0,col=GLD,off=(0,0,0),spin=0,n=5):
    s_,f,u=basis(cp,tg); M=np.stack([s_,f,u],1); a=k-(n-1)/2; p=np.asarray(cp)+f*(2.75-.03*k)+s_*(a*sp)+u*(dz-.028*a*a-1.4*(1-up))+np.asarray(off,float); R=M@(eul(*(np.array([1.,.7,1.3])*spin)) if spin else np.eye(3))@RX@rot('z',np.array(-.09*a)); o=cards([p],R[None],[ci(*c)],s,.010); return np.concatenate([o,halo(p,R,s,col,2*g,.02)]) if g>.02 else o
# ---- D: throw away, take new (15.6 to 19.3); E: the number talks (19.3 to 23.1)
NEW=[(13,'h'),(6,'c'),(10,'d')]
def shotD(t):
    cp,tg=SEAT_; tw=ease(t,16.5,17.1)*(1-ease(t,18.6,19.2)); o=[sun(),FARM,gunman(t,DEAD,0,narrow=.35,blink=blinkf(t),look=.6*tw,fs=.95,lift=-.1)]+table(t,(0,0),(1,-1)); pr=[]; a=np.clip((t-15.70)/.32,0,1)
    if t>15.7: b=.05*math.exp(-max(0,t-16.02)*9)*abs(math.sin((t-16.02)*22)); o.append(chips(lerp(V3(.5,-3.6,1.6),V3(0,.45,.05),float(a))+V3(0,0,1.2*math.sin(PI*float(a))+b),RCH,rot('x',np.array(6.28*float(a)))[None],.42,.10)); pr.append(burst(V3(0,.4,.06),t,16.02,(3,1.2,.3),180,2.6,3,.6,4,.013,.6))
    if tw>.02: c_,p_=twister(1.9,4.4,t,k=tw); o.append(c_); pr.append(p_)
    for k in range(5):
        if k<2: o.append(hcard5(cp,tg,k,H1[k],g=.8*ease(t,16.4,16.7)*(1-ease(t,18.9,19.2)))); continue
        t0=16.92+.13*(k-2); w=t-t0; bad=ease(t,16.4,16.65)
        if w<0: o.append(hcard5(cp,tg,k,H1[k],g=.8*bad,col=RED,off=(0,0,.10*bad)))
        elif w<1.05: q=w/1.05; e=q*q*(3-2*q); s_=V3(1.9+math.cos(w*9+k)*1.1*q,4.4+math.sin(w*9+k)*1.1*q,.6+4.5*q); base=np.asarray(cp)+V3((k-2)*.27,2.75,-.55); off=lerp(V3(0,0,.10),s_-base,e); o.append(hcard5(cp,tg,k,H1[k],off=off,spin=w*8))
        t1=18.24+.13*(k-2); v=np.clip((t-t1)/.40,0,1)
        if v>0: e=float(eo(v)); o.append(hcard5(cp,tg,k,NEW[k-2],off=V3(-(k-2)*.27,2.7,1.0)*(1-e)+V3(0,0,.5*math.sin(PI*e)),spin=(1-e)*6.28,g=.7*float(v>=1)*(1-ease(t,18.9,19.25))))
    return sc(o,cp,tg,t,66,.02*math.sin(t*1.3),11,.003,[],pr,sh=.012*tw,d=1+2*tw)
def shotE(t):
    q=ease(t,19.5,21.0); z=ease(t,21.6,22.2); cp=lerp(SEAT_[0],V3(0,-1.8,2.5),q); tg=lerp(SEAT_[1],V3(0,8,3.35),q); tk=ease(t,22.0,22.1)*(1-ease(t,22.75,22.95)); o=[sun(),FARM,gunman(t,DEAD,0,lean=.5*q,look=0,narrow=.35+.55*q,glow=1+.5*z,jaw=.9*tk*abs(math.sin(t*11)),yaw=.16*math.sin((t-19.5)*2.2)*(1-z),fs=.95,lift=-.1),wtable(),player('leo',-1.75,2.3,PI*.75,t,0,.4),player('max',1.75,2.3,-PI*.75,t,0,-.4)]
    for k in range(3): v=float(eo((t-20.50-.14*k)/.3))*(1-ease(t,21.65,21.95)); a=t*1.4+k*2.09; p=V3((k-1)*.44,1.0,2.33+.05*math.sin(t*3+k)+2.5*(1-v)); c,R=bigc_(p,BACK_I,.50,.25*math.sin(t*2+k)); c2=cards([p],(R@rot('y',np.array(PI)))[None],[0],.50,.012); o+=[c2,halo(p,R,.50,GLD,1.5*v*pulse(t)+.01,.020)] if v>.02 else []
    return sc(o,cp,tg,t,60,.02*math.sin(t),9,.003,[light((0,0,2.2),.4,(1,.6,.2),12*ease(t,20.5,20.9)+.01,shadow=False)])
BACK_I=0
# ---- F: three means a pair, one means two pair or a dream (23.1 to 28.15)
def shotF(t):
    leo=t<25.48; who='leo' if leo else 'max'; t0=23.35 if leo else 25.62; s=(t-(23.1 if leo else 25.48))/2.6; q=-1 if leo else 1; cp=lerp(V3(-q*1.0,-4.0,1.75),V3(-q*.5,-3.6,1.7),s); tg=V3(0,3,.80); dr=ease(t,27.10,27.22); o=[sun(),FARM,gunman(t,None,narrow=.5,look=.5*q),wtable(),player(who,0,1.35,0,t,1 if (t>25.0 and leo) or t>26.6 else 0,0,1.12)]; thr=3 if leo else 1; keep=[(9,'s'),(9,'d')] if leo else [(11,'s'),(11,'d'),(4,'c'),(4,'h')]; dream=[(13,'h'),(10,'h'),(7,'h'),(3,'h')]; n=5
    for k in range(5):
        x=(k-2)*.385-(0 if leo else .30); p=V3(x,-.35+.03*k,.88-.03*(k-2)**2+.03*math.sin(t*2+k)); a=-.09*(k-2)
        if k>=5-thr:
            w=t-(t0+.10+.12*(k-(5-thr))); 
            if w>1.0: continue
            w=max(0,w); p=p+V3(q*4.5*w*w+.6*w,-.5*w,2.6*w); c,R=bigc_(p,0,.58,w*7,a+w*5); o.append(cards([p],(R@rot('y',np.array(PI)))[None],[0],.58,.012)); continue
        fl=ease(t,(24.55 if leo else 26.15)+.06*k,(24.85 if leo else 26.45)+.06*k); d2=ease(t,27.12+.05*k,27.40+.05*k) if not leo else 0; p=p+V3((thr*.19)*ease(t,t0+.8,t0+1.2),0,0); card=keep[k] if d2<.5 else dream[k]; c,R=bigc_(p,ci(*card),.58,2*PI*d2,a,1-fl); o.append(c); o.append(halo(p,R,.58,GLD if d2<.5 else RED,1.8*fl*pulse(t),.026)) if fl>.55 and math.cos(2*PI*d2)>.1 else None
    return sc(o,cp,tg,t,54,.015*math.sin(t),3.6,.007,[light((-q*1.6,-2.4,3.0),.4,(1,.82,.62),20)],[])
# ---- G: nine help, thirty eight do not (28.15 to 33.4)
DECK=[(r,s) for s in 'hsdc' for r in range(1,14) if (r,s) not in HRT]; assert len(DECK)==47 and sum(s=='h' for r,s in DECK)==9
gG=np.random.default_rng(8); ORD=gG.permutation(47); GP=np.array([[(i%7-3)*1.06+(.0 if i<42 else 1.06),2.4+(i//7)*1.62] for i in range(47)])
def shotG(t):
    s=(t-28.15)/5.25; zo=ease(t,30.2,31.0); cp=lerp(V3(0,-5.8,3.7),V3(0,-5.4,6.4),zo); tg=lerp(V3(0,6,.9),V3(0,6.2,-1.1),zo); o=[sun(10,24,150),MESA]; pr=[]
    for i,(x,y) in enumerate(GP):
        c=DECK[ORD[i]]; h=c[1]=='h'; up=float(eo((t-28.3-.022*i)/.40)); g=ease(t,31.05+.05*(y/2),31.3+.05*(y/2)) if h else 0; f=0 if h else float(ei(np.clip((t-32.10-.055*(y-2.4)-.05*gG_[i])/.38,0,1),2)); p=V3(x,y,WZ+.66*1.0-1.7*(1-up)+.42*g+(.05*math.sin(t*3+i) if h else 0)); p[2]-=.62*f; p[1]+=.60*f; R=rot('x',np.array(-1.50*f+.10))@RX; q=cards([p],R[None],[ci(*c)],1.30,.03); q[:,27:30]*=1-.62*f; o.append(q); o.append(halo(p,R,1.30,GLD,2.4*g*pulse(t),.045)) if g>.02 else None
    hd=1-ease(t,30.45,30.8)
    if hd>.02: o+=[hcard5(cp,tg,k,HRT[k],up=hd*float(eo((t-28.45-.07*k)/.3)),g=.9*ease(t,28.95,29.2)*(k<4)) for k in range(5)]
    return sc(o,cp,tg,t,62,.012*math.sin(t),lerp(8,11,zo),.0015,[],pr,d=1.2)
gG_=gG.uniform(0,1,47)
# ---- H: eighty one in a hundred (33.4 to 36.8)
g8=np.random.default_rng(81); OUT=np.zeros(100,bool); OUT[g8.permutation(100)[:81]]=True; HX=(np.arange(100)%10-4.5)*.78; HY=(np.arange(100)//10)*1.12+1.8; HT_=34.35+(9-np.arange(100)//10)*.05+g8.uniform(0,1.1,100)
GRV=grave(np.stack([HX,HY,np.full(100,WZ)],1),.40)
def shotH(t):
    on=1-np.clip((t-HT_)/.18,0,1)*OUT; s=(t-33.4)/3.4; o=[sun(4,22,150,1.2),MESA,GRV]; c=E_(np.stack([HX,HY-.13,np.full(100,WZ+.62)],1),(.115,.05,.115),(1,.05,.03),.5); c[:,27:30]=np.array([.05,.030,.030])+on[:,None]*np.array([1,.10,.05]); c[:,32]=2.7*on; o.append(c); b=E_(np.stack([HX,HY-.13,np.full(100,WZ+.62)],1),(.10,.05,.10),(1,.05,.03),.5)
    pr=[]; w=t-HT_; k_=np.where(OUT&(w>0)&(w<1.1))[0]
    if len(k_): n=14; i=np.repeat(k_,n); g=np.random.default_rng(4); u=w[i]; q=np.stack([HX[i]+g.normal(0,.05,len(i))*(1+3*u)+.10*np.sin(u*6+i),HY[i]-.15+0*u,WZ+.65+u*g.uniform(.5,1.1,len(i))],1); pr=[pts(q,.022,np.array([1.0,.72,.60])*(.5*(1-u/1.1))[:,None])]
    cp=lerp(V3(-1.2,-5.2,4.8),V3(.8,-4.6,5.5),eio(s)); return sc(o,cp,V3(0,5.6,-1.5),t,67,.02*math.sin(t*.8),9.5,.0015,[light((0,4,3),2,(1,.12,.06),26*on.mean(),shadow=False)],pr,k=.55,key=.7,rim=.8,ek=.55,d=.6)
# ---- I: zero cards (36.8 to 42.1)
def shotI(t):
    z=ease(t,38.9,40.2); cp=lerp(V3(1.5,-3.4,2.0),V3(0,-2.3,2.7),z); tg=lerp(V3(0,8,2.55),V3(0,8,3.35),z); m=ease(t,40.05,40.25)*(1-ease(t,40.72,40.9)); l=ease(t,41.0,41.2); no=ease(t,37.7,37.9)*(1-ease(t,38.6,38.9)); o=[sun(),FARM,wtable(),gunman(t,DEAD,0,lean=.75*z,yaw=.22*math.sin((t-37.7)*7)*no,narrow=.4+.55*z,glow=1+.7*(m+l),jaw=.75*ease(t,39.4,39.6)*abs(math.sin(t*8))*(1-l)+.35*l,fs=1.05)]; c=V3(0,SY-1.6*.75*z-3.0,.78+.03*math.sin(t*1.5))
    for k in range(5): a=(k-2)*.215; R=rot('y',np.array(a))@RX; p=c+V3(math.sin(a)*2.35,-.035*k+.17,math.cos(a)*2.35-2.35); v=m+l; o.append(halo(p,R,1.05,GLD if m>l else RED,1.1*v*pulse(t,13),.035)) if v>.02 else None
    return sc(o,cp,tg,t,58,.03*math.sin(t*.7),lerp(8.5,6.5,z),.004,[light((0,.8,2.0),.5,(1,.72,.25) if m>l else (1,.10,.05),4*(m+l)+.01,shadow=False)],[],sh=.02*l)
# ---- J: pay him (42.1 to the end)
DK=45.0
def shotJ(t):
    if t>=DK:
        op=float(eo((t-45.18)/.35)); bl=sm(46.75,46.84,t)*(1-sm(46.90,47.04,t)); u=t-DK; K=skull((0,0,0),t,1.25*op,max(1-op,bl),.0+.25*sm(45.9,46.6,t),0,.95,1,0,.10,.10); cp=V3(0,-10.4+.12*u,-.35); return dict(prims=K,cam=cam(cp,V3(0,0,-.25),44),focus=9.4,aperture=.001,lights=[light((-6,5,6),1,(1,.28,.08),420),light((6,5,6),1,(1,.20,.10),340),light((0,-3,-5),.7,(1,.45,.12),2.0)],env=env((.0012,.0006,.0006),(.003,.001,.001),(),.4),fog=None,parts=dust_(t,90,.5,(4,2,4),(0,-3,0)),exposure=1.15,bloom=.6,vignette=.4)
    dn=ease(t,43.7,44.95); a=ease(t,43.45,44.35); cp=lerp(V3(0,-4.6,2.3),V3(0,-3.6,2.2),(t-42.1)/2.9); tg=V3(0,8,2.65); o=[sun(9-34*dn,27,150,1.7),FARM,gunman(t,DEAD,0,lean=.75,narrow=.95,glow=1+.8*dn,jaw=.0,fs=1.0),wtable()]; pr=[]
    for q in range(5):
        x=(q-2)*.36; y0=-1.9; y1=.85-.12*abs(q-2); y=lerp(y0,y1,a); n=(4,7,9,6,5)[q]; o.append(chips(np.array([[x+.015*math.sin(k*3+q),y+.02*math.sin(k*2),.04+.075*k] for k in range(n)]),GCH if q%2 else RCH,None,.17,.070))
    pr.append(burst(V3(0,.8,.3),t,44.36,(3,1.6,.5),260,3,8,.8,4,.014,1)); return sc(o,cp,tg,t,60,0,9,.003,[light((0,-.5,2.4),.4,(1,.68,.28),16*(1-dn)+.01,shadow=False)],pr,k=1-.93*dn,ek=1-.93*dn,fog=(WF[0]*(1-.7*dn),tuple(v*(1-.95*dn) for v in WF[1]),tuple(v*(1-.95*dn) for v in WF[2])),d=1-.6*dn)
TOTAL=48.15
SHOTS=[(0,3.95,shotA),(3.95,9.75,shotB),(9.75,12.65,shotC),(12.65,15.6,shotC),(15.6,19.3,shotD),(19.3,23.1,shotE),(23.1,25.48,shotF),(25.48,28.15,shotF),(28.15,33.4,shotG),(33.4,36.8,shotH),(36.8,42.1,shotI),(42.1,TOTAL,shotJ)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotJ
CP=Caps(HERE_Q+'/timing.json','aces eights dead shot seventy six prove five card draw nobody throw away hate new many number talks three one pair two dream four hearts nine help thirty eight dies eighty hundred nothing zero monster lying pay',{}); RD=(255,84,66)
def overlay(c,t):
    if t<DK+.02: shade(c,0,330,.50); shade(c,1920,1180,.62); text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(248,232,214),.75)
    CP.draw(c,t,col=dict(dead=RD,shot=RD,dies=RD,lying=RD,hate=RD))
    B=lambda z: fnt('Inter-Black',z); M_=lambda z: fnt('Mono-Bold',z); CO=(248,232,214)
    def lab(a0,a1,s,y=258,z=110,col=GO,sub=None,g=.7):
        a=fade(t,a0,a1,.07,.06)
        if a>0:
            text(c,s,540,y,B(z),col,a,glow=g)
            if sub: text(c,sub,540,y+72,M_(44),CO,a)
    a=fade(t,-1,2.85,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,212,M_(50),GO,a,glow=.4)
    lab(2.92,3.93,"DEAD MAN'S HAND",z=96,col=RD)
    lab(4.45,6.45,'THE LEGEND',z=112); lab(6.95,8.2,'1876',z=170); lab(8.28,9.7,'NEVER PROVEN',z=108,col=RD)
    a=fade(t,11.72,12.64,.08,.05)
    if a>0: text(c,'FIVE CARD',540,370,fnt('Playfair-Black',172),GO,a,glow=.8); text(c,'DRAW',540,530,fnt('Playfair-Black',172),GO,a,glow=.8)
    lab(13.15,14.0,'5 CARDS',z=128); lab(14.05,15.55,'ALL HIDDEN',z=116,col=RD)
    lab(16.0,16.8,'BET',z=150); lab(16.85,18.2,'THROW 3 AWAY',z=104,col=RD); lab(18.32,19.25,'TAKE 3 NEW',z=112)
    lab(20.55,21.95,'YOU SAY: 3',z=122); lab(22.05,23.05,'THE NUMBER TALKS',z=84,col=RD)
    lab(23.6,24.9,'3 NEW CARDS',z=108); lab(25.0,25.46,'= 1 PAIR',z=130); lab(25.8,26.55,'1 NEW CARD',z=112); lab(26.6,27.1,'= 2 PAIR',z=130); lab(27.14,28.1,'OR A DREAM',z=116,col=RD)
    lab(29.1,30.85,'4 HEARTS',z=130,sub='YOU NEED 1 MORE'); lab(31.0,32.0,'9 HELP',z=140); lab(32.08,33.35,'38 DO NOT',z=128,col=RD)
    lab(34.9,36.75,'81 IN 100',z=140,col=RD,sub='THE HEART NEVER COMES')
    lab(38.1,39.4,'0 CARDS',z=140); lab(40.1,40.72,'MONSTER?',z=130); lab(41.05,42.05,'OR A LIE?',z=130,col=RD); lab(43.95,44.9,'PAY TO SEE',z=122)
    a=fade(t,45.6,99,.45)
    if a>0: text(c,'THE RIGGED GAME',540,1296+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1368,M_(38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1436,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((2.95,.22,9),(3.95,.15,12),(6.50,.55,9),(9.75,.15,12),(12.65,.15,12),(19.3,.10,12),(23.1,.10,12),(25.48,.15,12),(28.15,.12,12),(33.4,.12,12),(36.8,.12,12),(40.08,.2,9),(41.0,.22,9))))
def flashcol(t): return (255,226,190)
