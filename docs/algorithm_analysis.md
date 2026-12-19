> V3: Aşağıdaki pseudocode algoritmalarının gerçek uygulamaları `native/*.c` içindedir. Python köprüsü yalnız token ve sonuç dönüşümü yapar.

# Algoritma analizi ve pseudocode

Bu kodlar eğitim amaçlı referans implementasyonlarıdır. Yönerge temel mantığın öğrencilerce kodlanmasını ister: her ekip üyesi ilgili algoritmayı pseudocode'dan yeniden yazmalı, test etmeli ve sözlü açıklayabilmelidir.

## 1. Longest Common Subsequence — Dynamic Programming
Amaç: sırası korunmuş, bitişik olması gerekmeyen en uzun ortak token dizisi. DP[i,j] ilk i ve j token için optimum uzunluktur.

```text
DP[0,*] = DP[*,0] = 0
FOR i = 1..n:
  FOR j = 1..m:
    IF A[i-1] == B[j-1]: DP[i,j] = DP[i-1,j-1]+1
    ELSE: DP[i,j] = MAX(DP[i-1,j], DP[i,j-1])
BACKTRACK from (n,m): equal → take and move diagonal
  otherwise move toward larger neighbor
REVERSE collected tokens; RETURN sequence
```
Zaman O(nm), bellek O(nm) ve çıktı O(L). Artı: optimal dizi ve görselleştirilebilir tablo. Eksi: büyük metinde bellek. Kullanım: sıralı benzerlik. Puan 200L/(n+m). Görev: tabloyu boş diziler dahil yeniden yaz, eşit komşu seçimini değiştir ve uzunluğu doğrula.

## 2. Levenshtein Edit Distance — Dynamic Programming
Amaç: bir diziyi diğerine dönüştüren en az sayıda birim maliyetli ekleme, silme, değiştirme. DP[i,j] önek dönüşüm maliyeti.

```text
DP[i,0]=i; DP[0,j]=j
FOR i = 1..n:
  FOR j = 1..m:
    cost = 0 if A[i-1]==B[j-1] else 1
    DP[i,j] = MIN(DP[i-1,j]+1, DP[i,j-1]+1, DP[i-1,j-1]+cost)
RETURN DP[n,m]
```
Zaman/bellek O(nm). Artı: düzenleme maliyetini doğrudan gösterir. Eksi: kelime düzeyinde tek harf hatası da bir tam kelime değiştirmedir; anlamsal benzerlik yok. Puan 100(1−d/max(n,m)). Görev: maliyetleri değiştirip asimetrik durumları incele; standart testlerde birim maliyet kullan.

## 3. Hirschberg — Divide and Conquer + Dynamic Programming
Amaç: LCS ile aynı optimal uzunluğu, tam tablo yerine doğrusal satırlar kullanarak bulmak. Uzun diziyi ikiye böl; ileri ve geri satır toplamının maksimum olduğu kısa dizi bölmesini seç.

```text
IF B longer than A: swap A,B
SOLVE(A range, B range):
  IF either empty: RETURN
  IF len(A)==1: scan B, append matching token once, RETURN
  mid = midpoint(A)
  F = forward_LCS_row(A_left, B)
  R = backward_LCS_row(A_right, B)
  j = ARGMAX(F[j]+R[len(B)-j])
  RELEASE F,R
  SOLVE(A_left,B_left(j)); SOLVE(A_right,B_right(j))
RETURN output
```
Zaman O(nm): her düzeyde toplam alt problem alanı yaklaşık yarıya iner. Yardımcı satırlar O(min(n,m)); yığın O(log(max(n,m))); çıktı O(L). İndis aralıkları dilim kopyalarını engeller, satırlar özyinelemeden önce silinir. Trace eğitim modunda ek alan tüketir ve deneyde kapalıdır. Artı: çok daha düşük bellek. Eksi: tekrar satır hesabı nedeniyle süre artabilir, uygulama daha karmaşık. Görev: ileri ve geri satır fonksiyonlarını bağımsız yaz, asimetrik ve tekrarlı dizilerde LCS ile doğrula.

## 4. Merge Sort — Divide and Conquer
Amaç: belge sonuçlarını büyükten küçüğe ve eşitlikte giriş sırasını koruyarak sırala.

```text
SORT(lo,hi):
  IF hi-lo<=1: RETURN
  mid=(lo+hi)//2
  SORT(lo,mid); SORT(mid,hi)
  COPY range into auxiliary array
  MERGE: take larger score; on equality take left item
RETURN sorted records
```
Zaman O(k log k), yardımcı bellek O(k), yığın O(log k). Artı: kararlı ve garantili süre. Eksi: ek dizi. Görev: eşit puanlı kayıtlarla kararlılık testi yaz, hazır sıralama yalnızca test oracle olarak kullanılsın.

## 5. Knuth-Morris-Pratt — String Matching
Amaç: normalleştirilmiş token deseninin bütün konumlarını (örtüşenler dahil) bul. LPS[i], desenin i'ye kadarki öneğinin aynı zamanda sonek olan en uzun uygun önek uzunluğudur.

```text
LPS[0]=0; j=0
FOR i=1..p-1:
  WHILE j>0 AND P[i]!=P[j]: j=LPS[j-1]
  IF P[i]==P[j]: j++
  LPS[i]=j
j=0
FOR i=0..n-1:
  WHILE j>0 AND T[i]!=P[j]: j=LPS[j-1]
  IF T[i]==P[j]: j++
  IF j==p: record i-p+1; j=LPS[j-1]
```
Boş desen için eşleşme yok. Tek desen O(n+p), çıktı hariç O(p). Çoklu desende Σ(n+pᵢ), ayrıca A pencere üretimi, desen gruplaması ve eşleşme çiftlerinin çıktı maliyeti. Artı: tekrar taramayı önler. Eksi: anlamsal eşleşme yok, çoklu arama pahalı. Görev: `aaaa` / `aa` örtüşmesini elle izle; LPS'yi sıfırdan yaz.

## 6. Sliding Window — Kayan Pencere
Amaç: KMP ile aynı tam eşleşme konumlarını doğrudan karşılaştırmayla bulmak.
```text
IF pattern empty: RETURN []
FOR left = 0..n-p:
  j = 0
  WHILE j<p AND T[left+j]==P[j]: j++
  IF j==p: record left
RETURN hits
```
En kötü O((n-p+1)p) süre; O(1) yardımcı bellek, çıktı hariç. Sabit p için doğrusal; örtüşen eşleşmeler de bulunur. Avantaj: basit, ek LPS yok. Dezavantaj: tekrar eden önekleri yeniden karşılaştırır. Görev: tekrarlı uzun desenlerle KMP'ye karşı test yaz.

## 7. Quick Sort — Divide and Conquer
```text
COPY input to data; PUSH full interval
WHILE stack not empty:
  POP interval
  WHILE interval has at least two elements:
    pivot = middle key
    PARTITION into greater, equal, smaller using swaps
    PUSH larger nontrivial subinterval
    CONTINUE with smaller subinterval
RETURN data
```
Ortalama O(k log k), en kötü O(k²); küçük bölüm önce işlendiği için yardımcı yığın O(log k), çıktı kopyası O(k). Genel algoritma kararlı değildir; uygulamada puan ve negatif yükleme sırası bileşik anahtarı kullanılarak deterministik eşitlik sırası sağlanır. Görev: sıralı, ters, tekrarlı ve rastgele verilerle Merge Sort ile karşılaştır.

## 8. Binary Search — İkili Arama
```text
lo=0; hi=k
WHILE lo<hi:
  mid=(lo+hi)//2
  IF score[mid]>=threshold: lo=mid+1
  ELSE: hi=mid
RETURN lo
```
Azalan sıralı kayıtların ilk eşik altı konumunu bulur. O(log k) süre, O(1) yardımcı bellek. Ön sıralama ölçüme dahil değildir; tüm filtrelenmiş kayıtları göstermek O(r) ek iş. Görev: eşit puanlar, boş liste ve sınır eşikleriyle doğrula.

## Ortak politikalar
İki boş metin için benzerlik puanı 0; arama ve sıralama algoritmaları genel benzerlik yüzdesi üretmez. Tam eşleşmeler normalleştirilmiş token düzeyindedir; sonuç intihal hükmü değildir. Bu bilgiler yalnızca dokümantasyonda tutulur; arayüzde ayrı algoritma eğitim sayfaları yoktur.
