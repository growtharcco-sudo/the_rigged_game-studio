"""085: the black hole inside every casino (gambler's ruin). All scenes; build(t) returns the 3D state at time t (seconds)."""
from eng import *
from shots_070 import eul,lerp,ace,GOLDL,BLUE,text,fnt,fade,GO,WH,CC,cs
from shots_080 import coins,dust,shade
from shots_082 import V3,shift,turn,scale,box,pts,pawns,ace_at,RX,GOLD,STEEL
from capkit import Caps
PI=math.pi; HERE_Q=os.path.join(HERE,'..','queue','085_casino_black_hole')
if not os.path.exists(HERE+'/tex/wheel.png'): subprocess.check_call(['python3',HERE+'/wheel_tex.py'])
WT=tex(HERE+'/tex/wheel.png'); TUE=tex(HERE+'/tex/tuesday.png'); VOID=env((.010,.010,.020),(.006,.005,.008),(),0)
def venv(d,k=1,b=.4): return env((.012,.012,.026),(.006,.005,.009),[(d,24,(6.0*k,3.4*k,1.3*k),.3),((-.8,-.6,.5),24,(.5*b,.8*b,2.4*b),.15),((.9,-.6,.4),22,(2.6*b,1.8*b,1.1*b),.12)],0)
def hud(cp,tg,x,y,d,roll=0):   # a spot and an upright frame fixed to the camera view
    fw=(tg-cp)/np.linalg.norm(tg-cp); r=np.cross(fw,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,fw); return cp+fw*d+r*x+u*y,np.stack([r,u,-fw],1)
def ease(t,a,b): return float(eio((t-a)/(b-a)))
def sm(a,b,t): return float(smooth(a,b,t))
# ---- A: Ace, and what is behind him (0 to 4.4)
ga=np.random.default_rng(4); NC=420; AU_=ga.uniform(0,1,NC); AL=ga.integers(0,2,NC)*2-1; AN_=ga.normal(0,1,(NC,3)); AE=ga.uniform(-3,3,(NC,3)); AC=ga.integers(0,4,NC); ACD=ga.integers(0,52,NC)
HA=V3(0,42,4.0)
def table(y=1.0,r=2.35,felt_=(.015,.20,.085)): return np.concatenate([solid(2,[[0,y,-.09]],(r,r,.07),color=felt_,rough=.85),solid(2,[[0,y,-.13]],(r+.10,r+.10,.075),color=GOLD,rough=.2,metal=1),solid(2,[[0,y,-.30]],(r+.02,r+.02,.12),color=(.10,.028,.018),rough=.3,coat=1),solid(1,[[0,y,-.40]],(r*.90,r*.90,.30),color=(.035,.018,.018),rough=.5,coat=.5)])
def stream(t):   # chips and cards lifting off the table and streaming into the hole
    u=(AU_+t*.085)%1; w=u**1.6; s=AL; x0=s*(1.45+.35*AN_[:,0]*.5); y0=.55+.3*AN_[:,1]; p0=np.stack([x0,y0,0*u+.05],1); mid=np.stack([s*(4.6+.9*AN_[:,0]),8+2.5*AN_[:,1],3.2+1.6*AN_[:,2]],1); a=u*5+AL; p1=HA+np.stack([np.cos(a)*5*(1-u)*s,0*u-2,np.sin(a)*3*(1-u)],1)
    p=p0*((1-w)**2)[:,None]+mid*(2*w*(1-w))[:,None]+p1*(w*w)[:,None]; k=np.clip(u*14,0,1)*np.clip((1-u)*6,0,1); R=eul(*(AE+t*AE*.5).T); c=ACD%5==0; sc=1.0+1.6*w
    q=chips(p[~c],[CC[i] for i in AC[~c]],R[~c],.15,.024); q[:,13:16]*=(sc*k)[~c][:,None]; z=cards(p[c],R[c],ACD[c],.62*(sc*k)[c],.006); return np.concatenate([q,z])
def shotA(t):
    f_=ei((t-3.0)/1.45,2.4); u=t/4.4; cp=lerp(V3(.55-.5*u,-7.7+1.1*u,1.75+.25*u),V3(0,14,6.0),f_)+V3(0,0,9.5*f_*(1-f_)); tg=lerp(V3(0,2.15,2.05),V3(0,42,4.0),min(1,f_*5)); st=np.concatenate([chips(np.stack([np.full(n,x)+.012*np.sin(np.arange(n)*2.7),np.full(n,y)+.012*np.cos(np.arange(n)*3.1),.012+np.arange(n)*.050],1),[CC[c]]*n,rot('z',np.arange(n)*1.3),.15,.024) for x,y,n,c in((-1.55,.55,7,0),(-1.22,.30,4,3),(-1.75,1.05,10,2),(1.5,.5,8,3),(1.2,.25,5,0),(1.78,1.0,11,1))])
    o=[ace(t,.25,1.05),table(),st,stream(t),cards(np.array([[-.36,.35,.004],[-.12,.32,.008],[.12,.32,.012],[.36,.35,.016]]),rot('z',np.array([.16,.05,-.05,-.16])),[0,13,26,39],.62)]
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,50+14*f_,roll=.05*math.sin(t*.7)-.03+.5*f_),holes=[(bhole(HA,2.75,(.10,-.17,1),spin=t*1.5+4,glow=1.05,wheel=(6.8,11),angle=t*.12,wtex=WT,wlight=.85,turn=.6,seed=2),14 if f_<.55 else 30,1,2)],focus=9.6,aperture=.0012,lights=[light((0,9,6.5),2.2,(1,.60,.24),330,shadow=False),light((-5,5,5),1,(1,.50,.18),120),light((5,5,5),1,(1,.50,.18),120),light((1.5,-4.5,5.5),.6,(1,.82,.62),64),light((-4,-4,2.5),.8,BLUE,26)],env=venv((0,1,.25),.7),parts=dust(t,260,[4,5,3],[0,1,2]),exposure=1.1,bloom=.6,vignette=.45)
# ---- B: the fair coin (4.4 to 9.6)
def cang(t): return 2*PI*3*float(eo((t-6.12)/.80,2.2))+3*PI*float(eo((t-7.98)/.42,2.0))+.10*math.sin(t*1.7)
def shotB(t):
    s=t-4.4; up=1.5*math.sin(PI*float(np.clip((t-6.12)/.80,0,1)))*.75+.55*math.sin(PI*float(np.clip((t-7.98)/.42,0,1))); a=cang(t); R=(rot('x',np.array(a))@RX@rot('z',np.array(PI*float(eo((t-7.98)/.42,2)))))[None]; en=float(eo((t-4.4)/.7)); z=.15+up-2.6*(1-en)
    n=26; g=np.random.default_rng(8); q=g.uniform(-1,1,(n,3))*[3.4,4.5,4.0]+[0,6.5,.2]; e=g.uniform(-3,3,(n,3)); fl=coins(q,eul(*(e+e*s*.25).T),.30)
    win=float(eo((t-7.45)/.45,3))*(t>7.45)*(t<8.1); los=float(ei((t-8.76)/.5,2))*(t>8.76); ex=[coins([[1.35-.0*win,-.6,-1.0+0*win]],(RX@rot('y',np.array(t*5)))[None],.26*win)] if win>0 else []; ex+=[coins([[1.35+2.5*los,-.6+4*los,-1.0+1.5*los]],(RX@rot('y',np.array(t*5)))[None],.26*(1-los))] if t>8.24 and los<1 else []
    cp=V3(.7-.22*s,-5.6+.10*s,.75); return dict(prims=np.concatenate([coins([[0,0,z]],R,1.08,.17),fl]+ex),cam=cam(cp,(0,0,.05),46,roll=.05-.02*s),holes=[(bhole((13,58,17),3.6,(.35,-.3,1),spin=t*1.5,glow=1,wheel=(7,11),turn=2.2,sky=1.35,seed=7),12,1,1)],focus=5.6,aperture=.010,lights=[light((-2.8,-4.2,4),.5,(1,.86,.64),105),light((3.6,-2.4,1.5),.6,GOLDL,58),light((4,6,5),1,(1,.6,.25),170),light((-4,2,-2),1,BLUE,70)],env=env((.05,.045,.06),(.03,.025,.03),[((.10,-1,.30),30,(2.3,1.65,1.0),.45),((-.9,-.7,.2),20,(.5,.8,2.2),.2),((.5,1,.5),24,(6,3.4,1.3),.3)],0),parts=dust(t,260,[3,4,3],[0,0,0]),exposure=1.12,bloom=.6,vignette=.5)
# ---- C: one hundred against a billion (9.6 to 13.2)
gc_=np.random.default_rng(12); TX_=[];
for r in range(17):
    for c in range(-9,10):
        x=c*1.75+gc_.uniform(-.4,.4)+(r%2)*.85; y=5.5+r*2.7+gc_.uniform(-.5,.5); h=(2.2+r*.95+abs(c)*.55)*gc_.uniform(.45,1.35)
        if r<3 and abs(x)<1.2: h*=.4
        TX_.append((x,y,h,gc_.uniform(.42,.62)))
TX_=np.array(TX_)
_tw=[]
for (x,y,h,r) in TX_:   # each tower: rolls of coins, slightly off-centre, so it reads as stacked money
    n=int(np.ceil((h+13)/.62)); z=h-.31-np.arange(n)*.62; g=np.random.default_rng(int(abs(x)*97+y*31)); a=solid(2,np.stack([x+g.normal(0,.022,n),y+g.normal(0,.022,n),z],1),(r,r,.292),color=GOLD,rough=.24,metal=1); b=solid(2,np.stack([np.full(n,x),np.full(n,y),z-.31],1),(r*.95,r*.95,.03),color=(.35,.16,.04),rough=.5,metal=1); _tw+=[a,b]
TW=np.concatenate(_tw); TWI=np.repeat(np.arange(len(TX_)),[2*int(np.ceil((h+13)/.62)) for h in TX_[:,2]]); TWD=11.34+TX_[:,1]*.016+np.random.default_rng(3).uniform(0,.14,len(TX_))
def shotC(t):
    s=t-9.6; q=ease(t,11.15,12.75); a=TW.copy(); a[:,3]-=(60*(1-eo((t-TWD)/.80,3)))[TWI]; a=a[a[:,3]>-13]; k=np.arange(100); drop=np.clip((t-9.62-(k%10)*.035-(k//10)*.03)/.3,0,1); p=np.stack([-.92+(k//10%5)*.46+.01*np.sin(k*5.),-.18+(k//50)*.46,.03+(k%10)*.052+1.6*(1-eo(drop,2))],1); you=coins(p,rot('z',k*1.7),.20,.5); you[:,15]=.024
    cp=lerp(V3(.95-.25*s,-3.5+.2*s,1.45),V3(-.3,-8.6,3.6),q); tg=lerp(V3(0,.05,.18),V3(0,10,6.4),q); return dict(prims=np.concatenate([you,table(.05,1.5),a]),cam=cam(cp,tg,lerp(44,60,q),roll=.03),holes=[(bhole((0,110,38),7.0,(.2,-.35,1),spin=t*1.5,glow=1.1,wheel=(7,11),turn=4.1,sky=1.2,seed=4),60,1,1)],focus=lerp(3.6,9,q),aperture=lerp(.012,.0015,q),lights=[light((-3,-4,5),.5,(1,.85,.62),58),light((0,34,30),6,(1,.62,.26),4200*q+30,shadow=False),light((-16,-6,16),2,(1,.75,.45),900*q+.1),light((14,2,10),1.5,BLUE,420*q+22)],env=venv((0,1,.55),1.1,1.0),fog=(.010,(.02,.012,.03),(.05,.022,.012)),parts=dust(t,320,[6,8,5],[0,2,3]),exposure=1.1,bloom=.6,vignette=.5)
# ---- D: up, down, up again, and zero (13.2 to 19.2)
SEQ=[1,1,-1,1,1,1,-1,1, -1,-1,1,-1,-1,-1,-1, 1,1,-1,1,1,1, -1,-1,-1,1,-1,-1,-1,-1,-1,-1,-1,-1]; M=np.concatenate([[7],7+np.cumsum(SEQ)]); assert M[-1]==0 and M[1:-1].min()>0,M
NS_=len(SEQ); T0=13.46; T1=16.95; ST_=(T1-T0)/NS_; TH_=-PI/2-3.3+np.arange(NS_+1)*3.3/NS_; TR=3.35+M*.50; TZ=.30+M*.085
def money(t): return int(round(100*M[int(np.clip((t-T0)/ST_+.15,0,NS_))]/7))
def ring(a,r,z): return np.stack([np.cos(a)*r,np.sin(a)*r,z],-1)
def shotD(t):   # tiles circle the hole; how far out you stand is how much money you have
    s=float(np.clip((t-T0)/ST_,0,NS_)); i_=min(int(s),NS_-1); f_=float(smooth(.15,.95,s-i_)); a_=lerp(TH_[i_],TH_[i_+1],f_); r_=lerp(TR[i_],TR[i_+1],f_); z=lerp(TZ[i_],TZ[i_+1],f_)+.30*math.sin(PI*f_)*(s<NS_); fall=float(np.clip((t-17.02)/1.55,0,1)); k=np.arange(NS_+1); seen=eo((t-(T0+(k-6)*ST_))/.3); dead=np.clip((t-(T0+(k+3.0)*ST_))/1.2,0,1)**2
    col=np.where((np.append(0,SEQ)>0)[:,None],np.array([[.10,.95,.35]]),np.array([[1,.10,.07]])); col[0]=(1,.7,.25); nr=np.exp(-(k-s)**2/3.); E=eul(dead*1.5*np.sin(k),dead*2*np.cos(k*2),TH_); Pt=ring(TH_,TR,TZ-4*dead-1.2*(1-seen)); til=solid(0,Pt-[0,0,.05],(.29,.24,.05),E,(.05,.045,.05),.25,coat=1); t2=solid(0,Pt+[0,0,.004],(.25,.20,.006),E,(1,1,1),.5,emis=1); t2[:,27:30]=col; t2[:,32]=(.6+2.4*nr)*seen; m=(seen>.02)&(dead<.98); o=[til[m],t2[m]]
    P0=ring(np.array(TH_[-1]),TR[-1],TZ[-1]); swirl=lambda u: ring(np.array(TH_[-1]+1.5*u**1.5),TR[-1]*(1-u)+.0,TZ[-1]*(1-u)+1.0*math.sin(PI*min(1,u*1.0))*.7)
    pw=ring(np.array(a_),r_,z)
    if fall<=0: o.append(pawns(pw[0],pw[1],pw[2],1.75)); foc=pw
    else:
        u=.80*ei(fall,1.6); pos=swirl(u); d=swirl(min(1,u+.03))-pos; d/=np.linalg.norm(d)+1e-9; mix=min(1,fall*4); d=lerp(V3(0,0,1),d,mix); d/=np.linalg.norm(d); e1=np.cross(V3(.02,1,0),d); e1/=np.linalg.norm(e1); R_=np.stack([e1,np.cross(d,e1),d],1); st=1+4.6*ei(fall,1.8); th=1/(1+1.4*ei(fall,1.8)); kz=float(1-smooth(.86,1,fall)); b=pawns(0,0,0,1.75); b[:,1:4]*=np.array([th,th,st])*kz; b[:,13:16]*=np.array([th,th,st])*kz; o.append(shift(turn(b,R_),pos)); foc=pos
    q=ease(t,16.7,18.2); q0=ease(t,13.2,14.2); ca=a_-.10-.08*q; cp=lerp(V3(math.cos(ca)*(r_+5.0),math.sin(ca)*(r_+5.0),z+2.7),V3(math.cos(ca)*8.6,math.sin(ca)*8.6,3.4),q)+V3(0,0,1.6)*(1-q0); tg=lerp(V3(math.cos(a_)*r_*.45,math.sin(a_)*r_*.45,.75),V3(0,0,.25),q); near=cp-tg
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,lerp(52,47,q),roll=.05*math.sin(t*1.1)+.05),holes=[(bhole((0,0,0),1.0,(0,0,1),(2.2,5.6),spin=t*1.6,glow=1.0,wheel=(7,11),turn=5.2,sky=1.15,seed=9),1e5,1,2)],focus=float(np.linalg.norm(foc-cp)),aperture=.003,lights=[light(tuple(pw*1.25+V3(0,0,5)),.5,(1,.86,.66),80),light((0,0,3.2),1.4,(1,.58,.22),60,shadow=False),light(tuple(cp+V3(0,0,2)),.8,(1,.9,.8),46)],env=venv(tuple(-near),.9,1.1),exposure=1.1,bloom=.62,vignette=.5)
# ---- E: 99.99999% (19.2 to 24.7)
ge=np.random.default_rng(15); NP_=1500; EU=ge.uniform(0,1,NP_); EA=ge.uniform(0,2*PI,NP_); EZ=ge.normal(0,.16,NP_); ET=ge.uniform(-.9,.9,(NP_,2)); PCT=[21.17,21.45,21.77,22.07,22.32,22.57,22.82,23.07,23.32]
def shotE(t):
    s=t-19.2; u=(EU+s*.075*(1+.6*sm(20.6,22,t)))%1; r=lerp(17.5,2.0,u**.85); a=EA+26/np.sqrt(r)*.32+s*3.0/r**1.25*2.2; k=np.clip(u*10,0,1)*np.clip((1-u)*9,0,1); x=np.cos(a)*r; y=np.sin(a)*r; el=lerp(.30,.60,ease(t,19.2,21.6)); D_=lerp(17.5,21.5,ease(t,19.2,21.6)); az=-.35+.10*s; cp=V3(math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))*D_; fw=-cp/np.linalg.norm(cp); up_=np.cross(np.cross(fw,(0,0,1)),fw)
    P_=np.stack([x,y,EZ*(.4+r*.07)],1); dep=P_@fw; rp=np.linalg.norm(P_-dep[:,None]*fw,axis=1); ok=(k>.02)&~((dep>-.2)&(rp<4.0))&~((dep<=-.2)&(rp<2.3)); P_=P_[ok]; e=ET[ok]*(1+t*.6); st=1+2.2*np.clip((4.5-r[ok])/2.4,0,1); sc=1.15*k[ok]; R=eul(e[:,0],e[:,1],0*e[:,0]); n=len(P_); o=[]
    for zc,rx,rz in((.105,.052,.105),(.245,.047,.047),(.012,.066,.012)): g=solid(1,P_+(R@np.array([0,0,zc-.12]))*(sc*st)[:,None],0,R,GOLD,.22,1); g[:,13]=g[:,14]=rx*sc/np.sqrt(st); g[:,15]=rz*sc*st; o.append(g)
    tg=V3(0,0,0)+up_/np.linalg.norm(up_)*3.1*ease(t,20.4,21.3); d_=7.0; H_=[]
    def dg(ch,x,y,size,t0): v=float(eo((t-t0+.03)/.22)); p,R=hud(cp,tg,x,y,d_-1.6*(1-v)); H_.append(digits(ch,[p],(R@rot('y',np.array(.9*(1-v))))[None],size*max(v,.01),.20,GOLD,.15,.12)) if v>0 else None
    for q,(ch,x_,y_,sz) in enumerate((('9',-.62,2.22,1.12),('9',.32,2.22,1.12))): dg(ch,x_,y_,sz,PCT[q])
    v=float(eo((t-PCT[2]+.03)/.2)); p,R=hud(cp,tg,.98,1.62,d_); H_.append(solid(1,[p],(.12*v,)*3,color=GOLD,rough=.15,metal=1,emis=.12)) if v>0 else None
    for q in range(5): dg('9',-1.46+.575*q,1.08,.68,PCT[3+q])
    lt=[light(tuple(cp*1.12+V3(-4,0,6)),1.2,(1,.9,.72),250),light((0,0,3.5),1.6,(1,.62,.26),70,shadow=False),light(tuple(cp*.6+V3(6,0,3)),1,BLUE,60)]
    return dict(prims=np.concatenate(o+H_),cam=cam(cp,tg,50,roll=.10-.02*s),holes=[(bhole((0,0,0),1.0,(0,0,1),(2.2,5.4),spin=t*1.6,glow=1.1,wheel=(7,11),turn=1.3,sky=1.1,seed=12),1e5,1,2)],focus=lerp(17,7,sm(20.6,21.3,t)),aperture=.0012,lights=lt,env=venv(tuple(-cp),1.0,1.1),exposure=1.1,bloom=.6,vignette=.5)
# ---- F: two green zeros (24.7 to 29.5)
A0=-PI/2-PI/38
def wang(t):   # turns, then settles with the green zero nearest the camera
    a,b,w=26.6,28.5,1.5
    if t>=b: return A0+.05*(t-b)
    if t>=a: u=b-t; return A0-w*u*u/(2*(b-a))
    return A0-w*(b-a)/2-w*(a-t)
def shotF(t):
    s=t-24.7; q=ease(t,24.75,26.9); p=ei((t-28.75)/.85,2.2); cp=lerp(lerp(V3(3.2,-11.6,1.0),V3(0,-24.5,8.6),q),V3(0,-3.6,1.2),p); tg=lerp(lerp(V3(-3.0,-5.5,.2),V3(0,-.8,-.2),q),V3(0,0,0),p); g=sm(27.95,28.25,t)*(.75+.25*math.sin(t*14)); br=9.6-2.0*sm(27.6,28.4,t)*0
    return dict(prims=solid(1,[[0,0,-900]],(1,1,1)),cam=cam(cp,tg,lerp(62,48,q)+16*p,roll=lerp(.22,.07,q)),holes=[(bhole((0,0,0),1.0,(0,0,1),(2.25,5.6),spin=t*1.6,glow=1.0,wheel=(6.3,11.2),angle=wang(t),wtex=WT,wlight=lerp(1.05,1.5,q),ball=9.9,balla=2.2-(t-24.7)*2.35,green=g,turn=.2+.02*s,sky=1.05,seed=2,doppler=.45),1e6,1,3)],lights=[light((0,0,30),1,(1,1,1),1)],env=VOID,exposure=1.08,bloom=.58,vignette=.5)
# ---- G: one in two, one in thirty seven thousand (29.5 to 37.0)
COL_,ROW_=185,200; assert COL_*ROW_==37000
gx,gy=np.meshgrid(np.arange(COL_)-92,np.arange(ROW_)); gx=gx.ravel(); gy=gy.ravel()-17; SP=.74; FX=gx*SP+(gy%2)*SP/2; FY=gy*SP; hero=(gx==0)&(gy==0); mate=(gx==1)&(gy==0); rest=~hero&~mate; hx=float(FX[hero][0]); near_=(np.hypot(FX,FY+8)<20)
def gpawn(x,y,sc,color,rough=.4,parts=3): x=np.atleast_1d(x).astype(float); y=np.atleast_1d(y).astype(float); z=0*x; P_=[solid(1,np.stack([x,y,z+.105*sc],1),(.052*sc,.052*sc,.105*sc),color=color,rough=rough,metal=1),solid(1,np.stack([x,y,z+.245*sc],1),(.047*sc,)*3,color=color,rough=rough,metal=1),solid(2,np.stack([x,y,z+.012*sc],1),(.066*sc,.066*sc,.012*sc),color=color,rough=rough,metal=1)]; return np.concatenate(P_[:parts])
GREY=(.20,.20,.23); FN_=gpawn(FX[near_&rest],FY[near_&rest],2.0,GREY); FF_=gpawn(FX[~near_&rest],FY[~near_&rest],2.0,GREY,.4,2); MATE=gpawn(FX[mate],FY[mate],2.0,GREY); FALL=np.concatenate([FN_,FF_]); FD=np.hypot(FALL[:,1]-hx,FALL[:,2])
def shotG(t):
    s=t-29.5; q=ease(t,33.95,36.2); q1=ease(t,32.55,33.35); show=t>34.0; n2=int(np.clip((t-30.65)/(32.2-30.65),0,1)*50); fl=float(ei((t-32.25)/.55,2)); k=np.arange(50); g=np.random.default_rng(5); e=g.uniform(-1,1,(50,3)); 
    P1=np.stack([hx-.42+0*k,0*k-.30,.009+k*.0125],1); P2=np.stack([hx-.42+.62*0+0*k,0*k-.30,.009+(50+k)*.0125],1); st=coins(P1,rot('z',k*1.7),.13,.5); st[:,15]=.0058; tw=coins(P2+np.concatenate([e[:,:2]*2.2*fl,np.zeros((50,1))],1)+np.stack([0*k,0*k-1.0*fl,1.1*fl-3.6*fl*fl+0*k],1),eul(e[:,0]*7*fl,e[:,1]*7*fl,k*1.7),.13,.5); tw[:,15]=.0058; tw=tw[:n2] if fl<1 else tw[:0]
    gone=ease(t,33.2,33.8); st[:,3]-=2.0*gone; hr=pawns(hx,0,0,2.0+.5*q); hr[:,32]=1.4*q; o=[hr,st[st[:,3]>-.1],tw]
    if t>32.4: m=MATE.copy(); m[:,3]+=3.0*(1-float(eo((t-32.75)/.45,3)))*1; o.append(m)
    if show: a=FALL.copy(); a[:,3]-=.75*(1-eo((t-34.0-FD*.011)/.30,3)); o.append(a[a[:,3]>-.45])
    cp=lerp(lerp(V3(hx+.75-.10*s,-2.55,.92),V3(hx+.34,-3.1,.95),q1),V3(hx+1.0,-20.5,8.4),q); tg=lerp(lerp(V3(hx-.16,-.05,.52),V3(hx+.36,0,.36),q1),V3(hx,12,.35),q); lit=sm(33.8,35.0,t)
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,lerp(42,58,q),roll=.03*math.sin(s)),holes=[(bhole((0,260,35),11.5,(.13,-.42,1),(2.2,6.0),spin=t*1.5,glow=1.1,wheel=(6.8,10.5),angle=t*.1,wtex=WT,wlight=.7,turn=2.9,sky=1.15,seed=5),150,1,1)],focus=lerp(2.7,22,q),aperture=lerp(.011,.0010,q),lights=[light((hx-1.6,-3.0,3.6),.35,(1,.84,.60),46*(1-.5*q)),light((hx,-.6,8),.35,(1,.80,.45),lerp(60,1500,q),(hx,0,0),3.4,1.8,1),light((0,90,60),10,(1,.60,.26),26000*lit+.1,shadow=False),light((-30,-14,26),3,BLUE,800*lit+.1),light((3,2,3),.6,BLUE,14)],env=venv((0,1,.35),.5,.9),floor=gloss((.010,.009,.012),.10,0,.2),beam=.030*q+.0003,beam_far=32,fog=(.011*lit,(.016,.010,.030),(.030,.016,.012)),parts=dust(t,260,[5,6,3],[hx,1,2.4],1-.7*q),exposure=1.1,bloom=.6,vignette=.5)
# ---- H: Tuesday (37.0 to the end)
DK=41.72
def cal(t):
    k=float(eo((t-40.86)/.30,3)); a=solid(0,[[0,0,.42]],(.40,.40,.012),RX[None],(1,1,1),.8); a[:,17]=TUE; a[:,18]=a[:,19]=0; a[:,20]=a[:,21]=1; o=[box([[0,.03,.42]],(.43,.02,.43),(.10,.03,.02),.3,coat=1)]
    for q in(-.24,.24): o.append(solid(2,[[q,-.01,.86]],(.045,.045,.014),rot('y',np.array(PI/2))[None],GOLD,.2,1))
    u=float(np.clip((t-40.74)/.34,0,1))   # the old blank page flips away
    c=solid(0,[[0,-.02,.42]],(.40,.40,.004),RX[None],(.93,.89,.80),.8); r=solid(0,[[0,-.026,.70]],(.40,.12,.004),RX[None],(.70,.09,.08),.7); pg=turn(np.concatenate([c,r]),rot('x',np.array(-3.0*float(eio(u)))),(0,-.02,.83)); 
    return np.concatenate([a]+o+([pg] if u<1 else [])),k
def shotI(t):
    s=t-37.0; dark=t>DK; k=0. if dark else 1.; gro=float(ei((t-41.30)/.42,2.6)); rs=lerp(.135,3.6,gro); kk=k*(1-sm(.25,.8,gro)); q=ease(t,37.0,39.4); q2=ease(t,40.2,41.0); cp=lerp(lerp(V3(1.0,-3.0,1.75),V3(.15,-5.0,2.15),q),V3(.10,-4.9,1.75),q2); tg=lerp(lerp(V3(0,.7,.95),V3(0,1.3,1.62),q),V3(.10,1.2,.98),q2)
    if dark: cp=V3(0,-5.1,1.65); tg=V3(0,1.2,1.62)
    hc=V3(0,.45,.86+.03*math.sin(t*2)); o=[ace_at(t,0,2.15,0,1,narrow=.30+.5*sm(40.3,40.9,t) if not dark else .8,glow=.95 if not dark else 1.15,look=.02*math.sin(t*1.2))]; dc=float(np.dot(hc-cp,(tg-cp)/np.linalg.norm(tg-cp)))
    if not dark:
        c,_=cal(t); c=turn(scale(c,.80),rot('z',np.array(-.22))); dz=2.6*(1-float(eo((t-39.86)/.36,2.4)))+.05*math.sin(PI*float(np.clip((t-40.22)/.16,0,1))); o+=[shift(q_,(0,0,dz)) for q_ in [shift(c,(.62,-.80,.46)),solid(2,[[.62,-.80,.22]],(.30,.22,.22),color=(.10,.03,.02),rough=.3,coat=1),solid(2,[[.62,-.80,.445]],(.31,.23,.014),color=GOLD,rough=.2,metal=1)]] if t>39.86 else []
        for x,y,n,c_ in((-1.42,.10,9,0),(-1.70,.38,13,2),(-1.20,-.18,5,3),(-1.82,-.02,6,1)): o.append(chips(np.stack([np.full(n,x)+.012*np.sin(np.arange(n)*2.7),np.full(n,y)+.012*np.cos(np.arange(n)*3.1),.026+np.arange(n)*.050],1),[CC[c_]]*n,rot('z',np.arange(n)*1.3),.145,.024))
        n=70; g=np.random.default_rng(6); u=(g.uniform(0,1,n)+s*.16)%1; a=g.uniform(0,2*PI,n)+s*1.2+u*7; r=lerp(1.75,.40,u); z=hc[2]+g.normal(0,.12,n)*(1-u); m=~((np.sin(a)>.1)&(r<.75)); f_=np.clip(u*8,0,1)*np.clip((1-u)*6,0,1); p=np.stack([hc[0]+np.cos(a)*r,hc[1]+np.sin(a)*r*.9,z],1); e=g.uniform(-3,3,(n,3)); h=coins(p[m],eul(*(e+e*s).T)[m],.055); h[:,13:16]*=f_[m][:,None]; o.append(h)
    H_=[(bhole(hc,rs,(0,-.10,1),(2.2,5.0),spin=t*1.8,glow=1.0*k,wheel=(5.4,8.6),angle=t*.5,wtex=WT,wlight=.95*k,ball=7.6,balla=-t*2.6,sky=0,doppler=.45),dc-.05 if gro<=0 else .1,1,3)] if not dark else []
    return dict(prims=np.concatenate(o),holes=H_,cam=cam(cp,tg,lerp(44,46,q)),lights=[light((0,-.6,6.4),.4,GOLDL,170*kk+.01,(0,1.6,.8),30,20,1),light((0,.2,1.5),.5,(1,.55,.20),7.5*kk+.01,shadow=False),light((-3.2,4.6,4.2) if dark else (-4,-1.5,4),.6,BLUE,30*kk+1.2,(0,2.1,2.2),40,25),light((2.2,-3.2,3.6),.4,(1,.86,.66),46*kk*sm(40.7,40.95,t)+12*kk+.01,(.62,-.8,.65),16,9),light((3.4,3.8,3.2),.6,(1,.30,.12),70*kk+.01)],env=env((.014*k,.012*k,.022*k),(.010*k,.005*k,.005*k),[((0,-.8,.6),24,(2.0*k,1.4*k,.85*k),.12),((-1,.5,.4),18,(.4*k,.6*k,1.6*k),.1),((.9,.5,.3),20,(1.3*k,.4*k,.2*k),.2)],.15),floor=felt(fade=6.5),beam=.0007,beam_far=13,parts=dust(t,320,[2.8,2.6,2.6],[0,.6,2.2],kk,size=.006),focus=5.6 if dark else float(dc),aperture=.012 if dark else .005,exposure=1.1,bloom=.6)
TOTAL=45.0
SHOTS=[(0,4.4,shotA),(4.4,9.6,shotB),(9.6,13.2,shotC),(13.2,19.2,shotD),(19.2,24.7,shotE),(24.7,29.5,shotF),(29.5,37.0,shotG),(37.0,TOTAL,shotI)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotI
CP=Caps(HERE_Q+'/timing.json','black hole falling fair heads tails $100 billion up down zero never broke 99.99999% two green zeros doubling 1 2 37,000 ruin tuesday',{'$100.':3,'99.99999%':9,'37,000.':3}); GRN=(70,235,130); RD=(255,84,66)
def overlay(c,t):
    if t<DK+.02: shade(c,0,320,.38); shade(c,1920,1180,.60); text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(235,215,175),.75)
    CP.draw(c,t,col=dict(green=GRN,zeros=GRN,two=GRN,tails=RD,down=RD,heads=GRN,up=GRN))
    B=lambda z: fnt('Inter-Black',z); CO=(235,225,205); M_=lambda z: fnt('Mono-Bold',z)
    a=fade(t,7.45,8.15,.08,.1); 
    if a>0: text(c,'+$1',540,330,B(150),GRN,a,glow=.6)
    a=fade(t,8.76,9.58,.08,.08)
    if a>0: text(c,'-$1',540,330,B(150),RD,a,glow=.6)
    a=fade(t,10.2,11.3,.1,.15)
    if a>0: text(c,'YOU: $100',540,270,B(84),WH,a)
    a=fade(t,12.1,13.18,.1,.08)
    if a>0: text(c,'THE CASINO',540,226,M_(44),CO,a); text(c,'$1,000,000,000',540,322,B(100),GO,a,glow=.6)
    a=fade(t,13.3,17.6,.15,.3)
    if a>0: m=money(t); text(c,'YOUR MONEY, SPED UP',540,214,M_(38),CO,a); text(c,f'${m}',540,330,B(128),RD if m==0 else WH,a,glow=.5 if m==0 else 0)
    a=fade(t,23.32,24.68,.1,.08)
    if a>0: text(c,'%',952,706,fnt('Playfair-Black',170),GO,a,glow=.6)
    a=fade(t,19.9,21.1,.15,.1)
    if a>0: text(c,'UNTIL ONE SIDE IS BROKE',540,236,M_(44),CO,a)
    a=fade(t,30.2,32.5,.15,.1)
    if a>0: text(c,'$100 TO $200',540,270,B(84),WH,a)
    a=fade(t,33.35,34.0,.08,.08)
    if a>0: text(c,'FAIR COIN',540,226,M_(44),CO,a); text(c,'HALF MAKE IT',540,322,B(96),WH,a)
    a=fade(t,35.2,36.98,.15,.08)
    if a>0: text(c,'37,000 PLAYERS',540,280,B(88),WH,a); text(c,'ABOUT ONE MAKES IT',540,350,M_(44),GO,a)
    a=fade(t,42.3,99,.5)
    if a>0: text(c,'THE RIGGED GAME',540,1010+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1082,M_(38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1150,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((4.4,.35,10),(9.6,.25,12),(13.2,.2,12),(19.2,.3,9),(24.7,.3,10),(29.5,.35,9),(37.0,.25,9))))
def flashcol(t): return (205,232,255)
