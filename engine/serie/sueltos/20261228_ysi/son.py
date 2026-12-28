exec(open('../base/sfx.py').read())
C,IMP=[E[k] for k in('cuts','IMP')];TL=J['tl'];END=J['total']
for c in C[1:]:
    if c!=C[1]:add(fx,c-.18,whoosh(.36),.07)
def viento(a,b,v):
    t=T(b-a);add(fx,a,bp(noise(b-a),250,1300)*(.6+.4*np.sin(2*np.pi*1.1*t))*np.minimum(1,t/.03)*np.minimum(1,(b-a-t)/.08),v)
viento(0,C[2],.42);add(fx,0,sl(1500,520,C[2],.15),.13);add(fx,0,boom(90,.4),.6)
t=T(C[2]);add(mu,0,(np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*58.3*t))*np.minimum(1,t/.2),.18)
add(fx,C[2]+.2,boing(.5,330),.22);add(fx,C[2]+.2,boom(160,.15),.4);wah(C[2]+.6,(294,262),.10)
a0,a1=TL['c'][0]-.05,TL['c'][1]-.25
for i in range(64):
    q=a0+(a1-a0)*i/64+.28;add(fx,q,boom(170+3.2*i,.09),.24);add(fx,q,sl(420+11*i,620+13*i,.06,4),.05)
add(fx,TL['c'][1]-.35,sl(1400,500,.55,.3),.14)
add(fx,IMP,boom(52,.9),1.0);add(fx,IMP,bp(noise(.5),150,2500)*np.exp(-T(.5)*7),.7);add(fx,IMP+.06,boing(1.1,170),.4)
mel(IMP+.12,(72,76,79,84,88,91),.05,.13)
q=C[4]+.9;add(fx,C[4]-.05,sl(500,1300,.4,.5),.09);add(fx,C[4]+.5,sl(1300,600,.45,.5),.09);add(fx,q+.08,bell(1760,.8),.2);add(fx,q+.08,boom(220,.1),.5)
add(fx,C[5]+.08,bp(noise(.35),900,5000)*np.linspace(1,.1,int(.35*SR)),.3);add(fx,C[5]+.45,bell(1050,.6),.13)
add(fx,C[6],bell(1320,.9),.2);add(fx,C[6]+.14,bell(1760,.9),.2);d=C[7]-C[6];t=T(d);add(fx,C[6],np.tanh(1.5*np.sin(2*np.pi*np.cumsum(110+420*(t/d)**1.3)/SR))*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.05),.08);viento(C[6],C[7],.2);add(fx,C[6]+.1,boom(300,.3),.3)
d=C[8]-C[7]+.1;t=T(d);add(fx,C[7],bp(noise(d),500,2400)*(.75+.25*np.sin(2*np.pi*3*t))*np.minimum(1,t/.08)*np.minimum(1,(d-t)/.15),.3)
for q in np.arange(C[7]+.1,C[8],.21):add(fx,q,boom(62,.18),.3)
l=TL['h'][0]+.95;d=C[9]-l+.3;t=T(d);add(fx,l-.3,(bp(noise(d),60,900)*1.6+bp(noise(d),900,3000)*.25)*np.minimum(1,t/.35)*np.minimum(1,(d-t)/.02),.75);add(fx,l,sl(200,900,C[9]-l,.1),.07)
# corte: disco rayado y silencio
t=T(.38);add(fx,C[9]-.03,bp(noise(.38),900,5200)*np.sin(2*np.pi*np.cumsum(9-14*t)/SR)*np.exp(-t*4),.75)
add(fx,C[9]+.6,sl(520,430,.25,2),.10)
for q in(TL['i'][1]-.55,TL['i'][1]-.2):add(fx,q,bell(660,.35),.09)
for q in(C[10]+.42,C[10]+1.0):add(fx,q,boom(240,.07),.45);add(fx,q+.03,np.sign(np.sin(2*np.pi*150*T(.12)))*np.exp(-T(.12)*9),.07)
mel(C[10]+1.4,(79,84,88),.08,.10)
music(132,[(IMP+.15,C[9]-.05)],[0,4,7,12,7,4,7,9],[48,53,55,60],.85)
music(112,[(C[10]+.3,END)],[0,7,4,7,12,7,4,7],[45,50],.7)
fx*=.72;mu*=.8
finish()
