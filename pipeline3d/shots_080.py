"""080: the coin game worth infinite money. All scenes; build(t) returns the 3D state at time t (seconds)."""
from eng import *
import shots_070 as Z, json as _j
from shots_070 import eul,lerp,ace,earth,ST,GOLDL,BLUE,BOX,text,fnt,fade,GO,WH,CC,cs
PI=math.pi; HERE_Q=os.path.join(HERE,'..','queue','080_infinite_coin_game')
def texa(n): a=cv2.cvtColor(cv2.imread(HERE+'/tex/'+n,-1),cv2.COLOR_BGRA2RGBA); return lib.add_tex(a.ctypes.data_as(C.c_void_p),a.shape[1],a.shape[0])
if not os.path.exists(HERE+'/tex/moon.png'): subprocess.check_call(['python3',HERE+'/coin_tex.py'])
HD,TL,MOON=texa('coin_h.png'),texa('coin_t.png'),texa('moon.png'); GOLD=(1,.60,.19); TH=2.0/26.49   # thickness / diameter of a real dollar coin
def coins(pos,R=None,r=.42,rough=.20,color=GOLD,relief=1,plain=False):
    pos=np.atleast_2d(pos); r=np.broadcast_to(r,(len(pos),)); a=solid(2,pos,0,R,color,rough,1); a[:,13]=a[:,14]=r; a[:,15]=r*TH; a[:,39]=relief; a[:,20]=a[:,21]=a[:,25]=a[:,26]=1
    if not plain: a[:,17]=HD; a[:,22]=TL
    return a
def I3(n): return np.tile(np.eye(3),(n,1,1))
def dust(t,n,box,off,k=1,seed=4,size=.008):
    g=np.random.default_rng(seed); p=g.uniform(-1,1,(n,3))*box; p[:,2]=(p[:,2]+t*.06+box[2])%(2*box[2])-box[2]; p[:,0]+=.1*np.sin(t*.4+p[:,2]*3); return np.concatenate([p+off,np.full((n,1),size),np.tile([1.3,.85,.4],(n,1))*g.uniform(.1,1,(n,1))**2*k],1)
def moon(pos,r,rz=0,tilt=0,k=1): a=solid(1,[pos],(r,)*3,eul(tilt,0,rz)[None],color=(k,k,k),rough=1); a[:,17]=MOON; a[:,39]=4.5; return a
# ---- A: the hero coin in a frozen storm of coins (0 to 4.95)
ga=np.random.default_rng(80); NA=260; aa=ga.uniform(0,2*PI,NA); ar=ga.uniform(1.25,5.5,NA); ay=ga.uniform(-1.2,13,NA); ae=ga.uniform(-PI,PI,(NA,3)); aw=ga.uniform(-1,1,(NA,3))
def shotA(t):
    w=ei((t-4.1)/.85,2.4); tw=.10*t+.6*w; th=aa+tw*(1+1.2/ar); rr=ar*(1-.0*w); y=ay-1.5*w-(t*.10); pos=np.stack([np.cos(th)*rr,y,1+np.sin(th)*rr*1.25],1); e=ae+aw*(t*.5+3*w); keep=(np.hypot(pos[:,0],pos[:,2]-1)>1.0+.06*np.maximum(0,2-np.abs(y)))&(y>-2.6)
    sp=.30*math.sin(t*.9-.25)+9.5*w; Rh=rot('z',np.array(sp))@rot('x',np.array(PI/2-.06)); hp=np.array([0,0,1.0])
    pr=np.concatenate([coins(hp[None],Rh[None],1.0,.16),coins(pos[keep],eul(e[:,0],e[:,1],e[:,2])[keep],.23,.2)])
    d=3.62+.25*eo(t/4)-1.6*w; ex=max(0,math.cos(sp)); ey=np.array([[s_*.098,-.0,-.016] for s_ in(-1,1)]); P_=dust(t,240,[2.4,1.0,3.4],[0,.2,1],size=.007)
    if ex>.2: g=(1.0+.25*math.sin(t*3))*ex; nrm=Rh@np.array([0,0,1.]); q=np.array([hp+Rh@np.array([s_*.098,-.016,0])+nrm*.084 for s_ in(-1,1)]); P_=np.concatenate([P_,np.concatenate([np.repeat(q,2,0),np.array([[.034],[.10]]*2),np.array([[5*g,2.4*g,.5*g],[.6*g,.25*g,.04*g]]*2)],1)])
    sx=math.sin(t*.8+.35)*2.6
    return dict(prims=pr,cam=cam((.35*math.sin(t*.35),-d,1.0),(0,0,.80),50,roll=.05*math.sin(t*.5)-.5*w),focus=d-.05,aperture=.017,lights=[light((1.8+sx*.5,-3.2,4.4),.4,GOLDL,60),light((-3.6,-1.5,2.2),.6,BLUE,22),light((0,7,4),.8,(1,.7,.4),120),light((2.5,-3,-1),.5,(1,.8,.6),10)],env=env((.02,.02,.03),(.012,.009,.006),[((sx*.35,-1,.55),20,(3.4,2.4,1.3),.12),((-1,-.5,.1),16,(.4,.65,1.7),.1),((.8,-1,-.3),14,(1.2,.8,.4),.2)],.3),parts=P_,exposure=1.05,bloom=.65,vignette=.7)
# ---- B: the pot doubles (4.95 to 9.55)
BT=[7.10,7.72,8.22,8.62,8.92,9.14,9.30,9.42]; NB_=512; bk=np.arange(NB_); bs=bk//16; gb=np.random.default_rng(6)
bx=.70*np.sqrt(bs)*np.cos(bs*2.399963+.4); by=.70*np.sqrt(bs)*np.sin(bs*2.399963+.4)
btm=np.array([5.95+.16*k if k<2 else BT[min(7,int(math.floor(math.log2(k)))-1)]+gb.uniform(0,.12) for k in bk]); bjx=gb.normal(0,.010,NB_); bjy=gb.normal(0,.010,NB_)
def pot(t,r=.32):
    u=np.clip((t-btm+.26)/.30,0,1); m=u>0; z=r*TH+(bk%16)*2*r*TH+(1-u**2)*1.7; return m,np.stack([bx+bjx,by+bjy,z],1),eul((1-u)*2*np.sin(bk*3.),(1-u)*2*np.cos(bk*1.7),bk*2.1)
def flipang(t,bt,dur=.42,turns=1): return sum(2*PI*turns*float(eio((t-b+dur*.75)/dur)) for b in bt)
def shotB(t):
    m,p,R=pot(t); q=eio((t-6.8)/2.6); an=-PI/2-.25+(t-5)*.13; d=lerp(3.6,6.4,q); h=lerp(1.9,3.7,q); cp=np.array([math.cos(an)*d,math.sin(an)*d,h]); tg=np.array([0,0,lerp(.62,.75,q)])
    f_=(tg-cp)/np.linalg.norm(tg-cp); rt_=np.cross(f_,[0,0,1]); rt_/=np.linalg.norm(rt_); up=np.cross(rt_,f_); B_=np.stack([rt_,up,-f_],1)
    bob=sum(math.exp(-((t-b)/.16)**2) for b in BT); a=flipang(t,BT)+(.16*math.sin(t*2) if t>6.93 else -.12+.05*math.sin(t*2)); dc=lerp(2.5,3.4,q); hc=cp+f_*dc+up*(.335+.05*bob)*dc/2.6; Rc=B_@eul(np.array(a),0*np.array(a),.05*np.sin(np.array(t*2)))
    return dict(prims=np.concatenate([coins(p[m],R[m],.32,.2),coins(hc[None],Rc[None],.29*dc/2.6,.15)]),cam=cam(cp,tg,48),focus=dc,aperture=.010,lights=[light((1.4,.8,7),.35,GOLDL,95,(0,0,.3),27,18,1),light((-4,-3,3),.7,BLUE,16),light((3,-5,3),.6,(1,.8,.6),16)],env=env(boxes=[((.99*math.cos(-.785+min(0,(t-6.5)*.21)),.99*math.sin(-.785+min(0,(t-6.5)*.21)),.8),24,(3.2,2.3,1.3),.1),((-1,-.45,.25),16,(.45,.7,1.8),.08),((.1,.75,.7),30,(1.9,1.35,.75),.25)],bg=.25),floor=felt(fade=9),beam=.003,beam_far=14,parts=dust(t,260,[2.5,2.5,2],[0,0,2]),exposure=1.05,bloom=.55)
# ---- C: tails. The coin dies on its edge (9.55 to 12.75)
_dt=1/240; _T=np.arange(9.4,12.9,_dt); _al=np.where(_T<9.95,PI/2-.03,PI/2*np.clip(1-(_T-9.95)/1.05,0,1)**.62*.98); _om=np.where(_T<9.95,15,15+26*np.clip((_T-9.95)/1.05,0,1)**2)*(_T<11.0); _ph=np.cumsum(_om)*_dt; _ps=np.cumsum(_om*smooth(9.95,10.35,_T)*.985)*_dt; _off=PI/2*0
def shotC(t):
    al,ph,ps=[float(np.interp(t,_T,x)) for x in(_al,_ph,_ps)]; r=.62; e1=float(np.interp(12.9,_T,_ph)-np.interp(12.9,_T,_ps)); R=rot('z',np.array(ph))@rot('x',np.array(PI-al))@rot('z',np.array(ps-e1+PI/2)) ; c=np.array([0,-1.9,r*math.sin(al)+r*TH*math.cos(al)+.002])
    m,p,Rp=pot(99); s=ei((t-11.45)/1.2,2); ang=math.atan2(-1.9-4,0); p=p+np.array([0,2.3,0]); ok=p[:,1]>-.95; p,Rp=p[ok],Rp[ok]; k=smooth(10.95,11.1,t)*(1-smooth(11.5,11.9,t))
    q=eio((t-10.7)/.8); q2=eio((t-11.55)/1.1); pos=np.array([lerp(-.9,.0,q),lerp(-4.0,-4.25,q)-.35*q2,lerp(.62,2.15,q)+.15*q2]); tg=np.array([0,lerp(-1.75,-2.35,q)+1.7*q2,lerp(.52,.05,q)+.25*q2]); k=float(k)
    warm=1-.45*k
    return dict(prims=np.concatenate([coins(c[None],R[None],r,.16),coins(p,Rp,.32,.2)]),cam=cam(pos,tg,46),focus=float(np.linalg.norm(c-pos))+1.6*q2,aperture=.018*(1-.5*q2),lights=[light((1.2,.2,6),.35,GOLDL,70*warm,(0,-1,.2),30,20,1),light((-3.5,-3.5,2.4),.6,(lerp(.35,1,k),lerp(.52,.10,k),lerp(1,.08,k)),16+16*k),light((3,-5,2.2),.6,(1,lerp(.8,.25,k),lerp(.6,.15,k)),12)],env=env(boxes=[((.5,-.6,.9),24,(3*warm,2.1*warm,1.2*warm),.1),((-.35,-1,.22),26,(lerp(.45,1.8,k),lerp(.7,.2,k),lerp(1.8,.15,k)),.08),((.1,.75,.7),30,(1.9,1.3*warm,.7*warm),.25)],bg=.25),floor=felt(fade=9),beam=.0028,beam_far=12,exposure=1.05,bloom=.55)
# ---- D: ten heads, a tower of 2,048 coins, straight down (12.75 to 16.75)
CR=.42; CTH=2*CR*TH; DT=[13.0+.27*k for k in range(10)]
def heads(t): return sum(float(eio((t-b)/.24)) for b in DT)
def column(z0,z1,seed=0,jit=.012):
    k=np.arange(int(math.floor(z0/CTH)),int(math.ceil(z1/CTH))); h=np.sin(k*12.9898)*43758.5453; a=h-np.floor(h); h=np.sin(k*78.233)*12543.123; b=h-np.floor(h); return np.stack([(a-.5)*2*jit,(b-.5)*2*jit,(k+.5)*CTH],1),rot('z',a*6.28)
def shotD(t):
    n=heads(t); N=2**(1+n); top=N*CTH; p,R=column(max(0,top-46),top+1e-6); p=p[:,:]; dr=t-15.75; z=top+lerp(.95,4.2,eio((t-13.6)/2.0)); an=-PI/2+.35+(t-12.75)*.42; d=lerp(2.3,2.45,eio((t-13.2)/2.4)); look=lerp(-.45,-1.19,eio((t-13.6)/2.0)); cp=np.array([math.cos(an)*d,math.sin(an)*d,z]); 
    dirv=np.array([-math.cos(an)*math.cos(look),-math.sin(an)*math.cos(look),math.sin(look)]); pr=[coins(p,R,CR,.2)]
    if top>46: pr.append(coins([[0,0,(top-46)/2]],None,CR,.3,plain=True)); pr[-1][:,15]=(top-46)/2; pr[-1][:,39]=0
    g=np.random.default_rng(3); L=[light((math.cos(an+.8)*5,math.sin(an+.8)*5,z+3),.5,GOLDL,60),light((math.cos(an-1.1)*5,math.sin(an-1.1)*5,z-1),.6,BLUE,34),light((0,3,9),.5,GOLDL,130,(0,0,0),50,30,1),light((math.cos(an+1.3)*4,math.sin(an+1.3)*4,z-14),.6,(1,.7,.4),60)]
    pp=g.uniform(-1,1,(1500,3))*[9,9,70]+[0,0,66]; P_=np.concatenate([pp,np.full((1500,1),.018),np.tile([1.5,.95,.45],(1500,1))*g.uniform(.1,1,(1500,1))],1); ca,sa=math.cos(an),math.sin(an)
    # rings of lamps on the way down, for scale
    ringz=np.arange(6,130,12.0); a_=np.arange(24)*2*PI/24; lp=np.concatenate([np.stack([np.cos(a_+k)*6.5,np.sin(a_+k)*6.5,np.full(24,zz)],1) for k,zz in enumerate(ringz)]); lp=lp[lp[:,2]<z+3]; P_=np.concatenate([P_,np.concatenate([lp,np.full((len(lp),1),.07),np.tile([2.6,1.4,.5],(len(lp),1))],1)])
    return dict(prims=np.concatenate(pr),cam=cam(cp,cp+dirv,54,roll=.10*math.sin(t*1.3)),focus=d+.4,aperture=.010,lights=L,env=env((.012,.014,.022),(.012,.02,.012),[((ca+sa*-.9,sa+ca*.9,.7),26,(3.0,2.1,1.15),.1),((ca+sa*.9,sa-ca*.9,.15),18,(.5,.65,1.3),.1),((-ca*.6,-sa*.6,.8),32,(1.9,1.35,.75),.25)],.35),floor=felt((.03,.2,.09),fade=26),parts=P_,exposure=1.05,bloom=.65)
# ---- E: up past the Moon (16.75 to 21.25)
def rig(t,scroll,reach=26):   # endless column round the origin; coins stream past
    off=scroll%CTH; k0=math.floor(scroll/CTH); k=np.arange(int(-reach/CTH),int(reach/CTH)); g=(k+k0)%997; h=np.sin(g*12.9898)*43758.5453; a=h-np.floor(h); h=np.sin(g*78.233)*12543.123; b=h-np.floor(h); return coins(np.stack([(a-.5)*.03,(b-.5)*.03,(k+.5)*CTH-off],1),rot('z',a*6.28),CR,.2)
def longcol(z0,z1): a=coins([[0,0,(z0+z1)/2]],None,CR*.985,.32,plain=True); a[:,15]=(z1-z0)/2; a[:,39]=0; return a
def shotE(t):
    s=t-16.75; scroll=6*s+26*ei(s/2.6,2)-14*float(smooth(2.6,4.4,s))*0; De=lerp(8.4,150,ei(s/2.7,2.6)); Re=6.0
    q=eio((t-18.55)/1.05); q2=eio((t-19.45)/1.15); pitch=lerp(lerp(-1.12,1.02,q),.05,q2); az=PI/2+lerp(lerp(.16,-.10,q),0.0,q2); cp=np.array([lerp(-.25,.30,q)*(1-q2)+1.25*q2,lerp(-1.75,-2.1,q)-3.3*q2,0]); dv=np.array([math.cos(az)*math.cos(pitch),math.sin(az)*math.cos(pitch),math.sin(pitch)])
    Dm=lerp(70,1.6,eo((t-18.6)/2.1,2.2))-1.6*max(0,t-20.2); mp=np.array([3.0,17.0,Dm]); pr=[rig(t,scroll),longcol(26,400)]
    if t<19.3: pr+= [longcol(-De+Re*.9,-26)] if De-Re>26.5 else []; 
    pts=[ST]
    if t<19.3:
        e=earth(t,Re,.5+s*.05,sun=(-.6,-.5,.75)); e[:,2]-=De; pts.append(e); pr.append(solid(1,[[0,0,-De]],(Re*.90,)*3,color=(.004,.007,.014),rough=.6))
        if De-Re<26: r_=pr[0]; pr[0]=r_[r_[:,3]>-De+Re*.95]
    if t>18.4: pr.append(moon(mp,6.4,rz=2.2+.05*s,tilt=.3,k=1.25))
    # speed streaks
    g=np.random.default_rng(9); n=420; v_=g.uniform(-1,1,(n,3))*[9,9,20]; v_=v_[np.hypot(v_[:,0],v_[:,1])>1.6]; v_[:,2]=(v_[:,2]-scroll*.8+20)%40-20; sk=np.concatenate([np.concatenate([v_+[0,0,j*.05],np.full((len(v_),1),.012),np.tile([.8,.85,1.0],(len(v_),1))*.35*(1-j/8)],1) for j in range(6)]); pts.append(sk)
    f=lerp(2.2,5.2,q2); L=[light((-3-2*q2,-6-3*q2,3),.6,GOLDL,95),light((5,-2,-3),.8,BLUE,40),light((-44,6,Dm+16),3,(1,.96,.9),16000,shadow=False)]
    return dict(prims=np.concatenate(pr),cam=cam(cp,cp+dv,lerp(62,52,q2),roll=.25*math.sin(s*.9)*(1-q2)+.13*q2),focus=f,aperture=.006*(1-.8*q2),lights=L,env=env((.012,.014,.022),(.01,.01,.014),[((-.6,-1,.6),24,(3,2.1,1.2),.1),((1,-.5,-.2),16,(.4,.65,1.7),.1),((.2,-1,-.1),18,(1.8,1.25,.7),.2)],0),parts=np.concatenate(pts),minr=.95,exposure=1.05,bloom=.6,vignette=.5)
# ---- F: past the Sun (21.25 to 24.15)
def shotF(t):
    s=t-21.25; q=eio((s-.15)/2.6); scroll=26.4*s; Rs=17.0; Dz=lerp(26,-3.5,eo(s/2.4,2.2)); sp=np.array([2.0,46.0,Dz]); d=lerp(2.3,9.5,eio((s-.7)/2.0)); cp=np.array([lerp(-.5,-1.2,q),-d,lerp(-.4,-1.0,q)]); dirp=lerp(.42,.0,eo(s/1.8))
    sun=solid(1,[sp],(Rs,)*3,eul(.3,0,.5+s*.02)[None],color=(1,1,1),emis=.62); sun[:,38]=1; sun[:,36]=t*1.4; sun[:,37]=1
    # flares: loops of glowing points standing on the limb
    g=np.random.default_rng(21); P_=[ST]
    for k in range(9):
        a=g.uniform(0,2*PI); w=g.uniform(.05,.17); hh=g.uniform(.05,.22)*(1+.15*math.sin(t*2+k)); n=1500; u=g.uniform(0,1,n); u=(u+t*.10)%1; th=a+(u-.5)*2*w; rr=Rs*(1.0+hh*np.sin(PI*u)**.8+g.normal(0,.006,n)*(.4+2.2*np.sin(PI*u))); P_.append(np.concatenate([np.stack([sp[0]+np.cos(th)*rr,sp[1]-1+g.normal(0,.3,n),sp[2]+np.sin(th)*rr],1),np.full((n,1),.07),np.tile([2.2,.62,.12],(n,1))*g.uniform(.1,.55,(n,1))],1))
    n=9000; a=g.uniform(0,2*PI,n); rr=Rs*(1+g.exponential(.10,n)); a2=a+.02*np.sin(t+a*9); P_.append(np.concatenate([np.stack([sp[0]+np.cos(a2)*rr,np.full(n,sp[1]+2),sp[2]+np.sin(a2)*rr],1),np.full((n,1),.22),np.tile([1.0,.34,.06],(n,1))*(np.exp(-(rr/Rs-1)*9)[:,None])*.16],1))
    L=[light((-5,-7,3),.7,GOLDL,150),light(tuple(sp+[0,-Rs-1,0]),6,(1,.55,.2),2600,shadow=False),light((6,-4,-2),.8,(1,.5,.25),70)]
    v=np.array([.0,1,math.tan(dirp)]); return dict(prims=np.concatenate([rig(t,scroll),longcol(26,400),longcol(-400,-26),sun]),cam=cam(cp,cp+v,56,roll=lerp(-.30,.20,q)),focus=d,aperture=.004,lights=L,env=env((.03,.015,.01),(.02,.01,.006),[((0,1,0),42,(3.2,1.3,.35),.3),((-.6,-1,.5),22,(2.6,1.7,.9),.1),((1,-.6,-.2),16,(1.6,.7,.3),.1)],0),parts=np.concatenate(P_),minr=.95,exposure=.95,bloom=.42,vignette=.5)
# ---- G: the whole Earth plated in coins (24.15 to 28.85)
NG=2300; gk=np.arange(NG)+.5; gz=1-2*gk/NG; grr=np.sqrt(1-gz*gz); gph=gk*2.399963; GV=np.stack([np.cos(gph)*grr,np.sin(gph)*grr,gz],1); gg=np.random.default_rng(44); garr=24.7+2.95*gg.uniform(0,1,NG)**.62; gdir=gg.normal(size=(NG,3)); gdir/=np.linalg.norm(gdir,axis=1)[:,None]; ge=gg.uniform(-7,7,(NG,3))
_t1=np.cross(GV,[0,0,1.0]); _t1/=np.linalg.norm(_t1,axis=1)[:,None]; GR=np.stack([_t1,np.cross(GV,_t1),GV],2); GR=GR@eul(gg.normal(0,.10,NG),gg.normal(0,.10,NG),gg.uniform(0,6.28,NG))
def shotG(t):
    s=t-24.15; u=1-np.clip((garr-t)/1.25,0,1); m=u>0; k=1-u; v3=GV*(1.0+.004*np.sin(gk*5))[:,None]+(gdir*1.4+GV*2.6)*(k**1.5)[:,None]; tw=k*1.5; pos=np.stack([v3[:,0]*np.cos(tw)-v3[:,1]*np.sin(tw),v3[:,0]*np.sin(tw)+v3[:,1]*np.cos(tw),v3[:,2]],1); R=eul(ge[:,0]*k,ge[:,1]*k,ge[:,2]*k)@GR
    sp=-.1+s*.18; Rz=np.array([[math.cos(sp),-math.sin(sp),0],[math.sin(sp),math.cos(sp),0],[0,0,1]]); tl=np.array([[1,0,0],[0,math.cos(.4),-math.sin(.4)],[0,math.sin(.4),math.cos(.4)]]); Q=tl@Rz; pos=pos@Q.T; R=Q@R
    q=eio(s/4.4); d=lerp(3.6,4.5,q); an=-PI/2-.2+s*.10; full=float(smooth(27.3,27.9,t)); a=math.sin((t-27.5)*2.2)*2.2; pr=np.concatenate([coins(pos[m],R[m],.060,.24),solid(1,[[0,0,0]],(.985,)*3,color=(.004,.007,.014),rough=.6)])
    return dict(prims=pr,cam=cam((math.cos(an)*d,math.sin(an)*d,.5+.2*q),(0,0,0),48,roll=.12-.05*s),lights=[light((-5,-6,5),.7,(1,.86,.66),130),light((6,-2,-2),.8,BLUE,46),light((a*1.5,-6,1.5),.5,GOLDL,70*full)],env=env((.34,.27,.19),(.10,.09,.13),[((-.6,-.8,.7),34,(3.0,2.2,1.25),.2),((1,-.3,-.2),30,(.5,.75,1.9),.2),((-.2,.6,.9),36,(1.8,1.3,.75),.3)],0),parts=np.concatenate([ST,earth(t,1.0,sp,swell=.95)]),focus=d-.9,aperture=.008,minr=.95,exposure=1.05,bloom=.62,vignette=.5)
# ---- H: the endless stack, an infinity made of coins (28.85 to 33.25)
_u=np.linspace(0,2*PI,6001); LA=2.55
def lem(u): c,s=np.cos(u),np.sin(u); d=1+s*s; return np.stack([LA*c/d,.42*s,LA*1.42*s*c/d],-1)
_p=lem(_u); _L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(_p,axis=0),axis=1))]); LL=_L[-1]; HR=.33; NH=int(LL/(2*HR*TH*1.55))
def shotH(t):
    s=t-28.85; f_=(np.arange(NH)/NH*LL+s*2.2)%LL; u=np.interp(f_,_L,_u); p=lem(u); T_=lem(u+1e-3)-lem(u-1e-3); T_/=np.linalg.norm(T_,axis=1)[:,None]; x=np.cross(T_,[0,1.0,0]); x/=np.linalg.norm(x,axis=1)[:,None]; y=np.cross(T_,x); R=np.stack([x,y,T_],2); a=rot('z',np.arange(NH)*.4+s); wob=1+.0*u; ripple=.5+.5*np.sin(u*3-t*4)
    pr=coins(p+[0,0,2.6],R@a,HR*(1+.05*ripple),.19); q=eio((s-.2)/3.0); u0=.55+s*.10; c0=lem(np.array(u0))+[0,0,2.6]; p0=c0+np.array([-.7,-1.55,.75]); p1=np.array([1.2*math.sin((s-3)*.5),-12.2,2.9]); cp=lerp(p0,p1,q); tg=lerp(lem(np.array(u0-.55))+[0,0,2.6],np.array([0,0,2.35]),eio(s/2.4)); foc=float(np.linalg.norm(lerp(c0,np.array([0,0,2.6]),q)-cp)); sw=math.sin(s*1.3-.6)*3
    return dict(prims=pr,cam=cam(cp,tg,46,roll=lerp(.5,.36,q)),focus=foc,aperture=lerp(.02,.006,q),lights=[light((sw,-5,7),.5,GOLDL,130),light((-5,-2,2.5),.7,BLUE,60),light((3,4,5),.7,(1,.65,.35),110)],env=env((.012,.014,.024),(.006,.005,.005),[((sw*.25,-.8,.7),24,(3.3,2.3,1.3),.1),((-1,-.4,.1),16,(.5,.75,1.9),.1),((.7,-1,-.1),14,(1.6,1.0,.5),.2)],.4),floor=gloss(refl=.5),parts=dust(t,700,[5,5,3],[0,0,3],size=.010),exposure=1.08,bloom=.65)
# ---- I: Ace, two dollars and the hypnotist's coin (33.25 to 49.5)
def shotI(t):
    dark=float(smooth(46.12,46.32,t)); on=float(smooth(33.25,33.55,t)); k=on*(1-dark)
    sw=float(smooth(37.3,38.1,t)); amp=.43*sw; ph=2*PI*(t-37.5)/2.1; ang=amp*math.sin(ph)*(1-.0); grab=float(eio((t-43.0)/.8)); ang*=1-grab
    look=.030*math.sin(ph)*sw*(1-grab); nar=.8*float(smooth(42.9,43.4,t))+.25*(1-float(smooth(42.9,43.4,t)))
    pr=[ace(t,nar,(.35+.65*on) if dark<.5 else 1.15,look),chips(cs[:,:3],[CC[int(c)] for c in cs[:,3]],rot('z',cs[:,2]*9),.30,.05)]
    # the single flip: up at 33.7, lands tails at 34.95, then it is swept aside
    if t<37.6:
        u=float(np.clip((t-33.75)/1.15,0,1)); z=.03+4*2.05*u*(1-u); a=PI*7*u; y=lerp(.2,-.75,u); sl=float(ei((t-35.42)/.5,2)); R=rot('z',np.array(PI+.2))@rot('x',np.array(a)) ; pr.append(coins([[2.8*sl,y,z]],R[None],.36,.16))
    # two dollars roll out of the dark and stop in front of us
    for n,(b,x) in enumerate(((36.02,-.30),(36.25,.34))):
        v=float(np.clip((t-b)/.42,0,1)); 
        if t>b-.3: v0=float(eo((t-b+.3)/.45,2)); y=lerp(.9,-1.62,v0); z=.026+max(0,math.sin(PI*v0))*.55; pr.append(coins([[x*lerp(.4,1,v0),y,z]],eul((1-v0)*7+PI,0,PI+.2-n*.5)[None],.30,.17))
    P_=[dust(t,420,[2.6,2.6,2.2],[0,.6,2.2],k,size=.007)]
    if 37.2<t<46.4:   # pendulum on a thin chain
        pv=np.array([0,.62,4.6]); ln=lerp(3.05,2.95,grab); pin=float(eo((t-37.2)/.7)); ln*=pin; dr=np.array([math.sin(ang),0,-math.cos(ang)]); c=pv+dr*ln; spin=float(.5*math.sin(t*2.3)*(1-grab)); Rb=np.stack([[math.cos(ang),0,math.sin(ang)],[0,1,0],[-math.sin(ang),0,math.cos(ang)]]); Rc=rot('y',np.array(-ang))@rot('z',np.array(spin))@rot('x',np.array(PI/2-.27)); pr.append(coins(c[None],Rc[None],.40,.15))
        n=70; f=np.linspace(0,1,n)[:,None]; ch=pv+dr*(ln-.41)*f; pr.append(solid(1,ch,(.017,.017,.026),color=(1,.7,.3),rough=.25,metal=1))
    # behind him: a slowly turning spiral of coins, then the Moon rises through it
    sv=float(eio((t-37.4)/1.2))*(1-float(eio((t-40.15)/.9))); 
    if sv>.01:
        n=np.arange(170); a=n*.31+t*1.5; rr=(.55+.021*n)*sv*(1+.02*math.sin(t*3)); pr.append(coins(np.stack([np.cos(a)*rr,3.6+.004*n,2.2+np.sin(a)*rr],1),rot('y',-a)@rot('x',np.full(170,PI/2)),.13+.0009*n,.2))
    mz=lerp(-4.4,3.35,eo((t-40.1)/1.2,3))-9*float(ei((t-43.0)/1.5,2)); L=[light((0,-.2,7.4),.4,GOLDL,150*k+.01,(0,.7,.5),27,19,1),light((-3.2,4.6,4.2),.6,BLUE,62*k+1.2,(0,2.1,2.2),40,25),light((3.2,4.6,4.2),.6,(1,.55,.25),46*k+.6,(0,2.1,2.2),40,25),light((0,-5,3),1,(1,.8,.6),13*k)]
    if 40<t<44.8 and mz>-5: pr.append(moon([0,11,mz],4.1,rz=1.2+.05*t,tilt=.2,k=k)); L.append(light((-9,3,mz+6),1,(1,.96,.9),620*k,shadow=False))
    q0=eio((t-35.0)/1.1); q1=eio((t-37.2)/1.2); q2=eio((t-41.15)/.75); q3=eio((t-42.75)/1.3); q4=ei((t-45.4)/.8,2)
    A=np.array([.15,-5.3,1.85]); a_=np.array([0,1.0,1.45]); B=np.array([.10,-4.15,1.62]); b_=np.array([0,-.4,.62]); C_=np.array([0,-5.5,1.70]); c_=np.array([0,1.3,2.05]); D=np.array([.05,-4.3,1.25]); d_=np.array([0,0,.18]); E=np.array([0,-3.5+.10*(t-43),2.05]); e_=np.array([0,1.8,2.16]); pos,tg=A,a_
    for q,x,y in((q0,B,b_),(q1,C_,c_),(q2,D,d_),(q3,E,e_)): pos=lerp(pos,x,q); tg=lerp(tg,y,q)
    if t>46.3: pos=np.array([0,-5.1,1.65]); tg=np.array([0,1.2,1.62])
    pos=pos+np.array([math.sin(t*91),0,math.cos(t*77)])*(.05*math.exp(-max(0,t-46.15)*6)*(t>46.15)); foc=lerp(lerp(lerp(lerp(5.5,3.1,q0),6.2,q1),2.9,q2),5.15,q3)
    bx=[((0,-.8,.6),24,(1.9*k,1.4*k,.85*k),.12),((-1,.5,.4),18,(.4*k,.7*k,1.9*k),.1),((.1,.8,.62),30,(1.8*k,1.25*k,.7*k),.25)]
    return dict(prims=np.concatenate(pr),cam=cam(pos,tg,46+14*q2*(1-q3)),lights=L,env=env((.012*k,.014*k,.022*k),(.006*k,.005*k,.004*k),bx,.2),floor=felt(fade=6.5),beam=.0022,beam_far=13,parts=np.concatenate(P_),focus=foc,aperture=.014,exposure=1.1,bloom=.6)
TOTAL=49.5
SHOTS=[(0,4.95,shotA),(4.95,9.55,shotB),(9.55,12.75,shotC),(12.75,16.75,shotD),(16.75,21.25,shotE),(21.25,24.15,shotF),(24.15,28.85,shotG),(28.85,33.25,shotH),(33.25,TOTAL,shotI)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotI
# ---------------- text on top
T=(lambda p: _j.load(open(p)) if os.path.exists(p) else dict(phrases=[],words=[]))(HERE_Q+'/timing.json'); NW={'$2.':2,'$2,048.':6,'37':2,'46,':2,'49,':2,'10':1}; KEY={'infinite','money.','$2.','doubles.','tails','pot.','$2,048.','moon.','moon,','sun.','everyone','earth','combined.','infinite.','half','hypnotizes','house','math.','10','37','46,','49,','heads,'}
def caps():
    out=[]
    for ph,ws in zip(T['phrases'],T['words']):
        ch=[c.split() for c in ph['cap'].split('|')]; i=0; mp=[]
        for w in [w for c in ch for w in c]: n=NW.get(w,1); mp.append((ws[i][1],ws[min(i+n-1,len(ws)-1)][2])); i+=n
        assert i==len(ws),(ph['cap'],i,len(ws)); k=0
        for c in ch: out.append([(w,*mp[k+q]) for q,w in enumerate(c)]); k+=len(c)
    return out
CAP=caps()
def run(t):   # heads in a row shown on screen (whole flips only)
    if t<12.95: return None
    if t<16.75: return min(10,sum(t>=b+.12 for b in DT))
    if t<21.25: return int(10+27*np.clip((t-17.0)/3.25,0,1)**1.0+1e-6)
    if t<24.15: return int(37+9*np.clip((t-21.45)/1.45,0,1)+1e-6)
    return int(46+3*np.clip((t-24.35)/.85,0,1)+1e-6)
def shade(c,y0,y1,a,top=True):
    if a>0: c.drawRect(skia.Rect(0,min(y0,y1),1080,max(y0,y1)),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[skia.Color(4,3,4,int(255*a)),skia.Color(4,3,4,0)])))
def fit(s,f,sz,w):
    while fnt(f,sz).measureText(s)>w: sz-=2
    return fnt(f,sz)
def overlay(c,t):
    if t<46.1: shade(c,0,620 if 4.95<t<33.2 else 300,.62 if 4.95<t<33.2 else .35); shade(c,1920,1180,.80 if t<33.2 else .55)
    if t<46.1: text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(235,215,175),.75)
    for n,ch in enumerate(CAP):
        a=ch[0][1]-.06 if n else -1; b=min(CAP[n+1][0][1]-.06 if n+1<len(CAP) else 99,ch[-1][2]+.45)
        if not a<=t<b: continue
        f=fnt('Inter-Black',80); sp=f.measureText(' '); W_=[f.measureText(w.upper()) for w,_,_ in ch]; lines=[[]]; cur=0
        for k,w in enumerate(W_):
            if cur+w>940 and lines[-1]: lines.append([]); cur=0
            lines[-1].append(k); cur+=w+sp
        pop=1+.10*(1-eo((t-a)/.18)) if n else 1; c.save(); c.translate(540,1420); c.scale(float(pop),float(pop)); y=-(len(lines)-1)*46+26
        for ln in lines:
            x=-(sum(W_[k] for k in ln)+sp*(len(ln)-1))/2
            for k in ln:
                w,s0,e0=ch[k]; on=t>=s0-.05 or n==0; key=w.lower() in KEY; text(c,w.upper(),x,y,f,(GO if key else WH) if on else (214,210,202),1 if on else .72,0,glow=.9 if key and on else 0); x+=W_[k]+sp
            y+=94
        c.restore()
    lab=fnt('Mono-Bold',36); CO=(235,225,205)
    a=fade(t,5.9,9.5,.2,.05)
    if a>0:
        n=sum(t>=b+.03 for b in BT); v=2**(n+1); z=1+.12*math.exp(-max(0,t-(BT[n-1] if n else 6.2))*9); text(c,'THE POT',540,226,lab,CO,a); c.save(); c.translate(540,356); c.scale(z,z); text(c,f'${v:,}',0,0,fnt('Inter-Black',140),GO,a,glow=.7); c.restore()
    a=fade(t,10.98,12.7,.1,.1)
    if a>0: text(c,'GAME OVER',540,330,fnt('Inter-Black',112),(255,92,70),a,glow=.0)
    n=run(t); a=max(fade(t,12.95,28.7,.2,.15),0) if n is not None else 0
    if a>0:
        text(c,'HEADS IN A ROW',540,212,lab,CO,a); text(c,str(n),540,342,fnt('Inter-Black',136),WH,a); s=f'${2**(n+1):,}'; text(c,s,540,438,fit(s,'Mono-Bold',76,960),GO,a,glow=.6); s=f'CHANCE: 1 IN {2**n:,}'; text(c,s,540,500,fit(s,'Mono-Bold',34,960),(200,196,190),a*.95)
    a=fade(t,29.0,33.15,.2,.1)
    if a>0:
        text(c,'EVERY POSSIBLE ENDING ADDS $1',540,226,lab,CO,a); k=int((t-29.1)*5.2); s=' + '.join(['$1']*max(1,min(k,7)))+(' + ...' if k>7 else ''); text(c,s,540,306,fit(s,'Mono-Bold',62,980),GO,a)
        b=fade(t,31.55,33.15,.2,.1)
        if b>0: text(c,'= INFINITY',540,408,fnt('Inter-Black',96),WH,b,glow=.6)
    a=fade(t,34.98,37.2,.12,.15)
    if a>0: text(c,'YOU WIN',540,226,lab,CO,a); text(c,'$2',540,376,fnt('Inter-Black',160),GO,a*float(t>36.05),glow=.6)
    a=fade(t,46.95,99,.5)
    if a>0: text(c,'THE RIGGED GAME',540,1010+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1082,fnt('Mono-Bold',38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1150,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t): return sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((4.95,.45,10),(16.75,.35,9),(21.25,.6,7),(24.15,.35,9),(28.85,.3,9)))
