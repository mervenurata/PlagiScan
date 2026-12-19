import pytest
from algorithms.lcs import lcs
@pytest.mark.parametrize('a,b,k',[('a b','a b',2),('a b','c d',0),('a b c','a x c',2),('a b','b a',1),('a b','a x b',2),('a b c','a c',2),('kitap','kitab',0),('ışık çığ','ışık çığ',2),('hello world','hello there',1),('','',0),('a','',0),('a','a',1),('a a a','a a',2)])
def test_lcs(a,b,k):
    seq,dp=lcs(a.split(),b.split(),True); assert len(seq)==k==dp[-1][-1]
