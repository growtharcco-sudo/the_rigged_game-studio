#include <stdio.h>
#include <stdint.h>
/* Courchevel: 5 hole cards each, 5 on the board, use exactly 2 + 3. Everybody stays to the end. */
static uint64_t S=88172645463325252ULL; static inline uint32_t rn(int n){S^=S<<13;S^=S>>7;S^=S<<17;return (uint32_t)((S>>20)%n);}
static int ev(const int*c){int k[13]={0},m=0,fl=1;for(int i=0;i<5;i++){k[c[i]%13]++;m|=1<<(c[i]%13);if(c[i]/13!=c[0]/13)fl=0;}int st=-1;for(int h=12;h>=3;h--){int q=0;for(int j=0;j<5;j++)q|=1<<((h-j+13)%13);if(q==m){st=h;break;}}
 int v=0,g[5],t=0,mx=0,mn=0;for(int q=4;q>=1;q--)for(int r=12;r>=0;r--)if(k[r]==q){g[t++]=r;if(!mx)mx=q;else if(!mn)mn=q;}for(int i=0;i<5;i++)v=v*13+(i<t?g[i]:0);
 int cat=mx==4?7:mx==3&&mn==2?6:mx==3?3:mx==2&&mn==2?2:mx==2?1:0;if(st>=0&&fl)return 8*400000+st;if(cat>=6)return cat*400000+v;if(fl)return 5*400000+v;if(st>=0)return 4*400000+st;return cat*400000+v;}
static int best(const int*h,const int*b,int H){int m=-1;for(int i=0;i<H;i++)for(int j=i+1;j<H;j++)for(int x=0;x<5;x++)for(int y=x+1;y<5;y++)for(int z=y+1;z<5;z++){int c[5]={h[i],h[j],b[x],b[y],b[z]};int v=ev(c);if(v>m)m=v;}return m;}
static int d[52];static void put(int p,int c){for(int i=p;i<52;i++)if(d[i]==c){int x=d[p];d[p]=d[i];d[i]=x;return;}}
#define C(r,s) ((s)*13+(r)-2)
int main(){for(int i=0;i<52;i++)d[i]=i;
 for(int P=2;P<=6;P+=2){long w[9]={0},N=1000000;for(long g=0;g<N;g++){for(int i=0;i<5+5*P;i++){int j=i+rn(52-i),x=d[i];d[i]=d[j];d[j]=x;}int m=-1;for(int p=0;p<P;p++){int v=best(d+5+5*p,d,5);if(v>m)m=v;}w[m/400000]++;}printf("players %d winner:",P);double c=0;for(int i=8;i>=0;i--){c+=100.0*w[i]/N;printf(" %d+:%.2f",i,c);}puts("");}
 int hs[5][5]={{C(9,0),C(9,1),C(13,2),C(5,3),C(2,0)},{C(13,0),C(13,1),C(9,2),C(5,3),C(2,0)},{C(5,0),C(5,1),C(13,2),C(9,3),C(2,0)},{C(8,0),C(8,1),C(13,2),C(11,3),C(3,0)},{C(14,0),C(14,1),C(9,2),C(6,3),C(2,0)}};int door[5]={C(9,3),C(13,3),C(5,2),C(8,3),C(14,3)};
 for(int q=0;q<5;q++)for(int P=2;P<=6;P+=2){long N=600000;double eq=0;long tr=0;for(long g=0;g<N;g++){put(0,door[q]);for(int i=0;i<5;i++)put(1+i,hs[q][i]);for(int i=6;i<10+5*(P-1);i++){int j=i+rn(52-i),x=d[i];d[i]=d[j];d[j]=x;}int b[5]={d[0],d[6],d[7],d[8],d[9]};int me=best(d+1,b,5),ok=1,t=1;tr+=me/400000==3;for(int p=0;p<P-1;p++){int v=best(d+10+5*p,b,5);if(v>me)ok=0;else if(v==me)t++;}if(ok)eq+=1.0/t;}printf("hand %d players %d win %.2f  stuck on trips %.2f\n",q,P,100*eq/N,100.0*tr/N);}
}
