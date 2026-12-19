# Yönergeye uygunluk kontrolü (puan garantisi değildir)
| Kriter | Puan | Dosya/kanıt | Durum |
|---|---:|---|---|
| Problem tanımı ve özgünlük | 10 | project_report.md §§3–4, app.py | Taslak hazır; hoca onayı gerekli |
| Algoritma seçimi ve tasarımı | 20 | native/ ve algorithms/native_bridge.py, algorithm_analysis.md | 8 referans implementasyonu, öğrenci yeniden kodlamalı |
| Farklı yaklaşımların uygulanması | 15 | native/lcs.c, hirschberg.c, merge_sort.c, quick_sort.c, sliding_window.c, binary_search.c | DP, D&C, kayan pencere ve arama; ortak LCS problemi |
| Yazılımın işlevselliği ve doğruluğu | 20 | tests/, pages/, results/test_log.txt | Çekirdek testleri geçti; UI tarayıcı testi bekliyor |
| Karmaşıklık analizi | 10 | complexity_table.md, algorithm_analysis.md | Satır, yığın, çıktı ve çoklu desen dahil |
| Performans karşılaştırmaları | 10 | benchmark.py, benchmark.csv/json, 05_performance_analysis.py | 46 planlanan deney; gerçek/atlanan durumlar CSV’de; yerel tekrar önerilir |
| Proje raporu ve dokümantasyon | 5 | README.md, project_report.md, experiment_results.md | Taslak hazır; öğrenci bilgileri ve yerel ekran görüntüsü eklenecek |
| Sunum ve kodun açıklanması | 10 | presentation_questions.md, 03_matching_visualization.py | Hazırlık materyali; ekip anlatımı ve UI doğrulaması gerekli |
| Toplam | 100 | | Öğretim elemanı değerlendirir |

Zorunlu şartlar: gerçek problem ✓; en az 3 algoritma ✓; en az 2 yaklaşım ✓; aynı alt problem iki yöntemle ✓; Big-O ✓; doğruluk/süre/kalite/ölçek ✓; test ve koşul belgeleme ✓; öğrencilerin temel mantığı kendilerinin kodlaması → henüz bu referans paket tarafından karşılanmış sayılmaz; çalışan uygulama teslimi → Windows ve tarayıcı doğrulaması ekipçe tamamlanmalı.
