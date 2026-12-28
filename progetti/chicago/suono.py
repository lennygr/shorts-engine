import os,sys; Q=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,Q+'/../../motore')
from suoni import *
X=Traccia(Q); p,d=X.put,X.da
p(boom(1.8,58),0,.45); p(cigolio(2.4,460),.05,.34,-.2); p(gemito(2.2,82),.1,.22); [p(legno(360+40*(i%3)),2.3+.28*i,.16,(-1)**i*.4) for i in range(8)]; p(ping(1900,.5),4.75,.12); p(folla(2.2),4.7,.10)
p(fruscio(.6),d('basso')-.15,.12); p(tonfo(),d('basso'),.22); [p(goccia(560+70*(i%4)),d('colera')+.2+.42*i,.15,(-1)**i*.4) for i in range(10)]; x=lp(nz(6.8),420)-lp(nz(6.8),90); p(nm(x)*np.sin(np.pi*tt(6.8)/6.8),d('colera'),.12); p(boom(2.4,44),d('colera')+4.3,.38)
p(tonfo(),d('pendenza')-.03,.28); p(ping(420,.8),d('pendenza')+.1,.12); p(onda(1.8),d('pendenza')+2.3,.16)
p(gemito(2.4,66),d('decisione')+.1,.26); p(fruscio(2.2,200,1800),d('decisione')+.2,.18); p(boom(1.6,60),d('decisione')+2.72,.42); p(cigolio(1.8,430),d('decisione')+2.8,.30)
p(fruscio(.7,300,3000),d('lake')-.1,.16); p(folla(4.0),d('lake'),.08); p(boom(1.8,46),d('lake')+2.5,.45)
[p(ping(1500+150*(i%5),.22),d('martinetti')+.1+.22*i,.07,(-1)**i*.5) for i in range(11)]; p(cigolio(3.3,540),d('martinetti')+2.5,.34)
p(cigolio(2.0,480),d('salita'),.34,.2); p(gemito(2.1,74),d('salita')+2.0,.22); [p(legno(300+30*i),d('salita')+2.0+.26*i,.17) for i in range(8)]; p(boom(1.8,62),d('salita')+4.05,.38)
p(folla(5.0),d('folla')-.05,.17); [p(legno(240+40*(i%3)),d('folla')+.2+.31*i,.10,(-1)**i*.5) for i in range(15)]
p(fruscio(.5),d('hotel')-.1,.12); p(cigolio(2.2,400),d('hotel')+.1,.20); p(ping(2600,.9),d('hotel')+2.52,.09); p(cigolio(1.4,440),d('hotel')+4.4,.24)
x=lp(np.cumsum(nz(5.4))*.02,260); x=x-lp(x,40); p(nm(x)*np.sin(np.pi*tt(5.4)/5.4)**.4,d('rulli'),.34); [p(legno(190+20*(i%4)),d('rulli')+.1+.24*i,.20,(-1)**i*.4) for i in range(21)]
p(boom(2.4,50),d('fine')+1.15,.42); p(cigolio(.7,520),d('fine')+2.35,.22); p(ping(1700,.7),d('fine')+2.95,.14)
# musica: passo di marcia leggero in sol, minore sul colera, piena quando i palazzi salgono
for c,g in((0,45),(1,48),(2,0),(3,43),(4,47),(5,71),(6,32)): X.strumento(c,g)
B=60/112; ma=[(43,59,62,67),(48,60,64,67),(38,57,62,66),(43,59,62,67)]; mi=[(40,59,64,67),(45,60,64,69),(47,59,63,66),(40,59,64,67)]
mel=[71,74,79,78,76,74,72,71,69,72,76,74,72,71,69,66]
def passo(a,b,ch,v,mel_=False,pieno=False):
    t=a;i=0
    while t<b-.12:
        k=ch[(i//8)%4]
        if i%4==0: X.nota(3,k[0] if i%8==0 else k[0]+7,t,B*.8,v+14); X.nota(6,k[0]+12,t,B*.6,v)
        if i%2==0 and i%4: [X.nota(0,q,t,.16,v) for q in k[1:]]
        if i%2: X.nota(0,k[1+(i//2)%3]+12,t,.14,v-10)
        if mel_ and i%2==0: X.nota(5,mel[(i//2)%16],t,B*.85,v+6)
        if pieno and i%8==0: [X.nota(1,q,t,min(B*3.9,b-t),v+18) for q in(k[0],k[0]+12,*k[1:])]; X.nota(4,k[0],t,.5,v+26)
        t+=B/2;i+=1
e=lambda i,x=0:d(i)+x-.05
passo(0,e('basso'),ma,58,False,True); passo(e('basso'),e('colera'),ma,46)
for j,(q,x) in enumerate(((64,0),(67,1.4),(71,2.8),(70,4.2),(64,5.6))): X.nota(2,q,e('colera')+x,2,50); X.nota(2,q-24,e('colera')+x,2,42)
[X.nota(1,q,e('colera'),e('pendenza')-e('colera'),40) for q in(40,52,59)]
passo(e('pendenza'),e('decisione'),mi,46); passo(e('decisione'),e('decisione',2.7),mi,54); passo(e('decisione',2.75),e('martinetti'),ma,60,True,True); passo(e('martinetti'),e('salita'),mi,52); passo(e('salita'),e('folla'),ma,64,True,True); passo(e('folla'),e('hotel'),ma,52,True); passo(e('hotel'),e('rulli'),ma,46); passo(e('rulli'),e('fine'),ma,58,True)
passo(e('fine'),e('fine',1.1),mi,44); [X.nota(1,q,d('fine')+1.12,2.2,82) for q in(43,55,59,62,67,71)]; [X.nota(2,q,d('fine')+1.12,2.2,64) for q in(43,55,67,74)]; X.nota(4,43,d('fine')+1.12,1.5,92)
X.chiudi()
