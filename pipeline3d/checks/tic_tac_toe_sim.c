#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static uint64_t S=88172645463325252ULL; static inline uint32_t rn(int n){S^=S<<13;S^=S>>7;S^=S<<17;return (uint32_t)((S>>20)%n);}
// cat: 0 high 1 pair 2 2p 3 trips 4 straight 5 flush 6 fh 7 quads 8 sf 9 five of a kind ; value=cat<<20|kick
static int ev(const int*c,int wr){ // cards 0..51 rank=c%13 (0=2..12=A); wr wild rank or -1
 int cnt[13]={0},w=0,s=-1,fl=1,n=0,mask=0; for(int i=0;i<5;i++){int r=c[i]%13,u=c[i]/13; if(r==wr){w++;continue;} cnt[r]++;n++;mask|=1<<r; if(s<0)s=u; else if(s!=u)fl=0;}
 int dup=0;for(int r=0;r<13;r++)if(cnt[r]>1)dup=1; int st=-1; if(!dup){ for(int h=12;h>=3;h--){int m=0;for(int k=0;k<5;k++)m|=1<<((h-k+13)%13); if((mask&~m)==0){st=h;break;}}}
 int a=-1,b=-1; for(int r=12;r>=0;r--)if(cnt[r]&&(a<0||cnt[r]>cnt[a]))a=r; if(a<0)a=12; for(int r=12;r>=0;r--)if(r!=a&&cnt[r]&&(b<0||cnt[r]>cnt[b]))b=r;
 int A=cnt[a]+w,B=b>=0?cnt[b]:0; int k=0; // kickers order
 for(int q=3;q>=1;q--)for(int r=12;r>=0;r--)if(r!=a&&cnt[r]==q)k=k*13+r; k+=0; int v=a*28561+k;
 if(A>=5)return 9<<20|a; if(fl&&st>=0)return 8<<20|st; if(A==4)return 7<<20|v; if(A==3&&B==2)return 6<<20|v; if(fl){int m=0;for(int r=12;r>=0;r--)if(cnt[r])m|=1<<r; if(w)for(int q=0;q<w;q++)for(int r=12;r>=0;r--)if(!(m>>r&1)){m|=1<<r;break;} return 5<<20|m;} if(st>=0)return 4<<20|st; if(A==3)return 3<<20|v; if(A==2&&B==2)return 2<<20|v; if(A==2)return 1<<20|v; return v;}
static const int LN[8][3]={{0,1,2},{3,4,5},{6,7,8},{0,3,6},{1,4,7},{2,5,8},{0,4,8},{2,4,6}};
static int best(int*h,int*b,int wr){int m=-1;for(int l=0;l<8;l++){int c[5]={h[0],h[1],b[LN[l][0]],b[LN[l][1]],b[LN[l][2]]};int v=ev(c,wr);if(v>m)m=v;}return m;}
static int bestany(int*h,int*b,int wr){int m=-1;for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)for(int k=j+1;k<9;k++){int c[5]={h[0],h[1],b[i],b[j],b[k]};int v=ev(c,wr);if(v>m)m=v;}return m;}
int main(){ // sanity: 5 card frequencies
 long f[10]={0};int c[5];long T=0;for(c[0]=0;c[0]<52;c[0]++)for(c[1]=c[0]+1;c[1]<52;c[1]++)for(c[2]=c[1]+1;c[2]<52;c[2]++)for(c[3]=c[2]+1;c[3]<52;c[3]++)for(c[4]=c[3]+1;c[4]<52;c[4]++){f[ev(c,-1)>>20]++;T++;} for(int i=0;i<10;i++)printf("%ld ",f[i]);puts("");
 // deuces wild check
 memset(f,0,sizeof f);for(c[0]=0;c[0]<52;c[0]++)for(c[1]=c[0]+1;c[1]<52;c[1]++)for(c[2]=c[1]+1;c[2]<52;c[2]++)for(c[3]=c[2]+1;c[3]<52;c[3]++)for(c[4]=c[3]+1;c[4]<52;c[4]++)f[ev(c,0)>>20]++; for(int i=0;i<10;i++)printf("%ld ",f[i]);puts("");
 int N=3000000; for(int mode=0;mode<2;mode++)for(int P=1;P<=6;P+=(P==1?3:2)){ long win[10]={0},aw=0,an=0,ch=0,lose=0; int d[52]; long acesN=0; 
  for(int g=0;g<N;g++){ for(int i=0;i<52;i++)d[i]=i; int nn=9+2*P; for(int i=0;i<nn;i++){int j=i+rn(52-i);int x=d[i];d[i]=d[j];d[j]=x;} int wr=mode?d[4]%13:-1; int m=-1; for(int p=0;p<P;p++){int v=best(d+9+2*p,d,wr);if(v>m)m=v;} win[m>>20]++; }
  // pocket aces
  double eq=0; long AN=1000000,lead=0,chg=0; for(int g=0;g<AN;g++){ for(int i=0;i<52;i++)d[i]=i; int x=d[12];d[12]=d[51];d[51]=x; x=d[25];d[25]=d[50];d[50]=x; int nn=9+2*(P-1); for(int i=0;i<nn;i++){int j=i+rn(50-i);int y=d[i];d[i]=d[j];d[j]=y;} int h[2]={12,25}; int wr=mode?d[4]%13:-1; int me=best(h,d,wr),t=1,ok=1; for(int p=0;p<P-1;p++){int v=best(d+9+2*p,d,wr); if(v>me)ok=0; else if(v==me)t++;} if(ok)eq+=1.0/t; }
  printf("wild=%d players=%d best:",mode,P); for(int i=0;i<10;i++)printf(" %.2f",100.0*win[i]/N); printf("  aces win %.2f\n",100*eq/AN);}
 // how often do three of a kind-or-better in any 3 of 9 beat line
 long dif=0,N2=1000000; int d[52]; for(int g=0;g<N2;g++){for(int i=0;i<52;i++)d[i]=i;for(int i=0;i<11;i++){int j=i+rn(52-i);int x=d[i];d[i]=d[j];d[j]=x;} if((bestany(d+9,d,-1))>best(d+9,d,-1))dif++;} printf("a better hand sits on the table but not in line: %.2f\n",100.0*dif/N2);
}
