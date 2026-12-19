"""C KMP ve LPS fonksiyonlarına bağlantı."""
from .native_bridge import text_call,encode,library,I,checked
def build_lps(pattern):
    """C ile önek-sonek tablosu üretir."""
    p,_,_=encode(pattern,[]); out=(I*len(p))(); checked(library().lps_c(p,len(p),out)); return list(out)
def kmp_search(text,pattern):
    """Örtüşen eşleşmelerin başlangıç indisleri."""
    return text_call('KMP',text,pattern)
