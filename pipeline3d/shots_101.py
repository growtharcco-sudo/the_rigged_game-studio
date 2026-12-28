"""101: Weird Poker, Open Face Chinese. A tower of thirteen cards above the clouds, stacked with a clockwork giant."""
from clockwork import *
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import shade
from shots_086 import ci,ease,sm
from shots_088 import burst,halo,GLD,RED,CYN
from shots_094 import pulse,bigc_
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','101_weird_poker_open_face_chinese')
TOPS=[ci(12,'h'),ci(12,'d'),ci(5,'c')]; MID=[ci(7,'d'),ci(8,'d'),ci(9,'c'),ci(10,'h'),ci(11,'d')]; SP=[ci(13,'s'),ci(11,'s'),ci(8,'s'),ci(4,'s')]
BAD=SP+[ci(2,'h')]+MID+TOPS; GOOD=SP+[ci(2,'s')]+MID+TOPS; WAIT=SP+[None]+MID+TOPS; EMP=[None]*13; ICE=(.20,.75,1)
def sc(o,cp,tg,t,fov=60,roll=0,f_=9,ap=.003,L=(),parts=(),k=1,key=1,sh=0,ex=1.0,dim=1): cp=np.asarray(cp,float)+V3(math.sin(t*88),0,math.cos(t*73))*sh; g=np.random.default_rng(7); q=g.uniform(-1,1,(160,3))*[7,8,5]; q[:,0]=(q[:,0]+t*g.uniform(.3,1,160)+7)%14-7; mt=pts(q+[0,3,1.5],.014,np.array([1.3,1.1,.8])*.35*dim); return dict(prims=np.concatenate([x for x in o if x is not None and len(x)]),cam=cam(cp,tg,fov,roll=roll),focus=f_,aperture=ap,lights=kl(k,key)+list(L),env=kenv(k),fog=(KF[0],tuple(v*k for v in KF[1]),tuple(v*k for v in KF[2])),parts=np.concatenate([mt]+[p for p in parts if len(p)]),exposure=ex,bloom=.5,vignette=.45)
VIEW=(V3(0,-6.7,1.7),V3(0,2.6,.60))
def bl(t): return max(0,1-abs(((t*.31+.1)%1)-.5)*34)
def G_(ks,g,c=GLD): return {k:(g,c) for k in ks}
# ---- A: two good hands, and everything falls (0 to 4.3)
def shotA(t):
    q=float(eo(np.clip((t-.02)/1.05,0,1),3)); cp=lerp(V3(.9,2.7,7.0),V3(0,-6.9,1.8),q); tg=lerp(V3(0,9.2,5.6),VIEW[1],q); ang=ease(t,2.7,2.95); g={**G_((10,11),ease(t,.75,.95)*pulse(t)),**G_(range(5,10),ease(t,1.70,1.95)*pulse(t))}
    if t>2.7: g={k:(v[0],RED) for k,v in g.items()}
    return sc([clouds(t),FARC,giant(t,narrow=.2+.75*ang,glow=1+.5*ang,jaw=.6*ang*abs(math.sin(t*10)),blink=1-float(eo((t+.05)/.18)),lean=.4*ang),tower(t,BAD,3.22,shake=ang,glow=g),fpuffs((0,TY,CLZ+.8),t,3.72)],cp,tg,t,60,.02*math.sin(t),lerp(4.8,9.4,q),.0035,[],[burst(V3(0,TY-.4,.7),t,3.22,(2.4,1.2,.4),420,6,3,1.0,4,.022,1.2)],sh=.03*ang)
# ---- B: the title (4.3 to 6.35), then three floors rise (6.35 to 9.65)
def shotB(t):
    if t<6.35:
        s=(t-4.3)/2.05; a=lerp(-.55,-.12,s); cp=V3(24*math.sin(a),9-26*math.cos(a),lerp(1.0,4.2,s)); tg=V3(0,9,7.6); return sc([clouds(t),FARC,giant(t,narrow=.35,hz=.3,look=.4),crew((-4.6+2.2*s,-1.0,.6),t,'leo',(.02,.32,.20),.25,1.0,1,1),crew((5.0-1.8*s,3.2,2.4),t+2,'max',(.60,.03,.04),-.35,1.0,0,2)],cp,tg,t,58,.04-.05*s,24,.001)
    r=[float(eo((t-a)/.55)) for a in(7.95,8.30,8.70)]; cp=lerp(V3(-2.4,-7.6,.4),VIEW[0],ease(t,6.35,9.2)); one=ease(t,6.5,6.75)*(1-ease(t,7.5,7.8)); o=[clouds(t),FARC,giant(t,narrow=.3,look=.3*math.sin(t*2),blink=bl(t)),tower(t,EMP,rows=r,glow=G_(range(13),.55*ease(t,9.0,9.3),ICE))]
    if one>.02:
        for k in range(5): a=k-2; c,R=bigc_(V3(a*.62,-.2,.55-.05*a*a-3*(1-one)),SP[k] if k<4 else ci(2,'s'),1.0,0,-.10*a); o.append(c)
    return sc(o,cp,VIEW[1],t,60,.02*math.sin(t*.9),9.3,.0025,[],[burst(slot_(2+5*k)-V3(0,.4,.7),t,a+.30,(1.4,1.1,.7),120,3,k,.6,3,.02,1) for k,a in enumerate((7.95,8.30,8.70))])
# ---- C: five, five, three (9.65 to 13.7)
def shotC(t):
    g={}
    for ks,a,st in((range(5),10.15,.09),(range(5,10),11.62,.07),(range(10,13),12.60,.09)):
        for i,k in enumerate(ks): v=ease(t,a+st*i,a+st*i+.12); nx={0:11.55,5:12.52,10:99}[ks[0]]; g[k]=(v*(1-.72*ease(t,nx,nx+.15)),ICE)
    z=lerp(-.55,1.5,ease(t,9.9,13.0)); return sc([clouds(t),FARC,giant(t,narrow=.25,look=-.2,blink=bl(t)),tower(t,EMP,glow=g)],V3(1.3*math.cos((t-9.6)*.5),-6.2,z+1.2),V3(0,2.6,.52+.25*ease(t,12,13)),t,60,.012*math.sin(t),8.9,.003)
# ---- D: strongest at the bottom (13.7 to 17.3)
def shotD(t):
    a=[ease(t,14.45,14.7),ease(t,15.72,15.95),ease(t,16.42,16.6)]; fl=[float(eo((t-13.75-.05*k)/.35)) for k in range(13)]; n=[(1-.6*a[1]),(1-.6*a[2]),1]; g={**G_(range(5),a[0]*n[0]*pulse(t),(1,.42,.05)),**G_(range(5,10),a[1]*n[1]*pulse(t),GLD),**G_((10,11),a[2]*pulse(t),(1,.92,.62))}; o=[clouds(t),FARC,giant(t,narrow=.2,look=.2),tower(t,EMP,glow={}),tower(t,GOOD,glow=g,lit=[a[0]*n[0],a[1]*n[1],a[2]],litc=GLD)] if False else [clouds(t),FARC,giant(t,narrow=.2,look=.2,blink=bl(t)),tower(t,GOOD,glow=g,lit=[a[0]*n[0],a[1]*n[1],a[2]],litc=(1,.50,.08))]
    q=ease(t,13.8,17); return sc(o,lerp(V3(-1.6,-5.9,.2),V3(1.0,-6.6,2.0),q),V3(0,2.6,.52),t,60,-.02+.04*q,9,.003)
# ---- E: one at a time, and locked forever (17.3 to 23.0)
FIRST=[(0,SP[0],18.25),(5,MID[0],18.36),(6,MID[1],18.47),(10,TOPS[0],18.58),(1,SP[1],18.69)]
def shotE(t):
    z=ease(t,20.2,21.1); st=[None]*13; o=[]; g={}; pr=[]
    for k,c,a in FIRST:
        v=np.clip((t-a)/.40,0,1)
        if v>=1: st[k]=c
        elif v>0: e=float(eo(v)); p=lerp(V3((k%5-2)*.9,-5.6,-1.2),slot_(k),e)+V3(0,-.8*math.sin(PI*e),1.2*math.sin(PI*e)); o.append(tcard(k,c,p,rot('x',np.array((1-e)*5.))@RX))
        pr.append(burst(slot_(k)-V3(0,.3,0),t,a+.36,(1.4,1.1,.6),40,2,k,.45,3,.016,1))
    q=np.clip((t-19.15)/1.0,0,1); e=float(eio(q)); hp=lerp(V3(2.0,1.6,5.2),slot_(2)+V3(0,-.10,.98),e); re=ease(t,20.5,21.0); hold=t<20.28; hp=hp+V3(1.8*re,-.2*re,2.2*re)
    if t>18.9: o.append(tcard(2,SP[2],hp-V3(0,-.10,.98) if hold else slot_(2))) 
    if not hold: st[2]=None
    lk=ease(t,21.30,21.42); 
    if lk>.02:
        for s in(-1,1):
            for u in(-1,1): p=slot_(2)+V3(s*.40,-.10-.9*(1-lk),u*.58); o+=[C_(p,(.085,.085,.06),BR,.22,1,R=RXC),C_(p-V3(0,.06,0),(.05,.05,.02),IR_,.3,1,R=RXC)]
        pr.append(burst(slot_(2)-V3(0,.3,0),t,21.42,(2.6,1.4,.4),200,3.4,9,.7,4,.016,1))
    tug=ease(t,21.95,22.05)*(1-ease(t,22.7,22.85)); g[2]=(ease(t,21.40,21.55)*pulse(t),RED if t>21.4 else GLD)
    if t>20.28: st[2]=SP[2]
    Rr=tuple(hp) if t>18.6 else (3.7,4.6,.6); cp=lerp(VIEW[0],V3(.8,-2.4,-.1),z); tg=lerp(VIEW[1],V3(0,2.6,-.72),z)
    if t>20.28: o.pop(next(i for i,x in enumerate(o) if len(x)==1 and x[0,1]==slot_(2)[0] and abs(x[0,3]-slot_(2)[2])<1e-4)) if any(len(x)==1 and abs(x[0,1]-slot_(2)[0])<1e-4 and abs(x[0,3]-slot_(2)[2])<1e-4 for x in o) else None
    return sc([clouds(t),FARC,giant(t,Rr=Rr,opr=.15 if hold else .8,narrow=.3+.4*lk,look=.15),tower(t,st,glow=g,shake=.35*tug)]+o,cp,tg,t,60,.012*math.sin(t),lerp(9.4,5.0,z),.004,[],pr,sh=.015*tug)
# ---- F: a city of seventy two thousand towers (23.0 to 27.0)
gF=np.random.default_rng(5); CP_=[]
for y in np.arange(-4,140,5.0):
    for x in np.arange(-11-.34*y,11.1+.34*y,4.5):
        if abs(x)<2.2 and y<62: continue
        CP_.append((x+gF.uniform(-.9,.9)+(0 if abs(x)>5 else np.sign(x)*.9),y+gF.uniform(-1.6,1.6),CLZ-.9+gF.uniform(-1.0,3.4)))
CP_=np.array(CP_); CIX=np.array([gF.permutation(52)[:13] for _ in CP_]); CS=gF.uniform(.95,1.45,len(CP_))
def shotF(t):
    s=(t-23.0)/4.0; cy=-15+34*(s**1.15); m=(CP_[:,1]>cy-1)&(CP_[:,1]<cy+118); P=CP_[m].copy(); P[:,2]+=.25*np.sin(t+P[:,0]); cp=V3(1.2*math.sin(s*4),cy,4.4-1.7*math.sin(s*PI)); C=clouds(t); C=C.copy(); C[:-1,2]+=cy+9; C[-1,2]+=cy; F=FARC.copy(); F[:,2]+=cy+8
    return sc([C,F,minis(P,CIX[m],CS[m]),crew((-2.3+1.2*s,cy+12-2*s,.9),t,'leo',(.02,.32,.20),.3,.9,1,1)],cp,cp+V3(.3*math.sin(s*5),12,-1.9),t,64,.07*math.sin(s*5),16,.001)
# ---- G: sixty nine in a hundred (27.0 to 31.95)
gG=np.random.default_rng(69); DEAD_=np.zeros(100,bool); DEAD_[gG.permutation(100)[:69]]=True; GPX=np.stack([(np.arange(100)%10-4.5)*1.62,(np.arange(100)//10)*2.15+3.0,np.full(100,CLZ+.9)],1); GT=29.62+(9-np.arange(100)//10)*.05+gG.uniform(0,1.15,100); GIX=np.array([gG.permutation(52)[:13] for _ in range(100)]); GD_=gG.choice([-1,1],100)
def shotG(t):
    u=np.clip((t-27.15-.012*np.arange(100))/.5,0,1); up=1-(1-u)**3; w=np.maximum(0,t-GT)*DEAD_; P=GPX.copy(); P[:,2]+=-4*(1-up)-3.4*np.maximum(0,w-.12)**2; P[:,0]+=GD_*.55*np.minimum(w,1.2)**2; sh=.05*np.sin(t*40+np.arange(100))*((t>GT-.3)&DEAD_&(t<GT)); tl=np.stack([0*w,GD_*np.minimum(1.7,1.6*w*w)+sh,0*w],1); red=np.clip((t-GT+.3)/.2,0,1)*DEAD_; o=[clouds(t,CLZ-1.0),FARC,minis(P,GIX,.40,tl,None,red,0)]
    lamp=E_(P+np.stack([0*w,0*w-.05,np.full(100,1.46)],1),(.11,.11,.11),(1,1,1),.4); lamp[:,27:30]=np.where(DEAD_[:,None]&(red[:,None]>.5),np.array([1,.05,.03]),np.array([.10,1,.45])); lamp[:,32]=2.2; o.append(lamp[(w<.45)])
    s=(t-27)/4.95; return sc(o,lerp(V3(-2.0,-9.2,7.6),V3(1.6,-8.6,8.8),eio(s)),V3(0,10.6,-3.1),t,72,.02*math.sin(t*.7),17,.0008)
# ---- H: four spades, one more (31.95 to 36.7); I: the last card (36.7 to 42.2)
def held(t,p,ix,flip=1,g=0,c=GLD): R=rot('z',np.array(PI*(1-flip)))@RX; a=cards([p],R[None],[ix],TS,.05); return np.concatenate([a,halo(p,R,TS,c,2*g,.04)]) if g>.02 and flip>.55 else a
def shotH(t):
    q=ease(t,32.2,34.6); sp=ease(t,33.65,33.95); nd=ease(t,34.95,35.2); cp=lerp(V3(1.8,-5.4,2.6),V3(.5,-5.6,.9),q); hx=V3(1.88+.10*math.sin(t*1.7),1.35,1.15+.08*math.sin(t*2.3)) ; dn=ease(t,34.9,35.6); hp=lerp(V3(3.9,2.4,4.6),hx,dn); return sc([clouds(t),FARC,giant(t,Rr=tuple(hp+V3(0,0,.98)),opr=.15,narrow=.4+.3*nd,look=.35),tower(t,WAIT,glow={**G_(range(4),sp*pulse(t)),4:(max(.35*sp,nd)*pulse(t,12),ICE)}),held(t,hp-V3(0,.05,0),ci(2,'h'),0)],cp,lerp(V3(0,3,1.2),V3(.15,2.6,.42),q),t,60,.015*math.sin(t),8.3,.0035)
def shotI(t):
    fl=ease(t,37.55,37.95); pl=np.clip((t-38.02)/.40,0,1); e=float(ei(pl,2)); on=pl>=1; FT=40.86; hx=V3(1.88,1.35,1.15); p=lerp(hx-V3(0,.05,0),slot_(4),e); mg=ease(t,39.0,39.25); bg=ease(t,39.85,40.05); wob=ease(t,40.0,40.8)*(t<FT+.6); z=ease(t,40.3,40.8); cp=lerp(V3(.5,-5.6,.9),V3(0,-7.6,1.6),z); tg=lerp(V3(.15,2.6,.42),V3(0,2.6,.25),z); ha=lerp(hx+V3(0,0,.98),V3(3.9,2.4,4.2),ease(t,38.45,39.0)); g={4:(1.0*ease(t,38.42,38.6),RED)}
    if mg>.02: g.update(G_(range(5,10),mg*pulse(t)))
    if bg>.02: g.update(G_(range(5),bg*pulse(t),RED))
    ty=BAD if on else WAIT; o=[clouds(t),FARC,giant(t,Rr=tuple(ha if on else p+V3(0,.05,.98)),opr=.15 if not on else .7,narrow=.6+.35*wob,look=.3*(1-z),jaw=.8*ease(t,40.9,41.1)*abs(math.sin(t*9)),glow=1+.6*wob),tower(t,ty,FT,shake=wob,glow=g),fpuffs((0,TY,CLZ+.8),t,FT+.50,50,4,1.2)]
    if not on: o.append(held(t,p,ci(2,'h'),fl,ease(t,37.95,38.05),RED))
    return sc(o,cp,tg,t,60,.02*math.sin(t*1.2)*(1+wob),lerp(8.3,10,z),.003,[],[burst(slot_(4)-V3(0,.4,0),t,38.42,(3,.6,.4),160,3,2,.7,3,.018,1),burst(V3(0,TY-.4,.7),t,FT,(2.4,1.2,.4),520,7,3,1.1,4,.022,1.2)],sh=.03*wob)
# ---- J: you built it wrong (42.2 to the end)
DK=45.65; gj=np.random.default_rng(4); JP=gj.uniform(-1,1,(26,3)); JR=gj.uniform(-3,3,(26,3)); JI=gj.integers(0,52,26)
def shotJ(t):
    if t>=DK:
        u=t-DK; op=float(eo((u-.15)/.4)); bl_=sm(47.35,47.44,t)*(1-sm(47.5,47.64,t)); K=khead((0,0,0),t*.6,1.15*op,max(1-op,bl_),.15*sm(46.6,47.2,t),0,.9,1,0,.08,.10); cp=V3(0,-10.6+.12*u,-.15); return dict(prims=K,cam=cam(cp,V3(0,0,-.35),46),focus=9.4,aperture=.001,lights=[light((-7,6,7),1,(.25,.55,1),300),light((7,6,6),1,(1,.45,.16),260),light((0,-3,-5),.7,(.25,.65,1),2.4)],env=env((.0010,.0012,.002),(.003,.002,.0015),(),.4),fog=None,parts=pts(np.random.default_rng(3).uniform(-1,1,(90,3))*[4,2,4]+[.2*math.sin(t*.4),-3,-.12*u],.012,np.array([.5,.7,1.])*.5),exposure=1.15,bloom=.6,vignette=.4)
    q=ease(t,44.1,45.3); dn=ease(t,45.0,45.62); g=JP*[3.4,2.2,4.2]+[0,2.4,0]; g[:,2]=(g[:,2]-(t-42.2)*(.8+.4*JP[:,0])+4.2)%8.4-3.4; g[:,0]+=.35*np.sin(t*2+JR[:,0]); C=cards(g,eul(*(JR+t*np.array([1.4,1.1,.7])*np.sign(JR)).T),JI,.80,.02); m=1 if t<44.0 else 0; cp=lerp(V3(0,-7.4,1.5),V3(0,-1.2,4.6),q); tg=lerp(V3(0,3,1.35),V3(0,9.2,5.3),q)
    return sc([clouds(t,dim=1-.9*dn),FARC,base_(),C,giant(t,narrow=.45+.5*q,lean=.8*q,yaw=.0,look=0,glow=1+.5*q,jaw=.55*ease(t,44.4,44.5)*abs(math.sin(t*9))*(1-ease(t,45.2,45.3)),L=(-3.7,3.4,1.0),Rr=(3.7,3.4,1.0)),crew((-1.75-4.5*q,1.0,.15),t,'leo',(.02,.32,.20),.30,.60,1,1,.3),crew((1.85+4.5*q,1.4,1.55),t+2,'max',(.60,.03,.04),-.30,.60,1,2,-.3)],cp,tg,t,60,.015*math.sin(t),lerp(8.6,9,q),.003,k=1-.95*dn,dim=1-dn)
TOTAL=48.8
SHOTS=[(0,4.3,shotA),(4.3,6.35,shotB),(6.35,9.65,shotB),(9.65,13.7,shotC),(13.7,17.3,shotD),(17.3,23.0,shotE),(23.0,27.0,shotF),(27.0,31.95,shotG),(31.95,36.7,shotH),(36.7,42.2,shotI),(42.2,TOTAL,shotJ)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotJ
CP=Caps(HERE_Q+'/timing.json','queens perfect straight lost everything open face chinese poker one three tower five ground middle top bottom strongest never seventy two thousand thirteen random breaks sixty nine hundred dies four spades heart stronger falls you wrong',{}); RD=(255,84,66); BL=(120,215,255)
def overlay(c,t):
    if t<DK+.02: shade(c,0,330,.55); shade(c,1920,1180,.66); text(c,'THE RIGGED GAME',540,80,fnt('Mono-Bold',28),(236,240,248),.8)
    CP.draw(c,t,col=dict(lost=RD,everything=RD,never=RD,breaks=RD,dies=RD,falls=RD,wrong=RD))
    B=lambda z: fnt('Inter-Black',z); M_=lambda z: fnt('Mono-Bold',z); CO=(238,242,250)
    def lab(a0,a1,s,y=204,z=110,col=GO,sub=None,g=.7):
        a=fade(t,a0,a1,.07,.06)
        if a>0:
            text(c,s,540,y,B(z),col,a,glow=g)
            if sub: text(c,sub,540,y+62,M_(42),CO,a)
    a=fade(t,-1,2.6,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,172,M_(50),GO,a,glow=.4)
    lab(2.75,4.28,'YOU LOSE',z=136,col=RD)
    a=fade(t,4.95,6.34,.08,.06)
    if a>0: text(c,'OPEN FACE',540,350,fnt('Playfair-Black',152),GO,a,glow=.8); text(c,'CHINESE POKER',540,482,fnt('Playfair-Black',112),GO,a,glow=.8)
    lab(6.6,7.75,'NOT 1 HAND',z=116,col=RD); lab(8.0,9.6,'3 HANDS',z=132)
    lab(10.1,11.52,'5 CARDS',z=128,col=BL); lab(11.6,12.5,'5 CARDS',z=128,col=BL); lab(12.58,13.65,'3 CARDS',z=128,col=BL)
    lab(14.45,15.65,'STRONGEST',z=112); lab(15.7,16.38,'WEAKER',z=122); lab(16.42,17.25,'WEAKEST',z=122)
    lab(18.2,19.0,'START WITH 5',z=100); lab(19.4,20.9,'THEN 1 BY 1',z=108); lab(21.42,22.95,'LOCKED FOREVER',z=90,col=RD)
    a=fade(t,24.0,26.95,.07,.06)
    if a>0: n=int(round(72072*min(1,max(0,(t-24.0)/1.1))**.8)); text(c,f'{n:,}',540,290,B(178),GO,a,glow=.9); text(c,'WAYS TO STACK 13 CARDS',540,366,M_(44),CO,a)
    lab(27.75,29.1,'RANDOM TOWERS',z=92); lab(29.75,31.9,'69 IN 100',z=140,col=RD,sub='BREAK THE RULE')
    lab(33.6,34.85,'4 SPADES',z=128); lab(34.95,36.65,'NEED 1 MORE',z=108,col=BL)
    lab(37.95,39.0,'A HEART',z=132,col=RD); lab(39.1,40.75,'MIDDLE > BOTTOM',z=84,col=RD); lab(40.88,42.15,'TOWER DOWN',z=112,col=RD); lab(44.55,45.6,'YOU DID THIS',z=108,col=RD)
    a=fade(t,46.25,99,.45)
    if a>0: text(c,'THE RIGGED GAME',540,1346+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1418,M_(38),(236,238,246),a); text(c,'Education only. Not gambling advice. 18+',540,1486,fnt('Inter-Bold',30),(180,186,200),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((3.22,.35,8),(4.3,.2,12),(6.35,.12,12),(9.65,.1,12),(13.7,.1,12),(17.3,.1,12),(21.42,.18,10),(23.0,.15,12),(27.0,.12,12),(31.95,.1,12),(38.42,.2,10),(40.86,.35,8),(42.2,.15,12))))
def flashcol(t): return (255,244,226)
