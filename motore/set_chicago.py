# set "Chicago 1860": fila di palazzi su martinetti, lago, hotel, case sui rulli. 1 unita' = 10 m
from base import *
def emp(n): o=bpy.data.objects.new(n,None); COL.objects.link(o); return o
def tx_(s,size,loc,rot,mt,ex=.004):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ex; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(M[mt]); o=bpy.data.objects.new('t',c); COL.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
M['skin']=mat('legno chiaro',(.55,.36,.21),.5); M['dirt']=mat('terra',(.115,.075,.045),.95,bump=.8,bscale=22,var=.45); M['shop']=mat('vetrina',(1,.62,.27),.4,emit=1.5); M['gold']=mat('monete',(.85,.60,.22),.24,1)
M['fogna']=mat('acqua sporca',(.030,.032,.018),.06,coat=1,bump=.25,bscale=9); M['ocra']=mat('assito ocra',(.50,.33,.13),.65); M['azz']=mat('assito azzurro',(.17,.27,.31),.65); M['ros']=mat('assito rosso',(.33,.075,.05),.65); M['white']=mat('calce',(.68,.64,.56),.65); M['tubo']=mat('ghisa',(.13,.145,.15),.45,.6)
M['insegna']=mat('insegna',(1,.78,.42),.4,emit=1.6)
GR={}
def grp(n,*o): GR.setdefault(n,[]).extend(o)
# ---- palazzo con facciata curata; Boxes condivisi per gruppo
def palazzo(G,cx,cy,w,d,h,fl,negozio=True,retro=True,insegna=None):
    body,trim,roof,gl,lit,shop=G; sh=.30 if negozio else 0
    body.add((cx,cy,h/2),(w,d,h)); roof.add((cx,cy,h+.01),(w-.06,d-.06,.02))
    for k,(a,z,t) in enumerate(((.10,h-.015,.05),(.065,h-.075,.03))): trim.add((cx,cy-d/2-a/2+.01,z),(w+.004,a,t))
    n=max(3,int(w/.10))
    for i in range(n): trim.add((cx-w/2+(i+.5)*w/n,cy-d/2-.03,h-.115),(.022,.06,.05))
    for s in(-1,1): body.add((cx+s*(w/2-.02),cy,h+.03),(.04,d,.06))
    body.add((cx,cy+d/2-.02,h+.03),(w,.04,.06)); body.add((cx+w*.28,cy+d*.1,h+.10),(.10,.14,.20))
    nw=max(2,int(w/.21)); fh=(h-sh-.16)/(fl-1 if negozio else fl)
    for f in range(fl-1 if negozio else fl):
        for i in range(nw):
            x=cx-w/2+(i+.5)*w/nw; z=sh+.03+(f+.5)*fh; ww,hh=.092,fh*.60
            for y,s in ((cy-d/2,-1),(cy+d/2,1)) if retro else ((cy-d/2,-1),):
                (lit if R.random()<.22 else gl).add((x,y,z),(ww,.012,hh)); trim.add((x,y+s*.012,z-hh/2-.008),(ww+.035,.04,.016)); trim.add((x,y+s*.010,z+hh/2+.012),(ww+.03,.032,.024)); trim.add((x,y+s*.004,z),(.008,.016,hh)); trim.add((x,y+s*.004,z+hh*.08),(ww,.016,.008))
        trim.add((cx,cy-d/2-.006,sh+.03+f*fh),(w,.02,.012))
    if negozio:
        y=cy-d/2; shop.add((cx-w*.23,y,.145),(w*.36,.014,.19)); shop.add((cx+w*.23,y,.145),(w*.36,.014,.19)); trim.add((cx,y,.13),(w*.12,.02,.25)); gl.add((cx,y-.012,.15),(w*.075,.01,.17)); trim.add((cx,y-.02,.278),(w-.01,.05,.045))
        for x in(cx-w/2+.018,cx-w*.055,cx+w*.055,cx+w/2-.018): trim.add((x,y-.012,.14),(.028,.036,.27))
        for s in(-1,1):
            for q in(-.09,0,.09): trim.add((cx+s*w*.23+q*w,y-.006,.145),(.008,.016,.19))
def nuovo(): return [Boxes() for _ in range(6)]
def posa(G,par=None,org=(0,0,0)):
    r=[]
    for bx,nm,mt_,bv in zip(G,('mura','trim','tetto','vetri','accesi','negozi'),('brick','trim','roof','glass','lit','shop'),(.006,.003,0,0,0,0)):
        o=bx.obj(nm,mt_,bv,1)
        if o:
            if par: o.parent=par; o.location=(-org[0],-org[1],-org[2])
            r.append(o)
    return r
# ---- terreno: la fossa sotto la fila e' x -3.45..3.45, y -.42..2.55
LZ=-.27
box('tavola','base',(0,0,-.29),(8.7,10.7,.05),.02)
def suolo(x0,x1,y0,y1,mt_='street',z=0): box('suolo',mt_,((x0+x1)/2,(y0+y1)/2,(z+LZ)/2),(x1-x0,y1-y0,z-LZ),.004,seg=1)
suolo(-4.2,4.2,-3.65,-.42); suolo(-4.2,-3.45,-.42,2.55); suolo(3.45,4.2,-.42,2.55); suolo(-4.2,4.2,2.55,5.2)
box('fossa','dirt',(0,1.06,-.245),(6.9,2.98,.05)); 
for s,y in((1,-.415),(-1,2.545)): box('parete fossa','dirt',(0,y+.005*s,-.12),(6.9,.012,.235))
LAKE=box('lago','water',(0,-4.42,-.05),(8.4,1.55,.06)); box('sponda','plank',(0,-3.66,-.04),(8.4,.05,.12),.004)
for q in(box('bordo','base',(0,-5.24,-.15),(8.6,.10,.30),.02),box('bordo','base',(0,5.26,-.15),(8.6,.10,.30),.02),box('bordo','base',(-4.26,0,-.15),(.10,10.6,.30),.02),box('bordo','base',(4.26,0,-.15),(.10,10.6,.30),.02)): pass
box('targa','brass',(0,-5.30,-.15),(1.8,.02,.17),.008); tx_('CHICAGO  1860',.13,(0,-5.314,-.15),(math.pi/2,0,0),'dark')
walk=Boxes(); walk.add((0,-.56,.012),(8.3,.26,.026)); walk.add((-2.6,-1.62,.012),(3.1,.2,.026)); walk.add((2.7,-1.62,.012),(2.9,.2,.026)); walk.obj('marciapiede','walk',.004,1)
# ---- la fila
FILA=emp('fila'); g=nuovo(); X0=-3.3; W_=[.92,.98,.88,1.04,.90,.96,.92]; H_=[(1.32,4),(1.56,5),(1.32,4),(1.60,5),(1.34,4),(1.56,5),(1.30,4)]; x=X0
for w,(h,f) in zip(W_,H_): palazzo(g,x+w/2,1.06,w-.008,2.1,h,f); x+=w
posa(g,FILA); XF=x
tr=Boxes()
for y in np.linspace(.08,2.04,8): tr.add(((X0+XF)/2,y,-.028),(XF-X0+.06,.075,.05))
for x in np.linspace(X0+.08,XF-.08,34): tr.add((x,1.06,-.066),(.05,2.12,.03))
q=tr.obj('travi','plank',.004,1); q.parent=FILA
for i,(xx,mt_) in enumerate(zip(np.cumsum([0]+W_[:-1])+X0+np.array(W_)/2,['red','cream','green','cream','red','blue','cream'])):
    t=Boxes(); 
    for k in range(7): t.add((xx-.36+.12*k,-.115,.300-.0),(.118,.19,.010))
    o=t.obj('tenda',mt_,.002,1); o.parent=FILA; o.rotation_euler=(0,0,0); o.location.z=0
    lb=lathe('lampione muro','shop',[(0,0),(.016,.006),(.022,.04),(.01,.055),(0,.06)],(xx+.40,-.05,.33),10); lb.parent=FILA
for i,(n,k) in enumerate(((1,'HATS'),(3,'DRY GOODS'),(5,'BOOKS'))): 
    xx=X0+sum(W_[:n])+W_[n]/2; o=tx_(k,.075,(xx,-.060,.372),(math.pi/2,0,0),'white'); o.parent=FILA
# ---- martinetti: basamento, chiocciola fissa, vite che sale e gira
JX=np.linspace(X0+.14,XF-.14,24); JY=[.08,.36,.64,.92,1.20,1.48,1.76,2.04]
b0=Boxes()
for x in JX:
    for y in JY: b0.add((x,y,-.212),(.15,.15,.018)); b0.add((x,y,-.196),(.10,.10,.018))
BAS=b0.obj('basi','plank',.002,1); TAPPO=box('terreno intatto','walk',(0,1.065,-.13),(6.92,2.99,.27),.002,seg=1)
def giro(pts,n=14): 
    v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in pts for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pts)-1) for i in range(n)]; return v,f
v,f=giro([(0,-.187),(.043,-.187),(.043,-.175),(.026,-.160),(.022,-.128),(.030,-.124),(.030,-.114),(.016,-.114)]); mc=bpy.data.meshes.new('chiocciola'); mc.from_pydata(v,[],f); mc.materials.append(M['iron']); mc.shade_smooth()
th=[]; z=-.25
while z<.0: th+=[(.0155,z),(.0125,z+.0055)]; z+=.011
v,f=giro(th+[(.026,0),(.026,.012),(0,.012)]); 
v2=[]; 
for k in range(4):   # barra per girare
    a=k*math.pi/2; c_,s_=math.cos(a),math.sin(a); n0=len(v)
    for q in CV*np.array([.05,.007,.007])+np.array([.038,0,-.012]): v.append((q[0]*c_-q[1]*s_,q[0]*s_+q[1]*c_,q[2]))
    f+=[tuple(int(i)+n0 for i in r_) for r_ in CF]
mv=bpy.data.meshes.new('vite'); mv.from_pydata(v,[],f); mv.materials.append(M['gold']); JK=[]
for x in JX:
    for y in JY: 
        o=bpy.data.objects.new('chiocciola',mc); COL.objects.link(o); o.location=(x,y,0); o=bpy.data.objects.new('vite',mv); COL.objects.link(o); o.location=(x,y,-.095); JK.append((o,R.uniform(0,1.5)))
# ---- lanterne nella fossa
LAN=[]
for i in range(16):
    x=X0+.35+(XF-X0-.7)*(i//2)/7; y,z=(-.33,-.06) if i%2==0 else (.50,-.075)
    l=bpy.data.lights.new('lanterna','POINT'); l.energy=2.6 if i%2==0 else 1.8; l.color=(1,.66,.34); l.shadow_soft_size=.03; o=bpy.data.objects.new('lanterna',l); COL.objects.link(o); o.location=(x,y,z); o.visible_glossy=False; LAN.append(o)
    if i%2: lathe('lanterna','shop',[(0,0),(.012,0),(.014,.03),(.006,.038),(0,.038)],(x,y,-.10),10)
# ---- omini
def omino(x,y,z,mt_,s=1,cap=True,rz=0,donna=False):
    e=emp('omino'); e.location=(x,y,z); e.rotation_euler=(0,0,rz)
    c=[(0,0),(.040,0),(.043,.012),(.020,.085),(.016,.112),(0,.115)] if donna else [(0,0),(.027,0),(.030,.03),(.026,.095),(.012,.114),(0,.115)]
    P_=[lathe('corpo',mt_,c,(0,0,0),18),lathe('testa','skin',[(0,-.022),(.015,-.016),(.022,0),(.015,.016),(0,.022)],(0,0,.137),16)]
    if cap: P_.append(lathe('cappello','dark' if not donna else 'cream',[(0,0),(.032,0),(.032,.005),(.018,.006),(.017,.034 if not donna else .016),(0,.035 if not donna else .018)],(0,0,.150),16))
    for o in P_: o.parent=e; o.scale=(s,s,s); o.location=o.location*s
    return e,P_
OP=[]
for i,x in enumerate(np.linspace(X0+.28,XF-.28,12)): 
    e,p_=omino(x,-.085+(.0 if i%2 else -.02),-.22,['blue','ros','ocra','green'][i%4],.95,True); OP.append(e); grp('operai',*p_)
for i in range(10): 
    e,p_=omino(JX[2*i+1]+.07,JY[1+i%4]+.14,-.22,['ocra','blue','ros'][i%3],.78,False); OP.append(e); grp('operai',*p_)
FO=[]
for i in range(26):
    e,p_=omino(R.uniform(-3.1,3.0),R.choice([-.24,-.30,-.18,.22,.50,.78]),-.22,R.choice(['blue','red','cream','green','ros','dark']),R.uniform(.80,.92),True,R.uniform(0,6),R.random()<.45); FO.append((e,R.choice([-1,1])*R.uniform(.05,.10),R.uniform(0,6))); grp('folla',*p_)
CL=[]
for i in range(24):
    e,p_=omino(R.uniform(-3.8,3.8),R.choice([-.52,-.60,-.95,-1.30]),.026 if i%2 else .0,R.choice(['blue','red','cream','green','ros']),1,True,R.uniform(0,6),R.random()<.5); CL.append((e,R.choice([-1,1])*R.uniform(.05,.12),R.uniform(0,6)))
    if CL[-1][0].location.y>-.7: e.location.z=.026
    else: e.location.z=0
    grp('gente',*p_)
# passerelle dalla strada ai negozi
PS=[]
xx=X0
for w in W_: 
    o=box('passerella','plank',(xx+w/2,-.24,.02),(.15,.42,.014),.003); PS.append(o); xx+=w
# ---- isolati bassi intorno
g=nuovo()
for x0,x1 in((-4.05,-1.35),):
    x=x0
    while x<x1-.3: w=min(R.uniform(.62,.86),x1-x); palazzo(g,x+w/2,-2.55,w-.01,1.55,R.choice([.62,.86,.86,1.05]),R.choice([2,3,3]),True); x+=w
x=-4.0
while x<3.7: w=min(R.uniform(.6,.95),4.05-x); palazzo(g,x+w/2,4.0,w-.01,1.7,R.choice([.8,1.05,1.05,1.25]),R.choice([3,3,4]),True); x+=w
posa(g)
# strada che sale: lastra che copre le porte dell'isolato a sinistra
STR=box('strada nuova','street',(-2.70,-2.0,-.32),(3.0,3.2,.62),.006,seg=1)
# hotel di sei piani
HOT=emp('hotel'); g=nuovo(); palazzo(g,2.75,-2.55,2.1,1.55,1.95,6,True); posa(g,HOT); q=tx_('HOTEL',.17,(2.75,-3.375,.385),(math.pi/2,0,0),'insegna',.008); q.parent=HOT
hb=Boxes()
for x in np.linspace(1.8,3.7,12): hb.add((x,-2.55,-.05),(.07,1.5,.09))
q=hb.obj('travi hotel','plank',.003,1); q.parent=HOT
HJ=[]
for x in np.linspace(1.85,3.65,9):
    for y in(-3.24,-2.9,-2.2,-1.86): o=bpy.data.objects.new('vite h',mv); COL.objects.link(o); o.location=(x,y,0); HJ.append(o)
# acqua sporca a chiazze
mm=bpy.data.meshes.new('chiazze'); nx,ny=150,60; gx,gy=np.meshgrid(np.linspace(-4.18,4.18,nx),np.linspace(-3.6,-.46,ny)); rg=np.random.default_rng(2); nz_=np.zeros_like(gx)
for k in range(16): a,b_,c_=rg.uniform(-4,4,3); nz_+=np.sin(a*gx+b_*gy+c_*3)/(1+.25*(abs(a)+abs(b_)))
nz_/=np.abs(nz_).max(); idx=np.arange(nx*ny).reshape(ny,nx); ff=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],-1).reshape(-1,4)
mm.from_pydata(np.stack([gx,gy,nz_*.028],-1).reshape(-1,3).tolist(),[],ff.tolist()); mm.shade_smooth(); mm.materials.append(M['fogna']); CH=bpy.data.objects.new('chiazze',mm); COL.objects.link(CH)
# case di legno sui rulli
CASE=[]; RUL=[]
for i in range(9):
    e=emp('casa'); mt_=['ocra','azz','white','ros'][i%4]; w,d,h=.50,.44,.34+.05*(i%3); 
    p_=[]; b=Boxes(); b.add((0,0,.12+h/2),(w,d,h)); p_.append(b.obj('assito',mt_,.004,1)); b=Boxes()
    for k in range(9): b.add((0,-d/2-.002,.12+h*(k+.5)/9),(w+.006,.006,.004)); b.add((w/2+.002,0,.12+h*(k+.5)/9),(.006,d+.006,.004)); b.add((-w/2-.002,0,.12+h*(k+.5)/9),(.006,d+.006,.004))
    p_.append(b.obj('doghe','trim')); 
    me=bpy.data.meshes.new('tetto casa'); hw,hd=w/2+.04,d/2+.05; z=.12+h; me.from_pydata([(-hw,-hd,z-.015),(hw,-hd,z-.015),(hw,hd,z-.015),(-hw,hd,z-.015),(-hw,0,z+.21),(hw,0,z+.21)],[],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(3,2,1,0)]); me.materials.append(M['roof']); o=bpy.data.objects.new('tetto casa',me); COL.objects.link(o); p_.append(o)
    b=Boxes(); b.add((-.13,-d/2-.004,.12+h*.55),(.09,.012,.13)); b.add((.13,-d/2-.004,.12+h*.55),(.09,.012,.13)); b.add((w/2+.004,0,.12+h*.55),(.012,.09,.13)); p_.append(b.obj('fin','lit')); b=Boxes(); b.add((0,-d/2-.006,.12+.10),(.085,.014,.20)); 
    for s in(-1,1): b.add((0,s*.15,.10),(w+.22,.045,.04))
    p_.append(b.obj('porta e slitte','plank',.003,1)); b=Boxes(); b.add((.12,.08,.12+h+.18),(.06,.06,.18)); p_.append(b.obj('camino','brick'))
    for o in p_: o.parent=e
    CASE.append((e,-1.08+.0*i,i*.92)); grp('case',*p_)
for i in range(40): o=cyl('rullo','base',.038,.52,(-4.1+i*.21,-1.34,.040),(-math.pi/2,0,0),16); RUL.append(o); grp('case',o)
# sezione del terreno: blocco sulla scrivania
D0=(-6.4,-5.2); b=lambda n,m_,c,d,bv=.01:box(n,m_,(D0[0]+c[0],D0[1]+c[1],Z+c[2]),d,bv)
grp('sezione',b('terra','dirt',(0,0,.62),(3.0,.8,.50)),b('falda','water',(0,0,.20),(3.0,.8,.36)),b('piede','base',(0,0,.03),(3.2,1.0,.06)),b('erba','street',(0,0,.885),(3.0,.8,.03)))
t=cyl('tubo','tubo',.085,2.75,(D0[0]-1.25,D0[1]-.41,Z+.80),(0,math.pi/2+.20,0),24); grp('sezione',t)
for i in range(4): grp('sezione',cyl('giunto','tubo',.105,.08,(D0[0]-1.0+.62*i,D0[1]-.41,Z+.80-(.25+.62*i)*math.tan(.20)),(0,math.pi/2+.20,0),24))
g=nuovo(); hs=emp('casetta sezione'); palazzo(g,0,0,.8,.6,.95,3,True); r_=posa(g,hs); hs.location=(D0[0]-.75,D0[1]+.05,Z+.90); grp('sezione',*r_); g=nuovo(); hs2=emp('casetta 2'); palazzo(g,0,0,.7,.6,.72,2,True); r_=posa(g,hs2); hs2.location=(D0[0]+.45,D0[1]+.05,Z+.90); grp('sezione',*r_)
# luce dedicata alla sezione
LS=area('sezione',(D0[0]+1.2,D0[1]-3.2,Z+2.6),(D0[0],D0[1],Z+.5),1.2,95,(1,.86,.70)); LS.visible_glossy=False; grp('sezione',LS)
# righello
RG_=[box('riga','gold',(3.36,-.10,.33),(.07,.016,.70),.003)]
for i in range(15): RG_.append(box('tacca','dark',(3.36-(.0 if i%5==0 else .012),-.110,-.00+.0305*i*1.0),(.066 if i%5==0 else .036,.004,.0035)))
grp('riga',*RG_); IND=box('indice','red',(3.27,-.112,0),(.13,.012,.012),.002); grp('riga',IND); IND.parent=FILA
SALTO=.142   # 4 piedi e 8 pollici
def scena(t=0,su=0,gruppi=('gente',),strada=0,fogna=0,buio=0,hotel=0,case=0,giri=None,prima=False):
    """su: 0..1 altezza della fila; strada: 0..1 livello nuovo; fogna 0..1; buio 0..1; hotel 0..1; case: avanzamento"""
    for n,os_ in GR.items():
        for o in os_: o.hide_render=n not in gruppi
    TAPPO.hide_render=not prima; BAS.hide_render=prima
    for o in PS: o.hide_render=prima
    for o in LAN: o.hide_render=prima
    for o,d in JK: o.hide_render=prima
    z=SALTO*su; FILA.location.z=z
    for o,d in JK: o.location.z=-.095+z; o.rotation_euler.z=d+(giri if giri is not None else su*34)
    for i,e in enumerate(OP): e.rotation_euler=(0,.10*math.sin(t*5+i*1.7),.5*math.sin(t*5+i*1.7))
    for L_ in(FO,CL):
        for e,v,p in L_:
            if e.name not in X00: X00[e.name]=e.location.copy()
            q=X00[e.name]; e.location.x=q.x+v*t; e.location.z=q.z+.006*abs(math.sin(t*7+p)); e.rotation_euler.y=.05*math.sin(t*7+p)
    a=math.atan2(z,.42); 
    for o in PS: o.rotation_euler.x=a; o.location.z=.02+z/2
    STR.location.z=-.32+.012+.27*strada; STR.hide_render=strada<=0
    CH.hide_render=fogna<=0; CH.location.z=-.028+.040*fogna
    k=1-.93*buio; M['lit'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.2*k; M['shop'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.5*k
    HOT.location.z=.183*hotel
    for o in HJ: o.location.z=-.10+.183*hotel; o.rotation_euler.z=hotel*40+o.location.x
    for e,y,x0 in CASE: e.location=(.4-x0+case,y,0)
    for e,y,x0 in CASE:
        for o in e.children: o.hide_render=o.hide_render or abs(e.location.x)>3.9
    for o in RUL: o.rotation_euler=(-math.pi/2,0,0); o.rotation_euler.rotate_axis('Z',case/.038)
    LL.data.energy=900*(1-.72*buio); LF.data.energy=1700*(1-.35*buio); LR.data.energy=560*(1-.72*buio)
X00={}
