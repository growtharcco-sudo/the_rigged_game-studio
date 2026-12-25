"""Two neon casino cities facing each other: one stands on the ground, one hangs upside down from the sky. Towers are glass, chip stacks, dice and giant cards."""
from snake import *
CY=((.10,.75,1.0),(.30,.35,1.0),(.85,.16,1.0),(.10,1.0,.85),(1.0,.12,.55))      # the upside down world: cold neon
AU=((1.0,.55,.16),(1.0,.72,.34),(1.0,.36,.08),(1.0,.82,.55),(1.0,.18,.06))      # the normal world: warm gold
FLIP=rot('y',np.array(PI))
def hang(a,zc): return shift(turn(a,FLIP),(0,0,zc))          # stand it on its head: ground at z=zc, towers point down
def hangp(p,zc): p=p.copy(); p[:,0]*=-1; p[:,2]=zc-p[:,2]; return p
def die(pos,h,R,col=(.8,.02,.05),pip=(1,.95,.9),em=0):
    o=[box([pos],(h,h,h),col,.12,coat=1,R=R[None],r=.16*h)]; F_=[((0,0,1),1),((0,-1,0),2),((1,0,0),3),((-1,0,0),4),((0,1,0),5),((0,0,-1),6)]; L_={1:[(0,0)],2:[(-.5,-.5),(.5,.5)],3:[(-.5,-.5),(0,0),(.5,.5)],4:[(-.5,-.5),(.5,.5),(-.5,.5),(.5,-.5)],5:[(-.5,-.5),(.5,.5),(-.5,.5),(.5,-.5),(0,0)],6:[(-.5,-.55),(-.5,0),(-.5,.55),(.5,-.55),(.5,0),(.5,.55)]}
    for n,v in F_:
        n=np.array(n,float); a=np.cross(n,[.3,.5,.81]); a=np.array([1.,0,0]) if abs(n[0])<.5 else np.array([0,1.,0]); b=np.cross(n,a); q=np.array([n*h*.985+a*x*h+b*y*h for x,y in L_[v]]); o.append(solid(1,np.asarray(pos)+q@R.T,(.17*h,.17*h,.17*h),R[None],pip,.3,0,em))
    return np.concatenate(o)
def city(pal,seed=1,x1=19,y0=-6,y1=84,pitch=2.7,ave=3.2,clear=None,hmin=2.2,hmax=9.5,dim=1,landmarks=True,body_=(.018,.012,.040)):
    """ground at z=0, an avenue of half width ave runs along y at x=0. clear(x,y) -> True where nothing may stand"""
    g=np.random.default_rng(seed); o=[]; B_=[];S_=[];E_=[];M_=[]
    for y in np.arange(y0,y1,pitch):
        for sx in(-1,1):
            for k,x in enumerate(np.arange(ave+1.0,x1,pitch)):
                X=sx*x; Y=y+(.9 if k%2 else 0); far=math.hypot(X,Y)
                if clear and clear(X,Y): continue
                h=g.uniform(hmin,hmax)*(1.0 if k else .78)*(1+.35*(g.uniform()<.10)); w=g.uniform(.72,1.08); d_=g.uniform(.72,1.08); kind=g.uniform(); c=np.array(pal[g.integers(len(pal))])
                if kind<.13 and landmarks:   # a tower of chips
                    n=int(h/.30); z=.15+.30*np.arange(n); o.append(chips(np.stack([np.full(n,X)+.03*np.sin(z*5),np.full(n,Y),z],1),[tuple(c*.55+.02)]*n,rot('z',np.arange(n)*1.3),1.05,.146)); o[-1][:,32]=.10*dim; continue
                if kind<.20 and landmarks: # a giant card standing up
                    s_=h*.95/CH; s_=min(s_,3.0/CW); o.append(cards([[X,Y,CH*s_/2+.05]],(rot('z',np.array(-sx*.30))@RX)[None],[[0,12,25,11,38,26,10,24][g.integers(8)]],s_,.03)); o[-1][:,32]=.35*dim; a=box([[X,Y+.05,CH*s_/2+.05]],(CW/2*s_+.07,.03,CH/2*s_+.07),tuple(c),.5,emis=1.1*dim,R=rot('z',np.array(-sx*.30))[None]); a[:,16]=.02; o.append(a); continue
                if kind<.245 and landmarks: o.append(box([[X,Y,h*.3]],(w*.8,d_*.8,h*.3),body_,.18,coat=1)); o.append(die((X,Y,h*.6+.95),.92,rot('z',np.array(g.uniform(0,6)))@rot('x',np.array(.0)),tuple(c*.6),em=1.2*dim)); continue
                B_.append((X,Y,h/2,w,d_,h/2)); n=int(np.clip(h/(.40 if far<22 else .75),3,26)); z=(np.arange(n)+.6)*h/n; on=g.uniform(size=n)<.80
                for zz in z[on]:
                    f_=g.uniform(.45,1); off=g.uniform(-1,1)*(1-f_)*w; S_.append((X+off,Y,zz,w*f_+.012,d_+.014,.050 if far<22 else .085)); E_.append((*c,g.uniform(.25,1)**2*1.5*dim))
                if g.uniform()<.55:   # neon corners and a crown
                    for ex in(-1,1): S_.append((X+ex*w,Y-d_,h/2,.028,.028,h/2)); E_.append((*c,2.6*dim))
                    S_.append((X,Y,h-.06,w+.045,d_+.045,.045)); E_.append((*c,2.6*dim))
                if far<34:   # dark window frames cut the lit floors into windows
                    for q in np.linspace(-1,1,5)[1:-1]: M_.append((X+q*w,Y,h/2-.05,.035,d_+.030,h/2-.05))
                if g.uniform()<.25: S_.append((X,Y,h+.9,.022,.022,.9)); E_.append((*c,2.2*dim))
    B_=np.array(B_); o.append(solid(0,B_[:,:3],B_[:,3:],color=body_,rough=.16,coat=1)); S_=np.array(S_); E_=np.array(E_); a=solid(0,S_[:,:3],S_[:,3:],color=E_[:,:3],rough=.5); a[:,32]=E_[:,3]; o.append(a)
    if M_: M_=np.array(M_); o.append(solid(0,M_[:,:3],M_[:,3:],color=body_,rough=.4))
    return np.concatenate(o)
def traffic(t,ave=3.2,y0=-10,y1=84,n=520,seed=3,k=1,z=.14,warm=0):
    g=np.random.default_rng(seed); lane=g.integers(0,4,n); v=g.uniform(4,8,n); y=g.uniform(0,1,n)*(y1-y0); s=np.where(lane<2,1,-1); y=(y+s*v*t)%(y1-y0)+y0; x=np.array([.55,1.35,-.55,-1.35])[lane]*ave/2.4; col=np.where((lane<2)[:,None],[3.2,.25,.15],[2.6,2.4,2.0]); return pts(np.stack([x,y,np.full(n,z)],1),.055,col*k)
def ground(z,col=(.012,.008,.026),ex=70): return box([[0,20,z]],(ex,ex,.05),col,.22,coat=1)
def road(ave=3.2,pal=CY,k=1,y0=-10,y1=84):
    y=np.arange(y0,y1,2.2); o=[box(np.stack([0*y,y,0*y+.02],1),(.05,.5,.02),(1,.9,.7),.5,emis=.9*k)]
    for s_ in(-1,1): o.append(box([[s_*ave*.98,(y0+y1)/2,.05]],(.05,(y1-y0)/2,.05),pal[0],.5,emis=2.0*k))
    return np.concatenate(o)
# ---- the rooftop where they play, high above the cold city
ROOFZ=-1.75
def roof(t,r=4.7,pal=CY):
    a=np.linspace(0,2*PI,72,endpoint=False); o=[solid(2,[[0,.4,ROOFZ-.16]],(r,r,.15),color=(.020,.012,.040),rough=.12,coat=1),solid(2,[[0,.4,ROOFZ-6.4]],(r*.62,r*.62,6.2),color=(.018,.012,.036),rough=.2,coat=1)]
    o.append(solid(1,np.stack([np.cos(a)*r,np.sin(a)*r+.4,0*a+ROOFZ+.02],1),(.21,.21,.045),rot('z',a),pal[0],.5,0,2.4)); o.append(solid(1,np.stack([np.cos(a)*r*.93,np.sin(a)*r*.93+.4,0*a+ROOFZ+.01],1),(.17,.17,.02),rot('z',a),pal[2],.5,0,1.6))
    for z in np.arange(-3,-12,-.8): o.append(solid(2,[[0,.4,z]],(r*.625,r*.625,.05),color=pal[1],emis=1.0))
    return np.concatenate(o)
def ntable(r=TR_): a=ptable(r); a[0,27:30]=(.012,.055,.115); a[2,27:30]=(.55,.85,1.0); return a
