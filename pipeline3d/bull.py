"""Wall Street in a storm, built out of cash: towers of money, a giant chart in the sky, flying bills and a huge golden-horned bull in a pinstripe suit."""
import os,subprocess
from snow import *
from dragon import _tube
if not os.path.exists(HERE+'/tex/n_youh.png'): subprocess.check_call(['python3',HERE+'/bull_tex.py'])
CZ=-1.75; T_={k:tex(f'{HERE}/tex/{k}.png') for k in ('nback','n_you','n_youh','n_leo','n_leoh','n_max','n_maxh','tow0','tow1','tow2','bq','b7')}
FUR=(.050,.026,.018); FU2=(.022,.012,.009); SUT=(.014,.022,.070); SHR=(.80,.78,.74); TIE=(.62,.012,.022); HOO=(.018,.014,.012); NOS=(.115,.045,.040); EYE=(1,.13,.015); GRC=(.03,1,.22); RDC=(1,.05,.03); MAR=(.020,.022,.030)
BFL=np.array([1,.020,.024,.034,.22,.22,CZ,1.0,0,0,0,0],np.float32); BFG=(.0105,(.045,.075,.130),(.030,.060,.055))
def benv(k=1,h=0): return env((.016*k+.35*h,.030*k+.42*h,.068*k+.6*h),(.022*k+.2*h,.050*k+.25*h,.060*k+.35*h),[((-.5,-.8,.55),24,(1.1*k,1.05*k,1.0*k),.2),((-1,.15,.25),20,(.25*k,1.3*k,.65*k),.2),((1,.15,.25),20,(1.7*k,.30*k,.22*k),.2)],.5)
def bl_(t=0,k=1,key=1,h=0): return [light((-4.2,-5.0,6.4),.7,(1,.90,.76),100*k*key),light((-9,7.5,8),1,(.16,.85,.55),330*k),light((9,7.5,8),1,(1,.20,.13),330*k),light((0,17,15),1.4,(.45,.65,1),900*k+16000*h),light((4,-5,.6),.8,(1,.70,.35),20*k*key)]
def box_t(p,h,tx_,R=None,col=(1,1,1),side=(.10,.16,.12),ro=.6,coat=0,r=.01,back=None,em=0):
    a=solid(0,[p],h,None if R is None else np.asarray(R)[None],col,ro,0,em,coat,r); a[:,17]=tx_; a[:,20]=a[:,21]=1; a[:,18]=a[:,19]=0; a[:,22]=tx_ if back is None else back; a[:,23]=a[:,24]=0; a[:,25]=a[:,26]=1; a[:,34:37]=side; return a
BW,BH=.70,.30
def bill(p,R,tx_='nback',s=1,g=0,col=(1,.62,.14),tint=(1,1,1),ex=.035):
    a=box_t(p,(BW*s,BH*s,.007*s),T_[tx_],R,tint,(.45,.55,.40),.6,.15,.02*s,T_['nback'])
    if g<=.02: return a
    R=np.asarray(R); h=solid(0,[np.asarray(p)+R[:,2]*.014*s*(1 if R[1,2]>0 else -1)],(BW*s+ex,BH*s+ex,.005),R[None],col,.5,0,2.0*g); h[:,16]=.04*s; return np.concatenate([a,h])
def bills(P,Rs,s=1,tint=(1,1,1)):   # many at once, seen from both sides
    n=len(P); a=solid(0,P,1,Rs,tint,.6,0,0,.1); s=np.broadcast_to(s,(n,)); a[:,13]=BW*s; a[:,14]=BH*s; a[:,15]=.006; a[:,16]=.01; a[:,17]=a[:,22]=T_['nback']; a[:,18]=a[:,19]=a[:,23]=a[:,24]=0; a[:,20]=a[:,21]=a[:,25]=a[:,26]=1; a[:,34:37]=(.45,.55,.40); return a
def qblock(p,s,tx_='bq',R=None,g=1.0): a=box_t(p,(s,s,s*.5),T_[tx_],RX if R is None else R,(1,1,1),(.02,.06,.10) if tx_=='bq' else (.30,.01,.02),.3,1,s*.16); a[:,32]=0; return a
gt=np.random.default_rng(41)
def street():
    o=[]
    for s in(-1,1):
        for k,(x,y,w,h) in enumerate(((7.2,9,2.1,9.5),(8.6,15.5,2.5,15),(7.4,22,2.2,12),(10.5,28,3.2,21),(15.5,20,3.4,17),(19,30,4.0,25),(13.0,38,3.6,19))): o.append(box_t((s*(x+gt.uniform(0,.6)),y,CZ+h),(w,h,1.9),T_[f'tow{(k+(s>0))%3}'],rot('z',np.array(-s*(.80 if k<3 else .34)))@RX,(.47,.56,.52),(.020,.050,.036),.6))
    y=35; o+=[B_x((0,y+1,CZ+.5),(8.6,3,.5),MAR,.4),B_x((0,y+1.4,CZ+1.3),(7.9,2.4,.35),(.30,.31,.34),.6),B_x((0,y+3,CZ+7),(7,1,5.6),(.05,.055,.07),.7),B_x((0,y+.4,CZ+13.0),(7.9,1.5,.75),(.42,.42,.44),.6)]   # an old exchange: steps, columns, roof
    for k in range(6): x=(k-2.5)*2.6; o+=[C_((x,y,CZ+7.0),(.66,.66,5.3),(.46,.46,.47),.55),B_x((x,y,CZ+12.1),(.90,.90,.25),(.46,.46,.47),.55),B_x((x,y,CZ+1.85),(.90,.90,.25),(.46,.46,.47),.55)]
    for s in(-1,1): o.append(B_x((s*3.85,y+.4,CZ+15.2),(4.4,1.3,.35),(.42,.42,.44),.6,R=rot('y',np.array(s*.36))))
    return np.concatenate(o)
STREET=street()
gq=np.random.default_rng(4); CN=34; _o=np.cumsum(gq.normal(.10,.95,CN)); _o=(_o-_o.min())/(_o.max()-_o.min())*7
def chart(t,k=1,crash=0):   # glowing candles across the sky
    x=(np.arange(CN)-(CN-1)/2)*.95; o=_o+.35*np.sin(t*1.6+np.arange(CN)*.9); o=o*(1-crash)-crash*np.arange(CN)*.12; c=np.roll(o,-1); c[-1]=o[-1]+1.0*math.sin(t*3); lo,hi=np.minimum(o,c),np.maximum(o,c); m=(lo+hi)/2; h=np.maximum((hi-lo)/2,.16); up=c>=o; P=np.stack([x,0*x+33.2,m+15.5],1); col=np.where(up[:,None],np.array(GRC),np.array(RDC)); a=solid(0,P,1,None,(1,1,1),.5,0,1.5*k); a[:,13]=.33; a[:,14]=.2; a[:,15]=h; a[:,16]=.04; a[:,27:30]=col; b=a.copy(); b[:,13]=b[:,14]=.055; b[:,15]=h+.55+.3*np.sin(np.arange(CN)*2.1); return np.concatenate([a,b])
gm=np.random.default_rng(19)
def cashrain(t,n=46,box=(8.5,9,8),c=(0,9,4),v=1.1,s=1,up=0):
    g=np.random.default_rng(19); b=g.uniform(-1,1,(n,3)); z=(b[:,2]-(t*v*(.6+.4*b[:,0])/box[2])*(1-2*up)+1)%2-1; P=np.asarray(c)+np.stack([b[:,0]*box[0]+.5*np.sin(t*1.3+b[:,1]*9),b[:,1]*box[1],z*box[2]],1); E=b*3+t*np.array([1.3,.9,.7])*(.5+b[:,:1]**2); m=P[:,2]>CZ+.05; return bills(P[m],eul(*E[m].T),.62*s)
def rain(t,k=1,n=420): g=np.random.default_rng(9); b=g.uniform(0,1,(n,3)); z=(b[:,2]-t*1.9*(1+.2*b[:,0]))%1; return pts(np.stack([b[:,0]*18-9-z*.8,b[:,1]*17-1,CZ+z*12],1),.014,np.array([.55,.75,1.0])*(.55*k*b[:,1]+.2*k)[:,None])
def steam_(p,t,k=1,d=(0,-1,-.25),n=150,sd=0): g=np.random.default_rng(sd); u=(g.uniform(0,1,n)+t*1.25)%1; d=np.asarray(d,float); q=np.asarray(p)+d*(u*2.3)[:,None]+g.normal(0,1,(n,3))*(.06+.42*u)[:,None]; return pts(q,.15,np.array([.115,.12,.14])*(k*(1-u)**1.4*np.minimum(u*8,1))[:,None])
def bhead(pos,t=0,glow=1,blink=0,jaw=.2,look=0,narrow=.4,size=1,yaw=0,pitch=0,roll=0,dark=1,nos=.4,teeth=0,eye=EYE,wink=0):
    """Bull head, faces -y. nos: heat inside the nostrils. teeth: makes the grin glow"""
    D=lambda c: tuple(v*dark for v in c); S,S2=D(FUR),D(FU2); G=D(GO_); o=[E_((0,.25,.28),(.98,1.02,.98),S,.75),E_((0,-.42,.02),(.80,.95,.72),S,.75),E_((0,-1.02,-.34),(.63,.80,.54),S,.7),E_((0,-1.50,-.34),(.60,.38,.43),D(NOS),.28,0,0,.9),E_((0,-1.60,-.56),(.50,.30,.24),D(NOS),.3,0,0,.9)]
    g=np.random.default_rng(12)
    for k in range(38): a=g.uniform(-1,1,2); o.append(E_((a[0]*.50,-.38+.35*a[1]-.10*(1-a[0]**2),1.06-.20*a[0]**2+.14*a[1]),(.13,.13,.12),D((.030,.014,.010)),.8))
    for s in(-1,1):
        w=max(blink,wink*(s>0)); o+=[E_((s*.27,-1.80,-.28),(.155,.10,.125),(.004,.003,.003),.6,R=rot('y',np.array(s*.55))),E_((s*.275,-1.845,-.285),(.095,.045,.070),(1,.16,.02),.5,0,2.6*nos+1e-3,R=rot('y',np.array(s*.55))),E_((s*.74,-.15,.02),(.36,.55,.50),S,.75)]
        o+=[E_((s*.57,-.74,.42),(.275,.235,.235),(.006,.004,.004),.5),E_((s*.57,-.81,.42),(.235,.205,.195*(1-.93*w)),eye,.25,0,1.7*glow,1),E_((s*.57+.075*look,-.998,.42),(.105,.030,.062*(1-.9*w)),(.004,.002,.002),.3)]
        P=spline([(s*.14,-1.12,.50-.13*narrow),(s*.55,-1.03,.74-.08*narrow),(s*.98,-.55,.86+.14*narrow)],16); o.append(_tube(P,np.linspace(.15,.12,len(P)),S2,.75))
        H=spline([(s*.70,.20,.92),(s*1.28,.18,1.10),(s*1.85,-.02,1.28),(s*2.12,-.35,1.85),(s*1.98,-.62,2.42)],26); o.append(_tube(H,np.linspace(1,0,len(H))**.75*.30+.018,G,.17,1)); 
        for q in range(3): o.append(_tube(H[10+13*q:13+13*q],.305*(1-(10+13*q)/104)**.75+.022,D((.55,.32,.08)),.3,1))
        o+=[E_((s*1.22,.30,.52),(.46,.17,.22),S,.75,R=rot('y',np.array(s*.42))),E_((s*1.24,.17,.50),(.34,.09,.13),D((.22,.07,.06)),.6,R=rot('y',np.array(s*.42)))]
        for q in range(3): o.append(_tube(spline([(s*(.30+.14*q),-1.74+.14*q,-.50-.02*q),(s*(.40+.15*q),-1.60+.16*q,-.66),(s*(.44+.16*q),-1.42+.18*q,-.74)],7),.018,S2,.6))
    q=np.linspace(0,2*PI,70); o.append(_tube(np.stack([.27*np.sin(q),-1.90-.10*(1-np.cos(q))*.5+.05,-.62+.29*np.cos(q)],1),.052,G if teeth<=0 else GO_,.14,1,1.3*teeth))
    J=rot('x',np.array(.05+.50*jaw)); hg=V3(0,.05,-.45); TC=D((.86,.80,.66)) if teeth<=0 else (1,.80,.50); L=[E_((0,-.72,-.82),(.52,.92,.25),S,.7),E_((0,-1.30,-.78),(.44,.38,.24),D(NOS),.35,0,0,.8),E_((0,-.85,-.64),(.40,.78,.06),D((.15,.012,.018)),.5),E_((0,-.90,-.58),(.25,.62,.08),D((.55,.09,.09)),.35,0,0,.6)]; cu=lambda a,w,l:(w*math.sin(a),-.62-l*abs(math.cos(a))**.7)
    for k in range(11): a=(k-5)*.255; x,y=cu(a,.47,.98); L.append(B_x((x,y,-.585),(.056,.035,.10),TC,.25,0,0,.5,R=rot('z',np.array(a*.9)),r=.025)); x,y=cu(a,.53,1.06); o.append(B_x((x,y,-.70),(.060,.035,.125),TC,.25,0,0,.5,R=rot('z',np.array(a*.9)),r=.025))
    o.append(E_((0,-.90,-.62),(.50,.86,.07),D((.12,.01,.015)),.5)); o.append(shift(turn(shift(np.concatenate(L),-hg),J),hg))
    a=np.concatenate(o)
    if teeth>0: m=np.abs(a[:,27:30]-np.array(TC,np.float32)).sum(1)<1e-3; a[m,32]=1.7*teeth
    return shift(scale(turn(a,rot('z',np.array(float(yaw)))@rot('x',np.array(float(pitch)))@rot('y',np.array(float(roll)))),size),pos)
TY=9.2
HP=lambda t,lean=0,hx=0,hz=0: V3(hx,TY-1.3-2.4*lean,3.95+.05*math.sin(t*1.8)+hz-1.1*lean)
def hoof(p,s=1,pt=0): p=np.asarray(p,float); o=[C_(p+V3(0,.10,.02),(.34,.34,.10),GO_,.18,1,R=rot('x',np.array(1.3)))]+[E_(p+V3(q*.17,-.28,-.04),(.19,.34,.26),HOO,.25,0,0,1) for q in(-1,1)]; return np.concatenate(o)
def bull(t,lean=0,hx=0,hz=0,L=(-2.7,5.9,.2),Rr=(2.7,5.9,.2),x=0,z=0,size=1.22,**kw):
    b=.05*math.sin(t*1.8); H=HP(t,lean,hx,hz); c=V3(0,TY+.5-.9*lean,.9+b); o=[E_(c,(2.35,1.45,2.55),SUT,.6),E_(c+V3(0,-.15,-1.6),(1.9,1.4,1.7),SUT,.6),E_(c+V3(0,-.62,.75),(.62,.92,1.40),SHR,.7),_tube(np.stack([c+V3(0,.1,1.5),H+V3(0,.75,-.35)]),1.25,FUR,.75)]
    yf=lambda x_,z_: c[1]-1.45*math.sqrt(max(.02,1-(x_/2.35)**2-((z_-c[2])/2.55)**2))
    for s in(-1,1):
        o.append(_tube(spline([(s*.95,yf(.9,c[2]+1.55)-.05,c[2]+1.75),(s*.70,yf(.7,c[2]+.9)-.16,c[2]+.95),(s*.10,yf(.1,c[2]-.35)-.10,c[2]-.45)],26),np.linspace(.32,.12,53),(.008,.013,.045),.45,0,0,.3)); sh=c+V3(s*2.0,-.1,1.15); o.append(E_(sh,(.82,.90,.82),SUT,.6)); h=V3(*(L if s<0 else Rr)); e=(sh+h)/2+V3(s*.75,.35,-.55); o+=[limb(sh,e,.66,.52,SUT,.6,0,12),E_(e,(.52,.52,.52),SUT,.6),limb(e,h+V3(0,.30,0),.50,.36,SUT,.6,0,12),hoof(h)]
        for k in range(1,5): X=s*(.52+.40*k); Z=np.linspace(-1.35,1.5-.25*k,10); o.append(_tube(np.array([(X,yf(X,c[2]+z_)-.015,c[2]+z_) for z_ in Z]),.014,(.34,.38,.50),.6))
    ty=lambda z_: yf(0,c[2]+z_)-.62*.25; zt=[1.42,1.1,.6,.1,-.4,-.8]; T=np.array([(0,c[1]-1.50-.06*math.sin(k),c[2]+v) for k,v in enumerate(zt)]); o.append(E_(T[0],(.24,.16,.20),TIE,.4)); o.append(_tube(spline([tuple(v) for v in T[1:]],6),np.interp(np.linspace(0,1,25),[0,.8,1],[.14,.27,.05]),TIE,.4)); o.append(B_x(T[2]+V3(0,-.26,-.1),(.34,.03,.035),GO_,.15,1))
    o.append(bhead(H,t,size=size,pitch=.10+kw.pop('pitch',0),**kw)); return shift(np.concatenate(o),(x,0,z))
DESK=np.concatenate([B_x((0,5.0,-.62),(3.4,.95,.10),MAR,.10,0,0,1,r=.05),B_x((0,5.0,-.74),(3.45,1.0,.035),GO_,.2,1,r=.02),B_x((0,5.15,-1.3),(3.1,.7,.55),(.010,.014,.030),.35,0,0,.6),*[B_x((q*.9,4.43,-1.25),(.03,.02,.38),GO_,.2,1) for q in range(-3,4)]])
def bundle(p,s=1,yaw=0): R=rot('z',np.array(float(yaw))); p=np.asarray(p,float); o=[B_x(p,np.array([.42,.19,.10])*s,(.16,.36,.20),.7,R=R,r=.01),B_x(p,np.array([.09,.195,.104])*s,(.78,.72,.52),.6,R=R,r=.005)]; a=bill(p+V3(0,0,.102*s),R,'nback',.58*s); return np.concatenate(o+[a])
def pallet(p,n=3,m=2,h=4,s=1,sd=0): g=np.random.default_rng(sd); return np.concatenate([bundle(np.asarray(p)+np.array([(i-(n-1)/2)*.88,(j-(m-1)/2)*.42,.10+k*.205])*s,s,g.uniform(-.04,.04)) for i in range(n) for j in range(m) for k in range(h) if k==h-1 or j==0])
