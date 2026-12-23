"""Score and sound design for 080, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=49.5; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(1); O='queue/080_infinite_coin_game/'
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
def ring(f=2100,d=1.1,k=1): x=T(d); return k*sum(a*np.sin(2*np.pi*f*r*x+r)*np.exp(-x*b) for a,r,b in((1,1,4.5),(.6,2.32,6),(.45,3.61,9),(.25,5.2,14)))+bp(g.normal(size=len(x)),4000,9000)*np.exp(-x/.004)*.5
def coinrun(a,b,n,v,lo=1900,hi=3600):
    for x in np.sort(g.uniform(a,b,n)): put(clink(g.uniform(lo,hi)),x,v*g.uniform(.4,1),g.uniform(-.8,.8))
# harmony: A minor, dark at the table; opens to F, C, G on the way up; dies at the two dollars
for fs,a,b,v,c in[((55,82.41,110,164.81),0,5.1,.12,650),((55,110,130.81,164.81),4.9,9.7,.10,600),((51.91,77.78,103.83),9.5,12.9,.12,420),((43.65,87.31,130.81,174.61),12.7,17.0,.12,900),((65.41,98,130.81,196,329.63),16.7,21.4,.13,1300),((49,98,146.83,196,293.66,392),21.2,24.3,.15,1700),((43.65,87.31,130.81,220,349.23),24.1,29.0,.14,1500),((55,110,164.81,220,329.63,493.88),28.8,33.35,.15,2000),((55,82.41),33.6,37.6,.08,320),((55,103.83,130.81,155.56),37.3,43.2,.12,800),((41.2,82.41,123.47),43.0,46.3,.14,600),((36.71,55),46.2,49.5,.16,340)]: put(pad(fs,a,b,v,c),a)
for x in np.arange(.1,4.6,.75): put(boom(.5,62,40),x,.22)
for x in np.arange(5.0,9.4,.56): put(boom(.4,70,44),x,.17)
for x in np.arange(13.0,16.6,.27): put(boom(.3,78,46),x,.18)
for x in np.arange(16.85,21,.27): put(boom(.3,80,46),x,.16)
for x in np.arange(21.4,28.6,.27): put(boom(.3,82,46),x,.18)
ar=[220,261.63,329.63,440,523.25,440,329.63,261.63]
for k,x in enumerate(np.arange(13.0,33.0,.135)): 
    m=1 if x<16.7 else 1.189 if x<21.2 else .891 if x<24.1 else .794 if x<28.8 else 1
    put(note(ar[k%8]*m*(2 if (k//8)%2 else 1),.5,.002,.14),x,.028+.012*min(1,(x-13)/12),.6*np.sin(k*.9))
# A
put(ring(1500,2.6),0,.35); put(boom(2.6,95,30),0,.8); put(whoosh(4.4,140,2200,.5),0,.07); coinrun(.3,4.2,26,.03)
put(whoosh(.95,250,6000,.9),4.05,.45); put(boom(1.6,100,34),4.95,.7)
# B: flips and the pot doubling
for n,b in enumerate((7.10,7.72,8.22,8.62,8.92,9.14,9.30,9.42)):
    put(whoosh(.32,700,5000,.7),b-.34,.13); put(ring(1800+90*n,.9),b,.17+.01*n); put(note(440*2**(n/12*2),.6,.002,.22),b,.05); coinrun(b,b+.16,min(2**(n+1),46),.05)
put(ring(2200,.7),6.0,.10,-.2); put(ring(2350,.7),6.16,.10,.2)
# C: the coin rattles down on its edge, tails
x=T(1.55); fr=np.interp(x,[0,.4,1.4,1.5],[7,9,44,60]); ph=np.cumsum(fr)/SR; am=np.interp(x,[0,.4,1.3,1.42,1.5],[.25,.5,.75,.6,0]); put((np.exp(-((ph%1)/fr*0+(ph%1))*7)*np.sin(2*np.pi*(1750*x))+.6*np.exp(-(ph%1)*9)*np.sin(2*np.pi*4100*x)+.5*np.exp(-(ph%1)*5)*lp(g.normal(size=len(x)),500))*am,9.6,.32)
put(boom(2.4,72,28),11.02,1.0); put(note(77.78,1.8,.005,.8),11.02,.16); put(note(110,1.8,.005,.8),11.02,.10); put(whoosh(1.1,200,1800,.4),11.6,.10)
# D: tower
for k in range(10): put(clink(1500+110*k),13.0+.27*k,.13,.3*(-1)**k); put(boom(.25,120+8*k,60),13.0+.27*k,.20); coinrun(13.0+.27*k,13.2+.27*k,6+3*k,.03)
put(whoosh(2.6,160,3200,.75),13.9,.24); put(boom(2.2,85,30),15.75,.5); put(riser(1.0),15.78,.25)
# E: up past the Moon
put(boom(3,115,28),16.75,.95); put(whoosh(2.6,130,3800,.85),16.8,.30); put(riser(2.4),17.8,.22); put(whoosh(1.5,100,2400,.5),19.7,.36); put(boom(3.2,64,26),20.35,.85); put(note(523.25,2,.05,1.0),20.35,.04)
# F: the Sun
put(boom(3.6,130,25),21.25,1.05); x=T(2.9); put(lp(g.normal(size=len(x)),650)*(1+.6*np.sin(2*np.pi*3.1*x)*np.sin(2*np.pi*.7*x))*np.minimum(x/.1,1)*np.minimum((2.9-x)/.5,1),21.25,.22); put(boom(2.6,70,26),23.31,.7)
# G: coins bury the Earth
put(whoosh(.6,250,5000,.8),23.75,.22); put(boom(2,100,32),24.15,.6)
for x in np.sort(24.7+2.95*g.uniform(0,1,300)**.62): put(clink(g.uniform(1700,3900)),x,.045*g.uniform(.4,1),g.uniform(-.9,.9))
put(riser(2.6),25.1,.26); put(boom(3,120,28),27.76,.95); put(ring(1300,2.2),27.76,.2)
# H: infinity
put(whoosh(3.0,120,2600,.35),28.85,.20); 
for k in range(7): put(note(440*[1,1.189,1.498,2,2.378,2.997,4][k],1.2,.003,.4),29.15+k*.192,.045,(-1)**k*.4)
put(boom(3,90,28),32.11,.75); put(note(880,2.0,.02,.9),32.11,.04); put(note(1318.5,2.0,.02,.9),32.11,.03)
# I: silence, one flip, two dollars
put(tick(480),33.27,.5); put(boom(1.6,60,30),33.27,.35); put(ring(1900,.6),33.75,.22); put(whoosh(1.05,500,2600,.5),33.8,.06); put(ring(1650,.35),34.92,.28); put(boom(.25,150,80),34.92,.25); put(ring(1500,.25),35.06,.10); put(whoosh(.45,400,2500,.5),35.42,.10,.6)
put(ring(2050,1.0),36.02,.34,-.35); put(ring(2250,1.0),36.25,.34,.35)
# hypnosis: a slow clock, a wobbling tone, the chain
for k,x in enumerate(np.arange(37.5,43.0,.525)): put(tick(1500 if k%2 else 1150),x,.20,.5*(-1)**k); put(boom(.3,70,45),x,.12)
x=T(5.7); wob=np.sin(2*np.pi*np.cumsum(330+16*np.sin(2*np.pi*x/2.1))/SR)+.6*np.sin(2*np.pi*np.cumsum(415.3-14*np.sin(2*np.pi*x/2.1))/SR); put(wob*np.minimum(x/1.4,1)*np.minimum((5.7-x)/.5,1),37.4,.028)
for q in np.arange(37.5,43,1.05): put(whoosh(.9,250,1300,.5),q-.45,.09,.5*(-1)**int(round((q-37.5)/1.05)))
put(whoosh(1.4,90,1500,.7),39.9,.28); put(boom(2.6,66,28),40.75,.6); put(ring(2050,.7),41.85,.13,-.3); put(ring(2250,.7),42.0,.13,.3)
put(whoosh(.8,200,2600,.6),42.75,.20); put(riser(1.25),44.9,.34); put(boom(3.4,130,26),46.15,1.15); put(tick(420),46.2,.6)
for f in(55,110,164.81): put(note(f,2.5,.01,1.4),47.0,.10)
S=np.stack([L,R],1)
# small hall
x=T(1.9); ir=np.stack([bp(g.normal(size=len(x)),200,5000)*np.exp(-x/.42) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); wet=np.stack([fftconvolve(S[:,c],ir[:,c])[:N] for c in(0,1)],1); S=S+.22*wet
v,sr=sf.read(O+'voice.wav'); v=v if v.ndim==1 else v.mean(1); v=np.pad(v[:N],(0,max(0,N-len(v))))
# duck music under the voice
e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same')); duck=1-.58*np.clip(e/.05,0,1); duck=np.convolve(duck,np.ones(4800)/4800,'same'); S*=duck[:,None]
S*=.62; vw=np.stack([v,v],1)*1.0; mix=vw+S; mix=np.tanh(mix*1.05)/1.05; mix*=np.minimum(1,(D-t)/.35)[:,None]; mix/=max(1,np.abs(mix).max()/.95)
sf.write(O+'mix.wav',mix,SR,subtype='PCM_24')
T_=__import__('json').load(open(O+'timing.json'))['times']; db=lambda y:20*np.log10(np.sqrt(np.mean(y**2))+1e-9)
for n,(a,b) in enumerate(T_): s=slice(int(a*SR),int(b*SR)); print(n,'voice %.1f  music %.1f'%(db(v[s]),db(S[s])))
