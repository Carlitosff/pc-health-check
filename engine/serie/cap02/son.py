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
H,SN,CQ,DR,FE,JU,ST,OF,GO,FL,CUT=[E[k] for k in('HIT','SNOW','CROQ','DROP','FENCE','JUMP','STOP','OFFER','GO','FLY','CUT')];TOT=J['total'];tl_=J['tl']
# motor del autobús hasta la nieve
f=66+16*tt/SN+3*np.sin(tt*9);ph=np.cumsum(f)/SR*2*np.pi
eng=(2*((ph/6.283)%1)-1)*.5+np.sin(ph)*.7+(2*((ph*1.51/6.283)%1)-1)*.2
eng=bp(eng+.5*rg.standard_normal(N),60,520)
near=np.interp(tt,[0,C[1],C[1]+.05,C[2],H,C[4],C[4]+.05,C[5],SN,SN+.12],[.8,.8,.4,.7,1.3,1.1,.25,.5,1,0]);fx+=eng*near*.16
# rodar de la noria: rumor grave + traqueteo de listones
v=np.interp(tt,[DR+.3,C[11],FE,JU,C[14],C[15],ST+.4,GO,GO+.15,FL,FL+.12],[0,.7,1,.9,.8,.5,0,0,.7,1.3,0])
rum=bp(rg.standard_normal(N),40,190);cl=np.zeros(N);q=DR+.3
while q<FL:
    z=float(np.interp(q,tt[::200],v[::200]))
    if z>.05:
        t=np.arange(int(.06*SR))/SR;i=int(q*SR);w=np.sin(2*np.pi*(170+60*z)*t)*np.exp(-t*70)+.4*rg.standard_normal(len(t))*np.exp(-t*120);cl[i:i+len(w)]+=w[:N-i]*z
    q+=.05/max(z,.35)
fx+=rum*v*.75+cl*.20
wind=bp(rg.standard_normal(N),300,1400)*(.5+.5*np.sin(tt*.9)**2);fx+=wind*np.interp(tt,[0,C[6],C[6]+.1,C[12],FL,FL+.2,CUT,TOT],[.035,.035,.012,.03,.03,.10,.05,.05])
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
for c in C[1:-1]:add(fx,c-.2,whoosh(.4),.11)
def sl(f0,f1,d,k=3):
    t=T(d);return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t/d)/SR)*np.exp(-t*k)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03)
for a,d in((.12,.35),(C[2]+.1,.7)):add(fx,a,horn(d),.09)
add(fx,H,boom(70,.8),.8)
for i in range(7):add(fx,H+.08+i*.1,boom(210-15*i,.12),.13)
t=T(.5);add(fx,H+.12,np.sin(2*np.pi*(180*t+30*np.sin(t*70)))*np.exp(-t*7),.12)
add(fx,C[4]+.28,sl(240,820,.35),.13)  # Paco vuelve a subir
add(fx,C[5]+.1,skid(.75),.07);add(fx,SN,boom(60,.9),.85);add(fx,SN,bp(noise(.9),300,5000)*np.exp(-T(.9)*5),.24)
add(fx,CQ,sl(500,1300,.35,2),.10);add(fx,CQ+.36,sl(1300,600,.36,2),.08);add(fx,CQ+.75,boom(330,.12),.22);add(fx,CQ+.76,bell(1568,.8),.09)
for i in range(5):add(fx,C[8]+.1+i*.13,bell(900+60*i,.12),.05)
add(fx,C[9]+.12,bell(2637,.9),.12);add(fx,C[9]+1.0,sl(700,190,.5,2),.15)
add(fx,DR-.12,bell(330,.5),.30);add(fx,DR+.02,sl(170,90,.25,1),.2);add(fx,DR+.25,boom(58,1.0),.95);add(fx,DR+.6,boom(75,.5),.5)
for i in range(5):add(fx,DR+.5+i*.09,bell(180+37*i,.5),.07)
add(fx,FE-.75,sl(900,500,.12),.05);add(fx,FE,boom(110,.7),.8)
for i in range(9):add(fx,FE+.02+i*.045,boom(300+35*((i*5)%7),.1),.2)
add(fx,FE+.05,sl(400,1500,.5,2),.10)
add(fx,JU,sl(320,900,.4,2),.13);add(fx,JU+.42,boom(150,.25),.45)
q=C[14]
while q<C[15]+.35:
    add(fx,q,boom(260,.06),.17);q+=.116
add(fx,ST-.05,skid(.55),.10);add(fx,ST+.45,boom(90,.4),.45)
for i,m in enumerate((72,76,79,84)):add(mu,ST+.5+i*.08,bell(440*2**((m-69)/12),.9),.09)
for i,m in enumerate((84,88,91)):add(mu,OF+.15+i*.11,bell(440*2**((m-69)/12),1.0),.08)
add(fx,GO,sl(260,90,.5,1),.18);add(fx,GO+.05,skid(.4),.07)
t=T(FL-GO);add(mu,GO,bp(2*((np.cumsum(110+420*(t/t[-1])**2)/SR)%1)-1,200,3200)*(t/t[-1])**2,.15)
add(fx,FL,boom(60,1.0),.75);add(fx,FL,whoosh(.9),.35)
t=T(TOT-CUT-.12);add(fx,CUT+.1,np.sin(2*np.pi*np.cumsum(1500-900*(t/t[-1])**1.3)/SR)*(.25+.75*t/t[-1])*np.minimum(1,t/.1),.075) # silbido de caída
add(fx,CUT+1.08,sl(500,1500,.18,3),.12)
# música: saltarina en do mayor, 150 bpm; se calla en la croqueta y en el vuelo
b=60/150;pat=[0,4,7,4,9,7,4,2];rt=[48,45,53,55]
hz=lambda m:440*2**((m-69)/12)
def pl(m,d=.26):
    t=T(d);h=hz(m);return (2*((h*t)%1)-1+np.sin(2*np.pi*h*t))*np.exp(-t*13)*np.minimum(1,t/.004)
k=0;q=0.
while q<FL-.1:
    bar=(k//16)%4;m=rt[bar]+pat[k%8]+12;tense=q<C[4] or DR<q<ST or q>GO
    quiet=(DR-1.2<q<DR+.3) or (ST+.2<q<GO)
    lev=.9 if tense else .7
    if not quiet:
        add(mu,q,pl(m-12-(3 if tense and bar%2 else 0)),.16*lev);add(mu,q,pl(m),.09*lev)
        if k%4==0:add(mu,q,boom(80,.25),.34*lev)
        if k%4==2:add(mu,q,bp(noise(.12),1200,6000)*np.exp(-T(.12)*30),.13*lev)
    if k%2==0 and not quiet:add(mu,q,bp(noise(.09),5500,12000)*np.exp(-T(.09)*45),.09*lev)
    if not tense and k%4==2:add(mu,q,sum(bell(z,.25) for z in(3520,4186,4699)),.018)
    k+=1;q=k*b/2
for i,m in enumerate([84,88,91,88,93,91,88,84]):add(mu,C[7]+.05+i*b/1.0*.95,bell(hz(m),1.0),.075)
for i,m in enumerate([60,64,67,71]):
    t=T(CUT-FL-.2);add(mu,FL+.2,np.sin(2*np.pi*hz(m)*t)*np.minimum(1,t/.5)*np.minimum(1,(t[-1]-t)/.4),.04)
for i in range(9):add(mu,FL+.4+i*b*.75,bell(hz([84,88,91,95,96,95,91,88,84][i]),1.2),.05)
_,vo=wavfile.read('voz.wav');vo=vo[:N]/np.abs(vo).max()*.86;vo=np.pad(vo,(0,N-len(vo)))
h=int(.03*SR);env=np.sqrt(np.convolve(vo**2,np.ones(h)/h,'same'));duck=1-.55*np.clip(env/.08,0,1);h=int(.08*SR);duck=np.convolve(duck,np.ones(h)/h,'same')
x=vo+(fx*1.0+mu*1.35)*duck;x=np.tanh(x*1.15)/np.tanh(1.15);x[-int(.08*SR):]*=np.linspace(1,0,int(.08*SR))
x*=.95/np.abs(x).max()
wavfile.write('mix.wav',SR,(np.stack([x,x],1)*32000).astype('int16'));print('ok',np.abs(x).max(),'voz/fondo dB',20*np.log10(np.std(vo[env>.05])/np.std(((fx+mu*1.35)*duck)[env>.05])))
