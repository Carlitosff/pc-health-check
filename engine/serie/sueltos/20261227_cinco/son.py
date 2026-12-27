import json,re,numpy as np
from scipy.io import wavfile
exec(open('../base/sfx.py').read())
C,CRI=E['cuts'],E['CRI'];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def ding(t0,v=.13):
    for i,m in enumerate((84,88)):add(fx,t0+i*.09,bell(hz(m),.6),v)
def viento(a,b,v):
    t=T(b-a);add(fx,a,bp(noise(b-a),250,1300)*(.55+.45*np.sin(2*np.pi*.7*t))*np.minimum(1,t/.1)*np.minimum(1,(b-a-t)/.1),v)
def tic(a,b,p,v=.13):
    q=a;i=0
    while q<b-.05:add(fx,q,bp(noise(.03),2000,7000)*np.exp(-T(.03)*150)+np.sin(2*np.pi*(1500 if i%2 else 1150)*T(.03))*np.exp(-T(.03)*140)*.6,v);q+=p;i+=1
def quack(t0,v=.16):
    t=T(.22);w=np.tanh(3*np.sin(2*np.pi*np.cumsum(520-900*t*.6)/SR));add(fx,t0,bp(w,600,3000)*np.minimum(1,t/.02)*np.exp(-t*9),v)
def pio(t0,v=.05):
    for i in range(3):add(fx,t0+i*.09,sl(2600,3600,.06,4),v)
ding(.02,.16);tic(C[0],C[1],.5,.11);add(fx,1.25,sl(400,800,.15,2),.08)
# bañera
t=T(C[2]-C[1]);add(fx,C[1],bp(noise(C[2]-C[1]),500,2500)*(.4+.3*np.sin(2*np.pi*3*t)),.05)
for q in(C[1]+.45,C[1]+.68,C[1]+1.5):quack(q)
for i in range(9):add(fx,C[1]+.15+i*.2,sl(500+70*(i%4),1100,.06,5),.05)
viento(C[2],C[3],.20);tic(C[2],C[3],.12,.09);ding(C[2]+.13)
for q in np.arange(C[2]+.4,C[3]-.1,.09):add(fx,q,bp(noise(.02),1800,6000)*np.exp(-T(.02)*200),.12)
q=C[3]
while q<C[4]-.05:add(fx,q,whoosh(.2),.06);add(fx,q+.02,sl(500,720,.08,4),.05);q+=.38
viento(C[4],C[5],.24);tic(C[4],C[5],.09,.08);ding(C[4]+.13);pio(C[4]+.7)
for i in range(5):add(fx,C[4]+.05+i*.11,boom(210,.08),.16)
add(fx,C[5],bp(noise(.1),300,1500)*np.exp(-T(.1)*30),.4);t=T(C[6]-C[5]);add(fx,C[5],np.sin(2*np.pi*110*t)*.5,.05)
q=C[5]+.1
while q<C[6]-.1:add(fx,q,bp(noise(.09),500,3000)*np.exp(-T(.09)*30),.22);q+=.242
for i,m in enumerate((72,76,79,84,88,91)):add(mu,C[6]+i*.07,bell(hz(m),1.2),.12)
for q in(C[6]+.5,C[7]+.6,C[8]+.9,C[9]+.2):pio(q)
for i in range(5):add(fx,C[7]+.05+i*.15,boom(130,.12),.3)
t=T(.9);add(fx,CRI-.03,np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*17*t)>0)*(np.sin(2*np.pi*2.2*t)>-.2)*np.minimum(1,(.9-t)/.1),.035)
for i in range(5):add(fx,C[9]+1.05+i*.26,boom(130,.12),.3)
viento(C[10],END,.2);ding(C[10]+.4,.16);add(fx,C[10]+.65,sl(900,300,.4,1.5),.13);tic(C[10]+.9,END,.5,.11)
music(112,[(0,C[2]),(C[3],C[4]),(C[5],C[6]),(C[7],C[8]+1.4),(C[9]+.95,C[10])],[0,4,7,9,12,9,7,4],[48,45,41,43],.8)
music(96,[(C[2],C[3]),(C[4],C[5])],[0,3,7,3,8,7,3,2],[45,44],.75)
finish()
