exec(open('../base/sfx.py').read())
C,PLO,POS,ROD,ULT=[E[k] for k in('cuts','PLO','POS','ROD','ULT')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def plop(a,v=.2,f=420):
    t=T(.13);add(fx,a,np.sin(2*np.pi*np.cumsum(f+900*t/.13)/SR)*np.sin(np.pi*t/.13),v);add(fx,a+.42,boom(150,.14),.4);add(fx,a+.42,bp(noise(.05),700,3000)*np.exp(-T(.05)*80),.12)
for i,p in enumerate(PLO):
    if p>0 and p+.5<C[1]:plop(p,.22,380+i*40)
mel(C[1]+.1,(72,76,79,84),.08,.10)
q=C[2]+.15;i=0
while q<C[3]-.3:
    add(fx,q,boom(190+rg.random()*90,.1),.28);add(fx,q,bell(hz(60+i),.25),.04);q+=.085;i+=1
add(fx,C[3]-.32,bell(hz(91),1.0),.13);t=T(C[3]-C[2])
for k in range(8):
    a=C[2]+.1+k*.3
    if a<C[3]-.1:add(fx,a,np.sin(2*np.pi*4200*T(.06))*np.sin(np.pi*T(.06)/.06),.018)
add(fx,POS-.45,sl(400,900,.3,2),.10);add(fx,POS,boom(150,.18),.6);mel(POS+.05,(76,79,83),.08,.09);add(fx,POS+.8,sl(500,900,.18,3),.08)
t=T(1.1);add(fx,ROD,bp(noise(1.1),80,500)*(.6+.4*np.sin(2*np.pi*(6+9*t)*t))*np.minimum(1,t/.1)*np.minimum(1,(1.1-t)/.2),.35);add(fx,ROD+.05,boing(.4),.05)
q=C[5]+.1
while q<C[6]-.1:add(fx,q,boom(95,.1),.25);add(fx,q+.13,np.sin(2*np.pi*1900*T(.07))*np.exp(-T(.07)*40),.03);q+=.262
q=C[6]+.15
while q<C[7]-.3:add(fx,q,boom(170,.12),.4);add(fx,q+.11,bp(noise(.07),900,4500)*np.exp(-T(.07)*45),.2);q+=.24
add(fx,C[6]+.9,bell(1568,.8),.10);add(fx,C[6]+1.0,bell(2093,.8),.08)
def mosca(a,b,v):
    t=T(b-a);f=205+25*np.sin(2*np.pi*1.3*t)+12*np.sin(2*np.pi*4.1*t);w=np.cumsum(f)/SR;add(fx,a,bp(2*(w%1)-1,180,2400)*(.5+.5*np.sin(2*np.pi*.8*t)),v)
mosca(C[6],END-.1,.035)
add(fx,C[7]+.02,boom(80,.4),.6);wah(C[7]+.35,(330,311,294,247),.10);plop(ULT,.24,420)
music(104,[(0,C[2]),(C[3],C[7]-.05),(C[8]+.2,END)],[0,4,7,9,12,9,7,4],[48,45,53,43],.75);music(132,[(C[2],C[3])],[0,7,12,7],[45,48],.7)
finish()
