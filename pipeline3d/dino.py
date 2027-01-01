"""The age of dinosaurs at night: a volcano, a giant fern jungle, pterodactyls, eggs, a falling meteor and a T-Rex king with tiny arms."""
from snow import *
from dragon import _tube
CZ=-1.75; SKN=(.050,.200,.105); SK2=(.030,.105,.070); BEL=(.62,.50,.28); STR=(.46,.105,.020); TTH=(.90,.84,.66); AMB=(1,.50,.03); ROK=(.085,.070,.068); LAV=(1,.20,.02); LEF=(.030,.170,.050)
DFL=np.array([1,.030,.050,.036,.55,.10,CZ,1.0,0,0,0,0],np.float32); DFG=(.0125,(.060,.075,.120),(.120,.050,.028))
def denv(k=1,h=0): return env((.018*k+.3*h,.028*k+.12*h,.065*k+.05*h),(.10*k+.3*h,.040*k+.1*h,.020*k),[((-.5,-.8,.55),24,(1.0*k,1.1*k,1.3*k),.2),((0,1,.25),26,(2.6*k,.75*k,.16*k),.2),((1,-.2,.4),20,(.25*k,.7*k,1.3*k),.2)],.5)
def dl_(t=0,k=1,key=1,lava=1):
    f=1+.12*math.sin(t*9)+.08*math.sin(t*23); return [light((-4.2,-5.0,6.4),.7,(1,.90,.74),100*k*key),light((-9,7,9),1,(.28,.50,1),420*k),light((8.5,8,4.5),1,(1,.34,.08),460*k*lava*f),light((0,20,13),1.6,(1,.32,.07),2600*k*lava*f),light((5,-5,1),.8,(1,.52,.24),22*k*key)]
# ---- land
gd=np.random.default_rng(77)
def volcano(p=(5.5,62,CZ),s=1):
    o=[]; n=72; gv=np.random.default_rng(6)
    for k in range(n): u=k/(n-1); r=24*(1-u)**1.35+4.2; o.append(C_((gv.uniform(-.12,.12),gv.uniform(-.12,.12),u*25),(r,r,.22),tuple(v*(.72+.10*math.sin(k*.7)) for v in ROK),.95))
    o.append(C_((0,0,25.5),(4.0,4.0,.5),LAV,.5,0,5)); 
    for a,w,l,q in((-1.75,.75,1,0),(-1.25,.55,.72,2),(-2.15,.50,.60,4),(-1.5,.36,.9,7)):
        u=np.linspace(0,l,30); r=24*(1-u*1.0)**1.0; zz=25.8*(1-u); rr=24*(1-(1-u))**1.35+4.45; aa=a+.14*np.sin(u*9+q)+.05*np.sin(u*25+q); P=np.stack([np.cos(aa)*rr,np.sin(aa)*rr,zz],1); o.append(_tube(P,w*(1-.5*u/l),LAV,.5,0,3.2))
    return shift(scale(np.concatenate(o),s),p)
def fern(p,s=1,n=7,seed=0,col=LEF,lean=0,st=1):
    g=np.random.default_rng(seed); o=[]; p=np.asarray(p,float)
    for k in range(n):
        a=k*2*PI/n+g.uniform(-.3,.3); L=s*g.uniform(.8,1.2); u=np.linspace(0,1,9); d=V3(math.cos(a),math.sin(a),0); P=p+d*(L*1.25*u)[:,None]+np.stack([0*u+lean*u*s,0*u,L*(1.5*u-1.25*u**2.2)],1); o.append(_tube(P,.030*s*(1-.7*u),tuple(v*.6 for v in col),.7)); f=np.gradient(P,axis=0); f/=np.linalg.norm(f,axis=1)[:,None]
        for q in range(1,9,st):
            sd=np.cross(f[q],V3(0,0,1)); sd/=np.linalg.norm(sd)+1e-6; l=.34*s*math.sin(PI*(q/9)**.75)+.05*s
            for z in(-1,1): e=sd*z+f[q]*.35-V3(0,0,.25); e/=np.linalg.norm(e); b=np.cross(e,V3(0,0,1)); b/=np.linalg.norm(b); o.append(E_(P[q]+e*l*.9,(l,.085*s*(1.7 if st>1 else 1),.016*s),tuple(v*(.75+.5*g.uniform()) for v in col),.6,R=np.stack([e,b,np.cross(e,b)],1)))
    return np.concatenate(o)
def treefern(p,h=6,s=1.6,seed=0,lean=.4): p=np.asarray(p,float); u=np.linspace(0,1,12); P=p+np.stack([lean*u**2,0*u,h*u],1); a=_tube(P,.24*s*(1-.45*u)*.7,(.075,.045,.028),.9); return np.concatenate([a,fern(P[-1],s,8,seed,tuple(v*.8 for v in LEF),0,2)])
def rock(p,s,seed=0,col=ROK): g=np.random.default_rng(seed); return np.concatenate([B_x(np.asarray(p)+g.uniform(-.35,.35,3)*s,np.array([.62,.55,.45])*s*g.uniform(.6,1),tuple(v*g.uniform(.8,1.3) for v in col),.9,R=eul(*g.uniform(-.5,.5,3)),r=.14*s) for _ in range(4)])
def ribs(p,s=1,n=6):   # an old giant skeleton arching out of the ground
    o=[]; p=np.asarray(p,float)
    for k in range(n):
        for z in(-1,1): u=np.linspace(0,1,14); h=s*(1-.06*(k-2)**2); P=p+np.stack([z*(1.9*np.sin(u*PI*.92)**.8)*h,0*u+k*.95*s,3.3*h*u],1); o.append(_tube(P,.13*s*(1-.45*u),(.66,.58,.42),.65))
    return np.concatenate(o)
LAND=np.concatenate([volcano(),treefern((-8.0,17,CZ),9,2.3,1,.8),treefern((8.4,15,CZ),8,2.1,2,-.9),treefern((-5.4,24,CZ),11,2.6,3,.5),treefern((11,25,CZ),12,2.7,4,-.6),treefern((-12,27,CZ),12,2.8,11,1),fern((-4.3,5.6,CZ),1.55,8,5),fern((4.4,5.2,CZ),1.5,8,6),fern((-5.6,9.5,CZ),2.1,8,7),fern((5.8,10,CZ),2.2,8,8),fern((-3.2,2.2,CZ),.9,7,9),fern((3.3,2.4,CZ),.95,7,10),rock((-3.6,8.2,CZ+.2),1.3,1),rock((3.9,7.7,CZ+.2),1.2,2),rock((-5.0,3.9,CZ+.1),.9,3),rock((5.0,3.6,CZ+.1),1.0,4),rock((6.8,12.5,CZ+.5),2.0,5),rock((-7.4,13,CZ+.5),2.2,6)])
RIBS=ribs((-7.5,15,CZ),1.5)
def fire_(t,k=1,n=420,p=(5.5,62,24)):   # the volcano throws sparks
    g=np.random.default_rng(5); u=(g.uniform(0,1,n)+t*.33)%1; a=g.uniform(0,2*PI,n); v=g.uniform(1,9,n); T_=u*3; q=np.asarray(p)+np.stack([np.cos(a)*v*T_*.55,np.sin(a)*v*T_*.3,g.uniform(8,17,n)*T_-5.2*T_*T_],1); return pts(q,.20,np.array([5,1.4,.18])*(k*(1-u)**1.4*g.uniform(.3,1,n))[:,None])
def embers(t,n=110,k=1): g=np.random.default_rng(8); b=g.uniform(-1,1,(n,3)); z=(b[:,2]*.5+.5+t*.07*(1+b[:,0]*.4))%1; return pts(np.stack([b[:,0]*5+.5*np.sin(t*.9+b[:,1]*9),2.5+b[:,1]*5.5,CZ+z*8],1),.020,np.array([2.6,.95,.20])*(k*np.sin(z*PI)*(.5+.5*np.sin(t*4+b[:,0]*30)))[:,None])
def ptero(p,t,s=1,yaw=0,col=(.11,.085,.10),ph=0):
    f=.55*math.sin(t*5.2+ph); o=[E_((0,0,0),(.20,.55,.17),col,.7),limb((0,-.45,.05),(0,-.85,.16),.12,.09,col,.7,0,5),E_((0,-.95,.18),(.11,.20,.11),col,.7),limb((0,-1.05,.16),(0,-1.65,.05),.07,.015,(.55,.36,.14),.5,0,8),limb((0,-.9,.26),(0,-.42,.55),.07,.02,(.62,.16,.05),.5,0,6)]+[E_((q*.085,-1.03,.22),(.028,.03,.028),AMB,.3,0,3) for q in(-1,1)]
    for q in(-1,1):
        a=V3(q*.15,-.1,.04); b=a+V3(q*1.05*math.cos(f),-.22,1.05*math.sin(f)); g2=f*.5-.28; c=b+V3(q*1.45*math.cos(g2),.50,1.45*math.sin(g2)); o+=[limb(a,b,.065,.05,col,.7,0,9),limb(b,c,.045,.015,col,.7,0,11)]
        for A,B,w in((a,b,.40),(b,c,.34)): d=B-A; L=np.linalg.norm(d); e=d/L; y=V3(0,1,0)-e*e[1]; y/=np.linalg.norm(y); o.append(E_((A+B)/2+y*w*.62,(L*.58,w,.014),tuple(v*1.5 for v in col),.8,R=np.stack([e,y,np.cross(e,y)],1)))
    return shift(turn(scale(np.concatenate(o),s),rot('z',np.array(float(yaw)))),p)
def meteor(p,s,t,d=(.55,-.1,.8)):   # burning rock plus its tail of fire
    p=np.asarray(p,float); d=np.asarray(d,float)/np.linalg.norm(d); g=np.random.default_rng(3); o=[E_(p,(s,s,s),(.10,.04,.02),.9,0,.25)]
    for k in range(26): v=g.normal(0,1,3); v/=np.linalg.norm(v); o.append(E_(p+v*s*.78,np.array([.40,.34,.30])*s*g.uniform(.6,1),(.12,.05,.03) if k%3 else LAV,.9,0,0 if k%3 else 4.5))
    n=900; u=g.uniform(0,1,n); q=p+d*(u**.8*s*13)[:,None]+g.normal(0,1,(n,3))*(s*(.75-.45*u))[:,None]+.3*s*np.sin(t*30+u*40)[:,None]*g.normal(0,1,(n,3))*.4; return np.concatenate(o),pts(q,.30*s,np.array([3.6,1.15,.20])*((1-u)**1.7*g.uniform(.3,1,n))[:,None])
def egg(p,s=1,col=(.70,.62,.46),em=0,R=None): return E_(p,(.34*s,.34*s,.45*s),col,.45,0,em,.3,R=R)
# ---- the king
def rhead(pos,t=0,glow=1,blink=0,jaw=.2,look=0,narrow=.35,size=1,yaw=0,pitch=0,roll=0,dark=1,crown=1,glass=0,teeth=0,eye=AMB):
    """T-Rex head, faces -y. glass: reading glasses 0..1 (1 = on the nose). teeth: makes the teeth glow"""
    D=lambda c: tuple(v*dark for v in c); S,S2,BK=D(SKN),D(SK2),(.010,.008,.006); o=[E_((0,.45,.42),(1.06,1.10,.92),S,.55,0,0,.25),E_((0,-.35,.22),(.90,1.05,.62),S,.55,0,0,.25),E_((0,-1.12,.10),(.74,.98,.47),S,.5,0,0,.3),E_((0,-1.72,.06),(.60,.52,.42),S,.5,0,0,.3),E_((0,-.95,.44),(.34,1.10,.26),S2,.6)]
    for s in(-1,1):
        o+=[E_((s*.24,-2.14,.20),(.105,.075,.065),BK,.5,R=rot('y',np.array(s*.5))),E_((s*.25,-2.06,.28),(.16,.16,.09),S2,.6),E_((s*.88,.35,.02),(.36,.72,.58),S,.6),E_((s*.60,-.32,.86),(.33,.42,.30),S,.55),E_((s*.60,-.56,.84),(.285,.24,.255),BK,.5),E_((s*.60,-.64,.84),(.245,.215,.215*(1-.93*blink)),eye,.25,0,2.1*glow,1),E_((s*.60+.075*look,-.838,.84),(.042,.030,.175*(1-.92*blink)),(.006,.003,0),.3)]
        P=spline([(s*.20,-.98,.90-.14*narrow),(s*.58,-.86,1.10-.07*narrow),(s*.98,-.42,1.16+.16*narrow)],12); o.append(_tube(P,np.linspace(.13,.10,len(P)),S2,.6))
        for k in range(4): y=-.15-.42*k; o.append(E_((s*(.24-.01*k),y-.25,.72-.075*k-.02*k*k),(.10,.15,.115-.012*k),S2,.6))
        for k in range(5): a=.35+.42*k; o.append(_tube(spline([(s*(.95+.06*k),.10+.26*k,.75-.05*k),(s*1.12,.25+.26*k,.35),(s*.98,.20+.27*k,-.15)],9),.085,D(STR),.6)) if k<3 else None
    for k in range(5): o.append(_tube(spline([(-.50+.03*k,.05+.24*k,1.14-.02*k),(0,.0+.24*k,1.36-.03*k),(.50-.03*k,.05+.24*k,1.14-.02*k)],8),.060,D(STR),.6)) if crown<.5 else None
    gs=np.random.default_rng(4); v=gs.normal(0,1,(70,3)); v[:,1]=-np.abs(v[:,1])*.6; v/=np.linalg.norm(v,axis=1)[:,None]; o.append(E_(V3(0,-.35,.22)+v*[.91,1.06,.63],(.055,.055,.035),S2,.6)); pass
    cu=lambda a,w,l: (w*np.sign(np.sin(a))*np.abs(np.sin(a))**.72,-.15-l*np.abs(np.cos(a))**.62); ja=.10+.62*jaw; J=rot('x',np.array(ja)); hg=V3(0,.25,-.20); TC=D(TTH) if teeth<=0 else (1,.90,.55); te=1.7*teeth
    o+=[E_((0,-.95,-.20),(.55,1.02,.13),D((.16,.015,.02)),.5)]; a=np.linspace(-1.42,1.42,19); x,y=cu(a,.63,2.02); ln=.17+.15*np.abs(np.sin(np.arange(19)*1.9))+.06*(np.abs(np.abs(a)-.5)<.3)
    P=np.stack([x*1.02,y,0*x-.20],1); o.append(_tube(np.array([cu(q,.655,2.06)+(-.19,) for q in np.linspace(-1.5,1.5,46)]),.085,S2,.5))
    for k in range(19): o.append(limb(P[k],P[k]+V3(-x[k]*.10,.02,-ln[k]),.072,.010,TC,.25,0,9)); 
    L=[E_((0,-.95,-.24),(.58,1.16,.20),S,.55,0,0,.25),E_((0,-1.62,-.22),(.48,.46,.20),S,.5,0,0,.25),E_((0,-.9,-.36),(.44,1.0,.16),D(BEL),.6),E_((0,-.85,-.07),(.44,.98,.06),D((.18,.015,.02)),.5),E_((0,-.95,.0),(.25,.82,.075),D((.62,.10,.10)),.35,0,0,.6),_tube(np.array([cu(q,.60,1.93)+(-.10,) for q in np.linspace(-1.5,1.5,44)]),.070,S2,.5)]; a2=np.linspace(-1.34,1.34,16); x2,y2=cu(a2,.56,1.88)
    for k in range(16): L.append(limb((x2[k],y2[k],-.08),(x2[k]*.97,y2[k]+.01,.08+.11*abs(math.sin(k*2.3+1))),.058,.010,TC,.25,0,5))
    L=np.concatenate(L); o.append(shift(turn(shift(L,-hg),J),hg))
    if te>0:
        q=np.concatenate(o); m=(np.abs(q[:,27:30]-np.array(TC,np.float32)).sum(1)<1e-3); q[m,32]=te; o=[q]
    if crown:
        c=[C_((0,.42,1.30),(.70,.70,.13),D(GO_),.18,1),C_((0,.42,1.42),(.66,.66,.05),D((.45,.02,.05)),.6),C_((0,.42,1.20),(.74,.74,.045),D(GO_),.16,1)]
        for k in range(9): q=k*2*PI/9+PI/2*3; b=V3(math.cos(q)*.68,.42+math.sin(q)*.68,1.38); c+=[limb(b,b+V3(math.cos(q)*.14,math.sin(q)*.14,.44),.13,.03,D(GO_),.18,1,22),E_(b+V3(math.cos(q)*.15,math.sin(q)*.15,.48),(.075,)*3,D(GO_),.15,1),E_((math.cos(q)*.73,.42+math.sin(q)*.73,1.30),(.07,.07,.08),D([(.9,.03,.05),(.05,.5,.95)][k%2]),.08,0,.25*dark,1)]
        o.append(np.concatenate(c))
    if glass>.01:
        up=1.3*(1-glass); q=np.linspace(0,2*PI,190); 
        for s in(-1,1): o.append(_tube(np.stack([s*.60+.385*np.cos(q),0*q-1.06-.05*np.abs(np.cos(q)),.84+up+.335*np.sin(q)],1),.042,D(GO_),.16,1)); o.append(limb((s*.97,-1.02,.90+up),(s*1.10,.10,.86+up),.035,.030,D(GO_),.2,1,10))
        o.append(_tube(spline([(-.24,-1.08,.88+up),(0,-1.14,.97+up),(.24,-1.08,.88+up)],26),.042,D(GO_),.16,1))
    a=turn(np.concatenate(o),rot('z',np.array(float(yaw)))@rot('x',np.array(float(pitch)))@rot('y',np.array(float(roll)))); return shift(scale(a,size),pos)
TY=9.4
def tinyarm(s,c,w=0,curl=0):   # a very small arm. w: wave, curl: reaches forward
    c=np.asarray(c,float); el=c+V3(s*.30,-.38,-.42); h=el+V3(-s*.12+.10*math.sin(w),-.52,.12+.22*curl+.10*math.cos(w*1.3)); o=[limb(c,el,.25,.16,SKN,.55,0,7),E_(el,(.17,.17,.17),SKN,.55),limb(el,h,.15,.10,SKN,.55,0,7),E_(h,(.13,.14,.11),SKN,.55)]
    for k in(-1,1): a=h+V3(k*.06,-.08,0); b=a+V3(k*.07,-.20,.02-.05*curl); o+=[limb(a,b,.055,.045,SK2,.6,0,4),limb(b,b+V3(0,-.11,-.11),.045,.008,TTH,.25,0,4)]
    return np.concatenate(o),h
def trex(t,lean=0,hx=0,hz=0,wave=0,curl=0,x=0,z=0,stomp=0,up=1,size=1.42,pitch=.10,**kw):
    b=.06*math.sin(t*1.8); H=V3(hx,TY-2.1-2.3*lean,3.55+b+hz-1.0*lean); N0=V3(0,TY+1.1,1.0+b); o=[E_((0,TY+.9,.35+b),(1.75,1.9,2.25),SKN,.55,0,0,.2),E_((0,TY-.15,.25+b),(1.22,1.25,1.95),BEL,.65)]
    for k in range(7): zz=1.55-.42*k; o.append(E_((0,TY-.15-1.20*math.sqrt(max(0,1-((zz-.25)/1.95)**2))+.06,zz+b),(1.02-.03*k,.14,.10),tuple(v*.8 for v in BEL),.7))
    P=spline([N0,V3(hx*.3,TY+.5,2.55+b),H+V3(-hx*.12,1.5*1.0,-.25),H+V3(0,.55,.20)],16); r=np.interp(np.linspace(0,1,len(P)),[0,.5,1],[1.55,1.22,1.18]); o.append(_tube(P,r,SKN,.55,0,0,.2)); Q=P.copy(); Q[:,1]-=.42; Q[:,2]-=.10; o.append(_tube(Q[:-9],r[:-9]*.78,BEL,.65))
    for q in range(5): i=int(len(P)*(.18+.15*q)); 
    for s in(-1,1):
        k=max(0,stomp) if s>0 else 0; o+=[E_((s*1.72,TY+.7,-.15),(.80,1.25,1.35),SKN,.55,0,0,.2),limb((s*1.85,TY+.1,-.7),(s*1.90,TY-.35,CZ+.35),.48,.34,SKN,.55,0,8)]+[_tube(spline([(s*(1.60+.35*q),TY-.50-.05*q,.95-.45*q),(s*2.45,TY+.3,.75-.45*q),(s*2.48,TY+1.0,.5-.45*q)],8),.055,STR,.6) for q in range(3)]
        for c in(-1,0,1): a=V3(s*1.90+c*.30,TY-.55,CZ+.20); o+=[limb(a,a+V3(c*.16,-.72,-.02),.24,.19,SKN,.55,0,6),limb(a+V3(c*.16,-.75,0),a+V3(c*.20,-1.18,-.10),.15,.02,TTH,.25,0,14)]
        for q in range(3): o.append(_tube(spline([(s*.75,TY-.78,2.35-.55*q+b),(s*1.45,TY-.25,2.15-.55*q+b),(s*1.75,TY+.7,1.9-.5*q+b)],14),.055,STR,.6))
    for s in(-1,1): o.append(tinyarm(s,(s*.98,TY-1.05,1.05+b),wave*(1 if s>0 else .8)+s,curl)[0])
    u=np.linspace(0,1,26); T=np.stack([3.9*np.sin(u*2.1)+.5*np.sin(t*1.3)*u,TY+2.2+3.8*u,-.3-1.0*u+.55*np.sin(u*3)+.35*u*np.sin(t*1.1)],1); o.append(_tube(T,1.25*(1-u)**.85+.06,SKN,.55,0,0,.2)); o.append(rhead(H,t,size=size,pitch=pitch+.05*lean,**kw)); return shift(np.concatenate(o),(x,0,z-11*(1-up)))
HEAD=lambda t,lean=0,hx=0,hz=0: V3(hx,TY-2.1-2.3*lean,3.55+.06*math.sin(t*1.8)+hz-1.0*lean)
def foot(p,s=1):   # one enormous foot coming down
    p=np.asarray(p,float); o=[limb((0,1.3,5),(0,.55,.9),1.35,.70,SKN,.55,0,44),E_((0,.1,.55),(.95,1.0,.60),SKN,.55)]
    for c in(-1,0,1): a=V3(c*.60,-.35,.42); b=a+V3(c*.45,-1.25,-.08); o+=[limb(a,b,.48,.36,SKN,.55,0,8),E_(b,(.37,.40,.34),SKN,.55),limb(b+V3(0,-.15,.03),b+V3(c*.10,-.95,-.30),.27,.03,TTH,.22,0,26)]+[_tube(spline([a+V3(-.42,-.3-.3*q,.10),a+V3(c*.15*(q+1),-.3-.35*q,.46),a+V3(.42+c*.1,-.3-.3*q,.10)],10),.045,STR,.6) for q in range(3)]
    return shift(scale(np.concatenate(o),s),p)
def slab(p,h,seed=0): g=np.random.default_rng(seed); p=np.asarray(p,float); return np.concatenate([B_x(p,h,(.15,.125,.110),.9,r=.10)]+[B_x(p+V3(g.uniform(-h[0],h[0]),-h[1]*g.uniform(.8,1.02),g.uniform(-h[2],h[2])*.6),(g.uniform(.15,.35),.10,h[2]*.5),(.11,.09,.08),.9,R=eul(*g.uniform(-.15,.15,3)),r=.05) for _ in range(6)])
