"""Score and sound design for 089, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=46.6; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(23); O='queue/089_weird_poker_baseball/'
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
# night game: ballpark organ, stomps and claps, a roaring crowd, fire and fireworks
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
def organ(f,d,v=1): x=T(d); vb=1+.0035*np.sin(2*np.pi*6.4*x); ph=2*np.pi*f*np.cumsum(vb)/SR; y=sum(np.sin(ph*n+n)*a for n,a in((.5,.35),(1,1),(1.5,.30),(2,.62),(3,.34),(4,.26),(6,.12),(8,.10)))/2.4; return v*y*np.minimum(x/.006,1)*np.minimum((d-x)/.03,1)
def chord(fs,at,d,v,pan=0):
    for f in fs: put(organ(f,d),at,v/len(fs)**.6,pan)
def clap(): x=T(.22); y=bp(g.normal(size=len(x)),800,6500); e=sum(np.exp(-np.maximum(x-q,0)/.006)*(x>=q) for q in(0,.011,.021))+np.exp(-np.maximum(x-.03,0)/.055)*(x>=.03); return y*e*.6
def roar(a,b,v,pk=.25):
    y=T(b-a); n=len(y); m=g.normal(size=n); w=bp(m,350,1500)+.6*bp(g.normal(size=n),900,3200)+.5*bp(g.normal(size=n),180,480); e=np.minimum(y/(pk*(b-a)),1)*np.minimum((b-a-y)/((1-pk)*(b-a)),1)**1.2; put(w*e*(1+.18*np.sin(2*np.pi*3.1*y)*np.sin(2*np.pi*.7*y+1)),a,v)
def stomp(a,b,v,bpm=112):
    q=60/bpm; x=a; k=0
    while x<b-.05:
        z=k%4
        if z in(0,1): put(drum(58,.4),x,v*2.0)
        if z==2: put(clap(),x,v*1.1,.15)
        x+=q/2 if z in(0,1) else q; k=k+1 if z<2 else k+2
B4=60/112
OC={'C':(261.63,329.63,392),'F':(261.63,349.23,440),'G':(246.94,293.66,392),'Am':(261.63,329.63,440),'Dm':(293.66,349.23,440),'E':(246.94,329.63,415.3),'Ab':(261.63,311.13,415.3)}
BS={'C':65.41,'F':87.31,'G':98,'Am':110,'Dm':73.42,'E':82.41,'Ab':103.83}
def vamp(a,b,seq,v):
    x=a; k=0
    while x<b-.1:
        c=seq[(k//4)%len(seq)]; d=min(B4*.42,b-x)
        if k%2==0: put(organ(BS[c],min(B4*.8,b-x)),x,v*1.1); put(drum(BS[c],.35,.6),x,v*.8)
        else: chord(OC[c],x,d,v*.9,.25)
        x+=B4; k+=1
def riff(at,ns,v,st=B4/2):
    for k,f in enumerate(ns):
        if f: chord((f,f*1.2599 if k==len(ns)-1 else f*2),at+k*st,st*(2.6 if k==len(ns)-1 else .82),v,-.2)
def crack(at,v): x=T(.12); put((np.sin(2*np.pi*1150*x)*np.exp(-x/.008)+.7*np.sin(2*np.pi*620*x)*np.exp(-x/.018)+bp(g.normal(size=len(x)),1200,8000)*np.exp(-x/.005)),at,v); put(drum(120,.3),at,v*.8)
def flame(a,b,v): y=T(b-a); put(lp(g.normal(size=len(y)),900)*(.7+.3*np.sin(2*np.pi*23*y))*np.sin(np.pi*y/(b-a)),a,v)
def fw(at,v,pan=0): put(boom(1.1,95,30),at,v,pan); y=T(1.1); put(bp(g.normal(size=len(y)),2500,9000)*(g.uniform(size=len(y))<.02)*np.exp(-y/.45)*5,at+.10,v*.45,pan)
def put_pad(fs,a,b,v,c): put(pad(fs,a,b,v,c),a)
put_pad((65.41,130.81,196),0,9.8,.06,600); put_pad((55,110,164.81),9.8,23.5,.06,560); put_pad((49,98,146.83),23.5,32.4,.06,620); put_pad((55,110,130.81),32.3,41.7,.06,520); put_pad((41.2,82.41,87.31,123.47),41.5,44.0,.11,600); put_pad((27.5,55,58.27),43.9,46.6,.14,300)
roar(0,1.0,.05,.6)
# A home run, strikeout, royal flush
flame(.1,.98,.22); put(whoosh(.35,500,4000,.7),.70,.22); crack(.98,.75); roar(1.0,2.4,.17,.2); flame(1.0,1.8,.2); riff(.99,(392,523.25,659.26),.09,.14); fw(1.45,.35,-.4); fw(1.58,.3,.4)
put(whoosh(.7,120,3800,.95),1.83,.55); flame(1.83,2.52,.4); put(boom(1.2,110,30),2.50,.7); choir((261.63,329.63,392),2.55,3.35,.07); put(whoosh(.4,300,5000,.9),2.98,.4); crash(3.33,.75); dealrun(3.35,4.1,16,.16); roar(3.35,4.8,.12,.15)
for k in range(5): card(3.72+.05*k,.24,-.4+.2*k)
bell(4.2,.07,783.99)
# B the ballpark
stomp(4.86,9.7,.17); vamp(4.86,7.6,('C','F'),.09); roar(5.2,8.0,.13,.3); put(boom(2,110,28),5.62,.8); riff(5.62,(392,523.25,659.26,0,523.25,783.99),.10)
for x,p in((4.97,-.4),(5.22,.4),(6.12,-.5),(6.42,.5)): fw(x,.30,p)
for x,p in((8.0,-.4),(8.72,.4)): put(whoosh(.35,150,3000,.9),x-.33,.34,p); crash(x,.7); bell(x+.05,.09,783.99 if p<0 else 1046.5,p)
# C wild
vamp(9.86,12.3,('Am','F'),.07)
for k in range(8): x=10.42+.262*k; card(x,.20,.3*(-1)**k); put(ring(523.25*2**(k/8),.7,1),x,.045)
put(whoosh(.6,300,5200,.7),12.35,.30)
for k in range(8): card(12.70+.045*k,.26,-.6+.17*k); put(ring((523.25,587.33,659.26,783.99,880,1046.5,1174.66,1318.5)[k],.9,1),12.72+.045*k,.045)
put(boom(1.6,110,30),12.94,.6); roar(12.9,14.3,.08,.2)
# D the walk
stomp(14.45,18.8,.11); vamp(14.45,18.8,('F','C'),.065); put(whoosh(.34,300,4200,.85),14.94,.28); put(boom(1,120,40),15.28,.6); bell(15.3,.09,659.26); put(whoosh(.7,400,6500,.8),16.60,.34,.4); put(ring(1046.5,1.6,1),17.22,.10); put(ring(1318.5,1.6,1),17.28,.08); put(boom(.9,130,45),17.22,.45); roar(17.2,18.9,.08,.2); riff(17.75,(523.25,587.33,659.26,783.99),.07,.13)
# E out
put(whoosh(.34,300,4200,.85),19.68,.3); put(boom(1.8,75,24),20.02,.8); choir((110,116.54,164.81),20.0,22.85,.10)
for x in np.arange(20.1,22.7,.44): put(saw(233.08,.20,1100,.3),x,.05); put(saw(174.61,.20,1100,.3),x+.22,.05)
coinrun(21.45,22.6,120,.045); y=T(1.0); put(lp(g.normal(size=len(y)),240)*np.sin(np.pi*y),21.4,.55); put(whoosh(.4,200,4600,.92),22.48,.44); crack(22.86,.7); crash(22.86,.95); flame(22.86,23.6,.35); fall(22.95,.6,.06,300,1500); roar(22.9,23.7,.16,.3)
# F four aces
vamp(23.6,27.6,('G','E'),.06)
for k in range(4): card(24.98+.13*k,.34,-.35+.23*k); put(ring((493.88,587.33,739.99,987.77)[k],1.0,1),25.0+.13*k,.055)
roar(25.3,27.2,.07,.3); fw(25.32,.2,.5); fw(25.77,.2,-.5)
# G five kings, home run
stomp(27.75,30.2,.10)
for x in(28.50,28.62,29.02,29.18,29.80): card(x,.30); put(organ(392 if x<29 else 523.25,.16),x,.05)
for k,x in enumerate((30.50,30.72,30.94)): card(x,.36); put(ring((659.26,783.99,1046.5)[k],1.2,1),x+.05,.10)
put(riser(.9),30.6,.34); chord(OC['C'],31.05,.42,.12); crack(31.50,.8); put(boom(2.6,120,26),31.50,1.0); roar(31.5,33.0,.21,.12); flame(31.5,32.3,.28); coinrun(31.52,32.6,90,.045); fw(31.64,.35,-.4); fw(31.8,.35,.4); fw(31.97,.35); riff(31.52,(523.25,659.26,783.99,1046.5),.12,.15)
# H seven in ten
vamp(32.9,38.3,('Am','Dm'),.055)
for k in range(7): x=34.12+.135*k; put(ring(523.25*2**((0,2,4,7,9,12,14)[k]/12),1.1,1),x+.03,.09,-.5+.16*k); card(x,.22)
for k in range(3): put(saw(146.83,.3,600,.2),35.22+.10*k,.07); card(35.22+.10*k,.2)
# I the pot, the lights, the moon
stomp(38.6,41.5,.13); vamp(38.6,41.5,('C','G'),.08); roar(38.6,41.6,.12,.25); coinrun(38.7,43.4,260,.035); fw(38.72,.25,-.4); fw(39.32,.25,.4); fw(39.92,.25); fw(40.52,.22,.5)
fall(41.45,.8,.06,520,130); put(riser(1.5),41.65,.34); choir((82.41,87.31,123.47,164.81),41.7,44.0,.10)
for k,x in enumerate((43.20,43.36,43.52,43.68,43.84,44.0)): put(clank(110-6*k,.5),x,.20,(-.5,.5)[k%2]); put(boom(.5,90,34),x,.6)
put(boom(3.0,120,20),44.0,1.1); put(saw(55,2.2,500,1.0),44.15,.16); choir((110,116.54,155.56),44.2,46.4,.09)
for k in range(9): put(ring(1174.66*2**((0,1,0,3,1,0,-1,0,1)[k]/12),.6,1),44.47+.06*k,.035)
for x in(45.0,45.7): put(boom(.4,58,38),x,.36); put(boom(.35,52,36),x+.18,.24)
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
