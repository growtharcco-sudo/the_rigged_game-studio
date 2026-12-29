"""A night circus: striped big top, watching eyes in the dark, a giant evil jester, a wheel with 47 cards, balloons and a cannon."""
from snow import *
from dragon import _tube
CZ=-1.75; CRD=(.62,.018,.030); CRM=(.82,.72,.54); PUR=(.145,.020,.30); TEA=(.010,.30,.27); GLB=(.86,.84,.80); PORC=(.86,.82,.78)
CFL=np.array([1,.235,.110,.070,.85,0,CZ,1.2,0,0,0,0],np.float32); CFG=(.0085,(.105,.030,.095),(.040,.012,.040))
def cenv(k=1): return env((.030*k,.010*k,.040*k),(.060*k,.018*k,.040*k),[((-.3,-.85,.6),26,(1.2*k,1.0*k,.9*k),.2),((-1,.1,.3),20,(.5*k,.25*k,1.8*k),.2),((1,.2,.3),20,(1.9*k,.5*k,.25*k),.2)],.5)
def cl_(t=0,k=1,key=1,spot=1): return [light((-4.2,-5.2,6.2),.7,(1,.86,.72),92*k*key),light((-8,8,8),1,(.35,.20,1),330*k),light((8,8,7),1,(1,.28,.14),300*k),light((-6.5,-1,17),.6,(1,.78,.45),1500*spot*k,(-1.2+.8*math.sin(t*.7),9,1.5),15,6,.014),light((6.5,-1,17),.6,(.55,.55,1),1500*spot*k,(1.2+.8*math.sin(t*.8+2),9,2.5),15,6,.014)]
def bigtop():
    o=[]; A=V3(0,13,25); n=44
    for k in range(n):
        a=(k+.5)*2*PI/n; b=V3(math.sin(a)*23,13+math.cos(a)*23,11.5); d=b-A; L=np.linalg.norm(d); f=d/L; s=V3(math.cos(a),-math.sin(a),0); u=np.cross(f,s); R=np.stack([s,f,u],1); 
        for q in range(3): u0=(q+.5)/3; o.append(B_x(A+d*u0,(23*PI/n*(u0+.17)*1.02,L/6*1.03,.06),CRD if k%2 else CRM,.85,R=R,r=.01))
        if math.cos(a)>-.75: w=23*PI/n; p=V3(math.sin(a)*22.6,13+math.cos(a)*22.6,4.6); o.append(C_(p,(w*1.02,.75,6.6),PUR if k%2 else CRD,.8,R=rot('z',np.array(-a)))); o.append(B_x(p+V3(0,0,6.6),(w,.8,.42),GO_,.35,1,R=rot('z',np.array(-a))))
    for k in range(34):   # ring curb
        a=k*2*PI/34; o.append(B_x((math.sin(a)*8.2,7+math.cos(a)*8.2,CZ+.28),(.76,.34,.30),CRD if k%2 else CRM,.45,0,0,.5,R=rot('z',np.array(-a)),r=.08))
        if k%2: o.append(E_((math.sin(a)*8.2,7+math.cos(a)*8.2,CZ+.66),(.10,.10,.10),(1,.62,.22),.4,0,2.6))
    for s in(-1,1): o+=[C_((s*9.6,14,8),(.28,.28,10),CRM,.4),*[C_((s*9.6,14,z),(.31,.31,.42),CRD,.4) for z in np.arange(-1,17,1.7)]]
    return np.concatenate(o)
def bulbs(t):   # strings of lights
    o=[]
    for q in range(10):
        a=(q-4.5)*.30; A=V3(0,13,23); b=V3(math.sin(a)*21,13+math.cos(a)*21,11.0); u=np.linspace(.12,1,15); P=A+(b-A)*u[:,None]; P[:,2]-=np.sin(u*PI)*2.2; e=E_(P,(.13,.13,.15),(1,1,1),.5); c=np.array([(1,.55,.16),(1,.12,.10),(.25,.55,1),(.30,1,.35)]); i=(np.arange(15)+q)%4; e[:,27:30]=c[i]; e[:,32]=1.0+1.6*(np.sin(t*5+np.arange(15)*1.6+q)>0); o.append(e)
    return np.concatenate(o)
ge_=np.random.default_rng(19); EYA=np.array([(a,r,z) for r,z in((13.6,.2),(15.2,1.5),(16.8,2.8),(18.4,4.1)) for a in np.arange(-1.25,1.26,1.45/r)]); EYP=ge_.uniform(0,6.3,len(EYA)); EYC=ge_.integers(0,3,len(EYA))
def watchers(t,k=1):   # an audience of nothing but eyes
    a,r,z=EYA.T; bl=(np.sin(t*.9+EYP*5)>-.96); o=[]; B=solid(1,np.stack([np.sin(a)*r,9+np.cos(a)*r,CZ+.3+z],1),(.36,.30,.62),None,(.018,.010,.022),.8); o.append(B)
    for s in(-1,1): p=np.stack([np.sin(a)*(r-.30)+s*.12*np.cos(a),9+np.cos(a)*(r-.30)-s*.12*np.sin(a),CZ+.62+z+.04*np.sin(t*2+EYP)],1); e=solid(1,p,(.060,.045,.045),None,(1,1,1),.4); e[:,27:30]=np.array([(1,.85,.30),(.45,1,.25),(1,.35,.15)])[EYC]; e[:,32]=2.0*k*bl; o.append(e)
    return np.concatenate(o)
TOP=bigtop()
def jhead(pos,t=0,glow=1,blink=0,jaw=.3,look=0,narrow=.3,size=1,yaw=0,pitch=0,dark=1,hat=1,eye=(.22,1,.05),roll=0,teeth=0):
    """porcelain mask, a grin from ear to ear, a three-horned hat with bells. faces -y. teeth: extra glow on the grin"""
    D=lambda c: tuple(v*dark for v in c); W,BK=D(PORC),(.012,.006,.012); o=[E_((0,.05,.12),(1.14,.92,1.30),W,.22,0,0,1),E_((0,-.18,-.86),(.62,.62,.62),W,.22,0,0,1),E_((0,.35,.25),(1.24,1.0,1.28),D(PUR),.7)]
    for s in(-1,1):
        o+=[E_((s*.45,-.74,.32),(.265,.20,.56),BK,.5),E_((s*.45,-.90,.30),(.235,.10,.165*(1-.94*blink)),eye,.35,0,2.0*glow),E_((s*.45+.07*look,-.985,.30),(.045,.03,.135*(1-.92*blink)),(.004,.012,.004),.4),E_((s*.76,-.62,-.22),(.26,.16,.24),D((.80,.05,.07)),.3,0,0,1),E_((s*.45,-.86,-.30),(.055,.05,.19),BK,.5)]
        P=spline([(s*.13,-.98,.70-.22*narrow),(s*.42,-.95,.92-.06*narrow),(s*.80,-.72,1.00+.14*narrow)],8); o.append(_tube(P,np.linspace(.085,.040,len(P)),BK,.5))
    o+=[limb((0,-.86,.06),(0,-1.40,-.10),.17,.11,D((.80,.03,.04)),.2,0,14,),E_((0,-1.44,-.11),(.155,.155,.155),D((.86,.03,.04)),.15,0,0,1)]
    u=np.linspace(-1,1,31); zc=lambda u: -.66+.46*u**2; yc=lambda u: -.86+.36*u**2; op=(.10+.20*jaw)*(1-np.abs(u)**2.6)+.012
    m=solid(1,np.stack([u*.86,yc(u)+.03,zc(u)-.06*jaw],1),1,None,BK if teeth<=0 else (.05,.004,.004),.6); m[:,13]=.075; m[:,14]=.10; m[:,15]=op+.05; o.append(m)
    n=15; v=(np.arange(n)-(n-1)/2)/((n-1)/2)*.90; hh=(.10+.045*jaw)*(1-np.abs(v)**2.2)+.018; oo=np.interp(v,u,op)
    for q in(-1,1): a=solid(0,np.stack([v*.86,yc(v)-.075,zc(v)-.06*jaw+q*(oo-hh*.72)],1),1,rot('z',np.arctan2(.72*v,.86)),D((.93,.90,.78)) if teeth<=0 else (1,.92,.62),.25,0,1.9*teeth,.6); a[:,13]=.050; a[:,14]=.045; a[:,15]=hh; a[:,16]=.02; o.append(a)
    for q in(-1,1): P=np.stack([u*.90,yc(u)-.045,zc(u)-.06*jaw+q*(op+.055)],1); o.append(_tube(P,.055*(1-.55*np.abs(u)),D((.74,.010,.025)),.2,0,0,1))
    if hat:
        cs=[PUR,CRD,TEA]; sw=lambda k: .16*math.sin(t*2.1+k*1.7); H=[((-.72,.10,1.10),(-1.55,.05,2.05),(-2.45+sw(0),-.05,2.10),(-2.95+sw(0),-.15,1.35+sw(1)*.4)),((.72,.10,1.10),(1.55,.05,2.05),(2.45+sw(2),-.05,2.10),(2.95+sw(2),-.15,1.35+sw(3)*.4)),((0,.25,1.25),(.05,.35,2.40),(sw(4)*1.5,.20,3.20),(.55+sw(4)*2.2,-.15,3.42))]
        for k,P0 in enumerate(H):
            P=spline(P0,14); r=np.linspace(.74,.13,len(P)); a=_tube(P,r,D(cs[k]),.55,0,0,.3); st=(np.arange(len(a))//5)%2; a[:,27:30]=np.where(st[:,None],np.array(D(cs[k])),np.array(D(CRM if k==1 else GO_))*np.array([.9,.8,.8] if k!=1 else [1,1,1])); o.append(a); e=P[-1]; o+=[E_(e+V3(0,0,-.12),(.25,.25,.25),D(GO_),.16,1),C_(e+V3(0,0,-.14),(.265,.265,.035),D(BR2),.3,1),E_(e+V3(0,-.20,-.24),(.05,.07,.05),BK,.5)]
        for k in range(-5,6): a=k*.26; o.append(E_((math.sin(a)*1.18,.10-math.cos(a)*1.02,1.02-.10*math.cos(a*2)),(.17,.11,.15),D(GO_),.22,1)); o.append(E_((math.sin(a)*1.20,.06-math.cos(a)*1.10,1.02-.10*math.cos(a*2)),(.07,.05,.07),D((.75,.02,.04) if k%2 else (.05,.35,.9)),.1,0,0,1))
    a=turn(np.concatenate(o),rot('z',np.array(float(yaw)))@rot('x',np.array(float(pitch)))@rot('y',np.array(float(roll)))); return shift(scale(a,size),pos)
JY=9.0
def glove(p,s=1,curl=.4,side=1,up=0):   # white glove; up=1 points the fingers up
    p=np.asarray(p,float); d=1 if up else -1; o=[E_(p,(.34*s,.24*s,.36*s),GLB,.6),C_(p-V3(0,0,d*.42*s),(.33*s,.30*s,.09*s),CRD,.4,0,0,.5)]
    for k in range(3): x=(k-1)*.23*s; a=p+V3(x,-.04*s,d*.20*s); b=a+V3(x*.35,-.20*s*curl,d*.36*s); c=b+V3(x*.1,-.28*s*curl,d*.26*s*(1-curl*.5)); o+=[limb(a,b,.125*s,.115*s,GLB,.6,0,5),limb(b,c,.115*s,.10*s,GLB,.6,0,4),E_(c,(.105*s,)*3,GLB,.6)]
    a=p+V3(-side*.26*s,-.05*s,-d*.02*s); b=a+V3(-side*.28*s,-.12*s,d*.18*s); o+=[limb(a,b,.125*s,.11*s,GLB,.6,0,5),E_(b,(.12*s,)*3,GLB,.6)]; return np.concatenate(o)
def jarm(s,h,b=0,up=0):
    sh=V3(s*2.05,JY+.1,1.35+b); h=np.asarray(h,float)-V3(0,0,(.42 if up else -.42)); el=(sh+h)/2+V3(s*1.25,.25,-.25 if up else .15); P=spline([sh,el,h],14); r=np.linspace(.62,.27,len(P)); a=_tube(P,r,CRD,.6,0,0,.2); c=(np.arange(len(a))//4)%2; a[:,27:30]=np.where(c[:,None],np.array(PUR if s<0 else CRD),np.array(CRM if s>0 else GO_)*.95); return np.concatenate([a,E_(sh,(.95,.85,.80),PUR if s<0 else CRD,.6)])
def jester(t,L=(-3.0,3.6,.0),Rr=(3.0,3.6,.0),lean=0,up=1,cl=.4,cr=.4,ul=0,ur=0,**kw):
    b=.07*math.sin(t*1.9); y=JY-1.2*lean; o=[E_((-.72,y+.6,-.5+b),(1.75,1.35,2.5),PUR,.6,0,0,.2),E_((.72,y+.6,-.5+b),(1.75,1.35,2.5),CRD,.6,0,0,.2)]
    for k in range(4): o.append(E_((0,y-.86+.03*k,1.0-.62*k+b),(.17,.12,.17),GO_,.2,1))
    for s in(-1,1):
        for q,z in enumerate((.65,-.35,-1.35)): o.append(B_x((s*1.05,y-.62-.05*(1-abs(z)),z+b),(.25,.06,.25),GO_ if s<0 else CRM,.4,1 if s<0 else 0,R=rot('z',np.array(s*.38))@rot('y',np.array(PI/4)),r=.02))
    for lay in range(2):
        for k in range(18): a=(k+.5*lay)*2*PI/18; o.append(E_((math.sin(a)*(1.35-.25*lay),y+.25-math.cos(a)*(1.15-.2*lay),1.88+.18*lay+b+.05*math.sin(t*3+k)),(.33,.30,.16),(CRM,CRD,PUR,GO_)[(k+lay)%4],.55,R=rot('z',np.array(a))@rot('x',np.array(-.45))))
    o+=[jarm(-1,L,b,ul),jarm(1,Rr,b,ur),glove(L,1.15,cl,-1,ul),glove(Rr,1.15,cr,1,ur),jhead((0,y-.15,3.62+b-.25*lean),t,size=1.30,pitch=.05+.12*lean,**kw)]; return shift(np.concatenate(o),(0,0,-10*(1-up)))
def podium(p,s=1,col=CRD): p=np.asarray(p,float); return np.concatenate([C_(p+[0,0,.30*s],(1.0*s,.8*s,.30*s),col,.35,0,0,.6),C_(p+[0,0,.62*s],(1.06*s,.86*s,.05*s),GO_,.25,1),C_(p+[0,0,.04*s],(1.06*s,.86*s,.05*s),GO_,.25,1)]+[E_(p+[math.sin(a)*1.0*s,-math.cos(a)*.8*s,.32*s],(.12*s,.05*s,.12*s),GO_,.25,1) for a in(-1.0,-.5,0,.5,1.0)])
def fortune(p,a,ixs,lit,r=3.05,t=0,glow=1):   # a wheel with 47 real cards; lit: 0..1 for each card
    p=np.asarray(p,float); n=len(ixs); th=PI/2-np.arange(n)*2*PI/n+a; Rr=np.stack([rot('y',np.array(PI/2-q)) for q in th]); P=p+np.stack([np.cos(th)*r,0*th-.16,np.sin(th)*r],1); o=[C_(p,(r+.52,r+.52,.10),CRD,.4,0,0,.5,R=RXC),C_(p-[0,.05,0],(r-.45,r-.45,.10),PUR,.45,0,0,.5,R=RXC),C_(p-[0,.12,0],(.50,.50,.14),GO_,.2,1,R=RXC),E_(p-[0,.30,0],(.24,.14,.24),CRD,.2,0,0,1)]
    c=cards(P,Rr@RX,ixs,.60,.02); l=np.asarray(lit,float); d=.38+.62*np.maximum(l,1-glow); c[:,27:30]=d[:,None]; o.append(c); g=solid(0,P+[0,.03,0],(CW/2*.60+.05,CH/2*.60+.05,.012),Rr@RX,(1,.60,.12),.5); g[:,32]=3.0*l; g[:,16]=.04; o.append(g[l>.02])
    m=24; q=np.arange(m)*2*PI/m+a; o.append(solid(0,p+np.stack([np.cos(q)*(r-1.45),0*q-.17,np.sin(q)*(r-1.45)],1),(.95,.02,.035),np.stack([rot('y',np.array(-k)) for k in q]),GO_,.3,1)); m=36; q=np.arange(m)*2*PI/m; e=E_(p+np.stack([np.cos(q)*(r+.52),0*q-.12,np.sin(q)*(r+.52)],1),(.085,.085,.085),(1,.62,.22),.4); e[:,32]=.6+2.4*((np.arange(m)+int(t*9))%2); o.append(e); return np.concatenate(o)
def balloons(P,col,s=1,t=0): n=len(P); o=[solid(1,P,(.30*s,.30*s,.36*s),None,(1,1,1),.18,0,0,1),solid(1,P-[0,0,.38*s],(.05*s,.05*s,.05*s),None,(1,1,1),.4),solid(2,P-[0,0,.80*s],(.008,.008,.42*s),None,(.8,.8,.8),.5)]; o[0][:,27:30]=col; o[1][:,27:30]=col; return np.concatenate(o)
def cannon(p,yaw=0,el=.7,s=1): o=[C_((0,0,0),(.62,.62,1.15),IR_,.3,.8,R=rot('x',np.array(PI/2-el))),]; f=V3(0,-math.cos(el),math.sin(el)); o+=[C_(f*q,(.70-.03*k,.70-.03*k,.09),GO_,.25,1,R=rot('x',np.array(PI/2-el))) for k,q in enumerate((-1.0,-.1,1.1))]+[C_(f*1.185,(.47,.47,.03),(.004,.004,.004),.9,R=rot('x',np.array(PI/2-el)))]+[gear((s_*.78,.1,-.35),.70,0,14,CRD,.10,.5,0,6,R=rot('z',np.array(PI/2))) for s_ in(-1,1)]; return shift(turn(scale(np.concatenate(o),s),rot('z',np.array(float(yaw)))),p)
def ferris(p,r,t): 
    p=np.asarray(p,float); o=[]; n=16; a=np.arange(n)*2*PI/n+t*.25
    for k in range(48): b=k*2*PI/48+t*.25; e=E_(p+V3(math.cos(b)*r,0,math.sin(b)*r),(.16,.16,.16),[(1,.55,.16),(1,.10,.30),(.25,.55,1)][k%3],.4,0,1.2+1.6*((k+int(t*8))%2)); o.append(e)
    for q in a: o+=[limb(p,p+V3(math.cos(q)*r,0,math.sin(q)*r),.05,.05,CRM,.5,0,18),B_x(p+V3(math.cos(q)*r,-.2,math.sin(q)*r-.7),(.55,.45,.42),CRD if int(round((q-t*.25)*n/2/PI))%2 else TEA,.4,0,0,.5)]
    o+=[limb(p,p+V3(s*r*.5,0,-r*1.15),.22,.30,CRM,.5,0,24) for s in(-1,1)]; return np.concatenate(o)
def tentout(p,s=1,c=(CRD,CRM),n=20):   # the tent seen from outside
    p=np.asarray(p,float); o=[]
    for k in range(n):
        a=(k+.5)*2*PI/n; 
        if math.cos(a)>.35: continue
        A=V3(0,0,8.6); b=V3(math.sin(a)*6,math.cos(a)*6,3.6); d=b-A; L=np.linalg.norm(d); f=d/L; e=V3(math.cos(a),-math.sin(a),0); R=np.stack([e,f,np.cross(f,e)],1); col=c[k%2]
        for q in range(4): u=(q+.5)/4; o.append(B_x(A+d*u,(6*PI/n*(u+.13)*1.03,L/8*1.03,.05),col,.8,R=R,r=.01))
        o.append(B_x((math.sin(a)*5.7,math.cos(a)*5.7,1.8),(5.7*PI/n*1.02,.06,1.9),c[(k+1)%2],.8,R=rot('z',np.array(-a)),r=.01)); o.append(E_((math.sin(a)*6.05,math.cos(a)*6.05,3.55),(6*PI/n*.95,.12,.34),GO_,.35,1,R=rot('z',np.array(-a)))); o.append(E_((math.sin(a)*6.15,math.cos(a)*6.15,3.2),(.12,.12,.12),(1,.62,.22),.4,0,2.8))
    o+=[C_((0,0,9.4),(.06,.06,1.0),GO_,.3,1),B_x((.55,0,10.05),(.5,.03,.26),CRD,.6),B_x((0,-5.72,1.35),(1.15,.10,1.45),(.012,.004,.012),.9)]+[C_((q*1.2,-5.8,1.4),(.16,.16,1.5),GO_,.3,1) for q in(-1,1)]; return shift(scale(np.concatenate(o),s),p)
