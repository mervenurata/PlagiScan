"""C11 çekirdeğini GCC/Clang ile yerel paylaşımlı kütüphaneye derler."""
import os,sys,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NATIVE=ROOT/'native'
LIB=NATIVE/('plagiscan.dll' if sys.platform=='win32' else 'libplagiscan.dylib' if sys.platform=='darwin' else 'libplagiscan.so')
def build(force=False):
    """Kaynak değişmişse yeniden derle; Windows'ta GCC PATH üzerinde olmalı."""
    sources=list(NATIVE.glob('*.c')); deps=sources+list(NATIVE.glob('*.h'))
    if not force and LIB.exists() and all(p.stat().st_mtime<=LIB.stat().st_mtime for p in deps): return LIB
    compiler=os.environ.get('CC') or shutil.which('gcc') or shutil.which('clang')
    if not compiler: raise RuntimeError('C derleyicisi bulunamadı. Windows: MSYS2 UCRT64 GCC kurup C:\\msys64\\ucrt64\\bin dizinini PATH listesine ekleyin; PyCharm yeniden açılmalı.')
    flags=['-std=c11','-O2','-shared'] if sys.platform!='darwin' else ['-std=c11','-O2','-dynamiclib']
    if sys.platform!='win32': flags+=['-fPIC']
    elif 'gcc' in Path(compiler).name.lower(): flags+=['-static-libgcc']
    tmp=LIB.with_name(LIB.stem+f'.{os.getpid()}'+LIB.suffix)
    try:
        subprocess.run([compiler,*flags,*map(str,sources),'-o',str(tmp)],check=True)
        os.replace(tmp,LIB)
    finally:
        if tmp.exists(): tmp.unlink()
    return LIB
if __name__=='__main__': print(build(force=True))
