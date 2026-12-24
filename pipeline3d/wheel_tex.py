"""An American roulette wheel unrolled into a strip (38 pockets, 0 and 00), and a wall calendar page that says TUESDAY."""
import cv2, numpy as np, skia, os, math
H=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(H,'..','pipeline','fonts'); fnt=lambda n,z: skia.Font(skia.Typeface.MakeFromFile(F+f'/{n}.ttf'),z)
P=lambda c,**q: skia.Paint(AntiAlias=True,Color=skia.Color(*c),**q)
ORDER=['0','28','9','26','30','11','7','20','32','17','5','22','34','15','3','24','36','13','1','00','27','10','25','29','12','8','19','31','18','6','21','33','16','4','23','35','14','2']
RED={1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}; assert sorted(int(x) for x in ORDER if x!='00')==list(range(37)) and len(ORDER)==38
W,HH=38*216,1200; s=skia.Surface(W,HH); c=s.getCanvas(); gold=(255,190,84); cw=216
c.clear(skia.Color(60,26,12))
for k,n in enumerate(ORDER):   # y=0 is the outer rim
    x=k*cw; col=(8,150,62) if n in('0','00') else (176,16,22) if int(n) in RED else (17,15,19)
    c.drawRect(skia.Rect(x,150,x+cw,650),P(col)); c.drawRect(skia.Rect(x,680,x+cw,1100),P(tuple(int(v*.62) for v in col)))
    f=fnt('Playfair-Black',230 if len(n)==1 else 178); w=f.measureText(n); c.save(); c.translate(x+cw/2,400); c.scale(1,-1); c.drawString(n,-w/2,72,f,P((255,240,214))); c.restore()   # tops point at the hub: readable from the near side
for k in range(39): c.drawRect(skia.Rect(k*cw-7,130,k*cw+7,1110),P(gold))
for y0,y1 in((118,150),(650,680),(1100,1140),(0,26)): c.drawRect(skia.Rect(0,y0,W,y1),P(gold))
for k in range(38):   # studs on the wooden rim
    x=(k+.5)*cw; p=skia.Path(); p.moveTo(x,46); p.lineTo(x+34,72); p.lineTo(x,98); p.lineTo(x-34,72); p.close(); c.drawPath(p,P(gold))
cv2.imwrite(H+'/tex/wheel.png',s.toarray(colorType=skia.kBGRA_8888_ColorType)[:,:,:3])
s=skia.Surface(900,900); c=s.getCanvas(); c.clear(skia.Color(240,230,206)); c.drawRect(skia.Rect(0,0,900,230),P((188,24,22)))
f=fnt('Playfair-Black',150); t='TUESDAY'; w=f.measureText(t); f=fnt('Playfair-Black',150*min(1,820/w)); w=f.measureText(t); c.drawString(t,450-w/2,168,f,P((255,244,220)))
f=fnt('Playfair-Black',400); t='JUST'; f=fnt('Playfair-Black',250); w=f.measureText(t); c.drawString(t,450-w/2,500,f,P((36,28,26))); f=fnt('Playfair-Black',168); t='ANOTHER'; w=f.measureText(t); c.drawString(t,450-w/2,680,f,P((36,28,26))); t='ONE'; w=f.measureText(t); c.drawString(t,450-w/2,850,f,P((188,24,22)))
cv2.imwrite(H+'/tex/tuesday.png',s.toarray(colorType=skia.kBGRA_8888_ColorType)[:,:,:3])
