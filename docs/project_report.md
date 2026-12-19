# PlagiScan — BMT317 dönem projesi rapor taslağı
Gazi Üniversitesi Teknoloji Fakültesi Bilgisayar Mühendisliği Bölümü • 2026–2027

Öğrenciler: [Ad soyad / öğrenci numaraları] • Öğretim elemanı: Doç. Dr. Adem Tekerek

## 1. Özet
PlagiScan, belge çiftlerini kelime bazlı benzerlik ölçüleri ile değerlendirir. Sekiz algoritmanın farklı tasarım yaklaşımlarını uygulayan sistem özellikle LCS ve Hirschberg'in optimal uzunluk eşitliğini ve süre/bellek farklarını deneysel olarak inceler. Çıktılar intihal hükmü değil inceleme desteğidir.
## 2. Giriş
Akademik belgelerde ortak bölümlerin belirlenmesi zaman alabilir. Dizi benzerliği ve tam desen araması farklı özellikleri ölçer; tek bir yüzdelik puanın bütün bağlamı kapsaması beklenmez.
## 3. Problem tanımı
A ve B token dizileri verildiğinde optimal ortak alt dizi, minimum düzenleme maliyeti, tam token eşleşmelerini hesaplamak; bir referans karşısında belge kayıtlarını sıralamak ve eşik üzerinden aramak.
## 4. Projenin amacı ve özgün değeri
Yönergedeki örnek proje genişletilerek yerel belge okuma, KMP ve Sliding Window ile konumlu renklendirme, iki sıralama yöntemi, Binary Search filtreleme ve karşılaştırmalı deney eklenmiştir. Algoritmaların kendileri yeni değildir.
## 5. Kullanılan teknolojiler
C11 temel algoritmalar; GCC/Clang yerel derleme; Python ctypes ile C çağrısı ve veri hazırlama; Streamlit arayüz; Pandas tablo; Plotly grafik; PyMuPDF ve python-docx metin çıkarma; perf_counter_ns süre; C malloc/free sayaçları ile dinamik yardımcı bellek; pytest test; psutil makine RAM bilgisi; NLTK Snowball İngilizce stemming. Yardımcı kütüphaneler çekirdek algoritmaları gerçekleştirmez.
## 6. Sistem mimarisi
app.py ve pages → core/file_reader.py → core/preprocessing.py → core/similarity_engine.py → algorithms/native_bridge.py → native/*.c (DLL/SO) → Python sonuçları → arayüz. core/benchmark.py bağımsız süreçlerde ölçer; results CSV/JSON saklar. Oturum geçmişi geçicidir.
## 7. Veri yapıları
Python token listeleri, C int dizileri ve düz DP tablosu, C Key yapısı, tuple desen anahtarı, dict desen-konum ve sonuç kayıtları, Token dataclass orijinal aralıklar, özyineleme yığını Hirschberg ve Merge Sort için kullanılır.
## 8. Metin ön işleme
Unicode normalizasyonu, Türkçe I/İ dönüşümü, casefold, noktalama/boşluk ayrımı, isteğe bağlı stop word ve stemming. Karakter ofseti orijinal metinden kaydedilir. Aynı ayarlar çiftin her algoritmasına uygulanır. Stemming ve stop word listesi sınırlıdır.
## 9. Kullanılan algoritmalar
LCS ve Hirschberg ortak alt diziyi; Edit Distance dönüşüm maliyetini; KMP ve Sliding Window tam token desen konumlarını; Merge Sort ve Quick Sort sonuç sırasını; Binary Search minimum benzerlik eşiğinin sınırını hesaplar. Ayrıntı: algorithm_analysis.md.
## 10. Algoritmaların pseudocode'ları
algorithm_analysis.md içinde her algoritmanın bağımsız pseudocode'u, temel durumları, geçişleri ve öğrenci uygulama görevleri yer alır. Son teslimde ekip kendi kodunu bu pseudocode ile ilişkilendirmelidir.
## 11. Algoritma tasarım yaklaşımları
Dinamik programlama, böl ve yönet, kayan pencere, desen arama ve ikili arama. LCS ve Hirschberg aynı optimizasyon problemini çözer; diğer metrikler farklı problemleri ölçer.
## 12. Big-O zaman ve bellek karmaşıklığı analizi
complexity_table.md tablosu ve algorithm_analysis.md gerekçeleri rapora eklenmelidir. Hirschberg satır, yığın ve çıktı maliyetleri ayrı; KMP tek/çoklu desen ayrı; Sliding Window desen uzunluğuna bağlıdır; Quick Sort kötü durum süresi ve Binary Search ön sıralama şartı belirtilir.
## 13. Deneysel çalışma yöntemi
Seed 317; her uzunluk için aynı A/B; her beşinci konumda kontrollü değişiklik. Her algoritma için beş zaman ve ayrı beş bellek çalıştırması. Ortalama, medyan, min, max, tepe kaydedilir. Girdi/çıktı tamponları, kodlama, sonuç çözme ve grafik dışarıda; ctypes geçişi dahil. C malloc/free yardımcı tahsis tepe değeri ölçülür; Python, yığın ve RSS değildir. 0 KiB heap tahsisi olmadığını gösterir. Her algoritma için 100/1000/5000/10000/50000 planlanır; DP için ayrıca 250/500 kullanılır. Kaynak sınırı aşan DP girdileri gerekçeli atlanır. Merge Sort, Quick Sort ve Binary Search ölçüsü belge sonuç kaydıdır. Süre sınırı 45 s/deney; 110 milyon hücre deney sınırı; etkileşimli kullanımda 1.050.000 hücre. Deney koşulları JSON'da.
## 14. Test senaryoları
Aynı/farklı/kısmi, yeniden sıralama, ekleme/silme, yazım, Türkçe/İngilizce, boş/tek/tekrar, KMP örtüşme, Merge Sort kararlılık, büyük veri, hatalı belge, HTML escape ve ofset testleri. tests/ klasörü ve results/test_log.txt.
## 15. Doğruluk analizi
LCS/Hirschberg uzunluk eşitliği ve iki kaynakta geçerli alt dizi oluşu kontrol edilir. KMP ve Sliding Window bilinen konumlar ve doğrudan tarama ile; Merge Sort ve Quick Sort sıralama ve kayıt koruma ile; Binary Search doğrusal eşik sayımı ile doğrulanır. KMP ve Sliding Window precision, recall ve F1 yalnızca tanımlı sentetik konum çiftlerine aittir; intihal sınıflandırma başarısı değildir.
## 16. Performans karşılaştırmaları
Gerçek ölçümler experiment_results.md ve results/benchmark.csv'de. Dashboard medyan süre, tepe bellek ve puan grafikleri oluşturur. Kendi bilgisayarında yeniden ölçüm ve grafik ekran görüntüleri teslimden önce eklenmelidir.
## 17. Çözüm kalitesi
LCS ve Hirschberg optimal LCS uzunluğu verir. Edit Distance birim maliyetli optimal dönüşümdür. Merge Sort kararlı, Quick Sort bileşik anahtarla eşitlik sırasını korur; KMP ve Sliding Window tek desende eksiksizdir (arayüz limitleri hariç); Binary Search sıralı sonuçlarda eşik sınırını tam bulur. LCS/Hirschberg optimal uzaklık, uzunluk farkı olarak sıfır doğrulanır. Farklı puanlar arasında doğrudan optimalite sıralaması yapılamaz.
## 18. Ölçeklenebilirlik
DP hücre sayısı çarpımsal büyür, Hirschberg zaman maliyetini düşürmez ama yardımcı tablo belleğini azaltır. KMP ve Sliding Window sabit desen boyunda doğrusal, Merge Sort ve Quick Sort tipik k log k (Quick Sort kötü durumda k²), Binary Search log k. Ölçüm aralıkları farklı olduğundan kayıt/token grafiklerini ayır.
## 19. Sistem kısıtlamaları
Anlamsal benzerlik ve çeviri tespiti yok; OCR yok; stop word ve Türkçe stemming sınırlı; kelime düzeyinde yazım hatası bir değiştirme; Arama ilk 200 desen/5000 çift; dosya/DP limitleri; örnek sentetik veri gerçek akademik veri temsil etmez; arayüz tarayıcı testi bu ortamda doğrulanmamış.
## 20. Sonuç ve değerlendirme
Deneyler LCS ve Hirschberg'in aynı optimal uzunluğu farklı bellek maliyetleriyle ürettiğini göstermektedir. Kullanıcı kararları bağlam incelemesi gerektirir. Öğrencilerin algoritmaları yeniden kodlaması, ölçümü tekrarlaması ve Windows arayüzünü doğrulaması gerekir.
## 21. Gelecekte yapılabilecek geliştirmeler
Türkçe morfolojik çözümleyici, OCR, çok desenli arama (Aho–Corasick), gerçek izinli anonimleştirilmiş belge veri kümesi, karakter düzeyinde edit distance, rolling-row uzaklık ve ölçekleme deneyleri.
## 22. Kaynakça
- Tekerek, A. (2026–2027). BMT317 Algoritmalar Dönem Projesi Yönergesi, Gazi Üniversitesi.
- Hirschberg, D. S. (1975). A linear space algorithm for computing maximal common subsequences. Communications of the ACM, 18(6), 341–343. DOI: 10.1145/360825.360861.
- Knuth, D. E., Morris, J. H., Pratt, V. R. (1977). Fast pattern matching in strings. SIAM Journal on Computing, 6(2), 323–350. DOI: 10.1137/0206024.
- Cormen, Leiserson, Rivest, Stein (2022). Introduction to Algorithms, 4th ed., MIT Press.
- Python belgeleri: https://docs.python.org/3/library/ctypes.html ve https://docs.python.org/3/library/time.html
- Streamlit belgeleri: https://docs.streamlit.io/ (kurulum ve API referansı).
