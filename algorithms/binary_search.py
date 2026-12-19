"""C Binary Search bağlantısı."""
from .native_bridge import prepare_binary
def binary_search_threshold(records,threshold,key=lambda x:x):
    """Azalan dizide eşik ve üzeri kayıtların bitiş indisi."""
    call,decode=prepare_binary(records,threshold,key); return decode(call())
