"""Score and sound design for 094, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=53.3; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(31); O='queue/094_weird_poker_tic_tac_toe/'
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
crackle(0,4.7,.05); wind(4.7,6.34,.12); crackle(6.34,24.6,.05); wind(24.6,26.7,.12); crackle(26.7,50.05,.05)
put_pad((73.42,110,146.83),0,10.2,.11,460); put_pad((73.42,77.78,110),10.0,20.2,.10,440); put_pad((65.41,98,130.81),20.1,29.6,.10,460); put_pad((73.42,92.5,110,146.83),29.5,36.8,.12,620); put_pad((69.3,73.42,103.83),36.7,46.6,.12,440); put_pad((73.42,77.78,110),46.4,50.1,.14,520); put_pad((36.71,55),50.0,53.3,.17,240)
PA=(0,1,2,None,3,2,1,None,4,3,2,1,0,None,None,None); PB=(7,None,8,7,5,None,4,5,4,3,2,None,1,2,0,None); PC=(4,5,4,3,2,None,3,4,None,2,1,None,0,None,None,None)
# A the eyes open
gong(.04,.28,73.4); stone(.02,.5,.55); put(whoosh(.8,120,2400,.8),.55,.30); slam(1.36,.6); dum(1.4,3.3,.36); card(.12,.3,-.2); card(.22,.3,.2); put(ring(587.33,1.2,1),1.78,.08); put(ring(880,1.2,1),1.92,.07); put(boom(1.8,90,26),3.42,.95); growl(3.3,4.6,.34,48,38)
# B desert, then the deal
choir((146.83,155.56,220,293.66),4.8,6.35,.13); taiko(5.26,.6); taiko(5.47,.6); taiko(5.68,.9); gong(5.70,.18,98); put(whoosh(.9,900,5000,.4),5.2,.10); oud(6.4,PA,.205,.10); card(6.42,.3,-.2); card(6.52,.3,.2); dum(6.4,10.1,.26)
for k in range(9): put(whoosh(.26,400,3200,.8),7.48+.215*k,.13,(-1,0,1)[k%3]*.6); slam(7.42+.215*k+.33,.26,(-1,0,1)[k%3]*.5)
# C lines
dum(10.15,16.3,.24); oud(10.2,PB+PC,.205,.075); put(ring(587.33,1.2,1),11.2,.08)
for a,f in((12.15,392),(12.75,440),(13.35,493.88),(13.98,587.33),(14.46,739.99),(14.97,880)): zap(a,f,.085)
# D two queens
oud(16.4,PC,.205,.08); put(ring(587.33,1.2,1),16.72,.08,-.4); put(ring(739.99,1.2,1),16.97,.08,.4)
for k in range(3): zap(17.2+.14*k,440+60*k,.065,-.4)
for k in range(2): zap(17.7+.14*k,660+80*k,.065,.4)
put(boom(1.2,80,30),18.6,.6); fall(18.6,.7,.08,520,160)
# E 84
dum(20.2,23.0,.26); oud(20.3,PA,.205,.07)
for k in range(84): put(clank(900+(k%12)*34,.10),20.45+.011*k,.030,((k%12)-5.5)/7)
put(riser(1.1),21.95,.20); crash(23.05,.85,85); stone(23.1,.8,.45)
for k in range(26): put(clank(260+g.uniform(0,300),.2),23.25+g.uniform(0,1.0),.05,g.uniform(-.8,.8)); 
for k in range(8): put(ring(587.33*(1,1.06,1.26,1.335,1.5,1.587,1.78,2)[k],1.0,1),23.35+.06*k,.045,-.6+.17*k)
# F nine in ten, bars
for k in range(9): put(boom(.35,150-4*k,70),25.08+.12*k,.42,-.7+.17*k); put(whoosh(.2,300,3500,.4),25.05+.12*k,.12,-.7+.17*k)
oud(26.8,PC[:8],.17,.08); put(ring(587.33,1.2,1),26.8,.08); stone(27.2,.5,.2); put(whoosh(.35,150,2600,.9),28.08,.35); slam(28.42,.95); put(clank(170,1.3),28.42,.22)
# G wild
dum(29.6,32.3,.28); oud(29.7,PB[:12],.205,.09); put(riser(1.6),30.95,.30); put(whoosh(.7,300,5000,.5),32.40,.30); put(boom(2.2,110,26),32.55,1.0); gong(32.56,.20,146.8); coinrun(32.6,33.4,60,.045); dum(33.2,36.6,.32)
for k in range(3): card(33.4+.12*k,.3,-.5+.5*k); put(ring(587.33*(1,1.26,1.5)[k],1.1,1),33.6+.12*k,.06,-.5+.5*k)
card(35.1,.3); zap(35.42,587.33,.11); choir((146.83,185,220,293.66),35.35,36.9,.13); oud(35.5,(7,9,11),.11,.13)
# H Max
growl(36.9,38.4,.24,44,58); dum(37.2,40.9,.24); oud(37.3,PC,.205,.075); card(39.08,.34,.1); card(39.2,.34,.4); put(ring(880,1.2,1),39.72,.10,.4); put(boom(.6,100,50),39.72,.45); put(riser(.8),40.2,.2); put(boom(2,95,26),41.02,.9); zap(41.02,440,.11); oud(41.1,(4,2,1,0),.16,.12)
# I candles
dum(42.3,46.4,.22); oud(42.4,PA,.205,.075)
for q in np.sort(g.uniform(43.72,44.85,56)): put(whoosh(.12,700,3800,.3),q,.07,g.uniform(-.8,.8)); put(ring(g.choice([587.33,622.25,739.99,783.99,880]),.5,1),q,.012,g.uniform(-.8,.8))
flame(43.8,46.4,.10)
# J everybody's line, then dark
oud(46.6,(7,None,5,4,2,None),.18,.09); zap(47.72,587.33,.12); put(ring(880,1.2,1),47.75,.08)
for k in range(7): zap(48.62+.10*k,493.88*(1.06**(k*2)),.08,-.6+.2*k)
put(riser(1.3),48.7,.30); stone(48.8,1.2,.55); dum(48.6,50.0,.40,.14); growl(49.0,50.1,.35,50,80)
put(boom(3.2,115,20),50.05,1.15); gong(50.12,.30,61); stone(50.28,.45,.3); growl(50.4,52.8,.20,34,40)
for x in(50.9,51.7,52.5): put(boom(.4,58,38),x,.34); put(boom(.35,52,36),x+.18,.22)
oud(50.9,(4,None,None,2,None,1,0),.27,.07)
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
