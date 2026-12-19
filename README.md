# PlagiScan V3 | BMT317 — C algoritmalar + Python arayüz
Gazi Üniversitesi Teknoloji Fakültesi, Bilgisayar Mühendisliği, 2026–2027. Eğitim amaçlı referans proje. Belgeler yerel işlenir; benzerlik intihal kararı değildir.

## Mimari
- `native/*.c`: LCS, Edit Distance, Hirschberg, KMP, Sliding Window, Merge Sort, Quick Sort, Binary Search. Hesaplama döngüleri C11'de, hazır algoritma çağrısı yok.
- `algorithms/*.py`: ctypes çağrı köprüleri. Unicode tokenlar ortak sözlükle tamsayıya çevrilir; C sonuçları Python'a geri aktarılır. Sıralama anahtarları sayısal puan ve isteğe bağlı ikinci anahtardır.
- `core/`, `pages/`, `app.py`: Python ön işleme, dosya okuma, analiz yönetimi, ölçüm ve Streamlit arayüzü. V2'deki beş sayfa korunur.

## Windows / PyCharm kurulumu
1. ZIP'i ayrı klasöre çıkar; `app.py` içeren `plagiarism_detection_system` klasörünü PyCharm Open ile aç. Python 3.11–3.13 64-bit önerilir. Yeni interpreter için gerekirse terminalde `py -0p` ile kurulu sürümü bul ve `py -3.13 -m venv .venv` (kendi sürümünü kullan) çalıştır. PyCharm Settings > Python Interpreter > Add Local Interpreter > Existing ile `.venv\Scripts\python.exe` seç.
2. C derleyicisi gereklidir. Windows için [MSYS2](https://www.msys2.org/) kur. MSYS2 UCRT64 terminalini aç ve güncelleme komutlarını çalıştır:

```bash
pacman -Syu
# Terminalin yeniden açılması istenirse UCRT64'ü tekrar aç ve pacman -Syu çalıştır.
pacman -S --needed mingw-w64-ucrt-x86_64-gcc
```

Windows Ortam Değişkenleri > kullanıcı Path > Yeni: `C:\msys64\ucrt64\bin` (MSYS2 farklı yere kurulmuşsa yolu uyarla). PyCharm'ı tamamen kapatıp yeniden aç. Normal PyCharm PowerShell terminalinde `gcc --version` çalışmalı. Derleyici zaten kuruluysa bu adımı atla; Python ve derleyici mimarileri aynı olmalı (64-bit).
3. PyCharm terminalinde proje kökünde:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build_native.py
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Sanal ortam etkinse kısaca `python -m pip install -r requirements.txt`, `python build_native.py`, `python -m streamlit run app.py` kullan. C kaynakları `native/plagiscan.dll` olarak derlenir; DLL pakette hazır bulunmaz, yerel derlenir. Alternatif: `run_local.py` sağ tık → Run; otomatik derler ve yerel Streamlit başlatır. Kütüphane yoksa ilk algoritma çağrısı da derlemeyi dener. C kaynaklarını değiştirdiğinde uygulamayı durdur, `python build_native.py` ile yeniden derle ve yeniden başlat (Windows açık DLL üzerine yazılamaz).

Linux/macOS: GCC veya Clang kurulu olmalı; `python build_native.py` ile `.so`/`.dylib` üretilir. `CC` ortam değişkeni ile derleyici seçilebilir. Arayüz adresi `http://localhost:8501`; durdurmak için Ctrl+C. İlk bağımlılık/derleyici kurulumu internet gerektirebilir, analizler sonrasında çevrimdışı çalışır.

## Test ve deney
```powershell
python -m pytest
python -m core.benchmark --profile full --timeout 45
```
Hızlı deney: `python -m core.benchmark --profile quick --output results/benchmark_quick.csv`. Tam ve hızlı arayüz sonuçları ayrı dosyalarda. 46 planlı deney, her tamamlananda 5 süre ve ayrı 5 C heap ölçümü. C derleme, girdi/çıktı tamponu hazırlama, sonuç çözme ve grafik maliyetleri zaman ölçümü dışında; ctypes çağrısı ve küçük bellek sayacı maliyeti dahil. `native/memory.c` malloc/free boyutlarını sayar; Python `tracemalloc` C heap'i göremediği için kullanılmaz. Ölçüm C dinamik yardımcı belleği; çıktı, girdi, yığın, allocator ek yükü, Python tahsisleri ve RSS dahil değildir. 0 KiB, heap yardımcı tahsisi olmadığını ifade eder; toplam bellek sıfır değildir. Arayüzde iki metin ve sıralama süreleri Python veri dönüşümünü de içerir, Binary Search süre ölçümü hazır C dizisi üzerinden yapılır. Ölçümler doğrudan kıyaslanmamalıdır.

Tam DP deney iş sınırı 110 milyon hücre (10.000 çiftine izin verir; klasik DP yaklaşık 382 MiB C tablo). 50.000 çiftinde 2,5 milyar hücre, yaklaşık 9,31 GiB klasik C tablo ve Hirschberg'de yüksek işlem maliyeti sebebiyle atlanır. İnteraktif güvenlik sınırı V2 gibi 1.050.000 hücredir. Klasik DP tablosu 128 MiB üzerindeyse kullanılabilir RAM’in yarısından fazlası gerektiğinde deney ayrıca atlanır. Her deney bağımsız süreçte, 45 s varsayılan zaman aşımıyla yürür. Binary Search önceden sıralanmış kayıtlar üzerinde arama yapar. KMP/Sliding Window aynı tek 5-token deseninde ölçülür; arayüz çok desenli taraması farklı iş yüküdür.

## Sayfalar ve sınırlar
Ana Sayfa, İki Metin Karşılaştırma, Çoklu Belge Analizi, Eşleşen Metinler, Performans Analizi. Jaccard, algoritma bilgi/görselleştirme sayfaları yok. Deploy ve üç nokta CSS ile gizli, deney koşulları yalnız JSON ve raporda. Yerel Streamlit tarayıcıda açılır. 10 MB dosya, 200 PDF sayfası, 50 MB açılmış DOCX, 1 milyon karakter, 50.000 token, 20 belge, 200 desen ve 5.000 eşleşme çifti sınırları korunur. OCR yok; Türkçe stemming sınırlı; İngilizce Snowball. HTML escape ve özgün ofsetler korunur. Benzerlik kesin intihal kararı değildir.

## Öğrenci çalışması ve doğrulama
Bu paket eğitim amaçlı referans çözümdür; öğrenciler C algoritmalarını anlayıp kendi kodlarını geliştirmeli, destek kullanımını ders kurallarına göre belgelemelidir. `docs/` içindeki rapor, pseudocode, teknik sorular ve deney sonuçlarını inceleyin. Linux GCC ile derleme ve otomatik testler yapıldı; Windows DLL ve Streamlit tarayıcı testi bu ortamda doğrulanmadı. Kendi makinenizde derleme ve deneyleri tekrarlayın.
