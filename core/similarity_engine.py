"""Ortak token girdileri ve ayrı zaman/bellek ölçümleri."""
from time import perf_counter_ns
from algorithms.native_bridge import reset_peak,peak_bytes,library
from threading import RLock
from algorithms.lcs import lcs
from algorithms.edit_distance import edit_distance
from algorithms.hirschberg import hirschberg
from core.preprocessing import preprocess,values
from core.text_highlighter import match_regions
LOCK=RLock()
METRICS=['LCS','Edit Distance','Hirschberg']
MAX_CELLS=1_050_000
BENCHMARK_MAX_CELLS=110_000_000
MAX_TOKENS=50_000

def measure(fn):
    """Uçtan uca süre ve C dinamik yardımcı belleğini ayrı çalıştırmada ölçer."""
    with LOCK:
        library()  # DLL yükleme/derleme ilk ölçüme karışmasın.
        start=perf_counter_ns(); result=fn(); elapsed=perf_counter_ns()-start
        reset_peak(); fn(); peak=peak_bytes()
    return result,elapsed/1e6,peak/1024

def metric(name,a,b):
    """Yüzdelik puan ve algoritmaya özel sonuç üretir; boş girdi politikası 0."""
    if name=='LCS': seq,_=lcs(a,b); return (100*2*len(seq)/(len(a)+len(b)) if a or b else 0),seq
    if name=='Hirschberg': seq=hirschberg(a,b); return (100*2*len(seq)/(len(a)+len(b)) if a or b else 0),seq
    if name=='Edit Distance': d,_=edit_distance(a,b); return (100*(1-d/max(len(a),len(b))) if a or b else 0),d
    raise ValueError(name)

def analyze(text_a,text_b,selected=METRICS,language='tr',remove_stop=False,stemming=False,group=5,kmp=True,match_methods=None):
    """İki metni ortak ayarlarla analiz eder ve KMP aralıklarını döndürür."""
    if max(len(text_a),len(text_b))>1_000_000: raise ValueError('Karakter sınırı aşıldı.')
    ta=preprocess(text_a,language,remove_stop,stemming); tb=preprocess(text_b,language,remove_stop,stemming)
    a,b=values(ta),values(tb)
    if max(len(a),len(b))>MAX_TOKENS: raise ValueError('50.000 token sınırı aşıldı.')
    rows=[]; details={}
    for name in selected:
        if (len(a)+1)*(len(b)+1)>MAX_CELLS:
            rows.append(dict(algoritma=name,puan=None,sure_ms=None,bellek_kib=None,durum='Atlandı: DP iş sınırı')); continue
        (score,detail),ms,kib=measure(lambda:metric(name,a,b))
        rows.append(dict(algoritma=name,puan=score,sure_ms=ms,bellek_kib=kib,durum='Tamamlandı')); details[name]=detail
    hits=[]; limited=False
    methods=match_methods if match_methods is not None else (['KMP'] if kmp else [])
    hit_sets={}; limits={}
    for method in methods:
        if method not in ('KMP','Sliding Window'): raise ValueError(method)
        (found,limit),ms,kib=measure(lambda:match_regions(ta,tb,group,method=method))
        hit_sets[method]=found; limits[method]=limit
        rows.append(dict(algoritma=method,puan=None,sure_ms=ms,bellek_kib=kib,durum='Sınırlı tarama' if limit else 'Tamamlandı'))
    if methods: hits=hit_sets[methods[0]]; limited=limits[methods[0]]
    return dict(text_a=text_a,text_b=text_b,rows=rows,details=details,hits=hits,limited=limited,counts=(len(a),len(b)),group=group,settings=dict(language=language,remove_stop=remove_stop,stemming=stemming),hit_sets=hit_sets,limits=limits)
