# lago Peigneur: inquadrature legate ai tempi della voce
import json,os,math
SET='set_peigneur'
J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tempi.json'))); T={f['id']:f['da'] for f in J['frasi']}; DUR=J['durata']; A=lambda i,x=0:T[i]+x-.08
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def mix(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b))
S=[]
def inq(da,cam,sc): S.append((da,cam,sc))
def C(l0,l1,t0,t1,lens,fo,ap,lin=False,o=(0,0,0),roll=0):
    W=lambda p:tuple(a+b for a,b in zip(p,o))
    def f(e,u): q=u if lin else e; return dict(loc=W(mix(l0,l1,q)),tgt=W(mix(t0,t1,q)),lens=lens,focus=W(mix(fo[0],fo[1],q) if hasattr(fo[0],'__len__') else fo),ap=ap,roll=roll)
    return f
G=lambda *a,**k:C(*a,o=(0,-5.0,-.25),**k); L=lambda *a,**k:C(*a,o=(0,0,1.25),**k); Z=lambda *a,**k:C(*a,o=(0,-6.6,-.25),**k)
GA=('galleria','gad'); LA=('lago','alberi','ciuffi','sup'); SE=('sezione',); BUIO=dict(luce=.07,ambiente=.20)
QP=(.52,.73); VC=(.1,.2)
LAMP=[2.24,2.62,2.95,3.28,3.60,3.92]   # spento/acceso sulle parole
def acceso(s): return sum(1 for x in LAMP if s>=x)%2==0
# luce: gancio. Il fango arriva alle sue spalle mentre tiene la leva
inq(0,G((1.13,.29,.35),(1.00,.36,.32),(.40,.68,.29),(.45,.71,.27),21,((.52,.70,.27),(.52,.72,.27)),.0036),lambda u,s:dict(t=s,gad=dict(p=QP,r=1.2,testa=-1.75+2.9*(1-sm((s-.0)*1.3))*0+.9*sm((s-1.5)*2),bd=2.35,bs=.3),fango=(-1.12+.42*s,.22),bid=.0,gruppi=GA+('fango','bidoni'),**BUIO))
inq(A('luce',2.50),G((.99,.50,.37),(.92,.55,.35),(.60,.79,.285),(.60,.80,.285),38,(.60,.79,.29),.0020),lambda u,s:dict(t=s,gad=dict(p=QP,r=1.2,testa=.0,bd=2.35-.10*sm((s-.9)*2),bs=.3),leva=1-.16*sm((s-.9)*2),gruppi=GA,**BUIO))
# rumore
inq(A('rumore'),Z((-2.9,-6.3,5.6),(-1.5,-5.6,5.0),(0,0,3.2),(.1,0,2.8),29,(0,-.5,3),.010),lambda u,s:dict(t=s,sez=(0,0),gruppi=SE,luce=.75))
inq(A('rumore',1.45),Z((.55,-3.1,4.35),(.20,-1.75,1.34),(.1,-.3,4.05),(.15,-.3,1.27),27,((0,-.45,4),(0,-.3,1.27)),.006),lambda u,s:dict(t=s+1.5,sez=(0,0),gruppi=SE,luce=.75-.35*u))
inq(A('rumore',3.72),G((-1.28,-.50,.38),(-1.08,-.34,.34),(-.28,.38,.27),(-.26,.38,.25),25,(-.38,.34,.3),.0045),lambda u,s:dict(t=s,gad=dict(p=(-.42+.10*s,.34),r=.55,testa=-.3,bd=.9,bs=.9,passo=.45),gruppi=GA,**BUIO))
inq(A('rumore',5.80),G((-1.05,-.38,.36),(-.93,-.26,.37),(-.28,.28,.325),(-.28,.28,.330),36,(-.24,.28,.33),.0032),lambda u,s:dict(t=s,gad=dict(p=(-.25,.30),r=.35,testa=-.2-2.05*sm((s-.15)*2.3),su=.06*sm(s-.5),bd=.9*(1-sm(s*2)),bs=.2),lampade=lambda i:1 if i>1 else .85+.15*math.sin(s*40+i),gruppi=GA,**BUIO))
# bidoni
inq(A('bidoni'),G((-.75,-.62,.30),(-.95,-.60,.28),(-2.7,.15,.16),(-2.7,.10,.14),30,((-2.2,.1,.12),(-1.9,.1,.12)),.0042),lambda u,s:dict(t=s,fango=(-2.75+.85*s,.13),bid=.12,gruppi=('galleria','fango','bidoni'),**BUIO))
inq(A('bidoni',1.38),G((-1.25,-.78,.42),(-1.00,-.72,.34),(-1.85,.2,.13),(-1.55,.2,.13),28,((-1.7,-.1,.1),(-1.4,-.1,.1)),.0042),lambda u,s:dict(t=s+1.4,fango=(-1.05+.55*s,.13),bid=.15,gruppi=('galleria','fango','bidoni'),**BUIO))
inq(A('bidoni',2.15),G((1.7,-.30,.72),(1.95,-.25,.62),(-2.4,.05,.10),(-2.2,.05,.12),23,((-1.2,0,.1),(.2,0,.1)),.0050),lambda u,s:dict(t=s+2.2,fango=(-1.5+1.05*s,.16),bid=.10,gruppi=('galleria','fango','bidoni'),**BUIO))
# dove
inq(A('dove'),G((1.25,-.46,.28),(1.12,-.36,.25),(.55,.14,.345),(.55,.14,.38),33,(.60,.12,.34),.0032),lambda u,s:dict(t=s,gad=dict(p=(.55,.12),r=-.75,testa=-.9*(1-sm((s-.3)*2)),su=.42*sm((s-1.0)*1.6),bd=.1,bs=.1),fango=(-.55+.10*s,.15),bid=0,gruppi=GA+('fango','bidoni'),**BUIO))
salita=lambda u:sm(u)
inq(A('dove',1.66),Z((.25,-1.75,1.30),(.05,-2.6,3.55),(.15,-.3,1.45),(.0,-.3,3.95),26,((0,-.48,1.3),(0,-.48,3.9)),.006,lin=True),lambda u,s:dict(t=s,sez=(0,0),gruppi=SE,luce=.35+.4*u))
# lago
inq(A('lago',.60),Z((-.6,-4.6,5.2),(-1.6,-6.3,4.9),(-.1,-.1,3.95),(0,0,2.9),29,((0,-.4,4.2),(0,-.5,3)),.008),lambda u,s:dict(t=s+1.3,sez=(0,0),gruppi=SE,luce=.75+.2*u))
inq(A('lago',2.60),L((-2.7,-2.75,.50),(-2.0,-2.85,.58),(.1,-.7,.62),(.1,-.7,.68),27,(.1,-.9,.4),.0060),lambda u,s:dict(t=s,rig=0,gruppi=LA+('piattaforma','rim','chiatte'),chi=lambda i:[(1.15,-.95,1.5),(-.95,-1.0,1.65),(1.6,.4,.4),(2.0,-.7,1.2)][i] if i<4 else None,rim=(-1.5+.10*s,-2.0,.25)))
def caduta(s): x=max(0,(s-.15)/1.35); return min(1,x**2.6)
inq(A('lago',4.55),L((2.55,-2.75,.40),(2.45,-2.65,.50),(.1,-1.20,.62),(.1,-1.55,.34),23,(.1,-1.3,.4),.0055),lambda u,s:dict(t=s+2,rig=caduta(s),spruzzo=(.16,-2.15,0,s-1.30,1.0),vort=None,gruppi=LA+('piattaforma','chiatte','spruzzi'),chi=lambda i:[(1.15,-.95,1.5),(-.95,-1.0,1.65)][i] if i<2 else None))
# nessun avviso
inq(A('avviso'),C((-.15,-8.0,1.15),(-.55,-7.45,.85),(-1.45,-5.65,-.22),(-1.5,-5.6,-.16),31,(-1.45,-5.9,.1),.0075),lambda u,s:dict(t=s,gruppi=('telefono',),luce=.40,ambiente=.55))
# interruttore
inq(A('switch'),G((1.48,-.30,.40),(1.15,.05,.34),(.10,.40,.28),(.50,.70,.27),25,((.0,.3,.3),(.52,.70,.28)),.0040),lambda u,s:dict(t=s,gad=dict(p=mix((-.55,.10),QP,sm(s/1.15)),r=.55+.65*sm((s-.7)*2),testa=0,bd=.4+1.95*sm((s-.9)*2.2),bs=.4,passo=1-sm((s-.75)*3)),fango=(-1.1+.25*s,.14),bid=0,gruppi=GA+('fango','bidoni'),**BUIO))
inq(A('switch',2.12),Z((-.55,-2.75,1.45),(-.35,-2.45,1.25),(.12,-.3,.98),(.12,-.3,.92),27,(.1,-.4,.8),.0055),lambda u,s:dict(t=s,sez=(0,0),liv=(1,1,1 if acceso(s+2.12-.08) else 0),gruppi=SE,luce=.30,ambiente=.5))
inq(A('switch',4.20),G((.98,.36,.37),(.94,.40,.35),(.55,.78,.27),(.55,.78,.275),33,(.53,.74,.29),.0022),lambda u,s:dict(t=s,gad=dict(p=QP,r=1.2,testa=-.2-1.6*sm((s-.45)*3),bd=1.15+1.20*sm(s/.28),bs=.3),leva=sm(s/.28),gruppi=GA,**BUIO))
inq(A('switch',5.38),Z((-.55,-1.50,.74),(.10,-1.45,.72),(-.10,-.2,.64),(.55,-.2,.64),27,((-.3,-.25,.6),(.6,-.25,.6)),.0038),lambda u,s:dict(t=s,sez=(0,0),corri=.35+s*1.5,gruppi=SE,luce=.35,ambiente=.5,gpos=.52+.10))
# quattro uomini
inq(A('quattro'),G((-3.15,-1.10,.50),(-3.35,-1.02,.46),(-4.6,.25,.27),(-4.55,.25,.28),27,(-4.45,.1,.3),.0045),lambda u,s:dict(t=s,quattro=1,lampade=lambda i:0,gruppi=('galleria','quattro'),luce=.09,ambiente=.42,lampc=1))
inq(A('quattro',1.98),G((-5.55,-.35,.52),(-5.40,-.28,.47),(-3.6,.20,.30),(-3.4,.16,.30),26,(-4.3,.2,.3),.0045),lambda u,s:dict(t=s+2,quattro=1,lampade=lambda i:(1.2 if int(s*5)%2 else 0) if i==6 else 0,gruppi=('galleria','quattro'),luce=.09,ambiente=.42))
inq(A('quattro',3.34),G((2.35,-.62,.34),(1.95,-.70,.30),(.9,.05,.20),(.55,-.05,.20),27,((1.3,0,.2),(.9,0,.2)),.0042),lambda u,s:dict(t=s,cam=(1.15-.45*max(0,s-.55)**1.5,-.05,math.pi,.45*max(0,s-.55)**1.5),lampade=lambda i:.25 if i>=4 else 0,gruppi=('galleria','camion'),luce=.07,ambiente=.24))
inq(A('quattro',4.72),G((.75,-.10,.60),(-.55,-.10,.52),(-3.0,.0,.12),(-4.0,.0,.14),25,((-.6,0,.2),(-2.3,0,.2)),.0045,lin=True),lambda u,s:dict(t=s,cam=(-.35-1.15*s,-.05,math.pi,1.15*s),lampade=lambda i:0,gruppi=('galleria','camion'),luce=.08,ambiente=.38))
# vortice
def Vx(k,t,r=1.45,d=1.15): return (VC[0],VC[1],r*k**.5,d*k,t*3.0)
def Cx(k,r=1.9,d=1.28): return (VC[0],VC[1],r*(.35+.65*k),d*k)
def chw(t0): return lambda i:(1.5+.17*(i%5),i*2*math.pi/11,(t0-.10*i)*.30,2.2) if t0-.10*i>0 else (1.5+.17*(i%5),i*2*math.pi/11,0,0)
inq(A('vortice'),L((-3.6,-5.0,3.4),(-2.5,-4.6,3.0),(.1,.1,-.1),(.1,.1,-.2),27,(.1,-.5,0),.014),lambda u,s:dict(t=s,vort=Vx(.25+.45*sm(s/1.6),s),crat=Cx(.25+.45*sm(s/1.6)),rig=1,rigp=(.35,-1.55,-.03,(.10,.04,.25*s)),chi=lambda i:(1.85+.12*(i%5),i*.571+.30*s,0,0),rim=(2.3,2.6+.3*s,0,0),gruppi=LA+('piattaforma','chiatte','rim')))
def rg(s): q=max(0,s-.10)/1.35; return (.35-.25*q,-1.45+1.25*q**1.5,-.10-.95*q**2.2,(-.30-.85*q,.25*q,.35+.6*q))
inq(A('vortice',1.55),L((-1.9,-3.5,1.15),(-1.55,-3.1,1.25),(.15,-.9,.10),(.10,-.45,-.30),28,(.2,-1.1,.1),.0065),lambda u,s:dict(t=s+1.5,vort=Vx(.75,s+1.5),crat=Cx(.75),rig=1,rigp=rg(s),spruzzo=(.15,-.75,-.35,s-.85,.8),gruppi=LA+('piattaforma','spruzzi')))
inq(A('vortice',2.92),L((.4,-2.6,3.3),(.25,-1.9,3.5),(.1,.15,-.2),(.1,.2,-.3),27,(.1,0,-.2),.010),lambda u,s:dict(t=s+3,vort=Vx(.9,s+3),crat=Cx(.9),chi=lambda i:((.75+.10*((i*7)%11),i*2.4,.10+.60*s*(1-.045*i),2.6)),gruppi=LA+('chiatte',)))
inq(A('vortice',4.08),L((-1.35,-1.45,.62),(-1.15,-1.25,.62),(.25,-.25,-.15),(.12,.05,-.45),25,(.2,-.5,-.2),.0055),lambda u,s:dict(t=s+4,vort=Vx(.95,s+4),crat=Cx(.95),rim=(1.15,-1.95,.03+.98*(s/1.0)**1.9 if s<1.02 else 1.2,1.9),gruppi=LA+('rim',)))
inq(A('vortice',4.98),L((.35,.20,1.00),(.25,.35,1.25),(2.15,2.75,.0),(2.0,2.65,-.25),25,(2.1,2.6,0),.0055),lambda u,s:dict(t=s+5,lv=-.02-.42*sm(s/1.3),vort=(1.0,1.2,1.5+.5*u,1.25,(s+5)*3),crat=(1.1,1.5,1.75+1.35*sm(s/1.7),1.35,.45),gruppi=LA))
# cascata
inq(A('cascata'),L((2.45,-2.0,.88),(2.15,-1.9,.80),(4.35,-1.05,.05),(3.9,-1.05,.05),28,(4.2,-1.1,.1),.0060),lambda u,s:dict(t=s,lv=-.05,crat=(.6,.1,1.9,1.2),pesca=lambda i:4.75+.62*i-.95*s-.55*max(0,.0) if i<5 else 9,gruppi=LA+('pesca',)))
inq(A('cascata',1.72),L((1.15,-2.05,-.62),(1.35,-1.75,-.20),(3.60,-1.15,-.50),(3.70,-1.15,-.42),25,(3.6,-1.1,-.4),.0070),lambda u,s:dict(t=s+2,lv=-1.08,crat=(1.95,-1.1,2.15,1.22,.80),vort=(1.6,-.9,1.2,.05,s*2.5),pesca=lambda i:4.75+.45*i+.03*math.sin(s*2+i) if i<2 else 9,nebbia=(3.35,-1.1,-1.2,.35,.07),gruppi=LA+('cascata','nebbia','pesca')))
# attesa
inq(A('attesa'),Z((.4,-4.9,3.6),(.25,-3.3,2.0),(0,-.1,2.5),(.15,-.3,1.35),28,((0,-.5,2.5),(.1,-.4,1.3)),.0075),lambda u,s:dict(t=s,sez=(1,1),acq=(0,.14+.03*s,.80),gruppi=SE+('voragine','acquasez'),luce=.55,gpos=3.4-.35*s))
AT=dict(gad=dict(p=(2.10,-.30),r=.5,testa=.0,bd=.1,bs=.2),otto=1)
inq(A('attesa',1.10),G((2.72,-.60,.46),(2.60,-.50,.43),(1.50,.10,.28),(1.45,.10,.29),25,(1.95,0,.33),.0042),lambda u,s:dict(t=s,fango=(4.4,.018+.005*s),bid=-9,gruppi=GA+('fango','otto'),**AT,**BUIO))
inq(A('attesa',3.72),G((1.35,-.62,.56),(1.62,-.50,.52),(2.95,.0,.55),(2.95,.0,.58),27,(2.9,0,.6),.0042),lambda u,s:dict(t=s+2.6,fango=(4.4,.032+.007*s),bid=-9,gruppi=GA+('fango','otto'),**AT,**BUIO))
# gabbia
inq(A('gabbia')-.25,G((1.62,-.50,.52),(1.72,-.46,.50),(2.95,.0,.50),(2.95,.0,.46),27,(2.9,0,.5),.0042),lambda u,s:dict(t=s+4,gab=.95*(1-sm(s/.55))**1.0,canc=sm((s-.55)*3),fango=(4.4,.046),bid=-9,gruppi=GA+('fango','otto'),**AT,**BUIO))
def giri(s):   # quota della gabbia in sezione: su e giu' tre volte
    su,giu=4.02,1.90+.11; P=[(0,2.9),(.45,giu),(.68,giu),(1.18,su),(1.55,giu),(1.72,giu),(2.15,su),(2.45,giu),(2.60,giu),(3.05,su),(9,su)]
    for (a,x),(b,y) in zip(P,P[1:]):
        if s<b: return x+(y-x)*sm((s-a)/(b-a))
    return su
inq(A('gabbia',.86),Z((-.75,-5.6,2.9),(-.45,-4.9,2.6),(.25,-.2,2.65),(.35,-.2,2.60),28,(.6,-.45,2.4),.0080),lambda u,s:dict(t=s+1,sez=(1,1),acq=(.10*max(0,s-1.5),.30+.13*s,1),gruppi=SE+('voragine','acquasez'),luce=.55,gpos=giri(s)))
# nove
SP=(4.45,3.1)
def fila(t,n,x0,y0,dx=.12): return None
inq(A('nove'),L((3.9,1.15,.95),(4.15,1.45,.93),(4.52,3.1,.83),(4.53,3.1,.84),40,(4.55,3.08,.85),.0050),lambda u,s:dict(t=s,lv=-.9,crat=(1.0,.1,2.2,1.3),gruppi=LA))
inq(A('nove',1.24),L((3.15,.75,.58),(3.65,.85,.50),(4.45,2.45,.40),(4.50,2.40,.36),25,(4.4,2.0,.3),.0045),lambda u,s:dict(t=s+1,lv=-.9,crat=(1.0,.1,2.2,1.3),folla=min(1,s/1.9),gruppi=LA+('salvi',)))
inq(A('nove',3.45),L((5.50,.90,.44),(5.35,.85,.42),(4.35,1.95,.33),(4.45,1.95,.34),25,(4.6,1.6,.3),.0040),lambda u,s:dict(t=s+3.2,lv=-.9,crat=(1.0,.1,2.2,1.3),folla=1,esulta=1,cam=(3.55+1.0*sm(s/1.1),1.52,0,1.0*sm(s/1.1),.176,.62),gruppi=LA+('salvi','camion','passeggeri')))
# fine
inq(A('fine'),L((-3.9,-5.2,3.6),(-2.9,-5.0,4.0),(.6,.3,-.2),(.7,.3,-.3),25,(.8,-.5,0),.016),lambda u,s:dict(t=s,lv=-.45-.55*u,vort=(1.0,.1,1.1,.12,s*3),crat=(1.0,.1,2.6,1.38),chi=lambda i:None,gruppi=LA,luce=.85))
inq(A('fine',2.0),L((4.05,1.98,.40),(3.92,1.87,.385),(3.32,1.24,.315),(3.34,1.25,.31),33,(3.42,1.33,.38),.0028),lambda u,s:dict(t=s+2,lv=-.9,crat=(1.0,.1,2.2,1.3),gad=dict(p=(3.42,1.33),r=-1.6+.5*sm((s-.5)*1.4),testa=.0+1.3*sm((s-.5)*1.6),sc=1.55,bd=2.2*sm((s-.9)*2)*(1-sm((s-1.9)*2)),bs=.1,sul='lago',lam=1 if s<1.55 else 0),lampc=1 if s<1.55 else .0,gruppi=LA+('gad',),luce=.55,ambiente=.7))
S.sort(key=lambda x:x[0]); INIZI=[x[0] for x in S]
def fotogramma(t):
    i=max(j for j,x in enumerate(S) if x[0]<=t+1e-6); a=S[i][0]; b=S[i+1][0] if i+1<len(S) else DUR; u=(t-a)/(b-a); e=.45*u+.55*sm(u); return S[i][1](e,u),S[i][2](u,t-a),i
