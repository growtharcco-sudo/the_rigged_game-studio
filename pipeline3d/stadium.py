"""A giant night ballpark built for poker: felt outfield, chip bases, a crowd of playing cards, a baseball on fire, and a moon that is one too."""
from city import *
from queen import limb
FZ=-1.75
def seam(n=54,b=.42):
    t=np.linspace(0,4*PI,n,endpoint=False); al=PI/2-(PI/2-b)*np.cos(t); be=t/2+b*np.sin(2*t); p=np.stack([np.sin(al)*np.cos(be),np.sin(al)*np.sin(be),np.cos(al)],1); d=np.roll(p,-1,0)-np.roll(p,1,0); d/=np.linalg.norm(d,axis=1)[:,None]; return p,d
_SP,_SD=seam(60); _SPB,_SDB=seam(150)
def bball(pos,r,R=np.eye(3),em=0,col=(.90,.86,.78),big=False,stem=0):
    p,d=(_SPB,_SDB) if big else (_SP,_SD); s=np.cross(p,d); o=[solid(1,[pos],(r,r,r),R[None],col,.45,0,em,.3)]; q=np.asarray(pos)+(p*r*1.002)@R.T
    for k in(-1,1):   # V shaped red stitches either side of the seam
        ax=s*k*.86+d*.5; ax/=np.linalg.norm(ax,axis=1)[:,None]; y=np.cross(p,ax); M=np.stack([ax,y,p],2); M=np.einsum('ij,njk->nik',R,M); h=(.055,.016,.018) if big else (.075,.026,.022); o.append(solid(1,q+(s*k*.05*r)@R.T,tuple(v*r for v in h),M,(.78,.02,.02),.4,0,stem))
    return np.concatenate(o)
def fire(p,v,t,n=420,r=.3,seed=2,k=1,L=2.2,col=((3.4,1.5,.30),(3.0,.45,.10))):   # flames streaming behind a ball at p moving along v
    g=np.random.default_rng(seed); v=np.asarray(v,float); v/=np.linalg.norm(v)+1e-9; u=(g.uniform(0,1,n)+t*3.1)%1; e=g.normal(0,1,(n,3)); e-=v*(e@v)[:,None]; q=np.asarray(p)-v*(u**1.2*L)[:,None]+e*(r*(.62*(1-u)+.10))[:,None]; q+=e*(.10*r*np.sin(t*30+u*12))[:,None]; c=np.where((g.uniform(size=n)<.5)[:,None],col[0],col[1]); return pts(q,r*.16*(1.2-u),c*((1-u)**1.4*k)[:,None])
def field():
    o=[solid(2,[[0,8,FZ-.06]],(60,60,.05),color=(.010,.075,.034),rough=.9),]
    for k in range(9): o.append(solid(2,[[0,-12,FZ-.012+.0006*k]],(48-5.2*k,)*2+(.004,),color=(.013,.115,.048) if k%2 else (.009,.082,.036),rough=.9))
    R45=rot('z',np.array(PI/4))[None]; o+=[box([[0,0,FZ]],(9.2,9.2,.010),(.20,.085,.035),.9,R=R45,r=.0),box([[0,0,FZ+.006]],(7.2,7.2,.010),(.012,.105,.045),.9,R=R45),solid(2,[[0,0,FZ+.01]],(3.7,3.7,.016),color=(.20,.085,.035),rough=.9),solid(2,[[0,-12.2,FZ+.01]],(2.6,2.6,.014),color=(.20,.085,.035),rough=.9)]
    for x,y in((10.6,0),(0,10.6),(-10.6,0)): o.append(box([[x,y,FZ+.10]],(.42,.42,.08),(.95,.93,.88),.4,R=R45,r=.03))
    for s_ in(-1,1): o.append(box([[s_*15,3.0,FZ+.022]],(21.5,.07,.006),(.95,.95,.92),.6,R=rot('z',np.array(s_*PI/4))[None]))
    o.append(box([[0,-12.2,FZ+.03]],(.36,.36,.02),(.95,.93,.88),.4,R=R45)); return np.concatenate(o)
RI=33.; ROWS=17
def stands(seed=4):
    """bowl of seats; every spectator is a playing card"""
    g=np.random.default_rng(seed); o=[]; P=[];Y=[]
    a=np.linspace(0,2*PI,72,endpoint=False)
    for lv in range(3):   # three decks, faced with glowing bands
        r=RI+lv*7.6; z0=FZ+1.2+lv*4.6; s=np.full(72,1.0); o.append(solid(0,np.stack([np.cos(a)*r,np.sin(a)*r+8,s*(z0-.55)],1),(.22,r*PI/72*1.03,.95),rot('z',a),(.030,.034,.075),.4)); o.append(solid(0,np.stack([np.cos(a)*(r-.24),np.sin(a)*(r-.24)+8,s*(z0+.22)],1),(.03,r*PI/72*1.03,.13),rot('z',a),((.10,.75,1.0),(1.0,.55,.16),(1,.16,.40))[lv],.5,0,2.0))
        for k in range(6): rr=r+.75+k*1.08; zz=z0+.25+k*.62; o.append(solid(0,np.stack([np.cos(a)*rr,np.sin(a)*rr+8,s*(zz-.62)],1),(.56,rr*PI/72*1.03,.62),rot('z',a),(.022,.026,.060),.7)); m=int(2*PI*rr/1.02); b=2*PI*(np.arange(m)+g.uniform(-.2,.2,m))/m; b=b[g.uniform(size=m)<.93]; P.append(np.stack([np.cos(b)*rr,np.sin(b)*rr+8,np.full(len(b),zz+.52)],1)); Y.append(b)
    return np.concatenate(o),np.concatenate(P),np.concatenate(Y)
SB3,CP_,CA_=stands(); gc_=np.random.default_rng(9); CIX=gc_.integers(0,52,len(CP_)); CPH=gc_.uniform(0,6.3,len(CP_)); CBK=gc_.uniform(size=len(CP_))<.22
def crowd(t,ex=.35,view=None,half=70,dim=1):   # ex: how excited. view=(cam,target): only the ones you can see
    P=CP_; m=np.ones(len(P),bool)
    if view is not None: c,tg=np.asarray(view[0],float),np.asarray(view[1],float); f=tg-c; f/=np.linalg.norm(f); d=P-c; m=(d@f)>np.linalg.norm(d,axis=1)*math.cos(math.radians(half))
    P=P[m]; ph=CPH[m]; hop=ex*.55*np.abs(np.sin(t*7+ph)); R=rot('z',CA_[m]-PI/2+.0)@rot('z',np.zeros(m.sum()))@np.repeat(RX[None],m.sum(),0)@rot('z',.16*ex*np.sin(t*7+ph*2)); a=cards(P+np.stack([0*hop,0*hop,hop],1),R,CIX[m],1.02,.02); a[:,32]=.05*dim; a[:,27:30]*=.36*dim*(.7+.6*np.sin(CPH[m]*3)[:,None]**2)*np.array([.86,.90,1.12]); return a
def sparkle(t,n=170,seed=5,k=1): g=np.random.default_rng(seed+int(t*9)); i=g.integers(0,len(CP_),n); return pts(CP_[i]+[0,0,.5],.11,np.array([2.8,2.8,3.4])*g.uniform(.2,1,n)[:,None]*k)   # camera flashes
PYA=np.array([PI*.5-.42,PI*.5+.42,PI*.5-1.15,PI*.5+1.15,PI*.5-2.0,PI*.5+2.0])
def pylons(on=(1,)*6):
    o=[]
    for a,k in zip(PYA,on):
        x,y=math.cos(a)*49,math.sin(a)*49+8; c=V3(x,y,24); f=V3(0,2,0)-c; yaw=math.atan2(f[1],f[0])+PI/2; R=rot('z',np.array(yaw))@rot('x',np.array(.38)); o.append(box([[x,y,10]],(.35,.35,14),(.05,.055,.09),.4)); o.append(box([c],(4.6,.22,2.7),(.05,.055,.09),.4,R=R[None])); g=np.array([(u,-.34,v) for u in np.linspace(-3.9,3.9,6) for v in np.linspace(-2.05,2.05,4)]); o.append(solid(1,c+g@R.T,(.52,.16,.46),R[None],(1,.95,.86) if k else (.10,.10,.12),.3,0,5.0*k))
    return np.concatenate(o)
def fworks(t,shots,n=260,z=0):   # shots: (t0,x,y,z,(r,g,b),size)
    o=[]
    for i,(t0,x,y,zz,c,s) in enumerate(shots):
        w=t-t0
        if not 0<w<1.7: continue
        g=np.random.default_rng(50+i); d=g.normal(0,1,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; r=s*(1-math.exp(-w*3.2))*g.uniform(.82,1,n)
        for h,kk in((0,1),(.07,.5),(.14,.25)): rr=s*(1-math.exp(-max(0,w-h)*3.2))*(r/(s*(1-math.exp(-w*3.2)+1e-9))); o.append(pts(V3(x,y,zz)+d*rr[:,None]-np.array([0,0,1.6*w*w]),.10*s/5,np.array(c)*(3.2*kk*max(0,1-w/1.7)**1.3*(.5+.5*np.sin(w*40+np.arange(n))))[:,None]))
    return np.concatenate(o) if o else np.zeros((0,7))
def bat(h,d,L=1.5): d=np.asarray(d,float)/np.linalg.norm(d); h=np.asarray(h,float); return np.concatenate([limb(h-d*.12,h+d*L*.45,.045,.055,(.42,.20,.07),.25,0,16),limb(h+d*L*.42,h+d*L,.060,.115,(.55,.28,.10),.22,0,18),solid(1,[h-d*.14],(.075,.075,.075),color=(.42,.20,.07),rough=.3)])
def senv(k=1): return env((.012*k,.018*k,.060*k),(.030*k,.034*k,.070*k),[((-.2,-.85,.6),28,(1.0*k,.95*k,.9*k),.2),((-1,.2,.45),18,(1.6*k,1.6*k,1.9*k),.12),((1,.4,.45),18,(1.9*k,1.6*k,1.2*k),.12)],.5)
FS=(.0030,(.050,.060,.120),(.030,.036,.105))
def slights(k=1,red=0):
    c=lambda a: (a[0],a[1]*(1-.75*red),a[2]*(1-.8*red)); P=[(math.cos(a)*47,math.sin(a)*47+8,24) for a in PYA[:4]]
    return [light((-13,-16,20),3,c((1,.93,.82)),760*k),light((16,10,18),3,c((.55,.72,1)),760*k),light((-16,18,18),3,c((1,.66,.36)),760*k)]+[light(p,1.2,c((.9,.94,1)),5200*k,(q,2,-1.7),17,9,1,False) for p,q in zip(P,(-3,3,-2,2))]
MOON=V3(0,84,47.)
def moon(t,r=15,eye=0,grin=0,em=.20,R=None):
    R=rot('z',np.array(.25))@rot('x',np.array(.5)) if R is None else R; o=[bball(MOON,r,R,em,(1,.93,.80),True,.10+.5*em)]
    if eye>0: f=V3(0,-1,-.46); f/=np.linalg.norm(f); s=V3(1,0,0); u=np.cross(s,f)*1; u=u if u[2]>0 else -u
    if eye>0:
        for q in(-1,1): d=f*.90+s*q*.36+u*.20; d/=np.linalg.norm(d); Re=np.stack([np.cross(u,d)/np.linalg.norm(np.cross(u,d)),u,d],1)@rot('z',np.array(q*.30)); o.append(solid(1,[MOON+d*r*.985],(r*.20,r*.125*eye,r*.05),Re[None],(1,.42,.06),.4,0,3.4)); o.append(solid(1,[MOON+d*r*1.035],(r*.034,r*.115*eye,r*.03),Re[None],(.01,0,0),.3))
        if grin>0:
            x=np.linspace(-1,1,17)*grin; d=f*.9+s*x[:,None]*.52+u*(-.40+.20*x**2)[:,None]; d/=np.linalg.norm(d,axis=1)[:,None]; z_=np.where(np.arange(17)%2==0,.35,-.35); Rg=np.stack([np.stack([np.cross(u,q)/np.linalg.norm(np.cross(u,q)),u,q],1)@rot('z',np.array(zz)) for q,zz in zip(d,z_*2)]); o.append(solid(1,MOON+d*r*1.0,(r*.018,r*.075,r*.03),Rg,(1,.06,.03),.4,0,3.0))
    return np.concatenate(o)
