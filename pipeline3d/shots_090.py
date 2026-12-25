"""090: Weird Poker, Pai Gow Poker (split seven cards into two hands, beat the dealer twice). The dealer is a giant dragon over a lake of lanterns."""
from dragon import *
from shots_070 import text,fnt,fade,GO,WH
from shots_080 import dust,shade
from shots_086 import ci,ease,sm,stack_,slot,hcard,glowframe,HB
from shots_088 import burst,halo,GLD,RED,CYN
from capkit import Caps
HERE_Q=os.path.join(HERE,'..','queue','090_weird_poker_pai_gow')
BG=np.concatenate([GATES,HIL,LMOON]); GREY=(.35,.35,.42)
def sc(o,cp,tg,t,fov=56,roll=0,f_=8,ap=.003,L=(),parts=(),k=1,fog=DF): return dict(prims=np.concatenate([x for x in o if x is not None and len(x)]),cam=cam(cp,tg,fov,roll=roll),focus=f_,aperture=ap,lights=dl(k)+list(L),env=denv(k),floor=LAKE,fog=fog,parts=np.concatenate([farlights(t,k=k)]+[p for p in parts if len(p)]),exposure=1.1,bloom=.55,vignette=.5)
def fly(s,y0=62,x=3.0,z=4.0,n=12,step=5.6): return Curve(spline([(x*math.sin(k*1.05+s),y0-k*step,z+1.6*math.cos(k*.9+s*.9)) for k in range(n)],26))
H7=[(8,'d'),(1,'s'),(12,'s'),(5,'h'),(13,'h'),(12,'h'),(8,'c')]; FIVE=[(12,'s'),(12,'h'),(8,'d'),(8,'c'),(5,'h')]; TWO=[(1,'s'),(13,'h')]
def bigc(p,ix,sc_,ang=0,yaw=0,flip=0): R=rot('z',np.array(float(yaw+flip)))@RX@rot('z',np.array(float(ang))); return cards([p],R[None],[ix],sc_,.010),R
# ---- A: beat the dragon twice (0 to 4.9)
def shotA(t):
    c=fly(.5); s=lerp(34,59.5,1-(1-min(t/2.9,1))**2.2)+.4*max(0,t-2.9); jaw=.22+.10*math.sin(t*4)+.75*ease(t,2.35,2.75)*(1-ease(t,3.35,3.7)); P=c(np.array([s]))[0]; cp=V3(.4*math.sin(t*.7),-8.2,1.1); look=(cp+V3(0,0,.9))-P; look=look/np.linalg.norm(look)*V3(1,1,.8); wob=V3(.18*math.sin(t*1.7),0,.10*math.sin(t*2.3)); D,hp,fw=dragon(c,s,34,1.12,t,look=look+wob,jaw=jaw,narrow=.7)
    j=.05*ease(t,2.35,2.6)*(1-ease(t,3.3,3.6)); cp2=cp+V3(math.sin(t*88),0,math.cos(t*73))*j; tg=lerp(V3(0,10,4.2),hp+V3(0,0,-1.3),ease(t,.2,2.6)); fk=ease(t,2.42,2.7)*(1-ease(t,3.30,3.6)); m=hp+fw*1.9-V3(0,0,.35); pr=[breath(m,fw+V3(.55,0,.45),t,2600,7,1.5,fk)] if fk>.01 else []; o=[D,BG,lanterns(t,near=3)]
    for k,(r,s_) in enumerate(H7):
        v=float(eo((t-3.42-.05*k)/.36)); 
        if v<=0: continue
        a=k-3; f_=(tg-cp)/np.linalg.norm(tg-cp); rt=np.cross(f_,(0,0,1)); rt/=np.linalg.norm(rt); p=cp+f_*3.1+rt*a*.215+np.cross(rt,f_)*(-.30-.020*a*a-1.5*(1-v)); q,R=bigc(p,ci(r,s_),.56,-.07*a,yaw=math.atan2(-f_[0],f_[1])); o+=[q,halo(p,R,.56,GLD,1.1,.016)]
    return sc(o,cp2,tg,t,56,.03*math.sin(t*1.3),float(np.linalg.norm(cp-hp)) if t<3.4 else lerp(float(np.linalg.norm(cp-hp)),4.5,ease(t,3.4,3.8)),.0022,[light(tuple(hp+V3(-3,-5,4)),.8,(1,.84,.62),120),light((-1.2,-8.8,2.6),.4,(1,.90,.76),11*ease(t,3.2,3.6)+.01),light(tuple(m+fw*2+V3(0,0,.5)),.6,(1,.55,.18),90*fk+.01,shadow=False)],pr)
# ---- B1: the title flight (4.9 to 6.6)
def shotB(t):
    s=t-4.9; c=fly(2.2,62,3.4,4.6); u=lerp(47,59.5,min(s/1.7,1)**.8); P=c(np.array([u]))[0]; cp=V3(1.6-.9*s,-6.0,.4+.3*s); lk=cp+V3(0,0,1.5)-P; lk/=np.linalg.norm(lk); D,hp,fw=dragon(c,u,38,1.15,t,look=lk,jaw=.22+.25*ease(t,5.5,5.8),narrow=.6); return sc([D,BG,lanterns(t,near=3)],cp,lerp(V3(0,20,6.5),hp+V3(0,0,2.0),.8),t,56,.05-.04*s,float(np.linalg.norm(cp-hp)),.0016,[light(tuple(hp+V3(-3.5,-5,4)),.8,(1,.84,.62),150)],[])
# ---- your seat, the dragon deals
_DC=Curve(spline([(-9,13,-1.2),(-8.5,9,.5),(-6,7.5,2.6),(-1.5,8.6,4.4),(3.6,8.4,4.9),(5.2,6.4,4.5),(3.4,5.2,3.7),(1.0,5.2,3.05),(0,4.6,2.75)],40))
def seat(t): return V3(.08*math.sin(t*.6),-5.05,1.52),V3(0,.2,.60)
def dealer(t,look=0,jaw=.05,reach=0,narrow=.5,blink=0):   # reach: how far the head lunges over the table
    b=V3(.12*math.sin(t*1.1),0,.07*math.sin(t*1.7)); c=_DC
    if reach>0: c=Curve(np.vstack([_DC.p[:-30],spline([_DC.p[-30],_DC.p[-1]+V3(0,-1.2*reach,.25*reach),_DC.p[-1]+V3(look*1.0*reach,-3.4*reach,-1.05*reach)],24)[1:]]))
    d=c.p[-1]-c.p[-3]; L_=V3(.25*look,-1,-.30-.30*reach)+b*.5; return dragon(c,c.L,19,.62,t,look=L_,jaw=jaw,glow=1,blink=blink,narrow=narrow,legs=False,hs=1.95)
def bl(t): return max(0,1-abs(((t*.31)%1)-.5)*28)
def room(t,cp,tg,look=0,jaw=.05,reach=0,narrow=.5,moods=(0,0),pot=0): D,hp,fw=dealer(t,look,jaw,reach,narrow,bl(t)); return [D,BG,lanterns(t,near=6),isle(),dtable(),player('leo',*SEAT['leo'],t,moods[0],size=.95),player('max',*SEAT['max'],t+2,moods[1],size=.95)]+([stack_(0,-.1,10,3)] if pot else []),hp,fw
def hs(o,t,hp,parts=(),L=(),f_=2.75,sh=0): cp,tg=seat(t); cp=cp+V3(math.sin(t*88),0,math.cos(t*73))*sh; return sc(o,cp,tg,t,56,.02*math.sin(t*.8),f_,.0055,[light((-1.0,-4.6,2.9),.35,(1,.88,.72),13),light((-1.4,1.6,4.6),.5,(1,.84,.62),34)]+list(L),parts)
def shotB2(t):   # split seven cards into two hands
    o,hp,fw=room(t,*seat(t)); sp=ease(t,7.60,8.10); pr=[]; g5=float(eo((t-9.02)/.2))*(1-sm(9.7,9.9,t)); g2=float(eo((t-10.15)/.2))
    for k,(r,s_) in enumerate(H7):
        v=float(eo((t-6.62-.05*k)/.36)); p0,a0=slot(k,7); two=(r,s_) in TWO
        if two: j=TWO.index((r,s_)); p1=V3(-.24+.48*j,-1.30,1.13+.02*math.sin(t*2.6+j)); a1=.05-.10*j
        else: j=FIVE.index((r,s_)); p1,a1=slot(j,5,.19); p1=p1+V3(0,0,.05)
        p=lerp(p0,p1,sp)+V3(0,0,.25*math.sin(PI*sp)*(1 if two else .2)-(1-v)); a=lerp(a0,a1,sp); q=g2 if two else g5; z=lerp(.58,.70 if two else .55,sp); o.append(hcard(p+V3(0,0,.03*q),a,ci(r,s_),z)); o.append(glowframe(p+V3(0,0,.03*q),a,CYN if not two else GLD,.75*q,z)) if q>.02 else None
    return hs(o,t,hp,pr)
# ---- C: one rule: five must outrank two (11.3 to 15.5)
def shotC(t):
    c=Curve(spline([(10*math.cos(q),27+7*math.sin(q),3.4+1.2*math.sin(q*2)) for q in np.linspace(0,4*PI,24)],16)); D,hp,fw=dragon(c,36+5.5*(t-11.3),30,.95,t,jaw=.1); w=ease(t,13.75,14.35); wob=.03*math.sin(t*2.4)*(1-w)+.05*math.exp(-max(0,t-14.3)*2.5)*math.sin((t-14.3)*9)*(t>14.3); th=.30*w+wob; o=[D,BG,lanterns(t,near=5),isle(2.6)]; B=V3(0,.2,2.62)
    o+=[solid(2,[[0,.2,.45]],(.085,.085,2.15),color=GOLD,rough=.2,metal=1),solid(2,[[0,.2,LZ+.35]],(.8,.8,.10),color=GOLD,rough=.2,metal=1),solid(1,[B],(.17,.17,.17),color=(.8,.02,.03),rough=.1,coat=1)]; Rb=rot('y',np.array(th)); o.append(box([B],(.92,.04,.045),GOLD,.2,1,R=Rb[None]))
    for q,hand,col,z in((-1,TWO,GLD,.60),(1,FIVE,CYN,.46)):
        e=B+Rb@V3(q*.88,0,0); pan=e-V3(0,0,1.75); n=len(hand); lit=ease(t,12.96,13.3) if q>0 else 0; lit=max(lit,w if q>0 else .35*w)
        for a in(0,2.1,4.2): r=pan+V3(.46*math.cos(a+.5),.46*math.sin(a+.5)*.8,0); o.append(limb(e,r,.010,.010,GOLD,.25,1,14))
        o+=[solid(2,[pan],(.56,.46,.030),color=GOLD,rough=.2,metal=1),solid(2,[pan-V3(0,0,.07)],(.42,.34,.045),color=GOLD,rough=.2,metal=1)]
        for k,(r,s_) in enumerate(hand): v=float(eo((t-11.42-.05*k-.15*(q>0))/.4)); a=k-(n-1)/2; p=pan+V3(a*(.135 if n>2 else .22),-.10-.015*k,.50*z/.62-.015*a*a+1.6*(1-v)); cc,R=bigc(p,ci(r,s_),z,-.09*a); o.append(cc); o.append(halo(p,R,z,col,1.3*lit+.02,.018))
    pr=[burst(B+Rb@V3(.88,-.2,-1.5),t,14.42,(.5,1.8,2.4),420,3.4,9,.9,3,.018,1)]; cp=V3(.35*math.sin(t*.7),-6.5,1.55); return sc(o,cp,V3(0,.2,1.05),t,48,.02*math.sin(t),6.6,.0035,[light((-2,-4.8,4.6),.5,(1,.88,.70),42)],pr)
# ---- the showdown: dragon's two hands above, yours below; left column two cards, right column five
XT=(-1.08,-.76); XF=(-.26,.05,.36,.67,.98)
def dl_pos(k,two): return V3((XT if two else XF)[k],-.35,1.43)
def me_pos(k,two): return V3((XT if two else XF)[k]*.74+.015,-1.75,.63)
def row(o,t,two,cards_,mine,t0,col=None,k_=0,flipto=None,tf=0,dim=0,sc_=None,off=V3(0,0,0),skip=()):
    z=sc_ or (.425 if mine else .50)
    for k,(r,s_) in enumerate(cards_):
        if k in skip: continue
        v=float(eo((t-t0-.04*k)/.34)); 
        if v<=0: continue
        p=(me_pos if mine else dl_pos)(k,two)+off+V3(0,0,.015*math.sin(t*2.4+k)); fl=(1-v)*PI; ix=(r,s_)
        if flipto is not None: f=ease(t,tf+.04*k,tf+.30+.04*k); fl=f*PI if f<.5 else (f-1)*PI; ix=(r,s_) if f<.5 else flipto[k]
        c,R=bigc(p,ci(*ix),z,flip=fl); c[:,27:30]*=1-.62*dim; o.append(c)
        if col is not None and k_>.02: o.append(halo(p,R,z,col,1.7*k_,.016))
D1T,D1F=[(12,'d'),(10,'c')],[(11,'s'),(11,'d'),(4,'h'),(4,'c'),(9,'s')]; D2T,D2F=[(9,'d'),(9,'c')],[(10,'h'),(10,'d'),(10,'s'),(4,'h'),(4,'c')]; D3T=[(1,'d'),(1,'c')]; D4T=[(1,'d'),(13,'c')]
gc=np.random.default_rng(5); NC=170; CP3=gc.normal(0,1,(NC,3)); CE=gc.uniform(-3,3,(NC,3)); CT=gc.uniform(0,.35,NC)
# ---- D: win both, lose both (15.5 to 20.1)
def shotD(t):
    w=ease(t,16.0,16.25)*(1-sm(17.45,17.6,t)); lo=ease(t,17.95,18.2); go=18.95; bite=ease(t,18.62,19.08)*(1-ease(t,19.25,19.95)); jaw=.05+.95*ease(t,18.5,18.95)*(1-ease(t,19.05,19.16)); o,hp,fw=room(t,*seat(t),jaw=jaw,reach=bite,narrow=.5+.5*lo,moods=(1 if w>.5 else (-1 if lo>.5 else 0),)*2); pr=[]
    a=(1-sm(18.5,18.7,t)) ; lift=V3(0,0,0)
    for two,mine_,d1,d2 in((True,TWO,D1T,D2T),(False,FIVE,D1F,D2F)):
        d=1 if two else 0; rise=V3(0,0,2.8*ease(t,18.45,18.85)); row(o,t,two,d1,False,15.52,RED,lo,d2,17.62,.8*w,off=rise); row(o,t,two,mine_,True,15.60,CYN if lo<.02 else GREY,max(w,.0),dim=lo*.8)
    # your bet: a stack of gold on the rail; paid double, then eaten
    B=V3(.0,-2.55,.02); n=8; alive=t<go+.06
    if alive: o.append(coins(np.stack([np.full(n,B[0]),np.full(n,-.98),.03+.052*np.arange(n)],1),rot('z',np.arange(n)*.7),.20)) 
    u=np.clip((t-17.0-CT)/.55,0,1); m=(u>0)&(u<1)
    if m.any(): p=V3(0,2.6,2.2)*(1-u[:,None])+V3(0,-1.1,.1)*u[:,None]+CP3*[.25,.15,.1]*(.3+u[:,None])+np.array([0,0,1.])*(4*u*(1-u)*.5)[:,None]; o.append(coins(p[m],eul(*(CE+u[:,None]*7).T)[m],.085))
    pr.append(burst(V3(0,-1.0,.4),t,17.5,(3,1.6,.4),260,2.6,3,.8,3,.014,1)); pr.append(burst(V3(0,-1.0,.4),t,19.05,(3.2,.7,.15),420,3.4,4,.9,3,.018,1)); return hs(o,t,hp,pr,sh=.05*math.exp(-abs(t-19.08)*8),f_=lerp(3.6,4.1,bite))
# ---- E: push (20.1 to 25.7)
E10=np.array([(x,z) for z,n in((2.55,3),(1.62,4),(.69,3)) for x in [(i-(n-1)/2)*.80 for i in range(n)]]); PUSH4=[0,4,5,8]
def shotE(t):
    if t<23.3:
        g5=float(eo((t-20.62)/.25)); g2=float(eo((t-21.0)/.25)); ps=ease(t,21.9,22.2); o,hp,fw=room(t,*seat(t),look=-.4*g2,moods=(0,0),pot=0); row(o,t,False,FIVE,True,20.12,CYN,g5*(1-.75*ps)); row(o,t,False,D1F,False,20.12,dim=.7*g5); row(o,t,True,TWO,True,20.12,dim=.7*g2); row(o,t,True,D3T,False,20.12,RED,g2*(1-.75*ps)); n=8; o.append(coins(np.stack([0*np.arange(n)+.25*math.sin(ps*PI*4)*(1-ps),np.full(n,-.98),.03+.052*np.arange(n)],1),rot('z',np.arange(n)*.7),.20)); return hs(o,t,hp,[burst(V3(-.7,-1.8,.7),t,21.02,(3.2,.4,.12),160,1.8,3,.6,2,.012,1),burst(V3(.4,-1.8,.7),t,20.64,(.5,1.8,2.4),200,2,4,.6,2,.012,1)])
    c=Curve(spline([(9*math.cos(q),30+7*math.sin(q),5.4+1.0*math.sin(q*2)) for q in np.linspace(0,4*PI,24)],16)); D,hp,fw=dragon(c,34+5*(t-23.3),28,.95,t,jaw=.1); o=[D,BG,lanterns(t,near=9,k=.7)]; p=[];k_=[];col=[]; pr=[]
    for i,(x,z) in enumerate(E10):
        v=float(eo((t-23.32-.03*i)/.5)); on=ease(t,24.02+.16*PUSH4.index(i),24.27+.16*PUSH4.index(i)) if i in PUSH4 else 0; p.append((x+.03*math.sin(t*1.3+i),0,z-3.2*(1-v)+.05*math.sin(t*1.7+i*2))); k_.append(.10+1.05*on); col.append((1,.40,.06) if on>0 else (.30,.16,.12)); pr.append(burst(V3(x,-.3,z),t,24.05+.16*PUSH4.index(i),(3,1.5,.4),150,1.9,i,.7,2,.016,1)) if i in PUSH4 else None
    o.append(lantern(np.array(p),.285,np.array(col),np.array(k_))); cp=V3(.25*math.sin(t*.8),-6.3,1.5); return sc(o,cp,V3(0,0,1.62),t,50,.02*math.sin(t),6.3,.003,[light((-2,-4.6,4.4),.5,(1,.86,.66),30)],pr)
# ---- F: the dragon wins ties (25.7 to 31.5)
def shotF(t):
    q=ease(t,27.0,27.6); br=ease(t,30.15,30.5)*(1-ease(t,31.05,31.4)); jaw=.05+.9*ease(t,29.85,30.2)*(1-ease(t,31.1,31.4)); o,hp,fw=room(t,*seat(t),look=.5*math.sin(t*1.4)*(1-q),jaw=jaw,narrow=.5+.5*ease(t,29.6,29.9),moods=(-1 if t>30.3 else 0,)*2); tie=ease(t,28.9,29.2)*(1-sm(29.95,30.1,t)); pr=[]; bn=ease(t,30.35,30.95)
    for k in range(2):
        for mine,(r,s_) in((0,D4T[k]),(1,TWO[k])):
            v=float(eo((t-27.02-.10*k-.12*mine)/.4)); 
            if v<=0: continue
            p=V3(-.31+.62*k,-1.0,1.36) if not mine else V3(-.31+.62*k,-1.75,.50); p=p+V3(0,0,.02*math.sin(t*2.4+k+mine)-1.2*(1-v)*(1 if mine else -1)); z=.70 if not mine else .68; cc,R=bigc(p,ci(r,s_),z,(.05-.10*k)*.8,flip=(1-v)*PI); 
            if mine: cc[:,27:30]=np.array([1,1,1.])*(1-bn)+np.array([.10,.05,.03])*bn; 
            o.append(cc); hl=(GLD,1.4*tie) if t<29.95 else ((RED,1.9*ease(t,30.3,30.6)) if not mine else (RED,1.2*bn*(1-ease(t,31.0,31.4)))); o.append(halo(p,R,z,hl[0],hl[1]+.01,.022))
            if mine and bn>0: g=np.random.default_rng(k); n=900; u=(g.uniform(0,1,n)+t*1.3)%1; pr.append(pts(np.stack([p[0]+g.uniform(-.24,.24,n),np.full(n,p[1]-.05),p[2]-.34+u*.95],1),.009,np.array([3.4,1.1,.18])*((1-u)*bn)[:,None]))
    m=hp+fw*.95-V3(0,0,.2); e=V3(0,-1.9,.45); pr.append(breath(m,e-m,t,2200,5.4,.75,br)) if br>.01 else None; return hs(o,t,hp,pr,[light(tuple(lerp(m,e,.55)+V3(0,-.4,.6)),.4,(1,.50,.14),14*br+.01,shadow=False)],3.6,.03*br)
# ---- G: five percent (31.5 to 35.1)
GX=[(i-4.5)*.222 for i in range(10)]
def shotG(t):
    n=10; o=[BG,lanterns(t,near=6),isle(),dtable()]; w=ease(t,32.35,32.7); near=ease(t,32.7,33.75); mid=ease(t,33.8,34.0); jaw=.10+.35*near*(1-ease(t,34.45,34.6))+.08*math.sin(t*5); P0=V3(4.6,2.6,2.9); P1=V3(1.75,.75,1.10); hp0=lerp(P0,P1,near)+V3(0,0,.05*math.sin(t*2)); c=Curve(spline([(6,14,-1),(8.5,9,2.0),(7.6,5.4,3.8),hp0+V3(2.2,2.0,1.1),hp0+V3(.9,.75,.35),hp0],34)); D,hp,fw=dragon(c,c.L,17,.60,t,look=V3(-1,-.62,-.20),jaw=jaw,narrow=.8,legs=False,hs=1.75,blink=bl(t)); o.append(D); mo=hp+fw*1.15-V3(0,0,.12); pr=[]
    for i in range(10):
        v=float(eo((t-31.55-.045*i)/.4)); k=np.arange(n); y=-1.35+.10*(i%2)*0; take=(i==9)&(k>=5); u=np.clip((t-34.02-.11*(k-5))/.42,0,1)*take; p=np.stack([np.full(n,GX[i]),np.full(n,y),.03+.060*k+2.4*(1-v)],1); p=p+(mo-p)*(u**1.4)[:,None]+np.array([0,0,1.])*(4*u*(1-u)*.35)[:,None]; keep=u<1; o.append(coins(p[keep],(rot('z',k*.7+i)@rot('x',u*7))[keep],.103))
        if i==9 and mid>0: a=solid(2,[[GX[9],y,.03+.060*7]],(.112,.112,.15),color=(1,.08,.03),rough=.5,emis=1.8); a[:,33]=0; ring=np.linspace(0,2*PI,26,endpoint=False); o.append(solid(1,np.stack([GX[9]+np.cos(ring)*.130,y+np.sin(ring)*.130,0*ring+.315],1),(.012,.012,.012),color=(1,.06,.03),emis=2.4*mid*(t<34.6)))
    for k in range(5): pr.append(burst(mo,t,34.44+.11*k,(3,1.4,.35),70,1.4,k,.5,2,.012,1))
    cp=V3(-.35+.25*(t-31.5)/3.6,-5.5,1.75); return sc(o,cp,V3(.10,-.7,.52),t,46,.015*math.sin(t),4.3,.005,[light((-1.6,-4.6,3.4),.4,(1,.88,.70),24),light(tuple(hp+V3(-1.6,-2.2,1.8)),.4,(1,.84,.62),12)],pr)
# ---- H: small bites (35.1 to the end)
DK=40.72; NB_=[38.98,39.42,40.02]
def coil(t,tight=0):   # the lake itself is the dragon: a huge ring around your little table
    a=np.linspace(2.2*2*PI,0,60); r=9.6+2.3*a/(2*PI)-.7*tight; return np.stack([np.cos(a-1.9)*r,2+np.sin(a-1.9)*r,-1.0+.45*np.sin(a*3+t*.7)+.0*a],1)
def shotH(t):
    dark=t>=DK; k=1. if not dark else .012; q=ease(t,37.0,38.7); near=ease(t,38.2,38.95); P=coil(t,q); hp0=lerp(V3(-3.6,-3.6,3.2),V3(-1.75,.30,1.28),near)
    nb=0
    for b in NB_: nb+=math.exp(-((t-b)/.10)**2)
    hp0=hp0+V3(.32,-.12,-.22)*min(nb,1); 
    if dark: hp0=V3(0,3.4,2.5)
    end=np.array([P[-1],P[-1]+V3(-2.4,2.6,2.4),lerp(V3(-7,0,4.6),V3(-6.2,2.2,3.7),near),hp0+V3(-2.0,1.0,.9),hp0+V3(-.8,.45,.25),hp0]); 
    if dark: end=np.array([P[-1],(-8,2,3),(-6,7,5.2),(-1,8.5,5),(1.2,6.4,3.8),hp0+V3(0,1.0,.35),hp0])
    c=Curve(np.vstack([P[:-1],spline(end,18)])); jaw=.08+.5*max(0,math.sin((t-38.7)*PI/.44))*(38.7<t<40.3) if not dark else .05+.10*ease(t,42.4,43.2); lk=V3(1,-.38,-.30) if not dark else V3(0,-1,-.10); bk=0 if not dark else (1-ease(t,41.0,41.25))+sm(42.55,42.62,t)*(1-sm(42.68,42.82,t)); D,hp,fw=dragon(c,c.L,64 if not dark else 30,.82,t,look=lk,jaw=jaw,narrow=.75,legs=False,hs=1.7,glow=1 if not dark else 1.25,blink=min(bk,1)); eaten=sum(t>b+.03 for b in NB_); o=[D]
    if not dark:
        o+=[BG,lanterns(t,near=13),isle(),dtable(),player('leo',*SEAT['leo'],t,1 if t<38.2 else -1,size=.95),player('max',*SEAT['max'],t,1 if t<38.2 else -1,size=.95),player('ray',*SEAT['ray'],t,1 if t<38.2 else -1,size=.95)]; hs_=(9,7,8,6); 
        for i,(x,y) in enumerate(((-.42,-.35),(-.05,-.62),(-.10,-.05),(.36,-.32))): n=hs_[i]-(2*eaten if i==0 else (eaten if i==2 else 0)); n=max(n,1); o.append(coins(np.stack([np.full(n,x),np.full(n,y),.03+.10*np.arange(n)],1),rot('z',np.arange(n)*.8),.19))
        g=np.random.default_rng(2); lp=np.stack([g.uniform(-7,7,26),g.uniform(-5,11,26),LZ+.15+0*g.uniform(0,1,26)],1); m=np.hypot(lp[:,0],lp[:,1]-.2)>4.0; o.append(lantern(lp[m]+np.stack([.2*np.sin(t*.6+lp[m][:,1]),0*lp[m][:,0],.03*np.sin(t*2+lp[m][:,0])],1),.24,(1,.36,.07),.9))
    pr=[burst(hp+fw*1.0,t,b+.04,(3,1.5,.4),160,1.7,i,.6,3,.013,1) for i,b in enumerate(NB_)]; cp=lerp(V3(1.6,-5.4,1.5),V3(6.5,-19,17.5),ease(t,35.4,37.6)); cp=lerp(cp,V3(1.9,-5.6,2.5),ease(t,37.75,38.85)); tg=lerp(V3(-.1,.3,.55),V3(0,2.2,-.6),ease(t,35.4,37.6)); tg=lerp(tg,V3(-.45,-.2,.72),ease(t,37.75,38.85))
    if dark: cp=V3(0,-4.2,2.4); tg=hp+V3(0,0,-.62)
    d=sc(o,cp,tg,t,50 if not dark else 44,.02*math.sin(t)*(not dark),float(np.linalg.norm(cp-tg)),.0035 if not dark else .001,[light((-2.2,-4.6,4.6),.5,(1,.88,.70),34*k),light((-9,-12,22),3,(1,.72,.42),1100*k*ease(t,35.4,37.2)),light((14,2,16),3,(.35,.55,1),800*k*ease(t,35.4,37.2))]+([light((-4,7,6),.8,(1,.35,.10),5)] if dark else []),pr,k)
    if dark: d['parts']=None; d['fog']=None; d['floor']=felt((0,0,0),-6)
    return d
TOTAL=44.0
SHOTS=[(0,4.9,shotA),(4.9,6.6,shotB),(6.6,11.3,shotB2),(11.3,15.5,shotC),(15.5,20.1,shotD),(20.1,23.3,shotE),(23.3,25.7,shotE),(25.7,31.5,shotF),(31.5,35.1,shotG),(35.1,TOTAL,shotH)]
def build_at(t0):
    for a,b,f_ in SHOTS:
        if a<=t0+1e-6<b: return f_
    return shotH
CP=Caps(HERE_Q+'/timing.json','beat dragon twice 7 5 2 pai gow poker two one rule stronger paid takes push four ten sneaky ace king tie wins win five percent keep slow safe chase small bites',{}); RD=(255,84,66); CC_=(96,226,255)
def overlay(c,t):
    if t<DK+.02: shade(c,0,330,.45); shade(c,1920,1180,.62); text(c,'THE RIGGED GAME',540,118,fnt('Mono-Bold',28),(235,220,205),.75)
    CP.draw(c,t,col=dict(takes=RD,sneaky=RD,bites=RD,keep=RD))
    B=lambda z: fnt('Inter-Black',z); M_=lambda z: fnt('Mono-Bold',z); CO=(235,228,220)
    def lab(a0,a1,s,y=300,z=110,col=GO,sub=None,g=.7):
        a=fade(t,a0,a1,.07,.06)
        if a>0:
            text(c,s,540,y,B(z),col,a,glow=g)
            if sub: text(c,sub,540,y+76,M_(46),CO,a)
    a=fade(t,-1,4.8,.01,.1)
    if a>0: text(c,'WEIRD POKER',540,222,M_(50),GO,a,glow=.4)
    a=fade(t,5.62,6.62,.08,.06)
    if a>0: text(c,'PAI GOW',540,400,fnt('Playfair-Black',200),GO,a,glow=.8); text(c,'POKER',540,520,fnt('Playfair-Black',110),GO,a,glow=.7)
    lab(7.9,9.0,'2 HANDS',z=120); lab(9.02,10.12,'5 CARDS',z=120,col=CC_); lab(10.15,11.25,'+ 2 CARDS',z=120)
    lab(13.6,15.45,'5 MUST BEAT 2',z=100,col=CC_,sub='THE ONLY RULE')
    lab(16.02,17.55,'BEAT BOTH = PAID',z=88,col=CC_); lab(18.1,20.05,'LOSE BOTH = GONE',z=86,col=RD)
    lab(21.9,23.25,'PUSH',z=170); lab(24.2,25.65,'4 IN 10',z=150,sub='HANDS END IN A PUSH')
    lab(28.95,29.93,'A TIE?',z=150); lab(30.35,31.45,'DRAGON WINS',z=112,col=RD)
    lab(32.45,33.7,'YOU WIN 100',z=112,col=CC_); lab(33.8,35.05,'5 FOR THE HOUSE',z=92,col=RD)
    a=fade(t,41.35,99,.45)
    if a>0: text(c,'THE RIGGED GAME',540,1296+14*(1-a),fnt('Playfair-Black',98),GO,a,glow=.7); text(c,'HOW CASINOS REALLY WORK',540,1368,M_(38),(240,230,210),a); text(c,'Education only. Not gambling advice. 18+',540,1436,fnt('Inter-Bold',30),(190,182,168),a*.9)
def flash(t): return min(1,sum(k*math.exp(-(t-b)*r) if t>=b else 0 for b,k,r in((2.5,.25,8),(4.9,.25,12),(6.6,.2,12),(11.3,.2,12),(15.5,.2,12),(19.06,.35,10),(20.1,.2,12),(23.3,.2,12),(25.7,.2,12),(30.3,.3,8),(31.5,.2,12),(35.1,.2,12))))
