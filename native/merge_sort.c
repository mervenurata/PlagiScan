#include "algorithms.h"
#include <string.h>
static void sort(const Key *keys,int *out,int *aux,int lo,int hi){
    if(hi-lo<=1)return;int mid=lo+(hi-lo)/2;sort(keys,out,aux,lo,mid);sort(keys,out,aux,mid,hi);
    memcpy(aux+lo,out+lo,(size_t)(hi-lo)*sizeof(int));int i=lo,j=mid;
    /* Eşit anahtarda sol kayıt önce: kararlı sıralama. */
    for(int k=lo;k<hi;k++)out[k]=(i<mid&&(j>=hi||key_cmp(keys[aux[i]],keys[aux[j]])>=0))?aux[i++]:aux[j++];
}
API int merge_c(const Key *keys,int n,int *out){
    if(n==0)return 0;size_t bytes=(size_t)n*sizeof(int);int *aux=work_alloc(bytes);if(!aux)return -1;
    for(int i=0;i<n;i++)out[i]=i;sort(keys,out,aux,0,n);work_free(aux,bytes);return n;
}
