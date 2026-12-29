exec(open('../base/sfx.py').read())
C,EQ,STP,REV,CAE,ABU=[E[k] for k in('cuts','EQ','STP','REV','CAE','ABU')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def tic(f=1500):return bell(f,.05)
for i in range(7):add(fx,.05+i*.14,bp(noise(.05),700,3500)*np.exp(-T(.05)*70),.22)
t=T(.7);add(fx,.0,np.sin(2*np.pi*np.cumsum(240+60*np.sin(2*np.pi*3*t)+90*t)/SR)*bp(noise(.7),300,2500)*.8*np.exp(-t*2),.12)
add(fx,.9,boom(80,.5),.7);wah(.92,(220,208),.12)
t=T(1.0);add(fx,C[1]+.05,bp(noise(1.0),2500,9000)*np.minimum(1,t/.1)*np.linspace(1,.2,len(t)),.07);add(mu,C[1]+.05,np.sin(2*np.pi*70*t)*(.6+.4*np.sin(2*np.pi*13*t))*np.minimum(1,(1-t)/.1),.18)
mel(TL['b'][0]+1.05,(76,79,83,88),.06,.10);add(fx,TL['b'][0]+1.05,sl(300,1100,.25,2),.12)
def tecla(f=1300):
    t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*70)+bp(noise(.05),1500,6000)*np.exp(-t*120)*.5
for a,n in zip(STP,(3,2,3,2,3)):
    for i in range(n):add(fx,a+.12+i*.11,tecla(1100+130*(i%4)),.22)
for i,e in enumerate(EQ):
    for j in(0,4,7):add(fx,e+j*.012,bell(hz(76+i*2+j),.6),.09)
for i in range(7):add(fx,C[4]+i*.09+.03,bell(1500+i*140,.5),.06)
t=T(.42);add(mu,REV-.42,bp(noise(.42),150,900)*(t/t[-1])*(.6+.4*np.sin(2*np.pi*22*t)),.3)
add(fx,REV,boom(80,.6),.75);mel(REV,(72,76,79,84,88,91),.05,.13)
def gallo():
    o=[]
    for d,a,b in((.13,620,760),(.12,760,820),(.16,820,980),(.5,1000,560)):
        t=T(d);f=np.linspace(a,b,len(t))*(1+.03*np.sin(2*np.pi*26*t));o.append(np.tanh(2.2*np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*np.minimum(1,t/d))**.5);o.append(np.zeros(int(.02*SR)))
    return np.concatenate(o)
add(fx,C[7]+.05,gallo(),.13)
for i in range(7):
    q=CAE+i*.13+.42
    for f in(2100,3300,4700):add(fx,q,bell(f+i*90,.35),.05)
    add(fx,q,bp(noise(.08),3000,11000)*np.exp(-T(.08)*50),.14)
add(fx,C[8]+.03,boom(70,.5),.7);wah(C[8]+.1,(330,311,294,247),.10)
for i in range(8):add(fx,C[8]+.4+i*.24,boing(.2,420+30*(i%2)),.04)
t=T(.6);add(fx,ABU-.3,np.sin(2*np.pi*np.cumsum(300+80*np.sin(2*np.pi*2.5*t)+120*t)/SR)*bp(noise(.6),300,2500)*np.exp(-t*2),.10)
q=ABU;i=0
while q<END-.35:add(fx,q,bp(noise(.07),4000,12000)*np.exp(-T(.07)*45),[.22,.13,.13,.2][i%4]);q+=.13;i+=1
add(fx,ABU+.8,boom(75,.4),.5);wah(ABU+.8,(196,185),.12)
music(96,[(.95,C[1])],[0,None or 0,3,0,5,0,3,0],[45,44],.55)
music(116,[(C[2],REV-.4),(C[7]+.9,C[8]-.1)],[0,3,7,3,8,7,3,7],[45,50,43,48],.72)
music(132,[(C[9],END)],[0,4,7,9,12,9,7,4],[48,53,55,53],.65)
finish()
