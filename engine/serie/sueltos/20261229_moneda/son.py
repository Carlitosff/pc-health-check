exec(open('../base/sfx.py').read())
C,GO,SA,CR,AL=[E[k] for k in('cuts','GOLPE','SALE','CRAC','ALUD')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def plato(f=1900,v=1):
    t=T(.35);return v*(np.sin(2*np.pi*f*t)+.7*np.sin(2*np.pi*f*1.53*t)+.4*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*16)+bp(noise(.35),3000,11000)*np.exp(-t*45)*.6
def crash():
    b=np.zeros(int(1.3*SR))
    for i in range(22):add(b,rg.random()**1.7*.75,plato(1300+rg.random()*2600),.25)
    return b
mel(.03,(76,79,83,88),.07,.09)
k=0;q=.04
while q<TL['a'][1]-.6:add(fx,q,bell(2093+260*(k%2),.5),.07);k+=1;q+=.8
add(fx,CR-.3,sl(1500,500,.42,1),.05);add(fx,CR+.12,crash()[:int(.7*SR)],.30);wah(C[1]+.3,(262,247,233),.025)
for i in range(6):add(fx,C[2]+.12+i*.12,whoosh(.16),.10)
add(fx,C[2]+1.28,boom(130,.22),.5);add(fx,C[2]+1.3,boing(.5,300),.10)
t=T(C[4]-C[3]);add(mu,C[3],(np.sin(2*np.pi*(330*t+9*np.sin(2*np.pi*5.5*t)))+.6*np.sin(2*np.pi*(415*t+9*np.sin(2*np.pi*5.2*t))))*np.minimum(1,t/.15)*np.minimum(1,(t[-1]-t)/.15),.07)
for i in range(7):add(fx,C[3]+.1+i*.22,bell(1100+rg.random()*1500,.7),.04)
n=int((C[5]-C[4]-.2)/.16)
for i in range(n):add(fx,C[4]+.1+i*.16,bell([1500,1180][i%2],.06),.04)
t=T(.6);add(fx,GO-.55,bp(noise(.6),200,1200)*(t/t[-1])**2,.25);add(fx,GO,boom(75,.6),.85)
add(fx,C[6]+.15,sl(500,1100,.3,2),.09);add(fx,C[6]+.95,sl(1100,650,.25,2),.09)
add(mu,SA-.45,bp(noise(.45),2500,9000)*(T(.45)/.45)**2,.10);mel(SA,(76,79,84,88,91,96),.05,.14);add(fx,SA,boom(110,.3),.4)
for i in range(8):add(fx,C[7]+.1+i*.25,sl(900+90*(i%3),420,.24,2),.07)
def agua(d):
    t=T(d);return bp(noise(d),500,3500)*(.5+.5*np.abs(np.sin(2*np.pi*3*t)))
add(fx,C[8],agua(AL-C[8]),.045);wah(C[8]+.1,(330,311,294,247),.09)
add(fx,C[8]+1.35,splash(.7),.25)
add(fx,AL-.7,sl(1700,350,.7,.6),.10);add(fx,AL-.05,crash(),.28);add(fx,AL,boom(65,.6),.7);add(fx,AL+.05,splash(1.0),.3);add(fx,min(AL+.75,END-.4),plato(2400),.14)
music(126,[(0,C[3]-.1),(C[5]+.6,SA-.4),(SA+.2,C[8]-.05),(C[8]+.6,END)],[0,4,7,4,9,7,4,2],[48,45,53,55],.72)
finish()
