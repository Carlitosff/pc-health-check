exec(open('../base/sfx.py').read())
C,EQ,STP,REV,HOR,ABU=[E[k] for k in('cuts','EQ','STP','REV','HOR','ABU')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
mel(.03,(72,76,79,84,88),.08,.08)
for i in range(4):add(fx,.12+i*.42,boom(75,.16),.3);add(fx,.25+i*.42,boom(65,.13),.2)
add(fx,TL['b'][0]+1.15,sl(300,1100,.25,2),.13);add(fx,TL['b'][0]+1.4,bell(1568,.8),.12)
def tecla(f=1300):
    t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*70)+bp(noise(.05),1500,6000)*np.exp(-t*120)*.5
for a,n in zip(STP,(4,2,3,3,3)):
    for i in range(n):add(fx,a+.12+i*.11,tecla(1100+130*(i%4)),.22)
for i,e in enumerate(EQ):
    for j in(0,4,7):add(fx,e+j*.012,bell(hz(76+i*2+j),.6),.09)
add(fx,C[3]+.55,sl(250,800,.2,2),.14)
t=T(.42);add(mu,REV-.42,bp(noise(.42),150,900)*(t/t[-1])*(.6+.4*np.sin(2*np.pi*22*t)),.3)
add(fx,REV,boom(80,.6),.75);mel(REV,(72,76,79,84,88,91),.05,.13)
add(fx,C[6]+.1,bell(hz(79),.8),.12);add(fx,HOR,bell(hz(86),.8),.13);add(fx,HOR,boom(110,.2),.4)
mel(C[7]+.05,(67,71,74,79,83,86),.09,.10)
def fuego(a,v=.3):
    add(fx,a-.3,sl(500,1500,.3,3),.03);add(fx,a,boom(70,.5),v);t=T(.7);add(fx,a+.05,bp(noise(.7),2500,8000)*(rg.random(len(t))>.985)*np.exp(-t*4)*6,.12)
q=C[7]+.45
while q<END-.6:fuego(q,.28 if q<C[8] else .14);q+=.62
add(fx,ABU-.02,sl(220,900,.28,2),.16);add(fx,ABU+.26,boom(110,.35),.7);wah(ABU+.4,(330,311,294,247),.09)
add(fx,TL['i'][0]+1.05,sl(500,1200,.2,2),.12);add(fx,TL['i'][0]+1.3,bell(1568,.8),.12)
add(fx,C[9]+.5,boom(240,.12),.4)
for i in range(4):add(fx,C[9]+.75+i*.3,bp(noise(.07),900,4000)*np.exp(-T(.07)*45),.22)
mel(C[9]+1.0,(76,79,83,88),.09,.08)
music(116,[(0,C[1]),(C[2],REV-.4),(C[6],ABU-.05),(C[9],END)],[0,7,4,7,12,7,4,7],[45,50,43,48],.75)
finish()
