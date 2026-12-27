// onda in acque basse (Rusanov) con edifici come ostacoli
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NX 320
#define NY 400
#define D 0.025f
#define G 0.49f
#define I(i,j) ((j)*NX+(i))
static float h[NX*NY],u[NX*NY],v[NX*NY],H[NX*NY],U[NX*NY],V[NX*NY];static unsigned char w[NX*NY];
static inline void fl(float hl,float ul,float tl,float hr,float ur,float tr,float*f){
 float c=fmaxf(fabsf(ul)+sqrtf(G*hl),fabsf(ur)+sqrtf(G*hr));
 f[0]=.5f*(hl*ul+hr*ur)-.5f*c*(hr-hl);
 f[1]=.5f*(hl*ul*ul+.5f*G*hl*hl+hr*ur*ur+.5f*G*hr*hr)-.5f*c*(hr*ur-hl*ul);
 f[2]=.5f*(hl*ul*tl+hr*ur*tr)-.5f*c*(hr*tr-hl*tl);}
int main(int a,char**b){ FILE*f=fopen("wall.bin","rb");fread(w,1,NX*NY,f);fclose(f);
 f=fopen("h0.bin","rb");fread(h,4,NX*NY,f);fclose(f);
 int FR=atoi(b[1]);float fps=24;FILE*o=fopen("h.bin","wb"),*q=fopen("uv.bin","wb");float t=0;
 for(int k=0;k<FR;k++){ fwrite(h,4,NX*NY,o);fwrite(u,4,NX*NY,q);fwrite(v,4,NX*NY,q);
  float T=(k+1)/fps; while(t<T){ float dt=.0035f; 
   for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){int p=I(i,j);H[p]=h[p];U[p]=h[p]*u[p];V[p]=h[p]*v[p];}
   float F[3],r=dt/D;
   for(int j=0;j<NY;j++)for(int i=0;i<NX-1;i++){int p=I(i,j),s=p+1;if(w[p]&&w[s])continue; if(h[p]+h[s]<=0)continue;
     if(w[p])fl(h[s],-u[s],v[s],h[s],u[s],v[s],F);else if(w[s])fl(h[p],u[p],v[p],h[p],-u[p],v[p],F);else fl(h[p],u[p],v[p],h[s],u[s],v[s],F);
     H[p]-=r*F[0];U[p]-=r*F[1];V[p]-=r*F[2];H[s]+=r*F[0];U[s]+=r*F[1];V[s]+=r*F[2];}
   for(int j=0;j<NY-1;j++)for(int i=0;i<NX;i++){int p=I(i,j),s=p+NX;if(w[p]&&w[s])continue; if(h[p]+h[s]<=0)continue;
     if(w[p])fl(h[s],-v[s],u[s],h[s],v[s],u[s],F);else if(w[s])fl(h[p],v[p],u[p],h[p],-v[p],u[p],F);else fl(h[p],v[p],u[p],h[s],v[s],u[s],F);
     H[p]-=r*F[0];V[p]-=r*F[1];U[p]-=r*F[2];H[s]+=r*F[0];V[s]+=r*F[1];U[s]+=r*F[2];}
   for(int p=0;p<NX*NY;p++){ if(w[p]||H[p]<1e-5f){h[p]=w[p]?0:fmaxf(H[p],0);u[p]=v[p]=0;continue;}
     float k=1.f/(1.f+dt*.0005f/(H[p]*H[p]+.0012f)); h[p]=H[p];u[p]=U[p]/H[p]*k;v[p]=V[p]/H[p]*k;}
   for(int j=326;j<NY;j++)for(int i=0;i<NX;i++)h[I(i,j)]*=.9f; // cade nel porto
   t+=dt;}
 } }
