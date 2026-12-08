/* Exact coefficients of the random-cluster two-connectivity determinant
   for complete simple graphs K_n, n<=6.  Missing edge odds can be zero. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
static uint8_t types0[1<<15],types1[1<<15],rank0[1<<15];
static int find(int *p,int x){while (p[x]!=x) x=p[x];return x;}
int main(int argc,char**argv){
  const int n=argc>1?atoi(argv[1]):6;
  assert(n>=4&&n<=6);
  int u[15],v[15],m=0;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){u[m]=i;v[m++]=j;}
  const unsigned total=1u<<m,full=total-1;
  for(unsigned s=0;s<total;s++){
    int p[6],components=n;for(int i=0;i<n;i++)p[i]=i;
    for(int k=0;k<m;k++)if(s>>k&1){
      int a=find(p,u[k]),b=find(p,v[k]);
      if(a!=b){p[a]=b;components--;}
    }
    int a=find(p,0),b=find(p,1),c=find(p,2),d=find(p,3);
    rank0[s]=__builtin_popcount(s)-n+components;
    types0[s]=2*(a==b)+(c==d); types1[s]=2*(a==b)+(a==c);
  }
  uint64_t touched[2]={0},positive[2]={0},negative[2]={0},bad_coeff[2]={0};
  int most_neg[2]={0};
  for(unsigned both=0;both<total;both++){
    const unsigned available=full^both;
    for(unsigned one=available;;one=(one-1)&available){
      int co[2][21]={{0}};int seen0=0,seen1=0;
      for(unsigned s=one;;s=(s-1)&one){
        const unsigned x=both|s,y=both|(one^s);
        const int t0=types0[x]*4+types0[y],t1=types1[x]*4+types1[y],d=rank0[x]+rank0[y];
        if(t0==12){co[0][d]++;seen0=1;}else if(t0==9){co[0][d]--;seen0=1;}
        if(t1==12){co[1][d]++;seen1=1;}else if(t1==9){co[1][d]--;seen1=1;}
        if(!s)break;
      }
      if(seen0)touched[0]++;
      if(seen1)touched[1]++;
      for(int k=0;k<2;k++){
        int nonzero=0,bad=0;
        for(int d=0;d<21;d++) {
          if(co[k][d])nonzero=1;
          if(co[k][d]<0){bad=1;bad_coeff[k]++;if(co[k][d]<most_neg[k])most_neg[k]=co[k][d];}
        }
        positive[k]+=nonzero;negative[k]+=bad;
      }
      if(!one)break;
    }
  }
  for(int k=0;k<2;k++)
    printf("K%d %s: touched=%llu nonzero=%llu negative buckets=%llu negative coefficients=%llu minimum=%d\n",n,k?"shared":"disjoint",
      (unsigned long long)touched[k],(unsigned long long)positive[k],(unsigned long long)negative[k],(unsigned long long)bad_coeff[k],most_neg[k]);
}
