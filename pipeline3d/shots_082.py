"""082: when Las Vegas sold atomic bombs as a show. All scenes; build(t) returns the 3D state at time t (seconds)."""
from eng import *
import json as _j
from shots_070 import eul,lerp,ace,GOLDL,BLUE,text,fnt,fade,GO,WH,CC,cs
from shots_080 import coins,dust,fit,shade
PI=math.pi; HERE_Q=os.path.join(HERE,'..','queue','082_atomic_vegas')
if not os.path.exists(HERE+'/tex/windows.png'): subprocess.check_call(['python3',HERE+'/bomb_tex.py'])
TXN={n:tex(HERE+f'/tex/{n}.png') for n in('n_casino','n_ton','n_atomic','n_cock','cal0','cal1','cal2','windows')}; GOLD=(1,.60,.19); STEEL=(.55,.58,.63); RX=rot('x',np.array(PI/2))
def V3(*a): return np.array(a,float)
def shift(a,d): a=a.copy(); a[:,1:4]+=np.asarray(d); return a
def turn(a,R,o=(0,0,0)): a=a.copy(); o=np.asarray(o,float); a[:,1:4]=(a[:,1:4]-o)@R.T+o; a[:,4:13]=(R@a[:,4:13].reshape(-1,3,3)).reshape(-1,9); return a
def scale(a,k,o=(0,0,0)): a=a.copy(); a[:,1:4]=(a[:,1:4]-o)*k+o; a[:,13:17]*=k; return a
def box(pos,h,color,rough=.4,metal=0,emis=0,coat=0,R=None,r=0): return solid(0,pos,h,R,color,rough,metal,emis,coat,r)
def panel(name,pos,w,h,emis=1.6,yaw=0,col=(1,1,1)):   # glowing picture, upright, faces -y (turned by yaw)
    pos=np.atleast_2d(pos); n=len(pos); R=np.matmul(rot('z',np.broadcast_to(yaw,(n,)).astype(float)),RX); a=solid(0,pos,0,R,col,.8); a[:,13]=w; a[:,14]=h; a[:,15]=.02; a[:,32]=emis; a[:,17]=TXN[name]; a[:,18]=a[:,19]=0; a[:,20]=a[:,21]=1; a[:,38]=1; return a
def pts(p,size,col): p=np.atleast_2d(p); n=len(p); return np.concatenate([p,np.broadcast_to(np.reshape(size,(-1,1)),(n,1)),np.broadcast_to(np.atleast_2d(col),(n,3))],1)
def pawns(x,y,z,sc,color=GOLD,rough=.22):
    x,y,z=np.broadcast_arrays(np.atleast_1d(x).astype(float),y,z); return np.concatenate([solid(1,np.stack([x,y,z+.105*sc],1),(.052*sc,.052*sc,.105*sc),color=color,rough=rough,metal=1),solid(1,np.stack([x,y,z+.245*sc],1),(.047*sc,)*3,color=color,rough=rough,metal=1),solid(2,np.stack([x,y,z+.012*sc],1),(.066*sc,.066*sc,.012*sc),color=color,rough=rough,metal=1)])
def coupe(pos,size=1,emis=2.2,liq=(1,.42,.08),tilt=0,yaw=0):   # gold cocktail glass, .5 tall, glowing drink
    n=12; u=(np.arange(n)+.5)/n; rr=.235*np.sin(np.clip(u*1.08+.10,0,1)*PI/2)**.8; P_=[solid(2,[[0,0,.012]],(.15,.15,.012),color=GOLD,rough=.18,metal=1),solid(1,[[0,0,.03]],(.07,.07,.035),color=GOLD,rough=.18,metal=1),solid(2,[[0,0,.17]],(.016,.016,.16),color=GOLD,rough=.18,metal=1),solid(1,[[0,0,.20]],(.032,.032,.022),color=GOLD,rough=.16,metal=1)]
    b=solid(2,np.stack([0*u,0*u,.32+u*.15],1),0,None,GOLD,.17,1); b[:,13]=b[:,14]=rr; b[:,15]=.0068; P_+=[b,solid(2,[[0,0,.478]],(.243,.243,.006),color=GOLD,rough=.14,metal=1),solid(2,[[0,0,.4845]],(.226,.226,.0035),color=liq,rough=.1,emis=emis,coat=1)]
    a=np.concatenate(P_); a[:,1:4]*=size; a[:,13:17]*=size
    if tilt: a=turn(a,rot('z',np.array(float(yaw)))@rot('y',np.array(float(tilt))))
    return shift(a,pos)
def stars(n,seed=8,r=300,k=1,zmin=.02):
    g=np.random.default_rng(seed); a=g.uniform(0,2*PI,n); z=g.uniform(zmin,1,n); q=np.sqrt(1-z*z); return pts(np.stack([np.cos(a)*q,np.sin(a)*q,z],1)*r,.0016*r*g.uniform(.5,1.1,n),np.array([.8,.85,1.1])*(g.uniform(.05,1,(n,1))**3*1.8*k))
def boom(pos,h,age,seed=0,sun=(-.75,-.25,.45),suncol=(.62,.26,.13),amb=(.026,.024,.060),fire=None,skirt=.8,dens=26,firecol=(3.2,1.35,.38)):
    return mushroom(pos,h,age,sun,suncol,amb,2.1*math.exp(-age*.42)+.34 if fire is None else fire,seed,dens,firecol,skirt)
DUSK=((.012,.014,.040),(.36,.125,.075))
# ---- the city below the terrace
gc=np.random.default_rng(21); _B=[]
for row in range(8):
    for col in range(-7,8):
        x=col*3.3+gc.uniform(-.5,.5)+(row%2)*1.2; y=9.5+row*5.2+gc.uniform(-.8,.8); hh=gc.uniform(1.6,4.2) if abs(x)<4.5 else gc.uniform(2.2,6.0); _B.append((x,y,hh,gc.uniform(.8,1.35),gc.uniform(.7,1.2),gc.uniform(.5,1.2)))
_B=np.array(_B); GZ=-9.0
def _city():
    x,y,h,w,d,k=_B.T; o=[]; b=solid(0,np.stack([x,y,GZ+h],1),0,None,(.05,.04,.055),.5,coat=1); b[:,13]=w; b[:,14]=d; b[:,15]=h; o.append(b)
    f_=panel('windows',np.stack([x,y-d-.03,GZ+h],1),1,1,.55); f_[:,13]=w*.94; f_[:,14]=h*.96; f_[:,32]=.55*k; f_[:,20]=1; o.append(f_)
    s=-np.sign(x); e=panel('windows',np.stack([x+s*(w+.03),y,GZ+h],1),1,1,.45,yaw=s*PI/2); e[:,13]=d*.94; e[:,14]=h*.96; e[:,32]=.4*k; o.append(e)
    m=np.arange(len(x)); q=m[(m%3==0)]; col=np.array([[1,.12,.08],[.08,.7,1],[1,.5,.08],[1,.12,.6]])[q%4]; t_=solid(0,np.stack([x[q],y[q],GZ+2*h[q]+.05],1),0,None,(1,1,1),.4,emis=5); t_[:,13]=w[q]+.05; t_[:,14]=d[q]+.05; t_[:,15]=.05; t_[:,27:30]=col; o.append(t_)
    for n,(sx,sy,sz,w_,h_,nm,e_) in enumerate(((-5.6,8.2,-2.6,.50,2.4,'n_casino',2.6),(5.9,8.6,-2.9,.50,2.4,'n_ton',2.4),(-3.3,15,-3.6,1.7,.46,'n_atomic',2.4),(3.9,16.5,-3.5,1.9,.43,'n_cock',2.4),(9.6,14,-1.2,.62,3.0,'n_casino',2.2),(-10,14.5,-1.4,.62,3.0,'n_ton',2.2),(-1.2,24,-4.2,1.6,.40,'n_cock',2.0),(1.5,33,-4.0,.55,2.7,'n_casino',2.0))): o.append(panel(nm,(sx,sy,sz),w_,h_,e_)); o.append(box([[sx,sy+.06,sz]],(w_*1.06,.05,h_*1.03),(.05,.04,.05),.4,1))
    return np.concatenate(o)
CITY=_city()
_g=np.random.default_rng(5); STL=np.stack([_g.choice([-1.75,-1.45,1.5,1.8,8.2,-8.4],900)+_g.normal(0,.05,900),_g.uniform(7,75,900),np.full(900,GZ+.12)],1); STC=np.where(STL[:,:1]<0,np.array([[2.4,1.9,1.2]]),np.array([[2.4,.25,.12]]))
def traffic(t): p=STL.copy(); p[:,1]=7+(p[:,1]-7+t*np.where(p[:,0]<0,-3.,3.))%68; return pts(p,.05,STC*.8)
# ---- the terrace: floor at z=0, rail at y=3.4
def bulbs(t,y=3.2,k=1,n=15):
    o=[]; 
    for j in(-1,1): u=np.linspace(0,1,n); x=j*(.15+u*4.2); z=4.15-1.0*np.sin(u*PI)*.55+u*.9; o.append(np.stack([x,y-u*3.2,z],1))
    p=np.concatenate(o); fl=.75+.25*np.sin(t*6+np.arange(len(p))*2.4); a=solid(1,p,(.055,.055,.065),color=(1,.62,.24),emis=1,rough=.4); a[:,32]=5.5*k*fl; return a
def terrace(t,k=1):
    n=19; x=np.linspace(-5.4,5.4,n); return np.concatenate([box([[0,-3.2,-.25]],(8,7.0,.25),(.045,.028,.032),.22,coat=1),box([[0,3.55,1.02]],(8,.05,.035),GOLD,.2,1),box([[0,3.55,.12]],(8,.04,.025),GOLD,.2,1),solid(2,np.stack([x,0*x+3.55,0*x+.55],1),(.022,.022,.45),color=GOLD,rough=.2,metal=1),bulbs(t,k=k)])
GX=np.array([-2.75,-2.25,.55,1.35,2.1,2.8,-3.4,3.45]); GY=np.array([2.2,1.05,2.75,2.3,1.35,2.5,1.3,1.6])
def guests(t,cheer=0,face=1,sc=3.6,glass=2.2):
    hop=.10*cheer*np.abs(np.sin(t*7+np.arange(8)*1.3)); o=[pawns(GX,GY,hop,sc)]
    for k in range(8): r=.5+.5*math.sin(t*2.2+k*1.7); o.append(coupe((GX[k]+(.30 if GX[k]<0 else -.30),GY[k]-.12*face,.52+hop[k]+.30*cheer+.05*r),.62,glass,tilt=.12*math.sin(t*2+k)))
    return np.concatenate(o)
def ace_at(t,x,y,yaw=0,size=1,**q): a=ace(t,**q); a=turn(a,rot('z',np.array(float(yaw))),(0,2.15,0)); a=scale(a,size,(0,2.15,0)); return shift(a,(x,y-2.15,0))
SKY=lambda k=1,warm=1: env((.010*k,.015*k,.052*k),(.62*k*warm,.17*k*warm,.060*k*warm),[((0,1,.02),26,(1.0*warm,.34*warm,.12*warm),.5),((-.8,-.6,.5),24,(1.6*k,1.1*k,.7*k),.15),((.9,-.5,.3),20,(.4*k,.5*k,1.3*k),.15)],1,5.5)
def sea(z=GZ,c=(.05,.030,.022),r=.22): return gloss(c,r,z,.2)
# ---- A: the party on the roof and the thing on the horizon (0 to 5.4)
def shotA(t):
    u=t/5.4; age=.72+t*.42; f_=1.0+.05*math.sin(t*23); cp=lerp(V3(.55,-5.2,1.75),V3(-.15,-4.1,2.05),eio(u*.98+.01)); tg=lerp(V3(.3,12,4.3),V3(.2,12,4.7),u)
    o=[CITY,terrace(t),guests(t,.7),ace_at(t,-1.05,2.2,PI-.25,.80,glow=1)]
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,54,roll=.03*math.sin(t*.8)),clouds=[(boom((3.8,78,GZ),52,age,3),60)],cloud_steps=88,focus=8.0,aperture=.0022,lights=[light((0,30,16),5,(1,.40,.14),2600*f_,shadow=False),light((-3.5,-1.0,4.2),.5,GOLDL,34),light((3.6,-2.5,3.4),.5,(1,.2,.45),20),light((-6,6,1),.8,(1,.15,.08),30,shadow=False)],env=SKY(1),floor=sea(),parts=np.concatenate([stars(700,zmin=.12),traffic(t),dust(t,220,[4,3,2.5],[0,1,2.4])]),exposure=1.08,bloom=.62)
# ---- B: sixty five miles of desert (5.4 to 9.3)
gb=np.random.default_rng(9); CAC=np.stack([gb.choice([-1,1],70)*gb.uniform(2.6,16,70),gb.uniform(3,120,70),gb.uniform(.5,1.15,70)],1); CAC=CAC[~((np.abs(CAC[:,0])<7)&(CAC[:,1]>58)&(CAC[:,1]<100))]; RK=np.stack([gb.uniform(-24,24,200),gb.uniform(1,120,200),gb.uniform(.05,.28,200)],1); RK=RK[np.abs(RK[:,0])>1.7]
def desert(road=True,cact=True):
    o=[]; 
    if cact:
        x,y,h=CAC.T; g=(.05,.10,.045); o.append(solid(1,np.stack([x,y,h*.9],1),np.stack([h*.16,h*.16,h],1),color=g,rough=.8)); 
        for s,z in((-1,.95),(1,1.2)): o.append(solid(1,np.stack([x+s*h*.36,y,h*z],1),np.stack([h*.10,h*.10,h*.38],1),color=g,rough=.8)); o.append(solid(1,np.stack([x+s*h*.20,y,h*(z-.28)],1),np.stack([h*.22,h*.09,h*.09],1),color=g,rough=.8))
    o.append(solid(1,np.stack([RK[:,0],RK[:,1],RK[:,2]*.3],1),np.stack([RK[:,2]*1.5,RK[:,2]*1.2,RK[:,2]],1),color=(.17,.085,.055),rough=.9))
    if road: y=np.arange(-6,64,1.6); o+= [box([[0,29,.004]],(1.35,36,.006),(.022,.020,.022),.55),box(np.stack([0*y,y,0*y+.014],1),(.045,.42,.004),(1,.62,.12),.5,emis=.5)]
    return np.concatenate(o)
DES=desert(); MIL=[]
for k,m in enumerate((10,20,30,40,50,60)): s=-1 if k%2 else 1; MIL.append(shift(digits(str(m),[[-.40,0,.98],[.40,0,.98]],np.stack([RX,RX]),.95,.13,GOLD,.2,.25),(s*1.95,m*.92,0))); MIL.append(box([[s*1.95,m*.92,.16]],(.05,.05,.20),GOLD,.25,1))
MIL=np.concatenate(MIL)
def tower(y=82,h=7.5,t=0):
    o=[]; w=1.0
    for sx in(-1,1):
        for sy in(-1,1): o.append(box([[sx*w*.75,y+sy*w*.75,h/2]],(.06,.06,h/2),STEEL,.35,1,R=(rot('y',np.array(-sx*.055))@rot('x',np.array(sy*.055)))[None]))
    n=6
    for k in range(n):
        z=(k+.5)*h/n; q=w*(1.12-.62*z/h)*.95; L=math.hypot(q,h/n/2)
        for s in(-1,1): o.append(box([[0,y-q,z]],(L,.03,.03),STEEL,.35,1,R=rot('y',np.array(s*math.atan2(h/n/2,q)))[None])); o.append(box([[s*q,y,z]],(.03,L,.03),STEEL,.35,1,R=rot('x',np.array(s*math.atan2(h/n/2,q)))[None]))
        o.append(box([[0,y,z+h/n/2]],(q,q,.025),STEEL,.4,1))
    o+=[box([[0,y,h+.03]],(.95,.95,.05),STEEL,.35,1),solid(1,[[0,y,h+.78]],(.66,.66,.70),color=(.10,.11,.12),rough=.25,metal=1),solid(2,[[0,y,h+.78]],(.69,.69,.05),color=GOLD,rough=.2,metal=1),solid(1,[[0,y-.60,h+1.12]],(.07,.07,.07),color=(1,.05,.03),emis=14*(math.sin(t*13)>0)+1)]; a=np.arange(8)*2*PI/8; o.append(solid(1,np.stack([np.cos(a)*.60,y+np.sin(a)*.60,0*a+h+.98],1),(.06,.06,.06),color=GOLD,rough=.2,metal=1)); return np.concatenate(o)
def shotB(t):
    s=t-5.4; q=float(eo(s/1.62,2.6)); Y=lerp(-3,59.0,q)+.5*max(0,s-1.6); up=eio((t-7.95)/1.2); D65=digits('65',[[-1.32,66,2.02],[1.32,66,2.02]],np.stack([RX@rot('y',np.array(.10)),RX@rot('y',np.array(-.10))]),2.95,.17,GOLD,.16,.10)
    cp=lerp(V3(.55*math.sin(s*1.2),Y,1.05),V3(0,66.0,6.2),up); tg=lerp(V3(0,Y+8,lerp(1.25,2.3,q)),V3(0,82,7.6),up); sp=float(np.clip((1-s/1.6),0,1))
    return dict(prims=np.concatenate([DES,MIL,D65,tower(t=t)]),cam=cam(cp,tg,lerp(62+16*sp,40,up),roll=.05*math.sin(s*2)),focus=lerp(7.5,15.5,up),aperture=.0018,lights=[light((-16,Y-6,16),2,(1,.55,.30),900),light((0,120,9),6,(1,.36,.14),1500,shadow=False),light((8,Y-3,9),1,BLUE,150),light((0,Y+2,5),.6,GOLDL,36*(1-up))],env=SKY(1,1.1),floor=felt((.17,.085,.05),0),parts=np.concatenate([stars(900,zmin=.05),dust(t,300,[7,9,2.6],[0,Y+6,2.4])]),exposure=1.12,bloom=.6)
# ---- C: the calendar (9.3 to 12.05)
gl=np.random.default_rng(31); NP2=56; cpos=np.stack([gl.uniform(-4.2,4.2,NP2),gl.uniform(1.6,8,NP2),gl.uniform(-4.2,4.6,NP2)],1); crot=gl.uniform(-1,1,(NP2,3))*np.array([.8,.7,1.0]); cw_=gl.uniform(-1.2,1.2,(NP2,3))
def page(pos,R,k,size=1,tint=(1,1,1)): a=cards(np.atleast_2d(pos),R,np.zeros(len(np.atleast_2d(pos)),int),size,.006); a[:,14]*=.955; a[:,17]=[TXN[f'cal{int(q)%3}'] for q in np.broadcast_to(k,(len(a),))]; a[:,18]=a[:,19]=0; a[:,20]=a[:,21]=1; a[:,22]=-1; a[:,16]=.004; a[:,27:30]=tint; a[:,34:37]=(.8,.7,.5); return a
def shotC(t):
    s=t-9.3; e=crot+cw_*(s-.9)*.6; R=eul(e[:,0],e[:,1]*.8,e[:,2])@RX; p=cpos+np.array([.25,-.5,.35])*(s-1.2)*(1+cw_[:,:1]*.3); o=[page(p,R,np.arange(NP2),1.55,(.85,.8,.75))]
    SZ=3.05; o.append(page([[0,.08,0]],RX[None],2,SZ)); hs=SZ*CH/2*.955
    for k,ts in enumerate((10.1,10.85,11.72)):
        u=(t-ts)/.85
        if u<=0: o.append(page([[0,.06-.012*(2-k),0]],RX[None],[1,0,2][k],SZ))
        elif u<1: v=ei(u,1.8); M=rot('x',np.array(-1.9*float(eo(u,2))+0.)); a=page([[0,0,0]],RX[None],[1,0,2][k],SZ); a=turn(a,M,(0,0,hs)); a=turn(a,rot('z',np.array(.9*v*(-1)**k))); o.append(shift(a,((-1)**k*3.4*v,-1.2*v,3.9*v)))
    n=9; x=np.linspace(-.95,.95,n); o.append(solid(2,np.stack([x,0*x-.01,0*x+hs+.0],1),(.055,.055,.016),rot('y',np.full(n,PI/2)),GOLD,.18,1)); o.append(box([[0,.10,hs+.06]],(1.18,.05,.07),GOLD,.2,1))
    cp=V3(.55-.35*s,-4.35+.42*s,-.10+.10*s); return dict(prims=np.concatenate(o),cam=cam(cp,(0,0,.06),50,roll=.07-.05*s),focus=float(-cp[1]),aperture=.012,lights=[light((-2.6,-4,4.2),.5,GOLDL,95),light((3.8,-2,-1.5),.6,(1,.22,.12),38),light((0,5.5,3),.7,BLUE,80)],env=env((.02,.016,.03),(.05,.018,.012),[((-.5,-.9,.5),24,(2.4,1.7,1.0),.12),((1,-.3,0),18,(1.4,.3,.2),.15),((0,1,.3),24,(.4,.2,.5),.3)],.6),parts=dust(t,260,[3,3,3],[0,1.5,0]),exposure=1.12,bloom=.55)
# ---- D: atomic cocktails (12.05 to 16.15)
gd=np.random.default_rng(44); CHP=np.concatenate([chips(np.stack([np.full(n,x)+.012*np.sin(np.arange(n)*2.7),np.full(n,y)+.012*np.cos(np.arange(n)*3.1),.026+np.arange(n)*.050],1),[CC[c]]*n,rot('z',np.arange(n)*1.3),.145,.024) for x,y,n,c in((-.92,.30,9,0),(-1.16,.02,5,3),(-.62,.66,12,2),(1.05,.55,8,3),(1.30,.20,11,0),(.80,.92,6,1))])
CDS=cards(np.array([[-.42,-.42,.006],[-.20,-.50,.010],[.52,-.36,.006],[.74,-.24,.010]]),rot('z',np.array([.35,.05,-.25,-.6])),[12,25,38,0],.62)
def cocktails(t,ash=0,emis=2.6):
    o=[CHP,CDS,coupe((0,0,0),1.15,emis)]
    for k,(x,y,s_) in enumerate(((-.62,1.35,1.0),(.42,1.75,1.0),(1.55,1.45,1.0),(-1.65,1.9,1.0),(1.0,2.7,1.0),(-.45,2.9,1.0))): o.append(coupe((x,y,0),s_,emis,[(1,.42,.08),(.15,.75,1),(1,.12,.35)][k%3]))
    return np.concatenate(o)
def signs(k=1): return np.concatenate([panel('n_atomic',(-.15,5.2,2.95),1.75,.47,2.6*k),panel('n_cock',(.1,5.2,1.90),1.95,.44,2.4*k),box([[0,5.4,2.4]],(6,.05,3.4),(.05,.02,.03),.5)])
def shotD(t):
    s=t-12.05; age=.10+max(0,t-12.45)*.62; zt=.4845*1.15; pull=eio((t-12.7)/2.3); cp=lerp(V3(.40,-1.75,.86),V3(-.45,-2.65,1.35),pull); tg=lerp(V3(0,0,.80),V3(0,.3,1.05),pull); dc=float(np.dot(V3(0,0,zt)-cp,(tg-cp)/np.linalg.norm(tg-cp)))
    fl=.8+.2*math.sin(t*17); return dict(prims=np.concatenate([cocktails(t),signs(1 if (t*7)%9>.5 else .55)]),cam=cam(cp,tg,44,roll=.03*math.sin(t)),clouds=[(boom((0,0,zt),1.12,age,11,sun=(.6,-.6,.55),suncol=(.62,.34,.22),amb=(.045,.035,.075),skirt=.36,fire=2.1*math.exp(-age*.42)+.38),dc,dc)] if t>12.42 else [],cloud_steps=88,focus=dc,aperture=.013,lights=[light((-1.8,-1.6,3.0),.35,GOLDL,34),light((1.9,.6,1.8),.4,(1,.22,.40),12),light((0,3.8,2.6),.6,(.25,.75,1),22),light((0,-.05,zt+.35),.10,(1,.45,.14),1.1*fl*min(1,age*2))],env=env((.02,.014,.025),(.03,.012,.012),[((-.5,-.8,.6),24,(2.6,1.8,1.1),.12),((0,1,.42),22,(.5,.9,1.4),.2),((1,-.2,.2),18,(1.4,.3,.5),.15)],.25),floor=felt(),parts=dust(t,220,[1.6,1.6,1.1],[0,.4,1.1],size=.005),exposure=1.1,bloom=.62)
# ---- E: before sunrise, white (16.15 to 19.25), then the fireball (19.25 to 20.65)
def shotE(t):
    s=t-16.15; f_=float(smooth(18.36,18.72,t)); dk=float(smooth(16.15,16.5,t)); cp=V3(.6-.25*s,8.0-.30*s,1.80); o=[terrace(t,1-.9*f_)[1:],box([[0,-3.2,-.25]],(8,7,.25),(.045,.028,.032),.22,coat=1),guests(t,0,-1),ace_at(t,-.35,1.35,PI,.80,narrow=.15*f_,glow=1+.3*f_)]; k=45+9000*f_**2
    o.append(panel('n_casino',(-3.1,-5.2,2.6),.55,2.75,2.2,yaw=PI)); o.append(panel('n_ton',(3.1,-5.2,2.6),.55,2.75,2.0,yaw=PI)); o.append(box([[0,-5.5,2]],(9,.1,5),(.05,.035,.045),.6))
    return dict(prims=np.concatenate(o),cam=cam(cp,(0,.6,1.42),46,roll=.03),focus=6.4,aperture=.006,lights=[light((1.5,16,4.5),1.2,(.75,.85,1) if f_<.02 else (1,.97,.90),k*.8+20),light((-3.4,-3.2,3.6),.5,(1,.16,.10),26),light((3.4,-3.2,3.6),.5,(1,.2,.5),24)],env=env((.010+.5*f_,.013+.5*f_,.030+.5*f_),(.012+.3*f_,.012+.3*f_,.018+.3*f_),[((0,1,.2),26,(.35+9*f_,.45+9*f_,.8+8.5*f_),.3)],.4),parts=np.concatenate([dust(t,260,[3.5,3,2.2],[0,1.5,2.2])]),exposure=1.08,bloom=.6+.6*f_)
def shotE2(t):
    s=t-19.25; age=.04+s*.62; sh=.07*math.exp(-max(0,s-.55)*4)*(s>.55); cp=V3(math.sin(t*83)*sh+.2,-3.3+.35*s,1.75+math.cos(t*71)*sh); k=1.6*math.exp(-s*1.1)+.7
    return dict(prims=np.concatenate([CITY,terrace(t,.6),guests(t,0),ace_at(t,-1.35,2.1,PI-.25,.80)]),cam=cam(cp,(.2,12,3.7),54,roll=.02),clouds=[(boom((4,78,GZ),56,age,7,fire=3.6*math.exp(-s*.45),suncol=(.8,.42,.24)),60)],cloud_steps=88,focus=7.5,aperture=.0018,lights=[light((0,34,8+10*s),5,(1,.52,.22),5200*k,shadow=False),light((0,20,5+4*s),2.0,(1,.55,.25),700*k),light((-3.5,-1,4.2),.5,GOLDL,12)],env=SKY(1.2,1+1.3*k),floor=sea(),parts=np.concatenate([stars(400,zmin=.15,k=.5),traffic(t)]),exposure=1.05,bloom=.75)
# ---- F: one hundred of them (20.65 to 25.3)
CL=[(-9,30,17,20.5,1),(9,38,18,20.95,2),(-1,60,21,21.35,3),(-24,56,20,21.75,4),(22,66,22,22.1,5),(-13,84,24,22.45,6),(11,92,24,22.8,8),(-34,98,25,23.1,9),(37,108,26,23.4,10),(-2,128,27,23.7,12),(-24,140,28,24.0,13),(24,150,28,24.25,14)]
def shotF(t):
    s=t-20.65; q=eio((t-22.0)/2.6); cp=lerp(V3(-1.6+.4*s,-9.6+.4*s,1.3),V3(.6,-11.5,5.2),q); tg=lerp(V3(0,6,3.3),V3(0,30,-1.6),q); rise=[float(eo((t-20.72-.10*k)/.55)) for k in range(3)]; zz=[-3.4+4.81*r for r in rise]; D=digits('100',[[-1.86+1.80*k,1.2,zz[k]] for k in range(3)],np.stack([RX]*3),2.07,.18,GOLD,.16,.06); fw=(tg-cp)/np.linalg.norm(tg-cp); c=[]; L=[]
    for x,y,h,t0,sd in CL:
        if t>t0: a=(t-t0)*.72+.05; c.append((boom((x,y,0),h,a,sd,skirt=.7),float(np.dot(V3(x,y,2)-cp,fw)))); L.append((x,y,h,a))
    c.sort(key=lambda z:-z[1]); L=sorted(L,key=lambda z:z[3])[:5]
    return dict(prims=np.concatenate([DES[len(CAC)*0:0],solid(1,np.stack([RK[:,0]*1.4,RK[:,1]*1.0,RK[:,2]*.3],1),np.stack([RK[:,2]*1.5,RK[:,2]*1.2,RK[:,2]],1),color=(.17,.085,.055),rough=.9),D]),cam=cam(cp,tg,56,roll=.03*math.sin(s)),clouds=c,cloud_steps=58,focus=float(np.linalg.norm(V3(0,1.2,1.5)-cp)),aperture=.0016,lights=[light((-14,-10,14),2,(1,.62,.36),620),light((9,-6,7),1,BLUE,90),light((-2,-11,7),1,GOLDL,190)]+[light((x,y-4,h*.45),1.6,(1,.45,.15),1500*math.exp(-a*1.3)+160,shadow=False) for x,y,h,a in L],env=SKY(1,1.15),floor=felt((.17,.085,.05),0),parts=np.concatenate([stars(700,zmin=.10),dust(t,240,[8,8,3],[0,2,3])]),exposure=1.1,bloom=.62)
# ---- G: what the party left out. Ash on the table (25.3 to 27.25), then the wind (27.25 to 31.0)
gh=np.random.default_rng(71); NA=900; AX=gh.uniform(-1,1,(NA,2)); AP=gh.uniform(0,1,NA); AR=gh.uniform(.005,.017,NA); AE=gh.uniform(-3,3,(NA,3))
def shotG(t):
    s=t-25.3; o=[cocktails(t,emis=1.3*(1-.45*float(smooth(25.6,26.6,t)))),signs(.0+.75*(math.sin(t*31)>.2)*(t<26.45)+.05)]; z=1.9-((AP*2.2+t*.30*(1+AR*30))%2.2); x=AX[:,0]*1.5+.10*np.sin(t*1.4+AP*20); y=AX[:,1]*1.3+.35+.08*np.cos(t*1.1+AP*30); land=z<.012; zz=np.where(land,.012+AR*.2,z); e=AE+t*1.6*(~land)[:,None]; a=solid(1,np.stack([x,y,zz],1),0,eul(np.where(land,0,e[:,0]),np.where(land,0,e[:,1]),e[:,2]),(.42,.40,.38),.9); a[:,13]=AR; a[:,14]=AR*.7; a[:,15]=AR*.22; o.append(a)
    m=AP<.75; r=np.sqrt(AP[m]/.75)*.25; an=AX[m,0]*PI*3; k=np.clip((s+.5)/2.2,0,1); lay=solid(1,np.stack([np.cos(an)*r,np.sin(an)*r,np.full(m.sum(),.4885*1.15)],1),0,None,(.36,.34,.33),.95); q_=(AX[m,1]*.5+.5)<k; lay[:,13]=lay[:,14]=AR[m]*1.1; lay[:,15]=.002; o.append(lay[q_])
    cp=V3(.42-.10*s,-1.45+.05*s,1.18-.04*s); return dict(prims=np.concatenate(o),cam=cam(cp,(0,.05,.50),44,roll=-.05),focus=1.62,aperture=.013,lights=[light((-1.6,-1.2,3.0),.35,(.80,.85,1),24),light((1.9,.6,1.8),.4,(.55,.65,1),8),light((0,3.6,2.4),.6,(1,.3,.12),14)],env=env((.018,.020,.028),(.016,.014,.014),[((-.5,-.8,.6),24,(1.2,1.25,1.5),.12),((0,1,.42),22,(.9,.35,.15),.2)],.25),floor=felt(),parts=dust(t,160,[1.6,1.6,1.1],[0,.4,1.1],.5,size=.004),exposure=1.05,bloom=.5)
def house(x,y,yaw,s=1,on=1,seed=0):
    P_=[box([[0,0,.55]],(.95,.70,.55),(.34,.29,.25),.8),box([[0,-.42,1.33]],(1.08,.60,.035),(.12,.05,.045),.8,R=rot('x',np.array(.62))[None]),box([[0,.42,1.33]],(1.08,.60,.035),(.12,.05,.045),.8,R=rot('x',np.array(-.62))[None]),box([[0,0,1.18]],(.93,.38,.13),(.34,.29,.25),.8),box([[.55,.25,1.72]],(.10,.10,.28),(.22,.10,.08),.8),box([[.0,-.71,.36]],(.17,.02,.36),(.10,.05,.04),.6)]
    for q in(-.55,.55): P_+=[box([[q,-.705,.62]],(.20,.02,.20),(1,.60,.22),.5,emis=3.2*on),box([[q,-.73,.62]],(.012,.012,.20),(.2,.17,.14),.6),box([[q,-.73,.62]],(.20,.012,.012),(.2,.17,.14),.6)]
    a=np.concatenate(P_); a[:,1:4]*=s; a[:,13:17]*=s; return shift(turn(a,rot('z',np.array(float(yaw)))),(x,y,0))
TOWN=np.concatenate([house(-1.9,3.0,.25,1.25,1),house(1.9,5.6,-.2,1.3,1),house(-2.6,9.5,.15,1.3,.8),house(3.4,12.5,-.3,1.35,.7),house(-.4,15.5,.05,1.35,.9),house(-6.2,14,.3,1.35,.6),house(7,18,-.2,1.4,.6)]+[np.concatenate([solid(2,[[x,y,1.7]],(.05,.05,1.7),color=(.09,.06,.05),rough=.8),box([[x,y,3.18]],(.55,.04,.035),(.09,.06,.05),.8),box([[x,y,2.86]],(.42,.04,.035),(.09,.06,.05),.8),box([[x+q,y,3.27] for q in(-.48,-.2,.2,.48)],(.025,.025,.06),(.35,.40,.42),.3,coat=1),box([[x+q,y+3.2,3.27] for q in(-.48,.48)],(.007,3.3,.007),(.02,.02,.02),.6)]) for x,y in((.35,1.8),(.45,8),(.55,14.5),(.65,21))])
gw=np.random.default_rng(81); NW_=60000; WU=gw.uniform(0,1,NW_); WL=gw.integers(0,11,NW_); WN=gw.normal(0,1,(NW_,3)); WS=gw.uniform(.6,1.3,NW_)
def wind(t,k=1,y0=34,y1=-7,v=.15):   # radioactive dust in long ribbons, blowing toward the camera
    u=(WU+t*v*WS)%1; y=y0+(y1-y0)*u; ph=WL*1.7; x=(WL-5)*1.45*(1-.25*u)+1.1*np.sin(y*.28+ph+t*.9)+WN[:,0]*(.34+.35*u); z=1.3+1.5*np.abs(np.sin(ph*2.3))+1.1*np.sin(y*.22+ph*1.3-t*.7)*.6+WN[:,2]*(.24+.28*u)+2.2*(1-u)**2; w=np.clip(u*6,0,1)*np.clip((1-u)*3.2-.45,0,1); c=np.where((WL%3==0)[:,None],np.array([[.75,1.05,.20]]),np.array([[1.15,.62,.20]])); return pts(np.stack([x,y,np.maximum(z,.05)],1),.010+.007*(WS-.6),c*(w*WS*.95*k)[:,None])
def shotG2(t):
    s=t-27.25; cp=V3(.9-.42*s,-4.6+.55*s,1.35+.30*s); on=1.; return dict(prims=np.concatenate([TOWN,solid(1,np.stack([RK[:,0],RK[:,1]*.4,RK[:,2]*.2],1),np.stack([RK[:,2],RK[:,2],RK[:,2]*.6],1),color=(.17,.085,.055),rough=.9)]),cam=cam(cp,(-.1,8,2.5),56,roll=.05-.03*s),clouds=[(boom((-3,62,0),32,2.4+s*.35,5,skirt=1.0),40)],cloud_steps=80,focus=8,aperture=.0007,lights=[light((-10,2,10),1.5,(1,.52,.28),230),light((0,30,9),3,(1,.42,.14),640,shadow=False),light((7,-4,7),1,BLUE,80)],env=SKY(1,.95),floor=felt((.15,.080,.05),0),fog=(.018,(.05,.030,.040),(.20,.085,.045)),parts=np.concatenate([wind(t,float(smooth(27.0,27.9,t))),stars(400,zmin=.15,k=.7)]),minr=.9,exposure=1.1,bloom=.6)
# ---- H: three billion dollars (31.0 to 37.72)
ROW=[('3',3.6,33.15),('000',1.2,33.37),('000',-1.2,33.59),('000',-3.6,33.81)]
def shotH(t):
    s=t-31.0; q=eio((t-32.2)/2.4); cp=lerp(V3(-1.0,-4.3,1.15),V3(.5,-9.6,3.2),q)+V3(.10*max(0,s-3),0,0); tg=lerp(V3(-1.55,3,1.5),V3(0,5,5.0),q); o=[TOWN[:0],house(-1.75,1.6,.22,.95,1),house(1.95,1.9,-.25,.95,.9)]; y=9.2; base=6.75
    for k,(tx_,z,t0) in enumerate(ROW):
        u=float(eo((t-t0)/.75)); zz=lerp(-9,z+base,u); n=len(tx_); x=(np.arange(n)-(n-1)/2)*1.90; o.append(digits(tx_,np.stack([x,0*x+y,0*x+zz],1),np.stack([RX]*n),2.2,.18,GOLD,.17,.05))
    lit=float(smooth(33.15,34.15,t)); sh=.035*math.exp(-abs(t-34.0)*5); cp=cp+V3(math.sin(t*90)*sh,0,math.cos(t*77)*sh); g=np.random.default_rng(3); n=1500; p=g.uniform(-1,1,(n,3))*[7,7,4]; p[:,2]=(p[:,2]-t*.42*g.uniform(.6,1.4,n)+4)%8-4; p[:,0]+=.3*np.sin(t*.8+p[:,2]*2)
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,50,roll=.02*math.sin(t)),focus=lerp(6.5,17,q),aperture=.0035,lights=[light((-8,-6,12),1.2,(1,.66,.40),420*(.35+.65*lit)),light((6,-3,8),1,BLUE,120),light((0,15,2),2.5,(1,.36,.14),360,shadow=False),light((0,-4,14),.8,GOLDL,300*lit+.01,(0,9,5),36,20,1)],env=SKY(.9,.8),floor=felt((.13,.070,.045),0),beam=.0004,beam_far=24,parts=np.concatenate([pts(p+[0,3,4],.011,np.array([.62,.58,.52])*g.uniform(.1,.9,(n,1))),stars(500,zmin=.12)]),exposure=1.1,bloom=.58)
# ---- I: the end of the world, on stage (37.3 to the end)
NCU=26
def curtain(t,op):
    o=[]; 
    for s in(-1,1):
        u=(np.arange(NCU)+.5)/NCU; w=lerp(2.75,.62,op); x=s*(2.75-u*w)+.012*np.sin(t*1.4+u*20); y=3.75+.085*np.cos(np.arange(NCU)*PI)+.03*np.sin(t*1.1+u*9); a=solid(2,np.stack([x,y,0*x+2.9],1),0,None,(.52,.012,.018),.62,coat=.4); a[:,13]=w/NCU*.95; a[:,14]=a[:,13]; a[:,13]=a[:,14]=np.maximum(.075,w/NCU*.95); a[:,15]=2.9; o.append(a)
    x=np.linspace(-2.7,2.7,27); o.append(solid(1,np.stack([x,0*x+3.55,5.35+.10*np.cos(x*3.5)],1),(.13,.13,.62),color=(.60,.015,.02),rough=.6)); o.append(solid(1,np.stack([x,0*x+3.47,4.76+.10*np.cos(x*3.5)],1),(.055,.055,.055),color=GOLD,rough=.2,metal=1)); return np.concatenate(o)
def arch(t,k=1):
    P_=[box([[s*3.0,3.5,2.9]],(.26,.20,3.1),GOLD,.24,1) for s in(-1,1)]+[box([[0,3.5,5.95]],(3.26,.20,.22),GOLD,.24,1)]; z=np.arange(.35,5.8,.42); x=np.arange(-2.55,2.6,.425); p=np.concatenate([np.stack([0*z-3.0,0*z+3.27,z],1),np.stack([0*z+3.0,0*z+3.27,z],1),np.stack([x,0*x+3.27,0*x+5.95],1)]); a=solid(1,p,(.075,.06,.075),color=(1,.62,.24),emis=1); a[:,32]=(1.2+7*((np.arange(len(p))+int(t*9))%3==0))*k; return np.concatenate(P_+[a])
AU=np.array([(x+(r%2)*.27,-1.15-r*.52) for r in range(3) for x in np.arange(-2.7,2.8,.54)])
def shotI(t):
    t=t-.42; s=t-37.3;   # written for an earlier voice take, .42 s shorter
    dark=float(smooth(42.80,42.97,t)); k=1-dark; op=float(eio((t-40.35)/1.35)); q=eio((t-37.4)/3.4); age=1.0+max(0,t-40.2)*.40; cp=lerp(V3(1.2,-4.0,1.5),V3(0,-6.9,2.30),q); tg=lerp(V3(-.1,1.5,2.0),V3(0,2.5,2.72),q); lk=.02*math.sin(t*1.2)
    if t>42.96: cp=V3(0,-5.1,1.65); tg=V3(0,1.2,1.62)
    cp=cp+V3(math.sin(t*91),0,math.cos(t*77))*(.05*math.exp(-max(0,t-42.80)*6)*(t>42.80)); hop=.07*np.abs(np.sin(t*8+np.arange(len(AU))*1.3))*float(smooth(41.2,41.7,t)); au=pawns(AU[:,0],AU[:,1],hop,2.0)
    mv=float(eio((t-40.2)/1.3)); P_=[ace_at(t,-1.30*mv,2.15-.2*mv,.28*mv,lerp(1,.78,mv),narrow=.30+.5*float(smooth(41.8,42.4,t)),glow=.9,look=lk) if t<42.96 else ace(t,.8,1.15,lk)]
    if dark<.98: P_+=[curtain(t,op),arch(t,k),au,box([[0,14,4]],(14,.1,9),(.012,.010,.020),.9),panel('n_ton',(-4.4,4.4,3.2),.55,2.75,2.0*k),panel('n_casino',(4.4,4.4,3.2),.55,2.75,2.0*k)]
    cl=[(boom((.55,8.4,-.1),6.6,age,3,sun=(-.5,-.75,.55),suncol=(.72*k,.36*k,.21*k),amb=(.03*k,.03*k,.065*k),fire=(1.6*math.exp(-(age-1)*.4)+.45)*k,skirt=.8),float(8.4-cp[1])-3.2)] if t>40.3 and dark<.98 else []
    return dict(prims=np.concatenate(P_),clouds=cl,cloud_steps=88,cam=cam(cp,tg,lerp(48,57,q) if t<42.96 else 46),lights=[light((0,-.6,7.4),.4,GOLDL,150*k+.01,(0,2.2,.6),26,18,1),light((-3.2,1.5,6.2),.5,(1,.70,.45),120*k+.01,(-1.4,3.8,2),34,24),light((3.2,1.5,6.2),.5,(1,.70,.45),120*k+.01,(1.4,3.8,2),34,24),light((-3.2,4.6,4.2) if dark>.5 else (-4,-1,4.5),.6,BLUE,26*k+1.2,(0,2.1,2.2),40,25),light((0,6.6,3.0),.8,(1,.42,.14),90*k*op+.01),light((0,-6,4),1,(1,.8,.6),14*k)],env=env((.014*k,.012*k,.022*k),(.010*k,.005*k,.005*k),[((0,-.8,.6),24,(2.0*k,1.4*k,.85*k),.12),((-1,.5,.4),18,(.4*k,.6*k,1.6*k),.1),((.1,.8,.62),30,(1.5*k,.7*k,.35*k),.25)],.2),floor=gloss((.020,.008,.007),.30) if dark<.98 else felt(fade=6.5),beam=.0020,beam_far=13,parts=dust(t,420,[2.8,2.6,2.6],[0,.6,2.6],k,size=.007),focus=5.6 if dark>.5 else 8.6*q+5.6*(1-q),aperture=.004 if dark<.5 else .012,exposure=1.1,bloom=.6)
TOTAL=46.5
SHOTS=[(0,5.4,shotA),(5.4,9.3,shotB),(9.3,12.05,shotC),(12.05,16.15,shotD),(16.15,19.25,shotE),(19.25,20.65,shotE2),(20.65,25.3,shotF),(25.3,27.25,shotG),(27.25,31.0,shotG2),(31.0,37.7,shotH),(37.7,TOTAL,shotI)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotI
# ---------------- text on top
T=(lambda p: _j.load(open(p)) if os.path.exists(p) else dict(phrases=[],words=[]))(HERE_Q+'/timing.json'); NW={'1950s,':2,'65':2,'billion':2}; KEY=set('atomic bombs 65 calendars blasts cocktails white hundred nuclear radioactive dust $3 billion sick end world show'.split())
def caps():
    out=[]
    for ph,ws in zip(T['phrases'],T['words']):
        k=0
        for c in ph['cap'].split('|'):
            r=[]
            for w in c.split(): n=NW.get(w,1); r.append((w,ws[k][1],ws[k+n-1][2])); k+=n
            out.append(r)
        assert k==len(ws),(k,len(ws),ph['cap'])
    return out
CAP=caps()
def overlay(c,t):
    fw=1-flash(t) if 18.3<t<20.6 else 1
    if t<43.27: shade(c,0,320,.42*fw); shade(c,1920,1180,.62*fw); text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(235,215,175),.75)
    for n,ch in enumerate(CAP):
        a=ch[0][1]-.06 if n else -1; b=min(CAP[n+1][0][1]-.06 if n+1<len(CAP) else 99,ch[-1][2]+.45)
        if not a<=t<b: continue
        sz=88
        while True:
            f=fnt('Inter-Black',sz); sp=f.measureText(' '); W_=[f.measureText(w.upper()) for w,_,_ in ch]
            if sum(W_)+sp*(len(ch)-1)<=910 or sz<60: break
            sz-=2
        pop=1+.10*(1-eo((t-a)/.18)) if n else 1; c.save(); c.translate(540,1430); c.scale(float(pop),float(pop)); x=-(sum(W_)+sp*(len(ch)-1))/2
        for k,(w,s0,e0) in enumerate(ch):
            on=t>=s0-.05 or n==0; key=w.lower().strip('.,') in KEY; text(c,w.upper(),x,30,f,(GO if key else WH) if on else (214,210,202),1 if on else .72,0,glow=.9 if key and on else 0); x+=W_[k]+sp
        c.restore()
    lab=fnt('Mono-Bold',36); CO=(235,225,205); B=lambda z: fnt('Inter-Black',z)
    a=fade(t,-1,5.2,.01,.2)
    if a>0: text(c,'TRUE STORY',540,236,fnt('Mono-Bold',46),GO,a,glow=.4)
    a=fade(t,8.3,9.25,.15,.08)
    if a>0: text(c,'NEVADA TEST SITE',540,236,fnt('Mono-Bold',46),CO,a)
    a=fade(t,16.4,18.5,.3,.1)
    if a>0: text(c,'BEFORE SUNRISE',540,236,fnt('Mono-Bold',46),CO,a)
    a=fade(t,21.0,25.2,.2,.1)
    if a>0: text(c,'OPEN AIR NUCLEAR TESTS',540,226,lab,CO,a); text(c,'1951 TO 1962',540,306,B(72),WH,a)
    a=fade(t,28.4,30.95,.2,.1)
    if a>0: text(c,'RADIOACTIVE FALLOUT',540,236,fnt('Mono-Bold',46),WH,a)
    a=fade(t,34.4,37.6,.25,.1)
    if a>0: text(c,'RADIATION EXPOSURE COMPENSATION ACT',540,214,fnt('Mono-Bold',32),CO,a)
    a=fade(t,43.82,99,.5)
    if a>0: text(c,'THE RIGGED GAME',540,1010+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1082,fnt('Mono-Bold',38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1150,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t):
    w=float(smooth(18.62,18.80,t))*(t<19.25)+(math.exp(-(t-19.25)*3.0) if t>=19.25 else 0)
    return min(1,w+sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((5.4,.3,12),(9.3,.3,12),(12.05,.25,10),(20.65,.35,9),(27.25,.25,9),(37.7,.25,9))))
def flashcol(t): return (246,252,255) if 18<t<20.6 else (205,232,255)   # the blast is truly white
