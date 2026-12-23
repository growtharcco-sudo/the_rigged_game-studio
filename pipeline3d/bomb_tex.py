"""Textures for atomic Vegas: neon signs, a calendar page with blast mornings circled, a lit window wall."""
import cv2, numpy as np, skia, os, math
H=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(H,'..','pipeline','fonts')
f=lambda n,z: skia.Font(skia.Typeface.MakeFromFile(F+f'/{n}.ttf'),z)
def pt(col,a=255,**q): return skia.Paint(AntiAlias=True,Color=skia.Color(*col,a),**q)
def save(s,n): im=s.toarray(colorType=skia.kBGRA_8888_ColorType)[:,:,:3].copy(); cv2.imwrite(H+f'/tex/{n}.png',im)
ST=dict(Style=skia.Paint.kStroke_Style)
def neon(txt,name,col,w,h,font,sz,vertical=False,box=True):
    s=skia.Surface(w,h); c=s.getCanvas(); c.clear(skia.Color(7,5,9)); ft=f(font,sz)
    def draw(p,stroke):
        if box: c.drawRoundRect(skia.Rect(16,16,w-16,h-16),26,26,p)
        if vertical:
            st=(h-60)/len(txt)
            for k,ch in enumerate(txt): c.drawString(ch,w/2-ft.measureText(ch)/2,30+st*(k+.5)+sz*.36,ft,p)
        else: c.drawString(txt,w/2-ft.measureText(txt)/2,h/2+sz*.36,ft,p)
    draw(pt(col,150,StrokeWidth=16,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14),**ST),1); draw(pt(col,255,StrokeWidth=9,**ST),1); draw(pt((255,246,232),255,StrokeWidth=3.2,**ST),1); save(s,name)
neon('CASINO','n_casino',(255,60,40),230,1150,'Inter-Black',165,True); neon('ATOMIC','n_atomic',(60,220,255),900,240,'Inter-Black',170); neon('COCKTAILS','n_cock',(255,170,40),900,200,'Inter-Black',128); neon('TONIGHT','n_ton',(255,70,170),230,1150,'Inter-Black',140,True)
def calendar(name,seed):
    w,h=720,960; s=skia.Surface(w,h); c=s.getCanvas(); c.clear(skia.Color(236,224,196)); g=np.random.default_rng(seed); red=(196,28,22); ink=(38,30,26)
    c.drawRect(skia.Rect(0,0,w,220),pt(red)); ft=f('Playfair-Black',104); t='BLAST TIMES'; ft=f('Playfair-Black',96); c.drawString(t,w/2-ft.measureText(t)/2,118,ft,pt((250,238,208))); ft=f('Mono-Bold',36); t='BEST SEEN BEFORE SUNRISE'; c.drawString(t,w/2-ft.measureText(t)/2,182,ft,pt((250,238,208)))
    cw=(w-60)/7; ch=(h-300)/5; ft=f('Inter-Black',50); hit=set(g.choice(np.arange(3,30),5,replace=False).tolist())
    for k in range(31):
        r,q=divmod(k,7); x=30+cw*q; y=250+ch*r; c.drawRect(skia.Rect(x,y,x+cw,y+ch),pt((170,150,120),255,StrokeWidth=2.5,**ST)); t=str(k+1); c.drawString(t,x+cw/2-ft.measureText(t)/2,y+ch/2+18,ft,pt(red if k in hit else ink))
        if k in hit:
            p=skia.Path(); 
            for j in range(41): a=j/40*2*math.pi*1.08-1.2; rr=46+3*math.sin(3*a+k); X,Y=x+cw/2+rr*1.02*math.cos(a),y+ch/2+rr*1.08*math.sin(a); (p.moveTo if j==0 else p.lineTo)(X,Y)
            c.drawPath(p,pt(red,255,StrokeWidth=8,StrokeCap=skia.Paint.kRound_Cap,**ST))
    save(s,name)
for k in range(3): calendar(f'cal{k}',k+5)
g=np.random.default_rng(3); s=skia.Surface(512,1024); c=s.getCanvas(); c.clear(skia.Color(16,12,20))   # hotel windows
for y in range(20):
    for x in range(8):
        on=g.uniform()<.50; col=[(255,196,110),(255,170,80),(255,220,160),(150,200,255)][g.choice(4,p=[.45,.3,.17,.08])]; k=g.uniform(.45,1) if on else .07; c.drawRect(skia.Rect(14+x*62,14+y*50.5,14+x*62+42,14+y*50.5+30),pt(tuple(int(v*k) for v in col)))
save(s,'windows')
