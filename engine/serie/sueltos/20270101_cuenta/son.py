exec(open('../base/sfx.py').read())
C,EQ,STP,OT=E['cuts'],E['EQ'],E['STP'],E['OT'];REV,RL,PAG,ESC=[E[k] for k in('REV','RL','PAG','ESC')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def caja(t0,v=.1):
    add(fx,t0,bp(noise(.05),1500,6000)*np.exp(-T(.05)*70),.3);add(fx,t0+.07,bell(2093,.9),v);add(fx,t0+.13,bell(2637,.9),v*.8)
def tecla(f=1300):
    t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*70)+bp(noise(.05),1500,6000)*np.exp(-t*120)*.5
caja(.03)
for i in range(7):add(fx,.15+i*.12,bp(noise(.07),1800,7000)*np.exp(-T(.07)*40),.10)
for i in range(4):add(fx,.5+i*.48,boom(190+20*(i%2),.08),.16)
for i in range(4):add(mu,1.0+i*.17,np.sin(2*np.pi*(1900+120*(i%2))*T(.13))*np.sin(np.pi*T(.13)/.13),.035)
for i in range(9):add(fx,C[1]+.15+i*.19,bp(noise(.11),2500,8000)*np.sin(np.pi*T(.11)/.11),.10)
add(fx,C[1]+1.5,sl(260,420,.3,1),.07)
for a,n in zip(STP,(1,3,3,3,2)):
    for i in range(n):add(fx,a+.12+i*.09,tecla(1100+130*(i%4)),.22)
for i,e in enumerate(EQ):
    for j in(0,4,7):add(fx,e+j*.012,bell(hz(74+i*2+j),.6),.09)
t=T(.42);add(mu,REV-.42,bp(noise(.42),150,900)*(t/t[-1])*(.6+.4*np.sin(2*np.pi*22*t)),.3)
add(fx,REV,boom(80,.5),.55);mel(REV,(72,76,79,84,88),.05,.12)
add(fx,RL-.1,sl(300,1200,.25,2),.13);add(fx,RL+.1,boom(65,.7),.7);wah(RL+.25,(262,247),.06)
for i,e in enumerate(OT):
    for j in range(3):add(fx,e-.36+j*.09,tecla(1200+100*j),.2)
    for j in(0,4,7):add(fx,e+j*.012,bell(hz(76+j),.7),.11)
    add(fx,e+.02,boom(95,.35),.5)
    for j in range(5):add(fx,e+.05+j*.045,bell(2300+190*(j%3),.16),.045)
wah(C[7]-.35,(294,262),.06);caja(C[7]+.15,.09);add(fx,PAG-.05,bp(np.sin(2*np.pi*np.cumsum(300+500*T(.35))/SR)+.4*noise(.35),300,2500)*np.sin(np.pi*T(.35)/.35),.14)
for i in range(16):add(fx,PAG+.1+i*.09,bp(noise(.05),1200,4000)*np.sin(np.pi*T(.05)/.05),.10)
music(120,[(.5,C[1]),(C[2],REV-.4)],[0,4,7,4,9,7,4,2],[48,45,53,55],.6)
music(100,[(C[1]+.1,C[2])],[0,3,0,5,0,3,0,7],[45,44],.5)
music(132,[(RL+.3,C[7])],[0,4,7,9,12,9,7,4],[48,50,52,53],.6)
music(120,[(C[7]+.1,END)],[0,4,7,9,12,9,7,4],[48,53,55,53],.6)
finish()
