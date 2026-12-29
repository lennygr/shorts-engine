# kit: modelli in un solo oggetto con piu' materiali, terreno, treni, omini, ovatta (fumo), detriti. Riusabile da ogni set
from base import *
def emp(n): o=bpy.data.objects.new(n,None); COL.objects.link(o); return o
def tx_(s,size,loc,rot,mt,ex=.004,par=None):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ex; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(M[mt]); o=bpy.data.objects.new('t',c); COL.objects.link(o); o.location=loc; o.rotation_euler=rot; o.parent=par; return o
def rotm(r): return np.array(Euler(r).to_matrix())
class Mk:
    def __init__(s): s.v=[]; s.f=[]; s.m=[]; s.n=0; s.mt=[]
    def add(s,v,f,mt):
        if mt not in s.mt: s.mt.append(mt)
        v=np.asarray(v,float); s.v.append(v); s.f+=[tuple(int(i)+s.n for i in q) for q in f]; s.m+=[s.mt.index(mt)]*len(f); s.n+=len(v); return s
    def box(s,c,d,mt,rot=(0,0,0)): return s.add((CV*np.array(d))@rotm(rot).T+np.array(c),CF,mt)
    def lat(s,pts,mt,loc=(0,0,0),rot=(0,0,0),n=20,sc=(1,1,1)):
        v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in pts for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pts)-1) for i in range(n)]
        return s.add((np.array(v)*np.array(sc))@rotm(rot).T+np.array(loc),f,mt)
    def cil(s,r,h,mt,loc,rot=(0,0,0),n=20): e=min(r,h)*.1; return s.lat([(1e-4,0),(r-e,0),(r,e),(r,h-e),(r-e,h),(1e-4,h)],mt,loc,rot,n)
    def asta(s,a,b,r,mt,n=8): a,b=Vector(a),Vector(b); d=b-a; return s.cil(r,d.length,mt,a,d.to_track_quat('Z','Y').to_euler(),n)
    def palla(s,c,r,mt,sc=(1,1,1),rot=(0,0,0),n=14): return s.lat([(max(1e-4,r*math.sin(a)),-r*math.cos(a)) for a in np.linspace(0,math.pi,9)],mt,c,rot,n,sc)
    def mesh(s,name):
        me=bpy.data.meshes.new(name); me.from_pydata(np.vstack(s.v).tolist(),[],s.f)
        for q in s.mt: me.materials.append(M[q])
        me.polygons.foreach_set('material_index',s.m); me.shade_smooth(); me.set_sharp_from_angle(angle=.7); return me
    def obj(s,name,par=None,loc=(0,0,0),rot=(0,0,0),bev=0): 
        o=ist(s.mesh(name),loc,rot,1,par)
        if bev: x=o.modifiers.new('b','BEVEL'); x.width=bev; x.segments=2; x.limit_method='ANGLE'
        return o
def ist(me,loc=(0,0,0),rot=(0,0,0),sc=1,par=None): o=bpy.data.objects.new(me.name,me); COL.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(sc,sc,sc) if not hasattr(sc,'__len__') else sc; o.parent=par; return o
def add(name,*a,**k): 
    if name not in M: M[name]=mat(*a,**k)
add('skin','legno chiaro',(.55,.36,.21),.5); add('dirt','terra',(.13,.082,.047),.95,bump=.8,bscale=22,var=.45); add('gold','oro',(.85,.60,.22),.24,1); add('white','calce',(.70,.66,.58),.65)
add('ovatta','ovatta',(.86,.84,.80),1,bump=.7,bscale=16); add('ovattag','ovatta grigia',(.56,.52,.47),1,bump=.7,bscale=16)
add('nerof','nero fumo',(.022,.023,.026),.38,.35,bump=.08,bscale=30); add('verdel','verde locomotiva',(.022,.17,.085),.28,coat=.7); add('rossol','rosso locomotiva',(.42,.030,.018),.28,coat=.7); add('blul','blu locomotiva',(.03,.07,.17),.28,coat=.7)
add('carbone','carbone',(.018,.018,.02),.45,bump=1,bscale=40); add('ruggine','ruggine',(.17,.065,.03),.8,.3,var=.4); add('faro','faro',(1,.80,.48),.3,emit=5); add('ocra','assito ocra',(.50,.33,.13),.65); add('ros','assito rosso',(.33,.075,.05),.65,var=.2,bscale=8); add('azz','assito azzurro',(.17,.27,.31),.65)
for m_ in('ovatta','ovattag'): b_=M[m_].node_tree.nodes['Principled BSDF']; b_.inputs['Subsurface Weight'].default_value=.35; b_.inputs['Subsurface Radius'].default_value=(.08,.08,.08); b_.inputs['Subsurface Scale'].default_value=.4
def stanza_chiusa():   # pareti laterali e di fondo visibili solo alla camera
    L_=[box('parete lato','wall',(x,-2,8),(.3,44,30)) for x in(-29,29)]+[box('parete fondo','wall',(0,-23,8),(60,.3,30))]; L_.append(box('soffitto','wall',(0,-2,23),(60,44,.3)))
    for o in L_: o.visible_diffuse=o.visible_glossy=o.visible_shadow=o.visible_transmission=False
def fuoco():   # giallo al centro, arancio e rosso ai bordi, venature scure
    m,t,b=nt('fuoco'); L=t.links.new; w=t.nodes.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.5; tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.6; n.inputs['Detail'].default_value=6; L(tc.outputs['Object'],n.inputs['Vector']); a=t.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=1.5; L(n.outputs[0],a.inputs[0]); q=t.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=.8; q.inputs[2].default_value=-.62; L(w.outputs['Facing'],q.inputs[0]); L(q.outputs[0],a.inputs[2])
    r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(1.0,.50,.08,1); e[1].position=.95; e[1].color=(.05,.008,.002,1); x=e.new(.30); x.color=(1.0,.20,.012,1); x=e.new(.60); x.color=(.50,.045,.004,1); L(a.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.5; b.inputs['Base Color'].default_value=(.02,.01,.008,1); b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0; return m
M['fuoco']=fuoco()
# ---- ruota a raggi, asse y, centro nell'origine
def ruota(r,raggi=12,mt='nerof',mr=None):
    k=Mk(); k.lat([(r*.84,-.010),(r,-.012),(r,.012),(r*.84,.010),(r*.84,-.010)],'acciaioc',rot=(math.pi/2,0,0),n=36); k.cil(r*.20,.034,mr or mt,(0,.017,0),(math.pi/2,0,0),16)
    for i in range(raggi): a=2*math.pi*i/raggi; k.box((math.sin(a)*r*.52,0,math.cos(a)*r*.52),(r*.075,.010,r*.70),mr or mt,(0,a,0))
    return k.mesh('ruota')
add('acciaioc','acciaio cerchi',(.42,.43,.44),.28,.9)
RM={}
def rmesh(r,n,mr): return RM.setdefault((r,n,mr),ruota(r,n,'nerof',mr))
class Loco:   # punta del respingente nell'origine, guarda verso +x, piano del ferro z=0
    def __init__(s,col,num,ruote='rossol'):
        s.e=emp('loco'); s.t=emp('tender'); s.R=[]; pi2=math.pi/2
        k=Mk(); k.box((-.52,0,.105),(.80,.10,.035),'nerof'); k.box((-.135,0,.095),(.028,.27,.045),'rossol')
        for y in np.linspace(-.115,.115,11): k.asta((-.125,y*.96,.078),(-.012-abs(y)*.75,y*1.08,.014),.0048,'rossol',6)
        for q in(1,-1): k.asta((-.008,0,.014),(-.10,q*.128,.014),.006,'rossol',6); k.cil(.036,.15,col,(-.36,q*.118,.088),(0,pi2,0)); k.cil(.041,.012,'brass',(-.368,q*.118,.088),(0,pi2,0)); k.cil(.041,.012,'brass',(-.216,q*.118,.088),(0,pi2,0)); k.box((-.29,q*.112,.135),(.10,.05,.04),col); k.box((-.56,q*.125,.172),(.62,.045,.010),'plank'); k.box((-.56,q*.1485,.170),(.62,.003,.016),'brass')
        k.asta((-.06,0,.085),(-.13,0,.09),.010,'nerof'); s.tel=k.obj('telaio',s.e)
        k=Mk(); k.lat([(1e-4,0),(.062,0),(.076,.006),(.078,.16),(.074,.165),(.074,.16)],'nerof',(-.312,0,.240),(0,pi2,0),32); k.lat([(1e-4,.012),(.030,.010),(.056,.0),(.062,-.004)],'nerof',(-.147,0,.240),(0,pi2,0),32); k.cil(.012,.012,'brass',(-.14,0,.24),(0,pi2,0))
        k.lat([(.072,0),(.072,.50)],col,(-.81,0,.240),(0,pi2,0),32); k.lat([(.088,0),(.088,.17),(.072,.20)],col,(-.86,0,.240),(0,pi2,0),32)
        for x in(-.32,-.44,-.57,-.70): k.lat([(.0735,-.005),(.0755,-.004),(.0755,.004),(.0735,.005)],'brass',(x,0,.240),(0,pi2,0),32)
        k.lat([(.036,0),(.026,.02),(.024,.10),(.030,.115),(.066,.175),(.068,.185),(.040,.225),(.036,.228),(.030,.21),(1e-4,.20)],'nerof',(-.235,0,.305),n=28); k.lat([(.0675,.176),(.0695,.180),(.0675,.186)],'brass',(-.235,0,.305),n=28)
        for x,h in((-.40,.075),(-.66,.090)): k.lat([(.046,0),(.040,.012),(.036,.02),(.036,h*.72),(.043,h*.74),(.043,h*.80),(.030,h),(.010,h+.012),(1e-4,h+.014)],'brass' if h>.08 else col,(x,0,.302),n=24)
        k.asta((-.53,-.026,.30),(-.53,-.026,.375),.004,'brass'); k.asta((-.53,.026,.30),(-.53,.026,.375),.004,'brass'); k.lat([(.026,0),(.022,.008),(.016,.03),(.006,.040),(1e-4,.041)],'brass',(-.53,0,.335),n=18)
        k.box((-.165,0,.330),(.05,.07,.012),'nerof'); k.box((-.170,0,.372),(.062,.066,.072),col); k.box((-.172,0,.413),(.052,.05,.012),'brass'); k.cil(.028,.006,'faro',(-.141,0,.372),(0,pi2,0),24); k.lat([(.028,0),(.032,.001),(.032,.008),(.028,.008)],'brass',(-.142,0,.372),(0,pi2,0),24)
        # cabina
        for q in(1,-1):
            k.box((-.91,q*.132,.225),(.20,.010,.13),col); k.box((-.91,q*.132,.402),(.20,.010,.030),col)
            for x in(-1.005,-.91,-.815): k.box((x,q*.132,.34),(.014,.012,.11),col)
            k.box((-.91,q*.1385,.225),(.15,.002,.085),'brass'); k.box((-.91,q*.1392,.225),(.142,.002,.077),col)
        k.box((-.812,0,.225),(.010,.26,.13),col); k.box((-.812,0,.402),(.010,.26,.030),col); k.box((-.90,0,.165),(.24,.26,.012),'plank'); 
        for y in(-.115,0,.115): k.box((-.812,y,.34),(.010,.016,.12),col)
        for i,z,w in((0,.424,.31),(1,.434,.24),(2,.442,.14)): k.box((-.915,0,z),(.27,w,.012),'nerof')
        for q in(1,-1): k.asta((-.32,q*.082,.268),(-.81,q*.090,.268),.0035,'brass')
        s.cal=k.obj('caldaia',s.e,bev=.0018)
        s.ruote=[(ist(rmesh(.085,14,ruote),(x,q*.072,.085),(0,0,0),1,s.e),.085) for x in(-.60,-.79) for q in(1,-1)]+[(ist(rmesh(.042,8,ruote),(x,q*.072,.042),(0,0,0),1,s.e),.042) for x in(-.225,-.35) for q in(1,-1)]
        k=Mk(); k.box((-.095,0,0),(.225,.010,.016),'acciaioc'); [k.cil(.013,.014,'acciaioc',(x,.007,0),(pi2,0,0),12) for x in(0,-.19)]; me=k.mesh('biella'); s.bi=[ist(me,par=s.e) for _ in(1,-1)]
        k=Mk(); k.box((.15,0,0),(.32,.008,.012),'acciaioc'); me=k.mesh('biella motrice'); s.bm=[ist(me,par=s.e) for _ in(1,-1)]
        s.num=[tx_(num,.055,(-.91,-.1408,.225),(pi2,0,0),'gold',.001,s.e),tx_(num,.055,(-.91,.1408,.225),(pi2,0,math.pi),'gold',.001,s.e)]
        # tender
        k=Mk(); k.box((-.215,0,.088),(.42,.20,.024),'nerof'); k.box((-.215,0,.175),(.40,.255,.15),col); k.box((-.215,0,.254),(.41,.268,.012),'brass')
        for q in(1,-1): k.box((-.215,q*.129,.175),(.35,.002,.105),'brass'); k.box((-.215,q*.1297,.175),(.340,.002,.095),col)
        for i in range(46): k.box((R.uniform(-.38,-.05),R.uniform(-.10,.10),.262+.045*R.random()**.7),(R.uniform(.03,.06),R.uniform(.03,.06),R.uniform(.03,.05)),'carbone',(R.uniform(0,3),R.uniform(0,3),R.uniform(0,3)))
        s.tt=k.obj('tender',s.t,bev=.0015); s.ruote+=[(ist(rmesh(.042,8,ruote),(x,q*.072,.042),(0,0,0),1,s.t),.042) for x in(-.09,-.17,-.27,-.35) for q in(1,-1)]
        tx_('M K & T',.052,(-.215,-.1310,.175),(pi2,0,0),'gold',.001,s.t); s.tutti=[s.tel,s.cal,s.tt]
    def posa(s,x,y,z,verso,dx,extra=(0,0,0),pitch=0,yaw=0):   # dx: strada percorsa (per le ruote)
        rz=0 if verso>0 else math.pi; s.e.location=(x+extra[0],y+extra[1],z+extra[2]); s.e.rotation_euler=(0,-pitch,rz+yaw); a=dx/.085
        for o,r in s.ruote: o.rotation_euler.y=dx/r
        for o,q in zip(s.bi,(1,-1)): f=a+(0 if q>0 else math.pi/2); px,pz=.046*math.sin(f),.046*math.cos(f); o.location=(-.60+px,q*.096,.085+pz)
        for o,q in zip(s.bm,(1,-1)): f=a+(0 if q>0 else math.pi/2); px,pz=.046*math.sin(f),.046*math.cos(f); o.location=(-.60+px,q*.108,.085+pz); o.rotation_euler.y=math.asin((pz)/.32)
def coda(l,x,y,z,verso,pitch=0,yaw=0,ex=(0,0,0)): l.t.location=(x+ex[0],y+ex[1],z+ex[2]); l.t.rotation_euler=(0,-pitch,(0 if verso>0 else math.pi)+yaw)
def vagone(col,testo=None,finestre=False,gente=0,tmt='white'):   # centro in x=0, lungo .92
    e=emp('vagone'); k=Mk(); pi2=math.pi/2; k.box((0,0,.090),(.88,.20,.026),'nerof'); H=.27 if not finestre else .25
    k.box((0,0,.103+H/2),(.84,.27,H),col)
    if finestre:
        for i in range(9):
            for q in(1,-1): k.box((-.36+.09*i,q*.136,.275),(.055,.006,.085),'litv'); k.box((-.36+.09*i,q*.139,.228),(.066,.010,.008),'brass')
        for q in(1,-1): k.box((0,q*.137,.165),(.84,.006,.006),'brass'); k.box((0,q*.137,.335),(.84,.006,.012),'brass')
    else:
        for i in range(22):
            for q in(1,-1): k.box((-.41+.039*i,q*.1355,.103+H/2),(.004,.004,H),'nerof')
        for q in(1,-1): k.box((0,q*.139,.105+H/2),(.20,.008,H*.92),col); k.box((0,q*.141,.105+H*.93),(.42,.010,.012),'nerof'); [k.box((s_*.415,q*.138,.103+H/2),(.012,.008,H),'nerof') for s_ in(1,-1)]
    z=.103+H; k.add([(-.44,-.15,z),(.44,-.15,z),(.44,.15,z),(-.44,.15,z),(-.44,0,z+.040),(.44,0,z+.040),(-.44,-.15,z-.012),(.44,-.15,z-.012),(.44,.15,z-.012),(-.44,.15,z-.012)],[(0,1,5,4),(2,3,4,5),(6,7,1,0),(8,9,3,2),(0,4,3),(1,2,5),(9,8,7,6),(7,8,2,1),(9,6,0,3)],'roof'); k.box((0,0,z+.046),(.86,.045,.008),'plank')
    for s_ in(1,-1): k.box((s_*.30,0,.05),(.20,.165,.022),'nerof'); k.asta((s_*.43,0,.085),(s_*.475,0,.085),.010,'nerof')
    o=k.obj('vagone',e); ruote=[(ist(rmesh(.040,8,'nerof'),(x,q*.072,.040),(0,0,0),1,e),.040) for x in(-.355,-.245,.245,.355) for q in(1,-1)]
    if testo:
        for q in(1,-1): tx_(testo,min(.105,1.12/len(testo)),(0,-q*.1445,.24),(pi2,0,0 if q>0 else math.pi),tmt,.0015,e)
    for i in range(gente): ist(R.choice(OM),(-.40+.80*(i+.5)/gente+R.uniform(-.02,.02),R.choice([-.045,.045,0]),z+.028),(0,0,R.uniform(0,6)),.92,e)
    return e,ruote
M['litv']=mat('finestrini',(1,.66,.32),.4,emit=1.6)
# ---- omini in un pezzo solo
def omesh(mt,donna=False,capp='dark',braccia=0,testa=True):
    k=Mk(); k.lat([(1e-4,0),(.040,0),(.043,.012),(.020,.085),(.016,.112),(1e-4,.115)] if donna else [(1e-4,0),(.027,0),(.030,.03),(.026,.095),(.012,.114),(1e-4,.115)],mt,n=14); k.palla((0,0,.137),.022,'skin',n=12)
    if capp: k.lat([(1e-4,0),(.034,0),(.034,.005),(.018,.006),(.017,.034 if not donna else .016),(1e-4,.035 if not donna else .018)],capp,(0,0,.150),n=14)
    if braccia==1: [k.asta((0,q*.024,.10),(.020,q*.052,.165),.0065,mt,6) for q in(1,-1)]
    if braccia==2: k.asta((0,.024,.10),(.012,.040,.17),.0065,mt,6); k.asta((0,-.024,.10),(.004,-.034,.045),.0065,mt,6)
    if not braccia: [k.asta((0,q*.022,.10),(.006,q*.036,.045),.0065,mt,6) for q in(1,-1)]
    return k.mesh('omino')
OM=[omesh(a,b,c,d) for a,b,c,d in(('blue',0,'dark',0),('dark',0,'dark',2),('red',1,'cream',0),('cream',1,'ocra',0),('green',0,'ocra',0),('ocra',0,'dark',1),('ros',0,'cream',0),('azz',1,'white',2),('white',1,'red',0),('plank',0,'dark',0),('white',0,'ocra',1),('blue',1,'cream',1))]
OPER=[omesh(a,0,'ocra',d) for a,d in(('blue',1),('azz',2),('white',1),('ros',2))]
CAPP=[]
for c_,q in(('dark',.034),('cream',.018),('ocra',.026),('white',.034)): k=Mk(); k.lat([(1e-4,0),(.040,0),(.040,.005),(.020,.007),(.019,q),(1e-4,q+.002)],c_,n=20); k.lat([(.0205,.008),(.0205,.013)],'red',n=20); CAPP.append(k.mesh('cappello'))
# ---- ovatta: sfere gonfie, per fumo e vapore da modellismo
def batuffolo(seed,mt):
    import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=4,radius=1); g=np.random.default_rng(seed); A=[(g.normal(size=3),g.uniform(0,6)) for _ in range(9)]; C=[(lambda v:v/np.linalg.norm(v))(g.normal(size=3)) for _ in range(16)]
    for v in b.verts: p=np.array(v.co); d=max(float(p@c) for c in C); r=.80+.42*max(0,d-.80)/.20+.035*sum(math.sin(3.4*float(p@a)+f) for a,f in A)/3; v.co=v.co*r
    me=bpy.data.meshes.new('ovatta'); b.to_mesh(me); b.free(); me.materials.append(M[mt]); me.shade_smooth(); return me
OVB=[batuffolo(i,'ovatta') for i in range(4)]; OVG=[batuffolo(10+i,'ovattag') for i in range(3)]
def detriti(n,seme=5):
    k=[]; a=Mk().box((0,0,0),(.16,.030,.010),'plank'); b=Mk().box((0,0,0),(.09,.022,.008),'ros'); c=Mk().cil(.011,.10,'ruggine',(0,0,-.05)); d=Mk().box((0,0,0),(.07,.055,.006),'nerof',(0,.2,0)); e=Mk().cil(.010,.02,'acciaioc',(0,0,0),n=6); f=Mk().cil(.016,.007,'acciaioc',(0,0,0),n=6).cil(.008,.035,'acciaioc',(0,0,-.03)); g=Mk().lat([(.05,0),(.055,.004),(.055,.05),(.05,.054)],'brass',n=18)
    ms=[q.mesh('detrito') for q in(a,b,c,d,e,f,g)]+[rmesh(.040,8,'nerof')]; r=random.Random(seme); return [(ist(ms[i%8]),r) for i in range(n)]
