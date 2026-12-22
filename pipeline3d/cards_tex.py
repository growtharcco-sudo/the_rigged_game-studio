"""Draws the channel's own playing card atlas (13 x 4 faces) and the card back. 1 cell = 512 x 716."""
import skia, math, os
HERE=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(HERE,'..','pipeline','fonts')
CW,CH=512,716; RANKS=['A','2','3','4','5','6','7','8','9','10','J','Q','K']; SUITS='shdc'
font=lambda n,s:skia.Font(skia.Typeface.MakeFromFile(f'{F}/{n}.ttf'),s)
def P(c,a=1,st=None,w=1):
    c=c.lstrip('#'); p=skia.Paint(AntiAlias=True,Color=skia.Color(int(c[:2],16),int(c[2:4],16),int(c[4:],16),int(a*255)))
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
    return p
def suit(s,cx,cy,r):
    p=skia.Path()
    def heart(k):
        p.moveTo(cx,cy+k*r); p.cubicTo(cx-1.5*r,cy-k*.05*r,cx-.8*r,cy-k*1.25*r,cx,cy-k*.42*r); p.cubicTo(cx+.8*r,cy-k*1.25*r,cx+1.5*r,cy-k*.05*r,cx,cy+k*r); p.close()
    def stem():
        p.moveTo(cx,cy+.1*r); p.cubicTo(cx+.05*r,cy+.7*r,cx+.2*r,cy+.95*r,cx+.45*r,cy+1.05*r); p.lineTo(cx-.45*r,cy+1.05*r); p.cubicTo(cx-.2*r,cy+.95*r,cx-.05*r,cy+.7*r,cx,cy+.1*r); p.close()
    if s=='h': heart(1)
    elif s=='d':
        p.moveTo(cx,cy-1.1*r); p.quadTo(cx+.25*r,cy-.4*r,cx+.78*r,cy); p.quadTo(cx+.25*r,cy+.4*r,cx,cy+1.1*r); p.quadTo(cx-.25*r,cy+.4*r,cx-.78*r,cy); p.quadTo(cx-.25*r,cy-.4*r,cx,cy-1.1*r); p.close()
    elif s=='s': heart(-1); stem()
    else:
        for dx,dy in((0,-.5),(-.5,.2),(.5,.2)): p.addCircle(cx+dx*r,cy+dy*r,.47*r)
        p.addCircle(cx,cy,.25*r); stem()
    p.setFillType(skia.PathFillType.kWinding); return p
L,M,Rr=.3,.5,.7
PIPS={'A':[(M,.5)],'2':[(M,.2),(M,.8)],'3':[(M,.2),(M,.5),(M,.8)],'4':[(L,.2),(Rr,.2),(L,.8),(Rr,.8)]}
PIPS['5']=PIPS['4']+[(M,.5)]; PIPS['6']=PIPS['4']+[(L,.5),(Rr,.5)]; PIPS['7']=PIPS['6']+[(M,.35)]
PIPS['8']=PIPS['7']+[(M,.65)]; n4=[(x,y) for x in(L,Rr) for y in(.2,.4,.6,.8)]; PIPS['9']=n4+[(M,.5)]; PIPS['10']=n4+[(M,.3),(M,.7)]
INK={'s':'15120f','c':'15120f','h':'b5141c','d':'b5141c'}
def face(c,x,y,r,s):
    c.save(); c.translate(x,y); c.clipRect(skia.Rect(0,0,CW,CH)); c.drawRect(skia.Rect(0,0,CW,CH),P('f6efe0')); ink=INK[s]
    for k in(0,1):
        c.save()
        if k: c.translate(CW,CH); c.rotate(180)
        f=font('Playfair-Black',92 if r!='10' else 78); w=f.measureText(r); c.drawString(r,62-w/2,104,f,P(ink)); c.drawPath(suit(s,62,154,29),P(ink)); c.restore()
    if r in PIPS:
        for px,py in PIPS[r]:
            R=(150 if s=='s' else 125) if r=='A' else 52
            c.save(); X,Y=px*CW,py*CH
            if py>.5: c.translate(X,Y); c.rotate(180); c.translate(-X,-Y)
            c.drawPath(suit(s,X,Y,R),P(ink)); c.restore()
        if r=='A': c.drawPath(suit(s,.5*CW,.5*CH,88 if s=='s' else 72),P('d2a13a',1,1,5))
    else:
        b=skia.Rect(112,66,CW-112,CH-66); c.drawRect(b,P(ink)); c.drawRect(b.makeInset(9,9),P('d2a13a',1,1,5))
        c.save(); c.clipRect(b.makeInset(14,14))
        for a in range(0,360,12):
            t=math.radians(a); c.drawLine(CW/2,CH/2,CW/2+600*math.cos(t),CH/2+600*math.sin(t),P('d2a13a',.35,1,4))
        c.restore(); c.drawCircle(CW/2,CH/2,118,P('f6efe0')); c.drawCircle(CW/2,CH/2,118,P('d2a13a',1,1,8))
        f=font('Playfair-Black',190); c.drawString(r,CW/2-f.measureText(r)/2,CH/2+66,f,P(ink))
        for yy in(150,CH-150): c.drawPath(suit(s,CW/2,yy,38),P('d2a13a'))
    c.restore()
def back(c,W,H):
    c.drawRect(skia.Rect(0,0,W,H),P('f6efe0')); b=skia.Rect(24,24,W-24,H-24); c.drawRect(b,P('7d0d14')); c.save(); c.clipRect(b.makeInset(16,16))
    for i in range(-H,W+H,44):
        c.drawLine(i,0,i+H,H,P('d2a13a',.75,1,3)); c.drawLine(i,H,i+H,0,P('d2a13a',.75,1,3))
    c.restore(); c.drawRect(b.makeInset(14,14),P('d2a13a',1,1,5))
    c.drawCircle(W/2,H/2,120,P('7d0d14')); c.drawCircle(W/2,H/2,120,P('d2a13a',1,1,7)); c.drawCircle(W/2,H/2,104,P('d2a13a',1,1,2)); c.drawPath(suit('s',W/2,H/2,66),P('d2a13a'))
if __name__=='__main__':
    S=skia.Surface(13*CW,4*CH); c=S.getCanvas()
    for j,s in enumerate(SUITS):
        for i,r in enumerate(RANKS): face(c,i*CW,j*CH,r,s)
    S.makeImageSnapshot().save(f'{HERE}/tex/atlas.png',skia.kPNG)
    S=skia.Surface(CW,CH); back(S.getCanvas(),CW,CH); S.makeImageSnapshot().save(f'{HERE}/tex/back.png',skia.kPNG)
