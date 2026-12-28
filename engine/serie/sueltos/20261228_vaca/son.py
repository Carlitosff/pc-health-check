exec(open('../base/sfx.py').read())
C,BL,BET,INO,LEN,TS=[E[k] for k in('cuts','bl','BET','INO','LEN','TS')];TL=J['tl']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
mel(.03,(76,79,83,88,91),.07,.08);add(fx,C[1]+.3,bell(620,.4),.16)
add(fx,BET,boom(110,.35),.8);add(fx,BET,bp(noise(.08),800,5000)*np.exp(-T(.08)*50),.5)
for i,b in enumerate(BL):add(fx,b,boom(190+30*i,.16),.55);add(fx,b,bell(700+120*i,.3),.10)
add(fx,C[3]+.1,boing(.4,300),.13);add(fx,TL['e'][1]-.05,moo(.45),.22)
mel(C[4],(79,84,88),.05,.10)
wah(C[5]+.12);
for q in np.arange(TL['g'][0]+.35,C[6]-.1,.24):
    t=T(.16);add(fx,q,bp(noise(.16),900,3200)*(np.sin(2*np.pi*34*t)>-.2)*np.sin(np.pi*t/.16),.16)
for i,q in enumerate(TS):add(fx,q,sl(500+45*i,1100+60*i,.12,3),.13);add(fx,q+.26,boom(230+16*i,.09),.4)
add(fx,C[6],boom(120,.3),.6);add(fx,C[7]+.45,bell(1250,.5),.10)
mel(C[8],(79,84,88,91),.05,.10);add(fx,TL['k'][0]+.5,sl(900,350,.25,2),.10)
t=T(.3);add(fx,TL['k'][0]-.02,np.sign(np.sin(2*np.pi*140*t))*np.exp(-t*5),.12)
add(fx,INO,boom(85,.5),.7);mel(INO,(72,76,79,84,88,91),.05,.12)
for i in range(6):
    t=T(.14);add(fx,INO+.1+i*.13,bp(noise(.14),700,3500)*np.sin(np.pi*t/.14),.12)
add(fx,LEN-.2,whoosh(.25),.25);add(fx,LEN,bp(noise(.1),500,3000)*np.exp(-T(.1)*30),.6);add(fx,LEN+.05,sl(400,1500,.22,1),.14);add(fx,LEN+.45,boom(140,.18),.4);add(fx,TL['l'][1]-.05,moo(.6),.26)
add(fx,C[11]+.25,bell(2100,.7),.16);add(fx,C[11]+.95,boom(200,.12),.4)
for q in np.arange(C[11]+1.0,J['total'],.35):add(fx,q,whoosh(.18),.07)
music(124,[(0,C[4]),(C[6],C[8]),(C[9],LEN-.3),(LEN+.4,J['total'])],[0,7,12,7,4,7,12,16],[43,48,43,50],.75)
finish()
