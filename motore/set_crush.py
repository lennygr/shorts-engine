# set "Crush, Texas 1896": prateria con colline, binario, due treni da schiantare, citta' di un giorno, folla. 1 unita' = 10 m
from kit import *
RM_=np.random.default_rng(7); sm=lambda x:(lambda q:q*q*(3-2*q))(max(0,min(1,x)))
# via gli oggetti della scrivania dalla zona del plastico
for o in list(COL.objects):
    n=o.name.split('.')[0]
    if n in('piede lampada','snodo','cappello','bulbo'): o.location.y+=2.4
    elif n=='asta' and o.location.y>2: o.location.y+=2.4
    elif n in('pagine','copertina','dorso'): o.location.x+=5.2; o.location.y+=3.4
    elif n in('tazza','caffe','manico'): o.location.x+=2.2; o.location.y-=3.6
    elif n=='foglio' or (n=='asta' and o.location.y<-1): o.location.x-=2.2; o.location.y-=4.2
LL.location=(-3.2,1.6,6.6); LL.rotation_euler=(Vector((.2,.6,0))-Vector(LL.location)).to_track_quat('-Z','Y').to_euler()
stanza_chiusa(); add('smaltot','smalto targa',(.018,.022,.03),.22,coat=1); add('oroch','oro chiaro',(1,.70,.30),.35,.3,emit=.55)
GR={}
def grp(n,*o): GR.setdefault(n,[]).extend(o)
def tutti(e): r=[]; [r.extend([c]+tutti(c)) for c in e.children]; return r
# ---- terreno
def hh(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); q=np.clip((y-1.15)/2.9,0,1); q=q*q*(3-2*q); l=1.02*q*(.80+.20*np.cos(x*.62+.5)+.10*np.sin(x*1.4))
    f=np.clip((-y-2.6)/.8,0,1); r=np.clip((np.abs(y)-.35)/.6,0,1); return l-.05*f*f+.018*r*(np.sin(x*2.1+y*1.3)+np.sin(x*3.7-y*2.9)*.6)
def erba():
    m,t,b=nt('prateria'); L=t.links.new; tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.1; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.68; r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.30; e[0].color=(.085,.090,.028,1); e[1].position=.72; e[1].color=(.42,.27,.095,1); q=e.new(.50); q.color=(.235,.175,.055,1); L(tc.outputs['Object'],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color'])
    f=t.nodes.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=90; f.inputs['Detail'].default_value=4; p=t.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=.9; p.inputs['Distance'].default_value=.012; L(tc.outputs['Object'],f.inputs['Vector']); L(f.outputs[0],p.inputs['Height']); L(p.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.95; return m
M['erba']=erba(); add('filo','fili d erba',(.40,.27,.09),.8,var=.35,bscale=1.5); add('filov','fili verdi',(.13,.15,.045),.8,var=.3,bscale=1.5)
XB,Y0,Y1=8.0,-3.4,4.2; nx,ny=330,160; gx,gy=np.meshgrid(np.linspace(-XB,XB,nx),np.linspace(Y0,Y1,ny)); gz=hh(gx,gy); V=np.stack([gx,gy,gz],-1).reshape(-1,3); I=np.arange(nx*ny).reshape(ny,nx); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
me=bpy.data.meshes.new('terreno'); me.from_pydata(V.tolist(),[],F.tolist()); me.materials.append(M['erba']); me.shade_smooth(); ist(me)
for lato in(I[0],I[-1][::-1],I[:,0][::-1],I[:,-1]):
    a=V[lato]; b=a.copy(); b[:,2]=-.27; n=len(a); me=bpy.data.meshes.new('fianco'); me.from_pydata(np.vstack([a,b]).tolist(),[],[(i,n+i,n+i+1,i+1) for i in range(n-1)]); me.materials.append(M['dirt']); ist(me)
box('tavola','base',(0,(Y0+Y1)/2,-.285),(2*XB+.34,Y1-Y0+.34,.05),.02)
box('targhetta','brass',(0,Y0-.012,-.15),(1.9,.02,.15),.008); tx_('CRUSH, TEXAS  1896',.105,(0,Y0-.026,-.15),(math.pi/2,0,0),'dark')
# ---- binari
def binario(y,x0=-XB,x1=XB):
    k=Mk(); n=int((x1-x0)/.075)
    for i in range(n): k.box((x0+(i+.5)*.075,y+RM_.uniform(-.006,.006),.022),(.026,.27+RM_.uniform(-.01,.01),.022),'plank',(0,0,RM_.uniform(-.03,.03)))
    k.obj('traverse'); k=Mk()
    for q in(1,-1): k.box(((x0+x1)/2,y+q*.072,.036),(x1-x0,.012,.018),'ruggine'); k.box(((x0+x1)/2,y+q*.072,.0445),(x1-x0,.0075,.003),'acciaioc')
    k.obj('rotaie'); me=bpy.data.meshes.new('massicciata'); xs=np.linspace(x0,x1,260); pr=[(-.24,-.02),(-.17,.016),(.17,.016),(.24,-.02)]; v=[(x,y+a+RM_.uniform(-.012,.012),z+RM_.uniform(0,.004)) for x in xs for a,z in pr]; me.from_pydata(v,[],[(4*i+j,4*i+j+4,4*i+j+5,4*i+j+1) for i in range(259) for j in range(3)]); me.materials.append(M['street']); ist(me)
TR=.046; binario(0); YS=-1.75; binario(YS)
# ---- ciuffi, cespugli, alberi
CIU=[]
for j in range(4):
    v=[];f=[]
    for i in range(11): a=R.uniform(0,6.28); r=R.uniform(0,.022); h=R.uniform(.022,.055); l=R.uniform(.005,.022); p=np.array([r*math.cos(a),r*math.sin(a),-.004]); w=np.array([-math.sin(a),math.cos(a),0])*.0028; n=len(v); v+=[tuple(p-w),tuple(p+w),tuple(p+np.array([l*math.cos(a),l*math.sin(a),h]))]; f.append((n,n+1,n+2))
    me=bpy.data.meshes.new('ciuffo'); me.from_pydata(v,[],f); me.materials.append(M['filo' if j<3 else 'filov']); CIU.append(me)
def libero(x,y): return abs(y)>.27 and abs(y-YS)>.27
n=0
while n<5200:
    x,y=RM_.uniform(-XB+.05,XB-.05),(RM_.uniform(Y0+.04,1.6) if n<3700 else RM_.uniform(1.6,Y1-.05))
    if libero(x,y): ist(CIU[int(RM_.integers(0,4))],(x,y,float(hh(x,y))),(0,0,RM_.uniform(0,6)),RM_.uniform(.7,1.5)); n+=1
add('chioma','chioma mesquite',(.10,.13,.045),.9,bump=1,bscale=30,var=.35)
def albero(x,y,s=1):
    k=Mk(); k.asta((0,0,-.02),(.02,.01,.16),.014,'plank'); k.asta((.02,.01,.15),(.09,.02,.25),.008,'plank'); k.asta((.02,.01,.15),(-.07,-.02,.24),.008,'plank')
    for i in range(9): a=i*.7; k.palla((.13*math.cos(a)*(i%3+1)/3,.12*math.sin(a)*(i%3+1)/3,.27+.035*(i%4)),R.uniform(.055,.085),'chioma',(1,1,.75),n=12)
    return k.obj('albero',None,(x,y,float(hh(x,y))),(0,0,R.uniform(0,6)))
ALB=[(-6.9,1.9),(-6.1,3.3),(-7.3,3.6),(6.9,2.1),(6.3,3.5),(7.4,3.2),(-7.2,-1.0),(7.1,-2.6),(-6.6,-2.8),(5.6,3.9),(-5.2,3.95),(.4,4.05),(6.6,-.8)]
for x,y in ALB: albero(x,y)
# pali del telegrafo dietro il binario
k=Mk(); PX_=np.arange(-7.2,7.3,1.6)
for x in PX_: z=float(hh(x,.86)); k.asta((x,.86,z-.03),(x,.86,z+.74),.012,'plank'); k.box((x,.86,z+.68),(.012,.20,.014),'plank'); [k.cil(.006,.018,'green',(x,.86+q,z+.688),n=8) for q in(-.08,.08)]
for i in range(len(PX_)-1):
    for q in(-.08,.08):
        P_=[(PX_[i]+(PX_[i+1]-PX_[i])*s,.86+q,.705-.045*4*s*(1-s)) for s in np.linspace(0,1,9)]; [k.asta(P_[j],P_[j+1],.0016,'dark',4) for j in range(8)]
k.obj('telegrafo')
# ---- citta' di un giorno: ogni pezzo spunta da solo
POP=[]
def pezzo(e,o): POP.append((e,o)); grp('citta',*tutti(e)); return e
def tenda(r,hm,ht,c1,c2,n=24,porta=True):
    e=emp('tenda'); k=Mk(); A=[2*math.pi*i/(n*2) for i in range(n*2+1)]
    for i in range(n*2):
        mt=c1 if (i//2)%2 else c2; a,b=A[i],A[i+1]; P=lambda a,r_,z:(r_*math.cos(a),r_*math.sin(a),z)
        if not(porta and abs(a-4.71)<.30): k.add([P(a,r,0),P(b,r,0),P(b,r*1.0,hm),P(a,r*1.0,hm)],[(0,1,2,3)],mt)
        L=[(1.06,hm-.02),(.66,hm+(ht-hm)*.30),(.33,hm+(ht-hm)*.60),(.04,ht)]
        for (r0,z0),(r1,z1) in zip(L,L[1:]): k.add([P(a,r*r0,z0),P(b,r*r0,z0),P(b,r*r1,z1),P(a,r*r1,z1)],[(0,1,2,3)],mt)
        k.add([P(a,r*1.06,hm-.02),P(b,r*1.06,hm-.02),P((a+b)/2,r*1.065,hm-.02-.05*r**.5)],[(0,1,2)],c2 if mt==c1 else c1)
    k.asta((0,0,0),(0,0,ht+.16*r**.5),.008,'plank'); k.add([(0,0,ht+.15*r**.5),(0,0,ht+.08*r**.5),(.14*r**.5,0,ht+.115*r**.5)],[(0,1,2)],'red'); o=k.obj('tenda',e); return e
def metti(e,x,y,rz=0,dz=0): e.location=(x,y,float(hh(x,y))+dz); e.rotation_euler.z=rz; return e
TEN=metti(tenda(.72,.26,.80,'red','white'),3.15,1.95); l=bpy.data.lights.new('dentro','POINT'); l.energy=5; l.color=(1,.7,.4); o=bpy.data.objects.new('dentro',l); COL.objects.link(o); o.parent=TEN; o.location=(0,0,.25); pezzo(TEN,.72)
for i,(x,y,r,c) in enumerate(((4.35,1.6,.26,'blue'),(4.95,1.95,.24,'ocra'),(4.45,2.45,.25,'green'),(5.6,1.7,.24,'red'),(-4.6,1.65,.26,'red'),(-5.3,2.0,.25,'azz'))): pezzo(metti(tenda(r,.13,.32,c,'white',10),x,y),.60+.05*i)
# tribuna
TRB=emp('tribuna'); k=Mk(); PT=[]
for i in range(6):
    y=i*.13; z=.07+.075*i; k.box((0,y,z),(1.9,.12,.014),'plank'); k.box((0,y-.055,z-.035),(1.9,.008,.07),'ocra')
    for j in range(17): PT.append((-.88+.11*j,y,z+.007))
for x in np.linspace(-.93,.93,8): k.asta((x,.72,-.25),(x,.72,.98),.010,'plank'); k.asta((x,-.06,-.02),(x,-.06,.80),.008,'plank'); k.asta((x,-.06,0),(x,.70,.44),.008,'plank')
k.box((0,.33,.90),(2.05,.98,.014),'cream',(.20,0,0)); [k.add([(-1+.25*i,-.165,.80),(-.75+.25*i,-.165,.80),(-.875+.25*i,-.168,.72)],[(0,1,2)],'red' if i%2 else 'white') for i in range(8)]
k.obj('tribuna',TRB); metti(TRB,-2.45,1.50); pezzo(TRB,.36)
for p in PT:
    if R.random()<.82: grp('folla',ist(R.choice(OM),(p[0]+R.uniform(-.02,.02),p[1],p[2]),(0,0,-1.57+R.uniform(-.5,.5)),R.uniform(.88,1.02),TRB))
# palco della banda, chioschi, deposito e marciapiede
e=emp('palco'); k=Mk(); k.cil(.30,.07,'plank',(0,0,-.01),n=8); [k.asta((.26*math.cos(a),.26*math.sin(a),.05),(.26*math.cos(a),.26*math.sin(a),.34),.009,'white') for a in np.arange(8)*math.pi/4]; k.lat([(.34,.33),(.30,.36),(.05,.50),(1e-4,.51)],'red',n=8); k.palla((0,0,.525),.018,'gold'); k.obj('palco',e); metti(e,1.35,1.55); pezzo(e,.52)
for i in range(5): a=i*1.25; grp('folla',ist(OM[i],(.15*math.cos(a),.15*math.sin(a),.062),(0,0,a),.95,e))
for i,(x,y,c) in enumerate(((-4.05,1.35,'azz'),(2.15,1.36,'ocra'),(5.1,1.30,'ros'),(-5.95,1.40,'ocra'))):
    e=emp('chiosco'); k=Mk(); k.box((0,0,.075),(.34,.20,.15),c); k.box((0,-.02,.155),(.38,.26,.012),'plank'); [k.asta((x_,y_,0),(x_,y_,.34),.007,'plank') for x_ in(-.17,.17) for y_ in(-.12,.10)]
    for j in range(8): k.box((-.175+.05*j,-.02,.35),(.05,.32,.010),'red' if j%2 else 'white',(.22,0,0))
    k.obj('chiosco',e); tx_(('LEMONADE','TELEGRAPH','PRESS','SODA')[i],.052,(0,-.104,.08),(math.pi/2,0,0),'white',.001,e); metti(e,x,y); pezzo(e,.44+.05*i)
DEP=emp('deposito'); k=Mk(); k.box((0,0,.045),(5.2,.40,.05),'plank'); [k.box((-2.5+.31*i,0,.0),(.04,.36,.09),'plank') for i in range(17)]; k.box((1.2,-.04,.22),(.9,.26,.30),'ocra'); k.box((1.2,-.02,.40),(1.1,.46,.02),'roof',(-.12,0,0)); [k.box((x_,.092,.20),(.10,.006,.17),'litv') for x_ in(.90,1.5)]; k.box((1.2,.092,.175),(.11,.006,.22),'plank'); k.obj('deposito',DEP); metti(DEP,.6,YS-.40); POP.append((DEP,.25)); grp('deposito',*tutti(DEP))
for i in range(44): grp('banchina',ist(R.choice(OM),(R.uniform(-2.5,2.5) if i%4 else R.uniform(-2,0),R.uniform(-.12,.16),.07),(0,0,R.uniform(0,6)),1,DEP))
# fune davanti alla folla
k=Mk(); xs=np.arange(-6.4,6.5,.40); [k.asta((x,1.18,float(hh(x,1.18))-.01),(x,1.18,float(hh(x,1.18))+.10),.006,'plank') for x in xs]
for a,b in zip(xs,xs[1:]): k.asta((a,1.18,float(hh(a,1.18))+.085),((a+b)/2,1.18,float(hh((a+b)/2,1.18))+.070),.0025,'cream',5); k.asta(((a+b)/2,1.18,float(hh((a+b)/2,1.18))+.070),(b,1.18,float(hh(b,1.18))+.085),.0025,'cream',5)
grp('citta',k.obj('fune'))
# ---- folla
OCC=[(3.15,1.95,.86),(4.35,1.6,.33),(4.95,1.95,.31),(4.45,2.45,.32),(5.6,1.7,.31),(-4.6,1.65,.33),(-5.3,2.0,.32),(1.35,1.55,.38),(-4.05,1.35,.26),(2.15,1.36,.26),(5.1,1.3,.26),(-5.95,1.4,.26)]+[(x,y,.18) for x,y in ALB]
FOL=[]; n=0
while n<1900:
    x=RM_.normal(0,3.0); y=1.26+2.75*RM_.random()**1.15
    if abs(x)>6.6 or y>4.05 or (-3.5<x<-1.4 and 1.35<y<2.36) or any((x-a)**2+(y-b)**2<r*r for a,b,r in OCC): continue
    o=ist(OM[int(RM_.integers(0,len(OM)))],(x,y,float(hh(x,y))),(0,0,-1.57+RM_.uniform(-.6,.6)),RM_.uniform(.88,1.05)); FOL.append((o,o.location.z,RM_.uniform(0,6),RM_.uniform(4,8))); grp('folla',o); n+=1
# ---- treni
A=Loco('verdel','999'); B=Loco('rossol','1001','nerof'); TA=[]; TB=[]
for L_,TT,cc in((A,('THE GREAT CRASH','CRUSH, TEXAS','5 P.M. SHARP','SEE THE CRASH','SEPT. 15','CRUSH, TEXAS'),('ros','ocra','azz','ros','ocra','azz')),(B,('HEAD ON!','CRUSH, TEXAS','SEPT. 15','SEE THE CRASH','5 P.M. SHARP','CRUSH, TEXAS'),('ocra','azz','ros','ocra','azz','ros'))):
    for s,c in zip(TT,cc): (TA if L_ is A else TB).append(vagone(c,s))
E_=Loco('blul','148'); TE=[vagone(c,None,True,g) for c,g in(('green',13),('ros',12),('green',14),('ros',12),('green',13),('ros',12))]
grp('gita',*tutti(E_.e),*tutti(E_.t),*[o for e,_ in TE for o in tutti(e)])
grp('treni',*tutti(A.e),*tutti(A.t),*tutti(B.e),*tutti(B.t),*[o for e,_ in TA+TB for o in tutti(e)])
# ---- cavaliere: cavallo bianco, Crush, cappello bianco
CAV=emp('cavallo'); k=Mk(); pi2=math.pi/2; k.palla((0,0,.135),.055,'white',(1.75,.86,.95),n=20); k.palla((.072,0,.140),.044,'white',(1,.9,1.1)); k.palla((-.072,0,.142),.047,'white',(1,.95,1.05)); k.asta((.085,0,.155),(.150,0,.235),.024,'white',12); k.palla((.150,0,.235),.024,'white'); k.asta((.145,0,.242),(.205,0,.205),.017,'white',12); k.palla((.205,0,.205),.017,'white'); [k.lat([(.008,0),(1e-4,.022)],'white',(.146,q*.012,.252),n=8) for q in(1,-1)]
for x,q,d in((.085,1,.0),(.085,-1,.022),(-.085,1,-.012),(-.085,-1,.008)): k.asta((x,q*.028,.12),(x+d,q*.028,.06),.013,'white',10); k.asta((x+d,q*.028,.062),(x+d*.4,q*.028,.012),.0085,'white',10); k.cil(.012,.014,'dark',(x+d*.4,q*.028,0),n=10)
CVL=k.obj('cavallo',CAV); q=CVL.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=.0032; q.use_smooth_shade=True; q=CVL.modifiers.new('s','SMOOTH'); q.factor=.6; q.iterations=9; k=Mk(); k.asta((-.125,0,.165),(-.150,0,.075),.010,'cream',8); [k.palla((.166,q*.017,.236),.0042,'dark',n=8) for q in(1,-1)]; k.box((.112,0,.200),(.075,.010,.030),'cream',(0,-.85,0)); k.lat([(.050,-.030),(.054,0),(.050,.030)],'red',(0,0,.137),(0,pi2,0),20,(1.05,1,1)); k.lat([(.052,-.018),(.056,0),(.052,.018)],'plank',(0,0,.139),(0,pi2,0),20,(1.05,1,1)); k.asta((.198,.016,.205),(.03,.02,.215),.002,'dark',5); k.asta((.198,-.016,.205),(.03,-.02,.215),.002,'dark',5)
k.lat([(1e-4,0),(.027,.0),(.029,.03),(.026,.075),(.012,.092),(1e-4,.093)],'dark',(-.005,0,.180),n=16); [k.asta((0,q*.022,.19),(.024,q*.056,.12),.010,'dark',8) for q in(1,-1)]; k.palla((-.003,0,.292),.022,'skin'); k.box((.018,0,.283),(.006,.020,.005),'dark'); k.asta((-.003,-.026,.262),(.035,-.022,.222),.008,'dark',8)
k.obj('cavaliere',CAV); k=Mk(); k.asta((0,0,0),(0,0,.075),.008,'dark',8); k.palla((0,0,.080),.010,'skin'); BR=k.obj('braccio',CAV,(-.003,.026,.262)); CP=ist(CAPP[3],par=CAV); CAV.location=(1.25,-.82,0); CAV.rotation_euler.z=-2.5; CAV.scale=(1.12,)*3; grp('cavallo',*tutti(CAV))
# ---- cartello del paese
CRT=emp('cartello'); k=Mk(); [k.asta((x,0,-.05),(x,0,.52),.020,'plank',10) for x in(-.52,.52)]
for i in range(4): k.box((0,-.022,.26+.072*i),(1.26,.020,.066),'white')
[k.cil(.006,.006,'dark',(x,-.030,.26+.072*i),(pi2,0,0),8) for i in range(4) for x in(-.52,.52)]; k.obj('cartello',CRT); tx_('CRUSH',.185,(0,-.034,.40),(pi2,0,0),'dark',.002,CRT); tx_('TEXAS',.085,(0,-.034,.275),(pi2,0,0),'red',.002,CRT); CRT.location=(-3.6,-2.75,float(hh(-3.6,-2.75))); grp('cartello',*tutti(CRT))
# ---- targhetta da scrivania
P0=(4.4,-6.2); TG=emp('targa'); o=box('ceppo','desk',(P0[0],P0[1],Z+.13),(2.3,.46,.26),.03); o2=box('ceppo','desk',(P0[0],P0[1],Z+.30),(2.05,.20,.12),.02); grp('targa',o,o2)
k=Mk(); k.box((0,0,0),(1.95,.035,.46),'brass'); k.box((0,-.016,0),(1.86,.012,.385),'smaltot'); [k.cil(.022,.012,'acciaioc',(x,-.017,z),(pi2,0,0),14) for x in(-.92,.92) for z in(-.17,.17)]; k.obj('ottone',TG,bev=.008); tx_('W. G. CRUSH',.235,(0,-.026,.045),(pi2,0,0),'oroch',.003,TG); tx_('PASSENGER AGENT',.082,(0,-.026,-.125),(pi2,0,0),'oroch',.003,TG); grp('targa',*tutti(TG))
LT=area('targa',(P0[0]-1.6,P0[1]-3.0,Z+2.0),(P0[0],P0[1],Z+.4),1.6,150,(1,.86,.68)); LT.visible_glossy=False; grp('targa',LT)
# operai che costruiscono
for i in range(34): x=-3.4+.21*i; grp('operai',ist(OPER[i%4],(x,(-.21 if i%2 else .21)+R.uniform(-.03,.03),.012),(0,0,(1.57 if i%2 else -1.57)+R.uniform(-.4,.4)),1))
# spettatori di spalle in primo piano, sul ciglio della collina
for i in range(26): x=-1.3+.105*i; y=3.05+R.uniform(-.10,.10)+.18*(i%2); grp('spalle',ist(OM[i%len(OM)],(x,y,float(hh(x,y))),(0,0,-1.57+R.uniform(-.3,.3)),1.02))
# cappelli a terra
CT=[]
for i in range(19): x,y=(.9+1.9*RM_.random(),-1.28+.85*RM_.random()) if i>2 else ((1.72,-1.04),(1.93,-.90),(1.56,-.86))[i]; CT.append(ist(CAPP[i%4 if i>2 else (3,0,1)[i]],(x,y,float(hh(x,y))+.006),(RM_.uniform(-.25,.25),(RM_.choice([0,0,math.pi]) if i>2 else 0)+RM_.uniform(-.2,.2),RM_.uniform(0,6)),1)); CT[-1].location.z+=.030 if abs(CT[-1].rotation_euler.y)>1 else 0
grp('cappelli',*CT)
# ---- fumo, esplosione, detriti
def nuv(n,g=0): return [ist((OVG if (i%10)<g else OVB)[i%3]) for i in range(n)]
FA,FB,FE=nuv(20,3),nuv(20,3),nuv(16,1); ESP=nuv(120,2); FUO=[ist(batuffolo(30+i,'fuoco')) for i in range(3)]*1; FUO+=[ist(FUO[i%3].data) for i in range(9)]; POL=nuv(46,2); DET=detriti(210); PIO=detriti(64,9)
fl=bpy.data.lights.new('lampo','POINT'); fl.energy=0; fl.color=(1,.62,.28); fl.shadow_soft_size=.3; FL=bpy.data.objects.new('lampo',fl); COL.objects.link(FL); FL.location=(0,-.25,.55)
r_=np.random.default_rng(21); DV=[]
for i in range(210): a=r_.uniform(0,6.28); w=r_.uniform(.35,1.25); u=r_.uniform(.8,2.3); DV.append((np.array([math.cos(a)*w*1.55,math.sin(a)*w*1.25,u]),np.array([r_.uniform(-.7,.7),r_.uniform(-.12,.12),r_.uniform(.12,.45)]),r_.normal(size=3)*7,r_.uniform(1.1,2.3)))
EV=[]
for i in range(120): d=r_.normal(size=3); d/=np.linalg.norm(d); d[2]=abs(d[2])*1.15; EV.append((d*np.array([1.0,.62,1.0])*r_.uniform(.35,1.05),r_.uniform(.13,.30),r_.uniform(0,6),r_.uniform(0,.12)))
def via(*L_): 
    for o in L_: o.hide_render=True
def pennacchio(F,xn,y,verso,t,vel,q=1.):   # sbuffi dal camino; vel 0 fermo .. 1 corsa
    x0=xn-verso*.235
    for j,o in enumerate(F):
        f=(j+(t*(2.2+3.5*vel))%1)/len(F); a=f*len(F); k=f**.8
        o.location=(x0-verso*(vel*1.9*f+.02*a*(.3+vel))+.03*math.sin(a*1.7+int(t*(2.2+3.5*vel))-j),y+.05*math.sin(a*2.3+j)*k,.045+.54+(.42+.34*(1-vel))*k); s=(.026+.155*k)*q; o.scale=(s*(1+.3*vel),s,s*.9); o.rotation_euler=(j,a*.3,j*2.1); o.hide_render=q<=.02 or f>.985 or abs(o.location.x)>XB-.1
def treno(L_,T_,xn,verso,dx,s=None):   # s: secondi dall'urto
    y=0; z=TR
    if s is None or s<=0:
        L_.posa(xn,y,z,verso,dx); coda(L_,xn-verso*1.045,y,z,verso)
        for i,(e,ru) in enumerate(T_): e.location=(xn-verso*(1.98+.965*i),y,z); e.rotation_euler=(0,0,0); [setattr(o.rotation_euler,'y',verso*dx/r) for o,r in ru]; 
        return
    f=lambda d,v=3.2:1-math.exp(-max(0,s-d)*v); q=f(0,4.5); sg=1 if verso>0 else -1
    L_.posa(xn+verso*.13*q,sg*.05*q,z,verso,dx,(0,0,-.0),pitch=.60*q+.03*math.sin(9*s)*math.exp(-2*s),yaw=.13*q); L_.e.location.z=z+.50*math.sin(.60*q)
    c=f(.05,3.6); coda(L_,xn-verso*(1.045-.44*c),-sg*.03*c,z+.05*c,verso,pitch=-.30*c,yaw=-.26*c)
    P=[(.44,.24,-.26,.40),(.46,.22,.34,-.60),(.35,.09,-.20,.42),(.20,.02,.06,-.20),(.08,0,0,.06),(.02,0,0,0)]
    for i,(e,ru) in enumerate(T_): c=f(.09+.085*i,3.4); a,zz,pt,yw=P[i]; e.location=(xn-verso*(1.98+.965*i-a*(1.25 if i<2 else 1))-0,(1 if i%2 else -1)*sg*abs(yw)*.30*c,z+zz*c); e.location.x=xn-verso*(1.98+.965*i-c*(a+.42 if i<3 else a)); e.rotation_euler=((.18*c if i<2 else 0),-verso*pt*c,yw*c*sg)
def tutto(e,h): 
    for o in tutti(e): o.hide_render=o.hide_render or h
def scena(t=0,a=-6,b=6,dx=0,urto=None,scop=None,gruppi=('folla','citta','treni'),pop=1,sera=0,vel=0,fumo=1,gita=None,mano=1,lancio=None,targa=0,pioggia=None,agita=1,car=1,calda=True,det=True,fumata=None):
    for n,os_ in GR.items():
        for o in os_: o.hide_render=n not in gruppi
    for F in(FA,FB,FE,ESP,FUO,POL): via(*F)
    via(*[o for o,_ in DET+PIO]); fl.energy=0
    if 'treni' in gruppi:
        treno(A,TA,a,1,dx,urto); treno(B,TB,b,-1,dx,urto)
        for e,_ in TA+TB: tutto(e,abs(e.location.x)>XB-.45)
        for L_ in(A,B): tutto(L_.e,abs(L_.e.location.x)>XB); tutto(L_.t,abs(L_.t.location.x)>XB-.4)
        sc=scop if scop is not None else -1
        if sc>.04 or not calda: 
            for L_ in(A,B): via(L_.cal,*L_.num)
        if fumo and sc<0: k=1 if urto is None else max(0,1-urto*.35); pennacchio(FA,a,0,1,t,vel,fumo*k); pennacchio(FB,b,0,-1,t+.4,vel,fumo*k)
    if gita is not None and 'gita' in gruppi:
        E_.posa(gita,YS,TR,1,gita); coda(E_,gita-1.045,YS,TR,1); pennacchio(FE,gita,YS,1,t,.35,1)
        for i,(e,ru) in enumerate(TE): e.location=(gita-1.98-.965*i,YS,TR); [setattr(o.rotation_euler,'y',gita/r) for o,r in ru]; tutto(e,abs(e.location.x)>XB-.45)
        tutto(E_.e,abs(gita)>XB); tutto(E_.t,abs(E_.t.location.x)>XB-.4)
    if fumata is not None: pennacchio(FE,.25,0,1,t,.12,fumata)
    if urto is not None and urto>0:   # polvere bassa ai lati
        for i,o in enumerate(POL): f=min(1,urto/1.6); w=1-math.exp(-urto*2.2); g=i*2.399; r=(.25+1.05*((i*.37)%1))*w; o.location=(math.cos(g)*r*1.7,math.sin(g)*r*.75,.03+.10*w*((i*.61)%1)); q=(.05+.13*((i*.23)%1))*w*(1-.45*f); o.scale=(q*1.2,q,q*.8); o.rotation_euler=(i,i*2,i*3); o.hide_render=q<.012
    if scop is not None and scop>0:
        s=scop; fl.energy=1500*math.exp(-s*5.5)*min(1,s/.03); w=1-math.exp(-s*2.5)
        for i,(o,(d,g,ph,rt)) in enumerate(zip(ESP,EV)):
            q=1-math.exp(-max(0,s-rt)*2.3); p=d*q*1.75; k=g*(1.25*q+.22*q*s)*(1 if s<2.2 else max(0,1-(s-2.2)*.25)); o.location=(p[0]+.06*math.sin(ph+s),p[1],.34+p[2]*1.05+.09*s*(.4+d[2])); o.scale=(k,k,k*.92); o.rotation_euler=(ph,ph*2,ph+.25*s); o.hide_render=k<.012
        for i,o in enumerate(FUO): k=.60*min(1,s/.08)*max(0,1-s/.62)*(.6+.4*((i*.37)%1)); g=i*2.4; o.location=(.42*math.cos(g)*w*2,.24*math.sin(g)*w*2,.36+.45*w*((i*.61)%1)); o.scale=(k,)*3; o.rotation_euler=(i,i,i); o.hide_render=k<.01
        for (o,_),(v,p,wr,g) in zip(DET if det else [],DV):
            s_=s-.03; 
            if s_<=0: continue
            x,y=p[0]+v[0]*s_,p[1]+v[1]*s_; z=p[2]+v[2]*s_-.5*.98*s_*s_; h=float(hh(x,y))+.012; tf=s_
            if z<h: 
                d=v[2]*v[2]+2*.98*(p[2]-h); tf=(v[2]+math.sqrt(max(0,d)))/.98; tf=min(tf,s_); x,y=p[0]+v[0]*tf,p[1]+v[1]*tf; z=float(hh(x,y))+.012
            o.location=(x,y,z); o.rotation_euler=(wr*tf)[:]; o.scale=(g,)*3; o.hide_render=abs(x)>XB or not Y0<y<Y1
    if pioggia is not None:
        for i,((o,_),(v,p,wr,g)) in enumerate(zip(PIO,DV)):
            x=.75+2.3*((i*.618)%1); y=-1.42+1.12*((i*.377)%1); t0=((i*.271)%1)*2.4-.5; s_=pioggia-t0; h=float(hh(x,y))+.012; z=h+1.5-.55*s_-1.1*s_*s_ if s_>0 else 9; tt_=max(0,s_)
            if z<h: tt_=.94; z=h+ .055*abs(math.sin(min(1,(s_-.94)/.30)*math.pi))*(s_<1.24)
            o.location=(x+v[0]*.10*tt_,y,z); o.rotation_euler=(wr*tt_)[:] if z>h+.03 else (0,0,wr[2]); o.scale=(g*.9,)*3; o.hide_render=z>5 or i%8==6 or (x-1.72)**2+(y+1.0)**2<.035
    for o,z,p,w in FOL: 
        if not o.hide_render: o.location.z=z+agita*.014*abs(math.sin(t*w*.5+p)); o.rotation_euler.x=.05*agita*math.sin(t*w*.4+p)
    for e,q in POP:
        x=max(0,min(1,(pop-q*.8)/.16)); k=1 if x>=1 else (1-math.cos(x*math.pi*1.5)*math.exp(-3.2*x) if x>0 else .001); e.scale=(1,1,k) if x>=1 else (min(1,.6+.4*k),min(1,.6+.4*k),max(.001,k)); 
        if x<=0: tutto(e,True)
    # cavaliere: mano 1 = braccio alzato col cappello, lancio = secondi dal gesto
    an=-.35+.0*mano; 
    if lancio is not None and lancio>0: an=-.35+2.15*sm(lancio/.42)
    BR.rotation_euler=(-.25,an,0); m_=Euler((-.25,an,0)).to_matrix()@Vector((0,0,.088)); 
    if lancio is None or lancio<.20: CP.location=Vector((-.003,.026,.262))+m_; CP.rotation_euler=(-.25,an+.3,0)
    else:
        s_=lancio-.20; m0=Euler((-.25,-.35+2.15*sm(.20/.42),0)).to_matrix()@Vector((0,0,.088)); p=Vector((-.003,.026,.262))+m0+Vector((.16*s_,.05*s_,.02*s_-.20*s_*s_)); p.z=max(p.z,.012); CP.location=p; CP.rotation_euler=(-.25+3.0*s_,.6+4.5*s_,1.5*s_) if p.z>.013 else (0,0,1)
    x=sm(car); CRT.rotation_euler=((1-x)*1.45*math.cos(min(1,car)*7)*(1-car) if car<1 else 0,.0,0); CRT.scale=(1,1,1)
    TG.location=(P0[0]+2.2*targa*targa,P0[1]-.125-.55*math.sin(min(1,targa*1.6)*math.pi/2),Z+.60+1.5*targa*targa); TG.rotation_euler=(-.10-.5*targa,.5*targa,.35*targa)
    em.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.6*(1-.80*sera)
    LL.data.energy=1050*(1-.72*sera); LF.data.energy=1900*(1-.30*sera); LR.data.energy=520*(1-.62*sera); LL.data.color=(1,.74-.16*sera,.47-.17*sera)
# ======== aggiunte: fotografo, macchinisti che saltano, polizia, fotografia e giornale sulla scrivania
def img(nome,file,rough=.6,emit=0):
    m,t,b=nt(nome); i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(QUI+'/img/'+file); t.links.new(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    if emit: t.links.new(i.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    M[nome]=m; return m
def piano_img(mt,w,h,loc,rot,par=None):
    me=bpy.data.meshes.new('piano'); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(M[mt]); return ist(me,loc,rot,1,par)
img('vetrofoto','crush-vetro.jpg',.25,.55); img('fotoscontro','crush-foto.jpg',.45)
add('cuoio','soffietto',(.10,.018,.012),.6); add('mogano','mogano',(.26,.085,.030),.32,coat=.6); add('lente','lente',(.01,.012,.02),.03,coat=1); add('cartag','carta giornale',(.62,.55,.42),.9,var=.12,bscale=9); add('inch','inchiostro',(.03,.026,.022),.9); add('panno','panno nero',(.012,.012,.014),.95)
def macchina(par,vetro=True):   # a soffietto su treppiede, guarda +y, piedi a z=0, centro ottico z=.150
    k=Mk(); [k.asta((.006*math.cos(a),.006*math.sin(a),.112),(.055*math.cos(a),.055*math.sin(a),0),.0042,'mogano',6) for a in(1.57,3.67,5.76)]; k.box((0,.0,.114),(.050,.105,.007),'mogano')
    for y,w,h in((-.040,.082,.070),(.046,.056,.052)): [k.box((s*w/2,y,.153),(.007,.010,h),'mogano') for s in(1,-1)]; [k.box((0,y,.153+s*h/2),(w+.007,.010,.007),'mogano') for s in(1,-1)]
    for i in range(9): f=i/8; w=.074-.022*f; h=.062-.014*f; k.box((0,-.034+.074*f,.153),(w,.0062,h),'cuoio' if i%2 else 'panno')
    k.box((0,.046,.153),(.050,.006,.046),'mogano'); k.cil(.016,.024,'brass',(0,.048,.153),(-math.pi/2,0,0),20); k.cil(.0125,.002,'lente',(0,.0715,.153),(-math.pi/2,0,0),20); [k.palla((s*.045,-.040,.128),.004,'brass',n=8) for s in(1,-1)]
    o=k.obj('macchina',par,bev=.0006); v=piano_img('vetrofoto',.074,.062,(0,-.0462,.153),(0,0,0),par) if vetro else None; return o,v
FTX,FTY=-.62,-1.02; FT_=emp('fotografo'); FT_.location=(FTX,FTY,float(hh(FTX,FTY))); k=Mk(); k.box((0,-.06,.035),(.34,.36,.016),'plank'); [k.box((-.15+.05*i,-.06,.0435),(.046,.36,.003),'mogano' if i%3==0 else 'plank') for i in range(7)]; [k.asta((x,y,-.03),(x,y,.035),.009,'plank') for x in(-.15,.15) for y in(-.22,.10)]; k.obj('pedana',FT_)
MCH=emp('gruppo macchina'); MCH.parent=FT_; MCH.location=(0,.02,.045); macchina(MCH); UOM=emp('uomo'); UOM.parent=FT_; UOM.location=(.062,-.115,.045); k=Mk(); k.lat([(1e-4,0),(.027,0),(.030,.03),(.026,.095),(.013,.114),(1e-4,.115)],'dark',n=18); k.box((0,0,.055),(.056,.046,.010),'cream'); k.palla((0,0,.139),.023,'skin',n=16); k.lat([(1e-4,0),(.033,0),(.034,.004),(.020,.006),(.020,.020),(.015,.027),(1e-4,.028)],'cream',(0,0,.153),(-.12,0,0),18); k.lat([(.0205,.007),(.0205,.012)],'red',(0,0,.153),(-.12,0,0),18); k.palla((0,.0225,.137),.0045,'skin',n=8); k.box((0,.0205,.1295),(.017,.006,.004),'dark'); [k.palla((s*.0085,.0205,.1425),.0024,'dark',n=8) for s in(1,-1)]; k.asta((-.022,0,.100),(-.058,.055,.128),.0065,'dark',8); k.palla((-.060,.058,.130),.0075,'skin',n=8); k.asta((.022,0,.100),(.034,.008,.050),.0065,'dark',8); k.obj('corpo fotografo',UOM)
grp('foto',*[o for o in tutti(FT_) if o not in tutti(UOM)]); grp('uomo',*tutti(UOM))
# macchina a terra con il bullone
TER=emp('macchina a terra'); TER.location=(1.70,-1.02,.030); TER.rotation_euler=(1.42,.25,.7); macchina(TER,False); grp('fototerra',*tutti(TER)); k=Mk(); k.cil(.011,.009,'acciaioc',(0,0,0),n=6); k.cil(.0055,.050,'acciaioc',(0,0,-.048),n=12); [k.lat([(.0055,0),(.0064,.0012),(.0055,.0024)],'acciaioc',(0,0,-.047+.0030*i),n=12) for i in range(9)]; BM=k.mesh('bullone'); BUL=ist(BM,(1.60,-1.09,.034),(1.45,0,.9),2.0); [setattr(o,'hide_render',True) for o in COL.objects if o.name.startswith('ciuffo') and (o.location.x-1.60)**2+(o.location.y+1.12)**2<.045]; grp('fototerra',BUL)
# macchinisti che saltano, polizia, folla che spinge
SAL=[ist(OPER[i],(0,0,0)) for i in range(4)]; grp('salto',*SAL)
AV=[]; 
for i in range(130): x,y=RM_.normal(0,1.5),.52+.62*RM_.random(); o=ist(OM[int(RM_.integers(0,len(OM)))],(x,y,float(hh(x,y))),(0,0,-1.57+RM_.uniform(-.4,.4)),RM_.uniform(.92,1.05)); AV.append((o,x,y,RM_.uniform(0,6))); grp('avanti',o)
add('poliz','divisa',(.015,.035,.11),.55); PLM=omesh('poliz',0,None,0); k=Mk(); [k.asta((0,s*.022,.10),(.050,s*.034,.112),.0065,'poliz',6) for s in(1,-1)]; k.lat([(1e-4,0),(.025,0),(.024,.012),(.021,.030),(.010,.040),(1e-4,.041)],'poliz',(0,0,.150),n=14); k.palla((.022,0,.090),.005,'gold',n=8); PLA=k.mesh('braccia polizia'); PL=[]
for i in range(6): e=emp('agente'); ist(PLM,par=e); ist(PLA,par=e); PL.append((e,-.95+.38*i)); grp('avanti',*tutti(e))
# scrivania: fotografia stampata e giornale
N0=(-3.9,-6.35); DSK=emp('scrivania'); DSK.location=(N0[0],N0[1],Z+.012); FO=piano_img('fotoscontro',1.42,1.09,(0,0,.022),(-math.pi/2,0,.10),DSK); box_=Mk().box((0,0,0),(1.42,1.09,.012),'cream').obj('cartoncino',DSK,(0,0,.014),(0,0,.10)); grp('stampa',*tutti(DSK)); 
GI=emp('giornale'); GI.location=(N0[0],N0[1],Z+.010); k=Mk(); k.box((0,0,0),(1.9,2.5,.010),'cartag'); k.box((0,.02,.0055),(.012,2.3,.002),'inch') if False else None
def riga_(x0,x1,y,h=.016): k.box(((x0+x1)/2,y,.0056),(x1-x0,h,.0012),'inch')
k.box((0,1.00,.0056),(1.72,.010,.0012),'inch'); k.box((0,1.03,.0056),(1.72,.004,.0012),'inch')
for c in(-.86,.30):
    for i in range(44): riga_(c,c+(.54 if (i*7)%5 else .36),.92-.047*i)
for i in range(6): riga_(-.24,.22,.92-.047*i)
for i in range(12): riga_(-.24,.22,-.55-.047*i)
[k.box((s*.262,.06,.0056),(.006,1.08,.0012),'inch') for s in(1,-1)]; [k.box((0,.06+s*.54,.0056),(.53,.006,.0012),'inch') for s in(1,-1)]; k.obj('foglio giornale',GI)
def gt(s,sz,x,y,mt='inch'): return tx_(s,sz,(x,y,.0062),(0,0,0),mt,.0006,GI)
gt('THE DAILY NEWS',.20,0,1.12); gt('NOTICE',.115,0,.50)
for i,s in enumerate(('Having gotten all','the loose screws','and other hardware','out of my head,','am now ready for','all photographic','business.')): gt(s,.0545,0,.36-.082*i)
gt('J. C. DEANE',.062,0,-.27); gt('Photographer · Waco',.040,0,-.35); grp('giornale',*tutti(GI)); BG=ist(BM,(N0[0]+.36,N0[1]-.42,Z+.040),(math.pi/2,0,.5),3.1); grp('giornale',BG)
LG=area('luce scrivania',(N0[0]-1.9,N0[1]-.6,Z+2.6),(N0[0],N0[1],Z),.8,75,(1,.84,.64)); LG.visible_glossy=False; grp('stampa',LG); grp('giornale',LG)
_scena=scena
def scena(salto=None,spinta=None,ondeggia=1,**s):
    _scena(**s); t=s.get('t',0); g=s.get('gruppi',())
    if 'giornale' in g or 'stampa' in g: LG.hide_render=False
    UOM.rotation_euler=(.04*math.sin(t*2.1)*ondeggia,0,.05*math.sin(t*1.3)*ondeggia)
    if salto is not None:
        for i,o in enumerate(SAL):
            v=1 if i<2 else -1; q=max(0,salto-.10-.28*(i%2)); x0,sd=(s['a'] if v>0 else s['b']),(-1 if i%2==0 else 1); z=.20+.50*q-.98*q*q; f=min(q,.86); y=sd*(.17+.62*f); o.location=(x0-v*(.93+0*q)+v*.10*f,y,max(.012,.20+.50*f-.98*f*f)); o.rotation_euler=(0 if q<.86 else 0,(.5*math.sin(min(1,q/.86)*math.pi)),0 if v>0 else math.pi); o.hide_render=o.hide_render or q<=0
    if spinta is not None:
        for o,x,y,f in AV: d=.10*math.sin(t*2.0+x*1.7)+.03*math.sin(t*5+f); o.location=(x,y-.10+d,float(hh(x,y))+.012*abs(math.sin(t*6+f))); o.rotation_euler.x=.10*math.sin(t*3+f)
        for i,(e,x) in enumerate(PL): e.location=(x+.05*math.sin(t*1.7+i),.33+.10*math.sin(t*2.0+x*1.7)-.03,.012); e.rotation_euler=(0,.16+.10*math.sin(t*2.0+x*1.7),math.pi/2)
