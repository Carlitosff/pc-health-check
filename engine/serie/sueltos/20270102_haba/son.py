exec(open('../base/sfx.py').read())
C=E['cuts'];E1,IZ,E2,E3,REV,CUA,ABR,TIC=[E[k] for k in('E1','IZ','E2','E3','REV','CUA','ABR','TIC')];TL=J['tl'];END=J['total']
for c in C[1:]:add(fx,c-.18,whoosh(.36),.07)
def tecla(f=1300):
    t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*70)+bp(noise(.05),1500,6000)*np.exp(-t*120)*.5
def silb(d,f0,f1):
    t=T(d);return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t/d+18*np.sin(t*38))/SR)*np.sin(np.pi*t/d)
mel(.02,(79,84),.06,.1)
for i in range(5):add(fx,.45+i*.38,boing(.22,300+40*(i%2)),.09)
for i,(a,b) in enumerate(((1500,1700),(1700,1400),(1400,1600),(1600,1900))):add(mu,C[1]+.15+i*.2,silb(.18,a,b),.045)
add(fx,C[1]+.95,sl(900,300,.3,1),.12);add(fx,C[1]+1.22,boom(120,.2),.35)
for i in range(6):add(fx,C[2]+.12+i*.13,bell(hz(67+2*i),.35),.10);add(fx,C[2]+.12+i*.13,boom(150,.08),.2)
for a,n in((C[3]+.2,1),(C[3]+.9,3),(C[4]+.5,2),(C[5]+.35,2)):
    for i in range(n):add(fx,a+i*.1,tecla(1100+130*i),.22)
for i,e in enumerate((E1,E2,E3)):
    for j in(0,4,7):add(fx,e+j*.012,bell(hz(74+i*2+j),.6),.09)
t=T(.42);add(mu,REV-.42,bp(noise(.42),150,900)*(t/t[-1])*(.6+.4*np.sin(2*np.pi*22*t)),.3)
add(fx,REV,boom(80,.5),.55);mel(REV,(72,76,79,84,88),.05,.12)
for i in range(4):add(fx,CUA+.1+i*.14,boom(70,.12),.35)
add(fx,ABR,boing(.5,320),.25);mel(ABR+.08,(84,88,91),.06,.1);wah(ABR+.35,(311,294,277,262),.07)
add(fx,TIC-.4,sl(1000,300,.38,1),.1);add(fx,TIC,boom(75,.5),.65);add(fx,TIC+.1,bell(2093,.9),.1);add(fx,TIC+.17,bell(2637,.9),.08)
for i in range(8):add(fx,C[8]+.15+i*.11,bp(noise(.1),700,2600)*np.exp(-T(.1)*25),.07)
add(fx,C[9]+1.35,bp(noise(.06),1200,5000)*np.exp(-T(.06)*60),.2);add(fx,C[9]+1.4,sl(400,1100,.25,1),.06);mel(TL["i"][1]+.05,(79,84),.07,.08)
music(112,[(.5,C[1])],[0,3,0,7,0,3,5,3],[45,45,43,44],.55)
music(112,[(C[1]+.9,REV-.4)],[0,3,7,3,8,7,3,2],[45,41,43,44],.55)
music(132,[(C[8]+.05,END)],[0,4,7,9,12,9,7,4],[48,50,52,53],.6)
finish()
