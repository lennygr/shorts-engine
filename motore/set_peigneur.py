# set "Peigneur": lago con piattaforma, chiatte e canale; miniera di sale in sezione; galleria a 1.300 piedi; telefono
from kit import *
RM_=np.random.default_rng(21); pi2=math.pi/2
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def smn(x): x=np.clip(x,0,1); return x*x*(3-2*x)
for o in list(COL.objects):   # sgombra la scrivania
    n=o.name.split('.')[0]
    if n in('piede lampada','snodo','cappello','bulbo') or (n=='asta' and o.location.y>2): o.location.y+=4.6; o.location.x-=2.2
    elif n in('pagine','copertina','dorso'): o.location.x+=5.6; o.location.y+=6.2
    elif n in('tazza','caffe','manico'): o.location.x+=4.4; o.location.y-=3.9
    elif n=='foglio' or n=='asta': o.location.x-=5.2; o.location.y-=4.2
stanza_chiusa(); LL.location=(-4.4,-1.6,9.2); LL.rotation_euler=(Vector((0,.4,1.2))-Vector(LL.location)).to_track_quat('-Z','Y').to_euler(); LL.data.size=1.0
GR={}
def grp(n,*o): GR.setdefault(n,[]).extend(o); return o[0] if o else None
def tutti(e): r=[]; [r.extend([c]+tutti(c)) for c in e.children]; return r
def spot(n,loc,rot,e,ang,col,par=None,blend=.6,size=.02):
    l=bpy.data.lights.new(n,'SPOT'); l.energy=e; l.spot_size=ang; l.spot_blend=blend; l.color=col; l.shadow_soft_size=size; o=bpy.data.objects.new(n,l); COL.objects.link(o); o.location=loc; o.rotation_euler=rot; o.parent=par; return o
# ---- materiali
add('terra2','terreno taglio',(.10,.07,.045),.95,bump=.8,bscale=18,var=.4); add('chiomaq','chioma quercia',(.055,.105,.028),.9,bump=1,bscale=26,var=.45); add('muschio','muschio spagnolo',(.30,.33,.25),.95,bump=1,bscale=40,var=.3); add('corteccia','corteccia',(.10,.072,.05),.9,bump=1,bscale=30,var=.35)
add('bianco','bianco',(.74,.72,.66),.5); add('lamierab','lamiera',(.46,.50,.50),.45,.4,var=.2,bscale=7); add('gialloc','giallo cantiere',(.82,.48,.03),.38,coat=.4); add('rossoc','rosso cantiere',(.50,.045,.022),.38,coat=.4); add('bluc','blu cantiere',(.03,.11,.26),.38,coat=.4); add('gomma','gomma',(.018,.018,.02),.75); add('grigioc','grigio quadro',(.30,.34,.35),.42,.3)
add('strato1','argilla',(.25,.14,.075),.95,bump=.9,bscale=12,var=.3); add('strato2','sabbia',(.44,.31,.17),.95,bump=.7,bscale=20,var=.2); add('strato3','marna',(.19,.155,.125),.95,bump=.9,bscale=12,var=.3); add('strato4','roccia di copertura',(.33,.27,.21),.9,bump=1,bscale=9,var=.3)
add('tuta','tuta blu',(.045,.10,.20),.7); add('camicia','camicia',(.33,.38,.40),.75); add('casco','casco bianco',(.86,.86,.84),.25,coat=.8); add('cascog','casco giallo',(.90,.58,.03),.25,coat=.8); add('cascor','casco rosso',(.62,.07,.03),.25,coat=.8); add('lampc','lampada casco',(1,.86,.60),.3,emit=14); add('faros','fari',(1,.88,.66),.3,emit=22); add('nero1','vuoto',(.004,.004,.005),1)
add('spruz','spruzzi',(.82,.86,.84),.35); add('verdesp','spia',(.10,.9,.25),.3,emit=7); add('rossosp','spia rossa',(1,.06,.03),.3,emit=7)
LEV=[]   # luci dei tre livelli in sezione e delle lampade di galleria: intensita' comandata dalla scena
for i in range(3): add(f'lev{i}',f'luci livello {i}',(1,.72,.40),.4,emit=6); LEV.append(M[f'lev{i}'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'])
add('lampt','lampade galleria',(1,.76,.46),.4,emit=9); LT_=M['lampt'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; LC_=M['lampc'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
def sale(nome,c,banda=7.):
    m,t,b=nt(nome); L=t.links.new; tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.35,.35,banda); mp.inputs['Rotation'].default_value=(0,.10,0); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=7; n.inputs['Distortion'].default_value=.8; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector']); r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.34; e[0].color=(*[x*.50 for x in c],1); e[1].position=.62; e[1].color=(*c,1); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color'])
    v=t.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=17; f=t.nodes.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=34; f.inputs['Detail'].default_value=6; a=t.nodes.new('ShaderNodeMath'); a.inputs[1].default_value=.5; L(tc.outputs['Object'],v.inputs['Vector']); L(tc.outputs['Object'],f.inputs['Vector']); L(v.outputs['Distance'],a.inputs[0]); L(f.outputs[0],a.inputs[1]); p=t.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=.55; p.inputs['Distance'].default_value=.02; L(a.outputs[0],p.inputs['Height']); L(p.outputs[0],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=.42; b.inputs['Coat Weight'].default_value=.25; b.inputs['Coat Roughness'].default_value=.2; b.inputs['Subsurface Weight'].default_value=.18; b.inputs['Subsurface Radius'].default_value=(.05,.045,.04); b.inputs['Subsurface Scale'].default_value=.5; return m
M['sale']=sale('sale',(.80,.77,.71)); M['salep']=sale('sale pavimento',(.56,.52,.46),1.)
def liquido(nome,c0,c1,ru=.07,schiuma=(.80,.84,.80)):   # colore fondo/chiaro + attributo "sch" per la schiuma
    m,t,b=nt(nome); L=t.links.new; tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3.2; n.inputs['Detail'].default_value=5; r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(*c0,1); e[1].position=.70; e[1].color=(*c1,1); L(tc.outputs['Object'],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='sch'; f=t.nodes.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=24; f.inputs['Detail'].default_value=6; L(tc.outputs['Object'],f.inputs['Vector'])
    q=t.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=1.9; q.inputs[2].default_value=-.95; L(f.outputs[0],q.inputs[0]); s=t.nodes.new('ShaderNodeMath'); L(q.outputs[0],s.inputs[0]); L(a.outputs['Fac'],s.inputs[1]); g=t.nodes.new('ShaderNodeMapRange'); g.inputs[1].default_value=.35; g.inputs[2].default_value=.95; L(s.outputs[0],g.inputs[0]); mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[7].default_value=(*schiuma,1); L(g.outputs[0],mx.inputs[0]); L(r.outputs[0],mx.inputs[6]); L(mx.outputs[2],b.inputs['Base Color'])
    h=t.nodes.new('ShaderNodeMapRange'); h.inputs[3].default_value=ru; h.inputs[4].default_value=.65; L(g.outputs[0],h.inputs[0]); L(h.outputs[0],b.inputs['Roughness']); p=t.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=.25; p.inputs['Distance'].default_value=.02; w=t.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=11; w.inputs['Detail'].default_value=3; L(tc.outputs['Object'],w.inputs['Vector']); L(w.outputs[0],p.inputs['Height']); L(p.outputs[0],b.inputs['Normal']); b.inputs['Coat Weight'].default_value=.5; b.inputs['Coat Roughness'].default_value=.04; return m
M['lacq']=liquido('acqua lago',(.010,.050,.055),(.030,.105,.095)); M['fango']=liquido('fango',(.085,.046,.022),(.19,.110,.055),.16,(.33,.225,.135))
def suolo():
    m,t,b=nt('suolo'); L=t.links.new; a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='col'; tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=9; r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=.55; r.inputs[4].default_value=1.45; L(tc.outputs['Object'],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L(a.outputs['Color'],mx.inputs[6]); L(r.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs['Base Color']); f=t.nodes.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=48; f.inputs['Detail'].default_value=6; L(tc.outputs['Object'],f.inputs['Vector']); p=t.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=.8; p.inputs['Distance'].default_value=.014; L(f.outputs[0],p.inputs['Height']); L(p.outputs[0],b.inputs['Normal']); L(a.outputs['Alpha'],b.inputs['Roughness']); return m
M['suolo']=suolo()
def griglia(nome,X,Y,Zz,mt,par=None,attr='sch'):
    ny,nx=X.shape; I=np.arange(nx*ny).reshape(ny,nx); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); me=bpy.data.meshes.new(nome); me.from_pydata(np.stack([X,Y,Zz],-1).reshape(-1,3).tolist(),[],F.tolist()); me.materials.append(M[mt]); me.shade_smooth()
    if attr=='sch': me.attributes.new('sch','FLOAT','POINT')
    if attr=='col': me.attributes.new('col','FLOAT_COLOR','POINT')
    return ist(me,par=par)
def agg(o,X,Y,Zz,at=None,nome='sch',campo='value'):
    me=o.data; me.vertices.foreach_set('co',np.stack([X,Y,Zz],-1).astype('f4').ravel())
    if at is not None: me.attributes[nome].data.foreach_set(campo,at.astype('f4').ravel())
    me.update()
def pulsa(x,y): return np.sin(3.1*x+1.7*y)*.5+np.sin(5.3*x-4.1*y+1)*.3+np.sin(9.7*x+7.9*y+2)*.2
# ======== LAGO: piano a z=ZT sopra la scrivania
ZT=1.25; LAG=emp('lago'); LAG.location=(0,0,ZT); XB,Y0,Y1=6.0,-4.6,5.8
def riva(x,y): return np.sqrt(((x+.5)/4.5)**2+((y-.2)/3.6)**2)+.03*np.sin(3*x+y)+.025*np.sin(4*y-1.3*x)
def yc(x): return -1.1+.22*np.sin(np.asarray(x)*.9)
def terra(x,y):
    f=riva(x,y); g=-.13+(.20+.05*pulsa(x*.5,y*.5))*smn((f-.95)/.11); c=(1-smn((np.abs(y-yc(x))-.34)/.14))*smn((x-2.6)/.6); g=g*(1-c)-.19*c; w=smn((np.asarray(x)-3.15)/.25)*smn((5.95-np.asarray(x))/.15)*smn((np.asarray(y)-1.05)/.30)*smn((4.6-np.asarray(y))/.2); return g*(1-w)+.17*w
def cratere(x,y,C):
    if not C or C[3]<=0: return 0*x
    dx,dy=x-C[0],y-C[1]; d=np.hypot(dx,dy)+1e-6; a=np.arctan2(dy,dx); ri=C[4] if len(C)>4 else .38; am=(1-ri)/.62; d=d/(1+am*(.07*np.sin(3*a+1)+.05*np.sin(7*a)+.03*np.sin(13*a+2))); s=1-smn((d/C[2]-ri)/(1-ri)); s=s+.035*np.sin(s*22)*(s>.03)*(s<.97); return -C[3]*s
gx,gy=np.meshgrid(np.linspace(-XB,XB,345),np.linspace(Y0,Y1,300)); TG=terra(gx,gy); FR_=riva(gx,gy); CN=(1-smn((np.abs(gy-yc(gx))-.34)/.14))*smn((gx-2.6)/.6)
TER=griglia('terreno',gx,gy,TG,'suolo',LAG,'col')
def colora(g,cr):
    er=np.array([.085,.135,.030]); sa=np.array([.34,.25,.145]); fa=np.array([.125,.078,.045]); s1=np.array([.27,.15,.08]); s2=np.array([.40,.28,.15])
    k=smn((g-cr-.010)/.05)[...,None]; c=fa*(1-k)+sa*k; k=smn((g-cr-.045)/.03)[...,None]; c=c*(1-k)+er*(1+.35*pulsa(gx*1.3,gy*1.3)[...,None])*k
    w=np.clip(-cr/.10,0,1)[...,None]; q=(.5+.5*np.sin(g*17+.8*pulsa(gx,gy)))[...,None]; c=c*(1-w)+(s1*(1-q)+s2*q)*(.35+.65*np.clip(1+g/1.3,0,1))[...,None]*w; ro=.35+.55*smn((g-cr+.02)/.05); return np.concatenate([np.clip(c,0,1),ro[...,None]],-1)
I=np.arange(gx.size).reshape(gx.shape); V_=np.stack([gx,gy,TG],-1).reshape(-1,3)
for lato in(I[0],I[-1][::-1],I[:,0][::-1],I[:,-1]): a=V_[lato]; b=a.copy(); b[:,2]=-ZT+Z+.05; n=len(a); me=bpy.data.meshes.new('fianco'); me.from_pydata(np.vstack([a,b]).tolist(),[],[(i,n+i,n+i+1,i+1) for i in range(n-1)]); me.materials.append(M['strato1']); ist(me,par=LAG)
ym=(Y0+Y1)/2; o=box('tavola','base',(0,ym,Z+.03-ZT),(2*XB+.36,Y1-Y0+.36,.07),.02); o.parent=LAG
for z,h,mt in((-.42,.16,'strato2'),(-.80,.22,'strato3'),(-1.15,.20,'strato2')):   # strati sui fianchi
    for d,c in(((2*XB+.012,.012,h),(0,Y0,z)),((.012,Y1-Y0,h),(XB,ym,z)),((.012,Y1-Y0,h),(-XB,ym,z))): o=box('strato',mt,c,d); o.parent=LAG
o=box('targhetta','brass',(0,Y0-.02,-.60),(2.3,.02,.20),.008); o.parent=LAG; tx_('LAKE PEIGNEUR, 1980',.13,(0,Y0-.034,-.60),(pi2,0,0),'dark',par=LAG)
wx,wy=np.meshgrid(np.linspace(-XB+.004,XB-.004,300),np.linspace(-3.9,4.3,210)); ACQ=griglia('acqua',wx,wy,wx*0,'lacq',LAG); SPA=box('acqua canale','lacq',(XB-.003,float(yc(XB)),-.10),(.006,.78,.16)); SPA.parent=LAG
def quota(x,y,t,lv,V):   # superficie dell'acqua; V=(x,y,raggio,profondita',giro)
    x=np.asarray(x,float); y=np.asarray(y,float); z=lv+.006*np.sin(4*x+2*t)+.005*np.sin(5.3*y-1.6*t+x)
    if V and V[3]>0: d=np.hypot(x-V[0],y-V[1]); a=np.arctan2(y-V[1],x-V[0]); e=np.exp(-d/V[2]); z=z-V[3]*np.exp(-(d/(V[2]*.62))**1.15)+.045*min(1,V[3])*np.sin(3*a+5.5*np.log(d+.12)+V[4])*e*np.clip(d/.25,0,1)
    return z
def schiuma(x,y,V):
    if not V or V[3]<=0: return 0*x
    d=np.hypot(x-V[0],y-V[1]); a=np.arctan2(y-V[1],x-V[0]); s=.5+.5*np.sin(3*a+5.5*np.log(d+.12)+V[4]+.9); s2=.5+.5*np.sin(5*a+8*np.log(d+.12)+V[4]*1.3); return min(1,V[3]*1.6)*(1.05*s**4+.55*s2**6+.25)*np.exp(-d/(V[2]*1.25))
grp('lago',*tutti(LAG))
# ---- alberi: querce basse e larghe con muschio
def quercia(j):
    k=Mk(); r=random.Random(40+j); k.asta((0,0,-.03),(.01,.0,.17),.022,'corteccia')
    for i in range(7): a=i*.9+r.uniform(-.2,.2); q=r.uniform(.10,.17); p=(q*math.cos(a),q*math.sin(a),r.uniform(.19,.26)); k.asta((.01,0,.14),p,.009,'corteccia',6); k.palla((p[0],p[1],p[2]+.03),r.uniform(.072,.10),'chiomaq',(1.15,1.15,.72),n=12); [k.asta((p[0]*1.25+r.uniform(-.03,.03),p[1]*1.25+r.uniform(-.03,.03),p[2]+.01),(p[0]*1.28,p[1]*1.28,p[2]-r.uniform(.05,.09)),.006,'muschio',5) for _ in range(2)]
    k.palla((0,0,.31),.12,'chiomaq',(1.3,1.3,.65)); return k.mesh('quercia')
QU=[quercia(i) for i in range(4)]; ALB=[]; n=0
while n<150:
    x,y=RM_.uniform(-XB+.2,XB-.2),RM_.uniform(Y0+.2,Y1-.2); f=float(riva(x,y))
    if f<1.10 or (x>2.4 and abs(y-float(yc(x)))<.62) or (2.55<x<5.95 and .2<y<4.6) or (y<-2.2 and -3.2<x<-1.2) or (x>1.6 and y<-1.9 and y>-3.4 and x<3.6): continue
    if any(math.hypot(x-a[1],y-a[2])<.30 for a in ALB): continue
    o=grp('alberi',ist(QU[n%4],(x,y,float(terra(np.array(x),np.array(y)))-.01),(0,0,RM_.uniform(0,6)),RM_.uniform(.9,1.45),LAG)); ALB.append((o,x,y,o.location.z)); n+=1
for x,y in((2.45,2.75),(2.75,3.05),(2.2,3.05),(2.95,2.75),(2.65,3.45),(2.35,3.6),(3.05,3.35),(2.05,3.4),(1.6,3.75),(1.9,3.85),(2.9,3.8),(1.2,3.95)): o=grp('alberi',ist(QU[n%4],(x,y,float(terra(np.array(x),np.array(y)))-.01),(0,0,RM_.uniform(0,6)),RM_.uniform(1.0,1.4),LAG)); ALB.append((o,x,y,o.location.z)); n+=1
def ciuffo(j):
    v=[];f=[]
    for i in range(9): a=R.uniform(0,6.28); r=R.uniform(0,.02); h=R.uniform(.025,.06); l=R.uniform(.004,.018); p=np.array([r*math.cos(a),r*math.sin(a),-.004]); w=np.array([-math.sin(a),math.cos(a),0])*.0028; n=len(v); v+=[tuple(p-w),tuple(p+w),tuple(p+np.array([l*math.cos(a),l*math.sin(a),h]))]; f.append((n,n+1,n+2))
    me=bpy.data.meshes.new('ciuffo'); me.from_pydata(v,[],f); me.materials.append(M['canna' if j%2 else 'filog']); return me
add('canna','canne',(.16,.20,.05),.8); add('filog','erba secca',(.34,.27,.10),.8); CIU=[ciuffo(i) for i in range(4)]; CIS=[]; n=0
while n<1500:
    x,y=RM_.uniform(-XB+.05,XB-.05),RM_.uniform(Y0+.05,Y1-.05); f=float(riva(x,y)); dc=abs(y-float(yc(x)))
    if f<1.0 or (x>2.4 and dc<.45): continue
    if n%2 and f>1.10 and not(x>2.6 and dc<.62): continue   # meta' sulle rive
    o=grp('ciuffi',ist(CIU[n%4],(x,y,float(terra(np.array(x),np.array(y)))),(0,0,RM_.uniform(0,6)),RM_.uniform(.8,1.8),LAG)); CIS.append((o,x,y,o.location.z)); n+=1
# ---- piattaforma: pali, ponte, torre a traliccio che si ribalta
PT=(.1,-.9); PIA=emp('piattaforma'); PIA.parent=LAG; k=Mk()
[k.asta((x,y,-.25),(x,y,.17),.020,'ruggine',10) for x in(-.48,-.16,.16,.48) for y in(-.34,0,.34)]; k.box((0,0,.185),(1.16,.86,.035),'plank'); k.box((0,0,.160),(1.18,.88,.02),'ruggine')
for q in(1,-1): k.asta((-.57,q*.42,.27),(.57,q*.42,.27),.005,'gialloc',6); k.asta((q*.57,-.42,.27),(q*.57,.42,.27),.005,'gialloc',6); [k.asta((x,q*.42,.20),(x,q*.42,.27),.004,'gialloc',6) for x in np.linspace(-.57,.57,9)]; [k.asta((q*.57,y,.20),(q*.57,y,.27),.004,'gialloc',6) for y in np.linspace(-.42,.42,7)]
k.box((-.40,.16,.29),(.26,.36,.18),'bianco'); k.box((-.40,.16,.385),(.30,.40,.015),'lamierab'); [k.box((-.40+x,-.024,.30),(.07,.006,.06),'litv') for x in(-.06,.06)]; [k.cil(.045,.13,c,(-.44+.10*i,-.30,.20)) for i,c in enumerate(('bluc','rossoc','bluc'))]; [k.asta((.34,-.34+.028*i,.215),(.34,.0,.215+.0) if 0 else (.54,-.34+.028*i,.215),.010,'ruggine',8) for i in range(9)]; k.box((.42,.24,.25),(.20,.24,.10),'gialloc'); k.obj('ponte',PIA)
TOR=emp('torre'); TOR.parent=PIA; TOR.location=(.06,-.20,.205); k=Mk(); HT=1.55; b0,b1=.20,.055; w_=lambda z:b0+(b1-b0)*z/HT; oy=.20; P_=lambda a,z:((w_(z))*(1 if a in(0,1) else -1),oy+(w_(z))*(1 if a in(1,2) else -1),z)
for a in range(4):
    k.asta(P_(a,0),P_(a,HT),.011,'rossoc',8); zz=[0,.24,.46,.67,.86,1.04,1.20,1.35,HT]
    for i in range(8): c_='bianco' if i%2 else 'rossoc'; k.asta(P_(a,zz[i+1]),P_((a+1)%4,zz[i+1]),.0065,c_,6); k.asta(P_(a,zz[i]),P_((a+1)%4,zz[i+1]),.005,c_,6); k.asta(P_((a+1)%4,zz[i]),P_(a,zz[i+1]),.005,c_,6)
k.box((0,oy,HT+.02),(.16,.16,.03),'gialloc'); k.cil(.045,.03,'nerof',(-.015,oy,HT+.05),(0,pi2,0)); k.palla((0,oy,HT+.13),.020,'rossosp',n=8); k.asta((0,oy,HT),(0,oy,.20),.007,'acciaioc',8); k.box((0,oy,.95),(.07,.05,.11),'gialloc'); k.cil(.055,.06,'nerof',(0,oy,.02)); k.obj('traliccio',TOR); PIA.location=(PT[0],PT[1],0); grp('piattaforma',*tutti(PIA))
# ---- chiatte, rimorchiatore, pescherecci
def chiatta(c,car):
    k=Mk(); k.add([(-.25,-.085,.0),(.25,-.085,.0),(.25,.085,.0),(-.25,.085,.0),(-.28,-.09,.065),(.28,-.09,.065),(.28,.09,.065),(-.28,.09,.065)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c); k.box((0,0,.068),(.53,.165,.008),'ruggine'); [k.box((x,0,.078),(.010,.17,.012),'nerof') for x in(-.25,.25)]
    if car==0: [k.asta((-.2,-.05+.02*i,.082+.016*(i%2)),(.2,-.05+.02*i,.082+.016*(i%2)),.009,'ruggine',8) for i in range(6)]
    if car==1: [k.box((-.14+.14*i,0,.105),(.11,.12,.06),('bluc','gialloc','rossoc')[i]) for i in range(3)]
    if car==2: k.cil(.05,.10,'lamierab',(-.12,0,.07)); k.cil(.05,.10,'lamierab',(.0,0,.07)); k.box((.14,0,.10),(.12,.10,.06),'bianco')
    return k.mesh('chiatta')
CHM=[chiatta(c,i) for i,c in enumerate(('ruggine','nerof','rossoc'))]; CHI=[grp('chiatte',ist(CHM[i%3],par=LAG,sc=1.15)) for i in range(11)]
def scafo(k,L,l,h,c): v=[(-L*.45,-l*.38,0),(L*.28,-l*.38,0),(L*.44,0,0),(L*.28,l*.38,0),(-L*.45,l*.38,0),(-L*.5,-l*.5,h),(L*.25,-l*.5,h),(L*.52,0,h*1.35),(L*.25,l*.5,h),(-L*.5,l*.5,h)]; k.add(v,[(4,3,2,1,0),(5,6,7,8,9)]+[(i,(i+1)%5,5+(i+1)%5,5+i) for i in range(5)],c)
RIM=emp('rimorchiatore'); RIM.parent=LAG; k=Mk(); scafo(k,.50,.20,.10,'rossoc'); k.box((-.03,0,.125),(.26,.13,.05),'bianco'); k.box((.03,0,.185),(.12,.11,.075),'bianco'); k.box((.03,0,.228),(.15,.135,.012),'rossoc'); [k.box((.092,y,.19),(.004,.028,.035),'litv') for y in(-.034,0,.034)]; [k.box((.03+x,q*.056,.19),(.032,.004,.035),'litv') for x in(-.03,.02) for q in(1,-1)]; k.cil(.026,.11,'nerof',(-.10,0,.15)); k.cil(.0275,.025,'gialloc',(-.10,0,.215)); k.asta((.03,0,.23),(.03,0,.33),.004,'nerof',6); [k.lat([(.012,-.008),(.024,-.008),(.024,.008),(.012,.008),(.012,-.008)],'gomma',(x,q*.103,.07),(pi2,0,0),12) for x in(-.18,-.06,.06) for q in(1,-1)]; k.obj('scafo rimorchiatore',RIM); RIM.scale=(1.25,)*3; grp('rim',*tutti(RIM))
def peschereccio(c):
    k=Mk(); scafo(k,.46,.17,.085,c); k.box((.07,0,.13),(.12,.10,.09),'bianco'); k.box((.07,0,.178),(.15,.12,.010),c); k.box((.132,0,.14),(.004,.07,.035),'litv'); k.asta((-.02,0,.08),(-.02,0,.34),.006,'plank',6); [k.asta((-.02,0,.12),(-.06,q*.15,.31),.004,'plank',6) for q in(1,-1)]; [k.asta((-.02,0,.33),(-.06,q*.15,.31),.0015,'nerof',4) for q in(1,-1)]; [k.add([(-.04,q*.02,.10),(-.06,q*.145,.30),(-.05,q*.06,.10)],[(0,1,2),(2,1,0)],'muschio') for q in(1,-1)]; return k.mesh('peschereccio')
PEM=[peschereccio(c) for c in('bianco','bluc','verdel')]; PES=[grp('pesca',ist(PEM[i%3],par=LAG,sc=1.1)) for i in range(5)]
SPR=[(ist(Mk().palla((0,0,0),.016,'spruz',n=8).mesh('goccia') if i==0 else None,par=LAG) if i==0 else None) for i in range(1)]; gm=SPR[0].data; SPR=SPR+[ist(gm,par=LAG) for _ in range(119)]; grp('spruzzi',*SPR); SPD=[(RM_.uniform(0,2*math.pi),RM_.uniform(.15,1.0),RM_.uniform(.5,1.0),RM_.uniform(.4,1.5)) for _ in SPR]
NUB=[(ist(OVB[i%4],par=LAG),RM_.uniform(-1,1),RM_.uniform(0,1),RM_.uniform(.6,1.3)) for i in range(26)]; grp('nebbia',*[o for o,_,_,_ in NUB])
# ---- cascata: dal canale al cratere
cs,cw=np.meshgrid(np.linspace(0,1,120),np.linspace(-1,1,44)); CAS=griglia('cascata',cs,cw,cs*0,'lacq',LAG); grp('cascata',CAS); CX=3.92
def fai_cascata(t):
    s=cs*2.6; oriz=1.05; x=XB-.9-np.minimum(s,oriz)*1.0; c=np.clip(s-oriz,0,9); x=x-.50*np.sqrt(c+1e-9)*.9; z=-.055-.93*c**1.25; yy=yc(np.maximum(x,CX)); W_=.40*(1+.10*np.sin(6*c)+.25*c); a=.018*np.sin(cw*17+2*np.sin(s*3-t*7))*np.clip(c*3,0,1); f=.5+.5*np.sin(cw*15+2.6*np.sin(cw*6.3+1)+1.7*np.sin(s*4.1-t*8+cw*3)); g=.5+.5*np.sin(s*8-t*15+5*np.sin(cw*4.3)+3*np.sin(cw*11)); agg(CAS,x+a,yy+cw*W_,z+a*.5,np.clip(c*1.5,0,1)*(.38+.50*f**2+.50*g**2))
# ---- miniera in superficie: castelletto, capannone con orologio, mucchio di sale
MX,MY=4.45,3.1; gz=float(terra(np.array(MX),np.array(MY)))+.01; SUP=emp('miniera'); SUP.parent=LAG; SUP.location=(MX,MY,gz); k=Mk(); k.box((.10,-.18,-.008),(2.20,2.62,.03),'walk')
k.box((.25,.45,.42),(1.35,.85,.84),'lamierab'); [k.box((-.42+.05*i,.022,.42),(.010,.010,.84),'grigioc') for i in range(28)]; k.add([(-.48,-.02,.84),(.98,-.02,.84),(.98,.92,.84),(-.48,.92,.84),(-.48,.45,1.08),(.98,.45,1.08)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(3,2,1,0)],'rossoc')
k.box((.10,.012,.19),(.34,.02,.38),'nero1'); k.box((.10,.006,.39),(.40,.03,.03),'gialloc'); [k.box((.10+q*.185,.006,.19),(.03,.03,.40),'gialloc') for q in(1,-1)]; [k.box((x,.012,.56),(.15,.012,.13),'litv') for x in(.48,.72)]; [k.box((x,.004,.56),(.008,.008,.13),'bianco') for x in(.48,.72)]
k.lat([(1e-4,0),(.118,0),(.118,.022),(1e-4,.022)],'nerof',(.10,.016,.605),(pi2,0,0),36); k.lat([(1e-4,0),(.105,0),(.105,.004),(1e-4,.004)],'casco',(.10,-.007,.605),(pi2,0,0),36)
for i in range(12): a=i*math.pi/6; k.box((.10+.088*math.sin(a),-.013,.605+.088*math.cos(a)),(.006,.004,.020 if i%3 else .028),'nerof',(0,a,0))
k.asta((.10,-.014,.605),(.10-.052,-.014,.605),.0055,'nerof',6); k.asta((.10,-.016,.605),(.10,-.016,.605+.078),.0038,'nerof',6)   # le nove
tx_('SALT MINE',.10,(.10,-.004,.775),(pi2,0,0),'bianco',.003,SUP)
for q in(1,-1):   # castelletto con puleggia
    [k.asta((-.75+p*.20,q*.17,.0),(-.75+p*.06,q*.06,1.75),.016,'gialloc',8) for p in(1,-1)]; [k.asta((-.75+.20-.14*i/6,q*(.17-.11*i/6),1.75*i/6),(-.75-.20+.14*(i+1)/6,q*(.17-.11*(i+1)/6),1.75*(i+1)/6),.007,'gialloc',6) for i in range(6)]
k.box((-.75,0,1.77),(.26,.24,.03),'grigioc'); k.box((-.75,0,.16),(.42,.38,.32),'lamierab'); k.box((-.75,-.196,.13),(.20,.01,.24),'nero1'); k.palla((-.75,-.20,.30),.018,'lampm' if 'lampm' in M else 'lampc',n=8); k.lat([(.50,0),(.32,.17),(.16,.33),(.04,.42),(1e-4,.43)],'casco',(-.72,.72,0),n=30); k.obj('impianto',SUP,bev=0); PUL=ist(ruota(.15,8,'nerof'),(-.75,0,1.90),par=SUP); grp('sup',*tutti(SUP))
# ======== persone
def casco_(k,c,z=.160): k.lat([(1e-4,0),(.036,0),(.037,.004),(.027,.006),(.0265,.014),(.021,.027),(.010,.034),(1e-4,.035)],c,(0,0,z),n=20); k.box((0,0,z+.030),(.040,.006,.010),c); k.box((.030,0,z+.014),(.012,.016,.014),'nerof'); k.cil(.0075,.004,'lampc',(.035,0,z+.014),(0,pi2,0),12)
def corpo(k,pant,mag): k.lat([(1e-4,0),(.025,0),(.027,.012),(.026,.052)],pant,n=18); k.lat([(.0275,.050),(.030,.055),(.028,.095),(.013,.116),(1e-4,.117)],mag,n=18); k.lat([(.0285,.050),(.0305,.053),(.0305,.060),(.0285,.063)],'plank',n=18)
def testa(k,c): k.palla((0,0,.141),.0235,'skin',n=16); k.palla((.0232,0,.139),.0045,'skin',n=8); [k.palla((.0205,s*.0085,.1455),.0025,'dark',n=8) for s in(1,-1)]; casco_(k,c)
def uomo(nome,pant,mag,casco,par=None,attrezzi=False,lampada=0):   # ritorna (vuoto, testa, braccio destro, braccio sinistro, luce)
    e=emp(nome); e.parent=par; k=Mk(); corpo(k,pant,mag)
    if attrezzi: k.box((.004,-.031,.046),(.026,.012,.022),'plank'); k.asta((.0,-.034,.050),(.0,-.034,.072),.0026,'rossoc',6); k.asta((.009,-.034,.050),(.009,-.034,.068),.0024,'gialloc',6); [k.asta((.010,s*.0285,.056),(.008,s*.019,.112),.004,'tuta',6) for s in(1,-1)]; k.box((.026,0,.080),(.008,.026,.030),'tuta',(0,-.15,0))
    k.obj('corpo',e); h=emp('testa'); h.parent=e; k=Mk(); testa(k,casco); k.obj('capo',h); B=[]
    for q in(-1,1): a=Mk().asta((0,0,0),(.004,q*.010,-.055),.0065,mag,8).palla((.004,q*.010,-.060),.0078,'skin',n=8).obj('braccio',e,(0,q*.024,.104)); B.append(a)
    l=spot('lampada casco',(.045,0,.174),(0,-pi2,0),lampada,1.15,(1,.84,.60),h) if lampada else None
    if l: l.rotation_euler=(0,-pi2+.25,0); l.rotation_euler=Vector((1,0,-.25)).to_track_quat('-Z','Y').to_euler()
    return dict(e=e,h=h,bd=B[0],bs=B[1],l=l)
# ======== GALLERIA a 1.300 piedi: corre lungo x, parete di fondo verso +y, aperta davanti
GAL=emp('galleria'); GAL.location=(0,-5.0,Z+.06); GX0,GX1,GW,GH=-6.6,3.0,.95,1.20
def parete(nome,f,nu,nv,mt,g=.035,seme=0):   # f(u,v)->(punto,normale); scavo a colpi, irregolare
    u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv)); P,N=f(u,v); q=P@np.array([1,1.3,1.1]); d=g*(.6*np.sin(P[...,0]*5+seme)*np.sin(P[...,2]*6+P[...,1]*5)+.4*np.sin(P[...,0]*13+2*seme)*np.sin(P[...,2]*15+P[...,1]*11)+.3*np.sin(q*29)); P=P+N*d[...,None]; return griglia(nome,P[...,0],P[...,1],P[...,2],mt,GAL,None)
n_=lambda u,a:np.broadcast_to(np.array(a,float),u.shape+(3,)); LG=GX1-GX0
parete('pavimento',lambda u,v:(np.stack([GX0+LG*u,-GW-.05+2*(GW+.05)*v,0*u],-1),n_(u,(0,0,1))),380,60,'salep',.010,1)
parete('soffitto',lambda u,v:(np.stack([GX0+LG*u,GW-2*GW*v,0*u+GH],-1),n_(u,(0,0,-1))),380,60,'sale',.030,2)
APR=[(-4.9,-4.0),(-2.35,-1.45)]   # aperture verso altre camere
xs=[GX0]+[q for a in APR for q in a]+[GX1]
for i in range(0,len(xs),2): a,b=xs[i],xs[i+1]; parete('parete',lambda u,v,a=a,b=b:(np.stack([a+(b-a)*u,0*u+GW,GH*v],-1),n_(u,(0,-1,0))),int(40*(b-a)),48,'sale',.035,3+i)
for a,b in APR:
    for x,s in((a,1),(b,-1)): parete('spalla',lambda u,v,x=x,s=s:(np.stack([0*u+x,GW+1.1*(u if s>0 else 1-u),GH*v],-1),n_(u,(s,0,0))),40,40,'sale',.03,9)
    parete('fondo',lambda u,v,a=a,b=b:(np.stack([a+(b-a)*u,0*u+GW+1.1,GH*v],-1),n_(u,(0,-1,0))),40,40,'sale',.03,11); parete('suolo',lambda u,v,a=a,b=b:(np.stack([a+(b-a)*u,GW-.05+1.15*v,0*u],-1),n_(u,(0,0,1))),40,40,'salep',.01,12); parete('cielo',lambda u,v,a=a,b=b:(np.stack([a+(b-a)*u,GW+1.1-1.15*v,0*u+GH],-1),n_(u,(0,0,-1))),40,40,'sale',.03,13)
parete('testata',lambda u,v:(np.stack([0*u+GX0,-GW+2*GW*u,GH*v],-1),n_(u,(1,0,0))),60,40,'sale',.04,14)
k=Mk(); k.box(((GX0+GX1)/2,0,-.035),(LG+.3,2*GW+.3,.05),'base'); k.box(((GX0+GX1)/2,.10,GH+.13),(LG,2*GW+.1,.20),'strato4')
# parete destra con il cancello dell'ascensore (x=GX1), apertura y -.36..36, z 0...80
for c,d in(((GX1+.06,-.66,GH/2),(.14,.60,GH)),((GX1+.06,.66,GH/2),(.14,.60,GH)),((GX1+.06,0,1.0),(.14,.74,.42))): k.box(c,d,'sale')
for q in(1,-1): k.box((GX1-.02,q*.38,.41),(.07,.05,.82),'gialloc'); 
k.box((GX1-.02,0,.835),(.07,.84,.06),'gialloc'); [k.box((GX1-.058,-.36+.09*i,.835),(.004,.035,.06),'nerof',(.5,0,0)) for i in range(9)]; k.box((GX1+.75,0,.5),(.05,.9,1.3),'nero1'); [k.box((GX1+.44,q*.43,.5),(.66,.04,1.3),'nero1') for q in(1,-1)]
LAMPX=[-5.7,-4.3,-2.9,-1.5,-.1,1.3,2.35]
for x in LAMPX: k.asta((x,-.05,GH),(x,-.05,GH-.16),.005,'nerof',6); k.lat([(.018,.06),(.03,.055),(.085,.0),(.088,.002),(.032,.062)],'verdel',(x,-.05,GH-.23),n=24); k.palla((x,-.05,GH-.215),.030,'lampt',n=12)
k.asta((GX0+.1,.82,1.02),(GX1-.1,.82,1.02),.010,'nerof',8); k.asta((GX0+.1,.84,.97),(GX1-.1,.84,.97),.007,'rossoc',8); [k.box((x,.87,1.0),(.03,.09,.10),'grigioc') for x in np.arange(GX0+.3,GX1,.62)]   # cavi
# quadro elettrico
k.obj('struttura',GAL); QUAD=emp('quadro'); QUAD.parent=GAL; QUAD.scale=(.62,)*3; QUAD.location=(.62*.38,.95*.38,-.078); k=Mk(); QX,QY=.62,.80; k.box((QX,QY+.02,.47),(.40,.14,.56),'grigioc'); k.box((QX,QY-.052,.47),(.36,.008,.52),'lamierab'); k.box((QX,QY-.058,.700),(.30,.006,.060),'bianco'); [k.asta((QX+x,QY+.02,.75),(QX+x,QY+.06,1.70),.012,'nerof',8) for x in(-.10,0,.10)]; [k.box((QX+x,QY-.062,.46),(.022,.014,.20),'acciaioc') for x in(-.045,.045)]; k.box((QX,QY-.060,.25),(.24,.006,.06),'gialloc'); k.palla((QX-.12,QY-.060,.60),.014,'verdesp',n=10)
k.obj('quadro',QUAD); tx_('1500 FT LEVEL',.036,(QX,QY-.0625,.700),(pi2,0,0),'dark',.0015,QUAD); tx_('DANGER',.036,(QX,QY-.0645,.25),(pi2,0,0),'dark',.0015,QUAD); SPIA=Mk().palla((0,0,0),.014,'rossosp',n=10).obj('spia rossa',QUAD,(QX+.12,QY-.060,.60))
LEVA=emp('leva'); LEVA.parent=QUAD; LEVA.location=(QX,QY-.072,.38); k=Mk(); [k.box((x,0,.075),(.014,.010,.15),'brass') for x in(-.045,.045)]; k.box((0,0,.15),(.115,.016,.016),'nerof'); k.asta((0,0,.15),(0,0,.205),.008,'nerof',10); k.lat([(1e-4,0),(.013,.004),(.017,.03),(.013,.065),(1e-4,.07)],'rossoc',(0,0,.195),n=16); k.obj('lama',LEVA)
CANC=emp('cancello'); CANC.parent=GAL; k=Mk(); [k.box((0,-.34+.068*i,.40),(.014,.014,.78),'gialloc') for i in range(11)]; [k.box((0,0,z),(.018,.72,.016),'gialloc') for z in(.03,.28,.53,.78)]; k.obj('grata',CANC); CANC.location=(GX1+.02,0,0)
SPG=[Mk().palla((0,0,0),.032,m,n=14).obj('spia',GAL,(GX1-.07,0,.93)) for m in('rossosp','verdesp')]
GAB=emp('gabbia'); GAB.parent=GAL; k=Mk(); k.box((.36,0,.02),(.56,.72,.04),'plank'); k.box((.36,0,.80),(.58,.74,.05),'gialloc'); k.box((.62,0,.41),(.03,.70,.76),'grigioc'); [k.box((.36,q*.35,.41),(.54,.02,.76),'grigioc') for q in(1,-1)]; k.box((.36,0,.765),(.22,.30,.02),'lev1'); k.obj('cabina',GAB); GAB.location=(GX1+.03,0,0); LG_=area('luce gabbia',(GX1+.40,-5.0,Z+.80),(GX1+.38,-5.0,Z),.3,0,(1,.84,.6)); LG_.visible_glossy=False
# bobine, casse, attrezzi
k=Mk()
for x,y,r in((-.62,.60,.13),(-.95,.66,.10)): k.lat([(1e-4,0),(r,0),(r,.02),(r*.5,.02),(r*.5,.12),(r,.12),(r,.14),(1e-4,.14)],'plank',(x,y,.0),n=28); k.lat([(r*.85,.022),(r*.88,.07),(r*.85,.118)],'nerof',(x,y,0),n=28)
k.box((-.28,.72,.07),(.22,.18,.14),'plank'); k.box((1.55,.70,.10),(.30,.22,.20),'gialloc'); k.box((1.55,.70,.215),(.32,.24,.03),'nerof'); [k.cil(.05,.16,c,(1.95+.11*i,.74,0)) for i,c in enumerate(('bluc','rossoc'))]; k.obj('roba',GAL); CAS_=Mk().box((0,0,.03),(.11,.055,.06),'rossoc').asta((-.035,0,.075),(.035,0,.075),.004,'nerof',6).obj('cassetta',GAL,(-.20,.30,.005)); grp('galleria',*tutti(GAL),LG_)
LGA=[area('luce galleria',(x,-5.05,Z+.06+GH-.25),(x,-5.0,Z),.42,0,(1,.80,.55)) for x in LAMPX]; 
for l in LGA: l.visible_glossy=False; l.data.spread=2.0; grp('galleria',l)
# fango: canale che avanza in galleria verso +x
fx,fy=np.meshgrid(np.linspace(GX0,GX1+.02,300),np.linspace(-GW-.02,GW+.02,56)); FAN=griglia('colata',fx,fy,fx*0-.2,'fango',GAL); grp('fango',FAN)
def hf(x,y,t,xf,H): x=np.asarray(x,float); y=np.asarray(y,float); b=xf+.16*np.sin(y*4+t*2)+.10*np.sin(y*9-t*3); q=np.clip((b-x)/.75,0,1); k=np.sqrt(q*(2-q)); return -.03+k*(H+.03)+k*H*.22*(np.sin(x*7-t*9+1.2*np.sin(y*3))+.6*np.sin(x*13-t*13+y*5))*.5
def fai_fango(t,xf,H):
    z=hf(fx,fy,t,xf,H); q=np.clip((xf-fx)/.5,0,1); s=(.5+.5*np.sin(fx*9-t*10+2*np.sin(fy*5)+1.5*np.sin(fy*11)))**3; agg(FAN,fx,fy,z,np.where(fx<xf+.2,.50*s+.55*np.exp(-np.clip((xf-fx),0,9)*7),0))
def bidone(c): k=Mk(); r,h=.066,.185; k.lat([(1e-4,0),(r,0),(r*1.05,.004),(r,.010),(r,h*.32),(r*1.06,h*.345),(r,h*.37),(r,h*.63),(r*1.06,h*.655),(r,h*.68),(r,h-.010),(r*1.05,h-.004),(r*.97,h),(r*.95,h-.008),(1e-4,h-.008)],c,(0,0,-h/2),n=28); k.cil(.010,.006,'nerof',(.035,0,h/2-.010),n=10); return k.mesh('bidone')
BDM=[bidone(c) for c in('bluc','rossoc','gialloc','ruggine')]; BID=[grp('bidoni',ist(BDM[(i*3+i//4)%4],par=GAL,sc=1.12)) for i in range(11)]; BDD=[(.10+.27*i+RM_.uniform(-.07,.07),RM_.uniform(-.62,.62),RM_.uniform(0,6),RM_.uniform(-1,1)) for i in range(11)]
# elettricista e gli altri otto; quattro uomini oltre le luci; camion
GAD=uomo('elettricista','tuta','camicia','casco',None,True,1.6); GAD['e'].scale=(2.05,)*3; grp('gad',*tutti(GAD['e']))
COLR=[('plank','ocra','cascog'),('dark','rossoc','casco'),('tuta','bluc','cascog'),('grigioc','ros','cascor'),('dark','verdel','casco'),('plank','azz','cascog'),('tuta','cream','casco'),('grigioc','ocra','cascog')]
OTTO=[uomo('minatore',a,b,c,GAL,False,0) for a,b,c in COLR]; OTP=[(1.95,.34,-.5),(1.62,.10,-.2),(2.28,.55,-.35),(1.70,-.42,.3),(1.28,.38,-.4),(1.30,-.12,.1),(2.30,.06,0),(1.02,-.48,.3)]
for u_ in OTTO: u_['e'].scale=(2.05,)*3; grp('otto',*tutti(u_['e']))
QUA=[uomo('uomo lontano',a,b,c,GAL,False,2.2) for a,b,c in COLR[2:6]]; QUP=[(-4.62,.38,-1.9),(-4.20,.62,-2.5),(-4.95,-.05,-.3),(-4.02,.12,2.7)]
for u_ in QUA: u_['e'].scale=(2.05,)*3; grp('quattro',*tutti(u_['e']))
k=Mk(); k.box((0,0,.10),(.50,.24,.12),'gialloc'); k.box((.06,0,.20),(.20,.20,.10),'gialloc'); k.box((.33,0,.10),(.20,.05,.05),'grigioc'); k.lat([(1e-4,0),(.05,.02),(.03,.10),(1e-4,.13)],'acciaioc',(.42,0,.10),(0,pi2,0),12); [k.cil(.055,.05,'gomma',(x,q*.15+.025,.055),(pi2,0,0),18) for x in(-.16,.16) for q in(1,-1)]; grp('quattro',k.obj('perforatrice',GAL,(-4.55,-.30,.0),(0,0,2.5)))
CAM=emp('camion'); CAM.parent=GAL; k=Mk(); k.box((0,0,.115),(.86,.32,.05),'nerof'); k.box((.30,0,.185),(.26,.33,.11),'bluc'); k.box((.04,0,.165),(.26,.34,.10),'bluc'); k.box((.04,0,.345),(.25,.31,.025),'bluc'); [k.box((x,q*.15,.28),(.018,.018,.13),'bluc') for x in(-.08,.16) for q in(1,-1)]; k.box((.04,0,.185),(.20,.26,.02),'plank'); k.box((-.26,0,.15),(.36,.34,.02),'plank'); [k.box((-.26,q*.165,.195),(.36,.014,.09),'bluc') for q in(1,-1)]; k.box((-.44,0,.195),(.014,.34,.09),'bluc'); k.box((.435,0,.17),(.012,.24,.06),'acciaioc'); k.box((.44,0,.115),(.03,.35,.03),'acciaioc'); [k.cil(.030,.010,'faros',(.432,q*.125,.195),(0,pi2,0),18) for q in(1,-1)]; [k.palla((-.45,q*.14,.16),.013,'rossosp',n=8) for q in(1,-1)]; k.obj('carrozzeria',CAM)
w=Mk(); w.cil(.068,.055,'gomma',(0,.0275,0),(pi2,0,0),22); w.cil(.034,.060,'bianco',(0,.030,0),(pi2,0,0),14); w.box((0,0,0),(.05,.064,.010),'nerof'); WM=w.mesh('ruota camion'); RTC=[ist(WM,(x,q*.165,.068),par=CAM) for x in(-.27,.29) for q in(1,-1)]; AUT=uomo('autista','dark','rossoc','casco',CAM); AUT['e'].location=(.03,.07,.16); AUT['e'].scale=(1.15,)*3
FARI=[spot('faro',(.46,q*.125,.195),Vector((1,0,-.10)).to_track_quat('-Z','Y').to_euler(),70,1.1,(1,.88,.66),CAM) for q in(1,-1)]; PAS=[uomo('passeggero',a,b,c,CAM) for a,b,c in COLR[2:6]]
for i,u_ in enumerate(PAS): u_['e'].location=(-.17-.16*(i//2),.075*(1 if i%2 else -1),.160); u_['e'].scale=(1.5,)*3; grp('passeggeri',*tutti(u_['e']))
_p=set(GR['passeggeri']); grp('camion',*[o for o in tutti(CAM) if o not in _p])
# ======== SEZIONE: blocco in piedi sulla scrivania. Lago in cima, tre livelli, pozzo dell'ascensore
SX,SY=0,-6.6; SEZ=emp('sezione'); SEZ.location=(SX,SY,Z+.06); HS=4.30; B2,D2=1.85,.48; PZ=1.28; LV=[1.90,1.16,.52]; HL=.25
def strato(z0,z1,mt,y0=-D2,y1=D2):   # banda orizzontale interrotta dal pozzo
    k.box(((-B2+PZ-.09)/2,(y0+y1)/2,(z0+z1)/2),(B2+PZ-.09,y1-y0,z1-z0),mt); k.box(((PZ+.09+B2)/2,(y0+y1)/2,(z0+z1)/2),(B2-PZ-.09,y1-y0,z1-z0),mt); k.box((PZ,(y0+.20+y1)/2,(z0+z1)/2),(.18,y1-y0-.20,z1-z0),'strato3')
k=Mk(); k.box((0,0,-.03),(2*B2+.24,2*D2+.24,.06),'base')
for z0,z1,mt in((3.98,4.16,'strato1'),(3.74,3.98,'strato2'),(3.44,3.74,'strato3'),(3.16,3.44,'strato4')): strato(z0,z1,mt)
zz=[0]+[q for z in LV[::-1] for q in(z,z+HL)]+[3.16]
for i in range(0,len(zz),2): strato(zz[i],zz[i+1],'sale')
for z in LV:   # camere: fondo, pilastri davanti e dietro
    k.box((0,.36,z+HL/2),(2*B2,.24,HL),'sale'); [k.box((x,-.33,z+HL/2),(.15,.28,HL),'sale') for x in(-1.72,-.86,-.02,.78)]; [k.box((x,.14,z+HL/2),(.16,.16,HL),'sale') for x in(-1.28,-.42,.36)]; k.box((1.76,-.1,z+HL/2),(.18,.70,HL),'sale')
k.obj('roccia',SEZ)
for i,z in enumerate(LV): k=Mk(); [k.palla((x,-.20,z+HL-.022),.020,f'lev{i}',(1.5,1.5,.6),n=10) for x in((-1.5,-1.07,-.64,-.22,.18,.57,1.0) if i<2 else (-.64,-.22,.18,.57,1.0))]; k.obj('luci livello',SEZ)
LVA=[area('luce livello',(.0 if i<2 else .25,SY-.15,Z+.06+z+HL-.03),(0,SY-.1,Z),.10,0,(1,.76,.45)) for i,z in enumerate(LV)]
for l in LVA: l.data.shape='RECTANGLE'; l.data.size=2.6 if l is not LVA[2] else 1.9; l.data.size_y=.12; l.rotation_euler=(0,0,0); l.visible_glossy=False; grp('sezione',l)
k=Mk(); k.asta((PZ-.07,-D2+.05,.3),(PZ-.07,-D2+.05,4.2),.006,'gialloc',6); k.asta((PZ+.07,-D2+.05,.3),(PZ+.07,-D2+.05,4.2),.006,'gialloc',6); gzs=4.16; k.box((PZ,.05,gzs+.07),(.9,.8,.14),'strato1'); [k.asta((PZ+p*.13,q*.11-.25,gzs+.12),(PZ+p*.04,q*.04-.25,gzs+.85),.010,'gialloc',6) for p in(1,-1) for q in(1,-1)]; [k.asta((PZ+.13-.09*i/4,-.36+.07*i/4,gzs+.12+.73*i/4),(PZ-.13+.09*(i+1)/4,-.36+.07*(i+1)/4,gzs+.12+.73*(i+1)/4),.005,'gialloc',6) for i in range(4)]; k.box((PZ,-.25,gzs+.86),(.14,.14,.02),'grigioc'); k.box((PZ+.28,.12,gzs+.29),(.34,.40,.30),'lamierab'); k.box((PZ+.28,.12,gzs+.45),(.38,.44,.03),'rossoc'); k.box((PZ+.28,-.085,gzs+.28),(.09,.01,.07),'litv'); k.obj('castelletto',SEZ); ist(ruota(.065,8,'nerof'),(PZ,-.25,gzs+.95),par=SEZ)
[ist(QU[i],(x,y,4.15),(0,0,i),.62,SEZ) for i,(x,y) in enumerate(((-1.68,.25),(-1.62,-.2),(.86+.02,.36)))]
SAS=ist(Mk().cil(.0045,1,'nerof',(0,0,0),n=6).mesh('cavo'),(PZ,-D2+.07,2),par=SEZ); SGA=Mk().box((0,0,0),(.13,.10,.19),'gialloc').box((0,-.052,0),(.10,.004,.145),'lev1').obj('gabbia piccola',SEZ,(PZ,-D2+.06,1)); LSG=None
lx,ly=np.meshgrid(np.linspace(-B2+.30,.84,130),np.linspace(-D2-.001,D2,26)); SLA=griglia('lago sezione',lx,ly,lx*0+4.24,'lacq',SEZ); fsx,fsz=np.meshgrid(np.linspace(-B2+.30,.84,130),np.linspace(0,1,12)); SLF=griglia('lago taglio',fsx,fsx*0-D2-.003,fsz,'lacq',SEZ); HX=-.62   # dove si apre la voragine
k=Mk(); k.box((-B2+.15,0,4.20),(.30,2*D2,.10),'strato1'); k.box((-B2+.15,0,4.255),(.30,2*D2,.02),'chiomaq'); k.obj('rive',SEZ)
VX,VS=np.meshgrid(np.linspace(-1,1,26),np.linspace(0,1,80)); VOR=griglia('voragine',VX,VX*0,VS,'fango',SEZ); grp('voragine',VOR)
SAC=[Mk().box((0,0,.5),(2*B2-.02,2*D2-.26,1),'fango').obj('acqua livello',SEZ,(0,-.005-.10,z)) for z in LV]; grp('acquasez',*SAC)
TRS=emp('piattaforma sezione'); TRS.parent=SEZ; ist(PIA.children[0].data,par=TRS); tq=emp('torre sezione'); tq.parent=TRS; tq.location=(.06,-.20,.205); ist(TOR.children[0].data,par=tq); TRS.scale=(.42,)*3; TRS.location=(.10,-.12,4.245)
SOM=[]   # persone nella sezione
for i in range(30):
    lv=(0,1,2,2,1,2)[i%6]; o=ist(R.choice(OPER+OM[:4]),par=SEZ,sc=.92); kk=ist(CAPM if 0 else (R.choice(CAPP)),(0,0,.15),par=o) if 0 else None; SOM.append((o,lv,RM_.uniform(-1.35,1.0),RM_.uniform(-.34,.02),RM_.uniform(0,6),RM_.uniform(.35,.6)))
grp('sezione',*[o for o in tutti(SEZ) if o not in GR['voragine'] and o not in GR['acquasez']]); LSZ=area('luce sezione',(SX-2.6,SY-4.2,Z+5.6),(SX,SY,Z+2.2),1.8,230,(1,.86,.70)); LSZ.visible_glossy=False; grp('sezione',LSZ)
def fai_sezione(t,vor,giu):   # vor 0..1: imbuto nel lago; giu 0..1: voragine che scende fino al livello di mezzo
    f=lambda x,y:4.245+.006*np.sin(x*9+t*2)*np.cos(y*5)-vor*.26*np.exp(-((x-HX)**2+(y+D2)**2)/.05); z=f(lx,ly); d=np.hypot(lx-HX,ly+D2); agg(SLA,lx,ly,z,vor*(.5+.5*np.sin(3*np.arctan2(ly+D2,lx-HX)+9*np.log(d+.05)+t*7))**2*np.exp(-d*1.6)*1.3); top=f(fsx,-D2); bot=4.07-.0*fsx; agg(SLF,fsx,fsx*0-D2-.004,bot+(top-bot)*fsz,vor*np.exp(-np.abs(fsx-HX)*5)*(.4+.6*np.sin(fsz*9+t*9)**2))
    if giu>0: fo=4.08-(4.08-LV[1]-HL+.02)*giu; s=VS; wd=(.20*(1-s)**1.5+.055+.012*np.sin(s*26+t*3))*min(1,giu*3); zz_=4.10+(fo-4.10)*s; agg(VOR,HX+VX*wd+.05*np.sin(s*7)*s,-D2-.006-.03*np.sqrt(np.clip(1-VX**2,0,1)),zz_,.55*(.5+.5*np.sin(s*40-t*-14*-1+3*VX))**3+.25)
# ======== telefono
TEL=emp('telefono'); TEL.location=(-1.5,-5.6,Z); k=Mk(); k.add([(-.62,-.50,0),(.62,-.50,0),(.62,.50,0),(-.62,.50,0),(-.56,-.46,.16),(.56,-.46,.16),(.50,.42,.46),(-.50,.42,.46)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'nerot' if 'nerot' in M else 'dark')
pn=math.atan2(.30,.88); ca,sa=math.cos(pn),math.sin(pn); pp=lambda x,v,h=0:(x,-.46+v*ca-h*sa,.16+v*sa+h*ca)
[k.box(pp(-.15+.15*i,.13+.125*j,.016),(.105,.085,.035),'casco',(pn,0,0)) for i in range(3) for j in range(4)]; k.box(pp(0,.80,.010),(.94,.16,.03),'dark',(pn,0,0)); [k.cil(.05,.05,'dark',pp(x,.76,0),(pn,0,0),16) for x in(-.33,.33)]
k.obj('apparecchio',TEL,bev=.018); CRN=emp('cornetta'); CRN.parent=TEL; CRN.location=pp(0,.78,.12); k=Mk(); k.box((0,0,.055),(.86,.11,.075),'nerolu'  if 'nerolu' in M else 'dark'); [k.cil(.115,.10,'dark',(x,0,-.045),(0,0,0),28) for x in(-.42,.42)]; k.obj('ricevitore',CRN,bev=.02)
for j,c in enumerate('123456789*0#'): tx_(c,.055,pp(-.15+.15*(j%3),.13+.125*(3-j//3)-.0,.036),(pn,0,0),'dark',.001,TEL)
pf=[Vector((-.62+.0,-.1,.06))]+[Vector((-.72-.30*(i/90)+.045*math.cos(i*.9),-.12-.55*(i/90)+.0,.05+.045*math.sin(i*.9))) for i in range(91)]; k=Mk(); [k.asta(pf[i],pf[i+1],.010,'dark',6) for i in range(len(pf)-1)]; k.obj('filo',TEL); o=box('targa telefono','bianco',(0,-.66,.07),(.86,.05,.15),.008); o.parent=TEL; tx_('MINE OFFICE',.095,(0,-.687,.07),(pi2,0,0),'dark',.001,TEL); grp('telefono',*tutti(TEL)); M['dark'].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.6
LTE=area('luce telefono',(-3.6,-7.6,Z+2.6),(-1.5,-5.6,Z+.2),.9,90,(1,.78,.50)); grp('telefono',LTE)
# ======== scena
def scena(t=0,gruppi=('lago','alberi','ciuffi'),lv=-.02,vort=None,crat=None,rig=0,rigp=None,chi=None,rim=None,pesca=None,spruzzo=None,nebbia=None,cade=None,luce=1,lampade=None,fango=None,bid=0,gad=None,otto=None,cam=None,leva=1,canc=0,gab=None,sez=None,liv=(1,1,1),corri=0,acq=(0,0,0),gpos=None,tel=0,ambiente=1,lampc=1,quattro=0):
    for n,os_ in GR.items():
        for o in os_: o.hide_render=n not in gruppi
    if 'lago' in gruppi:
        cr=cratere(gx,gy,crat); g=TG+cr; g=np.where(FR_<.985,np.minimum(g,quota(gx,gy,t,lv,vort)-.035),g) if vort and lv>-.5 else g; agg(TER,gx,gy,g,colora(g,cr),'col','color'); z=quota(wx,wy,t,lv,vort); agg(ACQ,wx,wy,z,schiuma(wx,wy,vort)); ACQ.hide_render=lv<-.9; SPA.hide_render=lv<-.1 and 'cascata' not in gruppi
        for L_ in(ALB,CIS):
            for o,x,y,z0 in L_:
                c=float(cratere(np.array(x),np.array(y),crat)) if crat and math.hypot(x-crat[0],y-crat[1])<crat[2]*1.25 else 0; o.location=(x,y,z0+c*1.0); q=min(1.5,-c*2.2); a=math.atan2(y-crat[1],x-crat[0]) if crat else 0; o.rotation_euler.x=q*math.sin(a) if 1 else 0; o.rotation_euler.y=-q*math.cos(a); o.hide_render=o.hide_render or c<-.75
    def naviga(o,x,y,rz,extra=0):   # segue la superficie, inclinato come l'acqua
        h=.06; q=lambda a,b:float(quota(a,b,t,lv,vort)); z=q(x,y); sx,sy=(q(x+h,y)-q(x-h,y))/(2*h),(q(x,y+h)-q(x,y-h))/(2*h); N=Vector((-sx,-sy,1)).normalized(); o.location=(x,y,z-.02+extra); o.rotation_euler=(N.to_track_quat('Z','Y').to_matrix()@Matrix.Rotation(rz,3,'Z')).to_euler() if abs(sx)+abs(sy)>.03 else (0,0,rz)
    def spirale(r0,a0,tau,giri):   # ritorna x,y,direzione oppure None se inghiottito
        r=r0*max(0,1-tau)**.62; a=a0+giri*(tau+1.2*tau**3); return None if tau>=1 else (vort[0]+r*math.cos(a),vort[1]+r*math.sin(a),a+pi2)
    if 'piattaforma' in gruppi:
        TOR.rotation_euler=(rig*2.02,0,0)
        if rigp is None: PIA.location=(*PT,0); PIA.rotation_euler=(.06*sm(rig*3-.3) if rig else 0,0,0)
        else: PIA.location=(rigp[0],rigp[1],rigp[2]); PIA.rotation_euler=rigp[3]
    if chi is not None:
        for i,o in enumerate(CHI):
            p=chi(i); 
            if p is None: o.hide_render=True
            elif len(p)==3: naviga(o,*p)
            else: q=spirale(*p); (setattr(o,'hide_render',True) if q is None else naviga(o,*q))
    if rim is not None:
        q=rim if len(rim)==3 else spirale(*rim)
        if q is None: [setattr(o,'hide_render',True) for o in tutti(RIM)]
        else: naviga(RIM,*q)
    if pesca is not None:
        for i,o in enumerate(PES): x=pesca(i); o.location=(x,float(yc(x))+.13*(-1)**i,-.065+.012*math.sin(t*4+i)); o.rotation_euler=(.07*math.sin(t*3.1+i),.05*math.sin(t*2.7+i*2),math.atan2(.2*math.cos(x*.9),1)+.10*math.sin(t*1.7+i)); o.hide_render=o.hide_render or x>XB-.3
    if 'cascata' in gruppi: fai_cascata(t)
    if spruzzo is not None:   # (x,y,z,tempo dall'urto,forza)
        sx,sy,sz,ts,fo=spruzzo
        for o,(a,r,v,s) in zip(SPR,SPD): z=fo*(2.1*v*ts-2.6*ts*ts); o.location=(sx+fo*r*ts*math.cos(a)*1.1,sy+fo*r*ts*math.sin(a)*.8,sz+z); o.scale=(s,)*3; o.hide_render=o.hide_render or ts<=0 or z<-.02
    if nebbia is not None:
        nx_,ny_,nz_,am,sc=nebbia
        for o,a,b,c in NUB: f=(t*.55*c+b)%1; o.location=(nx_+am*a,ny_+am*(b-.5)*1.6,nz_+.45*f*sc*3); o.scale=(sc*c*(.35+.9*f)*(1-.5*f),)*3; o.rotation_euler=(a*3,b*3,t*.3)
    # galleria
    if 'galleria' in gruppi:
        f=lampade if lampade is not None else (lambda i:1)
        LT_.default_value=9*max(f(i) for i in range(7)) if lampade else 9
        for i,l in enumerate(LGA): l.data.energy=6.5*f(i)
        LEVA.rotation_euler.x=(1-leva)*2.35; SPIA.hide_render=SPIA.hide_render or leva>.5; CANC.location.y=.66*canc; [setattr(o,'hide_render',(i==0)==(canc>.05)) for i,o in enumerate(SPG)]; GAB.location.z=gab if gab is not None else 2.5; LG_.data.energy=0 if gab is None or gab>.5 else 9
        for o in tutti(GAB): o.hide_render=gab is None or gab>.9
    if fango is not None:
        xf,H=fango; fai_fango(t,xf,H)
        for o,(dx,y,p,w) in zip(BID,BDD):
            x=xf+bid-.05-dx*1.55; x=x if x<GX1-.35 else GX1-.35-.02*dx; z=float(hf(x,y,t,xf,H)); o.location=(x,y*.9+.05*math.sin(t*2+p),max(.074,z+.035)); o.rotation_euler=(pi2+.25*math.sin(t*3.1+p),.35*math.sin(t*2.3+p)+.5*w,p+t*(.9*w)+.5*math.sin(t*1.9+p)); o.hide_render=o.hide_render or x<GX0+.2
    if gad is not None:   # dict: p, r, testa, su (alza la testa), bd, bs, passo, sul: 'lago' o galleria
        e=GAD['e']; par={'lago':LAG}.get(gad.get('sul'),GAL); e.parent=par; x,y=gad['p'][:2]; z0=gad['p'][2] if len(gad['p'])>2 else (float(terra(np.array(x),np.array(y))+cratere(np.array(x),np.array(y),crat)) if gad.get('sul') else .006); ps=gad.get('passo',0); e.location=(x,y,z0+.022*abs(math.sin(t*9))*ps); e.rotation_euler=(.05*math.sin(t*9)*ps,.10*ps,gad.get('r',0)); GAD['h'].rotation_euler=(0,-gad.get('su',0),gad.get('testa',0)); GAD['h'].location.z=0; e.scale=(gad.get('sc',2.05),)*3
        for o,q in((GAD['bd'],gad.get('bd',0)),(GAD['bs'],gad.get('bs',0))): o.rotation_euler=(0,-q+.5*math.sin(t*9+(0 if o is GAD['bd'] else math.pi))*ps,0)
        GAD['l'].data.energy=1.6*gad.get('lam',1)
    LC_.default_value=14*lampc
    if otto is not None:
        for i,(u_,(x,y,r)) in enumerate(zip(OTTO,OTP)): u_['e'].location=(x,y,.006+.006*math.sin(t*1.7+i)); u_['e'].rotation_euler=(.03*math.sin(t*1.3+i),0,r+.12*math.sin(t*.8+i*2)); u_['h'].rotation_euler.z=.35*math.sin(t*.9+i*1.9); u_['h'].rotation_euler.y=-.12*otto; u_['bd'].rotation_euler.y=-.2-.2*math.sin(t*1.4+i)
    if quattro:
        for i,(u_,(x,y,r)) in enumerate(zip(QUA,QUP)): u_['e'].location=(x,y,.006); u_['e'].rotation_euler=(0,.06*math.sin(t*3+i),r); u_['h'].rotation_euler.z=.25*math.sin(t*1.1+i*2); u_['bd'].rotation_euler.y=-1.0-.5*math.sin(t*(7 if i%2 else 4)+i); u_['bs'].rotation_euler.y=-.8-.2*math.sin(t*3+i)
    if cam is not None:   # x,y,rotazione,strada,(dove)
        CAM.parent=LAG if len(cam)>4 else GAL; CAM.location=(cam[0],cam[1],(cam[4] if len(cam)>4 else .004)+.004*math.sin(t*23)); CAM.rotation_euler=(.01*math.sin(t*17),.012*math.sin(t*13),cam[2]); CAM.scale=(cam[5],)*3 if len(cam)>5 else (1,1,1); [setattr(o.rotation_euler,'y',cam[3]/.068) for o in RTC]; [setattr(l.data,'energy',0 if len(cam)>4 else 70) for l in FARI]
    if 'sezione' in gruppi:
        for i in range(3): LEV[i].default_value=.05+6*liv[i]; LVA[i].data.energy=7.5*liv[i]
        v,gi=sez or (0,0); fai_sezione(t,v,gi); tq.rotation_euler=(1.9*rig,0,0)
        z=gpos if gpos is not None else LV[1]+.10; SGA.location.z=z; SAS.location.z=z+.09; SAS.scale=(1,1,max(.01,gzs+.86-z-.09))
        for s_,q,z0 in zip(SAC,acq,LV): s_.scale.z=max(.001,q*HL); s_.hide_render=s_.hide_render or q<=.01
        for i,(o,l,x,y,p,v_) in enumerate(SOM): dx=max(0,corri-.10*(i%4))*v_; X_=min(1.06-.05*(i%5),x+dx) if x<1.0 else x; mv=dx>0 and X_<1.0; o.location=(X_,y,LV[l]+.002+(.016*abs(math.sin(t*11+p)) if mv else 0)); o.rotation_euler=(0,.12 if mv else 0,0 if mv else p); o.hide_render=o.hide_render or (gi>0 and l>0)
        for o in tutti(TRS): o.hide_render=o.hide_render or gi>0
    LL.data.energy=1900*luce; LF.data.energy=2300*luce; LR.data.energy=560*luce; W.node_tree.nodes['Background'].inputs[1].default_value=.80*ambiente; em.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.6*max(.15,luce)
# ---- i 51 in superficie, davanti al capannone
SAL=[]; r_=random.Random(8)
for i in range(51):
    a,b,c=COLR[i%8]; u_=Mk(); corpo(u_,a,b); testa(u_,c); [u_.asta((0,q*.024,.104),(.006,q*.040,.045),.0065,b,6) for q in(1,-1)] if i%3 else [u_.asta((0,q*.024,.104),(.018,q*.046,.165),.0065,b,6) for q in(1,-1)]
    if i<10: SALM=globals().setdefault('SALM',[]); SALM.append(u_.mesh('salvo'))
    o=ist(SALM[i%10],par=LAG,sc=1.02); rr,cc=divmod(i,13); SAL.append((o,3.68+.118*cc+(.06 if rr%2 else 0)+r_.uniform(-.02,.02),1.98+.15*rr+r_.uniform(-.02,.02),r_.uniform(-.3,.3)))
grp('salvi',*[o for o,_,_,_ in SAL]); _sc=scena
def scena(folla=None,esulta=0,**s):
    _sc(**s); t=s.get('t',0)
    if folla is not None:
        for i,(o,x,y,a) in enumerate(SAL): f=sm((folla*1.15-i/51)/.12); yy=3.05+(y-3.05)*f; xx=4.55+(x-4.55)*f; o.location=(xx,yy,gz+.012+(.014*abs(math.sin(t*12+i)) if 0<f<1 else .030*esulta*abs(math.sin(t*6+i*1.3)))); o.rotation_euler=(0,0,-pi2+a); o.hide_render=o.hide_render or f<=.01
for i,q in enumerate(SOM): q[0].data=SALM[(i*3)%10]; q[0].scale=(.86,)*3
