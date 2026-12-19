#include "algorithms.h"
#include <string.h>
API int lcs_c(const int *a,int n,const int *b,int m,int *out,int *table){
    size_t w=(size_t)m+1, bytes=((size_t)n+1)*w*sizeof(int);
    int *dp=work_alloc(bytes); if(!dp)return -1;
    memset(dp,0,bytes);
    /* Eşitlikte çapraz hücre, diğer durumda üst/sol maksimumu. */
    for(int i=1;i<=n;i++)for(int j=1;j<=m;j++){
        size_t k=(size_t)i*w+j;
        dp[k]=a[i-1]==b[j-1]?dp[k-w-1]+1:(dp[k-w]>=dp[k-1]?dp[k-w]:dp[k-1]);
    }
    int length=dp[(size_t)n*w+m],pos=length,i=n,j=m;
    /* Geri izleme: çıktı sondan başa doldurulur. */
    while(i&&j){size_t k=(size_t)i*w+j;if(a[i-1]==b[j-1]){out[--pos]=a[--i];--j;}else if(dp[k-w]>=dp[k-1])--i;else --j;}
    if(table)memcpy(table,dp,bytes);
    work_free(dp,bytes);return length;
}
