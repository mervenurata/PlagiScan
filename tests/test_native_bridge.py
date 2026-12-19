"""C çekirdeği ve ölçüm sözleşmesi için ek testler."""
import random
from algorithms.native_bridge import library,reset_peak,peak_bytes,prepare_binary
from algorithms.lcs import lcs
from algorithms.edit_distance import edit_distance
from algorithms.hirschberg import hirschberg
from algorithms.kmp import kmp_search
from algorithms.sliding_window import sliding_window_search

def test_native_exports():
    lib=library()
    for name in ['lcs_c','edit_c','hirschberg_c','kmp_c','window_c','merge_c','quick_c','binary_c']:
        assert getattr(lib,name)

def test_c_memory_accounting():
    a=list(range(100)); b=a[:]
    reset_peak(); lcs(a,b); assert peak_bytes()==101*101*4
    reset_peak(); edit_distance(a,b); assert peak_bytes()==101*101*4
    reset_peak(); assert hirschberg(a,b)==a; assert peak_bytes()==2*101*4
    reset_peak(); kmp_search(a,b[:5]); assert peak_bytes()==5*4
    reset_peak(); sliding_window_search(a,b[:5]); assert peak_bytes()==0

def test_prepared_binary():
    call,decode=prepare_binary([100,90,90,0],90,lambda x:x)
    assert decode(call())==3

def test_edit_independent_small():
    # Test oracle only; not used by the application.
    rng=random.Random(317)
    for _ in range(100):
        a=[rng.randrange(4) for _ in range(rng.randrange(10))]; b=[rng.randrange(4) for _ in range(rng.randrange(10))]
        prev=list(range(len(b)+1))
        for i,x in enumerate(a,1):
            row=[i]
            for j,y in enumerate(b,1): row.append(min(prev[j]+1,row[-1]+1,prev[j-1]+(x!=y)))
            prev=row
        assert edit_distance(a,b)[0]==prev[-1]
