import streamlit as st
import pandas as pd
from core.ui import setup,show_scores
from core.text_highlighter import highlight
setup('Eşleşen Metinlerin Görselleştirilmesi')
if 'last_result' not in st.session_state: st.info('Önce iki metin karşılaştırması yapın.'); st.stop()
r=st.session_state.last_result
methods=list(r['hit_sets']); method=st.selectbox('Eşleşme algoritması',methods) if methods else None
hits=r['hit_sets'].get(method,[]); a,b=st.columns(2)
with a: st.subheader('Referans'); st.markdown(highlight(r['text_a'],[(x['a_start'],x['a_end']) for x in hits]),unsafe_allow_html=True)
with b: st.subheader('Karşılaştırılan'); st.markdown(highlight(r['text_b'],[(x['b_start'],x['b_end']) for x in hits]),unsafe_allow_html=True)
st.caption('Eşleşmeler normalleştirilmiş token düzeyindedir; stop word/stemming açıksa orijinal metinde birebir sözcük eşitliği anlamına gelmeyebilir. Aralıklar sıfır tabanlı, bitiş hariç Unicode karakter indisleridir.')
if r['limits'].get(method,False): st.warning('200 benzersiz desen / 5000 eşleşme sınırı nedeniyle sonuçlar eksik olabilir.')
if hits: st.dataframe(pd.DataFrame(hits),use_container_width=True,hide_index=True)
else: st.write('Kaydedilmiş eşleşme yok.')
show_scores(r)
