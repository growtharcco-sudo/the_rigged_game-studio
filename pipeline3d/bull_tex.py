"""The channel's own play money (nothing like real money), cash towers with lit windows, chart boards and mystery blocks."""
import skia,numpy as np,math,os,cv2
H=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(H,'..','pipeline','fonts'); TF={}
def ft(n,s):
    if n not in TF: TF[n]=skia.Typeface.MakeFromFile(f'{F}/{n}.ttf')
    return skia.Font(TF[n],s)
def tx(c,s,x,y,f,col,al='c'): w=f.measureText(s); c.drawString(s,x-(w/2 if al=='c' else 0),y,f,skia.Paint(AntiAlias=True,Color=skia.Color(*col)))
def bullhead(c,x,y,r,col):
    p=skia.Paint(AntiAlias=True,Color=skia.Color(*col)); q=skia.Path(); q.moveTo(x-r*.5,y-r*.35); q.lineTo(x+r*.5,y-r*.35); q.cubicTo(x+r*.5,y+r*.3,x+r*.34,y+r*.5,x+r*.3,y+r*.9); q.lineTo(x-r*.3,y+r*.9); q.cubicTo(x-r*.34,y+r*.5,x-r*.5,y+r*.3,x-r*.5,y-r*.35); q.close(); c.drawPath(q,p)
    for s in(-1,1): q=skia.Path(); q.moveTo(x+s*r*.35,y-r*.38); q.cubicTo(x+s*r*.9,y-r*.25,x+s*r*1.05,y-r*.6,x+s*r*.95,y-r*1.05); q.cubicTo(x+s*r*1.35,y-r*.5,x+s*r*1.15,y+r*.1,x+s*r*.42,y-r*.02); q.close(); c.drawPath(q,p); c.drawOval(skia.Rect.MakeXYWH(x+s*r*.24-r*.09,y+r*.02,r*.18,r*.12),skia.Paint(AntiAlias=True,Color=skia.Color(214,226,196)))
def note(name,serial=None,hi=None):
    W,Hh=1400,600; s=skia.Surface(W,Hh); c=s.getCanvas(); PA=(206,222,188); G=(18,70,46); c.clear(skia.Color(*PA)); st=lambda w,col: skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,Color=skia.Color(*col))
    for cx in(250,1150):
        for k in range(26):
            a=k*math.pi/26; c.save(); c.translate(cx,210); c.rotate(math.degrees(a)*2); c.drawOval(skia.Rect(-150,-52,150,52),st(1.6,(112,156,122))); c.restore()
    for y in range(40,Hh-30,13): p=skia.Path(); p.moveTo(30,y); [p.lineTo(x,y+5*math.sin(x*.045+y)) for x in range(30,W-28,14)]; c.drawPath(p,st(1,(176,200,164)))
    c.drawRect(skia.Rect(14,14,W-14,Hh-14),st(22,G)); c.drawRect(skia.Rect(38,38,W-38,Hh-38),st(4,G))
    for x in range(36,W-20,34):
        for y in(14,Hh-14): c.drawCircle(x,y,6,skia.Paint(AntiAlias=True,Color=skia.Color(*PA)))
    c.drawOval(skia.Rect(560,64,840,356 if serial else 470),skia.Paint(AntiAlias=True,Color=skia.Color(*G))); bullhead(c,700,215 if serial else 285,92 if serial else 104,PA)
    for x in(120,W-120): tx(c,'1',x,150,ft('Playfair-Black',110),G)
    tx(c,'RIGGED BANK',330,110,ft('Playfair-Black',46),G); tx(c,'PLAY MONEY',1075,110,ft('Playfair-Black',46),G)
    if serial:
        x0,w=92,152; c.drawRoundRect(skia.Rect(70,372,W-70,562),18,18,skia.Paint(AntiAlias=True,Color=skia.Color(246,244,230))); c.drawRoundRect(skia.Rect(70,372,W-70,562),18,18,st(6,G))
        for k,d in enumerate(serial):
            on=hi is not None and d==hi
            if on: c.drawRoundRect(skia.Rect(x0+k*w+6,382,x0+k*w+w-6,552),14,14,skia.Paint(AntiAlias=True,Color=skia.Color(206,20,26)))
            tx(c,d,x0+k*w+w/2,526,ft('Inter-Black',168),(255,246,224) if on else ((20,22,20) if hi is None else (120,128,112)))
    else: tx(c,'ONE DOLLAR, ZERO TRUTH',700,545,ft('Playfair-Black',52),G)
    s.makeImageSnapshot().save(f'{H}/tex/{name}.png',skia.kPNG)
def tower(name,seed):   # a skyscraper made of cash bundles, some of them lit like windows
    W,Hh=512,1536; s=skia.Surface(W,Hh); c=s.getCanvas(); g=np.random.default_rng(seed); c.clear(skia.Color(10,24,18)); nx,ny=4,24; w,h=W/nx,Hh/ny
    for j in range(ny):
        for i in range(nx):
            x,y=i*w+4,j*h+4; lit=g.random()<.26; b=g.uniform(.6,1); col=(255,206,110) if lit else tuple(int(v*b) for v in (46,92,62)); c.drawRect(skia.Rect.MakeXYWH(x,y,w-8,h-8),skia.Paint(Color=skia.Color(*col)))
            for q in range(1,8): c.drawRect(skia.Rect.MakeXYWH(x,y+q*(h-8)/8,w-8,2),skia.Paint(Color=skia.Color(*(tuple(int(v*.72) for v in col)))))
            c.drawRect(skia.Rect.MakeXYWH(x+w*.36,y,w*.22,h-8),skia.Paint(Color=skia.Color(*((255,236,190) if lit else (150,140,104)))))
    s.makeImageSnapshot().save(f'{H}/tex/{name}.png',skia.kPNG)
def block(name,ch,bg,fg):
    s=skia.Surface(400,400); c=s.getCanvas(); c.clear(skia.Color(*bg)); c.drawRoundRect(skia.Rect(16,16,384,384),30,30,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=12,Color=skia.Color(*fg))); tx(c,ch,200,312,ft('Inter-Black',320),fg); s.makeImageSnapshot().save(f'{H}/tex/{name}.png',skia.kPNG)
if __name__=='__main__':
    os.makedirs(H+'/tex',exist_ok=True); note('nback')
    for n,q in (('you','73717049'),('leo','28475160'),('max','95072371')): note('n_'+n,q); note('n_'+n+'h',q,'7')
    for k in range(3): tower(f'tow{k}',k)
    block('bq','?',(16,40,64),(150,225,255)); block('b7','7',(190,18,24),(255,240,214))
