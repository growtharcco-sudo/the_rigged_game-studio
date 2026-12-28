"""High above the clouds: a giant brass clockwork dealer, a tower built from thirteen cards, airships, and a city of card towers."""
from west import *
BR=(.74,.37,.10); BR2=(.36,.17,.050); CO_=(.58,.19,.075); IR_=(.045,.050,.062); CLZ=-3.4; WHT=(.86,.84,.86)
RXC=rot('x',np.array(PI/2))
def gear(p,r,a,n=16,col=BR,th=.12,ro=.28,me=1,spokes=5,R=None,em=0):   # a toothed wheel facing -y
    k=np.arange(n)*2*PI/n+a; o=[solid(0,np.stack([np.cos(k)*r*1.04,0*k,np.sin(k)*r*1.04],1),(r*.095,th,PI*r/n*.50),np.stack([rot('y',np.array(-q)) for q in k]),col,ro,me,em)]
    m=max(28,n*2); h=np.arange(m)*2*PI/m; o.append(solid(0,np.stack([np.cos(h)*r*.88,0*h,np.sin(h)*r*.88],1),(r*.115,th,PI*r*.96/m),np.stack([rot('y',np.array(-q)) for q in h]),col,ro,me,em)); o.append(C_((0,0,0),(r*.24,r*.24,th*1.3),col,ro,me,em,R=RXC)); o.append(C_((0,-th*.6,0),(r*.10,r*.10,th*1.2),IR_,.3,1,R=RXC))
    for q in range(spokes): b=a+q*2*PI/spokes; o.append(B_x((math.cos(b)*r*.52,0,math.sin(b)*r*.52),(r*.32,th*.75,r*.055),col,ro,me,em,R=rot('y',np.array(-b)),r=.01))
    a_=np.concatenate(o); return shift(a_ if R is None else turn(a_,R),p)
# ---- clouds: a sea of soft round puffs that rolls slowly
gc_=np.random.default_rng(17); _cy=[]; 
for y in np.arange(-9,120,2.1):
    w=9+.60*max(y+9,0); s=1+.022*max(y,0)
    for x in np.arange(-w,w,2.15*s): _cy.append((x+gc_.uniform(-.8,.8),y+gc_.uniform(-.8,.8),gc_.uniform(.8,1.5)*s,gc_.uniform(0,6.3)))
CLP=np.array(_cy)
def clouds(t,z=CLZ,dim=1,hole=None,amp=1):
    x,y,s,f=CLP.T; m=np.ones(len(x),bool) if hole is None else np.hypot(x-hole[0],y-hole[1])>hole[2]; x,y,s,f=x[m],y[m],s[m],f[m]; h=.55*np.sin(.21*x+t*.35+f*.2)+.55*np.sin(.17*y-t*.28)+.25*np.sin(f+t*.5); a=solid(1,np.stack([x+.35*np.sin(t*.2+f),y,z-.9*s*.6+h*amp],1),1,None,tuple(v*dim for v in(.80,.76,.80)),.95); a[:,13]=1.55*s; a[:,14]=1.45*s; a[:,15]=.92*s*(1+.12*np.sin(t*.6+f)); return np.concatenate([a,solid(0,[[0,60,z-2.2]],(420,420,.1),color=tuple(v*dim for v in(.55,.50,.60)),rough=1)])
def puff(c,s=1,seed=0,n=9): g=np.random.default_rng(seed); p=g.normal(0,1,(n,3))*[1.35,.6,.32]*s+np.asarray(c); a=solid(1,p,1,None,(.84,.80,.83),.95); q=g.uniform(.6,1.15,n)*s; a[:,13]=q*1.1; a[:,14]=q; a[:,15]=q*.75; return a
FARC=np.concatenate([puff((x,y,z),s,i,11) for i,(x,y,z,s) in enumerate(((-22,70,16,4.5),(24,80,22,5.5),(-34,100,30,6.5),(9,105,9,5),(36,100,8,6),(-12,95,5,5)))])
def kenv(k=1): return env((.010*k,.085*k,.34*k),(.62*k,.40*k,.36*k),[((-.6,-.6,.7),28,(1.5*k,1.25*k,1.0*k),.4),((.9,.2,.5),24,(.45*k,.75*k,1.2*k),.3)],1,3.5)
KF=(.0036,(.55,.40,.42),(.22,.24,.38))
def kl(k=1,key=1): return [light((-16,-14,20),2.2,(1,.80,.60),1250*k*key),light((14,24,14),2,(1,.55,.38),1000*k),light((8,-6,5),1.2,(.45,.68,1),130*k*key)]
# ---- the tower: slots 0..4 ground floor, 5..9 middle, 10..12 top
TS,TW,TY,TZ0,TH_=1.36,.94,2.6,-1.05,1.72
def slot_(k): r=0 if k<5 else 1 if k<10 else 2; c=(k-5*r)-(2 if r<2 else 1); return V3(c*TW,TY,TZ0+r*TH_)
def deck_(r,lit=0,col=GLD if 'GLD' in globals() else (1,.62,.14)):
    w=(2.62,2.62,1.68)[r]; z=TZ0+r*TH_-.76; o=[B_x((0,TY+.05,z),(w,.42,.075),BR2,.35,1),B_x((0,TY-.38,z),(w+.04,.035,.10),BR if lit<.02 else col,.3,1 if lit<.02 else 0,2.4*lit)]
    for s in(-1,1): o+=[C_((s*(w-.06),TY+.05,z+.80),(.055,.055,.78),BR,.28,1),E_((s*(w-.06),TY+.05,z+1.62),(.10,.10,.10),BR,.2,1),gear((s*w,TY-.40,z),.20,0,9,BR,.04)]
    return np.concatenate(o)
def roof_(): z=TZ0+2*TH_+.98; return np.concatenate([B_x((0,TY+.05,z-.08),(1.72,.44,.07),BR2,.35,1),B_x((0,TY-.40,z-.08),(1.74,.035,.09),BR,.3,1)])
def base_(): z=TZ0-.76; return np.concatenate([B_x((0,TY+.1,z-.32),(2.95,.70,.24),IR_,.4,.8),B_x((0,TY+.1,z-.72),(2.3,.6,.22),BR2,.4,1),C_((0,TY+.1,z-2.6),(.85,.6,1.9),IR_,.4,.8)]+[C_((0,TY+.1,z-1.1-.55*k),(.95,.68,.07),BR,.3,1) for k in range(5)])
def frame_(k,em=0,col=(.35,.85,1)): p=slot_(k)+V3(0,.05,0); a=solid(0,[p],(CW/2*TS+.03,CH/2*TS+.03,.015),RX[None],(.05,.075,.10),.25,0,0,1); b=solid(0,[p+V3(0,.02,0)],(CW/2*TS+.06,CH/2*TS+.06,.012),RX[None],col if em>.02 else BR2,.4,0 if em>.02 else 1,2.0*em); a[:,16]=b[:,16]=.06; return np.concatenate([a,b])
def tcard(k,ix,pos=None,R=None,tint=None): a=cards([slot_(k) if pos is None else pos],(RX if R is None else R)[None],[ix],TS,.05); a[:,27:30]=(1,1,1) if tint is None else tint; return a
# ---- the dealer: a clockwork giant
def khead(pos,t=0,glow=1,blink=0,jaw=0,look=0,narrow=.2,size=1,yaw=0,pitch=0,dark=1,eye=(.18,.72,1),halo_=1):
    D=lambda c: tuple(v*dark for v in c); B,B2,C,I=D(BR),D(BR2),D(CO_),D(IR_); o=[E_((0,.15,.55),(1.42,1.30,1.12),B,.25,1),C_((0,.10,.15),(1.46,1.32,.10),C,.28,1),C_((0,.10,-.40),(1.30,1.18,.52),B,.27,1),E_((0,-.75,-.02),(.98,.60,.62),B,.26,1)]
    for k in range(13): a=(k-6)*.27; o.append(E_((math.sin(a)*1.47,.10-math.cos(a)*1.33,.15),(.055,.055,.055),B2,.25,1))
    for s in(-1,1):
        x=s*.56; o+=[C_((x,-1.10,.30),(.46,.46,.20),I,.3,.9,R=RXC),C_((x,-1.24,.30),(.50,.50,.05),C,.25,1,R=RXC),C_((x,-1.29,.30),(.375,.375,.03),D((.02,.05,.08)),.2,0,0,1,R=RXC),C_((x,-1.315,.30),(.300*(1-.0*blink),.300*(1-.94*blink),.02),eye,.3,0,1.45*glow,R=RXC),C_((x+.09*look,-1.34,.30),(.120,.120*(1-.9*blink),.015),(.70,.95,1),.3,0,2.0*glow,R=RXC)]
        o.append(B_x((x,-1.36,.30+.34-.15*narrow),(.46,.05,.105),B2,.3,1,R=rot('y',np.array(-s*(.05+.40*narrow)))))
        o+=[gear((s*1.50,.05,.10),.50,t*1.3*s,12,C,.13,R=rot('z',np.array(PI/2))),C_((s*1.45,.05,.10),(.62,.62,.10),B2,.3,1,R=rot('z',np.array(PI/2))@RXC)]
    o+=[E_((0,-1.33,-.02),(.14,.18,.30),C,.28,1),B_x((0,-1.12,-.50),(.62,.16,.045),C,.28,1)]
    J=[B_x((0,-.72,-1.02),(.80,.46,.24),B,.27,1,r=.12),B_x((0,-1.12,-.80),(.62,.14,.045),C,.28,1)]
    for k in range(7): x=(k-3)*.165; o.append(B_x((x,-1.16,-.61),(.062,.05,.085),D((.92,.88,.78)),.35,0,0,.5,r=.02)); J.append(B_x((x,-1.16,-.72),(.062,.05,.075),D((.92,.88,.78)),.35,0,0,.5,r=.02))
    o.append(E_((0,-.88,-.70),(.60,.22,.24),D((.02,.02,.025)),.8)); o.append(shift(np.concatenate(J),(0,0,-.34*jaw)))
    o+=[C_((0,.15,1.62),(.62,.58,.10),C,.28,1),C_((0,.15,1.86),(.26,.26,.20),B2,.3,1),E_((0,.15,2.16),(.24,.24,.24),eye,.3,0,1.1*glow)]
    if halo_: o+=[gear((0,1.75,.45),2.75,t*.35,30,B2,.14,.32,1,8),gear((2.95,1.95,2.35),1.10,-t*.88+.1,13,C,.12),gear((-2.95,1.95,2.35),1.10,-t*.88+.35,13,C,.12)]
    a=turn(np.concatenate(o),rot('z',np.array(float(yaw)))@rot('x',np.array(float(pitch)))); return shift(scale(a,size),pos)
def claw(p,s=1,open_=.3,up=0):   # three-fingered brass hand pointing down
    p=np.asarray(p,float); o=[C_(p+[0,0,.42*s],(.17*s,.17*s,.20*s),IR_,.3,.9),E_(p+[0,0,.20*s],(.24*s,.24*s,.17*s),CO_,.25,1)]
    for q in(-1,1): a=p+V3(q*.18*s,-.02,.12*s); b=p+V3(q*(.34+.22*open_)*s,-.05,-.18*s); c=p+V3(q*(.20+.26*open_)*s,-.08,-.52*s); o+=[limb(a,b,.075*s,.07*s,BR,.25,1,5),E_(b,(.10*s,)*3,CO_,.25,1),limb(b,c,.065*s,.05*s,BR,.25,1,5)]
    a=p+V3(0,.16*s,.1*s); c=p+V3(0,.20*s,-.42*s); o.append(limb(a,c,.07*s,.05*s,BR,.25,1,6)); return np.concatenate(o)
KY=9.2
def karm(s,hand,b=0):
    sh=V3(s*3.35,KY+.2,1.55+b); h=np.asarray(hand,float)+V3(0,0,.62); el=(sh+h)/2+V3(s*1.55,.4,.35); o=[]
    for a,c,r in((sh,el,.34),(el,h,.27)): d=(c-a)/np.linalg.norm(c-a); o+=[limb(a,c,r,r*.82,BR2,.32,1,16),limb(a+(c-a)*.45,c,r*1.25,r*1.12,CO_,.3,1,10)]
    o+=[E_(el,(.48,)*3,BR,.24,1),E_(sh,(.80,.75,.75),BR,.24,1),gear(el-V3(0,.45,0),.34,s*el[2]*2,10,CO_,.07)]; return np.concatenate(o)
def giant(t,L=(-3.7,4.6,.6),Rr=(3.7,4.6,.6),lean=0,up=1,hz=1.15,opl=.3,opr=.3,**kw):
    b=.06*math.sin(t*1.4); y=KY-1.0*lean; o=[E_((0,y+.9,-.6+b),(3.05,1.9,2.7),BR2,.33,1),C_((0,y+.7,1.75+b),(1.6,1.3,.24),CO_,.28,1),C_((0,y+.5,2.12+b),(.62,.62,.35),IR_,.35,.9)]
    for k in range(4): o.append(C_((0,y+.45,1.92+.16*k+b),(.70,.70,.045),BR,.25,1))
    o+=[C_((0,y-.95,-.10+b),(1.22,1.22,.16),BR,.25,1,R=RXC),C_((0,y-1.08,-.10+b),(1.06,1.06,.06),(.03,.04,.05),.35,0,R=RXC),gear((-.34,y-1.18,.12+b),.52,t*1.1,12,CO_,.05),gear((.46,y-1.20,-.36+b),.42,-t*1.36+.2,10,BR,.05)]
    for k in range(12): a=k*PI/6; o.append(E_((math.cos(a)*1.17,y-1.12,-.10+b+math.sin(a)*1.17),(.055,)*3,IR_,.3,1))
    o+=[karm(-1,L,b),karm(1,Rr,b),claw(L,1.25,opl),claw(Rr,1.25,opr),C_((0,y+.4,2.2+hz*.5+b),(.45,.45,.4+hz*.6),IR_,.35,.9),khead((0,y-.1,4.05+hz+b-.25*lean),t,size=1.30,pitch=.08+.10*lean,**kw)]; return shift(np.concatenate(o),(0,0,-13*(1-up)))
# ---- airships for the other players
def airship(p,t,who=None,col=(.72,.05,.05),yaw=0,s=1,mood=0,suit=0):
    o=[E_((0,0,2.75),(2.25,1.10,1.10),col,.45,0,0,.3)]; 
    for k in range(-2,3): r=math.sqrt(max(0,1-(k*.8/2.25)**2)); o.append(C_((k*.8,0,2.75),(1.115*r,1.115*r,.05),BR,.28,1,R=rot('y',np.array(PI/2))))
    for a in(0,PI/2,PI,-PI/2): o.append(B_x((-2.15,math.sin(a)*.62,2.75+math.cos(a)*.62),(.42,.05+.30*abs(math.sin(a)),.05+.30*abs(math.cos(a))),col,.5))
    o+=[E_((.1,0,.28),(1.15,.52,.40),WOOD,.45,0,0,.4),C_((.1,0,.42),(1.16,.54,.05),BR,.28,1)]+[limb((x,y,.45),(x*1.25,y*1.3,2.05),.022,.022,BR2,.4,1,14) for x in(-.75,.85) for y in(-.38,.38)]
    for k in range(3): o.append(B_x((-1.32,math.cos(t*22+k*2.094)*.22,.32+math.sin(t*22+k*2.094)*.22),(.03,.06,.22),BR,.3,1,R=rot('x',np.array(-(t*22+k*2.094)+PI/2)) ))
    a=cards([[.35,-1.115,2.75]],RX[None],[suit*13],1.15,.02); o.append(a); a=turn(scale(np.concatenate(o),s),rot('z',np.array(float(yaw)))); p=np.asarray(p,float)+V3(0,0,.12*math.sin(t*1.1+s*3)); a=shift(a,p); return np.concatenate([a,player(who,p[0]+.1*s*math.cos(yaw),p[1]+.1*s*math.sin(yaw),0,t,mood,0,.62*s,)+0]) if False else a
# ---- one small tower for the city and the hundred
def minis(P,ix,s,tilt=None,sink=None,red=None,em=.0):
    """many small towers. P (n,3) feet, ix (n,13) card ids"""
    n=len(P); o=[]; tl=np.zeros((n,3)) if tilt is None else tilt; Rt=eul(*tl.T); S=np.broadcast_to(np.asarray(s,float),n); loc=np.array([[((k-5*r)-(2 if r<2 else 1))*.70,0,.62+r*1.12] for k in range(13) for r in((0 if k<5 else 1 if k<10 else 2),)])
    L=np.repeat(loc[None],n,0)*S[:,None,None]; W=np.einsum('nij,nkj->nki',Rt,L)+P[:,None]; Rk=np.repeat((Rt@RX)[:,None],13,1).reshape(-1,3,3); a=cards(W.reshape(-1,3),Rk,ix.reshape(-1),1.0,.04); a[:,13:15]*=np.repeat(S,13)[:,None]; a[:,15]*=np.repeat(S,13); 
    if red is not None: q=np.repeat(red,13)[:,None]; a[:,27:30]=(1-q)*1+q*np.array([1,.12,.08])
    a[:,32]=em; o.append(a)
    for z,w,h in((.09,1.95,.09),(1.21,1.95,.06),(2.33,1.30,.06),(3.42,1.30,.07)): c=np.einsum('nij,j->ni',Rt,np.array([0,.05,z]))*S[:,None]+P; b=solid(0,c,1,Rt,BR,.35,1); b[:,13]=w*S; b[:,14]=.24*S; b[:,15]=h*S; o.append(b)
    return np.concatenate(o)

gf=np.random.default_rng(33); FV=gf.normal(0,1,(16,3)); FW=gf.uniform(-1,1,(16,3))
def tower(t,cards_,fall=None,shake=0,glow=None,hide=(),lit=(0,0,0),litc=(1,.62,.14),tints=None,up=1,rows=(1,1,1)):
    """the whole tower. cards_: 13 ids or None (empty slot). fall: time the collapse starts; glow: slot -> (strength, colour)"""
    o=[]; w=max(0,t-fall) if fall is not None else 0; glow=glow or {}
    sx=shake*.05*math.sin(t*47); ti=shake*.022*math.sin(t*23)
    def tilt(a,z0): return shift(turn(shift(a,(0,-TY,-z0)),rot('y',np.array(ti))),(sx,TY,z0))
    for r in range(3):
        d=max(0,w-(.34,.17,0)[r]) if fall is not None else 0; a=[deck_(r,lit[r],litc)]+([roof_()] if r==2 else [])
        a=np.concatenate(a); c=V3(0,TY,TZ0+r*TH_-.76); v=rows[r]
        if v<=.01: continue
        if d>0: q=(1,-1,1)[r]; a=shift(turn(shift(a,-c),eul(.9*d*d,q*1.1*d*d,.4*d*q)),c+V3(q*1.3*d,-.8*d,-4.8*d*d))
        a=tilt(a,TZ0) if d==0 else a; o.append(shift(a,(0,0,-7*(1-v)**2)))
    o.append(shift(base_(),(0,0,0)))
    for k in range(13):
        r=0 if k<5 else 1 if k<10 else 2; v=rows[r]
        if k in hide or v<=.01: continue
        d=max(0,w-(.30,.14,0)[r]-.05*abs(FW[k,0])) if fall is not None else 0; z=V3(0,0,-7*(1-v)**2)
        if cards_[k] is None:
            if d==0: g=glow.get(k,(0,(.35,.85,1))); o.append(shift(tilt(frame_(k,*g),TZ0),z))
            continue
        p=slot_(k); R=RX
        if d>0: p=p+V3(FV[k,0]*1.7*d+.5*d*np.sign(p[0]),-(1.2+1.3*abs(FV[k,1]))*d,(1.6+1.1*FV[k,2])*d-5.2*d*d); R=eul(*(FW[k]*7*d))@RX
        a=tcard(k,cards_[k],p,R,None if tints is None else tints[k]); a=a if d>0 else tilt(a,TZ0); o.append(shift(a,z))
        if k in glow and glow[k][0]>.02 and d==0: g,c=glow[k]; h=solid(0,[p+V3(0,.045,0)],(CW/2*TS+.045,CH/2*TS+.045,.012),RX[None],c,.5,emis=2.6*g); h[:,16]=.07; o.append(shift(tilt(h,TZ0),z))
    return np.concatenate(o)
def crew(p,t,who,col,yaw=0,s=1,mood=0,suit=0,look=0): b=V3(0,0,.12*math.sin(t*1.1+s*3)); return np.concatenate([airship(p,t,None,col,yaw,s,0,suit),shift(player(who,0,0,yaw*.3,t,mood,look,.62*s),V3(*p)+b+V3(.12*s,-.12*s,.40*s))])
def fpuffs(c,t,t0,n=36,seed=3,s=1):   # clouds bursting up where the tower hits
    w=t-t0
    if not 0<w<2.2: return np.zeros((0,NP),np.float32)
    g=np.random.default_rng(seed); d=g.normal(0,1,(n,3))*[1,.6,0]; p=np.asarray(c)+d*(.6+2.6*(1-np.exp(-w*2.2)))+np.array([0,0,1.])*(g.uniform(.3,1.5,n)*(1-np.exp(-w*3)))[:,None]*1.8; a=solid(1,p,1,None,(.84,.80,.83),.95); q=g.uniform(.35,.95,n)*s*np.clip(w*5,0,1)*max(0,1-w/2.2)**.5; a[:,13]=a[:,14]=a[:,15]=q; return a
