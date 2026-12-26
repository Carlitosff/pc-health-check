import json,re,numpy as np
from scipy.io import wavfile
exec(open('../sueltos/base/sfx.py').read())
C,SPL,OJO,EMR,ZAM,GRA,CR=[E[k] for k in('cuts','SPL','OJO','EMR','ZAM','GRA','CRAC')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
add(fx,0,sl(1500,330,SPL,.25),.13);add(fx,0,bp(noise(SPL),300,1800)*np.linspace(.2,1,int(SPL*SR)),.12)
w=T(1.9);add(fx,SPL,bp(noise(1.9),160,4800)*np.exp(-w*2.3),.95);add(fx,SPL,boom(52,1.0),1.0);add(fx,SPL+.03,boom(80,.6),.7)
add(fx,C[3]+.05,boom(150,.25),.5);add(fx,C[3]+.25,bell(1200,.4),.12)
for i in range(4):add(fx,C[3]+.35+i*.12,sl(700+120*(i%2),1100,.07,6),.07)
def pito(d=.7):
    t=T(d);return (sum(np.sin(2*np.pi*f*t+.3*np.sin(2*np.pi*6*t)) for f in(311,370,466))+.35*noise(d))*np.minimum(1,t/.06)*np.minimum(1,(d-t)/.12)
add(fx,C[4]+.12,pito(.5),.07);add(fx,C[4]+.72,pito(.8),.07)
q=C[4]
while q<C[5]:add(fx,q,bp(noise(.16),200,1500)*np.exp(-T(.16)*18),.22);q+=.22
for i,m in enumerate((72,76,79)):add(mu,TL['d'][0]+.85+i*.08,bell(hz(m),.9),.09)
def ola(a,b):
    t=T(b-a);add(fx,a,bp(noise(b-a),180,1100)*(.45+.35*np.sin(2*np.pi*.45*t)),.07)
ola(C[6],END)
for q in(C[6]+.35,C[6]+.75,C[7]+.6):
    for i in range(2):add(fx,q+i*.16,sl(1500,1000,.12,3),.035)
q=C[7]
while q<C[8]:add(fx,q,bp(noise(.03),1500,7000)*np.exp(-T(.03)*90),.12);q+=.09+.05*rg.random()
t=T(1.0);add(mu,OJO-.75,(np.sin(2*np.pi*58*t)+.6*np.sin(2*np.pi*61*t))*np.minimum(1,t/.5)*np.minimum(1,(1.0-t)/.2),.28)
add(fx,OJO,sl(180,520,.3,1.5),.25);add(fx,OJO+.3,bell(300,.6),.15);add(fx,OJO+.62,sl(500,1300,.16,2),.14)
t=T(1.7);can=np.sin(2*np.pi*np.cumsum(170+120*np.sin(2*np.pi*.6*t)+30*t)/SR)*np.minimum(1,t/.25)*np.minimum(1,(1.7-t)/.4);add(fx,EMR-.1,can,.28)
add(fx,EMR-.25,bp(noise(1.6),160,3800)*np.exp(-T(1.6)*2.2),.6);add(fx,EMR-.2,boom(48,1.0),.95)
for i,m in enumerate((55,58,62)):
    t=T(.9);add(mu,EMR+i*.02,bp(2*((hz(m)*t)%1)-1,100,1700)*np.exp(-t*2.2),.10)
q=C[10]+.1
while q<ZAM-.25:add(fx,q,sl(900,1000,.05,6),.05);q+=.22
add(fx,ZAM-.22,sl(260,700,.2,1.5),.2);add(fx,ZAM,boom(110,.35),.95);add(fx,ZAM+.02,bp(noise(.12),400,3000)*np.exp(-T(.12)*30),.3)
for i in range(4):add(fx,C[11]+.05+i*.2,bp(noise(.1),300,1600)*np.exp(-T(.1)*30),.3)
add(fx,C[11]+.2,bp(noise(1.6),700,6000)*np.minimum(1,T(1.6)/.1)*np.exp(-T(1.6)*1.0),.18);add(fx,C[11]+.2,sl(300,1300,.45,1),.12)
for i,m in enumerate((72,76,79,84,88)):add(mu,C[11]+.1+i*.08,bell(hz(m),1.0),.10)
add(fx,C[12]+.05,sl(200,620,GRA-C[12],.4),.13);add(fx,GRA,boom(210,.2),.6);add(fx,GRA+.02,bell(740,.4),.18)
q=C[13]+.1
while q<CR:add(fx,q,bp(sl(240+60*rg.random(),330,.28,2),150,1800),.10);q+=.47
add(fx,CR,bp(noise(.35),500,7000)*np.exp(-T(.35)*22),.9);add(fx,CR,boom(120,.4),.9);add(fx,CR+.1,sl(1000,260,END-CR-.15,.2),.13)
for i in range(5):add(fx,CR+.15+i*.15,boom(90,.16),.4)
music(150,[(0,SPL)],[0,3,7,3,8,7,3,2],[45,45],.8)
music(126,[(C[4],C[8])],[0,4,7,9,12,9,7,4],[48,53,55,48],.8)
music(126,[(C[11],C[12])],[0,4,7,9,12,9,7,4],[48,53],.8)
music(156,[(C[12]+.2,CR)],[0,3,7,3,8,7,3,2],[45,44,45,43],.9)
fx*=.72;mu*=.9
finish()
