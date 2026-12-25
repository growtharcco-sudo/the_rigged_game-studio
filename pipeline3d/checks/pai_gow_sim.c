#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
/* 52 cards + joker (ace only, or completes straight/flush: approximated as best substitution for 5 card, ace in 2 card) */
static uint64_t S=88172645463325252ULL; static inline uint32_t rn(uint32_t n){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)%n;}
static int ev5n(const int*c){int cnt[15]={0},su[4]={0};for(int i=0;i<5;i++){cnt[c[i]/4+2]++;su[c[i]%4]++;}int fl=0;for(int i=0;i<4;i++)if(su[i]==5)fl=1;int st=0;for(int h=14;h>=6;h--){int ok=1;for(int k=0;k<5;k++)if(!cnt[h-k])ok=0;if(ok){st=h;break;}}if(!st&&cnt[14]&&cnt[2]&&cnt[3]&&cnt[4]&&cnt[5])st=5;int cat=0,key=0;int m=0,p=0;for(int n=4;n>=1;n--)for(int r=14;r>=2;r--)if(cnt[r]==n){key=key*15+r;if(n==4)m=4;if(n==3)m=3;if(n==2)p++;}
 if(cnt[14]==5)return 9<<20; if(m==4)cat=7;else if(m==3&&p)cat=6;else if(m==3)cat=3;else if(p==2)cat=2;else if(p==1)cat=1; if(fl&&st){cat=8;key=st;}else if(cat<6&&fl)cat=5;else if(cat<4&&st){cat=4;key=st;} return (cat<<20)|key;}
static int ev5(const int*c){int j=-1;for(int i=0;i<5;i++)if(c[i]==52)j=i;if(j<0)return ev5n(c);int d[5],b=0;for(int i=0;i<5;i++)d[i]=c[i];int as=0;for(int i=0;i<5;i++)if(i!=j&&c[i]/4==12)as++;for(int x=0;x<52;x++){int u=0;for(int i=0;i<5;i++)if(i!=j&&c[i]==x)u=1;if(u)continue;d[j]=x;int v=ev5n(d);if(x/4!=12&&(v>>20)!=4&&(v>>20)!=5&&(v>>20)!=8)continue;if(v>b)b=v;}if(as==4)return 9<<20;return b;}
static int ev2(int a,int b){int x=a==52?14:a/4+2,y=b==52?14:b/4+2;if(x<y){int t=x;x=y;y=t;}return x==y?1000+x*15:x*15+y;}
static int f2key(int e5){return e5;}
static void set(const int*c,int*o5,int*o2){ /* legal split maximizing a balanced score using sampled percentiles */
 extern int n5,n2;extern int *t5,*t2;double best=-1;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++){int h[5],n=0;for(int k=0;k<7;k++)if(k!=i&&k!=j)h[n++]=c[k];int a=ev5(h),b=ev2(c[i],c[j]);int cat=a>>20;if(b>=1000){int r=(b-1000)/15;if(cat==0)continue;if(cat==1){int kk=a&0xfffff;int pr=kk/(15*15*15);if(pr<r)continue;}}else if(cat==0){int kk=a&0xfffff;int hi=kk/50625;if(hi<b/15)continue;if(hi==b/15&&(kk/3375)%15<b%15)continue;}
 int lo=0,up=n5;while(lo<up){int m=(lo+up)/2;if(t5[m]<a)lo=m+1;else up=m;}double p5=(double)lo/n5;lo=0;up=n2;while(lo<up){int m=(lo+up)/2;if(t2[m]<b)lo=m+1;else up=m;}double p2=(double)lo/n2;double s=p5*p2-(1-p5)*(1-p2)+2;if(s>best){best=s;*o5=a;*o2=b;}}}
int n5,n2,*t5,*t2;static int cmp(const void*a,const void*b){return *(int*)a-*(int*)b;}
int main(){n5=n2=200000;t5=malloc(4*n5);t2=malloc(4*n2);int d[53];for(int i=0;i<53;i++)d[i]=i;for(int i=0;i<n5;i++){for(int k=0;k<7;k++){int r=k+rn(53-k),t=d[k];d[k]=d[r];d[r]=t;}t5[i]=ev5(d);t2[i]=ev2(d[5],d[6]);}qsort(t5,n5,4,cmp);qsort(t2,n2,4,cmp);
 for(int it=0;it<4;it++){int N=200000;int*a5=malloc(4*N),*a2=malloc(4*N);for(int i=0;i<N;i++){for(int k=0;k<7;k++){int r=k+rn(53-k),t=d[k];d[k]=d[r];d[r]=t;}set(d,a5+i,a2+i);}qsort(a5,N,4,cmp);qsort(a2,N,4,cmp);t5=a5;t2=a2;}
 long w=0,l=0,p=0,cp=0,N=1500000;for(long i=0;i<N;i++){for(int k=0;k<14;k++){int r=k+rn(53-k),t=d[k];d[k]=d[r];d[r]=t;}int a,b,c,e;set(d,&a,&b);set(d+7,&c,&e);int x=a>c,y=b>e;if(x&&y)w++;else if(!x&&!y)l++;else p++;if(a==c||b==e)cp++;}
 printf("win %.4f push %.4f lose %.4f copy %.4f edge %.4f\n",(double)w/N,(double)p/N,(double)l/N,(double)cp/N,(double)l/N-.95*w/N);}
