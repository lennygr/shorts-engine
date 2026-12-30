# cinema: mosso reale e foschia con fasci di luce, per qualsiasi set
import bpy
from mathutils import Vector
def _tr(o): return (o.location.copy(),tuple(o.rotation_euler),o.scale.copy())
def fotogramma_mosso(P,G,t,fps,ang=.5,soglia=.0022):   # posa la scena a t e registra il movimento durante l'apertura dell'otturatore (ang: 0.5 = 180 gradi)
    S=bpy.context.scene; d=ang/fps/2; i0=G.fotogramma(t)[2]; N=G.DUR
    for o in fotogramma_mosso.U: o.animation_data_clear()
    fotogramma_mosso.U=[]; pose=[]; S.frame_set(10)
    for q in(-d,d,0):
        u=max(0,min(N-1e-3,t+q)); c,s,i=G.fotogramma(u)
        if i!=i0: c,s,i=G.fotogramma(t)   # mai mescolare due inquadrature
        P.scena(**s); P.look(c['loc'],c['tgt'],c['lens'],c['focus'],c['ap'],c['roll']); pose.append({o:_tr(o) for o in S.objects if o.type in('MESH','EMPTY','CAMERA','FONT')} if q else None)
    A,B,_=pose; r=S.render; r.use_motion_blur=True; r.motion_blur_shutter=ang; r.motion_blur_position='CENTER'
    for o,a in A.items():
        b=B[o]
        if o.type!='CAMERA' and (a[0]-b[0]).length<soglia and max(abs(x-y) for x,y in zip(a[1],b[1]))<.02 and (a[2]-b[2]).length<.004: continue
        if o.hide_render or a[2].length<.01: continue
        if o.type!='CAMERA' and ((a[0]-b[0]).length>.25 or max(abs(x-y) for x,y in zip(a[1],b[1]))>3): continue   # oggetti che ricominciano il ciclo (neve, sbuffi): niente strisciate
        for f,p in((10-ang/2,a),(10+ang/2,b)):
            o.location,o.rotation_euler,o.scale=p[0],p[1],p[2]
            for k in('location','rotation_euler','scale'): o.keyframe_insert(k,frame=f)
        for cb in curve(o):
            for k in cb.keyframe_points: k.interpolation='LINEAR'
        fotogramma_mosso.U.append(o)
    S.frame_set(10); return i0
fotogramma_mosso.U=[]
def curve(o):
    a=o.animation_data.action
    try: return list(a.fcurves)
    except AttributeError: return [f for l in a.layers for s in l.strips for b in s.channelbags for f in b.fcurves]
def foschia(centro,lati,dens=.02,aniso=.55,col=(.80,.88,1)):   # volume che rende visibili i fasci di luce
    m=bpy.data.materials.new('foschia'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); v=t.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Density'].default_value=dens; v.inputs['Anisotropy'].default_value=aniso; v.inputs['Color'].default_value=(*col,1); t.links.new(v.outputs[0],o.inputs['Volume'])
    x,y,z=[q/2 for q in lati]; me=bpy.data.meshes.new('foschia'); me.from_pydata([(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.materials.append(m); ob=bpy.data.objects.new('foschia',me); bpy.context.scene.collection.objects.link(ob); ob.location=centro; c=bpy.context.scene.cycles; c.volume_bounces=0; c.volume_max_steps=64; return ob
def bagnato(m,scala=1.3,q=.55):   # velo d'acqua a pozzanghere su un materiale esistente
    t=m.node_tree; b=t.nodes['Principled BSDF']; tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scala; n.inputs['Detail'].default_value=4; r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=q-.10; r.inputs[2].default_value=q+.04; r.inputs[3].default_value=1; r.inputs[4].default_value=.35; g=t.nodes.new('ShaderNodeNewGeometry')
    t.links.new(g.outputs['Position'],n.inputs['Vector']); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Coat Weight']); b.inputs['Coat Roughness'].default_value=.03; b.inputs['Coat IOR'].default_value=1.33
