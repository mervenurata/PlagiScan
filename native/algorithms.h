#ifndef ALGORITHMS_H
#define ALGORITHMS_H
#include <stddef.h>
#include <stdint.h>
#ifdef _WIN32
#define API __declspec(dllexport)
#else
#define API __attribute__((visibility("default")))
#endif
/* Negatif dönüş: kaynak hatası. Girdi ve çıktı tamponları çağırana aittir. */
typedef struct { double score, tie; } Key;
void *work_alloc(size_t bytes);
void work_free(void *p, size_t bytes);
API void reset_peak(void);
API size_t peak_bytes(void);
API int lcs_c(const int *a,int n,const int *b,int m,int *out,int *table);
API int edit_c(const int *a,int n,const int *b,int m,int *table);
API int hirschberg_c(const int *a,int n,const int *b,int m,int *out);
API int lps_c(const int *p,int m,int *lps);
API int kmp_c(const int *a,int n,const int *p,int m,int *out);
API int window_c(const int *a,int n,const int *p,int m,int *out);
API int merge_c(const Key *keys,int n,int *out);
API int quick_c(const Key *keys,int n,int *out);
API int binary_c(const double *scores,int n,double threshold);
static inline int key_cmp(Key a, Key b) { if(a.score>b.score)return 1; if(a.score<b.score)return -1; return (a.tie>b.tie)-(a.tie<b.tie); }
#endif
