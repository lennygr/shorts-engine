import bpy,sys,math,random,time,os,numpy as np
from mathutils import Matrix,Vector,Euler
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pianta import *
QUI=os.path.dirname(os.path.abspath(__file__))
R=random.Random(3)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; COL=S.collection
FPS=24
# ---------- materiali
def nt(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    o=t.nodes.new('ShaderNodeOutputMaterial'); b=t.nodes.new('ShaderNodeBsdfPrincipled'); t.links.new(b.outputs[0],o.inputs[0]); return m,t,b
def mat(name,c,rough=.5,metal=0,coat=0,emit=0,bump=0,bscale=60,var=0):
    m,t,b=nt(name); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=emit
    if bump or var:
        tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bscale; n.inputs['Detail'].default_value=5; t.links.new(tc.outputs['Object'],n.inputs['Vector'])
        if bump:
            bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.01; t.links.new(n.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
        if var:
            r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7
            r.color_ramp.elements[0].color=(*[x*(1-var) for x in c],1); r.color_ramp.elements[1].color=(*[min(1,x*(1+var)) for x in c],1); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Base Color'])
    return m
def wood(name,c0,c1,scale=1.,rough=.38,coat=.3,axis='X'):
    m,t,b=nt(name); tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); s=(.18,2.2,2.2) if axis=='X' else (2.2,.18,2.2)
    mp.inputs['Scale'].default_value=[x*scale for x in s]; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=8; n.inputs['Distortion'].default_value=1.4
    f=t.nodes.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=26; f.inputs['Detail'].default_value=4
    mx=t.nodes.new('ShaderNodeMath'); mx.operation='MULTIPLY_ADD'; mx.inputs[1].default_value=.35
    r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.42; r.color_ramp.elements[1].position=.92; r.color_ramp.elements[0].color=(*c0,1); r.color_ramp.elements[1].color=(*c1,1)
    L=t.links.new; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector']); L(mp.outputs[0],f.inputs['Vector']); L(f.outputs[0],mx.inputs[0]); L(n.outputs[0],mx.inputs[2]); L(mx.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color'])
    bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; bp.inputs['Distance'].default_value=.02; L(mx.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.15; return m
def brick():
    m,t,b=nt('mattoni'); L=t.links.new; g=t.nodes.new('ShaderNodeNewGeometry'); r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'
    pal=[(.30,.085,.05),(.36,.12,.065),(.22,.07,.05),(.42,.20,.11),(.27,.10,.07),(.46,.33,.22),(.33,.10,.055),(.19,.085,.07)]
    e=r.color_ramp.elements
    while len(e)<len(pal): e.new(.5)
    for i,c in enumerate(pal): e[i].position=i/len(pal); e[i].color=(*c,1)
    L(g.outputs['Random Per Island'],r.inputs[0])
    tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); ad=t.nodes.new('ShaderNodeMath'); L(sx.outputs[0],ad.inputs[0]); L(sx.outputs[1],ad.inputs[1])
    cx=t.nodes.new('ShaderNodeCombineXYZ'); L(ad.outputs[0],cx.inputs[0]); L(sx.outputs[2],cx.inputs[1])
    k=t.nodes.new('ShaderNodeTexBrick'); k.inputs['Scale'].default_value=16; k.inputs['Mortar Size'].default_value=.025; k.inputs['Color1'].default_value=(1,1,1,1); k.inputs['Color2'].default_value=(.72,.72,.72,1); k.inputs['Mortar'].default_value=(1.35,1.3,1.2,1); L(cx.outputs[0],k.inputs['Vector'])
    mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.75; L(r.outputs[0],mx.inputs[6]); L(k.outputs[0],mx.inputs[7])
    n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Detail'].default_value=6; L(tc.outputs['Object'],n.inputs['Vector']); r2=t.nodes.new('ShaderNodeValToRGB'); r2.color_ramp.elements[0].color=(.6,.58,.56,1); r2.color_ramp.elements[0].position=.3; r2.color_ramp.elements[1].position=.62; L(n.outputs[0],r2.inputs[0])
    m2=t.nodes.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=.8; L(mx.outputs[2],m2.inputs[6]); L(r2.outputs[0],m2.inputs[7]); L(m2.outputs[2],b.inputs['Base Color'])
    bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.004; bp.invert=True; L(k.outputs['Fac'],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.75; return m
M=dict(brick=brick(),trim=mat('cornici',(.62,.56,.46),.6),roof=mat('tetti',(.055,.055,.06),.85,bump=.3,bscale=40,var=.35),glass=mat('vetri',(.03,.04,.05),.08),lit=mat('vetri accesi',(1,.55,.2),.4,emit=2.2),
 street=mat('strada',(.17,.155,.14),.8,bump=.6,bscale=38,var=.3),walk=mat('marciapiede',(.36,.34,.31),.8,bump=.2,bscale=30,var=.15),steel=mat('acciaio',(.20,.215,.23),.42,.75,bump=.15,bscale=18,var=.35),iron=mat('ferro',(.07,.085,.08),.5,.6),
 desk=wood('noce',(.055,.022,.009),(.21,.092,.036),.45),base=wood('base',(.24,.13,.06),(.42,.25,.12),1.2),plank=wood('assi',(.17,.11,.065),(.36,.25,.15),4,.7,0),brass=mat('ottone',(.75,.48,.18),.25,1),paper=mat('carta',(.78,.72,.60),.8,var=.06,bscale=3),
 wall=mat('muro',(.075,.115,.12),.9),green=mat('smalto',(.012,.075,.055),.18,coat=1),red=mat('rosso',(.34,.03,.02),.45),blue=mat('blu',(.03,.07,.14),.55),cream=mat('ceramica',(.72,.66,.56),.2,coat=.6),coffee=mat('caffe',(.03,.012,.005),.05),dark=mat('nero',(.02,.02,.022),.5),shade=mat('paralume',(1,.72,.4),.5,emit=1.0))
m,t,b=nt('melassa'); M['mol']=m; b.inputs['Base Color'].default_value=(.040,.0125,.0030,1); b.inputs['Roughness'].default_value=.07; b.inputs['IOR'].default_value=1.5; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.03; b.inputs['Subsurface Weight'].default_value=.25; b.inputs['Subsurface Radius'].default_value=(.10,.03,.008); b.inputs['Subsurface Scale'].default_value=.35
tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=7; n.inputs['Detail'].default_value=2; bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.03; t.links.new(tc.outputs['Object'],n.inputs['Vector']); t.links.new(n.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
m,t,b=nt('acqua'); M['water']=m; b.inputs['Base Color'].default_value=(.012,.05,.06,1); b.inputs['Roughness'].default_value=.06; b.inputs['Coat Weight'].default_value=1
tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=3; bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.03; t.links.new(tc.outputs['Object'],n.inputs['Vector']); t.links.new(n.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
m,t,b=nt('acciaio verniciabile'); M['steel']=m; L=t.links.new; g=t.nodes.new('ShaderNodeNewGeometry'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],sp.inputs[0])
n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=16; n.inputs['Detail'].default_value=5; L(g.outputs['Position'],n.inputs['Vector']); n2=t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=5; L(g.outputs['Position'],n2.inputs['Vector'])
PX=t.nodes.new('ShaderNodeValue'); PX.outputs[0].default_value=99
a1=t.nodes.new('ShaderNodeMath'); a1.operation='MULTIPLY_ADD'; a1.inputs[1].default_value=.16; L(n.outputs[0],a1.inputs[0]); L(sp.outputs[0],a1.inputs[2]); a2=t.nodes.new('ShaderNodeMath'); a2.operation='SUBTRACT'; L(PX.outputs[0],a2.inputs[0]); L(a1.outputs[0],a2.inputs[1]); ms=t.nodes.new('ShaderNodeMapRange'); ms.inputs[2].default_value=.02; L(a2.outputs[0],ms.inputs[0])
def rmp(c0,c1,src):
    q=t.nodes.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position=.3; q.color_ramp.elements[1].position=.7; q.color_ramp.elements[0].color=(*c0,1); q.color_ramp.elements[1].color=(*c1,1); L(src,q.inputs[0]); return q
q1=rmp((.17,.20,.23),(.33,.37,.41),n.outputs[0]); q2=rmp((.115,.036,.018),(.21,.070,.033),n2.outputs[0]); mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; L(ms.outputs[0],mx.inputs[0]); L(q1.outputs[0],mx.inputs[6]); L(q2.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs['Base Color'])
mt=t.nodes.new('ShaderNodeMapRange'); mt.inputs[3].default_value=.75; mt.inputs[4].default_value=0; L(ms.outputs[0],mt.inputs[0]); L(mt.outputs[0],b.inputs['Metallic']); b.inputs['Roughness'].default_value=.42; bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.15; bp.inputs['Distance'].default_value=.01; L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
m,t,b=nt('acciottolato'); M['street']=m; L=t.links.new; tc=t.nodes.new('ShaderNodeTexCoord'); vo=t.nodes.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=46; vc=t.nodes.new('ShaderNodeTexVoronoi'); vc.inputs['Scale'].default_value=46
for q in(vo,vc): L(tc.outputs['Object'],q.inputs['Vector'])
rr=t.nodes.new('ShaderNodeValToRGB'); rr.color_ramp.elements[0].color=(.045,.04,.036,1); rr.color_ramp.elements[1].color=(.20,.185,.165,1); rr.color_ramp.elements[1].position=.10; L(vo.outputs['Distance'],rr.inputs[0])
hs=t.nodes.new('ShaderNodeSeparateColor'); L(vc.outputs['Color'],hs.inputs[0]); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.6; mr.inputs[4].default_value=1.3; L(hs.outputs[0],mr.inputs[0]); mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L(rr.outputs[0],mx.inputs[6]); L(mr.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs['Base Color'])
bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.7; bp.inputs['Distance'].default_value=.004; L(rr.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.55
# ---------- geometria
CV=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],float)/2
CF=np.array([[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]])
class Boxes:
    def __init__(s): s.v=[]; s.f=[]; s.n=0
    def add(s,c,d,rz=0):
        p=CV*np.array(d); 
        if rz: k,q=math.cos(rz),math.sin(rz); p=np.column_stack([p[:,0]*k-p[:,1]*q,p[:,0]*q+p[:,1]*k,p[:,2]])
        s.v.append(p+np.array(c)); s.f.append(CF+s.n); s.n+=8
    def obj(s,name,mt,bev=0,seg=2):
        if not s.v: return
        me=bpy.data.meshes.new(name); me.from_pydata(np.vstack(s.v).tolist(),[],np.vstack(s.f).tolist()); me.materials.append(M[mt]); o=bpy.data.objects.new(name,me); COL.objects.link(o)
        if bev: x=o.modifiers.new('b','BEVEL'); x.width=bev; x.segments=seg; x.limit_method='NONE'
        return o
def box(name,mt,c,d,bev=0,rot=(0,0,0),seg=3):
    b=Boxes(); b.add((0,0,0),d); o=b.obj(name,mt,bev,seg); o.location=c; o.rotation_euler=rot; return o
def lathe(name,mt,pts,loc=(0,0,0),n=64,rot=(0,0,0)):
    v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in pts for i in range(n)]
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pts)-1) for i in range(n)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.materials.append(M[mt]); me.shade_smooth(); o=bpy.data.objects.new(name,me); COL.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
def cyl(name,mt,r,h,loc,rot=(0,0,0),n=32):
    e=min(r,h)*.08; return lathe(name,mt,[(0,0),(r-e,0),(r,e),(r,h-e),(r-e,h),(0,h)],loc,n,rot)
# edifici
body,trim,roof,gl,lit,walk=[Boxes() for _ in range(6)]; G0=(body,trim,roof,gl,lit); MOLO=[]
for x0,x1,y0,y1,h,k in buildings():
    body,trim,roof,gl,lit=[Boxes() for _ in range(5)] if k==2 else G0
    cx,cy,w,d=(x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0; body.add((cx,cy,h/2),(w,d,h)); roof.add((cx,cy,h+.006),(w-.03,d-.03,.012))
    for s in(-1,1): 
        trim.add((cx,cy+s*(d/2-.008),h+.012),(w+.012,.03,.045)); body.add((cx+s*(w/2-.008),cy,h+.012),(.016,d-.03,.04))
    if R.random()<.8: body.add((x0+R.uniform(.05,w-.05),cy+R.uniform(-.1,.1)*d,h+.06),(.05,.07,.12))
    if R.random()<.3 and k<2: body.add((cx,cy,h+.045),(.11,.13,.09))
    fl=max(1,round(h/.15)); fh=h/fl
    def side(ax,s):
        L=w if ax=='x' else d; nw=max(1,int(L/.115)); st=L/nw
        for f in range(fl):
            for i in range(nw):
                a=-L/2+(i+.5)*st; z=(f+.52)*fh; g=lit if R.random()<.10 else gl; ww,hh=.042,fh*.52
                if f==0 and ax=='y_' : continue
                if ax=='x':
                    y=cy+s*d/2; g.add((cx+a,y,z),(ww,.008,hh)); trim.add((cx+a,y,z-hh/2-.004),(ww+.02,.022,.009)); trim.add((cx+a,y,z+hh/2+.005),(ww+.014,.014,.011)); trim.add((cx+a,y,z),(ww,.011,.005))
                else:
                    x=cx+s*w/2; g.add((x,cy+a,z),(.008,ww,hh)); trim.add((x,cy+a,z-hh/2-.004),(.022,ww+.02,.009)); trim.add((x,cy+a,z),(.011,ww,.005))
    if k==0: side('x',-1)
    elif k==1: side('x',1)
    else: side('x',1); side('x',-1)
    if k==2 or min(abs(x0-q) for q in(-3.85,-1.8,.3,2.2))<.02: side('y',-1)
    if k==2 or min(abs(x1-q) for q in(-2.25,-.5,1.75,3.85))<.02: side('y',1)
    if k==2:
        e=bpy.data.objects.new('molo',None); COL.objects.link(e); e.location=(cx,cy,0); MOLO.append((e,cx,cy,w,d,h))
        for bx,nm,mt_ in((body,'m1','brick'),(trim,'m2','trim'),(roof,'m3','roof'),(gl,'m4','glass'),(lit,'m5','lit')):
            o=bx.obj(nm,mt_)
            if o: o.parent=e; o.location=(-cx,-cy,0)
body,trim,roof,gl,lit=G0
for x0,x1 in[(-3.85,-2.25),(-1.8,-.5),(.3,1.75),(2.2,3.85)]:
    for y0,y1 in[(-1.35,-.15),(-3.05,-1.8),(-4.85,-3.5)]: walk.add(((x0+x1)/2,(y0+y1)/2,.006),(x1-x0+.13,y1-y0+.13,.02))
body.obj('edifici','brick',.004,1); trim.obj('cornici','trim'); roof.obj('tetti','roof'); gl.obj('vetri','glass'); lit.obj('accesi','lit'); walk.obj('marciapiedi','walk',.005,1)
box('tavola','base',(0,0,-.16),(8.5,10.5,.3),.05); box('suolo','street',(0,-.95,-.005),(8.02,8.12,.02),.004)
box('porto','water',(0,4.05,-.018),(8.02,1.9,.02)); 
pl=Boxes(); 
for i in range(100): pl.add((-4+.04+i*.08,2.98+R.uniform(-.015,.015),.008),(.074,.34,.02))
for px in(-2.9,1.9): 
    for i in range(16): pl.add((px,3.2+i*.08,.012),(.62,.072,.02))
pl.obj('molo','plank',.002,1)
box('targa','brass',(0,-5.262,-.16),(1.7,.02,.17),.008)
cu=bpy.data.curves.new('t','FONT'); cu.body='BOSTON  1919'; cu.size=.13; cu.extrude=.004; cu.align_x='CENTER'; cu.align_y='CENTER'; to=bpy.data.objects.new('t',cu); COL.objects.link(to); to.location=(0,-5.276,-.16); to.rotation_euler=(math.pi/2,0,0); cu.materials.append(M['dark'])
# ferrovia sopraelevata su Commercial Street
el=Boxes(); 
for i in range(21):
    x=-4+i*.4
    for s in(-1,1): el.add((x,.42+s*.15,.17),(.026,.026,.34))
    el.add((x,.42,.335),(.03,.36,.03))
for s in(-1,1):
    for i in range(80): el.add((-3.95+i*.1,.42+s*.15,.355),(.1005,.022,.045)); el.add((-3.95+i*.1,.42+s*.055,.392),(.1005,.01,.012))
elo=el.obj('sopraelevata','iron'); ti=Boxes()
for i in range(130): ti.add((-3.97+i*.0612,.42,.381),(.026,.30,.012))
tio=ti.obj('traversine','plank'); FER=[]
for o in(elo,tio):
    v=np.zeros(len(o.data.vertices)*3,'f4'); o.data.vertices.foreach_get('co',v); FER.append((o,v.reshape(-1,3).copy()))
tr=Boxes(); tw=Boxes()
for c in range(2):
    tr.add((-2.6+c*.86,.42,.475),(.82,.15,.14)); 
    for i in range(9): tw.add((-2.6+c*.86-.36+i*.09,.42,.495),(.055,.156,.05))
tro=tr.obj('treno','green',.012,2); two=tw.obj('finestrini','lit')
# oggetti in strada trascinati dall'onda
deb=[]
def clear(x,y): return all(not(x0-.07<x<x1+.07 and y0-.07<y<y1+.07) for x0,x1,y0,y1,h,_ in buildings()) and math.hypot(x-TANK[0],y-TANK[1])>.8
for i in range(90):
    for _ in range(50):
        x,y=(R.uniform(-.42,.22),R.uniform(-3.2,.9)) if i<26 else (R.uniform(-3.8,3.8),R.uniform(-.1,2.8))
        if clear(x,y) and all(math.hypot(x-q[1].x,y-q[1].y)>.15 for q in deb): break
    else: continue
    k=R.random()
    if k<.5: o=lathe('barile','plank',[(0,0),(.026,0),(.034,.035),(.026,.07),(0,.07)],(x,y,.005),14); r=.034
    elif k<.85: o=box('cassa','plank',(x,y,.03),(.07,.05,.05),.004,(0,0,R.uniform(0,3)),1); r=.03
    else:
        b=Boxes(); b.add((0,0,.045),(.075,.17,.035)); b.add((0,-.03,.085),(.07,.08,.05)); o=b.obj('auto',R.choice(['dark','blue','green']),.008,2); o.location=(x,y,0); o.rotation_euler=(0,0,R.choice([0,math.pi])+R.uniform(-.1,.1)); r=.05
        for sx in(-1,1):
            for sy in(-1,1): q=cyl('ruota','dark',.022,.012,(sx*.036-.006,sy*.055,.024),(0,math.pi/2,0),12); q.parent=o
    deb.append((o,o.location.copy(),o.rotation_euler.copy(),r,R.uniform(-1,1)))
# lampioni
for y in(-.4,-1.1,-1.95,-2.75,-3.7,-4.5):
    for x in(-.47,.27): cyl('palo','iron',.007,.24,(x,y,.01),n=8); lathe('lume','shade',[(0,0),(.012,.004),(.02,.035),(.008,.045),(0,.05)],(x,y,.245),10)
# ---------- serbatoio
tx,ty,tr_,th=TANK; NP=22; RG=4; pan=[]
for r in range(RG):
    for i in range(NP):
        a0=2*math.pi*(i+(r%2)*.5)/NP; da=2*math.pi/NP; n=5; v=[];f=[]; z0=th*r/RG; zh=th/RG*.996
        for z in(0,zh):
            for q in(tr_-.007,tr_):
                for k in range(n+1): a=a0+da*.994*k/n-a0-da/2; v.append((q*math.cos(a)-tr_,q*math.sin(a),z-zh/2))
        g=n+1
        for k in range(n): f+=[(g+k,g+k+1,3*g+k+1,3*g+k),(k+1,k,2*g+k,2*g+k+1),(2*g+k,3*g+k,3*g+k+1,2*g+k+1),(k,k+1,g+k+1,g+k)]
        f+=[(0,g,3*g,2*g),(n,2*g+n,3*g+n,g+n)]
        # rivetti
        for k in range(8):
            for z in(-zh/2+.012,zh/2-.012):
                a=-da/2+da*(k+.5)/8; c=Vector((tr_*math.cos(a)-tr_,tr_*math.sin(a),z)); nrm=Vector((math.cos(a),math.sin(a),0)); s=.0045; T=Vector((-math.sin(a),math.cos(a),0)); b0=len(v)
                for p in(T*s,Vector((0,0,s)),-T*s,Vector((0,0,-s))): v.append(tuple(c+p))
                v.append(tuple(c+nrm*.004)); f+=[(b0+j,b0+(j+1)%4,b0+4) for j in range(4)]
        me=bpy.data.meshes.new('p'); me.from_pydata(v,[],f); me.materials.append(M['steel']); o=bpy.data.objects.new('pannello',me); COL.objects.link(o); am=a0+da/2
        front=math.cos(am+math.pi/2); pan.append((o,am,z0+zh/2,r,front,R.uniform(-1,1),R.uniform(-1,1)))
lid=lathe('tetto serbatoio','steel',[(0,.09),(.2,.082),(.45,.05),(tr_+.012,0),(tr_+.012,-.012),(tr_-.02,-.012)],(tx,ty,th+.012),72)
cyl('bordo','walk',tr_+.1,.02,(tx,ty,.0),n=72)
# ---------- melassa
FH=np.load(QUI+'/dati/h.npy',mmap_mode='r'); NY,NX=FH.shape[1:]; Dx=.025
gx,gy=np.meshgrid(-4+(np.arange(NX)+.5)*Dx,-5+(np.arange(NY)+.5)*Dx); idx=np.arange(NX*NY).reshape(NY,NX)
fa=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],-1).reshape(-1,4); ycut=(gy[:-1,:-1].ravel()<3.05)&(gy[:-1,:-1].ravel()>-4.95); fa=fa[ycut]
mo=bpy.data.meshes.new('melassa'); mo.vertices.add(NX*NY); mo.loops.add(len(fa)*4); mo.polygons.add(len(fa)); mo.polygons.foreach_set('loop_start',np.arange(len(fa))*4); mo.loops.foreach_set('vertex_index',fa.ravel().astype('i4'))
CO=np.stack([gx,gy,gx*0-.03],-1).reshape(-1,3).astype('f4'); mo.vertices.foreach_set('co',CO.ravel()); mo.update(calc_edges=True); mo.shade_smooth(); mo.materials.append(M['mol']); mob=bpy.data.objects.new('melassa',mo); COL.objects.link(mob)
UV=np.load(QUI+'/dati/uv.npy',mmap_mode='r'); wall=np.fromfile(QUI+'/dati/wall.bin','u1').reshape(NY,NX)
P=[]; pos=[(o[1].x,o[1].y) for o in deb]; ang=[0.]*len(deb); TRK=[]
for k in range(FH.shape[0]):
    TRK.append((list(pos),list(ang)))
    for i,(x,y) in enumerate(pos):
        a=min(NX-1,max(0,int((x+4)/Dx))); b=min(NY-1,max(0,int((y+5)/Dx)))
        if FH[k,b,a]>.015:
            u,v=UV[k,0,b,a],UV[k,1,b,a]; nx,ny=x+.85*u/FPS,y+.85*v/FPS; a2=min(NX-1,max(0,int((nx+4)/Dx))); b2=min(NY-1,max(0,int((ny+5)/Dx)))
            if not wall[min(NY-1,max(0,int((ny+5)/Dx))),a]: y=ny
            if not wall[min(NY-1,max(0,int((y+5)/Dx))),a2]: x=nx
            pos[i]=(x,y); ang[i]+=math.hypot(u,v)*.10
def stato(k):   # k = fotogramma della simulazione, <0 = prima del cedimento
    kk=max(0,min(FH.shape[0]-1,int(k))); h=np.array(FH[kk],'f4'); inner=(gx-tx)**2+(gy-ty)**2<(tr_+.03)**2
    if k<=0: h[:]=0
    w=(h>.004)
    # riempie sotto i muri vicini per non lasciare fessure
    hh=h.copy()
    for _ in range(2):
        s=np.zeros_like(hh); c=np.zeros_like(hh)
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)): r=np.roll(hh,(dy,dx),(0,1)); q=r>.004; s+=r*q; c+=q
        hh=np.where((wall>0)&(hh<=0)&(c>0),s/np.maximum(c,1),hh)
    z=np.where(hh>.0015,.018+hh*.92+.062*(1-np.exp(-hh/.022)),-.035)
    for _ in range(2): z=(z*4+np.roll(z,1,0)+np.roll(z,-1,0)+np.roll(z,1,1)+np.roll(z,-1,1))/8
    CO[:,2]=z.ravel(); mo.vertices.foreach_set('co',CO.ravel()); mo.update()
    t=max(0,k)/FPS
    for o,a,z0,r,fr,q1,q2 in pan:
        th_=max(0,t-(.05*r*(1-fr)*.5+.10*(1-fr)))  # davanti cede prima
        pw=max(0,fr)**.6; d=(.62*pw+.22)*(1-math.exp(-3.2*th_)); a_=a+q1*.12*min(1,th_); zz=z0+(.10+.12*q2)*math.sin(min(math.pi,th_*2.6))*pw-min(z0-.03,1.15*th_*th_)
        tl=min(1.45,1.5*th_)*(1 if True else 0)
        o.location=(tx+(tr_+d)*math.cos(a_),ty+(tr_+d)*math.sin(a_)-.25*d*pw,max(.03,zz)); o.rotation_euler=Euler((q2*.5*min(1,th_),tl,a_+q1*.5*min(1,th_)),'XYZ')
    hm=float(h[inner].mean()) if k>0 else th; lid.location=(tx+.05*min(1,t),ty-.30*min(1.6,t)**1.5,min(th+.012,max(-.07,hm*.9+.02-.075*t))); lid.rotation_euler=(.30*min(1,t*1.4),.17*min(1,t),0)
    p,an=TRK[kk]
    for i,(o,l,rt,r,s) in enumerate(deb):
        x,y=p[i]; a=min(NX-1,max(0,int((x+4)/Dx))); b=min(NY-1,max(0,int((y+5)/Dx))); g=min(1,an[i]*12); o.location=(x,y,l.z+(h[b,a]*.75 if g>0 else 0)); o.rotation_euler=(rt.x+g*s*1.3,rt.y+g*math.cos(s*5)*.9,rt.z+an[i]*9*s)
    dx=.35*max(k,-60)/FPS*(1 if k<0 else .5) ; dx=max(-1.2,min(.25,dx)); tro.location.x=dx; two.location.x=dx
# ---------- scrivania e stanza
Z=-.31
box('scrivania','desk',(0,4,Z-.25),(34,24,.5),.08); box('parete','wall',(0,19,8),(60,.3,30))
for z in(1.2,5.2,9.2): box('mensola','desk',(-7.5,17.6,z+1.5),(13,2.2,.3),.04)
bk=['red','blue','green','cream','dark','paper','brass','base']
for z in(1.2,5.2,9.2):
    x=-13.6
    while x<-1.4: w=R.uniform(.25,.7); h=R.uniform(1.9,3.1); box('libro',R.choice(bk[:-2]),(x+w/2,17.4,z+1.65+h/2),(w*.95,1.6,h),.03,(0,R.choice([0,0,0,.08]),0)); x+=w
em=mat('cielo finestra',(.23,.42,.78),.5,emit=2.6); M['sky']=em
box('finestra','sky',(7.2,18.7,8.5),(7,.1,10)); 
for x in(3.7,7.2,10.7): box('telaio','cream',(x,18.5,8.5),(.28,.3,10.3),.03)
for z in(3.4,8.5,13.6): box('telaio','cream',(7.2,18.5,z),(7.3,.3,.28),.03)
# lampada
cyl('piede lampada','brass',1.05,.16,(-6.1,4.4,Z)); 
def rod(a,b,r,mt):
    a,b=Vector(a),Vector(b); d=b-a; return cyl('asta',mt,r,d.length,a,d.to_track_quat('Z','Y').to_euler())
rod((-6.1,4.4,Z),(-6.6,4.9,5.2),.09,'brass'); rod((-6.6,4.9,5.2),(-3.6,3.0,7.2),.08,'brass'); lathe('snodo','brass',[(0,-.2),(.15,-.13),(.2,0),(.15,.13),(0,.2)],(-6.6,4.9,5.2),24)
lathe('cappello','green',[(.22,.95),(.35,.9),(.6,.55),(1.25,0),(1.22,-.02),(.56,.5),(.2,.8)],(-3.5,2.9,6.4),64,(.18,.22,0)); lathe('bulbo','shade',[(0,-.1),(.25,0),(.32,.25),(.15,.5),(0,.55)],(-3.45,2.85,6.45),24)
# oggetti
for i,(mt,w,d,h,rz) in enumerate([('red',3.0,2.1,.42,.12),('cream',2.8,2.0,.34,-.05),('blue',2.5,1.8,.46,.2)]):
    z=Z+sum([.42,.34,.46][:i])+h/2; box('pagine','paper',(6.6,2.6,z),(w-.06,d-.1,h-.07),.01,(0,0,rz)); 
    for s in(-1,1): box('copertina',mt,(6.6,2.6,z+s*(h/2-.02)),(w,d,.045),.015,(0,0,rz))
    box('dorso',mt,(6.6+math.sin(rz)*d/2,2.6-math.cos(rz)*d/2,z),(w,.05,h),.02,(0,0,rz))
lathe('tazza','cream',[(0,.05),(.5,.05),(.52,0),(.55,.02),(.62,.6),(.63,1.05),(.59,1.06),(.57,.6),(.5,.1),(0,.09)],(5.7,-2.6,Z),48); cyl('caffe','coffee',.575,.02,(5.7,-2.6,Z+.82))
o=lathe('manico','cream',[(.30+.07*math.cos(a),.07*math.sin(a)) for a in np.linspace(0,2*math.pi,13)],(6.32,-2.6,Z+.55),32,(math.pi/2,0,0))
box('foglio','paper',(-5.9,-2.2,Z+.006),(2.6,3.5,.01),0,(0,0,.25)); box('foglio','paper',(-5.6,-1.5,Z+.018),(2.4,3.3,.01),0,(0,0,-.1))
rod((-6.6,-3.2,Z+.09),(-5.2,-.9,Z+.09),.055,'red'); rod((-6.3,-3.4,Z+.09),(-4.75,-2.0,Z+.09),.055,'brass')
# ---------- luci
def area(n,loc,tgt,size,e,c):
    l=bpy.data.lights.new(n,'AREA'); l.size=size; l.energy=e; l.color=c; o=bpy.data.objects.new(n,l); COL.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
LL=area('lampada',(-3.4,2.8,6.2),(-.3,.2,0),.8,820,(1,.72,.45)); LF=area('finestra',(7,12,8),(0,0,0),6,1700,(.50,.67,1)); LR=area('riempimento',(3,-11,8),(0,0,0),7,420,(1,.84,.70))
LL.visible_glossy=False; LF.visible_glossy=False
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.05,.065,.09,1); W.node_tree.nodes['Background'].inputs[1].default_value=.80
# ---------- oggetti di scena a gruppi: compaiono solo se richiesti
GR={}
def grp(n,*o): GR.setdefault(n,[]).extend(o)
def testo(s,size,loc,rot,mt,ex=.006,par=None):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ex; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(M[mt])
    o=bpy.data.objects.new('t',c); COL.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
M['targa']=mat('targa',(.80,.60,.30),.55,.35); M['redpaint']=mat('timbro',(.42,.02,.015),.6); M['gold']=mat('monete',(.80,.55,.18),.28,1); M['blueprint']=mat('progetto',(.03,.09,.22),.75,var=.12,bscale=3); M['skin']=mat('legno chiaro',(.55,.36,.21),.5); M['bristle']=mat('setole',(.34,.22,.11),.8,bump=.5,bscale=60); M['wet']=mat('vernice fresca',(.17,.055,.026),.2,coat=1)
# perdite: colature sulle giunzioni
LK=[]
for i in range(26):
    a=-math.pi/2+R.uniform(-1.25,1.25); z=th*R.choice([1,2,2,3,3])/RG; l=min(z-.01,R.uniform(.10,.34)); o=lathe('colatura','mol',[(0,-1.03),(.0075,-1.0),(.009,-.96),(.0045,-.8),(.0035,-.3),(.003,0),(0,.02)],(tx+(tr_+.001)*math.cos(a),ty+(tr_+.001)*math.sin(a),z),8); LK.append((o,l,R.uniform(0,.45)))
grp('perdite',*[o[0] for o in LK]); 
for i in range(9):
    a=-math.pi/2+R.uniform(-1.1,1.1); q=R.uniform(.03,.075); grp('perdite',lathe('pozza','mol',[(0,.006),(q*.8,.005),(q,0)],(tx+(tr_+.03)*math.cos(a),ty+(tr_+.03)*math.sin(a),.021),20))
# interno per la sezione
FL=lathe('liquido','mol',[(tr_-.012,0),(tr_-.012,1),(0,1)],(tx,ty,.021),72); WA=lathe('acqua prova','water',[(tr_-.012,0),(tr_-.012,1),(0,1)],(tx,ty,.021),72); grp('fondo',cyl('fondo','iron',tr_-.008,.004,(tx,ty,.018),n=72))
# righello d'ottone accanto al serbatoio, 0-50 piedi
grp('asta',box('asta','brass',(tx+.05,ty+.50,.02+.38),(.035,.012,.76)))
for i in range(11): grp('asta',box('tacca','dark',(tx+.05,ty+.493,.02+.076*i),(.034 if i%5==0 else .02,.004,.004)))
# bambini di legno con i secchielli
for i,(x,y,mt_,rz) in enumerate([(-.42,.93,'blue',.3),(-.22,.88,'red',-.1),(.02,.90,'cream',.1),(.24,.93,'green',-.4),(-.62,1.02,'cream',.6)]):
    g_=[lathe('corpo',mt_,[(0,0),(.018,0),(.020,.01),(.012,.045),(.006,.052)],(x,y,.012),16),lathe('testa','skin',[(0,-.013),(.009,-.009),(.013,0),(.009,.009),(0,.013)],(x,y,.075),16),lathe('secchiello','brass',[(0,.002),(.009,0),(.012,.02),(.011,.02),(.0085,.004),(0,.004)],(x+.02,y+.022,.035),14),lathe('cappello bimbo','dark',[(.018,0),(.012,.004),(.010,.012),(0,.013)],(x,y,.082),14)]; grp('bimbi',*g_)
# pennello
PE=bpy.data.objects.new('pennello',None); COL.objects.link(PE)
for o in(lathe('manico pennello','red',[(0,1.75),(.03,1.72),(.045,1.5),(.035,1.0),(.055,.62),(.05,.5)],(0,0,0),20),lathe('ghiera','brass',[(.05,.5),(.075,.48),(.08,.30),(.075,.29)],(0,0,0),24),lathe('setole','bristle',[(.074,.31),(.085,.18),(.07,.06),(.0,.0)],(0,0,0),40),lathe('punta','wet',[(.080,.11),(.0725,.055),(.0,-.004)],(0,0,0),40)): o.parent=PE; grp('pennello',o)
# scrivania del tesoriere
D0=(-6.3,-4.4); 
grp('tesoriere',box('targhetta base','base',(*D0,Z+.12),(2.3,.5,.24),.04),box('targhetta','targa',(D0[0],D0[1]-.2,Z+.40),(2.1,.06,.44),.015,(-.32,0,0)),testo('TREASURER',.30,(D0[0],D0[1]-.243,Z+.405),(math.pi/2-.32,0,0),'dark',.008))
for i,(x,y,n_) in enumerate([(1.0,1.1,9),(.45,1.25,14),(1.5,1.3,6),(.95,1.7,17),(.3,1.8,8)]):
    for j in range(n_): grp('tesoriere',cyl('moneta','gold',.21,.045,(D0[0]+x+R.uniform(-.015,.015),D0[1]+y+R.uniform(-.015,.015),Z+j*.047),n=36))
for i in range(3): grp('tesoriere',cyl('rotolo','blueprint',.13,2.6,(D0[0]-1.9+i*.28,D0[1]+1.1,Z+.13+(.2 if i==1 else 0)),(math.pi/2,0,-.25),24))
grp('tesoriere',box('progetto steso','blueprint',(D0[0]-.4,D0[1]+1.3,Z+.01),(2.2,1.6,.012),0,(0,0,.12)))
# cucchiaio sopra la tazza
C0=(5.7,-2.6); 
grp('cucchiaio',lathe('conca','brass',[(0,-.12),(.16,-.09),(.27,0),(.255,0),(.15,-.075),(0,-.10)],(C0[0],C0[1],Z+2.35),40)); rod((C0[0]+.24,C0[1],Z+2.36),(C0[0]+2.4,C0[1]+.5,Z+2.95),.035,'brass'); grp('cucchiaio',COL.objects[-1]); grp('cucchiaio',lathe('nel cucchiaio','mol',[(.25,-.01),(.12,.012),(0,.016)],(C0[0],C0[1],Z+2.35),40)); FI=lathe('filo','mol',[(0,-1.05),(.05,-1.02),(.062,-.97),(.03,-.88),(.017,-.6),(.022,-.2),(.05,-.05),(.10,0)],(C0[0],C0[1],Z+2.25),24); grp('cucchiaio',FI)
# foglio BOMB?
F0=(-6.2,-5.0); grp('bomba',box('foglio b','paper',(*F0,Z+.02),(2.5,3.4,.02),.004,(0,0,.06)),testo('BOMB?',.62,(F0[0]-.02,F0[1]+.75,Z+.034),(0,0,.06),'dark',.002))
for i in range(9): grp('bomba',box('riga','dark',(F0[0]+.02*i+(.25 if i==8 else 0)*-1,F0[1]+.15-i*.17,Z+.032),(1.9 if i<8 else 1.2,.035,.003),0,(0,0,.06)))
# pila di atti e piastre
P0=(-6.2,-5.0)
for i in range(110): grp('atti',box('atto','paper',(P0[0]+R.uniform(-.05,.05),P0[1]+R.uniform(-.05,.05),Z+.012+i*.024),(1.7,2.2,.021),0,(0,0,R.uniform(-.05,.05))))
for i in(20,45,78): grp('atti',box('cartella',['red','blue','green'][i%3],(P0[0],P0[1],Z+.012+i*.024),(1.85,2.35,.028),.004,(0,0,R.uniform(-.08,.08))))
grp('piastre',box('sottile','rust',(P0[0]-.5,P0[1],Z+.8),(.17,1.2,1.6),.015,(0,0,-.10)) if 'rust' in M else box('sottile','redpaint',(P0[0]-.5,P0[1],Z+.8),(.17,1.2,1.6),.015,(0,0,-.10)),box('spessa','targa',(P0[0]+.5,P0[1],Z+.8),(.34,1.2,1.6),.015,(0,0,.10)))
# rivetti che saltano
RV=[]
for i in range(46): o=lathe('rivetto','iron',[(0,.012),(.007,.009),(.010,0),(.004,0),(.004,-.014),(0,-.014)],(0,0,-5),10); RV.append((o,-math.pi/2+R.uniform(-.9,.9),R.uniform(.08,.7),R.uniform(1.2,3.0),R.uniform(-.4,.9),R.uniform(0,.35),R.uniform(-9,9))); grp('rivetti',o)
def scena(k=-99,gruppi=(),vernice=99,perdite=1,aperto=False,liquido=0,acqua=0,rovina=None,notte=0,filo=0,penn=None,trema=0,pulito=False):
    """tutto lo stato del plastico in un fotogramma"""
    stato(k); 
    for n,os_ in GR.items():
        for o in os_: o.hide_render=n not in gruppi
    PX.outputs[0].default_value=vernice
    for q in deb:
        h_=pulito and q[1].y>.5
        for o in (q[0],*q[0].children): o.hide_render=h_
    for o,l,d in LK: o.scale=(1,1,max(.001,l*max(0,min(1,(perdite-d)/.55))))
    for o,a,z0,r_,fr,q1,q2 in pan: o.hide_render=aperto and math.sin(a)<.15
    lid.hide_render=aperto; FL.hide_render=liquido<=0; WA.hide_render=acqua<=0; FL.scale=(1,1,max(.001,liquido)); WA.scale=(1,1,max(.001,acqua))
    if k<0 and trema:
        for o,a,z0,r_,fr,q1,q2 in pan: j=trema*math.sin(k*2.1+q1*9)*.0008*max(0,fr); o.location.x+=j*math.cos(a)*3; o.location.y+=j*math.sin(a)*3
    t=max(0,k)/FPS; rv=rovina if rovina is not None else max(0,min(1,(t-.55)/1.6)); e=rv*rv*(3-2*rv)
    for i,(o,cx,cy,w,d,h) in enumerate(MOLO):
        s=(cx-tx)/abs(cx-tx); f=[.35,1,1,.35][i]; o.location=(cx+s*.20*e*f,cy+.05*e*f,-h*.34*e*f); o.rotation_euler=(-.10*e*f,s*.30*e*f,s*-.16*e*f)
    for o,v in FER:
        q=v.copy(); b_=np.exp(-((v[:,0]-.15)/.75)**2)*e; zz=np.clip(v[:,2]/.34,0,1.2); q[:,1]-=.30*b_*zz**1.5; q[:,2]-=.17*b_*zz; q[:,0]+=.05*np.sin(v[:,0]*9)*b_*zz; o.data.vertices.foreach_set('co',q.ravel()); o.data.update()
    for o,a,z,v,vz,d,rr in RV:
        u=t-d*.6 if k>=0 else -1; o.location=(tx+(tr_+.01+max(0,u)*v)*math.cos(a),ty+(tr_+.01+max(0,u)*v)*math.sin(a),max(.02,z+vz*max(0,u)-2.2*max(0,u)**2)) if u>-1 else (0,0,-5); o.rotation_euler=(rr*max(0,u)*3,rr*max(0,u)*2,0)
    FI.scale=(1,1,max(.02,filo)); 
    if penn: PE.location=penn[0]; PE.rotation_euler=penn[1]
    LL.data.energy=820*(1-.90*notte); LF.data.energy=1700*(1-.45*notte); LR.data.energy=420*(1-.88*notte); LF.data.color=(.50-.18*notte,.67-.12*notte,1); em.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.6*(1-.80*notte)
# ---------- camera e render
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); COL.objects.link(co); S.camera=co; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.dof.use_dof=True; cam.clip_start=.01; cam.clip_end=200
def look(loc,tgt,lens,focus,ap,roll=0):
    co.location=loc; q=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y'); co.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler(); cam.lens=lens; cam.dof.focus_distance=(Vector(focus)-Vector(loc)).length; cam.dof.aperture_fstop=lens/1000/(2*ap)
def setup(w,h,sm):
    S.render.engine='CYCLES'; S.render.resolution_x=w; S.render.resolution_y=h; c=S.cycles; c.samples=sm; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False; S.render.use_persistent_data=True
    S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.72; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGB'
