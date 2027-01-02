"""Score and sound design for 114, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=58.6; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(83); O='queue/114_weird_poker_liars_poker/'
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
# lantern lake: deep drums, plucked strings, gongs, and one enormous breathing dragon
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
def flame(a,b,v): y=T(b-a); put(lp(g.normal(size=len(y)),900)*(.7+.3*np.sin(2*np.pi*23*y))*np.sin(np.pi*y/(b-a)),a,v)
def fw(at,v,pan=0): put(boom(1.1,95,30),at,v,pan); y=T(1.1); put(bp(g.normal(size=len(y)),2500,9000)*(g.uniform(size=len(y))<.02)*np.exp(-y/.45)*5,at+.10,v*.45,pan)
def put_pad(fs,a,b,v,c): put(pad(fs,a,b,v,c),a)
def pluck(f,d=1.4,b=.5): # plucked string
    n=int(SR/f); N=int(d*SR); y=np.zeros(N); buf=lp(g.uniform(-1,1,n),5200); 
    for k in range(0,N,n):
        m=min(n,N-k); y[k:k+m]=buf[:m]; buf=.996*(b*buf+(1-b)*np.roll(buf,1))
    x=np.arange(N)/SR; return y*np.minimum((d-x)/.08,1)/max(1e-6,np.abs(y).max())
def gong(at,v,f=92): x=T(4.5); y=sum(np.sin(2*np.pi*f*r*x*(1-.004*np.exp(-x*3))+r)*np.exp(-x/(2.4/r**.6))*np.minimum(x*(6/r**.5),1)*a for r,a in((1,1),(1.52,.6),(2.03,.5),(2.74,.42),(3.41,.3),(4.6,.22),(5.9,.15))); put(y+.12*bp(g.normal(size=len(x)),1500,6000)*np.exp(-x/.5),at,v)
def taiko(at,v,f=62,pan=0): put(drum(f,.9),at,v,pan); x=T(.05); put(bp(g.normal(size=len(x)),300,2200)*np.exp(-x/.010),at,v*.5,pan)
def growl(a,b,v,f0=48,f1=62):
    y=T(b-a); f=f0+(f1-f0)*np.sin(np.pi*y/(b-a))+3*np.sin(2*np.pi*5.5*y); p=2*np.pi*np.cumsum(f)/SR; w=sum(np.sin(p*n+.6*np.sin(p*.5))/n**.7 for n in range(1,14)); w=lp(w*(1+.5*g.normal(size=len(y))),900)*(.6+.4*np.sin(2*np.pi*27*y)); put(w*np.sin(np.pi*y/(b-a))**.7,a,v)
PN=(146.83,174.61,196,220,261.63,293.66,349.23,392,440,523.25,587.33)
def mel(at,ix,st,v,pan=0):
    for k,i in enumerate(ix):
        if i is not None: put(pluck(PN[i],1.5),at+k*st,v,pan+.25*(-1)**k)
def beat(a,b,v,q=.30):
    k=0; x=a
    while x<b-.05:
        z=k%8
        if z in(0,3,6): taiko(x,v*(1 if z==0 else .6))
        elif z in(2,5): taiko(x,v*.28,110,.3*(-1)**k)
        x+=q; k+=1

# storm: sea swell, rain, wind, thunder with every lightning flash; creaking wood; the kraken groans
def thunder(at,v): 
    y=T(.25); put(bp(g.normal(size=len(y)),900,7000)*np.exp(-y/.05),at+.05,v*.6,.2); y=T(2.6); n=lp(g.normal(size=len(y)),170)*(1+.9*np.sin(2*np.pi*3.1*y+1)*np.sin(2*np.pi*1.3*y)); put(n*np.exp(-y/.9)*np.minimum(y/.05,1),at+.08,v*3.0)
def storm(a,b,v):
    y=T(b-a); f=np.minimum(y/.25,1)*np.minimum((b-a-y)/.25,1); sw=.55+.45*np.sin(2*np.pi*.21*(y+a)+.4); put(lp(g.normal(size=len(y)),520)*sw*f,a,v*1.5,-.3); put(lp(g.normal(size=len(y)),700)*(1.1-sw)*f,a,v*1.2,.3); put(bp(g.normal(size=len(y)),3500,11000)*f,a,v*.16); w=bp(g.normal(size=len(y)),380,620,2); put(w*(.5+.5*np.sin(2*np.pi*.13*(y+a)))**2*f,a,v*1.1,.2)
def splash(at,v): y=T(1.3); put(bp(g.normal(size=len(y)),350,5200)*np.minimum(y/.03,1)*np.exp(-y/.32),at,v); put(boom(1,80,34),at,v*1.2)

# the tomb: low drone, torch crackle, stone grinding, a hijaz-coloured plucked line, frame drums
def stone(at,d,v): y=T(d); n=lp(g.normal(size=len(y)),420)*(.6+.4*np.sign(np.sin(2*np.pi*(17+5*np.sin(y*3))*y))); put(n*np.minimum(y/.08,1)*np.minimum((d-y)/.12,1),at,v)
def slam(at,v,pan=0): put(boom(1.1,95,34),at,v,pan); y=T(.35); put(lp(g.normal(size=len(y)),1400)*np.exp(-y/.05),at,v*.8,pan)
def crackle(a,b,v): 
    y=T(b-a); put(bp(g.normal(size=len(y)),1200,7000)*(g.uniform(size=len(y))<.0012)*9,a,v,.3); put(lp(g.normal(size=len(y)),260)*(.6+.4*np.sin(2*np.pi*.17*y)),a,v*1.1)
def wind(a,b,v): y=T(b-a); put(bp(g.normal(size=len(y)),260,620)*(.5+.5*np.sin(2*np.pi*.31*y+1))*np.minimum(y/.2,1)*np.minimum((b-a-y)/.2,1),a,v)
def zap(at,f,v,pan=0): x=T(.55); q=f*(1+1.2*np.exp(-x*18)); put((np.sin(2*np.pi*np.cumsum(q)/SR)+.5*np.sin(4*np.pi*np.cumsum(q)/SR))*np.exp(-x/.18)*np.minimum(x/.004,1),at,v,pan); put(whoosh(.25,500,5000,.3),at,v*1.3,pan)
HJ=(146.83,155.56,185,196,220,233.08,261.63,293.66,311.13,369.99,392,440)
def oud(at,ix,st,v,pan=0):
    for k,i in enumerate(ix):
        if i is not None: put(pluck(HJ[i],1.3),at+k*st,v,pan+.22*(-1)**k)
def dum(a,b,v,st=.205):   # dum tek tek dum tek
    k=0; x=a
    while x<b-.05:
        z=k%8
        if z in(0,4): taiko(x,v,72)
        elif z in(1,3,6): put(drum(330,.12),x,v*.42,.35); put(shake(.05),x,v*.35,.35)
        elif z==7: put(drum(300,.10),x,v*.22,-.3)
        x+=st; k+=1

import math
# the west: dry wind, a twangy low guitar, a far whistle of its own tune, tom drums, church bell, steam train
E2=(82.41,98,110,123.47,130.81,146.83,164.81,196,220,246.94,261.63,293.66,329.63)
def twang(at,ix,st,v,pan=0):   # tremolo guitar
    for k,i in enumerate(ix):
        if i is None: continue
        y=pluck(E2[i],1.6); x=np.arange(len(y))/SR; put(np.tanh(y*2.2)*.6*(1+.45*np.sin(2*np.pi*6.2*x)),at+k*st,v,pan+.15*(-1)**k)
def whist(at,seq,v,pan=.15):   # lonely whistle, gliding
    for f,a,d in seq:
        x=T(d); vib=1+.010*np.sin(2*np.pi*5.4*x)*np.minimum(x/.25,1); q=f*(1-.05*np.exp(-x*22))*vib; y=np.sin(2*np.pi*np.cumsum(q)/SR)+.05*bp(g.normal(size=len(x)),f*.9,f*1.2); put(y*np.minimum(x/.05,1)*np.minimum((d-x)/.09,1),at+a,v,pan)
def toms(a,b,v,st=.22):
    k=0; x=a
    while x<b-.05:
        z=k%8
        if z in(0,3): taiko(x,v,66)
        elif z in(4,): taiko(x,v*.8,88)
        elif z in(6,7): taiko(x,v*.42,120)
        if z in(2,6): put(shake(.05),x,v*.35,.4)
        x+=st; k+=1
def chuff(a,b,v0,v1):
    x=a; n=0
    while x<b: v=v0+(v1-v0)*math.sin(math.pi*(x-a)/(b-a)); y=T(.13); put(bp(g.normal(size=len(y)),300,3200)*np.exp(-y/.045),x,v*(1 if n%4==0 else .62),-.5+(x-a)/(b-a)); put(boom(.12,90,55),x,v*.8); x+=.105; n+=1
def thorn(at,d,v): x=T(d); f=np.minimum(x/.08,1)*np.minimum((d-x)/.25,1); put(sum(np.sin(2*np.pi*q*x*(1-.004*np.sin(9*x))) for q in(311.1,370,466.2))*f*.5+bp(g.normal(size=len(x)),2000,6000)*f*.10,at,v)
def cwind(a,b,v): wind(a,b,v); wind(a,b,v*.6)

# the clockwork giant: ticking, gears, steam, a music box waltz over low brass
MB=(293.66,329.63,369.99,440,493.88,587.33,659.26,739.99,880,987.77)
def mbox(at,ix,st,v,pan=0):
    for k,i in enumerate(ix):
        if i is not None: put(ring(MB[i],1.5,1),at+k*st,v*(1 if k%3==0 else .7),pan+.3*math.sin(k*1.3))
def tick(a,b,v,st=.25):
    k=0; x=a
    while x<b-.02: put(clank(2600 if k%2 else 2050,.05),x,v,.25*(-1)**k); x+=st; k+=1
def servo(at,d,v,f0=90,f1=190,pan=0): x=T(d); f=f0+(f1-f0)*np.sin(np.pi*x/d); y=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.4+np.sin(2*np.pi*np.cumsum(f*2.01)/SR)*.3; put(lp(y,1500)*np.minimum(x/.05,1)*np.minimum((d-x)/.08,1),at,v,pan)
def steam(at,d,v,pan=0): x=T(d); put(bp(g.normal(size=len(x)),2200,9000)*np.minimum(x/.04,1)*np.exp(-x/(d*.45)),at,v,pan)
def bolt_(at,v,pan=0): put(clank(900,.20),at,v,pan); put(boom(.18,170,80),at,v*2.2,pan)
def waltz(a,b,v,st=.25):
    k=0; x=a
    while x<b-.05:
        z=k%6
        if z==0: taiko(x,v,64)
        elif z==3: taiko(x,v*.6,80)
        elif z in(2,5): put(clank(1200,.05),x,v*.10,.35); put(drum(300,.08),x,v*.22,-.3)
        x+=st; k+=1
def tumble(at,v,n=60):   # brass and cards coming down
    crash(at,v,80); stone(at+.05,1.1,v*.5)
    for k in range(n): q=at+.05+1.2*(k/n)**1.3; put(clank(g.uniform(260,900),.22),q,.055*v,g.uniform(-.8,.8)); card(q+g.uniform(0,.05),.14*v,g.uniform(-.8,.8))
    put(boom(2.2,85,22),at+.50,1.0*v); put(whoosh(1.3,1500,150,.4),at+.35,.30*v)

# the Alps: blizzard, sleigh bells, a glassy celesta of its own, deep horn, yeti roars, cracking ice
CL=(261.63,293.66,311.13,392,415.3,466.16,523.25,587.33,622.25,783.99,830.61,932.33)
def cel(at,ix,st,v,pan=0):
    for k,i in enumerate(ix):
        if i is not None: put(ring(CL[i],1.7,1),at+k*st,v*(1 if k%4==0 else .7),pan+.35*math.sin(k*1.1)); put(ring(CL[i]*2,.9,1),at+k*st,v*.35,-pan)
def bells(a,b,v,st=.22):
    k=0; x=a
    while x<b-.03:
        y=T(.12); n=bp(g.normal(size=len(y)),5200,11000)*np.exp(-y/.03); put(n,x,v*(1 if k%2==0 else .5),.3*(-1)**k)
        for f in(4186,5274): put(np.sin(2*np.pi*f*y)*np.exp(-y/.035),x,v*.25,.2)
        x+=st; k+=1
def horn(at,f,d,v): x=T(d); y=sum(np.sin(2*np.pi*f*q*x*(1+.0015*np.sin(2*np.pi*4.5*x)))/q**1.3 for q in range(1,8)); put(lp(y,900)*np.minimum(x/.25,1)*np.minimum((d-x)/.35,1),at,v)
def roar(at,d,v): 
    x=T(d); f=62*(1+.35*np.sin(np.pi*x/d)); p=np.cumsum(f)/SR; y=np.sign(np.sin(2*np.pi*p))*.5+np.sin(2*np.pi*p*1.5)*.4; n=bp(g.normal(size=len(x)),220,1500)*(.6+.4*np.sign(np.sin(2*np.pi*31*x))); e=np.minimum(x/.10,1)*np.minimum((d-x)/.30,1); put(np.tanh(lp(y,700)*1.6+n*1.3)*e,at,v); growl(at,at+d,v*.5,44,60)
def ice(at,v,pan=0): 
    y=T(.6); put(bp(g.normal(size=len(y)),1800,9000)*np.exp(-y/.05),at,v,pan)
    for k in range(9): put(ring(g.uniform(1800,5200),.5,1),at+.02+g.uniform(0,.35),v*.10,pan+g.uniform(-.4,.4))
def drums(a,b,v,st=.22):
    k=0; x=a
    while x<b-.05:
        z=k%8
        if z in(0,5): taiko(x,v,60)
        elif z==3: taiko(x,v*.6,78)
        elif z in(2,6): put(drum(210,.14),x,v*.35,.3*(-1)**k)
        x+=st; k+=1

# the evil circus: a wheezing fairground organ playing its own crooked waltz in C minor, bass tuba, snare rolls, a jester who laughs
def pipe(f,d,v,at,pan=0): x=T(d); w=1+.006*np.sin(2*np.pi*6.1*x+f); p=2*np.pi*np.cumsum(f*w)/SR; y=np.sin(p)+.42*np.sin(2*p+.3)+.22*np.sin(3*p)+.12*np.sin(4*p)+.05*bp(g.normal(size=len(x)),f*1.5,min(f*5,15000)); put(y*np.minimum(x/.018,1)*np.minimum((d-x)/.04,1),at,v,pan)
def tuba(f,d,v,at): x=T(d); put(lp(sum(np.sin(2*np.pi*f*q*x)/q**1.1 for q in range(1,7)),620)*np.minimum(x/.015,1)*np.exp(-x/(d*.6)),at,v)
HM={'c':(65.41,(311.13,392,523.25)),'f':(87.31,(349.23,415.3,523.25)),'g':(98,(293.66,349.23,493.88)),'a':(103.83,(311.13,415.3,523.25)),'d':(73.42,(277.18,349.23,415.3))}
def organ(a,b,seq,v,tune=None,st=.215,oct=2,rev=0):
    x=a; k=0
    while x<b-.05:
        r,c=HM[seq[(k//3)%len(seq)]]
        if k%3==0: tuba(r,st*1.5,v*2.0,x); put(drum(70,.4),x,v*2.2)
        else:
            for f in c: pipe(f,st*.55,v*.34,x,.35)
            put(shake(.05),x,v*.9,-.3)
        if tune:
            n=tune[(len(tune)-1-k%len(tune)) if rev else k%len(tune)]
            if n: pipe(n*oct,st*.88,v*.80,x,-.25); pipe(n*oct*2.004,st*.6,v*.16,x,-.1)
        x+=st; k+=1
N_=dict(C=261.63,Db=277.18,D=293.66,Eb=311.13,F=349.23,Gb=369.99,G=392,Ab=415.3,A=440,Bb=466.16,B=493.88)
W=[N_.get(q,0) for q in 'G Gb G Eb 0 C Ab G F D 0 B C Eb G Ab Gb F Eb 0 D C 0 0'.split()]
W2=[N_.get(q,0) for q in 'C D Eb Gb G 0 F Eb D Db C 0 Ab 0 F D B 0 G Eb Db C 0 0'.split()]
def laugh(at,n,v,f0=150,st=.135):   # synthetic cackle: falling vowel bursts
    for k in range(n):
        x=T(.12); f=f0*(1.30-.45*k/n)*(1+.25*np.exp(-x*25)); p=2*np.pi*np.cumsum(f)/SR; y=sum(np.sin(p*q)*(math.exp(-((f0*q-760)/260)**2)+.7*math.exp(-((f0*q-1250)/300)**2)+.12) for q in range(1,16)); y+=.8*bp(g.normal(size=len(x)),700,2600); put(y*np.minimum(x/.012,1)*np.exp(-x/.045),at+k*st,v*(1-.35*k/n),.2*math.sin(k*2))
def roll(a,b,v):
    x=a
    while x<b: put(snare(.5+.5*(x-a)/(b-a)),x,v*(.3+.7*(x-a)/(b-a)),g.uniform(-.2,.2)); x+=.052
def poison(at,v): y=T(.75); put(bp(g.normal(size=len(y)),2500,9500)*np.exp(-y/.22)*np.minimum(y/.01,1),at,v); bubbles(at,at+.6,16,v*1.0); put(boom(.9,90,34),at,v*3.2); put(saw(92.5,.6,900,.3),at,v*1.0); put(saw(130.81,.6,900,.3),at,v*.8)
def pop(at,v,pan): put(boom(.10,420,120),at,v,pan); y=T(.05); put(bp(g.normal(size=len(y)),900,9000)*np.exp(-y/.007),at,v*1.2,pan)

# the age of dinosaurs: deep drums, a low brass tune of its own in D minor, jungle night, lava rumble, a very big animal
DN_=(73.42,87.31,98,110,116.54,146.83,174.61,196,220,233.08,293.66,349.23)
def brass(at,ix,st,v,pan=0):
    for k,i in enumerate(ix):
        if i is not None: horn(at+k*st,DN_[i],st*1.25,v*(1 if k%4==0 else .8)); 
def jdrum(a,b,v,st=.20):
    k=0; x=a
    while x<b-.05:
        z=k%16
        if z in(0,6,10): taiko(x,v,54)
        elif z in(3,13): taiko(x,v*.55,82,.2)
        elif z in(4,12): put(drum(190,.16),x,v*.45,-.35)
        elif z in(7,15): put(drum(260,.10),x,v*.32,.4)
        if k%2==0: put(shake(.05,.6),x,v*.35,.35)
        x+=st; k+=1
def log_(at,ix,st,v):   # hollow wooden bars
    for k,i in enumerate(ix):
        if i is not None: f=DN_[i]*2; x=T(.32); put((np.sin(2*np.pi*f*x)+.45*np.sin(2*np.pi*f*3.9*x)*np.exp(-x/.02))*np.exp(-x/.085)*np.minimum(x/.002,1),at+k*st,v,.35*math.sin(k*1.4))
def rex(at,d,v,f=52): roar(at,d,v); growl(at,at+d,v*.8,f*.7,f); put(boom(d,70,26),at,v*.9)
def stomp_(at,v): put(boom(1.8,88,20),at,v*1.5); slam(at,v*.8); stone(at+.05,.7,v*.3)
def chomp(at,v): put(clank(700,.10),at,v*.3); bolt_(at,v*.35); put(boom(.5,140,50),at,v*1.4); y=T(.20); put(bp(g.normal(size=len(y)),900,5000)*np.exp(-y/.035),at,v)
def crack(at,v,pan=0): y=T(.16); put(bp(g.normal(size=len(y)),1200,7000)*np.exp(-y/.018),at,v,pan); put(boom(.2,230,90),at,v,pan)
def squeal(at,v,pan,f=1500): x=T(.5); q=f*(1+.35*np.sin(np.pi*x/.5)); put((np.sin(2*np.pi*np.cumsum(q)/SR)+.4*bp(g.normal(size=len(x)),f*.8,f*2.4))*np.minimum(x/.04,1)*np.exp(-x/.16),at,v,pan)

# Wall Street at night: a sneaky upright bass line of its own in E minor, finger snaps, rain, thunder, cash registers, one huge bull
EN=(82.41,92.5,98,110,123.47,130.81,146.83,164.81,185,196,220,246.94,261.63,293.66,329.63)
def bass(at,ix,st,v):
    for k,i in enumerate(ix):
        if i is not None: x=T(.5); f=EN[i]; put((np.sin(2*np.pi*f*x)+.55*np.sin(4*np.pi*f*x)*np.exp(-x/.12)+.25*np.sin(6*np.pi*f*x)*np.exp(-x/.06))*np.minimum(x/.004,1)*np.exp(-x/.19),at+k*st,v)
def snap(at,v,pan=0): y=T(.09); put(bp(g.normal(size=len(y)),1500,5200)*np.exp(-y/.014),at,v,pan)
BA=(0,None,0,2,3,None,2,None,4,None,3,2,0,None,-0,None); BB=(0,None,4,None,3,None,2,0,5,None,4,None,2,None,1,None)
def sneak(a,b,v,st=.19,snr=1,w=0):
    x=a; k=0; v*=1.6
    while x<b-.05:
        q=(BA if (k//16+w)%2==0 else BB)[k%16]
        if q is not None: bass(x,(q,),st,v)
        if k%8==4 and snr: snap(x,v*.9,-.2); snap(x+.01,v*.5,.3)
        if k%2==0: put(shake(.045,.5),x,v*.30,.35)
        if k%8 in(0,5): put(drum(62,.3),x,v*.9)
        x+=st; k+=1
def vib(at,ix,st,v):   # glassy vibraphone notes
    for k,i in enumerate(ix):
        if i is not None: x=T(1.1); f=EN[i]*2; put((np.sin(2*np.pi*f*x)*(1+.25*np.sin(2*np.pi*5.5*x))+.18*np.sin(2*np.pi*f*4*x)*np.exp(-x/.05))*np.minimum(x/.003,1)*np.exp(-x/.34),at+k*st,v,.4*math.sin(k*1.3))
VA=(7,None,9,10,None,11,None,9,None,8,7,None,4,None,None,None); VB=(11,None,10,9,None,7,8,None,9,None,7,None,None,None,None,None)
def till(at,v,pan=0): put(clank(1250,.18),at,v*.5,pan); put(ring(2637,.9,1),at+.09,v*.55,pan); put(ring(3136,.9,1),at+.15,v*.5,pan); put(slam.__call__ and boom(.15,160,80),at+.02,v*1.2,pan)
def flap(at,v,pan=0):
    for k in range(4): y=T(.035); put(bp(g.normal(size=len(y)),900,5200)*np.exp(-y/.009),at+k*.035,v*(1-.2*k),pan)
def bullro(at,d,v): roar(at,d,v); growl(at,at+d,v*.7,40,64); put(boom(d,64,26),at,v*.9)
def snortx(at,v): steam(at,.55,v,-.3); steam(at+.02,.55,v,.3); growl(at,at+.3,v*.7,60,46)
def tickr(a,b,v,st=.095):
    x=a
    while x<b: put(tick.__wrapped__(1) if False else clank(2400,.02),x,v*g.uniform(.5,1),g.uniform(-.6,.6)); x+=st*g.choice((1,1,2))
y=T(55.3); rn=bp(g.normal(size=len(y)),1500,9000)*np.minimum(y/.3,1)*np.minimum((55.3-y)/.3,1); put(rn,0,.022,-.4); put(bp(g.normal(size=len(y)),1200,8000)*np.minimum((55.3-y)/.3,1),0,.022,.4); wind(0,55.2,.035); wind(55.2,58.6,.05)
for a,v in((5.62,.22),(8.2,.10),(13.3,.08),(22.66,.14),(28.56,.14),(36.0,.06),(46.0,.05),(48.0,.16)): thunder(a+.10,v)
put_pad((82.41,123.47,164.81),0,5.3,.085,480); put_pad((65.41,130.81,196),5.2,10.1,.09,520); put_pad((82.41,123.47,196),10,20.2,.075,460); put_pad((73.42,110,174.61),20.1,26,.085,480); put_pad((65.41,123.47,196),25.9,30.4,.08,520); put_pad((82.41,123.47,185),30.3,42.1,.08,460); put_pad((65.41,98,164.81),42,50,.08,500); put_pad((82.41,123.47,164.81),49.9,55.2,.085,480); put_pad((41.2,61.74),55.2,58.6,.17,240)
# A
bullro(.02,.95,.24); snortx(.05,.22); put(whoosh(.9,2600,140,.3),.28,.22)
for k in range(5): card(.50+.05*k,.28,-.4+.2*k)
put(boom(1.2,110,30),1.30,.8); crackle(1.3,1.9,.10); 
for k in range(5): card(1.32+.04*k,.22,-.6+.3*k)
put(whoosh(.45,300,2600,.8),2.30,.26); flap(2.5,.20); till(2.75,.13); sneak(1.55,5.2,.17); put(ring(1976,1.2,1),4.55,.07)
# B
gong(5.32,.16,82.4); choir((164.81,196,246.94),5.35,7.9,.07); sneak(5.35,9.95,.19,.19,1,1); snortx(6.35,.14); bullro(6.35,.9,.11); vib(5.7,VA,.19,.06)
tickr(7.95,9.95,.05); 
for k in range(6): till(8.05+.31*k,.055,-.6+.24*k)
for a in(8.1,8.9,9.5): flap(a,.10,.4)
# C
sneak(10.05,15.05,.15); flap(10.35,.16,-.5); flap(10.42,.16,.5); put(whoosh(.45,300,2600,.8),11.2,.20); flap(11.78,.22)
for k in range(8): a=12.37+.20*k; put(ring(EN[(7,8,9,10,11,12,13,14)[k]]*4,1.1,1),a+.06,.055,-.5+.14*k); put(clank(900,.07),a+.06,.05,-.5+.14*k)
put(ring(1318.5,1.8,1),14.0,.05)
# D
sneak(15.15,20.1,.15,.19,1,1); vib(15.3,VB,.19,.04)
for k in range(3): put(whoosh(.20,2600,300,.8),16.62+.16*k,.16); slam(16.94+.16*k,.30,-.4+.4*k); put(ring(EN[(7,9,11)[k]]*4,1.4,1),16.95+.16*k,.06,-.4+.4*k)
put(zap.__call__ and ring(987.8,1.4,1),17.95,.05); zap(17.95,330,.06)
# E
sneak(20.2,22.4,.17,.17); 
for k,a in enumerate((20.28,20.95,21.55)): stone(a,.35,.15); slam(a+.34,.22,-.4+.4*k); till(a+.36,.08,-.4+.4*k); put(ring(EN[(7,9,11)[k]]*4,1.1,1),a+.36,.05)
bullro(22.50,1.0,.11); snortx(22.62,.14); put(boom(1.8,95,24),22.52,.5); 
for k,a in enumerate((23.80,24.08,24.38)): put(boom(.5,130,60),a,.35); put(saw(164.81,.35,1300,.16),a,.10)
sneak(23.1,25.85,.13,.17,0); flap(24.8,.22,-.5); flap(24.9,.22); flap(25.0,.22,.5)
# F
sneak(26.0,28.4,.14,.19,1,1)
for k,a in enumerate((26.46,26.52,26.58,26.68,26.86,26.92)): put(ring(EN[(7,8,9,10,11,14)[k]]*4,1,1),a,.05,-.5+.2*k)
for k in range(7): till(27.62+.10*k,.09,g.uniform(-.6,.6)); flap(27.6+.1*k,.09,g.uniform(-.6,.6))
bullro(28.5,.9,.13); fall(28.5,1.2,.10,700,70)
for k in range(8): flap(28.95+.08*k,.11,g.uniform(-.6,.6))
growl(29.4,30.2,.12,40,50)
# G
sneak(30.4,36.9,.14); put(ring(1318.5,1.2,1),31.27,.05); slam(32.36,.28); put(ring(1568,1.3,1),32.4,.05)
for k in range(16): put(blub(420+22*k,.08),33.57+.045*k,.10,-.6+.08*k); put(clank(700+30*k,.05),33.6+.045*k,.05,-.6+.08*k)
for a,f in((35.84,1568),(36.0,1976)): put(ring(f,1.6,1),a,.08); put(boom(.8,120,40),a,.45)
# H: one coin, a long flip, no music
put(ring(1865,1.2,1),38.22,.09); 
for k in range(13): put(whoosh(.10,900,2600,.5),38.28+.172*k,.12,.2*math.sin(k)); put(ring(3520,.15,1),38.28+.172*k,.025)
sneak(37.05,38.1,.12); bell(40.55,.12,1568); put(clank(1900,.5),40.55,.12); slam(40.56,.30); put(ring(2349,1.2,1),40.70,.04); tickr(40.9,41.9,.03,.24); growl(41.1,42,.08,36,40)
# I
creak(42.25,.6,.05); choir((130.81,164.81,196),42.5,43.6,.06); put(ring(1318.5,1.6,1),42.9,.05); slide(42.95,.3,.10)
sneak(43.5,48.3,.14,.19,1,1); put(whoosh(.22,2600,300,.8),45.64,.20); slam(45.84,.55); till(45.95,.16); put(whoosh(.26,3000,200,.8),47.62,.28); crash(47.88,.55,70); till(48.0,.14,.4); till(48.14,.12,-.3); stone(47.9,.5,.3)
for k in range(5): put(drum(150,.12),48.5+.19*k,.30,-.2-.15*k)
fall(48.5,.9,.06,500,120)
# J
sneak(50.0,53.1,.14); flap(50.06,.16,-.4); flap(50.16,.16); flap(50.26,.16,.4); put(ring(1976,1.2,1),52.0,.05)
for a in(53.36,53.98,54.55): snortx(a,.13)
put(riser(1.1),54.1,.14); growl(53.4,55.1,.10,38,50)
put(boom(3.2,110,20),55.2,1.15); gong(55.3,.24,61.7); growl(55.6,58.2,.20,32,42)
for a in(55.75,56.95,58.1): steam(a,.6,.07)
vib(56.0,(7,None,5,None,4,None,3,None,0),.27,.08); bullro(56.6,.7,.09)
for x_ in(56.2,57.0,57.8): put(boom(.4,56,36),x_,.32); put(boom(.34,50,34),x_+.18,.20)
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
