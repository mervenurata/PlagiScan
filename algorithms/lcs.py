"""C LCS algoritmasının Python arayüzü (native/lcs.c)."""
from .native_bridge import text_call
def lcs(a,b,keep_table=False):
    """Ortak alt dizi ve isteğe bağlı C DP tablosu."""
    return text_call('LCS',a,b,keep_table)
