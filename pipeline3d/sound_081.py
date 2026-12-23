"""Score and sound design for 081, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=45.5; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(1); O='queue/081_fish_tank_heist/'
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
def blub(f=500,d=.09): x=T(d); q=f*(1+1.6*x/d); return np.sin(2*np.pi*np.cumsum(q)/SR)*np.sin(np.pi*x/d)**1.5
def bubbles(a,b,n,v):
    for x in g.uniform(a,b,n): put(blub(g.uniform(260,1100),g.uniform(.04,.12)),x,v*g.uniform(.3,1),g.uniform(-.9,.9))
def under(a,b,v): x=T(b-a); n=lp(g.normal(size=len(x)),260)*(1+.4*np.sin(2*np.pi*.23*x)); put(n*np.minimum(x/.25,1)*np.minimum((b-a-x)/.25,1),a,v)
def sonar(at,v=.1,f=1244.5): put(note(f,2.4,.004,.55,(1,.15,.05)),at,v,.3); put(note(f,1.8,.004,.4,(1,.1)),at+.34,v*.4,-.5)
def servo(d,f=420): x=T(d); return (np.sin(2*np.pi*f*x+3*np.sin(2*np.pi*37*x))+.4*np.sin(2*np.pi*f*2.01*x))*np.minimum(x/.04,1)*np.minimum((d-x)/.05,1)
def clank(f=310,d=.7): x=T(d); return sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*b) for a,r,b in((1,1,7),(.7,1.71,9),(.5,2.83,13),(.35,4.6,20)))+lp(g.normal(size=len(x)),1500)*np.exp(-x/.02)
def beep(f=1760,d=.07): x=T(d); return np.sin(2*np.pi*f*x)*np.minimum(x/.003,1)*np.minimum((d-x)/.02,1)
# harmony: E minor, wet and dark; pulse during the break in; opens for the list; ends low
for fs,a,b,v,c in[((41.2,82.41,123.47,164.81),0,3.3,.13,700),((41.2,82.41),3.2,5.9,.10,420),((65.41,98,123.47,196,246.94),5.8,10.8,.12,1200),((41.2,61.74,87.31),10.7,15.7,.14,420),((41.2,82.41,123.47,196),15.6,18.6,.13,1500),((36.71,73.42,110,174.61),18.5,22.3,.12,900),((65.41,130.81,196,246.94,329.63),22.2,27.2,.14,1700),((55,110,164.81,220,261.63),27.1,31.7,.14,1500),((65.41,98,164.81),31.6,36.6,.09,700),((46.25,69.3,92.5,138.59),36.5,40,.12,700),((41.2,82.41,123.47,164.81,196),39.8,42.7,.13,900),((36.71,55),42.5,45.5,.16,340)]: put(pad(fs,a,b,v,c),a)
under(0,3.2,.30); under(10.7,15.62,.30); under(31.6,36.5,.26); under(5.85,10.7,.08); under(27.1,31.6,.10)
bubbles(0,3.2,34,.10); bubbles(5.9,10.6,18,.05); bubbles(10.7,15.4,26,.07); bubbles(27.2,31.4,46,.08); bubbles(31.6,36.4,22,.08)
# A hook
put(boom(2.6,95,30),0,.8); sonar(.05,.12); put(whoosh(1.5,120,1500,.6),.9,.22); sonar(1.8,.06)
# B camera, guards, vault: three hard cuts
put(clank(240,.6),3.2,.32); put(servo(.8),3.24,.05); 
for x in(3.5,3.75,4.0,4.25): put(beep(2100),x,.06,.4)
for k,x in enumerate((4.55,4.79,5.03)): put(boom(.5,90,42),x,.55); put(clank(150,.35),x,.14)
put(clank(420,1.4),5.28,.40); put(boom(1.4,80,30),5.28,.6)
for x in np.arange(5.34,5.85,.07): put(tick(1300),x,.16)
# C aquarium: soft bells
for k,(x,f) in enumerate(((5.9,659.26),(6.2,783.99),(6.5,987.77),(6.95,1318.5),(7.6,1174.66),(8.0,987.77),(8.6,783.99))): put(note(f,2.2,.01,.7,(1,.2,.08)),x,.050,(-1)**k*.5)
put(whoosh(1.6,150,1600,.5),7.7,.10)
for x in(9.06,9.3,9.86,10.1): put(beep(1568,.06),x,.07); put(beep(2093,.06),x+.075,.07)
# D something in the dark: two notes that get faster
x=10.95; gap=.78; k=0
while x<14.3: put(note(82.41 if k%2==0 else 87.31,.6,.02,.26,(1,.7,.45,.3,.2)),x,.13+.05*(x-10.9)/3.4); put(boom(.35,62,38),x,.25); x+=gap; gap=max(.17,gap*.86); k+=1
sonar(11.4,.10,932.33); sonar(12.9,.08,932.33); put(whoosh(.8,120,2400,.6),13.85,.40); put(riser(1.25),14.35,.50); x=T(1.25); put(bp(g.normal(size=len(x)),1200,7000)*(x/1.25)**2*(1+.6*np.sin(2*np.pi*(18+30*x)*x)),14.35,.10)
# F the network
put(boom(3.2,130,26),15.62,1.1); x=T(1.4); put(lp(g.normal(size=len(x)),5000)*np.exp(-x/.3),15.62,.12)
for x in np.arange(15.62,22.1,.25): put(boom(.24,95,46),x,.30)
ar=[164.81,196,246.94,329.63,246.94,392,329.63,246.94]
for k,x in enumerate(np.arange(15.62,18.5,.125)): put(note(ar[k%8]*2,.35,.002,.09,(1,.6,.4,.25)),x,.034,.7*np.sin(k*1.7))
for k,x in enumerate(np.sort(g.uniform(15.7,18.4,60))): put(beep(g.choice([1318.5,1568,1975.5,2637]),.03),x,.025,g.uniform(-1,1))
for x in(16.3,17.7): put(whoosh(.7,200,2600,.5),x-.3,.24,.6*(-1)**int(x))
# G chips, cash, neither
put(whoosh(1.1,120,2200,.4),18.4,.26); coinrun(18.6,20.2,40,.035,1500,2300); put(boom(.5,140,60),20.26,.5); put(whoosh(.2,900,5000,.6),20.24,.20)
coinrun(20.4,22.1,70,.05,2300,4200); put(boom(.5,140,60),21.53,.5); put(whoosh(.2,900,5000,.6),21.51,.20)
# H the list
put(boom(3,100,28),22.2,.75); put(riser(1.1),22.35,.20); put(note(329.63,3,.02,1.2),23.53,.09); put(note(493.88,3,.02,1.2),23.53,.07); put(note(659.26,3,.02,1.2),23.53,.05); put(boom(2.4,90,30),23.53,.7)
for x in np.sort(g.uniform(22.3,27,70)): put(flick(),x,.05,g.uniform(-.9,.9))
put(whoosh(.9,300,3500,.75),23.95,.25); put(flick(2),24.75,.3)
for k in range(9): put(tick(1500),25.2+k*.2,.07)
# I the cards burst out through the tank
put(boom(2.4,110,28),27.1,.9); put(riser(3.4),27.2,.18)
for x in np.sort(27.3+3.8*g.uniform(0,1,170)): put(flick(),x,.10*g.uniform(.4,1),g.uniform(-.8,.8))
for x in np.arange(27.2,31.2,.55): put(whoosh(.7,200,2600,.5),x,.10,g.uniform(-.7,.7))
for x in np.arange(27.1,31.3,.5): put(boom(.3,85,44),x,.28)
put(boom(2.6,80,28),30.9,.6)
# J the fish knows nothing: a small silly tune, two blinks
for k,(x,f) in enumerate(((31.75,196),(32.05,246.94),(32.35,293.66),(33.1,246.94),(33.4,196))): put(note(f*2,.3,.004,.10,(1,.2,.35)),x,.075)
put(blub(700,.08),32.72,.30); put(blub(760,.08),32.98,.30); put(whoosh(1.6,150,1500,.6),33.7,.20); put(note(493.88,2.4,.02,.9),35.75,.05); put(boom(2,70,30),35.75,.4)
# K the vault
for x in np.arange(36.5,37.15,.055): put(tick(1200),x,.22)
put(clank(190,1.2),37.12,.45); put(boom(1.6,70,30),37.12,.5); x=T(1.7); put((lp(g.normal(size=len(x)),420)+.3*np.sin(2*np.pi*(58+6*np.sin(2*np.pi*3*x))*x))*np.sin(np.pi*x/1.7),37.1,.22); put(clank(120,1.6),38.75,.30)
put(note(369.99,2.2,.05,.8),38.3,.05); put(whoosh(.9,200,1800,.6),39.2,.14)
# L the people
for k,x in enumerate(np.arange(39.95,42.5,.17)): put(tick(700+90*(k%3)),x,.09,.5*(-1)**k); 
coinrun(40,42.4,30,.025,2600,4200); put(riser(1.3),41.25,.32); put(boom(3.0,130,26),42.58,1.15); put(tick(420),42.62,.6)
for f in(41.2,82.41,123.47): put(note(f,2.4,.01,1.3),43.15,.11)
sonar(43.6,.06)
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
