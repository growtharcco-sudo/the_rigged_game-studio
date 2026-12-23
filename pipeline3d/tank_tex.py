"""Textures for the fish tank heist: the high roller card and the back wall of the aquarium."""
import cv2, numpy as np, skia, os, math
H=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(H,'..','pipeline','fonts')
W_,H_=640,896; s=skia.Surface(W_,H_); c=s.getCanvas(); c.clear(skia.Color(14,12,16)); p=lambda *k,**q: skia.Paint(AntiAlias=True,Color=skia.Color(*k),**q); G=(238,182,72)
f=lambda n,z: skia.Font(skia.Typeface.MakeFromFile(F+f'/{n}.ttf'),z)
def ct(t,y,ft,col): c.drawString(t,W_/2-ft.measureText(t)/2,y,ft,p(*col))
for i,(m,w) in enumerate(((26,7),(42,2))): c.drawRoundRect(skia.Rect(m,m,W_-m,H_-m),34-i*8,34-i*8,p(*G,Style=skia.Paint.kStroke_Style,StrokeWidth=w))
ct('HIGH',142,f('Playfair-Black',96),G); ct('ROLLER',236,f('Playfair-Black',96),G)
c.drawCircle(W_/2,452,158,p(38,32,30)); c.drawCircle(W_/2,452,158,p(*G,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); c.save(); q=skia.Path(); q.addCircle(W_/2,452,154); c.clipPath(q,True); c.drawCircle(W_/2,412,62,p(*G)); c.drawOval(skia.Rect(W_/2-122,488,W_/2+122,720),p(*G)); c.restore()
ct('?',442,f('Playfair-Black',96),(14,12,16)); ct('NAME',672,f('Mono-Bold',30),(190,170,140)); c.drawRect(skia.Rect(118,692,W_-118,742),p(226,214,190)); ct('NUMBER',790,f('Mono-Bold',30),(190,170,140)); c.drawRect(skia.Rect(168,806,W_-168,838),p(226,214,190))
cv2.imwrite(H+'/tex/vip.png',s.toarray()[:,:,[2,1,0]][:,:,::-1] if False else cv2.cvtColor(s.toarray(),cv2.COLOR_BGRA2BGR) if s.imageInfo().colorType()==skia.kBGRA_8888_ColorType else cv2.cvtColor(s.toarray(),cv2.COLOR_RGBA2BGR))
w,h=1536,896; y=np.linspace(0,1,h)[:,None]; x=np.linspace(0,1,w)[None]; g=np.random.default_rng(5); b=np.zeros((h,w))
for k in range(16): a=g.uniform(-.1,1.1); sl=g.uniform(-.25,.25); wd=g.uniform(.012,.05); b+=np.exp(-((x-a-sl*y)/(wd*(1+1.6*y)))**2)*g.uniform(.2,.8)*(1-y)**1.3
im=np.stack([.02+.10*(1-y)**2+.18*b,.12+.62*(1-y)**1.5+.40*b,.18+.66*(1-y)**1.2+.34*b],2) if False else np.dstack([np.broadcast_to(.02+.10*(1-y)**2,(h,w))+.16*b,np.broadcast_to(.10+.55*(1-y)**1.5,(h,w))+.36*b,np.broadcast_to(.16+.58*(1-y)**1.2,(h,w))+.30*b])
im=(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1].copy()
for k in range(26):   # rocks and coral shapes along the bottom
    cx=int(g.uniform(0,w)); r=int(g.uniform(40,150)); cv2.ellipse(im,(cx,h+10),(r,int(r*g.uniform(.6,1.5))),0,0,360,(30,24,6),-1,cv2.LINE_AA)
cv2.imwrite(H+'/tex/tank.png',cv2.GaussianBlur(im,(0,0),5))
