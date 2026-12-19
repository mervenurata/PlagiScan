import random
from algorithms.lcs import lcs
from algorithms.hirschberg import hirschberg
from core.benchmark import subsequence
def test_random_and_edge():
    rng=random.Random(317)
    for n in range(15):
        for m in range(15):
            a=[rng.randrange(4) for _ in range(n)]; b=[rng.randrange(4) for _ in range(m)]
            seq=hirschberg(a,b); assert len(seq)==len(lcs(a,b)[0]); assert subsequence(seq,a) and subsequence(seq,b)
def test_long():
    a=list(range(350)); b=a[::2]; assert hirschberg(a,b)==b
