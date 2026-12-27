import json,re,numpy as np
from scipy.io import wavfile
exec(open('../sueltos/base/sfx.py').read())
C,GOL,ARR,ROM,SNAP=[E[k] for k in('cuts','GOL','ARR','ROM','SNAP')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def mel(t0,ms,st=.08,v=.11):
    for i,m in enumerate(ms):add(mu,t0+i*st,bell(hz(m),1.0),v)
def cruj(t0,v=.10,f=300):add(fx,t0,bp(sl(f*1.3,f,.35,1)+.5*sl(f*2.1,f*1.7,.35,1),150,1800),v)
def ding(t0,m=84,v=.14):add(fx,t0,bell(hz(m),.9),v)
def ola(a,b):
    t=T(b-a);add(fx,a,bp(noise(b-a),180,1100)*(.45+.35*np.sin(2*np.pi*.45*t)),.07)
ola(0,C[5]);add(fx,0,boom(90,.4),.6);cruj(.05);add(fx,.1,sl(600,250,1.2,.3),.12)
for q in np.arange(.1,1.3,.17):add(fx,q,boom(90,.12),.3)
# mirada: campanazo del oeste
add(fx,C[1]+.1,boom(60,.9),.7);t=T(1.8);add(mu,C[1]+.1,(np.sin(2*np.pi*98*t)+.5*np.sin(2*np.pi*147*t))*np.exp(-t*1.2)*np.minimum(1,t/.02),.22);add(fx,C[1]+.35,sl(1300,1900,.12,2),.08)
q=C[2]+.15
while q<C[3]:add(fx,q,boom(150,.07),.22);q+=.085
t=T(1.0);can=np.sin(2*np.pi*np.cumsum(330-150*t+25*np.sin(2*np.pi*5*t))/SR)*np.minimum(1,t/.1)*np.minimum(1,(1-t)/.3);add(fx,C[3]+.25,can,.22);add(fx,C[3]+.03,sl(700,200,.25,1),.14)
for q in(C[3]+.6,C[3]+1.0,C[3]+1.4):add(fx,q,sl(900,500,.08,4),.08)
mel(C[4]+.05,(72,76,79,84,88));add(fx,C[4],bp(noise(1.1),700,6000)*np.exp(-T(1.1)*1.5),.13)
for q in np.arange(C[5]+.05,C[6],.39):add(fx,q,boom(120,.1),.3)
add(fx,C[6]+.35,sl(250,1500,1.4,.3),.11);ding(C[6]+1.75,91,.10)
cruj(C[7]+.3,.07,420);cruj(C[7]+.9,.07,380)
for i,f in enumerate((311,294,277)):
    t=T(.25);add(mu,C[7]+.75+i*.2,np.tanh(2*np.sin(2*np.pi*f*t))*np.exp(-t*4)*np.minimum(1,t/.02),.08)
add(fx,GOL-.25,whoosh(.25),.2);add(fx,GOL,boom(150,.3),.95);add(fx,GOL,bell(520,.5),.25);add(fx,GOL+.02,bp(noise(.6),2500,9000)*(rg.random(int(.6*SR))>.5)*np.exp(-T(.6)*5),.35)
t=T(.9);add(fx,GOL+.05,np.sin(2*np.pi*np.cumsum(260+130*np.sin(2*np.pi*13*t))/SR)*np.exp(-t*4),.18)
ding(C[9]+.1,88);ding(C[9]+.28,84)
add(fx,ARR,boom(60,.7),.9);d=ROM-ARR;t=T(d);add(fx,ARR,np.tanh(1.5*np.sin(2*np.pi*np.cumsum(90+420*(t/d)**1.4)/SR))*np.minimum(1,t/.1),.09);add(fx,ARR,bp(noise(d),300,2600)*(.3+.7*t/d),.20)
for i,k in enumerate((.16,.62,1.06)):ding(TL['i'][0]+k,84+i*3,.17);add(fx,TL['i'][0]+k-.12,whoosh(.28),.16)
add(fx,ROM,boom(48,1.1),1.0);add(fx,ROM,bp(noise(1.2),200,5000)*np.exp(-T(1.2)*3),.9)
for i in range(9):add(fx,ROM+.3+rg.random()*.8,boom(180+rg.random()*160,.09),.25)
add(fx,ROM+.45,sl(1400,500,.5,.6),.10)
t=T(1.0);add(fx,C[12]+.02,np.sin(2*np.pi*np.cumsum(140+60*np.sin(2*np.pi*9*t)*np.exp(-t*2))/SR)*np.exp(-t*2.5),.35);add(fx,C[12]+.02,bell(330,1.0),.2);cruj(C[12]+.5,.10)
t=T(.8);add(fx,C[13]+.25,np.sin(2*np.pi*np.cumsum(300+110*np.sin(2*np.pi*11*t))/SR)*np.exp(-t*3.5),.15);add(fx,C[13]+.6,sl(500,1300,.16,2),.13)
def viento(a,b,v):
    t=T(b-a);add(fx,a,bp(noise(b-a),250,1100)*(.55+.45*np.sin(2*np.pi*.6*t))*np.minimum(1,t/.1)*np.minimum(1,(b-a-t)/.1),v)
viento(C[12],C[13],.2);viento(C[14],END,.2)
for q in np.arange(C[14]+.2,SNAP-.2,.75):cruj(q,.09,260)
add(fx,C[14]+.6,sl(700,1100,.1,3),.09);t=T(SNAP-C[15]);add(mu,C[15],(np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*58*t))*np.minimum(1,t/.4),.28)
add(fx,SNAP,bp(noise(.3),500,7500)*np.exp(-T(.3)*22),1.0);add(fx,SNAP,boom(110,.4),.9);add(fx,SNAP+.03,sl(1300,350,END-SNAP-.05,.2),.18)
music(150,[(0,C[1])],[0,3,7,3,8,7,3,2],[45,44],.85)
music(126,[(C[4],C[7]+.6)],[0,4,7,9,12,9,7,4],[48,53,55,48],.8)
music(118,[(C[8],C[9]+1.2)],[0,7,4,7,12,7,4,7],[50,55],.75)
music(168,[(ARR,ROM)],[0,3,7,3,8,7,3,2],[45,47,48,50],.9)
music(140,[(C[14],C[15])],[0,3,7,3,8,7,3,2],[45,44],.8)
fx*=.6;mu*=.75
finish()
