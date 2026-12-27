# voce.py <progetto> : legge copione.json, scrive voce.wav e tempi.json (serve la cartella con i modelli Kokoro in KOKORO)
import sys,json,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
p=sys.argv[1]; k=os.environ.get('KOKORO','.'); c=json.load(open(f'{p}/copione.json')); K=Kokoro(f'{k}/kokoro-v1.0.onnx',f'{k}/voices-v1.0.bin'); SR=24000
out=[np.zeros(int(.10*SR),'f4')]; t=.10; T=[]
for f in c['frasi']:
    a,_=K.create(f['t'],voice=c['voce'],speed=c['velocita'],lang='en-us'); on=np.where(np.abs(a)>.012)[0]; a=a[max(0,on[0]-240):on[-1]+900].astype('f4'); n=min(400,len(a)); a[-n:]*=np.linspace(1,0,n)
    d=len(a)/SR; T.append(dict(id=f['id'],t=f['t'],da=round(t,3),a=round(t+d,3))); z=np.zeros(int(f['p']*SR),'f4'); out+=[a,z]; t+=d+len(z)/SR
w=np.concatenate(out); w*=.89/np.abs(w).max(); sf.write(f'{p}/voce.wav',w,SR); json.dump(dict(durata=round(t,3),frasi=T),open(f'{p}/tempi.json','w'),indent=1)
print('durata',round(t,2)); [print(x['da'],x['a'],x['id']) for x in T]
