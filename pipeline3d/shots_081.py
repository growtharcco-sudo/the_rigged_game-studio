"""081: the casino robbed through its fish tank. All scenes; build(t) returns the 3D state at time t (seconds)."""
from eng import *
import json as _j
from shots_070 import eul,lerp,ace,GOLDL,BLUE,text,fnt,fade,GO,WH,CC,cs
from shots_080 import coins,dust,fit,shade
PI=math.pi; HERE_Q=os.path.join(HERE,'..','queue','081_fish_tank_heist')
if not os.path.exists(HERE+'/tex/vip.png'): subprocess.check_call(['python3',HERE+'/tank_tex.py'])
VIP,TANK=tex(HERE+'/tex/vip.png'),tex(HERE+'/tex/tank.png'); GOLD=(1,.60,.19); STEEL=(.55,.58,.63); TEAL=(.25,.85,1); RED=np.array([3.4,.22,.14])
def V3(*a): return np.array(a,float)
def shift(a,d): a=a.copy(); a[:,1:4]+=np.asarray(d); return a
def turn(a,R,o=(0,0,0)):   # rotate a group of prims about o
    a=a.copy(); o=np.asarray(o,float); a[:,1:4]=(a[:,1:4]-o)@R.T+o; a[:,4:13]=(R@a[:,4:13].reshape(-1,3,3)).reshape(-1,9); return a
def box(pos,h,color,rough=.4,metal=0,emis=0,coat=0,R=None,r=0): return solid(0,pos,h,R,color,rough,metal,emis,coat,r)
def vip(pos,R,scale=1,tint=(1,1,1),emis=0):
    a=cards(np.atleast_2d(pos),R,np.zeros(len(np.atleast_2d(pos)),int),scale); a[:,17]=VIP; a[:,18]=a[:,19]=0; a[:,20]=a[:,21]=1; a[:,27:30]=tint; a[:,32]=emis; a[:,34:37]=(.6,.42,.12); return a
def pts(p,size,col): p=np.atleast_2d(p); n=len(p); return np.concatenate([p,np.broadcast_to(np.reshape(size,(-1,1)),(n,1)),np.broadcast_to(np.atleast_2d(col),(n,3))],1)
def water(t,k=1): return np.array([0,0,0,0,1,0,-99,0,0,k,t,0],np.float32)
def wfloor(f_,t,k=1): f_=f_.copy(); f_[9]=k; f_[10]=t; return f_
# ---- the goldfish: scales are gold coins, fins are playing cards
_s=np.array([0,.04,.10,.2,.32,.45,.6,.75,.88,1]); _h=np.array([.05,.15,.25,.37,.44,.44,.36,.23,.13,.09]); HW=.60
def prof(s): return np.maximum(np.interp(s,_s,_h),.40*np.sqrt(np.clip(1-((1-2*np.asarray(s)-.53)/.455)**2,0,1))*(np.asarray(s)<.30))
_sc=[]
for k,s in enumerate(np.arange(.092,.955,.0395)):
    h=prof(s); n=max(5,int(round(2*PI*h*.8/.112))); 
    for j in range(n): _sc.append((s,2*PI*(j+.5*(k%2))/n,.082*(.55+.55*h/.44)))
_sc=np.array(_sc); _q=np.maximum(np.interp(_sc[:,0],_s,_h),.40*np.sqrt(np.clip(1-((1-2*_sc[:,0]-.53)/.455)**2,0,1))*(_sc[:,0]<.30)); _sc=_sc[~((np.abs(1-2*_sc[:,0]-.72)<.115)&(np.abs(_q*np.sin(_sc[:,1])-.085)<.115))]; _ib=np.linspace(.24,.985,18)
def swim(s,t,ph,A=.20): return A*(.12+s*s)*np.sin(t*7.5+ph-3.6*s)
def fan(base,ang,yaw,sc,seed,axis=0):   # cards fanned out in the body's vertical plane
    ang=np.asarray(ang); n=len(ang); d=np.stack([-np.cos(ang)*np.cos(yaw),-np.cos(ang)*np.sin(yaw),np.sin(ang)],1); nr=np.stack([-np.sin(yaw)*np.ones(n),np.cos(yaw)*np.ones(n),np.zeros(n)],1); x=np.cross(d,nr); R=np.stack([x,d,nr],2); pos=np.asarray(base)+d*(CH*.46*sc)+nr*(np.arange(n)-n/2)[:,None]*.006
    return cards(pos,R,(np.arange(n)*7+seed)%52,sc)
def fish(pos,yaw,pitch=0,size=1,t=0,ph=0,color=GOLD,roll=0,seed=0,blink=0):
    s,th,r=_sc.T; h=prof(s); w=h*HW; y0=swim(s,t,ph); n=np.stack([np.zeros_like(s)+.10,np.cos(th)/HW,np.sin(th)],1); dh=(prof(s+.02)-prof(s-.02))/.08; n[:,0]=dh*1.0*-1*-1; n/=np.linalg.norm(n,axis=1)[:,None]
    f_=np.tile([1.,0,0],(len(s),1)); f_-=n*(f_*n).sum(1)[:,None]; f_/=np.linalg.norm(f_,axis=1)[:,None]; ax=n+.30*f_; ax/=np.linalg.norm(ax,axis=1)[:,None]; b=np.cross(ax,f_); b/=np.linalg.norm(b,axis=1)[:,None]; fx=np.cross(b,ax)
    p=np.stack([1-2*s,y0+w*np.cos(th),h*np.sin(th)],1)+n*.012; sc=coins(p,np.stack([fx,b,ax],2),r,.24,color,plain=True); sc[:,15]=.007; sc[:,39]=.6; koi=np.clip(np.sin(s*11+2.2*np.sin(th+.6)+seed)*1.6+.15,0,1)[:,None]; sc[:,27:30]=(sc[:,27:30]*(1-koi)+np.array([1,.20,.035])*koi)*(.82+.18*np.sin(s*40+th*3))[:,None]
    o=[sc]; hi=prof(_ib); bd=solid(1,np.stack([1-2*_ib,swim(_ib,t,ph),0*_ib],1),0,None,(.95,.34,.05),.28,0,0,1); bd[:,13]=.085; bd[:,14]=hi*HW*.97; bd[:,15]=hi*.97; o.append(bd); o.append(solid(1,[[.53,float(swim(.2,t,ph)),0]],(.455,.238,.400),color=color,rough=.27,metal=1))
    e=swim(.12,t,ph); ey=[[.735,e+q*.213,.095] for q in(-1,1)]; o.append(solid(1,ey,(.092,.050,.092),color=(.95,.93,.88),rough=.2,coat=1)); o.append(solid(1,[[.755,e+q*.246,.098] for q in(-1,1)],(.056,.030,.056*(1-.9*blink)),color=(.004,.004,.006),rough=.08,coat=1))
    op=.5+.5*math.sin(t*4+ph); o.append(solid(1,[[.985,swim(.02,t,ph),-.02]],(.030,.045,.022+.022*op),color=(.05,.012,.01),rough=.6)); o.append(solid(1,[[.972,swim(.02,t,ph),.02+.018*op],[.972,swim(.02,t,ph),-.055-.018*op]],(.040,.060,.018),color=color,rough=.25,metal=1))
    ty=1.5*float(swim(1,t-.12,ph)); o.append(fan([-.93,float(swim(.97,t,ph)),0],np.radians([-58,-39,-20,0,20,39,58]),ty*2.2,.62,seed)); o.append(fan([.18,float(swim(.41,t,ph)),.36],np.radians([62,48,34,20]),.10*math.sin(t*5+ph),.50,seed+20)); o.append(fan([-.30,float(swim(.65,t,ph)),-.27],np.radians([-62,-42]),.1*math.sin(t*5+ph),.36,seed+30))
    for q in(-1,1):
        a=np.radians([-10,-32,-54]); fl=.55+.35*math.sin(t*6+ph+q); d=np.stack([-np.cos(a)*math.cos(fl),q*np.full(3,math.sin(fl)),np.sin(a)*math.cos(fl)],1); d/=np.linalg.norm(d,axis=1)[:,None]; nr=np.cross(d,[0,0,1.]); nr/=np.linalg.norm(nr,axis=1)[:,None]; R=np.stack([np.cross(d,nr),d,nr],2); o.append(cards(np.array([.42,float(swim(.29,t,ph))+q*.20,-.12])+d*CH*.20+nr*np.arange(3)[:,None]*.006,R,np.array([seed+40,seed+41,seed+45])%52,.40))
    a=np.concatenate(o); a[:,1:4]*=size; a[:,13:17]*=size; M=rot('z',np.array(yaw))@rot('y',np.array(-pitch))@rot('x',np.array(roll)); a=turn(a,M); a[:,1:4]+=np.asarray(pos); return a
# ---- the hackers: a shark made of red light
_xs=np.array([0,.03,.08,.16,.27,.40,.55,.70,.84,.94,1]); _xh=np.array([.02,.13,.26,.42,.54,.55,.43,.28,.14,.07,.06]); g_=np.random.default_rng(81); SN=30000
ss_=np.where(g_.uniform(size=SN)<.62,np.round(g_.uniform(0,1,SN)*64)/64,g_.uniform(0,1,SN)); st_=np.where(g_.uniform(size=SN)<.35,np.round(g_.uniform(0,1,SN)*26)/26,g_.uniform(0,1,SN))*2*PI; sh_=np.interp(ss_,_xs,_xh); SB=np.stack([3-5.9*ss_,sh_*.80*np.cos(st_),sh_*np.sin(st_)*np.where(np.sin(st_)<0,.80,1)],1); SNM=np.stack([.35-ss_*.7,np.cos(st_),np.sin(st_)],1); SNM/=np.linalg.norm(SNM,axis=1)[:,None]
def tri(a,b,c,n): u,v_=g_.uniform(size=(2,n)); k=u+v_>1; u[k],v_[k]=1-u[k],1-v_[k]; e=g_.uniform(size=n)<.35; v_=np.where(e,0*v_,v_); return np.array(a)+(np.array(b)-a)*u[:,None]+(np.array(c)-a)*v_[:,None]
SF=np.concatenate([tri((-2.75,0,.02),(-3.95,0,1.55),(-3.15,0,.05),2600),tri((-2.75,0,-.02),(-3.55,0,-.95),(-3.12,0,-.02),1700),tri((.75,0,.50),(-.45,0,1.42),(-.50,0,.44),2600)]+[tri((1.05,q*.40,-.18),(-.45,q*1.75,-.62),(.10,q*.42,-.24),2600) for q in(-1,1)])
def shark(t,pos,yaw,pitch=0,size=1,cp=None,k=1,roll=0,col=RED,speed=4.2):
    p=np.concatenate([SB,SF]); s=(3-p[:,0])/5.9; p=p.copy(); p[:,1]+=.55*(.06+np.clip(s,0,1.2)**2)*np.sin(t*speed-3.0*s); M=rot('z',np.array(yaw))@rot('y',np.array(-pitch))@rot('x',np.array(roll)); p=p@M.T*size+np.asarray(pos); a=np.full(len(p),.42)
    if cp is not None: v_=np.asarray(cp)-p[:SN]; v_/=np.linalg.norm(v_,axis=1)[:,None]; d=((SNM@M.T)*v_).sum(1); a[:SN]=np.where(d>-.05,.10+.95*np.clip(1-np.abs(d),0,1)**2.0,.02)
    b=(.55+.45*np.sin(s*46-t*9))*k*a; out=[pts(p,.0165*size,col[None]*b[:,None])]
    e=np.array([[2.42,q*.335,.13] for q in(-1,1)]); e[:,1]+=.55*.06*math.sin(t*speed-.3); e=e@M.T*size+np.asarray(pos); out.append(pts(np.repeat(e,2,0),np.array([.055,.15]*2)*size,np.array([[14,11,8],[2.0,.4,.25]]*2)*k)); return np.concatenate(out)
def swirl(P_,u,target,turns=1.3):   # pull every point into one spot, spiralling
    u=np.asarray(u)[:,None]; q=P_.copy(); d=q[:,:3]-target; a=u[:,0]*turns*2*PI; c,s=np.cos(a),np.sin(a); d=np.stack([d[:,0]*c-d[:,2]*s,d[:,1],d[:,0]*s+d[:,2]*c],1)*(1-u); q[:,:3]=target+d; q[:,3]*=(1-.6*u[:,0]); return q
# ---- props
def bubbles(t,n,bx,off,seed=1,k=1):
    g=np.random.default_rng(seed); p=g.uniform(-1,1,(n,3))*bx; r=g.uniform(.010,.035,n); p[:,2]=(p[:,2]+t*(.35+r*14)+bx[2])%(2*bx[2])-bx[2]; p[:,0]+=.05*np.sin(t*3+p[:,2]*4+g.uniform(0,6,n)); return solid(1,p+off,0+r[:,None],None,(.55,.8,.85),.05,1) if n else None
def motes(t,n,bx,off,seed=2,k=1): 
    g=np.random.default_rng(seed); p=g.uniform(-1,1,(n,3))*bx; p[:,2]=(p[:,2]+t*.05+bx[2])%(2*bx[2])-bx[2]; p[:,0]+=.12*np.sin(t*.5+p[:,2]*2); return pts(p+off,.007,np.array([.5,1.1,1.0])*g.uniform(.05,.8,(n,1))*k)
def kelp(t,xs,ys,h,seed=3):
    o=[]; g=np.random.default_rng(seed)
    for x,y in zip(xs,ys): n=int(h*g.uniform(5,8)); z=np.arange(n)*.17; sw=.10*z*np.sin(t*1.1+x*2+z*1.3); a=solid(1,np.stack([x+sw,y+0*z,z+.08],1),(.075,.02,.13),rot('y',.35*np.where(np.arange(n)%2,1,-1)+0*z),(.03,.30,.12),.4,0,0,0); o.append(a)
    return np.concatenate(o)
_gg=np.random.default_rng(12); GC_=_gg.integers(0,4,330)
def gravel(w,d,z=0): x=_gg2[:,0]*w; y=_gg2[:,1]*d; return chips(np.stack([x,y,z+.02+.05*_gg2[:,2]],1),[CC[c] for c in GC_],eul(_gg2[:,3]*.35,_gg2[:,4]*.35,_gg2[:,2]*6),.13,.018)
_gg2=_gg.uniform(-1,1,(330,5)); _gg2[:,2]=np.abs(_gg2[:,2])
def thermo(t,o=(0,0,0),k=1,hot=.55,size=1):   # smart thermometer, 2 units tall, front faces -y
    P_=[box([[0,.05,1.05]],(.30,.045,1.05),(.75,.78,.80),.35,coat=1,r=.0),box([[0,.055,1.05]],(.335,.035,1.085),(1,.62,.22),.22,1),box([[0,-.012,1.25]],(.085,.018,.72),(.02,.025,.03),.3,coat=1)]
    L=.10+1.25*hot; P_.append(solid(1,[[0,-.05,.36]],(.15,.10,.15),color=(1,.04,.02),rough=.15,emis=2.4*k,coat=1)); P_.append(solid(2,[[0,-.045,.45+L/2]],(.042,.042,L/2),color=(1,.05,.02),rough=.2,emis=2.4*k)); 
    n=13; z=.62+np.arange(n)*.105; w=np.where(np.arange(n)%3==0,.055,.032); a=box(np.stack([.10+w,np.full(n,-.002),z],1),1,(.05,.05,.06),.6); a[:,13]=w; a[:,14]=.006; a[:,15]=.006; P_.append(a)
    bl=.5+.5*math.sin(t*9); P_.append(solid(1,[[-.17,-.01,1.93]],(.032,.02,.032),color=(.15,.7,1),emis=6*(bl>.35)*k+.2)); P_.append(solid(2,[[0,.05,2.33]],(.012,.012,.24),color=(.1,.1,.1),rough=.4,metal=1)); P_.append(solid(1,[[0,.05,2.60]],(.045,.045,.045),color=(.15,.7,1),emis=(3+5*bl)*k))
    a=np.concatenate(P_); a[:,1:4]*=size; a[:,13:17]*=size; return shift(a,o)
def wifi(t,c,size=1,k=1,col=(.25,1.1,2.2)):
    o=[]; a=np.linspace(PI*.22,PI*.78,90)
    for q in range(3): u=(t*.8+q/3)%1; r=(.12+.75*u)*size; o.append(pts(np.stack([c[0]+np.cos(a)*r,np.full(90,c[1]),c[2]+np.sin(a)*r],1),.013*size,np.array(col)*k*(1-u)*min(1,u*6)))
    return np.concatenate(o)
def tank(t,o=(0,0,0),w=1.72,d=.80,h=1.62,k=1):   # aquarium seen from the room; o = centre of its floor
    z=0; P_=[box([[0,d,h]],(w,.03,h),(1,1,1),.8,emis=1.25*k)]; P_[0][:,17]=P_[0][:,22]=TANK; P_[0][:,38]=1; P_[0][:,[18,19]]=0; P_[0][:,[20,21]]=1; P_[0]=turn(P_[0],rot('x',np.array(PI/2)),(0,d,h)); P_[0][:,13:16]=(w,h,.03)
    b=.07; e=[]; 
    for zz in(-.07,2*h+.07): e+= [([0,-d,zz],(w+b*2,b,b)),([0,d,zz],(w+b*2,b,b)),([-w-b,0,zz],(b,d,b)),([w+b,0,zz],(b,d,b))]
    for x in(-w-b,w+b):
        for y in(-d,d): e.append(([x,y,h],(b*.8,b*.8,h)))
    P_.append(np.concatenate([box([q],r,GOLD,.24,1) for q,r in e])); P_.append(box([[0,0,-.75]],(w+.25,d+.2,.60),(.015,.012,.014),.25,coat=1)); P_.append(box([[0,0,-.20]],(w+.32,d+.27,.03),GOLD,.24,1)); P_.append(box([[0,0,-.02]],(w,d,.02),(.05,.12,.11),.8))
    P_.append(box([[0,0,2*h+.02]],(w,d,.012),(.25,.8,.9),.3,emis=.9*k)); a=gravel(w*.96,d*.9,.0); P_.append(a); P_.append(kelp(t,[-1.5,-1.3,-.95,1.2,1.4,1.55],[.5,.2,.6,.6,.3,.55],1.9)); return shift(np.concatenate(P_),o)
def vault(t,op=0,wheel=0):   # round door in a steel wall at y=0, radius 1.5, hinge on the left
    n=48; a=np.arange(n)*2*PI/n; rr=2.62; w=[]; ring=box(np.stack([np.cos(a)*rr,np.full(n,.15),np.sin(a)*rr],1),(1.0,.18,.186),(.10,.105,.12),.32,1,R=rot('y',-a)); w.append(ring)
    a2=np.arange(72)*2*PI/72; w.append(box(np.stack([np.cos(a2)*1.60,np.full(72,-.06),np.sin(a2)*1.60],1),(.07,.06,.072),GOLD,.22,1,R=rot('y',-a2)))
    w+=[box([[q*4.6,.2,0]],(1.6,.2,6),(.05,.052,.06),.35,1) for q in(-1,1)]+[box([[0,.2,q*4.6]],(6,.2,1.5),(.05,.052,.06),.35,1) for q in(-1,1)]
    Rx=rot('x',np.array(PI/2)); D=[solid(2,[[0,-.02,0]],(1.52,1.52,.20),Rx[None],STEEL,.26,1),solid(2,[[0,-.24,0]],(1.18,1.18,.04),Rx[None],(.34,.36,.40),.22,1),solid(2,[[0,-.30,0]],(.42,.42,.05),Rx[None],GOLD,.2,1)]; b=np.arange(16)*2*PI/16; D.append(solid(2,np.stack([np.cos(b)*1.34,np.full(16,-.24),np.sin(b)*1.34],1),(.075,.075,.05),np.tile(Rx,(16,1,1)),GOLD,.2,1))
    q=np.arange(5)*2*PI/5+wheel; D.append(solid(1,np.stack([np.cos(q)*.42,np.full(5,-.44),np.sin(q)*.42],1),(.44,.045,.045),rot('y',-q),STEEL,.18,1)); q=np.arange(64)*2*PI/64+wheel; D.append(solid(1,np.stack([np.cos(q)*.84,np.full(64,-.44),np.sin(q)*.84],1),(.055,.055,.055),color=GOLD,rough=.2,metal=1)); D.append(solid(1,[[0,-.44,0]],(.14,.10,.14),color=GOLD,rough=.2,metal=1))
    D=turn(np.concatenate(D),rot('z',np.array(-op)),(-1.6,-.05,0)); return np.concatenate(w+[D])
UF=(.062,(.010,.20,.30),(.001,.016,.040))
def uenv(k=1): return env((.30*k,.42*k,.42*k),(.05*k,.05*k,.05*k),[((-.35,-.8,.75),34,(3.4*k,2.7*k,1.7*k),.25),((.2,.7,.8),30,(.6*k,2.0*k,2.2*k),.2),((1,-.5,-.05),24,(1.6*k,1.3*k,.9*k),.2)],0)
def ulights(k=1,x=0,y=0): return [light((x+1.5,y-3.5,5.5),.4,(1,.92,.72),105*k),light((x-4,y+1,5),.6,(.35,.95,1),70*k),light((x+3.5,y+4,3.5),.7,(.25,.8,1),60*k),light((x,y-4.5,.2),.6,(1,.75,.5),16*k)]
# ---- A: under water, nose to nose with the fish (0 to 3.2)
def shotA(t):
    u=t/3.2; q=ei(u,1.6); p=lerp(V3(.40,1.30,.98),V3(-1.55,-1.9,1.25),q); yaw=lerp(-PI/2-.42,-PI/2-1.25,eio(u)); o=[fish(p,yaw,.05+.10*math.sin(t),1.0,t,0)]
    for k,(x,y,z,s,ph,vx) in enumerate(((-2.3,4.6,2.0,.72,1.3,1.1),(2.3,5.4,.4,.8,2.6,-1.0),(-1.2,7.2,.2,.8,4.0,.9),(1.4,3.6,2.35,.5,5.1,-1.3))): o.append(fish((x+vx*t*.55,y-.35*t,z+.10*math.sin(t+ph)),(-.5 if vx>0 else PI+.5),0,s,t,ph,seed=k*5,color=GOLD if k%2 else (1,.42,.14)))
    a=ace(t,.15,1.0); a=turn(a,rot('z',np.array(0.)),(0,0,0)); a[:,1:4]=a[:,1:4]*2.3+V3(-1.15,8.3,-3.0); a[:,13:17]*=2.3
    o+= [a,bubbles(t,90,V3(2.6,3,2.4),V3(0,2.5,1.2)),kelp(t,[-2.6,-2.2,2.5,2.9],[3,4,3.4,2.6],3.4)]; return dict(prims=np.concatenate(o),cam=cam((.18*math.sin(t*.7),-1.75,1.02),(0,2,1.08),56,roll=.05*math.sin(t)),focus=float(np.linalg.norm(p+V3(.1,-.8,0)-V3(0,-1.75,1.02))),aperture=.012,lights=ulights(1.15),env=uenv(),floor=water(t,.85),fog=UF,parts=motes(t,500,V3(3,4,2.5),V3(0,2.5,1.2)),exposure=1.12,bloom=.55)
# ---- B1..B3: cameras, guards, a vault (3.2 to 5.85)
def lasers(t,y=2.0,k=1):
    P_=[]; a=np.array([-.5,-.28,-.06,.18,.42]); 
    for j,q in enumerate(a): P_.append(solid(2,[[0,y+j*.25,1.4+j*.35-.6]],(.010,.010,5),rot('y',np.array(PI/2+q+.05*math.sin(t*2+j)))[None],(1,.05,.03),.5,emis=7*k))
    return np.concatenate(P_)
def seccam(t,pan): 
    a=np.concatenate([box([[0,-.10,0]],(.34,.62,.26),(.60,.61,.62),.32,coat=1),box([[0,-.22,.29]],(.39,.70,.03),(.70,.70,.70),.3,coat=1),solid(2,[[0,-.76,0]],(.215,.215,.06),rot('x',np.array(PI/2))[None],(.02,.02,.025),.2,coat=1),solid(2,[[0,-.79,0]],(.235,.235,.03),rot('x',np.array(PI/2))[None],GOLD,.2,1),solid(1,[[0,-.80,0]],(.17,.10,.17),color=(.01,.012,.03),rough=.05,coat=1),solid(1,[[.24,-.73,-.17]],(.035,.03,.035),color=(1,.04,.02),emis=16*(math.sin(t*16)>-.3)+1)])
    a=turn(a,rot('z',np.array(pan))@rot('x',np.array(.20))); return np.concatenate([a,solid(2,[[0,.35,.55]],(.07,.07,.55),color=(.3,.3,.32),rough=.3,metal=1),solid(1,[[0,.1,.02]],(.16,.16,.16),color=(.3,.3,.32),rough=.3,metal=1),box([[0,.35,1.1]],(3,3,.05),(.03,.028,.03),.7)])
def shotB(t):
    if t<4.55:
        s=t-3.2; pan=lerp(-1.0,.10,eio(s/.85)); pr=np.concatenate([seccam(t,pan),shift(lasers(t,.7),(0,0,-1.0))]); return dict(prims=shift(pr,(0,0,0)),cam=cam((.42,-3.7+.25*s,-.85),(0,0,-.02),46,roll=-.06),focus=3.0,aperture=.012,lights=[light((-2,-3,.8),.4,GOLDL,46),light((3,-1,-1.2),.5,BLUE,30),light((0,2.6,-.3),.5,(1,.08,.04),22)],env=env((.02,.02,.03),(.02,.012,.012),[((-.7,-.8,.2),22,(3,2.2,1.3),.1),((.9,-.6,-.3),18,(.5,.7,1.8),.1),((0,-1,-.6),16,(1.2,.2,.15),.2)],.4),exposure=1.05,bloom=.6)
    if t<5.28:
        s=t-4.55; o=[]
        for k,(x,y) in enumerate(((0,0),(-1.25,1.7),(1.25,1.7),(-2.3,3.4),(2.3,3.4))): o.append(shift(ace(t+k,.95,.9),(x,y,-.25)))
        return dict(prims=np.concatenate(o),cam=cam((.3-.3*s,-4.3+.9*s,1.75),(0,2.1,1.75),50),focus=5.8,aperture=.008,lights=[light((0,-.5,6),.4,GOLDL,120,(0,2,.5),35,22,1),light((-4,1,3.5),.6,BLUE,60),light((4,1,3.5),.6,(1,.2,.1),50)],env=env((.015,.016,.024),(.008,.006,.006),[((0,-.8,.6),22,(1.9,1.4,.85),.12),((-1,.4,.4),18,(.4,.7,1.9),.1),((1,.3,.2),16,(1.6,.4,.2),.1)],.2),floor=gloss(refl=.4),beam=.0022,beam_far=12,exposure=1.1,bloom=.6)
    s=t-5.28; return dict(prims=vault(t,0,-s*2.2),cam=cam((.9-.5*s,-4.9+1.0*s,-.5),(0,0,.0),50,roll=.05),focus=4.4,aperture=.008,lights=[light((2.5,-4,3),.4,GOLDL,110),light((-4,-3,1),.6,BLUE,70),light((0,-4,-2.5),.7,(1,.8,.6),30)],env=env((.03,.032,.045),(.02,.015,.012),[((.6,-.9,.6),26,(3.4,2.5,1.5),.1),((-1,-.5,.1),20,(.6,.85,2.0),.1),((.1,-1,-.5),20,(1.4,1.0,.6),.2)],.3),exposure=1.0,bloom=.55)
# ---- C: the aquarium in the lobby, then its thermometer (5.85 to 10.7)
TH=V3(.98,-.42,.05); TS=.62
def tankfish(t,mood=0,n=5):
    o=[]; 
    for k in range(n): w=.42+.08*k; a=t*w+k*1.9; R_=(1.12-.10*k,.32); x=math.cos(a)*R_[0]-.22; y=.12+math.sin(a)*R_[1]; vx,vy=-math.sin(a)*R_[0],math.cos(a)*R_[1]; o.append(fish((x,y,.85+.44*k+.08*math.sin(t+k)),math.atan2(vy,vx),.1*math.cos(t+k),(.40,.27,.24,.21,.19)[k],t*1.0,k*1.7,GOLD if k%2==0 else (1,.42,.14),seed=k*9))
    return np.concatenate(o)
def troom(t,k=1): return dict(lights=[light((0,-.2,3.6),.7,(.35,.95,1),46*k),light((1.5,-4.5,5),.5,GOLDL,70*k),light((-5,-2,3),.7,BLUE,26*k),light((0,-2.6,.5),.6,(.3,.9,1),9*k)],env=env((.03,.09,.11),(.01,.02,.02),[((0,.2,1),34,(.8*k,2.2*k,2.4*k),.2),((.6,-1,.5),22,(3*k,2.2*k,1.3*k),.1),((-1,-.6,.2),18,(.5*k,1.0*k,1.9*k),.1)],.25),floor=wfloor(gloss((.012,.014,.016),.45,-1.35),t,.8))
def shotC(t):
    s=t-5.85; q=eio((t-7.75)/1.25); o=[tank(t),tankfish(t),thermo(t,TH,1,.5+.05*math.sin(t),TS),bubbles(t,46,V3(2.1,.6,1.25),V3(0,0,1.3)),box([[0,3.0,2]],(9,.05,4),(.09,.07,.06),.6),box([[x,2.93,2] for x in(-5.4,-3.6,-1.8,0,1.8,3.6,5.4)],(.03,.03,4),GOLD,.25,1)]; cp=lerp(V3(-1.5+.35*s,-8.7+.55*s,.95),V3(.68+.05*s,-2.75+.08*s,1.0),q); tg=lerp(V3(0,0,1.15),V3(.96,-.4,.95),q); d=troom(t); hd=TH+V3(0,.03,2.60*TS)
    return dict(d,prims=np.concatenate(o),cam=cam(cp,tg,lerp(48,46,q)),focus=float(np.linalg.norm(lerp(V3(0,-.4,1),TH+V3(0,0,.7),q)-cp)),aperture=lerp(.006,.014,q),parts=np.concatenate([motes(t,260,V3(2.2,.7,1.3),V3(0,0,1.35)),wifi(t,hd,TS*1.0,float(smooth(8.9,9.3,t)))]),exposure=1.08,bloom=.6)
# ---- D: something is watching from the dark water, E: it slips inside (10.7 to 15.62)
def shotD(t):
    s=t-10.7; tp=V3(.62,0,.0); app=ei(s/3.4,1.5); sp=lerp(V3(-3.4,17,2.6),V3(-1.0,3.3,1.75),app); yaw=-PI/2+.20-.30*app; cp=V3(-.05+.05*s,-3.6+.10*s,1.32); tg=V3(.02,1,1.42); u=0
    if t>14.0: r_=t-14.0; sp=lerp(sp,V3(-.6,1.6,1.4),eo(r_/.6)); yaw-=.3*r_
    S=shark(t,sp,yaw,-.06,.70,cp,k=lerp(.10,1.15,app)); bulb=tp+V3(0,-.08,.36)*1.15
    if t>14.35: n=len(S); g=np.random.default_rng(4).uniform(0,.55,n); S=swirl(S,ei((t-14.35-g)/.62,2.2),bulb,.9)
    k=1+6*float(smooth(14.7,15.4,t)); hot=.45+.5*float(smooth(14.7,15.45,t)); z=float(ei((t-14.85)/.77,2.4)); cp=lerp(cp,bulb+V3(0,-.30,0),z); tg=lerp(tg,bulb,float(eio((t-14.6)/.6)))
    o=[thermo(t,tp,min(k,3.2),hot,1.15),bubbles(t,70,V3(2.6,3,2.4),V3(0,1.5,1.4)),kelp(t,[-2.2,-1.7,2.1,2.6],[1.4,2.6,2.4,1.6],2.6),gravel(4,3,-.02)]; dm=lerp(.80,.20,float(smooth(10.7,13.2,t)))
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,50,roll=.04*math.sin(t)),focus=max(.35,float(np.linalg.norm(tp+V3(0,0,1.2)-cp))),aperture=.006,lights=ulights(dm)+[light(tuple(bulb+V3(0,-.5,0)),.2,(1,.1,.05),1.5*k)],env=uenv(dm),floor=water(t,.85),fog=(.10,tuple(np.array(UF[1])*dm),UF[2]),parts=np.concatenate([S,motes(t,420,V3(3,3,2.5),V3(0,1.5,1.4)),wifi(t,tp+V3(0,.05,2.6*1.15),1.15,1)]),exposure=1.1,bloom=.65)
# ---- F: the private network, a city of light (15.62 to 18.5)
gn=np.random.default_rng(16); _T=[(x,y) for y in range(-2,34) for x in(-4,-3,-2,-1,1,2,3,4)]; TX_=np.array([(np.sign(x)*(1.05+(abs(x)-1)*1.55)+gn.normal(0,.05),y*1.45) for x,y in _T]); TH_=gn.uniform(.8,3.4,len(_T))*(1+.25*np.abs(TX_[:,0]))
_lk=np.concatenate([np.stack([np.full(n:=int(h*34),k),gn.uniform(.1,2*h-.1,n),gn.uniform(-.42,.42,n),gn.integers(0,2,n)],1) for k,h in enumerate(TH_)]); LK=_lk[:,0].astype(int); LC=np.where(gn.uniform(size=(len(LK),1))<.72,np.array([[.12,1.0,1.5]]),np.array([[2.0,1.0,.25]]))*gn.uniform(.3,1.6,(len(LK),1)); LPH=gn.uniform(0,6.28,len(LK))
def city(t,y0,y1,tint=0):
    m=(TX_[:,1]>y0)&(TX_[:,1]<y1); n=m.sum(); a=box(np.stack([TX_[m,0],TX_[m,1],TH_[m]],1),1,(.05,.075,.10),.30,coat=1); a[:,13]=.48; a[:,14]=.48; a[:,15]=TH_[m]; e=box(np.stack([TX_[m,0],TX_[m,1],2*TH_[m]+.02],1),(.50,.50,.02),(.1,.8,1),.4,emis=1.6); 
    q=m[LK]; k=LK[q]; f_=_lk[q,3]; sx=-np.sign(TX_[k,0]); p=np.stack([TX_[k,0]+np.where(f_==0,sx*.485,_lk[q,2]),TX_[k,1]+np.where(f_==0,_lk[q,2],-.485),_lk[q,1]],1); b=(.35+.65*(np.sin(t*7+LPH[q])>-.2))[:,None]; return np.concatenate([a,e]),pts(p,.021,LC[q]*b)
def streams(t,y0,y1,n=2600,seed=3):
    g=np.random.default_rng(seed); ln=g.integers(-4,5,n)*1.55*.5; y=(g.uniform(0,1,n)*(y1-y0)+t*g.choice([5,8,-6],n))%(y1-y0)+y0; z=g.choice([.03,.03,.9,1.7],n); return pts(np.stack([np.where(z<.1,ln,g.choice([-.5,.5],n)*.9),y,z],1),.020,np.where(g.uniform(size=(n,1))<.75,np.array([[.15,1.1,1.6]]),np.array([[2.2,1.1,.3]]))*g.uniform(.2,1.2,(n,1)))
def shotF(t):
    s=t-15.62; Y=lerp(-1.5,25,(s/2.88)**1.15); wx=.35*math.sin(s*2.2); cp=V3(-wx*.9,Y-3.3,1.95+.25*math.sin(s*1.5)); sp=V3(wx,Y+.6,1.35+.12*math.sin(s*3)); a,p=city(t,Y-6,Y+24); S=shark(t,sp,PI/2+.22*math.cos(s*2.2),0,.52,cp,1.5,roll=.25*math.sin(s*2.2),speed=8)
    return dict(prims=a,cam=cam(cp,sp+V3(0,2.6,.45),62,roll=.16*math.sin(s*2.2)),focus=3.9,aperture=.0018,lights=[light(tuple(sp+V3(0,0,1.0)),.5,(1,.12,.06),9,shadow=False),light(tuple(cp+V3(0,6,6)),1,(.3,.8,1),60)],env=env((.01,.05,.08),(.01,.02,.03),[((0,1,.55),18,(.1,.5,.7),.2),((-1,.3,.4),18,(.4,1.0,1.8),.1),((1,.3,.3),16,(1.8,1.0,.4),.1)],.2),floor=gloss((.004,.006,.010),.6),fog=(.055,(.006,.10,.17),(.003,.04,.075)),parts=np.concatenate([S,p,streams(t,Y-6,Y+26)]),exposure=1.12,bloom=.75)
# ---- G: past the chips, past the cash (18.5 to 22.2)
gh=np.random.default_rng(18); NC=900
def heap(n,cx,cy,R_,H_,seed): g=np.random.default_rng(seed); r=R_*np.sqrt(g.uniform(0,1,n)); a=g.uniform(0,2*PI,n); z=H_*np.clip(1-(r/R_)**1.25,0,1)+g.uniform(-.05,.02,n); return np.stack([cx+r*np.cos(a),cy+r*np.sin(a),z+.05],1),g.uniform(-.55,.55,(n,2)),g.uniform(0,6.28,n),g.integers(0,4,n)
hA=[heap(330,x,y,1.7,1.35,k) for k,(x,y) in enumerate(((-2.2,-5.6),(2.2,-3.6),(-2.3,-1.0),(2.3,.8),(-2.3,3.0),(2.3,5.2)))]; hB=[heap(420,x,y,1.8,1.45,k+19) for k,(x,y) in enumerate(((2.3,11.0),(-2.3,12.6),(2.2,14.8)))]
CH_=np.concatenate([chips(p,[CC[c] for c in q],eul(e[:,0],e[:,1],z),.26,.040) for p,e,z,q in hA]); CO_=np.concatenate([coins(p,eul(e[:,0],e[:,1],z),.24,.22) for p,e,z,q in hB])
def shotG(t):
    s=t-18.5; Y=lerp(-2.6,17.5,s/3.7); sp=V3(.35*math.sin(s*1.7),Y,2.15+.15*math.sin(s*2)); cp=V3(lerp(.35,-.35,eio(s/3.4)),Y+4.3-.3*s,1.15+.25*math.sin(s*.9)); S=shark(t,sp,PI/2+.2*math.cos(s*1.7),.02,.50,cp,1.35,roll=.2*math.sin(s*1.7),speed=7); pr=CH_ if Y<4 else np.concatenate([CH_,CO_]) if Y<10 else CO_
    return dict(prims=pr,cam=cam(cp,sp+V3(0,.4,-.62),58,roll=.10*math.sin(s*1.7)),focus=4.2,aperture=.005,lights=[light(tuple(sp+V3(0,.4,-.6)),.4,(1,.12,.06),9,shadow=False),light((2.5,Y+1.5,5.5),.5,GOLDL,95),light((-4,Y+5,4),.7,(.3,.75,1),60)],env=env((.03,.05,.07),(.01,.01,.01),[((.5,-.6,.8),28,(3.0,2.2,1.3),.12),((-1,.4,.3),20,(.4,.9,1.9),.1),((0,1,.3),20,(1.6,1.1,.6),.2)],.2),floor=gloss((.006,.007,.010),.28),fog=(.05,(.004,.045,.07),(.002,.012,.02)),parts=np.concatenate([S,dust(t,300,[4,6,2.5],[0,Y+3,2])]),exposure=1.12,bloom=.65)
# ---- H: the list (22.2 to 27.1)
NV=432; vr=np.arange(NV)//36; va=(np.arange(NV)%36)*2*PI/36+vr*.087; vz=(vr-5.5)*1.02
def shotH(t):
    s=t-22.2; sp_=.16*s; a=va+sp_*np.where(vr%2,1,-1)*.8; gl=float(smooth(23.35,23.6,t)); R0=4.3; wv=np.clip(1-np.abs((t-23.5)*9-np.abs(vz))/2.2,0,1); R=rot('z',a+PI/2)@rot('x',np.full(NV,PI/2)); pos=np.stack([np.cos(a)*(R0-.25*wv),np.sin(a)*(R0-.25*wv),vz],1); pr=[vip(pos,R,1.0,emis=0)]; pr[0][:,32]=.12+.45*gl+1.3*wv; pr[0][:,33]=.15; pr[0][:,4:13]=(R@np.diag([-1,1,-1.])).reshape(-1,9)
    q=eio((t-24.0)/.9); cp=lerp(V3(math.sin(s*.35)*1.2,-2.6,-1.6+.5*s),V3(.15,-2.3,.10),q); tg=lerp(V3(math.sin(s*.5)*1.5,3,.5+.5*s),V3(0,1,.05),q); h_=float(eo((t-24.05)/.9)); mv=(1-h_); hero=V3(-.02+1.8*mv,.15+3.2*mv,.12+.9*mv); yw=-.30+.62*(t-24.6)*.35+2.4*mv; Rh=rot('z',np.array(yw))@rot('x',np.array(PI/2)); pr.append(vip(hero[None],Rh[None],1.55,emis=.10)) if t>24.05 else None; 
    an=PI*.2+s*1.15; S=shark(t,V3(math.cos(an)*2.3,math.sin(an)*2.3,-.8+.3*math.sin(s)),an+PI/2,0,.42,cp,1.2,roll=-.35,speed=7)
    return dict(prims=np.concatenate(pr),cam=cam(cp,tg,56,roll=.08*math.sin(s)),focus=lerp(5,2.5,q),aperture=lerp(.004,.014,q),lights=[light((0,0,5),.6,GOLDL,16+14*gl),light((0,-1.5,-4.5),.6,(.3,.8,1),16),light((1.8,-3,2),.4,GOLDL,30*q)],env=env((.03,.03,.04),(.01,.02,.03),[((.4,-1,.5),24,(3.0,2.2,1.3),.12),((-1,-.4,.2),18,(.4,.9,1.9),.1) ],.2),parts=np.concatenate([S,dust(t,400,[3.5,3.5,4],[0,0,0])]),exposure=1.1,bloom=.6)
# ---- I: out the way they came in (27.1 to 31.6), J: the fish knows nothing (31.6 to 36.5)
NJ=150; gj=np.random.default_rng(27); jt=27.25+np.sort(gj.uniform(0,3.3,NJ)); je=gj.uniform(-PI,PI,(NJ,3)); jw=gj.uniform(-2,2,(NJ,3)); jr=gj.uniform(.25,1.0,NJ)
def shotI(t):
    s=t-27.1; u=(t-jt)/1.9; m=(u>0)&(u<1); u_=u[m]; bulb=TH+V3(0,-.08,.36*TS); a=u_*7+je[m,0]*.35; r=jr[m]*(.05+1.0*u_**.8)*np.minimum(1,u_*5); pos=bulb+np.stack([np.cos(a)*r*1.1-.9*u_,-.15-.9*np.sin(u_*PI)*jr[m]+np.sin(a)*r*.45,.1+4.6*u_**1.25],1); e=je[m]+jw[m]*(t-jt[m])[:,None]
    o=[tank(t),tankfish(t),thermo(t,TH,2.2,.95,TS),bubbles(t,46,V3(2.1,.6,1.25),V3(0,0,1.3)),box([[0,3.0,2]],(9,.05,4),(.09,.07,.06),.6),box([[x,2.93,2] for x in(-5.4,-3.6,-1.8,0,1.8,3.6,5.4)],(.03,.03,4),GOLD,.25,1)]; 
    if m.any(): o.append(vip(pos,eul(e[:,0],e[:,1],e[:,2]),(.12+.34*np.minimum(1,u_*2.2)),emis=.25,tint=(1,.62,.5)))
    q=eio(s/3.6); cp=lerp(V3(.95,-2.5,.75),V3(-.4,-8.4,1.7),q); tg=lerp(V3(.85,0,.75),V3(.0,0,1.75),q); d=troom(t); d['lights']=d['lights']+[light(tuple(bulb+V3(0,-.6,.1)),.2,(1,.12,.06),5)]
    n=2600; g=np.random.default_rng(6); w=(g.uniform(0,1,n)+t*.55*g.uniform(.7,1.2,n))%1; a=w*8+g.uniform(0,6.28,n); r=g.uniform(.1,1,n)*(.05+.9*w); sp=pts(bulb+np.stack([np.cos(a)*r-.9*w,-.2+np.sin(a)*r*.5,.1+4.8*w**1.25],1),.012,RED[None]*(1-w)[:,None]*.5*float(smooth(27.1,27.6,t)))
    return dict(d,prims=np.concatenate(o),cam=cam(cp,tg,lerp(48,54,q),roll=.05*math.sin(s)),focus=float(np.linalg.norm(TH+V3(0,-.3,.8)-cp)),aperture=lerp(.012,.005,q),parts=np.concatenate([motes(t,260,V3(2.2,.7,1.3),V3(0,0,1.35)),sp]),exposure=1.08,bloom=.62)
def shotJ(t):
    s=t-31.6; q=eio((t-33.85)/1.1); o=[]; tw=lerp(0,1,q); p=V3(.05+.04*math.sin(t*1.3)-1.5*q,1.05+.5*q,1.12+.04*math.sin(t*2)); bl=float(abs(t-32.75)<.07 or abs(t-33.0)<.06); o.append(fish(p,-PI/2-.30+.10*math.sin(t*.9)-.9*q,.02,1.0,t*.55,0,blink=bl))
    for k,(x,y,z,s_,ph,vx) in enumerate(((-2.4,5.0,2.2,.7,1.3,.7),(2.4,5.8,.5,.8,2.6,-.6),(.6,7.4,2.8,.7,4.0,-.6))): o.append(fish((x+vx*s*.6,y,z),(-.4 if vx>0 else PI+.4),0,s_,t,ph,seed=k*5,color=GOLD if k%2 else (1,.42,.14)))
    h_=float(eo((t-33.8)/1.6)); cpz=V3(.12,.10,lerp(2.9,1.16,h_)+.03*math.sin(t*1.4)); yw=lerp(3.4,.14,float(eo((t-33.8)/2.1)))+.06*math.sin(t*1.1); o.append(vip(cpz[None],(rot('z',np.array(yw))@rot('y',np.array(.10*math.sin(t)))@rot('x',np.array(PI/2+.05)))[None],1.05,emis=.12))
    o+=[bubbles(t,80,V3(2.6,3,2.4),V3(0,2.5,1.2)),kelp(t,[-2.6,-2.2,2.5,2.9],[3,4,3.4,2.6],3.4)]; cp=V3(.10*math.sin(t*.7),-1.75,1.05); return dict(prims=np.concatenate(o),cam=cam(cp,(0,2,1.10),50,roll=.03*math.sin(t)),focus=lerp(1.95,1.95,q),aperture=.012,lights=ulights(1.1),env=uenv(),floor=water(t,.85),fog=UF,parts=motes(t,500,V3(3,4,2.5),V3(0,2.5,1.2)),exposure=1.12,bloom=.55)
# ---- K: the vault is empty (36.5 to 39.9)
def shotK(t):
    s=t-36.5; op=2.05*float(eio((s-.55)/1.9)); g=float(smooth(37.0,38.4,t)); q=eio((s-.6)/2.6); room=np.concatenate([box([[0,3.2,-1.62]],(2.4,3,.05),(.10,.08,.06),.4,coat=1),box([[0,6.2,0]],(3,.05,3),(.16,.11,.06),.6)]+[box([[x,3.4,z]],(.5,2.6,.03),STEEL,.3,1) for x in(-1.85,1.85) for z in(-.8,0,.8)]); cp=lerp(V3(1.1,-5.4,-.4),V3(.1,-2.9,-.05),q)
    return dict(prims=np.concatenate([vault(t,op,-3.2*float(eio(s/.7))),room]),cam=cam(cp,(lerp(0,.05,q),0,0),lerp(48,54,q),roll=.05*(1-q)),focus=lerp(5,5.5,q),aperture=.005,lights=[light((2.5,-4,3),.4,GOLDL,90),light((-4,-3,1),.6,BLUE,60),light((0,3.4,1.9),.4,(1,.72,.35),62*g+.01,(0,2.6,-1.5),62,40,1),light((0,5.0,.2),.5,(1,.7,.35),34*g+.01,(0,-4,0),40,20,1)],env=env((.03,.032,.045),(.02,.015,.012),[((.6,-.9,.6),26,(3.4,2.5,1.5),.1),((-1,-.5,.1),20,(.6,.85,2.0),.1),((.1,-1,-.5),20,(1.4,1.0,.6),.2)],.3),beam=.0030*g+1e-6,beam_far=12,parts=dust(t,260,[1.4,3,1.4],[0,2,0],g),exposure=1.02,bloom=.6)
# ---- L: the people who keep coming back (39.9 to 45.5)
NP_=216; pr_=np.arange(NP_); rk=pr_//36; pa=(pr_%36)*2*PI/36+rk*.09; prd=1.15+rk*.34
def shotL(t):
    s=t-39.9; dark=float(smooth(42.55,42.72,t)); on=float(smooth(39.9,40.1,t)); k=on*(1-dark); a=pa+(t-38)*(.42-.035*rk)*np.where(rk%2,-1,1); rx=prd*1.0; x=np.cos(a)*rx; y=-.75+np.sin(a)*rx*.80; hop=.035*np.abs(np.sin(t*9+pr_*1.7)); m=(np.hypot(x,(y-2.2)*1.0)>1.25)&(y<1.02)&(t<42.72 or pr_<1); x,y,hop=x[m],y[m],hop[m]; n=len(x); col=GOLD; sc=1.45
    P_=[solid(1,np.stack([x,y,.105*sc+hop],1),(.052*sc,.052*sc,.105*sc),color=col,rough=.24,metal=1),solid(1,np.stack([x,y,.245*sc+hop],1),(.047*sc,)*3,color=col,rough=.2,metal=1),solid(2,np.stack([x,y,.012+hop],1),(.066*sc,.066*sc,.012),color=col,rough=.24,metal=1),ace(t,.35+.45*float(smooth(41.4,42.0,t)),(.35+.65*on) if dark<.5 else 1.15,.02*math.sin(t*1.2)),chips(cs[:,:3],[CC[int(c)] for c in cs[:,3]],rot('z',cs[:,2]*9),.30,.05)]
    q=eio((t-40.0)/2.2); cp=lerp(V3(.7,-4.35,.80),V3(0,-5.6,2.35),q); tg=lerp(V3(-.1,-.6,.55),V3(0,1.0,1.30),q)
    if t>42.71: cp=V3(0,-5.1,1.65); tg=V3(0,1.2,1.62)
    cp=cp+V3(math.sin(t*91),0,math.cos(t*77))*(.05*math.exp(-max(0,t-42.55)*6)*(t>42.55))
    return dict(prims=np.concatenate(P_),cam=cam(cp,tg,46),lights=[light((0,-.6,7.4),.4,GOLDL,165*k+.01,(0,.3,.3),27,19,1),light((-3.2,4.6,4.2),.6,BLUE,62*k+1.2,(0,2.1,2.2),40,25),light((3.2,4.6,4.2),.6,(1,.55,.25),46*k+.6,(0,2.1,2.2),40,25),light((0,-5,3),1,(1,.8,.6),13*k)],env=env((.012*k,.014*k,.022*k),(.006*k,.005*k,.004*k),[((0,-.8,.6),24,(2.2*k,1.6*k,.95*k),.12),((-1,.5,.4),18,(.4*k,.7*k,1.9*k),.1),((.1,.8,.62),30,(1.8*k,1.25*k,.7*k),.25)],.2),floor=felt(fade=6.5),beam=.0022,beam_far=13,parts=dust(t,420,[2.6,2.6,2.2],[0,.6,2.2],k,size=.007),focus=lerp(2.1,5.6,q),aperture=.012,exposure=1.1,bloom=.6)
TOTAL=45.5
SHOTS=[(0,3.2,shotA),(3.2,5.85,shotB),(5.85,10.7,shotC),(10.7,15.62,shotD),(15.62,18.5,shotF),(18.5,22.2,shotG),(22.2,27.1,shotH),(27.1,31.6,shotI),(31.6,36.5,shotJ),(36.5,39.9,shotK),(39.9,TOTAL,shotL)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotL
# ---------------- text on top
T=(lambda p: _j.load(open(p)) if os.path.exists(p) else dict(phrases=[],words=[]))(HERE_Q+'/timing.json'); KEY={'hackers','fish','tank.','thermometer','thermometer.','internet.','private','network.','not','high','roller','list.','biggest','gamblers.','steal.','treasure','people','back.','aquarium'}
def caps():
    out=[]
    for ph,ws in zip(T['phrases'],T['words']):
        ch=[c.split() for c in ph['cap'].split('|')]; k=0
        for c in ch: out.append([(w,ws[k+q][1],ws[k+q][2]) for q,w in enumerate(c)]); k+=len(c)
        assert k==len(ws)
    return out
CAP=caps()
def overlay(c,t):
    if t<42.6: shade(c,0,320,.40); shade(c,1920,1180,.62); text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(235,215,175),.75)
    for n,ch in enumerate(CAP):
        a=ch[0][1]-.06 if n else -1; b=min(CAP[n+1][0][1]-.06 if n+1<len(CAP) else 99,ch[-1][2]+.45)
        if not a<=t<b: continue
        sz=88; W_=99999
        while True:
            f=fnt('Inter-Black',sz); sp=f.measureText(' '); W_=[f.measureText(w.upper()) for w,_,_ in ch]
            if sum(W_)+sp*(len(ch)-1)<=910 or sz<60: break
            sz-=2
        pop=1+.10*(1-eo((t-a)/.18)) if n else 1; c.save(); c.translate(540,1430); c.scale(float(pop),float(pop)); x=-(sum(W_)+sp*(len(ch)-1))/2
        for k,(w,s0,e0) in enumerate(ch):
            on=t>=s0-.05 or n==0; key=w.lower() in KEY; text(c,w.upper(),x,30,f,(GO if key else WH) if on else (214,210,202),1 if on else .72,0,glow=.9 if key and on else 0); x+=W_[k]+sp
        c.restore()
    lab=fnt('Mono-Bold',36); CO=(235,225,205)
    a=fade(t,-1,3.1,.01,.2)
    if a>0: text(c,'TRUE STORY',540,236,fnt('Mono-Bold',46),GO,a,glow=.4)
    a=fade(t,8.55,10.6,.2,.1)
    if a>0: text(c,'SMART THERMOMETER',540,226,lab,CO,a); text(c,'ONLINE',540,322,fnt('Inter-Black',92),(120,225,255),a,glow=.5)
    a=fade(t,24.2,26.95,.2,.1)
    if a>0: text(c,'AS TOLD BY SECURITY FIRM DARKTRACE',540,206,fnt('Mono-Bold',32),CO,a)
    a=fade(t,15.75,18.4,.15,.1)
    if a>0: text(c,'INSIDE THE NETWORK',540,226,lab,CO,a); text(c,'ACCESS GRANTED',540,318,fnt('Inter-Black',84),(255,92,70),a)
    for b_,e_,s in((20.26,20.95,'CHIPS'),(21.53,22.15,'CASH')):
        a=fade(t,b_,e_,.08,.08)
        if a>0:
            f=fnt('Inter-Black',130); w=f.measureText(s); text(c,s,540,340,f,WH,a); c.drawRect(skia.Rect(540-w/2-30,284,540-w/2-30+(w+60)*float(eo((t-b_)/.22)),304),skia.Paint(AntiAlias=True,Color=skia.Color(255,70,50,int(255*a))))
    a=fade(t,31.9,33.8,.2,.15)
    if a>0:
        text(c,'CASINO NAME',540,226,lab,CO,a); c.drawRect(skia.Rect(240,262,840,346),skia.Paint(AntiAlias=True,Color=skia.Color(8,8,10,int(245*a)))); text(c,'NEVER MADE PUBLIC',540,398,fnt('Mono-Bold',32),(255,92,70),a)
    a=fade(t,38.9,39.85,.12,.08)
    if a>0: text(c,'EMPTY',540,340,fnt('Inter-Black',130),(255,92,70),a)
    a=fade(t,43.15,99,.5)
    if a>0: text(c,'THE RIGGED GAME',540,1010+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1082,fnt('Mono-Bold',38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1150,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t): return sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((3.2,.35,12),(4.55,.30,14),(5.28,.30,14),(5.85,.25,10),(15.62,.9,6),(22.2,.3,9),(27.1,.35,9)))
