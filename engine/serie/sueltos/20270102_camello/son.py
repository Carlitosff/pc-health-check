exec(open('../base/sfx.py').read())
C=E['cuts'];SPL,BLO,CAE,CA2,BE0,BE1,VA0,BAN,HIP=[E[k] for k in('SPL','BLO','CAE','CA2','BE0','BE1','VA0','BAN','HIP')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def squeak(d=.16,f=900):
    t=T(d);return np.sin(2*np.pi*np.cumsum(f+500*np.sin(np.pi*t/d))/SR)*np.sin(np.pi*t/d)
clank=lambda f=900:bell(f,.35)*.6+bp(noise(.35),1500,5000)*np.exp(-T(.35)*60)*.5
for i in range(8):add(fx,.1+i*.28,squeak(.16,850+90*(i%3)),.07)
for i in range(4):add(fx,C[1]+1.3+i*.285,clank(700+90*(i%2)),.22)
t=T(SPL-C[2]);add(fx,C[2],np.sin(2*np.pi*np.cumsum(70+160*(t/t[-1])**2)/SR)*(t/t[-1])*.5,.5)
for i in range(7):add(fx,SPL+i*.06,bp(noise(.16),200,1400)*np.exp(-T(.16)*18),.4)
add(fx,SPL,splash(.7),.3);add(fx,BLO-.35,sl(900,240,.35,1),.09);add(fx,BLO,boom(70,.6),.85);wah(BLO+.25,(262,233),.06)
for i in range(5):add(fx,C[3]+.2+i*.17,bp(noise(.14),60,220)*np.sin(np.pi*T(.14)/.14),.55)
add(fx,CAE,boing(.8,190),.32);add(fx,CAE,boom(90,.3),.4);add(fx,CA2,boing(.8,150),.32);add(fx,CA2+.06,boom(75,.4),.6)
add(fx,CA2+.2,moo(.7,150),.12)
q=BE0+.35;i=0
while q<BE1:
    add(fx,q,bp(np.sin(2*np.pi*np.cumsum(200+240*T(.13)/.13+20*(i%3))/SR)+.25*noise(.13),150,1200)*np.sin(np.pi*T(.13)/.13),.24);q+=.196;i+=1
for i in range(5):add(fx,BE1-.1+i*.17,bp(noise(.06),700,3000)*np.exp(-T(.06)*50),.25)
wah(BE1+.1,(294,262,233),.07)
for m,d in((88,0),(93,.1),(97,.2)):add(mu,VA0+d,bell(hz(m),.8),.06)
add(fx,BAN-.05,bp(noise(.45),150,900)*np.sin(np.pi*T(.45)/.45),.35);add(fx,BAN+.38,boom(85,.4),.6);add(fx,BAN+.3,splash(.9),.32)
add(fx,HIP,sl(300,900,.12,1),.2);add(fx,HIP+.08,splash(.6),.35);mel(HIP+.3,(72,76,79,84),.06,.09)
mel(.02,(74,81),.05,.08)
music(112,[(.3,SPL-.5)],[0,1,4,5,7,5,4,1],[50,50,48,50],.55)
music(126,[(SPL+.3,C[4])],[0,1,4,5,7,8,7,4],[50,48,50,53],.55)
music(140,[(C[4]+.1,BE1)],[0,4,7,9,12,9,7,4],[48,53,55,53],.6)
music(116,[(C[5]+.1,END)],[0,4,7,12,11,7,4,2],[48,45,53,55],.6)
finish()
