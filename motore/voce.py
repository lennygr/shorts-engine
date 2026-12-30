# voce.py <progetto> [fissi] : legge copione.json, scrive voce.wav e tempi.json (modelli Kokoro nella cartella KOKORO)
# "fissi" conserva i tempi esistenti: serve a correggere la pronuncia di un video gia' renderizzato
import sys,json,os,re,numpy as np,soundfile as sf
U='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); D='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
def due(n): return U[n] if n<20 else D[n//10]+('-'+U[n%10] if n%10 else '')
def anno(n):   # 1860 -> eighteen sixty, 1905 -> nineteen oh five, 1900 -> nineteen hundred, 2008 -> two thousand eight
    s,r=divmod(n,100)
    if 2000<=n<2010: return 'two thousand'+(' '+U[r] if r else '')
    return due(s)+(' hundred' if r==0 else ' oh '+U[r] if r<10 else ' '+due(r))
def dire(t):   # i sottotitoli tengono le cifre, la voce riceve parole; ogni altra cifra va scritta a parole nel copione
    t=re.sub(r"\b(1[0-9]{3}|20[0-9]{2})s\b",lambda m:re.sub(r'y$','ie',anno(int(m[1])))+'s',t); t=re.sub(r'\b(1[0-9]{3}|20[0-9]{2})\b',lambda m:anno(int(m[1])),t)
    if re.search(r'\d',t): raise SystemExit('ERRORE: cifre non anno nel copione, scrivile a parole: '+t)
    return t
if __name__=='__main__':
    from kokoro_onnx import Kokoro
    p=sys.argv[1]; fissi='fissi' in sys.argv; k=os.environ.get('KOKORO','.'); c=json.load(open(f'{p}/copione.json')); K=Kokoro(f'{k}/kokoro-v1.0.onnx',f'{k}/voices-v1.0.bin'); SR=24000
    def frase(t,v):
        for x,y in c.get('pronuncia',{}).items(): t=t.replace(x,y)   # nomi propri: grafia solo per la voce
        a,_=K.create(dire(t),voice=c['voce'],speed=v,lang='en-us'); on=np.where(np.abs(a)>.012)[0]; a=a[max(0,on[0]-240):on[-1]+900].astype('f4'); n=min(400,len(a)); a[-n:]*=np.linspace(1,0,n); return a
    if fissi:
        J=json.load(open(f'{p}/tempi.json')); w=np.zeros(int((J['durata']+.1)*SR),'f4')
        for f in J['frasi']:
            v=c['velocita']; L=f['a']-f['da']; a=frase(f['t'],v)
            for _ in range(4):
                if abs(len(a)/SR-L)<.03: break
                v*=len(a)/SR/L; a=frase(f['t'],v)
            i=int(f['da']*SR); w[i:i+len(a)]+=a; print(f['id'],round(L,2),round(len(a)/SR,2),'velocita',round(v,2))
    else:
        out=[np.zeros(int(.10*SR),'f4')]; t=.10; T=[]
        for f in c['frasi']:
            a=frase(f['t'],f.get('v',c['velocita'])); d=len(a)/SR; T.append(dict(id=f['id'],t=f['t'],da=round(t,3),a=round(t+d,3))); z=np.zeros(int(f['p']*SR),'f4'); out+=[a,z]; t+=d+len(z)/SR
        w=np.concatenate(out); json.dump(dict(durata=round(t,3),frasi=T),open(f'{p}/tempi.json','w'),indent=1); print('durata',round(t,2)); [print(x['da'],x['a'],x['id']) for x in T]
    w*=.89/np.abs(w).max(); sf.write(f'{p}/voce.wav',w,SR)
