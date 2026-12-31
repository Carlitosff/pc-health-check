exec(open('../base/sfx.py').read())
C,HIT=E['cuts'],E['HIT'];SAL,SA,JP,MIR,CRO,FIN=[E[k] for k in('SAL','SA','JP','MIR','CRO','FIN')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def fies(t0,v=.05):  # matasuegras + confeti
    t=T(.45);add(fx,t0,np.tanh(3*np.sin(2*np.pi*np.cumsum(330+260*np.minimum(1,t/.15))/SR))*np.minimum(1,t/.02)*np.minimum(1,(.45-t)/.08),v)
    for i in range(8):add(fx,t0+i*.05,bp(noise(.04),2500,9000)*np.exp(-T(.04)*70),.10)
def tic(t0,f=1700):add(fx,t0,bp(noise(.03),1500,6000)*np.exp(-T(.03)*90)+np.sin(2*np.pi*f*T(.03))*np.exp(-T(.03)*120),.22)
fies(.02);mel(.05,(72,76,79,84),.09,.09);add(fx,1.9,boing(.5,300),.10);add(fx,2.4,boom(85,.25),.35)
for i in range(3):add(fx,C[1]+.1+i*.22,boing(.3,230+50*i),.10)
for i in range(3):tic(SAL-.95+i*.32)
add(fx,SAL-.02,bell(784,1.4),.14);add(fx,SAL,whoosh(.5),.12);add(fx,SAL+.55,boom(75,.45),.7);fies(SAL+.15)
mel(C[2]+.05,(79,83,86,91,95),.10,.09)
add(fx,SA-.05,sl(350,800,.16,2),.12);add(fx,SA+.42,boom(170,.12),.3);add(fx,SA+.46,bell(1568,.8),.10);mel(SA+.55,(88,91),.07,.06)
for i in range(4):add(fx,C[4]+.08+i*.16,bp(noise(.09),300,2200)*np.exp(-T(.09)*28),.3)
for i in range(6):
    q=C[4]+.85+i*.33
    if q<JP-.1:tic(q,1500+60*i)
t=T(JP-C[4]);d=JP-C[4];add(mu,C[4],np.sin(2*np.pi*np.cumsum(110+70*t/d)/SR)*(t/d)*.5*(.6+.4*np.sin(2*np.pi*14*t)),.22)
add(fx,JP,bell(784,1.6),.16);add(fx,JP+.05,sl(300,900,.3,1),.10);t=T(.6);add(fx,HIT[0]-.6,np.sin(2*np.pi*np.cumsum(1500-1000*t/.6)/SR)*np.minimum(1,t/.05),.09)
def crash(t0,v=1):
    add(fx,t0,boom(85,.5),.75*v);add(fx,t0,bp(noise(.5),250,3500)*np.exp(-T(.5)*9),.38*v)
    for i in range(6):add(fx,t0+.08+i*.055,bp(noise(.06),700+200*i,4500)*np.exp(-T(.06)*55),.22*v)
for h in HIT[:4]:crash(h)
for i in range(9):add(fx,HIT[1]+.03+i*.03,bell(1500+170*(i%5),.25),.04)      # platos y uvas
add(fx,HIT[2]+.05,splash(.8),.4);add(fx,HIT[2]+.25,bp(np.sin(2*np.pi*np.cumsum(900-300*T(.18)/.18)/SR)*np.sin(np.pi*T(.18)/.18),300,3000),.22) # pato
for i in range(4):add(fx,HIT[2]+.05+i*.15,boom(100,.12),.3)
add(fx,HIT[4],boom(60,.7),.8);t=T(.7);add(fx,HIT[4]+.02,bp(noise(.7),200,2400)*np.exp(-t*6)*(1+.6*np.sin(2*np.pi*24*t)),.5)
add(fx,HIT[4]+.75,bell(1319,.6),.05);add(fx,HIT[4]+1.0,bp(np.sin(2*np.pi*np.cumsum(850-300*T(.2)/.2)/SR)*np.sin(np.pi*T(.2)/.2),300,3000),.16)
wah(MIR+.02,(311,294,277),.07);t=T(CRO-MIR-.3);add(fx,MIR+.35,np.sin(2*np.pi*np.cumsum(1500-800*t/t[-1])/SR)*np.minimum(1,t/.1),.06)
add(fx,CRO+.3,boom(200,.1),.3);add(fx,CRO+.32,bell(1760,.7),.10)
for i in range(3):add(fx,CRO+.75+i*.17,bp(noise(.07),1500,7000)*np.exp(-T(.07)*45),.2)
for i in range(4):tic(FIN-1.25+i*.3)
add(fx,FIN,bell(784,1.2),.16);add(fx,FIN,whoosh(.4),.12);fies(FIN+.05,.05)
music(126,[(.4,C[1]),(C[1]+.1,SAL-.9),(SAL+.1,C[3])],[0,4,7,9,12,9,7,4],[48,53,55,48],.6)
music(96,[(C[3],C[4])],[0,7,4,7],[53,48],.5)
music(150,[(HIT[0]+.05,HIT[4])],[0,3,7,3,8,7,3,7],[45,46,47,48],.65)
music(126,[(CRO+.3,END)],[0,4,7,9,12,9,7,4],[48,53,55,48],.6)
finish()
