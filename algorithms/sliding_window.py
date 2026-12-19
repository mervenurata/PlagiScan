"""C kayan pencere aramasının Python arayüzü."""
from .native_bridge import text_call
def sliding_window_search(text,pattern):
    """Örtüşen eşleşmelerin başlangıç indisleri."""
    return text_call('Sliding Window',text,pattern)
