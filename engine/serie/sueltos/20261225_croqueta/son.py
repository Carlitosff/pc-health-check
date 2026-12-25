import numpy as np
exec(open('../base/sfx.py').read())
C,TAL,REC,FA,FD,GB,BU,CA,PK,VE,COR=[E[k] for k in('cuts','TAL','REC','FA','FD','GB','BU','CA','PK','VE','COR')]
for c in C[1:]:add(fx,c-.18,whoosh(.36),.09)
fx+=bp(rg.standard_normal(N),300,1400)*.012
for i in range(4):add(fx,.15+i*.42,sl(520+60*(i%2),360,.2,4),.09)
for i in range(3):add(fx,TAL-.6+i*.2,boom(170,.07),.16)
add(fx,TAL,boom(110,.25),.6);add(fx,TAL+.02,bell(880,.5),.14)
add(fx,REC,sl(300,1100,.16,3),.14);add(fx,REC+.02,bell(1100,.5),.14)
for F_ in(FA,FD):
    add(fx,F_-.5,sl(1000,260,.48,.8),.13);add(fx,F_,boom(62,.7),1.0);add(fx,F_,bp(noise(.5),300,4000)*np.exp(-T(.5)*8),.25)
    add(fx,F_,sl(400,1200,.3,2),.09);add(fx,F_+.52,bell(1760,.5),.13);add(fx,F_+.52,boom(330,.09),.25)
for i in range(6):add(fx,C[5]+.1+i*.17,sl(700+80*(i%2),500,.12,6),.05)
add(fx,C[6]+.6,sl(260,620,.5,1),.10);add(fx,C[6]+.75,bell(1318,.7),.10)
for g_ in GB:add(fx,g_,boom(100,.3),.75)
add(fx,C[7]+.12,(2*((T(.3)*140)%1)-1)*np.minimum(1,(.3-T(.3))/.05),.09)
add(fx,BU,boom(75,.6),1.0);add(fx,BU,bp(noise(.6),200,3000)*np.exp(-T(.6)*6),.25);add(fx,BU+.02,sl(300,900,.35,2),.12)
# crujido de la pared, silbido de caída e impacto
q=BU+.3
while q<CA-.1:add(fx,q,bp(noise(.05),400,1800)*np.exp(-T(.05)*50),.35);q+=.05+.07*rg.random()
t=T(CA-BU-.45);add(fx,BU+.45,np.sin(2*np.pi*np.cumsum(900-600*(t/t[-1])**2)/SR)*(t/t[-1]),.08)
add(fx,CA,boom(48,1.1),1.3);add(fx,CA,bp(noise(1.0),150,3500)*np.exp(-T(1.0)*5),.4)
for i in range(7):add(fx,CA+.1+i*.08,boom(200-14*i,.1),.16)
for i,m in enumerate((72,76,79,84)):add(mu,PK+.05+i*.07,bell(hz(m),.9),.11)
# ducha del baño
w=bp(rg.standard_normal(N),1800,7000);fx+=w*np.interp(tt,[C[10]-.05,C[10]+.1,COR,COR+.4],[0,.035,.035,.02])
add(fx,VE,sl(400,1500,.18,3),.12);add(fx,VE+.02,boom(150,.2),.4);add(fx,VE+.25,sl(1500,1900,.12,3),.10);add(fx,VE+.42,sl(1500,1900,.12,3),.10)
for i in range(5):add(fx,C[11]+1.85+i*.24,boom(420,.05),.13)
for i in range(9):add(fx,COR+i*.042,bell(2300+90*i,.12),.07)
add(fx,COR,whoosh(.4),.25);add(fx,TOT-.25,bell(1046,.25),.12)
music(142,[(0,FA-.5),(C[5],FD-.45),(C[6],BU-.05),(PK,C[10]),(C[11]+.1,TOT)],[0,7,4,7,9,7,5,4],[48,53,55,48])
finish()
