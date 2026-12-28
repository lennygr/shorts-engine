# render.py <progetto> <larghezza> <altezza> <campioni> <fps> <parte> <parti> <uscita>  |  parte="1,2,3.5" + parti=t : istanti singoli
import sys,os,time,importlib,importlib.util
QUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,QUI)
import bpy
a=sys.argv[1:]; sp=importlib.util.spec_from_file_location('regia',a[0]+'/regia.py'); G=importlib.util.module_from_spec(sp); sp.loader.exec_module(G)
SET=getattr(G,'SET','plastico')
if SET=='plastico' and not os.path.exists(QUI+'/dati/h.npy'): os.system(f'"{sys.executable}" {QUI}/onda.py')
P=importlib.import_module(SET)
P.setup(int(a[1]),int(a[2]),int(a[3])); fps=float(a[4]); os.makedirs(a[7],exist_ok=True); N=int(G.DUR*fps)
L=[(int(round(float(x)*100)),float(x)) for x in a[5].split(',')] if a[6]=='t' else [(f,f/fps) for f in range(N) if f%int(a[6])==int(a[5])]  # fotogrammi alternati: blocchi di durata simile
for f,t in L:
    p=os.path.abspath(f'{a[7]}/{f:05d}.png'); c,s,i=G.fotogramma(t); P.scena(**s); P.look(c['loc'],c['tgt'],c['lens'],c['focus'],c['ap'],c['roll']); P.S.render.filepath=p; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,i,round(time.time()-q,1),flush=True)
