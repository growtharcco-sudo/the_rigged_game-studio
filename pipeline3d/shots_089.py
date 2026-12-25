"""089: Weird Poker, Baseball (3s and 9s are wild, a 4 is a free card, a 3 can strike you out). Night ballpark, card crowd, burning ball, grinning baseball moon."""
from stadium import *
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import dust,shade
from shots_086 import ci,ease,sm,stack_,slot,hcard,glowframe,HB
from shots_088 import burst,halo,GLD,RED,CYN
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','089_weird_poker_baseball')
FLD=field(); PYL=pylons(); GT=np.array((1.0,.66,.16)); AMB=(1,.62,.14)
def gild(a,k): a=a.copy(); a[:,27:30]=np.asarray(a[:,27:30])*(1-k)+GT*k; a[:,31]=0; a[:,30]=np.maximum(a[:,30],.5*k); a[:,33]*=1-k; return a
def base(t,cp,tg,ex=.35,half=62,dim=1,py=None,mn=True,tb=True): return [FLD,SB3,crowd(t,ex,(cp,tg),half,dim),PYL if py is None else py]+([moon(t)] if mn else [])+([ptable()] if tb else [])
def sc(o,cp,tg,t,fov=56,roll=0,f_=8,ap=.003,L=(),parts=(),k=1,red=0,beam=.00010,ex=1.1): return dict(prims=np.concatenate([x for x in o if x is not None]),cam=cam(cp,tg,fov,roll=roll),focus=f_,aperture=ap,lights=slights(k,red)+list(L),env=senv(k),fog=FS,parts=np.concatenate([sparkle(t,k=k)]+[p for p in parts if len(p)]),beam=beam,beam_far=90,exposure=ex,bloom=.55,vignette=.5)
def fig(who,p,yaw,t,mood=0,look=0,s_=1,lean=0): a=scale(turn(player(who,0,0,0,t,mood,look,1),rot('x',np.array(float(lean)))),s_); return shift(turn(a,rot('z',np.array(float(yaw)))),(p[0],p[1],p[2]+.45*s_))
# ---- A: home run, strikeout, royal flush smashed (0 to 4.85)
RF_=[(10,'h'),(11,'h'),(12,'h'),(13,'h'),(1,'h')]; gs=np.random.default_rng(17); SX=gs.normal(0,1,(5,3)); SE=gs.uniform(-5,5,(5,3))
def shotA(t):
    if t<1.83:   # crack of the bat
        th=.98; B0=V3(-.10,-10.9,.60); u=np.clip(t/th,0,1); sw=sm(.80,1.06,t); w=max(0,t-th)
        cp=lerp(V3(-.75,-16.3,-.1),V3(-.6,-15.7,.05),eio(t/1.8)); tg=lerp(V3(.42,-8,1.0),V3(.6,0,6.2),sm(1.02,1.7,t)); an=lerp(2.75,-.35,sw); H=V3(.36,-11.45,.42); d=V3(-math.sin(an+PI/2)*1,-math.cos(an+PI/2)*-1,.30-.25*sw); d=V3(math.cos(an+PI*.62),math.sin(an+PI*.62),.55*(1-sw)+.05)
        o=base(t,cp,tg,.4+.6*(w>0),tb=False)+[fig('max',(.80,-11.75,FZ),PI*.62+1.0*(1-sw)-.9,t,1,.3,1.0),bat(H,d,1.45),fig('ray',(0,.6,FZ),0,t,0 if w<=0 else -1,0,1.0)]
        if w<=0: p=lerp(V3(0,0,.8),B0,u)+V3(0,0,.5*math.sin(PI*u)); v=B0-V3(0,0,.8)
        else: p=B0+V3(1.2*w,23*w,17.5*w-3*w*w); v=V3(1.2,23,17.5)
        o.append(bball(p,.19 if w<=0 else .19+.45*min(w,1),rot('x',np.array(t*21)))); sh=.09*math.exp(-w*8)*(w>0); cp=cp+V3(math.sin(t*90),0,math.cos(t*77))*sh
        return sc(o,cp,tg,t,58,-.05,4.2,.004,[light((-1.2,-14.0,2.8),.4,(1,.92,.82),26),light(tuple(p+V3(0,-.4,.3)),.3,(1,.50,.12),7,shadow=False)],[fire(p,v,t,520,.22+.4*min(w,1),L=1.8+3*w,k=1 if w>0 else .8),burst(B0,t,th,(3.4,2.0,.7),420,7,3,.8,5,.035,1),fworks(t,[(1.42,-9,46,30,(1,.35,.12),9),(1.55,9,48,27,(.2,.7,1),8)])])
    if t<2.52:   # strike: the burning ball comes for you
        s=t-1.83; u=s/.69; p=lerp(V3(.55,-1,1.7),V3(-.05,-12.35,1.13),u**1.7); cp=V3(-.05,-13.2,1.05); tg=V3(.05,0,1.75); o=base(t,cp,tg,.6,tb=False)+[fig('ray',(0,.2,FZ),0,t,1,0,1.0,.25*math.sin(u*2)),bball(p,.27,rot('x',np.array(-t*17))@rot('y',np.array(t*5)))]
        return sc(o,cp,tg,t,58,.05*math.sin(t*9),lerp(12,1.4,u),.003,[light(tuple(p+V3(0,-.5,.4)),.25,(1,.62,.25),3.2,shadow=False)],[fire(p+V3(0,.05,0),V3(-.05,-1,-.05),t,900,.36,L=3.2)])
    th=3.33; w=max(0,t-th); cp=lerp(V3(.4,-6.1,1.35),V3(0,-5.5,1.35),(t-2.52)/2.3); tg=V3(0,2,1.35); o=base(t,cp,tg,.3+.7*(w>0),tb=False); pr=[]
    for k,(r,s_) in enumerate(RF_):
        a=k-2; v=float(eo((t-2.50-.05*k)/.35)); p=V3(a*.46,-.8+.02*a,1.42-.045*a*a-2.2*(1-v)); R=RX@rot('z',np.array(-.10*a))
        if w>0: d=V3(a*.9+SX[k,0]*.7,-2.2-1.5*abs(SX[k,1]),1.1+SX[k,2]); p=p+d*w*2.3*(1-.25*w)-V3(0,0,3.2*w*w); R=eul(*(SE[k]*w*1.5))@R if False else (rot('x',np.array(SE[k,0]*w*1.6))@rot('y',np.array(SE[k,1]*w*1.6))@R)
        o.append(cards([p],R[None],[ci(r,s_)],1.02,.010)); 
        if w<=0: o.append(halo(p,R,1.02,GLD,1.3*v,.025))
    if t>2.95 and w<.5: q=(t-th)/.38; p=V3(0,-.8,1.42)+V3(.3*q,-13*q if q<0 else -4.2*q*1.0,-.2*q); p=V3(0,-.8,1.42)+V3(-.25*q,-14*q,.6*abs(q)); (o.append(bball(p,.34,rot('x',np.array(-t*19)))) if p[1]>-5.0 else None); pr.append(fire(p,V3(0,-1,0),t,800,.42,L=4))
    HF=[(13,'s'),(13,'d'),(9,'h'),(9,'c'),(3,'s')]
    for k,(r,s_) in enumerate(HF):
        a=k-2; v=float(eo((t-3.62-.05*k)/.42)); 
        if v<=0: continue
        p=V3(a*.46,.2,1.40-.045*a*a-2.6*(1-v)); R=RX@rot('z',np.array(-.10*a)); g_=ease(t,4.1,4.4)*(r in(3,9)); o+=[gild(cards([p],R[None],[ci(r,s_)],1.02,.010),g_),halo(p,R,1.02,GLD,(.5+1.4*g_)*v,.025)]
    pr.append(burst(V3(0,-.9,1.4),t,th,(3.4,1.6,.4),900,8,7,1.1,4,.040,1)); j=.10*math.exp(-w*7)*(w>0); cp=cp+V3(math.sin(t*90),0,math.cos(t*77))*j
    return sc(o,cp,tg,t,54,.02*math.sin(t*2),float(np.linalg.norm(cp-V3(0,-.4,1.4))),.004,[light((-1.2,-5.2,3.2),.4,(1,.92,.82),16)],pr)
# ---- B: the ballpark, and the wild numbers (4.85 to 9.82)
def shotB(t):
    q=ease(t,4.85,8.2); cp=lerp(V3(-16,-40,33),V3(0,-24,9.5),q); tg=lerp(V3(0,14,6),V3(0,24,10.3),q); o=base(t,cp,tg,.7,56,tb=False); pr=[fworks(t,[(4.95,-13,44,34,(1,.35,.12),11),(5.2,12,46,38,(.2,.7,1),12),(5.62,0,50,33,(1,.75,.2),15),(6.1,-17,46,28,(1,.2,.6),10),(6.4,16,44,31,(.4,1,.4),10),(8.0,-9,52,34,(1,.7,.2),12),(8.72,9,52,34,(1,.7,.2),12)])]; j=0; L=[]
    for x,r,s_,t0 in((-5.4,3,'d',8.0),(5.4,9,'s',8.72)):
        v=float(eo((t-t0+.30)/.34,2.4)); 
        if v<=0: continue
        S_=7.6; p=V3(x,17,FZ+CH*S_/2+.3-13*(1-v)); R=rot('z',np.array(-.12*np.sign(x)))@RX@rot('y',np.array((1-v)*2)); g=ease(t,t0+.15,t0+.5); o+=[gild(cards([p],R[None],[ci(r,s_)],S_,.03),g),halo(p,R,S_,GLD,2.0*g+.05,.18)]; pr.append(burst(V3(x,15.8,FZ+.2),t,t0+.02,(3,1.6,.5),500,17,int(r),1.3,9,.12,.8)); j+=.20*math.exp(-(t-t0)*7)*(t>t0); L.append(light((x,9,3),1,(1,.75,.3),160*g+.01,shadow=False))
    cp=cp+V3(math.sin(t*88),0,math.cos(t*73))*j; return sc(o,cp,tg,t,58,-.10*(1-q),lerp(60,42,q),.001,L,pr,beam=lerp(.0004,.00022,q))
# ---- C: a wild card becomes anything; eight of them (9.82 to 14.4)
MORPH=[(9,'c'),(1,'s'),(12,'d'),(7,'h'),(13,'c'),(10,'s'),(11,'h'),(13,'s')]; W8=[(r,s_) for r in(3,9) for s_ in 'shdc']
def shotC(t):
    cp=V3(.3*math.sin(t*.8),-6.4,1.5); tg=V3(0,3,1.75); o=base(t,cp,tg,.5,tb=False); sp=ease(t,12.55,13.15); pr=[]
    if sp<1:
        a=2*PI*4*ease(t,10.35,12.45); hf=int((a/PI+.5)); ix=MORPH[min(hf,7)]; fl=a-hf*PI; p=V3(0,-1.5,1.55+.03*math.sin(t*3)); R=rot('z',np.array(fl))@RX; S_=1.9*(1-sp)+.02; g=.88*(hf==0)+.88*sm(12.3,12.5,t)*0; o+=[gild(cards([p],R[None],[ci(*ix)],S_,.012),g),halo(p,R,S_,GLD,1.8,.035)]
        n=700; gg=np.random.default_rng(3); u=(gg.uniform(0,1,n)+t*.8)%1; an=gg.uniform(0,2*PI,n)+t*3+u*5; r=1.05+.45*u; pr.append(pts(np.stack([np.cos(an)*r,-1.5+np.sin(an)*r*.5,.2+u*2.9],1),.018,np.array([3,1.5,.35])*(np.sin(PI*u)*(1-sp)*sm(10.2,10.6,t))[:,None]))
    if sp>0:
        for k,(r,s_) in enumerate(W8):
            v=float(eo((t-12.62-.045*k)/.45,2.2)); row=k//4; x=(k%4-1.5)*.625; p=lerp(V3(0,-1.5,1.55),V3(x,-1.0,2.20-.98*row+.04*math.sin(t*3+k)),max(v,0)); 
            if v<=0: continue
            R=rot('z',np.array((1-v)*4))@RX; b=1+.10*math.exp(-max(0,t-12.94-.0*k)*5)*(t>12.94); o+=[gild(cards([p],R[None],[ci(r,s_)],.86*b,.010),.80),halo(p,R,.86*b,GLD,1.4,.028)]
        pr.append(burst(V3(0,-1.6,1.6),t,12.6,(3,1.6,.5),600,6,9,1,2,.03,1))
    return sc(o,cp,tg,t,54,.03*math.sin(t),5.1,.0045,[light((-1.4,-5.4,3.4),.4,(1,.92,.82),19),light((0,-3,.2),.4,(1,.62,.2),4,shadow=False)],pr)
# ---- your seat on the mound
def rroom(t,cp,tg,moods=(0,0,0),ex=.3,mx=1,pot=1): return base(t,cp,tg,ex)+[player('leo',*SEAT['leo'],t,moods[0],size=.95),player('ray',*SEAT['ray'],t+1,moods[1],size=.95)]+([player('max',*SEAT['max'],t+2,moods[2],size=.95)] if mx else [])+([stack_(x,y,n_,c) for x,y,n_,c in((0,.05,10,3),(.32,.12,7,0),(-.30,.14,8,2),(-1.45,.9,6,0),(1.5,.95,9,2))] if pot else [])
def seat_cam(t): return V3(.10*math.sin(t*.6),-5.05,1.52),V3(0,.2,.42)
def hs(o,t,parts=(),L=(),f_=2.75,red=0): cp,tg=seat_cam(t); return sc(o,cp,tg,t,56,.02*math.sin(t*.8),f_,.007,[light((-1.0,-4.6,2.9),.35,(1,.93,.84),13)]+list(L),parts,.75,red)
# ---- D: a four walks you (14.4 to 18.97)
HD_=[(13,'s'),(6,'h'),(9,'d'),(11,'c'),(2,'s'),(8,'h')]
def upcard(o,pr,t,t0,p,r,s_,col,sc_=.84,yaw=0,h=2.2,tint=0):
    if t<t0-.36: return
    u=np.clip((t-t0+.34)/.34,0,1); w=max(0,t-t0); q=p+V3(0,0,h*(1-ei(u,1.8))+.10*math.exp(-w*7)*math.sin(w*24)+.02*math.sin(t*2.6)); R=rot('z',np.array(yaw))@rot('x',np.array(PI/2*.96+(1-float(u))*2*PI)); o.append(gild(cards([q],R[None],[ci(r,s_)],sc_,.010),tint)); o.append(halo(q,R,sc_,col,1.5*max(math.exp(-w*2.5)*(w>0),.55*(w>0)),.024)); pr.append(burst(q,t,t0,tuple(np.array(col)*2.6),200,3,int(r),.6,2,.014,1))
def shotD(t):
    cp,tg=seat_cam(t); o=rroom(t,cp,tg,(0,0,0)); pr=[]; n=6
    for k,(r,s_) in enumerate(HD_): v=float(eo((t-14.42-.03*k)/.36)); p,a=slot(k,n,.165); o.append(hcard(p-V3(0,0,1-v),a,ci(r,s_),.58))
    mv=ease(t,16.55,16.95); upcard(o,pr,t,15.28,V3(-.44*mv,-1.30,1.04),4,'c',CYN,yaw=.10*mv)
    tb=17.22; b0=V3(5.5,18,12); b1=V3(.42,-1.30,1.04)
    if t>16.6:
        u=np.clip((t-16.62)/(tb-16.62),0,1); w=max(0,t-tb); q=lerp(b0,b1,u**.55)+V3(0,0,1.0*math.sin(PI*u)); q=q+V3(0,0,.05*math.exp(-w*7)*math.sin(w*24)+.02*math.sin(t*2.6)); R=rot('z',np.array(-.10+(1-u)*9))@rot('x',np.array(PI/2*.96)); o+=[cards([q],R[None],[ci(13,'h')],.84,.010),halo(q,R,.84,GLD,1.7,.026)]; g=np.random.default_rng(6); m=500; uu=g.uniform(0,1,m)
        if u<1: pr.append(pts(np.stack([lerp(b0[i],b1[i],np.clip(u-uu*.35,0,1)**.55) for i in range(3)],1)+np.stack([0*uu,0*uu,np.sin(PI*np.clip(u-uu*.35,0,1))],1)+g.normal(0,.06,(m,3)),.022,np.array([3,1.7,.5])*(1-uu)[:,None]))
        pr.append(burst(b1,t,tb,(3,1.7,.5),420,3.6,11,.9,2,.016,1))
    return hs(o,t,pr)
# ---- E: a three can throw you out (18.97 to 23.55)
gq=np.random.default_rng(31); NQ=1500; _r=np.sqrt(gq.uniform(0,1,NQ)); _a=gq.uniform(0,2*PI,NQ); _hh=gq.uniform(0,1,NQ)**.55; PE=gq.uniform(-.6,.6,(NQ,3)); PC=gq.integers(0,3,NQ)
def potheap(k,c0,R_=3.0,H_=4.4,sz=.24): # a mountain of coins and chips, k = how big
    z=_hh*H_*k; r=_r*R_*(.55+.45*k)*(1-_hh)*1.02+.05; p=np.stack([np.cos(_a)*r,np.sin(_a)*r,z+.06],1)+np.asarray(c0); s=PC==0; cone=solid(1,[np.asarray(c0)+[0,0,H_*k*.12]],(R_*.62*(.55+.45*k),R_*.62*(.55+.45*k),H_*k*.52),color=(.35,.18,.04),rough=.4,metal=1); c=[(.80,.02,.05),(.05,.15,.75),(.02,.45,.18),(.9,.6,.1)]; ii=np.where(s)[0]; return np.concatenate([cone,coins(p[~s],eul(*PE[~s].T),sz),chips(p[s],[c[i%4] for i in ii],eul(*PE[s].T),sz*1.05,.04)])
def shotE(t):
    s=t-18.97; go=22.86; w=max(0,t-go); red=sm(19.95,20.3,t); k=.16+.10*sm(20.4,21.2,t)+.74*ease(t,21.45,22.25); L0=V3(-.95,-3.4,FZ); f_=sm(.05,.6,w); cp=V3(.55-.3*sm(19,22,t),-9.6-.5*ease(t,21.4,22.3),.15); tg=lerp(V3(.12,0,.62+.75*ease(t,21.4,22.3)),V3(-3,14,13.5),f_)
    o=base(t,cp,tg,.4+.6*(w>0),tb=False)+[potheap(k,V3(1.3,1.6,FZ),2.9,5.0)]; pr=[]; p=L0+V3(-3.6*w,19*w,21*w-4*w*w); F=fig('leo',(0,0,0),.35 if t>20 else .1,t,-1 if t>20.0 else 0,.8 if t>21.4 else .2,1.0); F=turn(F,rot('x',np.array(-9*w))@rot('y',np.array(5*w)),(0,0,1.2)); o.append(shift(F,p))
    if t>19.6 and w<=0: t0=20.02; u=np.clip((t-t0+.34)/.34,0,1); q=V3(.42,-4.1,.42+3.5*(1-ei(u,1.8))+.03*math.sin(t*3)); R=rot('z',np.array(-.10))@RX@rot('y',np.array((1-u)*6)); pu=.6+.4*math.sin(t*11); o+=[cards([q],R[None],[ci(3,'d')],1.35,.010),halo(q,R,1.35,RED,1.8*pu,.035)]; pr.append(burst(q,t,t0,(3.2,.3,.12),320,5,3,.7,3,.025,1))
    if 22.45<t and w<.55: u=(t-22.50)/(go-22.50); q=lerp(V3(4.5,-16,2.2),L0+V3(0,-.3,1.0),min(u,1)) if w<=0 else p+V3(.1,-.7,.3); v=V3(-5,12,-1) if w<=0 else V3(-3.6,19,21); o.append(bball(q,.36,rot('x',np.array(t*19)))); pr.append(fire(q,v,t,800,.42,L=3.2))
    if w>0: pr.append(fire(p+V3(0,0,1),V3(-3.6,19,21-8*w),t,900,.7,5,1,6)); pr.append(burst(L0+V3(0,0,1),t,go,(3.4,1.4,.35),900,11,21,1,5,.05,1)); pr.append(fworks(t,[(23.12,-9,46,26,(1,.3,.1),8)]))
    j=.16*math.exp(-w*6)*(w>0)+.02*sm(21.5,21.8,t)*(1-sm(22.1,22.4,t)); cp=cp+V3(math.sin(t*88),0,math.cos(t*73))*j
    return sc(o,cp,tg,t,52,.03*math.sin(t*1.1)+.10*f_,lerp(6.2,20,f_),.003,[light((-2.4,-7.8,3),.5,(1,.90,.80),46),light((1.5,-2.5,4),.7,(1,.72,.30),46*k,shadow=False)],pr,1-.35*red*(1-f_),.75*red*(1-f_))
# ---- F: Max and four aces (23.55 to 27.7)
def shotF(t):
    s=t-23.55; mood=1 if t>25.0 else 0; cp=lerp(V3(-1.75,-2.05,1.50),V3(-1.40,-1.85,1.40),eio(s/4)); tg=V3(2.05,.02,1.02); o=base(t,cp,tg,.35+.5*sm(25.2,25.6,t))+[player('max',2.45,.1,-PI/2-.10*math.sin(t*.9)-.05*math.sin(t*6)*sm(25.9,26.1,t),t,mood,look=-.5,size=1.0)]
    fw=(tg-cp)/np.linalg.norm(tg-cp); rt=np.cross(fw,(0,0,1)); rt/=np.linalg.norm(rt); uu=np.cross(rt,fw); Rf=np.stack([rt,uu,-fw],1); pr=[]
    for k,s_ in enumerate('shdc'):
        v=float(eo((t-24.78-.13*k)/.38,2.4))
        if v<=0: continue
        a=k-1.5; e=cp+fw*2.35+rt*a*.268+uu*(-.235-.026*a*a); p=lerp(V3(1.55,-.15+a*.2,.05),e,v); R=Rf@rot('y',np.array((1-v)*PI))@rot('z',np.array(-.11*a)); o+=[cards([p],R[None],[ci(1,s_)],.47,.008),halo(p,R,.47,GLD,1.1*v,.015)]
    for x,y,n_,c in((1.55,.80,9,2),(1.25,1.10,6,0),(1.6,-1.05,7,3)): o.append(stack_(x,y,n_,c))
    pr.append(fworks(t,[(25.30,38,-6,18,(1,.7,.2),8),(25.75,36,9,22,(.3,.7,1),8),(26.3,38,0,15,(1,.3,.5),8)])); return sc(o,cp,tg,t,50,-.05+.02*s,2.5,.0045,[light((-3,-4,5),.7,(1,.90,.80),50),light((4.5,3,4),1,(1,.35,.20),80),light((-.4,-2.4,3.0),.4,(1,.92,.84),8)],pr,.7)
# ---- G: five kings, home run (27.7 to 32.4)
HK=[(13,'s'),(13,'d'),(9,'h'),(9,'c'),(3,'s')]; TK=[28.50,28.62,29.02,29.18,29.80]; FK=[0,0,30.50,30.72,30.94]; TO=[None,None,(13,'h'),(13,'c'),(13,'h')]; gk=np.random.default_rng(13); NK=360; KV=gk.normal(0,1,(NK,3)); KE=gk.uniform(-3,3,(NK,3))
def shotG(t):
    hr=31.50; w=max(0,t-hr); all5=sm(31.05,31.2,t); cp,tg=seat_cam(t); o=rroom(t,cp,tg,(1 if t>31.1 else 0,1 if t>31.1 else 0,-1 if t>31.1 else 1),.3+.7*all5); pr=[]
    for k,(r,s_) in enumerate(HK):
        v=float(eo((t-27.72-.03*k)/.36)); p,a=slot(k,5,.215); Lf=.10*float(eo((t-TK[k])/.15))*(1-sm(TK[k]+.35,TK[k]+.55,t)); wild=r in(3,9); g=ease(t,TK[k],TK[k]+.3)*wild; f_=ease(t,FK[k]-.16,FK[k]+.16) if wild else 0; ix=(r,s_) if f_<.5 else TO[k]; fl=f_*PI if f_<.5 else (f_-1)*PI; p=p+V3(0,0,Lf-(1-v)+.05*all5); b=.62+.04*all5; o.append(gild(hcard(p,a,ci(*ix),b,flip=fl),g*.8)); q=max(Lf*8,g*.45,all5*(.85+.15*math.sin(t*12+k))); o.append(glowframe(p,a,AMB,q*.8,b)) if q>.02 else None
        if wild: pr.append(burst(p+V3(0,-.05,0),t,FK[k],(3,1.7,.5),160,1.8,k,.6,1.5,.010,1))
    if w>0:
        p=V3(.15,-1.2,1.05)+V3(.8*w,15*w,15.5*w-2.4*w*w); o.append(bball(p,.26+.55*min(w,1),rot('x',np.array(t*19)))); pr.append(fire(p,V3(.8,15,13),t,800,.30+.5*min(w,1),L=2.6+3*w)); q=V3(0,-1.7,.7)+np.stack([KV[:,0],np.abs(KV[:,1])*.7,KV[:,2]*.8],1)*w*1.6+np.array([0,.5,2.3])*w-np.array([0,0,2.7])*w*w; m=q[:,2]>.05; o.append(coins(q[m],eul(*(KE+KE*w*2.4).T)[m],.055))
        pr.append(fworks(t,[(31.62,-9,44,24,(1,.35,.12),9),(31.78,8,46,27,(.2,.7,1),9),(31.95,0,50,20,(1,.75,.2),12),(32.1,-15,44,18,(1,.2,.6),8)]))
    return hs(o,t,pr,[light((0,-3.2,1.6),.4,(1,.72,.28),2.2*all5+.01)])
# ---- H: seven in ten (32.4 to 38.55)
SEATS=[(x,r) for r,n in((0,3),(1,4),(2,3)) for x in [(i-(n-1)/2)*1.42 for i in range(n)]]; LUCK=[0,2,3,4,6,7,9]; WHO=['leo','max','ray','max','ray','leo','max','ray','leo','max']; BAD=[(6,'h'),(2,'c'),(8,'s')]
def shotH(t):
    q=ease(t,32.4,38.4); cp=lerp(V3(-1.2,-10.6,2.0),V3(.5,-9.9,2.5),q); tg=V3(0,2,.55); o=base(t,cp,tg,.35,tb=False); pr=[]; L=[]; bi=0
    for r in range(3): o.append(box([[0,.4+1.25*r,FZ+.45+1.02*r-.5*0]],(3.3,.62,.45+1.02*r*.0+.02),(.030,.034,.075),.35,coat=1)); o.append(box([[0,.4+1.25*r-.63,FZ+.92+1.02*r]],(3.3,.02,.035),(.10,.75,1),.5,emis=1.8)); o.append(box([[0,.4+1.25*r,FZ+.2+.5*r]],(3.3,.60,.2+.5*r),(.020,.022,.055),.5))
    for i,(x,r) in enumerate(SEATS):
        lk=i in LUCK; j=LUCK.index(i) if lk else 0; t0=34.12+.135*j; on=ease(t,t0,t0+.25) if lk else 0; off=0 if lk else sm(35.2,35.6,t); y=.4+1.25*r; z=FZ+.90+1.02*r; hop=.12*abs(math.sin(t*6+i))*on; f=scale(player(WHO[i],0,0,0,t+i,1 if on>.5 else (-1 if off>.5 else 0),0,1),.58); f=shift(f,(x,y,z+.22+hop)); f[:,27:30]=np.asarray(f[:,27:30])*(1-.62*off); o.append(f)
        if lk: v=float(eo((t-t0)/.35,2.4)); ix=(3,'shdc'[j%4]) if j%2 else (9,'shdc'[j%4])
        else: v=float(eo((t-35.2-.1*bi)/.35)); ix=BAD[bi]; bi+=1
        if v>0: p=V3(x,y-.42,z+.36+hop-.3*(1-v)); R=RX@rot('y',np.array((1-v)*PI)); c=cards([p],R[None],[ci(*ix)],.80*max(v,.05),.008); c=gild(c,.82) if lk else c; c[:,27:30]*=(1 if lk else .45); o.append(c); o.append(halo(p,R,.80*max(v,.05),GLD,1.5,.020)) if lk else None; pr.append(burst(p,t,t0,(3,1.7,.5),120,2.2,i,.6,2,.018,1)) if lk else None
    return sc(o,cp,tg,t,50,.03*math.sin(t*.7),10.4,.002,[light((-3.5,-6,6.5),.7,(1,.92,.84),95),light((4,-5,3),.7,(.5,.7,1),40)],pr)
# ---- I: the pot grows, the lights go out, the moon wakes (38.55 to the end)
OFF=[43.20,43.36,43.52,43.68,43.84,44.0]; ODR=[2,3,4,5,0,1]; DK=44.0; gx=np.random.default_rng(77); NX=260; XA=gx.uniform(0,2*PI,NX); XT=gx.uniform(0,1,NX); XE=gx.uniform(-3,3,(NX,3))
def shotI(t):
    up=ease(t,41.9,43.5); grow=.22+.25*ease(t,38.7,41.4)+.85*ease(t,41.65,43.1); on=[1]*6
    for a,i in zip(OFF,ODR): on[i]=0 if t>=a else 1
    k=sum(on)/6; k=max(k,.012); dark=t>=DK; cp=lerp(V3(-1.2+.4*(t-38.5),-7.6,3.6),V3(0,-13.5,1.2),up); tg=lerp(V3(0,.3,.55),V3(0,38,19.0),up); m_=1 if t<40.6 else (0 if t<41.6 else -1); eye=float(eo((t-44.15)/.35)) if t>44.15 else 0; bl=sm(45.55,45.65,t)*(1-sm(45.70,45.85,t)); eye*=1-.93*bl; grin=float(ease(t,44.45,45.0)); pr=[]
    o=([] if dark else [FLD,SB3])+[PYL if all(on) else pylons(on),moon(t,15,eye,grin,.20*(.12+.88*k) if not dark else .035)]
    if not dark: o.append(crowd(t,.8*(1 if t<41.5 else .3),(cp,tg),62,.25+.75*k)); o+=[ptable(),potheap(grow,V3(0,0,.0),1.45,3.4,.13),player('leo',*SEAT['leo'],t,m_,size=.95),player('max',*SEAT['max'],t,m_,size=.95),player('ray',*SEAT['ray'],t,m_,size=.95)]
    if not dark:   # everyone throws in more
        u=((t-38.6)*.9+XT)%1; r=2.0*(1-u)+.1; p=np.stack([np.cos(XA)*r,np.sin(XA)*r,.35+1.7*np.sin(PI*u)+grow*2.2*u],1); o.append(coins(p,eul(*(XE+u[:,None]*8).T),.10)); pr.append(fworks(t,[(38.7,-9,44,30,(1,.35,.12),10),(39.3,10,46,34,(.2,.7,1),10),(39.9,-4,50,30,(1,.75,.2),12),(40.5,14,44,26,(1,.2,.6),9)]))
    d=sc(o,cp,tg,t,lerp(54,50,up),.02*math.sin(t)*(1-up),lerp(7.5,85,up),.003*(1-up),[light((-1.6,-5.4,4.6),.5,(1,.92,.84),32*k),light((0,-1.6,3.8),.6,(1,.70,.28),16*k*grow,shadow=False)]+([light((-60,30,70),5,(.45,.55,1),5200)] if up>.5 else []),pr,k,beam=.00010*k); 
    if dark: d['parts']=None; d['beam']=0; d['fog']=None
    return d
TOTAL=46.6
SHOTS=[(0,1.83,shotA),(1.83,2.52,shotA),(2.52,4.85,shotA),(4.85,9.82,shotB),(9.82,14.4,shotC),(14.4,18.97,shotD),(18.97,23.55,shotE),(23.55,27.7,shotF),(27.7,32.4,shotG),(32.4,38.55,shotH),(38.55,TOTAL,shotI)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotI
CP=Caps(HERE_Q+'/timing.json','home runs strikeouts royal flush baseball 7 three nine wild any eight four walk extra free match pot out aces over 2 five kings run catch seven ten one lucky nobody bigger',{}); RD=(255,84,66); CC_=(96,226,255)
def overlay(c,t):
    if t<DK+.02: shade(c,0,330,.45); shade(c,1920,1180,.62); text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(225,225,240),.75)
    CP.draw(c,t,col=dict(strikeouts=RD,out=RD,catch=RD,nobody=RD))
    B=lambda z: fnt('Inter-Black',z); M_=lambda z: fnt('Mono-Bold',z); CO=(225,228,240)
    a=fade(t,-1,4.75,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,222,M_(50),GO,a,glow=.4)
    a=fade(t,5.60,7.45,.08,.15)
    if a>0: text(c,'BASEBALL',540,400,fnt('Playfair-Black',196),GO,a,glow=.8)
    a=fade(t,8.02,9.78,.06,.06)
    if a>0: text(c,'3s AND 9s' if t>8.72 else '3s',540,300,B(116),GO,a,glow=.8); text(c,'ARE WILD',540,386,M_(56),CO,a)
    a=fade(t,10.85,12.5,.1,.08)
    if a>0: text(c,'WILD = ANY CARD',540,300,B(92),GO,a,glow=.7)
    a=fade(t,12.94,14.36,.08,.05)
    if a>0: text(c,'8 WILD CARDS',540,300,B(110),GO,a,glow=.8)
    a=fade(t,15.24,17.1,.08,.06)
    if a>0: text(c,'4 = WALK',540,300,B(120),CC_,a,glow=.7)
    a=fade(t,17.24,18.93,.06,.05)
    if a>0: text(c,'+1 FREE CARD',540,300,B(104),GO,a,glow=.8)
    a=fade(t,20.0,21.3,.06,.06)
    if a>0: text(c,'3 FACE UP',540,300,B(116),RD,a,glow=.7)
    a=fade(t,21.4,22.8,.06,.04)
    if a>0: text(c,'MATCH THE POT',540,300,B(100),RD,a,glow=.7)
    a=fade(t,22.90,23.52,.03,.04)
    if a>0: text(c,'OUT!',540,380,B(240),RD,a,glow=.9)
    a=fade(t,25.1,27.66,.08,.06)
    if a>0: text(c,'FOUR ACES',540,300,B(120),GO,a,glow=.7)
    a=fade(t,29.0,30.4,.08,.06)
    if a>0: text(c,'3 WILD CARDS',540,300,B(108),GO,a,glow=.7)
    a=fade(t,31.05,31.5,.05,.03)
    if a>0: text(c,'FIVE KINGS',540,300,B(118),GO,a,glow=.8)
    a=fade(t,31.52,32.36,.04,.05)
    if a>0: text(c,'HOME RUN!',540,330,B(150),GO,a,glow=.9)
    a=fade(t,34.2,38.5,.1,.06)
    if a>0: text(c,'7 IN 10 HANDS',540,300,B(108),GO,a,glow=.8); text(c,'GET A WILD CARD',540,376,M_(50),CO,a)
    a=fade(t,44.35,99,.4)
    if a>0: text(c,'THE RIGGED GAME',540,1330+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1402,M_(38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1470,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((.98,.45,10),(1.83,.2,16),(2.50,.55,10),(3.33,.45,10),(4.85,.25,12),(9.82,.2,12),(14.4,.2,12),(18.97,.2,12),(22.86,.55,8),(23.55,.2,12),(27.7,.2,12),(31.50,.55,8),(32.4,.2,12),(38.55,.2,12))))
