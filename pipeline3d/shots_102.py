"""102: Weird Poker, Courchevel. A yeti deals in the Alps: five secret cards, and one table card shown before anyone bets."""
from snow import *
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import shade
from shots_086 import ci,ease,sm
from shots_088 import burst,halo,GLD,RED,CYN
from shots_094 import pulse,basis
from shots_095 import hcard5
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','102_weird_poker_courchevel')
ME=[(9,'s'),(9,'h'),(13,'d'),(5,'c'),(2,'s')]; BD=[ci(9,'c'),ci(10,'d'),ci(11,'d'),ci(4,'h'),ci(3,'s')]; ICE=(.20,.75,1); GRN=(.12,1,.45)
WORLD=np.concatenate([ALPS,VILL])
def sc(o,cp,tg,t,fov=62,roll=0,f_=9,ap=.003,L=(),parts=(),k=1,key=1,sh=0,ex=1.1,sn=1,wind=.5,sky=1): cp=np.asarray(cp,float)+V3(math.sin(t*88),0,math.cos(t*73))*sh; return dict(prims=np.concatenate([x for x in o if x is not None and len(x)]),cam=cam(cp,tg,fov,roll=roll),focus=f_,aperture=ap,lights=nl(k,key)+list(L),env=nenv2(k),floor=SFL,fog=(NFG[0],tuple(v*k for v in NFG[1]),tuple(v*k for v in NFG[2])),parts=np.concatenate([aurora(t,k*sky),nstars(t,k*sky),snowfall(t,cp,k=sn*max(k,.15),wind=wind)]+[p for p in parts if len(p)]),exposure=ex,bloom=.55,vignette=.45)
VIEW=(V3(0,-5.6,1.7),V3(0,6,1.15))
def bl(t): return max(0,1-abs(((t*.29+.15)%1)-.5)*32)
def crew2(t,m=(0,0),lk=(0,0)): return [player('leo',-2.75,.7,PI/2-.25,t,m[0],lk[0],.95),player('max',2.75,.7,-PI/2+.25,t+2,m[1],lk[1],.95)]
def board(t,flip=(1,0,0,0,0),up=(1,)*5,g=None,skip=()):
    o=[]; g=g or {}
    for k in range(5):
        if up[k]<=.01: continue
        d=V3(0,0,-2.0*(1-up[k])); 
        if k not in skip: o.append(shift(iceblock(bpos(k),1,k),d))
        o.append(shift(bcard(k,BD[k],flip[k]),d))
        if k in g and g[k][0]>.02: q=solid(0,[bpos(k)+V3(0,-.075,0)+d],(CW/2*BS+.055,CH/2*BS+.055,.014),RX[None],g[k][1],.5,emis=2.4*g[k][0]); q[:,16]=.07; o.append(q)
    return np.concatenate(o) if o else np.zeros((0,NP),np.float32)
def hand(cp,tg,t,up=(1,)*5,g=(0,)*5,col=GLD,dim=(0,)*5,dz=-.34,s=.50,off=None):
    o=[]
    for k in range(5):
        if up[k]<=0: continue
        a=hcard5(cp,tg,k,ME[k],up=up[k],dz=dz,s=s,g=g[k],col=col,off=(0,0,0) if off is None else off[k]); a[0,27:30]=np.array([1,1,1])*(1-.68*dim[k]); o.append(a)
    return np.concatenate(o) if o else np.zeros((0,NP),np.float32)
# ---- A: three nines already (0 to 5.4)
def shotA(t):
    q=float(eo(np.clip((t-.05)/.95,0,1),3)); cp=lerp(V3(.8,2.0,4.7),VIEW[0],q); tg=lerp(V3(0,8.2,3.9),VIEW[1],q); an=ease(t,3.5,3.75); rr=ease(t,4.35,4.55)*(1-ease(t,5.25,5.4)); g=[ease(t,.95,1.15)*pulse(t)]*2+[0]*3; c=RED if t>3.6 else GLD; o=[WORLD,yeti(t,blink=1-float(eo((t+.05)/.18)),narrow=.35+.6*an,jaw=.12+.88*rr*(.75+.25*math.sin(t*26)),lean=.55*an,glow=1+.6*an),board(t,(1,0,0,0,0),g={0:(ease(t,1.15,1.35)*pulse(t),c)}),hand(cp,tg,t,up=[float(eo((t-.55-.06*k)/.35)) for k in range(5)],g=g,col=c,dim=[0,0]+[.55*ease(t,1.0,1.2)]*3,dz=-.02,s=.45)]+crew2(t,(1 if t<3.6 else -1,)*2)
    w=t-4.45; pr=[]
    if 0<w<1: gg=np.random.default_rng(3); n=500; d=gg.normal(0,1,(n,3))*[.55,.2,.45]; p=V3(0,6.4,2.7)+d*(.3+2.6*w)+np.array([0,-6.5,-.4])*w*gg.uniform(.4,1,n)[:,None]; pr=[pts(p,.030,np.array([.8,.95,1.1])*.6*(1-w))]
    return sc(o,cp,tg,t,62,.015*math.sin(t),lerp(6,8.6,q),.0035,[],pr,sh=.035*rr)
# ---- B: the title over the ski town (5.4 to 10.1)
def shotB(t):
    s=(t-5.4)/4.7; cp=lerp(V3(-1.2,-15.5,2.2),V3(2.6,-10.5,5.4),eio(s)); tg=lerp(V3(1,30,12.5),V3(0,30,14.5),s); ln=lambda y: V3(-3.4+.09*y,y,3.6+.20*y); o=[WORLD,limb(ln(-30)+V3(0,0,1.95),ln(60)+V3(0,0,1.95),.035,.035,IR_,.5,0,90)]
    for k in range(5): y=((k*13+t*2.6)%62)-14; o.append(cabin(ln(y),t,((.60,.03,.04),(.03,.30,.16),(.62,.36,.05))[k%3],s=1.0,suit=k%4))
    for x,y in((-.3,20),(1.6,42)): o+=[B_x((ln(y)[0]+.9,y,(ln(y)[2]+1.95+SNZ)/2),(.14,.14,(ln(y)[2]+1.95-SNZ)/2),IR_,.5,.8),B_x((ln(y)[0]+.45,y,ln(y)[2]+2.0),(.62,.12,.10),IR_,.5,.8)]
    return sc(o,cp,tg,t,60,.03-.04*s,16,.001,wind=.8)
# ---- C: five cards, exactly two (10.1 to 15.3)
def shotC(t):
    cp,tg=V3(0,-5.6,1.7),V3(0,6,1.30); up=[float(eo((t-10.72-.10*k)/.34)) for k in range(5)]; tw=ease(t,13.10,13.35); th=ease(t,14.05,14.2)*(1-ease(t,14.42,14.5)); on=ease(t,14.5,14.62)*(1-ease(t,14.95,15.1)); g=[tw*pulse(t)*(1-.0*th),tw*pulse(t)*(1-on),th*pulse(t,14),0,0]; o=[WORLD,yeti(t,narrow=.35,blink=bl(t),look=.4*math.sin(t*1.3),jaw=.08,L=(-2.6,3.4,-.6),Rr=(2.6,3.4,-.6)),hand(cp,tg,t,up,g,RED if th+on>.3 else GLD,[0,.6*on,.65*tw*(1-th)]+[.65*tw]*2,dz=-.30,s=.60)]+crew2(t); return sc(o,cp,tg,t,62,.012*math.sin(t),9,.0035)
# ---- D: the first one is turned over (15.3 to 21.2)
def shotD(t):
    up=[float(eo((t-15.75-.14*k)/.5)) for k in range(5)]; z=ease(t,17.6,18.9)*(1-ease(t,20.2,21.0)); fl=ease(t,19.02,19.40); hit=19.02; cp=lerp(VIEW[0],V3(-1.35,-1.9,.95),z); tg=lerp(VIEW[1],V3(-1.35,2.9,.15),z); dn=ease(t,18.5,18.98); bk=ease(t,19.15,19.8); hp=lerp(lerp(V3(-3.3,3.6,.1),V3(-2.0,2.2,1.45),ease(t,17.9,18.5)),V3(-2.0,2.15,.62),dn) ; hp=lerp(hp,V3(-3.5,3.8,.6),bk); g={0:(ease(t,19.3,19.5)*pulse(t),GLD)}
    pr=[burst(bpos(k)-V3(0,.3,.8),t,15.85+.14*k,(.8,1.1,1.4),90,3,k,.7,4,.03,1) for k in range(5)]+[burst(bpos(0)-V3(0,.3,0),t,hit,(1.0,1.4,1.8),260,4.5,9,.8,4,.022,1)]
    o=[WORLD,yeti(t,L=tuple(hp),narrow=.35+.3*z,look=-.7*z,jaw=.1,blink=bl(t)),board(t,(fl,0,0,0,0),up,g,skip=(0,) if t>hit else ()),shards(bpos(0)-V3(0,.1,0),t,hit)]; return sc(o,cp,tg,t,62,.012*math.sin(t),lerp(8.6,4.8,z),.0035,[light((-2,.5,1.6),.3,(1,.75,.35),7*ease(t,19.3,19.6)+.01,shadow=False)],pr,sh=.05*max(0,1-abs(t-19.06)*4))
# ---- E: everybody sees it (21.2 to 25.3)
def shotE(t):
    s=ease(t,21.2,25.3); e=ease(t,23.5,23.85); a=lerp(.10,.34,s); cp=V3(-2.0+5.2*math.sin(a),2.9-6.2*math.cos(a),1.75); tg=lerp(V3(-1.2,4.5,.75),V3(-1.45,5.6,1.45),e); gz=pulse(t); r=[]
    for (x,y,z),k in(((-.63,6.9,4.15),0),((.63,6.9,4.15),1),((-2.40,.75,1.65),2),((2.40,.75,1.65),3)):   # their eyes lock on the card
        if e>.02: P=lerp(np.array([x,y,z])[None],(bpos(0)+V3(0,-.12,.25))[None],np.linspace(0,1,60)[:,None]*min(1,e*1.1)); r.append(pts(P+.004*np.sin(np.arange(60)*2.1+t*9)[:,None],.022,np.array([2.4,.25,.12] if k<2 else [1.6,1.2,.5])*.5*e*(.6+.4*np.sin(np.arange(60)*.5-t*14))[:,None]))
    o=[WORLD,yeti(t,narrow=.4+.5*e,look=-.9*e,yaw=-.18*e,lean=.6*e,jaw=.15*e),board(t,g={0:((.55+.45*e)*gz,GLD)}),player('leo',-3.35,1.5,PI/2+.35*e,t,1 if t>23.6 else 0,.5,.95),player('max',2.75,.7,-PI/2+.25,t+2,1 if t>24 else 0,-.6,.95)]; return sc(o,cp,tg,t,62,0,6.6,.003,[light((-2,.8,1.4),.3,(1,.75,.35),7,shadow=False)],r)
# ---- F: ten pairs, ten threes, one hundred hands (25.3 to 32.2)
PRS=[(i,j) for i in range(5) for j in range(i+1,5)]; TRS=[(i,j,k) for i in range(5) for j in range(i+1,5) for k in range(j+1,5)]; ALLH=[[ci(*ME[i]),ci(*ME[j]),BD[a],BD[b],BD[c]] for i,j in PRS for a,b,c in TRS]; assert len(ALLH)==100
gF=np.random.default_rng(10); HA=np.arange(100)*2.39996; HZ=np.linspace(-1.3,8.6,100); HR=gF.uniform(2.1,5.0,100)
def shotF(t):
    b=ease(t,30.35,31.2); cp=lerp(V3(0,-5.6,1.7),V3(0,-6.2,1.9),b); tg=lerp(V3(0,6,1.15),V3(0,6,2.6),b); s_,f,u=basis(cp,tg); M=np.stack([s_,f,u],1); o=[WORLD,yeti(t,narrow=.4+.5*b,jaw=.1+.6*b*(.6+.4*math.sin(t*7)),look=.5*math.sin(t*2)*(1-b),blink=bl(t))]; P=[];R=[];I=[]; S=[]; fr=[]
    base=np.asarray(cp)+f*5.2
    for q,(i,j) in enumerate(PRS):
        v=float(eo((t-26.45-.075*q)/.32))*(1-b); 
        if v<=.01: continue
        c,r=q%5,q//5
        for m,h in enumerate((i,j)): a=(m-.5); P.append(base+s_*((c-2)*.62+a*.20)+u*(1.42-r*.66-.4*(1-v))-f*.02*m); R.append(M@RX@rot('z',np.array(-.16*a))); I.append(ci(*ME[h])); S.append(.50*v)
    for q,h in enumerate(TRS):
        v=float(eo((t-28.45-.075*q)/.32))*(1-b)
        if v<=.01: continue
        c,r=q%5,q//5
        for m,k in enumerate(h): a=m-1; P.append(base+s_*((c-2)*.62+a*.145)+u*(-.02-r*.66-.4*(1-v))-f*.02*m); R.append(M@RX@rot('z',np.array(-.13*a))); I.append(BD[k]); S.append(.46*v)
    if t>30.35:   # one hundred real hands swirl like a blizzard
        w=t-30.35
        for q,h in enumerate(ALLH):
            v=float(eo((w-.006*q)/.7)); 
            if v<=.01: continue
            an=HA[q]+t*(1.15-.08*HR[q]); rr=HR[q]*(.25+.75*v); c0=V3(math.cos(an)*rr,4.4+math.sin(an)*rr*.75,HZ[q]*v+.7*(1-v)+.2*math.sin(t*2+q)); Rq=rot('z',np.array(.35*math.sin(an+t)))@rot('x',np.array(.12*math.sin(t*2+q)))
            for m,k in enumerate(h): a=m-2; P.append(c0+Rq@V3(a*.155,-.012*m,-.014*a*a)); R.append(Rq@RX@rot('z',np.array(-.11*a))); I.append(k); S.append(.44)
    if P: a=cards(np.array(P),np.array(R),I,1.0,.012); a[:,13:15]*=np.array(S)[:,None]; o.append(a)
    if b<.5: o.append(hand(cp,tg,t,[1-ease(t,26.0,26.4)]*5,[ease(t,25.6,25.8)*pulse(t)*.8]*5,dz=-.30,s=.56)) if t<26.4 else None
    return sc(o,cp,tg,t,62,.012*math.sin(t)+.03*b*math.sin(t*1.1),lerp(5.2,8.5,b),.0025,wind=.5+3*b,sn=1+.6*b)
# ---- G: everyone else has a hundred too: the avalanche (32.2 to 36.6)
gA=np.random.default_rng(31); NA=2200; AU=gA.uniform(0,1,(NA,4)); AE=gA.uniform(-3,3,(NA,3)); AI=gA.integers(0,52,NA); NB=460; BU_=gA.uniform(0,1,(NB,4))
def slope(y): return SNZ+np.maximum(0,(y-7))*.52
def shotG(t):
    s=(t-32.2)/4.4; fr=5+27*np.clip(1-(t-32.2)/3.2,0,1)**1.15; fr-=max(0,t-35.3)*7; y=fr+AU[:,0]**1.5*42; x=(AU[:,1]-.5)*(9+.42*y); hop=np.abs(np.sin(t*7+AU[:,2]*20))*(.3+1.3*AU[:,3]); m=y<60; P=np.stack([x,y,slope(y)+1.25+1.3*hop],1)[m]; C=cards(P,eul(*(AE+t*AE*2.6).T)[m],AI[m],1.75,.03); yb=fr-1.0+BU_[:,0]**1.7*44; xb=(BU_[:,1]-.5)*(9.6+.44*yb); q=(.55+1.15*BU_[:,2])*(1+.012*yb); B=solid(1,np.stack([xb,yb,slope(yb)+q*.25+.5*np.abs(np.sin(t*5+BU_[:,3]*9))],1),1,None,(.70,.77,.90),.95); B[:,13]=q; B[:,14]=q; B[:,15]=q*.8; B=B[yb<60]
    SL=B_x((0,37,slope(37)-.35),(48,44,.1),SNW,.95,R=rot('x',np.array(math.atan(.52)))); g=np.random.default_rng(6); n=1400; yy=fr+g.uniform(-2,22,n); w=pts(np.stack([(g.uniform(-.5,.5,n))*(10+.44*yy),yy,slope(yy)+g.uniform(.5,5,n)+.5*np.sin(t*6+g.uniform(0,6,n))],1),.075,np.array([.75,.9,1.1])*.22)
    ph=[]; 
    for k,(x0,s0) in enumerate(((-2.2,.52),(1.9,.60),(-.2,.72))): yy0=fr+3.5+3*k; ph.append(yhead((x0*(1+.05*yy0),yy0,float(slope(np.array(yy0)))+3.0+.6*abs(math.sin(t*6+k*2))),t+k,1.2,0,.65+.35*math.sin(t*13+k*2),0,.95,s0*1.5,.2*math.sin(t*3+k),.1,fur=.45)) if yy0<58 else None
    cp=V3(.6*math.sin(t*.7),-5.8,2.6); return sc([ALPS,SL,C,B]+ph+[pine(-6.2,3,1.2),pine(6.4,2.4,1.35)],cp,V3(0,14,4.4),t,60,.03*math.sin(t*2.2),16,.0008,[],[w],sh=.012+.05*s,wind=2.5,sn=1.4)
# ---- H: nine in ten (36.6 to 41.0)
HPX=[((k%5-2)*1.30+(0 if k<5 else 0),(8.4,4.6)[k//5]) for k in range(10)]; HO=[0,6,3,9,1,8,4,5,2]; HM=7
def shotH(t):
    o=[WORLD]; pr=[]
    for k,(x,y) in enumerate(HPX):
        o.append(E_((x,y,SNZ+.02),(.62,.55,.15),SNW,.92))
        if k==HM: o.append(snowman(np.array([[x,y,SNZ+.10]]),.92)); continue
        a=38.35+.185*HO.index(k); v=float(eo((t-a)/.30)); w=math.exp(-max(0,t-a-.3)*5)*math.sin(max(0,t-a-.3)*16)*.12 if t>a+.3 else 0
        if v<=0: continue
        o.append(yhead((x,y,SNZ+.52-1.6*(1-v)+w),t+k,1.1,0,.55+.45*math.sin(t*12+k*1.7),0,.9,.335,.10*math.sin(t*4+k),0,fur=.38)); pr.append(burst(V3(x,y-.3,SNZ+.3),t,a+.05,(.8,1.0,1.3),130,3.4,k,.8,4,.030,1))
    s=(t-36.6)/4.4; return sc(o,lerp(V3(-1.2,-4.6,3.2),V3(1.0,-4.2,3.9),eio(s)),V3(0,6.4,-.75),t,62,.02*math.sin(t*.8),11,.0015,[light((0,3,4),1,(1,.75,.55),30)],pr)
# ---- I: sixty three in a hundred (41.0 to 45.0)
gI=np.random.default_rng(63); LOSE=np.zeros(100,bool); LOSE[gI.permutation(100)[:63]]=True; IP=np.stack([(np.arange(100)%10-4.5)*.98,(np.arange(100)//10)*1.32+1.6,np.full(100,SNZ)],1); IT=42.65+(9-np.arange(100)//10)*.05+gI.uniform(0,1.05,100); IV=gI.uniform(-1,1,(100,3))
def shotI(t):
    w=np.maximum(0,t-IT)*LOSE; off=np.stack([IV[:,0]*1.5*w,-.5*w+IV[:,1]*.5*w,(3.0+IV[:,2])*w-5.5*w*w],1); lo=off[:,2]<-1.05; off[:,2]=np.maximum(off[:,2],-1.05); o=[WORLD,snowman(IP,.86,None,off,np.stack([5*w*IV[:,1],4*w*np.sign(IV[:,0]),0*w],1)*np.where(lo,.9,1)[:,None],np.clip(w*4,0,1))]; L_=E_(IP+[.30,-.20,.80],(.055,.055,.075),(1,1,1),.5); L_[:,27:30]=np.where((w>0)[:,None],np.array([.8,.02,.01]),np.array([1,.62,.16])); L_[:,32]=np.where(w>0,1.2,3.0); o.append(L_); pr=[]
    for k in np.where((w>0)&(w<.7))[0]: pr.append(burst(IP[k]+V3(0,-.1,1.0),t,IT[k],(.8,1.0,1.3),26,2.0,int(k),.6,4,.022,1))
    s=(t-41)/4; return sc(o,lerp(V3(-1.3,-5.2,3.9),V3(1.0,-4.7,4.7),eio(s)),V3(0,6.6,-1.5),t,63,.02*math.sin(t*.8),11,.0015,[light((0,2,5),1,(1,.72,.45),34)],pr)
# ---- J: it was bait (45.0 to the end)
DK=48.35
def shotJ(t):
    if t>=DK:
        u=t-DK; op=float(eo((u-.18)/.4)); bl_=sm(50.05,50.14,t)*(1-sm(50.2,50.34,t)); K=yhead((0,0,0),t,1.15*op,max(1-op,bl_),.35*sm(49.3,49.9,t),0,.85,1,0,.06,.05,fur=1); cp=V3(0,-10.2+.12*u,.15); return dict(prims=K,cam=cam(cp,V3(0,0,-.10),47),focus=8.9,aperture=.001,lights=[light((-7,6,7),1,(.12,1,.50),950),light((7,6,6),1,(.60,.25,1),950),light((0,-3,-5),.7,(1,.12,.05),1.6)],env=env((.0010,.0018,.002),(.0012,.002,.002),(),.4),fog=None,parts=snowfall(t,(0,-10.2,.2),260,.30),exposure=1.15,bloom=.6,vignette=.4)
    b=ease(t,47.0,47.6); dn=ease(t,47.95,48.32); sw=.16*math.sin((t-45)*2.1); cp=lerp(V3(.3,-1.7,1.15),V3(0,-5.4,2.0),b); tg=lerp(V3(.15,3,1.05),V3(0,6.5,2.15),b); hp=V3(1.55,3.0,4.55); hk=V3(1.55-1.35*(1-b)*0-1.2,2.6,1.15); top=hp+V3(0,-.1,-.2); hk=V3(.0,2.6,1.62); hp=V3(.0,2.75,4.7); top=hp-V3(0,0,.5)
    c=hk+V3(math.sin(sw)*-.1+.30,-.10,-.62); R=rot('y',np.array(sw*.8+.06))@RX; o=[WORLD,yeti(t,Rr=(3.3,3.6,-.4),L=tuple(hp),cl=1.1,narrow=.45+.45*b,look=.1,jaw=.25+.6*b,lean=.35*b),hook(top,hk,1.0,sw*.4),cards([c],R[None],[ci(9,'c')],1.55,.045),halo(c,R,1.55,GLD if t<47.4 else RED,1.5*pulse(t),.05),E_((0,2.6,SNZ+.03),(1.45,1.0,.12),SNW,.9),C_((0,2.6,SNZ+.13),(1.1,.75,.03),(.004,.018,.035),.05,0,0,1)]
    return sc(o,cp,tg,t,60,.012*math.sin(t),lerp(4.3,8,b),.004,[light((.3,.6,2.3),.3,(1,.80,.55),9*(1-dn)+.01,shadow=False)],[],k=1-.95*dn)
TOTAL=51.5
SHOTS=[(0,5.4,shotA),(5.4,10.1,shotB),(10.1,15.3,shotC),(15.3,21.2,shotD),(21.2,25.3,shotE),(25.3,32.2,shotF),(32.2,36.6,shotG),(36.6,41.0,shotH),(41.0,45.0,shotI),(45.0,TOTAL,shotJ)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotJ
CP=Caps(HERE_Q+'/timing.json','three nines nobody lose courchevel ski alps five secret exactly two more less first turned future everybody ten pairs one hundred hands monsters six straight better nine times sixty gift bait',{}); RD=(255,84,66); BL=(120,225,255)
def overlay(c,t):
    if t<DK+.02: shade(c,0,330,.50); shade(c,1920,1180,.62); text(c,'THE RIGGED GAME',540,80,fnt('Mono-Bold',28),(232,240,248),.8)
    CP.draw(c,t,col=dict(lose=RD,monsters=RD,bait=RD))
    B=lambda z: fnt('Inter-Black',z); M_=lambda z: fnt('Mono-Bold',z); CO=(232,242,250)
    def lab(a0,a1,s,y=212,z=110,col=GO,sub=None,g=.7):
        a=fade(t,a0,a1,.07,.06)
        if a>0:
            text(c,s,540,y,B(z),col,a,glow=g)
            if sub: text(c,sub,540,y+64,M_(42),CO,a)
    a=fade(t,-1,1.1,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,172,M_(50),GO,a,glow=.4)
    lab(1.2,3.0,'3 NINES!',z=136); lab(3.05,3.6,'NO BETS YET',z=104,col=BL); lab(4.45,5.38,'STILL LOSE?',z=112,col=RD)
    a=fade(t,5.95,10.05,.12,.08)
    if a>0: text(c,'COURCHEVEL',540,360,fnt('Playfair-Black',142),GO,a,glow=.8); text(c,'POKER IN THE SNOW',540,436,M_(48),CO,a)
    lab(10.7,12.4,'5 SECRET CARDS',z=92); lab(12.75,15.25,'USE EXACTLY 2',z=98)
    lab(15.8,17.1,'5 ON THE TABLE',z=92,col=BL); lab(17.85,19.6,'THE TWIST',z=120); lab(19.7,21.15,'BEFORE ANY BET',z=92,col=RD)
    lab(21.9,23.4,'YOU SEE IT',z=120); lab(23.6,25.25,'SO DO THEY',z=116,col=RD)
    lab(26.7,28.3,'10 PAIRS',z=128); lab(28.5,30.3,'x 10 THREES',z=112,col=BL); 
    a=fade(t,30.9,32.15,.06,.06)
    if a>0: text(c,'100 HANDS',540,240,B(148),GO,a,glow=.9)
    lab(33.05,34.7,'100 EACH',z=128); lab(34.8,36.55,'MONSTERS',z=128,col=RD)
    lab(38.4,40.95,'9 IN 10',z=150,col=GO,sub='STRAIGHT OR BETTER, 6 PLAYERS'); lab(41.8,42.6,'3 NINES?',z=128); lab(42.75,44.95,'LOSE 63 IN 100',z=94,col=RD,sub='IF ALL 6 STAY IN')
    lab(46.75,47.35,'NOT A GIFT',z=112); lab(47.45,48.3,'BAIT',z=170,col=RD)
    a=fade(t,48.95,99,.45)
    if a>0: text(c,'THE RIGGED GAME',540,1366+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1438,M_(38),(232,240,246),a); text(c,'Education only. Not gambling advice. 18+',540,1506,fnt('Inter-Bold',30),(180,190,204),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((4.45,.2,10),(5.4,.15,12),(10.1,.1,12),(15.3,.1,12),(19.04,.4,9),(21.2,.1,12),(25.3,.1,12),(30.4,.25,9),(32.2,.15,12),(36.6,.12,12),(41.0,.12,12),(45.0,.12,12),(47.42,.2,9))))
def flashcol(t): return (225,242,255)
