# libreria suoni: effetti sintetizzati, musica con FluidR3 (licenza MIT), missaggio con la voce
import json,subprocess,numpy as np,soundfile as sf,mido
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; rng=np.random.default_rng(4)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo/(SR/2),min(.99,hi/(SR/2))],'band',output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f/(SR/2),output='sos'),x)
nz=lambda d:rng.standard_normal(int(d*SR)); tt=lambda d:np.arange(int(d*SR))/SR; nm=lambda x:x/(np.abs(x).max()+1e-9)
def boom(d=2.2,f=52): t=tt(d); return nm(np.sin(2*np.pi*(f*t-9*t*t*np.exp(-t)))*np.exp(-2.2*t)+.5*lp(nz(d),320)*8*np.exp(-5*t))
def onda(d): t=tt(d); x=lp(np.cumsum(nz(d))*.02,900); x=x-lp(x,28); return nm(x*(1+.35*np.sin(2*np.pi*1.7*t)))*np.minimum(1,t/.35)*np.minimum(1,(d-t)/.5)
def gemito(d,f): t=tt(d); v=np.cumsum(f*(1+.06*np.sin(2*np.pi*.9*t)+.03*np.sin(2*np.pi*3.1*t)))/SR; x=sum(np.sin(2*np.pi*v*h+h)*a for h,a in((1,1),(2.76,.6),(5.4,.35),(8.9,.16))); return nm(x*(.6+.4*lp(nz(d),14)*20))*np.sin(np.pi*np.minimum(1,t/d))**.8
def ping(f=2100,d=.35): t=tt(d); return nm(sum(np.sin(2*np.pi*f*h*t)*a*np.exp(-t*q) for h,a,q in((1,1,16),(1.52,.6,22),(2.71,.5,30)))+.8*nz(d)*np.exp(-t*160))
def goccia(f=900): d=.16; t=tt(d); return nm(np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*34))
def fruscio(d,lo=700,hi=5200): t=tt(d); return nm(bp(nz(d),lo,hi))*np.sin(np.pi*t/d)**1.3
def tonfo(): d=.4; t=tt(d); return nm(np.sin(2*np.pi*(95*t-70*t*t))*np.exp(-t*14)+.4*lp(nz(d),1400)*4*np.exp(-t*50))
def legno(f=420): d=.16; t=tt(d); return nm(np.sin(2*np.pi*f*t)*np.exp(-t*48)+.5*np.sin(2*np.pi*f*2.4*t)*np.exp(-t*70)+.35*nz(d)*np.exp(-t*220))
def cigolio(d,f=520): t=tt(d); g=(np.sin(2*np.pi*np.cumsum(26+16*np.sin(2*np.pi*1.1*t))/SR)>.55); return nm(lp(bp(nz(d)*g,f,f*4.5),6000)+.4*np.sin(2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*2.3*t)))/SR)*g)*np.sin(np.pi*t/d)**.6
def folla(d): t=tt(d); x=sum(bp(nz(d),f,f*1.35)*(1+.8*lp(nz(d),4)*60) for f in(260,420,680,1150)); return nm(x)*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.4)
class Salta(float):   # istante di una frase assente nella versione corta: i suoni legati a lei vengono saltati
    __add__=__radd__=lambda s,o:Salta(float(s)+float(o))
    __sub__=lambda s,o:Salta(float(s)-float(o))
class Traccia:
    def __init__(s,prog):
        import sys
        s.ordine=[f['id'] for f in json.load(open(prog+'/tempi.json'))['frasi']]; prog+='/corta' if 'corta' in sys.argv else ''
        s.P=prog; J=json.load(open(prog+'/tempi.json')); s.T={f['id']:f for f in J['frasi']}; s.durata=J['durata']; s.D=J['durata']+.3; s.n=int(s.D*SR); s.FX=np.zeros((s.n,2)); s.EV=[]
    def da(s,i):
        if i in s.T: return s.T[i]['da']
        k=s.ordine.index(i); return Salta(next((s.T[j]['da'] for j in s.ordine[k:] if j in s.T),s.durata))
    def put(s,x,t,g=1,pan=0):
        if isinstance(t,Salta): return
        i=int(max(0,t)*SR); x=x[:max(0,s.n-i)]; s.FX[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.4; s.FX[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.4
    def strumento(s,c,pg): s.EV.append((0,-1,c,pg,0))
    def nota(s,c,p,t,d,v):
        if isinstance(t,Salta) or d<=0: return
        s.EV+=[(t,1,c,int(p),int(v)),(t+d,0,c,int(p),0)]
    def chiudi(s,musica=.33,effetti=.62):
        m=mido.MidiFile(ticks_per_beat=480); tr=mido.MidiTrack(); m.tracks.append(tr); pt=0
        for t,k,c,p,v in sorted(s.EV,key=lambda x:(x[0],x[1])):
            q=int(round(mido.second2tick(max(0,t),480,500000))); dt=q-pt; pt=q; tr.append(mido.Message('program_change',channel=c,program=p,time=dt) if k<0 else mido.Message('note_on',channel=c,note=p,velocity=v,time=dt))
        m.save('/tmp/m.mid'); subprocess.run(['fluidsynth','-ni','-g','.7','-r',str(SR),'-F','/tmp/m.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','/tmp/m.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        n=s.n; mu,_=sf.read('/tmp/m.wav'); mu=np.vstack([mu,np.zeros((n,2))])[:n]; mu/=np.abs(mu).max()
        v,_=sf.read(s.P+'/voce.wav'); v=resample_poly(v,2,1); v=np.concatenate([v,np.zeros(n)])[:n]; v=v-lp(v,75); env=lp(np.abs(v),4); env=np.clip(env/(np.percentile(env,90)+1e-9),0,1)
        x=v[:,None]*.95+mu*musica*(1-.52*env)[:,None]+s.FX*effetti*(1-.42*env)[:,None]; x*=np.minimum(1,(s.D-np.arange(n)/SR)/.25)[:,None]
        sf.write('/tmp/mix.wav',np.tanh(x*1.05)*.95,SR); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9,alimiter=limit=.78:attack=2:release=60:level=false','-ar','48000','-c:a','aac','-b:a','192k',s.P+'/audio.m4a'],check=True)
def fischio(d,f=311): # fischio a vapore: accordo con soffio
    t=tt(d); g=1-.10*np.exp(-t*9)-.06*np.clip((t-d+.35)/.35,0,1); x=sum(np.sin(2*np.pi*np.cumsum(f*r*g*(1+.004*np.sin(2*np.pi*5.5*t+r)))/SR)*a for r,a in((1,1),(1.25,.8),(1.5,.7),(2,.35),(2.5,.2)))+.5*bp(nz(d),f*2,f*9); return nm(x)*np.minimum(1,t/.09)*np.minimum(1,(d-t)/.22)
def sbuffo(d=.24,f=420): t=tt(d); return nm(bp(nz(d),f*.4,f*4)+1.5*lp(nz(d),170))*np.minimum(1,t/.012)*np.exp(-t*13)
def corsa(d,p0,p1): # sbuffi che accelerano: p0,p1 colpi al secondo
    x=np.zeros(int((d+.3)*SR)); t=0;i=0
    while t<d: s=sbuffo(.24,380+60*(i%4))*(1 if i%4==0 else .7); k=int(t*SR); s=s[:len(x)-k]; x[k:k+len(s)]+=s; t+=1/(p0+(p1-p0)*t/d); i+=1
    return nm(x)
def schianto(d=1.6): # lamiere e legno
    t=tt(d); x=1.2*boom(d,48)+nm(bp(nz(d),180,2600))*np.exp(-t*5)*.9
    for i in range(26): k=int(rng.uniform(0,.7)**1.6*SR); q=(ping(rng.uniform(260,1500),.5) if i%2 else legno(rng.uniform(140,420)))*rng.uniform(.15,.5); q=q[:len(x)-k]; x[k:k+len(q)]+=q
    return nm(x)
def esplosione(d=3.2): t=tt(d); x=np.cumsum(nz(d))*.02; x=lp(x-lp(x,22),240); return nm(np.tanh(2.2*(1.3*boom(d,40)+nm(lp(nz(d),2400))*np.exp(-t*6)+nm(x)*np.exp(-t*1.3))))
def urla(d): t=tt(d); return nm(sum(bp(nz(d),f,f*1.2)*(1+.9*np.sin(2*np.pi*r*t+f)) for f,r in((520,3.1),(780,4.3),(1050,5.2),(1500,6.1))))*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.6)
