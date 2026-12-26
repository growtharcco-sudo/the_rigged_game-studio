"""Score and sound design for 093, synthesised here (no samples). Everything sits under the voice."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; D=47.6; N=int(SR*D); t=np.arange(N)/SR; g=np.random.default_rng(31); O='queue/093_weird_poker_caribbean_stud/'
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
storm(0,17.95,.11); storm(21.05,44.25,.11); under(17.95,21.05,.30); bubbles(17.95,21.0,46,.10)
for q in(.12,1.62,5.05,8.0,14.6,22.0,23.62,26.5,31.9,32.72,41.0,43.3): thunder(q,.13 if q>.5 else .20)
for q in(2.6,7.4,12.0,15.2,22.6,27.6,34.6,38.0,41.6): creak(q,.7,.045)
put_pad((36.71,73.42,110),0,11.2,.13,480); put_pad((58.27,87.31,116.54),11.0,17.9,.11,480); put_pad((73.42,110,174.61),17.95,21.05,.12,420); put_pad((73.42,77.78,110),21.05,26.5,.12,440); put_pad((58.27,116.54,146.83),26.45,32.8,.11,620); put_pad((55,77.78,110),32.7,36.5,.13,420); put_pad((36.71,73.42,103.83),36.45,44.3,.13,420); put_pad((36.71,55),44.3,47.6,.16,240)
# a heavy 6/8 sea drum and a low plucked shanty of its own
def row(a,b,v,st=.235):
    k=0; x=a
    while x<b-.05:
        z=k%6
        if z==0: taiko(x,v)
        elif z==3: taiko(x,v*.62,70)
        elif z in(2,5): taiko(x,v*.22,120,.35*(-1)**k)
        x+=st; k+=1
A_=(0,None,3,4,None,3,2,None,0,1,None,None); BM=(5,None,4,3,None,4,2,None,1,0,None,None)
# A
splash(.05,.6); growl(.1,1.7,.30,40,64); put(whoosh(1.5,90,1800,.85),.1,.34); row(.2,1.5,.42); gong(1.56,.24,73.4); splash(1.62,.5)
for k in range(5): card(1.62+.05*k,.30,-.4+.2*k)
put(ring(587.33,1.3,1),2.0,.08); put(ring(880,1.3,1),2.08,.07); row(2.05,3.1,.30); growl(3.15,4.8,.30,46,38); put(boom(2,80,24),3.72,1.0)
# B
splash(5.0,.4); choir((146.83,174.61,220,293.66),5.3,6.9,.13); taiko(5.62,.8); taiko(5.86,.6); gong(5.64,.18,98); row(6.65,11.0,.27); mel(6.7,A_+BM[:6],.235,.085)
for k in range(5): card(6.95+.07*k,.24,-.4+.2*k); card(8.10+.06*k,.26,-.4+.2*k)
put(ring(880,1.1,1),9.55,.08,-.5)
# C
row(11.05,16.9,.23); mel(11.1,BM+A_,.235,.075); put(whoosh(.35,300,3000,.8),12.72,.2)
for q in(13.04,15.62,15.98): put(clink(2300),q,.22); put(boom(.5,120,55),q,.55); coinrun(q,q+.18,7,.04)
put(ring(587.33,1.2,1),13.08,.07,-.4); put(ring(783.99,1.2,1),15.64,.07,.4)
# D
put(whoosh(.6,250,2400,.6),17.22,.26); splash(17.93,.75); fall(18.0,2.6,.10,420,70); sonar(18.6,.06,622); sonar(19.9,.05,466); put(boom(.8,75,35),20.32,.6); coinrun(20.32,20.8,12,.035); growl(18.6,20.8,.12,32,38)
# E
row(21.1,26.4,.25); mel(21.15,A_+A_[:9],.235,.075); put(whoosh(.6,150,2500,.8),23.05,.28); put(boom(1.4,90,28),23.45,.8); put(ring(587.33,1.4,1),23.42,.08,-.4); put(ring(698.46,1.4,1),23.60,.08,.4)
for k in range(5): card(24.24+.05*k,.24,-.4+.2*k)
put(whoosh(.5,200,4200,.6),24.76,.46); taiko(24.98,.8); growl(24.7,26.0,.22,50,40); dealrun(25.0,25.6,9,.2)
# F
row(26.5,29.8,.24); mel(26.55,(5,None,6,7,None,8,7,None,6,5,None,None),.235,.08)
for k in range(5): card(26.55+.04*k,.26,-.4+.2*k)
put(ring(587.33,1.3,1),27.35,.09); put(ring(880,1.3,1),27.43,.08); put(riser(.9),29.0,.18); coinrun(29.3,30.9,190,.055); choir((146.83,220,293.66,369.99),29.6,31.4,.13); mel(29.95,(5,6,8,10),.11,.12)
# G
growl(31.7,33.4,.36,56,36); 
for k in range(4): card(31.75+.13*k,.30,-.2+.2*k)
crash(32.86,.95,85); coinrun(32.9,33.7,70,.05); put(clink(2100),34.0,.24,-.4); put(boom(.4,120,55),34.0,.4); fall(34.05,.7,.07,620,260); put(whoosh(.9,200,1500,.5),34.95,.18); put(clink(1700),35.75,.16,.4); row(34.3,36.4,.18)
# H
gong(36.5,.16,110); mel(36.5,(8,None,6,None,5,None,3,None,2,None,0,None),.26,.07)
for k in range(44): q=37.22+.9*(k/44)+g.uniform(0,.12); put(clank(520-3*k,.16),q,.045,g.uniform(-.8,.8)); put(boom(.4,110,45),q+1.1+g.uniform(0,.3),.10,g.uniform(-.8,.8))
bubbles(38.3,40.3,60,.09); put(whoosh(2.2,120,900,.6),38.0,.3); taiko(38.30,.7)
# I
coinrun(40.5,41.9,26,.035,2300,3900); mel(40.6,(5,None,6,8,None,6,5,None,3,2,None,0),.29,.08); growl(41.8,44.2,.30,38,58); slither(41.9,42.9,.16); put(clank(150,.7),42.66,.14); creak(42.95,1.1,.16); put(riser(1.3),42.95,.22); row(42.0,44.2,.30); splash(43.75,.6)
put(boom(3.2,110,20),44.30,1.15); gong(44.44,.28,61); growl(44.6,47.2,.20,32,38)
for x in(44.95,45.75,46.55): put(boom(.4,58,38),x,.34); put(boom(.35,52,36),x+.18,.22)
mel(44.9,(5,None,None,3,None,None,0),.30,.06); bubbles(45.2,47.2,14,.05)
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
