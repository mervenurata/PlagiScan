import streamlit as st
import pandas as pd
from core.ui import setup,options,log
from core.file_reader import read_document
from core.similarity_engine import analyze,METRICS,measure
from algorithms.merge_sort import merge_sort
from algorithms.quick_sort import quick_sort
from algorithms.native_bridge import prepare_binary
setup('Çoklu Belge Analizi')
ref=st.file_uploader('Referans belge',type=['txt','pdf','docx'])
docs=st.file_uploader('Karşılaştırılacak belgeler (en fazla 20)',type=['txt','pdf','docx'],accept_multiple_files=True)
name=st.selectbox('Sıralama metriği',METRICS); method=st.selectbox('Sıralama algoritması',['Merge Sort','Quick Sort']); opts=options('multi')
if st.button('Belgeleri analiz et',type='primary'):
    if not ref or not docs: st.warning('Referans ve en az bir karşılaştırma belgesi yükleyin.')
    elif len(docs)>20: st.error('En fazla 20 belge seçin.')
    else:
        try:
            a=read_document(ref.name,ref.getvalue()); rows=[]; progress=st.progress(0); count=1
            for i,doc in enumerate(docs):
                try:
                    b=read_document(doc.name,doc.getvalue()); row=analyze(a,b,selected=[name],kmp=False,**opts)['rows'][0]; count+=1
                except Exception as exc: row=dict(algoritma=name,puan=None,sure_ms=None,bellek_kib=None,durum=str(exc))
                rows.append(dict(belge=doc.name,sira=i,**row)); progress.progress((i+1)/len(docs))
            # Yükleme sırası ikincil anahtar; iki sıralama da aynı sonucu verir.
            key=lambda r:(r['puan'] if r['puan'] is not None else -1,-r['sira'])
            output,ms,kib=measure(lambda:(merge_sort if method=='Merge Sort' else quick_sort)(rows,key=key))
            st.session_state.multi=output; st.session_state.sort_info=(method,ms,kib); log('Çoklu belge',count,name)
        except Exception as exc: st.error(str(exc))
if 'multi' in st.session_state:
    rows=st.session_state.multi
    method_used,ms,kib=st.session_state.sort_info
    st.caption(f'{method_used} sıralama: {ms:.4f} ms / {kib:.2f} KiB C yardımcı bellek (süre veri dönüşümü dahil)')
    threshold=st.slider('Binary Search: minimum benzerlik (%)',0,100,0)
    search,decode=prepare_binary(rows,threshold,key=lambda r:r['puan'] if r['puan'] is not None else -1)
    raw,search_ms,search_mem=measure(search); end=decode(raw)
    st.caption(f'Binary Search: {end} uygun belge | {search_ms:.4f} ms / {search_mem:.2f} KiB C yardımcı bellek (girdi hazırlama ve tablo hariç)')
    st.dataframe(pd.DataFrame(rows[:end],columns=['belge','algoritma','puan','sure_ms','bellek_kib','durum']),use_container_width=True,hide_index=True)
    df=pd.DataFrame(rows).drop(columns=['sira']); st.subheader('Tüm sonuçlar (atlananlar dahil)'); st.dataframe(df,use_container_width=True,hide_index=True)
    safe=df.copy(); safe['belge']=safe['belge'].map(lambda x:"'"+x if x.startswith(('=','+','-','@','\t','\r')) else x)
    st.download_button('CSV indir (tüm sonuçlar)',safe.to_csv(index=False).encode('utf-8-sig'),'belge_sonuclari.csv','text/csv')
st.caption('Eşit puanlarda yükleme sırası korunur (ikincil anahtar). Binary Search azalan sıralı sonuçlarda eşiğin sınırını bulur.')
