#include <stdio.h>
#include <stdint.h>
/* Open Face Chinese Poker: deal 13 random cards into top 3, middle 5, bottom 5 at random. Foul = middle beats bottom, or top beats middle. */
static uint64_t S=88172645463325252ULL; static inline uint32_t rn(int n){S^=S<<13;S^=S>>7;S^=S<<17;return (uint32_t)((S>>20)%n);}
static int ev(const int*c,int n){int k[13]={0},m=0,fl=n==5;for(int i=0;i<n;i++){k[c[i]%13]++;m|=1<<(c[i]%13);if(c[i]/13!=c[0]/13)fl=0;}int st=-1;if(n==5)for(int h=12;h>=3;h--){int q=0;for(int j=0;j<5;j++)q|=1<<((h-j+13)%13);if(q==m){st=h;break;}}
 int v=0,g[5],t=0,mx=0,mn=0;for(int q=4;q>=1;q--)for(int r=12;r>=0;r--)if(k[r]==q){g[t++]=r;if(!mx)mx=q;else if(!mn)mn=q;}for(int i=0;i<5;i++)v=v*13+(i<t?g[i]:0);
 int cat=mx==4?7:mx==3&&mn==2?6:mx==3?3:mx==2&&mn==2?2:mx==2?1:0;if(st>=0&&fl)return 8*400000+st;if(cat>=6)return cat*400000+v;if(fl)return 5*400000+v;if(st>=0)return 4*400000+st;return cat*400000+v;}
int main(){long f[9]={0};int c[5];for(c[0]=0;c[0]<52;c[0]++)for(c[1]=c[0]+1;c[1]<52;c[1]++)for(c[2]=c[1]+1;c[2]<52;c[2]++)for(c[3]=c[2]+1;c[3]<52;c[3]++)for(c[4]=c[3]+1;c[4]<52;c[4]++)f[ev(c,5)/400000]++;for(int i=0;i<9;i++)printf("%ld ",f[i]);puts("");
 long N=10000000,foul=0,a=0,b=0;int d[52];for(int i=0;i<52;i++)d[i]=i;for(long g=0;g<N;g++){for(int i=0;i<13;i++){int j=i+rn(52-i),x=d[i];d[i]=d[j];d[j]=x;}int B=ev(d,5),M=ev(d+5,5),T=ev(d+10,3);int x=M>B,y=T>M;a+=x;b+=y;foul+=x||y;}
 printf("middle beats bottom %.3f top beats middle %.3f foul %.3f percent\n",100.0*a/N,100.0*b/N,100.0*foul/N);}
