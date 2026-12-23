"""070: the deck that never existed. All scenes; build(t) returns the 3D state at time t (seconds)."""
from eng import *
rng=np.random.default_rng(52); ORDER=rng.permutation(52); PI=math.pi; K=np.arange(52)
GOLDL=(1,.72,.42); BLUE=(.35,.52,1)
BOX=[((.9,-.5,.75),24,(3.2,2.3,1.35),.08),((-1,-.45,.25),16,(.45,.7,1.8),.08),((0,-1,.15),20,(1.1,.8,.5),.15)]
def eul(rx,ry,rz): return rot('z',rz)@rot('y',ry)@rot('x',rx)
def lerp(a,b,u): return a+(b-a)*u
def stack(k,x=0,y=0,base=.004): return np.stack([np.full(len(k),x)+.008*np.sin(k*7.),np.full(len(k),y)+.006*np.cos(k*5.),base+k*.0038],1)
# ---------------- A: frozen burst, then the deck assembles (0 to 5.95)
a_dir=rng.normal(size=(52,3)); a_dir/=np.linalg.norm(a_dir,axis=1)[:,None]; a_r=rng.uniform(1.0,2.9,52); a_e=rng.uniform(-PI,PI,(52,3)); a_e[:,0]=rng.uniform(-1.1,1.1,52)+PI/2*np.sign(rng.uniform(-.25,1,52)); a_e[:,1]=rng.uniform(-.7,.7,52)
def shotA(t):
    slow=t*.16; u=eio((t-3.35-K*.022)/1.05); ph=np.arctan2(a_dir[:,1],a_dir[:,0])+slow*.5+u*5.2; r=a_r*(1+.05*t)*np.hypot(a_dir[:,0],a_dir[:,1])*(1-u); z=2.35+a_dir[:,2]*a_r*.95*(1+.03*t)
    st=stack(K); pos=np.stack([np.cos(ph)*r+st[:,0]*u,np.sin(ph)*r+st[:,1]*u,lerp(z,st[:,2],u**1.6)],1)
    R=eul(lerp(a_e[:,0]+slow*.8,PI,u),lerp(a_e[:,1]+slow*.5,0,u),lerp(a_e[:,2]*.35+slow*.6,.0,u)+u*(1-u)*8)
    q=eio((t-3.1)/2.2); an=-PI/2-1.0+t*.33+q*.25; d=lerp(4.3-.22*t,3.1,q); h=lerp(2.1+.12*t,1.5,q); tg=(0,0,lerp(2.35,.25,q))
    hero=dict(prims=cards(pos,R,ORDER),cam=cam((math.cos(an)*d,math.sin(an)*d,h),tg,52,roll=.12*math.cos(t*.7)),focus=lerp(3.1,3.2,q),aperture=.022)
    hero.update(lights=[light((1.6,.6,7.2),.35,GOLDL,95,(0,0,1.2),25,17,1),light((-4,-3,3),.8,BLUE,16),light((3,-4,2),.6,(1,.8,.6),9)],env=env(boxes=BOX,bg=.25),floor=felt(fade=9),beam=.0036,beam_far=14,exposure=1.05,bloom=.5); return hero
# ---------------- B: waterfall shuffle, then a perfect circle fan seen from above (5.95 to 12.15)
def shotB(t):
    u=np.clip((t-6.2-(51-K)*.034)/.62,0,1); e=eio(u)*.35+u*.65; j=51-K
    a=stack(K,-.78); b=stack(j,.78); p1=lerp(a,b,e[:,None]); p1[:,2]+=np.sin(PI*e)*(1.55+.25*np.sin(K*1.7)); p1[:,1]+=np.sin(PI*e)*.22*np.sin(K*2.3)
    ry1=PI-PI*e+np.sin(PI*e)*.25*np.sin(K*3.1)
    w=eio((t-8.02-j*.019)/.85); phi=2*PI*j/52+w*0+(t-8.5)*.22*w; rr=1.02+.05*np.sin((t-9)*1.2); ring=np.stack([np.cos(phi)*rr,np.sin(phi)*rr,.05+0*K],1); pos=lerp(p1,ring,w[:,None]); pos[:,2]+=np.sin(PI*w)*.9
    R=rot('z',lerp(0*K+0.,phi-PI/2,w))@rot('y',lerp(ry1,-.085,w)+np.sin(PI*w)*1.2)@rot('x',np.sin(PI*e)*1.15*(1-w))
    q=eio((t-8.0)/1.7); dive=ei((t-11.35)/.8,3); an=-PI/2+(t-6)*.05+q*.5
    hz=lerp(1.15,6.2,q)*(1-dive)+.12*dive; d=lerp(4.7-.18*(t-6),.02,q); cm=cam((math.cos(an)*d,math.sin(an)*d,hz),(0,0,lerp(.75,0,q)),lerp(46,40,q),up=(0,0,1) if q<.6 else (-math.cos(an),-math.sin(an),.0001))
    if q>=.02: # continuous up vector during the rise
        up=np.array([-math.cos(an)*q*2,-math.sin(an)*q*2,1.0*(1-q)+1e-4]); cm=cam((math.cos(an)*d,math.sin(an)*d,hz),(0,0,lerp(.75,0,q)),lerp(46,40,q),up=up)
    return dict(prims=cards(pos,R,ORDER),cam=cm,focus=max(.3,lerp(d,hz,q)),aperture=.02*(1-q)+.004,lights=[light((-1.2,1.0,7),.35,GOLDL,lerp(95,46,q),(0,0,.3),25,18,1),light((4,-3,3.4),.8,BLUE,15),light((-3,-4,2.4),.7,(1,.8,.6),12)],env=env(boxes=BOX,bg=.25),floor=felt(fade=7),beam=.003*(1-q)+.0004,beam_far=14,exposure=1.05*(1-.0*dive))
# ---------------- C: the tower of 68 gold digits (12.15 to 18.4)
NUM=str(math.factorial(52)); D=np.arange(68); PER=12; TR=2.0; PITCH=1.42; TOP=68/PER*PITCH+.5
dphi=-PI/2+D*2*PI/PER; dz=TOP-D/PER*PITCH
def shotC(t):
    s=t-12.15; show=np.where(D<4,-1,(D-3)*.062); u=np.clip((s-show)/.38,0,1); sc=.92*(eo(u,3)*1.0+.16*np.sin(PI*u)); r=TR+(1-eo(u,4))*2.6; twist=0.05*s
    ph=dphi+twist; pos=np.stack([np.cos(ph)*r,np.sin(ph)*r,dz+(1-eo(u))*.5],1); R=rot('z',ph+PI/2)@rot('x',np.full(68,PI/2)); m=u>.01
    pr=digits(NUM,pos,R,np.maximum(sc,.01),color=(1,.6,.19),rough=.17)[m]
    q=eio((s-2.3)/3.0); kk=min(68,max(0,s*9)); an=-PI/2+.25+min(s,2.6)*1.25+q*2.2+max(0,s-2.6)*.12; z=lerp(TOP+.1-s*.55,TOP*.5-1.6,q); d=lerp(4.5+.25*s,13.6,q); tz=lerp(TOP-.1-s*.62,TOP*.5-.55,q)
    core=solid(2,[[0,0,TOP/2]],(1.55,1.55,TOP/2+.75),color=(.012,.012,.016),rough=.25,coat=1)
    a2=an+.5; L=[light((math.cos(a2)*9,math.sin(a2)*9,TOP+4),.8,GOLDL,210,(0,0,TOP*.55),30,22,1),light((math.cos(an-1.2)*8,math.sin(an-1.2)*8,3),1,BLUE,120),light((math.cos(an+.1)*7,math.sin(an+.1)*7,TOP*.6),1,(1,.85,.65),90)]
    ca,sa=math.cos(an),math.sin(an); bx=[((ca+sa*-.9,sa+ca*.9,.7),26,(3.0,2.1,1.15),.1),((ca+sa*.9,sa-ca*.9,.15),18,(.55,.5,.8),.1),((ca,sa,-.1),20,(1.9,1.35,.75),.25)]
    n=700; g=np.random.default_rng(5); pp=g.uniform(-1,1,(n,3))*[7,7,TOP*.62]+[0,0,TOP*.5]; pp[:,2]+=.12*s; P_=np.concatenate([pp,np.full((n,1),.011),np.tile([1.6,1.0,.45],(n,1))*g.uniform(.2,1,(n,1))],1)
    return dict(prims=np.concatenate([pr,core]),cam=cam((ca*d,sa*d,z),(0,0,tz),lerp(46,52,q),roll=.05*(1-q)),lights=L,env=env((.012,.016,.03),(.006,.005,.005),bx,.5),floor=gloss(refl=.55),focus=lerp(d-TR,d-1,q),aperture=lerp(.03,.012,q),beam=.0005,beam_far=30,parts=P_,exposure=1.1,bloom=.6)
# ---------------- D/E: Earth made of atoms, burst; billions of shuffles stream out of it (18.4 to 27.45)
land=cv2.imread(HERE+'/tex/land.png',0)>127; NE=210000
gi=np.arange(NE)+.5; ez=1-2*gi/NE; er=np.sqrt(1-ez*ez); ep=(gi*2.399963229728653)%(2*PI); EV=np.stack([np.cos(ep)*er,np.sin(ep)*er,ez],1)
isl=land[np.clip(((1-(np.arcsin(ez)/PI+.5))*1024).astype(int),0,1023),(ep/(2*PI)*2048).astype(int)%2048]; jit=np.random.default_rng(8).uniform(.35,1,(NE,1)); bv=np.random.default_rng(9).normal(size=(NE,3)); bs=np.random.default_rng(10).uniform(.3,1,(NE,1))
ECOL=np.where(isl[:,None],np.array([[1.5,.86,.26]]),np.array([[.035,.10,.26]]))*jit
def stars(seed,n,r,a=1): g=np.random.default_rng(seed); v_=g.normal(size=(n,3)); v_/=np.linalg.norm(v_,axis=1)[:,None]; b=g.uniform(.05,1,(n,1))**3*a; return np.concatenate([v_*r,np.full((n,1),r*.0009),np.array([[.9,.95,1.1]])*b*1.6],1)
ST=stars(1,2600,300)
def earth(t,rad,spin,burst=0,sun=(-.55,-.75,.35),swell=1):
    c,s=math.cos(spin),math.sin(spin); Rz=np.array([[c,-s,0],[s,c,0],[0,0,1]]); v3=EV@Rz.T; tl=.40; Rt=np.array([[1,0,0],[0,math.cos(tl),-math.sin(tl)],[0,math.sin(tl),math.cos(tl)]]); v3=v3@Rt.T
    lit=np.clip(v3@(np.array(sun)/np.linalg.norm(sun))*1.1+.25,.06,1)[:,None]; pos=v3*rad; size=np.full((NE,1),rad*.0041); col=ECOL*lit*swell
    if burst>0:
        f_=burst; pos=pos+(v3*(2.2*bs)+bv*.55)*f_*rad; size=size*(1+f_*1.5); col=col*1.6/(1+f_*1.1)+np.array([.25,.12,.03])*jit*min(f_*3,1)*.5
    return np.concatenate([pos,size,col],1)
def shotD(t):
    s=t-18.4; b=max(0,t-20.02); burst=(eo(b/2.6,2)*1.55) if b>0 else 0; spin=.72+s*.16; q=eo(s/1.6)
    p=earth(t,1.0,spin,burst); d=lerp(3.4,3.05,q)-.25*s*.4; pr=solid(1,[[0,0,0]],(.985,)*3,color=(.004,.007,.014),rough=.6) if burst<=0 else prims(0)
    return dict(prims=pr,cam=cam((0.15*s,-d,.25),(0,0,0),50,roll=.12-.03*s),lights=[light((-6,-7,4),1,(1,1,1),30)],env=env((0,0,0),(0,0,0)),parts=np.concatenate([ST,p]),focus=d-1,aperture=.0 if burst<=0 else .008,minr=.95,bloom=.75,exposure=1.05,vignette=.5)
NS=1500; sg=np.random.default_rng(31); sd=sg.normal(size=(NS,3)); sd/=np.linalg.norm(sd,axis=1)[:,None]; stt=np.sort(sg.uniform(22.0,27.3,NS)); se=sg.uniform(-PI,PI,(NS,3)); sw=sg.uniform(-3,3,(NS,3)); sv=sg.uniform(.75,1.5,NS)
def shotE(t):
    s=t-21.95; spin=-.1+s*.2; age=t-stt; m=age>0; ag=age[m]; dv=sd[m]; r=.98+ag*sv[m]*(.75+.35*ag); tw=ag*.55; c,sn=np.cos(tw),np.sin(tw); pos=np.stack([(dv[:,0]*c-dv[:,1]*sn)*r,(dv[:,0]*sn+dv[:,1]*c)*r,dv[:,2]*r*.8],1)
    e=se[m]+sw[m]*ag[:,None]; pr=cards(pos,eul(e[:,0],e[:,1],e[:,2]),np.arange(NS)[m]%52,scale=np.minimum(ag*1.2,1)*.24)
    q=eio(s/5.4); d=lerp(2.9,6.6,q); pull=ei((t-26.6)/.85,3); an=-PI/2+s*.13; pr=np.concatenate([pr,solid(1,[[0,0,0]],(.985,)*3,color=(.004,.007,.014),rough=.6)])
    pulse=sum(math.exp(-((t-x)%1e9)*5) if t>=x else 0 for x in(25.47,25.76,26.17)); 
    return dict(prims=pr,cam=cam((math.cos(an)*d,math.sin(an)*d,.5+q*1.1),(0,0,0),lerp(48,54,q)+pull*70,roll=.1+s*.03),lights=[light((-7,-7,5),1.2,(1,.86,.66),190),light((6,-3,-3),1,BLUE,45)],env=env((.02,.025,.04),(.01,.01,.015),BOX,0),parts=np.concatenate([ST,earth(t,1.0,spin,swell=1+pulse*.9)]),focus=d-1.2,aperture=.012,minr=.95,bloom=.7+pulse*.4,exposure=1.05+pull*1.2,vignette=.5)
# ---------------- F: a galaxy of shuffles, then three impossible zoom-outs (27.45 to 34.6)
gg=np.random.default_rng(77); NG=190000; gr=np.abs(gg.normal(0,.42,NG))**.85+gg.exponential(.16,NG); arm=gg.integers(0,2,NG); gth=arm*PI+3.4*np.log(gr+.09)+gg.normal(0,.30,NG)/(gr+.5); gz=gg.normal(0,.035,NG)*np.exp(-gr*.5)+gg.normal(0,.10,NG)*np.exp(-gr*7)
gm=np.clip(gr/.75,0,1)[:,None]**1.2; GC=(np.array([[1.5,.72,.22]])*(1-gm)+np.array([[.20,.40,1.25]])*gm)*gg.uniform(.05,1,(NG,1))**2*.24; hot=gg.uniform(0,1,NG)>.985; GC[hot]*=5; pk=(gg.uniform(0,1,NG)>.982)&(gr>.35); GC[pk]=np.array([1.3,.22,.18])*gg.uniform(.3,1,(pk.sum(),1))
GS=np.where(hot,.0042,.0026)*gg.uniform(.6,1.3,NG)
def galaxy(spin,g=1,form=1): th=gth+spin/(gr*.8+.45)*.5; r=gr*form; return np.concatenate([np.stack([np.cos(th)*r,np.sin(th)*r,gz],1),GS[:,None],GC*g],1)
FN=170; fg=np.random.default_rng(12); fp_=fg.uniform(-1,1,(FN,3))*[2.0,2.6,.75]; fe=fg.uniform(-PI,PI,(FN,3))
ZT=[31.62,32.42,33.18]; LV=[]
for L in range(3):
    g=np.random.default_rng(200+L); n=26000; p=g.uniform(-1,1,(n,3)); p=p[np.linalg.norm(p,axis=1)>.05]; LV.append((p,g.uniform(.1,1,(len(p),1))**2.2,g.uniform(.6,1.4,(len(p),1))))
def zoomlog(t): return sum(float(eio((t-z)/.72)) for z in ZT)
def shotF(t):
    s=t-27.45; e=zoomlog(t); B=42.0; D0=2.5; q=eio(s/4.2); el=lerp(.42,.95,q); an=-PI/2+s*.11; d=(lerp(1.15,D0,eo(s/3.4))) 
    G=max(0.0,1-e*1.6); parts=[]; dist=d*B**e; o=np.array([math.cos(an)*math.cos(el),math.sin(an)*math.cos(el),math.sin(el)])
    parts.append(np.concatenate([ST[:,:3]*1.0,ST[:,3:]],1) if e<.05 else np.zeros((0,7)))
    if e<.98: parts+= [galaxy(s*.5+1),np.array([[0,0,0,.34,.42,.22,.07],[0,0,0,.13,.9,.55,.22]])]
    P_=np.concatenate(parts) if parts else np.zeros((0,7)); P_[:,:3]/=B**e; P_[:,3]/=B**e   # work in camera-sized units
    out=[P_]
    for L,(p,b,z) in enumerate(LV):
        k=B**(L+1-e); vis=float(np.clip((e-L)*2.2,0,1))
        if vis<=0 or k<.02: continue
        out.append(np.concatenate([p*k*D0*2.6,z*k*D0*.0042,np.array([[[.42,.58,1.0],[.75,.45,1.0],[.95,.97,1.0]][L]])*b*vis*1.25],1))
    P_=np.concatenate(out)
    if e>.3: P_=np.concatenate([P_,[[0,0,0,(.030-.0065*min(e,3))*(1+.2*math.sin(t*14)),2.8,1.7,.55],[0,0,0,.10-.022*min(e,3),.22,.12,.03]]])
    fl=prims(0)
    if e<.25:
        ff=fp_.copy(); ff[:,1]=((ff[:,1]+s*.10+2.6)%5.2)-2.6; ee=fe+s*.5*np.sign(fe); fl=cards(ff,eul(ee[:,0],ee[:,1],ee[:,2]),np.arange(FN)%52,scale=.10/B**e*(1-e*4)); fl[:,1:4]/=B**e
    return dict(prims=fl,cam=cam(o*d,(0,0,0),52,roll=.35-.05*s),lights=[light((0,0,.35),.3,(1,.74,.42),.8),light((-4,-4,3),1,(.6,.7,1),20)],env=env((.01,.012,.02),(.01,.01,.015),(),0),parts=P_,focus=d,aperture=.004 if e<.2 else 0,minr=.9,bloom=.75,exposure=1.15*(1+1.6*math.exp(-s*5)),vignette=.45)
# ---------------- G: Ace waits at the table (34.6 to 50)
def ace(t,narrow=0,glow=1,look=0):
    y=2.15; br=.012*math.sin(t*1.6); blk=(.012,.010,.012); hz=2.42+br; P_=[]
    P_.append(solid(1,[[0,y+.12,.55]],(1.06,.55,1.32),color=blk,rough=.7)); P_.append(solid(1,[[-.78,y+.05,1.22+br],[.78,y+.05,1.22+br]],(.40,.40,.36),color=blk,rough=.7))
    P_.append(solid(2,[[0,y,1.78+br]],(.21,.21,.22),color=(.02,.015,.013),rough=.7)); P_.append(solid(1,[[0,y,hz-.18]],(.40,.42,.50),color=(.03,.02,.016),rough=.55,coat=1))
    P_.append(solid(2,[[0,y,hz+.14]],(.80,.80,.022),color=blk,rough=.45,coat=1)); P_.append(solid(2,[[0,y,hz+.62]],(.47,.47,.47),color=blk,rough=.45,coat=1)); P_.append(solid(2,[[0,y,hz+.245]],(.482,.482,.07),color=(1,.6,.18),rough=.2,metal=1))
    P_.append(solid(1,[[0,y-.20,1.28]],(.20,.30,.46),color=(.62,.57,.5),rough=.8)); P_.append(solid(1,[[-.30,y-.30,1.22],[.30,y-.30,1.22]],(.16,.24,.52),np.stack([rot('y',np.array(.28)),rot('y',np.array(-.28))]),color=(.02,.017,.02),rough=.45,coat=1))
    P_.append(solid(1,[[-.11,y-.44,1.60+br],[.11,y-.44,1.60+br]],(.12,.05,.075),color=(.45,.015,.02),rough=.5,coat=1)); P_.append(solid(1,[[0,y-.46,1.60+br]],(.04,.05,.045),color=(.45,.015,.02),rough=.5,coat=1))
    h=.050*(1-.72*narrow); e=[[-.145+look,y-.405,hz-.13],[.145+look,y-.405,hz-.13]]; Rr=np.stack([rot('y',np.array(.30*narrow+.05)),rot('y',np.array(-.30*narrow-.05))]); P_.append(solid(1,e,(.082,.03,h),Rr,color=(1,.55,.12),emis=9*glow))
    P_.append(solid(1,[[-.95,1.05,.10],[.95,1.05,.10]],(.20,.27,.10),color=(.78,.74,.68),rough=.8)); P_.append(solid(1,[[-.98,1.5,.32],[.98,1.5,.32]],(.19,.55,.20),rot('x',np.array([.35,.35])),color=blk,rough=.7)); return np.concatenate(P_)
CC=[(.50,.02,.03),(.02,.03,.05),(.03,.16,.36),(.62,.42,.10)]; cs=[]
for (cx,cy,n,c) in((-1.75,.75,9,0),(-1.35,1.66,13,3),(-2.25,1.64,6,1),(1.75,.75,7,2),(1.35,1.68,14,0),(2.2,1.66,10,3)):
    for k in range(n): cs.append((cx+.012*math.sin(k*3.3+cx),cy+.012*math.cos(k*2.1),.055+k*.112,c))
cs=np.array(cs)
bet=np.array([[(k%4)*.0+[-.62,-.2,.25,.66][k%4]+.02*math.sin(k*5),-.55+.02*math.cos(k*3)+(k%2)*.12,.055+(k//4)*.112,k%4] for k in range(20)])
def shotG(t):
    s=t-34.6; dark=float(smooth(47.35,47.6,t))*(1); on=float(smooth(34.75,35.0,t)); fl=1-.5*math.exp(-((t-34.95)*9)**2) if t<35.4 else 1
    # tornado of cards round Ace collapses into the deck at "not even a little"
    u=eio((t-36.95-K*.012)/.62); ph=K*2.399+t*2.3+u*3; r=(1.55+.75*np.sin(K*1.9))*(1-u); z0=.45+((K*.0717+t*.10)%1)*3.6; st=stack(K,0,.35); px=np.stack([np.cos(ph)*r,.9*(1-u)+st[:,1]*u+np.sin(ph)*r*.95,lerp(z0,st[:,2],u)],1)
    R=eul(lerp(PI/2+.5*np.sin(K*2+t*2),PI,u),lerp(.6*np.sin(K*3.+t*1.5),0,u),lerp(ph+PI/2,0,u)+0)
    # five cards dealt towards us, face up, on "which card comes next"; then swept away; last: halo
    seq=[51,50,49,48,47]; 
    for n,k in enumerate(seq):
        v=float(eo((t-39.15-n*.36)/.5)); 
        if v>0:
            w=float(eio((t-41.95-n*.04)/.5)); tx=np.array([-.80+n*.40,-.42+.05*abs(n-2),.02+n*.004]); p0=px[k]; p=lerp(p0,tx+np.array([0,-.12,0]),v); p[2]+=math.sin(PI*v)*.55; p=lerp(p,p0,w); p[2]+=math.sin(PI*w)*.4; px[k]=p; R[k]=eul(0,PI-PI*v+PI*w,(n-2)*-.06*v*(1-w))
    hq=eio((t-44.45-K*.008)/.8)*(1-ei((t-46.75)/.45,2)); ha=2*PI*K/52+t*.45; hal=np.stack([np.cos(ha)*1.72,1.15+0*K,1.75+np.sin(ha)*1.72],1); px=lerp(px,hal,hq[:,None]); 
    if hq.max()>0: Rh=rot('y',-(ha-PI/2))@rot('x',np.full(52,PI/2)); Re=eul(np.full(52,PI)-hq*PI/2,0*K+0.,0*K+0.); m=hq[:,None,None]; Q=R*(1-m)+Rh*m; # orthonormalise the blend
    if hq.max()>0:
        x=Q[:,:,0]; x=x/(np.linalg.norm(x,axis=1)[:,None]+1e-6); y=Q[:,:,1]-(Q[:,:,1]*x).sum(1)[:,None]*x; y=y/(np.linalg.norm(y,axis=1)[:,None]+1e-6); R=np.stack([x,y,np.cross(x,y)],2)
    # the pot slides to Ace on "rules"
    b=bet.copy(); w=eio((t-43.35-(np.arange(20)%4)*.05)/.8); b[:,1]=lerp(b[:,1],.62,w); b[:,0]=lerp(b[:,0],b[:,0]*.9+np.sign(b[:,0])*.28,w); vis=t>42.2
    ch=[chips(cs[:,:3],[CC[int(c)] for c in cs[:,3]],rot('z',cs[:,2]*9),.30,.05)]
    if vis: b[:,1]+= -1.9*(1-eo((t-42.2)/.7)); ch.append(chips(b[:,:3],[CC[int(c)] for c in b[:,3]],rot('z',np.arange(20)*1.3),.19,.05))
    nar=float(smooth(37.1,37.35,t))*.8 if t<45 else .8; pr=np.concatenate([ace(t,nar,.35+.65*on if dark<.5 else 1.15),cards(px,R,ORDER)]+ch)
    q=eio((t-34.6)/3.6); q2=eio((t-38.5)/1.6); q3=eio((t-44.2)/2.0); d=lerp(6.4,4.75,q); pos=np.array([lerp(-1.3,.35,q),-d,lerp(1.0,1.75,q)]); tg=np.array([0,1.2,lerp(1.9,1.75,q)])
    pos=lerp(pos,np.array([.45-.1*(t-38.5),-4.15+.08*(t-38.5),2.75]),q2); tg=lerp(tg,np.array([0,.75,1.0]),q2); pos=lerp(pos,np.array([0,-5.1+.10*(t-44.2),1.65]),q3); tg=lerp(tg,np.array([0,1.2,1.62]),q3)
    shake=math.exp(-abs(t-37.75)*9)*.03+math.exp(-max(0,t-47.4)*6)*.05*(t>47.4); pos=pos+np.array([math.sin(t*91),0,math.cos(t*77)])*shake
    k=on*fl*(1-dark); L=[light((0,-.2,7.4),.4,GOLDL,150*k+.01,(0,.7,.5),27,19,1),light((-3.2,4.6,4.2),.6,BLUE,62*k+1.2,(0,2.1,2.2),40,25),light((3.2,4.6,4.2),.6,(1,.55,.25),46*k+.6,(0,2.1,2.2),40,25),light((0,-5,3),1,(1,.8,.6),13*k)]
    bx=[((0,-.8,.6),22,(1.5*k,1.1*k,.7*k),.12),((-1,.5,.4),18,(.4*k,.7*k,1.9*k),.1),((1,.5,.4),18,(1.8*k,.9*k,.4*k),.1)]
    g=np.random.default_rng(4); n=420; dp=g.uniform(-1,1,(n,3))*[2.6,2.6,2.2]+[0,.6,2.2]; dp[:,2]=(dp[:,2]+t*.05)%4.4; dp[:,0]+=.1*np.sin(t*.4+dp[:,2]*3); du=np.concatenate([dp,np.full((n,1),.007),np.tile([1.1,.75,.4],(n,1))*g.uniform(.1,.9,(n,1))*k],1)
    fd=np.linalg.norm(np.array([0,lerp(1.7,.1,q2*(1-q3)),lerp(2.2,.5,q2*(1-q3))])-pos)
    return dict(prims=pr,cam=cam(pos,tg,46),lights=L,env=env((.012*k,.014*k,.022*k),(.006*k,.005*k,.004*k),bx,.2),floor=felt(fade=6.5),beam=.0022,beam_far=13,parts=du,focus=fd,aperture=.014,exposure=1.1,bloom=.6)
SHOTS=[(0,5.95,shotA),(5.95,12.15,shotB),(12.15,18.4,shotC),(18.4,21.95,shotD),(21.95,27.45,shotE),(27.45,34.6,shotF),(34.6,50.0,shotG)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotG

# ---------------- text on top
import json as _j
T=(lambda p: _j.load(open(p)) if os.path.exists(p) else dict(phrases=[],words=[]))(os.path.join(HERE,'..','queue','070_deck_that_never_existed','timing.json')); KEY={'human','never','68','atoms','earth.','big','bang.','trillionth','trillionth,','rules.','miracle.','house','wins','history.','8','billion','13.8','little.','52','new'}
def caps():
    out=[]
    for ph,ws in zip(T['phrases'],T['words']):
        say=ph['say'].split(); chunks=[c.split() for c in ph['cap'].split('|')]; n=sum(map(len,chunks)); flat=[w for c in chunks for w in c]
        # map caption words to spoken words (numbers may take several spoken words)
        mp=[]; i=0; N={'52':2,'68':2,'8':1,'13.8':3}
        for w in flat: mp.append((ws[i][1],ws[min(i+N.get(w,1)-1,len(ws)-1)][2])); i+=N.get(w,1)
        assert i==len(ws),(flat,say); k=0
        for c in chunks: out.append([(w,*mp[k+q]) for q,w in enumerate(c)]); k+=len(c)
    return out
CAP=caps(); _f={}
def fnt(n,s):
    if (n,s) not in _f: _f[(n,s)]=skia.Font(skia.Typeface.MakeFromFile(f'{FONTS}/{n}.ttf'),s); _f[(n,s)].setSubpixel(True)
    return _f[(n,s)]
def text(c,s,x,y,f,col,a=1,al=.5,glow=0):
    w=f.measureText(s); x-=w*al; sh=skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,int(225*a)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)); c.drawString(s,x,y+4,f,sh); c.drawString(s,x,y+2,f,sh)
    if glow: c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=skia.Color(255,170,50,int(150*glow*a)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,18)))
    c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(255*a)))); return w
GO=(255,196,74); WH=(255,252,244)
def power(c,base,exp,x,y,sz,col,a):
    f1,f2=fnt('Inter-Black',sz),fnt('Inter-Black',sz*.58); w=f1.measureText(base)+f2.measureText(exp); text(c,base,x-w/2,y,f1,col,a,0); text(c,exp,x-w/2+f1.measureText(base)+2,y-sz*.40,f2,col,a,0)
def fade(t,a,b,i=.25,o=.25): return float(np.clip((t-a)/i,0,1)*np.clip((b-t)/o,0,1))
def overlay(c,t):
    k=fade(t,19.95,21.95,.2,.01)   # atoms fill the frame: darken behind the numbers and the caption
    if k>0:
        q=lambda v:skia.Color(6,4,2,int(v*k)); c.drawRect(skia.Rect(0,0,1080,1920),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,0),(0,1920)],[q(215),q(205),q(20),q(20),q(200),q(200),q(40)],[0,.27,.40,.60,.68,.80,.95])))
    if t<47.4: text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(235,215,175),.75)
    for n,ch in enumerate(CAP):
        a,b=ch[0][1]-.06,(CAP[n+1][0][1]-.06 if n+1<len(CAP) else 99); b=min(b,ch[-1][2]+.45)
        if n==0: a=-1
        if not a<=t<b: continue
        f=fnt('Inter-Black',78); sp=f.measureText(' '); W_=[f.measureText(w.upper()) for w,_,_ in ch]; lines=[[]]; cur=0
        for k,w in enumerate(W_):
            if cur+w>930 and lines[-1]: lines.append([]); cur=0
            lines[-1].append(k); cur+=w+sp
        pop=1+.10*(1-eo((t-a)/.18)) if n else 1; c.save(); c.translate(540,1400); c.scale(float(pop),float(pop)); y=-(len(lines)-1)*46+26
        for ln in lines:
            x=-(sum(W_[k] for k in ln)+sp*(len(ln)-1))/2
            for k in ln:
                w,s0,e0=ch[k]; on=t>=s0-.05 or n==0; key=w.lower() in KEY; text(c,w.upper(),x,y,f,(GO if key else WH) if on else (214,210,202),1 if on else .72,0,glow=.9 if key and on else 0); x+=W_[k]+sp
            y+=92
        c.restore()
    a=fade(t,19.3,21.95,.2,.1)
    if a>0: text(c,'ATOMS IN THE EARTH: ABOUT',540,226,fnt('Mono-Bold',36),(235,225,205),a); power(c,'10','50',540,322,92,(150,190,255),a)
    a=fade(t,20.05,21.95,.2,.1)
    if a>0: text(c,'WAYS TO ORDER A DECK: ABOUT',540,420,fnt('Mono-Bold',36),(235,225,205),a); power(c,'8 \u00d7 10','67',540,526,104,GO,a)
    a=fade(t,27.6,31.35)
    if a>0:
        yr=13.8e9*float(eio((t-27.7)/2.5)); text(c,'YEARS OF SHUFFLING',540,226,fnt('Mono-Bold',36),(235,225,205),a); text(c,f'{int(round(yr/1e5)*1e5) if t>30.2 else int(yr):,}',540,318,fnt('Mono-Bold',84),GO,a,glow=.6)
    a=fade(t,31.55,34.55,.15,.1)
    if a>0:
        s='0.'+'0'*38+'43%'; k=int(np.clip((t-31.6)/2.15,0,1)*len(s)+.5); text(c,'ORDERS EVER SEEN',540,226,fnt('Mono-Bold',36),(235,225,205),a); f=fnt('Mono-Bold',74); L_=15; cw=f.measureText('0')
        for r in range(3):
            q=s[r*L_:(r+1)*L_][:max(0,k-r*L_)]; 
            if q: text(c,q,540-cw*L_/2,312+r*84,f,GO if r==2 else (255,240,214),a,0)
    a=fade(t,48.15,99,.5)
    if a>0:
        text(c,'THE RIGGED GAME',540,1010+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1082,fnt('Mono-Bold',38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1150,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t):   # white hits on cuts
    return max(.55*math.exp(-abs(t-27.45)*9) if t>27.1 else 0,.25*math.exp(-(t-12.15)*10) if t>=12.15 else 0,.35*math.exp(-(t-20.02)*7) if t>=20.02 else 0)
