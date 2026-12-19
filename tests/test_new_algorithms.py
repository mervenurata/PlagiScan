import random
import pytest
from algorithms.sliding_window import sliding_window_search
from algorithms.kmp import kmp_search
from algorithms.quick_sort import quick_sort
from algorithms.merge_sort import merge_sort
from algorithms.binary_search import binary_search_threshold
from core.similarity_engine import analyze
from core.benchmark import quality,run_case,suite_total

@pytest.mark.parametrize('text,pattern,expected',[('aaaa','aa',[0,1,2]),('abc','',[]),('','a',[]),('abc','abcd',[]),('ışıkışık','ışık',[0,4]),('abc','x',[])])
def test_window(text,pattern,expected):
    assert sliding_window_search(text,pattern)==kmp_search(text,pattern)==expected

def test_window_random():
    r=random.Random(317)
    for _ in range(100):
        a=[r.randrange(3) for _ in range(r.randrange(50))]; b=[r.randrange(3) for _ in range(r.randrange(10))]
        assert sliding_window_search(a,b)==kmp_search(a,b)

@pytest.mark.parametrize('a',[[],[1],[2,1,2,0],list(range(100)),list(range(100,0,-1)),[4]*50000])
def test_quick_sort(a):
    assert quick_sort(a)==sorted(a,reverse=True)

def test_sort_same_records():
    r=random.Random(317); a=[(r.randrange(101),-i) for i in range(50000)]
    assert quick_sort(a)==merge_sort(a)==sorted(a,reverse=True)

@pytest.mark.parametrize('threshold,end',[(101,0),(100,1),(80,3),(79,3),(0,4),(-2,5)])
def test_binary(threshold,end):
    assert binary_search_threshold([100,80,80,0,-1],threshold)==end

def test_binary_empty(): assert binary_search_threshold([],50)==0

def test_binary_long():
    a=list(range(49999,-1,-1)); assert binary_search_threshold(a,10000)==40000

def test_methods():
    r=analyze('a b a b a z','x a b a b a',group=3,match_methods=['KMP','Sliding Window'])
    assert r['hit_sets']['KMP']==r['hit_sets']['Sliding Window']; assert quality('Sliding Window')['f1']==1

def test_resource_skip():
    for a in ('LCS','Edit Distance','Hirschberg'):
        assert run_case(a,50000)['status'].startswith('Atlandı')
    assert suite_total('full')==46
