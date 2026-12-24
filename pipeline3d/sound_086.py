"""Score and sound design for 086, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=42.7; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(1); O='queue/086_weird_poker_anaconda/'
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
# jungle drums, shakers, a snake-charmer reed, and one very big snake
def drum(f=95,d=.5,k=1): x=T(d); return k*(np.sin(2*np.pi*np.cumsum(f*(1+.8*np.exp(-x*45)))/SR)*np.exp(-x/.13)+.18*bp(g.normal(size=len(x)),300,2500)*np.exp(-x/.012))
def shake(d=.09,k=1): x=T(d); return k*bp(g.normal(size=len(x)),4500,13000)*np.minimum(x/.012,1)*np.exp(-x/.025)
def groove(a,b,bpm,v,full=1):
    st=60/bpm/4; pat=[1,0,0,.5,0,0,.8,0,.6,0,0,.5,0,.7,0,.35]; lo=[1,0,0,0,0,0,.6,0,0,0,.8,0,0,0,0,0]; k=0; x=a
    while x<b:
        q=k%16
        if pat[q]*full: put(drum(210 if q%3 else 165,.3,pat[q]),x,v*.55,-.45 if q%2 else .35)
        if lo[q]: put(drum(78,.6,lo[q]),x,v*1.2)
        put(shake(.08,1 if q%4==2 else .45),x,v*.30,.5*(-1)**q); x+=st; k+=1
def hiss(d,at,v,pan=0): x=T(d); n=bp(g.normal(size=len(x)),3200,11000); put(n*np.sin(np.pi*np.minimum(x/d,1))**.7*(1+.25*np.sin(2*np.pi*31*x)),at,v,pan)
def rattle(a,b,v,pan=0):
    x=a
    while x<b: put(shake(.03),x,v,pan); x+=1/26
def slither(a,b,v): x=T(b-a); n=bp(g.normal(size=len(x)),900,3800); put(n*(.5+.5*np.sin(2*np.pi*2.4*x))**2*np.minimum(x/.2,1)*np.minimum((b-a-x)/.2,1),a,v,-.2)
def reed(notes,v):
    for at,f,d in notes: x=T(d); vb=1+.010*np.sin(2*np.pi*5.8*x)*np.minimum(x/.2,1); ph=2*np.pi*np.cumsum(f*vb*(1-.05*np.exp(-x*30)))/SR; y=sum(np.sin(ph*n)*h for n,h in((1,1),(2,.35),(3,.55),(4,.18),(5,.30),(7,.12))); put(lp(y,3200)*np.minimum(x/.03,1)*np.minimum((d-x)/.06,1),at,v,.15)
def crickets(a,b,v):
    for x in np.arange(a,b,.62): 
        for q in range(4): put(np.sin(2*np.pi*4300*T(.022))*np.hanning(len(T(.022))),x+q*.034,v,.7)
def card(at,v=.3,pan=0): put(flick(2.2),at,v,pan); y=T(.10); put(bp(g.normal(size=len(y)),700,2600)*np.exp(-y/.028),at,v*.35,pan)
def slide(at,d,v,pan=0): y=T(d); put(bp(g.normal(size=len(y)),1400,6000)*np.sin(np.pi*y/d)**1.3,at,v,pan)
D2,A2,D3,Eb3,Fs3,G3,A3,Bb3,D4,Eb4,Fs4,G4,A4,D5=73.42,110,146.83,155.56,185,196,220,233.08,293.66,311.13,369.99,392,440,587.33
crickets(0,30.4,.012)
for fs,a,b,v,c in[((D2,A2,D3),0,8.1,.14,600),((D2,A2,Eb3),8.0,16.4,.11,500),((D2,A2,Fs3),16.2,23.8,.12,600),((D2,A2,D3,Fs3,A3),23.8,25.3,.18,2200),((D2,A2,Eb3),25.0,30.5,.12,600),((36.71,D2,A2,Eb3),30.3,37.4,.18,700),((36.71,D2,Eb3,A3),37.3,39.5,.20,1500),((36.71,55),39.4,42.7,.17,340)]: put(pad(fs,a,b,v,c),a)
# A the snake and the trash
put(boom(2.8,100,25),0,1.0); hiss(1.1,.02,.20,.2); groove(.35,3.7,104,.20); reed([(.10,A4,.30),(.42,Bb3*2,.12),(.55,A4,.2),(.78,G4,.16),(.96,Fs4,.38)],.035); put(whoosh(.5,150,2400,.7),1.18,.35); hiss(2.0,1.45,.24,-.2)
for x in 1.55+np.sort(g.uniform(0,2.1,46)): card(x,.17,g.uniform(-.9,-.1))
put(boom(.9,80,34),2.05,.45)
# B round the table
groove(3.7,8.0,104,.24); slither(3.7,8.0,.16); put(boom(1.4,90,32),4.46,.7); reed([(4.46,D5,.34),(4.84,Eb4*2,.12),(4.97,D5,.16),(5.16,A4*1.122,.16),(5.34,A4,.42),(6.0,G4,.14),(6.15,A4,.14),(6.32,G4,.14),(6.48,Fs4,.16),(6.66,Eb4,.16),(6.84,D4,.6)],.040); rattle(6.9,7.7,.05,.4)
# C seven cards, pick three, pass
for k in range(7): card(8.06+.10*k,.34,-.5+.16*k)
groove(9.2,12.1,104,.13,.6)
for x in(10.24,10.42,10.60): put(tick(700),x,.4); put(note(Eb3,.5,.004,.14,(1,.5,.3)),x,.09)
for k in range(3): put(whoosh(.45,300,4200,.5),11.08+.10*k,.20,-.5); card(11.50+.10*k,.16,-.8)
# D three more
for k in range(3): slide(12.58+.38*k,.55,.20,.6-.3*k); card(13.05+.38*k,.22,.4)
for k in range(3): card(15.05+.10*k,.26,.4)
y=T(1.35); put((np.sin(2*np.pi*np.cumsum(196+14*np.sin(2*np.pi*21*y)+9*np.sin(2*np.pi*3*y))/SR)+.5*np.sin(4*np.pi*np.cumsum(196+14*np.sin(2*np.pi*21*y))/SR))*np.minimum(y/.2,1)*np.minimum((1.35-y)/.3,1),14.98,.026,.5)
for x,f in((15.62,Bb3),(15.80,A3),(15.98,G3)): put(note(f/2,.34,.02,.22,(1,.8,.6,.45,.3)),x,.09)
# E Max
groove(16.35,20.2,104,.15,.7); reed([(16.99,Fs4,.16),(17.17,G4,.16),(17.35,A4,.4)],.03)
for k,x in enumerate((18.34,18.82)): put(whoosh(.42,300,5000,.7),x-.05,.26,.4); put(boom(.7,120,44),x+.36,.55); put(ring(988+120*k,1.0,1),x+.36,.08); card(x+.34,.3)
put(whoosh(.4,300,3000,.5),19.28,.14,-.4)
# F the straight flush
for k,x in enumerate((21.50,21.84,22.27)): put(note((D4,Fs4,A4)[k],1.0,.004,.30,(1,.3,.15)),x,.13); put(tick(1200),x,.3)
put(riser(1.3),22.55,.42)
for x in(22.86,22.98): card(x,.4,.3)
put(boom(2.6,105,26),23.87,1.15); put(ring(1318,1.8,1),23.87,.14,-.3); put(ring(1760,1.6,1),23.93,.10,.4); coinrun(23.87,25.1,110,.055); groove(23.87,25.1,104,.34)
for x,fs in((23.87,(D4,Fs4,A4)),(24.16,(D4,Fs4,A4)),(24.30,(Eb4,G4,Bb3*2)),(24.45,(Fs4,A4,D5))):
    for f in fs: put(note(f,.8 if x>24.4 else .2,.012,.45 if x>24.4 else .12,(1,.8,.6,.45,.3,.2)),x,.034)
hiss(1.0,24.0,.22)
# G pass two, pass one, flip five
groove(25.1,30.4,112,.18)
for a_,m in((25.72,2),(26.60,1)):
    for q in range(4):
        for j in range(m): slide(a_+.06*j+.02*q,.6,.10,(-.7,-.2,.3,.7)[q]); card(a_+.62+.06*j+.015*q,.15,(-.7,-.2,.3,.7)[q])
for k in range(5): card(27.5+.09*k,.24,-.5+.25*k)
for k,x in enumerate((28.72,28.98,29.24,29.50,29.76)): card(x+.20,.4,-.5+.25*k); put(note((D4,Eb4,Fs4,G4,A4)[k],.8,.004,.25,(1,.3,.15)),x+.20,.11)
# H squeeze, squeeze, squeeze
SQ=(31.10,31.90,32.60,33.44,33.86)
def creak(at,d,v): y=T(d); f=70+45*np.sin(np.pi*y/d)+10*np.sin(2*np.pi*13*y); put(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*bp(np.ones(len(y))+g.normal(size=len(y))*.6,60,900)*np.sin(np.pi*y/d),at,v)
for k,x in enumerate(SQ): put(boom(1.1,92,30),x,.72+.06*k); put(clank(150+12*k,.6),x,.10); coinrun(x,x+.35,14,.045); creak(x-.04,.36,.10)
slither(30.4,34.4,.14); rattle(33.9,34.6,.08); hiss(1.4,34.75,.30); put(whoosh(.6,140,1500,.7),34.3,.3); space=T(2.6); put(lp(g.normal(size=len(space)),170)*np.minimum(space/.3,1)*np.minimum((2.6-space)/.4,1),34.6,1.1)
for x in(35.2,35.7,36.2,36.7): put(boom(.4,62,40),x,.38); put(boom(.35,56,38),x+.17,.24)
put(boom(.5,140,60),36.98,.5); put(clank(620,.3),37.02,.14); creak(37.05,.55,.24); put(boom(3.0,105,24),37.33,1.2); x=T(1.5); put(lp(g.normal(size=len(x)),900)*np.exp(-x/.35),37.33,.8); coinrun(37.36,39.2,150,.06)
for x in 37.4+np.sort(g.uniform(0,1.7,60)): put(clank(g.uniform(500,1300),.12),x,.05,g.uniform(-.9,.9))
rattle(38.3,39.38,.10); reed([(38.35,D4,.16),(38.52,Eb4,.16),(38.70,D4,.6)],.030); put(boom(3.2,130,24),39.43,1.2); put(tick(420),39.45,.6); hiss(1.6,40.6,.10); put(drum(70,.8),41.6,.28)
S=np.stack([L,R],1)
# small hall
x=T(1.9); ir=np.stack([bp(g.normal(size=len(x)),200,5000)*np.exp(-x/.42) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); wet=np.stack([fftconvolve(S[:,c],ir[:,c])[:N] for c in(0,1)],1); S=S+.22*wet
v,sr=sf.read(O+'voice.wav'); v=v if v.ndim==1 else v.mean(1); v=np.pad(v[:N],(0,max(0,N-len(v))))
# duck music under the voice
e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same')); duck=1-.58*np.clip(e/.05,0,1); duck=np.convolve(duck,np.ones(4800)/4800,'same'); S*=duck[:,None]
S*=.62; vw=np.stack([v,v],1)*1.0; mix=vw+S; mix=np.tanh(mix*1.05)/1.05; mix*=np.minimum(1,(D-t)/.35)[:,None]; mix/=max(1,np.abs(mix).max()/.78)
sf.write(O+'mix.wav',mix,SR,subtype='PCM_24')
T_=__import__('json').load(open(O+'timing.json'))['times']; db=lambda y:20*np.log10(np.sqrt(np.mean(y**2))+1e-9)
for n,(a,b) in enumerate(T_): s=slice(int(a*SR),int(b*SR)); print(n,'voice %.1f  music %.1f'%(db(v[s]),db(S[s])))
