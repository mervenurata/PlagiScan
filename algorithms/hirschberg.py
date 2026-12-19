"""İleri/geri satır ve özyineleme native/hirschberg.c içindedir."""
from .native_bridge import text_call
def hirschberg(a,b):
    """C çekirdeğinden optimal ortak alt diziyi alır."""
    return text_call('Hirschberg',a,b)
