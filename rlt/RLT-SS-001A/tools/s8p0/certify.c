/* RLT-SS-001A S8-P0: exhaustive distinctness and membership certificate (n <= 24).
   stdin: n w1..wn k t1..tk ; stdout: "DISTINCT 0|1" then one line "t member(0|1) mask|-" per target. */
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
typedef struct { ll s; unsigned m; } P;
static int cmp(const void*a,const void*b){ ll x=((P*)a)->s,y=((P*)b)->s; return (x>y)-(x<y); }
int main(void){ int n; if(scanf("%d",&n)!=1||n>24) return 2; ll w[24];
 for(int i=0;i<n;i++) scanf("%lld",&w[i]);
 unsigned S=1u<<n; P*a=malloc(sizeof(P)*S); a[0].s=0;a[0].m=0;
 for(unsigned k=1;k<S;k++){ int i=__builtin_ctz(k); a[k].s=a[k&(k-1)].s+w[i]; a[k].m=k; }
 qsort(a,S,sizeof(P),cmp); int d=1; for(unsigned k=1;k<S;k++) if(a[k].s==a[k-1].s){d=0;break;}
 printf("DISTINCT %d\n",d); int q; scanf("%d",&q);
 for(int j=0;j<q;j++){ ll t; scanf("%lld",&t); unsigned lo=0,hi=S; while(lo<hi){unsigned mid=(lo+hi)/2; if(a[mid].s<t) lo=mid+1; else hi=mid;}
  if(lo<S&&a[lo].s==t) printf("%lld 1 %u\n",t,a[lo].m); else printf("%lld 0 -\n",t); }
 return 0; }
