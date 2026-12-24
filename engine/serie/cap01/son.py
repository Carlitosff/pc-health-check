import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100;E=json.loads(open('ev.txt').readline());J=json.load(open('tl.json'));N=int(J['total']*SR);tt=np.arange(N)/SR;rg=np.random.default_rng(4);C=E['cuts']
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
CUT,LEAP,LAND=E['CUT'],E['LEAP'],E['LAND']
# motor: tono sube con la tensión
f=52+34*(tt/CUT)**1.5+3*np.sin(tt*9);ph=np.cumsum(f)/SR*2*np.pi
eng=(2*((ph/6.283)%1)-1)*.5+np.sin(ph)*.7+(2*((ph*1.51/6.283)%1)-1)*.2
eng=bp(eng+.5*rg.standard_normal(N),60,520)
near=np.interp(tt,[0,1.9,2.05,3.5,3.55,6.8,6.85,9.3,17.9,17.95,18.6,18.7,LAND+.4,LAND+.5,CUT-.02,CUT],[.35,.8,.4,.5,.45,.45,.2,.25,.4,1,1,.35,.45,.8,1.3,0]);fx+=eng*near*.16
wind=bp(rg.standard_normal(N),300,1400)*(.5+.5*np.sin(tt*.9)**2);fx+=wind*.035*np.where(tt<CUT,1,.8)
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
for c in C[1:-1]:add(fx,c-.2,whoosh(.4),.14)
for a,d in((.25,.22),(.55,.75),(C[8]+.08,.62),(LAND+.5,.8)):add(fx,a,horn(d),.10)
add(fx,.0,skid(1.0),.07);add(fx,C[8],skid(.7),.08);add(fx,LAND+.5,skid(CUT-LAND-.5),.09)
for q,v in((E['t1'],.75),(E['t2'],.75),(E['t3'],.9),(E['t4'],.8),(LAND,1)):
    add(fx,q-.42,whoosh(.45),.22);add(fx,q,boom(),v*.62)
for i,q in enumerate((0,.07,.15,.24)):add(fx,E['t1']+q,boom(240-30*i,.12),.10);add(fx,E['t2']+q,boom(240-30*i,.12),.10)
t=T(.5);add(fx,E['t3']+.06,np.sin(2*np.pi*(180*t+30*np.sin(t*70)))*np.exp(-t*7),.14) # muelle del sofá
for i in range(9):add(fx,E['t4']+.02+i*.045,bell([2093,2637,3136,2349,2793][i%5],.5),.05)
t=T(.3);add(fx,C[3]+.35,np.sin(2*np.pi*np.cumsum(300+2200*t)/SR)*np.exp(-t*7),.13) # ojos
for k in np.arange(LEAP-.1,LAND,.4):pass
# música: ostinato en la menor, 144 bpm; se corta en el salto (cámara lenta) y vuelve suave al final
b=60/144;pat=[0,0,3,0,7,0,3,5];rt=[57,57,53,55]
hz=lambda m:440*2**((m-69)/12)
def pl(m,d=.26):
    t=T(d);h=hz(m);return (2*((h*t)%1)-1+np.sin(2*np.pi*h*t))*np.exp(-t*13)*np.minimum(1,t/.004)
k=0;q=0.
st=C[8]
while q<LEAP-.12:
    bar=(k//16)%4;m=rt[bar]+pat[k%8];lev=.55 if q<C[2] else .35 if q<C[3] else .5+.5*min(1,(q-C[3])/10)
    if C[7]<q<C[7]+.05+1.9:lev*=.45
    if not C[9]<=q<LEAP: add(mu,q,pl(m-12),.17*lev);add(mu,q,pl(m),.10*lev)
    if k%4==0 and q>C[3] and q<C[9]:add(mu,q,boom(80,.25),.34*lev)
    if k%2==0:add(mu,q,bp(noise(.09),5500,12000)*np.exp(-T(.09)*45),.10*lev)
    if k%4==2:add(mu,q,sum(bell(z,.25) for z in(3520,4186,4699)),.018)
    k+=1;q=k*b/2
# campanitas navideñas (melodía propia) para la abuela
for i,m in enumerate([81,84,88,86,84,81,83,84]):add(mu,C[2]+.1+i*b,bell(hz(m),1.0),.085)
# latido en el silencio
for z in(C[9]+.1,C[9]+.62,C[9]+1.14,CUT+.5,CUT+1.3):
    add(fx,z,boom(62,.3),.42);add(fx,z+.17,boom(55,.3),.28)
t=T(CUT-LAND);add(mu,LAND,bp(2*((np.cumsum(110+330*(t/t[-1])**2)/SR)%1)-1,200,3000)*(t/t[-1])**2,.16) # subida
add(fx,CUT,boom(70,1.4),.8);add(fx,CUT,bell(196,2.5),.10)
for i,m in enumerate([57,64,69,72]):
    t=T(J['total']-CUT-.25);add(mu,CUT+.25,np.sin(2*np.pi*hz(m)*t)*np.minimum(1,t/.8)*np.minimum(1,(t[-1]-t)/.3),.028)
for i,m in enumerate([81,84,88,93]):add(mu,J['tl']['k'][0]+i*b/2,bell(hz(m),1.4),.075)
_,vo=wavfile.read('voz.wav');vo=vo[:N]/np.abs(vo).max()*.86;vo=np.pad(vo,(0,N-len(vo)))
h=int(.03*SR);env=np.sqrt(np.convolve(vo**2,np.ones(h)/h,'same'));duck=1-.55*np.clip(env/.08,0,1);h=int(.08*SR);duck=np.convolve(duck,np.ones(h)/h,'same')
x=vo+(fx*1.0+mu*1.35)*duck;x=np.tanh(x*1.15)/np.tanh(1.15);x[-int(.08*SR):]*=np.linspace(1,0,int(.08*SR))
wavfile.write('mix.wav',SR,(np.stack([x,x],1)*32000).astype('int16'));print('ok',np.abs(x).max(),'voz/fondo dB',20*np.log10(np.std(vo[env>.05])/np.std(((fx+mu*1.35)*duck)[env>.05])))
