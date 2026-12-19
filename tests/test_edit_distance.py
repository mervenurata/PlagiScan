import pytest
from algorithms.edit_distance import edit_distance
@pytest.mark.parametrize('a,b,d',[('a b','a b',0),('a b','c d',2),('a b c','a x c',1),('a b','b a',2),('a b','a x b',1),('a b c','a c',1),('kitap','kitab',1),('','',0),('','a',1),('a a','a',1)])
def test_edit(a,b,d): assert edit_distance(a.split(),b.split())[0]==d
