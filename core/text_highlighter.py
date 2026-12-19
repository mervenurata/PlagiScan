"""Özgün metin üzerinde KMP eşleşmelerini güvenli işaretler."""
from html import escape
from algorithms.kmp import kmp_search
from algorithms.sliding_window import sliding_window_search

def match_regions(a,b,group=5,max_patterns=200,max_hits=5000,method="KMP"):
    """A'daki benzersiz kelime gruplarını B'de arar; kaynak limitini bildirir."""
    if group<1: raise ValueError('Grup en az 1 olmalıdır')
    av=[t.value for t in a]; bv=[t.value for t in b]; patterns={}; truncated=False
    for i in range(len(av)-group+1):
        p=tuple(av[i:i+group])
        if p not in patterns:
            if len(patterns)>=max_patterns: truncated=True; continue
            patterns[p]=[]
        patterns[p].append(i)
    hits=[]
    for p,starts in patterns.items():
        bs=(kmp_search if method=="KMP" else sliding_window_search)(bv,p)
        for i in starts:
            for j in bs:
                if len(hits)>=max_hits: return hits,True
                hits.append({'a_start':a[i].start,'a_end':a[i+group-1].end,'b_start':b[j].start,'b_end':b[j+group-1].end,'a_token':i,'b_token':j})
    return hits,truncated

def highlight(text,intervals):
    """Çakışan aralıkları birleştirir ve her metin parçasını HTML escape eder."""
    merged=[]
    for start,end in sorted(intervals):
        if merged and start<=merged[-1][1]: merged[-1]=(merged[-1][0],max(end,merged[-1][1]))
        else: merged.append((start,end))
    out=[]; pos=0
    for start,end in merged:
        out.extend([escape(text[pos:start]),'<mark>'+escape(text[start:end])+'</mark>']); pos=end
    out.append(escape(text[pos:]))
    return '<div class="match-text">'+''.join(out)+'</div>'
