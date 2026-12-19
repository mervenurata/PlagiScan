"""C kararlı Merge Sort bağlantısı."""
from .native_bridge import prepare_sort
def merge_sort(records,key=lambda x:x):
    """Girdiyi değiştirmeden azalan sıralama yapar."""
    call,decode=prepare_sort('Merge Sort',records,key); return decode(call())
