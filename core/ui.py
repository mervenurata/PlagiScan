"""Sayfalar için ortak Streamlit yardımcıları."""
from pathlib import Path
import streamlit as st
import pandas as pd
from core.file_reader import read_document
from core.similarity_engine import METRICS
ROOT=Path(__file__).resolve().parents[1]
def setup(title):
    st.set_page_config(page_title=f'{title} | PlagiScan',page_icon='🔎',layout='wide')
    st.markdown('<style>'+ (ROOT/'assets/style.css').read_text(encoding='utf-8')+'</style>',unsafe_allow_html=True)
    st.session_state.setdefault('history',[]); st.session_state.setdefault('document_count',0)
    st.sidebar.markdown('## PlagiScan')
    for path, label in [('app.py','Ana Sayfa'),('pages/01_text_comparison.py','İki Metin Karşılaştırma'),('pages/02_document_analysis.py','Çoklu Belge Analizi'),('pages/03_matching_visualization.py','Eşleşen Metinler'),('pages/05_performance_analysis.py','Performans Analizi')]:
        st.sidebar.page_link(path,label=label)
    st.title(title); st.caption('PLAGISCAN  /  BMT317 ALGORİTMALAR')
def options(prefix='opt'):
    with st.expander('Metin ön işleme ayarları',expanded=True):
        c,d,e=st.columns(3); language=c.selectbox('Dil',['tr','en'],format_func=lambda x:'Türkçe' if x=='tr' else 'İngilizce',key=prefix+'lang'); stop=d.checkbox('Stop word temizle',key=prefix+'stop'); stem=e.checkbox('Stemming',key=prefix+'stem')
        st.caption('Türkçe stemming sınırlı ek kırpma; İngilizce Snowball. Stop word listeleri eğitim amaçlı, sınırlıdır.')
    return dict(language=language,remove_stop=stop,stemming=stem)
def input_text(label,key,default=''):
    st.subheader(label); upload=st.file_uploader('TXT, PDF veya DOCX',type=['txt','pdf','docx'],key=key+'file'); manual=st.text_area('Manuel metin',value=default,height=200,key=key+'text'); return upload,manual
def resolve(item):
    upload,manual=item
    return read_document(upload.name,upload.getvalue()) if upload else manual
def show_scores(result):
    for row in result['rows']:
        if row['puan'] is not None:
            st.progress(float(row['puan'])/100,text=f"{row['algoritma']}: %{row['puan']:.2f}")
    st.dataframe(pd.DataFrame(result['rows']).rename(columns={'algoritma':'Algoritma','puan':'Benzerlik (%)','sure_ms':'Süre (ms)','bellek_kib':'C yardımcı bellek (KiB)','durum':'Durum'}),use_container_width=True,hide_index=True)
    st.caption('Süre Python dönüşümlerini de içerir; bellek yalnız C dinamik yardımcı tahsislerinin tepesidir (yığın ve tamponlar hariç).')
    st.caption('LCS/Hirschberg = 200L/(n+m); Edit Distance = 100(1−d/max(n,m)). Boş payda için 0. Ölçüler farklı benzerlik türlerini temsil eder.')
    st.info('Benzerlik oranı kesin bir intihal kararı değildir. Kaynak gösterimi ve bağlam ayrıca incelenmelidir.')
def log(kind,count,summary):
    from datetime import datetime
    st.session_state.document_count+=count; st.session_state.history.append(dict(zaman=datetime.now().isoformat(timespec='seconds'),analiz=kind,belge=count,ozet=summary))
