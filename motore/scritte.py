# scritte.py <progetto> <cartella fotogrammi> <fps sorgente> <uscita.mp4> : ingrandisce a 1080x1920, disegna sottotitoli e dati, unisce l'audio
import sys,json,os,glob,subprocess,re,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
Q=os.path.dirname(os.path.abspath(__file__)); W,H=1080,1920
def font(px,w=700):
    f=ImageFont.truetype(Q+'/font/Lora-Italic-Variable.ttf',px); f.set_variation_by_axes([w]); return f
def lastra(righe):   # [(testo,px,colore,peso)] -> RGBA centrata, con ombra morbida
    im=Image.new('RGBA',(W,520),(0,0,0,0)); d=ImageDraw.Draw(im); y=40
    for s,px,c,w in righe:
        f=font(px,w); l=d.textlength(s,font=f); d.text(((W-l)/2,y),s,font=f,fill=c); y+=int(px*1.18)
    a=im.getchannel('A'); o=Image.new('RGBA',im.size,(0,0,0,0)); 
    for r,k in((14,.85),(5,.75)): b=a.filter(ImageFilter.GaussianBlur(r)).point(lambda v,k=k:min(255,int(v*k*1.5))); q=Image.new('RGBA',im.size,(8,4,2,255)); q.putalpha(b); o=Image.alpha_composite(o,q)
    return np.array(Image.alpha_composite(o,im)),y
def gruppi(T):
    G=[]
    for f in T['frasi']:
        L=[]
        for cl in re.findall(r'[^.,?!]+[.,?!]?',f['t']):
            ws=cl.split(); n=len(ws)
            if not n: continue
            best=[0]+[1e9]*n; da=[0]*(n+1)          # divide ogni proposizione in gruppi equilibrati
            for j in range(1,n+1):
                for i in range(max(0,j-4),j):
                    l=len(' '.join(ws[i:j])); c=best[i]+(l-14)**2+(600 if l>19 else 0)+(60 if j-i==1 and n>1 and l<9 else 0)
                    if c<best[j]: best[j]=c; da[j]=i
            j=n; g=[]
            while j: g.insert(0,' '.join(ws[da[j]:j])); j=da[j]
            L+=g
        peso=[len(re.sub(r'\W','',x))+1.2*x.count(' ')+(3.2 if x[-1] in '.?!,' else 0) for x in L]; peso[-1]-=2.4; t=f['da']; tot=sum(peso)
        for x,p in zip(L,peso): e=t+(f['a']-f['da'])*p/tot; G.append((t,e,x)); t=e
    return [(a,(G[i+1][0] if i+1<len(G) and G[i+1][0]-b<.25 else b+.18),x) for i,(a,b,x) in enumerate(G)]
def sopra(fr,im,yc,al,sc=1.):
    if al<=0: return
    if sc!=1.: M=cv2.getRotationMatrix2D((W/2,im.shape[0]/2),0,sc); im=cv2.warpAffine(im,M,(W,im.shape[0]),flags=cv2.INTER_LINEAR)
    y=int(yc); r=fr[y:y+im.shape[0]]; im=im[:r.shape[0]]; a=im[:,:,3:4].astype('u2')*int(al*256)>>8; r[:]=((r*(255-a)+im[:,:,:3].astype('u2')*a)//255).astype('u1')
if __name__=='__main__':
    p,src,fs,out=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]; T=json.load(open(p+'/tempi.json')); D={f['id']:f for f in T['frasi']}
    G=[(a,b,lastra([(x,88 if len(x)<16 else 78,(255,250,240),700)])[0]) for a,b,x in gruppi(T)]
    K=[]
    for q in json.load(open(p+'/dati.json')):
        if q['f'] not in D: continue
        a=D[q['f']]['da']+q.get('d',.15); K.append((a,min(a+2.6,D[q['f']]['a']+.15),lastra([(q['g'],138,(255,196,96),700)]+([(q['p'],50,(255,246,230),600)] if q['p'] else []))[0]))
    MP=json.load(open(p+'/mappa.json')) if os.path.exists(p+'/mappa.json') else None   # versione corta: [inizio corto, inizio lungo]
    CO=[]   # contatori: numero che cambia mentre si guarda
    for q in (json.load(open(p+'/contatori.json')) if os.path.exists(p+'/contatori.json') else []):
        if q['f'] in D: a=D[q['f']]['da']+q['d']; CO.append((a,a+q['dur'],a+q['dur']+q.get('resta',.9),q,{}))
    F=sorted(glob.glob(src+'/*.png')); of=max(24,int(fs)); N=int(T['durata']*of)
    _mb=str(int(min(10e6,85e6*8/json.load(open(p+'/tempi.json'))['durata'])))   # GitHub rifiuta file oltre 100 MB
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(of),'-i','-','-i',p+'/audio.m4a','-c:v','libx264','-preset','slow','-crf','17','-maxrate',_mb,'-bufsize',_mb,'-pix_fmt','yuv420p','-c:a','copy','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    last=-1
    for i in range(N):
        t=i/of; tl=t if MP is None else (lambda m:t-m[0]+m[1])([m for m in MP if m[0]<=t+1e-6][-1]); j=min(len(F)-1,int(tl*fs+1e-6))
        if j!=last: b=cv2.cvtColor(cv2.imread(F[j]),cv2.COLOR_BGR2RGB); b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC) if b.shape[1]!=W else b; b=cv2.addWeighted(b,1.35,cv2.GaussianBlur(b,(0,0),1.1),-.35,0); last=j
        fr=b.copy()
        for a,e,im in K:
            if a<=t<e: k=min(1,(t-a)/.22); k=1-(1-k)**3; sopra(fr,im,250+(1-k)*22,min(k,(e-t)/.18,1))
        for a,b_,e,q,ca in CO:
            if a<=t<e:
                u=min(1,(t-a)/(b_-a)); u=u*u*(3-2*u) if q.get('morbido') else u; v=q['da']+(q['a']-q['da'])*u; s=q['fmt'].format(round(v/q.get('passo',1))*q.get('passo',1))
                if s not in ca: ca[s]=lastra([(s,138,(255,196,96),700)]+([(q['p'],50,(255,246,230),600)] if q.get('p') else []))[0]
                sopra(fr,ca[s],250,min(1,(t-a)/.15,(e-t)/.18))
        for a,e,im in G:
            if a-.02<=t<e: k=min(1,(t-a+.02)/.12); sopra(fr,im,1290,min(1,k*1.6),.92+.08*(1-(1-k)**3))
        ff.stdin.write(fr.tobytes())
    ff.stdin.close(); ff.wait(); print('fatto',out,N)
