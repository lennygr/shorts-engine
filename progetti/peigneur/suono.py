import os,sys; Q=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,Q+'/../../motore')
from suoni import *
X=Traccia(Q); p,d=X.put,X.da; e=lambda i,x=0:d(i)+x-.05
def motore(a,f=47): t=tt(a); return nm((np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*5*t))+.6*np.sin(2*np.pi*2*f*t)+.35*np.sin(2*np.pi*3*f*t+1))*(1+.25*np.sin(2*np.pi*11*t))+.5*lp(nz(a),300))*np.minimum(1,t/.3)*np.minimum(1,(a-t)/.4)
def rombo(a): x=lp(nz(a),170); return nm(x*(1+.4*np.sin(2*np.pi*.7*tt(a))))*np.minimum(1,tt(a)/.5)*np.minimum(1,(a-tt(a))/.4)
def scroscio(a): x=bp(nz(a),350,5200); return nm(x*(1+.2*np.sin(2*np.pi*.9*tt(a)))+1.6*lp(nz(a),240))*np.minimum(1,tt(a)/.35)*np.minimum(1,(a-tt(a))/.35)
def ronzio(a): t=tt(a); return nm(np.sin(2*np.pi*60*t)+.6*np.sin(2*np.pi*120*t)+.3*np.sin(2*np.pi*240*t))*np.minimum(1,t/.02)*np.minimum(1,(a-t)/.03)
def bidone(f=170): t=tt(.9); return nm(sum(np.sin(2*np.pi*f*h*t)*a*np.exp(-t*q) for h,a,q in((1,1,7),(1.58,.8,9),(2.24,.6,12),(2.91,.45,16),(4.1,.3,24)))+.5*nz(.9)*np.exp(-t*120))
def scatto(): a=ping(900,.2)[:int(.2*SR)]; b=tonfo(); x=b.copy(); x[:len(a)]+=.5*a; return nm(x)
def cuore(): t=tt(.7); return nm(np.sin(2*np.pi*48*t)*np.exp(-t*16)+.7*np.where(t>.2,np.sin(2*np.pi*44*(t-.2))*np.exp(-np.clip(t-.2,0,9)*16),0))
r=np.random.default_rng(6)
p(rombo(3.9),0,.42); p(scroscio(3.9),0,.10); [p(bidone(150+25*(i%3)),.25+.55*i,.15+.02*i,-.5+.15*(i%3)) for i in range(5)]; p(ronzio(1.5),2.5,.10); p(scatto(),3.35,.40)
p(fruscio(2.4,200,1500),d('rumore')+1.4,.16); p(tonfo(),d('rumore')+3.6,.28); [p(goccia(700+90*(i%4)),d('rumore')+3.9+.45*i,.10,(-1)**i*.5) for i in range(4)]
[p(bidone(165+20*(i%3)),d('rumore')+x,g,-.55) for i,(x,g) in enumerate(((5.45,.42),(5.95,.30),(6.45,.44),(7.25,.50),(7.75,.46)))]
p(rombo(5.0),d('bidoni')-.1,.50); p(scroscio(4.9),d('bidoni'),.17); [p(bidone(140+22*(i%4)),d('bidoni')+.1+.42*i+r.uniform(-.08,.08),.34-.012*i,r.uniform(-.6,.6)) for i in range(10)]
p(rombo(3.0),d('dove')-.05,.26); [p(goccia(800),d('dove')+.5+.5*i,.10) for i in range(2)]; p(fruscio(1.6,300,3000),d('dove')+1.6,.20)
p(fruscio(2.4,300,1800),d('lago')+.4,.10); p(goccia(600),d('lago')+2.8,.12); p(motore(1.9,62),d('lago')+2.6,.10); p(cigolio(1.3,170),d('lago')+4.6,.34); p(schianto(1.6),d('lago')+5.85,.42); p(scroscio(1.3),d('lago')+5.9,.30)
[p(legno(900),d('avviso')+.1+.5*i,.11,(-1)**i*.2) for i in range(6)]
p(rombo(2.2),d('switch')-.1,.34); [p(tonfo(),d('switch')+.05+.28*i,.16) for i in range(4)]
LA=[2.24,2.62,2.95,3.28,3.60,3.92]; [p(scatto(),d('switch')+x-.06,.60,.1) for x in LA]; [p(ronzio(w),d('switch')+x-.05,.20) for x,w in((2.62,.30),(3.28,.29),(3.92,.9))]
[p(legno(300+40*(i%4)),d('switch')+5.3+.085*i,.15,r.uniform(-.5,.5)) for i in range(24)]; p(urla(1.9),d('switch')+5.4,.09)
p(rombo(3.2),d('quattro')-.1,.14); [p(bidone(330+60*(i%2)),d('quattro')+.25+.42*i,.10,-.3) for i in range(6)]; p(motore(3.2,52),d('quattro')+3.3,.40); p(fruscio(1.6,150,1400),d('quattro')+4.8,.18)
p(rombo(7.3),d('vortice')-.15,.52); p(scroscio(7.3),d('vortice')-.15,.36); p(cigolio(1.2,150),d('vortice')+1.5,.34); p(schianto(1.2),d('vortice')+2.35,.34); [p(bidone(95+14*i),d('vortice')+3.0+.24*i,.34,(-1)**i*.5) for i in range(4)]; p(fischio(.55,370),d('vortice')+4.08,.20); p(tonfo(),d('vortice')+4.9,.44); [p(legno(150+20*(i%4)),d('vortice')+5.15+.11*i,.30,r.uniform(-.5,.5)) for i in range(11)]
p(scroscio(1.9),d('cascata')-.1,.20); p(motore(1.8,70),d('cascata'),.08); p(scroscio(3.1),d('cascata')+1.6,.58); p(rombo(3.1),d('cascata')+1.6,.50)
p(scroscio(6.0),d('attesa')-.1,.11); p(rombo(6.0),d('attesa')-.1,.24); [p(goccia(560+80*(i%4)),d('attesa')+1.2+.42*i,.12,(-1)**i*.5) for i in range(9)]; [p(cuore(),d('attesa')+3.5+.78*i,.58) for i in range(3)]
p(cigolio(.7,300),d('gabbia')-.2,.28); p(ping(1500,.8),d('gabbia')+.30,.34); p(tonfo(),d('gabbia')+.28,.40); p(motore(3.4,58),d('gabbia')+.8,.24); [p(ping(1500,.6),d('gabbia')+.86+x,.26) for x in(1.15,2.12,3.02)]; [p(tonfo(),d('gabbia')+.86+x,.30) for x in(.45,1.55,2.45)]
[p(ping(520,1.6),d('nove')+.05+.55*i,.22) for i in range(2)]; p(folla(3.6),d('nove')+1.3,.22); p(motore(1.7,55),d('nove')+3.3,.22); p(folla(2.4),d('nove')+3.4,.46)
p(scroscio(2.2),d('fine')-.1,.12); p(rombo(2.0),d('fine')-.1,.18); p(ping(2400,.15),d('fine')+3.5,.28)
# musica: La minore, ostinato che stringe; maggiore solo quando escono
for c,g in((0,0),(1,43),(2,48),(3,110),(4,47),(5,8),(7,45),(8,49)): X.strumento(c,g)
B=60/132; Am=[(45,(57,60,64)),(41,(57,60,65)),(38,(53,57,62)),(40,(56,59,64))]; Do=[(48,(55,60,64)),(43,(55,59,62)),(45,(57,60,64)),(41,(57,60,65))]
def ost(a,b,v=54,H=Am,timp=True,archi=True,alto=0):
    t=a;i=0
    while t<b-.1:
        bs,ch=H[(i//4)%4]; n=(ch[0],ch[1],ch[2],ch[1])
        X.nota(7,n[i%4]+alto,t,.24,v+(8 if i%4==0 else 0)); X.nota(7,n[(i+2)%4]+12+alto,t+B/2,.2,v-10)
        if timp and i%4==0: X.nota(4,bs-12 if bs-12>=28 else bs,t,.6,v+22); X.nota(1,bs-12,t,min(4*B,b-t),v+10)
        if archi and i%4==0: [X.nota(2,q,t,min(4*B,b-t),v-10) for q in ch]
        t+=B;i+=1
def letto(a,b,N,v=42,c=2): [X.nota(c,n,a,b-a,v) for n in N]
def mel(a,b,M,v=60,c=0,H=None):
    t=a;i=0
    for n,l in M:
        if t>=b-.1: break
        X.nota(c,n,t,min(l*B*1.1,b-t),v); t+=l*B
ost(0 if 'luce' in X.T else e('luce'),e('rumore')-.1,58); 
letto(e('rumore'),e('rumore',5.7),(45,52,57),38); mel(e('rumore'),e('rumore',5.4),[(69,1),(72,1),(76,2),(74,1),(72,1),(71,2),(69,2),(64,2)],50); letto(e('rumore',5.7),e('bidoni')-.05,(44,45),46)
ost(e('bidoni'),e('dove')-.05,60); letto(e('dove'),e('lago'),(45,53,57,62),44); mel(e('dove',1.5),e('lago',.5),[(69,.5),(72,.5),(76,.5),(81,.5),(84,.5),(88,.5)],56,7)
letto(e('lago',.5),e('lago',4.5),(41,48,57,60,64),42); mel(e('lago',.55),e('lago',4.4),[(76,1),(77,1),(81,2),(79,1),(77,1),(76,2),(72,2)],54); letto(e('lago',4.5),e('avviso')-.1,(38,45,50,53),54); X.nota(4,28,d('lago')+5.85,1.4,96)
X.nota(5,76,e('avviso',.3),1.0,40); X.nota(5,75,e('avviso',1.3),1.2,40)
ost(e('switch'),e('switch',2.1),58); [X.nota(4,33,d('switch')+x-.05,.3,80) for x in LA]; X.nota(8,45,d('switch')+4.2,1.0,74); X.nota(8,57,d('switch')+4.2,1.0,74); ost(e('switch',5.35),e('quattro')-.05,68)
letto(e('quattro'),e('quattro',3.3),(40,47,52,55),42); mel(e('quattro',.3),e('quattro',3.2),[(71,1.5),(67,1.5),(64,3)],44,5); ost(e('quattro',3.35),e('vortice')-.1,58)
X.nota(4,28,d('vortice'),1.6,92); ost(e('vortice'),e('cascata')-.05,72); letto(e('vortice'),e('cascata')-.05,(33,45),60,8)
ost(e('cascata'),e('cascata',1.6),66); letto(e('cascata',1.65),e('attesa')-.1,(41,53,57,60,65,69),72,8); letto(e('cascata',1.65),e('attesa')-.1,(41,48,57,65),66); X.nota(4,29,d('cascata')+1.65,1.8,96)
letto(e('attesa'),e('gabbia')-.3,(45,52,57,60),36); mel(e('attesa',.9),e('attesa',4.0),[(69,2),(68,2),(69,2),(71,1)],42,5); letto(e('attesa',3.6),e('gabbia')-.3,(68,69),30)
ost(e('gabbia'),e('nove')-.1,62,Do)
letto(e('nove'),e('nove',1.25),(43,50,55,59),48); ost(e('nove',1.25),e('fine')-.3,60,Do); mel(e('nove',1.25),e('fine')-.2,[(76,1),(79,1),(84,2),(83,1),(79,1),(76,2),(79,2)],66); letto(e('nove',3.45),e('fine')-.3,(48,55,60,64,72),62,8)
letto(e('fine'),e('fine',2.1),(41,48,57,60),46); letto(e('fine',2.15),X.durata+.1,(48,55,60,64),48); mel(e('fine',.1),e('fine',5),[(72,1),(69,1),(67,2),(64,1),(67,1),(72,4)],54)
X.chiudi()
