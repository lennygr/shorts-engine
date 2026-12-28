# chicago: inquadrature legate ai tempi della voce
import json,os
SET='set_chicago'
J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tempi.json'))); T={f['id']:f['da'] for f in J['frasi']}; DUR=J['durata']; A=lambda i:T[i]-.08
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def mix(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b))
Z=-.31; S=[]
def inq(da,cam,sc): S.append((da,cam,sc))
def C(l0,l1,t0,t1,lens,fo,ap,roll=0): return lambda e,u: dict(loc=mix(l0,l1,e),tgt=mix(t0,t1,e),lens=lens,focus=fo,ap=ap,roll=roll*(1-e))
G=('gente',); O=('operai','gente')
inq(0,C((-.95,-1.35,.34),(-.45,-1.65,.50),(-.25,0,.24),(-.05,0,.40),24,(-.3,0,.2),.006,.04),lambda u,s:dict(t=s,su=1.15*sm(u*1.05),gruppi=('operai',)))
inq(2.3,C((1.55,-.33,-.09),(.55,-.35,-.06),(-.6,.10,-.02),(-1.4,.12,.02),22,(.0,.1,-.05),.004),lambda u,s:dict(t=s,su=.25+.75*u,gruppi=O))
inq(4.7,C((-1.35,-1.05,.30),(-1.18,-.95,.28),(-1.75,0,.22),(-1.72,0,.22),30,(-1.6,-.05,.2),.005),lambda u,s:dict(t=s,su=.6+.3*u,gruppi=O))
inq(A('basso'),C((4.6,-12.4,7.6),(2.4,-9.8,4.6),(0,-.6,-.2),(0,-.4,.1),40,(0,-1,.3),.040),lambda u,s:dict(t=s))
inq(A('colera'),C((-.2,-5.0,.12),(-.1,-4.55,.16),(0,-1.2,.30),(0,-1.0,.30),26,(0,-3.4,.05),.010),lambda u,s:dict(t=s,fogna=.15+.75*sm(u)))
inq(T['colera']+2.2,C((-1.35,-4.75,.36),(-1.75,-4.6,.28),(-2.75,-3.3,.26),(-2.75,-3.3,.24),27,(-2.5,-3.4,.2),.006),lambda u,s:dict(t=s,fogna=.9+.25*u,buio=.35*u))
inq(T['colera']+4.3,C((3.3,-7.2,3.7),(2.7,-7.9,4.3),(0,-.6,.2),(0,-.6,.2),38,(0,-1,.4),.024),lambda u,s:dict(t=s,fogna=1.1,buio=.35+.65*sm(u*1.2),gruppi=()))
inq(A('pendenza'),C((-5.9,-10.6,1.35),(-6.1,-9.9,1.05),(-6.4,-5.2,.42),(-6.4,-5.2,.40),40,(-6.4,-5.6,.4),.032),lambda u,s:dict(gruppi=('sezione',)))
inq(T['pendenza']+2.2,C((-5.35,-7.5,.30),(-5.15,-7.3,.18),(-5.55,-5.5,.10),(-5.45,-5.5,.02),42,(-5.5,-5.6,.05),.018),lambda u,s:dict(gruppi=('sezione',)))
inq(A('decisione'),C((-2.0,-4.85,.40),(-2.35,-4.65,.46),(-2.7,-3.3,.24),(-2.7,-3.3,.27),27,(-2.6,-3.35,.2),.006),lambda u,s:dict(t=s,strada=sm(u*1.15),gruppi=()))
inq(T['decisione']+2.75,C((.1,-2.5,.75),(.05,-2.35,.95),(0,.0,.55),(0,.0,.60),25,(0,0,.4),.007),lambda u,s:dict(t=s,su=1.0*sm(u*1.1),gruppi=O))
inq(A('lake'),C((-3.6,-1.55,.45),(-1.4,-1.60,.52),(-2.7,0,.75),(-.5,0,.72),25,(-1.5,-.05,.6),.006),lambda u,s:dict(t=s,su=0,gruppi=O))
inq(T['lake']+2.5,C((.9,-2.7,1.55),(1.5,-2.2,2.15),(.6,.6,1.0),(.8,.7,1.0),28,(.6,0,1.2),.008),lambda u,s:dict(t=s,su=.02,gruppi=O))
inq(A('martinetti'),C((3.0,-.34,-.10),(1.7,-.34,-.095),(1.2,.35,-.10),(-.1,.35,-.10),20,(1.6,.08,-.1),.0028),lambda u,s:dict(t=s,su=.08+.10*u,gruppi=('operai',)))
inq(T['martinetti']+2.5,C((.62,-.40,.02),(.50,-.36,-.04),(.38,.08,-.11),(.38,.08,-.11),30,(.39,.06,-.1),.0022),lambda u,s:dict(t=s,su=.18+.12*u,giri=6+5*u,gruppi=('operai',)))
inq(A('salita'),C((-.42,-.375,-.05),(-.10,-.37,-.07),(-.60,.06,-.10),(-.35,.06,-.10),26,(-.45,-.05,-.1),.0026),lambda u,s:dict(t=s,su=.25+.15*u,giri=9*u,gruppi=('operai',)))
inq(T['salita']+2.0,C((2.95,-1.10,.24),(3.02,-.92,.20),(3.18,0,.10),(3.24,0,.13),32,(3.3,-.1,.1),.0045),lambda u,s:dict(t=s,su=1.0*sm(.05+u*1.0),gruppi=('riga',)))
inq(T['salita']+4.1,C((-.7,-2.2,.62),(-.2,-2.7,.85),(-.3,.2,.50),(-.1,.2,.55),25,(-.2,0,.4),.007),lambda u,s:dict(t=s,su=.75+.25*sm(u),gruppi=('operai',)))
inq(A('folla'),C((-2.4,-.40,-.05),(-1.3,-.40,-.06),(-.3,.35,-.09),(.8,.35,-.08),20,(-1.0,-.1,-.1),.0028),lambda u,s:dict(t=s,su=1,gruppi=('folla','gente')))
inq(T['folla']+2.7,C((1.1,-1.35,.35),(.9,-1.15,.22),(.7,0,.12),(.6,0,.06),26,(.7,-.1,.0),.0045),lambda u,s:dict(t=s+2,su=1,gruppi=('folla','gente')))
inq(A('hotel'),C((1.75,-5.3,.40),(1.45,-5.1,.62),(2.72,-3.2,.86),(2.72,-3.2,.92),25,(2.6,-3.35,.7),.008),lambda u,s:dict(t=s,su=1,hotel=.15+.65*u))
inq(T['hotel']+2.5,C((6.75,-5.2,1.62),(6.60,-4.9,1.50),(5.35,-2.6,.55),(5.30,-2.6,.55),36,(5.7,-2.6,.5),.030),lambda u,s:dict(t=s,su=1,hotel=.2+.8*u))
inq(T['hotel']+4.4,C((3.1,-4.3,.26),(2.9,-4.15,.22),(2.75,-3.3,.20),(2.7,-3.3,.22),27,(2.75,-3.3,.2),.005),lambda u,s:dict(t=s,su=1,hotel=.6+.4*u))
inq(A('rulli'),C((.9,-2.05,.42),(.6,-2.10,.36),(-.4,-1.05,.24),(-.2,-1.05,.24),26,(0,-1.2,.25),.006),lambda u,s:dict(t=s,su=1,case=1.2+.42*s,gruppi=('case',)))
inq(T['rulli']+2.4,C((3.7,-1.55,.62),(3.95,-1.45,.85),(1.0,-1.1,.18),(.9,-1.1,.12),26,(1.6,-1.1,.25),.007),lambda u,s:dict(t=s,su=1,case=2.2+.42*s,gruppi=('case',)))
inq(A('fine'),C((-1.6,-6.3,.60),(-2.6,-10.0,5.0),(0,-1.0,.45),(0,-.5,.0),33,(0,-.8,.5),.018),lambda u,s:dict(t=s,su=1,strada=1,hotel=1))
S.sort(key=lambda x:x[0]); INIZI=[x[0] for x in S]
def fotogramma(t):
    i=max(j for j,x in enumerate(S) if x[0]<=t+1e-6); a=S[i][0]; b=S[i+1][0] if i+1<len(S) else DUR; u=(t-a)/(b-a); e=.45*u+.55*sm(u); return S[i][1](e,u),S[i][2](u,t-a),i
