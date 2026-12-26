"""The Wild West at a blood-red sunset: a giant skeleton gunslinger deals, a ghost train on roulette wheels, a ghost town, graves."""
from tomb import *
import tomb as _tb
WZ=-1.75; BONE=(.80,.70,.52); WOOD=(.23,.105,.042); WOOD2=(.115,.050,.022); ROCK=(.46,.135,.050)
WFL=np.array([1,.34,.150,.062,.92,0,WZ,1.2,0,0,0,0],np.float32); WF=(.0062,(.40,.100,.045),(.050,.016,.050))
def wenv(k=1): return env((.016*k,.008*k,.050*k),(.85*k,.190*k,.040*k),[((0,1,.10),24,(1.3*k,.42*k,.10*k),.6),((-.5,-.8,.6),24,(.75*k,.62*k,.60*k),.2),((1,-.2,.4),20,(.45*k,.30*k,.75*k),.2)],1,8)
def sun(z=9,r=27,y=150,em=1.7,col=(1,.50,.13)): return solid(2,[[0,y,z]],(r,r,.1),RX[None],col,emis=em)
def wl(k=1,key=1,rim=1): return [light((0,46,17),4,(1,.42,.13),9500*k*rim),light((-5.0,-5,6.5),.7,(1,.80,.62),105*k*key),light((6.5,1,6),1,(.50,.38,1),88*k*key),light((-9,15,5),1,(1,.34,.10),300*k*rim),light((9,15,5),1,(1,.34,.10),300*k*rim)]
def skull(pos,t=0,glow=1,blink=0,jaw=0,look=0,narrow=.3,size=1,yaw=0,pitch=0,dark=1,hat=1,eye=(1,.17,.02)):
    """bone head under a wide black hat; ember eyes deep in the sockets. faces -y"""
    B=tuple(v*dark for v in BONE); BK=(.010,.006,.005); L=(.050*dark,.028*dark,.022*dark); GD=tuple(v*dark for v in GO_); o=[]
    o+=[E_((0,.12,.42),(1.12,1.22,1.05),B,.55),E_((0,-.42,-.10),(.86,.66,.62),B,.55),E_((0,-.62,-.52),(.56,.46,.34),B,.55)]
    for s in(-1,1): o+=[E_((s*.66,-.58,-.20),(.27,.40,.15),B,.55,R=rot('z',np.array(s*.55))),E_((s*.44,-.88,.17),(.335,.30,.315),BK,.9),E_((s*.44,-1.075,.17),(.150,.10,.150*(1-.93*blink)),eye,.4,0,2.0*glow),E_((s*.44+.05*look,-1.165,.17),(.045,.03,.060*(1-.9*blink)),(1,.48,.08),.4,0,2.6*glow),E_((s*.45,-.92,.47-.13*narrow),(.42,.34,.14),B,.55,R=rot('y',np.array(-s*(.10+.42*narrow)))),E_((s*.095,-1.03,-.20),(.085,.12,.16),BK,.9,R=rot('y',np.array(s*.28)))]
    J=[]
    for k in range(8): x=(k-3.5)*.125; y=-1.06+.55*x*x; o.append(B_x((x,y,-.67),(.054,.055,.105),tuple(v*1.05 for v in B),.35,co=.5,r=.03)); J.append(B_x((x*.94,y+.03,-.90),(.051,.055,.095),tuple(v*1.05 for v in B),.35,co=.5,r=.03))
    J+=[E_((0,-.64,-1.14),(.50,.44,.21),B,.55)]+[E_((s*.55,-.34,-.88),(.15,.24,.42),B,.55,R=rot('x',np.array(-.35))) for s in(-1,1)]; o.append(E_((0,-.72,-.80),(.42,.30,.26),BK,.9)); o.append(turn(np.concatenate(J),rot('x',np.array(.42*jaw)),(0,.1,-.55)))
    if hat:
        H=[]; f=lambda x,y: .03+.052*np.abs(x)**2.35-.030*np.abs(y)**2.1
        for rr,n in((1.30,46),(1.52,54),(1.74,62),(1.96,70),(2.14,76)):
            a=np.arange(n)*2*PI/n; x=np.cos(a)*rr*1.14; y=np.sin(a)*rr*.98; gx=(f(x+.02,y)-f(x-.02,y))/.04; gy=(f(x,y+.02)-f(x,y-.02))/.04; nn=np.stack([-gx,-gy,0*x+1],1); nn/=np.linalg.norm(nn,axis=1)[:,None]; tx=np.stack([-np.sin(a),np.cos(a),0*a],1); tx-=nn*(tx*nn).sum(1)[:,None]; tx/=np.linalg.norm(tx,axis=1)[:,None]; H.append(solid(1,np.stack([x,y,f(x,y)],1),(.20,.19,.042),np.stack([tx,np.cross(nn,tx),nn],2),L,.75))
        for k in range(26): q=k/25; w=1.14-.16*q-.10*max(0,q-.7)*3; H.append(C_((0,.02,.10+1.10*q),(w,w*.97*(1-.10*q),.0222),L,.75))
        H+=[C_((0,0,.02),(1.36,1.25,.05),L,.75),E_((-.42,.0,1.22),(.42,.86,.20),L,.75),E_((.42,.0,1.22),(.42,.86,.20),L,.75),C_((0,.02,.20),(1.165,1.135,.135),(.42*dark,.012,.015),.5)]
        for k in range(-3,4): H.append(C_((math.sin(k*.33)*1.18,.02-math.cos(k*.33)*1.15,.20),(.105,.105,.03),GD,.25,1,R=rot('z',np.array(k*.33))@rot('x',np.array(PI/2))))
        H=np.concatenate(H); o.append(shift(turn(H,rot('x',np.array(.13))),(0,-.02,.86)))
    a=np.concatenate(o); a=turn(a,rot('z',np.array(float(yaw)))@rot('x',np.array(float(pitch)))); return shift(scale(a,size),pos)
def bhand(p,fwd=(0,-1,0),side=1,s=1,curl=.3):   # a hand of bones
    f=np.asarray(fwd,float); f/=np.linalg.norm(f); x=np.cross(f,(0,0,1.)); x/=np.linalg.norm(x); u=np.cross(x,f); p=np.asarray(p,float); o=[E_(p,(.24*s,.24*s,.15*s),BONE,.55)]
    for k in range(5):
        a=(k-2)*.30; d=f*math.cos(a)+x*math.sin(a); L=(.30,.36,.40,.36,.26)[k]*s if side>0 else (.26,.36,.40,.36,.30)[k]*s; q0=p+d*.18*s; q1=q0+d*L+u*.05*s; q2=q1+(d*(1-curl)-u*curl)*L*.9; q3=q2+(d*(1-curl*1.6)-u*curl*1.7)*L*.65
        for a_,b_,r in((q0,q1,.070),(q1,q2,.060),(q2,q3,.050)): o.append(limb(a_,b_,r*s,r*.8*s,BONE,.55,0,4)); o.append(E_(b_,(r*1.25*s,)*3,BONE,.55))
    return np.concatenate(o)
def arm_(sh,el,wr,s=1): return np.concatenate([limb(sh,el,.30*s,.24*s,(.060,.022,.018),.9,0,12),limb(el,wr,.25*s,.17*s,(.060,.022,.018),.9,0,12),E_(el,(.27*s,)*3,(.060,.022,.018),.9),limb(V3(*wr)-(V3(*wr)-V3(*el))*.05,V3(*wr)+(V3(*wr)-V3(*el))*.06,.11*s,.10*s,BONE,.55,0,5)])
SY=8.6; SS=1.42
def gunman(t,fan=None,flip=0,lean=0,look=0,yaw=0,glow=1,blink=0,jaw=0,narrow=.35,up=1,lift=0,ghalo=0,fs=1.18,back=()):
    """the dealer: coat, red bandana, skull, two bone hands around a fan of five cards. fan: card ids; flip: 0 backs .. 1 faces (one or five numbers)"""
    b=.05*math.sin(t*1.5); z0=-9*(1-up); y=SY-1.6*lean; C=(.070,.026,.022); o=[E_((0,y+1.0,-.7),(3.0,1.7,2.4),C,.9),E_((0,y+.75,1.55+b),(2.55,1.25,.95),C,.9),E_([[-2.15,y+.6,1.45+b],[2.15,y+.6,1.45+b]],(.85,.85,.75),C,.9)]
    g=np.linspace(0,1,15)
    for q in range(5): a=(q-2)*.36; o.append(E_((math.sin(a)*1.25,y+.35-math.cos(a)*1.0,1.92+b-.10*abs(q-2)),(.50,.34,.34),(.50,.018,.016),.8,R=rot('z',np.array(a))))
    o.append(E_((0,y-.95,1.40+b),(.55,.24,.62),(.45,.015,.014),.8))
    for k in range(7): o.append(C_((0,y-.98-.02*k,.35-.38*k+b),(.10,.10,.03),GO_,.25,1,R=rot('x',np.array(PI/2))))
    hd=V3(0,y-.25,3.72+b-.55*lean); o.append(skull(hd,t,glow,blink,jaw,look,narrow,SS,yaw,.10+.10*lean))
    if fan is not None:
        fl=np.broadcast_to(np.asarray(flip,float),5); c=V3(0,y-3.0,.78+lift+b*.6)
        for k in range(5): a=(k-2)*.215; R=rot('y',np.array(a))@rot('z',np.array(PI*(1-fl[k])))@RX; p=c+V3(math.sin(a)*2.35,-.035*k,math.cos(a)*2.35-2.35); q=cards([p],R[None],[fan[k]],fs,.014); o.append(q)
        for s in(-1,1): w=c+V3(s*1.42,-.02,-.62); o+=[arm_((s*2.35,y+.3,1.2+b),(s*2.75,y-1.5,-.35),w+V3(s*.30,.35,-.10),1.0),bhand(w,(-s*.86,-.12,.42),s,.92,.35)]
    return shift(np.concatenate(o),(0,0,z0))
gw_=np.random.default_rng(21)
def mesa(x,y,r,h,seed=0):
    g=np.random.default_rng(seed); n=7; o=[]
    for k in range(n): q=k/(n-1); rr=r*(1.55-1.0*q**.45) if k<3 else r*(.98-.05*(k-3)+g.uniform(-.05,.05)); c=(1.0,.78,1.12,.70,1.0,.82,1.1)[k]; o.append(C_((x,y,WZ+h*(k+.5)/n),(rr,rr*.75,h/n/2*1.04),tuple(v*c for v in ROCK),.92))
    return np.concatenate(o)
MESA=np.concatenate([mesa(-25,58,7,17,1),mesa(27,66,8,22,2),mesa(-44,88,12,20,3),mesa(50,98,12,17,4),mesa(-15,104,5,24,5),mesa(18,112,6,15,6)])
def cactus(x,y,h=2.4): c=(.055,.105,.045); o=[limb((x,y,WZ),(x,y,WZ+h),.24,.20,c,.8,0,12),E_((x,y,WZ+h),(.21,.21,.22),c,.8)]; o+=sum([[limb((x,y,WZ+h*z),(x+s*.62,y,WZ+h*z+.05),.15,.14,c,.8,0,6),limb((x+s*.62,y,WZ+h*z),(x+s*.62,y,WZ+h*z+.75),.15,.12,c,.8,0,7)] for s,z in((-1,.42),(1,.58))],[]); return np.concatenate(o)
def house(s,y,w=3.0,h=4.4,seed=0):   # false-front saloon houses facing the street
    g=np.random.default_rng(seed); x=s*7.6; col=[WOOD,(.17,.085,.05),(.25,.10,.06),(.13,.09,.075)][seed%4]; fx=x-s*1.9; o=[B_x((x,y,WZ+h*.42),(1.8,w,h*.42),col,.85),B_x((fx,y,WZ+h*.5),(.10,w+.08,h*.5),col,.85),B_x((fx-s*.02,y,WZ+h+.05),(.17,w+.18,.13),WOOD2,.8),B_x((fx-s*.85,y,WZ+2.15),(.95,w+.1,.06),WOOD2,.8),B_x((fx-s*.85,y,WZ+.12),(.95,w+.1,.12),WOOD2,.8)]
    for q in np.linspace(-w,w,4): o.append(B_x((fx-s*1.65,y+q,WZ+1.15),(.075,.075,1.0),WOOD2,.8))
    for q in(-w*.55,w*.55): o+=[B_x((fx-s*.10,y+q,WZ+1.15),(.05,.42,.52),(1,.56,.16),.6,0,1.5),B_x((fx-s*.10,y+q,WZ+3.05),(.05,.38,.48),(1,.56,.16),.6,0,1.0),B_x((fx-s*.14,y+q,WZ+1.15),(.05,.03,.55),WOOD2,.8),B_x((fx-s*.14,y+q,WZ+3.05),(.05,.03,.5),WOOD2,.8)]
    R=rot('z',np.array(-s*PI/2))@RX; k=cards([[fx-s*.18,y,WZ+3.25]],R[None],[int(g.integers(0,52))],1.25,.03); k[:,27:30]=(.85,.62,.36); o.append(k); return np.concatenate(o)
TOWN=np.concatenate([house(s,y,3.0,4.0+((i*7+int(s)*3)%5)*.42,i+(s>0)*3) for s in(-1,1) for i,y in enumerate(np.arange(1.5,34,6.7))]+[cactus(-5.0,20,2.6),cactus(5.2,27,3.2)])
def dust_(t,n=420,k=1,b=(9,14,4),c=(0,6,1.2)): g=np.random.default_rng(5); p=g.uniform(-1,1,(n,3))*b; p[:,0]=(p[:,0]+t*g.uniform(1.2,3.2,n)+b[0])%(2*b[0])-b[0]; p[:,2]+=.25*np.sin(t*1.3+p[:,1]); return pts(p+np.asarray(c),.016,np.array([1.7,.75,.28])*(.15+.45*g.uniform(0,1,n))[:,None]*k)
def weed(p,r=.55,a=0): 
    o=[]; g=np.random.default_rng(2)
    for k in range(9): th=np.linspace(0,2*PI,22); rr=r*g.uniform(.75,1); R=eul(*g.uniform(0,6.3,3)); P=np.stack([np.cos(th)*rr,np.sin(th)*rr*g.uniform(.8,1),.12*r*np.sin(th*3)],1)@R.T; o.append(_tube(P,.018,(.42,.23,.09),.9))
    return shift(turn(np.concatenate(o),rot('y',np.array(float(a)))),p)
def wtable(r=TR_): a=ptable(r); a[0,27:30]=(.012,.105,.050); a[1:,27:30]*=np.array([1.1,.9,.8]); return a
# ---- the ghost train: boiler, stack, lamp, and roulette wheels that really turn
def wheel_(p,r,a):
    n=18; th=np.arange(n)*2*PI/n+a; Rr=np.stack([rot('y',np.array(-q)) for q in th]); o=[C_(p,(r,r,.10),(.10,.035,.018),.3,0,0,1,R=rot('x',np.array(PI/2))),C_(np.asarray(p)-[0,.10,0],(r*.55,r*.55,.05),WOOD,.35,co=1,R=rot('x',np.array(PI/2))),C_(np.asarray(p)-[0,.16,0],(r*.16,r*.16,.10),GO_,.2,1,R=rot('x',np.array(PI/2)))]
    q=np.asarray(p)+np.stack([np.cos(th)*r*.78,0*th-.105,np.sin(th)*r*.78],1); s=solid(0,q,(r*.18,.035,r*.115),Rr,(1,1,1),.35,coat=1); s[:,27:30]=np.where((np.arange(n)%2)[:,None],np.array([.62,.012,.02]),np.array([.012,.010,.010])); s[0,27:30]=(.01,.30,.09); o.append(s); m=36; h=np.arange(m)*2*PI/m; o.append(solid(1,np.asarray(p)+np.stack([np.cos(h)*r,0*h-.06,np.sin(h)*r],1),(.09*r,.07,.07*r),color=GO_,rough=.25,metal=1)); o.append(E_(np.asarray(p)+[math.cos(-a*1.7)*r*.6,-.17,math.sin(-a*1.7)*r*.6],(.07*r,)*3,(.95,.95,.92),.2)); return np.concatenate(o)
def train(x,t,cars=3):   # nose toward +x at x
    IR=(.030,.026,.030); RXy=rot('y',np.array(PI/2)); a=-x/1.05; o=[C_((x-3.0,0,1.95),(1.02,1.02,2.7),IR,.28,.7,R=RXy),E_((x-.32,0,1.95),(.30,.98,.98),IR,.28,.7),C_((x-.9,0,3.55),(.26,.26,.75),IR,.4,.5),C_((x-.9,0,4.35),(.52,.52,.16),IR,.4,.5),E_((x-2.5,0,2.95),(.42,.42,.42),GO_,.22,1),B_x((x-6.3,0,2.45),(1.05,1.15,1.65),(.20,.014,.014),.35,co=1),B_x((x-6.3,0,4.2),(1.3,1.35,.10),IR,.5),B_x((x-6.3,-1.17,2.95),(.55,.03,.55),(1,.50,.12),.6,0,2.2),B_x((x-3.3,0,.80),(4.0,.80,.14),(.20,.014,.014),.35,co=1)]
    for k in range(5): o.append(C_((x-1.0-1.05*k,0,1.95),(1.045,1.045,.06),GO_,.22,1,R=RXy))
    for k in range(7): y=(k-3)*.27; o.append(limb((x+.35,y,1.0),(x+1.35-abs(y)*.55,y*.95,.12),.055,.055,GO_,.25,1,10))
    o.append(shift(turn(skull((0,0,0),t,1.3,0,.35+.3*math.sin(t*9),0,.7,.78,hat=0),rot('z',np.array(PI/2))),(x+.35,0,2.15)))
    for q,r in((-1.4,.62),(-3.3,1.0),(-5.4,1.0),(-7.0,.62)): o.append(wheel_((x+q,-1.0,r+.02),r,a/r))
    for c in range(cars):
        X=x-11.2-7.2*c; o+=[B_x((X,0,2.35),(3.15,1.15,1.35),(.085,.022,.030) if c%2 else (.030,.050,.045),.4,co=1),B_x((X,0,3.80),(3.3,1.3,.12),IR,.5),B_x((X,-1.17,1.35),(3.15,.03,.07),GO_,.3,1),B_x((X,-1.17,3.45),(3.15,.03,.07),GO_,.3,1)]
        for k in range(5): o.append(cards([[X+(k-2)*1.18,-1.19,2.42]],RX[None],[int((c*13+k*11+7)%52)],1.55,.03)); o[-1][:,27:30]=(1,.72,.38); o[-1][:,32]=.35
        for q in(-2.1,2.1): o.append(wheel_((X+q,-1.0,.64),.62,a/.62))
    return shift(np.concatenate(o),(0,0,WZ+.12))
def smoke(x,t,n=34,v=17,y=0):   # clay puffs from the stack; every puff keeps its own shape
    g=np.random.default_rng(3).normal(0,1,(400,3)); c=math.floor(t*11); i=np.arange(n); w=(t*11-c+i)/11; u=w/(n/11); q=g[(c-i)%400]; p=np.stack([x-.9-v*w+q[:,0]*.2,y+q[:,1]*.22*(1+3*u),WZ+4.8+3.6*u**.6+q[:,2]*.25],1); a=solid(1,p,1,None,(.50,.25,.16),.95); s=(.30+1.75*u**.7)*(1+.2*q[:,2]); a[:,13]=s*1.15; a[:,14]=s; a[:,15]=s*.85; return a
def twister(x,y,t,n=190,k=1,h=9,gold=0):   # a dust devil made of cards
    g=np.random.default_rng(14); u=(g.uniform(0,1,n)+t*.16*g.uniform(.7,1.3,n))%1; a=g.uniform(0,6.3,n)+t*(7.5-3.5*u); rr=(.30+2.0*u**1.3)*g.uniform(.75,1.2,n)*k; P=np.stack([x+np.cos(a)*rr+.35*np.sin(t*1.7+u*4)*u,y+np.sin(a)*rr,WZ+.2+h*u],1); R=eul(g.uniform(0,6,n)+t*5,g.uniform(0,6,n)+t*3,a); o=cards(P,R,g.integers(0,52,n),.62,.01); m=1500; u2=(g.uniform(0,1,m)+t*.3)%1; a2=g.uniform(0,6.3,m)+t*(9-4*u2); r2=(.25+2.1*u2**1.3)*g.uniform(.6,1.25,m)*k; q=np.stack([x+np.cos(a2)*r2+.35*np.sin(t*1.7+u2*4)*u2,y+np.sin(a2)*r2,WZ+h*u2],1); return o,pts(q,.030,np.array([1.3,.52,.18])*.30*k)
def grave(p,h=.42,cross=0): p=np.atleast_2d(p); return np.concatenate([B_x(p+[0,0,h*.8],(h*.62,.09,h*.8),(.20,.155,.15),.9,r=.02),C_(p+[0,0,h*1.6],(h*.62,h*.62,.09),(.20,.155,.15),.9,R=np.stack([rot('x',np.array(PI/2))]*len(p)))])
