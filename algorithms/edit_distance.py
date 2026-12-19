"""C Levenshtein algoritmasının Python arayüzü."""
from .native_bridge import text_call
def edit_distance(a,b,keep_table=False):
    """Birim işlem maliyetli uzaklık ve isteğe bağlı tablo."""
    return text_call('Edit Distance',a,b,keep_table)
