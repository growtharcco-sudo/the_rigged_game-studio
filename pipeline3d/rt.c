// Small ray tracer for The Rigged Game: rounded cards, ellipsoids, chips, extruded glyphs, soft lights, light beams, particles.
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef struct{float x,y,z;}V; typedef float F;
#define NP 40
static inline V v(F a,F b,F c){V r={a,b,c};return r;} static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,F s){return v(a.x*s,a.y*s,a.z*s);} static inline V mv(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);} static inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);} static inline V norm(V a){return mul(a,1.f/sqrtf(dot(a,a)+1e-20f));}
static inline F cl(F x,F a,F b){return x<a?a:x>b?b:x;} static inline F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
typedef struct{int w,h,n;uint8_t*m[14];int mw[14],mh[14];}Tex; static Tex TX[64]; static int NT=0; static F LIN[256];
typedef struct{int w,h;F*d;}Sdf; static Sdf SD[32];
int add_tex(const uint8_t*p,int w,int h){Tex*t=&TX[NT];for(int i=0;i<256;i++){F c=i/255.f;LIN[i]=c<=.04045f?c/12.92f:powf((c+.055f)/1.055f,2.4f);}
 t->w=w;t->h=h;t->m[0]=malloc((size_t)w*h*4);memcpy(t->m[0],p,(size_t)w*h*4);t->mw[0]=w;t->mh[0]=h;t->n=1;
 while(w>4&&h>4&&t->n<8){int W=w/2,H=h/2;uint8_t*q=malloc((size_t)W*H*4),*s=t->m[t->n-1];for(int y=0;y<H;y++)for(int x=0;x<W;x++)for(int c=0;c<4;c++)q[(y*W+x)*4+c]=(s[(2*y*w+2*x)*4+c]+s[(2*y*w+2*x+1)*4+c]+s[((2*y+1)*w+2*x)*4+c]+s[((2*y+1)*w+2*x+1)*4+c]+2)/4;w=W;h=H;t->m[t->n]=q;t->mw[t->n]=w;t->mh[t->n]=h;t->n++;}
 return NT++;}
void set_sdf(int i,const F*d,int w,int h){SD[i].w=w;SD[i].h=h;free(SD[i].d);SD[i].d=malloc(sizeof(F)*w*h);memcpy(SD[i].d,d,sizeof(F)*w*h);}
static V texf(int id,F u,F w_,F lod){Tex*t=&TX[id];int l=(int)cl(lod,0,t->n-1);int w=t->mw[l],h=t->mh[l];F x=u*w-.5f,y=w_*h-.5f;int X=(int)floorf(x),Y=(int)floorf(y);F fx=x-X,fy=y-Y;V o=v(0,0,0);
 for(int j=0;j<2;j++)for(int i=0;i<2;i++){int a=X+i,b=Y+j;a=a<0?0:a>=w?w-1:a;b=b<0?0:b>=h?h-1:b;uint8_t*p=t->m[l]+((size_t)b*w+a)*4;F k=(i?fx:1-fx)*(j?fy:1-fy);o.x+=k*LIN[p[0]];o.y+=k*LIN[p[1]];o.z+=k*LIN[p[2]];}return o;}
static F texa(int id,F u,F w_,F lod){Tex*t=&TX[id];int l=(int)cl(lod,0,t->n-1);int w=t->mw[l],h=t->mh[l];F x=u*w-.5f,y=w_*h-.5f;int X=(int)floorf(x),Y=(int)floorf(y);F fx=x-X,fy=y-Y,o=0;
 for(int j=0;j<2;j++)for(int i=0;i<2;i++){int a=X+i,b=Y+j;a=a<0?0:a>=w?w-1:a;b=b<0?0:b>=h?h-1:b;o+=(i?fx:1-fx)*(j?fy:1-fy)*t->m[l][((size_t)b*w+a)*4+3];}return o/255.f;}
static F sdff(int id,F u,F w_){Sdf*t=&SD[id];F x=cl(u,0,1)*(t->w-1.001f),y=cl(w_,0,1)*(t->h-1.001f);int X=x,Y=y;F fx=x-X,fy=y-Y;F*d=t->d+Y*t->w+X;return(d[0]*(1-fx)+d[1]*fx)*(1-fy)+(d[t->w]*(1-fx)+d[t->w+1]*fx)*fy;}
typedef struct{F t;int id;V n,lp;int face;}Hit;
typedef struct{F lo[3],hi[3];int a,n;}Node;
static const F*PR;static int N;static Node*BV=0;static int*IX=0;static int NB,cap=0;static F*BB=0;
static F FL[12]; // floor: on, r,g,b, rough, reflect, z, felt, radius fade
static void bounds(int i){const F*p=PR+i*NP;int ty=(int)p[0];F e[3];for(int k=0;k<3;k++){F a=fabsf(p[4+k*3])*p[13],b=fabsf(p[5+k*3])*p[14],c=fabsf(p[6+k*3])*p[15];e[k]=(ty==1?sqrtf(a*a+b*b+c*c):ty==2?sqrtf(a*a+b*b)+c:a+b+c)*1.0005f+1e-4f;BB[i*6+k]=p[1+k]-e[k];BB[i*6+3+k]=p[1+k]+e[k];}}
#define NBIN 16
static F area(const F*l,const F*h){F a=h[0]-l[0],b=h[1]-l[1],c=h[2]-l[2];return a<0?0:a*b+b*c+c*a;}
static int build(int a,int n,int dep){int me=NB++;Node*q=&BV[me];for(int k=0;k<3;k++){q->lo[k]=1e30f;q->hi[k]=-1e30f;}F cl_[3]={1e30f,1e30f,1e30f},ch[3]={-1e30f,-1e30f,-1e30f};
 for(int i=a;i<a+n;i++)for(int k=0;k<3;k++){F*b=BB+IX[i]*6;if(b[k]<q->lo[k])q->lo[k]=b[k];if(b[3+k]>q->hi[k])q->hi[k]=b[3+k];F c=b[k]+b[3+k];if(c<cl_[k])cl_[k]=c;if(c>ch[k])ch[k]=c;}
 if(n<=1){q->a=a;q->n=n;return me;}
 // binned surface area split
 F best=1e30f,bp=0;int ax=-1;for(int k=0;k<3;k++){F w=ch[k]-cl_[k];if(w<1e-7f)continue;F lo[NBIN][3],hi[NBIN][3];int ct[NBIN]={0};for(int b=0;b<NBIN;b++)for(int c=0;c<3;c++){lo[b][c]=1e30f;hi[b][c]=-1e30f;}
  for(int i=a;i<a+n;i++){F*b=BB+IX[i]*6;int u=(int)((b[k]+b[3+k]-cl_[k])/w*NBIN*.9999f);u=u<0?0:u>=NBIN?NBIN-1:u;ct[u]++;for(int c=0;c<3;c++){if(b[c]<lo[u][c])lo[u][c]=b[c];if(b[3+c]>hi[u][c])hi[u][c]=b[3+c];}}
  F ra[NBIN];int rc[NBIN];F l[3]={1e30f,1e30f,1e30f},h[3]={-1e30f,-1e30f,-1e30f};int c0=0;for(int b=NBIN-1;b>0;b--){for(int c=0;c<3;c++){l[c]=fminf(l[c],lo[b][c]);h[c]=fmaxf(h[c],hi[b][c]);}c0+=ct[b];ra[b]=area(l,h);rc[b]=c0;}
  for(int c=0;c<3;c++){l[c]=1e30f;h[c]=-1e30f;}c0=0;for(int b=0;b<NBIN-1;b++){for(int c=0;c<3;c++){l[c]=fminf(l[c],lo[b][c]);h[c]=fmaxf(h[c],hi[b][c]);}c0+=ct[b];if(!c0||!rc[b+1])continue;F co=area(l,h)*c0+ra[b+1]*rc[b+1];if(co<best){best=co;ax=k;bp=cl_[k]+w*(b+1)/(NBIN*.9999f);}}}
 if(n<=3&&(ax<0||best>=area(q->lo,q->hi)*(n-.8f))){q->a=a;q->n=n;return me;}
 int m=a;if(ax>=0&&dep<48){F w=ch[ax]-cl_[ax];int bb=(int)((bp-cl_[ax])/w*NBIN*.9999f+.5f);for(int i=a;i<a+n;i++){F*b=BB+IX[i]*6;int u=(int)((b[ax]+b[3+ax]-cl_[ax])/w*NBIN*.9999f);u=u<0?0:u>=NBIN?NBIN-1:u;if(u<bb){int t=IX[i];IX[i]=IX[m];IX[m]=t;m++;}}}
 if(m==a||m==a+n)m=a+n/2;q->n=0;build(a,m-a,dep+1);int R=build(m,a+n-m,dep+1);BV[me].a=R;return me;}
// eight children per node, tested together; hot part of every prim copied in leaf order
#include <immintrin.h>
#define HS 20
typedef struct{F lo[3][8],hi[3][8];int c[8],n[8];}Wn;static Wn*WV=0;static F*HP=0;static int NW,wcap=0;
static int wide(int bi){int me=NW++;int L[8],m=0;if(BV[bi].n){L[m++]=bi;}else{L[m++]=bi+1;L[m++]=BV[bi].a;while(m<8){int b=-1;F ba=-1;for(int k=0;k<m;k++)if(!BV[L[k]].n){F a=area(BV[L[k]].lo,BV[L[k]].hi);if(a>ba){ba=a;b=k;}}if(b<0)break;int q=L[b];L[b]=q+1;L[m++]=BV[q].a;}}
 for(int k=0;k<8;k++){Wn*w=&WV[me];if(k<m){for(int a=0;a<3;a++){w->lo[a][k]=BV[L[k]].lo[a];w->hi[a][k]=BV[L[k]].hi[a];}w->n[k]=BV[L[k]].n;w->c[k]=BV[L[k]].a;}else{for(int a=0;a<3;a++){w->lo[a][k]=1e30f;w->hi[a][k]=-1e30f;}w->n[k]=-1;w->c[k]=0;}}
 for(int k=0;k<m;k++)if(!BV[L[k]].n){int c=wide(L[k]);WV[me].c[k]=c;}return me;}
static void wide_all(int n){if(n+1>wcap){wcap=n+1024;free(WV);free(HP);WV=aligned_alloc(64,((sizeof(Wn)*wcap+63)/64)*64);HP=aligned_alloc(64,((sizeof(F)*HS*(size_t)wcap+63)/64)*64);}NW=0;wide(0);for(int j=0;j<n;j++){const F*q=PR+IX[j]*NP;F*h=HP+j*HS;memcpy(h,q,18*sizeof(F));h[18]=q[37];}}
void set_scene(const F*p,int n,const F*floor_){PR=p;N=n;memcpy(FL,floor_,sizeof(FL));if(n+1>cap){cap=n+1024;BV=realloc(BV,sizeof(Node)*cap*2);IX=realloc(IX,sizeof(int)*cap);BB=realloc(BB,sizeof(F)*6*cap);}for(int i=0;i<n;i++){IX[i]=i;bounds(i);}NB=0;if(n){build(0,n,0);wide_all(n);}}
static inline int isect(const F*p,int i,V o,V d,Hit*h){V c=sub(o,v(p[1],p[2],p[3]));V O=v(c.x*p[4]+c.y*p[7]+c.z*p[10],c.x*p[5]+c.y*p[8]+c.z*p[11],c.x*p[6]+c.y*p[9]+c.z*p[12]);V D=v(d.x*p[4]+d.y*p[7]+d.z*p[10],d.x*p[5]+d.y*p[8]+d.z*p[11],d.x*p[6]+d.y*p[9]+d.z*p[12]);
 F hx=p[13],hy=p[14],hz=p[15];int ty=(int)p[0];V n;F t;int face=0;
 if(ty==1){V a=v(O.x/hx,O.y/hy,O.z/hz),b=v(D.x/hx,D.y/hy,D.z/hz);F A=dot(b,b),B=dot(a,b),C=dot(a,a)-1,q=B*B-A*C;if(q<0)return 0;q=sqrtf(q);t=(-B-q)/A;if(t<1e-4f)t=(-B+q)/A;if(t<1e-4f||t>=h->t)return 0;V l=add(a,mul(b,t));n=norm(v(l.x/hx,l.y/hy,l.z/hz));h->lp=v(l.x*hx,l.y*hy,l.z*hz);}
 else if(ty==2){t=1e30f;F A=D.x*D.x+D.y*D.y,B=O.x*D.x+O.y*D.y,C=O.x*O.x+O.y*O.y-hx*hx,q=B*B-A*C;if(q<0)return 0;if(A>1e-9f){F s=(-B-sqrtf(q))/A;F z=O.z+D.z*s;if(s>1e-4f&&fabsf(z)<=hz){t=s;n=v((O.x+D.x*s)/hx,(O.y+D.y*s)/hx,0);face=2;}}
  if(fabsf(D.z)>1e-7f){F s=((D.z>0?-hz:hz)-O.z)/D.z;F x=O.x+D.x*s,y=O.y+D.y*s;if(s>1e-4f&&s<t&&x*x+y*y<=hx*hx){t=s;n=v(0,0,D.z>0?-1:1);face=D.z>0?1:0;}}if(t>=h->t)return 0;h->lp=add(O,mul(D,t));}
 else{F ix=1.f/(fabsf(D.x)<1e-9f?1e-9f:D.x),iy=1.f/(fabsf(D.y)<1e-9f?1e-9f:D.y),iz=1.f/(fabsf(D.z)<1e-9f?1e-9f:D.z);F ax=(-O.x)*ix-hx*fabsf(ix),bx=(-O.x)*ix+hx*fabsf(ix),ay=(-O.y)*iy-hy*fabsf(iy),by=(-O.y)*iy+hy*fabsf(iy),az=(-O.z)*iz-hz*fabsf(iz),bz=(-O.z)*iz+hz*fabsf(iz);
  F tn=ax>ay?ax:ay;tn=tn>az?tn:az;F tf=bx<by?bx:by;tf=tf<bz?tf:bz;if(tn>tf||tf<1e-4f||tn>=h->t)return 0;
  if(ty==3){int id=(int)p[17];F s=tn>1e-4f?tn:1e-4f;F sc=2*hy;F sp=sqrtf(D.x*D.x+D.y*D.y)+1e-6f;int k;F d0=0;for(k=0;k<28;k++){F x=O.x+D.x*s,y=O.y+D.y*s;d0=sdff(id,.5f+x/(2*hx),.5f-y/(2*hy))*sc;if(d0<.0015f*sc)break;s+=(d0+.0006f*sc)/sp;if(s>tf)return 0;}if(k==28)return 0;
   if(s>=h->t||s<=1e-4f)return 0;t=s;h->lp=add(O,mul(D,t));if(k==0&&az>=tn-1e-5f){n=v(0,0,D.z>0?-1:1);}else{F u=.5f+h->lp.x/(2*hx),w=.5f-h->lp.y/(2*hy),e=.012f;F gx=sdff(id,u+e,w)-sdff(id,u-e,w),gy=sdff(id,u,w+e)-sdff(id,u,w-e);n=norm(v(gx/hx,-gy/hy,1e-5f));face=2;}
   if(!face){F u=.5f+h->lp.x/(2*hx),w=.5f-h->lp.y/(2*hy),dd=sdff(id,u,w);F b=ss(-.022f,0,dd);if(b>0){F e=.012f;F gx=sdff(id,u+e,w)-sdff(id,u-e,w),gy=sdff(id,u,w+e)-sdff(id,u,w-e);V g=norm(v(gx/hx,-gy/hy,1e-5f));n=norm(add(mul(n,1.05f-b*.8f),mul(g,b*.8f)));}}}
  else{if(tn<1e-4f)return 0;t=tn;V l=add(O,mul(D,t));F r=p[16];F qx=fabsf(l.x)-(hx-r),qy=fabsf(l.y)-(hy-r);int zf=(az>=ax&&az>=ay);
   if(r>0&&qx>0&&qy>0&&qx*qx+qy*qy>r*r){F cx=(l.x>0?1:-1)*(hx-r),cy=(l.y>0?1:-1)*(hy-r);F ox=O.x-cx,oy=O.y-cy,A=D.x*D.x+D.y*D.y,B=ox*D.x+oy*D.y,C=ox*ox+oy*oy-r*r,q=B*B-A*C;if(q<0||A<1e-9f)return 0;t=(-B-sqrtf(q))/A;F z=O.z+D.z*t;if(t<1e-4f||fabsf(z)>hz||t>=h->t)return 0;n=v((ox+D.x*t)/r,(oy+D.y*t)/r,0);l=add(O,mul(D,t));face=2;}
   else if(zf){n=v(0,0,D.z>0?-1:1);face=D.z>0?1:0;}else{face=2;n=ax>ay?v(D.x>0?-1:1,0,0):v(0,D.y>0?-1:1,0);}h->lp=l;}}
 h->t=t;h->id=i;h->face=face;h->n=v(n.x*p[4]+n.y*p[5]+n.z*p[6],n.x*p[7]+n.y*p[8]+n.z*p[9],n.x*p[10]+n.y*p[11]+n.z*p[12]);return 1;}
static inline F boxt(const Node*q,V o,V i,F tm){F a=(q->lo[0]-o.x)*i.x,b=(q->hi[0]-o.x)*i.x,n=fminf(a,b),f=fmaxf(a,b);a=(q->lo[1]-o.y)*i.y;b=(q->hi[1]-o.y)*i.y;n=fmaxf(n,fminf(a,b));f=fminf(f,fmaxf(a,b));a=(q->lo[2]-o.z)*i.z;b=(q->hi[2]-o.z)*i.z;n=fmaxf(n,fminf(a,b));f=fminf(f,fmaxf(a,b));return(n>f||f<0||n>=tm)?1e30f:n;}
static __thread int OCC[32];
static int trace(V o,V d,Hit*h,int any){int hit=0;if(N){if(any>1){int c=OCC[any&31];if(c<N&&HP[c*HS+18]<.5f&&isect(HP+c*HS,IX[c],o,d,h))return 1;}   // the thing that blocked this light last time usually still does
 V i=v(1.f/(fabsf(d.x)<1e-9f?1e-9f:d.x),1.f/(fabsf(d.y)<1e-9f?1e-9f:d.y),1.f/(fabsf(d.z)<1e-9f?1e-9f:d.z));__m256 ox=_mm256_set1_ps(o.x),oy=_mm256_set1_ps(o.y),oz=_mm256_set1_ps(o.z),ix=_mm256_set1_ps(i.x),iy=_mm256_set1_ps(i.y),iz=_mm256_set1_ps(i.z);int sx=i.x<0,sy=i.y<0,sz=i.z<0;
 int st[256],sp=0;F sn[256];int k=0;for(;;){const Wn*q=&WV[k];const F(*A)[8]=q->lo,(*B)[8]=q->hi;
  __m256 n=_mm256_max_ps(_mm256_max_ps(_mm256_mul_ps(_mm256_sub_ps(_mm256_loadu_ps(sx?B[0]:A[0]),ox),ix),_mm256_mul_ps(_mm256_sub_ps(_mm256_loadu_ps(sy?B[1]:A[1]),oy),iy)),_mm256_max_ps(_mm256_mul_ps(_mm256_sub_ps(_mm256_loadu_ps(sz?B[2]:A[2]),oz),iz),_mm256_setzero_ps()));
  __m256 f=_mm256_min_ps(_mm256_min_ps(_mm256_mul_ps(_mm256_sub_ps(_mm256_loadu_ps(sx?A[0]:B[0]),ox),ix),_mm256_mul_ps(_mm256_sub_ps(_mm256_loadu_ps(sy?A[1]:B[1]),oy),iy)),_mm256_min_ps(_mm256_mul_ps(_mm256_sub_ps(_mm256_loadu_ps(sz?A[2]:B[2]),oz),iz),_mm256_set1_ps(h->t)));
  int m=_mm256_movemask_ps(_mm256_cmp_ps(n,f,_CMP_LE_OQ));
  if(m){F tn[8];_mm256_storeu_ps(tn,n);int id[8],c=0;while(m){int b=__builtin_ctz(m);m&=m-1;int z=c++;if(!any)while(z>0&&tn[id[z-1]]>tn[b]){id[z]=id[z-1];z--;}id[z]=b;}   // nearest first
   for(int e=c-1;e>=0;e--){int b=id[e];if(!q->n[b]){st[sp]=q->c[b];sn[sp++]=tn[b];}}
   for(int e=0;e<c;e++){int b=id[e];if(q->n[b]>0&&tn[b]<h->t)for(int j=q->c[b];j<q->c[b]+q->n[b];j++){const F*p=HP+j*HS;if(any&&p[18]>.5f)continue;if(isect(p,IX[j],o,d,h)){hit=1;if(any){if(any>1)OCC[any&31]=j;return 1;}}}}}
  while(sp>0&&sn[sp-1]>=h->t)sp--;if(!sp)break;k=st[--sp];}}
 if(FL[0]>0&&d.z<-1e-6f&&o.z>FL[6]){F t=(FL[6]-o.z)/d.z;if(t<h->t&&t>1e-4f){h->t=t;h->id=-2;h->n=v(0,0,1);h->lp=add(o,mul(d,t));h->face=0;hit=1;}}return hit;}
static const F*LT;static int NL;static F EN[32];
static V envc(V d,int spec){F k=EN[31]>0?1-expf(-fmaxf(d.z,0)*EN[31]):.5f+.5f*d.z;V c=add(mul(v(EN[0],EN[1],EN[2]),k),mul(v(EN[3],EN[4],EN[5]),1-k));if(spec)for(int i=0;i<3;i++){F*e=EN+6+i*8;if(e[7]<=0)continue;F c0=d.x*e[0]+d.y*e[1]+d.z*e[2];c=add(c,mul(v(e[4],e[5],e[6]),ss(e[3]-e[7],e[3]+e[7],c0)));}return c;}
static inline F hsh(uint32_t x){x^=x>>16;x*=0x7feb352dU;x^=x>>15;x*=0x846ca68bU;x^=x>>16;return(x>>8)*(1.f/16777216.f);}
static F spot(const F*l,V p){if(l[10]<-1)return 1;V d=norm(sub(p,v(l[0],l[1],l[2])));return ss(l[10],l[11],dot(d,v(l[7],l[8],l[9])));}
typedef struct{V alb,irr,sp;}Sh;
static F vnoise(F x,F y){int X=floorf(x),Y=floorf(y);F fx=x-X,fy=y-Y;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);
#define H(a,b) hsh((uint32_t)(a)*73856093u^(uint32_t)(b)*19349663u)
 return(H(X,Y)*(1-fx)+H(X+1,Y)*fx)*(1-fy)+(H(X,Y+1)*(1-fx)+H(X+1,Y+1)*fx)*fy;}
static F n3(F x,F y,F z){int X=floorf(x),Y=floorf(y),Z=floorf(z);F a=x-X,b=y-Y,c=z-Z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);F s=0;for(int k=0;k<8;k++){int i=k&1,j=(k>>1)&1,l=k>>2;s+=hsh((uint32_t)(X+i)*73856093u^(uint32_t)(Y+j)*19349663u^(uint32_t)(Z+l)*83492791u)*(i?a:1-a)*(j?b:1-b)*(l?c:1-c);}return s;}
static F fbm(F x,F y,F z,int o){F s=0,a=.5f;for(int i=0;i<o;i++){s+=a*n3(x,y,z);x=x*2.03f+7.1f;y=y*2.03f+3.7f;z=z*2.03f+1.3f;a*=.5f;}return s;}
static F caus(V P,F T){F x=P.x*1.5f+P.z*.45f,y=P.y*1.5f-P.z*.3f,i0=x,i1=y,c=1;T=T*.55f+23;for(int n=0;n<4;n++){F t=T*(1-3.5f/(n+1));F a=x+cosf(t-i0)+sinf(t+i1),b=y+sinf(t-i1)+cosf(t+i0);i0=a;i1=b;F u=x/(sinf(i0+t)/.035f+1e-4f),w=y/(cosf(i1+t)/.035f+1e-4f);(void)u;(void)w;c+=.5f/(.25f+fabsf(sinf(i0+t))*3+fabsf(cosf(i1+t))*3);}c=cl((c-1.45f)*.9f,0,3);return c*c;}
static Sh shade(V o,V d,Hit*h,F cone,F u1,F u2,int depth){Sh s;s.sp=v(0,0,0);V P=add(o,mul(d,h->t)),n=h->n;if(dot(n,d)>0)n=mul(n,-1);F rough,metal=0,coat=0,em=0,refl=0;V c;
 if(h->id==-2){c=v(FL[1],FL[2],FL[3]);rough=FL[4];refl=FL[5];if(FL[7]>0&&h->t<11&&fabsf(P.x)<200&&fabsf(P.y)<200){F fade=cl(1-h->t*.09f,0,1);F q=vnoise(P.x*95,P.y*95)*.6f+vnoise(P.x*37+9,P.y*41)*.4f;c=mul(c,1+FL[7]*(q-.5f)*fade);n=norm(add(n,v((vnoise(P.x*70,P.y*70)-.5f)*.35f*fade*FL[7],(vnoise(P.x*70+50,P.y*70)-.5f)*.35f*fade*FL[7],0)));}if(FL[8]>0)c=mul(c,1-ss(FL[8]*.6f,FL[8],sqrtf(P.x*P.x+P.y*P.y)));}
 else{const F*p=PR+h->id*NP;c=v(p[27],p[28],p[29]);rough=p[30];metal=p[31];em=p[32];coat=p[33];int ty=(int)p[0];
  if(ty==0&&p[38]>0){int tx=(int)p[17];if(tx>=0&&h->face!=2)c=mv(c,texf(tx,.5f+(h->face==1?-1:1)*h->lp.x/(2*p[13]),.5f-h->lp.y/(2*p[14]),0));s.alb=v(0,0,0);s.irr=v(0,0,0);s.sp=mul(c,em);return s;}
  V ax=v(p[4],p[7],p[10]),ay=v(p[5],p[8],p[11]),az=v(p[6],p[9],p[12]);
  if(ty==1&&p[38]>0){V q=v(h->lp.x/p[13],h->lp.y/p[14],h->lp.z/p[15]);F T=p[36];F w=fbm(q.x*3+T*.15f,q.y*3,q.z*3-T*.1f,4);F k=fbm(q.x*7+w*3.2f,q.y*7+T*.22f,q.z*7+w*2.6f,5);F g=1-fabsf(2*k-1);k=.45f*k+.55f*g*g;F sp=ss(.30f,.44f,fbm(q.x*2.2f+5,q.y*2.2f,q.z*2.2f+T*.03f,3));F li=cl(-dot(n,d),0,1);k=ss(.12f,.85f,k)*(.45f+.55f*sp);c=v(.55f+1.9f*k,.09f+1.15f*k*k,.01f+.55f*k*k*k);c=mul(c,.55f+.75f*sqrtf(li));c=add(c,mul(v(1.6f,.5f,.08f),powf(1-li,3)*.8f));s.alb=v(0,0,0);s.irr=v(0,0,0);s.sp=mul(c,em);return s;}
  if(ty==1&&p[17]>=0){V q=norm(v(h->lp.x/p[13],h->lp.y/p[14],h->lp.z/p[15]));int tx=(int)p[17];F a=atan2f(q.y,q.x)/6.2831853f+.5f,b=acosf(cl(q.z,-1,1))/3.14159265f;F fp=cone*h->t/(fabsf(dot(n,d))*.7f+.3f)*TX[tx].w/(6.283f*p[13]);F l=fp>1?log2f(fp):0;c=mv(c,texf(tx,a,b,l));if(p[39]>0){F e=exp2f(l)*1.2f/TX[tx].w;F gu=texa(tx,a+e,b,l)-texa(tx,a-e,b,l),gv=texa(tx,a,b+2*e,l)-texa(tx,a,b-2*e,l);V tu=norm(v(-q.y,q.x,1e-6f)),tv=cross(tu,q);tv=mul(tv,1);V g=add(mul(tu,-gu),mul(tv,-gv));g=mul(g,p[39]*.004f/e);n=norm(add(n,add(add(mul(ax,g.x),mul(ay,g.y)),mul(az,g.z))));}}
  if(ty==2&&p[39]>0){F fp=cone*h->t;if(h->face==2){F vv=h->lp.z/p[15],w=fabsf(vv),an=atan2f(h->lp.y,h->lp.x)*110;F k=cl(1.2f-fp*110/p[13]*.5f,0,1);V tg=norm(add(mul(ax,-h->lp.y),mul(ay,h->lp.x)));n=norm(add(add(n,mul(tg,sinf(an)*.55f*k*(w<.72f?1:0))),mul(az,(vv>0?1:-1)*ss(.62f,1,w)*1.1f)));c=mul(c,(1-.75f*ss(.80f,1,w))*(1-.35f*k*(.5f-.5f*cosf(an))*(w<.72f)));}
   else{int bk=h->face==1,tx=(int)(bk?p[22]:p[17]);if(tx>=0){F a=.5f+h->lp.x/(2*p[13]),b=.5f-h->lp.y/(2*p[14]);if(bk)a=1-a;F f2=fp/(fabsf(dot(n,d))*.6f+.4f)*TX[tx].w/(2*p[13]);F l=f2>1?log2f(f2):0,e=exp2f(l)*.9f/TX[tx].w;F gu=(texa(tx,a+e,b,l)-texa(tx,a-e,b,l))*(bk?-1:1),gv=texa(tx,a,b+e,l)-texa(tx,a,b-e,l);F m=p[39]*.012f/e;n=norm(add(n,add(mul(ax,-gu*m),mul(ay,gv*m))));if(dot(n,d)>0)n=norm(sub(n,mul(d,1.05f*dot(n,d))));}}}
  if(ty==0||ty==2){int bk=h->face==1;int tx=(int)(bk?p[22]:p[17]);if(h->face==2){if(p[34]>=0)c=v(p[34],p[35],p[36]);if(ty==2&&p[38]>0){F a=atan2f(h->lp.y,h->lp.x)*p[38]/6.2831853f;a-=floorf(a);if(a<.36f)c=v(.86f,.8f,.68f);}coat=0;}else if(tx>=0){const F*q=p+(bk?23:18);F a=.5f+h->lp.x/(2*p[13]),b=.5f-h->lp.y/(2*p[14]);if(bk)a=1-a;F tw=TX[tx].w*fabsf(q[2]-q[0])/(2*p[13]);F fp=cone*h->t/(fabsf(dot(n,d))*.6f+.4f)*tw;V k=texf(tx,q[0]+a*(q[2]-q[0]),q[1]+b*(q[3]-q[1]),fp>1?log2f(fp)+.15f:0);c=mv(c,k);}}}
 V irr=v(0,0,0),sp=v(0,0,0);F ndv=cl(-dot(n,d),.02f,1);F a2=rough*rough;a2*=a2;V F0=metal>0?c:v(.04f,.04f,.04f);
 for(int i=0;i<NL;i++){const F*l=LT+i*14;V lp=v(l[0],l[1],l[2]);V L=sub(lp,P);F dl=sqrtf(dot(L,L));V t=norm(cross(fabsf(L.z)<.9f*dl?v(0,0,1):v(1,0,0),L)),b=mul(cross(L,t),1/dl);F r=l[3]*sqrtf(hsh((uint32_t)(u1*16777216.f)+i*7919)),ph=6.2831853f*hsh((uint32_t)(u2*16777216.f)+i*104729+3);V tp=add(lp,add(mul(t,r*cosf(ph)),mul(b,r*sinf(ph))));V q=sub(tp,P);F dd=dot(q,q),dq=sqrtf(dd);q=mul(q,1/dq);F nl=dot(n,q);if(nl<=0)continue;F g=spot(l,P);if(g<=0)continue;if((l[4]+l[5]+l[6])*g*nl/dd<(depth?.05f:.012f))continue;Hit z;z.t=dq-1e-3f;if(l[13]>=0&&trace(add(P,mul(n,2e-3f)),q,&z,32+(i&31)))continue;V I=mul(v(l[4],l[5],l[6]),g*nl/dd);if(FL[9]>0)I=mul(I,1-.45f*FL[9]+FL[9]*caus(P,FL[10]));irr=add(irr,I);
  V hh=norm(sub(q,d));F nh=cl(dot(n,hh),0,1);F ae=rough*rough+l[3]/(3*dl);F A=ae*ae;F k=nh*nh*(A-1)+1;F D=rough<.9f?a2/(k*k)*(A>0?A/(A+1e-6f):0)*.32f:0;D*=.25f/(ndv*.9f+.1f);F fr=powf(1-cl(-dot(hh,d),0,1),5);V Fr=add(F0,mul(sub(v(1,1,1),F0),fr));if(D>30)D=30;sp=add(sp,mv(mul(I,D*3.14159f*(metal>0?1:coat+.15f)),Fr));}
 // ambient with occlusion and a little bounce
 {F r=sqrtf(u1),ph=6.2831853f*u2;V t=norm(cross(fabsf(n.z)<.9f?v(0,0,1):v(1,0,0),n)),b=cross(n,t);V q=norm(add(add(mul(t,r*cosf(ph)),mul(b,r*sinf(ph))),mul(n,sqrtf(1-u1))));if(depth==0){Hit z;z.t=6;if(!trace(add(P,mul(n,2e-3f)),q,&z,0))irr=add(irr,envc(q,0));else{V k=z.id==-2?v(FL[1],FL[2],FL[3]):v(.35f,.27f,.2f);irr=add(irr,mv(k,mul(irr,.35f)));}}else irr=add(irr,mul(envc(n,0),.6f));}
 F fr=powf(1-ndv,5);F ks=metal>0?1:refl>0?refl:coat>0?1:0;if(ks>0&&depth<2){V r=sub(d,mul(n,2*dot(n,d)));F j=rough*rough*(metal>0?.45f:.9f);r=norm(add(r,v((u1-.5f)*j,(u2-.5f)*j,(hsh((uint32_t)(u1*9e6f)+17)-.5f)*j)));if(dot(r,n)<0)r=sub(r,mul(n,2*dot(r,n)));V L;
  if(metal>0||refl>0||(coat>0&&depth==0&&fr>.02f)){Hit z;z.t=1e30f;if(trace(add(P,mul(n,2e-3f)),r,&z,0)){Sh k=shade(add(P,mul(n,2e-3f)),r,&z,cone*4,u2,u1,depth+1);L=add(mv(k.alb,k.irr),k.sp);if(refl>0)L=mul(L,1/(1+z.t*.12f));}else L=envc(r,1);}else L=mul(envc(r,1),.6f);
  V Fr=add(F0,mul(sub(v(1,1,1),F0),fr));if(refl>0&&metal<=0)Fr=v(refl*(.35f+.65f*fr)+.04f,refl*(.35f+.65f*fr)+.04f,refl*(.35f+.65f*fr)+.04f);sp=add(sp,mv(L,Fr));}
 s.alb=metal>0?v(0,0,0):mul(c,.3183f);if(em>0){sp=add(sp,mul(c,em));}s.irr=irr;s.sp=sp;return s;}
static int W,Hh;static F*A_,*C_,*S_,*Z_,*N_;static int cnt;static F CZ;
void begin(int w,int h){if(w!=W||h!=Hh){W=w;Hh=h;size_t n=(size_t)w*h;A_=realloc(A_,n*12);C_=realloc(C_,n*12);S_=realloc(S_,n*12);Z_=realloc(Z_,n*4);N_=realloc(N_,n*12);}size_t n=(size_t)w*h;memset(A_,0,n*12);memset(C_,0,n*12);memset(S_,0,n*12);memset(N_,0,n*12);for(size_t i=0;i<n;i++)Z_[i]=1e9f;cnt=0;}
// cam: pos right up fwd tan(half vertical fov)
void sample(const F*cam,const F*lights,int nl,const F*env,int seed,F jx,F jy){LT=lights;NL=nl;memcpy(EN,env,sizeof(EN));V o=v(cam[0],cam[1],cam[2]),R=v(cam[3],cam[4],cam[5]),U=v(cam[6],cam[7],cam[8]),D=v(cam[9],cam[10],cam[11]);F th=cam[12],px=2*th/Hh;cnt++;
#pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){size_t i=(size_t)y*W+x;V d=norm(add(D,add(mul(R,(x+jx-W*.5f)*px),mul(U,(Hh*.5f-y-jy)*px))));Hit h;h.t=1e8f;if(!trace(o,d,&h,0)){V e=envc(d,0);S_[i*3]+=e.x*EN[30];S_[i*3+1]+=e.y*EN[30];S_[i*3+2]+=e.z*EN[30];continue;}
  F g=52.9829189f*fmodf(.06711056f*x+.00583715f*y,1.f);F u1=g-floorf(g)+seed*.61803399f,u2=hsh(x*1973u+y*9277u+7u)+seed*.7548777f;u1-=floorf(u1);u2-=floorf(u2);u1=cl(u1,.001f,.999f);
  Sh s=shade(o,d,&h,px,u1,u2,0);V c=mv(s.alb,s.irr);A_[i*3]+=s.alb.x;A_[i*3+1]+=s.alb.y;A_[i*3+2]+=s.alb.z;C_[i*3]+=c.x;C_[i*3+1]+=c.y;C_[i*3+2]+=c.z;S_[i*3]+=fminf(s.sp.x,40);S_[i*3+1]+=fminf(s.sp.y,40);S_[i*3+2]+=fminf(s.sp.z,40);N_[i*3]+=h.n.x;N_[i*3+1]+=h.n.y;N_[i*3+2]+=h.n.z;F z=h.t*dot(d,D);if(z<Z_[i])Z_[i]=z;}}
// light beams at quarter size
void beams(const F*cam,F*out,int w,int h,F dens,F tmax,int steps,int seed){V o=v(cam[0],cam[1],cam[2]),R=v(cam[3],cam[4],cam[5]),U=v(cam[6],cam[7],cam[8]),D=v(cam[9],cam[10],cam[11]);F px=2*cam[12]/h;int q=W/w;
#pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){V d=norm(add(D,add(mul(R,(x+.5f-w*.5f)*px),mul(U,(h*.5f-y-.5f)*px))));F z=Z_[(size_t)(y*q+q/2)*W+x*q+q/2]/dot(d,D);if(z>tmax)z=tmax;F g=52.9829189f*fmodf(.06711056f*x+.00583715f*y,1.f);g=g-floorf(g)+seed*.618f;g-=floorf(g);V s=v(0,0,0);for(int k=0;k<steps;k++){F t=z*(k+g)/steps;V p=add(o,mul(d,t));for(int i=0;i<NL;i++){const F*l=LT+i*14;if(l[12]<=0)continue;F c=spot(l,p);if(c<=0)continue;V L=sub(v(l[0],l[1],l[2]),p);F dd=dot(L,L),dl=sqrtf(dd);Hit z2;z2.t=dl;if(trace(p,mul(L,1/dl),&z2,1))continue;s=add(s,mul(v(l[4],l[5],l[6]),c*l[12]/(dd+.5f)));}}s=mul(s,dens*z/steps);out[(y*w+x)*3]=s.x;out[(y*w+x)*3+1]=s.y;out[(y*w+x)*3+2]=s.z;}}
static void atrous(F*src,F*dst,int ch,int st,F sn){
#pragma omp parallel for schedule(static)
 for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){size_t i=(size_t)y*W+x;F z=Z_[i];if(z>1e8f){for(int c=0;c<ch;c++)dst[i*ch+c]=src[i*ch+c];continue;}F s[3]={0,0,0},w=0;for(int b=-1;b<=1;b++)for(int a=-1;a<=1;a++){int X=x+a*st,Y=y+b*st;if(X<0||Y<0||X>=W||Y>=Hh)continue;size_t j=(size_t)Y*W+X;F dn=N_[i*3]*N_[j*3]+N_[i*3+1]*N_[j*3+1]+N_[i*3+2]*N_[j*3+2];F dz=fabsf(Z_[j]-z)/(z*.004f*st+1e-4f);F k=(a?1:2)*(b?1:2);if(a|b){dn=cl(dn,0,1);dn*=dn;dn*=dn;dn*=dn;dn*=dn;k*=dn/(1+dz*dz);}for(int c=0;c<ch;c++)s[c]+=k*src[j*ch+c];w+=k;}for(int c=0;c<ch;c++)dst[i*ch+c]=s[c]/w;}}
// resolve to linear HDR; particles: x y z size r g b, additive
void resolve(F*out,F*depth,int passes){size_t n=(size_t)W*Hh;F k=1.f/cnt;F*Rr=malloc(n*12),*T=malloc(n*12);
#pragma omp parallel for
 for(size_t i=0;i<n;i++){for(int c=0;c<3;c++){F a=A_[i*3+c]*k;Rr[i*3+c]=C_[i*3+c]*k/(a+1e-5f);}F l=sqrtf(N_[i*3]*N_[i*3]+N_[i*3+1]*N_[i*3+1]+N_[i*3+2]*N_[i*3+2])+1e-9f;for(int c=0;c<3;c++)N_[i*3+c]/=l;}
 for(int p=0;p<passes;p++){atrous(Rr,T,3,1<<p,0);F*q=Rr;Rr=T;T=q;}
 for(int p=0;p<2;p++){atrous(S_,T,3,1<<p,0);F*q=S_;S_=T;T=q;}
#pragma omp parallel for
 for(size_t i=0;i<n;i++){for(int c=0;c<3;c++)out[i*3+c]=(A_[i*3+c]*k+1e-5f)*Rr[i*3+c]+S_[i*3+c]*k;depth[i]=Z_[i];}free(Rr);free(T);}
void splat(F*img,const F*depth,const F*cam,const F*p,int n,F minr){V o=v(cam[0],cam[1],cam[2]),R=v(cam[3],cam[4],cam[5]),U=v(cam[6],cam[7],cam[8]),D=v(cam[9],cam[10],cam[11]);F f=Hh/(2*cam[12]);
#pragma omp parallel num_threads(2)
 {int T=omp_get_thread_num(),K=omp_get_num_threads();int ya=Hh*T/K,yb=Hh*(T+1)/K;for(int i=0;i<n;i++){const F*q=p+i*7;V d=sub(v(q[0],q[1],q[2]),o);F z=dot(d,D);if(z<.05f)continue;F x=W*.5f+dot(d,R)*f/z,y=Hh*.5f-dot(d,U)*f/z,r=q[3]*f/z,g=1;if(r<minr){g=r*r/(minr*minr);r=minr;}if(r>60)r=60;if(x<-r||y<ya-r||x>W+r||y>yb+r)continue;int x0=(int)ceilf(x-r-.5f),x1=(int)floorf(x+r-.5f),y0=(int)ceilf(y-r-.5f),y1=(int)floorf(y+r-.5f);if(x0<0)x0=0;if(y0<ya)y0=ya;if(x1>=W)x1=W-1;if(y1>=yb)y1=yb-1;for(int Y=y0;Y<=y1;Y++)for(int X=x0;X<=x1;X++){F a=X+.5f-x,b=Y+.5f-y,e=1-(a*a+b*b)/(r*r);if(e<=0)continue;size_t j=(size_t)Y*W+X;if(depth[j]<z)continue;e*=e*g;img[j*3]+=e*q[4];img[j*3+1]+=e*q[5];img[j*3+2]+=e*q[6];}}}}
void dof(const F*in,const F*z,F*out,F focus,F amt,F maxr){static const int M=40;F ox[40],oy[40],rr[40];for(int k=0;k<M;k++){rr[k]=sqrtf((k+.5f)/M);F a=k*2.399963f;ox[k]=cosf(a)*rr[k];oy[k]=sinf(a)*rr[k];}F*co=malloc((size_t)W*Hh*4);
#pragma omp parallel for
 for(size_t i=0;i<(size_t)W*Hh;i++){F d=z[i]>1e8f?1e5f:z[i];co[i]=cl(amt*fabsf(1/focus-1/d),0,maxr);}
#pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){size_t i=(size_t)y*W+x;F m=co[i];for(int k=0;k<8;k++){int X=x+ox[39-k*2]*maxr,Y=y+oy[39-k*2]*maxr;if(X<0||Y<0||X>=W||Y>=Hh)continue;size_t j=(size_t)Y*W+X;if(co[j]>m&&z[j]<z[i])m=co[j];}if(m<.6f){out[i*3]=in[i*3];out[i*3+1]=in[i*3+1];out[i*3+2]=in[i*3+2];continue;}F s[3]={in[i*3],in[i*3+1],in[i*3+2]},w=1;for(int k=0;k<M;k++){int X=x+ox[k]*m+.5f,Y=y+oy[k]*m+.5f;if(X<0||Y<0||X>=W||Y>=Hh)continue;size_t j=(size_t)Y*W+X;F r=rr[k]*m,c=co[j];if(z[j]>z[i]+.02f*z[i]&&c>co[i])c=co[i];F q=cl(c-r+1,0,1);s[0]+=q*in[j*3];s[1]+=q*in[j*3+1];s[2]+=q*in[j*3+2];w+=q;}out[i*3]=s[0]/w;out[i*3+1]=s[1]/w;out[i*3+2]=s[2]/w;}free(co);}
void tonemap(const F*in,const F*bloom,F bk,F ex,F vig,uint8_t*out){static uint8_t G[4097];for(int i=0;i<=4096;i++){F c=i/4096.f;G[i]=255.f*(c<=.0031308f?12.92f*c:1.055f*powf(c,1/2.4f)-.055f)+.5f;}
#pragma omp parallel for
 for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){size_t i=(size_t)y*W+x;F a=(x+.5f)/W-.5f,b=(y+.5f)/Hh-.5f;F k=ex*(1-vig*ss(.12f,.62f,a*a*1.1f+b*b*1.1f+.05f));F c[3];for(int q=0;q<3;q++)c[q]=(in[i*3+q]+bk*bloom[i*3+q])*k;F l=.2f*c[0]+.7f*c[1]+.1f*c[2];for(int q=0;q<3;q++){F t=c[q]*.97f+l*.03f;t=(t*(2.51f*t+.03f))/(t*(2.43f*t+.59f)+.14f);t=cl(t,0,1);F dn=(hsh(x*3u+y*5113u+q)-.5f)/900.f;out[i*4+2-q]=G[(int)(cl(t+dn*sqrtf(t),0,1)*4096)];}out[i*4+3]=255;}}

// ---- a rolling mushroom cloud, marched as real smoke. q: x,y,z of the base, height, age, light dir(3), light rgb(3), ambient rgb(3), fire, seed, density, fire rgb(3), dust skirt
static F smn(F a,F b,F k){F h=cl(.5f+.5f*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h);}
static F mush(V p,const F*q,int oct,F*core){F A=q[4],g=1-expf(-A*1.5f),gz=1-expf(-A*1.15f);F hc=.10f+.66f*gz,R=.05f+.175f*g+.02f*A,r=.055f+.105f*g;F rho=sqrtf(p.x*p.x+p.y*p.y),an=atan2f(p.y,p.x);
 F dx=rho-R,dz=(p.z-hc)*1.12f;F d1=sqrtf(dx*dx+dz*dz)-r;F e=sqrtf(rho*rho/((R+r*.72f)*(R+r*.72f))+(p.z-hc-.035f)*(p.z-hc-.035f)/((r*1.12f)*(r*1.12f)));F d2=(e-1)*r;F d=smn(d1,d2,.05f);
 F u=cl(p.z/hc,0,1);F sr=.030f+.018f*g+.075f*powf(u,5)*g+.075f*expf(-p.z*17)*g;F d3=fmaxf(rho-sr,fmaxf(p.z-hc,-p.z));d=smn(d,d3,.045f);
 F sR=.10f+.24f*g*q[20],dq=rho-sR,zq=(p.z-.028f)*1.5f;F d4=fmaxf(sqrtf(dq*dq*.45f+zq*zq)-.045f*q[20],-1);d=smn(d,d4,.05f);
 *core=sqrtf(dx*dx*.8f+(dz+.03f)*(dz+.03f))/r;if(d>.085f)return-1;
 F blend=ss(.50f,.78f,u);F f=0,W2=0;V sd=v(q[15],q[15]*1.7f,q[15]*.6f);   // smoke rolls: two copies of the noise turn a little around the ring and fade over each other
 for(int j=0;j<3;j++){F w;V k;if(j<2){F ph=A*.62f/(1+A*.12f)+j*.5f;F fl=floorf(ph);ph-=fl;w=blend*(1-fabsf(2*ph-1));F ro=(ph-.5f)*1.5f*ss(0,.75f*R,rho),c=cosf(ro),s=sinf(ro);F qx=dx*c-dz*s,qz=dx*s+dz*c,rr=fmaxf(R+qx,0);k=v(rr*cosf(an)+fl*.37f+j*1.9f,rr*sinf(an)+j*.7f,qz*1.1f-fl*.23f);}else{w=1-blend;k=v(p.x*1.6f,p.y*1.6f,p.z*1.1f-A*.30f);}
  if(w<.01f)continue;k=add(mul(k,9.5f),sd);F g2=0,a=.56f;for(int i=0;i<oct;i++){F n=n3(k.x,k.y,k.z);n=fabsf(2*n-1);g2+=a*n;a*=.52f;k=v(k.x*2.07f+3.1f,k.y*2.07f+1.7f,k.z*2.07f+5.3f);}f+=w*(g2-.30f);W2+=w*w;}
 f/=sqrtf(W2+1e-6f);
 return(.125f*f-d)*q[16];}
void cloud(const F*cam,F*out,int w,int h,const F*q,int steps){V o=v(cam[0],cam[1],cam[2]),R=v(cam[3],cam[4],cam[5]),U=v(cam[6],cam[7],cam[8]),D=v(cam[9],cam[10],cam[11]);F px=2*cam[12]/h,HH=q[3];V B=v(q[0],q[1],q[2]),Ld=norm(v(q[5],q[6],q[7]));o=mul(sub(o,B),1/HH);
#pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){F*O=out+((size_t)y*w+x)*4;O[0]=O[1]=O[2]=0;O[3]=1;V d=norm(add(D,add(mul(R,(x+.5f-w*.5f)*px),mul(U,(h*.5f-y-.5f)*px))));F bx=.56f;F lo[3]={-bx,-bx,-.002f},hi[3]={bx,bx,1.12f},oo[3]={o.x,o.y,o.z},dd[3]={d.x,d.y,d.z},t0=0,t1=1e30f;for(int k=0;k<3;k++){F i=1/(fabsf(dd[k])<1e-8f?1e-8f:dd[k]);F a=(lo[k]-oo[k])*i,b=(hi[k]-oo[k])*i;t0=fmaxf(t0,fminf(a,b));t1=fminf(t1,fmaxf(a,b));}if(t0>=t1)continue;
  F g=52.9829189f*fmodf(.06711056f*x+.00583715f*y,1.f);g-=floorf(g);F st=(t1-t0)/steps,T=1;V c=v(0,0,0);F ph=.75f+.9f*powf(cl(dot(d,Ld),0,1),6);
  for(int i=0;i<steps&&T>.01f;i++){V p=add(o,mul(d,t0+(i+g)*st));F co;F de=mush(p,q,5,&co);if(de<=0)continue;de=fminf(de,1.f)*60;F sh=0,e=.012f;for(int k=0;k<6;k++){F c2;F m=mush(add(p,mul(Ld,e)),q,2,&c2);if(m>0)sh+=fminf(m,1.f)*60*e*.8f;e*=1.65f;}
   F li=expf(-sh*.55f)*.8f+expf(-sh*.12f)*.2f;F up=.55f+.45f*cl(p.z*1.2f,0,1);F fr=q[14]*expf(-co*co*2.1f)*(1.3f-fminf(de/60,1));fr+=q[14]*.35f*expf(-(p.x*p.x+p.y*p.y)*420)*expf(-p.z*1.2f);V s=v(q[8]*li*ph+q[11]*up+q[17]*fr,q[9]*li*ph+q[12]*up+q[18]*fr*(.35f+.65f*fminf(fr,1)),q[10]*li*ph+q[13]*up+q[19]*fr*fminf(fr*.6f,1));F a=1-expf(-de*st);c=add(c,mul(s,a*T));T*=1-a;}
  O[0]=c.x;O[1]=c.y;O[2]=c.z;O[3]=T;}}

#define PI_ 3.14159265f
// ---- a black hole: every ray is bent by gravity, step by step. A glowing disc and a roulette wheel lie flat around it, stars behind.
// q: centre(3), horizon radius, wheel axis(3), glow disc r0,r1, spin time, glow disc strength, wheel r0,r1, wheel angle, wheel texture, wheel light, ball r, ball angle, sky strength, sky turn, green pulse, doppler, glow rgb(3), seed
static V skyc(V d,F px,const F*q){F S=q[18];V c=v(0,0,0);F ca=cosf(q[19]),sa=sinf(q[19]);d=v(d.x*ca-d.y*sa,d.x*sa+d.y*ca,d.z);F sd=q[25];
 F n=fbm(d.x*2.1f+sd,d.y*2.1f+3,d.z*2.1f,5),m=fbm(d.x*3.3f+9,d.y*3.3f+sd,d.z*3.3f+4,5);F band=expf(-powf((d.z*.8f+d.x*.45f+.10f+.35f*(n-.5f))/.30f,2));F a=ss(.38f,.78f,n),b=ss(.42f,.80f,m);
 c=add(mul(v(.040f,.011f,.062f),a*(.30f+band)),mul(v(.006f,.030f,.062f),b*(.4f+.8f*band)));c=add(c,mul(v(.10f,.045f,.018f),band*a*b*1.6f));c=add(c,v(.0025f,.0025f,.006f));
 for(int L=0;L<3;L++){F K=(F[]){34,70,130}[L];V p=mul(d,K);int X=floorf(p.x),Y=floorf(p.y),Z=floorf(p.z);
  for(int i=0;i<8;i++){int x=X+((i&1)?(p.x-X>.5f?1:-1):0),y=Y+((i>>1&1)?(p.y-Y>.5f?1:-1):0),z=Z+((i>>2)?(p.z-Z>.5f?1:-1):0);uint32_t h=x*73856093u^y*19349663u^z*83492791u^(L*977u);F r=hsh(h);if(r>(L==2?.05f+.16f*band:.07f))continue;V s=norm(v(x+hsh(h+1),y+hsh(h+2),z+hsh(h+3)));V e=sub(s,d);F w=px*(.62f+(L==0)*.30f);F g=expf(-dot(e,e)/(w*w));if(g<.002f)continue;F br=powf(hsh(h+4),5)*(L==0?4.f:L==1?2.0f:1.1f)+.05f;F t=hsh(h+5);c=add(c,mul(v(.75f+.5f*t,.9f,1.25f-.55f*t),g*br));}}
 return mul(c,S);}
void hole(const F*cam,F*out,int w,int h,const F*q,int steps,F jx,F jy){V o=v(cam[0],cam[1],cam[2]),R=v(cam[3],cam[4],cam[5]),U=v(cam[6],cam[7],cam[8]),D=v(cam[9],cam[10],cam[11]);F px=2*cam[12]/h,rs=q[3];V n=norm(v(q[4],q[5],q[6]));V a1=norm(cross(fabsf(n.x)<.9f?v(1,0,0):v(0,1,0),n));a1=norm(cross(n,a1));a1=norm(sub(v(1,0,0),mul(n,n.x)));V a2=cross(n,a1);
 V O=mul(sub(o,v(q[0],q[1],q[2])),1/rs);F far=fmaxf(sqrtf(dot(O,O))*1.05f,fmaxf(q[8],q[12])+14);
#pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){F*Q=out+((size_t)y*w+x)*4;V d=norm(add(D,add(mul(R,(x+.5f+jx-w*.5f)*px),mul(U,(h*.5f-y-.5f-jy)*px))));V p=O,vel=d;V hv=cross(p,vel);F h2=dot(hv,hv),T=1;V c=v(0,0,0);F s0=dot(p,n);int cap_=0;
  for(int i=0;i<steps;i++){F r2=dot(p,p),r=sqrtf(r2);if(r<1.0f){cap_=1;break;}F rv=dot(p,vel);if(r>far&&rv>0)break;F dt=r<3.2f?.045f*r:.075f*r;F lim=fabsf(s0)*.8f+.12f*r*.5f;if(r<14&&dt>lim)dt=lim;F k=-1.5f*h2/(r2*r2*r);V vm=add(vel,mul(p,k*dt*.5f));V pm=add(p,mul(vel,dt*.5f));F r2m=dot(pm,pm),rm=sqrtf(r2m);F km=-1.5f*h2/(r2m*r2m*rm);V pn=add(p,mul(vm,dt));vel=add(vel,mul(pm,km*dt));F s1=dot(pn,n);
   if((s0>0)!=(s1>0)&&T>.004f){F f=s0/(s0-s1);V g=add(p,mul(sub(pn,p),f));F gr=sqrtf(dot(g,g));V vv=norm(vel);F ph=atan2f(dot(g,a2),dot(g,a1));V tang=mul(cross(n,g),1/gr);
    if(q[10]>0&&gr>q[7]&&gr<q[8]){F u=(gr-q[7])/(q[8]-q[7]);F om=q[9]*3.2f/powf(gr,1.5f);F be=sqrtf(.5f/fmaxf(gr-1,.4f))*q[21];F dop=powf(1/(1+be*dot(vv,tang)),3);F tot=0,ww=0;
      for(int j=0;j<2;j++){F tt=q[9]*.22f+j*.5f;F fl=floorf(tt);tt-=fl;F wj=1-fabsf(2*tt-1);F an=ph-(tt-.5f)/.22f*3.2f/powf(gr,1.5f)-fl*1.7f-j*2.3f;F st=fbm(cosf(an)*2.2f+fl*.7f,sinf(an)*2.2f+j*5,gr*3.4f+fl,5);st=.55f*st+.45f*fbm(cosf(an)*5+9,sinf(an)*5+fl,gr*8.5f,3);tot+=wj*st;ww+=wj;}tot/=ww;
      F den=ss(0,.10f,u)*ss(1,.45f,u);F st=ss(.28f,.74f,tot);F em=den*(.10f+1.5f*st*st)*powf(1-u*.62f,2.6f)*q[10]*dop*4.2f;F hot=cl(em*.26f,0,1);V col=v(q[22],q[23]*(.62f+.55f*hot),q[24]*(.35f+1.5f*hot*hot));F al=cl(den*(.18f+1.1f*st),0,.96f);c=add(c,mul(col,em*T));T*=1-al;}
    if(q[15]>0&&gr>q[11]&&gr<q[12]&&T>.004f){F an=ph-q[13];an-=2*PI_*floorf(an/(2*PI_));F u=an/(2*PI_),w_=(q[12]-gr)/(q[12]-q[11]);int id=(int)q[14];F foot=gr*rs*px*TX[id].w/(2*PI_*gr)*1.0f;F dist=sqrtf(dot(sub(g,O),sub(g,O)));F lod=log2f(fmaxf(dist*px*TX[id].w/(2*PI_*gr)/fmaxf(fabsf(dot(vv,n)),.25f),1));V tc=texf(id,u,w_,lod);F gn=cl((tc.y-fmaxf(tc.x,tc.z)*1.25f)*6,0,1);F be=sqrtf(.5f/fmaxf(gr-1,.4f))*q[21];F dop=powf(1/(1+be*dot(vv,tang)),2.2f);F li=q[15]*(.30f+1.9f*powf(q[11]/gr,2.2f))*dop;F fl_=.9f+.1f*sinf(ph*9+q[9]);V col=mul(tc,li*fl_*(1+gn*q[20]*5));F e=ss(q[11],q[11]+.03f,gr)*ss(q[12],q[12]-.03f,gr);
      if(q[16]>0){F da=ph-q[17];da-=2*PI_*floorf(da/(2*PI_)+.5f);F bx=da*gr,by=gr-q[16];F b2=(bx*bx+by*by)/(.27f*.27f);if(b2<1){F nz=sqrtf(1-b2);col=mul(v(1,.96f,.88f),(.35f+1.5f*nz*nz)*1.5f*dop);}else col=mul(col,1-.6f*expf(-(b2-1)*1.6f));}
      c=add(c,mul(col,e*T));T*=1-e;}}
   s0=s1;p=pn;}
  if(!cap_&&T>.004f&&q[18]>0)c=add(c,mul(skyc(norm(vel),px,q),T));if(cap_||q[18]>0)T=0;Q[0]=c.x;Q[1]=c.y;Q[2]=c.z;Q[3]=T;}}
