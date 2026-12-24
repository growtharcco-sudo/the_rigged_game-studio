"""A giant anaconda whose scales are playing cards, plus the jungle poker room: table, players, leaves."""
from eng import *
from shots_081 import V3,shift,turn,box,pts
from shots_070 import eul,lerp,GOLDL,BLUE,CC
from shots_080 import coins,GOLD
from shots_082 import scale
PI=math.pi; RX=rot('x',np.array(PI/2))
def frames(path,S,h=.02):
    """points, forward, side, up along path(s) (array in, Nx3 out). forward = where the snake is going."""
    p=path(S); f_=path(S+h)-path(S-h); f_/=np.linalg.norm(f_,axis=1)[:,None]; sd=np.cross(f_,[0,0,1.]); n=np.linalg.norm(sd,axis=1)[:,None]; sd=np.where(n>1e-3,sd/np.maximum(n,1e-3),[1.,0,0]); return p,f_,sd,np.cross(sd,f_)
def girth(u): return np.interp(u,[0,.03,.07,.16,.35,.62,.82,.94,1],[.62,.60,.72,.90,1,.98,.66,.30,.06])   # u: 0 at the neck, 1 at the tail tip
def body(path,s1,L,r=.42,t=0,bulges=(),ground=None,sq=1,cs_=.40):
    """body from head end s1 back over length L. bulges: (distance from head, height, width). ground: flatten below this z"""
    row=.150*cs_/.40; n=int(L/row); d=(np.arange(n)+.5)*row; u=d/L; P,F_,A,U=frames(path,s1-d); g=girth(u)*r*(1+.03*np.sin(d*3-t*3))
    for b,hh,w in bulges: g=g+hh*np.exp(-((d-b)/w)**2)
    out=[]; m=max(10,int(2*PI*r/(CW*cs_*.80))); th=2*PI*np.arange(m)/m; pi_=[];fi=[];ni=[];ix=[];sc=[]
    for k in range(n):
        a=th+(k%2)*PI/m; nr=A[k]*np.cos(a)[:,None]+U[k]*np.sin(a)[:,None]; q=max(.22,g[k]/r); keep=np.ones(m,bool)
        if g[k]/r<.75: keep=np.arange(m)%max(1,int(round(1/max(.3,g[k]/r)*.8)))==0
        pi_.append((P[k]+nr*(g[k]+.012))[keep]); fi.append(np.tile(F_[k],(m,1))[keep]); ni.append(nr[keep]); up=np.sin(a); along=d[k]*1.55+0*a; blot=(np.cos(along*1.0)*.62+up*1.05-.62)>0; side=(np.cos(along+PI)*.5+np.cos((a-.15)*2)*.7*0+np.where((up>-.25)&(up<.35),.35,-1))>.55
        ix.append(np.where(blot,-1,np.where(side,-2,(k*7+np.arange(m)*5)%52))[keep]); sc.append(np.full(m,cs_*(.62+.38*min(1,q)))[keep])
    pi_=np.concatenate(pi_); fi=np.concatenate(fi); ni=np.concatenate(ni); ix=np.concatenate(ix); sc=np.concatenate(sc)
    z=ni+.20*fi; z/=np.linalg.norm(z,axis=1)[:,None]; y=-(fi-z*(fi*z).sum(1)[:,None]); y/=np.linalg.norm(y,axis=1)[:,None]; x=np.cross(y,z); R=np.stack([x,y,z],2)   # cards lie like tiles, free edge toward the tail
    face=ix>=0; c=cards(pi_,R,np.where(face,ix,0),sc,.010); b=~face; c[b,17]=BACK; c[b,18]=c[b,19]=0; c[b,20]=c[b,21]=1; c[ix==-1,27:30]=(1,1,1); c[ix==-2,27:30]=(.55,.42,.20); out.append(c)
    core=solid(1,P[::2],0,np.stack([A,F_,U],2)[::2],(.02,.05,.025),.5,coat=.6); core[:,13]=core[:,15]=g[::2]; core[:,14]=row*2.6; out.append(core)
    return np.concatenate(out)
def _hs():   # small gold plates over the skull, so it is scaly too
    o=[]; A_=[([0,.12,.06],(.44,.62,.25)),([0,.62,.01],(.29,.48,.155)),([0,.97,-.015],(.215,.25,.105)),([-.29,.02,.10],(.22,.40,.20)),([.29,.02,.10],(.22,.40,.20))]
    for k,(c,h) in enumerate(A_):
        c=np.array(c); h=np.array(h)
        for i in range(26):
            y=-.92+i*.105/h[1]*.85
            if y>.93: break
            r=math.sqrt(max(0,1-y*y)); m=max(3,int(PI*r*h[0]/.080)); 
            for j in range(m):
                a=PI*(j+.5*(i%2)+.25)/m; q=np.array([math.cos(a)*r,y,math.sin(a)*r]); P_=c+q*h
                if any(((P_-np.array(c2))**2/np.array(h2)**2).sum()<.985 for z,(c2,h2) in enumerate(A_) if z!=k) or (abs(abs(P_[0])-.262)<.12 and abs(P_[1]-.50)<.16 and P_[2]>.02): continue
                n=q/h; n/=np.linalg.norm(n); f=np.array([0,1.,0])-n*n[1]; f/=np.linalg.norm(f)+1e-9; ax=n-.16*f; ax/=np.linalg.norm(ax); b=np.cross(f,ax); b/=np.linalg.norm(b); o.append(solid(1,[P_+n*.004],(.040,.056,.0105),np.stack([b,np.cross(ax,b),ax],1)[None],GOLD if (i+j)%5 else (.80,.36,.07),.24,1))
    return np.concatenate(o)
HS=_hs()
def head(pos,fw,up=(0,0,1),size=1,jaw=0,t=0,glow=1,blink=0,tongue=1,narrow=0):
    """gold head; local x right, y forward, z up. jaw 0..1 opens"""
    fw=np.asarray(fw,float); fw/=np.linalg.norm(fw); sd=np.cross(fw,up); sd/=np.linalg.norm(sd); u=np.cross(sd,fw); M=np.stack([sd,fw,u],1); G=GOLD; o=[]; K=lambda c,h,R=None,col=G,ro=.22,me=1,em=0,co=0: solid(1,np.atleast_2d(c),h,None if R is None else np.asarray(R)[None] if np.ndim(R)==2 else R,col,ro,me,em,co)
    upj=[K([0,.12,.06],(.44,.62,.25)),K([0,.62,.01],(.29,.48,.155)),K([0,.97,-.015],(.215,.25,.105)),K([[-.29,.02,.10],[.29,.02,.10]],(.22,.40,.20)),K([[-.105,1.125,.040],[.105,1.125,.040]],(.030,.030,.009),np.stack([rot('y',np.array(-.6)),rot('y',np.array(.6))]),col=(.02,.01,.01),me=0,ro=.6),HS]
    upj.append(K([0,.50,-.10],(.27,.52,.09),col=(.55,.06,.07),me=0,ro=.4,co=1))
    ey=[[-.262,.50,.105],[.262,.50,.105]]; upj.append(K(ey,(.088,.125,.098*(1-.9*blink)),col=(1,.55,.08),me=0,em=7*glow)); upj.append(K([[-.322,.565,.108],[.322,.565,.108]],(.030,.020,.088*(1-.9*blink)),col=(.01,.005,.0),me=0,ro=.2)); 
    nw=.35+.65*narrow; upj.append(K([[-.262,.52,.222-.045*nw],[.262,.52,.222-.045*nw]],(.145,.185,.050),np.stack([rot('x',np.array(-.22))@rot('y',np.array(.55)),rot('x',np.array(-.22))@rot('y',np.array(-.55))]),col=(.72,.36,.08)))
    for q in(-1,1): upj.append(K([q*.155,.86,-.20],(.026,.030,.135),rot('x',np.array(.22)),col=(.95,.93,.86),me=0,ro=.15,co=1)); upj.append(K([[q*(.20-.02*k),.72-.15*k,-.13] for k in range(3)],(.016,.018,.045),col=(.95,.93,.86),me=0,ro=.2,co=1))
    o.append(turn(np.concatenate(upj),rot('x',np.array(.42*jaw)),(0,-.1,0)))
    lo=[K([0,.50,-.17],(.29,.58,.085)),K([0,.90,-.155],(.20,.22,.07)),K([0,.05,-.14],(.36,.42,.15)),K([0,.52,-.10],(.23,.48,.05),col=(.60,.08,.09),me=0,ro=.4,co=1)]; lo.append(K([[-.13,.90,-.06],[.13,.90,-.06]],(.018,.020,.06),col=(.95,.93,.86),me=0,ro=.2,co=1)); o.append(turn(np.concatenate(lo),rot('x',np.array(-.62*jaw)),(0,-.05,-.12)))
    if tongue:
        e=(.45+.55*max(0,math.sin(t*3.1)))*tongue; w=.10*math.sin(t*23)*e; T_=[box([[0,1.05+.32*e,-.10]],(.014,.34*e,.006),(.85,.03,.08),.4,emis=.6)]
        for q in(-1,1): T_.append(box([[q*.045,1.05+.70*e,-.10+w*.5]],(.009,.13*e,.005),(.85,.03,.08),.4,emis=.6,R=rot('z',np.array(-q*.36))[None]))
        o.append(turn(np.concatenate(T_),rot('x',np.array(-.25*jaw+w)),(0,.8,-.1)))
    a=scale(np.concatenate(o),size); return shift(turn(a,M),pos)
# ---- people: You, Max, Ray, Leo
PL=dict(max=((.62,.05,.05),'fedora'),ray=((.05,.16,.55),'cap'),leo=((.06,.38,.14),'bowler'))
def player(who,x,y,yaw,t=0,mood=0,look=0,size=1):   # faces -y before turning; mood 1 happy, -1 upset
    col,hat=PL[who]; b=.02*math.sin(t*2+x); skin=(.80,.52,.32); K=lambda c,h,col,ro=.45,me=0,em=0,co=.3,R=None: solid(1,np.atleast_2d(c),h,R,col,ro,me,em,co); o=[K([0,0,.62],(.52,.36,.72),col),K([[-.48,-.05,.98],[.48,-.05,.98]],(.20,.20,.20),col),K([0,-.02,1.62+b],(.34,.33,.40),skin),K([0,-.33,1.56+b],(.065,.08,.06),skin)]
    ez=1.70+b; o.append(K([[-.125,-.275,ez],[.125,-.275,ez]],(.085,.05,.10),(.95,.94,.90),.25)); o.append(K([[-.125+.03*look,-.315,ez-.01],[.125+.03*look,-.315,ez-.01]],(.038,.02,.046),(.01,.01,.012),.15))
    br=np.stack([rot('y',np.array(.35*mood)),rot('y',np.array(-.35*mood))]); o.append(K([[-.13,-.30,ez+.15+.02*mood],[.13,-.30,ez+.15+.02*mood]],(.085,.02,.018),(.06,.035,.02),R=br))
    if mood>=0: o.append(K([0,-.292,1.42+b],(.10,.03,.022+.05*mood),(.20,.02,.03)))
    else: o.append(K([0,-.292,1.40+b],(.065,.03,.055),(.20,.02,.03)))
    d=tuple(v*.55 for v in col); hz=1.92+b
    if hat=='fedora': o+=[solid(2,[[0,0,hz]],(.56,.52,.018),color=d,rough=.6),solid(2,[[0,0,hz+.17]],(.31,.30,.17),color=d,rough=.6),solid(2,[[0,0,hz+.05]],(.32,.31,.045),color=GOLD,rough=.3,metal=1)]
    elif hat=='cap': o+=[K([0,0,hz-.06],(.36,.35,.24),d,.6),K([0,-.34,hz-.06],(.24,.24,.03),d,.6)]
    else: o+=[solid(2,[[0,0,hz-.02]],(.46,.44,.022),color=d,rough=.5),K([0,0,hz+.02],(.33,.32,.30),d,.5),solid(2,[[0,0,hz+.04]],(.338,.328,.04),color=(.75,.6,.3),rough=.4)]
    o.append(K([[-.46,-.52,.42],[.46,-.52,.42]],(.13,.16,.10),skin)); o.append(K([[-.52,-.26,.66],[.52,-.26,.66]],(.14,.34,.16),col,R=np.stack([rot('x',np.array(.7))]*2)))
    a=scale(np.concatenate(o),size); return shift(turn(a,rot('z',np.array(float(yaw)))),(x,y,-.35))
TR_=2.05
def ptable(r=TR_): return np.concatenate([solid(2,[[0,0,-.10]],(r,r,.10),color=(.018,.20,.085),rough=.88),solid(2,[[0,0,-.10]],(r+.20,r+.20,.090),color=(.13,.045,.02),rough=.25,coat=1),solid(2,[[0,0,-.05]],(r+.04,r+.04,.044),color=GOLD,rough=.2,metal=1),solid(2,[[0,0,-.95]],(.9,.9,.8),color=(.10,.035,.018),rough=.3,coat=1)])
SEAT=dict(leo=(-2.72,.1,PI/2),ray=(0,2.78,0),max=(2.72,.1,-PI/2))   # you sit at -y; passing left goes you, Leo, Ray, Max, you
gl_=np.random.default_rng(17)
def leaf(base,az,el,L,w,col): # one long bent leaf from flat ellipsoids
    n=7; k=np.arange(n); e=el-k*.20; d=np.stack([np.cos(az)*np.cos(e),np.sin(az)*np.cos(e),np.sin(e)],1); st=L/n; p=np.asarray(base)+np.cumsum(d*st,0)-d*st*.5; sd=np.array([-math.sin(az),math.cos(az),0]); up=np.cross(d,sd); R=np.stack([np.tile(sd,(n,1)),d,up],2); wd=w*np.sin(np.pi*(k+.9)/(n+.7))**.7; a=solid(1,p,0,R,col,.45,coat=.7); a[:,13]=wd; a[:,14]=st*.78; a[:,15]=.012; return a
def jungle(n=46,r0=6.6,r1=11,seed=17,gap=.55,z=-1.7):
    g=np.random.default_rng(seed); o=[]
    for _ in range(n):
        a=g.uniform(-PI/2+gap,1.5*PI-gap); r=g.uniform(r0,r1); b=(r*math.cos(a),r*math.sin(a),z); c=g.uniform(.6,1.3)
        for k in range(g.integers(5,9)): o.append(leaf(b,g.uniform(0,2*PI),g.uniform(.9,1.45),g.uniform(2.2,4.8),g.uniform(.22,.45),(.02*c,.16*c,.05*c)))
    return np.concatenate(o)
def fireflies(t,n=70,seed=6,box_=(8,8,4),off=(0,1,2),k=1): g=np.random.default_rng(seed); p=g.uniform(-1,1,(n,3))*box_; f_=g.uniform(0,6,n); p=p+np.stack([np.sin(t*.7+f_)*.4,np.cos(t*.6+f_*2)*.4,np.sin(t*.9+f_*3)*.3],1)+off; b=np.clip(np.sin(t*2.2+f_*4),0,1)**2; return pts(p,.022,np.array([2.2,3.0,.6])*b[:,None]*k)

class Curve:   # a smooth curve measured in arc length; straight beyond both ends
    def __init__(s,pts_):
        p=np.asarray(pts_,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; s.L=d[-1]; s.d=d; s.p=p; s.a=(p[1]-p[0])/(d[1]-d[0]); s.b=(p[-1]-p[-2])/(d[-1]-d[-2])
    def __call__(s,x):
        x=np.asarray(x,float); q=np.stack([np.interp(x,s.d,s.p[:,k]) for k in range(3)],-1); q=q+np.minimum(x,0)[...,None]*s.a+np.maximum(x-s.L,0)[...,None]*s.b; return q
def spline(P_,n=60):   # Catmull-Rom through the points
    P_=np.asarray(P_,float); P_=np.vstack([2*P_[0]-P_[1],P_,2*P_[-1]-P_[-2]]); u=np.linspace(0,1,n,endpoint=False)[:,None]; o=[]
    for k in range(1,len(P_)-2): a,b,c,d=P_[k-1:k+3]; o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.vstack(o+[P_[-2:-1]])
