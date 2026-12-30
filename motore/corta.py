# corta.py <progetto> : dalla voce lunga ricava la versione corta con le sole frasi in "corta" di copione.json (stesso render, altro montaggio)
import sys,json,os,shutil,soundfile as sf,numpy as np
p=sys.argv[1]; c=json.load(open(p+'/copione.json')); J=json.load(open(p+'/tempi.json')); w,SR=sf.read(p+'/voce.wav'); os.makedirs(p+'/corta',exist_ok=True); ant=.08; T=[]; M=[]; W=[np.zeros(int(.02*SR))]; t=.02; L=J['frasi']
for k,f in enumerate(L):
    if f['id'] not in c['corta']: continue
    a=f['da']-ant; b=L[k+1]['da']-ant if k+1<len(L) else J['durata']; n=round((b-a)*24)/24; M.append([round(t,4) if M else 0,round(a+(0 if M else -.02),4)]); x=w[int(a*SR):int((a+n)*SR)]; x=np.concatenate([x,np.zeros(int(n*SR)-len(x))]) if len(x)<int(n*SR) else x; W.append(x); T.append(dict(id=f['id'],t=f['t'],da=round(t+ant,3),a=round(t+ant+f['a']-f['da'],3))); t+=n
sf.write(p+'/corta/voce.wav',np.concatenate(W),SR); json.dump(dict(durata=round(t,3),frasi=T),open(p+'/corta/tempi.json','w'),indent=1); json.dump(M,open(p+'/corta/mappa.json','w'))
for f in('dati.json','contatori.json'):
    if os.path.exists(p+'/'+f): shutil.copy(p+'/'+f,p+'/corta/'+f)
print('corta',round(t,2),[f['id'] for f in T])
