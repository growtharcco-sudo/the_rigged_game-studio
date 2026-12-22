"""Score and sound design for 070, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=50.0; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(1); O='queue/070_deck_that_never_existed/'
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2): return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
L=np.zeros(N); R=np.zeros(N)
def put(y,at,g_=1,pan=0):
    i=int(at*SR); 
    if i<0: y=y[-i:]; i=0
    y=y[:max(0,N-i)]; L[i:i+len(y)]+=y*g_*np.sqrt((1-pan)/2)*1.2; R[i:i+len(y)]+=y*g_*np.sqrt((1+pan)/2)*1.2
def T(d): return np.arange(int(d*SR))/SR
def env(xs,ys): return np.interp(t,xs,ys)
def note(f,d,a=.01,r=.8,h=(1,.5,.25,.12)): x=T(d); return sum(k*np.sin(2*np.pi*f*(n+1)*x+n) for n,k in enumerate(h))*np.minimum(x/a,1)*np.exp(-x/r)
def pad(fs,a,b,vol,cut=900):   # slow detuned chord
    x=T(b-a); y=np.zeros(len(x))
    for f in fs:
        for dt in(-.35,.0,.4): ph=2*np.pi*(f+dt)*x+g.uniform(0,6); y+=np.sin(ph)+.35*np.sin(2*ph)+.18*np.sin(3*ph)
    e=np.minimum(x/1.2,1)*np.minimum((b-a-x)/.8,1); return lp(y,cut)*e*vol/len(fs)
def boom(d=2.2,f0=70,f1=32): x=T(d); f=f1+(f0-f1)*np.exp(-x*7); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x/.7)+.25*lp(g.normal(size=len(x)),300)*np.exp(-x/.12)
def whoosh(d,lo=200,hi=3500,peak=.7):
    x=T(d); n=g.normal(size=len(x)); u=x/d; e=np.where(u<peak,(u/peak)**2.2,((1-u)/(1-peak))**1.6); a=bp(n,lo,lo*4); b=bp(n,hi*.35,hi); m=np.clip(u/peak,0,1); return (a*(1-m)+b*m)*e
def flick(b=1): x=T(.06); n=np.diff(g.normal(size=len(x)+1)); return n*np.exp(-x/.010)*np.minimum(x/.001,1)*b+.5*bp(g.normal(size=len(x)),900,2600)*np.exp(-x/.016)
def clink(f): x=T(.3); return sum(np.sin(2*np.pi*f*k*x)*np.exp(-x/(.07/k))/k for k in(1,1.52,2.03))
def shimmer(d,f0=1200): x=T(d); y=np.zeros(len(x)); 
def tick(f=1900): x=T(.05); return np.sin(2*np.pi*f*x)*np.exp(-x/.008)
def riser(d): x=T(d); u=x/d; f=90*2**(3*u); return (np.sin(2*np.pi*np.cumsum(f)/SR)*.5+bp(g.normal(size=len(x)),500,6000)*.5*u)*u**2.5
# --- harmony: D minor, dark; opens up for Earth and galaxy; back to D
for fs,a,b,v,c in[((73.42,110,146.83),0,12.6,.10,500),((58.27,87.31,146.83,174.61),12.1,18.8,.12,900),((65.41,130.81,196,329.63),18.3,22.4,.12,1100),((87.31,130.81,220,349.23),21.9,27.6,.12,1400),((58.27,116.54,174.61,293.66,440),27.4,31.9,.13,1700),((73.42,146.83),31.6,34.8,.10,420),((36.71,73.42,110,116.54),34.8,44.6,.13,520),((58.27,116.54,146.83,233.08),44.3,47.4,.14,1200),((36.71,73.42),47.4,50,.16,380)]: put(pad(fs,a,b,v,c),a)
# heartbeat pulse, faster over time
for x in np.arange(.15,12,.9): put(boom(.5,60,40),x,.20)
for x in np.arange(12.15,18.2,.45): put(boom(.4,75,45),x,.16)
for x in np.arange(22,27.2,.3): put(boom(.3,80,48),x,.13)
for x in np.arange(38.9,44.2,.9): put(boom(.5,60,38),x,.24); 
# arpeggio over numbers, Earth and galaxy
ar=[293.66,349.23,440,587.33,440,349.23]
for k,x in enumerate(np.arange(12.2,18.3,.15)): put(note(ar[k%6]*(2 if k%12>5 else 1),.5,.002,.13),x,.030,.5*np.sin(k))
for k,x in enumerate(np.arange(27.6,31.5,.13)): put(note([466.16,587.33,698.46,880,1174.66][k%5],.6,.002,.2),x,.026,.7*np.sin(k*1.3))
# A: air, slow card flutters, assembling
put(whoosh(3.4,120,1500,.3),0,.10); 
for k in range(16): put(whoosh(.35,500,4000,.5),.2+k*.2+g.uniform(0,.1),.05,g.uniform(-.8,.8))
put(whoosh(2.0,250,4500,.75),3.35,.30)
for k in range(52): put(flick(),3.35+k*.022+.93,.13,.6*np.sin(k*2))
put(boom(),5.45,.55)
for k in range(52): put(flick(),6.2+(51-k)*.034+.55,.17,.3+.3*np.sin(k)); put(flick(.5),8.02+k*.019+.5,.12,np.cos(k*.12))
put(whoosh(1.2,300,5000,.6),8.0,.18); put(whoosh(1.0,150,5000,.9),11.25,.50); put(boom(2.6,90,30),12.15,.85)
for k in range(4,68): put(clink(1500+30*(k%9)),12.15+(k-3)*.062+.2,.035,.6*np.sin(k*.5)); put(boom(.18,140,80),12.15+(k-3)*.062+.2,.05)
put(whoosh(2.2,200,3000,.5),14.6,.18); put(whoosh(.7,200,4000,.85),17.8,.28); put(boom(),18.4,.5)
put(riser(1.0),19.05,.22); put(boom(3,110,28),20.02,.95); x=T(2); put(bp(g.normal(size=len(x)),1500,9000)*np.exp(-x/.55),20.02,.10); 
for k in range(90): put(clink(g.uniform(2500,6000)),20.05+g.exponential(.6),.010,g.uniform(-1,1))
for x in np.sort(g.uniform(22.05,27.2,110)): put(flick(),x,.05+.05*(x-22)/5,g.uniform(-.9,.9))
for x in(25.47,25.76,26.17): put(tick(),x,.25); put(boom(.4,95,45),x,.35)
put(riser(2.4),25.05,.40); put(boom(3.5,120,26),27.45,1.1); x=T(2.5); put(lp(g.normal(size=len(x)),5000)*np.exp(-x/.5),27.45,.16)
for k,x in enumerate(27.75+2.4*np.linspace(0,1,46)**.8): put(tick(2300),x,.05)
for n,z in enumerate((31.62,32.42,33.18)): put(whoosh(.75,120,3200,.55),z-.05,.42-.05*n); put(boom(1.6,80-14*n,30-3*n),z+.42,.60-.08*n)
for x in np.arange(31.65,33.75,.055): put(tick(2900),x,.030)
x=T(.9); put(note(1174.66,.9,.002,.25),34.0,.05)
# G: blackout, lamp, tornado, snap
put(tick(500),34.75,.5); put(boom(2.5,70,30),34.78,.7); x=T(2.6); put(bp(g.normal(size=len(x)),250,1400)*np.minimum(x/.4,1)*np.minimum((2.6-x)/.3,1)*(1+.5*np.sin(2*np.pi*2.6*x)),34.9,.16)
for x in np.sort(g.uniform(34.9,37,46)): put(flick(),x,.08,g.uniform(-.9,.9))
put(whoosh(.85,300,5000,.9),36.9,.45)
for k in range(52): put(flick(),36.95+k*.012+.5,.12)
put(boom(2.4,120,30),37.78,1.0)
for k in range(5): put(flick(),39.15+k*.36,.30,-.5+k*.25); put(flick(.8),39.55+k*.36,.30,-.5+k*.25); put(flick(.6),42.0+k*.04,.2)
for k in range(20): put(clink(2300+g.uniform(-300,500)),42.5+g.uniform(0,.5),.07,g.uniform(-.6,.6)); put(clink(2500+g.uniform(-300,500)),43.6+g.uniform(0,.55),.09,g.uniform(-.4,.4))
put(whoosh(.9,200,1800,.6),43.3,.14); put(whoosh(1.2,300,5000,.6),44.35,.28)
for k in range(52): put(flick(.6),44.45+k*.008+.6,.09,np.cos(2*np.pi*k/52))
for f in(587.33,880,1174.66): put(note(f,2.2,.02,1.0),45.1,.035)
put(whoosh(.55,300,6000,.92),46.65,.42); put(boom(3.4,130,26),47.3,1.15); put(tick(420),47.42,.6)
for f in(73.42,110,146.83): put(note(f,2.5,.01,1.4),48.2,.10)
S=np.stack([L,R],1)
# small hall
x=T(1.9); ir=np.stack([bp(g.normal(size=len(x)),200,5000)*np.exp(-x/.42) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); wet=np.stack([fftconvolve(S[:,c],ir[:,c])[:N] for c in(0,1)],1); S=S+.22*wet
v,sr=sf.read(O+'voice2.wav'); v=v if v.ndim==1 else v.mean(1); v=v[:N]
# duck music under the voice
e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same')); duck=1-.58*np.clip(e/.05,0,1); duck=np.convolve(duck,np.ones(4800)/4800,'same'); S*=duck[:,None]
S*=.62; vw=np.stack([v,v],1)*1.0; mix=vw+S; mix=np.tanh(mix*1.05)/1.05; mix*=np.minimum(1,(D-t)/.35)[:,None]; mix/=max(1,np.abs(mix).max()/.95)
sf.write(O+'mix.wav',mix,SR,subtype='PCM_24')
T_=__import__('json').load(open(O+'timing.json'))['times']; db=lambda y:20*np.log10(np.sqrt(np.mean(y**2))+1e-9)
for n,(a,b) in enumerate(T_): s=slice(int(a*SR),int(b*SR)); print(n,'voice %.1f  music %.1f'%(db(v[s]),db(S[s])))
