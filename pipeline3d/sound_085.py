"""Score and sound design for 085, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=45.0; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(1); O='queue/085_casino_black_hole/'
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
# church-sized organ, slow and huge
def organ(fs,a,b,v,cut=2200,att=.5,rel=.6):
    x=T(b-a+rel); y=np.zeros(len(x))
    for f in fs:
        for k,h in((.5,.55),(1,1),(2,.55),(3,.22),(4,.26),(6,.08),(8,.07)): y+=h*np.sin(2*np.pi*f*k*x*(1+.0004*k)+g.uniform(0,6))*(1+.05*np.sin(2*np.pi*5.4*x+k))
    e=np.minimum(x/att,1)**1.5*np.clip((b-a+rel-x)/rel,0,1); put(lp(y,cut)*e*v/len(fs),a)
def sub(a,b,f0,f1,v): x=T(b-a); f=np.linspace(f0,f1,len(x)); put(np.sin(2*np.pi*np.cumsum(f)/SR)*(1+.35*np.sin(2*np.pi*.8*x))*np.minimum(x/.3,1)*np.minimum((b-a-x)/.4,1),a,v)
def suck(d,v,at): x=T(d); u=x/d; n=g.normal(size=len(x)); y=bp(n,200,900)*(1-u)+bp(n,900,5000)*u; f=70+500*u**3; put((y*.8+np.sin(2*np.pi*np.cumsum(f)/SR)*.5)*u**2.6,at,v)
def arp(fs,a,b,st,v,seed=3):
    q=np.random.default_rng(seed); x=a; k=0
    while x<b: put(note(fs[k%len(fs)],1.0,.004,.28,(1,.18,.10)),x,v*(.7+.3*np.sin(np.pi*(x-a)/(b-a))),.55*(-1)**k); x+=st; k+=1
def space(a,b,v): x=T(b-a); put(lp(g.normal(size=len(x)),190)*(1+.5*np.sin(2*np.pi*.31*x))*np.minimum(x/.4,1)*np.minimum((b-a-x)/.4,1),a,v)
D2,F2,A2,Bb2,C3,D3,E3,F3,G3,A3,Bb3,C4,D4,E4,F4,A4,D5=73.42,87.31,110,116.54,130.81,146.83,164.81,174.61,196,220,233.08,261.63,293.66,329.63,349.23,440,587.33
# A Ace and the hole
put(boom(3.2,110,24),0,1.1); organ((D2,A2,D3,F3),0,2.5,.20,1800,.02); organ((Bb2,D3,F3,A3),2.5,4.3,.20,2600,.2); space(0,4.45,1.3); sub(0,4.4,36.7,36.7,.20); suck(1.35,.55,3.05); put(whoosh(1.2,160,3200,.8),3.2,.40); coinrun(.3,3.6,26,.035)
for x in np.sort(g.uniform(.2,3.8,14)): put(flick(),x,.16,g.uniform(-.9,.9))
# B the coin
put(boom(1.6,95,34),4.42,.6); space(4.4,9.6,.5); arp((D4,A4,F4,D5),4.6,9.4,.24,.050); put(pad((D3,A3,F4),4.4,9.6,.10,900),4.4)
put(ring(1318,1.6,1),6.14,.12); put(whoosh(.7,300,4200,.5),6.15,.20)
for k,x in enumerate(6.2+.62*(np.linspace(0,1,7)**1.6)): put(tick(2300-90*k),x,.16)
put(clank(520,.5),6.93,.10); put(ring(1568,1.2,1),7.45,.12); put(clink(2637),7.50,.16); put(clink(3136),7.58,.12,.4)
put(whoosh(.4,300,3500,.5),7.98,.20); put(clank(400,.5),8.40,.10); y=T(.7); put(np.sin(2*np.pi*np.cumsum(520*np.exp(-y*1.6))/SR)*np.exp(-y/.22),8.78,.13); put(flick(2),8.78,.3)
# C a hundred, a billion
put(pad((Bb2,F3,D4),9.6,11.4,.10,900),9.6)
for k in range(100): put(clink(2100+(k%10)*110),9.66+(k%10)*.035+(k//10)*.03+.2,.028,-.6+1.2*(k//10)/9)
put(riser(.7),10.75,.30); organ((Bb2,F3,Bb3,D4),11.42,13.15,.24,3600,.04); put(boom(2.6,100,28),11.45,1.0); space(11.4,13.2,1.0)
for x in 11.4+np.sort(g.uniform(0,.95,26)): put(boom(.5,130,52),x,.16); put(clank(g.uniform(180,420),.5),x,.045,g.uniform(-.8,.8))
coinrun(11.45,13.1,120,.05)
# D hop, hop, and the edge
put(boom(1.3,85,34),13.2,.5); space(13.2,19.3,.7); sub(13.2,17.0,46,36,.16)
SEQ=[1,1,-1,1,1,1,-1,1,-1,-1,1,-1,-1,-1,-1,1,1,-1,1,1,1,-1,-1,-1,1,-1,-1,-1,-1,-1,-1,-1,-1]; M=7; ST_=(16.95-13.46)/len(SEQ); SC=[146.83,164.81,174.61,196,220,233.08,261.63,293.66,329.63,349.23,392,440,493.88]
for k,q in enumerate(SEQ): M+=q; x=13.46+(k+.92)*ST_; put(note(SC[M]*2,.7,.003,.16,(1,.3,.16)),x,.085,-.5+k/len(SEQ)); put(tick(700+60*M),x,.16); put(boom(.18,120,70),x,.12)
put(boom(1.8,75,26),16.95,.95); put(ring(311,1.8,1),16.97,.10); suck(1.7,.50,17.0); y=T(1.6); put(np.sin(2*np.pi*np.cumsum(620*np.exp(-y*1.35)+40)/SR)*np.exp(-y/.9)*np.minimum(y/.05,1),17.05,.075); put(boom(2.0,60,22),18.62,.9)
# E ninety nine
organ((D2,A2,D3,F3),19.2,21.1,.16,1500,.4); sub(19.2,24.7,36.7,36.7,.20); space(19.2,24.7,.9); coinrun(19.3,24.6,90,.025,1700,3000)
for k,x in enumerate((21.17,21.45,22.07,22.32,22.57,22.82,23.07)): put(boom(.9,105,36),x,.62); put(clank(200+22*k,.9),x,.14,-.4+.13*k); put(note((D4,F4,A4,A4,D5,D5,D5*1.1892)[k],1.3,.004,.4,(1,.4,.2)),x,.07)
put(tick(900),21.77,.4); organ((Bb2,D3,F3,Bb3,D4),23.32,24.65,.24,3200,.05); put(boom(2.2,90,26),23.34,.9)
# F the wheel
put(boom(1.4,80,34),24.7,.55); x=T(4.3); u=x/4.3; rate=22*(1-u)**.9+.2; ph=np.cumsum(rate)/SR; ck=np.where(np.diff(np.floor(ph),prepend=0)>0)[0]
for i_ in ck: put(clank(1500,.10)*.5+0,24.75+i_/SR,.10,.3*np.sin(i_)); put(tick(2600),24.75+i_/SR,.12)
y=T(4.5); put(bp(g.normal(size=len(y)),700,1500)*(.6+.4*np.sin(2*np.pi*np.cumsum(np.linspace(1.6,.35,len(y)))/SR*1.0))*np.minimum(y/.2,1)*np.clip((4.5-y)/.8,0,1),24.8,.10); space(24.7,29.5,.6)
put(pad((D3,F3,A3),24.7,28.0,.11,900),24.7); organ((A2,E3,A3,C4,E4),28.0,29.3,.24,3400,.03); put(boom(2.2,95,28),28.03,1.0); put(ring(659,2.0,1),28.03,.11,-.4); put(ring(784,2.0,1),28.35,.11,.4); suck(.9,.5,28.6)
# G half, then one in thirty seven thousand
put(boom(1.2,80,34),29.5,.5); put(pad((D3,A3,C4),29.5,33.0,.10,800),29.5); space(29.5,37.0,.4)
for k in range(50): put(clink(2000+k*22),30.65+k*.031,.045,.2)
put(clank(300,.6),32.30,.10); coinrun(32.3,32.8,40,.06); put(boom(1.0,90,36),32.72,.5); put(tick(420),33.2,.5); put(note(D4,1.2,.004,.4),33.4,.09)
put(riser(.8),33.2,.32); organ((D2,A2,D3,F3,A3,D4),34.0,36.9,.27,3600,.05); put(boom(3.0,100,24),34.02,1.15); x=T(2.2); put(lp(g.normal(size=len(x)),600)*np.exp(-x/.7),34.0,.9)
for x in 34.0+np.sort(g.uniform(0,1.6,220)**1.3): put(tick(g.uniform(600,2200)),x,.05,g.uniform(-1,1))
sonar(35.6,.10)
# H Tuesday
put(boom(1.2,75,34),37.0,.45); put(pad((D3,F3,A3),37.0,41.4,.10,700),37.0); arp((D4,F4,A4,F4),37.1,41.3,.30,.035,5)
for x in np.arange(37.1,41.3,.115): put(tick(2400),x,.05,.5*np.sin(x*3))
put(boom(.7,120,45),40.20,.8); put(clank(240,.5),40.20,.14,.4); y=T(.4); put(bp(g.normal(size=len(y)),1200,6500)*np.exp(-((y-.16)/.07)**2),40.72,.28,.4); put(ring(1046,1.2,1),40.98,.10,.3)
suck(.75,1.0,41.0); put(boom(3.2,130,24),41.73,1.2); put(tick(420),41.75,.6); organ((D2,A2,D3),42.2,44.2,.13,900,.8,.8); put(pad((36.71,55),41.7,45,.14,340),41.7); sonar(42.9,.06)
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
