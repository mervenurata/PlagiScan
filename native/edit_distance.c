#include "algorithms.h"
#include <string.h>
API int edit_c(const int *a,int n,const int *b,int m,int *table){
    size_t w=(size_t)m+1,bytes=((size_t)n+1)*w*sizeof(int);int *dp=work_alloc(bytes);if(!dp)return -1;
    for(int i=0;i<=n;i++)dp[(size_t)i*w]=i;
    for(int j=0;j<=m;j++)dp[j]=j;
    /* Silme, ekleme ve değiştirme maliyetlerinin en küçüğü. */
    for(int i=1;i<=n;i++)for(int j=1;j<=m;j++){
        size_t k=(size_t)i*w+j;int del=dp[k-w]+1,ins=dp[k-1]+1,sub=dp[k-w-1]+(a[i-1]!=b[j-1]);
        int best=del<ins?del:ins;dp[k]=best<sub?best:sub;
    }
    int d=dp[(size_t)n*w+m];if(table)memcpy(table,dp,bytes);work_free(dp,bytes);return d;
}
