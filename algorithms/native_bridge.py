"""ctypes köprüsü: Python verisini C tamponlarına çevirir, sonuçları geri taşır.
Algoritma döngüleri native/*.c içindedir; Python yalnız veri dönüşümü yapar.
"""
import ctypes as C
from functools import lru_cache
from build_native import build
from math import isfinite
I=C.c_int; D=C.c_double; IP=C.POINTER(I)
class Key(C.Structure):
    _fields_=[('score',D),('tie',D)]
@lru_cache(maxsize=1)
def library():
    lib=C.CDLL(str(build()))
    specs={'lcs_c':([IP,I,IP,I,IP,IP],I),'edit_c':([IP,I,IP,I,IP],I),'hirschberg_c':([IP,I,IP,I,IP],I),'lps_c':([IP,I,IP],I),'kmp_c':([IP,I,IP,I,IP],I),'window_c':([IP,I,IP,I,IP],I),'merge_c':([C.POINTER(Key),I,IP],I),'quick_c':([C.POINTER(Key),I,IP],I),'binary_c':([C.POINTER(D),I,D],I),'reset_peak':([],None),'peak_bytes':([],C.c_size_t)}
    for name,(args,ret) in specs.items():
        f=getattr(lib,name); f.argtypes=args; f.restype=ret
    return lib

def reset_peak(): library().reset_peak()
def peak_bytes(): return library().peak_bytes()
def checked(value):
    if value<0: raise MemoryError('C algoritması için yardımcı bellek ayrılamadı.')
    return value

def encode(a,b):
    """Ortak sözlük: eşit tokenlar aynı tamsayıyı alır, Unicode kaybolmaz."""
    ids={}; decode=[]
    def convert(seq):
        result=[]
        for token in seq:
            if token not in ids: ids[token]=len(decode); decode.append(token)
            result.append(ids[token])
        return (I*len(result))(*result)
    return convert(a),convert(b),decode

def prepare_text(name,a,b,keep_table=False):
    """Girdi/çıktı tamponlarını deney öncesi hazırlar; call saf C çağrısıdır."""
    lib=library(); aa,bb,decode=encode(a,b); n,m=len(a),len(b)
    if name in ('LCS','Edit Distance','Hirschberg') and (n+1)*(m+1)>110_000_000:
        raise ValueError('C DP iş sınırı aşıldı (110 milyon hücre).')
    out=(I*min(n,m))() if name in ('LCS','Hirschberg') else (I*max(0,n-m+1))() if name in ('KMP','Sliding Window') else None
    table=(I*((n+1)*(m+1)))() if keep_table else None
    def table_result(): return [list(table[i*(m+1):(i+1)*(m+1)]) for i in range(n+1)] if table is not None else None
    if name=='LCS':
        return lambda:lib.lcs_c(aa,n,bb,m,out,table),lambda r:([decode[i] for i in out[:checked(r)]],table_result())
    if name=='Hirschberg': return lambda:lib.hirschberg_c(aa,n,bb,m,out),lambda r:[decode[i] for i in out[:checked(r)]]
    if name=='Edit Distance': return lambda:lib.edit_c(aa,n,bb,m,table),lambda r:(checked(r),table_result())
    if name in ('KMP','Sliding Window'):
        f=lib.kmp_c if name=='KMP' else lib.window_c
        return lambda:f(aa,n,bb,m,out),lambda r:list(out[:checked(r)])
    raise ValueError(name)

def text_call(name,a,b,keep_table=False):
    call,decode=prepare_text(name,a,b,keep_table); return decode(call())

def numeric_key(value):
    """Projenin sayısal puan veya (puan, ikincil anahtar) sözleşmesi."""
    if isinstance(value,tuple):
        if len(value)!=2: raise ValueError('İki sayısal anahtar bekleniyor.')
        a,b=map(float,value)
    else: a,b=float(value),0.
    if not(isfinite(a) and isfinite(b)): raise ValueError('Sonlu sayısal anahtar gerekli.')
    return Key(a,b)

def prepare_sort(name,records,key):
    lib=library(); n=len(records); keys=(Key*n)(*(numeric_key(key(r)) for r in records)); out=(I*n)()
    f=lib.merge_c if name=='Merge Sort' else lib.quick_c
    return lambda:f(keys,n,out),lambda r:[records[i] for i in out[:checked(r)]]

def prepare_binary(records,threshold,key):
    lib=library(); n=len(records); scores=(D*n)(*(float(key(r)) for r in records)); threshold=float(threshold)
    return lambda:lib.binary_c(scores,n,threshold),checked
