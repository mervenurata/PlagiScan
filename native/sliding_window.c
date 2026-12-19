#include "algorithms.h"
API int window_c(const int *a,int n,const int *p,int m,int *out){
    if(!m||m>n)return 0;int count=0;
    /* Her başlangıçta pencereyi kopyalamadan karşılaştır. */
    for(int i=0;i<=n-m;i++){int j=0;while(j<m&&a[i+j]==p[j])j++;if(j==m)out[count++]=i;}return count;
}
