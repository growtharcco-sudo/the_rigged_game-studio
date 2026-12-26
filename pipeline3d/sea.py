"""A storm at sea where every wave is made of casino chips, a pirate ship with a poker table on deck, and the kraken: the house."""
from dragon import *
from dragon import _tube
SZ=-3.2
g_=np.random.default_rng(3)
_hx=[];
for j in range(-16,118):
    y=j*.80*(1 if j<40 else 1+.012*(j-40)); w=17+.62*max(y,0)
    s=1.0 if y<22 else 1.0+.028*(y-22)
    for x in np.arange(-w,w,.92*s)+(.46*s if j%2 else 0): _hx.append((x,y,s))
_hx=np.array(_hx); HXC=g_.uniform(0,1,len(_hx)); HYW=g_.uniform(0,6.3,len(_hx))
def wave(x,y,t,k=1): return k*(.62*np.sin(.33*y+.10*x+t*1.25)+.40*np.sin(.52*x-.25*y+t*1.6+1)+.24*np.sin(.95*y+.6*x-t*2.2)+.10*np.sin(1.9*x-1.3*y+t*3.1))
def sea(t,k=1,hole=lambda x,y: (np.abs(x)<3.5)&(np.abs(y+.6)<8.6),dim=1,whirl=None):
    """chips ride the swell; crests turn to white foam. whirl=(x,y,strength) sucks the sea down into a funnel"""
    X,Y,S=_hx.T; m=np.ones(len(X),bool)
    if hole is not None: m&=~hole(X,Y)
    X,Y,S,c,yw=X[m],Y[m],S[m],HXC[m],HYW[m]; e=.05; h=wave(X,Y,t,k); dx=(wave(X+e,Y,t,k)-h)/e; dy=(wave(X,Y+e,t,k)-h)/e
    if whirl is not None:
        r=np.hypot(X-whirl[0],Y-whirl[1]); d=whirl[2]*np.exp(-(r/3.4)**2); h=h*(1-np.exp(-(r/5)**2)*.8)-d; q=d*2*r/3.4**2/np.maximum(r,.2); dx=dx+(X-whirl[0])*q; dy=dy+(Y-whirl[1])*q
    n=np.stack([-dx,-dy,np.ones(len(X))],1); n/=np.linalg.norm(n,axis=1)[:,None]; a=np.stack([np.cos(yw+t*.3),np.sin(yw+t*.3),0*yw],1); a-=n*(a*n).sum(1)[:,None]; a/=np.linalg.norm(a,axis=1)[:,None]; R=np.stack([a,np.cross(n,a),n],2)
    f=np.clip((h/k-.62+.35*c)*3.2,0,1) if k>0 else 0*h; base=np.array([.012,.10,.17])[None]*(1-c)[:,None]+np.array([.008,.045,.13])[None]*c[:,None]; col=(base*(1-f[:,None])+np.array([.62,.72,.78])*f[:,None])*dim
    o=chips(np.stack([X,Y,SZ+h],1),[tuple(v) for v in col],R,.50,.10); o[:,13:15]*=S[:,None]; return np.concatenate([o,solid(0,[[0,40,SZ-3.6]],(90,75,.1),color=(.004,.012,.022),rough=.3)])
WD=(.20,.085,.032); WD2=(.115,.045,.017)
def plank(c,h,col=WD,R=None,ro=.55): return box(np.atleast_2d(c),h,col,ro,coat=.25,R=None if R is None else R[None],r=.02)
def ship():
    o=[]; x=np.arange(-2.95,3.0,.36)
    for k,q in enumerate(x): o.append(plank((q,-.6,-1.85),(.172,7.6,.06),WD if k%2 else tuple(v*.82 for v in WD)))
    for s in(-1,1):
        o+=[plank((s*3.18,-.6,-2.35),(.14,7.7,.95),WD2),plank((s*3.18,-.6,-.98),(.13,7.7,.075),WD),solid(0,[[s*3.33,-.6,-1.75]],(.03,7.7,.07),color=GOLD,rough=.3,metal=1)]
        for y in np.arange(-7.6,7.2,.62): o.append(solid(1,[[s*3.18,y,-1.28],[s*3.18,y,-1.10],[s*3.18,y,-1.45]],[(.075,.075,.13),(.05,.05,.10),(.055,.055,.10)][0],color=WD,rough=.4,coat=.4))
    y=np.linspace(0,1,14)   # bow
    for s in(-1,1): 
        for i in range(13): a=V3(s*3.18*(1-y[i]**1.7),7.0+4.2*y[i],0); b=V3(s*3.18*(1-y[i+1]**1.7),7.0+4.2*y[i+1],0); c=(a+b)/2; d=b-a; L=np.linalg.norm(d)/2; Rz=rot('z',np.array(math.atan2(d[1],d[0]))); lift=.35*y[i]**2; o+=[plank((c[0],c[1],-2.2+lift),(L*1.08,.12,1.05+lift*.4),WD2,Rz),plank((c[0],c[1],-.95+lift*1.5),(L*1.08,.13,.075),WD,Rz)]
    o.append(plank((0,8.6,-1.85),(1.9,1.5,.06),WD)); o.append(limb((0,9.6,-.9),(0,15.5,1.7),.17,.07,WD,.4,0,30)); return np.concatenate(o)
def rig(t):   # mast, a black sail with the spade, ropes, lamps
    o=[solid(2,[[0,5.6,4]],(.24,.24,6),color=WD,rough=.5,coat=.3)]
    for z,w in((7.6,3.1),(3.7,3.5)): o.append(limb((-w,5.45,z),(w,5.45,z),.09,.09,WD,.5,0,20))
    u=np.linspace(-1,1,21); 
    for i in range(20):
        a=(u[i]+u[i+1])/2; b=.62*(1-a*a)+.05*math.sin(t*3+a*5); w=3.25; nrm=math.atan2(-1.24*a/3.25*1.0,1); o.append(solid(0,[[a*w,5.35-b,5.65]],(w/20*1.12,.02,1.78),rot('z',np.array(-nrm))[None],(.030,.028,.036),.8))
    s_=3.3/CH*.92; o.append(cards([[0,4.66,5.65]],RX[None],[[0,0]][0][:1],s_*.86,.01)); o[-1][:,27:30]=(.95,.90,.80)
    for s in(-1,1):
        for k in range(5): o.append(limb((s*3.1,2.6+k*1.25,-1.0),(s*.25,5.6,7.4-.2*k),.018,.018,(.18,.12,.07),.8,0,26))
        o+=[lantern(np.array([[s*3.18,3.2,-.35],[s*3.18,-2.6,-.35]]),.20,(1,.42,.09),.95)]
    return np.concatenate(o)
SHIP=ship()
def tentacle(P,r0,t=0,up=(0,-1,0),lit=0,n=54,sk=(.25,.012,.055)):   # smooth arm along points P, casino chips for suckers on the side facing up
    c=Curve(spline(P,16)); s=np.linspace(0,c.L,n); p=c(s); u=s/c.L; r=r0*(1-u)**.75*.93+r0*.07; b=_tube(p,r,sk,.24,0,0,1); b[:,27:30]*=(.75+.35*np.sin(u*40)[:,None]); d=np.gradient(p,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; o=[b]; m=int(c.L/(r0*.62)); ss=np.cumsum((1-np.linspace(0,.97,m))**.6+.16); ss=ss/ss[-1]*c.L*.985; q=c(ss); uu=ss/c.L; dd=c(ss+.03)-c(ss-.03); dd/=np.linalg.norm(dd,axis=1)[:,None]; nn=np.asarray(up,float)-dd*(dd@np.asarray(up,float))[:,None]; nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9; sd=np.cross(dd,nn); rr=r0*(1-uu)**.75*.93+r0*.07
    for k in(-1,1):
        z=nn*.92+sd*k*.40; z/=np.linalg.norm(z,axis=1)[:,None]; xx=dd; R=np.stack([xx,np.cross(z,xx),z],2); pp=q+z*(rr*.97)[:,None]; cc=[((.75,.02,.05),(.85,.80,.72),(.06,.20,.70),(.90,.58,.10))[i%4] for i in range(m)]; a=chips(pp,cc,R,1,.10); a[:,13]=a[:,14]=rr*.40; a[:,15]=rr*.10; o.append(a)
    if lit: o[0][:,32]=lit
    return np.concatenate(o)
KRC=(.30,.014,.066)
def kraken(pos,t=0,glow=1,blink=0,narrow=.4,size=1,look=0,mouth=0,skin=KRC,eye=(1,.72,.12)):
    """huge head: dome of slick skin speckled with chips, two lamp eyes, a beard of small arms. faces -y"""
    K=lambda c,h,R=None,col=skin,ro=.22,me=0,em=0,co=1: solid(1,np.atleast_2d(c),h,None if R is None else (np.asarray(R)[None] if np.ndim(R)==2 else R),col,ro,me,em,co); br=1+.012*math.sin(t*1.6); o=[K([0,.5,1.75],(1.62*br,1.75,1.95*br),rot('x',np.array(-.22))),K([0,.05,.45],(1.42,1.25,.95)),K([0,.9,2.9],(1.15,1.45,1.15),rot('x',np.array(-.5)))]
    for q in(-1,1):
        o+=[K([q*.88,-.72,.72],(.60,.50,.52)),K([q*.93,-1.02,.72],(.42,.30,.36*(1-.93*blink)),rot('y',np.array(q*.16)),eye,.35,0,3.4*glow,0),K([q*.93+.10*look,-1.30,.72],(.30,.055,.075*(1-.9*blink)),None,(.01,.0,.0),.3,0,0,0),K([q*.90,-.98,1.12-.17*narrow],(.60,.40,.19),rot('y',np.array(q*(.30+.12*narrow))))]
    g=np.random.default_rng(12); n=54; a=g.uniform(-1.35,1.35,n); e=g.uniform(-.15,1.35,n); d=np.stack([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)],1); h=np.array([1.62,1.75,1.95]); R0=rot('x',np.array(-.22)); p=d*h; nr=d/h; nr/=np.linalg.norm(nr,axis=1)[:,None]; p=p@R0.T+[0,.5,1.75]; nr=nr@R0.T; keep=~((np.abs(np.abs(p[:,0])-.9)<.62)&(np.abs(p[:,2]-.8)<.62)); p,nr=p[keep],nr[keep]; xx=np.cross([0,0,1.],nr); xx/=np.linalg.norm(xx,axis=1)[:,None]; R=np.stack([xx,np.cross(nr,xx),nr],2); c=chips(p*1.004,[((.72,.45,.10),(.60,.04,.07),(.70,.65,.58))[i%3] for i in range(len(p))],R,1,.1); sz=g.uniform(.07,.19,len(p)); c[:,13]=c[:,14]=sz; c[:,15]=.045; o.append(c); a_=scale(np.concatenate(o),size); o=[a_]
    for k in range(9):
        x=(k-4)*.26; w=.18*math.sin(t*2.1+k*1.7); w2=.22*math.sin(t*2.6+k*2.3+1); P=np.array([(x,-.75-.05*abs(k-4)*-1,.15),(x*1.15+w*.4,-1.15,-.35),(x*1.30+w,-1.18+.1*w2,-.95),(x*1.45+w2,-1.02,-1.45-.12*(k%3)),(x*1.5+w2*1.6,-1.22,-1.85-.15*(k%2))])*size; o.append(tentacle(P,.175*size,t,(0,-1,0),n=26,sk=tuple(v*.9 for v in skin)))
    return shift(np.concatenate(o),pos)
def senv2(k=1,fl=0): return env(tuple(v*(1+7*fl) for v in(.016*k,.026*k,.046*k)),tuple(v*(1+7*fl) for v in(.030*k,.048*k,.062*k)),[((-.2,-.85,.6),28,(.9*k,1.0*k,1.15*k),.2),((-1,.2,.3),20,(.25*k,.65*k,.85*k),.15),((1,.4,.3),20,(1.3*k,.55*k,.18*k),.15)],.5)
SF=(.016,(.040,.075,.088),(.018,.032,.050))
def bolt(t,t0,x=0,y=70,seed=1,h=46):   # lightning
    w=t-t0
    if not 0<=w<.34: return np.zeros((0,7))
    k=(1 if w<.06 else .25 if w<.11 else 1 if w<.17 else max(0,1-(w-.17)/.17)); g=np.random.default_rng(seed); o=[]
    def path(p,d,L,n,s): 
        q=[np.asarray(p,float)]
        for i in range(n): q.append(q[-1]+np.asarray(d)*L/n+np.array([g.normal(0,s),0,g.normal(0,s*.3)]))
        return np.array(q)
    M=path((x,y,h),(0,0,-1),h+3,26,1.0); segs=[(M,1.)]+[(path(M[i],(g.choice([-1,1])*.8,0,-.8),12,9,.6),.45) for i in g.integers(3,20,5)]
    for P,b in segs: u=np.linspace(0,1,26)[:,None]; q=np.concatenate([P[i]*(1-u)+P[i+1]*u for i in range(len(P)-1)]); o.append(pts(q,.20*(.5+b*.5),np.array([3.2,3.8,5.2])*b*k))
    return np.concatenate(o)
def flashk(t,ts): return sum((1 if t-a<.06 else .25 if t-a<.11 else .8 if t-a<.17 else max(0,.8*(1-(t-a-.17)/.25))) for a in ts if 0<=t-a<.42)
def rain(t,cp,n=900,k=1): g=np.random.default_rng(9); p=g.uniform(-1,1,(n,3))*[5,6,5]; z=(p[:,2]-t*21)%10-5; q=np.stack([p[:,0]-.18*z,p[:,1]+4.5,z],1)+np.asarray(cp); return pts(q,.007,np.array([.45,.62,.75])*k*g.uniform(.3,1,n)[:,None])
def spray(p,t,t0,n=700,v=9,seed=1,life=1.5,w_=1.6): 
    w=t-t0
    if not 0<w<life: return np.zeros((0,7))
    g=np.random.default_rng(seed); d=g.normal(0,1,(n,3))*[w_,w_,0]; q=np.asarray(p)+d*(.4+w*1.3)+np.array([0,0,1.])*(g.uniform(.2,1,n)*v*w-6.5*w*w)[:,None]; return pts(q[q[:,2]>SZ-1.5],.045,np.array([1.0,1.25,1.4])*(max(0,1-w/life)*.8))
def sl(k=1,fl=0): return [light((-4,-6,7),.8,(1,.80,.58),95*k),light((6,4,6),1,(.35,.75,1),120*k),light((-7,8,5),1,(.25,.85,.85),110*k),light((0,-1,5),.5,(1,.78,.52),30*k,(0,0,0),42,20)]+([light((8,40,40),4,(.75,.85,1),9000*fl,shadow=False)] if fl>.02 else [])
def etable(r=TR_): a=ptable(r); a[0,27:30]=(.010,.10,.095); return a
