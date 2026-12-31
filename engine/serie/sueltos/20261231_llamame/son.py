exec(open('../base/sfx.py').read())
C,EQ,STP,REV,RNG,SAC=[E[k] for k in('cuts','EQ','STP','REV','RNG','SAC')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def ring(d=.55,v=1):
    t=T(d);return (np.sin(2*np.pi*1180*t)+np.sin(2*np.pi*1480*t)+.4*np.sin(2*np.pi*2950*t))*(.5+.5*np.sign(np.sin(2*np.pi*21*t)))*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.08)*v
def bip(t0,v=.05):t=T(.09);add(fx,t0,np.sin(2*np.pi*1950*t)*np.minimum(1,t/.004)*np.minimum(1,(.09-t)/.01),v)
add(fx,.02,ring(.45),.05);mel(.1,(76,79,84,88),.09,.08)
for q in(1.0,2.1):bip(q)
mel(TL['b'][0]+1.2,(76,79,83,88),.06,.10);add(fx,TL['b'][0]+1.2,sl(300,1100,.25,2),.12);wah(C[1]+.35,(262,247),.05)
def tecla(f=1300):
    t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*70)+bp(noise(.05),1500,6000)*np.exp(-t*120)*.5
for a,n in zip(STP,(1,5,2,2,2)):
    for i in range(n):add(fx,a+.12+i*.09,tecla(1100+130*(i%4)),.22)
add(fx,TL['c'][0]+.25,sl(500,1000,.12,2),.10)
for i,e in enumerate(EQ):
    for j in(0,4,7):add(fx,e+j*.012,bell(hz(76+i*2+j),.6),.09)
t=T(.42);add(mu,REV-.42,bp(noise(.42),150,900)*(t/t[-1])*(.6+.4*np.sin(2*np.pi*22*t)),.3)
add(fx,REV,boom(80,.6),.75);add(fx,REV+.02,bp(noise(.08),800,7000)*np.exp(-T(.08)*50),.35);mel(REV,(72,76,79,84,88,91),.05,.13);add(fx,REV+.35,ring(.5),.04);add(fx,REV+1.25,ring(.5),.04)
mel(C[6]+.1,(79,83,86),.09,.08);add(fx,C[6]+.95,bell(1568,.7),.07)
for i in range(4):bip(C[7]+.12+i*.13,.045)
for i in range(3):
    q=RNG+i*.72
    if q<SAC:add(fx,q,ring(min(.55,SAC-q)),.085)
for i in range(10):add(fx,RNG+.1+i*.09,boom(170+15*(i%4),.09),.18)
add(fx,SAC,boom(110,.3),.5);add(fx,SAC-.02,sl(300,1300,.25,2),.16);mel(SAC+.05,(79,84,88,91),.05,.11);add(fx,SAC+.25,ring(.5),.05)
add(fx,C[9]+.1,bp(noise(.08),500,3000)*np.exp(-T(.08)*40),.3)
for q in(C[9]+.8,C[9]+1.9):bip(q)
music(112,[(.6,C[1])],[0,4,7,4,9,7,4,2],[48,53],.55)
music(104,[(C[1]+.1,C[2])],[0,None or 0,3,0,5,0,3,0],[45,44],.5)
music(120,[(C[2],REV-.4),(C[6],C[7])],[0,4,7,4,9,7,4,2],[48,45,53,55],.65)
music(132,[(REV+.1,C[6]),(C[9],END)],[0,4,7,9,12,9,7,4],[48,53,55,53],.6)
finish()
