"""C üç yönlü Quick Sort bağlantısı."""
from .native_bridge import prepare_sort
def quick_sort(records,key=lambda x:x):
    """Girdiyi değiştirmeden azalan sıralama yapar."""
    call,decode=prepare_sort('Quick Sort',records,key); return decode(call())
