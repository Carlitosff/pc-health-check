exec(open('../base/sfx.py').read())
C=E['cuts'];SAC,BUP,VUE,SAL=[E[k] for k in('SAC','BUP','VUE','SAL')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
add(fx,.0,sl(170,760,C[1]-.15,.3),.10)
for i in range(11):add(fx,.06+i*C[1]/12,bp(noise(.05),1500,6500)*np.exp(-T(.05)*55),.16);add(mu,.06+i*C[1]/12,bell(hz(72+i*1.0),.3),.05)
add(fx,.02,boing(.5,300),.10)
for i in range(4):add(fx,.55+i*.2+.55,bell(1500+220*i,.25),.05);add(fx,.55+i*.2+.57,bp(noise(.1),900,5000)*np.exp(-T(.1)*30),.14)
d=.55
for i in range(int((C[2]-C[1])/.6)+1):
    q=C[1]+.05+i*.6
    if q<C[2]-.45:t=T(.5);add(fx,q,bp(noise(.5),1800,7000)*np.sin(np.pi*t/.5)**2,.15)
for i in range(3):add(fx,C[2]+.05+i*.27,bp(noise(.07),800,3500)*np.exp(-T(.07)*45),.25);add(fx,C[2]+.07+i*.27,bell(1200+200*i,.3),.05)
wah(C[2]+1.3,(294,277),.045)
t=T(C[4]-C[3]-.1);w=np.tanh(2*np.sin(2*np.pi*np.cumsum(70+15*np.sin(t*9))/SR))*np.minimum(1,t/.1);add(fx,C[3],bp(w,60,600),.10)
add(fx,SAL-.62,horn(.3),.09);add(fx,SAL-.42,boing(.8,230),.15);add(fx,SAL+.42,boom(85,.35),.5)
for i in range(3):add(fx,VUE-.5+i*.17,whoosh(.16),.16)
q=VUE
while q<C[5]-.15:add(fx,q,boom(70,.2),.28);add(fx,q,whoosh(.2),.11);q+=.571/2*2
add(fx,VUE,sl(260,1100,.7,1),.12);mel(VUE+.1,(72,76,79,84,88,91),.07,.10)
t=T(.35);add(mu,C[5]-.02,bp(np.sign(np.sin(2*np.pi*np.cumsum(700-500*t/.35)/SR))*.5+noise(.35)*.6,500,4000)*np.exp(-t*6),.22)
wah(C[5]+.35,(311,294,277),.06);add(fx,TL['f'][0]+1.2,boom(160,.12),.3);add(fx,TL['f'][0]+1.22,bell(1568,.7),.08)
for i in range(4):add(fx,C[6]+.1+i*.1,bp(noise(.05),900,3000)*np.exp(-T(.05)*50),.12)
add(fx,SAC,sl(400,1500,.14,3),.18);mel(SAC+.1,(79,84,88),.07,.08)
add(fx,BUP-.05,sl(350,1300,.12,3),.18);add(fx,BUP+.08,sum(np.tanh(2*np.sin(2*np.pi*f*T(.16))) for f in(900,1130))*np.sin(np.pi*T(.16)/.16),.06);add(fx,BUP+.3,sum(np.tanh(2*np.sin(2*np.pi*f*T(.2))) for f in(900,1130))*np.sin(np.pi*T(.2)/.2),.06)
for i in range(3):add(fx,C[7]+.6*i+.05,boing(.35,330+50*i),.09)
music(124,[(.05,C[1])],[0,3,7,3,8,7,3,7],[45,47],.5)
music(124,[(C[1]+.05,C[5]-.1)],[0,4,7,9,12,9,7,4],[48,53,55,48],.6)
music(108,[(SAC+.1,END)],[0,4,7,4,9,7,4,2],[48,53,55,48],.55)
finish()
