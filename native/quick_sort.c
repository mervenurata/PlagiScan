#include "algorithms.h"
static void swap(int *a,int *b){int t=*a;*a=*b;*b=t;}
static void sort(const Key *keys,int *out,int lo,int hi){
    while(lo<hi){Key pivot=keys[out[lo+(hi-lo)/2]];int left=lo,i=lo,right=hi;
        /* Üç yönlü bölümleme: büyük, eşit, küçük. */
        while(i<=right){int cmp=key_cmp(keys[out[i]],pivot);if(cmp>0)swap(&out[left++],&out[i++]);else if(cmp<0)swap(&out[i],&out[right--]);else i++;}
        /* Küçük parçaya özyineleme, büyük parçaya döngü: O(log n) yığın. */
        if(left-lo<hi-right){sort(keys,out,lo,left-1);lo=right+1;}else{sort(keys,out,right+1,hi);hi=left-1;}
    }
}
API int quick_c(const Key *keys,int n,int *out){for(int i=0;i<n;i++)out[i]=i;sort(keys,out,0,n-1);return n;}
