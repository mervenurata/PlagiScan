#include "algorithms.h"
#include <stdlib.h>
/* Yalnız algoritmaların dinamik yardımcı belleği; yığın/RSS dahil değil. */
#ifdef _MSC_VER
#define TLS __declspec(thread)
#else
#define TLS _Thread_local
#endif
static TLS size_t current=0, peak=0;
API void reset_peak(void){ current=0; peak=0; }
API size_t peak_bytes(void){ return peak; }
void *work_alloc(size_t bytes){ void *p=malloc(bytes?bytes:1); if(p){current+=bytes;if(current>peak)peak=current;}return p; }
void work_free(void *p,size_t bytes){if(p){free(p);current-=bytes;}}
