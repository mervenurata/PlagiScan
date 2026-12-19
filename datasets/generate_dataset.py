"""Tekrar üretilebilir deney girdileri."""
import random

def text_pair(size,seed=317):
    """Aynı uzunlukta kontrollü değişiklik içeren diziler."""
    rng=random.Random(seed+size); a=[f'w{rng.randrange(100)}' for _ in range(size)]; b=a.copy()
    for i in range(0,size,5): b[i]=f'x{rng.randrange(100)}'
    return a,b

def records(size,seed=317):
    """Sıralama için sentetik sonuç kayıtları."""
    rng=random.Random(seed+size)
    return [{'id':i,'score':rng.randrange(101)} for i in range(size)]

def planted_case():
    """Elle doğrulanmış örtüşen eşleşme konumları."""
    return ['a','b','a','b','a','z'],['x','a','b','a','b','a'],3,{(0,1),(0,3),(1,2),(2,1),(2,3)}
