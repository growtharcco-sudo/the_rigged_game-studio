"""Score and sound design for 088, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=46.4; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(11); O='queue/088_weird_poker_razz/'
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
# neon night drive: saw bass, gated snare, arps, and a world that flips over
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
def dealrun(a,b,n,v):
    for x in a+np.sort(g.uniform(0,b-a,n)): card(x,v*g.uniform(.5,1),g.uniform(-.9,.9))
def saw(f,d,cut=1400,r=.25,a=.004): x=T(d); y=sum(((2*((f*q*x+g.uniform())%1)-1)) for q in(1,1.006,.994))/3; k=np.exp(-x/r); return (lp(y,cut)*(.35+.65*k)+lp(y,cut*.35)*.6)*np.minimum(x/a,1)*np.minimum((d-x)/.02,1)*np.exp(-x/(r*2.5))
def snare(k=1): x=T(.34); return k*(bp(g.normal(size=len(x)),900,9000)*np.where(x<.20,np.exp(-x/.16),np.exp(-1.25)*np.exp(-(x-.2)/.012))*.8+np.sin(2*np.pi*190*x)*np.exp(-x/.05)*.7)
S_=60/116/4; RT={'Am':(55,(220,261.63,329.63)),'F':(43.65,(174.61,220,261.63)),'G':(49,(196,246.94,293.66)),'Em':(41.2,(164.81,196,246.94)),'C':(65.41,(196,261.63,329.63))}
def drive(a,b,seq,v,kick=1,arp=1,sn=1):
    k=0; x=a
    while x<b-.03:
        q=k%16; r,c=RT[seq[(k//16)%len(seq)]]; put(saw(r*(2 if q%4==2 else 1),S_*.95,900 if q%4 else 1500,.12),x,v*.95)
        if kick and q%4==0: put(drum(62,.45),x,v*1.9)
        if sn and q%8==4: put(snare(),x,v*.75)
        put(shake(.06,.9 if q%4==2 else .4),x,v*.35,.4*(-1)**q)
        if arp: put(saw(c[(k*2+k//3)%3]*(4 if k%5==3 else 2),S_*1.6,3600,.10),x,v*.28,.6*np.sin(k*.9))
        x+=S_; k+=1
def fall(at,d,v,f0=900,f1=60): y=T(d); f=f0*(f1/f0)**(y/d); put(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.minimum(y/d,1))**.5,at,v)
def crash(at,v,f=80): put(boom(2.2,f+45,26),at,v); put(clank(95,1.2),at,v*.12); y=T(1.3); put(lp(g.normal(size=len(y)),1800)*np.exp(-y/.32),at,v*.35)
put(pad((55,110,164.81),0,8.4,.10,520),0); put(pad((55,110,130.81,164.81),8.9,24,.09,600),8.9); put(pad((43.65,130.81,174.61),23.8,33.4,.09,620),23.8); put(pad((41.2,82.41,123.47),33.2,39.5,.12,420),33.2); put(pad((27.5,55,58.27,110),39.3,42.85,.09,700),39.3); put(pad((27.5,55),42.75,46.4,.16,300),42.75)
# A the kings fall
put(boom(2,110,30),0,.8); bell(.02,.06,440); drive(.30,1.40,('Am',),.10)
for k,x in enumerate((2.04,2.22,2.42,2.62)): fall(x-.55,.55,.05,300,70); crash(x,(1.05,.8,.65,.55)[k],80-8*k)
put(whoosh(.8,300,4200,.75),2.55,.22); choir((220,261.63,329.63),2.9,4.8,.09); put(riser(.7),3.36,.24); coinrun(4.04,4.8,55,.05); bell(4.05,.09,880)
# B razz, the flip
put(boom(2.2,115,28),5.53,.9); choir((220,329.63,440),5.5,7.3,.12); drive(5.53,7.75,('Am','F'),.13); dealrun(5.0,8.8,90,.10); put(whoosh(2.0,120,3400,.6),7.2,.50); fall(7.3,1.5,.10,1200,45); put(riser(1.5),7.55,.38); put(boom(2.4,125,24),9.05,1.0)
# C seven cards, lowest
drive(9.40,12.55,('Am','F'),.10); 
for k in range(7): card(9.93+.12*k,.32,-.5+.16*k)
put(ring(880,1.2,1),11.66,.07); put(ring(1318.5,1.2,1),11.74,.05); fall(12.5,.6,.05,700,180); put(whoosh(.8,300,5200,.75),12.75,.30,.4); put(whoosh(.8,300,5200,.75),12.9,.25,-.4); put(boom(1.4,100,32),13.61,.6); bell(13.62,.09,659.26); choir((220,261.63,329.63),13.3,14.5,.08)
# D the rules
drive(14.42,17.40,('F','G'),.11); put(whoosh(.45,400,4800,.7),14.90,.30); put(boom(.8,130,45),15.27,.6); put(ring(1318.5,1,1),15.28,.09)
put(whoosh(.4,300,4200,.85),15.45,.34); crash(15.80,.75); 
for k in range(5): card(16.42+.07*k,.26,-.4+.2*k)
coinrun(16.5,17.3,22,.03); put(servo(.30,95),17.42,.12); fall(17.44,.7,.09,880,110); put(boom(1,80,30),17.70,.45)
# E max
drive(18.95,22.25,('Am','G'),.10)
for k in range(3): card(19.95+.2*k,.36,-.3+.3*k); put(ring((440,554.37,659.26)[k],1.0,1),20.0+.2*k,.08)
choir((220,277.18,329.63,440),21.75,22.4,.13); coinrun(21.80,22.45,60,.05); y=T(.45); put(lp(g.normal(size=len(y)),200)*(y/.45),22.12,.6)
put(whoosh(1.5,180,5200,.35),22.48,.62); x_=T(1.2); put(np.sin(2*np.pi*np.cumsum(260*2**(1.7*x_))/SR)*np.exp(-x_/.7)*np.minimum(x_/.04,1),22.55,.10); coinrun(22.55,23.8,70,.035); put(riser(1.2),22.6,.25)
# F garbage takes the pot
for k,x in enumerate((24.56,24.81,25.12,25.42,25.73)): card(x,.28,-.4+.2*k); put(saw((659.26,587.33,523.25,493.88,440)[k],.3,3000,.12),x,.06)
fall(26.2,.6,.06,400,120); 
for x in np.arange(26.3,27.35,.021): put(np.sin(2*np.pi*(178+14*np.sin(x*31))*T(.022))*np.hanning(len(T(.022))),x,.035,.5*np.sin(x*9))
put(boom(2,110,30),27.42,.9); coinrun(27.45,28.75,170,.05); drive(27.42,28.75,('C','G'),.13); choir((261.63,329.63,392,523.25),27.42,28.8,.13)
# G the wheel
drive(28.82,32.35,('F','G'),.09)
for k,x in enumerate((30.01,30.30,30.60,30.95,31.30)): put(whoosh(.25,500,5200,.8),x-.18,.16); put(boom(.6,140,55),x+.16,.42); put(ring((523.25,587.33,659.26,783.99,1046.5)[k],1.5,1),x+.17,.10,(-.4,.4)[k%2])
put(riser(.7),31.85,.34); put(boom(2,115,28),32.49,.8); choir((261.63,329.63,392,523.25),32.4,33.5,.15); y=T(1.0); put(bp(g.normal(size=len(y)),600,5000)*(.5+.5*np.sin(2*np.pi*np.cumsum(9+22*y)/SR))*np.minimum(y/.2,1),32.4,.16)
# H dream start, and a hundred towers
for k,x in enumerate((34.33,34.60,34.88)): card(x,.30,-.3+.3*k); put(ring((659.26,783.99,987.77)[k],1.2,1),x,.08)
for x in 35.45+np.sort(g.uniform(0,1,52)): put(beep(g.uniform(180,320),.06),x,.09,g.uniform(-.8,.8))
put(boom(1.6,90,28),35.44,.6); choir((123.47,130.81,164.81),35.4,39.4,.10)
for x in 36.95+np.sort(g.uniform(0,1.5,30)): put(boom(.6,g.uniform(60,100),30),x,.20,g.uniform(-.8,.8))
y=T(2.6); put(lp(g.normal(size=len(y)),420)*np.sin(np.pi*y/2.6),36.7,.45)
# I the house bites
put(whoosh(2.4,110,2600,.5),39.4,.34); fall(39.5,2.0,.06,900,80); coinrun(39.35,39.9,18,.03); put(boom(2.6,85,22),41.44,.5); choir((110,116.54,164.81,220),41.3,42.8,.09); creak(41.7,.7,.12); put(riser(.75),42.0,.26); y=T(.5); put(lp(g.normal(size=len(y)),260)*(y/.5)**2,42.3,.45)
crash(42.79,1.35,95); put(clank(150,1.8),42.80,.20); put(boom(3.4,140,20),42.80,1.1)
for x in(43.9,44.6,45.3): put(boom(.4,58,38),x,.40); put(boom(.35,52,36),x+.18,.26)
put(saw(110,1.6,700,.6),44.62,.10); creak(45.0,.5,.05)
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
