"""086: Weird Poker, Anaconda (pass the trash), with a giant snake whose scales are playing cards."""
from snake import *
from shots_070 import text,fnt,fade,GO,WH,ace
from shots_080 import dust,shade
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','086_weird_poker_anaconda')
def ci(r,s): return 'shdc'.index(s)*13+r-1
def ease(t,a,b): return float(eio((t-a)/(b-a)))
def sm(a,b,t): return float(smooth(a,b,t))
def back(a): a=a.copy(); return a
JG=jungle(52,5.0,9.5,17,.50,-1.75); JF=jungle(16,3.6,4.6,5,.0,-1.75)
def jenv(k=1,w=1): return env((.010*k,.026*k,.022*k),(.012*k,.014*k,.010*k),[((-.2,-.8,.7),28,(3.4*w,2.5*w,1.4*w),.2),((-1,.3,.3),20,(.25*k,1.4*k,.8*k),.15),((1,.5,.25),20,(2.4*k,1.0*k,.35*k),.15)],.5)
FLO=gloss((.010,.016,.011),.22,-1.75,.22); FOG=(.020,(.006,.034,.026),(.014,.022,.012))
def jl(k=1,top=150): return [light((0,-1.2,6.2),.6,(1,.80,.52),top*k,(0,0,0),34,20,1),light((-5,-4,5.5),.9,(1,.86,.62),95*k),light((-6,3.5,4),1,(.35,1,.6),80*k),light((6,3.5,3.5),1,(1,.45,.16),110*k),light((1,7,4.5),1.2,(.25,.9,.6),90*k,shadow=False)]
def stack_(x,y,n,c,r=.15): return chips(np.stack([np.full(n,x)+.012*np.sin(np.arange(n)*2.7),np.full(n,y)+.012*np.cos(np.arange(n)*3.1),.024+np.arange(n)*.048],1),[CC[c]]*n,rot('z',np.arange(n)*1.3),r,.0235)
# ---- A: the snake, and the trash (0 to 3.7)
CA=Curve(spline([(3.6,-1.5,-1.35),(3.9,1.2,-1.35),(2.9,3.5,-1.3),(.6,4.3,-1.2),(-2.2,4.1,-1.0),(-3.6,2.9,-.5),(-3.1,2.1,.6),(-1.5,2.2,1.9),(.2,2.5,2.9),(1.15,2.2,3.7),(.95,1.25,4.0),(.55,.55,3.75)]))
gt=np.random.default_rng(9); NT=150; TT=1.52+np.sort(gt.uniform(0,1,NT))**.9*2.0; TE=gt.uniform(-3,3,(NT,3)); TW_=gt.uniform(-7,7,(NT,3)); TIX=gt.integers(0,52,NT); TJ=gt.normal(0,1,(NT,3))
def shotA(t):
    sway=.10*math.sin(t*1.7); jaw=.30+.70*sm(1.38,1.62,t)*(1-.75*sm(3.45,3.7,t)); q=ease(t,1.2,1.75); S1=CA.L; P0=CA(S1)+V3(sway,0,.05*math.sin(t*2.3)); fw=lerp(V3(-.42+.05*math.sin(t),-1,-.26),V3(-.78,-.62,-.42),q)
    mouth=P0+fw/np.linalg.norm(fw)*1.7; tgt=V3(-1.95,-.05,1.0); u=(t-TT)/.55; fly=u>0; n=np.arange(NT); land=V3(-2.45,-.10,0)+np.stack([TJ[:,0]*.30,TJ[:,1]*.42,.35+1.75*(n/NT)+.05*TJ[:,2]],1); uu=np.clip(u,0,1)[:,None]; p=mouth*(1-uu)+land*uu+np.array([0,0,1.])*(uu*(1-uu)*1.4)+TJ*.12*(uu*(1-uu)*4); done=(u>=1)[:,None]; e=np.where(done,TE*[.35,.35,1],TE+TW_*np.clip(u,0,1)[:,None]); tr=cards(p[fly],eul(*e[fly].T),TIX[fly],.62,.006)
    B=body(CA,S1-.10,CA.L+2,.50,t,sq=1,cs_=.40); cp=V3(.35-.10*t,-9.7+.30*t,2.45); o=[B,shift(head(CA(S1),fw,size=1.55,jaw=jaw,t=t,glow=1,tongue=1-sm(1.3,1.5,t)),V3(sway,0,.05*math.sin(t*2.3))),ptable(),player('leo',*SEAT['leo'],t,-1 if t>1.9 else 0,size=.95),player('max',*SEAT['max'],t,1,size=.95),JG]
    if fly.any(): o.append(tr)
    for x,y,n_,c in((-.9,-.7,7,0),(-.55,-.95,4,3),(.7,-.85,9,2),(1.05,-.6,5,0),(0,.1,12,3),(.3,.25,8,1),(-.28,.28,10,0)): o.append(stack_(x,y,n_,c))
    return dict(prims=np.concatenate(o),cam=cam(cp,V3(-.42,.4,1.95),51,roll=.03*math.sin(t*.9)),focus=9.4,aperture=.003,lights=jl(1,40)+[light((-1.5,-6.2,5.0),.6,(1,.84,.60),105)],env=jenv(),floor=FLO,fog=FOG,parts=np.concatenate([fireflies(t),dust(t,140,[3,3,2.5],[0,0,2])]),beam=.0016,beam_far=16,exposure=1.12,bloom=.58,vignette=.5)
# ---- B: chasing its own tail round the table (3.7 to 8.0)
def ringp(R_,z,wob=.10,ph=0): return lambda s: np.stack([np.cos(-np.asarray(s)/R_)*(R_+wob*np.sin(np.asarray(s)*2.6/R_*2+ph)),np.sin(-np.asarray(s)/R_)*(R_+wob*np.sin(np.asarray(s)*2.6/R_*2+ph)),np.full(np.shape(s),z)],-1)
def shotB(t):
    s=t-3.7; pth=ringp(1.42,.235,.05); s1=2.2+4.4*s+.35*s*s*.5; L=lerp(5.2,7.55,sm(3.9,6.6,t)); P,F_,A,U=frames(pth,np.array([s1])); u=ease(t,3.7,7.9); a=-PI/2+.55-.9*u; el=lerp(1.02,1.30,u); D_=lerp(6.6,7.4,u); cp=V3(math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el))*D_
    o=[body(pth,s1-.05,L,.225,t,cs_=.235),head(P[0]+[0,0,.06],F_[0]+[0,0,.04],size=.62,jaw=.15+.15*math.sin(t*4),t=t),ptable(),player('leo',*SEAT['leo'],t,0),player('ray',*SEAT['ray'],t,0),player('max',*SEAT['max'],t,0),JG]
    for x,y,n_,c in((0,0,14,3),(.33,.05,9,0),(-.30,.12,11,2),(.05,-.32,6,1),(.18,.33,8,0)): o.append(stack_(x,y,n_,c))
    return dict(prims=np.concatenate(o),cam=cam(cp,(0,.10,.05),50,roll=.10-.14*u),focus=float(np.linalg.norm(cp)),aperture=.0025,lights=[light((-.5,-1.2,6.2),.6,(1,.82,.55),80,(0,0,0),34,20)]+jl()[1:],env=jenv(),floor=FLO,fog=FOG,parts=fireflies(t),exposure=1.12,bloom=.55,vignette=.6)
# ---- C to F: your own hand (8.0 to 12.1, 12.1 to 16.3, 20.3 to 25.1)
HB=V3(0,-2.30,.62)
def slot(k,n,sp=.150,lift=0): a=(k-(n-1)/2); return HB+V3(a*sp,-.012*a,-.012*a*a+lift),-.075*a
def hcard(pos,ang,ix,sc=.60,flip=0,tilt=-.16): # upright card facing you; flip pi = you see its back
    R=rot('z',np.array(float(flip)))@rot('x',np.array(tilt))@RX@rot('z',np.array(float(ang))); return cards(np.atleast_2d(pos),R[None],[ix],sc,.006)
def glowframe(pos,ang,col,k,sc=.60,tilt=-.16): R=rot('x',np.array(tilt))@RX@rot('z',np.array(float(ang))); a=solid(0,[np.asarray(pos)+[0,.012,0]],(CW/2*sc+.016,CH/2*sc+.016,.003),R[None],col,.5,emis=3.2*k); a[:,16]=.035; return a
CAMH=lambda t,z=0: (V3(.10*math.sin(t*.6),-5.05,1.52+z),V3(0,.2,-.02))
KEEP=[(6,'c'),(7,'c'),(8,'c'),(9,'d')]; TRASH=[(13,'h'),(11,'s'),(3,'d')]; H0=[TRASH[0],KEEP[0],TRASH[2],KEEP[1],KEEP[3],TRASH[1],KEEP[2]]
SB_=lambda s_: np.stack([np.cos(-np.asarray(s_)/3.7)*3.7,np.sin(-np.asarray(s_)/3.7)*3.9,1.25+.55*np.sin(np.asarray(s_)*.62)],-1)
def room(t,moods=(0,0,0),snake=1):
    b=[]
    if snake: b=body(SB_,23+1.0*t,40,.40,t); b=[b[(b[:,2]>1.6)&(np.abs(b[:,1])<3.4)]]
    return b+[ptable(),player('leo',*SEAT['leo'],t,moods[0],size=.95),player('ray',*SEAT['ray'],t+1,moods[1],size=.95),player('max',*SEAT['max'],t+2,moods[2],size=.95),JG]+[stack_(x,y,n_,c) for x,y,n_,c in((0,.2,12,3),(.33,.28,8,0),(-.30,.30,10,2),(.02,-.10,5,1),(-1.35,.75,6,0),(1.4,.85,9,2),(-.5,1.45,7,3))]
def hscene(o,t,z=0,fov=53,f_=2.75,extra=()): cp,tg=CAMH(t,z); return dict(prims=np.concatenate(o),cam=cam(cp,tg,fov,roll=.02*math.sin(t*.8)),focus=f_,aperture=.010,lights=jl(.85,95)+[light((-1.0,-4.6,2.9),.35,(1,.88,.68),14),light((.9,-2.4,2.6),.3,(1,.6,.3),7)]+list(extra),env=jenv(),floor=FLO,fog=FOG,parts=fireflies(t),exposure=1.1,bloom=.55,vignette=.55)
def shotC(t):
    o=room(t,(0,0,0)); pick=[10.24,10.42,10.60]; n=7
    for k,(r,s_) in enumerate(H0):
        td=8.02+.10*k; v=float(eo((t-td)/.34)); 
        if v<=0: continue
        p,a=slot(k,n); tr=(r,s_) in TRASH; j=TRASH.index((r,s_)) if tr else 0; up=.17*float(eo((t-pick[j])/.22)) if tr else 0; w=float(ei((t-11.12-.10*j)/.46,1.8)) if tr else 0; sq=sm(11.4,11.8,t)
        if not tr: p2,a2=slot([x for x in H0 if x not in TRASH].index((r,s_)),4); p=lerp(p,p2,sq); a=lerp(a,a2,sq)
        p=p+V3(0,0,up)+V3(0,1.6*(1-v),1.6*(1-v)); 
        if w>0: p=lerp(p,V3(-2.05,-.35,.55),w)+V3(0,0,.35*math.sin(PI*w))
        if w<.98: o.append(hcard(p,a+w*2.4,ci(r,s_),flip=(1-v)*PI+w*PI*.8)); 
        if tr and up>.02 and w<=0: o.append(glowframe(p,a,(1,.06,.03),up/.17*(.8+.2*math.sin(t*16))))
    return hscene(o,t)
def trashcards(t,ts,to,flipT=None): pass
def shotD(t):
    o=room(t,(-1,0,1)); 
    for k,(r,s_) in enumerate(KEEP): p,a=slot(k,4); o.append(hcard(p+V3(-.27*sm(12.4,13.2,t),0,0),a,ci(r,s_)))
    for j in range(3):
        u=float(eo((t-12.58-.38*j)/.95,2.6)); 
        if u<=0: continue
        p=lerp(V3(2.0,-.4,.05),V3(.10+.30*j,-1.72-.02*j,.03+.004*j),u); lift=float(eio((t-14.75-.10*j)/.6)); a=lerp((1-u)*7+.25*j-.2,-.10*(j-1),1); R0=rot('z',np.array((1-u)*7+.25*j-.2)); q=lift; pu=V3(.22+.145*j,-2.27-.012*j,.61); pp=lerp(p,pu,q)+V3(0,0,.25*math.sin(PI*q)); Rl=rot('x',np.array(float(-.16+PI/2)*q+PI*(1-q)))@R0 if q<1 else None
        R=rot('x',np.array(PI*(1-q)+(PI/2-.16)*q)) ; R=(rot('z',np.array(PI*q))@R@rot('z',np.array(-((1-u)*7+.25*j-.2)*(1-q)-.08*(j-1)*q)))
        o.append(cards(np.atleast_2d(pp),R[None],[[ci(4,'c'),ci(2,'d'),ci(5,'c')][j]],.60,.006))
    pr=fireflies(t); d=hscene(o,t); g=np.random.default_rng(3); k_=sm(14.9,15.5,t); m=int(26*k_)
    if m: # flies and a green stink, because it is trash
        f_=g.uniform(0,6,26)[:m]; q=np.stack([.40+.34*np.sin(t*5.1+f_*3)+.10*np.sin(t*13+f_),-2.42+.12*np.sin(t*7+f_*5),.72+.34*np.cos(t*4.3+f_*7)],1); d['prims']=np.concatenate([d['prims'],solid(1,q,(.012,.016,.011),color=(.01,.01,.01),rough=.4)])
        u=(g.uniform(0,1,900)+t*.35)%1; x=.40+(g.uniform(-1,1,900))*.33+.06*np.sin(u*9+t*3+g.uniform(0,6,900)); d['parts']=np.concatenate([pr,pts(np.stack([x,-2.40+0*x,.55+u*.95],1),.012,np.array([.25,.95,.10])*(np.sin(PI*u)*.10*k_)[:,None])])
    return d
# ---- E: Max throws away gold (16.3 to 20.3)
def shotE(t):
    s=t-16.3; th=[18.62,19.10]; o=[ptable(),player('max',2.45,.1,-PI/2-.10*math.sin(t),t,1 if t<19.9 else 0,look=-.6,size=1.0),JG]; mx=V3(1.92,-.42,.42)
    for x,y,n_,c in((1.55,.75,9,2),(1.25,1.05,6,0),(1.6,-1.0,7,3)): o.append(stack_(x,y,n_,c))
    HM=[(12,'h'),(12,'d'),(12,'s'),(1,'h'),(4,'c'),(2,'d'),(5,'c')]
    cp=lerp(V3(-1.55,-1.9,1.35),V3(-1.05,-1.55,1.45),s/4); tg=V3(2.05,.02,1.12); fw=(tg-cp)/np.linalg.norm(tg-cp); rt=np.cross(fw,(0,0,1)); rt/=np.linalg.norm(rt); uu=np.cross(rt,fw); Rf=np.stack([rt,uu,-fw],1)
    for k,(r,s_) in enumerate(HM):
        a=(k-3)*.20; base=mx+V3(-.02,a*.55,.10-.02*(k-3)**2); Rb=rot('z',np.array(PI/2))@RX@rot('z',np.array(-a*.9))   # he sees the faces, we see the backs
        if (r,s_) in((4,'c'),(5,'c'),(2,'d')):
            j={4:0,5:1,2:2}[r]; t0=(th+[19.55])[j]; u=float(eo((t-t0+.30)/.50,2.4)); 
            if u>0:
                e=cp+fw*1.75+rt*(-.185+.37*j)+uu*(.10-.03*j); 
                if j==2: e=cp+fw*2.6+rt*-1.6+uu*-1.4
                p=lerp(base,e,u); sp=(1-u)*9; R=Rf@rot('y',np.array(sp))@rot('z',np.array(.10-.2*j)); fl=.02*math.sin(t*3+j); o.append(cards(np.atleast_2d(p+V3(0,0,fl)),R[None],[ci(r,s_)],lerp(.42,.545,u),.006)); continue
        o.append(cards(np.atleast_2d(base),Rb[None],[ci(r,s_)],.42,.006))
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,48,roll=-.05+.02*s),focus=lerp(3.6,1.8,sm(18.4,18.8,t)),aperture=.007,lights=jl(.62,24)+[light((-.6,-2.6,3.4),.4,(1,.86,.64),40),light(tuple(cp+V3(.2,.1,.9)),.2,(1,.92,.78),0.22*sm(18.3,18.6,t))],env=jenv(),floor=FLO,fog=FOG,parts=fireflies(t),exposure=1.12,bloom=.55,vignette=.5)
# ---- F: the straight flush (20.3 to 25.1)
CF=Curve(spline([(4.4,3.2,-1.3),(3.4,4.6,-1.2),(1.2,5.0,-1.1),(-1.2,4.9,-.6),(-2.6,4.3,.5),(-2.3,3.7,1.8),(-1.3,3.2,2.6),(-.35,2.6,2.65),(.05,1.75,2.15)]))
gf=np.random.default_rng(13); NG_=420; GV=gf.normal(0,1,(NG_,3)); GE=gf.uniform(-3,3,(NG_,3))
def shotF(t):
    hit=22.98; go=23.86; o=room(t,(0,0,-1 if t>go else 0),t<23.6); rise=ease(t,23.70,24.35); pop=float(eo((t-go)/.3)) if t>go else 0; HL=[21.50,21.84,22.27]
    sf=[(4,'c'),(5,'c'),(6,'c'),(7,'c'),(8,'c')]; al=ease(t,22.55,hit)
    for k,(r,s_) in enumerate(sf):
        p5,a5=slot(k,5,.205); p5=p5+V3(0,0,.10*pop*math.sin(min(1,(t-go)/.5)*PI)+.05*pop) if t>go else p5
        if r>=6: p,a=slot(k-2+0,4); p=p+V3(-.36*0,0,.07*float(eo((t-HL[k-2])/.2))) ; p=lerp(p,p5,al); a=lerp(a,a5,al)
        else:
            u=float(ei((t-22.45-.10*k)/.46,1.7)); 
            if u<=0: continue
            p=lerp(V3(1.7,-2.0,1.3),p5,min(1,u)); a=a5+(1-min(1,u))*5
        o.append(hcard(p,a,ci(r,s_),.60+.05*pop)); g=float(eo((t-HL[k-2])/.2)) if r>=6 else 0; g=max(g*.7,pop*.8)
        if g>0: o.append(glowframe(p,a,(1,.62,.12),g*(.85+.15*math.sin(t*12+k)),.60+.05*pop))
    nd=(9,'d'); p,a=slot(3,4); o.append(hcard(p+V3(.9*al,.2*al,-1.2*al),a,ci(*nd))) if al<.98 else None
    S1=lerp(CF.L-5.6,CF.L,rise); jaw=.85*sm(23.9,24.2,t); fwd=V3(.0,-1,-.28); 
    if rise>0: P,F_,A,U=frames(CF,np.array([S1])); f2=lerp(F_[0],fwd/np.linalg.norm(fwd),sm(.6,1,rise)); o+=[body(CF,S1-.1,12,.46,t),head(P[0],f2,size=1.20,jaw=jaw,t=t)]
    if t>go: w=t-go; p=V3(0,-1.9,.7)+np.stack([GV[:,0],np.abs(GV[:,1])*.7,GV[:,2]*.8],1)*w*1.5+np.array([0,.6,2.1])*w-np.array([0,0,2.6])*w*w; m=p[:,2]>0; o.append(coins(p[m],eul(*(GE+GE*w*2.4).T)[m],.055)) if m.any() else None
    d=hscene([q for q in o if q is not None],t,0,lerp(53,56,pop),2.75,[light((0,-3.2,1.6),.4,(1,.72,.28),2.6*pop)]); return d
# ---- G: two, one, then flip (25.1 to 30.4)
SP_=[V3(0,-1.45,.03),V3(-1.45,.05,.03),V3(0,1.5,.03),V3(1.45,.05,.03)]; SA=[0,-PI/2,PI,PI/2]
def flat(p,yaw,ix,face=0,sc=.52): R=rot('z',np.array(float(yaw)))@(rot('x',np.array(PI*(1-face)))); return cards(np.atleast_2d(p),R[None],[ix],sc,.006)
def shotG(t):
    o=room(t,(0,0,0),0); a=-PI/2+.35-.5*(t-25.1)/2.1; cp=V3(math.cos(a)*4.4,math.sin(a)*4.4,7.4)
    for q in range(4):
        n=5 if t>26.5 else 7
        for k in range(5): y=SA[q]; off=V3((k-2)*.15,0,.004*k); M=rot('z',np.array(y)); o.append(flat(SP_[q]+M@off,y-.06*(k-2),(q*9+k*5)%52))
        for (t0,m) in((25.72,2),(26.60,1)):
            for j in range(m):
                u=float(eio((t-t0-.06*j)/.62)); th0=-PI/2-q*PI/2; th=th0-u*PI/2; r=lerp(1.02,1.02,u)+.55*math.sin(PI*u); p=V3(math.cos(th)*r,math.sin(th)*r,.05+.55*math.sin(PI*u)+.01*j)+V3(math.cos(th+PI/2),math.sin(th+PI/2),0)*(j-.5*(m-1))*.22
                if (t<26.55 and m==2) or (t>=26.55 and m==1): o.append(flat(p,th+PI/2,(q*11+j*3)%52,0,.56)); 
    return dict(prims=np.concatenate(o),cam=cam(cp,(0,.05,0),46,roll=.06),focus=8.6,aperture=.002,lights=[light((-.5,-1.2,6.2),.6,(1,.82,.55),80,(0,0,0),34,20)]+jl()[1:],env=jenv(),floor=FLO,fog=FOG,parts=fireflies(t),exposure=1.12,bloom=.55,vignette=.6)
FT=[28.72,28.98,29.24,29.50,29.76]
def shotG2(t):
    o=room(t,(0,0,0),0); s=t-27.2; cp=lerp(V3(-.55,-4.15,1.85),V3(.25,-4.0,2.05),ease(t,27.2,30.4)); 
    for k,r in enumerate((4,5,6,7,8)):
        v=float(eo((t-27.35-.09*k)/.35)); f_=float(eio((t-FT[k])/.26)); p=V3((k-2)*.325,-1.45+1.0*(1-v),.03+.30*math.sin(PI*f_)); R=rot('y',np.array(PI*(1-f_)))@rot('z',np.array(.0)); o.append(cards(np.atleast_2d(p),R[None],[ci(r,'c')],.485*max(v,.01),.006))
    P,F_,A,U=frames(ringp(2.62,-.9,.0),np.array([0.])); return dict(prims=np.concatenate(o),cam=cam(cp,(0,-1.62,.02),50,roll=.05-.03*s),focus=float(np.linalg.norm(cp-V3(0,-1.45,0))),aperture=.008,lights=jl(.9,36)+[light((-.6,-3.2,3.2),.35,(1,.88,.66),9)],env=jenv(),floor=FLO,fog=FOG,parts=fireflies(t),exposure=1.12,bloom=.55,vignette=.55)
# ---- H, I: it squeezes (30.4 to the end)
SQ=[31.10,31.90,32.60,33.44,33.86]; BIG=37.32; DK=39.42
def squeeze(t): return sum(float(eo((t-b)/.22,3))*k-0*k for b,k in zip(SQ,(.10,.10,.10,.10,.06)))+.44*float(eo((t-BIG)/.28,3))
def pulse(t,ts): return sum(math.exp(-(t-b)*6) if t>=b else 0 for b in ts)
def coil(t,q,look):   # helix round the pot, neck rising out of it toward the camera
    Rc=lerp(1.62,.98,q); r=.42; pit=.80; n=260; u=np.linspace(0,1,n); turns=2.75; a=-PI/2+.9+turns*2*PI*(1-u); z=.38+pit*turns*u; g=np.stack([np.cos(a)*(Rc+.9*(1-u)**6),np.sin(a)*(Rc+.9*(1-u)**6),z],1); a1=a[-1]; e=g[-1]; tn=g[-1]-g[-2]; tn/=np.linalg.norm(tn); top=spline([e,e+tn*.75+V3(0,.0,.28),look[0]+V3(.55,1.15,.10),look[0]+V3(.10,.62,.16),look[0]],40); return Curve(np.vstack([g,top[1:]])),Rc
gp=np.random.default_rng(23); NP3=520; PA=gp.uniform(0,2*PI,NP3); PR=np.sqrt(gp.uniform(0,1,NP3)); PZ=gp.uniform(0,1,NP3); PE=gp.uniform(-.5,.5,(NP3,3)); PC=gp.integers(0,4,NP3); PV=gp.normal(0,1,(NP3,3))
def shotH(t):
    dark=t>DK; k=0. if dark else 1.; q=squeeze(t); face=ease(t,37.75,38.65); mouth=.95*sm(34.75,35.15,t)*(1-sm(36.75,37.30,t)); H0_=V3(.10+.06*math.sin(t*1.3),-1.55-.35*face,3.10-.10*face+.04*math.sin(t*2)); fw=lerp(lerp(V3(-.30+.2*math.sin(t*.8),-1,-.32),V3(-.86,-.52,-.12),ease(t,34.3,35.0)*(1-ease(t,36.95,37.7))),V3(0,-1,-.26),face)
    crv,Rc=coil(t,q,(H0_,)); amt=.30+.70*float(np.clip((t-30.4)/3.6,0,1)); up=1+1.25*q; o=[]
    if not dark:
        o+=[body(crv,crv.L-.10,crv.L+.1,.42,t,bulges=()),ptable(2.35),JG]
        m=np.arange(NP3)<NP3*amt; ri=max(.2,Rc-.50); p=np.stack([np.cos(PA)*PR*ri,np.sin(PA)*PR*ri,.05+PZ*(1.3+1.5*q)*(.5+.7*amt)],1); w=max(0,t-BIG); b=PZ>.45
        if w>0: p=np.where(b[:,None],p+np.stack([PV[:,0]*1.7,PV[:,1]*1.5-1.0,4.6+PV[:,2]*1.6],1)*w-np.array([0,0,4.9])*w*w,p); m&=p[:,2]>.03
        e=PE+np.where(b[:,None],PV*w*7,0); o.append(chips(p[m],[CC[c] for c in PC[m]],eul(e[m,0],e[m,1],e[m,2]*6),.165,.026))
        gm=np.arange(0,NP3,3); pg=p[gm]+[.05,.03,.05]; mm=m[gm]; o.append(coins(pg[mm],eul(*(e[gm][mm]*1.3).T),.11))
    nar=.8*face+.3*sm(37.2,37.5,t); o.append(head(H0_,fw,size=1.55,jaw=mouth if not dark else 0,t=t,glow=(1.0 if not dark else 1.25),tongue=(1-sm(34.6,34.8,t))*k+0.*face if not dark else 0,narrow=nar if not dark else 1,blink=0))
    c0=lerp(V3(2.6,-6.6,3.6),V3(-1.3,-7.0,3.3),ease(t,30.4,34.4)); c1=V3(-.35,-5.6,2.95); c2=V3(0,-8.6,3.25); c3=V3(0,-7.0,3.15); cp=lerp(c0,c1,ease(t,34.35,35.2)); cp=lerp(cp,c2,ease(t,36.95,37.6)); cp=lerp(cp,c3,ease(t,37.9,39.3)); tg=lerp(lerp(lerp(V3(0,0,1.65),H0_+V3(-.62,-.35,-.22),ease(t,34.35,35.2)),V3(0,-.2,1.85),ease(t,36.95,37.6)),H0_+V3(0,-.8,-.45),ease(t,37.9,39.3))
    if dark: cp=V3(0,-7.4,3.15); tg=V3(.02,-2.7,2.45)
    j=pulse(t,SQ)*.030+pulse(t,[BIG])*.09; cp=cp+V3(math.sin(t*91),0,math.cos(t*77))*j
    return dict(prims=np.concatenate(o),cam=cam(cp,tg,50,roll=.03*math.sin(t*.7)*k),focus=float(np.linalg.norm(cp-(H0_+V3(0,-1.0,0)))) if t>34.4 else 6.0,aperture=.005 if not dark else .010,lights=[light((0,-1.6,7.4),.5,(1,.80,.52),95*k+.01,(0,0,1.4),32,20,1),light((-4,-6.5,5.0),.9,(1,.86,.62),125*k+.01),light((-6,3.5,4),1,(.35,1,.6),90*k+.01),light((6,3.5,3.5),1,(1,.45,.16),130*k+.01),light((1,7,5),1.2,(.25,.9,.6),100*k+.01,shadow=False),light((0,0,1.6),.5,(1,.62,.22),10*k*q+.01,shadow=False),light((-3.2,1.5,5.0),.6,(.35,1,.6),1.0 if dark else .01)],env=jenv(k,k),floor=FLO if not dark else felt((0,0,0),-1.75),fog=FOG if not dark else None,parts=np.concatenate([fireflies(t,k=k),dust(t,160,[3,3,3],[0,-1,2.4],k)]),beam=.0010*k,beam_far=16,exposure=1.12,bloom=.6,vignette=.5)
TOTAL=42.7
SHOTS=[(0,3.7,shotA),(3.7,8.0,shotB),(8.0,12.1,shotC),(12.1,16.3,shotD),(16.3,20.3,shotE),(20.3,25.1,shotF),(25.1,27.2,shotG),(27.2,30.4,shotG2),(30.4,TOTAL,shotH)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotH
CP=Caps(HERE_Q+'/timing.json','trash anaconda 7 3 worst left right twist 4 5 6 8 clubs straight flush 2 1 best pass card bets squeezes game snake',{}); GRN=(90,235,120); RD=(255,84,66)
def overlay(c,t):
    if t<DK+.02: shade(c,0,320,.40); shade(c,1920,1180,.60); text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(235,215,175),.75)
    CP.draw(c,t,col=dict(trash=RD,worst=RD))
    B=lambda z: fnt('Inter-Black',z); CO=(235,225,205); M_=lambda z: fnt('Mono-Bold',z)
    a=fade(t,-1,3.6,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,222,M_(50),GO,a,glow=.4)
    a=fade(t,4.4,7.95,.12,.1)
    if a>0: text(c,'ANACONDA',540,330,fnt('Playfair-Black',150),GO,a,glow=.7); text(c,'ALSO CALLED PASS THE TRASH',540,396,M_(38),CO,a)
    for t0,t1,s_,s2 in((8.7,12.05,'STEP 1','PASS 3 LEFT'),(25.6,26.6,'STEP 2','PASS 2'),(26.66,27.18,'STEP 3','PASS 1'),(27.5,30.35,'STEP 4','BEST 5, ONE BY ONE')):
        a=fade(t,t0,t1,.1,.06)
        if a>0: text(c,s_,540,214,M_(42),GO,a); text(c,s2,540,306,B(80 if len(s2)<13 else 66),WH,a)
    a=fade(t,16.6,18.4,.12,.1)
    if a>0: text(c,'MAX, ON YOUR RIGHT',540,236,M_(46),CO,a)
    a=fade(t,23.9,25.08,.1,.08)
    if a>0: text(c,'STRAIGHT FLUSH',540,300,B(104),GO,a,glow=.8)
    n=sum(t>=b for b in SQ); a=fade(t,31.05,34.5,.05,.2)
    if a>0: text(c,'BET',540,290,B(120+14*min(1,2*pulse(t,SQ[max(0,n-1):n]))),GO,a*max(.25,min(1,1.4*pulse(t,SQ[max(0,n-1):n])+.25)),glow=.6)
    a=fade(t,40.0,99,.5)
    if a>0: text(c,'THE RIGGED GAME',540,1010+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1082,M_(38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1150,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((3.7,.3,12),(8.0,.25,12),(16.3,.25,12),(20.3,.2,12),(23.86,.55,9),(25.1,.25,12),(27.2,.2,12),(30.4,.25,12),(BIG,.40,10))))
