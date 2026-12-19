# Gerçek deney sonuçları — V3 C çekirdeği

Planlanan 46, tamamlanan 43, atlanan 3. Doğruluk kontrolleri 43/43. Her tamamlanan deneyde 5 ayrı süre ve 5 ayrı C yardımcı bellek ölçümü; 1 ısınma çağrısı. Seed 317.

## Deney koşulları (arayüzde gösterilmez)

- os: Linux-6.18.64-x86_64-with-glibc2.41
- cpu: AMD EPYC 9V74 80-Core Processor
- logical_cpu: 5
- ram_gib: 5.81
- python: 3.13.5
- seed: 317
- implementation: C11 via ctypes
- compiler: gcc (Debian 14.2.0-19) 14.2.0
- memory: C dynamic workspace bytes; stack, input/output and Python excluded

Süre yalnız hazırlanmış C çağrısını ve ctypes geçişini içerir. Kodlama, çıktı tamponu, sonuç çözme ve grafik dışarıdadır. Bellek, malloc/free ile izlenen C dinamik yardımcı tahsislerinin tepesidir. Yığın, Python, girdi/çıktı, RSS ve allocator üstverisi hariç. 0 KiB toplam belleğin sıfır olduğu anlamına gelmez. Küçük bellek sayacı maliyeti C zaman ölçümünde de bulunur.

| Algoritma | Boyut | Birim | Ortalama ms | Medyan ms | Min ms | Maks ms | C heap KiB | Durum |
|---|---:|---|---:|---:|---:|---:|---:|---|
| LCS | 100 | token | 0.013518 | 0.013289 | 0.012879 | 0.014672 | 39.847656 | Tamamlandı |
| LCS | 250 | token | 0.048578 | 0.048101 | 0.047730 | 0.050204 | 246.097656 | Tamamlandı |
| LCS | 500 | token | 0.215415 | 0.216510 | 0.190592 | 0.256960 | 980.472656 | Tamamlandı |
| LCS | 1000 | token | 1.101986 | 0.945178 | 0.904819 | 1.737821 | 3914.066406 | Tamamlandı |
| LCS | 5000 | token | 54.560494 | 52.323545 | 50.047889 | 63.419871 | 97695.316406 | Tamamlandı |
| LCS | 10000 | token | 234.391645 | 228.649093 | 225.707837 | 247.832381 | 390703.128906 | Tamamlandı |
| LCS | 50000 | token | — | — | — | — | — | Atlandı: O(nm) tablo belleği ve süre; 110 milyon hücre sınırı |
| Edit Distance | 100 | token | 0.011212 | 0.010956 | 0.010736 | 0.012268 | 39.847656 | Tamamlandı |
| Edit Distance | 250 | token | 0.083103 | 0.073569 | 0.064064 | 0.129812 | 246.097656 | Tamamlandı |
| Edit Distance | 500 | token | 0.266108 | 0.248667 | 0.245473 | 0.340914 | 980.472656 | Tamamlandı |
| Edit Distance | 1000 | token | 1.273133 | 1.008672 | 0.990425 | 1.829305 | 3914.066406 | Tamamlandı |
| Edit Distance | 5000 | token | 58.286841 | 58.863824 | 55.660707 | 59.230346 | 97695.316406 | Tamamlandı |
| Edit Distance | 10000 | token | 252.691650 | 257.710899 | 226.128151 | 270.196016 | 390703.128906 | Tamamlandı |
| Edit Distance | 50000 | token | — | — | — | — | — | Atlandı: O(nm) tablo belleği ve süre; 110 milyon hücre sınırı |
| Hirschberg | 100 | token | 0.023771 | 0.023484 | 0.022844 | 0.024716 | 0.789062 | Tamamlandı |
| Hirschberg | 250 | token | 0.123519 | 0.114740 | 0.114399 | 0.157563 | 1.960938 | Tamamlandı |
| Hirschberg | 500 | token | 0.440101 | 0.430307 | 0.409095 | 0.515102 | 3.914062 | Tamamlandı |
| Hirschberg | 1000 | token | 1.680107 | 1.657361 | 1.606566 | 1.752131 | 7.820312 | Tamamlandı |
| Hirschberg | 5000 | token | 40.280945 | 39.866856 | 39.600783 | 41.688010 | 39.070312 | Tamamlandı |
| Hirschberg | 10000 | token | 198.143432 | 197.094202 | 189.640171 | 206.190300 | 78.132812 | Tamamlandı |
| Hirschberg | 50000 | token | — | — | — | — | — | Atlandı: O(nm) süre; 110 milyon hücre iş sınırı |
| KMP | 100 | token | 0.001410 | 0.001212 | 0.001002 | 0.002314 | 0.019531 | Tamamlandı |
| KMP | 1000 | token | 0.001678 | 0.001472 | 0.001212 | 0.002593 | 0.019531 | Tamamlandı |
| KMP | 5000 | token | 0.002870 | 0.002684 | 0.002394 | 0.003816 | 0.019531 | Tamamlandı |
| KMP | 10000 | token | 0.004499 | 0.004246 | 0.004117 | 0.005388 | 0.019531 | Tamamlandı |
| KMP | 50000 | token | 0.016434 | 0.016104 | 0.015623 | 0.018257 | 0.019531 | Tamamlandı |
| Sliding Window | 100 | token | 0.001434 | 0.001212 | 0.001011 | 0.002233 | 0.000000 | Tamamlandı |
| Sliding Window | 1000 | token | 0.001927 | 0.001732 | 0.001472 | 0.002885 | 0.000000 | Tamamlandı |
| Sliding Window | 5000 | token | 0.004651 | 0.003955 | 0.003656 | 0.006340 | 0.000000 | Tamamlandı |
| Sliding Window | 10000 | token | 0.007591 | 0.006820 | 0.006580 | 0.010786 | 0.000000 | Tamamlandı |
| Sliding Window | 50000 | token | 0.031971 | 0.029023 | 0.028783 | 0.043605 | 0.000000 | Tamamlandı |
| Merge Sort | 100 | sonuç kaydı | 0.003249 | 0.002594 | 0.002304 | 0.005749 | 0.390625 | Tamamlandı |
| Merge Sort | 1000 | sonuç kaydı | 0.160051 | 0.029174 | 0.023815 | 0.679204 | 3.906250 | Tamamlandı |
| Merge Sort | 5000 | sonuç kaydı | 0.372264 | 0.339098 | 0.300071 | 0.483760 | 19.531250 | Tamamlandı |
| Merge Sort | 10000 | sonuç kaydı | 0.786520 | 0.776189 | 0.743311 | 0.851900 | 39.062500 | Tamamlandı |
| Merge Sort | 50000 | sonuç kaydı | 4.331828 | 4.300542 | 4.195489 | 4.550839 | 195.312500 | Tamamlandı |
| Quick Sort | 100 | sonuç kaydı | 0.002948 | 0.002293 | 0.001983 | 0.005438 | 0.000000 | Tamamlandı |
| Quick Sort | 1000 | sonuç kaydı | 0.030084 | 0.022793 | 0.020851 | 0.055422 | 0.000000 | Tamamlandı |
| Quick Sort | 5000 | sonuç kaydı | 0.550502 | 0.541501 | 0.478207 | 0.610984 | 0.000000 | Tamamlandı |
| Quick Sort | 10000 | sonuç kaydı | 1.237496 | 1.241136 | 1.108600 | 1.313172 | 0.000000 | Tamamlandı |
| Quick Sort | 50000 | sonuç kaydı | 7.322551 | 7.482427 | 6.852485 | 7.736373 | 0.000000 | Tamamlandı |
| Binary Search | 100 | sonuç kaydı | 0.001140 | 0.000861 | 0.000661 | 0.002123 | 0.000000 | Tamamlandı |
| Binary Search | 1000 | sonuç kaydı | 0.001162 | 0.000861 | 0.000651 | 0.002334 | 0.000000 | Tamamlandı |
| Binary Search | 5000 | sonuç kaydı | 0.001608 | 0.000992 | 0.000681 | 0.004086 | 0.000000 | Tamamlandı |
| Binary Search | 10000 | sonuç kaydı | 0.001322 | 0.000841 | 0.000631 | 0.003224 | 0.000000 | Tamamlandı |
| Binary Search | 50000 | sonuç kaydı | 0.001452 | 0.000871 | 0.000621 | 0.003835 | 0.000000 | Tamamlandı |

## LCS ve Hirschberg

| Token | Optimal uzunluk | LCS KiB | Hirschberg KiB | Bellek oranı |
|---:|---:|---:|---:|---:|
| 100 | 80 | 39.848 | 0.789 | 50.50 |
| 250 | 200 | 246.098 | 1.961 | 125.50 |
| 500 | 400 | 980.473 | 3.914 | 250.50 |
| 1000 | 800 | 3914.066 | 7.820 | 500.50 |
| 5000 | 4000 | 97695.316 | 39.070 | 2500.50 |
| 10000 | 8000 | 390703.129 | 78.133 | 5000.50 |

Klasik tablo karesel, Hirschberg iki doğrusal satırı saklar ve alt çağrıdan önce serbest bırakır. Yığın maliyeti teorik analizde ayrıca belirtilir. Her iki algoritma da geçerli, optimal uzunlukta alt dizi üretti.

## Veri boyutu ve atlama gerekçesi

100, 250, 500, 1.000, 5.000 ve 10.000 token DP çiftleri ölçüldü. 50.000 token çiftinde 2.500.100.001 hücrelik iş yükü oluşur. Klasik C int tablo yaklaşık 9,31 GiB gerektirir; Hirschberg tabloyu saklamaz ancak O(nm) işlem yükü 5+5 tekrarda çok büyür. 110 milyon hücre sınırı uygulanır; 50.000 deneyleri gerçekleştirilmedi. 10.000 çiftinde klasik tablo yaklaşık 382 MiB; düşük kullanılabilir RAM varsa ek koruma devreye girer. Diğer beş algoritmanın tüm boyutları ölçüldü. Merge Sort, Quick Sort ve Binary Search belge sonuç kaydı, diğerleri token ölçer. Binary Search ön sıralama hariç tek eşik aramasıdır.

## Arama doğruluğu

| Algoritma | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| KMP | 5 | 0 | 0 | 1.0 | 1.0 | 1.0 |
| Sliding Window | 5 | 0 | 0 | 1.0 | 1.0 | 1.0 |

Sentetik beş eşleşme çiftine ait sonuçlardır; intihal sınıflandırma doğruluğu değildir.

## Grafikler

results/ altındaki grafikler bu C deneylerinden oluşturulmuştur. Kendi makinenizde tekrar ölçüm yapın.
