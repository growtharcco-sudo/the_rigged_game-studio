"""087: Weird Poker, Follow the Queen. A giant queen in a gown of playing cards makes cards wild, then takes it back."""
from queen import *
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import dust,shade
from shots_086 import ci,ease,sm,stack_,slot,hcard,glowframe,flat,CAMH,HB
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','087_weird_poker_follow_the_queen')
PLC=palace(); MW=moonwindow(); FLQ=gloss((.012,.006,.012),.34,-1.75,.12); FGQ=(.012,(.030,.012,.050),(.040,.012,.022)); GT=(1.25,.80,.26)
def qenv(k=1,red=0): return env((.022*k,.012*k,.040*k*(1-.6*red)),(.020*k,.008*k,.012*k),[((-.2,-.85,.6),28,(2.2*k,(1.6-1.1*red)*k,(1.0-.8*red)*k),.2),((-1,.2,.3),20,((.9+.6*red)*k,.25*k*(1-red),1.5*k*(1-red)),.15),((1,.4,.3),20,(2.0*k,(.8-.6*red)*k,.3*k*(1-red)),.15)],.4)
def ql(k=1,red=0,key=150): c=lambda a: (a[0],a[1]*(1-.72*red),a[2]*(1-.80*red)); return [light((-4,-5,7),.8,c((1,.85,.62)),key*k),light((4.5,.5,5),1,c((1,.40,.18)),110*k),light((-4.5,3.5,5),1,c((.65,.35,1)),120*k),light((0,-1,6),.5,c((1,.8,.5)),52*k,(0,0,0),40,20)]
def gild(a,k,dead=0):   # k: turned to gold; dead: turned to ash
    a=a.copy(); a[:,27:30]=np.asarray(a[:,27:30])*(1-k)+np.array(GT)*k; a[:,31]=.55*k; a[:,30]=np.maximum(.28,a[:,30]*(1-.4*k)); a[:,27:30]*=1-.72*dead; return a
QP=V3(0,5.6,-1.75); QS=1.12
RED_=(1,.05,.02); AMB=(1,.62,.14)
def mixc(a,b,k): return tuple(np.asarray(a)*(1-k)+np.asarray(b)*k)
# ---- A: trash into gold, and gone again (0 to 5.45)
ga=np.random.default_rng(3); NT=130; TR=np.sqrt(ga.uniform(.05,1,NT))*1.92; TA=ga.uniform(0,2*PI,NT); TYW=ga.uniform(0,2*PI,NT); TIX=ga.integers(0,52,NT); NFL=170; FXY=np.stack([ga.uniform(-4.2,4.2,NFL),ga.uniform(-3.5,13,NFL)],1); FYW=ga.uniform(0,2*PI,NFL); FIX=ga.integers(0,52,NFL)
def shotA(t):
    up=sm(1.6,2.7,t); g=ease(t,2.30,3.30)*(1-ease(t,4.10,4.95)); red=sm(3.55,4.2,t); wave=lambda r: np.clip((ease(t,2.30,3.30)*9.5-r)*1.6,0,1)*np.clip(1-(ease(t,4.10,4.95)*9.5-(8.5-r))*1.6,0,1)
    x=np.cos(TA)*TR; y=np.sin(TA)*TR; w=wave(np.hypot(x,y-1.5)); hop=np.sin(PI*w)*.45; tc=cards(np.stack([x,y,.012+.0022*np.arange(NT)/3+hop],1),rot('z',TYW)@rot('x',w*2*PI),TIX,.62,.006); fw_=wave(np.hypot(FXY[:,0],FXY[:,1]-5.6)); fc=cards(np.stack([FXY[:,0],FXY[:,1],-1.738+.002*np.arange(NFL)%.05+np.sin(PI*fw_)*.5],1),rot('z',FYW)@rot('x',fw_*2*PI),FIX,.62,.006)
    def gl(a,w): a[:,27:30]=(1-w)[:,None]*np.array([.52,.48,.46])*(1-.45*red)+w[:,None]*np.array(GT); a[:,31]=.55*w; return a
    hz=lerp(4.2,5.25,up); o=[queen(t,QP,0,QS,larm=(1.30,-.80,hz),rarm=(-1.30,-.80,hz),gold=g,collar_gold=g,eye=mixc(AMB,RED_,red),glow=.8+.5*g+.4*red,smile=.2*g-.35*red,nod=.10-.05*g),PLC,MW,qtable(),player('leo',*SEAT['leo'],t,1 if .4<g else (0 if t<2.5 else -1),size=.95),player('max',*SEAT['max'],t,1 if .4<g else (0 if t<2.5 else -1),size=.95),gl(tc,w),gl(fc,fw_)]
    q=t/5.45; cp=lerp(V3(.5,-8.6,1.7),V3(-.25,-6.7,2.35),eio(q)); tg=lerp(V3(0,2,2.30),V3(0,3,3.05),eio(q)); burst=g*1.0
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,51,roll=.02*math.sin(t)),focus=lerp(10.5,11.8,q),aperture=.0035,lights=ql(1-.35*red,red)+[light((0,2.6,2.2),.9,(1,.70,.25),38*g+.01,shadow=False)],env=qenv(1-.3*red,red),floor=FLQ,fog=FGQ,parts=np.concatenate([motes(t,k=1-.6*red),motes(t*3,500,(3.5,4.5,3.2),(0,2.6,1.6),5,(3,1.7,.5),burst*.7,.012)]),beam=.0009,beam_far=20,exposure=1.1,bloom=.6,vignette=.5)
# ---- B: her army follows (5.45 to 7.25), then the deal (7.25 to 10.9)
def shotB(t):
    s=t-5.45; y=9.0-3.4*s; st=abs(math.sin(t*5.2)); o=[queen(t,(0,y,-1.75+.05*st),0,1.12,walk=.8,larm=(1.05,-.62,4.1+.12*math.sin(t*5.2)),rarm=(-1.05,-.62,4.1-.12*math.sin(t*5.2)),smile=.3,nod=.05,look=.2*math.sin(t*2)),PLC,MW]
    k=np.arange(22); yy=y+4.2+1.15*k; hop=.34*np.abs(np.sin(t*7.5-k*.55)); lean=.12*np.sin(t*7.5-k*.55)
    for q in(-1,1): o.append(cards(np.stack([q*1.35+0*k,yy,-1.75+.95+hop],1),rot('y',q*lean)@RX,(k*13+k//4+(q>0)*6)%52,2.0,.012)); o.append(cards(np.stack([q*3.05+0*k,yy+.5,-1.75+.95+hop[::-1]],1),rot('y',-q*lean)@RX,(k*17+3+(q>0)*9)%52,2.0,.012))
    cp=V3(1.5-.7*s,-3.4-.5*s,-.75+.35*s); tg=V3(-.05,5,2.75+.95*s); return dict(prims=np.concatenate(o),cam=cam(cp,tg,55,roll=-.06+.04*s),focus=float(y+3.6),aperture=.005,lights=ql(1,0,170)[:3]+[light((0,y-3,6.5),.6,(1,.8,.55),120)],env=qenv(),floor=FLQ,fog=FGQ,parts=motes(t,260),exposure=1.1,bloom=.6,vignette=.5)
SEVEN=[(9,'h'),(2,'s'),(13,'d'),(5,'c'),(10,'h'),(8,'s'),(4,'d')]; UPT=[8.98,9.26,9.54,9.82]
def shotB2(t):
    s=t-7.25; o=[qtable(),PLC,player('ray',*SEAT['ray'],t,0,size=.95),player('leo',*SEAT['leo'],t,0,size=.95),player('max',*SEAT['max'],t,0,size=.95)]
    for k,(r,s_) in enumerate(SEVEN):
        v=float(eo((t-7.45-.10*k)/.34)); 
        if v<=0: continue
        up=2<=k<=5; f_=float(eio((t-UPT[k-2])/.28)) if up else 0; p=V3((k-3)*.232,-1.34+(0 if not up else .20*f_)+1.6*(1-v),.03+.9*(1-v)+.30*math.sin(PI*f_)); o.append(cards(np.atleast_2d(p),(rot('y',np.array(PI*(1-f_)))@rot('z',np.array((1-v)*4.)))[None],[ci(r,s_)],  .345,.006))
    for q,(c0,yw) in enumerate(((V3(-1.32,.05,0),-PI/2),(V3(0,1.32,0),PI),(V3(1.32,.05,0),PI/2))):
        M=rot('z',np.array(yw))
        for k in range(7): v=float(eo((t-7.5-.10*k-.05*q)/.34)); f_=1. if 2<=k<=5 and t>UPT[k-2]+.12 else 0.; o.append(flat(c0+M@V3((k-3)*.185,.12*f_,.02+.004*k)+V3(0,0,1.2*(1-v)),yw,(q*15+k*8+3)%52,f_,.30)) if v>0 else None
    o+=[stack_(x,y,n_,c) for x,y,n_,c in((0,.05,10,3),(.30,.18,7,0),(-.28,.16,8,2))]; cp=lerp(V3(.25,-4.0,3.5),V3(-.05,-3.85,3.15),eio(s/3.6)); return dict(prims=np.concatenate([x for x in o if x is not None]),cam=cam(cp,(0,-.62,0),47,roll=.03-.02*s),focus=float(np.linalg.norm(cp-V3(0,-1.3,0))),aperture=.005,lights=ql(.8,0,95)[:3]+[light((-.5,-2.4,4.6),.5,(1,.86,.62),40)],env=qenv(),floor=FLQ,fog=FGQ,parts=motes(t,90),exposure=1.1,bloom=.55,vignette=.55)
# ---- C: the rule (10.9 to 17.5)
def ringfx(p,t,t0,col,R_=2.0):   # a ring of sparks racing outward on the felt
    w=t-t0
    if not 0<w<.8: return np.zeros((0,7))
    a=np.linspace(0,2*PI,260); r=R_*float(eo(w/.7)); return pts(np.stack([p[0]+np.cos(a)*r,p[1]+np.sin(a)*r,.05+.10*np.abs(np.sin(a*9))*w],1),.016,np.array(col)*2.2*(1-w/.8)**1.5)
def aura(p,t,k,col=(2.6,1.5,.4),n=130,w=.42,h=.6,seed=1): g=np.random.default_rng(seed); u=(g.uniform(0,1,n)+t*.55)%1; return pts(np.stack([p[0]+g.uniform(-1,1,n)*w,p[1]+g.uniform(-1,1,n)*w*1.2,p[2]+u*h*1.6],1),.010,np.array(col)*(np.sin(PI*u)*k)[:,None])
def drop(t,t0,p,ix,sc,yaw=0,spin=1,h=4.2,tilt=0):   # card slams face up at t0
    u=np.clip((t-t0+.34)/.34,0,1); z=h*(1-ei(u,1.8)); b=.10*math.exp(-max(0,t-t0)*9)*abs(math.sin((t-t0)*26)) if t>t0 else 0; return cards(np.atleast_2d(V3(*p)+V3(0,0,z+b)),(rot('z',np.array(yaw+spin*4*(1-float(u))))@rot('x',np.array(tilt+(1-float(u))*2*PI)))[None],[ix],sc,.010)
def shotC(t):
    s=t-10.9; tq=11.84; tf=13.90; w=ease(t,14.15,14.60); o=[qtable(),PLC,MW,queen(t,QP,0,QS,larm=(1.15,-1.15,4.9-.5*sm(11.4,11.85,t)),rarm=(-1.15,-1.15,4.9-.5*sm(13.4,13.9,t)),smile=.4,nod=.22,look=0,glow=1+.5*w)]
    if t>11.4: o.append(drop(t,tq,(-.50,-.24,.02),ci(12,'h'),1.32,.10))
    if t>13.5: c=drop(t,tf,(.52,-.28,.02),ci(5,'d'),1.32,-.08); o.append(gild(shift(c,(0,0,.10*w+.03*w*math.sin(t*5))),w))
    if w>0: R=rot('z',np.array(-.08)); a=solid(0,[[.52,-.28,.09*w+.03*w*math.sin(t*5)]],(CW/2*1.32+.03,CH/2*1.32+.03,.004),R[None],(1,.60,.12),.5,emis=1.6*w); a[:,16]=.05; o.append(a)
    P3=[((-1.08,.80,.55),(5,'s'),15.66,.32),((0,1.05,.75),(5,'h'),15.95,0),((1.08,.80,.55),(5,'c'),16.28,-.32)]; pr=[]
    for p,(r,s_),t0,yw in P3:
        v=float(eo((t-t0)/.40,3)); 
        if v<=0: continue
        g_=ease(t,t0+.12,t0+.45); q=V3(p[0],p[1],-.4+(p[2]+.4)*v+.04*math.sin(t*3+p[0])); Rm=rot('z',np.array(yw))@rot('x',np.array(-.30))@RX@rot('y',np.array((1-v)*PI)); o.append(gild(cards(np.atleast_2d(q),Rm[None],[ci(r,s_)],1.05,.010),g_)); a=solid(0,[q+V3(0,.03,0)],(CW/2*1.05+.026,CH/2*1.05+.026,.004),Rm[None],(1,.60,.12),.5,emis=1.3*g_); a[:,16]=.05; o.append(a); pr.append(aura(q-V3(0,0,.4),t,g_*.7,seed=int(9+p[0]*3)))
    if w>0: pr.append(aura(V3(.52,-.28,.1),t,w))
    j=.05*sum(math.exp(-(t-b)*8)*(t>b) for b in(tq,tf)); q=ease(t,14.8,16.3); cp=lerp(V3(.35-.10*s,-4.3,2.25),V3(-.1,-5.0,2.15),q)+V3(math.sin(t*88),0,math.cos(t*73))*j; tg=lerp(V3(0,.15,.32),V3(0,.6,.62),q)
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,50,roll=.03*math.sin(t*.6)),focus=float(np.linalg.norm(cp-V3(0,-.4,.1))),aperture=.005,lights=ql(.9,0,105)+[light((.52,-.9,1.4),.4,(1,.68,.22),6*w+.01,shadow=False)],env=qenv(),floor=FLQ,fog=FGQ,parts=np.concatenate([motes(t,150),ringfx((-.5,-.24),t,tq,(1.6,.5,.4)),ringfx((.52,-.28),t,tf,(1.8,1.1,.4))]+pr),exposure=1.1,bloom=.6,vignette=.5)
# ---- D, E, G: your hand
KS=[(13,'s'),(13,'h'),(7,'d'),(7,'c')]; WK=[(13,'d'),(13,'c')]
def qroom(t,moods=(0,0,0),red=0,smile=.1,arm=0,k=1,pot=True): return [qtable(),PLC,player('leo',*SEAT['leo'],t,moods[0],size=.95),player('ray',*SEAT['ray'],t+1,moods[1],size=.95),player('max',*SEAT['max'],t+2,moods[2],size=.95),queen(t,(0,7.6,-1.75),0,.86,larm=(1.2,-.9,4.3+arm),rarm=(-1.2,-.9,4.3+arm),eye=mixc(AMB,RED_,red),smile=smile,nod=.25)]+[stack_(x,y,n_,c) for x,y,n_,c in((0,.05,10,3),(.32,.12,7,0),(-.30,.14,8,2),(-1.45,.9,6,0),(1.5,.95,9,2))][0 if pot else 3:]
def hs(o,t,red=0,extra=(),fov=54,parts=(),f_=2.75,k=1,dz=0): cp,tg=CAMH(t); tg=tg+V3(0,0,.12+dz); return dict(prims=np.concatenate(o),cam=cam(cp,tg,fov,roll=.02*math.sin(t*.8)),focus=f_,aperture=.009,lights=ql(.85*k,red,90)+[light((-1.0,-4.6,2.9),.35,(1,.88,.68),12*k)]+list(extra),env=qenv(k,red),floor=FLQ,fog=FGQ,parts=np.concatenate([motes(t,120,k=k)]+list(parts)),exposure=1.1,bloom=.57,vignette=.55)
def hand4(t,o,lift=(0,0,0,0),face=None,g=(0,0),dead=0,sp=.215,sc=.62,shake=0,dy=0):
    for k in range(4):
        p,a=slot(k,4,sp); p=p+V3(shake*math.sin(t*60+k),0,lift[k]+dy); r,s_=KS[k]; fl=0
        if k>=2 and face is not None: f_=face[k-2]; fl=f_*PI if f_<.5 else (f_-1)*PI; r,s_=(WK[k-2] if f_>=.5 else (r,s_))
        c=hcard(p,a,ci(r,s_),sc,flip=fl); 
        if k>=2: c=gild(c,g[k-2],dead)
        o.append(c)
def shotD(t):
    o=qroom(t); L=[.09*float(eo((t-18.72)/.2))*(1-sm(19.2,19.4,t))]*2+[.09*float(eo((t-19.37)/.2))*(1-sm(19.95,20.15,t))]*2; v=float(eo((t-17.55)/.4)); hand4(t,o,L,dy=-1.0*(1-v)); 
    for k,(t0,t1) in enumerate(((18.72,19.3),(18.72,19.3),(19.37,20.05),(19.37,20.05))):
        q=float(eo((t-t0)/.15))*(1-sm(t1-.1,t1,t)); p,a=slot(k,4,.215); o.append(glowframe(p+V3(0,0,L[k]),a,(1,.62,.12),.8*q,.62)) if q>.02 else None
    tq=20.45; ts=21.52; pr=[]; dn=float(ease(t,21.96,22.14))
    for k,(t0,x,r,s_,yw) in enumerate(((tq,-.40,12,'c',.10),(ts,.40,7,'s',-.10))):
        if t<t0-.36: continue
        u=np.clip((t-t0+.34)/.34,0,1); w=max(0,t-t0); bob=.10*math.exp(-w*7)*math.sin(w*24); up=V3(x,-1.30,1.02+.02*math.sin(t*2.6+k)+1.9*(1-ei(u,1.8))+bob); lo=V3((-.72,.42)[k],(-.35,-.20)[k],.02); p=lerp(up,lo,dn); R=rot('z',np.array(yw))@rot('x',np.array(PI/2*.96*(1-dn)+(1-float(u))*2*PI)); g=sm(21.6,21.85,t) if k else 0
        o.append(gild(cards(np.atleast_2d(p),R[None],[ci(r,s_)],.78,.010),g*.9))
        a_=solid(0,[p+V3(0,.03,-.005)],(CW/2*.78+.022,CH/2*.78+.022,.004),R[None],(1,.60,.12) if k else (1,.16,.10),.5,emis=1.5*max(math.exp(-w*3.5)*(w>0),g)*(1-dn)); a_[:,16]=.05; o.append(a_)
        if k: pr.append(aura(p-V3(0,0,.35),t,g*(1-dn)))
    q=ease(t,19.9,20.4); return hs([x for x in o if x is not None],t,parts=pr,dz=.10*q)
gf=np.random.default_rng(13); NG_=420; GV=gf.normal(0,1,(NG_,3)); GE=gf.uniform(-3,3,(NG_,3))
def shotE(t):
    go=25.62; pop=float(eo((t-go)/.3)) if t>go else 0; o=qroom(t,(0,1 if t>go else 0,-1 if t>go else 0),smile=.5,arm=.8*sm(22.4,23.4,t)); g=ease(t,22.95,23.5); f_=[ease(t,24.86,25.22),ease(t,25.02,25.38)]; hand4(t,o,(0,0,.05*g,.05*g),f_,(g,g),sc=.62+.04*pop,dy=.05*pop)
    o+= [cards([[-.72,-.35,.02]],rot('z',np.array([.15])),[ci(12,'c')],.92,.010),gild(cards([[.42,-.20,.02]],rot('z',np.array([-.10])),[ci(7,'s')],.92,.010),.9)]
    for k in range(4): q=(g if k>=2 else 0); q=max(q*.40,pop*.75); p,a=slot(k,4,.215); o.append(glowframe(p+V3(0,0,(.05*g if k>=2 else 0)+.05*pop),a,(1,.62,.12),q*(.85+.15*math.sin(t*12+k)),.62+.04*pop)) if q>.02 else None
    if t>go: w=t-go; p=V3(0,-1.9,.7)+np.stack([GV[:,0],np.abs(GV[:,1])*.7,GV[:,2]*.8],1)*w*1.5+np.array([0,.6,2.1])*w-np.array([0,0,2.6])*w*w; m=p[:,2]>0; o.append(coins(p[m],eul(*(GE+GE*w*2.4).T)[m],.055)) if m.any() else None
    return hs([x for x in o if x is not None],t,extra=[light((0,-3.2,1.6),.4,(1,.72,.28),2.4*pop+.01)],parts=[aura(V3(.32,-2.35,.35),t,g*.6,seed=4,w=.25)],dz=.10)
# ---- F: another queen (26.6 to 30.4)
def shotF(t):
    s=t-26.6; red=sm(27.0,27.9,t); h=headpos(t,QP,QS); o=[queen(t,QP,0,QS,larm=(1.0,-1.3,5.0),rarm=(-1.0,-1.3,5.0),eye=mixc(AMB,RED_,red),glow=1+.7*red,smile=.35-.75*red,nod=.16*red,tilt=-.10*red),PLC]; cp=h+lerp(V3(-1.0,-4.6,-.5),V3(-.25,-3.3,-.15),eio(s/1.4)); return dict(prims=np.concatenate(o),cam=cam(cp,h+V3(0,0,.12),42,roll=.06*red),focus=float(np.linalg.norm(cp-h))-.3,aperture=.006,lights=ql(1-.35*red,red,170)[:3]+[light(tuple(h+V3(-1.6,-3.4,1.6)),.5,mixc((1,.86,.66),(1,.20,.08),red),16)],env=qenv(1-.4*red,red),floor=FLQ,fog=FGQ,parts=motes(t,160,off=(0,3,4),k=1-.5*red,col=mixc((1.5,.95,.4),(1.8,.2,.08),red)),exposure=1.1,bloom=.6,vignette=.55)
def shotF2(t):
    tq=28.14; t3=29.80; o=qroom(t,(0,0,0),1,-.4,.7,pot=False); pr=[ringfx((-.52,-.22),t,tq,(2.2,.25,.10)),ringfx((.55,-.20),t,t3,(2.2,.6,.15))]
    o.append(drop(t,tq,(-.52,-.22,.02),ci(12,'d'),1.32,.08)); 
    if t>29.4: g=sm(29.85,30.15,t); o.append(gild(drop(t,t3,(.55,-.20,.02),ci(3,'s'),1.32,-.10),g*.9)); pr.append(aura(V3(.55,-.20,.05),t,g))
    j=.06*sum(math.exp(-(t-b)*8)*(t>b) for b in(tq,t3)); cp=V3(-.35+.15*(t-28),-4.2,2.3)+V3(math.sin(t*88),0,math.cos(t*73))*j; return dict(prims=np.concatenate(o),cam=cam(cp,(0,.1,.24),50,roll=-.03),focus=4.3,aperture=.005,lights=ql(.85,.62,130)+[light((.55,-1.2,1.5),.4,(1,.68,.30),4*sm(29.7,30.1,t)+.01,shadow=False)],env=qenv(.9,.6),floor=FLQ,fog=FGQ,parts=np.concatenate([motes(t,120,k=.5,col=(1.8,.25,.1))]+pr),exposure=1.1,bloom=.6,vignette=.55)
# ---- G: dead sevens (30.4 to 33.95)
gz=np.random.default_rng(8); NZ=900; ZU=gz.uniform(-1,1,(NZ,3)); ZT=gz.uniform(0,1,NZ)
def shotG(t):
    de=ease(t,31.05,31.55); red=.8; o=qroom(t,(0,0,1 if t>32 else 0),1,-.3); f_=[1-ease(t,30.95,31.30),1-ease(t,31.10,31.45)]; dr=.16*de+.10*sm(33.0,33.3,t); hand4(t,o,(0,0,.05-dr*.55,.05-dr*.75),f_,((1-de),(1-de)),de*.75,shake=.004*(1-de)*sm(30.4,30.9,t))
    o+=[cards([[-.52,.15,.02]],rot('z',np.array([.08])),[ci(12,'d')],.92,.010),gild(cards([[.55,.18,.02]],rot('z',np.array([-.10])),[ci(3,'s')],.92,.010),.9)]
    w=np.clip(t-31.1-ZT*1.4,0,9); m=w>0; p=np.stack([.33+ZU[:,0]*.36+.10*np.sin(w*3+ZT*20),-2.34+ZU[:,1]*.03-.10*w,.62+ZU[:,2]*.28-.22*w-.25*w*w],1); ash=solid(1,p[m],(.010,.003,.008),eul(*(ZU*6+w[:,None]*3).T)[m],(.20,.18,.18),.9) if m.any() else None
    if ash is not None: o.append(ash[(p[m][:,2]>0)])
    return hs(o,t,red*sm(30.3,30.9,t) if t<30.9 else red,k=.85,dz=.10,parts=[pts(p[m],.010,np.array([1.5,.45,.12])*(np.clip(1-w[m]*1.6,0,1))[:,None])] if m.any() else [])
# ---- H: Max (33.95 to 38.2)
def shotH(t):
    s=t-33.95; sh=[36.30,36.62]; gr=1 if t>35.6 else 0; o=[qtable(),player('max',2.45,.1,-PI/2-.10*math.sin(t*.9),t,gr,look=-.6,size=1.0),PLC]; mx=V3(1.92,-.42,.42)
    for x,y,n_,c in((1.55,.80,9,2),(1.25,1.10,6,0),(1.6,-1.05,7,3)): o.append(stack_(x,y,n_,c))
    cp=lerp(V3(-1.60,-1.95,1.42),V3(-1.10,-1.62,1.45),eio(s/4.2)); tg=V3(2.05,.02,1.02); fw=(tg-cp)/np.linalg.norm(tg-cp); rt=np.cross(fw,(0,0,1)); rt/=np.linalg.norm(rt); uu=np.cross(rt,fw); Rf=np.stack([rt,uu,-fw],1); g3=.9; pr=[]
    p3=V3(.95,-.62,.03); o.append(gild(cards([p3],rot('z',np.array([-PI/2+.55])),[ci(3,'s')],.80,.010),sm(34.6,35.1,t)*.95)); pr.append(aura(p3,t,sm(34.6,35.1,t),w=.3)); HM=[(1,'s'),(9,'c'),(3,'h'),(3,'c'),(5,'d')]
    for k,(r,s_) in enumerate(HM):
        a=(k-2)*.21; base=mx+V3(-.02,a*.55,.10-.02*(k-2)**2); Rb=rot('z',np.array(PI/2))@RX@rot('z',np.array(-a*.9))
        if r==3:
            j=k-2; u=float(eo((t-sh[j])/.45,2.4))
            if u>0: e=cp+fw*1.75+rt*(-.185+.37*j)+uu*(.12-.02*j+.012*math.sin(t*3+j)); c=cards(np.atleast_2d(lerp(base,e,u)),(Rf@rot('y',np.array((1-u)*7))@rot('z',np.array(.08-.16*j)))[None],[ci(r,s_)],lerp(.42,.53,u),.006); g_=ease(t,sh[j]+.35,sh[j]+.70); o.append(gild(c,g_*.95)); continue
        o.append(cards(np.atleast_2d(base),Rb[None],[ci(r,s_)],.42,.006))
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,48,roll=-.05+.02*s),focus=lerp(3.7,1.8,sm(36.3,36.7,t)),aperture=.006,lights=[light((-3,-4,5),.7,(1,.84,.62),46),light((4.5,3,4),1,(1,.25,.14),110),light((-1,4.5,4),1,(.65,.35,1),90),light((-.4,-2.4,3.0),.4,(1,.86,.64),22)],env=qenv(.9,.15),floor=FLQ,fog=FGQ,parts=np.concatenate([motes(t,120)]+pr),exposure=1.1,bloom=.57,vignette=.5)
# ---- I: borrowed (38.2 to the end)
DK=42.92; gi=np.random.default_rng(29); NI=560; IA=gi.uniform(0,2*PI,NI); IU=gi.uniform(0,1,NI); IE=gi.uniform(-3,3,(NI,3)); IX_=gi.integers(0,52,NI); IR=gi.uniform(.3,1,NI)
def shotI(t):
    dark=t>DK; k=0. if dark else 1.; red=.55; h=headpos(t,QP,QS); q=ease(t,38.2,42.2); pull=sm(40.6,42.7,t); hz=lerp(4.1,5.0,pull); o=[queen(t,QP,0,QS,larm=(1.25-.55*pull,-.95,hz),rarm=(-1.25+.55*pull,-.95,hz),gold=pull,collar_gold=pull*.9,eye=mixc(AMB,RED_,.25),glow=(1+.5*pull) if not dark else 1.5,smile=.45*pull,nod=.14,look=0)]
    if not dark:
        o+=[PLC,MW,qtable(),player('leo',*SEAT['leo'],t,-1,size=.95),player('max',*SEAT['max'],t,-1 if t>41 else 1,size=.95)]
        s=t-38.6; u=(IU*1.0+np.maximum(0,s)*.27); on=(u>1)&(s>0)|(s>0)&(u>IU+.02); w=np.clip((s*.42-IU*.9)/.75,0,1); m=(w<.985); r=lerp(1.75*IR,.55,w)*1.0; a=IA+w*7; p=np.stack([np.cos(a)*r*(1+.9*np.sin(PI*w)),lerp(np.sin(a)*r,QP[1]-.6+np.sin(a)*r*.6,w**1.3),.05+.0015*np.arange(NI)*(w<=0)+lerp(0*w,h[2]-2.4,w)+.8*np.sin(PI*w)],1); R=eul(*(IE*(.02+w[:,None]*1.0)+np.stack([0*w,0*w,IA],1)*(w[:,None]<=0)+IE*s*(w[:,None]>0)).T); ch=np.arange(NI)%2==0; c=cards(p[m&~ch],R[m&~ch],IX_[m&~ch],.50,.006); c=c.copy(); wg=np.clip(w[m&~ch]*2.5,0,1); c[:,27:30]=(1-wg)[:,None]*np.array([1,1,1])+wg[:,None]*np.array(GT); c[:,31]=.55*wg; o.append(c); o.append(coins(p[m&ch],R[m&ch],.13))
    cp=lerp(V3(.9,-7.6,1.9),V3(0,-.35,h[2]-.35),q); tg=lerp(V3(0,2.4,2.5),h+V3(0,0,.02),ease(t,38.2,41.6)); 
    if dark: cp=V3(0,h[1]-6.4,h[2]-.35); tg=h+V3(0,0,-.10)
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,lerp(50,44,q) if not dark else 46,roll=.02*math.sin(t)*k),focus=float(np.linalg.norm(cp-h))-.3 if q>.35 or dark else 8.5,aperture=.004,lights=(ql(1,red,150)+[light(tuple(h+V3(-1.8,-3.6,1.4)),.5,(1,.72,.45),18*q+.01),light((0,2.4,2.0),.8,(1,.70,.25),60*pull+.01,shadow=False)]) if not dark else [light(tuple(h+V3(-3,2.0,2.0)),.6,(.6,.3,1),1.1)],env=qenv(k,red),floor=FLQ if not dark else felt((0,0,0),-1.75),fog=FGQ if not dark else None,parts=np.concatenate([motes(t,200,off=(0,2,3.4),k=k),motes(t*2,300,(2.6,3,3),(0,3,2.5),5,(3,1.7,.5),pull*k,.012)]),beam=.0008*k,beam_far=20,exposure=1.1,bloom=.6,vignette=.5)
TOTAL=46.2
SHOTS=[(0,5.45,shotA),(5.45,7.25,shotB),(7.25,10.9,shotB2),(10.9,17.5,shotC),(17.5,22.15,shotD),(22.15,26.6,shotE),(26.6,28.0,shotF),(28.0,30.4,shotF2),(30.4,33.95,shotG),(33.95,38.2,shotH),(38.2,TOTAL,shotI)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotI
CP=Caps(HERE_Q+'/timing.json','queen trash gold 7 4 wild kings sevens seven four another three dead two pair max borrowed back',{}); RD=(255,84,66)
def overlay(c,t):
    if t<DK+.02: shade(c,0,320,.40); shade(c,1920,1180,.60); text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(235,215,175),.75)
    CP.draw(c,t,col=dict(trash=RD,dead=RD,another=RD))
    B=lambda z: fnt('Inter-Black',z); CO=(235,225,205); M_=lambda z: fnt('Mono-Bold',z)
    a=fade(t,-1,5.3,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,222,M_(50),GO,a,glow=.4)
    a=fade(t,5.95,7.22,.12,.06)
    if a>0: text(c,'FOLLOW',540,300,fnt('Playfair-Black',130),GO,a,glow=.7); text(c,'THE QUEEN',540,420,fnt('Playfair-Black',130),GO,a,glow=.7)
    a=fade(t,8.9,10.85,.12,.1)
    if a>0: text(c,'7 CARDS',540,214,M_(42),GO,a); text(c,'4 FACE UP',540,306,B(80),WH,a)
    a=fade(t,14.25,17.45,.1,.1)
    if a>0: text(c,'WILD',540,316,B(150),GO,a,glow=.8); text(c,'COUNTS AS ANY CARD YOU LIKE',540,384,M_(36),CO,a)
    a=fade(t,17.9,20.2,.12,.1)
    if a>0: text(c,'YOUR HAND',540,236,M_(46),CO,a)
    a=fade(t,23.4,24.85,.1,.1)
    if a>0: text(c,'7 = WILD',540,300,B(110),GO,a,glow=.7)
    a=fade(t,25.62,26.55,.08,.06)
    if a>0: text(c,'FOUR KINGS',540,300,B(118),GO,a,glow=.8)
    a=fade(t,31.2,33.0,.1,.1)
    if a>0: text(c,'7 = JUST A 7',540,296,B(92),(200,190,185),a)
    a=fade(t,33.03,33.9,.06,.08)
    if a>0: text(c,'TWO PAIR',540,300,B(110),RD,a,glow=.5)
    a=fade(t,34.7,36.2,.1,.1)
    if a>0: text(c,'3 = WILD',540,300,B(110),GO,a,glow=.7)
    a=fade(t,37.34,38.15,.06,.08)
    if a>0: text(c,'THREE WILD CARDS',540,290,B(82),GO,a,glow=.7)
    a=fade(t,43.5,99,.5)
    if a>0: text(c,'THE RIGGED GAME',540,1190+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1262,M_(38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1330,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((5.45,.3,12),(7.25,.2,12),(10.9,.2,12),(17.5,.2,12),(22.15,.2,14),(25.62,.5,9),(28.14,.25,12),(33.95,.2,12),(38.2,.25,10))))
