"""106: Weird Poker, Deuce to Seven. A night circus where everything is upside down: the worst hand wins and a royal flush is dead last."""
from circus import *
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import shade
from shots_086 import ci,ease,sm
from shots_088 import burst,halo,GLD,RED,CYN
from shots_094 import pulse,basis
from shots_095 import hcard5
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','106_weird_poker_deuce_to_seven')
ROY=[(1,'h'),(13,'h'),(12,'h'),(11,'h'),(10,'h')]; BEST=[(7,'s'),(5,'d'),(4,'c'),(3,'h'),(2,'s')]; STR=[(2,'d'),(3,'s'),(4,'h'),(5,'c'),(6,'d')]; ME=[(2,'c'),(3,'d'),(4,'h'),(7,'s'),(13,'c')]
GRN=(.22,1,.05); VIEW=(V3(0,-5.6,1.7),V3(0,6,1.5))
def sc(o,cp,tg,t,fov=62,roll=0,f_=9,ap=.003,L=(),parts=(),k=1,key=1,spot=1,sh=0,ex=1.1,base=1): cp=np.asarray(cp,float)+V3(math.sin(t*88),0,math.cos(t*73))*sh; return dict(prims=np.concatenate(([TOP,bulbs(t),watchers(t,k)] if base else [])+[x for x in o if x is not None and len(x)]),cam=cam(cp,tg,fov,roll=roll),focus=f_,aperture=ap,lights=cl_(t,k,key,spot)+list(L),env=cenv(k),floor=CFL,fog=(CFG[0],tuple(v*k for v in CFG[1]),tuple(v*k for v in CFG[2])),parts=np.concatenate([motes_(t,k=k)]+[p for p in parts if len(p)]),exposure=ex,bloom=.5,vignette=.5,beam=.0006*k,beam_far=30)
def bl(t): return max(0,1-abs(((t*.33+.1)%1)-.5)*34)
def crew2(t,m=(0,0),lk=(0,0)): return [player('leo',-2.75,.7,PI/2-.25,t,m[0],lk[0],.95),player('max',2.75,.7,-PI/2+.25,t+2,m[1],lk[1],.95)]
def hand(cp,tg,ix,up=(1,)*5,g=(0,)*5,col=GLD,dim=(0,)*5,dz=-.24,s=.52,off=None,spin=(0,)*5,tint=None,sp=.27):
    o=[]
    for k,c in enumerate(ix):
        if up[k]<=0 or c is None: continue
        a=hcard5(cp,tg,k,c,up=up[k],dz=dz,s=s,sp=sp,g=g[k],col=col,off=(0,0,0) if off is None else off[k],spin=spin[k],n=len(ix)); a[0,27:30]=(np.array([1,1,1]) if tint is None else np.array(tint))*(1-.7*dim[k]); o.append(a)
    return np.concatenate(o) if o else np.zeros((0,NP),np.float32)
gc3=np.random.default_rng(29); CFP=gc3.uniform(-1,1,(420,3)); CFE=gc3.uniform(-3,3,(420,3)); CFC=np.array([(.85,.05,.08),(.95,.62,.12),(.20,.05,.45),(.05,.50,.45),(.9,.86,.78)])[gc3.integers(0,5,420)]
def confetti(t,t0,c=(0,4,1),up_=7,n=420,life=3.5,fallv=1.4):
    w=t-t0
    if not 0<w<life: return np.zeros((0,NP),np.float32)
    v=CFP[:n]*[3.6,2.6,0]; h=(CFP[:n,2]*.5+.75)*up_; q=np.asarray(c)+v*(1-np.exp(-w*1.8))[...,None] if False else np.asarray(c)+v*(1-math.exp(-w*1.8)); q=q+np.stack([.2*np.sin(w*4+CFE[:n,0]*3),0*h,h*(1-math.exp(-w*3))/1.6-fallv*w*w*.55],1); m=q[:,2]>CZ; a=solid(0,q,1,eul(*(CFE[:n]*(1+w*1.7)).T),(1,1,1),.5); a[:,13]=.075; a[:,14]=.045; a[:,15]=.006; a[:,27:30]=CFC[:n]; return a[m]
# ---- A: the best hand comes last (0 to 4.5)
def shotA(t):
    q=float(eo(np.clip((t-.05)/.95,0,1),3)); cp=lerp(V3(.7,2.4,4.4),VIEW[0],q); tg=lerp(V3(0,8.4,3.95),VIEW[1],q); la=ease(t,3.42,3.60); w=max(0,t-3.55); g=[ease(t,.85+.05*k,1.0+.05*k)*pulse(t)*(1-.3*la) for k in range(5)]; of=[(0,0,-.10*la*abs(k-2)-.05*la) for k in range(5)]
    return sc([jester(t,blink=1-float(eo((t+.05)/.18)),jaw=.25+.75*la*(.55+.45*abs(math.sin(t*13))),narrow=.35+.5*la,lean=.45*la,yaw=.10*math.sin(t*13)*la,roll=.16*math.sin(t*6)*la,glow=1+.4*la,Rr=tuple(lerp(V3(3.0,3.6,0),V3(1.75,1.6,2.35),la)),ur=0,cr=.2),hand(cp,tg,ROY,[float(eo((t-.12-.05*k)/.35)) for k in range(5)],g,RED if t>3.5 else GLD,[.35*la]*5,off=of,dz=-.16)]+crew2(t,(1 if t<3.5 else -1,1)),cp,tg,t,62,.015*math.sin(t),lerp(5.8,8.8,q),.0035,sh=.03*la*max(0,1-w*1.5))
# ---- B: the fairground and the title (4.5 to 6.15), then the world turns over (6.15 to 9.3)
def shotB(t):
    if t<6.15:
        s=(t-4.5)/1.65; cp=lerp(V3(-9,-25,1.0),V3(-3.5,-16.5,2.6),s); tg=V3(0,10,10.2); o=[tentout((-1,10,CZ),1.7),tentout((17,27,CZ),1.25,(PUR,GO_)),tentout((-21,30,CZ),1.2,(TEA,CRM)),ferris((14,36,12.5),9.5,t),balloons(np.array([(-6.5+.8*k,0+.5*(k%2),1.6+.7*(k%3)+.6*s) for k in range(5)]+[(5.4+.7*k,-1+.5*(k%2),1.8+.6*(k%3)+.6*s) for k in range(5)]),CFC[:10],1.6)]
        return dict(prims=np.concatenate(o),cam=cam(cp,tg,60,roll=.12-.12*s),focus=26,aperture=.0008,lights=[light((-30,-30,40),4,(.45,.55,1),7000),light((-1,-5,3),1,(1,.55,.22),260),light((12,2,6),1,(1,.25,.3),300)],env=cenv(.8),floor=CFL,fog=CFG,parts=nstars(t,1.6),exposure=1.1,bloom=.55,vignette=.5)
    fl=float(eio(np.clip((t-6.78)/.75,0,1))); wn=ease(t,8.0,8.3); la=ease(t,7.3,7.5); cp=lerp(V3(0,-5.6,1.7),V3(0,-6.2,1.9),fl); tg=V3(0,6,1.5+.35*fl); g=np.random.default_rng(12); n=90; u=t-6.9; pr=g.uniform(-1,1,(n,3)); z=5.8-(np.maximum(0,u)*g.uniform(1.5,3.4,n)+g.uniform(0,7,n))%8.5; P=np.stack([pr[:,0]*3.6,2.8+pr[:,1]*2.6,z],1); E=pr*3+t*np.array([1.5,1.1,.6]); m=(u>0)&(z>CZ+.1); o=[jester(t,jaw=.4+.6*la*abs(math.sin(t*11)),narrow=.5,roll=.12*math.sin(t*4),L=(-2.7,3.2,2.6),Rr=(2.7,3.2,2.6),ul=1,ur=1)]+crew2(t,(1,1))
    if m if isinstance(m,bool) else m.any(): o+=[cards(P[m][::2],eul(*E[m][::2].T),g.integers(0,52,n)[m][::2],.80,.02),coins(P[m][1::2],eul(*E[m][1::2].T),.20)]
    if wn>.02: cpf=cp; o.append(hand_flip(cp,tg,BEST,wn,pulse(t)))
    return sc(o,cp,tg,t,62,PI*fl+.02*math.sin(t),8.8,.0025)
def hand_flip(cp,tg,ix,up,g):   # stays upright on screen while the world hangs upside down
    s_,f,u=basis(cp,tg); s2,u2=-s_,-u; M=np.stack([s2,f,u2],1); M[:,0]=s2; o=[]
    for k,c in enumerate(ix): a=k-2; p=np.asarray(cp)+f*(2.75-.03*k)+s2*(a*.27)+u2*(.34-.028*a*a+1.6*(1-up)); R=np.stack([s2,f,u2],1)@RX@rot('z',np.array(-.09*a)); o+=[cards([p],R[None],[ci(*c)],.52,.010),halo(p,R,.52,GLD,2*g*up,.02)]
    return np.concatenate(o)
# ---- C: five secret cards, one swap (9.3 to 14.6)
def shotC(t):
    cp,tg=V3(0,-5.6,1.7),V3(0,6,1.55); up=[float(eo((t-9.95-.09*k)/.34)) for k in range(5)]; bad=ease(t,12.2,12.45); w=t-12.72; ix=list(ME); off=[(0,0,0)]*5; sp=[0]*5; g=[.22,.22,.22,.22,max(.22,bad*pulse(t))]; nw=np.clip((t-13.18)/.42,0,1); o=[]
    if w>0: q=np.clip(w/.42,0,1); e=q*q*(3-2*q); tgp=V3(1.9,2.6,2.6)-(cp+V3(.54,2.75,-.35)); off[4]=tuple(tgp*e+V3(0,0,.6*math.sin(PI*e))); sp[4]=5*e
    if nw>0: ix[4]=(9,'d'); e=float(eo(nw)); off[4]=tuple((V3(-1.9,2.6,2.6)-(cp+V3(.54,2.75,-.35)))*(1-e)+V3(0,0,.5*math.sin(PI*e))); sp[4]=5*(1-e); g[4]=.22
    if .42<w and nw<=0: up[4]=0
    on=ease(t,13.68,13.85); ca=ease(t,12.4,12.7)*(1-ease(t,13.5,13.9)); return sc([jester(t,narrow=.35+.4*on,blink=bl(t),look=.4*math.sin(t*1.7),jaw=.25+.3*on,L=tuple(lerp(V3(-3.0,3.6,0),V3(-1.9,2.7,2.3),ca)),Rr=tuple(lerp(V3(3.0,3.6,0),V3(1.9,2.7,2.3) if t<14 else V3(1.6,2.6,2.4),max(ca,on))),ul=float(ca>.5)*1 if False else 0),hand(cp,tg,ix,up[:4]+[0],g,GLD,off=off,spin=sp),hand(cp,tg,ix,[0]*4+[up[4]],g,RED if bad>.01 and nw<=0 else GLD,off=off,spin=sp)]+crew2(t),cp,tg,t,62,.012*math.sin(t),8.8,.003)
# ---- D: pairs, straights, flushes, aces: poison (14.6 to 21.4)
PZ=[([(8,'s'),(8,'h'),(5,'c'),(3,'d'),(2,'s')],14.70,15.40,16.0,(0,1)),([(9,'d'),(8,'c'),(7,'h'),(6,'s'),(5,'d')],15.90,16.60,17.2,range(5)),([(13,'c'),(10,'c'),(7,'c'),(4,'c'),(2,'c')],17.10,17.74,18.4,range(5)),([(1,'s'),(7,'d'),(4,'c'),(3,'h'),(2,'d')],18.35,20.40,21.6,(0,))]
def shotD(t):
    cp,tg=V3(.25*math.sin(t*.6),-5.2,1.8),V3(0,6,1.55); o=[]; pr=[]; pz=0
    for q,(ix,a,b,e,hot) in enumerate(PZ):
        if not a<=t<e+.0: continue
        v=float(eo((t-a)/.28)); d=ease(t,b,b+.14); pz=max(pz,d); m=max(0,t-b-.16)
        for k,c in enumerate(ix):
            x=(k-2)*.74; h=k in hot; big=1.12+(.38*ease(t,18.75,19.1) if q==3 and k==0 else 0); p=V3(x,1.2-.03*k-(.45*(big-1.12)/.38 if q==3 and k==0 else 0),1.25-.05*(k-2)**2+3.2*(1-v)+.03*math.sin(t*3+k)); 
            if h: p=p+V3(.05*math.sin(t*50+k)*d,0,-1.0*m*m*(1.5+.3*k)); 
            R=rot('y',np.array(-.06*(k-2)*-1))@RX@rot('z',np.array(0)) if False else RX@rot('z',np.array(-.07*(k-2)+(.8*m*(-1)**k if h else 0))); a_=cards([p],R[None],[ci(*c)],big,.015); f=d if h else 0; a_[:,27:30]=np.array([1,1,1])*(1-f)+np.array([.38,.95,.22])*f
            if not h: a_[:,27:30]=1-.45*ease(t,a+.3,a+.5)
            o.append(a_); 
            if h: o.append(halo(p,R,big,GLD if d<.5 else GRN,(1.4+1.2*d)*ease(t,a+.25,a+.4)*pulse(t),.035))
        g=np.random.default_rng(q); n=520; u=(g.uniform(0,1,n)+t*.9)%1; hx=np.array([ (k-2)*.74 for k in hot])[g.integers(0,len(list(hot)),n)]; pr.append(pts(np.stack([hx+g.normal(0,.22,n)+.16*np.sin(u*7+hx*3+t*2),1.05+g.normal(0,.12,n),1.0+u*2.3-.3],1),.050,np.array([.30,1.5,.10])*(.55*d*(1-u))[:,None])) if d>.02 else None
        pr.append(burst(V3(0,1.0,1.2),t,b,(.5,2.4,.2),260,3.6,q,.7,2,.022,1))
    return sc([jester(t,narrow=.45,jaw=.35+.55*pz*abs(math.sin(t*10)),blink=bl(t),look=.2*math.sin(t*2),roll=.08*math.sin(t*3))]+o,cp,tg,t,60,.012*math.sin(t),6.4,.0035,[light((0,.2,2.6),.4,(.35,1,.15),13*pz+.01,shadow=False),light((0,-2.6,3.2),.4,(1,.86,.7),16)],pr)
# ---- E: the perfect hand lives in a garbage can (21.4 to 26.1)
def can(p,lid=0,s=1): 
    p=np.asarray(p,float); o=[C_((0,0,.85),(.78,.78,.85),(.34,.36,.40),.32,.85),C_((0,0,1.70),(.86,.86,.05),(.46,.48,.52),.25,.9),C_((0,0,1.72),(.74,.74,.04),(.01,.01,.012),.9)]
    for k in range(18): a=k*2*PI/18; o.append(C_((math.cos(a)*.78,math.sin(a)*.78,.85),(.035,.035,.78),(.46,.48,.52),.3,.9))
    for z in(.35,1.25): o.append(C_((0,0,z),(.82,.82,.05),(.46,.48,.52),.3,.9))
    L=[C_((0,0,0),(.88,.88,.06),(.46,.48,.52),.25,.9),E_((0,0,.06),(.70,.70,.16),(.42,.44,.48),.25,.9),C_((0,0,.26),(.16,.05,.06),(.30,.32,.35),.3,.9)]; l=turn(np.concatenate(L),eul(.4*lid,2.6*lid,.5*lid)); o.append(shift(l,(1.5*lid,.3*lid,1.80+2.6*lid-3.6*lid*lid*.55))); return shift(scale(np.concatenate(o),s),p)
def shotE(t):
    ld=float(np.clip((t-21.95)/.8,0,1.25)); T0=(22.58,22.95,23.28,23.60,23.93); o=[podium((0,3.2,CZ),1.25),can((0,3.2,CZ+.80),ld,.92)]; pr=[]; al=ease(t,24.65,24.9); 
    for k,c in enumerate(BEST):
        v=float(eo((t-T0[k]+.08)/.42)); 
        if v<=0: continue
        p1=V3((k-2)*.72,2.0-.04*k,1.86-.10*(k-2)**2+.03*math.sin(t*2.4+k)); p=lerp(V3(0,3.2,.55),p1,v)+V3(0,0,1.0*math.sin(PI*v)*(1-v)); R=RX@rot('z',np.array(-.10*(k-2)+6*(1-v))); o+=[cards([p],R[None],[ci(*c)],1.08*(.35+.65*v),.015),halo(p,R,1.08*(.35+.65*v),GLD,(.7+.35*al)*v*pulse(t),.035)]; pr.append(burst(V3(0,3.0,.7),t,T0[k]-.05,(2.6,1.5,.4),70,3.6,k,.8,4,.018,1.4))
    o.append(confetti(t,25.08,(0,3.0,.6),7)); s=ease(t,21.4,25.5); return sc([jester(t,narrow=.25,jaw=.3+.6*ease(t,25.0,25.2)*abs(math.sin(t*11)),blink=bl(t),look=0,L=(-3.1,4.6,1.4),Rr=(3.1,4.6,1.4),ul=1,ur=1)]+o,lerp(V3(-1.0,-4.9,1.2),V3(.5,-4.6,1.7),s),V3(0,6,1.45),t,60,.015*math.sin(t),7,.0035,[light((0,-1.5,6.5),.4,(1,.86,.55),48,(0,3,1),24,13,.02),light((0,1.0,2.2),.4,(1,.7,.25),1.6*ease(t,22.6,23.4)+.01,shadow=False)],pr)
# ---- F: the straight goes into the cannon (26.1 to 31.1)
def shotF(t):
    z=ease(t,28.8,29.8); bm=30.08; w=t-bm; T0=(26.45,26.73,27.05,27.39,27.71); rd=ease(t,29.45,29.65); ld=ease(t,29.68,29.98); o=[]; cpos=V3(0,3.6,-.55); rc=.55*math.exp(-max(0,w)*5)*(w>0); el=.34; fd=V3(0,-math.cos(el),math.sin(el)); mz=cpos+fd*1.45*1.25
    o.append(cannon(cpos-fd*rc,0,el,1.25)); pr=[]
    for k,c in enumerate(STR):
        v=float(eo((t-T0[k]+.06)/.34)); 
        if v<=0: continue
        p1=V3((k-2)*.68,1.2-.04*k,1.95-.06*(k-2)**2+.03*math.sin(t*2.4+k)+2.4*(1-v)); R=RX@rot('z',np.array(-.07*(k-2))); s=1.0; col=GLD if rd<.5 else RED; h=1.5*ease(t,27.9,28.2)*pulse(t)+.3*rd
        if ld>0 and w<=0: p1=lerp(p1,mz+V3(0,.15,.1),ld); s=1.0*(1-.55*ld); h*=(1-ld)
        if w>0: d=V3((k-2)*.55,-8.5,.9+.25*math.sin(k*2)); p1=mz+d*w*1.15-V3(0,0,1.2*w*w); s=.8; R=eul(w*9*(-1)**k,w*7,w*5+k)@RX; h=0
        if w>.85: continue
        a=cards([p1],R[None],[ci(*c)],s,.015); a[:,27:30]=np.array([1,1,1])*(1-rd)+np.array([1,.52,.46])*rd; o.append(a); o.append(halo(p1,R,s,col,h,.035)) if h>.02 else None
    if 0<w<1.6: o.append(puffs_(mz,w)); pr+=[burst(mz,t,bm,(3.4,1.6,.4),620,8,3,.9,3,.030,1.2),haze_(mz,w)]
    o.append(confetti(t,bm+.02,mz-V3(0,1.2,0),6,260,2,2.0)); la=ease(t,30.2,30.4); cp=lerp(V3(-.6,-5.0,1.6),V3(.2,-5.4,1.1),z); return sc([jester(t,narrow=.35+.4*rd,jaw=.3+.7*la*abs(math.sin(t*12)),blink=bl(t),lean=.3*la,L=(-2.9,3.9,.4),Rr=(2.9,3.9,.4))]+o,cp,V3(0,6,1.5),t,60,.012*math.sin(t),6.6,.0035,[light(tuple(mz-V3(0,.8,-.3)),.4,(1,.6,.2),260*math.exp(-max(0,w)*9)*(w>0)+.01,shadow=False)],pr,sh=.10*math.exp(-max(0,w)*4)*(w>0))
def haze_(c,w): g=np.random.default_rng(8); n=70; d=g.normal(0,1,(n,3))*[1.1,.7,.8]; o=1-math.exp(-w*3); return pts(np.asarray(c)+d*o*1.1+np.array([0,0,.9])*w,.42,np.tile(np.array([.115,.075,.085])*max(0,1-w/1.5)*min(1,w*6),(n,1)))
def puffs_(c,w):   # a cartoon burst: fire inside, creamy smoke outside, breaking into small curls
    g=np.random.default_rng(5); n=210; d=g.normal(0,1,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; d=d*(g.uniform(.25,1,n)**.5)[:,None]*[1.25,.9,.95]-[0,.5,0]; o=1-math.exp(-w*4.2); p=np.asarray(c)+d*o*1.55+np.array([0,0,.55])*w+.12*np.sin(w*3+d*9); r=g.uniform(.10,.30,n)*min(1,w*9)*np.clip(1.15-w/(.20+.26*g.uniform(0,1,n)),0,1)**.8; m=r>.012; k=np.clip(1-np.linalg.norm(d,axis=1)*.6-w*2.2,0,1)[:,None]
    a=solid(1,p,1,None,(.90,.80,.74),.95); a[:,27:30]=np.array([.90,.80,.76])*(1-k)+np.array([1,.45,.08])*k; a[:,32]=(2.4*k)[:,0]; a[:,13]=a[:,14]=a[:,15]=r; return a[m]
# ---- G: only a five (31.1 to 35.5)
def shotG(t):
    cp,tg=V3(.2*math.sin(t*.7),-5.6,1.75),V3(0,6,1.55); T0=(32.1,32.4,32.74,33.1); u=[float(eo((t-a+.08)/.32)) for a in T0]; nd=ease(t,33.95,34.2); ix=ME[:4]; g=[.9*ease(t,a,a+.15)*pulse(t)*(1-.5*nd) for a in T0]; o=[hand(cp,tg,[ix[0],ix[1],ix[2],None,ix[3]],[u[0],u[1],u[2],0,u[3]],[g[0],g[1],g[2],0,g[3]],GLD)]
    s_,f,uu=basis(cp,tg); M=np.stack([s_,f,uu],1); p=cp+f*2.70+s_*.27+uu*(-.24-.028+.05*nd); R=M@RX@rot('z',np.array(-.09)); fr=solid(0,[p],(CW/2*.52,CH/2*.52,.006),R[None],(.05,.02,.06),.4); fr[:,16]=.03; o+=[fr,halo(p,R,.52,CYN,(.5+2.0*nd)*ease(t,31.6,31.9)*pulse(t,11),.022)]
    gh=cards([V3(0,4.2,3.15)+V3(0,0,.08*math.sin(t*2)+3*(1-nd))],(rot('z',np.array(t*1.8))@RX)[None],[ci(5,'h')],1.5,.03); return sc([jester(t,narrow=.4,jaw=.3,blink=bl(t),look=.15,L=(-2.9,3.9,.9),Rr=(2.9,3.9,.9),ul=1,ur=1),o[0]]+o[1:]+([gh] if nd>.02 and False else [])+crew2(t),cp,tg,t,62,.012*math.sin(t),8.8,.003)
# ---- H: the wheel of 47 (35.5 to 38.4), then a hundred balloons (38.4 to 41.3)
gH=np.random.default_rng(23); _d=[(r,s) for r in range(1,14) for s in 'shdc' if (r,s) not in ME]; _n=[c for c in _d if c[0]!=5]; _f=[c for c in _d if c[0]==5]; _n=[_n[i] for i in gH.permutation(len(_n))]; WH_=[]
for q in range(47): WH_.append(_f.pop() if q in(3,15,26,38) else _n.pop())
assert len(WH_)==47 and len(set(WH_))==47 and sum(c[0]==5 for c in WH_)==4 and not set(WH_)&set(ME)
F5=np.array([c[0]==5 for c in WH_],float)
gB=np.random.default_rng(91); POP=np.zeros(100,bool); POP[gB.permutation(100)[:91]]=True; BPX=np.stack([(np.arange(100)%10-4.5)*.66,np.full(100,6.2)+.25*(np.arange(100)%2),4.9-(np.arange(100)//10)*.66],1); BPT=39.02+gB.uniform(0,1.0,100); BCO=np.array([(.85,.04,.07),(.95,.55,.08),(.28,.05,.62),(.04,.52,.46),(.10,.25,.85)])[gB.integers(0,5,100)]
def shotH(t):
    if t<38.4:
        a=7.5*(1-np.clip((38.25-t)/2.75,0,1)**2.0)+.05; l=F5*ease(t,35.95,36.15)*pulse(t); rd=ease(t,37.3,37.55); o=[fortune((0,5.2,2.2),float(a),[ci(*c) for c in WH_],l,t=t)]; n=47; th=PI/2-np.arange(n)*2*PI/n+a; Rr=np.stack([rot('y',np.array(PI/2-q)) for q in th])@RX; P=np.array([0,5.2,2.2])+np.stack([np.cos(th)*3.05,0*th-.13,np.sin(th)*3.05],1); m=F5<.5
        h=solid(0,P[m],(CW/2*.60+.022,CH/2*.60+.030,.010),Rr[m],RED,.5); h[:,32]=1.7*rd; h[:,16]=.03; o.append(h) if rd>.02 else None; o+=[B_x((0,4.9,6.0),(.16,.10,.42),GO_,.2,1),E_((0,4.85,5.62),(.12,.10,.22),RED,.3,0,.6),C_((0,5.4,.2),(.30,.24,2.0),CRM,.5)]; return sc(o,V3(.5*math.sin(t*.8),-5.3,2.1),V3(0,6,1.55),t,62,.02*math.sin(t),9.0,.002,[light((0,.5,5.5),.6,(1,.85,.65),42)])
    w=t-BPT; al=(~POP)|(w<0); u=np.clip((t-38.4-.004*np.arange(100))/.35,0,1); P=BPX+np.stack([.05*np.sin(t*1.7+np.arange(100)),0*u,.06*np.sin(t*2.1+np.arange(100)*1.3)-5*(1-(1-(1-u)**3))],1); c=BCO.copy(); sp=~POP; q=ease(t,40.1,40.3); c[sp]=c[sp]*(1-q)+np.array([1,.55,.08])*q; o=[balloons(P[al],c[al],.88,t)]; pr=[]
    for k in np.where(POP&(w>0)&(w<.45))[0]: pr.append(burst(P[k]-V3(0,.2,0),t,BPT[k],tuple(2.6*BCO[k]+.2),22,2.6,int(k),.45,5,.030,1))
    g=E_(P[sp],(.38,.05,.44),(1,.58,.12),.5,0,2.0*q); g[:,2]+=.38; o.append(g) if q>.02 else None
    return sc([jester(t,narrow=.4,jaw=.4+.5*abs(math.sin(t*9)),L=(-3.4,4.2,.2),Rr=(3.4,4.2,.2))]+o,V3(.4*math.sin(t*.8),-4.4,1.9),V3(0,6,1.45),t,60,.015*math.sin(t),10.4,.002,[light((0,-1,4),.6,(1,.88,.75),60)],pr)
# ---- I: beautiful cards are the trap (41.3 to the end)
DK=45.4
def shotI(t):
    if t>=DK:
        u=t-DK; op=float(eo((u-.18)/.40)); bl_=sm(47.05,47.14,t)*(1-sm(47.2,47.34,t)); gr=ease(t,DK+.55,DK+1.05); K=jhead((0,0,0),t,1.2*op,max(1-op,bl_),.55+.12*math.sin(t*5)*gr,.30*sm(46.4,47.0,t),.75,1,0,.06,.05,teeth=.55*gr+1e-3); cp=V3(0,-10.6+.12*u,.35); return dict(prims=K,cam=cam(cp,V3(0,0,.12),48),focus=9.8,aperture=.001,lights=[light((-7,6,8),1,(.45,.20,1),500),light((7,6,7),1,(1,.16,.12),460),light((0,-3,-5),.7,(.25,1,.1),1.4)],env=env((.0015,.0006,.002),(.002,.0008,.0015),(),.4),fog=None,parts=motes_(t,90,(0,-3,.3),(3,2,4),.35),exposure=1.15,bloom=.6,vignette=.4)
    tr=43.42; bar=float(ei(np.clip((t-tr+.34)/.34,0,1),2)); z=ease(t,43.95,44.75); dn=ease(t,45.05,45.37); cp=lerp(V3(-.6,-4.6,1.7),V3(0,1.9,3.8),z); tg=lerp(V3(0,6,1.45),V3(0,8.7,3.85),z); o=[podium((0,2.8,CZ),1.7,PUR)]; hz=.62
    for k,c in enumerate(ROY): p=V3((k-2)*.66,2.35-.04*k,hz-.05*(k-2)**2+.03*math.sin(t*2.2+k)); R=RX@rot('z',np.array(-.10*(k-2))); o+=[cards([p],R[None],[ci(*c)],1.15,.015),halo(p,R,1.15,GLD if t<tr else RED,(1.2+.8*ease(t,42.3,42.6))*pulse(t),.035)]
    dz=6.5*(1-bar); 
    if t>tr-.36:
        for k in range(9): x=(k-4)*.52; o+=[C_((x,1.45,.65+dz),(.055,.055,1.55),GO_,.25,1),C_((x,3.6,.65+dz),(.055,.055,1.55),GO_,.25,1)]
        for z_ in(-.85,2.15): o+=[B_x((0,2.5,z_+dz),(2.25,1.2,.09),CRD,.4,0,0,.5)] if z_>0 else [B_x((0,1.45,z_+dz),(2.25,.10,.09),CRD,.4,0,0,.5)]
    ha=ease(t,42.9,43.2); return sc([jester(t,narrow=.35+.5*z,jaw=.3+.6*ease(t,43.45,43.6)*(.5+.5*abs(math.sin(t*9))),blink=bl(t) if t<43 else 0,look=.0,roll=.14*z,L=(-3.0,3.8,.6),Rr=tuple(lerp(V3(3.0,3.8,.6),V3(2.7,3.6,2.9),ha*(1-z)))),*o],cp,tg,t,60,.015*math.sin(t),lerp(7,5.6,z),.0035,[light((0,-1.6,5.5),.4,(1,.86,.6),110*(1-dn),(0,2.6,.5),24,13,.02)],[burst(V3(0,1.5,-.8),t,tr,(2.6,1.4,.4),320,4.5,2,.8,4,.022,.7)],k=1-.95*dn,sh=.05*max(0,1-abs(t-tr-.05)*4))
TOTAL=48.6
SHOTS=[(0,4.5,shotA),(4.5,6.15,shotB),(6.15,9.3,shotB),(9.3,14.6,shotC),(14.6,21.4,shotD),(21.4,26.1,shotE),(26.1,31.1,shotF),(31.1,35.5,shotG),(35.5,38.4,shotH),(38.4,41.3,shotH),(41.3,45.4,shotI),(45.4,TOTAL,shotI)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotI
CP=Caps(HERE_Q+'/timing.json','royal flush best dead last deuce seven upside down worst wins five once poison pairs straights flushes aces highest hurt perfect four three two six garbage better straight boom lose forty ninety hundred beautiful trap clown knew',{}); RD=(255,84,66); GN=(150,255,90); BL=(120,225,255)
def overlay(c,t):
    if t<DK+.02: shade(c,0,330,.55); shade(c,1920,1180,.62); text(c,'THE RIGGED GAME',540,80,fnt('Mono-Bold',28),(248,236,232),.8)
    CP.draw(c,t,col=dict(dead=RD,last=RD,poison=GN,lose=RD,boom=RD,trap=RD,hurt=GN))
    B=lambda z: fnt('Inter-Black',z); M_=lambda z: fnt('Mono-Bold',z); CO=(250,238,228)
    def lab(a0,a1,s,y=212,z=110,col=GO,sub=None,g=.7):
        a=fade(t,a0,a1,.07,.06)
        if a>0:
            text(c,s,540,y,B(z),col,a,glow=g)
            if sub: text(c,sub,540,y+64,M_(42),CO,a)
    a=fade(t,-1,.85,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,172,M_(50),GO,a,glow=.4)
    lab(.9,2.7,'ROYAL FLUSH!',z=112); lab(3.52,4.48,'DEAD LAST',z=124,col=RD)
    a=fade(t,5.0,6.14,.08,.05)
    if a>0: text(c,'DEUCE',540,340,fnt('Playfair-Black',172),GO,a,glow=.8); text(c,'TO SEVEN',540,480,fnt('Playfair-Black',148),GO,a,glow=.8)
    lab(6.95,7.95,'UPSIDE DOWN',z=112); lab(8.05,9.28,'WORST HAND WINS',z=84)
    lab(10.0,12.2,'5 SECRET CARDS',z=92); lab(12.55,13.65,'SWAP',z=140,col=BL); lab(13.7,14.55,'ONLY ONCE',z=120,col=RD)
    lab(14.95,15.38,'PAIR',z=140); lab(15.4,15.9,'POISON',z=140,col=GN); lab(15.95,16.57,'STRAIGHT',z=126); lab(16.6,17.1,'POISON',z=140,col=GN); lab(17.15,17.7,'FLUSH',z=140); lab(17.74,18.3,'POISON',z=140,col=GN); lab(18.75,20.35,'ACE = HIGHEST',z=100); lab(20.42,21.35,'POISON',z=140,col=GN)
    lab(21.85,24.95,'PERFECT HAND',z=102); lab(25.05,26.05,'PURE GARBAGE',z=102,col=GN)
    lab(27.95,29.4,'EVEN BETTER?',z=104); lab(29.45,30.05,'STRAIGHT!',z=124,col=RD); lab(30.12,31.05,'BOOM',z=170,col=RD)
    lab(31.9,33.6,'SO CLOSE',z=124); lab(34.0,35.45,'YOU NEED A 5',z=108,col=BL)
    lab(35.95,37.25,'4 SAVE YOU',z=118); lab(37.32,38.38,'43 DO NOT',z=122,col=RD); lab(39.2,41.25,'MISS 91 IN 100',z=94,col=RD)
    lab(42.35,43.4,'BEAUTIFUL',z=122); lab(43.46,44.05,'TRAP!',z=170,col=RD)
    a=fade(t,46.1,99,.45)
    if a>0: text(c,'THE RIGGED GAME',540,1386+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1458,M_(38),(248,236,228),a); text(c,'Education only. Not gambling advice. 18+',540,1526,fnt('Inter-Bold',30),(204,190,188),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((3.5,.2,10),(4.5,.15,12),(6.15,.12,12),(9.3,.12,12),(14.6,.1,12),(15.4,.12,12),(16.6,.12,12),(17.74,.12,12),(20.4,.12,12),(21.4,.1,12),(26.1,.1,12),(30.08,.55,8),(31.1,.1,12),(35.5,.1,12),(38.4,.12,12),(41.3,.1,12),(43.42,.25,9))))
def flashcol(t): return (255,238,214)
