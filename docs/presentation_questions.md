# Sunum hazırlığı — 31 teknik soru ve cevap

1. **Neden LCS?** Sıra korunmuş fakat bitişik olmak zorunda olmayan ortak kelimeleri optimal bulur.
2. **Alt dizi ve alt metin farkı?** Alt dizide atlama olabilir; alt metinde bitişiklik gerekir. KMP bitişik desen arar.
3. **LCS DP hücresi neyi tutar?** İki öneğin optimal ortak alt dizi uzunluğunu.
4. **LCS geçişi neden doğru?** Son tokenlar eşitse ortak optimal uzunluk çapraz+1; farklıysa en az bir son token dışlanır, üst/sol maksimum alınır.
5. **Geri izleme ne yapar?** DP tablosundan geçerli optimal diziyi kurar; eşitlikte farklı yollar olabilir.
6. **Hirschberg neden daha az bellek?** Tam DP tablosu yerine ileri ve geri tek boyutlu satırları hesaplar, sonra alt aralıkları çözer.
7. **Hirschberg bölme noktası nasıl seçilir?** F[j]+R[m-j] maksimumu, iki optimal parçanın toplamını maksimize eder.
8. **Hirschberg zamanı neden O(nm)?** Her düzeyde toplam DP alanı azalır; geometrik toplam kök alanının sabit katıdır.
9. **Hirschberg bellek hesabı?** O(min(n,m)) satır, O(log(max(n,m))) yığın, O(L) çıktı.
10. **LCS ve Hirschberg çıktıları farklı olabilir mi?** Evet, birden fazla optimal alt dizi vardır; uzunluk ve geçerlilik eşit olmalıdır.
11. **Edit Distance işlemleri?** Ekleme, silme, değiştirme; eşleşme 0, diğerleri 1 maliyetli.
12. **Edit Distance ve LCS aynı puanı mı verir?** Hayır; biri dönüşüm maliyetini, diğeri sıralı ortak token sayısını ölçer.
13. **Puan normalizasyonları?** LCS/Hirschberg 200L/(n+m); Edit 100(1-d/max(n,m)). Boş payda 0.
14. **Neden Merge Sort?** Kararlı, O(k log k) garantili sıralama; eşitlikte sol kayıt önce alınır.
15. **Merge Sort'ta k nedir?** Sıralanan belge sonuç kayıtlarının sayısı, token sayısı değil.
16. **KMP LPS ne işe yarar?** Eşleşme bozulduğunda tekrar sınanması gerekmeyen desen öneklerini atlar.
17. **Örtüşen eşleşme nasıl bulunur?** Tam eşleşme sonrası j=LPS[j-1] yapılır, sıfırlanmaz.
18. **KMP çoklu desen karmaşıklığı?** Her pᵢ için O(n+pᵢ); toplamı ve eşleşme çiftlerinin çıktı maliyeti eklenir.
19. **Sliding Window nasıl çalışır?** Desen boyutunda bir pencereyi her konumda kaydırır ve tokenları karşılaştırır.
20. **Quick Sort nasıl çalışır?** Pivot seçip büyük, eşit ve küçük elemanları ayırır; bölümleri sıralar.
21. **Binary Search nerede kullanılır?** Azalan sıralı sonuçlarda minimum puanın altına düşen ilk konumu O(log k) ile bulur.
22. **Neden süre ve bellek ayrı ölçülür?** Ölçüm işlemleri süreyi etkileyebilir; C malloc/free sayaçları C yardımcı tahsislerini ölçer, Python tracemalloc C heap’i görmez. Beşer tekrar medyan ve uç değerleri görmeyi sağlar.
23. **Precision/recall/F1 nasıl hesaplandı?** Bilinen konum çiftleri ile bulunanlar karşılaştırılır; P=TP/(TP+FP), R=TP/(TP+FN), F1=2PR/(P+R). Bu intihal karar doğruluğu değildir.
24. **Ofsetler nasıl korunuyor?** Her token orijinal başlangıç ve bitişini taşır; HTML escape edilerek işaretlenir. Stop word kaldırılınca aradaki orijinal sözcükler vurgulanabilir.
25. **Neden 50.000 token DP deneyinde yok ve benzerlik neden intihal değil?** 2,5 milyar hücre kaynakları aşabilir; kontrollü boyut seçilir. Kaynak gösterimi, ortak terminoloji ve bağlam puana yansımaz; insan değerlendirmesi gerekir.

26. **Quick Sort en kötü durumda neden O(k²)?** Pivot sürekli aşırı dengesiz bölmeler üretirse her adımda yalnızca az sayıda eleman elenir.
27. **Binary Search sıralama maliyetini içeriyor mu?** Hayır, arama sıralı veri üzerinde ölçülür; ön sıralama ayrı deneydir.
28. **KMP ve Sliding Window ne zaman ayrışır?** Uzun, tekrarlı desenlerde Sliding Window tekrar karşılaştırma yapar, KMP LPS ile bunları azaltır.

29. **Python ile C nasıl haberleşiyor?** ctypes, C paylaşımlı kütüphanesini yükler. Tokenlar ortak tamsayı sözlüğüyle kodlanır; C sonuçlarını tamponlara yazar; Python arayüzde gösterir.
30. **0 KiB neden görünüyor?** Sliding Window, Quick Sort ve Binary Search dinamik C yardımcı heap tahsisi yapmaz; yerel değişken, yığın, giriş/çıkış ve Python belleği hariçtir.
31. **C sürümünde neden daha büyük deney yapılabiliyor?** Düz 4 baytlık int DP tablosu ve derlenmiş döngüler daha düşük maliyetlidir; 50.000 çiftinde tablo yaklaşık 9,31 GiB olduğundan kaynak sınırı uygulanır.

## Canlı sunum akışı
Örnek TXT'leri yükle → puan formüllerini açıkla → KMP ve Sliding Window eşleşmelerini karşılaştır → Merge Sort ve Quick Sort ile aynı belgeleri sırala → Binary Search ile minimum puan filtresini değiştir → gerçek benchmark grafiklerini ve test logunu aç → kısıtlamalar. Öğrenciler kendi implementasyonlarını ve katkılarını anlatmalıdır.

