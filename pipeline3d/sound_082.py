"""Score and sound design for 082, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=46.5; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(1); O='queue/082_atomic_vegas/'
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
# lounge band: walking bass, brushes, vibes. bend < 1 slows the tape down
def band(a,b,v,bpm=132,bend=None,seed=2):
    q=np.random.default_rng(seed); bt=60/bpm; bass=[110,130.81,146.83,155.56,164.81,146.83,130.81,123.47]; ch=[(440,523.25,659.26),(493.88,587.33,739.99)]; x=a; k=0
    while x<b:
        put(note(bass[k%8]/2,.5,.006,.20,(1,.7,.35,.15)),x,v*1.15,-.1); br=T(.16); n=bp(q.normal(size=len(br)),2500,9000)*np.exp(-br/(.05 if k%2 else .025)); put(n,x,v*(.34 if k%2 else .16),.35)
        if k%2: put(bp(q.normal(size=len(br)),4000,11000)*np.exp(-br/.018),x+bt*.667,v*.15,.35)
        if k%4 in(1,2):
            for f in ch[(k//8)%2]: put(note(f,.9,.004,.30,(1,.05,.22)),x+(bt*.667 if k%4==2 else 0),v*.20,-.35)
        x+=bt; k+=1
def crowd(a,b,v,seed=5):   # murmur: many wobbling voices, no words
    q=np.random.default_rng(seed); x=T(b-a); y=np.zeros(len(x))
    for _ in range(16): f=q.uniform(300,1500); m=np.clip(np.sin(2*np.pi*q.uniform(1.5,4)*x+q.uniform(0,6))+.3*np.sin(2*np.pi*q.uniform(.2,.7)*x+q.uniform(0,6)),0,1); y+=bp(q.normal(size=len(x)),f*.85,f*1.18)*m
    put(y*np.minimum(x/.2,1)*np.minimum((b-a-x)/.15,1),a,v)
def claps(a,b,n,v):
    for x in g.uniform(a,b,n): y=T(.03); put(bp(g.normal(size=len(y)),900,3800)*np.exp(-y/.007),x,v*g.uniform(.3,1),g.uniform(-.95,.95))
def rumble(a,b,v,cut=120): x=T(b-a); put(lp(g.normal(size=len(x)),cut)*(1+.5*np.sin(2*np.pi*.9*x))*np.minimum(x/.1,1)*np.minimum((b-a-x)/.5,1),a,v)
def blast(at,v,d=5): x=T(d); put(boom(d,115,24),at,v); put(lp(g.normal(size=len(x)),900)*np.exp(-x/.9)*np.minimum(x/.01,1),at,v*.9); put(lp(g.normal(size=len(x)),160)*np.exp(-x/2.0)*np.minimum(x/.2,1),at,v*2.2)
def wind(a,b,v): x=T(b-a); n=g.normal(size=len(x)); m=.5+.5*np.sin(2*np.pi*.33*x-1); y=bp(n,240,620)*(1-m)+bp(n,480,1250)*m; put(y*np.minimum(x/.5,1)*np.minimum((b-a-x)/.4,1),a,v,-.2)
def geiger(a,b,r0,r1,v):
    x=a
    while x<b: u=(x-a)/(b-a); x+=g.exponential(1/(r0+(r1-r0)*u)); y=T(.012); put(np.sin(2*np.pi*2600*y)*np.exp(-y/.0015)+.6*g.normal(size=len(y))*np.exp(-y/.0008),x,v*g.uniform(.6,1),g.uniform(-.5,.5))
for fs,a,b,v,c in[((55,110,164.81),0,5.5,.10,500),((49,98,146.83,196),5.3,9.4,.13,900),((55,82.41,130.81),9.2,12.1,.09,700),((41.2,61.74),16.1,18.7,.16,300),((43.65,87.31,130.81,174.61,207.65),19.2,25.3,.17,1300),((41.2,82.41,97.99),25.3,31.1,.13,480),((55,82.41,130.81,164.81),30.9,37.7,.12,650),((36.71,73.42,110,146.83,174.61),40.72,43.27,.15,1400),((36.71,55),43.17,46.5,.16,340)]: put(pad(fs,a,b,v,c),a)
# A the party and the cloud
put(boom(3,100,26),0,.95); rumble(0,5.4,.55); band(.1,5.35,.10); crowd(0,5.4,.05)
for x in(.5,1.7,2.6,3.9,4.7): put(clink(g.uniform(2300,3300)),x,.09,g.uniform(-.7,.7)); put(clink(g.uniform(2300,3300)),x+.03,.05,g.uniform(-.7,.7))
# B the road
put(whoosh(1.6,150,2600,.45),5.3,.42); rumble(5.4,7.1,.35,200)
for x in(5.5,5.62,5.76,5.92,6.12,6.42): put(whoosh(.26,500,4200,.5),x-.1,.22,(-1)**int(x*10)*.8)
put(boom(1.8,95,34),6.78,.75); put(ring(1318.5,1.4,1),6.78,.07); put(boom(1.2,80,32),7.2,.4)
for x in(8.35,8.72,9.09): put(beep(1980,.09),x,.10)
put(whoosh(1.2,120,1400,.7),7.95,.16); put(clank(140,1.0),8.25,.12)
# C calendar pages
for x in(9.3,10.1,10.85,11.72):
    y=T(.45); put(bp(g.normal(size=len(y)),1200,6500)*(np.exp(-((y-.16)/.07)**2)+.6*np.exp(-((y-.30)/.05)**2)),x-.08,.26,.3*(-1)**int(x*4)); put(flick(2.5),x+.04,.4)
for x in np.sort(g.uniform(9.35,12,26)): put(flick(),x,.10,g.uniform(-.9,.9))
for x in(9.6,9.98,10.6,11.35): y=T(.13); put(bp(g.normal(size=len(y)),900,3200)*np.sin(np.pi*y/.13),x,.10,.4)
# D cocktails
band(12.05,16.1,.13); crowd(12.05,16.1,.045,8); put(clink(2637),12.08,.16); put(clink(3136),12.12,.10,.4); put(boom(1.3,120,48),12.42,.65); y=T(1.6); put(bp(g.normal(size=len(y)),1500,7000)*np.exp(-y/.45)*np.minimum(y/.02,1),12.42,.10); put(whoosh(.8,200,1800,.35),12.4,.25)
for x in(13.4,14.5,15.3): put(clink(g.uniform(2300,3300)),x,.08,g.uniform(-.7,.7))
# E held breath, white, and the sound arriving late
put(tick(420),16.16,.5)
for k,x in enumerate(np.arange(16.45,18.6,.5)): put(tick(1500 if k%2 else 1150),x,.17)
for x in(16.5,17.3,17.95,18.4): put(boom(.4,64,40),x,.42); put(boom(.35,58,38),x+.17,.25)
put(riser(1.1),17.62,.45); y=T(1.2); put((np.sin(2*np.pi*3520*y)+.6*np.sin(2*np.pi*5274*y))*np.minimum(y/.03,1)*np.minimum((1.2-y)/.4,1),18.66,.035)
blast(19.24,1.25,6)
for x in np.sort(g.uniform(19.5,20.6,16)): put(clink(g.uniform(1800,3600)),x,.05,g.uniform(-.8,.8))
# F one hundred
for k in range(3): put(clank(180+40*k,.8),20.75+.1*k,.20); put(boom(.7,90,40),20.75+.1*k,.4)
for k,x in enumerate((20.95,21.35,21.75,22.1,22.45,22.8,23.1,23.4,23.7,24.0,24.25)): put(boom(1.6,105,30),x,.50); y=T(.8); put(lp(g.normal(size=len(y)),700)*np.exp(-y/.22),x,.30,.6*(-1)**k)
rumble(20.65,25.3,.5)
# G the tape stops; ash; wind and a counter
y=T(1.0); ph=np.cumsum(330*(1-y/1.05)**1.5)*2*np.pi/SR; put((np.sin(ph)+.4*np.sin(2*ph)+.3*np.sin(3*ph))*np.exp(-y/.7),25.22,.14); wind(25.4,31.2,.55); geiger(25.6,27.2,3,8,.22); geiger(27.2,31.0,9,34,.24)
for x in(25.7,26.03,26.3): y=T(.12); put(np.sin(2*np.pi*100*y)*.4*np.sign(np.sin(2*np.pi*100*y))*np.minimum((.12-y)/.02,1),x,.05,.4)
# H three billion
for x,f in((31.2,220),(31.85,261.63),(32.45,329.63)): put(note(f,2.4,.006,.8,(1,.35,.18,.08)),x,.075)
for k,x in enumerate((33.2,33.42,33.64,33.86)): put(boom(1.1,90-8*k,34),x,.62); put(clank(200-22*k,1.0),x,.17)
put(boom(2.4,80,28),34.0,.5)
for x,f in((34.7,329.63),(35.3,293.66),(35.9,261.63),(36.5,220),(37.1,164.81)): put(note(f,2.4,.006,.8,(1,.35,.18,.08)),x,.07)
wind(31.0,37.72,.16)
# I showtime: snare roll, curtain, fanfare, applause, dark
band(37.77,40.72,.09,116,seed=9); put(tick(500),37.74,.4); 
for k,x in enumerate(np.arange(39.62,40.78,.038)): y=T(.05); put(bp(g.normal(size=len(y)),1200,7000)*np.exp(-y/.014),x,.05+.13*(x-39.62)/1.16,.1*(-1)**k)
put(boom(2.2,110,32),40.8,.8); y=T(2); put(bp(g.normal(size=len(y)),5000,14000)*np.exp(-y/.6),40.8,.12); put(whoosh(1.5,200,1600,.45),40.77,.24); rumble(40.82,43.22,.5)
for x,fs in((40.82,(293.66,369.99,440)),(41.14,(293.66,369.99,440)),(41.3,(329.63,415.30,493.88)),(41.46,(369.99,440,587.33))):
    for f in fs: put(note(f,.9 if x>41.42 else .26,.012,.5 if x>41.42 else .14,(1,.8,.6,.45,.3,.2)),x,.036,.2)
claps(41.62,43.2,520,.075); crowd(41.62,43.2,.06,11); put(riser(1.2),42.02,.25)
put(boom(3.2,130,26),43.23,1.15); put(tick(420),43.26,.6)
for f in(41.2,82.41,123.47): put(note(f,2.4,.01,1.3),43.82,.11)
sonar(44.27,.05); geiger(44.32,46.02,3,1,.09)
S=np.stack([L,R],1)
# small hall
x=T(1.9); ir=np.stack([bp(g.normal(size=len(x)),200,5000)*np.exp(-x/.42) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); wet=np.stack([fftconvolve(S[:,c],ir[:,c])[:N] for c in(0,1)],1); S=S+.22*wet
v,sr=sf.read(O+'voice.wav'); v=v if v.ndim==1 else v.mean(1); v=np.pad(v[:N],(0,max(0,N-len(v))))
# duck music under the voice
e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same')); duck=1-.58*np.clip(e/.05,0,1); duck=np.convolve(duck,np.ones(4800)/4800,'same'); S*=duck[:,None]
S*=.62; vw=np.stack([v,v],1)*1.0; mix=vw+S; mix=np.tanh(mix*1.05)/1.05; mix*=np.minimum(1,(D-t)/.35)[:,None]; mix/=max(1,np.abs(mix).max()/.88)
sf.write(O+'mix.wav',mix,SR,subtype='PCM_24')
T_=__import__('json').load(open(O+'timing.json'))['times']; db=lambda y:20*np.log10(np.sqrt(np.mean(y**2))+1e-9)
for n,(a,b) in enumerate(T_): s=slice(int(a*SR),int(b*SR)); print(n,'voice %.1f  music %.1f'%(db(v[s]),db(S[s])))
