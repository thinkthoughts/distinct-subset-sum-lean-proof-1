#include <stdio.h>
#include <stdlib.h>
int cmp(const void*a,const void*b){return *(int*)a-*(int*)b;}
int main(int argc,char**argv){ int B=atoi(argv[1]),n=atoi(argv[2]),W=2*B+1; long long tot=1; for(int i=0;i<n;i++) tot*=W;
 long long v=0,q=0; int s[64],t[192];
 for(long long code=0;code<tot;code++){ int w[6]; long long c=code; for(int i=0;i<n;i++){w[i]=(int)(c%W)-B;c/=W;}
  int S=1<<n; for(int k=0;k<S;k++){int x=0;for(int i=0;i<n;i++) if(k>>i&1)x+=w[i]; s[k]=x;}
  qsort(s,S,sizeof(int),cmp); int ok=1; for(int k=1;k<S;k++) if(s[k]==s[k-1]){ok=0;break;} if(!ok) continue; v++;
  int m=0; for(int k=0;k<S;k++){t[m++]=s[k]-1;t[m++]=s[k];t[m++]=s[k]+1;} qsort(t,m,sizeof(int),cmp); int u=1; for(int k=1;k<m;k++) if(t[k]!=t[k-1]) u++; q+=u; }
 printf("B=%d n=%d vectors=%lld distinct=%lld queries=%lld\n",B,n,tot,v,q); }
