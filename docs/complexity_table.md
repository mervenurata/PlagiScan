| Algoritma | Zaman | Yardımcı bellek (çıktı hariç) |
|---|---|---|
| LCS | O(nm) | O(nm) DP tablosu |
| Edit Distance | O(nm) | O(nm) DP tablosu |
| Hirschberg | O(nm) | O(min(n,m)) satırlar + O(log(max(n,m))) yığın |
| KMP | O(n+p) | O(p) LPS |
| Sliding Window | O((n−p+1)p) en kötü, p ≤ n | O(1) |
| Merge Sort | O(k log k) | O(k) yardımcı dizi + O(log k) yığın |
| Quick Sort | Ortalama O(k log k), en kötü O(k²) | O(log k) yığın (küçük bölümü önce işle) |
| Binary Search | O(log k) | O(1) |

n,m token sayıları; k belge sonuç kaydı; p desen uzunluğu. Her iki sıralamada Python tarafındaki anahtar ve çıktı indis tamponları O(k) alan kullanır; C yardımcı heap ölçümüne dahil edilmez. KMP ve Sliding Window çıktı konumlarını saklar; p sabit 5 iken ikisi de doğrusal ölçeklenir, fakat uzun ve tekrarlı desenlerde pencere taraması karesel olabilir. Çoklu desen aramalarında her desen maliyeti toplanır, desen gruplama ve eşleşme çiftlerinin çıktı maliyeti eklenir. Binary Search sıralı veri gerektirir; ön sıralama ve sonuçların tabloya aktarılması ayrı maliyetlerdir. Hirschberg çıktı uzunluğu L için O(L) ayrıca gerekir. Boş dizilerde DP tablosu (n+1)(m+1) hücredir.

C ölçümü sadece malloc/free yardımcı tahsislerini kapsar; C yığını teorik karmaşıklıkta ayrıca belirtilir.
