"""Word-by-word captions for 3D Reels: Caps(timing_json_path, KEY words, NW spoken-word counts, first cut-off time)."""
import json, os, math
from shots_070 import text,fnt,fade,GO,WH
from eng import eo
class Caps:
    def __init__(s,path,key,nw):
        T=json.load(open(path)) if os.path.exists(path) else dict(phrases=[],words=[]); s.key=set(key.split()); s.cap=[]
        for ph,ws in zip(T['phrases'],T['words']):
            k=0
            for c in ph['cap'].split('|'):
                r=[]
                for w in c.split(): n=nw.get(w,1); r.append((w,ws[k][1],ws[k+n-1][2])); k+=n
                s.cap.append(r)
            assert k==len(ws),(k,len(ws),ph['cap'])
    def draw(s,c,t,y=1430,col=None):
        for n,ch in enumerate(s.cap):
            a=ch[0][1]-.06 if n else -1; b=min(s.cap[n+1][0][1]-.06 if n+1<len(s.cap) else 99,ch[-1][2]+.45)
            if not a<=t<b: continue
            sz=88
            while True:
                f=fnt('Inter-Black',sz); sp=f.measureText(' '); W_=[f.measureText(w.upper()) for w,_,_ in ch]
                if sum(W_)+sp*(len(ch)-1)<=910 or sz<60: break
                sz-=2
            pop=1+.10*(1-eo((t-a)/.18)) if n else 1; c.save(); c.translate(540,y); c.scale(float(pop),float(pop)); x=-(sum(W_)+sp*(len(ch)-1))/2
            for k,(w,s0,e0) in enumerate(ch):
                on=t>=s0-.05 or n==0; key=w.lower().strip('.,') in s.key; text(c,w.upper(),x,30,f,((col or {}).get(w.lower().strip('.,'),GO) if key else WH) if on else (214,210,202),1 if on else .72,0,glow=.9 if key and on else 0); x+=W_[k]+sp
            c.restore()
