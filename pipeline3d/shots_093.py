"""093: Weird Poker, Caribbean Stud (the dealer must qualify). Pirate ship, a sea of casino chips, a kraken for a dealer."""
from sea import *
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import dust,shade
from shots_086 import ci,ease,sm,stack_,slot,hcard,glowframe,HB
from shots_088 import burst,halo,GLD,RED,CYN
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','093_weird_poker_caribbean_stud')
BT=[.12,1.62,5.05,8.0,14.6,22.0,23.62,26.5,31.9,32.72,41.0,43.3]
def sc(o,cp,tg,t,fov=56,roll=0,f_=8,ap=.003,L=(),parts=(),k=1,wet=1,fog=SF,bx=0): fl=flashk(t,BT)*k; return dict(prims=np.concatenate([x for x in o if x is not None and len(x)]),cam=cam(cp,tg,fov,roll=roll),focus=f_,aperture=ap,lights=sl(k,fl*.7)+list(L),env=senv2(k,fl*.6),fog=fog,parts=np.concatenate([rain(t,cp,k=wet)]+[bolt(t,b,bx+(-1)**i*(4+3.0*(i%4)),62+5*(i%3),i) for i,b in enumerate(BT)]*(k>.5)+[p for p in parts if len(p)]) if (wet or parts) else None,exposure=1.15,bloom=.55,vignette=.5)
ACES=[(1,'s'),(1,'h'),(1,'d'),(1,'c'),(5,'d')]; DH=[(13,'c'),(12,'d'),(9,'s'),(7,'h'),(4,'c')]
def bigc(p,ix,sc_,ang=0,yaw=0,flip=0,tilt=0): R=rot('z',np.array(float(yaw+flip)))@rot('x',np.array(float(tilt)))@RX@rot('z',np.array(float(ang))); return cards([p],R[None],[ix],sc_,.010),R
CH_=lambda p,c,R=None,r=.34,h=.085: (lambda a: (a.__setitem__((slice(None),slice(13,15)),r),a.__setitem__((slice(None),15),h/2),a)[-1])(chips(np.atleast_2d(np.asarray(p,float)),[c]*len(np.atleast_2d(p)),rot('z',np.zeros(len(np.atleast_2d(p)))) if R is None else R,1,.1))
RC_=(.78,.02,.04); GC_=(.92,.60,.10)
KL=lambda ky: [light((9,ky-14,15),2,(.55,.80,1),1500),light((-13,ky-11,7),2,(1,.40,.55),700)]
def bigship(t,cp,tg,kr=1,ky=24,sz=3.6,look=0,narrow=.5): return [sea(t),SHIP,rig(t),etable(),player('leo',*SEAT['leo'],t,-1),player('max',*SEAT['max'],t,-1),kraken((-.5,ky,-9+9.4*kr),t,size=sz,look=look,narrow=narrow),tentacle([(10,10,-5),(9.4,8.4,-2+4*kr),(8.0,7.2,1+6.2*kr),(5.8,6.6,1.6+7*kr),(4.2,6.2,1.4+6*kr),(4.8,6.0,.6+5.2*kr)],.95,t,(-.7,-.6,-.3)),tentacle([(-10,6,-5),(-9.4,5,-2+4*kr),(-8,4.4,.4+5.8*kr),(-6,4,1+6.2*kr),(-4.8,3.8,.6+5.3*kr),(-5.3,3.6,4.8*kr)],.9,t,(.7,-.6,-.3))]
# ---- A (0 to 4.95)
def shotA(t):
    if t<1.56: q=t/1.56; kr=float(eo(.25+.75*q)); cp=lerp(V3(8.5,-21,5.2),V3(5.5,-17.5,3.8),q); tg=lerp(V3(-1,8,4.2),V3(-.5,10,4.6),q); return sc(bigship(t,cp,tg,kr),cp,tg,t,58,.05-.03*q,26,.001,KL(24),[spray(V3(-.5,19,SZ),t,-.15,1400,15,3,1.7,5)])
    s=t-1.56; no=ease(t,3.15,3.4)*(1-ease(t,4.7,4.9)); up=float(eo((t-1.6)/1.1)); o,cp,tg=seat(t,kz=-1.6+1.95*up,look=no*math.sin((t-3.2)*9.5),yaw=no*.34*math.sin((t-3.2)*9.5),narrow=.3+.5*no,arm=up); g=float(eo((t-1.98)/.25))
    for k,(r,s_) in enumerate(ACES): v=float(eo((t-1.58-.05*k)/.34)); p,a=slot(k,5,.19); q=g*(k<4); p=p+V3(0,0,.15+.05*q-(1-v)); o.append(hcard(p,a,ci(r,s_),.60)); o.append(glowframe(p,a,(1,.62,.12),.8*q*(.85+.15*math.sin(t*11+k)),.60)) if q>.02 else None
    return hs(o,cp,tg,t,[spray(V3(0,8.4,SZ),t,1.62,900,10,4,1.5,2.4)])
# ---- your seat on deck
def arms(t,up=1,reach=(0,0),tip=None):
    o=[]
    for i,s in enumerate((-1,1)):
        w=.22*math.sin(t*1.3+s); z=lambda v: SZ-.8+(v-SZ+.8)*up; P=[(s*7.5,7,-4),(s*6.2,5.5,z(0)),(s*(4.4+w),4.4,z(3.0)),(s*(3.0+w),3.6,z(4.1)),(s*(1.95+w),3.0,z(3.5)),(s*(1.8+w),2.8,z(2.6)),(s*(2.3+w),2.7,z(2.3))]
        if tip is not None and tip[i] is not None and reach[i]>0: q=np.asarray(tip[i],float); r=reach[i]; b=np.array(P[3])*(1-r*.3)+q*(r*.3)+[0,0,1.0*r]; P=P[:4]+[tuple(lerp(np.array(P[4]),b*.35+q*.65+[0,.4,.75],r)),tuple(lerp(np.array(P[5]),q+[0,.12,.18],r)),tuple(lerp(np.array(P[6]),q,r))]
        o.append(tentacle(P,.46,t,(-s*.6,-.7,-.2)))
    return np.concatenate(o)
def seat(t,kz=.35,look=0,yaw=0,narrow=.4,arm=1,moods=(0,0),reach=(0,0),tip=None,ky=10.2,blink=None):
    b=max(0,1-abs(((t*.29)%1)-.5)*26) if blink is None else blink; K=turn(kraken((0,0,0),t,size=1.35,look=look,narrow=narrow,blink=b),rot('z',np.array(float(yaw)))); K=shift(K,(.10*math.sin(t*.8),ky,kz+.12*math.sin(t*1.2))); sw=.012*math.sin(t*1.1); return [sea(t),SHIP,etable(),K,arms(t,arm,reach,tip),player('leo',*SEAT['leo'],t,moods[0],size=.95),player('max',*SEAT['max'],t+2,moods[1],size=.95)],V3(.08*math.sin(t*.6),-5.05,1.52+sw),V3(0,.2,.66)
def hs(o,cp,tg,t,parts=(),L=(),f_=2.75,sh=0): cp=cp+V3(math.sin(t*88),0,math.cos(t*73))*sh; return sc(o,cp,tg,t,56,.035*math.sin(t*1.1),f_,.0055,[light((-1.0,-4.6,2.9),.35,(1,.88,.72),13),light((-2.6,5.6,5.0),.6,(1,.72,.55),46)]+list(L),parts,wet=.7)
def drow(o,t,t0,face=(1,0,0,0,0),fl_t=None,z0=1.42,sc_=.60,dim=0,hl=None,off=None):
    for k in range(5):
        v=float(eo((t-t0-.06*k)/.36))
        if v<=0: continue
        f=1. if face[k] else (ease(t,fl_t+.13*k,fl_t+.13*k+.28) if fl_t else 0.); p=V3((k-2)*.44,-.45,z0+.02*math.sin(t*2.3+k)+2.0*(1-v)); p=p+(off(k) if off else 0); c,R=bigc(p,ci(*DH[k]),sc_,flip=PI*(1-f),tilt=0); c[:,27:30]*=1-.62*dim*(f>.5); o.append(c)
        if hl and hl[k]>.02: o.append(halo(p,R,sc_,hl[5],1.6*hl[k],.018))
# ---- B: the title, then the deal (4.95 to 11.0)
def shotB(t):
    if t<6.62: s=(t-4.95)/1.67; a=lerp(-.95,-.25,s); cp=V3(23*math.sin(a),6-25*math.cos(a),lerp(3.0,8.0,s)); tg=V3(0,8,8.4); return sc(bigship(t,cp,tg,1,22,3.4),cp,tg,t,60,-.05+.06*s,28,.001,KL(22),[])
    lk=float(eo((t-9.52)/.3)); o,cp,tg=seat(t,narrow=.4+.2*lk,look=.2*math.sin(t*1.5)); 
    for k,(r,s_) in enumerate(ACES): v=float(eo((t-6.92-.07*k)/.36)); p,a=slot(k,5,.19); o.append(hcard(p-V3(0,0,1-v-.15),a,ci(r,s_),.56))
    drow(o,t,8.05,(1,0,0,0,0),z0=1.88,sc_=.50,hl=[lk,0,0,0,0,GLD]); return hs(o,cp,tg,t)
# ---- C: ante five, raise ten (11.0 to 17.0)
def shotC(t):
    cp=lerp(V3(.5,-4.3,2.9),V3(-.1,-3.9,2.55),eio((t-11)/6)); tg=V3(0,.35,.05); an=float(ei(np.clip((t-12.72)/.32,0,1),2)); o=[sea(t),SHIP,etable(),kraken((0,9.4,-1.15),t,size=1.3,narrow=.5),arms(t),player('leo',*SEAT['leo'],t,0,size=.95),player('max',*SEAT['max'],t,0,size=.95),player('ray',0,2.05,PI,t,0,size=.95) if False else None]; pr=[]
    for x,lit,c in((-.62,ease(t,13.05,13.3),(1,.16,.10)),(.62,ease(t,15.3,15.6),GLD)):
        a=np.linspace(0,2*PI,44,endpoint=False); o.append(solid(1,np.stack([x+np.cos(a)*.56,-.55+np.sin(a)*.56,0*a+.012],1),(.036,.036,.010),color=c,rough=.5,emis=.25+1.9*lit))
    if t>12.7: b=.05*math.exp(-max(0,t-13.04)*9)*abs(math.sin((t-13.04)*22)); o.append(CH_((-.62,-.55,.05+2.6*(1-an)+b),RC_,rot('x',np.array([(1-an)*5.])),.44,.11)); pr.append(burst(V3(-.62,-.55,.05),t,13.04,(3,.6,.3),160,2.4,3,.6,4,.012,.5))
    for k,t0 in enumerate((15.62,15.98)):
        q=float(ei(np.clip((t-t0+.30)/.30,0,1),2)); 
        if t>t0-.30: b=.05*math.exp(-max(0,t-t0)*9)*abs(math.sin((t-t0)*22)); o.append(CH_((.62+.03*k,-.55+.02*k,.05+.115*k+2.6*(1-q)+b),RC_,rot('x',np.array([(1-q)*5.])),.44,.11)); pr.append(burst(V3(.62,-.55,.05),t,t0,(3,1.6,.4),160,2.4,5+k,.6,4,.012,.5))
    return sc(o,cp,tg,t,60,.03*math.sin(t*1.1),4.0,.005,[light((-1.0,-3.6,3.4),.35,(1,.88,.72),17),light((-2.6,5.6,5.0),.6,(1,.72,.55),46)],pr,wet=.7)
# ---- D: fold, and it sinks (17.0 to 21.05). Under water
gw=np.random.default_rng(15); NT_=900; TX=gw.normal(0,1,(NT_,2))*[3.6,3.0]; TE=gw.uniform(-.7,.7,(NT_,3)); BU=gw.uniform(-1,1,(420,3)); _floorz=lambda x,y: .95*np.exp(-((x-.6)**2+(y-3)**2)/7)+.12*np.sin(x*1.7)+.1*np.cos(y*1.3)
def chest(p,yaw=0,open_=1,s=1,glow=1):
    o=[plank((0,0,.42),(.92,.58,.42),WD2)]; 
    for x in(-.78,0,.78): o.append(box([[x,0,.42]],(.07,.61,.44),GOLD,.25,1))
    o.append(box([[0,0,.82]],(.95,.61,.045),GOLD,.25,1)); a=np.linspace(0,PI,11); L=[box([[0,.0+math.cos(q)*.52,math.sin(q)*.40]],(.92,.085,.045),WD2,.5,R=rot('x',np.array(q-PI/2))[None]) for q in a]+[box([[x,math.cos(q)*.53,math.sin(q)*.41]],(.07,.09,.052),GOLD,.25,1,R=rot('x',np.array(q-PI/2))[None]) for q in a for x in(-.78,0,.78)]; lid=np.concatenate(L); lid=turn(lid,rot('x',np.array(-1.75*open_)),(0,.55,0)); o.append(shift(lid,(0,0,.86))); g=np.random.default_rng(3); n=230; q=np.stack([g.uniform(-.80,.80,n),g.uniform(-.46,.46,n),0*g.uniform(0,1,n)],1); q[:,2]=.78+.34*np.maximum(0,1-(q[:,0]/.85)**2-(q[:,1]/.6)**2)*g.uniform(.5,1,n); o.append(coins(q,eul(*g.uniform(-.8,.8,(n,3)).T),.12)); o.append(solid(1,[[0,0,.72]],(.78,.45,.26),color=(1,.62,.15),emis=.6*glow)); return shift(turn(scale(np.concatenate(o),s),rot('z',np.array(float(yaw)))),p)
UF=(.050,(.012,.105,.150),(.004,.035,.060))
def shotD(t):
    if t<17.95:   # it tips over the rail
        q=np.clip((t-17.25)/.62,0,1); o,cp,tg=seat(t,narrow=.6); p=lerp(V3(0,-1.6,.55),V3(2.6,-.2,-1.0),float(q))+V3(0,0,2.2*float(q)*(1-float(q))); o.append(CH_(p,RC_,(rot('y',np.array(t*9.))@rot('x',np.array(1.0)))[None],.36,.09)); tg=lerp(tg,V3(.8,.4,.4),ease(t,17.3,17.8)); return hs(o,cp,tg,t,[],f_=3.6)
    s=t-17.95; z=lerp(5.6,1.05,min(s/2.35,1)**.85); p=V3(.45*math.sin(s*2.2),2.2,z); fz=_floorz(TX[:,0],TX[:,1]+3); isc=np.arange(NT_)%3==0; P=np.stack([TX[:,0],TX[:,1]+3,fz+.05],1); o=[box([[0,10,-.25]],(40,40,.2),(.05,.06,.05),.9),coins(P[~isc],eul(*TE[~isc].T),.17),CH_(P[isc],RC_,eul(*TE[isc].T),.19,.05),cards(np.stack([gw_x,gw_y,_floorz(gw_x,gw_y)+.13],1),eul(*gw_e.T),gw_i,.75,.01),chest(V3(-1.5,4.6,.55),.5,.8,1.05)]; o.append(CH_(p,RC_,(rot('x',np.array(1.15+.5*math.sin(s*3.1)))@rot('y',np.array(s*2.4)))[None],.46,.12))
    for q,(x,y) in enumerate(((-3.4,6),(3.3,5.2),(2.5,8.5),(-2.2,9))): sg=-1 if x<0 else 1; w=.35*math.sin(t*1.2+q*2); o.append(tentacle([(x*1.4,y,-.5),(x*1.15+w*.4,y-.4,1.3),(x*.95+w,y-.8,2.8),(x*.70+w*1.3,y-1.3,3.7),(x*.42+w,y-1.7,3.3),(x*.36+w,y-1.8,2.5)],.42,t,(-sg*.7,-.7,0)))
    b=BU*[3.4,3.5,4]+[0,3,3.6]; b[:,2]=(b[:,2]+t*(.8+.5*BU[:,0]))%7.5; pr=[pts(b,.022,np.array([.5,1.0,1.15])*(.3+.4*np.abs(BU[:,1:2])))]; u=np.random.default_rng(1).uniform(0,1,(130,3)); bb=np.stack([p[0]+(u[:,0]-.5)*.5,p[1]+(u[:,1]-.5)*.4,p[2]+((u[:,2]+t*.9)%1)*2.4],1); pr.append(pts(bb,.028,np.array([.7,1.2,1.3])*.7*(1-((u[:,2]+t*.9)%1))[:,None])); g=np.random.default_rng(4)
    for k in range(7): x=-3.6+1.2*k+.3*math.sin(t*.5+k); n=240; h=g.uniform(0,1,n); pr.append(pts(np.stack([x+.9*(1-h)+g.normal(0,.10+.22*(1-h),n),np.full(n,7.5)+g.normal(0,.5,n),8.5*h],1),.10,np.array([.05,.22,.28])*(.35+.2*math.sin(t*1.3+k*2))*h[:,None]))
    cp=V3(.5*math.sin(s*.5),-3.0,1.9+.10*z); tg=lerp(V3(0,3,3.4),V3(0,3,1.75),ease(t,18.0,20.2)); return dict(prims=np.concatenate(o),cam=cam(cp,tg,52,roll=.05*math.sin(s*1.2)),focus=5.2,aperture=.004,lights=[light((-1.5,1.0,10),1.4,(.45,.95,1),230),light((4,-2,6),1,(.25,.7,1),50),light((-1.5,3.2,2.4),.5,(1,.66,.22),13,shadow=False),light(tuple(p+V3(-.6,-1.6,.8)),.3,(1,.85,.72),4.5)],env=env((.010,.085,.120),(.004,.030,.045),[((0,-.2,1),30,(.4,1.4,1.7),.3)],.6),fog=UF,parts=np.concatenate(pr),exposure=1.15,bloom=.6,vignette=.6)
gw_x=gw.uniform(-4,4,60); gw_y=gw.uniform(0,8,60); gw_e=np.stack([gw.uniform(-.5,.5,60),gw.uniform(-.5,.5,60),gw.uniform(0,6,60)],1); gw_i=gw.integers(0,52,60)
# ---- E: the trap, ace king or better (21.05 to 26.45)
def shotE(t):
    up=float(eo((t-23.15)/.55)); wk=max(0,t-24.95); lit=ease(t,23.4,23.8); o,cp,tg=seat(t,narrow=.45+.4*ease(t,21.2,21.7),look=.15*math.sin(t*2),reach=(up,up),tip=(V3(-.62,-.35,1.98),V3(.62,-.35,1.98))); pr=[]
    for q,(r,s_) in((-1,(1,'h')),(1,(13,'h'))): p=V3(q*.50,-.50,1.45+.03*math.sin(t*2+q)+2.6*(1-up)); c,R=bigc(p,ci(r,s_),1.02,q*-.05); o+=[c,halo(p,R,1.02,GLD,1.7*lit*up+.01,.028)]
    for k,(r,s_) in enumerate(((12,'d'),(11,'c'),(9,'s'),(7,'h'),(4,'c'))):   # weaker hands get swept off the table
        v=float(eo((t-24.22-.05*k)/.3)); w=max(0,wk-.05*(4-k)); 
        if v<=0 or w>1.3: continue
        p=V3((k-2)*.36,-1.75,.50-1.0*(1-v))+V3(-7.5*w,-.6*w,3.0*w-2.2*w*w); R0=rot('y',np.array(-7*w))@rot('x',np.array(5*w)); c,R=bigc(p,ci(r,s_),.56,-.04*(k-2)); R=R0@R; c=cards([p],R[None],[ci(r,s_)],.56,.01); c[:,27:30]*=.55; o+=[c,halo(p,R,.56,RED,1.2*ease(t,24.6,24.8),.016)]
    if t>24.6: a=np.clip((t-24.72)/.62,0,1); x=lerp(3.4,-3.6,float(ei(a,1.6))); o.append(tentacle([(6,3,-3.5),(5.0,1.2,.5),(x*.5+2.4,-.6,1.5),(x+.9,-1.5,1.0),(x,-1.9,.62),(x-.5,-2.0,.60)],.34,t,(-1,-.3,-.2),n=40)) if a<1 else None; pr.append(burst(V3(-.6,-1.8,.5),t,24.98,(.6,1.4,1.7),340,4.6,4,.8,3,.016,1))
    return hs(o,cp,tg,t,pr,[light((0,-1.9,2.6),.4,(1,.75,.35),4*lit+.01,shadow=False)],f_=3.4)
# ---- F: four aces should pay 200 (26.45 to 31.35); G: it does not (31.35 to 36.45)
gc=np.random.default_rng(5); NC=620; CP3=gc.normal(0,1,(NC,3)); CE=gc.uniform(-3,3,(NC,3)); CT=gc.uniform(0,1.1,NC); _r=np.sqrt(gc.uniform(0,1,NC))*1.35; _a=gc.uniform(0,2*PI,NC); HP=np.stack([np.cos(_a)*_r,np.sin(_a)*_r*.75+.25,.05+.62*np.maximum(0,1-_r/1.35)*gc.uniform(.2,1,NC)],1)
def aces(o,t,t0,g,lift=0):
    for k,(r,s_) in enumerate(ACES): v=float(eo((t-t0-.04*k)/.3)); p,a=slot(k,5,.19); q=g*(k<4); p=p+V3(0,0,.15+.05*q+lift-(1-v)); o.append(hcard(p,a,ci(r,s_),.56)); o.append(glowframe(p,a,(1,.62,.12),.8*q*(.85+.15*math.sin(t*11+k)),.56)) if q>.02 else None
def heap(t,t0,gone=None):
    u=np.clip((t-t0-CT)/.62,0,1); m=u>0; p=HP+np.stack([CP3[:,0]*.8,CP3[:,1]*.5,0*u],1)*(1-u)[:,None]+np.array([0,0,4.2])*((1-u)**1.0)[:,None]; w=0
    if gone is not None:
        w=np.clip(t-gone-CT*.25,0,3); d=np.stack([HP[:,0]*1.2+CP3[:,0]*.4,2.4+1.4*np.abs(CP3[:,1]),2.6+1.2*np.abs(CP3[:,2])],1); p=p+d*w[:,None]*1.7-np.array([0,0,1.])*(5.2*w*w)[:,None]; m=m&(p[:,2]>-1.6)&(w<1.4)
    return coins(p[m],eul(*(CE*(.25+(1-u)[:,None]*1.0)+CE*np.asarray(w).reshape(-1,1)*1.6 if gone is not None else CE*(.25+(1-u)[:,None])).T)[m],.115) if m.any() else np.zeros((0,40),np.float32)
def shotF(t):
    g=float(eo((t-27.35)/.25)); o,cp,tg=seat(t,narrow=.45,moods=(1 if t>29 else 0,)*2,look=.2*math.sin(t*1.7)); aces(o,t,26.5,g); drow(o,t,26.47,(1,0,0,0,0),z0=1.86,sc_=.46); h=heap(t,29.15); o.append(h) if len(h) else None; k=ease(t,29.4,30.3); return hs(o,cp,tg,t,[burst(V3(0,.2,.6),t,29.95,(3,1.7,.5),420,3.4,8,1,3,.014,1)],[light((0,-.6,1.9),.5,(1,.72,.28),9*k+.01,shadow=False)])
def shotG(t):
    nq=ease(t,32.62,32.85); w5=float(eo((t-33.86)/.3)); bk=ease(t,34.95,35.75); o,cp,tg=seat(t,narrow=.4+.45*nq,moods=(-1 if t>32.8 else 1,)*2,yaw=.30*math.sin((t-32.3)*9)*ease(t,32.2,32.4)*(1-ease(t,33.2,33.5)),look=0); aces(o,t,30,1-.8*nq,-.0); drow(o,t,30,(1,0,0,0,0),31.62,z0=1.86,sc_=.46,dim=.75*nq,hl=[nq]*5+[RED]); h=heap(t,20,32.86); o.append(h) if len(h) else None; pr=[burst(V3(0,.2,.4),t,32.88,(3,1.4,.4),500,4.6,8,1,4,.014,1)]
    TL=rot('x',np.array(.80))
    if w5>0: o.append(CH_((-.62,-1.5,1.02+.02*math.sin(t*3)+1.6*(1-w5)),(.55,.010,.02),(TL@rot('z',np.array(t*1.2)))[None],.20,.075)); pr.append(burst(V3(-.62,-1.5,1.02),t,34.0,(3,.6,.3),160,2.0,4,.6,3,.012,1))
    if t>34.6:
        for k in range(2): v=ease(t,34.62,34.9); e=lerp(V3(.3,3.2,1.75),V3(.45+.20*k,-1.5-.05*k,1.0+.04*k),bk); o.append(CH_(e+V3(0,0,.35*math.sin(PI*bk)+.03*math.sin(t*3+k)+1.4*(1-v)),(.62,.34,.03),(TL@rot('z',np.array(t*1.2+k)))[None],.20,.075))
    return hs(o,cp,tg,t,pr,[light((0,-.6,1.9),.5,(1,.72,.28),9*(1-ease(t,32.8,33.2))+.01,shadow=False)],f_=3.0)
# ---- H: 44 in 100 (36.45 to 40.4)
gh=np.random.default_rng(44); MISS=np.zeros(100,bool); MISS[gh.permutation(100)[:44]]=True; HX=(np.arange(100)%10-4.5)*1.22; HY=(np.arange(100)//10)*1.32+1.0; HD_=(HY-1)/12*.9+gh.uniform(0,.15,100)
def shotH(t):
    red=np.clip((t-37.22-HD_)/.15,0,1)*MISS; sk=np.clip((t-38.0-HD_*.9)/1.1,0,1)**1.6*MISS; wv=wave(HX,HY,t,.30); z=SZ+wv+.42-2.4*sk+.03*np.sin(t*3+HX); o=[sea(t,.30,hole=None,dim=.55)]; c=np.array([1.0,.66,.16])*(1-red[:,None])+np.array([1.,.05,.03])*red[:,None]; tl=np.stack([.10*np.sin(t*1.7+HX),.10*np.cos(t*1.4+HY),0*HX],1); R=eul(*tl.T); a=chips(np.stack([HX,HY,z],1),[tuple(v*.8) for v in c],R,1,.1); a[:,13]=a[:,14]=.47; a[:,15]=.10; a[:,32]=np.where(MISS,.16+.3*red,.16); o.append(a); r=solid(2,np.stack([HX,HY,z-.02],1),(.51,.51,.05),R,(1,1,1),.4); r[:,27:30]=c; r[:,32]=(1.5+.5*red)*(1-.9*sk); o.append(r)
    P=np.stack([HX,HY,np.full(100,SZ+.3)],1); g=np.random.default_rng(5); n=2000; i_=g.choice(np.where(MISS)[0],n); w=np.clip(t-38.25-HD_[i_]*.9-g.uniform(0,.5,n),0,.9); m=(w>0)&(w<.9); q=P[i_]+np.stack([g.normal(0,.35,n)*(.5+w),g.normal(0,.35,n)*(.5+w),g.uniform(.3,1,n)*3.0*w-4.5*w*w],1); pr=[pts(q[m],.026,np.array([.8,1.2,1.4])*.7*(1-w/.9)[m][:,None])]; e=eio((t-36.45)/3.95); cp=lerp(V3(-1.2,-9.5,11.5),V3(.6,-8.6,13.2),e); return sc(o,cp,V3(0,6.6,SZ+.6),t,62,.03*math.sin(t),16,.0008,[light((-7,-3,8),1.2,(1,.86,.66),230)],pr,wet=.5)
# ---- I: the treasure you never touch (40.4 to the end)
DK=44.30
def shotI(t):
    if t>=DK:
        op=float(eo((t-44.42)/.35)); bl=sm(46.35,46.45,t)*(1-sm(46.5,46.65,t)); K=kraken((0,0,0),t,size=1.5,glow=1.35,blink=max(1-op,bl),narrow=.95,skin=(.10,.006,.03)); o=[K]; 
        for s in(-1,1): w=.2*math.sin(t*.9+s); o.append(tentacle([(s*4.6,1.4,-4),(s*(3.6+w),.4,-2.3),(s*(2.75+w),-.4,-.2),(s*(2.3+w),-.6,1.7),(s*(2.7+w),-.5,2.9),(s*(3.3+w),-.4,2.6)],.36,t,(-s*.4,-.9,0),sk=(.10,.006,.03)))
        cp=V3(0,-10.8,.7); return dict(prims=np.concatenate(o),cam=cam(cp,V3(0,0,.35),53),focus=9.6,aperture=.001,lights=[light((-6,5,7),1,(.25,.7,1),46),light((6,5,5),1,(.7,.15,.5),26),light((0,-3.2,-4),.7,(1,.55,.12),2.2)],env=senv2(.05),fog=None,parts=None,exposure=1.15,bloom=.6,vignette=.4)
    gr=ease(t,41.9,42.7); dr=float(ei(np.clip((t-42.95)/1.25,0,1),2.0)); C0=V3(0,-1.1,-1.79); C=C0+V3(0,7.6*dr,2.6*math.sin(PI*min(dr*1.15,1))-1.2*dr); o=[sea(t,1,whirl=(0,12.5,2.2*ease(t,42.8,44.0))),SHIP,rig(t),kraken((0,13.5,.3+.5*gr-1.6*dr),t,size=1.75,narrow=.5+.4*gr),chest(C,.12*math.sin(t*1.5)*gr*(1-dr),1-.0*dr,1.0)]
    for s in(-1,1):
        e=C+V3(s*1.02,-.15,.52); f=V3(s*4.6,4.2,1.6)+V3(.3*math.sin(t*1.4+s),0,.3*math.cos(t*1.1)); tip=lerp(f,e,gr); o.append(tentacle([(s*7,9,-4),(s*5.8,7.4,.6),(s*(4.2-1.2*gr),5.0-1.5*gr+3*dr,3.4),tuple(lerp(V3(s*4.4,4.4,2.8),e+V3(s*.75,1.0,1.1),gr)),tuple(tip+V3(s*.10,.1,.12)),tuple(lerp(f+V3(-s*.4,0,-.6),C+V3(s*.42,-.80,.46+.12*s),gr))],.44,t,(-s*.8,-.5,-.2)))
    q=eio((t-40.4)/3.9); cp=lerp(V3(.9,-7.2,.6),V3(0,-8.6,1.5),q); tg=lerp(V3(0,0,-.75),V3(0,4,.9),ease(t,41.8,43.6)); return sc(o,cp,tg,t,52,.04*math.sin(t*1.2),lerp(6.2,13,dr),.003,[light(tuple(C+V3(0,-.5,1.9)),.5,(1,.70,.26),11),light((-1.4,-6.4,3.2),.5,(1,.86,.70),32)],[spray(V3(0,8.6,SZ),t,43.75,900,10,4,1.2,2.2),pts(C+np.stack([np.random.default_rng(int(k)).uniform(-.8,.8,3)*[1,.5,0]+[0,0,.9+((k*.137+t*.7)%1)*1.3] for k in range(90)]),.014,np.array([3,1.7,.5])*.8)],wet=.8)
TOTAL=47.6
SHOTS=[(0,1.56,shotA),(1.56,4.95,shotA),(4.95,6.62,shotB),(6.62,11.0,shotB),(11.0,17.0,shotC),(17.0,17.95,shotD),(17.95,21.05,shotD),(21.05,26.45,shotE),(26.45,31.35,shotF),(31.35,36.45,shotG),(36.45,40.4,shotH),(40.4,TOTAL,shotI)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotI
CP=Caps(HERE_Q+'/timing.json','four aces refuse caribbean stud 5 one ante five raise double fold sinks trap ace king better weaker not two hundred qualify floats forty four treasure never touch',{}); RD=(255,84,66); CC_=(96,226,255)
def overlay(c,t):
    if t<DK+.02: shade(c,0,330,.45); shade(c,1920,1180,.62); text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(220,232,240),.75*fade(t,-1,42.0,.01,.2))
    CP.draw(c,t,col=dict(refuse=RD,sinks=RD,trap=RD,weaker=RD,never=RD))
    B=lambda z: fnt('Inter-Black',z); M_=lambda z: fnt('Mono-Bold',z); CO=(225,235,240)
    def lab(a0,a1,s,y=300,z=110,col=GO,sub=None,g=.7):
        a=fade(t,a0,a1,.07,.06)
        if a>0:
            text(c,s,540,y,B(z),col,a,glow=g)
            if sub: text(c,sub,540,y+76,M_(46),CO,a)
    a=fade(t,-1,4.85,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,222,M_(50),GO,a,glow=.4)
    lab(3.72,4.9,'"NO."',y=360,z=150,col=RD)
    a=fade(t,5.62,6.64,.08,.06)
    if a>0: text(c,'CARIBBEAN',540,390,fnt('Playfair-Black',158),GO,a,glow=.8); text(c,'STUD',540,530,fnt('Playfair-Black',158),GO,a,glow=.8)
    lab(9.55,10.95,'YOU SEE 1',z=120); lab(13.05,15.2,'ANTE $5',z=130,col=RD); lab(15.65,16.95,'RAISE $10',z=130)
    lab(18.0,21.0,'FOLD = GONE',z=104,col=RD); lab(23.42,24.6,'DEALER NEEDS A + K',z=76,sub='OR BETTER'); lab(24.75,26.4,'WEAKER = NO GAME',z=82,col=RD)
    lab(27.35,29.6,'FOUR ACES',z=124); 
    a=fade(t,29.62,31.3,.05,.06)
    if a>0: n=int(round(200*min(1,max(0,(t-29.62)/.9)))); text(c,'$%d'%n,540,296,B(190),GO,a,glow=.9); text(c,'WHAT THE RAISE SHOULD PAY',540,364,M_(40),CO,a)
    lab(32.62,33.8,'NO ACE KING',z=108,col=RD); lab(33.92,34.95,'YOU WIN $5',z=124); lab(34.95,36.4,'YOU WIN $5',z=124,sub='RAISE JUST COMES BACK')
    lab(37.6,40.35,'44 IN 100',z=140,col=RD,sub='THE DEALER MISSES')
    a=fade(t,44.85,99,.45)
    if a>0: text(c,'THE RIGGED GAME',540,1296+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1368,M_(38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1436,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t): return min(1,.55*flashk(t,BT)*(t<DK)*(not 17.95<t<21.05)+sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((4.95,.2,12),(11,.2,12),(17.95,.35,8),(21.05,.2,12),(29.95,.25,9),(32.86,.3,9),(36.45,.2,12),(40.4,.2,12))))
def flashcol(t): return (205,225,255)
