exec(open('../base/sfx.py').read())
C=E['cuts'];CLO,TIE,LLE,REVE,F0=[E[k] for k in('CLO','TIE','LLE','REVE','F0')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def arrastre(t0,t1,v,f=(90,600)):
    d=t1-t0;t=T(d);add(fx,t0,bp(noise(d),*f)*(.6+.4*np.sin(2*np.pi*9*t))*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.1),v)
def pasos(t0,t1,paso,v):
    q=t0;i=0
    while q<t1:add(fx,q,boom(120+25*(i%3),.09),v);q+=paso;i+=1
def gente(t0,d,v,f=(400,1800)):
    t=T(d);x=sum(np.sin(2*np.pi*np.cumsum(q*(1+.05*np.sin(t*5+q)))/SR) for q in(310,370,415,495,560,640))/6+.8*noise(d)
    add(fx,t0,bp(x,*f)*np.sin(np.pi*t/d)**.6,v)
arrastre(0,C[1],.11);pasos(.05,C[1],.33,.2);add(fx,.02,boom(70,.5),.5)
add(fx,CLO-.4,sl(500,1100,.35,1),.1);add(fx,CLO,bell(520,.5),.13);add(fx,CLO,boom(130,.2),.25)
for i in range(13):add(fx,C[2]+.1+i*.13,bp(noise(.09),900,3200)*np.sin(np.pi*T(.09)/.09),.10)
add(fx,TIE-.4,sl(1100,350,.38,1),.1);add(fx,TIE,boom(140,.2),.6);add(fx,TIE,bp(noise(.3),1500,7000)*np.exp(-T(.3)*14),.3)
for i in range(3):add(mu,TIE+.2+i*.16,bell(hz(84+(i%2)*3),.3),.05)
arrastre(C[3],C[4],.12);pasos(C[3],C[4],.22,.24);add(fx,C[3]+.25,horn(.3),.10);add(fx,C[3]+.65,horn(.45),.10)
arrastre(C[4],C[5],.18,(90,900));pasos(C[4],C[5],.12,.24);h=C[4]+(C[5]-C[4])*.3+.02;add(fx,h,boom(70,.5),.7);add(fx,h,bp(noise(.4),1200,6000)*np.exp(-T(.4)*10),.28);add(fx,C[4]+.1,skid(.8),.05)
add(fx,LLE-.35,whoosh(.45),.25);add(fx,LLE,boom(48,1.0),.95);add(fx,LLE,splash(1.0),.22);gente(LLE+.35,max(.6,REVE-LLE-.35),.13);mel(LLE+.25,(72,76,79,84),.06,.09)
wah(REVE+.1,(311,294,277,262),.08)
for i in range(4):add(fx,TL['f'][1]+.15+i*.2,bp(noise(.5),300,1500)*np.sin(np.pi*T(.5)/.5),.03)
add(fx,C[6]+.1,boom(90,.3),.4);pasos(C[6]+.3,F0-.1,.25,.13);arrastre(C[6]+.3,F0-.1,.10)
for i in range(13):add(fx,F0-.2+i*.036,bell(hz(72+i*1.0),.3),.022)
add(fx,F0,boom(80,.4),.2)
mel(C[7]+.3,(79,84,88),.07,.1);gente(C[7]+.2,END-C[7]-.3,.05)
music(124,[(.3,C[1])],[0,4,7,4,9,7,4,2],[48,45,53,55],.6)
music(88,[(C[2]+.1,TIE-.1)],[0,1,0,4,0,1,5,4],[41,41,40,41],.55)
music(136,[(C[3],C[4])],[0,4,7,9,12,9,7,4],[48,50,52,53],.6)
music(160,[(C[4],LLE-.1)],[0,1,4,5,7,8,7,4],[50,51,53,55],.65)
music(124,[(C[6]+.1,END)],[0,4,7,9,12,9,7,4],[48,53,55,53],.55)
finish()
