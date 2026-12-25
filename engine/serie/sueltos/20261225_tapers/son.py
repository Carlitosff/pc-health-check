import json,re,numpy as np
from scipy.io import wavfile
src=open('../base/sfx.py').read();exec(src)
C,L3,SOP,BUMP,SQ,TH,HIT,SAL,NEV=[E[k] for k in('cuts','L3','SOP','BUMP','SQ','TH','HIT','SAL','NEV')]
for c in C[1:]:add(fx,c-.18,whoosh(.36),.09)
q=.05
while q<C[1]:add(fx,q,boom(190,.08),.14);q+=.35
# coro de la nevera
for i,m in enumerate((72,76,79,84)):
    t=T(1.35);add(mu,NEV+.05+i*.03,(np.sin(2*np.pi*hz(m)*t+2*np.sin(2*np.pi*5*t)*.15)+.4*np.sin(4*np.pi*hz(m)*t))*np.minimum(1,t/.15)*np.minimum(1,(1.35-t)/.4),.05)
add(fx,NEV+.02,bell(2093,1.2),.06)
for i,l in enumerate(L3):add(fx,l-.42,sl(420,980,.36,2),.09);add(fx,l,boom(150-12*i,.25),.6);add(fx,l+.02,bell(500+140*i,.25),.12)
add(fx,SOP,boom(230,.18),.4);add(fx,SOP+.05,bell(1200,.5),.08)
for i in range(4):add(fx,SOP+.12+i*.16,sl(500+90*(i%2),260,.13,8),.10)
for i in range(4):add(fx,C[4]+.05+i*.22,boom(180,.08),.15)
add(fx,BUMP,boom(120,.35),.8);add(fx,BUMP,bell(330,.5),.22);add(fx,BUMP+.3,sl(420,180,.5,2),.13)
add(fx,SQ,sl(900,180,.45,1),.15)
for i in range(6):add(fx,SQ+.5+i*.11,skid(.09),.05)
for i,m in enumerate((72,76,79,84)):add(mu,SAL+i*.07,bell(hz(m),.9),.10)
add(fx,SAL+.02,sl(300,900,.3,2),.10)
add(fx,TH,whoosh(.6),.3);add(fx,TH+.05,sl(500,1300,.5,.6),.10)
add(fx,HIT,boom(70,.8),1.0);add(fx,HIT,bell(700,.2),.2)
for i in range(12):add(fx,HIT+.06+i*.07,boom(150+45*((i*5)%7),.12),.32*(1-i*.05));add(fx,HIT+.1+i*.075,bell(420+130*((i*3)%5),.2),.05)
add(fx,HIT+.62,boom(260,.16),.55);add(fx,HIT+.62,bell(880,.7),.16)
for i,m in enumerate((67,66,65,64)):  # trombón triste
    t=T(.3 if i<3 else .8);w=(2*((hz(m-12)*t+ (0.012*np.sin(2*np.pi*6*t) if i==3 else 0))%1)-1);add(mu,C[9]+.05+i*.3,bp(w,150,1500)*np.minimum(1,t/.03)*np.minimum(1,(t[-1]-t)/.08),.13)
add(fx,C[10]+.02,boom(240,.15),.45);add(fx,C[10]+.2,sl(400,1200,.2,2),.13)
music(150,[(0,C[1]),(L3[0]-.6,BUMP),(SQ+.3,C[7]),(TH,HIT)],[0,4,7,4,9,7,4,2],[48,45,53,55])
finish()
