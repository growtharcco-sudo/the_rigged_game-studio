"""The Queen: a giant gold and porcelain queen whose gown and collar are made of playing cards, and her dark palace."""
from snake import *
import snake as _s
PUR=(.10,.018,.075)
def gown(H=5.2,r0=.50,r1=2.35,t=0,sc=.46,walk=0,gold=0,seed=0):
    """cards hang like tiles from the waist (z=H) to the floor. gold 0..1: how much of it has turned to gold, from the hem up"""
    out=[]; row=sc*CH*.50; n=int(H/row)+1; k_=np.arange(n)
    for k in range(n):
        u=k/(n-1); z=H*(1-u)-.02; r=r0+(r1-r0)*(u**1.55)*(1)+.10*math.sin(u*3.1); m=int(2*PI*r/(CW*sc*.86)); a=2*PI*(np.arange(m)+.5*(k%2))/m; fold=1+(.02+.075*u)*np.sin(a*9+.6*np.sin(t*1.3+u*3))+.03*u*np.sin(a*4+t*1.1+u*4); rr=r*fold; sway=.10*u*u*math.sin(t*1.5)*(1+walk); p=np.stack([np.cos(a)*rr+sway,np.sin(a)*rr*.94+.55*walk*u*u*(np.sin(a)>0)*rr*np.sin(a)**2,np.full(m,z)],1)
        nr=np.stack([np.cos(a),np.sin(a),0*a],1); sl=math.atan((r1-r0)*1.55*max(u,.02)**.55/H); nr=nr*math.cos(sl)+np.array([0,0,1.])*math.sin(sl); y=np.array([0,0,1.])-nr*nr[:,2:3]; y/=np.linalg.norm(y,axis=1)[:,None]; q=nr*.985+y*-.12*0; tl=.13; zz=nr+tl*-y*-1; zz/=np.linalg.norm(zz,axis=1)[:,None]; yy=y-zz*(y*zz).sum(1)[:,None]; yy/=np.linalg.norm(yy,axis=1)[:,None]; xx=np.cross(yy,zz); R=np.stack([xx,yy,zz],2)
        ix=(k*11+np.arange(m)*7+seed)%52; c=cards(p,R,ix,sc,.010); band=(k%6==5); hrt=(np.sin(a*6)>.55)&(k%3==0)
        c[band|hrt,17]=BACK; c[band|hrt,18]=c[band|hrt,19]=0; c[band|hrt,20]=c[band|hrt,21]=1
        g=np.clip((gold*1.25-(1-u))*6+.4*np.sin(a*5+k),0,1); on=g>.5; c[on,27:30]=(1.25,.80,.26); c[on,31]=.55; c[on,30]=.30; out.append(c)
    z=np.linspace(H-.1,.5,9); u=1-z/H; rr=(r0+(r1-r0)*u**1.55)*.86; core=solid(1,np.stack([0*z,0*z,z],1),0,None,(.05,.008,.03),.7); core[:,13]=core[:,14]=rr; core[:,15]=.45; out.append(core)
    return np.concatenate(out)
def limb(a,b,r0,r1,col=GOLD,ro=.22,me=1,n=9):
    a=np.asarray(a,float); b=np.asarray(b,float); u=np.linspace(0,1,n)[:,None]; p=a+(b-a)*u; d=(b-a)/np.linalg.norm(b-a); e=np.cross(d,[0,0,1.] if abs(d[2])<.9 else [1.,0,0]); e/=np.linalg.norm(e); R=np.stack([e,np.cross(d,e),d],1); L=np.linalg.norm(b-a)/(n-1); q=solid(1,p,0,np.broadcast_to(R,(n,3,3)),col,ro,me); w=r0+(r1-r0)*u[:,0]; q[:,13]=q[:,14]=w; q[:,15]=np.maximum(L*1.35,w); return q
def hand(p,d,up=(0,0,1),s=1,curl=.2):   # palm at p, fingers along d
    d=np.asarray(d,float); d/=np.linalg.norm(d); sd=np.cross(d,up); sd/=np.linalg.norm(sd); u=np.cross(sd,d); p=np.asarray(p,float); o=[solid(1,[p+d*.08*s],(.105*s,.14*s,.045*s),np.stack([sd,d,u],1)[None],PORC,.18,0,coat=1)]
    for k in range(4): b=p+d*.19*s+sd*(k-1.5)*.052*s; m_=b+(d*math.cos(curl)-u*math.sin(curl))*.12*s; e=m_+(d*math.cos(curl*2.4)-u*math.sin(curl*2.4))*.11*s; o+=[limb(b,m_,.024*s,.021*s,PORC,.18,0,4),limb(m_,e,.021*s,.014*s,PORC,.18,0,4),solid(1,[e],(.013*s,.013*s,.03*s),np.stack([sd,np.cross(d,sd),d],1)[None],(.5,.01,.03),.15,0,coat=1)]
    b=p-sd*.10*s+d*.03*s; o.append(limb(b,b+(d*.8-sd*.45)*.17*s,.028*s,.018*s,PORC,.18,0,5)); return np.concatenate(o)
PORC=(.74,.56,.45)
def qhead(t=0,eye=(1,.62,.14),glow=1,smile=0,blink=0,look=0,tilt=0,nod=0,dark=0):
    """origin at the base of the neck, faces -y"""
    K=lambda c,h,R=None,col=PORC,ro=.16,me=0,em=0,co=1: solid(1,np.atleast_2d(c),h,None if R is None else (np.asarray(R)[None] if np.ndim(R)==2 else R),col,ro,me,em,co); o=[K([0,-.02,1.02],(.375,.40,.50)),K([0,-.10,.80],(.300,.315,.300)),K([0,-.205,.655],(.165,.180,.150)),K([[-.165,-.215,.885],[.165,-.215,.885]],(.165,.160,.150))]
    o.append(K([0,-.435,.945],(.038,.055,.115),rot('x',np.array(-.16)))); o.append(K([0,-.468,.862],(.050,.040,.034)))
    ez=1.045; o.append(K([[-.150,-.352,ez],[.150,-.352,ez]],(.088,.050,.050*(1-.93*blink)),np.stack([rot('y',np.array(.16)),rot('y',np.array(-.16))]),col=eye,em=6.5*glow,co=0)); o.append(K([[-.150+.03*look,-.396,ez],[.150+.03*look,-.396,ez]],(.024,.014,.046*(1-.93*blink)),col=(.02,.0,.0),co=0))
    o.append(K([[-.152,-.352,ez+.056],[.152,-.352,ez+.056]],(.108,.064,.026),np.stack([rot('y',np.array(.24)),rot('y',np.array(-.24))]),col=(.30,.02,.05),ro=.3)); o.append(K([[-.165,-.350,ez+.150],[.165,-.350,ez+.150]],(.105,.030,.012),np.stack([rot('y',np.array(.34)),rot('y',np.array(-.34))]),col=GOLD,me=1))
    w=1+.25*smile; o.append(K([[-.045*w,-.385,.735+.006*smile],[.045*w,-.385,.735+.006*smile]],(.062*w,.040,.022),np.stack([rot('y',np.array(-.22+.5*smile)),rot('y',np.array(.22-.5*smile))]),col=(.62,.008,.03),ro=.12)); o.append(K([0,-.388,.708],(.066,.040,.026),col=(.62,.008,.03),ro=.12)); o.append(K([[.235,-.30,.80]],(.014,.012,.014),col=(.02,.01,.01)))
    a=np.linspace(-.15,PI+.15,17); 
    for rr,dy,s_ in((.40,.02,.115),(.385,.18,.13),(.34,.32,.13)): o.append(K(np.stack([np.cos(a)*rr,0*a+dy,1.06+np.sin(a)*(rr+.14)],1),(s_,s_*1.1,s_),col=(.12,.012,.02),ro=.28))
    for q in(-1,1): z_=np.linspace(1.0,.36,7); o.append(K(np.stack([q*(.40+.05*np.sin(z_*9)),.10+0*z_,z_],1),(.10,.12,.09),col=(.12,.012,.02),ro=.28)); o.append(K([[q*.385,-.10,.80]],(.032,.032,.055),col=(.85,.02,.05),ro=.08)); o.append(K([[q*.385,-.10,.87]],(.020,.020,.020),col=GOLD,me=1))
    a=np.linspace(0,2*PI,34,endpoint=False); ring=np.stack([np.cos(a)*.40,np.sin(a)*.42+.04,0*a+1.46],1); o.append(K(ring,(.052,.052,.060),col=GOLD,me=1,ro=.18)); o.append(K(ring+[0,0,.075],(.030,.030,.030),col=GOLD,me=1,ro=.18))
    a=np.linspace(0,2*PI,9,endpoint=False)-PI/2; h=.40+.16*(np.abs(np.arange(9)-4.5)>3.6); h[0]=.60
    for k in range(9): b=np.array([math.cos(a[k])*.42,math.sin(a[k])*.44+.04,1.50]); e=b+np.array([math.cos(a[k])*.11,math.sin(a[k])*.11,h[k]]); o.append(limb(b,e,.060,.012,GOLD,.18,1,18)); o.append(K([e],(.045,.045,.045),col=(.80,.01,.04) if k%2==0 else GOLD,me=k%2,ro=.08)); o.append(K([b*.985+[0,0,.02]+(np.array([math.cos(a[k]),math.sin(a[k]),0])*.055)],(.040,.040,.050),col=(.80,.01,.04),ro=.06))
    o.append(limb([0,.03,-.05],[0,.02,.66],.150,.128,PORC,.18,0,40)); a=np.linspace(-PI*.9,-PI*.1,13); o.append(K(np.stack([np.cos(a)*.27,np.sin(a)*.24+.03,.04-.13*np.sin(-a)],1),(.036,.036,.036),col=GOLD,me=1)); o.append(K([0,-.24,-.17],(.055,.030,.075),col=(.80,.01,.04),ro=.06))
    b=np.concatenate(o); b=turn(b,rot('y',np.array(float(tilt)))@rot('x',np.array(float(nod))),(0,0,.45)); return b
def collar(t,n=23,sc=.62,rows=3,gold=0):   # a fan of cards standing behind her head
    o=[]
    for r in range(rows):
        m=n-2*r; a=np.linspace(-.42,PI+.42,m); rr=.92-.20*r+.02*np.sin(t*1.7+a*3); p=np.stack([np.cos(a)*rr,.34-.085*r+0*a,.62+np.sin(a)*(rr+.10)],1); y=np.stack([np.cos(a),0*a+.16,np.sin(a)],1); y/=np.linalg.norm(y,axis=1)[:,None]; z=np.array([0,-1.,.0])-y*(y@np.array([0,-1.,0]))[:,None]; z/=np.linalg.norm(z,axis=1)[:,None]; x=np.cross(y,z); R=np.stack([x,y,z],2); ix=np.array([12,25,38,51,11,24,37,50,10,23])[(np.arange(m)*3+r*4)%10] if r else (np.arange(m)*13+11)%52; c=cards(p,R,ix,sc*(1-.08*r),.010)
        if gold: c[:,27:30]=(1.25,.80,.26); c[:,31]=.55*gold; c[:,30]=.3
        o.append(c)
    return np.concatenate(o)
def queen(t,pos=(0,0,0),yaw=0,size=1,larm=None,rarm=None,H=4.0,walk=0,gold=0,collar_gold=0,seed=0,**hq):
    """larm, rarm: hand positions in her own space (she faces -y); None hangs down"""
    o=[gown(H,.46,2.05,t,.46,walk,gold,seed)]; b=.02*math.sin(t*1.6); S=lambda c,h,col=GOLD,ro=.22,me=1,co=0,R=None: solid(1,np.atleast_2d(c),h,R,col,ro,me,0,co)
    o+=[S([0,0,H+.05],(.44,.34,.30)),S([0,-.02,H+.52+b],(.52,.38,.48)),S([0,-.10,H+.66+b],(.50,.335,.36)),S([0,-.425,H+.74+b],(.075,.045,.095),(.80,.01,.04),.06,0,1),S([0,-.405,H+.74+b],(.105,.040,.125)),S([0,.02,H+.98+b],(.60,.27,.17),PORC,.18,0,1),S([[-.62,.02,H+.90+b],[.62,.02,H+.90+b]],(.19,.19,.18)),S([[0,-.36,H+.10]],(.10,.05,.12),(.80,.01,.04),.06,0,1)]
    a=np.linspace(0,2*PI,26,endpoint=False); o.append(S(np.stack([np.cos(a)*.47,np.sin(a)*.38,0*a+H+.02],1),(.055,.055,.055)))
    for sgn,h_ in((-1,rarm),(1,larm)):
        sh=np.array([sgn*.68,.0,H+.88+b]); h_=np.array([sgn*1.05,-.42,H-.35]) if h_ is None else np.asarray(h_,float); d=h_-sh; L=np.linalg.norm(d); L1=.98; m_=(sh+h_)/2; hh=math.sqrt(max(.0004,L1**2-(L/2)**2)) if L<2*L1 else .02; bend=np.array([sgn*.75,.35,-.55]); bend-=d*(bend@d)/(L*L); bend/=np.linalg.norm(bend); el=m_+bend*hh; o+=[limb(sh,el,.125,.090,n=26),limb(el,h_,.090,.058,n=26),S([el],(.092,.092,.092))]; dd=(h_-el)/np.linalg.norm(h_-el); o.append(hand(h_,dd,s=1.25)); a=np.linspace(0,2*PI,10,endpoint=False); e1=np.cross(dd,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(dd,e1); o.append(S(h_-dd*.04+(np.cos(a)[:,None]*e1+np.sin(a)[:,None]*e2)*.085,(.034,.034,.034)))
    hd=[qhead(t,**hq)]; o.append(shift(hd[0],(0,.0,H+1.02+b))); o.append(shift(collar(t,gold=collar_gold),(0,.05,H+1.02+b)))
    a=scale(np.concatenate(o),size); return shift(turn(a,rot('z',np.array(float(yaw)))),pos)
def headpos(t,pos=(0,0,0),size=1,H=4.0): return np.asarray(pos,float)+np.array([0,-.30*size,(H+2.04+.02*math.sin(t*1.6))*size])
# ---- the palace
def palace(y0=-2,y1=34,w=5.4,step=4.4,h=11,z=-1.75,curtains=True):
    o=[]; ys=np.arange(y0,y1,step)
    for s_ in(-1,1):
        n=len(ys); x=np.full(n,s_*w); f_=lambda zz: np.stack([x,ys,np.full(n,zz)],1)
        o+=[solid(2,f_(z+h/2),(.42,.42,h/2),color=(.045,.018,.045),rough=.18,coat=1),solid(2,f_(z+.22),(.66,.66,.22),color=GOLD,rough=.24,metal=1),solid(2,f_(z+.55),(.52,.52,.12),color=GOLD,rough=.24,metal=1),solid(2,f_(z+h-.3),(.62,.62,.20),color=GOLD,rough=.24,metal=1)]
        for k in range(8): a=2*PI*k/8; o.append(solid(2,np.stack([x+math.cos(a)*.42,ys+math.sin(a)*.42,np.full(n,z+h/2)],1),(.035,.035,h/2-.6),color=GOLD,rough=.3,metal=1))
        c=np.stack([x-s_*.62,ys,np.full(n,z+3.3)],1); o.append(solid(1,c,(.10,.10,.16),color=(1,.55,.18),emis=7)); o.append(solid(2,c-[0,0,.24],(.13,.13,.05),color=GOLD,rough=.25,metal=1)); o.append(box(c+[s_*.25,0,-.26],(.30,.03,.03),GOLD,.25,1))
        if curtains:
            yy=np.arange(y0+.9,y1,.36); o.append(solid(2,np.stack([np.full(len(yy),s_*(w+1.15))+.10*np.cos(np.arange(len(yy))*PI),yy,np.full(len(yy),z+h/2)],1),(.20,.20,h/2),color=(.20,.006,.030),rough=.65,coat=.25))
    return np.concatenate(o)
def moonwindow(y=36,z=6,r=4.2):   # round window at the end of the hall
    a=np.linspace(0,2*PI,40,endpoint=False); o=[solid(2,[[0,y,z]],(r,r,.05),RX[None],(.42,.36,.95),emis=1.1),solid(1,np.stack([np.cos(a)*r,0*a+y-.1,z+np.sin(a)*r],1),(.34,.22,.34),color=GOLD,rough=.3,metal=1)]
    for k in range(6): o.append(box([[0,y-.12,z]],(r,.06,.07),GOLD,.3,1,R=rot('y',np.array(k*PI/6))[None]))
    o.append(solid(2,[[0,y-.14,z]],(r*.34,r*.34,.05),RX[None],GOLD,.3,1)); return np.concatenate(o)
def qtable(r=TR_): a=_s.ptable(r); a[0,27:30]=(.13,.010,.055); return a
def motes(t,n=200,box_=(5,7,4),off=(0,2,3),seed=12,col=(1.5,.95,.4),k=1,size=.011): g=np.random.default_rng(seed); p=g.uniform(-1,1,(n,3))*box_; f_=g.uniform(0,6,n); p[:,2]=(p[:,2]+t*.18*g.uniform(.4,1.5,n)+box_[2])%(2*box_[2])-box_[2]; p[:,0]+=.25*np.sin(t*.7+f_); return pts(p+np.asarray(off),size,np.array(col)*(.25+.75*np.sin(t*1.7+f_*3)**2)[:,None]*k)
