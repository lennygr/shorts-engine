# base comune a tutti i set: materiali, geometria, stanza, luci, camera
import bpy,sys,math,random,time,os,numpy as np
from mathutils import Matrix,Vector,Euler
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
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
# ---------- camera e render
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); COL.objects.link(co); S.camera=co; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.dof.use_dof=True; cam.clip_start=.01; cam.clip_end=200
def look(loc,tgt,lens,focus,ap,roll=0):
    co.location=loc; q=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y'); co.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler(); cam.lens=lens; cam.dof.focus_distance=(Vector(focus)-Vector(loc)).length; cam.dof.aperture_fstop=lens/1000/(2*ap)
def setup(w,h,sm):
    S.render.engine='CYCLES'; S.render.resolution_x=w; S.render.resolution_y=h; c=S.cycles; c.samples=sm; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False; S.render.use_persistent_data=True
    S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.72; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGB'
