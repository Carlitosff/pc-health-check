exec(open('../base/sfx.py').read())
C,SOL,WAK,ROC,CRO=[E[k] for k in('cuts','SOL','WAK','ROC','CRO')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def mar(a,b,v=.045):
    t=T(b-a);add(fx,a,bp(noise(b-a),180,1000)*(.5+.4*np.sin(2*np.pi*.35*t)),v)
mar(0,END)
def ronq(d=.7,f=95):
    t=T(d);return bp(np.tanh(3*np.sin(2*np.pi*f*t))+.5*noise(d),120,900)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*22*t))
def silb(d=.5):
    return sl(900,500,d,1)*np.sin(np.pi*T(d)/d)
mel(.02,(72,76,79,84),.1,.08)
add(fx,.9,ronq(.6),.10);add(fx,1.55,silb(.45),.04)
add(fx,C[1]+.1,splash(1.4),.16)
t=T(1.5);add(fx,C[1]+.1,np.sin(2*np.pi*np.cumsum(700-160*t+60*np.sin(2*np.pi*7*t))/SR)*np.sin(np.pi*t/1.5),.05)
mel(C[2]+.1,(76,79,83,88,91),.1,.10);add(fx,C[2]+.6,boom(75,.18),.35);add(fx,C[2]+.75,boom(65,.15),.25);add(fx,C[2]+1.2,boom(75,.18),.3);add(fx,C[2]+1.35,boom(65,.15),.22)
add(fx,ROC-.6,sl(300,900,.25,2),.10);mel(ROC,(84,88,91,96),.05,.09)
for i in range(4):add(fx,ROC+.35+i*.3,bp(noise(.05),1500,6000)*np.exp(-T(.05)*90),.2)
add(fx,CRO-.4,sl(300,900,.25,2),.10);add(fx,CRO,bell(1568,.9),.10);mel(CRO+.02,(79,83,86),.06,.08)

add(fx,TL["f"][1]-.05,boing(.5,320),.12)
add(fx,C[6]-.05,splash(1.1),.35);t=T(1.0);add(fx,C[6],np.sin(2*np.pi*np.cumsum(1300-900*t)/SR)*np.linspace(1,.1,len(t)),.10);wah(C[6]+.35,(330,311,294),.09)
mel(C[7]-.02,(60,67,72),.05,.035);add(fx,C[7]+1.5,ronq(.7,120),.05)
def grito(d,f):
    t=T(d);ph=np.cumsum(f*(1+.06*np.sin(2*np.pi*13*t))*(1-.15*t/d))/SR;w=2*(ph%1)-1
    return (bp(w,600,1300)+.7*bp(w,2200,3200))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.2)
add(fx,WAK,boom(80,.5),.6);add(fx,WAK,grito(.95,330),.30);add(fx,WAK+.04,grito(.9,220),.30);add(fx,WAK+.05,splash(.9),.3)
mel(C[8]+.0,(76,79,84),.05,.05);add(fx,C[8]+1.6,sl(500,1100,.18,2),.10);add(fx,C[8]+1.78,bell(1760,.6),.08)
music(92,[(.3,C[1]),(C[2],C[5])],[0,7,4,7,12,7,4,7],[48,45,53,55],.6)
music(150,[(C[1],C[2]),(C[6],C[7]-.15)],[0,3,7,3,8,7,3,7],[45,50],.6)
music(80,[(C[7]+.9,WAK-.1)],[0,4,0,7],[48,53],.3)
music(116,[(TL['h'][0]+1.0,END)],[0,4,7,9,12,9,7,4],[48,53,55,48],.6)
finish()
