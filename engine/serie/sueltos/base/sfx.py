import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100;E=json.loads(open('ev.txt').readline());J=json.load(open('tl.json'));N=int(J['total']*SR);tt=np.arange(N)/SR;rg=np.random.default_rng(4);TOT=N/SR
def bp(x,lo,hi):
    return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def add(b,t0,w,v=1):
    i=int(t0*SR)
    if i<0:w=w[-i:];i=0
    n=min(len(w),len(b)-i)
    if n>0:b[i:i+n]+=w[:n]*v
T=lambda d:np.arange(int(d*SR))/SR
noise=lambda d:rg.standard_normal(int(d*SR))
fx=np.zeros(N);mu=np.zeros(N)
def boom(f0=95,d=.5):
    t=T(d);return np.sin(2*np.pi*np.cumsum(f0*np.exp(-t*9)+38)/SR)*np.exp(-t*8)+bp(noise(d),200,2600)*np.exp(-t*38)*1.1
def whoosh(d=.45):
    t=T(d);return bp(noise(d),500,3800)*np.sin(np.pi*t/d)**2
def horn(d):
    t=T(d);e=np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05);return sum(np.tanh(2.5*np.sin(2*np.pi*q*t)) for q in(349,440))*e*.5
def bell(f,d=1.2):
    t=T(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*5)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*9))*np.exp(-t*4.2)
def skid(d):
    t=T(d);return bp(np.sin(2*np.pi*(1250*t+40*np.sin(t*60)))+.6*noise(d),900,2600)*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.1)
def sl(f0,f1,d,k=3):
    t=T(d);return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t/d)/SR)*np.exp(-t*k)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03)
hz=lambda m:440*2**((m-69)/12)
def pl(m,d=.26):
    t=T(d);h=hz(m);return (2*((h*t)%1)-1+np.sin(2*np.pi*h*t))*np.exp(-t*13)*np.minimum(1,t/.004)

def music(bpm,rng_,pat,rt,g=1.0):
    b=60/bpm;k=0;q=0.
    while q<TOT-.1:
        if any(a<=q<z for a,z in rng_):
            bar=(k//16)%len(rt);m=rt[bar]+pat[k%len(pat)]+12
            add(mu,q,pl(m-12),.15*g);add(mu,q,pl(m),.085*g)
            if k%4==0:add(mu,q,boom(80,.25),.32*g)
            if k%4==2:add(mu,q,bp(noise(.12),1200,6000)*np.exp(-T(.12)*30),.12*g)
            if k%2==0:add(mu,q,bp(noise(.09),5500,12000)*np.exp(-T(.09)*45),.08*g)
        k+=1;q=k*b/2
def finish():
    _,vo=wavfile.read('voz.wav');vo=vo[:N]/np.abs(vo).max()*.86;vo=np.pad(vo,(0,N-len(vo)))
    h=int(.03*SR);env=np.sqrt(np.convolve(vo**2,np.ones(h)/h,'same'));duck=1-.55*np.clip(env/.08,0,1);h=int(.08*SR);duck=np.convolve(duck,np.ones(h)/h,'same')
    x=vo+(fx*1.0+mu*1.35)*duck;x=np.tanh(x*1.15)/np.tanh(1.15);x[-int(.08*SR):]*=np.linspace(1,0,int(.08*SR))
    x*=.95/np.abs(x).max()
    wavfile.write('mix.wav',SR,(np.stack([x,x],1)*32000).astype('int16'));print('ok',np.abs(x).max(),'voz/fondo dB',20*np.log10(np.std(vo[env>.05])/np.std(((fx+mu*1.35)*duck)[env>.05])))
def moo(d=.9,f=118):
    t=T(d);p=f*(1+.18*np.sin(np.pi*t/d));ph=np.cumsum(p)/SR;w=2*(ph%1)-1
    return (bp(w,220,700)+.5*bp(w,900,1500))*np.minimum(1,t/.08)*np.minimum(1,(d-t)/.25)
def boing(d=.8,f=260):
    t=T(d);return np.sin(2*np.pi*np.cumsum(f+f*.45*np.sin(2*np.pi*12*t)*np.exp(-t*2))/SR)*np.exp(-t*4)
def splash(d=.9):
    t=T(d);return bp(noise(d),500,6500)*np.exp(-t*4.5)
def mel(t0,ms,st=.08,v=.11):
    for i,m in enumerate(ms):add(mu,t0+i*st,bell(hz(m),1.0),v)
def wah(t0,ms=(311,294,277),v=.09):
    for i,f in enumerate(ms):
        t=T(.28);add(mu,t0+i*.2,np.tanh(2*np.sin(2*np.pi*f*t))*np.exp(-t*3.5)*np.minimum(1,t/.02),v)
