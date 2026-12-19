"""Süre ve C dinamik yardımcı belleği ayrı çalıştırmalarda ölçülür."""
import argparse,csv,json,multiprocessing as mp,platform,statistics,sys,os,subprocess,shutil
from pathlib import Path
from time import perf_counter_ns
from datasets.generate_dataset import text_pair,records,planted_case
from core.similarity_engine import metric,BENCHMARK_MAX_CELLS
from algorithms.kmp import kmp_search
from algorithms.merge_sort import merge_sort
from algorithms.quick_sort import quick_sort
from algorithms.binary_search import binary_search_threshold
from algorithms.sliding_window import sliding_window_search
from core.preprocessing import preprocess
from core.text_highlighter import match_regions
from algorithms.native_bridge import prepare_text,prepare_sort,prepare_binary,reset_peak,peak_bytes,library,checked
ROOT=Path(__file__).resolve().parents[1]
NAMES=['LCS','Edit Distance','Hirschberg','KMP','Sliding Window','Merge Sort','Quick Sort','Binary Search']
RECORD_ALGORITHMS={'Merge Sort','Quick Sort','Binary Search'}
DP_ALGORITHMS=set(NAMES[:3])
def environment():
    """Deney koşulları."""
    import psutil
    cpu=platform.processor() or platform.machine()
    if sys.platform.startswith('linux'):
        try: cpu=next(x.split(':',1)[1].strip() for x in Path('/proc/cpuinfo').read_text().splitlines() if x.startswith('model name'))
        except (OSError,StopIteration): pass
    return dict(os=platform.platform(),cpu=cpu,logical_cpu=os.cpu_count(),ram_gib=round(psutil.virtual_memory().total/1024**3,2),python=platform.python_version(),seed=317,implementation="C11 via ctypes",compiler=compiler_version(),memory="C dynamic workspace bytes; stack, input/output and Python excluded")
def compiler_version():
    compiler=os.environ.get('CC') or shutil.which('gcc') or shutil.which('clang')
    try: return subprocess.check_output([compiler,'--version'],text=True).splitlines()[0]
    except (OSError,TypeError,subprocess.SubprocessError): return 'Bilinmiyor'
def subsequence(seq,source):
    """Alt dizi geçerliliği."""
    j=0
    for item in source:
        if j<len(seq) and seq[j]==item: j+=1
    return j==len(seq)
def quality(method="KMP"):
    """Bilinen token eşleşmeleriyle precision/recall/F1."""
    a,b,g,truth=planted_case(); hits,_=match_regions(preprocess(' '.join(a)),preprocess(' '.join(b)),g,method=method)
    found={(x['a_token'],x['b_token']) for x in hits}; tp=len(found&truth); fp=len(found-truth); fn=len(truth-found)
    p=tp/(tp+fp) if tp+fp else 0; r=tp/(tp+fn) if tp+fn else 0
    return dict(tp=tp,fp=fp,fn=fn,precision=p,recall=r,f1=2*p*r/(p+r) if p+r else 0)
def worker(conn,name,size,repeats,seed):
    """Tek bir deneyin tekrarlarını bağımsız süreçte yürütür."""
    try:
        a,b=text_pair(size,seed) if name not in RECORD_ALGORITHMS else ([],[])
        rec=records(size,seed) if name in RECORD_ALGORITHMS else None
        pattern=b[:min(5,len(b))]
        key=lambda x:(x['score'],-x['id'])
        if name in ('KMP','Sliding Window'): fn,decode=prepare_text(name,b,pattern)
        elif name in ('Merge Sort','Quick Sort'): fn,decode=prepare_sort(name,rec,key)
        elif name=='Binary Search':
            ordered=merge_sort(rec,key=key)
            fn,decode=prepare_binary(ordered,50,key=lambda x:x['score'])
        else: fn,decode=prepare_text(name,a,b)
        # DLL yükleme, token kodlama, çıktı tamponu ve çözümleme zaman dışında.
        checked(fn())  # ısınma
        times=[]; peaks=[]
        for _ in range(repeats):
            reset_peak(); start=perf_counter_ns(); raw=fn(); times.append((perf_counter_ns()-start)/1e6); checked(raw)
        for _ in range(repeats):
            reset_peak(); checked(fn()); peaks.append(peak_bytes()/1024)
        result=decode(raw)
        if name=='LCS':
            seq=result[0]; result=(200*len(seq)/(len(a)+len(b)),seq)
        elif name=='Hirschberg': result=(200*len(result)/(len(a)+len(b)),result)
        elif name=='Edit Distance':
            d=result[0]; result=(100*(1-d/max(len(a),len(b))),d)
        score=length=valid=None
        if name in ['LCS','Hirschberg']:
            score,seq=result; length=len(seq); valid=subsequence(seq,a) and subsequence(seq,b) and length==size-len(range(0,size,5))
        elif name=='Edit Distance':
            score=result[0]; valid=result[1]==len(range(0,size,5))
        elif name in ('Merge Sort','Quick Sort'): valid=all(result[i]['score']>=result[i+1]['score'] and (result[i]['score']!=result[i+1]['score'] or result[i]['id']<result[i+1]['id']) for i in range(len(result)-1)) and {x['id'] for x in result}==set(range(size))
        elif name=='Binary Search': valid=result==sum(x['score']>=50 for x in rec)
        elif name in ('KMP','Sliding Window'): valid=result==[i for i in range(len(b)-len(pattern)+1) if b[i:i+len(pattern)]==pattern]
        conn.send(dict(mean_ms=statistics.mean(times),median_ms=statistics.median(times),min_ms=min(times),max_ms=max(times),peak_kib=max(peaks),score=score,lcs_length=length,valid=valid,time_samples_ms=json.dumps(times),memory_samples_kib=json.dumps(peaks)))
    except Exception as exc: conn.send({'error':str(exc)})
    finally: conn.close()
def run_case(name,size,repeats=5,timeout=45,seed=317):
    """Kaynak sınırı ve zaman aşımıyla deney."""
    row=dict(algorithm=name,size=size,unit='sonuç kaydı' if name in RECORD_ALGORITHMS else 'token',repeats=repeats,seed=seed,status='Tamamlandı')
    if repeats<5: raise ValueError('En az 5 tekrar gerekir.')
    if size<1 or size>50000: return dict(row,status='Atlandı: boyut sınırı')
    if name in DP_ALGORITHMS and (size+1)**2>BENCHMARK_MAX_CELLS:
        reason=('O(nm) süre; 110 milyon hücre iş sınırı' if name=='Hirschberg' else 'O(nm) tablo belleği ve süre; 110 milyon hücre sınırı')
        return dict(row,status='Atlandı: '+reason,dp_cells=(size+1)**2)
    if name in ('LCS','Edit Distance'):
        import psutil
        estimated=(size+1)**2*4
        if estimated>128*1024**2 and estimated>psutil.virtual_memory().available//2:
            return dict(row,status='Atlandı: kullanılabilir RAM sınırı',dp_cells=(size+1)**2)
    try: library()  # derleme ana süreçte; deney süresine dahil değil
    except (OSError,RuntimeError,subprocess.SubprocessError) as exc: return dict(row,status='Başarısız: C çekirdeği yüklenemedi: '+str(exc))
    ctx=mp.get_context('spawn'); parent,child=ctx.Pipe(False); proc=ctx.Process(target=worker,args=(child,name,size,repeats,seed)); proc.start(); child.close()
    try:
        if not parent.poll(timeout): return dict(row,status='Atlandı: zaman aşımı')
        try: result=parent.recv()
        except EOFError: return dict(row,status='Başarısız: süreç kapandı')
        return dict(row,status='Başarısız: '+result['error']) if 'error' in result else dict(row,**result)
    finally:
        parent.close(); proc.join(0.2)
        if proc.is_alive(): proc.terminate(); proc.join()
def run_suite(profile='full',timeout=45):
    """Tam veya hızlı deney profili."""
    for name in NAMES:
        sizes=([100,250,500,1000,5000,10000,50000] if name in DP_ALGORITHMS else [100,1000,5000,10000,50000]) if profile=='full' else [100,1000]
        for size in sizes: yield run_case(name,size,timeout=timeout)
def suite_total(profile):
    """Gösterilecek toplam planlanmış deney sayısı."""
    return 46 if profile=='full' else 16

def save_results(rows,path):
    """CSV ve koşulları içeren JSON kaydeder."""
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for row in rows for k in row))); w.writeheader(); w.writerows(rows)
    path.with_suffix('.json').write_text(json.dumps(dict(environment=environment(),quality=quality(),sliding_window_quality=quality("Sliding Window"),rows=rows),ensure_ascii=False,indent=2),encoding='utf-8')
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--profile',choices=['quick','full'],default='full'); p.add_argument('--timeout',type=int,default=45); p.add_argument('--output'); args=p.parse_args(); rows=[]
    if not args.output: args.output=str(ROOT/'results'/('benchmark.csv' if args.profile=='full' else 'benchmark_quick.csv'))
    for row in run_suite(args.profile,args.timeout):
        rows.append(row); print(row['algorithm'],row['size'],row['status'],flush=True); save_results(rows,args.output)
