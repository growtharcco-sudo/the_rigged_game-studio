"""The house as a giant golden dragon scaled in playing cards, a black lake full of lanterns, and red gates marching to the moon."""
from stadium import *
from snake import body,head,Curve,spline
LZ=-1.75
HORN=(.92,.80,.58)
def _tube(P,r,col,ro=.3,me=0,em=0,co=0):   # a chain of beads along points P with radii r
    P=np.asarray(P,float); r=np.broadcast_to(r,(len(P),)).astype(float); d=np.gradient(P,axis=0); L=np.linalg.norm(d,axis=1); d/=L[:,None]+1e-9; e=np.cross(d,[.13,.31,.94]); e/=np.linalg.norm(e,axis=1)[:,None]; R=np.stack([e,np.cross(d,e),d],2); a=solid(1,P,0,R,col,ro,me,em,co); a[:,13]=a[:,14]=r; a[:,15]=np.maximum(L*1.15,r); return a
def dhead(pos,fw,size=1,jaw=0,t=0,glow=1,blink=0,narrow=.5,roll=0):
    fw=np.asarray(fw,float); fw=fw/np.linalg.norm(fw); sd=np.cross(fw,(0,0,1)); sd/=np.linalg.norm(sd); u=np.cross(sd,fw); M=np.stack([sd,fw,u],1); o=[]
    for q in(-1,1):
        s=np.linspace(0,1,14)[:,None]; w=.05*math.sin(t*2+q)
        o.append(_tube(np.hstack([q*(.20+.20*s+.10*np.sin(s*4)),-.20-1.05*s,.26+.62*s-.22*s*s+.05*np.sin(s*7)]),.075*(1-s[:,0])**.7+.012,HORN,.28,0,0,.6)); o.append(_tube(np.hstack([q*(.29+.42*s[5:]*1.0),-.62-.10*s[5:],.62+.42*(s[5:]-.35)]),.040*(1-s[5:,0])**.6+.008,HORN,.28,0,0,.6))
        v=np.linspace(0,1,24)[:,None]; o.append(_tube(np.hstack([q*(.17+.95*v**.8+.05*np.sin(v*9-t*4)),1.02-1.15*v**1.3,-.05-.55*v+.55*v*v+.16*np.sin(v*7-t*3.2+q)*v]),.028*(1-v[:,0])+.007,GOLD,.22,1))
        for k in range(9): a=.35+k*.30; ln=.62+.16*math.sin(k*2.3); f=np.linspace(0,1,7)[:,None]; o.append(_tube(np.hstack([q*(.36*math.sin(a)+.34*f*math.sin(a)),-.32-ln*f-.05*k*0,.02+.36*math.cos(a)+.30*f*math.cos(a)+.07*np.sin(f*5-t*5+k)]),.075*(1-f[:,0])**.8+.008,(1,.26,.04) if k%2 else (.85,.05,.03),.45,0,.35))
    for k in range(5): f=np.linspace(0,1,6)[:,None]; x=(k-2)*.07; o.append(_tube(np.hstack([0*f+x+.02*np.sin(f*6-t*5+k),.62-.16*f-.05*abs(k-2),-.24-(.50-.09*abs(k-2))*f]),.035*(1-f[:,0])+.006,(1,.26,.04),.45,0,.35))
    a=scale(np.concatenate(o),size); a=shift(turn(a,M),pos); return np.concatenate([head(pos,fw,size=size,jaw=jaw,t=t,glow=glow,blink=blink,tongue=0,narrow=narrow),a])
def dragon(path,s1,L=34,r=1.0,t=0,look=None,jaw=0,glow=1,blink=0,narrow=.5,legs=True,fins=True,hs=1.62):
    """body along path back from s1; head at the front. look: a direction, else straight ahead"""
    cs=.40*r/.42*1.15; b=body(path,s1,L,r,t,cs_=cs); card=b[:,0]==0; f=card&(b[:,17]!=BACK); b[f,27:30]=(1.05,.70,.24); b[f,30]=.45; b[f,31]=0; b[~card,27:30]=(.35,.02,.02); o=[b]; P,F_,A,U=frames(path,np.array([s1])); fw=F_[0] if look is None else np.asarray(look,float); fw=fw/np.linalg.norm(fw); hp=P[0]+F_[0]*r*.55+fw*r*.35; o.append(dhead(hp,fw,r*hs,jaw,t,glow,blink,narrow))
    if fins:
        n=int(L/(r*.62)); d=(np.arange(n)+.7)*L/n; P,F_,A,U=frames(path,s1-d); g=girth(d/L)*r; h=g*.50+.03; R=np.stack([A,U,-F_],2)@rot('x',np.array(.55)); o.append(solid(1,P+U*(g+h*.35)[:,None],np.stack([g*.07+.01,h,g*.30],1),R,(1,.24,.04),.4,0,.45))
    if legs:
        for sd_,fr in((-1,.20),(1,.23),(-1,.60),(1,.63)):
            P,F_,A,U=frames(path,np.array([s1-L*fr])); p,f_,a_,u_=P[0],F_[0],A[0],U[0]; g=girth(np.array([fr]))[0]*r; sw=.25*math.sin(t*2.2+fr*20); hip=p+a_*sd_*g*.8-u_*g*.3; kn=hip+a_*sd_*g*.95-u_*g*.55-f_*g*(.7+sw); ft=kn+f_*g*(1.15+sw)-u_*g*.75; o+=[limb(hip,kn,g*.34,g*.20,(1.0,.60,.16),.3,.6,10),limb(kn,ft,g*.19,g*.12,(1.0,.60,.16),.3,.6,10)]
            for c in(-1,0,1): e=ft+(f_*.55+a_*c*.38-u_*.18)*g*.8; o+=[limb(ft,e,g*.10,g*.07,(1,.6,.16),.3,.6,5),limb(e,e+(f_*.25-u_*.32)*g*.6,g*.06,g*.012,HORN,.2,0,5)]
    return np.concatenate(o),hp,fw
# ---- the lake
def gate(y,s=1,w=5.2,h=9.5):
    o=[]; red=(.52,.018,.014)
    for q in(-1,1):
        o+=[solid(2,[[q*w,y,LZ+h/2]],(.42,.42,h/2),color=red,rough=.22,coat=1),solid(2,[[q*w,y,LZ+.35]],(.62,.62,.40),color=GOLD,rough=.25,metal=1)]
        for z in(.30,.62,.90): o.append(solid(2,[[q*w,y,LZ+h*z]],(.47,.47,.09),color=GOLD,rough=.25,metal=1))
    o+=[box([[0,y,LZ+h*.80]],(w*1.08,.24,.26),red,.22,coat=1),box([[0,y,LZ+h*.93]],(w*1.16,.30,.30),red,.22,coat=1),box([[0,y-.26,LZ+h*.865]],(1.2,.08,.42),(.03,.06,.20),.3,coat=1),box([[0,y-.30,LZ+h*.865]],(1.28,.05,.50),GOLD,.3,1)]
    x=np.linspace(-1,1,33); z=LZ+h*1.0+.35+.95*np.abs(x)**3.2; o.append(solid(1,np.stack([x*w*1.42,0*x+y,z],1),(w*.052,1.15,.20),color=(.035,.05,.075),rough=.25,coat=1)); o.append(solid(1,np.stack([x*w*1.42,0*x+y-1.12,z-.04],1),(w*.050,.09,.09),color=GOLD,rough=.22,metal=1)); o.append(solid(1,np.stack([x*w*1.42,0*x+y,z+.22],1),(w*.050,.13,.13),color=GOLD,rough=.22,metal=1))
    return np.concatenate(o)
GATES=np.concatenate([gate(y) for y in(15,25,36,48,61)])
gl_=np.random.default_rng(41); NL=230; LX=gl_.uniform(-1,1,NL); LX=np.sign(LX)*(2.6+np.abs(LX)*21); LY=gl_.uniform(4,66,NL); LS=gl_.uniform(.20,.42,NL); LH=gl_.uniform(0,1,NL); LV=gl_.uniform(.25,.6,NL); LF=gl_.uniform(0,6.3,NL)
def lantern(p,s,col=(1,.36,.07),k=1.0):   # paper lanterns: glowing bellies, gold caps, tassels
    p=np.atleast_2d(p); s=np.broadcast_to(s,(len(p),)); k=np.broadcast_to(k,(len(p),)); c=np.broadcast_to(col,(len(p),3)); a=solid(1,p,0,None,(1,1,1),.6); a[:,13]=a[:,14]=s; a[:,15]=s*.82; a[:,27:30]=c; a[:,32]=2.3*k+.02; o=[a]
    for q in(-1,1): b=solid(2,p+np.stack([0*s,0*s,q*s*.80],1),0,None,GOLD,.3,1); b[:,13]=b[:,14]=s*.42; b[:,15]=s*.10; o.append(b)
    d=solid(2,p-np.stack([0*s,0*s,s*1.25],1),0,None,(.75,.05,.02),.6,0,0); d[:,13]=d[:,14]=s*.07; d[:,15]=s*.36; o.append(d); return np.concatenate(o)
def lanterns(t,k=1,near=0):
    z=LZ+.5+((LH*15+t*LV)%15); x=LX+.35*np.sin(t*.5+LF); m=(LY>near); fl=.82+.18*np.sin(t*6+LF*3); return lantern(np.stack([x,LY,z],1)[m],LS[m],k=(k*fl)[m])
def farlights(t,n=900,k=1): g=np.random.default_rng(6); x=g.uniform(-60,60,n); y=g.uniform(30,95,n); z=LZ+(g.uniform(0,1,n)**1.5*32+t*.3*g.uniform(.4,1,n))%32; return pts(np.stack([x,y,z],1),.13,np.array([2.6,1.05,.25])*(g.uniform(.25,1,n)*(.8+.2*np.sin(t*5+x)))[:,None]*k)
def hills():
    g=np.random.default_rng(8); o=[]
    for q in(-1,1):
        for k in range(9): x=q*(24+k*5.0+g.uniform(-2,2)); h=g.uniform(7,20); o.append(solid(1,[[x,72+g.uniform(-14,18),LZ]],(g.uniform(4,7),4,h),color=(.012,.016,.035),rough=.9))
    return np.concatenate(o)
HIL=hills(); LMOON=solid(2,[[0,150,40]],(26,26,.1),RX[None],(1,.80,.52),emis=.95)
def isle(r=3.3): a=np.linspace(0,2*PI,48,endpoint=False); return np.concatenate([solid(2,[[0,.2,LZ-.02]],(r,r,.17),color=(.10,.012,.012),rough=.14,coat=1),solid(1,np.stack([np.cos(a)*r,np.sin(a)*r+.2,0*a+LZ+.14],1),(.20,.20,.05),rot('z',a),GOLD,.25,1),solid(2,[[0,.2,LZ+.02]],(r*.93,r*.93,.14),color=(.012,.012,.020),rough=.12,coat=1)])
def dtable(r=TR_): a=ptable(r); a[0,27:30]=(.16,.008,.014); return a
LAKE=gloss((.004,.007,.014),.30,LZ,.05)
def denv(k=1): return env((.008*k,.012*k,.050*k),(.050*k,.020*k,.030*k),[((-.2,-.85,.6),28,(1.7*k,1.3*k,.95*k),.2),((-1,.2,.3),20,(.9*k,.35*k,.2*k),.15),((1,.4,.3),20,(.35*k,.55*k,1.4*k),.15)],.5)
DF=(.0075,(.105,.042,.040),(.016,.020,.066))
def dl(k=1,key=120): return [light((-4,-5,7),.8,(1,.84,.66),key*k),light((6,3,5),1,(.35,.6,1),120*k),light((-6,5,4),1,(1,.35,.12),130*k),light((0,26,16),2,(1,.62,.32),700*k),light((0,-1,6),.5,(1,.86,.7),40*k,(0,0,0),40,20)]
def breath(p,v,t,n=1500,L=7,r=1.3,k=1,seed=4,col=((3.6,1.7,.35),(3.2,.55,.10))):   # fire out of the mouth: a widening cone
    g=np.random.default_rng(seed); v=np.asarray(v,float)/np.linalg.norm(v); u=(g.uniform(0,1,n)+t*2.1)%1; e=g.normal(0,1,(n,3)); e-=v*(e@v)[:,None]; q=np.asarray(p)+v*(u*L)[:,None]+e*(r*(.05+.55*u**1.2))[:,None]+np.array([0,0,.5])*(u*u)[:,None]; c=np.where((g.uniform(size=n)<.5)[:,None],col[0],col[1]); return pts(q,.035+.13*u,c*((1-u)**1.2*k)[:,None])
