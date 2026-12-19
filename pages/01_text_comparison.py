import streamlit as st
from core.ui import setup,input_text,resolve,options,show_scores,log
from core.similarity_engine import analyze,METRICS
setup('İki Metin Karşılaştırma')
c,d=st.columns(2)
with c: a=input_text('Referans metin','a','Yapay zeka modern eğitim ve teknolojiyi dönüştürüyor.')
with d: b=input_text('Karşılaştırılan metin','b','Yapay zeka modern eğitim ve sanayiyi dönüştürüyor.')
opts=options('pair'); selected=st.multiselect('Benzerlik algoritmaları',METRICS,default=METRICS); methods=st.multiselect('Eşleşme algoritmaları',['KMP','Sliding Window'],default=['KMP','Sliding Window']); group=st.slider('Eşleşme grubu (token)',1,12,3)
if st.button('Analizi başlat',type='primary'):
    try:
        with st.spinner('Algoritmalar çalışıyor…'):
            result=analyze(resolve(a),resolve(b),selected=selected,match_methods=methods,group=group,**opts)
        st.session_state['last_result']=result; log('İki metin',2,str(result['counts'])+' token')
    except Exception as exc: st.error(str(exc))
if 'last_result' in st.session_state:
    r=st.session_state.last_result; st.caption(f"Son tamamlanan analiz: {r['counts']} token; ayarlar: {r['settings']}"); show_scores(r)
    for name,val in r['details'].items():
        with st.expander(name+' ayrıntıları'):
            if name=='Edit Distance': st.write(f'Minimum işlem: {val}')
            else: st.write(f'Ortak alt dizi uzunluğu: {len(val)}'); st.write(' '.join(val[:200]))
    for method,hits in r['hit_sets'].items():
        st.write(f"{method}: {len(hits)} eşleşme çifti. {'Tarama sınırına ulaşıldı.' if r['limits'][method] else ''}")
    if len(r['hit_sets'])==2: st.info('İki arama yönteminin konumları aynı: '+('Evet' if r['hit_sets']['KMP']==r['hit_sets']['Sliding Window'] else 'Hayır'))
    st.page_link('pages/03_matching_visualization.py',label='Eşleşmeleri yan yana incele')
