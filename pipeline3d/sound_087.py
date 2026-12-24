"""Score and sound design for 087, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=46.2; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(7); O='queue/087_weird_poker_follow_the_queen/'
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
# a dark palace waltz: harpsichord, choir, timpani, bells, and a great many cards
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
def creak(at,d,v): y=T(d); f=70+45*np.sin(np.pi*y/d); put(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*bp(np.ones(len(y))+g.normal(size=len(y))*.6,60,900)*np.sin(np.pi*y/d),at,v)
def harp(f,d=.9): x=T(d); y=sum(np.sin(2*np.pi*f*n*x*(1+.0002*n*n)+n)*np.exp(-x*(3.2+n*1.1))/n**.75 for n in range(1,11)); y+=.4*sum(np.sin(4*np.pi*f*n*x)*np.exp(-x*(5+n))/n for n in range(1,5)); return y*np.minimum(x/.002,1)*np.minimum((d-x)/.05,1)+bp(g.normal(size=len(x)),2500,8000)*np.exp(-x/.004)*.3
def choir(fs,a,b,vol):
    x=T(b-a); y=np.zeros(len(x))
    for f in fs:
        for q in range(4): vb=1+.006*np.sin(2*np.pi*(4.7+.3*q)*x+q*1.7); ph=2*np.pi*np.cumsum(f*vb*(1+.0022*(q-1.5)))/SR+q; y+=sum(np.sin(ph*n)*(.10+math_bump(f*n)) for n in range(1,9))/n_(f)
    return put(y*np.minimum(x/.7,1)*np.minimum((b-a-x)/.6,1)*vol/len(fs),a,1)
def math_bump(q): return np.exp(-((q-700)/230)**2)+.7*np.exp(-((q-1150)/260)**2)+.25*np.exp(-((q-2800)/500)**2)
def n_(f): return 2.2
def timp(at,v,f=73.42): put(drum(f,1.1),at,v); x=T(1.4); put(np.sin(2*np.pi*f*1.5*x)*np.exp(-x/.35)*.35+np.sin(2*np.pi*f*x)*np.exp(-x/.5),at,v*.6)
def bell(at,v,f=587.33,pan=0): put(ring(f,2.6,1),at,v,pan)
B_=60/152
CH={'Dm':(73.42,(293.66,349.23,440)),'Gm':(98,(293.66,392,466.16)),'A':(110,(277.18,329.63,440)),'Bb':(116.54,(293.66,349.23,466.16)),'F':(87.31,(261.63,349.23,440)),'D':(73.42,(293.66,369.99,440)),'Ed':(77.78,(311.13,392,466.16))}
def waltz(a,b,seq,v,mel=None):
    x=a; k=0
    while x<b-.1:
        r,c=CH[seq[(k//3)%len(seq)]]
        if k%3==0: put(harp(r,1.1),x,v*1.0); put(drum(r,.6),x,v*.9)
        else:
            for f in c: put(harp(f,.45),x,v*.33,.3)
        if mel:
            f=mel[k%len(mel)]
            if f: put(harp(f,.8),x,v*.75,-.35)
        x+=B_; k+=1
M1=[880,0,698.46,587.33,0,698.46,932.33,880,783.99,880,0,0]; M2=[587.33,698.46,880,1174.66,0,880,932.33,0,783.99,554.37,659.25,880]
put(pad((73.42,110,146.83),0,17.6,.09,480),0); put(pad((73.42,110,174.61),17.4,26.8,.09,520),17.4); put(pad((36.71,73.42,77.78,110),26.5,38.4,.15,520),26.5); put(pad((36.71,73.42,110,146.83),38.1,42.95,.16,800),38.1); put(pad((36.71,55),42.9,46.2,.16,320),42.9)
def dealrun(a,b,n,v):
    for x in a+np.sort(g.uniform(0,b-a,n)): card(x,v*g.uniform(.5,1),g.uniform(-.9,.9))
# A trash to gold and back
timp(0,.9); bell(.02,.07,587.33); choir((146.83,220,293.66),0,2.4,.10); waltz(.40,2.2,('Dm','Gm'),.10,M1); put(riser(.9),1.45,.30)
put(boom(2.4,110,30),2.35,.85); choir((293.66,369.99,440,587.33),2.35,4.2,.15); bell(2.36,.10,880,.3); bell(2.42,.08,1174.66,-.3); coinrun(2.4,3.6,110,.045); dealrun(2.35,3.3,60,.16)
put(whoosh(.9,140,2600,.8),3.55,.35); put(boom(2,80,24),4.12,.9); choir((146.83,155.56,220),4.0,5.6,.11); dealrun(4.1,5.0,55,.16); creak(4.15,.7,.10)
# B her army, the deal
waltz(5.45,10.7,('Dm','Gm','A','Dm'),.13,M2); timp(5.46,.7)
for x in np.arange(5.6,7.25,.21): put(drum(110,.3,.7),x,.22,.3*(-1)**int(x*10)); card(x,.12,.5*(-1)**int(x*10))
bell(6.27,.07,587.33); bell(6.75,.07,880)
for k in range(7): card(7.62+.10*k,.32,-.5+.16*k)
for k,x in enumerate((8.98,9.26,9.54,9.82)): card(x+.14,.36,-.3+.2*k); put(harp((587.33,698.46,880,1174.66)[k],.7),x+.14,.08)
# C the rule
put(whoosh(.45,300,3800,.8),11.42,.30,-.4); timp(11.84,1.0); put(boom(1.4,95,30),11.84,.8); bell(11.86,.09,293.66*2,-.2); choir((146.83,220,293.66),11.84,14.0,.08)
put(whoosh(.45,300,3800,.8),13.48,.30,.4); timp(13.90,.9,87.31); put(riser(.7),13.6,.26); put(boom(1.8,105,32),14.40,.7); choir((293.66,369.99,440),14.35,17.6,.11); bell(14.40,.10,880,.3); coinrun(14.4,15.2,26,.035)
waltz(14.8,17.4,('D','Gm'),.07)
for k,x in enumerate((15.66,15.95,16.28)): put(whoosh(.35,400,5200,.6),x-.05,.20,(-.6,0,.6)[k]); put(ring((880,1108.73,1318.5)[k],1.4,1),x+.22,.10,(-.6,0,.6)[k])
# D your hand
waltz(17.6,20.0,('Dm','A'),.09,M1); 
for k,x in enumerate((18.72,18.78,19.37,19.43)): card(x,.24,-.3+.2*k); put(harp((293.66,293.66,349.23,349.23)[k],.6),x,.07)
put(whoosh(.4,300,3800,.8),20.05,.28,-.4); timp(20.45,.9); bell(20.46,.07,587.33,-.3); put(whoosh(.4,300,3800,.8),21.12,.28,.3); timp(21.52,.9,87.31); bell(21.56,.08,880,.3)
# E four kings
put(boom(1.4,100,34),22.95,.55); coinrun(22.95,23.8,24,.035); put(ring(880,1.4,1),22.98,.09,.3); put(riser(1.1),24.45,.40)
for x in(24.90,25.06): card(x+.1,.36,.3)
put(boom(2.4,108,28),25.62,1.0); choir((293.66,369.99,440,587.33),25.60,26.9,.17); coinrun(25.62,26.8,110,.05)
for x in(25.62,25.82,26.02): 
    for f in(587.33,739.99,880): put(harp(f,.7),x,.05)
# F the second queen
put(boom(2.6,72,22),26.62,.9); choir((146.83,155.56,220,233.08),26.75,30.4,.13); put(whoosh(1.0,120,1500,.85),26.95,.30); 
for x in np.arange(26.8,30.3,.5): put(boom(.4,62,40),x,.40); put(boom(.35,56,38),x+.17,.24)
put(whoosh(.45,300,3800,.8),27.72,.30,-.4); timp(28.14,1.1,69.3); put(clank(140,1.2),28.14,.12); put(whoosh(.45,300,3800,.8),29.40,.30,.4); timp(29.80,1.0,77.78); bell(29.84,.08,622.25,.3)
# G dead sevens
for k,x in enumerate((30.95,31.10)): card(x+.15,.36,.3)
y=T(1.3); put(np.sin(2*np.pi*np.cumsum(440*2**(-y*1.6))/SR)*np.minimum(y/.05,1)*np.exp(-y/.6),31.05,.09); put(bp(g.normal(size=len(y)),1800,7000)*np.exp(-y/.5)*np.minimum(y/.1,1),31.12,.10); put(boom(1.6,70,26),31.36,.7)
for x,f in((32.18,293.66),(32.64,277.18),(33.04,220),(33.30,146.83)): put(harp(f,1.0),x,.11)
# H Max
waltz(34.2,38.0,('Dm','Ed'),.09,[0,587.33,622.25,0,554.37,587.33]); put(ring(622.25,1.6,1),34.7,.08); coinrun(34.7,35.3,14,.03)
for k,x in enumerate((36.30,36.62)): put(whoosh(.45,300,5000,.7),x-.02,.28,.3); put(boom(.8,110,40),x+.42,.6); put(ring(880+300*k,1.1,1),x+.42,.09)
timp(37.36,.9); choir((146.83,185,220,311.13),37.34,38.4,.11)
# I she takes it back
put(boom(2.4,80,24),38.22,.7); choir((146.83,220,293.66,349.23),38.3,42.0,.12); waltz(38.7,42.2,('Dm','Gm','A'),.10,M2); dealrun(38.8,42.4,150,.14); coinrun(39.0,42.6,150,.035); put(riser(2.2),40.72,.46); choir((293.66,349.23,440,587.33),40.8,42.98,.16); y=T(3.2); put(bp(g.normal(size=len(y)),200,2400)*(y/3.2)**2,39.7,.30)
put(boom(3.2,130,22),42.94,1.15); put(clank(120,1.6),42.94,.10); bell(43.55,.09,293.66); put(harp(587.33,1.5),44.30,.07); put(harp(622.25,1.5),44.70,.06); put(harp(587.33,1.8),45.05,.06)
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
