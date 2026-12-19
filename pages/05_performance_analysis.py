import json
import pandas as pd
import plotly.express as px
import streamlit as st
from core.ui import setup,ROOT
from core.benchmark import run_suite,save_results,suite_total

setup('Performans Analizi')
st.caption('Her tamamlanan deney: 5 süre ve 5 ayrı C dinamik yardımcı bellek ölçümü. Girdi/çıktı tamponları, Python dönüşümleri, grafik ve yığın hariçtir. Süre C çağrısı ve ctypes geçişini içerir.')
profile=st.radio('Deney profili',['full','quick'],format_func=lambda x:'Tam (önerilen tüm boyutlar)' if x=='full' else 'Hızlı (100 ve 1.000)')
timeout=st.number_input('Deney başına zaman sınırı (s)',min_value=5,max_value=120,value=45)
path=ROOT/'results'/('benchmark.csv' if profile=='full' else 'benchmark_quick.csv')
if st.button('Gerçek deneyleri çalıştır',type='primary'):
    rows=[]; status=st.empty(); progress=st.progress(0); total=suite_total(profile)
    for row in run_suite(profile,int(timeout)):
        rows.append(row); status.write(f"{row['algorithm']} / {row['size']}: {row['status']}"); progress.progress(len(rows)/total)
    save_results(rows,path)
    st.success('Deney sonuçları kaydedildi.')
if path.with_suffix('.json').exists():
    data=json.loads(path.with_suffix('.json').read_text(encoding='utf-8')); df=pd.DataFrame(data['rows'])
    ok=df[df.status=='Tamamlandı'].copy()
    a,b,c=st.columns(3); a.metric('Planlanan deney',len(df)); b.metric('Tamamlanan',len(ok)); c.metric('Atlanan / başarısız',len(df)-len(ok))
    labels={'algorithm':'Algoritma','size':'Boyut','unit':'Birim','status':'Durum','mean_ms':'Ortalama (ms)','median_ms':'Medyan (ms)','min_ms':'Min (ms)','max_ms':'Maks (ms)','peak_kib':'C yardımcı bellek (KiB)','score':'Benzerlik (%)','valid':'Doğruluk','dp_cells':'DP hücresi'}
    st.subheader('Deney sonuçları')
    st.caption('0 KiB: C heap üzerinde yardımcı tahsis yapılmadı; yığın, girdi/çıktı ve Python belleği bu değere dahil değildir.')
    st.dataframe(df.reindex(columns=list(labels)).rename(columns=labels),use_container_width=True,hide_index=True)
    st.download_button('Deney CSV indir',path.read_bytes(),path.name,'text/csv')
    st.caption('LCS ve Edit Distance için tam DP tablosu, Hirschberg için toplam DP iş yükü sınırı 110.000.000 hücredir. 50.000 token çiftleri bu sınırı aşar; ölçülmemiş süre veya bellek değeri gösterilmez.')
    if not ok.empty:
        groups={'Benzerlik hesaplama':['LCS','Edit Distance','Hirschberg'],'Metin arama':['KMP','Sliding Window'],'Belge sıralama':['Merge Sort','Quick Sort'],'Eşik arama':['Binary Search']}
        selected=st.selectbox('Grafik karşılaştırması',list(groups))
        sub=ok[ok.algorithm.isin(groups[selected])].sort_values('size')
        for metric,title in [('median_ms','Medyan çalışma süresi (ms)'),('peak_kib','C dinamik yardımcı bellek (KiB)'),('score','Benzerlik (%)')]:
            if metric in sub:
                chart=sub.dropna(subset=[metric])
                if not chart.empty:
                    st.plotly_chart(px.line(chart,x='size',y=metric,color='algorithm',markers=True,title=title,log_x=True,labels={'size':'Girdi boyutu','algorithm':'Algoritma'}),use_container_width=True)
        if 'lcs_length' in ok:
            l=ok[ok.algorithm=='LCS']; h=ok[ok.algorithm=='Hirschberg']; compare=l.merge(h,on='size',suffixes=('_lcs','_hirschberg'))
            if not compare.empty:
                compare['uzunluk_esit']=compare.lcs_length_lcs==compare.lcs_length_hirschberg; compare['bellek_orani']=compare.peak_kib_lcs/compare.peak_kib_hirschberg
                st.subheader('LCS / Hirschberg doğruluk ve bellek')
                st.dataframe(compare[['size','lcs_length_lcs','lcs_length_hirschberg','uzunluk_esit','valid_lcs','valid_hirschberg','bellek_orani']],use_container_width=True,hide_index=True)
    st.subheader('Arama doğruluğu (sentetik örnek)')
    st.dataframe(pd.DataFrame([dict(algorithm='KMP',**data['quality']),dict(algorithm='Sliding Window',**data['sliding_window_quality'])]),hide_index=True)
else: st.info('Bu profil için henüz deney kaydı yok. Gerçek deneyleri başlatın.')
st.subheader('Teorik karmaşıklık')
st.markdown((ROOT/'docs'/'complexity_table.md').read_text(encoding='utf-8'))
st.caption('Merge Sort, Quick Sort ve Binary Search girdisi sonuç kaydıdır. Binary Search önceden sıralanmış dizide tek eşik arar; sıralama ve tablo oluşturma ölçüme dahil değildir. KMP ve Sliding Window aynı 5-token desenini arar.')
