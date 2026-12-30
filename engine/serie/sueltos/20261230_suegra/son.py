exec(open('../base/sfx.py').read())
C,EQ,STP,REV,DAR,TS=[E[k] for k in('cuts','EQ','STP','REV','DAR','TS')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
for i in range(9):add(fx,.02+i*.07,bp(noise(.06),2500,9000)*np.exp(-T(.06)*50),.16)
mel(.12,(72,76,79,84),.06,.09);wah(1.35,(220,208),.12)
t=T(1.0);add(fx,C[1]+.05,bp(noise(1.0),2500,9000)*np.minimum(1,t/.1)*np.linspace(1,.2,len(t)),.07);add(mu,C[1]+.05,np.sin(2*np.pi*70*t)*(.6+.4*np.sin(2*np.pi*13*t))*np.minimum(1,(1-t)/.1),.18)
mel(TL['b'][0]+1.05,(76,79,83,88),.06,.10);add(fx,TL['b'][0]+1.05,sl(300,1100,.25,2),.12)
def tecla(f=1300):
    t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*70)+bp(noise(.05),1500,6000)*np.exp(-t*120)*.5
for a,n in zip(STP,(3,2,2,3,2)):
    for i in range(n):add(fx,a+.12+i*.11,tecla(1100+130*(i%4)),.22)
for i,e in enumerate(EQ):
    for j in(0,4,7):add(fx,e+j*.012,bell(hz(76+i*2+j),.6),.09)
for i in range(7):add(fx,C[4]+i*.14+.03,bp(noise(.05),1500,6000)*np.exp(-T(.05)*70),.16);add(fx,C[4]+i*.14+.03,bell(1300+i*120,.3),.035)
t=T(.42);add(mu,REV-.42,bp(noise(.42),150,900)*(t/t[-1])*(.6+.4*np.sin(2*np.pi*22*t)),.3)
add(fx,REV,boom(80,.6),.75);mel(REV,(72,76,79,84,88,91),.05,.13)
# caja registradora
add(fx,C[7]+.02,bell(2093,.9),.12);add(fx,C[7]+.08,bell(2637,.9),.10);add(fx,C[7]+.0,bp(noise(.12),1500,7000)*np.exp(-T(.12)*30),.25)
dv=(C[9]-C[8]-.3)/7
for i in range(6):add(fx,C[8]+.05+dv*(i+.45),boing(.22,300+45*i),.09)
add(fx,C[8]+.05+dv*6.1,bell(1760,.7),.08)
add(fx,DAR-.35,whoosh(.4),.12);add(fx,DAR,boing(.6,300),.16);add(fx,DAR+.02,boom(80,.4),.5);wah(TL['i'][1]+.05,(330,311,294,247),.10)
for i in range(1,4):add(fx,C[10]+.5*i,boom(120-10*i,.2),.45);add(fx,C[10]+.5*i,bell(1900+i*200,.25),.04)
add(fx,C[10]+1.55,sl(500,1400,.15,2),.08)
music(104,[(.95,C[1])],[0,None or 0,3,0,5,0,3,0],[45,44],.55)
music(120,[(C[2],REV-.4),(C[8],C[9])],[0,4,7,4,9,7,4,2],[48,45,53,55],.7)
music(132,[(C[10]+.1,END)],[0,4,7,9,12,9,7,4],[48,53,55,53],.65)
finish()
