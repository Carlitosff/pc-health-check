exec(open('../base/sfx.py').read())
C,EQ,STP,REV,BUZ=[E[k] for k in('cuts','EQ','STP','REV','BUZ')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def ola(a,b,v=.05):
    t=T(b-a);add(fx,a,bp(noise(b-a),180,1000)*(.5+.4*np.sin(2*np.pi*.35*t)),v)
ola(0,END)
mel(.03,(69,72,76,79,84),.08,.08)
for i in range(6):add(fx,.15+i*.28,bp(noise(.05),1500,7000)*np.exp(-T(.05)*90),.35)
add(fx,1.6,sl(900,1400,.12,3),.08)
add(fx,TL['b'][0]+.95,sl(300,1100,.25,2),.13);add(fx,TL['b'][0]+1.2,bell(1568,.8),.12)
def tecla(f=1300):
    t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*70)+bp(noise(.05),1500,6000)*np.exp(-t*120)*.5
for a,n in zip(STP,(5,2,2,4,2)):
    for i in range(n):add(fx,a+.12+i*.11,tecla(1100+130*(i%4)),.22)
for i,e in enumerate(EQ):
    for j in(0,4,7):add(fx,e+j*.012,bell(hz(76+i*2+j),.6),.09)
t=T(.42);add(mu,REV-.42,bp(noise(.42),150,900)*(t/t[-1])*(.6+.4*np.sin(2*np.pi*22*t)),.3)
add(fx,REV,boom(80,.6),.75);mel(REV,(72,76,79,84,88,91),.05,.13)
mel(C[6]+.1,(76,79,83,88,91,95),.09,.10)
for q in(C[6]+.5,C[6]+1.0,C[6]+1.4):add(fx,q,boom(75,.18),.4);add(fx,q+.14,boom(65,.15),.3)
t=T(.5);add(fx,C[7]+.3,bp(noise(.5),2500,9000)*np.linspace(1,0,len(t))**2*.8,.22)
wah(C[7]+.35,(330,311,294,247),.10);t=T(1.4);add(mu,C[7]+.9,np.sin(2*np.pi*58*t)*np.minimum(1,t/.4)*np.minimum(1,(1.4-t)/.1),.25)
def sirena(d,f=155):
    t=T(d);return sum(np.tanh(2*np.sin(2*np.pi*q*t)) for q in(f,f*1.5,f*2.01))*np.minimum(1,t/.06)*np.minimum(1,(d-t)/.15)*.4
add(fx,BUZ,sirena(.42),.30);add(fx,BUZ+1.5,sirena(.35,185),.12);add(fx,BUZ+.0,boom(60,.6),.6)
for i in range(16):
    t=T(.22);f=520+rg.random()*380;add(fx,TL['i'][0]+.3+rg.random()*1.3,np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(np.pi*t/.22)))/SR)*np.sin(np.pi*t/.22),.05)
add(fx,C[9]+.03,boom(130,.25),.7);add(fx,C[9]+.55,sl(300,900,.15,2),.12);add(fx,C[9]+1.05,sl(900,300,.15,2),.10);add(fx,C[9]+1.6,sl(300,1000,.12,2),.12)
music(112,[(0,C[1]),(C[2],REV-.4),(C[6],C[7]+.3)],[0,7,4,7,12,7,4,7],[45,50,43,48],.75)
music(150,[(BUZ+.4,END)],[0,3,7,3,8,7,3,2],[45,48,50,44],.7)
finish()
