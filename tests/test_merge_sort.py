from algorithms.merge_sort import merge_sort
from datasets.generate_dataset import records
def test_stable():
    a=[('a',2),('b',1),('c',2),('d',3)]; assert merge_sort(a,key=lambda x:x[1])==[a[3],a[0],a[2],a[1]]
def test_large():
    a=records(50000); assert merge_sort(a,key=lambda x:x['score'])==sorted(a,key=lambda x:-x['score']); assert merge_sort([])==[]
