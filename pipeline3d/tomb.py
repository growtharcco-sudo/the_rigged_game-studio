"""A buried Egyptian tomb: a giant sphinx with nine cards in its chest, torches, treasure, and the desert outside at night."""
from dragon import *
from dragon import _tube
FZ=-1.6; ST=(.36,.245,.140); ST2=(.17,.112,.065); GO_=(.95,.58,.14); FG=(.42,.24,.055); LAP=(.012,.050,.26)
E_=lambda c,h,col=ST,ro=.75,me=0,em=0,co=0,R=None: solid(1,np.atleast_2d(c),h,None if R is None else np.asarray(R).reshape(-1,3,3),col,ro,me,em,co)
B_x=lambda c,h,col=ST,ro=.8,me=0,em=0,co=0,R=None,r=.03: solid(0,np.atleast_2d(c),h,None if R is None else np.asarray(R).reshape(-1,3,3),col,ro,me,em,co,r)
C_=lambda c,h,col=ST,ro=.7,me=0,em=0,co=0,R=None: solid(2,np.atleast_2d(c),h,None if R is None else np.asarray(R).reshape(-1,3,3),col,ro,me,em,co)
# ---- the board: nine giant cards in the chest. cells 0..8, left to right, top to bottom
GY,GZ,GS,GX_,GH_=9.6,2.25,1.62,1.17,1.58
LINES=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
def cell(k): return V3((k%3-1)*GX_,GY,GZ+(1-k//3)*GH_)
def grid(ix,face=1.,lift=0.,dim=0.,skip=()):   # face/lift/dim: one number or nine. face 0 = back, 1 = front
    f=np.broadcast_to(np.asarray(face,float),9); l=np.broadcast_to(np.asarray(lift,float),9); d=np.broadcast_to(np.asarray(dim,float),9); P=np.array([cell(k) for k in range(9)]); P[:,1]-=l+.55*np.sin(np.pi*np.clip(f,0,1)); R=np.stack([rot('z',np.array(PI*(1-f[k])))@RX for k in range(9)]); a=cards(P,R,ix,GS,.05); a[:,27:30]*=1-.80*d[:,None]; m=~np.isin(np.arange(9),skip); return a[m]
def edge(k,col,em,lift=0,ex=.055): p=cell(k)-[0,lift-.02,0]; a=solid(0,[p],(CW/2*GS+ex,CH/2*GS+ex,.02),RX[None],col,.5,emis=em); a[:,16]=.08; return a
def beam(l,k,col=(1,.62,.14),lift=.16,r=.060,em=5):   # a rod of light drawn along a line; k 0..1 grows it
    if k<=.01: return np.zeros((0,NP),np.float32)
    a,b=cell(l[0]),cell(l[2]); d=(b-a)/np.linalg.norm(b-a); a=a-d*.72; b=b+d*.72; b=a+(b-a)*k; n=int(np.linalg.norm(b-a)/.07)+2; P=a+(b-a)*np.linspace(0,1,n)[:,None]-[0,lift,0]; o=_tube(P,np.full(n,r),col,.4,0,em,0); return o
def frame():   # stone and gold chest plate around the nine cards
    w=GX_*1.5+.10; h=GH_*1.5+.09; o=[B_x((0,GY+.55,GZ),(w+.42,.42,h+.36),ST2,.85),B_x((0,GY+.16,GZ),(w,.05,h),(.030,.020,.016),.6)]
    o.append(B_x((0,GY+.2,-1.15),(w+.9,1.2,.47),ST2,.85,r=.06)); o.append(B_x((0,GY-1.0,-.72),(w+.9,.04,.05),FG,.5,1))
    for s in(-1,1): o+=[B_x((s*(w+.10),GY+.02,GZ),(.10,.16,h+.20),FG,.5,1),B_x((0,GY+.02,GZ+s*(h+.10)),(w+.2,.16,.10),FG,.5,1),B_x((s*GX_*.5,GY+.08,GZ),(.028,.05,h),FG,.5,1),B_x((0,GY+.08,GZ+s*GH_*.5),(w,.05,.028),FG,.5,1)]
    return np.concatenate(o)
def shead(pos,t=0,glow=1,blink=0,narrow=.35,look=0,size=1,yaw=0,stone=ST,jaw=0,dark=1):
    """pharaoh head: striped headdress, stone face, kohl eyes that light up. faces -y"""
    GD=tuple(v*dark for v in GO_); LP=tuple(v*dark for v in LAP); SN=tuple(v*dark for v in stone); o=[]; n=26
    z=np.linspace(-1.95,2.02,n); top=np.clip((z-.7)/1.35,0,1); w=np.where(z>.7,1.62*np.sqrt(np.maximum(0,1-top**2.2))+.02,1.62+.62*np.clip((.7-z)/2.2,0,1)**.85); d=np.where(z>.7,1.35*np.sqrt(np.maximum(0,1-top**2.2))+.02,1.35)
    for k in range(n): o.append(C_((0,.55,z[k]),(w[k],d[k]*.80,.083),GD if k%2 else LP,.30 if k%2 else .35,1 if k%2 else 0,0,0 if k%2 else .6))
    for s in(-1,1):   # lappets that hang in front of the shoulders
        for k in range(13): zz=-.95-.135*k; o.append(B_x((s*(1.34+.012*k),-.36+.012*k,zz),(.36-.010*k,.20,.064),GD if k%2 else LP,.32,1 if k%2 else 0,0,0 if k%2 else .6))
    o+=[E_((0,-.30,-.02),(1.10,.92,1.40),SN),E_((0,-.50,-.75-.06*jaw),(.80,.70,.62),SN),C_((0,-.12,1.02),(1.27,1.03,.105),GD,.26,1),E_((0,-1.20,.02),(.150,.20,.42),SN,R=rot('x',np.array(-.16))),E_((0,-1.31,-.28),(.215,.15,.12),SN)]
    for s in(-1,1): o+=[E_((s*.52,-.62,-.26),(.44,.44,.52),SN),E_((s*1.20,-.05,.08),(.13,.25,.36),SN)]
    o+=[E_((0,-1.12,-.60),(.40,.17,.075),tuple(v*.8 for v in SN)),E_((0,-1.10,-.74-.12*jaw),(.33,.17,.085),tuple(v*.8 for v in SN))]
    for k in range(7): o.append(C_((0,-.98+.02*k,-1.36-.135*k-.10*jaw),(.20-.004*k,.20-.004*k,.062),GD if k%2 else LP,.3,1 if k%2 else 0,0,.5))
    for s in(-1,1):
        x=s*.46; o+=[E_((x,-1.02,.27),(.385,.16,.225),(.008,.007,.010),.4),E_((x,-1.09,.27),(.315,.14,.165*(1-.95*blink)),(1,.70,.16),.35,0,3.6*glow),E_((x+.10*look,-1.215,.27),(.060,.03,.135*(1-.93*blink)),(.01,.005,0),.3),E_((x,-1.02,.50-.17*narrow),(.42,.27,.145),SN,R=rot('y',np.array(s*(.06+.24*narrow)))),B_x((s*.98,-.84,.25),(.20,.05,.034),(.008,.007,.010),.4,R=rot('z',np.array(s*.75)))]
    P=spline([(0,-.98,.98),(0,-1.30,1.10),(0,-1.36,1.34),(0,-1.12,1.50),(0,-1.18,1.76),(0,-1.40,1.90)],7); o.append(_tube(P,np.linspace(.085,.10,len(P)),GD,.25,1)); o+=[E_((0,-1.27,1.66),(.20,.06,.24),GD,.25,1),E_([[-.05,-1.47,1.92],[.05,-1.47,1.92]],.024,(1,.04,.02),.3,0,2.5*glow+.1)]
    return shift(turn(scale(np.concatenate(o),size),rot('z',np.array(float(yaw)))),pos)
HPOS=V3(0,10.2,7.62)
def sbody():
    o=[E_((0,18.6,1.5),(3.6,7.5,3.8),ST),E_((0,12.4,4.2),(3.0,1.8,2.0),ST),frame()]
    for s in(-1,1):
        o+=[B_x((s*3.55,7.2,-.75),(.78,4.4,.80),ST,.8,r=.2),E_((s*3.55,2.9,-.82),(.98,1.15,.78),ST),E_((s*3.3,11.0,1.9),(1.15,1.5,2.6),ST)]
        for k in range(4): o.append(E_((s*3.55+(k-1.5)*.46,2.02,-1.05),(.255,.44,.42),ST))
        for y in(4.2,5.6,7.0): o.append(B_x((s*3.55,y,-.72),(.81,.13,.83),GO_,.3,1,r=.15))
    for k in range(1,6): o.append(C_((0,11.0-.05*k,5.42-.085*k),(1.75+.13*k,1.10+.10*k,.040),GO_ if k%2 else LAP,.3,1 if k%2 else 0,0,.5))
    return np.concatenate(o)
def hall():
    o=[]; 
    for s in(-1,1):
        for q,y in enumerate(np.arange(-1.5,26,4.6)):
            x=s*6.4; o+=[B_x((x,y,FZ+.25),(1.05,1.05,.25),ST2),C_((x,y,3.2),(.80,.80,4.6),ST),E_((x,y,7.9),(1.30,1.30,.85),ST),B_x((x,y,8.8),(1.2,1.2,.28),ST2)]
            for z in(-.7,1.3,3.3,5.3,7.0): o.append(C_((x,y,z),(.84,.84,.07),GO_,.3,1))
            for z in(-.2,1.8,3.8,5.8): R=rot('z',np.array(-s*.95))@RX; o.append(cards([[x-s*.67,y-.50,z+.5]],R[None],[int((q*7+z*3+s*5+20)%52)],.95,.03)); o[-1][:,27:30]=(.62,.42,.22)
        o+=[B_x((s*9.6,12,4),(.4,18,6),ST2)]
    o+=[B_x((0,24,5),(12,.5,8),ST2),B_x((0,-3,10.1),(12,3.0,.4),ST2),B_x((0,17,10.1),(12,3,.4),ST2)]; return np.concatenate(o)
gt_=np.random.default_rng(8)
def treasure(n=520):
    s=np.sign(gt_.uniform(-1,1,n)); x=s*(4.9+.9*gt_.normal(0,1,n)); y=gt_.uniform(-1.5,9,n); q=np.abs(np.sin(y*1.3+s))*.55; z=FZ+.05+q*np.maximum(0,1-np.abs(np.abs(x)-5.1)/1.1)*gt_.uniform(.5,1,n); return coins(np.stack([x,y,z],1),eul(gt_.uniform(-.6,.6,n),gt_.uniform(-.6,.6,n),gt_.uniform(0,6,n)),.15)
HALL=np.concatenate([hall(),treasure()]); BODY=sbody()
TO=np.array([[s*5.15,y,2.4] for s in(-1,1) for y in(.8,5.4,10)])
def torches(k=1): return np.concatenate([limb(p-[np.sign(p[0])*-.35,0,.95],p-[0,0,.1],.05,.11,(.10,.055,.025),.8,0,8) for p in TO]+[C_(TO-[0,0,.08],(.17,.17,.07),GO_,.3,1)])
def flames(t,k=1):
    g=np.random.default_rng(4); o=[]
    for i,p in enumerate(TO): n=130; u=(g.uniform(0,1,n)+t*g.uniform(1.0,1.9,n))%1; a=g.uniform(0,6.3,n); r=.15*(1-u)*g.uniform(0,1,n)**.5; q=np.stack([np.cos(a)*r+.07*u*np.sin(t*9+i+u*5),np.sin(a)*r,u*.72],1)+p; o.append(pts(q,.055*(1-.6*u)[:,None].mean(),np.stack([3.2*(1-u*.4),1.35*(1-u)**1.2,.22*(1-u)**3],1)*(1-u)[:,None]*.42*k))
    return np.concatenate(o)
def tl(t,k=1,top=1): f=lambda i: (.86+.14*math.sin(t*13+i*2.1)*math.sin(t*7.3+i))*k; return [light((-4.6,5.0,3.6),.3,(1,.50,.16),46*f(0)),light((4.6,5.0,3.6),.3,(1,.50,.16),46*f(1)),light((0,-1.0,9.4),.9,(.80,.90,1),205*top*k,(0,9.8,3.4),36,18,.12),light((-3.6,-4.6,4.2),.5,(1,.80,.60),38*k),light((-5.5,13,9.2),1,(.16,.42,1),210*k),light((5.5,13,9.2),1,(.16,.42,1),210*k),light((0,3,9.4),1,(.25,.50,1),42*k)]
def tenv(k=1): return env((.020*k,.013*k,.008*k),(.014*k,.009*k,.005*k),[((-.2,-.85,.6),26,(1.6*k,1.05*k,.6*k),.2),((-1,.1,.2),18,(2.2*k,.9*k,.25*k),.15),((1,.1,.2),18,(2.2*k,.9*k,.25*k),.15)],.35)
TF=(.017,(.010,.016,.030),(.020,.013,.011)); TFL=gloss((.105,.068,.040),.10,FZ,.55)
def motes_(t,n=260,c=(0,3,2.2),b=(4,6,4),k=1): g=np.random.default_rng(6); p=g.uniform(-1,1,(n,3))*b; p[:,2]=(p[:,2]-t*g.uniform(.05,.25,n)+b[2])%(2*b[2])-b[2]; p[:,0]+=.2*np.sin(t*.6+p[:,1]*3); return pts(p+np.asarray(c),.011,np.array([1.5,1.0,.5])*(.2+.5*g.uniform(0,1,n))[:,None]*k)
def dustfall(p,t,t0,n=90,w=.6,seed=2): 
    u=t-t0
    if not 0<u<1.4: return np.zeros((0,7))
    g=np.random.default_rng(seed); q=np.asarray(p)+np.stack([g.uniform(-w,w,n),g.uniform(-.35,-.05,n),-g.uniform(.1,1,n)*2.6*u*u-g.uniform(0,.4,n)],1); return pts(q,.020,np.array([.9,.62,.34])*(.55*(1-u/1.4)))
# ---- the desert at night
def pyramid(p,s,n=13,col=(.30,.20,.11),cap=0,capcol=(1,.6,.14)):
    k=np.arange(n); h=s*.64/n; w=s*.5*(1-k/n); o=solid(0,np.stack([0*k,0*k,(k+.5)*h],1),0,None,col,.85); o[:,13]=o[:,14]=w; o[:,15]=h/2*.98; o=[o,E_((0,0,n*h+.0),(s*.035,)*3,capcol,.3,0 if cap else 1,cap)]; return shift(np.concatenate(o),p)
gd=np.random.default_rng(11); DU=np.stack([gd.uniform(-60,60,46),gd.uniform(4,120,46),np.full(46,0.)],1); DW=gd.uniform(6,18,46); DS_=gd.normal(0,1,(900,3)); DS_[:,1]=np.abs(DS_[:,1]); DS_[:,2]=np.abs(DS_[:,2])*.75+.05; DS_/=np.linalg.norm(DS_,axis=1)[:,None]
def dunes(z=FZ,flat=0): a=solid(1,DU+[0,0,z-.2],0,rot('z',gd_y),(.26,.155,.075),.9); a[:,13]=DW; a[:,14]=DW*.45; a[:,15]=DW*.085; return a[np.abs(DU[:,0])>flat]
gd_y=gd.uniform(-.5,.5,46)
def stars(t,k=1): tw=.6+.4*np.sin(t*3+np.arange(900)*1.7); return pts(DS_*190+[0,0,0],.17,np.array([1.0,1.1,1.4])*(tw*k*np.random.default_rng(1).uniform(.15,1.1,900)**2)[:,None])
def dlx(k=1): return [light((-70,30,42),4,(.42,.62,1),30000*k),light((26,-14,8),3,(1,.45,.16),1500*k)]
def nenv(k=1): return env((.004*k,.008*k,.026*k),(.020*k,.022*k,.050*k),[((-.8,.3,.5),16,(.5*k,.8*k,1.6*k),.2)],1)
NFL=np.array([1,.25,.15,.070,.9,0,FZ,1.2,0,0,0,0],np.float32); NF=(.0055,(.026,.030,.066),(.014,.014,.032))

def outside(t,ix,size=1.7,yaw=-.30,pos=(0,0,0),glow=1): a=np.concatenate([BODY,shead(HPOS,t,glow),grid(ix)]); return shift(turn(scale(shift(a,(0,-9,-FZ)),size),rot('z',np.array(yaw))),V3(*pos)+V3(0,0,FZ))
