"""110: Weird Poker, Seven Card Stud. The dinosaur of poker: a T-Rex king with tiny arms, until the meteor called Texas Hold'em hits."""
from dino import *
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import shade
from shots_086 import ci,ease,sm
from shots_088 import burst,halo,GLD,RED,CYN
from shots_094 import pulse,basis
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','110_weird_poker_seven_card_stud')
Z0=np.zeros((0,NP),np.float32); Z7=np.zeros((0,7))
def sc(o,cp,tg,t,fov=62,roll=0,f_=9,ap=.003,L=(),parts=(),k=1,key=1,sh=0,ex=1.1,lava=1,h=0): cp=np.asarray(cp,float)+V3(math.sin(t*88),0,math.cos(t*73))*sh; return dict(prims=np.concatenate([LAND,RIBS]+[x for x in o if x is not None and len(x)]),cam=cam(cp,tg,fov,roll=roll),focus=f_,aperture=ap,lights=dl_(t,k,key,lava)+list(L),env=denv(k,h),floor=DFL,fog=(DFG[0],tuple(v*k+.25*h for v in DFG[1]),tuple(v*k+.15*h for v in DFG[2])),parts=np.concatenate([nstars(t,1.2*k),fire_(t,k),embers(t,k=k)]+[p for p in parts if p is not None and len(p)]),exposure=ex,bloom=.5,vignette=.5)
def bl(t): return max(0,1-abs(((t*.31+.1)%1)-.5)*34)
def card1(p,R,c,s=1,flip=0,g=0,col=GLD,tint=(1,1,1),th=.014,ex=.04):   # flip 1 = back to the camera
    R=np.asarray(R); Q=R@rot('y',np.array(PI*float(flip))) if flip else R; a=cards([p],Q[None],[ci(*c)],s,th); a[:,27:30]=tint
    if g<=.02: return a
    return np.concatenate([a,halo(p,R,s,col,g,ex)])
def row(cp,tg,cs,up,flip,g,col=None,s=.395,sp=.222,dz=-.30,off=None,spin=None,tint=None,n=None,d=2.75):   # my cards, fixed in front of the camera
    s_,f,u=basis(cp,tg); M=np.stack([s_,f,u],1); n=n or len(cs); o=[Z0]
    for k,c in enumerate(cs):
        if c is None or up[k]<=0: continue
        a=k-(n-1)/2; p=np.asarray(cp)+f*(d-.025*k)+s_*(a*sp)+u*(dz-.016*a*a-1.5*(1-up[k])); p=p+(0 if off is None else np.asarray(off[k],float)); R=M@RX@rot('z',np.array(-.055*a))
        if spin is not None and spin[k]: R=eul(*(np.array([1.,.7,1.3])*spin[k]))@R
        o.append(card1(p,R,c,s,flip[k],g[k],GLD if col is None else col[k],(1,1,1) if tint is None else tint[k],.010,.022))
    return np.concatenate(o)
VIEW=(V3(0,-5.6,1.7),V3(0,6,1.5)); MET=4.53
# ---- A: the king, and the meteor (0 to 5.2)
def table_(y=5.0): return np.concatenate([slab((0,y,-.95),(2.5,1.0,.20),3),rock((-1.5,y+.1,-1.5),.55,8),rock((1.5,y+.1,-1.5),.55,9)])
def stack(p,n,col,s=.34): return chips(np.asarray(p)+np.array([[.02*math.sin(k*3),.02*math.cos(k*5),k*.085] for k in range(n)]),col,None,s,.040)
CHP=np.concatenate([stack((-1.75,4.8,-.70),9,(.75,.03,.05)),stack((-1.0,4.6,-.70),5,(.85,.55,.08)),stack((1.05,4.6,-.70),6,(.05,.25,.65)),stack((1.8,4.85,-.70),11,(.75,.03,.05))])
ROY=[(1,'s'),(13,'s'),(12,'s'),(11,'s'),(10,'s')]
def shotA(t):
    q=float(eo(np.clip((t-.30)/1.35,0,1),3)); w=t-MET; lk=ease(t,3.62,3.95); cp=lerp(V3(1.0,1.9,2.75),V3(0,-5.9,1.9),q); tg=lerp(V3(0,7.6,3.35),V3(0,6,2.0),q); rr=max(0,math.sin(PI*min(1,max(0,t-.02)/1.15)))**.5*(t<1.17); o=[trex(t,jaw=.12+.88*rr+.5*ease(t,4.05,4.2),narrow=.55-.75*lk,pitch=.10-.22*lk-.12*rr,yaw=-.28*lk+.06*math.sin(t*1.3)*(1-lk),look=-1.1*lk,blink=bl(t) if 1.3<t<3.5 else 0,curl=.7,wave=t*3,hx=.1*math.sin(t*1.1)),table_(),CHP]; pr=[]
    for k,c in enumerate(ROY): o.append(card1(V3((k-2)*.52,4.35,-.10-.03*(k-2)**2),RX@rot('z',np.array(-.07*(k-2))),c,.74,0,.7*ease(t,1.95,2.2)*pulse(t)))
    o.append(ptero((-3.5+2.2*t,16,7.4+.3*math.sin(t)),t,1.3,-1.3)); o.append(ptero((6.5-1.7*t,20,9.2),t,1.2,1.3,ph=2))
    if t>3.55:
        u=np.clip((t-3.55)/(MET-3.55),0,1); P=lerp(V3(-11.5,46,25),V3(-6.0,42,2.0),float(u)**1.25)
        if w<0: m,mp=meteor(P,2.7,t,(-.35,.15,1)); o.append(m); pr.append(mp)
    hot=.0 if w<0 else math.exp(-w*2.2); L=[light((-9,26,14),2,(1,.45,.14),9000*ease(t,3.7,4.5)*(w<0)+52000*hot+.1,shadow=False)] if t>3.65 else []
    if w>0:
        pr+=[burst(V3(-4,40,-1),t,MET,(6,2.2,.5),900,34,3,1.5,10,.22,1.6),burst(V3(-4,40,-1),t,MET,(4,1.2,.25),500,20,4,1.5,6,.34,1.2)]; r=34*w**.7; a=np.linspace(0,2*PI,90); pr.append(pts(np.stack([-4+r*np.cos(a),38+r*np.sin(a)*.9,0*a-.6+.5*np.sin(a*9)],1),.55,np.array([5,1.9,.45])*math.exp(-w*2.6)))
    return sc(o,cp,tg,t,62,.02*math.sin(t*.9),lerp(5.2,11,q),.0025,L,pr,sh=.035*rr+.14*math.exp(-max(0,w)*3)*(w>0),h=.55*hot)
# ---- B: the title, then a foot answers the shared cards (5.2 to 10.65)
BRD=[(1,'c'),(9,'d'),(13,'h'),(6,'s'),(2,'d')]; ST_=8.70
def shotB(t):
    if t<7.95:
        s=(t-5.2)/2.75; cp=lerp(V3(-7.5,-11.5,-.6),V3(-2.6,-7.8,1.2),s); tg=V3(.9,12,7.9-.5*s); o=[trex(t,x=.4,jaw=.15+.85*ease(t,6.85,7.1)*(1-ease(t,7.6,7.9)),pitch=-.12*ease(t,6.8,7.1)*(1-ease(t,7.6,7.9)),narrow=.5,yaw=-.25),ptero((-6.5+2.2*s,8,8.6+1.0*s),t,1.3,-.9),ptero((6-3*s,12,11),t,1.5,1.0,ph=1),ptero((-7+2*s,20,13.5),t,1.4,-.7,ph=3)]
        return sc(o,cp,tg,t,60,.06-.06*s,22,.0008,h=.06*(1-s))
    w=t-ST_; cp=V3(0,-5.4,1.5); o=[]; pr=[]; z=CZ+.10 if w>=0 else CZ+.10+9.5*(-w/.30)**.9 if w>-.30 else None; up=ease(t,9.35,9.85); hz=-.30
    if z is not None: o.append(foot((0,3.4,z+11*up),1.12))
    if w<0:
        for k,c in enumerate(BRD): v=float(eo((t-7.98-.07*k)/.35)); o.append(card1(V3((k-2)*.86,2.6,hz+5*(1-v)+.03*math.sin(t*3+k)),RX@rot('z',np.array(-.03*(k-2))),c,1.15,0,1.0*pulse(t)*v,CYN))
    else:
        g=np.random.default_rng(14)
        for k,c in enumerate(BRD):
            for j in range(2): v=V3((k-2)*1.3+g.uniform(-.8,.8),-2.2*g.uniform(.3,1),g.uniform(3.0,5.6)); p=V3((k-2)*.86,2.6,hz)+v*w-V3(0,0,4.6*w*w); 
            if p[2]>CZ: o.append(card1(p,eul(w*9*(-1)**k,w*6,w*5+k)@RX,c,1.0,0,0,tint=(.75,.72,.70)))
        q_=shards((0,2.6,-.9),t,ST_,60,3,1.0,7); q_[:,27:30]=(.13,.105,.09); q_[:,30]=.9; q_[:,33]=0; o.append(q_); pr+=[burst(V3(0,2.4,CZ+.2),t,ST_,(1.2,.75,.45),620,6.5,5,1.2,5,.035,.5)]
    o.append(trex(t,jaw=.25+.5*ease(t,9.3,9.5)*abs(math.sin(t*9)),narrow=.35,blink=bl(t),z=0)); return sc(o,cp,V3(0,6,1.55),t,62,.012*math.sin(t),8.2,.0025,parts=pr,sh=.16*math.exp(-max(0,w)*4.5)*(w>0))
# ---- C: two down, four up, one down (10.65 to 17.1). D: four show; the rest is dinner (17.1 to 23.75)
H7=[(12,'s'),(8,'h'),(12,'h'),(5,'d'),(8,'c'),(12,'d'),(3,'s')]; T7=(11.42,11.62,12.95,13.72,13.98,14.32,15.55); DN=(1,1,0,0,0,0,1)
CV=(V3(0,-5.6,1.7),V3(0,6,1.62))
def deal(t,cs,T0,cp,tg,src=V3(0,7.1,1.35)):   # cards leave the tiny claws and fly to the camera
    n=len(cs); up=[]; off=[]; sp=[]; s_,f,u=basis(cp,tg)
    for k in range(n): v=float(np.clip((t-T0[k])/.42,0,1)); e=1-(1-v)**2.4; a=k-3; base=np.asarray(cp)+f*2.75+s_*(a*.222)+u*(-.30); up.append(1 if t>T0[k] else 0); off.append(tuple((src-base)*(1-e)+V3(0,0,.5*math.sin(PI*v)))); sp.append(9*(1-e) if v<1 else 0)
    return up,off,sp
def shotC(t):
    cp,tg=CV; up,off,sp=deal(t,H7,T7,cp,tg); act=max([math.exp(-abs(t-a-.03)*7) for a in T7]); g=[.9*math.exp(-max(0,t-a-.35)*1.2)*pulse(t)*(t>a+.3)+.18*(t>a+.3) for a in T7]; col=[CYN if d else GLD for d in DN]
    return sc([trex(t,curl=.35+1.1*act,wave=t*2.5+6*act,jaw=.10+.15*act,narrow=.3,blink=bl(t),look=.3*math.sin(t*1.2),pitch=.16),row(cp,tg,H7,up,DN,g,col,off=off,spin=sp)],cp,tg,t,62,.012*math.sin(t),8.8,.003)
def shotD(t):
    cp,tg=CV; sh_=ease(t,18.1,18.35)*(1-ease(t,19.95,20.15)); b5=ease(t,20.35,20.6); FD=(3,6); t0=22.30; ch=23.10; lean=ease(t,22.15,22.75)*(1-ease(t,23.35,23.72)); jw=.15+.85*ease(t,22.25,22.6)*(1-ease(t,ch-.07,ch)); H=HEAD(t,lean,0,-.1*lean); mo=H+V3(0,-2.2,-.75); s_,f,u=basis(cp,tg); off=[]; up=[1]*7; fl=[]; g=[]; tn=[]; spn=[0]*7; co=[]
    for k in range(7):
        fd=k in FD; fl.append(DN[k]*(1-float(eio(np.clip((t-20.05)/.35,0,1))))); of=V3(0,0,.07*sh_*(1-DN[k])+(.10*b5 if not fd else -.06*b5)); gg=.18+(1.0*sh_*pulse(t) if not DN[k] else 0)+(1.1*b5*pulse(t) if not fd else 0); tt=1-(.5*sh_ if DN[k] else 0)-(.5*b5 if fd else 0)
        if fd:
            v=np.clip((t-t0-.12*(k==6))/.58,0,1); e=float(v*v*(3-2*v)); base=np.asarray(cp)+f*2.75+s_*((k-3)*.222)+u*(-.30); of=of*(1-e)+(mo-base)*e+V3(0,0,.35*math.sin(PI*e)); spn[k]=7*e; gg*=1-e; 
            if t>=ch-.04: up[k]=0
        off.append(tuple(of)); g.append(gg); tn.append((max(.2,tt),)*3); co.append(GLD)
    pr=[burst(mo,t,ch,(1.6,1.3,1.0),240,3.6,2,.7,5,.020,1)]; mu=.10*abs(math.sin(t*16))*ease(t,ch+.05,ch+.1)
    return sc([trex(t,lean,0,-.1*lean,curl=.4+.8*lean,wave=t*3,jaw=jw+mu,narrow=.3+.3*lean,blink=bl(t) if t<22 else 0,look=.5*math.sin(t*1.9)*sh_),row(cp,tg,H7,up,fl,g,co,off=off,spin=spn,tint=tn)],cp,tg,t,62,.012*math.sin(t),lerp(8.8,6.0,lean),.003,parts=pr,sh=.06*math.exp(-max(0,t-ch)*7)*(t>ch))
# ---- E: eight players, fifty six places, fifty two cards (23.75 to 32.0)
ge3=np.random.default_rng(52); DK52=[(r,s) for s in 'shdc' for r in range(1,14)]; DK52=[DK52[i] for i in ge3.permutation(52)]; assert len(set(DK52))==52
def shotE(t):
    o=[]; fin=ease(t,29.75,30.15); red=ease(t,27.65,27.85); cp=V3(.35*math.sin(t*.6),-5.7,1.9); g=np.random.default_rng(3); ONE=30.62; v1=float(np.clip((t-30.15)/(ONE-30.15),0,1)); pr=[]
    for n in range(56):   # dealt one round at a time
        c_,r_=n//8,n%8; T0=25.25+n*.046; p=V3((c_-3)*.535,2.2,4.58-r_*.65); R=RX; v=float(eo((t-T0)/.28))
        if n>=52:
            a=ease(t,25.15,25.4)*(1-fin); 
            if a>.02: q=card1(p,R,(1,'s'),.66,0,0); q[:,13:15]*=1; f_=solid(0,[p],(CW/2*.66,CH/2*.66,.006),R[None],(.03,.01,.01),.6); f_[:,16]=.03; o+=[f_,halo(p,R,.66,RED if red>.5 else CYN,(.5+2.2*red*pulse(t,11))*a,.03)]
            continue
        if v<=0: continue
        dn=c_ in(0,1,6); x=fin if c_==6 else 0; q=p+V3(0,0,4.5*(1-v))+V3(0,0,-.0)+x*V3(0,3,-9); 
        if x>=.99: continue
        o.append(card1(q,R if x==0 else eul(5*x,3*x,r_*x)@R,DK52[n],.66,1 if dn else 0,0,tint=(1-.55*fin,)*3))
    if v1>0: pz=V3(0,1.2,2.0+5.5*(1-v1**2)+.05*math.sin(t*3)); o.append(card1(pz,RX@rot('y',np.array(0. if v1>=1 else 6*(1-v1))),(7,'d'),1.9,0,1.6*pulse(t)*(v1>=1)+.3,GLD,ex=.07)); pr.append(burst(V3(0,1.0,2.0),t,ONE,(3,1.7,.4),380,5,4,1.0,3,.026,1.2))
    return sc([trex(t,z=.2,jaw=.25+.5*fin*abs(math.sin(t*8)),narrow=.2,blink=bl(t),look=math.sin(t*2.2)*.9,curl=1,wave=t*9)]+o,cp,V3(0,6,1.75),t,62,.010*math.sin(t),7.9,.0018,[light((0,-3,4),.6,(1,.92,.80),9)],pr,sh=.05*math.exp(-max(0,t-ONE)*6)*(t>ONE))
# ---- F: four hearts, one card to come, nine still out there (32.0 to 37.75)
ME=[(13,'h'),(9,'h'),(6,'h'),(11,'c'),(4,'h'),(2,'s')]; NINE=[(1,'h'),(12,'h'),(11,'h'),(10,'h'),(8,'h'),(7,'h'),(5,'h'),(3,'h'),(2,'h')]
def slot(cp,tg,k,n,g,t): s_,f,u=basis(cp,tg); M=np.stack([s_,f,u],1); a=k-(n-1)/2; p=np.asarray(cp)+f*2.60+s_*(a*.222)+u*(-.30-.016*a*a); R=M@RX@rot('z',np.array(-.055*a)); q=solid(0,[p],(CW/2*.395,CH/2*.395,.006),R[None],(.01,.05,.06),.4); q[:,16]=.02; return np.concatenate([q,halo(p,R,.395,CYN,g,.022)])
def shotF(t):
    cp,tg=CV; up=[float(eo((t-32.1-.06*k)/.35)) for k in range(6)]; h4=ease(t,32.83,33.05); g=[(.25+1.1*h4*pulse(t)) if c[1]=='h' else .12 for c in ME]; tn=[(1,1,1) if c[1]=='h' else (1-.5*h4,)*3 for c in ME]; o=[row(cp,tg,ME,up,[0]*6,g,[RED if c[1]=='h' else GLD for c in ME],tint=tn,n=7),slot(cp,tg,6,7,(.4+1.5*ease(t,33.65,33.9))*pulse(t,11),t)]
    for k,c in enumerate(NINE):
        v=float(eo((t-34.92-.055*k)/.4)); 
        if v<=0: continue
        a=(k-4)*.315; R0=3.05; p=V3(math.sin(a)*R0*.86,4.6+.02*k,2.35+math.cos(a)*R0*.92+.05*math.sin(t*2.4+k)); p=lerp(V3(0,7,3),p,v); o.append(card1(p,RX@rot('z',np.array(-a*.75+4*(1-v))),c,.98*v,0,.7*pulse(t+k*.1),RED))
    return sc([trex(t,jaw=.15+.25*ease(t,36.8,37.1),narrow=.1,blink=bl(t),look=.6*math.sin(t*1.5),curl=.8,wave=t*4,z=-.55)]+o,cp,tg,t,62,.012*math.sin(t),8.6,.0022)
# ---- G: look at the other players: five of them are already gone (37.75 to 43.38)
OPP=[[(1,'h'),(6,'d'),(10,'h'),(13,'c')],[(9,'s'),(7,'h'),(3,'d'),(12,'h')],[(8,'c'),(5,'s'),(3,'h'),(11,'d')]]; _a=[c for r in OPP for c in r]; assert len(set(_a+ME))==18 and sum(c[1]=='h' for c in _a)==5
LZ=(3.50,1.98,.46); WHO=('leo','ray','max'); TX=42.45
def shotG(t):
    o=[]; pr=[]; z=ease(t,37.8,38.9); cp=lerp(V3(-1.8,-3.0,3.4),V3(.15*math.sin(t),-4.9,1.75),z); hn=0; dead=ease(t,TX,TX+.22); hi=ease(t,39.3,39.5)
    for r,rw in enumerate(OPP):
        zz=LZ[r]; o.append(slab((0,3.1,zz-.60),(2.55,.62,.13),20+r)); o.append(player(WHO[r],-1.78,3.0,.25,t+r,-1 if t>39.4 else 1,.6,.66) if True else Z0); o[-1]=shift(o[-1],(0,0,zz-.47))
        for k,c in enumerate(rw):
            p=V3(-.92+k*.80,2.72,zz+.05); h=c[1]=='h'; R=RX@rot('z',np.array(.03*math.sin(k*3+r))); v=float(eo((t-37.85-.03*(r*4+k))/.35)); p=p+V3(0,0,3*(1-v)); tn=1-.55*hi*(not h)
            if h: T0=39.42+.13*hn; hn+=1; a=ease(t,T0,T0+.14); p=p-V3(0,.22*a*(1-dead),0); s=1.06+.16*a*(1-dead*.6); col=(1-dead)*np.ones(3)+dead*np.array([.17,.155,.145]); o.append(card1(p,R,c,s,0,(1.5*pulse(t)*a*(1-dead)),RED,tuple(col))); pr.append(burst(p-V3(0,.1,0),t,TX,(.9,.75,.6),150,2.4,int(hn),.9,6,.020,.8))
            else: o.append(card1(p,R,c,1.0,0,0,tint=(tn,)*3))
    return sc([trex(t,x=.9,z=1.25,jaw=.2+.5*dead*abs(math.sin(t*8)),narrow=.35,blink=bl(t),look=-.8+.3*math.sin(t*3),yaw=-.1)]+o,cp,V3(0,6,1.62),t,60,.012*math.sin(t),7.6,.0022,[light((-.5,-2.5,4.5),.6,(1,.90,.76),40)],pr,sh=.05*math.exp(-max(0,t-TX)*7)*(t>TX))
# ---- H: 34 eggs are 34 unseen cards (43.38 to 47.85)
EG=[]; 
for r_,n_ in enumerate((5,6,6,6,6,5)):
    for k_ in range(n_): EG.append(((k_-(n_-1)/2)*.585,5.0-r_*.62,2.72-r_*.56))
EG=np.array(EG); assert len(EG)==34
gE=np.random.default_rng(8); HX=gE.permutation(34)[:9]; HD=HX[:5]; CR=44.36; EC=[gE.uniform(.8,1.15) for _ in range(34)]; ER=[eul(gE.uniform(-.18,.18),gE.uniform(-.2,.2),0) for _ in range(34)]
NEST=np.concatenate([rock((x,y+.15,z-.75),.50,int(40+k),(.11,.075,.050)) for k,(x,y,z) in enumerate(EG[::2])]+[fern((s*2.6,2.6+q,-1.7+.9*q),.8,7,int(60+q+s)) for s in(-1,1) for q in(0,1.3)])
def shotH(t):
    o=[NEST]; pr=[]; s=ease(t,43.4,47.8)
    for k,p in enumerate(EG):
        hot=k in HX; dd=k in HD; w=t-CR-.07*list(HD).index(k) if dd else -1; wob=.05*math.sin(t*6+k*2)*(1 if hot else .3); gl=.0
        if hot: gl=(1.5+.5*math.sin(t*6+k))*ease(t,43.45,43.7)
        if dd and w>0:
            for j in range(5): a=j*1.3+k; o.append(E_(p+V3(.16*math.cos(a),-.1+.12*math.sin(a),-.28+.02*j),(.17,.13,.05),(.34,.30,.25),.8,R=eul(a,j,.4))); 
            pr.append(burst(p,t,t-w,(2.4,.25,.12),70,3.0,k,.7,7,.022,1)); continue
        o.append(egg(p,.90,tuple(v*EC[k] for v in ((.95,.06,.05) if hot else (.62,.55,.42))),gl,ER[k]@rot('y',np.array(wob)))); 
        for j in range(5): v=ER[k]@rot('y',np.array(wob))@V3(.33*math.sin(j*2.1+k),-.24-.05*(j%2),.30*math.cos(j*1.7+k)*.9); o.append(E_(p+v*.88,(.045,.03,.05),(.22,.15,.09) if not hot else (.35,.01,.01),.6)) if j%2==0 else None
    dr=ease(t,44.36,44.6); return sc([trex(t,z=1.45,lean=.25*ease(t,46.4,46.9),jaw=.2+.3*abs(math.sin(t*9))*dr,narrow=.3,blink=bl(t),look=.4*math.sin(t*2),curl=.5,wave=t*3)]+o,lerp(V3(-.6,-3.4,2.3),V3(.3,-3.9,2.0),s),V3(0,6,1.55),t,60,.012*math.sin(t),7.2,.0025,[light((0,-2.5,4.2),.5,(1,.88,.70),42)],pr,sh=.06*math.exp(-max(0,t-CR)*5)*(t>CR))
# ---- I: the one who was reading (47.85 to the end)
DK=53.15
def shotI(t):
    if t>=DK:
        u=t-DK; op=float(eo((u-.18)/.40)); b_=sm(54.75,54.84,t)*(1-sm(54.9,55.04,t)); gr=ease(t,DK+.55,DK+1.05); K=rhead((0,0,0),t,1.15*op,max(1-op,b_),.10+.22*gr+.05*math.sin(t*5)*gr,.5*sm(54.0,54.6,t),.6,1,0,.02,.04,.05,teeth=.55*gr+1e-3,glass=1)
        return dict(prims=K,cam=cam(V3(0,-10.4+.12*u,.45),V3(0,0,.20),48),focus=9.0,aperture=.001,lights=[light((-7,6,8),1,(.15,.40,1),520),light((7,6,7),1,(1,.28,.06),520),light((0,-4,4),.7,(1,.7,.3),1.6)],env=env((.0015,.0012,.002),(.002,.001,.0008),(),.4),fog=None,parts=np.concatenate([motes_(t,90,(0,-3,.3),(3,2,4),.35)]),exposure=1.15,bloom=.6,vignette=.4)
    z=ease(t,50.75,51.75); gl=float(eo((t-51.55)/.45)); dn=ease(t,52.85,53.12); cp=lerp(V3(-.9+.5*(t-47.85)/3,-3.2,3.0),V3(0,-.5,3.25),z); tg=lerp(V3(0,6,.85),V3(0,8.0,3.05),z); o=[table_(4.4),CHP[:0]]
    for r,rw in enumerate(OPP):
        for k,c in enumerate(rw):
            n=r*4+k; h=c[1]=='h'; v=float(eo((t-47.9-.03*n)/.3)); p=V3((k-1.5)*.60,3.70+.30*r,-.14+.50*r+2*(1-v)); R=rot('x',np.array(1.25)); o.append(card1(p,R,c,.66,0,(1.3*pulse(t)*ease(t,48.35+.1*k,48.55+.1*k) if h else 0),RED,(1,1,1) if h else (.55,)*3))
    o.append(trex(t,lean=.55*(1-z)*ease(t,48.3,49.0)+.35*z,jaw=.10+.12*z,narrow=.25+.35*z,pitch=.34*(1-z)+.10*z,look=.8*math.sin(t*3.1)*(1-z),blink=bl(t) if t<50.5 else 0,glass=gl if t>51.55 else 0,curl=1.2,wave=t*3)); return sc(o,cp,tg,t,60,.015*math.sin(t),lerp(7.8,5.9,z),.003,[light((0,-1.2,4.5),.5,(1,.88,.68),11*(1-dn),shadow=True)],k=1-.95*dn)
TOTAL=56.5
SHOTS=[(0,5.2,shotA),(5.2,7.95,shotB),(7.95,10.65,shotB),(10.65,17.1,shotC),(17.1,23.75,shotD),(23.75,32.0,shotE),(32.0,37.75,shotF),(37.75,43.38,shotG),(43.38,47.85,shotH),(47.85,53.15,shotI),(53.15,TOTAL,shotI)]
SHOTS=[(round(a*30)/30,round(b*30)/30,f) for a,b,f in SHOTS]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotI
CP=Caps(HERE_Q+'/timing.json','monster meteor hit seven stud dinosaur no shared two one three four five nine down up last everybody best food crazy eight fifty six runs share hearts lucky extinct crashed twenty twelve answer only reading whole',{}); RD=(255,84,66); GN=(150,255,120); BL=(120,225,255)
def overlay(c,t):
    if t<DK+.02: shade(c,0,330,.55); shade(c,1920,1180,.62); text(c,'THE RIGGED GAME',540,80,fnt('Mono-Bold',28),(248,240,228),.8)
    CP.draw(c,t,col=dict(meteor=RD,hit=RD,extinct=RD,crashed=RD,hearts=RD,food=GN))
    B=lambda z: fnt('Inter-Black',z); M_=lambda z: fnt('Mono-Bold',z); CO=(250,240,226)
    def lab(a0,a1,s,y=212,z=110,col=GO,sub=None,g=.7):
        a=fade(t,a0,a1,.07,.06)
        if a>0:
            text(c,s,540,y,B(z),col,a,glow=g)
            if sub: text(c,sub,540,y+64,M_(42),CO,a)
    a=fade(t,-1,1.5,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,172,M_(50),GO,a,glow=.4)
    lab(1.95,3.6,'THE OLD KING',z=108); lab(3.75,4.5,'METEOR!',z=130,col=RD); lab(4.58,5.18,"TEXAS HOLD'EM",z=96,col=RD)
    a=fade(t,5.7,7.93,.08,.05)
    if a>0: text(c,'SEVEN',540,335,fnt('Playfair-Black',170),GO,a,glow=.8); text(c,'CARD STUD',540,478,fnt('Playfair-Black',140),GO,a,glow=.8)
    lab(8.05,8.66,'SHARED CARDS?',z=92,col=BL); lab(8.72,10.6,'NO SHARED CARDS',z=84,col=RD)
    lab(11.3,12.6,'2 FACE DOWN',z=104,col=BL); lab(12.7,13.6,'1 FACE UP',z=112); lab(13.7,15.1,'3 MORE FACE UP',z=92); lab(15.35,17.05,'LAST ONE DOWN',z=94,col=BL)
    lab(18.2,20.05,'4 OF 7 VISIBLE',z=98); lab(20.3,21.5,'BEST 5 PLAY',z=112); lab(22.1,23.7,'DINOSAUR FOOD',z=94,col=GN)
    lab(24.35,25.15,'8 PLAYERS',z=118); lab(25.25,27.55,'56 CARDS NEEDED',z=86); lab(27.65,29.1,'ONLY 52 IN THE DECK',z=74,col=RD); lab(30.65,31.95,'ALL SHARE 1',z=112)
    lab(32.8,33.6,'4 HEARTS',z=124,col=RD); lab(33.7,34.85,'1 CARD TO COME',z=92,col=BL); lab(34.95,37.7,'9 HEARTS LEFT',z=100)
    lab(39.4,42.1,'5 ARE ALREADY OUT',z=78,col=RD); lab(42.48,43.33,'EXTINCT',z=136,col=RD)
    lab(43.5,44.32,'CHANCE',z=130); lab(44.9,46.45,'26 IN 100',z=128); lab(46.6,47.82,'12 IN 100',z=128,col=RD)
    lab(48.9,50.7,'IT WAS RIGHT THERE',z=78)
    a=fade(t,DK+.7,99,.45)
    if a>0: text(c,'THE RIGGED GAME',540,1440+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1512,M_(38),(248,240,228),a); text(c,'Education only. Not gambling advice. 18+',540,1580,fnt('Inter-Bold',30),(204,196,186),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((MET,.85,6),(5.2,.12,12),(7.95,.1,12),(ST_,.18,12),(10.65,.1,12),(17.1,.06,12),(23.75,.1,12),(30.62,.2,10),(32.0,.1,12),(37.75,.1,12),(TX,.14,12),(43.38,.1,12),(CR,.18,10),(47.85,.1,12))))
def flashcol(t): return (190,222,255)
