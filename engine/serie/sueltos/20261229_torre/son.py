exec(open('../base/sfx.py').read())
C,MOS,ACH,CASI=[E[k] for k in('cuts','MOS','ACH','CASI')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
SC=[60,62,64,67,69,72,74,76,79,81,84,86,88,91]
q=.03;i=0
while q<C[2]-.1:
    add(fx,q,boing(.16,260+30*(i%12)),.045);add(fx,q,bell(hz(SC[i%14]+(12 if q>C[1] else 0)),.4),.03);q+=.21 if q<C[1] else .11;i+=1
t=T(C[3]-C[2]);add(fx,C[2],bp(noise(C[3]-C[2]),500,3000)*np.minimum(1,t/.5)*np.minimum(1,(t[-1]-t)/.2),.05);add(mu,C[2],sl(300,1300,C[3]-C[2],.2),.07)
for q in(.5,.75,1.2,1.4):add(fx,C[2]+q,sl(2300,3100,.09,2),.07)
add(fx,C[3],boom(70,.7),.6);mel(C[3]+.05,(60,64,67,72,76,79,84,88),.11,.13)
t=T(1.5);add(fx,C[4]+.1,bp(noise(1.5),120,900)*np.sin(np.pi*t/1.5)**2,.12);mel(C[4]+.15,(84,88,91),.12,.08)
wah(C[5]+.05,(330,311,294,262),.10)
for i in range(34):add(fx,CASI+i*1.1/34,bell(hz(60+i),.25),.035)
mel(TL['f'][1]-.25,(84,88,91,96),.05,.11)
def zumb(d,v):
    t=T(d);return np.tanh(2*np.sin(2*np.pi*np.cumsum(190+25*np.sin(2*np.pi*4*t))/SR))*v*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.08)
add(fx,C[6],zumb(MOS-C[6],1),.07);add(fx,MOS,boing(.35,600),.12);wah(MOS+.1,(277,262),.09)
q=MOS+.35
while q<ACH-.1:add(fx,q,zumb(.12,1),.045);q+=.38
d=ACH-C[7]-.6;t=T(d);add(mu,C[7]+.6,np.sin(2*np.pi*np.cumsum(160+240*(t/d)**2)/SR)*(t/d)*(.6+.4*np.sin(2*np.pi*14*t)),.16)
for a in(ACH-1.0,ACH-.5):
    t=T(.35);add(fx,a,bp(noise(.35),700,3000)*np.sin(np.pi*t/.35)*(1+.5*t),.14)
t=T(.5);add(fx,ACH,bp(noise(.5),400,8000)*np.exp(-t*9),.55);add(fx,ACH,boom(85,.6),.95);add(fx,ACH+.08,sl(900,2200,.5,1),.10)
for i in range(6):add(fx,ACH+.05+i*.07,boing(.25,300+i*70),.08)
music(132,[(.05,C[4]),(C[4]+.4,C[5]-.05),(C[7],ACH-.6)],[0,4,7,12,9,7,4,7],[48,53,45,55],.75)
finish()
