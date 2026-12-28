"""The Alps at night: aurora, sharp white peaks, a ski village, cable cars, and a giant yeti who deals."""
from clockwork import *
from dragon import _tube
SNZ=-1.75; SNW=(.62,.70,.84); FUR=(.78,.83,.92); SKN=(.105,.165,.255); ICEC=(.16,.42,.66)
SFL=np.array([1,.56,.65,.82,.85,0,SNZ,1.2,0,0,0,0],np.float32); NFG=(.0066,(.030,.085,.130),(.016,.034,.072))
def nenv2(k=1): return env((.006*k,.022*k,.050*k),(.026*k,.075*k,.110*k),[((-.3,-.7,.8),26,(.55*k,.80*k,1.25*k),.3),((.2,.9,.6),34,(.10*k,.85*k,.45*k),.5),((.9,-.1,.4),22,(.65*k,.25*k,.80*k),.3)],1,3)
def nl(k=1,key=1): return [light((-18,-12,24),2,(.62,.78,1),2300*k*key),light((3,30,24),3,(.16,1,.50),2600*k),light((14,16,10),1.5,(.70,.24,1),700*k),light((-3.5,-5.0,4.2),.6,(1,.80,.62),58*k*key)]
gs_=np.random.default_rng(41)
def corner(yaw): return rot('z',np.array(yaw))@rot('x',np.array(.9553))@rot('z',np.array(PI/4))   # a cube standing on its corner: three flat faces meet in a sharp peak
def peak(x,y,h,w=1,yaw=0,col=SNW,seed=0):
    g=np.random.default_rng(seed); L=h/1.732*1.06; o=[B_x((x,y,SNZ),(L*w,L*w,L),col,.9,R=corner(yaw),r=.2)]
    for k in range(5): a=g.uniform(0,6.3); q=g.uniform(.28,.55); d=h*g.uniform(.35,.75); o.append(B_x((x+math.cos(a)*d,y+math.sin(a)*d*.6,SNZ),(L*q,)*3,col if k%2 else (.13,.17,.27),.9,R=corner(yaw+g.uniform(0,3)),r=.2))
    return np.concatenate(o)
ALPS=np.concatenate([peak(-30,72,38,1,.2,seed=1),peak(26,84,46,1,.9,seed=2),peak(-6,108,52,1,1.5,seed=3),peak(56,100,40,1,.4,seed=4),peak(-62,100,44,1,1.1,seed=5),peak(8,64,20,1,2.0,seed=6)])
def pine(x,y,s=1,z=SNZ): 
    o=[C_((x,y,z+.3*s),(.10*s,.10*s,.35*s),WOOD2,.8)]
    for k in range(5): w=(.95-.18*k)*s; h=z+(.62+.52*k)*s; o+=[E_((x,y,h),(w,w,.30*s),(.018,.075,.070),.85),E_((x,y,h+.10*s),(w*.86,w*.86,.235*s),SNW,.9)]
    o.append(E_((x,y,z+3.15*s),(.16*s,.16*s,.30*s),SNW,.9)); return np.concatenate(o)
def chalet(x,y,s=1,yaw=0,seed=0):
    g=np.random.default_rng(seed); o=[B_x((0,0,.85),(1.45,1.1,.85),WOOD,.75),B_x((0,0,.22),(1.5,1.15,.24),(.20,.20,.23),.9)]
    for q in(-1,1): o+=[B_x((q*.80,0,2.06),(1.12,1.45,.07),WOOD2,.8,R=rot('y',np.array(q*.62))),B_x((q*.80,0,2.20),(1.14,1.48,.11),SNW,.9,R=rot('y',np.array(q*.62)),r=.08)]
    o+=[B_x((0,-.02,1.95),(.75,1.08,.36),WOOD,.75),B_x((.75,.3,2.55),(.17,.17,.45),(.20,.20,.23),.9),E_((.75,.3,3.02),(.23,.23,.10),SNW,.9)]
    for q in(-.8,.0,.8): o+=[B_x((q,-1.12,1.05),(.26,.03,.30),(1,.52,.14),.6,0,2.6),B_x((q,-1.15,1.05),(.025,.02,.30),WOOD2,.8),B_x((q,-1.15,1.05),(.26,.02,.02),WOOD2,.8)]
    o.append(B_x((0,-1.10,1.98),(.20,.03,.20),(1,.52,.14),.6,0,2.2)); return shift(turn(scale(np.concatenate(o),s),rot('z',np.array(float(yaw)))),(x,y,SNZ))
def mounds(): 
    a=[]; g=np.random.default_rng(9)
    for k in range(60): s=g.choice([-1,1]); x=s*g.uniform(4.2,30); y=g.uniform(-3,55); a.append(E_((x,y,SNZ-.2),(g.uniform(1.5,4.5),g.uniform(1.2,3),g.uniform(.35,1.0)),SNW,.92))
    return np.concatenate(a)
VILL=np.concatenate([mounds()]+[pine(s*g_x,y,sc_) for s,g_x,y,sc_ in((-1,5.6,3,1.15),(1,5.9,1.6,1.3),(-1,7.6,8,1.6),(1,8.2,9.5,1.7),(-1,10.5,16,2.0),(1,11.6,17,2.1),(-1,6.9,22,1.7),(1,7.4,25,1.8),(-1,15,28,2.4),(1,17,31,2.5))]+[chalet(-9.4,12.6,1.35,.45,1),chalet(10.2,13.5,1.45,-.45,2),chalet(-12.5,22,1.6,.35,3),chalet(14,25,1.8,-.35,4),chalet(-6.6,31,1.6,.15,5),chalet(6.0,34,1.7,-.12,6)])
def aurora(t,k=1,y=125):
    g=np.random.default_rng(12); o=[]
    for q,(x0,w,z0,h,c,sp) in enumerate(((-10,75,38,34,(.10,1,.45),.35),(12,80,50,30,(.12,.85,.75),-.28),(0,90,64,26,(.60,.20,1),.22))):
        n=2600; u=g.uniform(-1,1,n); v=g.uniform(0,1,n)**1.6; x=x0+u*w; f=9*np.sin(u*3.1+t*sp+q)+5*np.sin(u*7.3-t*sp*1.7+q*2); z=z0+f+v*h; b=(.35+.65*np.sin(u*17+t*.9+q)**2)*(1-v)**1.3*(1-u*u)**.5; o.append(pts(np.stack([x,np.full(n,y+q*4.),z],1),1.5,np.array(c)*(.125*k*b)[:,None]))
    return np.concatenate(o)
def nstars(t,k=1): g=np.random.default_rng(2); n=500; p=np.stack([g.uniform(-95,95,n),np.full(n,170.),g.uniform(20,150,n)],1); return pts(p,.16,np.array([1,1.1,1.4])*(k*g.uniform(.2,1.2,n)**2*(.6+.4*np.sin(t*3+np.arange(n))))[:,None])
def snowfall(t,cp,n=700,k=1,wind=.5): g=np.random.default_rng(8); p=g.uniform(-1,1,(n,3))*[6,8,6]; z=(p[:,2]-t*g.uniform(.9,1.8,n))%12-6; x=(p[:,0]+t*wind*g.uniform(.6,1.4,n)+.35*np.sin(t*1.3+p[:,1]*3)+6)%12-6; return pts(np.stack([x,p[:,1]+5.5,z],1)+np.asarray(cp,float),.017,np.array([1.0,1.1,1.25])*.62*k*g.uniform(.4,1,n)[:,None])
# ---- the yeti
def _fur(c,h,n,seed,ln=.42,wd=.085,lo=-1.0,hi=1.0,face=None,droop=.55,col=FUR,t=0):
    g=np.random.default_rng(seed); k=np.arange(n)+.5; ph=np.arccos(1-2*k/n); th=PI*(1+5**.5)*k; d=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1); m=(d[:,2]>lo)&(d[:,2]<hi)
    if face is not None: m&=~face(d)
    d=d[m]; n=len(d); p=np.asarray(c)+d*np.asarray(h); nr=d/np.asarray(h); nr/=np.linalg.norm(nr,axis=1)[:,None]; ax=nr*.62+np.array([0,0,-droop])+g.normal(0,.16,(n,3))+np.array([.05*math.sin(t*1.7),0,0]); ax/=np.linalg.norm(ax,axis=1)[:,None]; s=np.cross(ax,nr); s/=np.linalg.norm(s,axis=1)[:,None]+1e-9; R=np.stack([s,np.cross(ax,s),ax],2); L=ln*g.uniform(.7,1.25,n); a=solid(1,p+ax*(L*.45)[:,None],1,R,(1,1,1),.8,0,0,.15); a[:,13]=wd*g.uniform(.8,1.3,n); a[:,14]=wd*.7; a[:,15]=L; a[:,27:30]=np.array(col)*g.uniform(.72,1.05,n)[:,None]; return a
def yhead(pos,t=0,glow=1,blink=0,jaw=0,look=0,narrow=.4,size=1,yaw=0,pitch=0,dark=1,eye=(1,.028,.012),fur=1):
    D=lambda c: tuple(v*dark for v in c); F,S,I=D(FUR),D(SKN),D(ICEC); fc=lambda d:(d[:,1]<-.30)&(np.abs(d[:,0])<.70)&(d[:,2]<.52)
    o=[E_((0,.25,.25),(1.55,1.40,1.55),F,.85),E_((0,-.62,-.02),(1.10,.72,1.02),S,.6),E_((0,-.78,-.62-.10*jaw),(1.02,.66,.52),S,.6)]
    if fur>0: o+=[_fur((0,.25,.25),(1.55,1.40,1.55),int(1050*fur),5,.40,.085,-1,1,fc,.35,F,t)]
    for s in(-1,1):
        o+=[E_((s*.45,-1.20,.30),(.34,.24,.25),D((.018,.028,.050)),.9),E_((s*.45,-1.34,.29),(.180,.10,.150*(1-.93*blink)),eye,.4,0,1.7*glow),E_((s*.45+.05*look,-1.425,.29),(.055,.03,.085*(1-.9*blink)),(1,.40,.16),.4,0,2.2*glow),E_((s*.47,-1.24,.62-.16*narrow),(.54,.34,.20),S,.6,R=rot('y',np.array(-s*(.05+.42*narrow)))),E_((s*.80,-.98,-.12),(.34,.34,.30),S,.6),E_((s*.12,-1.44,-.06),(.095,.08,.07),D((.02,.03,.05)),.9)]
        b=[]
        for k in range(9): u=(k-4)/4; b.append(limb((s*.47+u*.46,-1.36,.66-.16*narrow+s*u*(-.10-.18*narrow)*-1),(s*.47+u*.50,-1.52,.84-.16*narrow+s*u*(.10+.18*narrow)),.075,.03,F,.8,0,4))
        o+=b; P=spline([(s*1.05,.05,1.05),(s*1.75,-.05,1.45),(s*2.30,-.35,1.95),(s*2.25,-.75,2.60),(s*1.85,-.95,2.95)],16); o.append(_tube(P,np.linspace(.36,.05,len(P)),I,.12,0,.10*dark,1))
        for k in range(5): q=P[int(5+k*9)]; o.append(E_(q,(.372-.055*k,)*3,D((.30,.60,.82)),.15,0,0,1))
    o+=[E_((0,-1.38,.06),(.26,.18,.17),S,.5)]
    mz=-.62; o.append(E_((0,-1.16,mz-.17*jaw),(.66,.34,.10+.34*jaw),D((.045,.008,.016)),.6)); T=D((.95,.93,.82))
    for x,h in((-.46,.24),(-.23,.12),(0,.11),(.23,.12),(.46,.24)): o.append(E_((x,-1.44+.30*x*x,mz+.05-h*.35),(.075,.06,h),T,.3,0,0,.6))
    for x,h in((-.56,.17),(-.34,.27),(-.11,.10),(.11,.10),(.34,.27),(.56,.17)): o.append(E_((x,-1.42+.30*x*x,mz-.13-.40*jaw+h*.3),(.075,.06,h),T,.3,0,0,.6))
    o.append(E_((0,-1.02,mz-.46-.36*jaw),(.80,.46,.27),S,.6)); 
    if fur:
        g=np.random.default_rng(3)
        for k in range(34): a=(k-16.5)/16.5; x=a*1.02; o.append(limb((x,-1.02+.50*a*a,mz-.42-.34*jaw+.45*a*a),(x*1.02+.05*math.sin(t*2+k),-1.18+.42*a*a,mz-1.10-.32*jaw+.40*a*a-g.uniform(0,.30)),.12,.035,F,.8,0,5))
    a=turn(np.concatenate(o),rot('z',np.array(float(yaw)))@rot('x',np.array(float(pitch)))); return shift(scale(a,size),pos)
YY=9.0
def paw(p,s=1,curl=.3):   # big hand hanging down
    p=np.asarray(p,float); o=[E_(p+[0,0,.10*s],(.42*s,.30*s,.40*s),SKN,.6)]
    for k in range(4): x=(k-1.5)*.21*s; a=p+V3(x,-.05*s,-.14*s); b=a+V3(x*.15,-.16*s*curl,-.34*s); c=b+V3(0,.16*s*curl,-.20*s); o+=[limb(a,b,.115*s,.105*s,SKN,.6,0,5),limb(b,c,.10*s,.085*s,SKN,.6,0,4),limb(c,c+V3(0,.02,-.17*s),.06*s,.012*s,(.03,.05,.08),.25,0,4)]
    return np.concatenate(o)
def yarm(s,h,b=0,t=0):
    sh=V3(s*2.75,YY+.1,2.1+b); h=np.asarray(h,float)+V3(0,0,.45); el=(sh+h)/2+V3(s*1.25,.25,.15); P=spline([sh,lerp(sh,el,.55),el,lerp(el,h,.5),h],5); r=np.linspace(.86,.44,len(P)); o=[_tube(P,r,FUR,.85,0,0,.1)]; g=np.random.default_rng(6+s); n=420; k=g.integers(0,len(P)-1,n); a=g.uniform(0,6.3,n); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; e1=np.cross(d,(0,1,0)); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(d,e1); nr=e1[k]*np.cos(a)[:,None]+e2[k]*np.sin(a)[:,None]; p=P[k]+nr*(r[k]*.86)[:,None]; ax=nr*.45+d[k]*.55+np.array([0,0,-.45]); ax/=np.linalg.norm(ax,axis=1)[:,None]; q=np.cross(ax,nr); q/=np.linalg.norm(q,axis=1)[:,None]+1e-9; R=np.stack([q,np.cross(ax,q),ax],2); L=g.uniform(.28,.52,n); f=solid(1,p+ax*(L*.45)[:,None],1,R,(1,1,1),.8,0,0,.15); f[:,13]=.10; f[:,14]=.07; f[:,15]=L; f[:,27:30]=np.array(FUR)*g.uniform(.72,1.05,n)[:,None]; o.append(f); return np.concatenate(o)
def yeti(t,L=(-3.3,3.6,-.4),Rr=(3.3,3.6,-.4),lean=0,up=1,cl=.3,cr=.3,**kw):
    b=.07*math.sin(t*1.3); y=YY-1.2*lean; o=[E_((0,y+.9,-.3+b),(3.0,2.1,3.0),FUR,.85),_fur((0,y+.9,-.3+b),(3.0,2.1,3.0),1150,2,.58,.125,-.75,1,lambda d:(d[:,1]>.55),.7,FUR,t),E_((0,y-.95,-.5+b),(1.5,.55,1.55),SKN,.65)]
    o+=[yarm(-1,L,b,t),yarm(1,Rr,b,t),paw(L,1.25,cl),paw(Rr,1.25,cr),yhead((0,y-.55,3.75+b-.45*lean),t,size=1.32,pitch=.05+.14*lean,**kw)]; return shift(np.concatenate(o),(0,0,-10*(1-up)))
# ---- the board: five blocks of ice with a card in each
BS=1.36; BYY,BZZ=2.9,-.22
def bpos(k): return V3((k-2)*1.02,BYY,BZZ)
def iceblock(p,s=1,seed=0,crack=0): 
    g=np.random.default_rng(seed); p=np.asarray(p,float); o=[B_x(p+[0,.16,0],(.50*s,.17*s,.72*s),(.20,.50,.74),.10,0,.05,1,r=.06),B_x(p+[0,.02,0],(.50*s,.06*s,.72*s),(.34,.66,.88),.12,0,.03,1,r=.05)]
    for k in range(5): o.append(E_(p+V3(g.uniform(-.5,.5)*s,-.02,(.72 if k<3 else -.72)*s),(g.uniform(.12,.26)*s,.16*s,g.uniform(.07,.13)*s),SNW,.9))
    return np.concatenate(o)
def bcard(k,ix,flip=1,p=None): R=rot('z',np.array(PI*(1-flip)))@RX; p=bpos(k)-V3(0,.10+.35*math.sin(PI*min(1,max(0,flip))),0) if p is None else p; a=cards([p],R[None],[ix],BS,.045); return a
def shards(p,t,t0,n=46,seed=1,s=1,v=5):
    w=t-t0
    if not 0<w<1.6: return np.zeros((0,NP),np.float32)
    g=np.random.default_rng(seed); d=g.normal(0,1,(n,3)); d[:,1]=-np.abs(d[:,1]); q=np.asarray(p)+d*[.42,.1,.55]+(d*[1,1,.8]+[0,0,.9])*v*w*.6; q[:,2]-=5.5*w*w; m=q[:,2]>SNZ-.2; a=solid(0,q,1,eul(*(d*5*w+g.uniform(0,6,(n,3))).T),(.40,.72,.92),.12,0,.04,1); u=g.uniform(.05,.17,n)*s*max(0,1-w/1.6)**.4; a[:,13]=u; a[:,14]=u*.5; a[:,15]=u*1.5; return a[m]
def cabin(p,t=0,col=(.60,.03,.04),who=None,s=1,suit=0):
    o=[B_x((0,0,0),(.95,.62,.70),col,.35,0,0,.6,r=.16),B_x((0,-.02,.16),(.82,.63,.30),(1,.66,.28),.5,0,1.1,r=.05),B_x((0,0,.76),(1.0,.67,.07),SNW,.9),B_x((0,0,-.40),(.97,.64,.05),(.85,.80,.72),.4),limb((0,0,.8),(0,0,1.9),.05,.05,IR_,.4,1,8),B_x((0,0,1.95),(.30,.10,.09),IR_,.4,1)]+[B_x((x,-.64,.16),(.03,.02,.30),col,.4) for x in(-.82,-.28,.28,.82)]
    o.append(cards([[0,-.67,-.12]],RX[None],[suit*13],.42,.012)); return shift(turn(scale(np.concatenate(o),s),rot('y',np.array(.05*math.sin(t*1.6+p[0])))),p)
def snowman(P,s=1,lit=None,off=None,ang=None,dead=None):   # many snowmen; off: heads fly
    n=len(P); o=[]; z=lambda h: np.array([0,0,h*s]); W=lambda c,h,col,ro=.9,me=0: solid(1,c,h,None,col,ro,me)
    o+=[W(P+z(.34),tuple(v*s for v in(.42,.42,.38)),SNW),W(P+z(.86),tuple(v*s for v in(.31,.31,.29)),SNW)]
    for q in(.78,.94): o.append(W(P+z(q)+[0,-.30*s,0],(.035*s,)*3,(.02,.02,.025)))
    H=P+z(1.28) if off is None else P+z(1.28)+off; A=np.zeros((n,3)) if ang is None else ang; R=eul(*A.T); g=lambda v: H+np.einsum('nij,j->ni',R,np.array(v)*s)
    o.append(W(H,(.235*s,)*3,SNW)); o.append(solid(2,g((0,0,.20)),(.25*s,.25*s,.018*s),R,(.03,.03,.04),.6)); o.append(solid(2,g((0,0,.34)),(.16*s,.16*s,.14*s),R,(.03,.03,.04),.6)); r=solid(2,g((0,0,.245)),(.168*s,.168*s,.035*s),R,(.70,.03,.05),.5); o.append(r); o.append(solid(1,g((0,-.30,0)),(.04*s,.13*s,.04*s),R,(1,.30,.04),.6))
    for q in(-1,1): e=solid(1,g((q*.085,-.215,.07)),(.032*s,)*3,R,(.02,.02,.02),.4); o.append(e)
    if dead is not None:
        for a in o[:5]: a[:,27:30]*=(1-.72*dead[:,None])
    return np.concatenate(o)

def hook(top,p,s=1,sw=0):   # a steel fishing hook on a line; p is where the bend sits
    p=np.asarray(p,float); P=spline([(0,0,1.15*s),(0,0,.55*s),(0,0,.05*s),(.12*s,0,-.26*s),(.38*s,0,-.32*s),(.58*s,0,-.12*s),(.60*s,0,.14*s)],26); a=[_tube(P,np.linspace(.070,.045,len(P))*s,(.62,.66,.72),.15,1),limb((.60*s,0,.12*s),(.50*s,0,.36*s),.05*s,.008*s,(.62,.66,.72),.15,1,7),limb((.56*s,0,.22*s),(.70*s,0,.08*s),.03*s,.008*s,(.62,.66,.72),.15,1,5),E_((0,0,1.2*s),(.10*s,)*3,(.62,.66,.72),.15,1)]; a=shift(turn(np.concatenate(a),rot('y',np.array(float(sw)))),p); return np.concatenate([a,limb(p+V3(1.2*s*math.sin(sw),0,1.2*s*math.cos(sw)),top,.014,.014,(.85,.88,.92),.4,0,30)])
