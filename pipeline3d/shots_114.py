"""114: Weird Poker, Liar's Poker. No cards, only the serial number on a dollar bill, and a giant bull who can smell a lie."""
from bull import *
from sea import bolt
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import shade,coins
from shots_086 import ci,ease,sm
from shots_088 import burst,GLD,RED,CYN
from shots_094 import pulse,basis
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','114_weird_poker_liars_poker')
SN=dict(you='73717049',leo='28475160',max='95072371'); assert [SN[k].count('7') for k in ('you','leo','max')]==[3,1,2]
GRN=(.10,1,.25); ZAP=(-.14,5.62,8.2,13.3,22.66,28.56,36.0,46.0,48.0)
def sc(o,cp,tg,t,fov=62,roll=0,f_=9,ap=.003,L=(),parts=(),k=1,key=1,sh=0,ex=1.1,rn=1,crash=0,nc=34,up=0,base=1):
    h=max([0]+[math.exp(-(t-z)*9)*(1+.6*math.sin((t-z)*70)) for z in ZAP if 0<=t-z<.6])*k; cp=np.asarray(cp,float)+V3(math.sin(t*88),0,math.cos(t*73))*sh
    return dict(prims=np.concatenate(([STREET,chart(t,1+.6*h,crash),cashrain(t,nc,up=up)] if base else [])+[x for x in o if x is not None and len(x)]),cam=cam(cp,tg,fov,roll=roll),focus=f_,aperture=ap,lights=bl_(t,k,key,h)+list(L),env=benv(k,.16*h),floor=BFL,fog=(BFG[0],tuple(v*k+.10*h for v in BFG[1]),tuple(v*k+.06*h for v in BFG[2])),parts=np.concatenate([rain(t,k*rn)]+[bolt(t,z,(-16 if i%2 else 14),60,i+1) for i,z in enumerate(ZAP)]+[p for p in parts if p is not None and len(p)]),exposure=ex,bloom=.5,vignette=.5)
def bk(t): return max(0,1-abs(((t*.31+.2)%1)-.5)*34)
def snort(t,T0,lean=0,hx=0,hz=0,k=1): a=ease(t,T0,T0+.08)*(1-ease(t,T0+.45,T0+.95)); return [] if a<.02 else [steam_(HP(t,lean,hx,hz)+V3(q*.34,-2.25,-.52),t,a*k,(q*.55,-1,-.75),sd=q+2) for q in(-1,1)]
def figure(who,x,y,yaw,t,mood=0,look=0,size=1,z=CZ): return shift(player(who,x,y,yaw,t,mood,look,size),(0,0,z+.35))
def front(cp,tg,x,z,d=3.0): s_,f,u=basis(cp,tg); return np.asarray(cp)+f*d+s_*x+u*z,np.stack([s_,f,u],1)@RX
def num(txt,p,size,col=(1,.64,.22),em=.25,R=None): n=len(txt); return digits(txt,[np.asarray(p)+V3((k-(n-1)/2)*size*.92,0,0) for k in range(n)],(RX if R is None else R)[None].repeat(n,0),size,.16,col,.16,em)
VIEW=(V3(0,-5.6,1.7),V3(0,6,1.8))
# ---- A: no cards, only cash (0 to 5.3)
ROY=[(1,'s'),(13,'h'),(12,'d'),(11,'c'),(10,'s')]
def shotA(t):
    q=float(eo(np.clip((t-.28)/1.1,0,1),3)); cp=lerp(V3(.5,2.3,3.1),VIEW[0],q); tg=lerp(V3(0,8.2,3.55),VIEW[1],q); w=t-1.30; o=[bull(t,jaw=.15+.75*math.exp(-max(0,t-.1)*2.5)*abs(math.sin(t*9)) if t<1.4 else .12+.5*ease(t,4.2,4.35),narrow=.5,nos=.5+.8*math.exp(-t*3),wink=ease(t,4.52,4.60)*(1-ease(t,4.92,5.0)),blink=bk(t) if 1.5<t<4 else 0,look=.25*math.sin(t*1.7)*(t>1.5),roll=.10*ease(t,4.4,4.6)),DESK]; pr=snort(t,.02)
    u=ease(t,.45,.75)
    if u>0:
        for k,c in enumerate(ROY):
            p,R=front(VIEW[0],VIEW[1],(k-2)*.30,-.20-.03*(k-2)**2-1.4*(1-u),2.9); R=R@rot('z',np.array(-.09*(k-2)))
            if w>0: p=p+V3((k-2)*3.2*w,2.0*w,3.6*w-4.4*w*w); R=eul(w*9*(-1)**k,w*7,w*5+k)@R
            if w<1.3: o.append(cards([p],R[None],[ci(*c)],.55,.010))
    if w>0: p,_=front(VIEW[0],VIEW[1],0,-.2,2.9); pr.append(burst(p,t,1.30,(2.4,1.3,.4),220,3.2,3,.7,4,.016,1))
    v=float(eo((t-2.36)/.45))
    if v>0: p,R=front(VIEW[0],VIEW[1],0,-.24-1.9*(1-v)+.02*math.sin(t*2.5),2.35); o.append(bill(p,R@rot('y',np.array(2*PI*(1-v)))@rot('z',np.array(.04*math.sin(t*2))),'n_you',1.02,.7*pulse(t)*v,GLD,ex=.022))
    return sc(o,cp,tg,t,62,.015*math.sin(t),lerp(5.0,10.6,q),.0022,parts=pr,sh=.03*math.exp(-t*3))
# ---- B: the title, then the trading floor (5.3 to 10.0)
HILL=np.concatenate([pallet((x,y,CZ),n,2,h,1.5,int(10+k)) for k,(x,y,n,h) in enumerate(((-3.6,5.4,3,5),(3.7,5.6,3,7),(0,5.0,3,3),(-1.9,6.6,2,9),(2.0,6.7,2,11)))])
def desk(x,y): return np.concatenate([B_x((x,y,CZ+.86),(1.15,.50,.06),MAR,.1,0,0,1,r=.03),B_x((x,y,CZ+.42),(1.0,.4,.40),(.016,.022,.05),.4),B_x((x,y-.42,CZ+.80),(1.17,.10,.022),GO_,.2,1),B_x((x-.45,y+.12,CZ+1.22),(.36,.03,.25),(.01,.01,.012),.3),box_t((x+.55,y-.2,CZ+1.0),(.20,.14,.05),T_['bq'],RX)])
def shotB(t):
    if t<7.9:
        s=(t-5.3)/2.6; cp=lerp(V3(-5.0,-9.0,-.9),V3(-1.3,-5.6,1.1),s); tg=V3(.1,12,7.4-.8*s); return sc([bull(t,jaw=.2+.8*ease(t,6.25,6.45)*(1-ease(t,7.3,7.7)),pitch=-.15*ease(t,6.25,6.45)*(1-ease(t,7.3,7.7)),narrow=.6,nos=1,L=(-3.6,5.6,1.6),Rr=(3.6,5.7,2.2)),HILL],cp,tg,t,62,.07-.07*s,19,.0009,nc=60,parts=snort(t,6.35))
    o=[bull(t,jaw=.25+.7*abs(math.sin(t*7)),narrow=.5,nos=.8,look=.5*math.sin(t*4),z=.35,L=(-3.0,6.2,1.1+.5*abs(math.sin(t*6))),Rr=(3.0,6.2,1.1+.5*abs(math.cos(t*6))))]
    for k,(w,x,y) in enumerate((('leo',-1.75,3.4),('max',1.75,3.4),('ray',0,1.9))):
        j=abs(math.sin(t*8+k*1.7)); o+=[desk(x,y-.75),figure(w,x,y,.12*(-1 if x>0 else 1),t*2,1,.5*math.sin(t*5+k),1.05,CZ+.10+.20*j),bill(V3(x+.62,y-.35,CZ+2.25+.35*j),RX@rot('z',np.array(.5*math.sin(t*9+k))),'nback',.52)]
    return sc(o,lerp(V3(-1.2,-4.0,2.0),V3(.9,-4.3,1.5),(t-7.9)/2.1),V3(0,6,1.25),t,62,.03*math.sin(t*2),7.6,.003,nc=70,up=1,L=[light((0,-2.5,3.8),.5,(1,.85,.65),45)])
# ---- C: one bill each, eight digits are your hand (10.0 to 15.1)
def trio(t,a=1,face=0,hi=0,lf=1.48):   # the other two bills, held by Leo and Max. face 1 = turned to us
    o=[]
    for s,w in((-1,'leo'),(1,'max')):
        f_=face if np.isscalar(face) else face[w]; h=hi if np.isscalar(hi) else hi[w]; x=s*1.62; o+=[figure(w,x*1.06,3.3,-s*.25,t+s,1,-s*.5,1.02,CZ+.55+lf),B_x((x*1.06,3.3,CZ-1.73+lf),(.85,.7,2.28),MAR,.15,0,0,.8,r=.05),bill(V3(x,2.15,.02+lf+.03*math.sin(t*2+s)),rot('z',np.array(-s*.10))@RX@rot('y',np.array(PI*(1-f_))),f'n_{w}'+('h' if h>.5 else ''),.98,(.25+1.2*h)*pulse(t) if h>0 or f_>0 else .25*a,RED if h>.5 else GLD)]
    return np.concatenate(o)
TD=[12.37+.20*k for k in range(8)]
def mine(cp,tg,t,tx_='n_you',s=.76,z=-.40,g=.3,col=GLD,d=2.5,x=0): p,R=front(cp,tg,x,z+.012*math.sin(t*2.3),d); return bill(p,R@rot('z',np.array(.015*math.sin(t*1.9))),tx_,s,g,col,ex=.020)
def shotC(t):
    cp,tg=VIEW; v=float(eo((t-11.25)/.5)); o=[bull(t,jaw=.12,narrow=.35,blink=bk(t),look=.8*math.sin(t*1.5),nos=.3)]; pr=[]
    if t>10.3: o.append(trio(t,1,lf=1.3-4.5*ease(t,11.9,12.4)-4*(1-float(eo((t-10.3)/.5))))) if t<12.4 else None
    if v>0: p,R=front(cp,tg,0,-.27-1.6*(1-v),2.5); o.append(bill(p,R@rot('y',np.array(PI*(1-float(eio(np.clip((t-11.75)/.4,0,1)))))),'n_you',1.06,(.3+.5*ease(t,12.3,12.5))*pulse(t),GLD,ex=.020))
    for k,a in enumerate(TD):
        u=np.clip((t-a)/.30,0,1)
        if u<=0: continue
        p0,R=front(cp,tg,(k-3.5)*.1745,-.41,2.44); p1,_=front(cp,tg,(k-3.5)*.172,.16+.05*math.cos((k-3.5)*.35)+.012*math.sin(t*4+k),2.40); e=float(eo(u)); p=lerp(p0,p1,e); o.append(digits(SN['you'][k],[p],(R@rot('y',np.array(2*PI*(1-e))))[None],.158*(.6+.4*e),.22,(1,.64,.22),.16,.35+.8*math.exp(-(t-a)*5))); pr.append(burst(p1,t,a+.12,(2.4,1.4,.4),26,1.0,k,.4,3,.008,.5))
    return sc(o,cp,tg,t,62,.012*math.sin(t),4.2,.0022,parts=pr)
# ---- D: the claim: three sevens, counted over every bill (15.1 to 20.15)
def shotD(t):
    cp,tg=VIEW; al=ease(t,17.55,17.95); hi=ease(t,15.3,15.5); o=[bull(t,jaw=.12+.2*ease(t,16.7,16.9),narrow=.4+.3*ease(t,16.8,17.1),blink=bk(t) if t<16.5 else 0,look=-.2,nos=.4,pitch=.06*ease(t,16.8,17.1)),trio(t,1),mine(cp,tg,t,'n_youh' if t>15.4 else 'n_you',g=(.35+.6*al)*pulse(t),s=.76,z=-.40)]; pr=[]
    for k,a in enumerate((16.76,16.92,17.08)):
        u=np.clip((t-a)/.20,0,1)
        if u>0: p=V3((k-1)*1.02,4.2,2.95+5*(1-float(u)**.6)*(u<1)+.05*math.sin(t*3+k)); o.append(digits('7',[p],(RX@rot('y',np.array(.22*math.sin(t*1.8+k))))[None],1.0,.17,(1,.60,.20),.16,.22+1.2*math.exp(-(t-a)*6))); pr.append(burst(p,t,a+.18,(2.8,1.5,.4),80,3.6,k,.6,4,.018,1))
    if al>0:   # one rope of light through all three bills
        u=(np.linspace(0,1,260)+t*.5)%1; P=np.stack([-1.95+3.9*u,1.9-3.9*np.sin(u*PI)*.9,1.25-.50*np.sin(u*PI)],1); pr.append(pts(P+.03*np.stack([np.sin(u*60+t*9),0*u,np.cos(u*60+t*9)],1),.024,np.array([2.8,1.6,.45])*(al*(.4+.6*np.sin(u*40-t*12)**2))[:,None]))
    return sc(o,cp,tg,t,62,.012*math.sin(t),6.6,.0018,parts=pr,sh=.05*math.exp(-max(0,t-17.25)*7)*(t>16.95))
# ---- E: higher, or call you a liar (20.15 to 25.9)
CO=((-1.45,3.4,1.55,20.25),(0,3.4,2.12,20.95),(1.45,3.4,2.69,21.55))
def shotE(t):
    li=ease(t,22.50,22.62); al=ease(t,23.75,23.9); out=ease(t,24.75,25.05); o=[]; pr=[]; cp=lerp(V3(-.5,-5.6,1.2),V3(.1,-5.2,1.75),ease(t,20.2,22.2)); tg=V3(0,6,1.22)
    o.append(bull(t,jaw=.12+.88*li*(.45+.55*abs(math.sin(t*10))),narrow=.4+.5*li,nos=.3+li,lean=.12*li,look=.6*math.sin(t*2)*(1-li),pitch=-.06*li,hz=.05,L=(-3.1,6.2,.2+1.6*li),Rr=(3.1,6.2,.2+1.6*li)))
    for k,(x,y,zt,a) in enumerate(CO):
        u=float(eo((t-a)/.38)) if a>20.3 else 1; z=lerp(CZ-2.6,zt-1.25,u); o.append(B_x((x,y,z-2.0),(.66,.60,2.0),MAR,.14,0,0,.9,r=.05)); o.append(B_x((x,y,z+.02),(.70,.64,.045),GO_,.18,1,r=.02)); n='345'[k]; o.append(digits(n,[V3(x,y-.66,z-.46)],RX[None],.52,.2,(1,.62,.20),.16,.35+1.4*math.exp(-max(0,t-a)*4)*(t>a))); o+=[qblock((x+(j-(k+2)/2)*.255,y-.66,z-1.0),.118,'b7') for j in range(k+3)]
        w=('you','leo','max')[k]; who=('ray','leo','max')[k]; md=1 if t<22.5 else (-1); o.append(figure(who,x,y+.05,0 if t<22.5 else (-.5 if x>0 else .5)*(k!=0),t*(1+li),md,(.6 if k==0 else -.6)*li,.72,z+.06+.10*abs(math.sin(t*11+k))*li*(k>0)))
        if u>0 and t>a: pr.append(burst(V3(x,y-.5,z+.1),t,a+.1,(2.2,1.3,.4),60,2.2,k,.6,4,.016,1))
        if out>0: p=V3(x,y-.95,z-.62); o.append(bill(lerp(V3(x,y,z+.6),p,out),RX@rot('y',np.array(PI*2*(1-out))),f'n_{w}',.94*(.3+.7*out),.8*pulse(t)*out,GLD))
    return sc(o,cp,tg,t,62,.02*math.sin(t*1.4)+.03*li*math.sin(t*9)*math.exp(-max(0,t-22.5)*2),8.4,.0022,parts=pr+(snort(t,22.6,.12,0,.05,1.2)),sh=.10*math.exp(-max(0,t-22.5)*4)*(t>22.5)+.05*al*math.exp(-max(0,t-23.8)*3),L=[light((0,-2.5,3.8),.5,(1,.85,.65),34)])
# ---- F: everybody pays you, or you pay them all (25.9 to 30.3)
def shotF(t):
    cp,tg=VIEW; hy=t>26.45; hl=dict(leo=1 if t>26.68 else 0,max=1 if t>26.86 else 0); neg=ease(t,28.42,28.6); w=t-27.55; v=t-28.95; g=np.random.default_rng(3); pr=[]
    o=[bull(t,jaw=.12+.85*neg*abs(math.sin(t*9)),narrow=.3+.5*neg,nos=.3+neg,look=0,blink=bk(t) if t<27 else 0),trio(t,1,1,hl)]; o.append(mine(cp,tg,t,'n_youh' if hy else 'n_you',g=(1.0*hy*(1-neg)+.25)*pulse(t),col=RED if hy else GLD))
    for s in(-1,1):   # their money to you, then yours to them
        a=np.arange(16)
        if 0<w<1.6: u=np.clip((w-a*.05)/.6,0,1); A=V3(s*1.7,3.0,.5); B=V3(s*.25,-3.4,.75); P=A+(B-A)*u[:,None]+np.stack([.35*np.sin(a*2.1)*np.sin(u*PI),0*u,1.3*np.sin(u*PI)],1); m=(u>0)&(u<.98); E=np.stack([a+t*6,a*2+t*5,a+t*4],1); o.append(bills(P[m],eul(*E[m].T),.34,(1,1,1))) if m.any() else None
        if 0<v<1.5: u=np.clip((v-a*.04)/.55,0,1); A=V3(s*.25,-3.0,.7); B=V3(s*1.7,3.0,.6); P=A+(B-A)*u[:,None]+np.stack([.3*np.sin(a*2.1)*np.sin(u*PI),0*u,1.1*np.sin(u*PI)],1); m=(u>0)&(u<.98); E=np.stack([a+t*6,a*2+t*5,a+t*4],1); o.append(bills(P[m],eul(*E[m].T),.34,(1,.75,.70))) if m.any() else None
    if w>0: pr.append(burst(V3(0,-2.6,.6),t,27.7,(.5,2.4,.6),200,2.6,5,.9,4,.012,1))
    return sc(o,cp,tg,t,62,.012*math.sin(t),7.6,.0018,parts=pr+snort(t,28.6),crash=ease(t,28.5,29.3),sh=.04*neg*math.exp(-max(0,t-28.5)*4))
# ---- G: sixteen hidden digits, and you need two (30.3 to 37.0)
GP=np.array([((i-3.5)*.60,4.0,2.10-j*.66) for j in range(2) for i in range(8)]); HT=(5,10)
def shotG(t):
    cp,tg=VIEW; c5=ease(t,32.27,32.5); mg=ease(t,31.2,31.4); o=[bull(t,jaw=.10,narrow=.45,blink=bk(t),look=.7*math.sin(t*1.8),nos=.3,hz=.35,z=.25),mine(cp,tg,t,'n_youh' if t>31.25 else 'n_you',g=(.3+.7*mg)*pulse(t),col=RED if mg>.5 else GLD)]; pr=[]
    if 0<c5 and t<33.6: q=1-ease(t,33.3,33.6); o.append(digits('5',[V3(0,3.6,2.80+.05*math.sin(t*3))],RX[None],1.05*c5*q+.01,.17,(1,.60,.20),.16,.3)); o+=[qblock((( j-2)*.50,3.5,1.80+.04*math.sin(t*3+j)),.215*c5*q+.005,'b7') for j in range(5)]
    for k,p in enumerate(GP):
        a=33.55+.045*k; u=float(eo((t-a)/.35)); 
        if u<=0: continue
        h=k in HT; f=ease(t,35.67+.16*(k==HT[1]),35.95+.16*(k==HT[1])) if h else 0; R=RX@rot('y',np.array(PI*(1-u)+2*PI*f+.10*math.sin(t*1.6+k))); q=p+V3(0,-.55*f,3*(1-u)+.03*math.sin(t*2.2+k*.8)); o.append(qblock(q,.255*(1+.28*f),'b7' if f>.5 else 'bq',R))
        if h: pr.append(burst(q-V3(0,.3,0),t,35.8+.16*(k==HT[1]),(2.6,.5,.25),70,2.6,k,.6,4,.016,1)) 
        elif t>35.7: o[-1][:,27:30]*=.45
    return sc(o,cp,tg,t,62,.012*math.sin(t),8.2,.002,parts=pr,L=[light((0,-1.5,3.5),.5,(.75,.88,1),16)])
# ---- H: a coin flip with a straight face (37.0 to 42.0)
def shotH(t):
    fl=np.clip((t-38.2)/2.35,0,1); a=2*PI*7*(1-(1-float(fl))**1.7); z=1.95+1.9*math.sin(PI*float(fl)**.9)*(fl<1)+(.0 if fl<1 else .03*math.sin(t*3)); z0=.55; zc=lerp(z0,z0,1)+ (z-1.95); R=rot('z',np.array(.0))@rot('x',np.array(PI/2+a if fl<1 else PI/2+.06*math.sin(t*3))); o=[bull(t,jaw=.0,narrow=.0+.15*ease(t,40.9,41.2),blink=.42*ease(t,40.8,41.0)+bk(t)*(t<40.5),look=0,nos=.15,hz=.15),DESK,coins([V3(0,3.0,zc+.62)],R[None],1.02)]
    pr=[]; T1=40.55
    if t>T1: pr.append(burst(V3(0,3.0,-.55),t,T1,(2.4,1.4,.4),200,3,2,.8,4,.018,1))
    return sc(o,lerp(V3(.5,-4.3,1.5),V3(0,-3.6,2.0),ease(t,37,41)),lerp(V3(0,6,1.7),V3(0,6,2.1),ease(t,39,41)),t,62,.012*math.sin(t),7.2,.0026,parts=pr,sh=.03*math.exp(-max(0,t-T1)*7)*(t>T1),L=[light((0,-2.0,4.5),.5,(1,.88,.65),40)])
# ---- I: one hand, a million dollars. Make it ten (42.0 to 49.95)
P1=pallet((0,0,0),2,2,4,.95,1); P10=np.concatenate([pallet((dx,dy,0),2,2,h,.95,int(k)) for k,(dx,dy,h) in enumerate(((-.0,0,12),(1.72,0,9),(.9,.85,14)))])
def shotI(t):
    if t<43.45:   # a book opens
        u=float(eio(np.clip((t-42.25)/.75,0,1))); o=[]; cp=V3(0,-5.2,2.0); a=.10+1.42*u
        for s in(-1,1): R=RX@rot('y',np.array(s*(PI/2-a)*1.0)); d=R@V3(1,0,0)*s; c=V3(0,2.6,1.05); o+=[B_x(c+d*1.02,(1.02,1.36,.05),(.42,.015,.03),.5,R=R,r=.02),B_x(c+d*.95+R[:,2]*.09,(.93,1.26,.06),(.86,.82,.70),.8,R=R)]+[B_x(c+d*.95+R[:,2]*.158+R[:,1]*(.95-.19*k),(.70*(1-.35*(k%4==3)),.022,.004),(.20,.17,.14),.8,R=R) for k in range(11)]
        u_=(np.random.default_rng(2).uniform(0,1,260)+t*.7)%1; g=np.random.default_rng(6); P=np.stack([g.normal(0,.55,260)*(1+u_),2.3+0*u_,.6+u_*3.2],1); return sc([bull(t,jaw=.1,narrow=.2,look=0,pitch=.28,nos=.2)]+o,cp,V3(0,6,1.6),t,60,.01,7.9,.0026,parts=[pts(P,.022,np.array([2.4,1.5,.5])*(u*(1-u_))[:,None])],L=[light((0,1.2,1.4),.4,(1,.75,.35),9*u+.01,shadow=False),light((0,-2,4),.5,(1,.9,.75),22)])
    m1=np.clip((t-45.62)/.22,0,1); m2=np.clip((t-47.62)/.26,0,1); go=ease(t,48.45,49.6); o=[]; pr=[]; s=ease(t,43.45,47.5); cp=lerp(V3(-.7,-4.6,1.3),V3(.3,-5.4,1.5),s)
    o+=[bull(t,jaw=.12+.5*ease(t,47.75,47.9)*(1-ease(t,48.6,49)),narrow=.3,look=-.9*(t<46.7)+.9*(t>=46.7)*(1-go)-1.0*go,blink=bk(t),nos=.4)]
    bx=-1.35-4.2*go; o.append(figure('ray',bx,2.6+.9*go,lerp(.55,-1.35,ease(t,48.3,48.55)),t*(1+3*go),1 if t<47.8 else -1,.6,1.42,CZ+.10*abs(math.sin(t*9))*(go>.02)*(go<.98))); o.append(figure('max',1.45,2.7,-.5,t,-1 if 44.2<t<46.8 else 1,-.7,.98,CZ+2.78*ease(t,47.72,47.90)+.12*abs(math.sin(t*8))*(t>48))) ; o[-1]=shift(o[-1],(0,-.35*ease(t,47.6,47.8),0))
    if m1>0: o.append(shift(P1,(-.95-.0*go,1.35,CZ+6*(1-float(m1)**2)))); pr.append(burst(V3(-.95,1.2,CZ+.1),t,45.84,(1.2,1.5,.9),160,3,3,.8,5,.020,.6))
    if m2>0: o.append(shift(P10,(.55,1.45,CZ+8*(1-float(m2)**2)))); pr.append(burst(V3(1.3,1.2,CZ+.1),t,47.88,(1.4,1.5,.8),420,5,4,1,5,.026,.6))
    return sc(o,cp,V3(0,6,1.15),t,62,.012*math.sin(t),7.6,.0025,parts=pr,sh=.06*math.exp(-max(0,t-45.84)*7)*(t>45.84)+.16*math.exp(-max(0,t-47.88)*5)*(t>47.88),L=[light((0,-2.5,4.2),.5,(1,.86,.66),46)])
# ---- J: a good lie, and the nose that smells it (49.95 to the end)
DK=55.2
def shotJ(t):
    if t>=DK:
        u=t-DK; op=float(eo((u-.18)/.40)); b_=sm(56.85,56.94,t)*(1-sm(57.0,57.14,t)); gr=ease(t,DK+.55,DK+1.05); pf=max(0,math.sin((t-DK)*2.6)); K=bhead((0,0,-.25),t,1.15*op,max(1-op,b_),.34*gr+.05*math.sin(t*5)*gr,.5*sm(56.1,56.7,t),.75,1,0,.02,0,.05,nos=.9*op*(.4+.6*pf),teeth=.5*gr+1e-3)
        return dict(prims=K,cam=cam(V3(0,-11.4+.12*u,.30),V3(0,0,.10),48),focus=10.0,aperture=.001,lights=[light((-7,6,8),1,(.12,.95,.55),620),light((7,6,7),1,(1,.14,.06),620),light((0,-4,4),.7,(1,.7,.3),2.0)],env=env((.0015,.0015,.002),(.002,.001,.0008),(),.4),fog=None,parts=np.concatenate([motes_(t,90,(0,-3,.3),(3,2,4),.35)]+[steam_(V3(q*.30,-2.0,-.60),t,.10*op*pf,(q*.45,-1,-.4),90,q+2) for q in(-1,1)]),exposure=1.15,bloom=.6,vignette=.4)
    z=ease(t,52.5,53.9); dn=ease(t,54.9,55.17); sn=ease(t,53.35,53.5); cp=lerp(VIEW[0],V3(0,-.2,3.05),z); tg=lerp(VIEW[1],V3(0,8.0,3.35),z); sway=.28*math.sin((t-53.2)*3.4)*sn; o=[bull(t,lean=.30*z,jaw=.10+.25*ease(t,51.9,52.2)*(1-z)+.18*ease(t,54.6,54.9),narrow=.25+.55*z,yaw=sway,look=-sway*2.5,nos=.3+.9*sn*(.5+.5*math.sin(t*12)),wink=ease(t,51.95,52.03)*(1-ease(t,52.3,52.4)),pitch=-.10*sn*abs(math.sin(t*6.5)))]
    pr=[x for a in(53.36,53.98,54.55) for x in snort(t,a,.30*z,0,0,.55)]
    if z<.98:
        for k,w in enumerate(('leo','you','max')): v=float(eo((t-50.05-.10*k)/.4)); p=V3((k-1)*1.25,1.6-.3*(k==1),.15+.16*(k!=1)-2.6*(1-v)-2.2*z+.03*math.sin(t*2.2+k)); o.append(bill(p,rot('z',np.array(-(k-1)*.22))@RX@rot('z',np.array(-(k-1)*.10)),f'n_{w}h',.88,(.5+.7*ease(t,50.77,51.0))*pulse(t),GLD))
    return sc(o,cp,tg,t,62,.015*math.sin(t),lerp(8.0,6.2,z),.0026,parts=pr,k=1-.95*dn,nc=int(34))
TOTAL=58.6
SHOTS=[(0,5.3,shotA),(5.3,7.9,shotB),(7.9,10.0,shotB),(10.0,15.1,shotC),(15.1,20.15,shotD),(20.15,25.9,shotE),(25.9,30.3,shotF),(30.3,37.0,shotG),(37.0,42.0,shotH),(42.0,43.45,shotI),(43.45,49.95,shotI),(49.95,55.2,shotJ),(55.2,TOTAL,shotJ)]
SHOTS=[(round(a*30)/30,round(b*30)/30,f) for a,b,f in SHOTS]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotJ
CP=Caps(HERE_Q+'/timing.json',"no cards money lie liar's poker eight digits hand claim three sevens all higher liar everybody pays pay five sixteen two forty nine hundred coin flip million dollars ten walked best good smell bull wall street",{}); RD=(255,84,66); GN=(130,255,150); BL=(120,225,255)
def overlay(c,t):
    if t<DK+.02: shade(c,0,330,.55); shade(c,1920,1180,.62); text(c,'THE RIGGED GAME',540,80,fnt('Mono-Bold',28),(236,244,248),.8)
    CP.draw(c,t,col=dict(liar=RD,lie=RD,million=GN,ten=GN,pays=GN,pay=RD))
    B=lambda z: fnt('Inter-Black',z); M_=lambda z: fnt('Mono-Bold',z); CO_=(240,244,236)
    def lab(a0,a1,s,y=212,z=110,col=GO,sub=None,g=.7):
        a=fade(t,a0,a1,.07,.06)
        if a>0:
            text(c,s,540,y,B(z),col,a,glow=g)
            if sub: text(c,sub,540,y+64,M_(42),CO_,a)
    a=fade(t,-1,1.12,.01,.06)
    if a>0: text(c,'WEIRD POKER',540,172,M_(50),GO,a,glow=.4)
    lab(1.18,2.3,'NO CARDS',z=136,col=RD); lab(2.42,4.1,'JUST CASH',z=128,col=GN); lab(4.22,5.25,'YOU CAN LIE',z=118)
    a=fade(t,5.75,7.88,.08,.05)
    if a>0: text(c,"LIAR'S",540,335,fnt('Playfair-Black',176),GO,a,glow=.8); text(c,'POKER',540,490,fnt('Playfair-Black',176),GO,a,glow=.8)
    lab(8.0,9.95,'WALL STREET',z=116,col=GN)
    lab(10.95,12.25,'1 BILL EACH',z=118); lab(12.38,15.05,'8 DIGITS = YOUR HAND',z=74)
    lab(15.6,16.7,'YOUR CLAIM',z=116); lab(16.8,17.5,'3 SEVENS',z=130); lab(17.95,20.1,'ALL BILLS COUNT',z=86,col=BL)
    lab(20.9,22.0,'GO HIGHER',z=124,col=GN); lab(22.5,23.15,'LIAR!',z=190,col=RD); lab(23.8,24.7,'LIAR! LIAR!',z=126,col=RD); lab(24.85,25.85,'BILLS OUT',z=124)
    lab(26.5,27.15,'6 SEVENS',z=130,col=RD); lab(27.3,28.4,'THEY PAY YOU',z=104,col=GN); lab(28.6,30.25,'YOU PAY ALL',z=116,col=RD)
    lab(31.25,32.2,'YOU HAVE 3',z=118,col=RD); lab(32.35,33.3,'YOU CLAIM 5',z=114); lab(33.9,35.2,'16 HIDDEN DIGITS',z=84,col=BL); lab(35.5,36.95,'YOU NEED 2 MORE',z=86,col=RD)
    lab(38.05,39.9,'49 IN 100',z=132); lab(40.05,40.8,'COIN FLIP',z=130,col=BL); lab(40.95,41.95,'STRAIGHT FACE',z=96)
    lab(43.5,44.9,'THE BOSS',z=124,col=RD); lab(45.0,46.7,'$1,000,000',z=116,col=GN); lab(47.6,48.4,'$10,000,000',z=108,col=GN); lab(48.6,49.9,'NO DEAL',z=136,col=RD)
    lab(51.7,52.6,'A GOOD LIE',z=118); lab(53.4,54.9,'HE SMELLS IT',z=108,col=RD)
    a=fade(t,DK+.7,99,.45)
    if a>0: text(c,'THE RIGGED GAME',540,1440+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1512,M_(38),(236,244,244),a); text(c,'Education only. Not gambling advice. 18+',540,1580,fnt('Inter-Bold',30),(190,198,196),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((1.30,.15,12),(5.3,.12,12),(5.62,.10,9),(7.9,.1,12),(10,.1,12),(15.1,.06,12),(20.15,.1,12),(22.5,.35,9),(25.9,.1,12),(28.5,.18,10),(30.3,.1,12),(37,.1,12),(42,.1,12),(43.45,.1,12),(47.88,.25,9),(49.95,.1,12))))
def flashcol(t): return (205,225,255)
