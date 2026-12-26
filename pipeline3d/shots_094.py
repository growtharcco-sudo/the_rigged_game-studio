"""094: Weird Poker, Tic Tac Toe. A stone sphinx holds nine cards in its chest; only a straight line counts."""
from tomb import *
from itertools import combinations
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import shade
from shots_086 import ci,ease,sm
from shots_088 import burst,halo,GLD,RED,CYN
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','094_weird_poker_tic_tac_toe')
BD=[ci(12,'d'),ci(7,'c'),ci(2,'h'),ci(9,'s'),ci(8,'d'),ci(12,'c'),ci(4,'d'),ci(11,'h'),ci(13,'h')]; QQ=[(12,'s'),(12,'h')]
TB=(.02,.95,.80); GN=(.25,1,.25)
def sc(o,cp,tg,t,fov=70,roll=0,f_=12,ap=.0035,L=(),parts=(),k=1,sh=0,ex=1.15): cp=np.asarray(cp,float)+V3(math.sin(t*88),0,math.cos(t*73))*sh; return dict(prims=np.concatenate([x for x in o if x is not None and len(x)]),cam=cam(cp,tg,fov,roll=roll),focus=f_,aperture=ap,lights=tl(t,k)+list(L),env=tenv(k),floor=TFL,fog=TF,parts=np.concatenate([flames(t,k),motes_(t,k=k)]+[p for p in parts if len(p)]),exposure=ex,bloom=.5,vignette=.5,beam=.0006*k,beam_far=22)
def basis(cp,tg): f=np.asarray(tg,float)-np.asarray(cp,float); f/=np.linalg.norm(f); s=np.cross(f,(0,0,1)); s/=np.linalg.norm(s); return s,f,np.cross(s,f)
def hand2(cp,tg,ix,dz=-.51,sc_=.54,dist=2.75,sp=.40,g=(0,0),col=GLD,up=1,x0=0,fl=0):   # your cards, fixed to the camera
    s,f,u=basis(cp,tg); M=np.stack([s,f,u],1); o=[]
    for k,(r,q) in enumerate(ix):
        a=(k-(len(ix)-1)/2); p=np.asarray(cp)+f*(dist-.03*k)+s*(a*sp+x0)+u*(dz-1.3*(1-up)); R=M@rot('z',np.array(PI*fl))@RX@rot('z',np.array(-.09*a)); o.append(cards([p],R[None],[ci(r,q)],sc_,.010))
        if g[k]>.02: o.append(halo(p,R,sc_,col,2.0*g[k],.022))
    return np.concatenate(o)
def room(t,face=1.,skip=(),dim=0,lift=0,glow=1,blink=None,narrow=.35,look=0,jaw=0,moods=(0,0),pl=1,yaw=0):
    b=max(0,1-abs(((t*.23+.3)%1)-.5)*30) if blink is None else blink; o=[HALL,BODY,torches(),shead(HPOS,t,glow,b,narrow,look,yaw=yaw,jaw=jaw),grid(BD,face,lift,dim,skip)]
    if pl: o+=[player('leo',-2.55,3.0,PI/2-.25,t,moods[0]),player('max',2.55,3.0,-PI/2+.25,t+2,moods[1])]
    return o
SEATC=(V3(0,-5.05,1.5),V3(0,11,1.37))
CLOSE=lambda t,d=9.6,z=1.72: (V3(.35*math.sin(t*.5),GY-d,2.0+.12*math.sin(t*.7)),V3(0,GY,z))
def pulse(t,w=9): return .82+.18*math.sin(t*w)
# ---- A: two queens and two queens (0 to 4.7)
def shotA(t):
    q=float(eo(np.clip((t-.62)/.75,0,1),4)); cp=lerp(V3(.4,3.4,7.5),SEATC[0],q); tg=lerp(V3(0,10.2,6.95),SEATC[1],q); op=float(eo((t-.05)/.22)); g=[ease(t,.72,.95)*pulse(t)]*2; qb=ease(t,1.75,2.0); no=ease(t,3.42,3.52); o=room(t,blink=1-op,narrow=.35+.6*no,glow=1.0+.5*no,yaw=.10*math.sin((t-3.4)*13)*no*(1-ease(t,4.2,4.6)),moods=(0,1)); o.append(hand2(cp,tg,QQ,g=g,up=float(eo((t-.08)/.35)),col=GLD if t<3.42 else RED))
    if qb>.02: o+=[edge(k,GLD if t<3.42 else RED,(2.6+no)*qb*pulse(t)) for k in(0,5)]
    return sc(o,cp,tg,t,70,.02*math.sin(t),lerp(6,13,q),.003,[],[dustfall(V3(0,8.4,6.3),t,.06,160,1.6),dustfall(V3(0,8.4,6.2),t,3.45,240,2.0)],sh=.035*max(0,1-abs(t-3.6)*3.2))
# ---- B: title outside, then the deal (4.7 to 10.1)
def shotB(t):
    if t<6.34:
        s=(t-4.7)/1.64; a=lerp(-.62,-.22,s); cp=V3(33*math.sin(a),13-37*math.cos(a),lerp(1.4,3.4,s)); tg=V3(0,16,11.5); o=[dunes(),pyramid((12,66,FZ),46,cap=2.5),pyramid((-28,92,FZ),36),pyramid((44,120,FZ),40),outside(t,BD,1.5,-.12,(0,13,0),1.1)]; w=(t-5.2)/.5; ss=[]
        if 0<w<1.6: u=np.linspace(0,1,60)[:,None]; h=V3(-60,150,96)+V3(95,0,-34)*w; ss=[pts(h-V3(95,0,-34)*u*.30,.30,np.array([2,2.3,3])*(1-u)**2*max(0,1-abs(w-.6)))]
        return dict(prims=np.concatenate(o),cam=cam(cp,tg,60,roll=.03-.04*s),focus=40,aperture=.0005,lights=dlx(),env=nenv(),floor=NFL,fog=NF,parts=np.concatenate([stars(t)]+ss),exposure=1.3,bloom=.55,vignette=.5)
    cp,tg=SEATC; cp=lerp(cp,V3(0,-2.8,1.7),ease(t,7.2,9.6)); o=room(t,skip=range(9)); o.append(hand2(cp,tg,QQ,up=float(eo((t-6.40)/.35)),g=[(1-ease(t,7.1,7.5))*.9]*2)); pr=[]
    for k in range(9):
        t0=7.42+.215*k; v=np.clip((t-t0)/.34,0,1); 
        if v<=0: continue
        e=float(ei(v,1.7)); side=(-1,0,1)[k%3] or (1 if k%2 else -1); p=lerp(cell(k)+V3(side*7,-5.5,3.5-1.2*(k//3)),cell(k),e); R=rot('y',np.array(side*(1-e)*5))@rot('z',np.array((1-e)*4))@RX; o.append(cards([p],R[None],[BD[k]],GS,.05)); pr.append(dustfall(cell(k)-V3(0,0,.6),t,t0+.33,50,.5,k)); pr.append(burst(cell(k)-V3(0,.3,0),t,t0+.33,(1.6,.9,.3),50,2.2,k,.5,3,.016,1))
    return sc(o,cp,tg,t,70,.015*math.sin(t),12.5,.003,[],pr,sh=.012*(7.6<t<9.6))
# ---- C: one straight line (10.1 to 16.3); D: two queens that never share a line (16.3 to 20.15)
def cl(l,on): return [edge(k,l,2.4*on) for k in range(9)]
def shotC(t):
    cp,tg=CLOSE(t,10.6,.85); n=[0]*9; o=[]; yo=ease(t,11.15,11.4)*(1-.65*ease(t,12.1,12.4)); S=[(LINES[1],13.98,14.44,GLD),(LINES[4],14.46,14.95,TB),(LINES[6],14.97,16.4,(1,.30,.10)),]; act=None
    if 12.15<t<13.95: q=(t-12.15)/.60; act=(LINES[2] if q<1 else LINES[3] if q<2 else LINES[7]); act=(act,12.15+.60*min(2,int(q)),99,GLD)
    for s in S:
        if s[1]<=t<s[2]: act=s
    dm=0
    if act: l,a0,_,c=act; k=float(eo((t-a0)/.24)); dm=np.array([0 if j in l else .62 for j in range(9)])*ease(t,12.15,12.35); o+=[beam(l,k,c)]+[edge(j,c,2.6*k) for j in l]
    r=room(t,dim=dm,lift=np.array([.16 if act and j in act[0] else 0 for j in range(9)]),pl=0); return sc(r+o+[hand2(cp,tg,QQ,-.525,.40,2.75,.31,[yo]*2)],cp,tg,t,62,.015*math.sin(t*.8),10.4,.003)
def shotD(t):
    cp,tg=CLOSE(t,9.6,1.6); o=[]; one=ease(t,18.6,18.9); g=pulse(t); A=[LINES[0],LINES[3],LINES[6]]; B=[LINES[1],LINES[5]]; dm=np.array([0,.6,.6,.6,.6,.0+.78*one,.6,.6,.6]); fo=1-ease(t,18.4,18.6)
    for i,l in enumerate(A): o.append(beam(l,float(eo((t-17.2-.14*i)/.22)),(1,.42,.05),r=.055 if fo>.5 else .0001,em=4)) if fo>.02 else None
    for i,l in enumerate(B): o.append(beam(l,float(eo((t-17.7-.14*i)/.22)),TB,r=.055 if fo>.5 else .0001,em=4)) if fo>.02 else None
    o+=[edge(0,GLD,(2.6+.8*one)*ease(t,16.7,16.9)*g),edge(5,TB if t<18.6 else RED,2.6*ease(t,16.95,17.15)*(1-.75*one)*g)]; return sc(room(t,dim=dm,lift=np.array([.25,0,0,0,0,.25*(1-one),0,0,0]),pl=0)+o,cp,tg,t,58,-.015*math.sin(t*.8),9.4,.003)
# ---- E: 84 ways, 8 count (20.15 to 24.6)
TR=list(combinations(range(9),3)); LS=set(LINES); 
def shotE(t):
    ap=20.45; kill=23.05; o=[]; idx=0; ps=[]; cols=[]; ems=[]; hs=[]; Rs=[]; pr=[]; order=np.random.default_rng(6).permutation(84); good=0
    for n,q in enumerate(order):
        tr=TR[q]; c,r=n%12,n//12; ok=tr in LS; v=float(eo((t-ap-.011*n)/.30)); 
        if v<=0: good+=ok; continue
        p=V3((c-5.5)*.575,9.2,4.75-r*.80); s=.232; R=np.eye(3); fade_=1.
        if ok:
            m=ease(t,kill+.12,kill+.75); gx,gz=good%4,good//4; p=lerp(p,V3((gx-1.5)*1.56,8.2,3.55-gz*2.0),m)+V3(0,-1.4*math.sin(PI*m),0); s=lerp(.232,.66,m); good+=1
        else:
            w=max(0,t-kill-.35*(n%7)/7); p=p+V3(.5*math.sin(n)*w,-1.0*w,-5.5*w*w); R=eul(w*3*math.sin(n*2.),w*2*math.cos(n),w*2*math.sin(n)); fade_=1-.85*min(1,w*5)
            if p[2]<-2.6: continue
        p=p+V3(0,0,1.2*(1-v)); ps.append(p); Rs.append(R); hs.append((s*1.10,.06,s*1.25)); cols.append(ST2); ems.append(0)
        for k in range(9): d=R@V3((k%3-1)*.66*s,-.09,(1-k//3)*.76*s); lit=k in tr; ps.append(p+d); Rs.append(R); hs.append((.27*s,.03,.32*s)); cols.append(((1,.60,.12) if ok or t<kill else (.9,.10,.04)) if lit else (.10,.075,.05)); ems.append((1.7+(.9 if ok and t>kill else 0))*fade_*v if lit else 0)
    if ps: a=solid(0,np.array(ps),1,np.array(Rs),(1,1,1),.55); a[:,13:16]=np.array(hs); a[:,27:30]=np.array(cols); a[:,32]=np.array(ems); a[:,16]=.02; o.append(a)
    o+=[HALL,torches(),B_x((0,12,3),(5.6,.5,6),ST2,.9)]; cp=V3(.3*math.sin(t*.6),-1.6,2.2); return sc(o,cp,V3(0,9,1.55),t,62,0,10.6,.002,[light((0,1.0,6.5),.8,(1,.78,.5),150)],[dustfall(V3(0,9,4),t,kill,400,4)],sh=.03*max(0,1-abs(t-kill-.1)*4))
# ---- F: nine in ten (24.6 to 26.75), and out of reach (26.75 to 29.55)
PYD=[52,74,60,86,66,56,80,62,90,54]; PY=[((k-4.5)/4.5*.80*.325*(PYD[k]+9),PYD[k]) for k in range(10)]
def shotF(t):
    if t<26.7:
        o=[dunes(FZ,16)]; L=[]; pr=[stars(t)]
        for k,(x,y) in enumerate(PY):
            r=ease(t,25.05+.12*k,25.17+.12*k) if k<9 else 0; o.append(pyramid((x,y,FZ),7.6,11,cap=1.2+3*r,capcol=(1,.6,.14) if r<.3 else (1,.05,.02)))
            if r>.02: h=np.linspace(0,1,34)[:,None]; o.append(solid(2,[[x,y,FZ+4.95+70*r]],(.0022*y,.0022*y,70*r),color=(1,.06,.02),emis=2.6*r))
        s=(t-24.6)/2.1; cp=V3(-1+2*s,-9+3*s,9+2*s); return dict(prims=np.concatenate(o),cam=cam(cp,V3(0,60,7+1.0*s),60),focus=45,aperture=.0004,lights=dlx(),env=nenv(),floor=NFL,fog=NF,parts=np.concatenate(pr),exposure=1.3,bloom=.55,vignette=.5)
    cp,tg=CLOSE(t,9.6,1.6); g=pulse(t); bar=float(ei(np.clip((t-28.12)/.30,0,1),2)); o=[edge(0,GLD,2.8*g),edge(5,GLD,2.8*g)]; pr=[burst(V3(0,GY-.6,-.3),t,28.42,(1.6,1,.4),260,4,3,.8,4,.02,.8),dustfall(V3(0,GY-.6,5),t,28.42,240,2.4)]
    if t>28.1:
        for k in range(6): x=(k-2.5)*.66; o.append(C_((x,GY-.62,2.25+7.5*(1-bar)),(.075,.075,2.75),(.09,.065,.04),.35,1))
        for z in(-.2,4.7): o.append(B_x((0,GY-.62,z+7.5*(1-bar)),(2.1,.09,.10),(.11,.08,.045),.35,1))
    fly=ease(t,27.2,27.8)-ease(t,28.2,28.5); return sc(room(t,dim=np.array([0,.7,.7,.7,.7,0,.7,.7,.7]),lift=np.array([.35,0,0,0,0,.35,0,0,0])*fly,pl=0)+o,cp,tg,t,58,.01*math.sin(t),9.2,.003,[],pr,sh=.04*max(0,1-abs(t-28.5)*4))
# ---- G: the middle card goes wild (29.55 to 36.75)
def shotG(t):
    z=ease(t,30.9,32.2); d=lerp(9.8,7.2,z) if t<33.1 else lerp(9.6,10.4,ease(t,33.1,34.8)); cp,tg=CLOSE(t,d,lerp(1.6,1.85,z) if t<33.1 else 1.2); wd=ease(t,32.52,32.75); sp=float(eo((t-32.40)/.75)); g=pulse(t,11); fq=ease(t,35.30,35.6); ln=LINES[6]; dm=np.full(9,.55*ease(t,31.2,31.8)*(1-0*fq)); dm[4]=0
    if t>35: dm=np.array([0 if k in ln else .66 for k in range(9)])
    o=room(t,skip=(4,),dim=dm,pl=0,glow=1+.5*wd,narrow=.2); R=rot('z',np.array(2*PI*sp*2*(sp<1)))@RX; p=cell(4)-V3(0,.55*math.sin(PI*min(1,sp))+.22*wd,0); c=cards([p],R[None],[BD[4]],GS*(1+.04*wd),.05); c[:,27:30]=np.array([1,1,1])*(1-wd)+np.array([.95,.60,.16])*wd; o.append(c); o.append(halo(p,R,GS*(1+.04*wd),GLD,2.8*wd*g+.01,.07))
    pr=[burst(cell(4)-V3(0,.5,0),t,32.55,(3,1.8,.5),520,5.5,2,1.0,2.5,.022,1),burst(cell(4)-V3(0,.5,0),t,35.5,(3,1.8,.5),400,5,5,.9,2.5,.022,1)]
    if t>33.05:   # other eights drift past, all wild
        for k,s in enumerate('shc'): v=ease(t,33.35+.12*k,33.75+.12*k)-ease(t,35.0,35.25); q=cp+basis(cp,tg)[1]*4.6+basis(cp,tg)[0]*((k-1)*1.02)+V3(0,0,-2.02-2.0*(1-v)+.04*math.sin(t*3+k)); a,Rk=bigc_(q,ci(8,s),.92); a[:,27:30]=(.95,.60,.16); o+=[a,halo(q,Rk,.92,GLD,1.9*v*g+.01,.035)] if v>.02 else []
    if t>35.0: k=float(eo((t-35.42)/.25)); o+=[beam(ln,k)]+[edge(0,GLD,2.8*fq)]+[hand2(cp,tg,QQ,-.525,.40,2.75,.31,[fq*g]*2,up=ease(t,35.05,35.3))]
    return sc(o,cp,tg,t,62 if t>=33.1 else 58,.012*math.sin(t),d-.3,.003,[light((0,GY-2.2,2.4),.4,(1,.72,.25),26*wd+.01,shadow=False)],pr,sh=.03*max(0,1-abs(t-32.65)*4))
def bigc_(p,ix,s,yaw=0,ang=0,flip=0): R=rot('z',np.array(float(yaw+PI*flip)))@RX@rot('z',np.array(float(ang))); return cards([p],R[None],[ix],s,.012),R
# ---- H: wild for everybody (36.75 to 42.2)
def shotH(t):
    s=ease(t,36.75,41.5); cp=lerp(V3(-1.5,-2.6,2.0),V3(-.9,-2.1,1.9),s); tg=V3(1.15,7,1.45); fl=1-ease(t,39.05,39.4); e=ease(t,39.7,39.95); kk=ease(t,41.0,41.25); g=pulse(t,11); hp=1 if t>38.6 else 0; o=room(t,dim=np.array([0 if k in LINES[6] else .6*kk for k in range(9)]),pl=0,narrow=.6); o+=[player('max',1.35,3.2,-.42,t,hp,-.4,1.05),player('leo',-1.75,5.0,.5,t,-1 if t>41 else 0,.5,.95)]; c=grid(BD)[4:5]; o.append(edge(4,GLD,2.6*g))
    for k,(r,q) in enumerate(((13,'c'),(8,'c'))):
        p=V3(.12+.66*k,1.55-.05*k,1.06+.03*math.sin(t*2+k)); a,R=bigc_(p,ci(r,q),.82,.10,-.07*(k-.5),fl); w=e*(k==1); a[:,27:30]=np.array([1,1,1])*(1-w)+np.array([.95,.60,.16])*w; o.append(a); h=w if k else kk
        if h>.02: o.append(halo(p,R,.82,GLD,2.4*h*g,.035))
    if kk>.02: o+=[beam(LINES[6],float(eo((t-41.0)/.25))),edge(8,GLD,2.8*kk)]
    return sc(o,cp,tg,t,60,.02*math.sin(t*.9),5.6,.006,[light((-1.2,-1.0,3.2),.4,(1,.80,.55),34),light((1.2,0,1.6),.3,(1,.70,.25),7*e+.01,shadow=False)],[burst(V3(1.5,1.5,.7),t,39.75,(3,1.8,.5),260,3.4,2,.8,3,.014,1),burst(V3(1.0,1.5,1.0),t,41.05,(3,1.8,.5),420,4.6,3,.9,3,.014,1)])
# ---- I: 56 in 100 (42.2 to 46.5)
gi=np.random.default_rng(56); HOT=np.zeros(100,bool); HOT[gi.permutation(100)[:56]]=True; IX=(np.arange(100)%10-4.5)*.62; IY=(np.arange(100)//10)*.86+1.6; IT=43.72+(9-np.arange(100)//10)*.05+gi.uniform(0,.7,100)
def shotI(t):
    lit=np.clip((t-IT)/.14,0,1)*HOT; o=[HALL,torches(.6),C_(np.stack([IX,IY,np.full(100,FZ+.16)],1),(.22,.22,.16),ST,.7)]; a=C_(np.stack([IX,IY,np.full(100,FZ+.33)],1),(.23,.23,.025),GO_,.35,1); o.append(a); b=E_(np.stack([IX,IY,np.full(100,FZ+.36)],1),(.15,.15,.04),(1,.5,.1),.5); b[:,27:30]=np.where(HOT[:,None],np.array([1,.55,.10]),np.array([.05,.035,.02])); b[:,32]=4.0*lit; o.append(b)
    n=26; g=np.random.default_rng(9); k_=np.repeat(np.where(lit>0)[0],n); 
    pr=[]
    if len(k_): m=len(k_); u=(g.uniform(0,1,m)+t*g.uniform(1.1,1.9,m))%1; q=np.stack([IX[k_]+g.normal(0,.055,m)*(1-u)+.04*u*np.sin(t*8+k_),IY[k_]+g.normal(0,.05,m)*(1-u),FZ+.36+.62*u*lit[k_]],1); pr=[pts(q,.034,np.stack([3.2*(1-u*.4),1.4*(1-u)**1.2,.25*(1-u)**3],1)*((1-u)*lit[k_])[:,None]*.6)]
    s=eio((t-42.2)/4.3); cp=lerp(V3(-1.0,-4.9,5.9),V3(.7,-4.3,6.7),s); return sc(o,cp,V3(0,5.0,-1.2),t,63,.02*math.sin(t*.7),10,.0015,[light((0,4,3.5),2,(1,.55,.2),70*lit.mean()+.01,shadow=False)],pr,k=.62)
# ---- J: the perfect line, and everybody else's (46.5 to the end)
DK=50.05; LC=[(1,.62,.14),(.02,.95,.80),(1,.10,.05),(.35,1,.25),(1,.25,.75),(.25,.45,1),(1,.62,.14),(.75,.35,1)]
def shotJ(t):
    if t>=DK:
        op=float(eo((t-50.28)/.40)); bl=sm(52.05,52.14,t)*(1-sm(52.2,52.34,t)); K=shead((0,0,0),t,1.25*max(.0,op),max(1-op,bl),.75,dark=.16,jaw=0); cp=V3(0,-9.2+.25*(t-DK)/3,-.55); return dict(prims=K,cam=cam(cp,V3(0,0,-.85),45),focus=8.2,aperture=.001,lights=[light((-6,3,5),1,(1,.55,.18),46),light((6,3.5,4),1,(.35,.55,1),34),light((0,-3,-4.5),.7,(1,.55,.12),2.6)],env=tenv(.06),fog=None,parts=motes_(t,120,(0,-3,-.5),(3,2,4),.5),exposure=1.15,bloom=.6,vignette=.4)
    cp0,tg0=CLOSE(t,9.6,1.6); q=ease(t,48.2,49.7); cp=lerp(cp0,V3(0,-4.4,1.7),q); tg=lerp(tg0,V3(0,10,2.6),q); o=[beam(LINES[6],float(eo((t-47.72)/.30)),GLD,.16,.06,5)]; dm=np.array([0 if k in LINES[6] else .55*ease(t,47.6,47.8)*(1-ease(t,48.6,48.8)) for k in range(9)]); n=0
    for i,l in enumerate(LINES):
        if i==6: continue
        o.append(beam(l,float(eo((t-48.62-.10*n)/.20)),LC[i],.18+.02*n,.055,5)); n+=1
    sk=ease(t,48.9,49.9); return sc(room(t,dim=dm,pl=1 if t>48.5 else 0,moods=(1,1),glow=1+1.2*sk,narrow=.35+.5*sk,jaw=sk)+o,cp,tg,t,lerp(58,64,q),0,lerp(9.3,13.5,q),.003,[light((0,GY-2,2.4),.6,(1,.75,.4),40*sk+.01,shadow=False)],[dustfall(V3(0,8,6),t,49.0,420,3),dustfall(V3(0,4,8),t,49.3,420,3)],sh=.05*sk)
TOTAL=53.3
SHOTS=[(0,4.7,shotA),(4.7,6.34,shotB),(6.34,10.1,shotB),(10.1,16.3,shotC),(16.3,20.15,shotD),(20.15,24.6,shotE),(24.6,26.7,shotF),(26.7,29.55,shotF),(29.55,33.1,shotG),(33.1,36.75,shotG),(36.75,42.2,shotH),(42.2,46.5,shotI),(46.5,TOTAL,shotJ)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotJ
CP=Caps(HERE_Q+'/timing.json','two queens four tic tac toe poker nine three straight line across down corner one eighty eight count times ten better cannot touch crazy middle wild matches kings everybody half perfect',{}); RD=(255,84,66); TL=(70,235,205)
def overlay(c,t):
    if t<DK+.02: shade(c,0,330,.50); shade(c,1920,1180,.62); text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(240,228,208),.75)
    CP.draw(c,t,col=dict(cannot=RD,touch=RD))
    B=lambda z: fnt('Inter-Black',z); M_=lambda z: fnt('Mono-Bold',z); CO=(242,232,214)
    def lab(a0,a1,s,y=258,z=110,col=GO,sub=None,g=.7):
        a=fade(t,a0,a1,.07,.06)
        if a>0:
            text(c,s,540,y,B(z),col,a,glow=g)
            if sub: text(c,sub,540,y+72,M_(44),CO,a)
    a=fade(t,-1,2.9,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,212,M_(50),GO,a,glow=.4)
    lab(3.0,3.42,'4 QUEENS?',z=122); lab(3.42,4.68,'NOT 4 QUEENS',z=104,col=RD)
    a=fade(t,5.24,6.33,.08,.06)
    if a>0: text(c,'TIC TAC TOE',540,370,fnt('Playfair-Black',152),GO,a,glow=.8); text(c,'POKER',540,520,fnt('Playfair-Black',152),GO,a,glow=.8)
    lab(6.6,7.4,'2 CARDS',z=124); lab(8.95,10.08,'3 x 3',z=140)
    lab(11.2,12.1,'BOTH CARDS',z=108); lab(12.15,13.96,'+ 3 IN A LINE',z=108); lab(13.98,14.44,'ACROSS',z=124); lab(14.46,14.95,'DOWN',z=124,col=TL); lab(14.97,16.28,'CORNER TO CORNER',z=86,col=(255,140,70))
    lab(17.55,18.55,'NO SHARED LINE',z=100); lab(18.6,20.1,'ONLY 1 QUEEN',z=112,col=RD)
    lab(20.75,23.02,'84 WAYS',z=136); lab(23.05,24.58,'ONLY 8 COUNT',z=112)
    lab(25.4,26.68,'9 IN 10',z=150,col=RD); lab(26.75,28.38,'A BETTER HAND',z=100); lab(28.42,29.5,'OUT OF REACH',z=106,col=RD)
    lab(32.55,33.55,'WILD',z=160); lab(33.6,35.0,'EVERY 8 IS WILD',z=94); lab(35.55,36.72,'4 QUEENS!',z=132)
    lab(37.45,38.7,'WILD FOR ALL',z=112,col=RD); lab(39.7,40.95,'8 = WILD',z=128); lab(41.05,42.15,'4 KINGS',z=140,col=RD)
    lab(43.8,46.45,'56 IN 100',z=140,sub='FOUR OF A KIND OR BETTER'); lab(47.72,48.58,'YOUR LINE',z=124); lab(48.62,50.0,"EVERYBODY'S LINE",z=88,col=RD)
    a=fade(t,50.7,99,.45)
    if a>0: text(c,'THE RIGGED GAME',540,1296+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1368,M_(38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1436,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((3.42,.18,10),(4.7,.2,12),(6.34,.15,12),(10.1,.12,12),(16.3,.12,12),(20.15,.12,12),(23.05,.22,9),(24.6,.12,12),(26.7,.12,12),(32.55,.38,7),(35.5,.25,9),(36.75,.12,12),(41.05,.25,9),(42.2,.12,12),(48.62,.2,9))))
def flashcol(t): return (170,220,255)
