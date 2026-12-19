#include "algorithms.h"
API int lps_c(const int *p,int m,int *lps){
    if(!m)return 0;lps[0]=0;int j=0;
    for(int i=1;i<m;i++){while(j&&p[i]!=p[j])j=lps[j-1];if(p[i]==p[j])j++;lps[i]=j;}return m;
}
API int kmp_c(const int *a,int n,const int *p,int m,int *out){
    if(!m||m>n)return 0;size_t bytes=(size_t)m*sizeof(int);int *lps=work_alloc(bytes);if(!lps)return -1;
    lps_c(p,m,lps);int j=0,count=0;
    for(int i=0;i<n;i++){while(j&&a[i]!=p[j])j=lps[j-1];if(a[i]==p[j])j++;if(j==m){out[count++]=i-m+1;j=lps[j-1];}}
    /* LPS geri dönüşü örtüşen eşleşmeleri korur. */
    work_free(lps,bytes);return count;
}
