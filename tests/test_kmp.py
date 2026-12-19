from algorithms.kmp import build_lps,kmp_search
from core.benchmark import quality
def test_overlap(): assert kmp_search('aaaa','aa')==[0,1,2]
def test_lps(): assert build_lps('ababaca')==[0,0,1,2,3,0,1]
def test_empty(): assert kmp_search('abc','')==[] and kmp_search('','a')==[]
def test_quality(): assert quality()['f1']==1
