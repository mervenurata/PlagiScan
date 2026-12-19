#include "algorithms.h"
#include <string.h>
/* İndis aralıkları: alt diziler kopyalanmaz. */
static void forward(const int *a,int al,int ar,const int *b,int bl,int br,int *row){
    int m=br-bl;memset(row,0,((size_t)m+1)*sizeof(int));
    for(int i=al;i<ar;i++){int diagonal=0;for(int j=1;j<=m;j++){int old=row[j];row[j]=a[i]==b[bl+j-1]?diagonal+1:(row[j]>row[j-1]?row[j]:row[j-1]);diagonal=old;}}
}
static void backward(const int *a,int al,int ar,const int *b,int bl,int br,int *row){
    int m=br-bl;memset(row,0,((size_t)m+1)*sizeof(int));
    for(int i=ar-1;i>=al;i--){int diagonal=0;for(int j=1;j<=m;j++){int old=row[j];row[j]=a[i]==b[br-j]?diagonal+1:(row[j]>row[j-1]?row[j]:row[j-1]);diagonal=old;}}
}
static int solve(const int *a,int al,int ar,const int *b,int bl,int br,int *out,int *pos){
    if(al==ar||bl==br)return 0;
    if(ar-al==1){for(int j=bl;j<br;j++)if(a[al]==b[j]){out[(*pos)++]=a[al];break;}return 0;}
    int mid=al+(ar-al)/2,m=br-bl;size_t bytes=((size_t)m+1)*sizeof(int);
    int *f=work_alloc(bytes),*r=work_alloc(bytes);if(!f||!r){work_free(f,bytes);work_free(r,bytes);return -1;}
    forward(a,al,mid,b,bl,br,f);backward(a,mid,ar,b,bl,br,r);
    int split=0,best=-1;for(int j=0;j<=m;j++)if(f[j]+r[m-j]>best){best=f[j]+r[m-j];split=j;}
    /* Satırları özyinelemeden önce serbest bırak: doğrusal yardımcı bellek. */
    work_free(f,bytes);work_free(r,bytes);
    if(solve(a,al,mid,b,bl,bl+split,out,pos)<0)return -1;
    return solve(a,mid,ar,b,bl+split,br,out,pos);
}
API int hirschberg_c(const int *a,int n,const int *b,int m,int *out){
    if(m>n){const int *t=a;a=b;b=t;int s=n;n=m;m=s;}
    int pos=0;return solve(a,0,n,b,0,m,out,&pos)<0?-1:pos;
}
