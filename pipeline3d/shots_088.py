"""088: Weird Poker, Razz (the lowest hand wins). Two neon cities face each other; everything flips upside down; the house bites."""
from city import *
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import dust,shade
from shots_086 import ci,ease,sm,stack_,slot,hcard,glowframe,HB
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','088_weird_poker_razz')
GZ=-12.5; TZ=21.; GAP=TZ-GZ
_near=lambda X,Y: math.hypot(X,Y-.4)<6.0 or (Y<0 and abs(X)<5)
COLD=shift(np.concatenate([city(CY,1,clear=_near),road()]),(0,0,GZ)); WARM=hang(np.concatenate([city(AU,2,ave=4.6,hmin=2.6,hmax=10.5),road(4.6,AU)]),TZ); GR=np.concatenate([ground(GZ-.05),ground(TZ+.05,(.030,.014,.006))]); RF=roof(0); WORLD=np.concatenate([COLD,WARM,GR]); WG=hang(WORLD,TZ); RG=hang(RF,TZ)
def zs(p,z): p=p.copy(); p[:,2]+=z; return p
def tr_(t,k=1): return np.concatenate([zs(traffic(t,k=k),GZ),hangp(traffic(t,4.6,seed=5,k=k),TZ)])
def renv(k=1): return env((.034*k,.016*k,.060*k),(.016*k,.010*k,.040*k),[((-.2,-.85,.6),28,(1.7*k,1.6*k,2.2*k),.2),((-1,.2,.3),20,(.25*k,.9*k,1.8*k),.15),((1,.4,.3),20,(1.9*k,.3*k,1.5*k),.15)],.5)
def genv(k=1): return env((.016*k,.010*k,.040*k),(.040*k,.018*k,.012*k),[((-.2,-.85,.6),28,(2.6*k,1.8*k,1.1*k),.2),((-1,.2,.3),20,(1.8*k,.8*k,.3*k),.15),((1,.4,.3),20,(1.9*k,.5*k,.9*k),.15)],.5)
FR=(.012,(.105,.048,.052),(.036,.022,.100)); FG_=(.012,(.036,.022,.100),(.110,.050,.034))
def rl(k=1,key=130): return [light((-4,-5,7),.8,(1,.86,.76),key*k),light((5,1,4),1,(1,.25,.75),105*k),light((-5,3,4),1,(.22,.6,1),120*k),light((0,-1,6),.5,(.92,.92,1),48*k,(0,0,0),40,20)]
def motes(t,n=140,box_=(4,6,3),off=(0,1,2),k=1,seed=12): g=np.random.default_rng(seed); p=g.uniform(-1,1,(n,3))*box_; f_=g.uniform(0,6,n); p[:,2]=(p[:,2]+t*.5*g.uniform(.4,1.5,n)+box_[2])%(2*box_[2])-box_[2]; c=np.where((np.arange(n)%2==0)[:,None],[.5,1.6,2.2],[2.2,.6,1.8]); return pts(p+np.asarray(off),.010,c*(.2+.8*np.sin(t*1.7+f_*3)**2)[:,None]*k)
def burst(p,t,t0,col,n=260,v=5,seed=1,life=1.0,g_=6,size=.030,flat=.6):
    w=t-t0
    if not 0<w<life: return np.zeros((0,7))
    g=np.random.default_rng(seed); d=g.normal(0,1,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; d[:,2]=np.abs(d[:,2])*flat; q=np.asarray(p)+d*(g.uniform(.15,1,n)**1.3*v*w*(1-.35*w/life))[:,None]-np.array([0,0,g_*.5*w*w]); return pts(q,size,np.array(col)*((1-w/life)**1.5*g.uniform(.3,1,n))[:,None])
def halo(p,R,sc,col,k,ex=.05): a=solid(0,[np.asarray(p,float)],(CW/2*sc+ex,CH/2*sc+ex,.004*sc),np.asarray(R)[None],col,.5,emis=k); a[:,1:4]-=np.asarray(R)[:,2]*.012*sc; a[:,16]=.05*sc; return a
CYN=(.10,.80,1.0); MAG=(1,.12,.75); GLD=(1,.62,.14); RED=(1,.05,.03)
# ---- A: the kings fall (0 to 4.85). Warm world, right way up
KSC=6.6; KH=CH*KSC; KG=[(-1.75,4.2,.10,'s',1.42),(1.95,8.2,-.10,'h',1.60),(-1.95,12.6,.08,'d',1.80),(2.1,17,-.08,'c',2.0)]
LOW=[(8,'c'),(6,'d'),(4,'s'),(3,'h'),(2,'c')]
def shotA(t):
    o=[WG]; j=0; pr=[]
    for k,(x,y,yw,s_,t0) in enumerate(KG):
        u=np.clip((t-t0)/.62,0,1); th=PI/2*float(u**2.4); b=.05*math.exp(-max(0,t-t0-.62)*7)*abs(math.sin((t-t0-.62)*20)) if t>t0+.62 else 0; th-=b; Rz=rot('z',np.array(yw)); T_=Rz@rot('x',np.array(th)); c=V3(x,y,.06)+T_@V3(0,0,KH/2); R=T_@RX; o.append(cards([c],R[None],[ci(13,s_)],KSC,.02)); o[-1][:,32]=.06; o.append(halo(c,R,KSC,GLD if t<t0 else RED,1.5 if t<t0 else 1.5*(1-u*.93)))
        ti=t0+.62; j+=.13*math.exp(-(t-ti)*6)*(t>ti)/(1+.5*k); pr.append(burst(V3(x,y-KH*.7,.1),t,ti,(2.4,1.3,.5),420,9,k,1.5,3,.045,.5))
    v=ease(t,2.55,3.35); q=ease(t,2.35,3.5); w=float(eo((t-4.04)/.3)) if t>4.04 else 0; hp=V3(0,-4.6,2.82); 
    if v>0:
        for k,(r,s_) in enumerate(LOW):
            a=k-2; p=hp+V3(a*.385,-.02*a,-.035*a*a-2.2*(1-v)+.10*w); R=rot('x',np.array(-.12))@RX@rot('z',np.array(-.10*a)); o.append(cards([p],R[None],[ci(r,s_)],.92,.010)); o.append(halo(p,R,.92,CYN,1.0*v+1.2*w,.022))
    if w>0: g=np.random.default_rng(4); n=160; W_=t-4.04; d=g.normal(0,1,(n,3)); p=hp+np.array([0,.5,-.3])+d*[1.5,.6,.8]*W_*1.6+np.array([0,0,3.4])*W_-np.array([0,0,2.4])*W_*W_; o.append(coins(p,eul(*(g.uniform(-3,3,(n,3))+W_*4).T),.085))
    cp=lerp(V3(.5,-10.6,1.75),V3(0,-9.0,2.35),q)+V3(math.sin(t*88),0,math.cos(t*73))*j; tg=lerp(V3(0,8,6.6),V3(0,0,3.2),q)
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,56,roll=-.03+.02*t),focus=lerp(15,4.4,q),aperture=lerp(.001,.0035,q),lights=[light((-6,-9,12),1.2,(1,.84,.62),520),light((7,2,8),1.4,(1,.45,.2),300),light((-7,8,9),1.4,(1,.55,.3),320),light((-1.5,-8.5,4.5),.5,(1,.9,.8),10*v+.01)],env=genv(),fog=FG_,parts=np.concatenate([hangp(tr_(t),TZ)]+pr),exposure=1.1,bloom=.55,vignette=.45)
# ---- B: flip the world (4.85 to 9.35)
gb=np.random.default_rng(8); NB=230; BX=gb.uniform(-3.6,3.6,NB); BY=gb.uniform(-6,16,NB); BZ=gb.uniform(0,1,NB); BE=gb.uniform(-3,3,(NB,3)); BV=gb.uniform(-2,2,(NB,3)); BI=gb.integers(0,52,NB); BS=gb.uniform(.8,1.3,NB)
def table_g(t,moods=(0,0,0)): return hang(np.concatenate([ntable(),player('leo',*SEAT['leo'],t,moods[0],size=.95),player('ray',*SEAT['ray'],t,moods[1],size=.95),player('max',*SEAT['max'],t,moods[2],size=.95),RF]+[stack_(x,y,n_,c) for x,y,n_,c in((0,.05,10,3),(.32,.12,7,0),(-.30,.14,8,2))]),TZ)
def shotB(t):
    s=t-4.85; q=ease(t,5.9,9.25); f_=sm(7.2,9.1,t); up=ei(np.clip((t-6.4)/2.6,0,1),1.7); z=(BZ*20-2+26*up*BS+s*.8); y=BY; m=(z<TZ-1.0)&(z>.2); e=BE+BV*s; keep=m&(np.abs(BX)>.75); isc=np.arange(NB)%3==0; o=[WG,table_g(t),cards(np.stack([BX,y,z],1)[keep&~isc],eul(*e.T)[keep&~isc],BI[keep&~isc],1.0,.010),coins(np.stack([BX,y,z],1)[keep&isc],eul(*e.T)[keep&isc],.30)]
    cp=lerp(V3(-.3,-10.0,3.2),V3(0,-8.6,TZ-3.4),q); tg=lerp(V3(0,14,9.5),V3(0,.6,TZ-1.2),ease(t,6.3,9.1)); return dict(prims=np.concatenate(o),cam=cam(cp,tg,58,roll=-PI*f_+.03*math.sin(t)),focus=lerp(16,9,q),aperture=.0018,lights=[light((-6,-9,12),1.2,(1,.84,.62),420),light((7,2,9),1.4,(1,.40,.5),300),light((-7,8,12),1.4,(.5,.55,1),320),light((-3,-6,TZ-6),.8,(1,.88,.8),130*q+.01)],env=genv(),fog=FG_,parts=hangp(tr_(t),TZ),exposure=1.1,bloom=.55,vignette=.45)
# ---- your seat, in the upside down world
def rroom(t,moods=(0,0,0),mx=1,pot=1): return [WORLD,RF,ntable(),player('leo',*SEAT['leo'],t,moods[0],size=.95),player('ray',*SEAT['ray'],t+1,moods[1],size=.95)]+([player('max',*SEAT['max'],t+2,moods[2],size=.95)] if mx else [])+([stack_(x,y,n_,c) for x,y,n_,c in((0,.05,10,3),(.32,.12,7,0),(-.30,.14,8,2),(-1.45,.9,6,0),(1.5,.95,9,2))] if pot else [])
def hs(o,t,parts=(),extra=(),f_=2.75,fov=56,dz=0): cp=V3(.10*math.sin(t*.6),-5.05,1.52); return dict(prims=np.concatenate([x for x in o if x is not None]),cam=cam(cp,V3(0,.2,.30+dz),fov,roll=.02*math.sin(t*.8)),focus=f_,aperture=.007,lights=rl(.85,85)+[light((-1.0,-4.6,2.9),.35,(1,.92,.84),12)]+list(extra),env=renv(),fog=FR,parts=np.concatenate([tr_(t),motes(t)]+list(parts)),exposure=1.1,bloom=.55,vignette=.5)
def lift_(p,a,w,seed): g=np.random.default_rng(seed); return p+V3(g.uniform(-.25,.25)*w,.9*w,4.6*w*w+.25*w),a+w*g.uniform(-3,3)
H7=[(8,'c'),(13,'h'),(3,'h'),(6,'d'),(12,'s'),(2,'c'),(4,'s')]
def shotC(t):
    o=rroom(t); hi=[(13,'h'),(12,'s')]; lo=[c for c in LOW]; pr=[]
    for k,(r,s_) in enumerate(H7):
        td=9.75+.12*k; v=float(eo((t-td)/.36))
        if v<=0: continue
        p,a=slot(k,7); big=(r,s_) in hi; lf=0
        if big: g_=sm(11.6,11.9,t); rd=sm(12.55,12.85,t); lf=max(0,t-12.95-.12*hi.index((r,s_))); p=p+V3(0,0,.12*g_); 
        else: sq=ease(t,13.15,13.6); p2,a2=slot(lo.index((r,s_)),5,.185); p=lerp(p,p2,sq); a=lerp(a,a2,sq)
        p=p+V3(0,1.6*(1-v),1.6*(1-v))
        if lf>0: p,a=lift_(p,a,lf*1.25,k)
        if p[2]>7: continue
        o.append(hcard(p,a,ci(r,s_),.60,flip=(1-v)*PI+lf*5)); 
        if big and lf<=0 and g_>.02: o.append(glowframe(p,a,tuple(np.array(GLD)*(1-rd)+np.array(RED)*rd),.6*g_))
        if not big: w=sm(13.5,13.8,t); o.append(glowframe(p,a,CYN,.75*w*(.85+.15*math.sin(t*10)))) if w>.02 else None
    return hs(o,t)
# ---- D: three rules (14.4 to 18.9), giant cards over the avenue
DS=V3(0,22,1.6)
def dview(o,t,parts=(),sh=0): cp=V3(.5*math.sin(t*.7),12.2,1.7)+V3(math.sin(t*88),0,math.cos(t*73))*sh; return dict(prims=np.concatenate([WORLD]+[x for x in o if x is not None]),cam=cam(cp,V3(0,22,2.0),52,roll=.025*math.sin(t)),focus=9.8,aperture=.0035,lights=[light((-5,14,9),1,(1,.90,.82),230),light((6,17,5),1,(1,.25,.75),120),light((-6,20,4),1,(.22,.6,1),130)],env=renv(),fog=FR,parts=np.concatenate([tr_(t),motes(t,160,(4,4,5),(0,20,2))]+list(parts)),exposure=1.1,bloom=.55,vignette=.5)
def bigc(p,ix,sc,ang=0,tilt=0,yaw=0): R=rot('z',np.array(float(yaw)))@rot('x',np.array(float(tilt)))@RX@rot('z',np.array(float(ang))); return cards([p],R[None],[ix],sc,.012),R
def shotD(t):
    o=[]; pr=[]; sh=0
    if t<15.45:
        w=ease(t,14.88,15.28); st=lambda i: DS+V3((i-2)*.90,.12*i,-1.3+.42*i); sq=ease(t,14.95,15.25)
        for i,(r,s_) in enumerate(((2,'c'),(3,'h'),(12,'s'),(13,'d'))): p=st(i+sq); c,R=bigc(p,ci(r,s_),1.36); o+=[c,box([p+V3(0,0,-CH*.68-.10)],(.42,.42,.07),(.03,.02,.07),.2,coat=1),box([p+V3(0,-.02,-CH*.68-.03)],(.44,.44,.012),CYN,.5,emis=1.6)]
        p=lerp(st(4),st(0),w)+V3(0,-.9*math.sin(PI*w),2.2*math.sin(PI*w)); land=max(0,t-15.28); c,R=bigc(p,ci(1,'s'),1.36,ang=w*2*PI); o+=[c,halo(p,R,1.36,tuple(lerp(np.array(GLD),np.array(CYN),w)),1.6)]; pr.append(burst(st(0)+V3(0,-.3,-.6),t,15.27,(.5,1.8,2.4),200,4,2,.7)); 
        for i in(0,4): q=st(i)+V3(0,0,-CH*.68-.10); o+=[box([q],(.42,.42,.07),(.03,.02,.07),.2,coat=1),box([q+V3(0,-.02,.07)],(.44,.44,.012),CYN,.5,emis=1.6)]
    elif t<16.32:
        th=15.80; u=ei((t-15.45)/(th-15.45),2) if t<th else 1; w=max(0,t-th); sh=.10*math.exp(-w*7)*(w>0)
        for q,s_ in((-1,'h'),(1,'s')): x=q*lerp(4.2,.80,float(u))+q*.5*(1-math.exp(-w*6)); p=DS+V3(x,0,.35-1.6*w*w*1.6); c,R=bigc(p,ci(9,s_),2.35,ang=-q*(.10+w*1.0),yaw=q*.25*(1-u)); o+=[c,halo(p,R,2.35,RED,2.0*(w>0)*math.exp(-w*1.2)+.02)]
        pr.append(burst(DS+V3(0,-.4,.4),t,th,(3.2,.35,.15),520,8,5,.8,4,.04,1)); o.append(None)
    else:
        off=ease(t,17.42,17.70); fl=1-off if not 17.42<t<17.70 else (1-off)*(math.sin(t*90)>0); 
        for i in range(5): v=float(eo((t-16.34-.07*i)/.35)); a=i-2; p=DS+V3(a*.88,0,.45-.09*a*a-3*(1-v)-.55*off*(1+.25*math.sin(i*2.1))); c,R=bigc(p,ci(4+i,'h'),1.42,ang=-.09*a+off*.16*math.sin(i*3.3+1)); c[:,27:30]=lerp(1.0,.42,off); o+=[c,halo(p,R,1.42,GLD,2.0*fl+.01)]
        if fl>.05: g=np.random.default_rng(3); n=240; u=(g.uniform(0,1,n)+t*.6)%1; pr.append(pts(np.stack([g.uniform(-2.4,2.4,n),np.full(n,21.7),u*3.4+.6],1),.022,np.array([2.6,1.5,.4])*(np.sin(PI*u)*fl)[:,None]))
    return dview(o,t,pr,sh)
# ---- E: Max and his three kings (18.9 to 23.85)
EK=[(13,'s'),(13,'h'),(13,'d')]; ge=np.random.default_rng(21); NE=150; EP=ge.normal(0,1,(NE,3)); EE=ge.uniform(-3,3,(NE,3)); ET=ge.uniform(0,.5,NE)
TALL=shift(city(CY,9,ave=12.5,x1=34,y0=-16,y1=18,hmin=12,hmax=19.5),(0,0,GZ)); TALL=TALL[TALL[:,1]>0]
def shotE(t):
    s=t-18.9; go=22.52; w=max(0,t-go); up=7.2*w*w; rich=t>21.75; mood=1 if t<22.25 else -1; o=[WORLD,TALL,RF,ntable()]; pr=[]
    M=player('max',2.45,.1,-PI/2-.10*math.sin(t*.9),t,mood if t>20.4 else 0,look=-.5,size=1.0); tremble=.03*sm(22.2,22.5,t)*math.sin(t*70)*(w==0); M=turn(M,rot('x',np.array(-1.5*w))@rot('y',np.array(1.1*w)),(2.45,.1,.8)); M=shift(M,(tremble-.5*w,-.2*w,up)); o.append(M)
    cp0=lerp(V3(-1.75,-2.05,1.50),V3(-1.35,-1.80,1.38),eio(s/3.4)); tg0=V3(2.05,.02,.98); fw=(tg0-cp0)/np.linalg.norm(tg0-cp0); rt=np.cross(fw,(0,0,1)); rt/=np.linalg.norm(rt); uu=np.cross(rt,fw); Rf=np.stack([rt,uu,-fw],1)
    for k,(r,s_) in enumerate(EK):
        v=float(eo((t-19.72-.20*k)/.40,2.4)); 
        if v<=0: continue
        a=k-1; e=cp0+fw*2.35+rt*a*.345+uu*(-.235-.03*a*a); b=V3(1.55,-.15+a*.2,.05); wk=max(0,t-go+.10-.05*k); p=lerp(b,e,v)+V3(.15*a*wk,.2*wk,8.5*wk*wk); R=Rf@rot('y',np.array((1-v)*PI+wk*3))@rot('z',np.array(-.13*a+wk*2*a)); o.append(cards([p],R[None],[ci(r,s_)],.50,.008)); o.append(halo(p,R,.50,GLD if t<22.3 else RED,1.0*v*(.6+.6*rich),.016))
    for x,y,n_,c in((1.55,.80,9,2),(1.25,1.10,6,0),(1.6,-1.05,7,3)): st=stack_(x,y,n_,c); st[:,3]+=np.maximum(0,w-.02*np.arange(n_)[::-1])**2*8; st[:,1]+=.25*np.sin(np.arange(n_)*2.)*w; o.append(st)
    if rich:
        a_=np.maximum(0,t-21.80-ET*.5); m=a_>0; fall=V3(1.5,-.1,.3)+EP*[.35,.55,.2]*np.minimum(a_,1)[:,None]*1.6+np.stack([0*a_,0*a_,np.where(t<go,2.6*a_-3.6*a_*a_,0)],1); fall[:,2]=np.maximum(fall[:,2],.05); fall[:,2]+=8*w*w*(1+.3*EP[:,0]); o.append(coins(fall[m],eul(*(EE+a_[:,None]*4).T)[m],.075))
    f_=sm(0,.9,w); cp=cp0+V3(0,-.3*f_,-.2*f_); tg=tg0+V3(-.4*f_,0,min(up*.86,11.0)); return dict(prims=np.concatenate(o),cam=cam(cp,tg,lerp(50,58,f_),roll=-.05+.02*s+.10*f_),focus=lerp(2.5,8,sm(.2,.9,w)),aperture=.0045,lights=[light((-3,-4,5),.7,(1,.90,.80),56),light((4.5,3,4),1,(1,.20,.70),110),light((-1,4.5,4),1,(.25,.6,1),100),light((-.4,-2.4,3.0),.4,(1,.92,.84),20),light((1,-2,11),1,(1,.75,.4),150*f_+.01)],env=renv(),fog=FR,parts=np.concatenate([tr_(t),motes(t,120)]),exposure=1.1,bloom=.55,vignette=.5)
# ---- F: your garbage takes the pot (23.85 to 28.8)
TF=[24.56,24.81,25.12,25.42,25.73]; gf=np.random.default_rng(13); NF=430; FP=gf.normal(0,1,(NF,3)); FE=gf.uniform(-3,3,(NF,3)); FT=gf.uniform(0,.75,NF)
def shotF(t):
    gb_=sm(26.15,26.6,t)*(1-sm(27.38,27.6,t)); win=sm(27.40,27.7,t); o=rroom(t,(-1 if win else (1 if gb_>.3 else 0),-1 if win else (1 if gb_>.3 else 0),0),mx=0,pot=win<.02); v=float(eo((t-23.86)/.4)); pr=[]
    for k,(r,s_) in enumerate(LOW):
        p,a=slot(k,5,.185); L=.10*float(eo((t-TF[k])/.16))*(1-sm(TF[k]+.28,TF[k]+.5,t)); p=p+V3(0,0,L-1.0*(1-v)+.05*win); c=hcard(p,a,ci(r,s_),.62+.03*win); c[:,27:30]=np.array([1,1,1.])*(1-gb_)+np.array([.36,.42,.20])*gb_; o.append(c); q=max(L*8*(1-gb_),win*(.85+.15*math.sin(t*12+k))); o.append(glowframe(p,a,CYN,q*.8,.62+.03*win)) if q>.02 else None
    if gb_>.02:
        g=np.random.default_rng(3); f_=g.uniform(0,6,26); q=np.stack([.44*np.sin(t*5.1+f_*3)+.10*np.sin(t*13+f_),-2.46+.12*np.sin(t*7+f_*5),.72+.36*np.cos(t*4.3+f_*7)],1); o.append(solid(1,q,(.013,.017,.012),color=(.01,.01,.01),rough=.4)); u=(g.uniform(0,1,900)+t*.35)%1; x=g.uniform(-1,1,900)*.55+.06*np.sin(u*9+t*3+g.uniform(0,6,900)); pr.append(pts(np.stack([x,-2.40+0*x,.55+u*.95],1),.012,np.array([.25,.95,.10])*(np.sin(PI*u)*.10*gb_)[:,None]))
    if win>0:
        u=np.clip((t-27.42-FT)/.85,0,1); m=u>0; s0=V3(0,.1,.15)+FP*[.35,.30,.10]; e=V3(0,-2.9,.05)+FP*[.75,.18,.10]; p=s0*(1-u[:,None])+e*u[:,None]+np.array([0,0,1.])*(4*u*(1-u)*(1.1+.5*FP[:,2]))[:,None]; p[:,2]=np.maximum(p[:,2],.04); o.append(coins(p[m&(u<1)],eul(*(FE+u[:,None]*7).T)[m&(u<1)],.066)); b0=~m; o.append(coins(np.stack([s0[:,0],s0[:,1],.03+.0011*np.arange(NF)],1)[b0],rot('z',FE[:,2])[b0],.066)) if b0.any() else None
        pr.append(burst(V3(0,-2.0,.7),t,27.45,(.6,2.0,2.6),320,3.2,3,.9,2,.014,1))
    return hs(o,t,pr,extra=[light((0,-3.4,1.7),.4,(.4,.85,1),2.0*win+.01)])
# ---- G: the wheel (28.8 to 33.3)
WC=V3(0,23,3.6); WT=[30.01,30.30,30.60,30.95,31.30]; WS='shdcs'
def shotG(t):
    s=t-28.8; spin=.22*s+1.0*max(0,t-32.2)**2*3.2; o=[WORLD,RF]; pr=[]; R0=4.35; a=np.linspace(0,2*PI,60,endpoint=False)+spin; ring=lambda r,y=0: WC+np.stack([np.cos(a)*r,0*a+y,np.sin(a)*r],1); Ra=rot('y',-a); hot=sm(32.3,32.8,t); live=sum(t>x for x in WT)/5
    o+=[solid(0,ring(R0),(.09,.20,.245),Ra,GOLD,.18,1),solid(0,ring(R0-.42),(.05,.14,.215),Ra,GOLD,.2,1),solid(1,ring(R0,-.24),(.085,.085,.085),None,CYN,.4,0,1.2+2.2*hot),solid(0,ring(R0+.13),(.022,.12,.25),Ra,MAG,.4,0,1.6+1.4*live)]
    o.append(solid(2,[WC],(.62,.62,.26),RX[None],GOLD,.18,1)); o.append(solid(2,[WC+V3(0,-.10,0)],(.40,.40,.24),RX[None],CYN,.3,0,1.4+2*hot))
    for k in range(5):
        an=PI/2-2*PI*k/5+spin*-1; dv=V3(math.cos(an),0,math.sin(an)); Rk=rot('y',np.array(-an)); o.append(box([WC+dv*(R0*.5)],(R0*.47,.05,.055),GOLD,.2,1,R=Rk[None])); v=float(eo((t-WT[k]+.12)/.34,2.6)); e=WC+dv*2.62+V3(0,-.36,0)
        if v<=0: continue
        p=lerp(V3(e[0]*.6,9,e[2]*.5),e,v); R=RX@rot('z',np.array((1-v)*3)); b=1+.18*math.exp(-max(0,t-WT[k]-.2)*6); o.append(cards([p],R[None],[ci(k+1,WS[k])],2.12*b,.014)); o.append(halo(p,R,2.12*b,CYN,1.3+1.2*hot,.045)); pr.append(burst(e+V3(0,-.2,0),t,WT[k]+.20,(.5,1.8,2.4),130,4,k,.6,2,.03,1))
    n=1500; g=np.random.default_rng(2); u=g.uniform(0,1,n); an=g.uniform(0,2*PI,n)-spin*0; ag=(u+t*1.4)%1; r=R0+.2+ag*1.6*g.uniform(.3,1,n); th=an-ag*1.2; pr.append(pts(WC+np.stack([np.cos(th)*r,g.uniform(-.2,.2,n),np.sin(th)*r],1),.030,np.where((np.arange(n)%2==0)[:,None],[3.2,1.5,.35],[.4,1.6,2.6])*((1-ag)**2*hot)[:,None]))
    q=ease(t,28.8,31.5); cp=lerp(V3(-2.6,1.5,5.4),V3(0,4.6,3.2),q); return dict(prims=np.concatenate(o),cam=cam(cp,WC+V3(0,0,-.75),lerp(52,49.5,q),roll=lerp(-.16,0,q)),focus=float(np.linalg.norm(cp-WC)),aperture=.0015,lights=[light((-6,9,11),1.2,(1,.90,.80),250),light((8,14,6),1.2,(1,.25,.75),260),light((-8,18,3),1.2,(.22,.6,1),260)],env=renv(),fog=FR,parts=np.concatenate([tr_(t)]+pr),exposure=1.1,bloom=.6,vignette=.5)
# ---- H: the dream start, and 100 tries (33.3 to 39.3)
AST=[(1,'s'),(2,'h'),(3,'d')]; TA_=[34.33,34.60,34.88]
def shotH(t):
    o=rroom(t); v=float(eo((t-33.31)/.4))
    for k,(r,s_) in enumerate(AST): p,a=slot(k,3,.30); L=.10*float(eo((t-TA_[k])/.16))*(1-sm(TA_[k]+.3,TA_[k]+.5,t)); p=p+V3(0,0,L-1.0*(1-v)); o.append(hcard(p,a,ci(r,s_),.74)); q=float(eo((t-TA_[k])/.16)); o.append(glowframe(p,a,CYN,.7*q,.74)) if q>.02 else None
    return hs(o,t)
gh=np.random.default_rng(52); MISS=np.zeros(100,bool); MISS[gh.permutation(100)[:52]]=True; HX=(np.arange(100)%10-4.5)*2.0; HY=(np.arange(100)//10)*2.0+4; HH=gh.uniform(3.2,6.2,100); HD_=(HY-4)/18*.75+gh.uniform(0,.12,100)
COLDX=shift(city(CY,1,ave=11.6,x1=27,y0=-8,dim=.55),(0,0,GZ))
def shotH2(t):
    red=np.clip((t-35.42-HD_)/.16,0,1)*MISS; sk=np.clip((t-36.75-HD_*.9-.15*gh.uniform(0,0,100))/1.0,0,1)**2*MISS; h=HH*(1-.90*sk); o=[COLDX,WARM,GR]; z0=GZ; B=solid(0,np.stack([HX,HY,z0+h/2],1),np.stack([0*h+.62,0*h+.62,h/2],1),color=(.018,.012,.040),rough=.16,coat=1); o.append(B); c0=np.array([.10,.80,1.0]); cr=np.array([1.,.05,.03]); col=c0*(1-red[:,None])+cr*red[:,None]; br=np.where(MISS,1.5*(1-.55*sk),1.5)
    for q in range(9): zz=z0+h*(q+.7)/9.4; a=solid(0,np.stack([HX,HY,zz],1),(.636,.636,.05),color=col,rough=.5); a[:,32]=br*.62*(.5+.5*((np.arange(100)*7+q*3)%5>0)); o.append(a)
    a=solid(0,np.stack([HX,HY,z0+h-.03],1),(.66,.66,.05),color=col); a[:,32]=br*1.7; o.append(a)
    for q in np.linspace(-1,1,4)[1:-1]: o.append(solid(0,np.stack([HX+q*.62,HY,z0+h/2-.06],1),np.stack([0*h+.03,0*h+.65,h/2-.06],1),color=(.018,.012,.04),rough=.4))
    g=np.random.default_rng(5); n=2600; i_=g.choice(np.where(MISS)[0],n); w=np.clip(t-36.75-HD_[i_]*.9-g.uniform(0,.6,n),0,1.1); m=(w>0)&(w<1.1); p=np.stack([HX[i_]+g.uniform(-1,1,n)*(.6+w*.7),HY[i_]+g.uniform(-1,1,n)*(.6+w*.7),z0+.2+g.uniform(0,1,n)*1.6*w+w*.5],1); sm_=pts(p[m],.045,np.array([1.5,.28,.12])*((1-w/1.1)[m]**1.5)[:,None]*.6); sh=.05*sm(36.8,37.2,t)*(1-sm(37.8,38.4,t)); q=eio((t-35.1)/4.2); cp=lerp(V3(-2.6,-17.5,7.0),V3(1.2,-15.5,9.4),q)+V3(math.sin(t*80),0,math.cos(t*67))*sh
    return dict(prims=np.concatenate(o),cam=cam(cp,lerp(V3(0,10,-9.0),V3(0,11,-9.4),q),52,roll=-.06+.08*q),focus=24,aperture=.0008,lights=[light((-9,-6,6),1.5,(1,.90,.85),500),light((14,14,-2),1.5,(1,.25,.75),260),light((-14,14,-2),1.5,(.22,.6,1),260)],env=renv(),fog=FR,parts=np.concatenate([hangp(traffic(t,4.6,seed=5),TZ),sm_]),exposure=1.1,bloom=.55,vignette=.45)
# ---- I: the house bites (39.3 to the end)
DK=42.80
def jaw_teeth(pal,seed,up):   # a curved front row of bright towers: the teeth
    g=np.random.default_rng(seed); o=[]
    for i,x in enumerate(np.linspace(-15.5,15.5,12)):
        y=-9.5+.034*x*x; h=(11.5 if abs(x)>3 or up else 11.0)-.020*x*x+g.uniform(-.7,.7); w=1.22; o.append(box([[x,y,h/2]],(w,w,h/2),(.80,.76,.70),.22,coat=1,r=.25)); 
        for q in range(8): o.append(box([[x,y,h*(q+.8)/8.8]],(w+.012,w+.012,.07),pal[(i+q)%3],.5,emis=.55))
        o.append(box([[x,y,h-.05]],(w*.99,w*.99,.09),pal[0],.5,emis=1.6))
    return np.concatenate(o)
TL_=shift(jaw_teeth(CY,3,0),(0,0,GZ)); TU_=hang(jaw_teeth(AU,4,1),TZ)
def _lips():
    a=np.linspace(-1,1,31); x=a*19; y=-11.8+.040*x*x; f_=lambda z,s_: solid(1,np.stack([x,y,np.full(31,z)-s_*2.4*np.abs(a)**2.5],1),(1.25,1.9,1.75),color=(.55,.012,.035),rough=.16,coat=1); return f_(GZ-1.2,-1),f_(TZ+1.2,1)
LL_,LU_=_lips()
def head_house(eye,glow,narrow=0,look=0):
    K=lambda c,h,col,ro=.4,me=0,em=0,co=0,R=None: solid(1,np.atleast_2d(c),h,R,col,ro,me,em,co); o=[K([0,8,TZ+14],(24,18,16.5),(.030,.012,.045),.35,co=.6)]; ez=TZ+13.0; hh=4.0*(1-.62*narrow)
    o.append(K([[-8.2,-7.2,ez],[8.2,-7.2,ez]],(4.6,2.2,hh),eye,em=2.6*glow)); o.append(K([[-8.2+look,-9.35,ez],[8.2+look,-9.35,ez]],(1.05,.5,min(2.9,hh*.86)),(.01,.0,.0),.3))
    o.append(solid(1,[[-8.2,-7.6,ez+5.1-1.6*narrow],[8.2,-7.6,ez+5.1-1.6*narrow]],(6.0,1.6,.85),np.stack([rot('y',np.array(.26)),rot('y',np.array(-.26))]),GOLD,.22,1))
    b=np.linspace(-1,1,25); o.append(solid(1,np.stack([b*23.5,-8.2+9*b*b,np.full(25,TZ+22.5)-1.0*b*b],1),(.55,.55,.55),None,(1,.72,.30),.4,0,3.0*glow)); o.append(solid(2,[[0,8,TZ+25.5]],(27,20,1.0),color=(.35,.01,.03),rough=.3,coat=1)); o.append(solid(2,[[0,8,TZ+33]],(17,14,7.5),color=(.35,.01,.03),rough=.3,coat=1)); o.append(solid(2,[[0,8,TZ+28]],(17.4,14.4,1.5),color=GOLD,rough=.22,metal=1))
    return np.concatenate(o)
JAW=np.concatenate([solid(1,[[0,8,GZ-12]],(23,18,12.5),color=(.030,.012,.045),rough=.35,coat=.6)])
GJ=np.concatenate([box([[0,11,GZ-.05]],(20,22.5,.05),(.012,.008,.026),.22,coat=1),box([[0,11,TZ+.05]],(20,22.5,.05),(.030,.014,.006),.22,coat=1)])
def shotI(t):
    dark=t>DK; k=0. if dark else 1.; q=sm(39.35,41.95,t); rl_=2*PI*sm(39.4,41.6,t); b=ei((t-42.38)/.42,2.2) if t<DK else 1; dz=13.5*float(b); eye=(1,.50,.10)
    if dark:
        nr=.55+.45*sm(44.6,44.9,t)*(1-sm(45.05,45.3,t)); o=[head_house(eye,1.25,nr)]; cp=V3(0,-92,TZ+6.5); return dict(prims=np.concatenate(o),cam=cam(cp,(0,8,TZ+6.0),44),focus=90,aperture=0,lights=[light((-40,10,TZ+50),4,(.5,.3,1),260)],env=renv(.02),fog=None,parts=None,exposure=1.1,bloom=.6,vignette=.4)
    U=np.concatenate([WARM,TU_,LU_,GJ[1:],head_house(eye,.9,.45*float(b),0)]); L_=np.concatenate([COLD,TL_,LL_,GJ[:1],JAW]); o=[shift(U,(0,0,-dz)),shift(L_,(0,0,dz*.25)),RF,ntable(),player('leo',*SEAT['leo'],t,-1 if t>41.6 else 0,size=.95),player('ray',*SEAT['ray'],t,-1 if t>41.6 else 0,size=.95)]
    gp=np.random.default_rng(6); n=220; p=gp.normal(0,1,(n,3))*[.42,.42,.0]; p[:,2]=.03+np.maximum(0,.55-.9*np.hypot(p[:,0],p[:,1]))*gp.uniform(0,1,n); o.append(coins(p,eul(*(gp.uniform(-.5,.5,(n,3))).T),.10))
    cp=lerp(V3(.4,-5.4,2.4),V3(0,-104,TZ+1.5),q**1.25); tg=lerp(V3(0,.4,.9),V3(0,8,TZ-3.5),sm(0,.5,q)); far=q
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,lerp(56,46,q),roll=rl_),focus=float(np.linalg.norm(cp-V3(0,-2,2))),aperture=.002*(1-q),lights=rl(1)+[light((-34,-70,62),5,(1,.86,.76),30000*far+.01),light((44,-40,20),5,(1,.25,.7),13000*far+.01),light((-44,-30,-10),5,(.25,.6,1),11000*far+.01),light((0,-3,5),1,(1,.8,.5),70)],env=renv(),fog=(lerp(.012,.0022,q),FR[1],FR[2]),parts=tr_(t,1-.6*q),exposure=1.1,bloom=.55,vignette=.5)
TOTAL=46.4
SHOTS=[(0,4.85,shotA),(4.85,9.35,shotB),(9.35,14.4,shotC),(14.4,18.9,shotD),(18.9,23.85,shotE),(23.85,28.8,shotF),(28.8,33.3,shotG),(33.3,35.1,shotH),(35.1,39.3,shotH2),(39.3,TOTAL,shotI)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotI
CP=Caps(HERE_Q+'/timing.json','disaster worst wins razz upside down 7 5 lowest low hurt not count three kings rich finished 8 6 4 3 2 garbage pot ace wheel half lower house bite',{}); RD=(255,84,66); CC_=(96,226,255)
def overlay(c,t):
    if t<DK+.02: shade(c,0,330,.42); shade(c,1920,1180,.60); text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(225,225,240),.75)
    CP.draw(c,t,col=dict(disaster=RD,hurt=RD,finished=RD,garbage=RD,half=RD,bite=RD))
    B=lambda z: fnt('Inter-Black',z); M_=lambda z: fnt('Mono-Bold',z); CO=(225,228,240)
    a=fade(t,-1,4.75,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,222,M_(50),GO,a,glow=.4)
    a=fade(t,5.50,7.3,.08,.15)
    if a>0: text(c,'RAZZ',540,420,fnt('Playfair-Black',250),GO,a,glow=.8)
    a=fade(t,10.35,12.5,.1,.1)
    if a>0: text(c,'7 CARDS',540,214,M_(42),GO,a); text(c,'PLAY YOUR BEST 5',540,300,B(74),WH,a)
    a=fade(t,13.28,14.36,.08,.06)
    if a>0: text(c,'LOWEST WINS',540,300,B(108),CC_,a,glow=.8)
    a=fade(t,14.95,15.43,.08,.03)
    if a>0: text(c,'ACE = LOWEST',540,320,B(100),CC_,a,glow=.7)
    a=fade(t,15.80,16.30,.05,.03)
    if a>0: text(c,'PAIR = BAD',540,320,B(120),RD,a,glow=.7)
    a=fade(t,16.45,18.85,.1,.06)
    if a>0:
        off=sm(17.42,17.7,t); col=tuple(int(x*(1-off)+y*off) for x,y in zip(GO,(150,148,160))); text(c,'STRAIGHT',540,290,B(96),col,a,glow=.6*(1-off)); text(c,'FLUSH',540,390,B(96),col,a,glow=.6*(1-off))
        if off>0:
            import skia
            for y,w in((256,300),(356,190)): c.drawLine(540-w,y,540-w+2*w*off,y,skia.Paint(Color=skia.Color(255,84,66,int(255*a)),StrokeWidth=14,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap))
    a=fade(t,20.48,22.25,.08,.08)
    if a>0: text(c,'THREE KINGS',540,300,B(108),GO,a,glow=.7)
    a=fade(t,26.75,27.36,.06,.05)
    if a>0: text(c,'GARBAGE',540,300,B(130),(150,190,90),a)
    a=fade(t,27.70,28.76,.08,.06)
    if a>0: text(c,'BEATS 3 KINGS',540,300,B(100),CC_,a,glow=.8)
    a=fade(t,29.3,32.45,.1,.1)
    if a>0: text(c,'THE PERFECT HAND',540,250,M_(56),GO,a,glow=.4)
    a=fade(t,32.50,33.27,.08,.05)
    if a>0: text(c,'THE WHEEL',540,300,B(130),GO,a,glow=.8)
    a=fade(t,33.7,35.07,.1,.05)
    if a>0: text(c,'DREAM START',540,290,B(100),CC_,a,glow=.6)
    a=fade(t,35.95,39.26,.1,.06)
    if a>0: text(c,'52 IN 100',540,320,B(150),RD,a,glow=.8); text(c,'DREAM STARTS MISS',540,392,M_(44),CO,a)
    a=fade(t,43.4,99,.5)
    if a>0: text(c,'THE RIGGED GAME',540,1190+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1262,M_(38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1330,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((4.85,.25,12),(9.35,.35,10),(14.4,.2,12),(15.45,.2,14),(16.32,.2,14),(18.9,.2,12),(23.85,.25,12),(27.42,.35,10),(28.8,.2,12),(33.3,.2,12),(35.1,.2,12),(39.3,.2,12))))
