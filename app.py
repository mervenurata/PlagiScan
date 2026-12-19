import streamlit as st
from core.ui import setup
setup('PlagiScan')
st.markdown('### Plagiarism Detection & Algorithm Analysis')
st.write('Belgeler arasındaki sözcük dizisi benzerliğini ölçün, eşleşmeleri inceleyin ve algoritmaların performanslarını gerçek deneylerle karşılaştırın.')
a,b=st.columns(2); a.metric('Bu oturumda analiz edilen belge',st.session_state.document_count); b.metric('Algoritma sayısı',8)
st.caption('Algoritma çekirdeği: C11 • Arayüz ve veri işleme: Python / Streamlit')
st.subheader('Nasıl çalışır?')
st.markdown('**1. Belge yükle → 2. Ön işle → 3. Algoritmaları çalıştır → 4. Sonuç ve performansı incele**')
for col,items in zip(st.columns(4),[['LCS','Hirschberg'],['Edit Distance','KMP'],['Sliding Window','Binary Search'],['Merge Sort','Quick Sort']]):
    for name in items: col.info(name)
st.subheader('Son analizler (oturum içi)')
if st.session_state.history: st.dataframe(st.session_state.history[-10:],use_container_width=True)
else: st.write('Henüz analiz yapılmadı. Sol menüden iki metin karşılaştırmasını açın.')
st.warning('Benzerlik, intihal hükmü değildir. Belgeler yerel olarak işlenir.')
