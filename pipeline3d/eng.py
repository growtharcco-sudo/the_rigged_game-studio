"""Python side of the ray tracer: scene building, camera, post (depth of field, bloom, light beams), frames."""
import ctypes as C, numpy as np, math, os, subprocess, cv2, skia
HERE=os.path.dirname(os.path.abspath(__file__)); FONTS=os.path.join(HERE,'..','pipeline','fonts')
so=os.path.join(HERE,'librt.so')
_cpu=next((l for l in open('/proc/cpuinfo') if l.startswith('flags')),''); _st=so+'.cpu'   # built for this exact processor: rebuild when the machine changed
if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(HERE+'/rt.c') or not os.path.exists(_st) or open(_st).read()!=_cpu:
    open(_st,'w').write(_cpu); subprocess.check_call(['gcc','-O3','-march=native','-ffast-math','-fopenmp','-shared','-fPIC',HERE+'/rt.c','-o',so,'-lm'])
lib=C.CDLL(so); fp=C.POINTER(C.c_float); f=C.c_float; i=C.c_int
def P(a): return a.ctypes.data_as(fp)
lib.set_scene.argtypes=[fp,i,fp]; lib.sample.argtypes=[fp,fp,i,fp,i,f,f]; lib.beams.argtypes=[fp,fp,i,i,f,f,i,i]; lib.resolve.argtypes=[fp,fp,i]
lib.splat.argtypes=[fp,fp,fp,fp,i,f]; lib.dof.argtypes=[fp,fp,fp,f,f,f]; lib.tonemap.argtypes=[fp,fp,f,f,f,C.c_void_p]; lib.set_sdf.argtypes=[i,fp,i,i]; lib.cloud.argtypes=[fp,fp,i,i,fp,i]; lib.hole.argtypes=[fp,fp,i,i,fp,i,f,f]
W,H=1080,1920; NP=40; CW,CH=.64,.895
def tex(path):
    a=cv2.cvtColor(cv2.imread(path),cv2.COLOR_BGR2RGBA); return lib.add_tex(a.ctypes.data_as(C.c_void_p),a.shape[1],a.shape[0])
if not os.path.exists(HERE+'/tex/atlas.png'): subprocess.check_call(['python3',HERE+'/cards_tex.py'])
ATLAS,BACK=tex(HERE+'/tex/atlas.png'),tex(HERE+'/tex/back.png')
GW,GH=1.0,1.36   # glyph cell (width, height) for digits 0-9, x, ^
def _glyphs():
    ft=skia.Font(skia.Typeface.MakeFromFile(FONTS+'/Playfair-Black.ttf'),400)
    for k,ch in enumerate('0123456789'):
        w,h=400,544; s=skia.Surface(w,h); c=s.getCanvas(); c.clear(skia.ColorBLACK); p=skia.Path(); ft.getPath(ft.unicharToGlyph(ord(ch)),p) if False else None
        path=ft.getPath(ft.unicharToGlyph(ord(ch))); b=path.computeTightBounds(); sc=min(340/b.width(),470/b.height()); m=skia.Matrix(); m.setScale(sc,sc); m.postTranslate(w/2-sc*b.centerX(),h/2-sc*b.centerY()); path.transform(m)
        c.drawPath(path,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE)); a=(s.toarray()[:,:,0]>127).astype(np.uint8)
        d=(cv2.distanceTransform(1-a,cv2.DIST_L2,5)-cv2.distanceTransform(a,cv2.DIST_L2,5))/h; d=cv2.GaussianBlur(cv2.resize(d.astype(np.float32),(200,272),interpolation=cv2.INTER_AREA),(0,0),1.0); lib.set_sdf(k,P(np.ascontiguousarray(d)),200,272)
_glyphs()
# ---- rotations (arrays of n)
def rot(axis,a):
    a=np.asarray(a,np.float64); c,s=np.cos(a),np.sin(a); o=np.ones_like(c); z=np.zeros_like(c)
    r={'x':[[o,z,z],[z,c,-s],[z,s,c]],'y':[[c,z,s],[z,o,z],[-s,z,c]],'z':[[c,-s,z],[s,c,z],[z,z,o]]}[axis]
    return np.moveaxis(np.array(r),(0,1),(-2,-1))
def smooth(a,b,x): x=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return x*x*(3-2*x)
def eio(x): x=np.clip(x,0,1); return np.where(x<.5,4*x**3,1-(-2*x+2)**3/2)
def eo(x,p=3): return 1-(1-np.clip(x,0,1))**p
def ei(x,p=3): return np.clip(x,0,1)**p
def prims(n): a=np.zeros((n,NP),np.float32); a[:,17]=a[:,22]=-1; a[:,34]=-1; a[:,[4,8,12]]=1; return a
def cards(pos,R,idx,scale=1,thick=.0032):
    n=len(pos); a=prims(n); a[:,1:4]=pos; a[:,4:13]=np.asarray(R).reshape(n,9); s=np.broadcast_to(scale,(n,)); a[:,13]=CW/2*s; a[:,14]=CH/2*s; a[:,15]=thick/2*s; a[:,16]=.045*s
    col,row=np.asarray(idx)%13,(np.asarray(idx)//13)%4; a[:,17]=ATLAS; a[:,18]=col/13; a[:,19]=row/4; a[:,20]=(col+1)/13; a[:,21]=(row+1)/4; a[:,22]=BACK; a[:,25]=a[:,26]=1
    a[:,27:30]=1; a[:,30]=.33; a[:,33]=1; a[:,34:37]=(.8,.73,.6); return a
def solid(ty,pos,h,R=None,color=(1,1,1),rough=.5,metal=0,emis=0,coat=0,r=0):
    pos=np.atleast_2d(pos); n=len(pos); a=prims(n); a[:,0]=ty; a[:,1:4]=pos; a[:,13:16]=h; a[:,16]=r; a[:,27:30]=color; a[:,30]=rough; a[:,31]=metal; a[:,32]=emis; a[:,33]=coat
    if R is not None: a[:,4:13]=np.asarray(R).reshape(-1,9)
    return a
def digits(txt,pos,R,size,depth=.16,color=(1,.64,.22),rough=.16,emis=0):
    a=solid(3,pos,0,R,color,rough,1,emis); a[:,13]=GW/2*size; a[:,14]=GH/2*size; a[:,15]=depth*size; a[:,17]=[int(c) for c in txt]; return a
def chips(pos,color,Rz=None,r=.42,h=.06): a=solid(2,pos,(r,r,h),Rz,color,.35,coat=1); a[:,38]=6; return a
def light(pos,radius,color,power,target=None,outer=None,inner=None,beam=0,shadow=True):
    d=(0,0,-1) if target is None else np.subtract(target,pos)/np.linalg.norm(np.subtract(target,pos)); c=np.array(color)*power
    return [*pos,radius,*c,*d,-2 if outer is None else math.cos(math.radians(outer)),-2 if outer is None else math.cos(math.radians(inner)),beam,0 if shadow else -1]
def cam(pos,target,fov=40,roll=0,up=(0,0,1)):
    p=np.array(pos,float); fw=np.array(target,float)-p; fw/=np.linalg.norm(fw); r=np.cross(fw,up); r/=np.linalg.norm(r); u=np.cross(r,fw); c,s=math.cos(roll),math.sin(roll); r,u=c*r+s*u,-s*r+c*u
    return np.array([*p,*r,*u,*fw,math.tan(math.radians(fov)/2)],np.float32)
FLOOR0=np.zeros(12,np.float32)
def felt(color=(.02,.11,.055),z=0,fade=0): return np.array([1,*color,.9,0,z,1.2,fade,0,0,0],np.float32)
def gloss(color=(.006,.006,.008),refl=.5,z=0,rough=.12): return np.array([1,*color,rough,refl,z,0,0,0,0,0],np.float32)
def env(top=(.02,.025,.04),bot=(.01,.008,.006),boxes=(),bg=1,sky=0):   # sky > 0: colour changes fast above the horizon, like dawn
    e=np.zeros(32,np.float32); e[:3]=top; e[3:6]=bot
    for k,(d,ang,c,soft) in enumerate(boxes[:3]): d=np.array(d,float)/np.linalg.norm(d); e[6+8*k:14+8*k]=[*d,math.cos(math.radians(ang)),*c,soft]
    e[30]=bg; e[31]=sky; return e
def mushroom(pos,h,age,sun=(-.6,-.3,.7),suncol=(3,2.2,1.5),amb=(.16,.15,.22),fire=1.5,seed=0,dens=26,firecol=(3.2,1.5,.5),skirt=1): return np.array([*pos,h,age,*sun,*suncol,*amb,fire,seed,dens,*firecol,skirt],np.float32)
def bhole(pos,rs,axis=(0,-.25,1),disc=(2.3,6.2),spin=0,glow=1,wheel=(7,11),angle=0,wtex=0,wlight=0,ball=0,balla=0,sky=1,turn=0,green=0,doppler=.55,col=(1.0,.62,.26),seed=0): return np.array([*pos,rs,*axis,*disc,spin,glow,*wheel,angle,wtex,wlight,ball,balla,sky,turn,green,doppler,*col,seed],np.float32)
class Shot:
    """build(t) -> dict(prims, cam, lights, env, floor, focus, aperture, parts, beam, exposure, bloom)"""
def render(build,t,spp=6,shutter=.36/30,scale=1,passes=4):
    w,h=int(W*scale),int(H*scale); lib.begin(w,h); mid=None
    for k in range(spp):
        d=build(t+shutter*(k+.5)/spp)
        if k==spp//2: mid=d
        a=np.ascontiguousarray(d['prims'],np.float32); lt=np.ascontiguousarray(d['lights'],np.float32); fl=d.get('floor',FLOOR0); lib.set_scene(P(a),len(a),P(fl))
        lib.sample(P(d['cam']),P(lt),len(lt),P(d['env']),k,((k*.7548777+.5)%1),((k*.5698403+.5)%1)); keep=(a,lt,fl)
    d=mid; img=np.empty((h,w,3),np.float32); z=np.empty((h,w),np.float32); lib.resolve(P(img),P(z),passes)
    if d.get('fog'):   # water: colour fades with distance, red first. (density, colour at top, colour at bottom)
        k,ct,cb=d['fog']; zz=np.minimum(z,80); g=np.linspace(0,1,h,dtype=np.float32)[:,None]; g=g*g*(3-2*g)
        for q,m in enumerate((1.25,.95,.88)): T=np.exp(-k*m*zz); img[:,:,q]=img[:,:,q]*T+(ct[q]*(1-g)+cb[q]*g)*(1-T)
    for q_,znear,sc,ss_,*zd in d.get('holes',()):   # black hole and its sky, laid behind everything nearer than znear. sc: size it is drawn at, ss_: samples
        q_=np.ascontiguousarray(q_,np.float32); cw,ch=int(w*sc),int(h*sc); b=np.zeros((ch,cw,4),np.float32); b1=np.empty_like(b)
        for k in range(ss_): lib.hole(P(d['cam']),P(b1),cw,ch,P(q_),260,(k+.5)/ss_-.5,((k*.618034+.5)%1)-.5); b1[:,:,:3]=np.minimum(b1[:,:,:3],14); b+=b1/ss_
        if sc!=1: b=cv2.resize(b,(w,h),interpolation=cv2.INTER_CUBIC)
        m=cv2.GaussianBlur((z>znear).astype(np.float32),(0,0),.6)[:,:,None]; img*=1-m*(1-np.clip(b[:,:,3:],0,1)); img+=np.maximum(b[:,:,:3],0)*m
        if zd: np.minimum(z,zd[0],out=z,where=(b[:,:,3]<.6)&(m[:,:,0]>.5))
    for q_,znear,*zd in d.get('clouds',()):   # smoke: marched at half size, laid behind everything nearer than znear
        q_=np.ascontiguousarray(q_,np.float32); cw,ch=w//2,h//2; b=np.empty((ch,cw,4),np.float32); lib.cloud(P(d['cam']),P(b),cw,ch,P(q_),d.get('cloud_steps',72)); b=cv2.resize(cv2.GaussianBlur(b,(0,0),.7),(w,h),interpolation=cv2.INTER_CUBIC); m=cv2.GaussianBlur((z>znear).astype(np.float32),(0,0),.6)[:,:,None]
        img*=1-m*(1-np.clip(b[:,:,3:],0,1)); img+=np.maximum(b[:,:,:3],0)*m
        if zd: np.minimum(z,zd[0],out=z,where=(b[:,:,3]<.6)&(m[:,:,0]>.5))   # smoke gets its own depth, for focus
    if d.get('beam'):
        qw,qh=w//4,h//4; b=np.empty((qh,qw,3),np.float32); lib.beams(P(d['cam']),P(b),qw,qh,d['beam'],d.get('beam_far',40),14,int(t*30)%8 if False else 0); b=cv2.GaussianBlur(b,(0,0),2.2); img+=cv2.resize(b,(w,h),interpolation=cv2.INTER_LINEAR)
    if d.get('parts') is not None and len(d['parts']): p=np.ascontiguousarray(d['parts'],np.float32); lib.splat(P(img),P(z),P(d['cam']),P(p),len(p),d.get('minr',1.1)*scale)
    if d.get('aperture'):
        o=np.empty_like(img); lib.dof(P(img),P(z),P(o),d['focus'],d['aperture']*h,34*scale); img=o
    np.minimum(img,60,out=img); s=cv2.resize(img,(w//4,h//4),interpolation=cv2.INTER_AREA); s=np.maximum(s-.55,0); s=np.minimum(s,8); q=cv2.resize(s,(w//16,h//16),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(s,(0,0),4*scale)*.45+cv2.resize(cv2.GaussianBlur(q,(0,0),5*scale)*.35+cv2.GaussianBlur(q,(0,0),14*scale)*.3,(w//4,h//4),interpolation=cv2.INTER_LINEAR); bl=cv2.resize(bl,(w,h),interpolation=cv2.INTER_LINEAR)
    out=np.empty((h,w,4),np.uint8); lib.tonemap(P(img),P(bl),d.get('bloom',.5),d.get('exposure',1),d.get('vignette',.6),out.ctypes.data_as(C.c_void_p)); return out
