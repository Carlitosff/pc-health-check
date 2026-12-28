exec(open('../base/sfx.py').read())
C,EQ,STP,REV,HOR,SUB=[E[k] for k in('cuts','EQ','STP','REV','HOR','SUB')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
mel(.03,(60,64,67,72),.1,.09)
for i in range(3):add(fx,.35+i*.55,bell(hz(88),.25),.05)
add(fx,TL['b'][0]+1.15,sl(300,1100,.25,2),.13);add(fx,TL['b'][0]+1.4,bell(1568,.8),.12)
def tecla(f=1300):
    t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*70)+bp(noise(.05),1500,6000)*np.exp(-t*120)*.5
for a,n in zip(STP,(4,2,3,3,3)):
    for i in range(n):add(fx,a+.12+i*.11,tecla(1100+130*(i%4)),.22)
for i,e in enumerate(EQ):
    for j in(0,4,7):add(fx,e+j*.012,bell(hz(76+i*2+j),.6),.09)
add(fx,C[3]+.75,sl(250,800,.2,2),.14)
t=T(.42);add(mu,REV-.42,bp(noise(.42),150,900)*(t/t[-1])*(.6+.4*np.sin(2*np.pi*22*t)),.3)
add(fx,REV,boom(80,.6),.75);mel(REV,(72,76,79,84,88,91),.05,.13)
add(fx,C[6]+.1,bell(hz(79),.8),.12);add(fx,HOR,bell(hz(86),.8),.13);add(fx,HOR,boom(90,.3),.55);wah(HOR+.25,(330,311,294,247),.08)
for i in range(12):add(fx,C[7]+.25+i*.055,boom(200+i*14,.1),.35);add(fx,C[7]+.25+i*.055,bell(hz(72+i),.3),.05)
add(fx,SUB-.55,sl(1200,500,.5,2),.09);add(fx,SUB,boom(150,.25),.6);mel(SUB,(72,76,79,84,88,91),.06,.13)
t=T(.8);add(fx,SUB+.05,bp(noise(.8),1500,7000)*np.exp(-t*3.5),.12)
wah(SUB+.55,(300,280,262,220),.06)
mel(C[9]+.3,(79,76,72),.12,.08);add(fx,C[9]+.75,sl(600,900,.18,2),.09);add(fx,C[9]+1.2,sl(600,950,.18,2),.09)
music(108,[(0,C[1]),(C[2],REV-.4),(C[6],HOR-.05),(C[7]+.4,END)],[0,4,7,4,9,7,4,7],[48,53,50,43],.75)
finish()
