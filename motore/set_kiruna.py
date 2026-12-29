# set "Kiruna": citta' artica (estate o neve), miniera in sezione, chiesa di legno su 224 ruote. 1 unita' = 10 m
from kit import *
RM_=np.random.default_rng(11); sm=lambda x:(lambda q:q*q*(3-2*q))(max(0,min(1,x))); pi2=math.pi/2
for o in list(COL.objects):   # sgombra la scrivania attorno al plastico
    n=o.name.split('.')[0]
    if n in('piede lampada','snodo','cappello','bulbo') or (n=='asta' and o.location.y>2): o.location.y+=4.6; o.location.x-=2.2
    elif n in('pagine','copertina','dorso'): o.location.x+=5.6; o.location.y+=6.2
    elif n in('tazza','caffe','manico'): o.location.x+=4.4; o.location.y-=3.9
    elif n=='foglio' or n=='asta': o.location.x-=5.2; o.location.y-=4.2
stanza_chiusa(); LL.location=(-4.2,-1.2,8.2); LL.rotation_euler=(Vector((0,.8,.8))-Vector(LL.location)).to_track_quat('-Z','Y').to_euler(); LL.data.size=1.0
GR={}
def grp(n,*o): GR.setdefault(n,[]).extend(o); return o[0] if o else None
def tutti(e): r=[]; [r.extend([c]+tutti(c)) for c in e.children]; return r
# ---- neve: un interruttore comune a tutti i materiali che la portano
NV=[]
def con_neve(m,soglia=.35,forza=1.):   # neve sulle facce rivolte in alto
    t=m.node_tree; L=t.links.new; b=t.nodes['Principled BSDF']; bc=b.inputs['Base Color']; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[7].default_value=(.80,.84,.90,1)
    if bc.links: L(bc.links[0].from_socket,mx.inputs[6])
    else: mx.inputs[6].default_value=bc.default_value
    g=t.nodes.new('ShaderNodeNewGeometry'); s=t.nodes.new('ShaderNodeSeparateXYZ'); L(g.outputs['True Normal'],s.inputs[0]); r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=soglia; r.inputs[2].default_value=soglia+.12; L(s.outputs[2],r.inputs[0]); v=t.nodes.new('ShaderNodeValue'); q=t.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY'; L(r.outputs[0],q.inputs[0]); L(v.outputs[0],q.inputs[1]); L(q.outputs[0],mx.inputs[0]); L(mx.outputs[2],bc); NV.append((v,forza)); return m
def prato():
    m,t,b=nt('tundra'); L=t.links.new; tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.68; r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.32; e[0].color=(.045,.085,.022,1); e[1].position=.72; e[1].color=(.23,.21,.075,1); q=e.new(.52); q.color=(.105,.145,.036,1); L(tc.outputs['Object'],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color'])
    f=t.nodes.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=70; f.inputs['Detail'].default_value=5; p=t.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=.8; p.inputs['Distance'].default_value=.012; L(tc.outputs['Object'],f.inputs['Vector']); L(f.outputs[0],p.inputs['Height']); L(p.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.95; return m
M['prato']=con_neve(prato(),-.2); add('asfalto','asfalto',(.055,.057,.062),.85,bump=.5,bscale=60,var=.25); con_neve(M['asfalto'],.5,.42)
add('tettok','tetto lamiera',(.10,.105,.115),.5,.3); con_neve(M['tettok']); add('chiomab','chioma betulla',(.13,.22,.045),.9,bump=1,bscale=30,var=.35); con_neve(M['chiomab'],.1,.9); add('corteccia','corteccia betulla',(.62,.60,.55),.7,var=.35,bscale=45)
add('rossof','rosso falu',(.36,.050,.030),.7,var=.15,bscale=10); add('giallof','giallo casa',(.66,.42,.12),.65); add('verdef','verde casa',(.13,.24,.17),.65); add('azzf','azzurro casa',(.17,.29,.38),.65); add('bianco','bianco legno',(.74,.72,.66),.55); add('litk','finestre calde',(1,.60,.25),.4,emit=2.0); add('arancio','carrelli',(.82,.30,.03),.35,coat=.5); add('gomma','gomma',(.018,.018,.02),.75); add('crepa','crepa',(.004,.004,.005),1); add('gialloriga','riga strada',(.75,.73,.68),.7)
add('roccia','roccia',(.20,.175,.155),.9,bump=1,bscale=9,var=.4); add('roccia2','roccia scura',(.13,.12,.115),.9,bump=1,bscale=9,var=.4); add('minerale','minerale di ferro',(.035,.036,.042),.35,.65,bump=1,bscale=22,var=.6); add('lampm','lampade miniera',(1,.62,.26),.4,emit=7); add('terra2','terreno taglio',(.10,.07,.045),.95,bump=.8,bscale=18,var=.4)
def scandole():   # scandole di legno rosso della chiesa
    m,t,b=nt('scandole'); L=t.links.new; tc=t.nodes.new('ShaderNodeTexCoord'); s=t.nodes.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],s.inputs[0]); a=t.nodes.new('ShaderNodeMath'); L(s.outputs[0],a.inputs[0]); L(s.outputs[1],a.inputs[1]); c=t.nodes.new('ShaderNodeCombineXYZ'); L(a.outputs[0],c.inputs[0]); L(s.outputs[2],c.inputs[1])
    k=t.nodes.new('ShaderNodeTexBrick'); k.inputs['Scale'].default_value=9; k.inputs['Mortar Size'].default_value=.018; k.inputs['Brick Width'].default_value=.34; k.inputs['Row Height'].default_value=.42; k.inputs['Color1'].default_value=(.33,.052,.030,1); k.inputs['Color2'].default_value=(.24,.036,.022,1); k.inputs['Mortar'].default_value=(.06,.012,.008,1); L(c.outputs[0],k.inputs['Vector']); L(k.outputs[0],b.inputs['Base Color']); p=t.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=.6; p.inputs['Distance'].default_value=.008; p.invert=True; L(k.outputs['Fac'],p.inputs['Height']); L(p.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.62; return m
M['scand']=con_neve(scandole(),.30,.88)
# ---- terreno: fianchi tagliati, colline dietro
XB,Y0,Y1=8.6,-3.8,7.0
def hh(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); q=np.clip((y-4.1)/2.6,0,1); q=q*q*(3-2*q); return .75*q*(.75+.25*np.cos(x*.55+1.1)+.12*np.sin(x*1.5))+.012*np.clip((np.abs(y)-2.1)/.5,0,1)*np.sin(x*2.3+y*1.7)
nx,ny=300,190; gx,gy=np.meshgrid(np.linspace(-XB,XB,nx),np.linspace(Y0,Y1,ny)); V=np.stack([gx,gy,hh(gx,gy)],-1).reshape(-1,3); I=np.arange(nx*ny).reshape(ny,nx); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
me=bpy.data.meshes.new('terreno'); me.from_pydata(V.tolist(),[],F.tolist()); me.materials.append(M['prato']); me.shade_smooth(); ist(me)
for lato in(I[0],I[-1][::-1],I[:,0][::-1],I[:,-1]):
    a=V[lato]; b=a.copy(); b[:,2]=-.27; n=len(a); me=bpy.data.meshes.new('fianco'); me.from_pydata(np.vstack([a,b]).tolist(),[],[(i,n+i,n+i+1,i+1) for i in range(n-1)]); me.materials.append(M['terra2']); ist(me)
box('tavola','base',(0,(Y0+Y1)/2,-.285),(2*XB+.34,Y1-Y0+.34,.05),.02); box('targhetta','brass',(0,Y0-.012,-.15),(1.9,.02,.15),.008); tx_('KIRUNA, SWEDEN',.105,(0,Y0-.026,-.15),(pi2,0,0),'dark')
# ---- strada: larga 1 in y, si scala
STR=box('strada','asfalto',(0,0,.006),(2*XB,1,.016),0); BOR=[box('cordolo','walk',(0,0,.014),(2*XB,.035,.032),.004) for _ in(1,-1)]
k=Mk(); [k.box((x,0,.0155),(.30,.022,.002),'gialloriga') for x in np.arange(-XB+.3,XB,.62)]; RIG=k.obj('righe')
# ---- betulle, ciuffi
def betulla():
    k=Mk(); k.asta((0,0,-.02),(.012,.01,.34),.011,'corteccia'); k.asta((.01,.008,.22),(.07,.03,.36),.006,'corteccia'); k.asta((.01,.008,.18),(-.06,-.02,.31),.006,'corteccia')
    for i in range(10): a=i*2.4; r=.085*(1-(i/14)); k.palla((r*math.cos(a),r*math.sin(a),.27+.028*i),R.uniform(.045,.070)*(1-i*.035),'chiomab',(1,1,.85),n=10)
    return k.mesh('betulla')
BET=[betulla() for _ in range(3)]
def ciuffo(j):
    v=[];f=[]
    for i in range(9): a=R.uniform(0,6.28); r=R.uniform(0,.02); h=R.uniform(.018,.045); l=R.uniform(.004,.018); p=np.array([r*math.cos(a),r*math.sin(a),-.004]); w=np.array([-math.sin(a),math.cos(a),0])*.0026; n=len(v); v+=[tuple(p-w),tuple(p+w),tuple(p+np.array([l*math.cos(a),l*math.sin(a),h]))]; f.append((n,n+1,n+2))
    me=bpy.data.meshes.new('ciuffo'); me.from_pydata(v,[],f); me.materials.append(M['filov2' if j%2 else 'filog']); return me
add('filov2','erba artica',(.10,.17,.035),.8); add('filog','erba secca',(.34,.27,.10),.8); CIU=[ciuffo(i) for i in range(4)]; n=0
while n<2600:
    x,y=RM_.uniform(-XB+.05,XB-.05),RM_.uniform(Y0+.05,Y1-.1)
    if abs(y)>1.32: grp('erba',ist(CIU[n%4],(x,y,float(hh(x,y))),(0,0,RM_.uniform(0,6)),RM_.uniform(.7,1.5))); n+=1
# ---- case svedesi
def casa(w,d,h,col,cam=True,sc='bianco'):   # fronte -y, base z=0
    k=Mk(); k.box((0,0,.02),(w+.02,d+.02,.05),'walk'); k.box((0,0,h/2+.03),(w,d,h),col); H=h+.03; t=d*.52
    k.add([(-w/2,-d/2,H),(-w/2,d/2,H),(-w/2,0,H+t),(w/2,-d/2,H),(w/2,d/2,H),(w/2,0,H+t)],[(0,2,1),(3,4,5)],col)
    e=.045; dz=e*t/(d/2)
    for q in(1,-1): A_=[(-w/2-e,q*(d/2+e),H-dz),(w/2+e,q*(d/2+e),H-dz),(w/2+e,0,H+t),(-w/2-e,0,H+t)]; B_=[(x,y,z+.022) for x,y,z in A_]; k.add(A_+B_,[(4,5,6,7),(0,3,2,1),(0,1,5,4),(1,2,6,5),(3,0,4,7)],'tettok')
    for x in(-w/2,w/2):
        for y in(-d/2,d/2): k.box((x,y,h/2+.03),(.022,.022,h),sc)
    if cam: k.box((w*.22,d*.10,H+t*.92),(.055,.055,.16),'brick')
    nf=max(2,int(w/.19)); fl=max(1,int(h/.24))
    for p in range(fl):
        z=.03+h*(p+.55)/fl
        for i in range(nf):
            x=-w/2+w*(i+.5)/nf
            for q in(1,-1):
                if p==0 and q==1 and i==nf//2: k.box((x,-d/2-.004,.03+.085),(.085,.012,.17),sc); k.box((x,-d/2-.010,.03+.080),(.060,.008,.15),'verdef'); continue
                m_='litk' if R.random()<.62 else 'glass'; y=-q*(d/2+.003); k.box((x,y,z),(.092,.012,.122),sc); k.box((x,y-q*.005,z),(.070,.008,.100),m_); k.box((x,y-q*.010,z),(.007,.006,.10),sc); k.box((x,y-q*.010,z+.012),(.070,.006,.007),sc)
        for s_ in(1,-1): k.box((s_*(w/2+.003),0,z),(.012,.092,.122),sc); k.box((s_*(w/2+.008),0,z),(.008,.070,.100),'litk' if R.random()<.6 else 'glass')
    return k.mesh('casa')
CS=[casa(.95,.62,.46,'rossof'),casa(.80,.60,.42,'giallof'),casa(1.15,.66,.50,'verdef'),casa(.78,.58,.44,'azzf'),casa(1.0,.62,.48,'rossof'),casa(.88,.62,.44,'giallof')]
PC=[]
for j,y in enumerate((3.05,4.05,5.05)):
    x=-7.9+.35*j; i=j*2
    while x<7.9: PC.append((x,y+RM_.uniform(-.06,.06),i%6)); x+=1.42+RM_.uniform(-.06,.10); i+=1
for x,y,i in PC: grp('paese',ist(CS[i],(x,y,float(hh(x,y))-.01),(0,0,RM_.uniform(-.05,.05))))
for x,y,i in [(-7.4+1.5*i,-2.75-(i%2)*.10,(i*5+1)%6) for i in range(11)]: grp('paesefronte',ist(CS[i],(x,y,0),(0,0,math.pi+RM_.uniform(-.05,.05))))
for i in range(70):
    x,y=RM_.uniform(-XB+.2,XB-.2),RM_.choice([2.48,3.62,4.62,5.7,6.4])+RM_.uniform(-.08,.08); 
    if all(abs(x-a)>.62 or abs(y-b)>.42 for a,b,_ in PC): grp('alberi',ist(BET[i%3],(x,y,float(hh(x,y))),(0,0,RM_.uniform(0,6)),RM_.uniform(1.1,1.7)))
# ---- montagna della miniera, a gradoni, con torre
k=Mk(); xm,ym=-3.6,6.6
for i in range(8): r=2.7-.29*i; z=.17*i; k.lat([(r+.10,z-.12),(r,z+.04),(r-.05,z+.16),(r-.30,z+.17)],'roccia' if i%2 else 'roccia2',(xm,ym,.35),(0,0,.2*i),26,(1.25,.62,1))
[k.palla((xm+1.25*(2.62-.29*i)*math.cos(a),ym+.62*(2.62-.29*i)*math.sin(a),.35+.17*i+.19),.022,'lampm',n=8) for i in range(7) for a in np.arange(-2.9,-.2,.36)]
k.box((xm+.1,ym-.1,2.15),(.55,.42,1.0),'bianco'); k.box((xm+.1,ym-.1,2.68),(.62,.50,.08),'tettok'); [k.box((xm-.08+.18*i,ym-.315,1.85+.2*j),(.10,.01,.10),'litk') for i in range(3) for j in range(4)]; grp('monte',k.obj('miniera'))
# ---- lampioni ai lati della strada (y relativo al bordo)
LMP=[]
for i in range(9):
    for q in(1,-1): k=Mk(); k.asta((0,0,0),(0,0,.62),.009,'dark'); k.asta((0,0,.61),(0,-q*.13,.65),.007,'dark'); k.palla((0,-q*.14,.638),.026,'lampm',(1,1,.7)); o=k.obj('lampione',None,(-7.6+1.9*i,0,.0)); LMP.append((o,q)); grp('lampioni',o)
# ---- cavalcavia che attraversa la strada, a pezzi
VIA=[]; 
for i in range(7):
    k=Mk(); y=-2.1+.7*i; k.box((0,y,.62),(.62,.69,.08),'walk'); [k.box((x,y,.70),(.03,.69,.09),'bianco') for x in(-.29,.29)]
    if i in(1,5): k.box((0,y,.29),(.42,.12,.58),'walk')
    VIA.append(k.obj('cavalcavia',None,(2.3,0,0))); 
grp('viadotto',*VIA)
# ---- la chiesa: pianta quadrata 4x4, falde ripide, abbaini, lanterna. Origine a terra al centro
CH=emp('chiesa'); k=Mk(); 
def qr(p,a): c,s=round(math.cos(a*pi2)),round(math.sin(a*pi2)); return [(x*c-y*s,x*s+y*c,z) for x,y,z in p]
def fr(a,z0,b,z1,mt,sp=0): 
    v=[(-a,-a,z0),(a,-a,z0),(a,a,z0),(-a,a,z0),(-b,-b,z1),(b,-b,z1),(b,b,z1),(-b,b,z1)]; k.add(v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],mt)
def kb(a,c,d,mt,rot=(0,0,0)): P=(CV*np.array(d))@rotm(rot).T+np.array(c); k.add(qr([tuple(p) for p in P],a),CF,mt)
def ka(a,p,q,r,mt): p,q=qr([p,q],a); k.asta(p,q,r,mt,6)
def lancia(a,x,y,z,w,h,mt='litk',ped=0):   # finestra a punta, sul fronte -y
    k.add(qr([(x-w/2-.016,y,z-.016),(x+w/2+.016,y,z-.016),(x+w/2+.016,y,z+h*.72),(x,y,z+h+.03),(x-w/2-.016,y,z+h*.72)],a),[(0,1,2,3,4)],'bianco'); k.add(qr([(x-w/2,y-.008,z),(x+w/2,y-.008,z),(x+w/2,y-.008,z+h*.72),(x,y-.008,z+h),(x-w/2,y-.008,z+h*.72)],a),[(0,1,2,3,4)],mt); kb(a,(x,y-.011,z+h*.45),(.010,.006,h*.9),'bianco'); [kb(a,(x,y-.011,z+h*f),(w,.006,.008),'bianco') for f in(.25,.5,.72)]
def fronte(a,y,w,zb,za,yb,ecc=.10):   # timpano con falde: fronte a -y, larghezza 2w, gronda zb, colmo za, fino a yb
    k.add(qr([(-w,-y,zb),(w,-y,zb),(0,-y,za)],a),[(0,1,2)],'scand'); ex=ecc*w/(za-zb); T_=.045
    for q in(1,-1):
        A_=[(q*(w+ecc*.6),-y-.09,zb-ecc*.6*(za-zb)/w),(0,-y-.09,za),(0,-yb,za),(q*(w+ecc*.6),-yb,zb-ecc*.6*(za-zb)/w)]; B_=[(x,yy,z+T_) for x,yy,z in A_]; k.add(qr(A_+B_,a),[(4,5,6,7),(3,2,1,0),(0,1,5,4),(2,3,7,6),(3,0,4,7)] if q<0 else [(7,6,5,4),(0,1,2,3),(4,5,1,0),(6,7,3,2),(7,4,0,3)],'scand'); ka(a,(q*(w+ecc*.6),-y-.095,zb-ecc*.6*(za-zb)/w+.01),(0,-y-.095,za+.02),.020,'bianco')
k.box((0,0,.03),(3.86,3.86,.10),'walk'); fr(1.88,.06,1.86,.50,'scand'); fr(2.04,.42,1.20,1.50,'scand'); fr(1.20,1.45,1.18,1.76,'scand'); fr(1.34,1.70,.46,2.66,'scand'); fr(.44,2.6,.42,2.90,'scand'); fr(.54,2.86,.015,3.48,'scand')
for a in range(4):
    kb(a,(0,-1.92,.30),(2.0,.14,.50),'scand'); fronte(a,1.98,1.02,.50,1.86,.85)
    for x,h in((-.42,.42),(-.21,.66),(0,.82),(.21,.66),(.42,.42)): lancia(a,x,-1.99,.56,.135,h)
    [lancia(a,x,-1.995,.14,.12,.27) for x in((-.8,-.56,.56,.8) if a==0 else (-.8,-.5,-.17,.17,.5,.8))]; [lancia(a,x,-1.89,.13,.11,.27) for x in(-1.60,-1.30,1.30,1.60)]
    if a==0: kb(a,(0,-2.02,.24),(.62,.10,.42),'bianco'); [kb(a,(x,-2.075,.22),(.22,.012,.34),'verdef') for x in(-.125,.125)]; [kb(a,(0,-2.10-.05*i,.105-.04*i),(.8+.1*i,.10,.04),'walk') for i in range(2)]
    for x in(-1.34,1.34):   # abbaini sulla falda bassa
        kb(a,(x,-1.62,.86),(.30,.36,.26),'scand'); lancia(a,x,-1.803,.78,.15,.20); [k.add(qr([(x+q*.21,-1.86,.96),(x,-1.86,1.16),(x,-1.25,1.16),(x+q*.21,-1.25,.96),(x+q*.21,-1.86,.99),(x,-1.86,1.19),(x,-1.25,1.19),(x+q*.21,-1.25,.99)],a),[(4,5,6,7),(3,2,1,0),(0,1,5,4),(3,0,4,7)],'scand') for q in(1,-1)]; k.add(qr([(x-.15,-1.80,.98),(x+.15,-1.80,.98),(x,-1.80,1.14)],a),[(0,1,2)],'scand')
    [lancia(a,x,-1.205,1.52,.10,.20) for x in(-1.0,-.80,.80,1.0)]; kb(a,(0,-1.20,1.66),(1.0,.12,.30),'scand'); fronte(a,1.27,.54,1.78,2.52,.4,.08); [lancia(a,x,-1.28,1.56,.11,h) for x,h in((-.30,.34),(-.15,.52),(0,.66),(.15,.52),(.30,.34))]
    [lancia(a,x,-.435,2.68,.10,.18) for x in(-.26,-.09,.09,.26)]
    for x,y,z in((-1.22,-1.36,1.74),(-.74,-1.36,1.74),(.74,-1.36,1.74)): p=qr([(x,y,z)],a)[0]; k.lat([(1e-4,0),(.045,0),(.040,.05),(.022,.13),(.024,.17),(.030,.20),(.018,.235),(1e-4,.24)],'gold',p,n=12); k.palla((p[0],p[1],p[2]+.262),.026,'gold',n=10)
k.asta((0,0,3.45),(0,0,3.78),.014,'gold'); k.asta((-.085,0,3.68),(.085,0,3.68),.012,'gold'); k.palla((0,0,3.47),.035,'gold'); k.obj('corpo chiesa',CH)
grp('chiesa',*tutti(CH))
# ---- due carrelli, 28 assi x 4 ruote ciascuno = 224 ruote, e travi
CR=emp('carrelli'); k=Mk(); HR=.30; me=None; w=Mk(); w.lat([(.018,-.013),(.036,-.014),(.040,-.009),(.040,.009),(.036,.014),(.018,.013)],'gomma',rot=(pi2,0,0),n=20); w.cil(.020,.022,'bianco',(0,.011,0),(pi2,0,0),12); w.box((0,0,.0),(.030,.030,.006),'dark'); WM=w.mesh('ruotina'); RT=[]
for q in(1,-1):
    y=q*.95; k.box((0,y,.150),(3.98,.25,.075),'arancio'); k.box((0,y,.191),(3.98,.255,.010),'dark'); [k.box((x,y-q*0,.150),(.012,.258,.078),'dark') for x in np.arange(-1.9,1.95,.2844)]; k.box((2.09,y,.150),(.22,.24,.11),'dark'); k.palla((2.21,y-.07,.16),.020,'lampm'); k.palla((2.21,y+.07,.16),.020,'lampm')
    for i in range(28):
        x=-1.92+.1422*i; k.box((x,y,.095),(.022,.05,.06),'dark'); k.asta((x,y-.11,.042),(x,y+.11,.042),.007,'dark',6)
        for d in(-.108,-.066,.066,.108): RT.append(ist(WM,(x,y+d,.040),par=CR))
assert len(RT)==224
[k.box((x,0,.222),(.09,3.75,.055),'giallof') for x in np.arange(-1.65,1.7,.55)]; [k.box((0,y,.275),(3.8,.09,.05),'giallof') for y in(-1.7,-.95,-.3,.3,.95,1.7)]; k.obj('carrello',CR); grp('carrelli',*tutti(CR))
LC=area('luce carrelli',(-1.0,-3.0,.55),(0,-.9,.10),.9,110,(1,.84,.64)); LC.visible_glossy=False; LC.data.size_y=.3; grp('lucecar',LC)
k=Mk(); [k.box((x+(.055*(j%2*2-1) if False else 0),y,.02+.036*j),((.34,.10,.034) if j%2 else (.10,.34,.034)),'plank') for x in(-1.6,0,1.6) for y in(-1.72,1.72) for j in range(8)]; grp('cric',k.obj('cataste'))
# ---- case in viaggio su travi e ruote
VG=[]
for i in range(7):
    e=emp('casa in viaggio'); ist(CS[(i*5)%6],(0,0,.185),par=e); k=Mk(); [k.box((0,y,.165),(1.15,.06,.05),'giallof') for y in(-.2,.2)]; k.box((0,0,.115),(1.2,.46,.05),'arancio'); k.obj('pianale',e); rr=[ist(WM,(x,y,.045),par=e,sc=1.12) for x in(-.45,-.33,-.21,.21,.33,.45) for y in(-.2,.2)]; VG.append((e,rr)); grp('viaggio',*tutti(e))
# ---- folla con bandierine
def bandierina():
    k=Mk(); k.asta((.010,.050,.150),(.018,.058,.262),.0028,'bianco',5); k.box((.018,.095,.240),(.003,.074,.046),'bandb'); k.box((.018,.095,.240),(.0045,.074,.009),'bandg'); k.box((.018,.083,.240),(.0045,.009,.046),'bandg'); return k.mesh('bandierina')
add('bandb','azzurro bandiera',(.01,.14,.38),.6); add('bandg','giallo bandiera',(.90,.58,.02),.6); BDM=bandierina(); FOL=[]
def spett(x,y,g,rz): 
    if .55<x<1.75 and -3.25<y<-2.0: return
    o=ist(R.choice(OM),(x,y,float(hh(x,y))),(0,0,rz+R.uniform(-.5,.5)),R.uniform(.9,1.05)); FOL.append((o,o.location.z,R.uniform(0,6),R.uniform(4,8))); grp(g,o)
    if R.random()<.34: b=ist(BDM,par=o); grp(g,b)
for i in range(620): spett(RM_.uniform(-7.8,7.8),2.22+.52*RM_.random()**1.2,'folla',-pi2)
for i in range(620): spett(RM_.uniform(-7.8,7.8),-2.22-.95*RM_.random()**1.2,'folla',pi2)
# il re: una pedina con la corona, senza somiglianza; due guardie
RE=emp('re'); k=Mk(); k.lat([(1e-4,0),(.036,0),(.038,.03),(.032,.10),(.014,.126),(1e-4,.127)],'blue',n=16); k.palla((0,0,.152),.025,'skin'); k.lat([(.020,.168),(.022,.186)],'gold',n=16); [k.asta((.021*math.cos(a),.021*math.sin(a),.182),(.024*math.cos(a),.024*math.sin(a),.204),.0045,'gold',6) for a in np.arange(6)*math.pi/3]; k.box((.0,0,.075),(.070,.012,.012),'gold',(0,.7,0)); k.asta((.012,-.030,.108),(.02,-.045,.055),.008,'blue',6); k.obj('re',RE); BRE=Mk().asta((0,0,0),(0,0,.07),.008,'blue',6).palla((0,0,.075),.010,'skin').obj('braccio re',RE,(.0,.030,.105)); ist(BDM,(.0,.12,-.0),par=RE); k=Mk(); k.box((0,0,-.012),(.40,.62,.05),'red'); k.obj('pedana',RE)
for q in(1,-1): ist(OM[1],(0,q*.20,.012),par=RE); ist(BDM,(0,q*.20,.012),(0,0,0),1.25,RE)
RE.location=(1.1,-2.42,.030); RE.rotation_euler.z=pi2; grp('re',*tutti(RE))
# passante col bastone
PAS=emp('passante'); ist(OM[9],par=PAS); BST=Mk().asta((0,0,0),(0,0,-.115),.0045,'dark',6).obj('bastone',PAS,(.030,-.045,.112)); PAS.scale=(1.25,)*3; grp('passante',*tutti(PAS))
# ---- crepe: strisce nere a zigzag che crescono
def crepa(P,w,asse,piano,gruppo,rami=()):   # P punti 2D; asse 'z' a terra, 'y' su un muro
    seg=[]; n=len(P)
    for (p,q,a,b) in [(P[i],P[i+1],i/n,(i+1)/n) for i in range(n-1)]+list(rami):
        d=np.array(q)-np.array(p); u=np.array([-d[1],d[0]])/np.linalg.norm(d); wa,wb=w*(1-a)**.6*R.uniform(.8,1.2),w*(1-b)**.6; f=lambda c:(c[0],c[1],piano) if asse=='z' else (c[0],piano,c[1])
        me=bpy.data.meshes.new('crepa'); me.from_pydata([f(np.array(p)-u*wa),f(np.array(p)+u*wa),f(np.array(q)+u*wb),f(np.array(q)-u*wb)],[],[(0,1,2,3)]); me.materials.append(M['crepa']); seg.append((ist(me),a)); grp(gruppo,seg[-1][0])
    return seg
def zig(a,b,n,s,seme):
    r=np.random.default_rng(seme); a,b=np.array(a,float),np.array(b,float); u=np.array([-(b-a)[1],(b-a)[0]])/np.linalg.norm(b-a); return [tuple(a+(b-a)*i/n+u*r.uniform(-s,s)*(0<i<n)) for i in range(n+1)]
Z1=zig((-3.2,-.40),(3.6,.34),46,.085,3); R1=[]
for i in(7,15,22,30,38): z_=zig(Z1[i],(Z1[i][0]+.45,Z1[i][1]+(.5 if i%2 else -.5)),7,.04,i); R1+=[(z_[j],z_[j+1],min(.97,i/46+.35+.03*j),min(.98,i/46+.38+.03*j)) for j in range(7)]
CRE=crepa(Z1,.040,'z',.0185,'crepe',R1)
MUR=emp('muro'); MU=(-1.2,-1.55); grp('casacrepa',ist(casa(1.5,.8,.70,'giallof'),(MU[0],MU[1]+.0,0)))
CMU=crepa(zig((MU[0]-.56,.03),(MU[0]-.10,.62),17,.020,9),.013,'y',MU[1]-.4035,'casacrepa')
# ---- sezione della miniera, sulla scrivania davanti
D0=(-1.0,-7.0); SEZ=emp('sezione'); SEZ.location=(D0[0],D0[1],Z); LB=emp('blocco che scende'); LB.parent=SEZ; FB=emp('blocco fermo'); FB.parent=SEZ; HS=2.55
def prisma(P,y0,y1,mt,par,top=None):
    n=len(P); v=[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P]; me=bpy.data.meshes.new('prisma'); me.from_pydata(v,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n)[::-1] for i in range(n)]); me.materials.append(M[mt]); return ist(me,par=par)
# giacimento inclinato: da (−.15,HS) a (.95,.05)
prisma([(-1.75,.02),(.72,.02),(-.42,HS),(-1.75,HS)],-.45,.45,'roccia',LB); prisma([(1.22,.02),(1.75,.02),(1.75,HS),(.08,HS)],-.45,.45,'roccia2',FB); prisma([(.72,.02),(1.22,.02),(.08,HS-.05),(-.42,HS-.05)],-.44,.45,'minerale',SEZ); box('base sezione','base',(D0[0],D0[1],Z+.0),(3.7,1.1,.06),.02); grp('sezione',COL.objects['base sezione'])
for p,x0,x1 in((LB,-1.75,-.42),(FB,.08,1.75)): me=box('prato sezione','prato',((x0+x1)/2,0,HS+.012),(x1-x0,.92,.045),.004); me.parent=p; me=box('terra sezione','terra2',((x0+x1)/2,-.002,HS-.06),(x1-x0,.905,.10),0); me.parent=p
ist(CS[0],(-.98,.05,HS+.03),(0,0,.05),.62,LB); ist(CS[3],(-1.42,.12,HS+.03),(0,0,-.05),.55,LB); ist(BET[0],(-.62,-.2,HS+.03),(0,0,0),.8,LB); ist(CS[1],(.55,.05,HS+.03),(0,0,-.04),.62,FB); ist(CS[2],(1.22,.10,HS+.03),(0,0,.03),.60,FB); ist(BET[1],(.88,-.25,HS+.03),(0,0,0),.9,FB)
GAL=[]
for i in range(7):   # gallerie, dalla piu' alta alla piu' profonda
    z=HS-.36-.315*i; x=.95-(z-.02)*1.14/(HS-.02)+.02; e=emp('galleria'); e.parent=SEZ; e.location=(x,-.452,z); k=Mk(); k.box((.0,0,0),(.86,.012,.125),'crepa'); k.box((0,-.008,-.068),(.90,.020,.012),'ruggine'); [k.palla((-.34+.17*j,-.012,.048),.013,'lampm',n=8) for j in range(5)]
    for j in range(4): k.box((-.24+.15*j,-.020,-.036),(.115,.030,.045),'arancio' if j else 'giallof'); [k.cil(.013,.008,'dark',(-.24+.15*j+s_*.035,-.030,-.055),(pi2,0,0),8) for s_ in(1,-1)]
    k.obj('galleria',e); GAL.append(e)
k=Mk(); k.asta((1.46,-.46,.12),(1.46,-.46,HS),.030,'crepa'); k.box((1.46,-.30,HS+.30),(.22,.24,.56),'bianco'); k.box((1.46,-.30,HS+.60),(.26,.28,.04),'tettok'); [k.box((1.46,-.424,HS+.18+.13*j),(.10,.008,.06),'litk') for j in range(3)]; k.obj('pozzo',SEZ); GAB=Mk().box((0,0,0),(.050,.020,.085),'lampm').obj('gabbia',SEZ,(1.46,-.492,1))
grp('sezione',*tutti(SEZ)); LS=area('luce sezione',(D0[0]-2.0,D0[1]-3.0,Z+4.2),(D0[0],D0[1],Z+1.4),1.4,150,(1,.86,.70)); LS.visible_glossy=False; grp('sezione',LS)
# ---- spiazzo vuoto: basamento di pietra e gradini
VUO=emp('vuoto'); k=Mk(); [k.box(((x),y,.03),(.36,.20,.10),'walk') for x in np.arange(-1.8,1.9,.40) for y in(-1.9,1.9)]; [k.box((x,(y),.03),(.20,.36,.10),'walk') for x in(-1.9,1.9) for y in np.arange(-1.5,1.6,.40)]; [k.box((0,-2.08-.10*i,.055-.03*i),(.9+.1*i,.12,.05),'walk') for i in range(3)]; k.obj('basamento',VUO); grp('vuoto',*tutti(VUO))
# ---- neve che cade
add('fiocco','fiocchi',(.9,.93,.98),.8,emit=.25); fm=Mk().palla((0,0,0),.012,'fiocco',n=8).mesh('fiocco'); FI=[(ist(fm),RM_.uniform(-1,1,3),RM_.uniform(.6,1.4)) for _ in range(420)]; grp('neve',*[o for o,_,_ in FI])
def scena(t=0,gruppi=('paese','alberi','monte','lampioni'),neve=0,largo=1,chiesa=None,quota=0,carr=0,dx=0,crepe=None,muro=None,scava=0,viaggio=None,passo=None,agita=1,sera=0,via=0,salto=None,centro=(0,0,1.5),nastro=True,vuoto=(0,3.0)):
    for n,os_ in GR.items():
        for o in os_: o.hide_render=n not in gruppi
    if neve>.5 and 'erba' in GR: 
        for o in GR['erba']: o.hide_render=True
    for v,f in NV: v.outputs[0].default_value=neve*f
    w=.9+1.5*largo; STR.scale.y=w; VUO.location=(*vuoto,0)
    for o in(STR,RIG,*BOR): o.hide_render=not nastro
    for o,q in zip(BOR,(1,-1)): o.location.y=q*(w/2+.01)
    for o,q in LMP: o.location.y=q*(w/2+.13)
    for i,o in enumerate(VIA): x=sm((via*1.7-abs(i-3)*.12)/.9); o.location=(2.3,0,3.4*x*x); o.rotation_euler=(.35*x*(i-3)/3,.2*x,0); o.hide_render=o.hide_render or x>=.999
    if chiesa is not None:   # posizione x,y; quota: altezza sopra il suolo (carrelli = .30)
        CH.location=(chiesa[0],chiesa[1],quota+.0025*math.sin(t*3.1)*(quota>.25)); CR.location=(chiesa[0]+carr,chiesa[1],0)
        for o in RT: o.rotation_euler.y=dx/.040
    if crepe is not None: [setattr(o,'hide_render',o.hide_render or a>crepe) for o,a in CRE]
    if muro is not None: [setattr(o,'hide_render',a>muro) for o,a in CMU]
    if 'sezione' in gruppi:
        s=sm(scava); g=.30*s; LB.location=(.13*s-.06*s,0,-g*.55); LB.rotation_euler=(0,.075*s*-1,0); GAB.location.z=.3+1.0*(1+math.sin(t*1.3))
        for i,e in enumerate(GAL): x=sm((scava*8.2-i)/1.0); e.scale=(max(.001,x),1,max(.001,x)); e.location.x=.95-(e.location.z-.02)*1.14/(HS-.02)+.02
    if viaggio is not None:
        for i,(e,rr) in enumerate(VG): x=viaggio-1.62*i; e.location=(x,0,0); [setattr(o.rotation_euler,'y',x/.05) for o in rr]; [setattr(o,'hide_render',o.hide_render or abs(x)>XB-.7) for o in tutti(e)]
    if salto is not None:   # case del paese che si alzano e atterrano piu' in la'
        for i,o in enumerate(GR['paese']):
            if not hasattr(scena,'P0'): scena.P0=[tuple(p.location) for p in GR['paese']]
            x0,y0,z0=scena.P0[i]; f=max(0,min(1,(salto-.05-.10*((i*.618)%1)*6)/.42)); e_=sm(f); o.location=(x0+2.8*e_,y0,z0+.85*math.sin(math.pi*e_)); o.rotation_euler.x=.12*math.sin(2*math.pi*e_); o.hide_render=o.hide_render or o.location.x>XB-.6
    elif hasattr(scena,'P0'):
        for o,p in zip(GR['paese'],scena.P0): o.location=p; o.rotation_euler.x=0
    if passo is not None: PAS.location=(passo,-2.24,.016+.010*abs(math.sin(t*7))); PAS.rotation_euler=(.05*math.sin(t*7),0,0); BST.rotation_euler=(0,.45*math.sin(t*7),0)
    BRE.rotation_euler=(-.55-.35*math.sin(t*6),.2,0)
    for o,z,p,q in FOL:
        if not o.hide_render: o.location.z=z+agita*.014*abs(math.sin(t*q*.5+p)); o.rotation_euler.x=.06*agita*math.sin(t*q*.4+p)
    if 'neve' in gruppi:
        for o,p,v in FI: o.location=(centro[0]+p[0]*4+.15*math.sin(t*.8+p[1]*9),centro[1]+p[1]*4,centro[2]+2.2*(1-(((p[2]+1)/2+t*.16*v)%1)*2))
    em.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.6*(1-.85*sera)
    LC.location.x=(chiesa[0] if chiesa else 0)-.6; LL.data.energy=1500*(1-.74*sera); LF.data.energy=2100*(1-.52*sera); LR.data.energy=560*(1-.70*sera); LL.data.color=(1,.76-.14*sera,.52-.18*sera); LF.data.color=(.50,.67,1) if neve<.5 else (.45,.62,1)
