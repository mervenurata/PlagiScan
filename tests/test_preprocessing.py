from core.preprocessing import preprocess,values
from core.text_highlighter import highlight,match_regions
def test_turkish():
    s='  IŞIK, İSTANBUL! ve çığ.'; t=preprocess(s,'tr',True); assert values(t)==['ışık','istanbul','çığ']; assert s[t[1].start:t[1].end]=='İSTANBUL'
def test_english(): assert values(preprocess('The CAT and dog','en',True))==['cat','dog']
def test_offsets():
    a='A, ve B!'; b='a b'; hits,_=match_regions(preprocess(a,'tr',True),preprocess(b),2); assert a[hits[0]['a_start']:hits[0]['a_end']]=='A, ve B'
def test_escape(): assert '&lt;script&gt;' in highlight('<script>',[(0,8)]) and '<script>' not in highlight('<script>',[(0,8)])
def test_stem(): assert values(preprocess('kitaplar','tr',False,True))==['kitap']
