# simula l'onda sulla pianta del plastico: scrive in dati/ (non va nel repository, si ricrea in 2 secondi)
import numpy as np,subprocess,os,sys
Q=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,Q); from pianta import *
os.makedirs(f'{Q}/dati',exist_ok=True); os.chdir(f'{Q}/dati')
NX,NY,D=320,400,.025; X,Y=np.meshgrid(-4+(np.arange(NX)+.5)*D,-5+(np.arange(NY)+.5)*D); w=np.zeros((NY,NX),'u1')
for x0,x1,y0,y1,h,_ in buildings(): w[(X>x0-.004)&(X<x1+.004)&(Y>y0-.004)&(Y<y1+.004)]=1
h=np.where((X-TANK[0])**2+(Y-TANK[1])**2<(TANK[2]-.03)**2,.70,0).astype('f4'); w.tofile('wall.bin'); h.tofile('h0.bin')
subprocess.run('gcc -O3 -march=native -ffast-math ../onda.c -o onda -lm 2>/dev/null && ./onda 200',shell=True,check=True)
np.save('h.npy',np.fromfile('h.bin','f4').reshape(-1,NY,NX).astype('f2')); np.save('uv.npy',np.fromfile('uv.bin','f4').reshape(-1,2,NY,NX).astype('f2')); os.remove('h.bin'); os.remove('uv.bin')
