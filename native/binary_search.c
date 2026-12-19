#include "algorithms.h"
API int binary_c(const double *scores,int n,double threshold){
    int lo=0,hi=n;
    /* Azalan dizide eşik altındaki ilk konumu bulur. */
    while(lo<hi){int mid=lo+(hi-lo)/2;if(scores[mid]>=threshold)lo=mid+1;else hi=mid;}return lo;
}
