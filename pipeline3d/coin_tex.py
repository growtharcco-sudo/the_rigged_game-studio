"""Our own coin (heads: Ace, tails: spade) and a made-up moon. Colour in RGB, height in alpha (used as relief)."""
import cv2, numpy as np, skia, math, os
H=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(H,'..','pipeline','fonts'); S=1024
def layer(draw):
    s=skia.Surface(S,S); c=s.getCanvas(); c.clear(skia.ColorBLACK); draw(c,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE)); return s.toarray()[:,:,0].astype(np.float32)/255
def arc_text(c,p,txt,size,r,mid,flip=False):
    f=skia.Font(skia.Typeface.MakeFromFile(F+'/Playfair-Black.ttf'),size); sp=size*.12; ws=[f.measureText(q)+sp for q in txt]; a=mid-(sum(ws)/r/2)*(-1 if flip else 1)
    for q,w in zip(txt,ws):
        a+=(w/r/2)*(-1 if flip else 1); c.save(); c.translate(S/2+r*math.cos(a),S/2+r*math.sin(a)); c.rotate(math.degrees(a)+(-90 if flip else 90)); c.drawString(q,-(w-sp)/2,size*.36,f,p); c.restore(); a+=(w/r/2)*(-1 if flip else 1)
def soft(m,r): # rounded relief from a mask
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); x=np.clip(d/r,0,1); return cv2.GaussianBlur(np.sqrt(1-(1-x)**2).astype(np.float32),(0,0),1.6)
def rim(c,p):
    p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(300); c.drawCircle(S/2,S/2,S/2-44+150,p); p.setStyle(skia.Paint.kFill_Style)
    for k in range(96): a=k*2*math.pi/96; c.drawCircle(S/2+452*math.cos(a),S/2+452*math.sin(a),8.5,p)
def spade(cx,cy,r):
    q=skia.Path(); q.moveTo(cx,cy-r); q.cubicTo(cx+r*.25,cy-r*.45,cx+r*.95,cy-r*.1,cx+r*.9,cy+r*.32); q.cubicTo(cx+r*.86,cy+r*.78,cx+r*.3,cy+r*.78,cx+r*.09,cy+r*.45); q.cubicTo(cx+r*.12,cy+r*.8,cx+r*.24,cy+r*.95,cx+r*.36,cy+r); q.lineTo(cx-r*.36,cy+r); q.cubicTo(cx-r*.24,cy+r*.95,cx-r*.12,cy+r*.8,cx-r*.09,cy+r*.45); q.cubicTo(cx-r*.3,cy+r*.78,cx-r*.86,cy+r*.78,cx-r*.9,cy+r*.32); q.cubicTo(cx-r*.95,cy-r*.1,cx-r*.25,cy-r*.45,cx,cy-r); q.close(); return q
def heads(c,p):
    rim(c,p); arc_text(c,p,'THE RIGGED GAME',74,382,-math.pi/2); arc_text(c,p,'HEADS',74,382,math.pi/2,True)
def bust(c,p):
    q=skia.Path(); q.moveTo(262,770); q.cubicTo(290,655,400,650,448,622); q.lineTo(576,622); q.cubicTo(624,650,734,655,762,770); q.cubicTo(700,830,324,830,262,770); q.close(); c.drawPath(q,p); c.drawOval(skia.Rect(402,430,622,672),p)
def hat(c,p): c.drawRoundRect(skia.Rect(400,232,624,440),18,18,p); c.drawOval(skia.Rect(326,408,698,470),p)
def face(c,p):
    for s_ in(-1,1): c.save(); c.translate(512+s_*50,520); c.rotate(s_*-14); c.drawOval(skia.Rect(-34,-14,34,14),p); c.restore()
def bow(c,p):
    q=skia.Path(); q.moveTo(512,690); q.lineTo(440,655); q.lineTo(440,725); q.close(); q.moveTo(512,690); q.lineTo(584,655); q.lineTo(584,725); q.close(); c.drawPath(q,p); c.drawCircle(512,690,17,p)
def band(c,p): c.drawRect(skia.Rect(400,378,624,412),p)
def tails(c,p): rim(c,p); arc_text(c,p,'ONE DOLLAR',74,382,-math.pi/2); arc_text(c,p,'TAILS',74,382,math.pi/2,True)
def tsp(c,p): c.drawPath(spade(512,512,235),p)
def save(name,h,dark):
    h=np.clip(h,0,1); g=cv2.GaussianBlur(h,(0,0),7); cav=np.clip((g-h)*3.2,0,1); n=cv2.GaussianBlur(np.random.default_rng(3).normal(size=(S,S)).astype(np.float32),(0,0),1.2); n/=n.std()
    v=np.clip(.80+.20*h-cav*.62-dark+n*.018,.05,1); rgb=np.stack([v*1.0,v*.985,v*.95],2); im=np.dstack([(rgb[:,:,::-1]*255),h*255]).astype(np.uint8); cv2.imwrite(H+'/tex/'+name,im)
L=layer; b=soft(L(bust),46); ht=soft(L(hat),40); f=soft(L(face),12); bw=soft(L(bow),14); bd=L(band)
save('coin_h.png',np.maximum.reduce([soft(L(heads),12)*.62,b*.55,ht*.72,bw*.85,f*1.0])-.12*bd,0*b); save('coin_t.png',np.maximum(soft(L(tails),12)*.62,soft(L(tsp),70)*.85),0*b)
# ---- moon: maria + craters (equirectangular)
MW,MH=4096,2048; g=np.random.default_rng(11); lon=(np.arange(MW)+.5)/MW*2*np.pi-np.pi; lat=np.pi/2-(np.arange(MH)+.5)/MH*np.pi; X=np.cos(lat)[:,None]*np.cos(lon)[None]; Y=np.cos(lat)[:,None]*np.sin(lon)[None]; Z=np.repeat(np.sin(lat)[:,None],MW,1); X,Y,Z=[a.astype(np.float32) for a in(X,Y,Z)]
def noise(fr,seed):
    q=np.random.default_rng(seed); o=np.zeros((MH,MW),np.float32)
    for _ in range(9): d=q.normal(size=3); d/=np.linalg.norm(d); o+=np.sin((X*d[0]+Y*d[1]+Z*d[2])*fr*q.uniform(.7,1.4)+q.uniform(0,6.28)).astype(np.float32)
    return o/3
ma=sum(noise(3*2**k,20+k)/1.6**k for k in range(6)); mar=1/(1+np.exp(-(ma-.35)*4)); h=np.full((MH,MW),.5,np.float32)+.012*sum(noise(20*2**k,40+k)/1.5**k for k in range(4)); al=.62-.30*mar+.03*sum(noise(30*2**k,60+k)/1.5**k for k in range(4))
for k in range(1500):
    c=g.normal(size=3); c/=np.linalg.norm(c); r=min(.16,.007*g.uniform(.02,1)**-.62); la=math.asin(c[2]); y0=int((math.pi/2-la-2.6*r)/math.pi*MH); y1=int((math.pi/2-la+2.6*r)/math.pi*MH)+1; y0=max(0,y0); y1=min(MH,y1); sl=slice(y0,y1)
    d=np.sqrt(np.maximum(0,2-2*(X[sl]*c[0]+Y[sl]*c[1]+Z[sl]*c[2])))/r; m=d<2.4; a=min(.34,2.6*r+.03); pr=np.where(d<1,(d**2.4-1)*.8+.35*d**6,.35*np.exp(-(d-1)*3.2)); h[sl]+=np.where(m,pr*a,0); 
    if g.uniform()<.12: al[sl]+=np.where(m,np.exp(-d*1.5)*.22,0)
im=np.dstack([np.clip(np.stack([al*.94,al*.97,al],2)*255,0,255),np.clip(h,0,1)*255]).astype(np.uint8); cv2.imwrite(H+'/tex/moon.png',im)
