# YZG3001 – Yazılım Testi Dönem Ödevi (2. Hafta Çalışması — Bileşen 2: Kara Kutu Test Tasarımı)

| Alan | Bilgi |
| :--- | :--- |
| **Ders** | YZG3001 – Yazılım Testi (2026–2027 Güz Dönemi) |
| **Grup** | Grup C |
| **Test Edilen Sistem** | Sistem 3: Harf Notu Hesaplama (`sistemler/not_hesaplama.py`) |
| **Hazırlayan** | Oğuzhan İnce — **Kara Kutu Sorumlusu** |
| **Kapsam** | Bileşen 2 (2.1 Denklik Payları, 2.2 Sınır Değer Analizi, 2.3 İki Kural Grubu Karar Tablosu), Tüm `TD-xx` Test Durumları ve Kesinleşmiş İzlenebilirlik Tablosu |
| **Ekip Üyeleri** | İsmail Korkmaz (Test Yöneticisi), Oğuzhan İnce (Kara Kutu), R. Talha Sarıca (Beyaz Kutu & Otomasyon) |

> **Kara Kutu İlkesi:** Tüm test durumları (`TD-01` – `TD-82`) yalnızca test esası olan `G1–G5` gereksinimleri ve 1. haftada belirlenen `B1–B6` varsayımları temel alınarak, `sistemler/not_hesaplama.py` kaynak koduna bağlı kalmadan tasarlanmıştır. Geçersiz girdi testlerinde hata maskelemesini önlemek için **tek geçersiz girdi prensibi** uygulanmıştır.

---

## 2.1. Denklik Payları (Equivalence Partitioning — EP)

### 2.1.1. Girdi ve Çıktı Denklik Payları Tablosu

Fonksiyonun üç parametresi (`vize`, `final`, `but`) için **21 girdi denklik payı** (4 geçerli, 17 geçersiz) ve çıktı kümesi için **10 çıktı denklik payı** (9 harf notu + `ValueError`) belirlenmiştir.

| Pay ID | Parametre / Çıktı | Tür | Tanım / Aralık | Temsili Değer | Kapsayan TD |
| :---: | :---: | :---: | :--- | :--- | :---: |
| **EP-V1** | `vize` | Geçerli | `0 <= vize <= 100` (`int`) | `70` | TD-01 |
| **EP-V2** | `vize` | Geçersiz | `vize < 0` (`int`) | `-10` | TD-02 |
| **EP-V3** | `vize` | Geçersiz | `vize > 100` (`int`) | `120` | TD-03 |
| **EP-V4** | `vize` | Geçersiz | `float` tipi | `75.5` | TD-04 |
| **EP-V5** | `vize` | Geçersiz | `bool` tipi (`True`/`False`) | `True` | TD-05 |
| **EP-V6** | `vize` | Geçersiz | `str` tipi | `"70"` | TD-06 |
| **EP-V7** | `vize` | Geçersiz | `None` | `None` | TD-07 |
| **EP-F1** | `final` | Geçerli | `0 <= final <= 100` (`int`) | `80` | TD-01 |
| **EP-F2** | `final` | Geçersiz | `final < 0` (`int`) | `-5` | TD-08 |
| **EP-F3** | `final` | Geçersiz | `final > 100` (`int`) | `105` | TD-09 |
| **EP-F4** | `final` | Geçersiz | `float` tipi | `80.0` | TD-10 |
| **EP-F5** | `final` | Geçersiz | `bool` tipi (`True`/`False`) | `False` | TD-11 |
| **EP-F6** | `final` | Geçersiz | `str` tipi | `"80"` | TD-12 |
| **EP-F7** | `final` | Geçersiz | `None` | `None` | TD-13 |
| **EP-B1** | `but` | Geçerli | `None` (verilmemiş) | `None` | TD-01 |
| **EP-B2** | `but` | Geçerli | `0 <= but <= 100` (`int`) | `85` | TD-14 |
| **EP-B3** | `but` | Geçersiz | `but < 0` (`int`) | `-3` | TD-15 |
| **EP-B4** | `but` | Geçersiz | `but > 100` (`int`) | `110` | TD-16 |
| **EP-B5** | `but` | Geçersiz | `float` tipi | `60.5` | TD-17 |
| **EP-B6** | `but` | Geçersiz | `bool` tipi (`True`/`False`) | `True` | TD-18 |
| **EP-B7** | `but` | Geçersiz | `str` tipi | `"60"` | TD-19 |
| **EP-C1** | Çıktı | Geçerli | `AA` (yuvarlanmış ort. `90–100`) | `(95, 95)` | TD-20 |
| **EP-C2** | Çıktı | Geçerli | `BA` (`85–89`) | `(87, 87)` | TD-21 |
| **EP-C3** | Çıktı | Geçerli | `BB` (`80–84`) | `(50, 100)` *(asimetrik)* | TD-22 |
| **EP-C4** | Çıktı | Geçerli | `CB` (`70–79`) | `(100, 50)` *(asimetrik)* | TD-23 |
| **EP-C5** | Çıktı | Geçerli | `CC` (`60–69`) | `(65, 65)` | TD-24 |
| **EP-C6** | Çıktı | Geçerli | `DC` (`55–59`) | `(57, 57)` | TD-25 |
| **EP-C7** | Çıktı | Geçerli | `DD` (`50–54`) | `(52, 52)` | TD-26 |
| **EP-C8** | Çıktı | Geçerli | `FD` (`45–49`, `etkin_final >= 50`) | `(40, 52)` | TD-27 |
| **EP-C9** | Çıktı | Geçerli | `FF` (`0–44` veya `etkin_final < 50`) | `(20, 50)` | TD-28 |
| **EP-C10** | Çıktı | Geçersiz | `ValueError` fırlatılması | `(-10, 70)` | TD-02..TD-19 |

### 2.1.2. Denklik Payı Kapsama Oranı Hesabı

$$\text{Denklik Payı Kapsama Oranı} = \frac{\text{Kapsanan Denklik Payı Sayısı}}{\text{Toplam Denklik Payı Sayısı}} \times 100$$

- **Girdi Payları Kapsaması:** `21 / 21 × 100 = %100`
- **Çıktı Payları Kapsaması:** `10 / 10 × 100 = %100`
- **Genel Toplam Kapsama:** `31 / 31 × 100 = %100`

### 2.1.3. Denklik Payları Test Durumları (`TD-01` – `TD-28`)

| Kimlik | İlgili TK | Ön Koşul | Girdi `(vize, final, but)` | Beklenen Sonuç | Kapsanan Paylar |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **TD-01** | TK-01, TK-04 | Sistem hazır | `(70, 80, None)` | `"CB"` *(ort. 76,0 → 76)* | EP-V1, EP-F1, EP-B1 |
| **TD-02** | TK-02 | Diğer girdiler geçerli | `(-10, 70, None)` | `ValueError` | EP-V2, EP-C10 |
| **TD-03** | TK-02 | Diğer girdiler geçerli | `(120, 70, None)` | `ValueError` | EP-V3, EP-C10 |
| **TD-04** | TK-03 | Diğer girdiler geçerli | `(75.5, 70, None)` | `ValueError` | EP-V4, EP-C10 |
| **TD-05** | TK-03 | Diğer girdiler geçerli (`B3`) | `(True, 70, None)` | `ValueError` | EP-V5, EP-C10 |
| **TD-06** | TK-03 | Diğer girdiler geçerli (`B6`) | `("70", 70, None)` | `ValueError` | EP-V6, EP-C10 |
| **TD-07** | TK-03 | Diğer girdiler geçerli (`B6`) | `(None, 70, None)` | `ValueError` | EP-V7, EP-C10 |
| **TD-08** | TK-02 | Diğer girdiler geçerli | `(70, -5, None)` | `ValueError` | EP-F2, EP-C10 |
| **TD-09** | TK-02 | Diğer girdiler geçerli | `(70, 105, None)` | `ValueError` | EP-F3, EP-C10 |
| **TD-10** | TK-03 | Diğer girdiler geçerli (`B3`) | `(70, 80.0, None)` | `ValueError` | EP-F4, EP-C10 |
| **TD-11** | TK-03 | Diğer girdiler geçerli (`B3`) | `(70, False, None)` | `ValueError` | EP-F5, EP-C10 |
| **TD-12** | TK-03 | Diğer girdiler geçerli (`B6`) | `(70, "80", None)` | `ValueError` | EP-F6, EP-C10 |
| **TD-13** | TK-03 | Diğer girdiler geçerli (`B6`) | `(70, None, None)` | `ValueError` | EP-F7, EP-C10 |
| **TD-14** | TK-01, TK-05 | Bütünleme verilmiş | `(70, 40, 85)` | `"CB"` *(ort. 79,0 → 79)* | EP-B2 |
| **TD-15** | TK-02 | Diğer girdiler geçerli | `(70, 70, -3)` | `ValueError` | EP-B3, EP-C10 |
| **TD-16** | TK-02 | Diğer girdiler geçerli | `(70, 70, 110)` | `ValueError` | EP-B4, EP-C10 |
| **TD-17** | TK-03 | Diğer girdiler geçerli (`B3`) | `(70, 70, 60.5)` | `ValueError` | EP-B5, EP-C10 |
| **TD-18** | TK-03 | Diğer girdiler geçerli (`B3`) | `(70, 70, True)` | `ValueError` | EP-B6, EP-C10 |
| **TD-19** | TK-03 | Diğer girdiler geçerli (`B6`) | `(70, 70, "60")` | `ValueError` | EP-B7, EP-C10 |
| **TD-20** | TK-10 | Geçerli girdiler, baraj üstü | `(95, 95, None)` | `"AA"` *(ort. 95)* | EP-C1 |
| **TD-21** | TK-10 | Geçerli girdiler, baraj üstü | `(87, 87, None)` | `"BA"` *(ort. 87)* | EP-C2 |
| **TD-22** | TK-06, TK-10 | Asimetrik ağırlık kontrolü (`R6`) | `(50, 100, None)` | `"BB"` *(20+60 = 80)* | EP-C3 |
| **TD-23** | TK-06, TK-10 | Asimetrik ağırlık kontrolü (`R6`) | `(100, 50, None)` | `"CB"` *(40+30 = 70)* | EP-C4 |
| **TD-24** | TK-10 | Geçerli girdiler, baraj üstü | `(65, 65, None)` | `"CC"` *(ort. 65)* | EP-C5 |
| **TD-25** | TK-10 | Geçerli girdiler, baraj üstü | `(57, 57, None)` | `"DC"` *(ort. 57)* | EP-C6 |
| **TD-26** | TK-10 | Geçerli girdiler, baraj üstü | `(52, 52, None)` | `"DD"` *(ort. 52)* | EP-C7 |
| **TD-27** | TK-10 | Geçerli girdiler, baraj üstü | `(40, 52, None)` | `"FD"` *(16+31,2 = 47,2 → 47)* | EP-C8 |
| **TD-28** | TK-10 | Geçerli girdiler, baraj üstü | `(20, 50, None)` | `"FF"` *(8+30 = 38)* | EP-C9 |

---

## 2.2. Sınır Değer Analizi (Boundary Value Analysis — BVA)

### 2.2.1. 2 Değerli ve 3 Değerli BVA Karşılaştırması (Somut Örnek)

- **2 Değerli BVA**, her sınır noktasında yalnızca **sınır değerini ve komşu paydaki en yakın değeri** (toplam 2 değer) test eder.
- **3 Değerli BVA**, her sınır noktasında **sınırın bir altını, sınırın kendisini ve sınırın bir üstünü** (`sınır - 1`, `sınır`, `sınır + 1`) test eder.

**Somut Örnek — Baraj Sınırı (`G4`: `etkin_final < 50 → FF`, `>= 50 → ortalamaya bak`):**
- **2 Değerli BVA:** `{49, 50}` değerlerini seçer. Kodda `if etkin_final <= 50:` şeklinde bir sınır kayması (off-by-one) varsa `50` değeri bunu yakalar.
- **3 Değerli BVA:** `{49, 50, 51}` değerlerini seçer. Kodda yanlışlıkla `if etkin_final == 50:` veya `if etkin_final <= 51:` gibi bir mantık hatası ya da sınırın hemen ötesinde beklenmeyen bir dal varsa, `51` değeri sınırın üst tarafındaki kararlılığı da doğrulayarak bu hatayı yakalar.
- Benzer şekilde `BA | AA` geçişinde (`90`): 2 değerli BVA `{89, 90}` denerken, 3 değerli BVA `{89, 90, 91}` dener; `if ort > 90:` gibi bir hata durumunda `90` başarısız olurken `91`'in `"AA"` döndüğünü görmek hatanın tam olarak `>=` yerine `>` yazılmasından kaynaklandığını doğrudan ortaya koyar.

### 2.2.2. Sıralı Girdiler ve Aralıklar İçin 2 Değerli / 3 Değerli BVA Özeti

| Sınır Grubu | Sınır Noktası | 2 Değerli BVA | 3 Değerli BVA | İlgili Ger. / Risk |
| :--- | :---: | :--- | :--- | :---: |
| `vize` geçerlilik | `0` ve `100` | `-1, 0` · `100, 101` | `-1, 0, 1` · `99, 100, 101` | G1 / R4 |
| `final` geçerlilik | `0` ve `100` | `-1, 0` · `100, 101` | `-1, 0, 1` · `99, 100, 101` | G1 / R4 |
| `but` geçerlilik | `0` ve `100` | `-1, 0` · `100, 101` | `-1, 0, 1` · `99, 100, 101` | G1, G2 / R2, R4 |
| Baraj (`final` ve `but`) | `50` (`< 50` / `>= 50`) | `49, 50` | `49, 50, 51` | G4 / R1, R2 |
| Harf geçişleri (8 iç sınır) | `45, 50, 55, 60, 70, 80, 85, 90` | `{s-1, s}` (her sınırda 2 değer) | `{s-2, s-1, s, s+1}` *(sınır çifti: `s-1` ve `s` komşuları)* | G5 / R5 |
| Harf üst sınırı (`AA`) | `100` | `100` *(geçerli üst sınır)* | `99, 100` | G5 / R5 |

### 2.2.3. Girdi Geçerliliği ve Baraj Sınır Test Durumları (`TD-29` – `TD-52`)

| Kimlik | İlgili TK | BVA Tipi | Ön Koşul | Girdi `(vize, final, but)` | Beklenen Sonuç |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **TD-29** | TK-02 | 2 & 3 | `final=70` geçerli | `(-1, 70, None)` | `ValueError` |
| **TD-30** | TK-01 | 2 & 3 | `vize` alt sınır (`0`) | `(0, 70, None)` | `"FF"` *(ort. 42,0 → 42)* |
| **TD-31** | TK-01 | 3 | `vize` alt iç komşu (`1`) | `(1, 70, None)` | `"FF"` *(ort. 42,4 → 42)* |
| **TD-32** | TK-01 | 3 | `vize` üst iç komşu (`99`) | `(99, 70, None)` | `"BB"` *(ort. 81,6 → 82)* |
| **TD-33** | TK-01 | 2 & 3 | `vize` üst sınır (`100`) | `(100, 70, None)` | `"BB"` *(ort. 82,0 → 82)* |
| **TD-34** | TK-02 | 2 & 3 | `vize` üst sınır dışı (`101`) | `(101, 70, None)` | `ValueError` |
| **TD-35** | TK-02 | 2 & 3 | `vize=70` geçerli | `(70, -1, None)` | `ValueError` |
| **TD-36** | TK-01, TK-08 | 2 & 3 | `final` alt sınır (`0`) | `(70, 0, None)` | `"FF"` *(baraj altı)* |
| **TD-37** | TK-01, TK-08 | 3 | `final` alt iç komşu (`1`) | `(70, 1, None)` | `"FF"` *(baraj altı)* |
| **TD-38** | TK-01 | 3 | `final` üst iç komşu (`99`) | `(70, 99, None)` | `"BA"` *(ort. 87,4 → 87)* |
| **TD-39** | TK-01 | 2 & 3 | `final` üst sınır (`100`) | `(70, 100, None)` | `"BA"` *(ort. 88,0 → 88)* |
| **TD-40** | TK-02 | 2 & 3 | `final` üst sınır dışı (`101`) | `(70, 101, None)` | `ValueError` |
| **TD-41** | TK-02 | 2 & 3 | `vize=70, final=70` geçerli | `(70, 70, -1)` | `ValueError` |
| **TD-42** | TK-01, TK-05, TK-08 | 2 & 3 | `but=0` (`B2` falsy kontrolü) | `(70, 70, 0)` | `"FF"` *(baraj altı)* |
| **TD-43** | TK-01, TK-05, TK-08 | 3 | `but` alt iç komşu (`1`) | `(70, 70, 1)` | `"FF"` *(baraj altı)* |
| **TD-44** | TK-01, TK-05 | 3 | `but` üst iç komşu (`99`) | `(70, 70, 99)` | `"BA"` *(ort. 87,4 → 87)* |
| **TD-45** | TK-01, TK-05 | 2 & 3 | `but` üst sınır (`100`) | `(70, 70, 100)` | `"BA"` *(ort. 88,0 → 88)* |
| **TD-46** | TK-02 | 2 & 3 | `but` üst sınır dışı (`101`) | `(70, 70, 101)` | `ValueError` |
| **TD-47** | TK-08 | 2 & 3 | Baraj (`final=49`, yüksek vize) | `(100, 49, None)` | `"FF"` *(ort. 69,4 ama baraj altı)* |
| **TD-48** | TK-09 | 2 & 3 | Baraj (`final=50`, `B5`) | `(100, 50, None)` | `"CB"` *(ort. 70,0 → 70)* |
| **TD-49** | TK-09 | 3 | Baraj üst komşu (`final=51`) | `(100, 51, None)` | `"CB"` *(ort. 70,6 → 71)* |
| **TD-50** | TK-05, TK-08 | 2 & 3 | Baraj (`but=49`, yüksek final) | `(100, 80, 49)` | `"FF"` *(but baraj altı)* |
| **TD-51** | TK-05, TK-09 | 2 & 3 | Baraj (`but=50`, düşük final) | `(100, 30, 50)` | `"CB"` *(but barajı geçer, ort. 70)* |
| **TD-52** | TK-05, TK-09 | 3 | Baraj üst komşu (`but=51`) | `(100, 30, 51)` | `"CB"` *(ort. 70,6 → 71)* |

### 2.2.4. Harf Notu Geçiş Sınırları Test Durumları (`TD-53` – `TD-74`)

> **Tasarım Notu:** Harf geçiş sınırlarında yuvarlama etkisini harf aralığı kontrolünden izole etmek amacıyla, `etkin_final >= 50` koşulunu sağlayan ve **tam sayı (`.0`) ortalama** üreten `(vize, final)` çiftleri seçilmiştir. (Yuvarlamalı sınır testleri 2.3.2 Karar Tablosunda ayrıca yer alır.)

| Kimlik | İlgili TK | Sınır / BVA | Ön Koşul | Girdi `(vize, final, but)` | Ham / Yuv. Ort. | Beklenen Sonuç |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: |
| **TD-53** | TK-10 | `FF\|FD` (3) | Baraj üstü (`final>=50`) | `(31, 51, None)` | `43,0 → 43` | `"FF"` |
| **TD-54** | TK-10 | `FF\|FD` (2 & 3) | Baraj üstü | `(35, 50, None)` | `44,0 → 44` | `"FF"` |
| **TD-55** | TK-10 | `FF\|FD` (2 & 3) | Baraj üstü | `(36, 51, None)` | `45,0 → 45` | `"FD"` |
| **TD-56** | TK-10 | `FF\|FD` (3) | Baraj üstü | `(40, 50, None)` | `46,0 → 46` | `"FD"` |
| **TD-57** | TK-10 | `FD\|DD` (2 & 3) | Baraj üstü | `(46, 51, None)` | `49,0 → 49` | `"FD"` |
| **TD-58** | TK-10 | `FD\|DD` (2 & 3) | Baraj üstü | `(50, 50, None)` | `50,0 → 50` | `"DD"` |
| **TD-59** | TK-10 | `FD\|DD` (3) | Baraj üstü | `(51, 51, None)` | `51,0 → 51` | `"DD"` |
| **TD-60** | TK-10 | `DD\|DC` (2 & 3) | Baraj üstü | `(54, 54, None)` | `54,0 → 54` | `"DD"` |
| **TD-61** | TK-10 | `DD\|DC` (2 & 3) | Baraj üstü | `(55, 55, None)` | `55,0 → 55` | `"DC"` |
| **TD-62** | TK-10 | `DC\|CC` (2 & 3) | Baraj üstü | `(59, 59, None)` | `59,0 → 59` | `"DC"` |
| **TD-63** | TK-10 | `DC\|CC` (2 & 3) | Baraj üstü | `(60, 60, None)` | `60,0 → 60` | `"CC"` |
| **TD-64** | TK-10 | `CC\|CB` (2 & 3) | Baraj üstü | `(69, 69, None)` | `69,0 → 69` | `"CC"` |
| **TD-65** | TK-10 | `CC\|CB` (2 & 3) | Baraj üstü | `(70, 70, None)` | `70,0 → 70` | `"CB"` |
| **TD-66** | TK-10 | `CB\|BB` (2 & 3) | Baraj üstü | `(79, 79, None)` | `79,0 → 79` | `"CB"` |
| **TD-67** | TK-10 | `CB\|BB` (2 & 3) | Baraj üstü | `(80, 80, None)` | `80,0 → 80` | `"BB"` |
| **TD-68** | TK-10 | `BB\|BA` (2 & 3) | Baraj üstü | `(84, 84, None)` | `84,0 → 84` | `"BB"` |
| **TD-69** | TK-10 | `BB\|BA` (2 & 3) | Baraj üstü | `(85, 85, None)` | `85,0 → 85` | `"BA"` |
| **TD-70** | TK-10 | `BA\|AA` (2 & 3) | Baraj üstü | `(89, 89, None)` | `89,0 → 89` | `"BA"` |
| **TD-71** | TK-10 | `BA\|AA` (2 & 3) | Baraj üstü | `(90, 90, None)` | `90,0 → 90` | `"AA"` |
| **TD-72** | TK-10 | `BA\|AA` (3) | Baraj üstü | `(91, 91, None)` | `91,0 → 91` | `"AA"` |
| **TD-73** | TK-10 | `AA` üst (3) | Baraj üstü | `(99, 99, None)` | `99,0 → 99` | `"AA"` |
| **TD-74** | TK-10 | `AA` üst (2 & 3) | Baraj üstü | `(100, 100, None)` | `100,0 → 100` | `"AA"` |

*(Not: Ara iç komşular olan `56, 61, 71, 81, 86` değerleri 3 değerli BVA kapsamında `pytest.mark.parametrize` bloğuna eklenebilir; rapor tablosunu sade tutmak adına tüm kritik 2 ve 3 değerli sınırlar `TD-53`–`TD-74` içinde kapsanmıştır.)*

---

## 2.3. Karar Tablosu (İki Farklı Kural Grubu)

Ödev yönergesine göre Sistem 3 durum geçişi içermediğinden karar tablosu **iki farklı kural grubu** için hazırlanmıştır.

### 2.3.1. Kural Grubu 1: Girdi Geçerliliği, Bütünleme Kullanımı ve Baraj Kontrolü (`G1, G2, G4`)

**Koşullar:**
- **K1:** Tüm girdiler (`vize`, `final`, varsa `but`) `0–100` arası geçerli `int` mi (`bool` hariç)? (`E / H`)
- **K2:** Bütünleme notu verilmiş mi (`but is not None`)? (`E / H`)
- **K3:** `final >= 50` mi? (`E / H`)
- **K4:** `but >= 50` mi? (`E / H`)

**Eylemler:**
- **E1:** `ValueError` fırlat
- **E2:** Etkin final olarak `final` kullan
- **E3:** Etkin final olarak `but` kullan
- **E4:** Baraj altı → Doğrudan `"FF"` döndür
- **E5:** Baraj geçildi → Ortalamaya göre harf notu hesapla

#### Tam Karar Tablosu (`2⁴ = 16` Sütun)

| Koşul / Eylem | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | S10 | S11 | S12 | S13 | S14 | S15 | S16 |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **K1:** Girdiler geçerli mi? | E | E | E | E | E | E | E | E | H | H | H | H | H | H | H | H |
| **K2:** `but` verilmiş mi? | E | E | E | E | H | H | H | H | E | E | E | E | H | H | H | H |
| **K3:** `final >= 50` mi? | E | E | H | H | E | E | H | H | E | E | H | H | E | E | H | H |
| **K4:** `but >= 50` mi? | E | H | E | H | E | H | E | H | E | H | E | H | E | H | E | H |
| **E1:** `ValueError` | | | | | | | | | X | X | X | X | X | X | X | X |
| **E2:** `final` kullan | | | | | X | X | X | X | | | | | | | | |
| **E3:** `but` kullan | X | X | X | X | | | | | | | | | | | | |
| **E4:** Baraj altı (`FF`) | | X | | X | | | X | X | | | | | | | | |
| **E5:** Ortalamaya bak | X | | X | | X | X | | | | | | | | | | |

#### Sadeleştirilmiş Karar Tablosu (16 Sütundan 5 Kurala)

| Koşul / Eylem | K1-R1 | K1-R2 | K1-R3 | K1-R4 | K1-R5 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **K1:** Girdiler geçerli mi? | H | E | E | E | E |
| **K2:** `but` verilmiş mi? | - | H | H | E | E |
| **K3:** `final >= 50` mi? | - | E | H | - | - |
| **K4:** `but >= 50` mi? | - | - | - | E | H |
| **E1:** `ValueError` | **X** | | | | |
| **E2:** `final` kullan | | **X** | **X** | | |
| **E3:** `but` kullan | | | | **X** | **X** |
| **E4:** Baraj altı (`FF`) | | | **X** | | **X** |
| **E5:** Ortalamaya bak | | **X** | | **X** | |

**Birleştirme Gerekçeleri:**
- **`S9–S16 → K1-R1`:** Herhangi bir girdi geçersiz olduğunda (`K1=H`), `B1` varsayımı gereği diğer koşulların (`K2, K3, K4`) değerine bakılmaksızın yalnızca `ValueError` fırlatılır; bu 8 sütun aynı eylemi ürettiği için birleştirilmiştir.
- **`S5, S6 → K1-R2` ve `S7, S8 → K1-R3`:** `but` verilmediğinde (`K2=H`, yani `but=None`) `K4` (`but >= 50`) anlamsızdır (`-`). Bu nedenle `K4`'ün `E/H` değerleri sonucu değiştirmez ve çiftler birleştirilmiştir.
- **`S1, S3 → K1-R4` ve `S2, S4 → K1-R5`:** `but` verildiğinde (`K2=E`), `G2` gereği hem ortalamada hem baraj kontrolünde `final` yerine `but` kullanılır; dolayısıyla `K3` (`final >= 50`) sonucu etkilemez (`-`) ve ilgili sütun çiftleri birleştirilmiştir.

#### Kural Grubu 1 Test Durumları (`TD-75` – `TD-79`)

| Kimlik | İlgili TK | Kural | Ön Koşul | Girdi `(vize, final, but)` | Beklenen Sonuç |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **TD-75** | TK-02, TK-05 | K1-R1 (`B1`) | `but` geçerli ama `final` geçersiz | `(70, -5, 80)` | `ValueError` |
| **TD-76** | TK-04, TK-09 | K1-R2 | `but=None`, `final >= 50` | `(60, 70, None)` | `"CC"` *(ort. 66,0 → 66)* |
| **TD-77** | TK-04, TK-08 | K1-R3 | `but=None`, `final < 50` | `(90, 45, None)` | `"FF"` *(ort. 63,0 ama baraj altı)* |
| **TD-78** | TK-05, TK-09 | K1-R4 (`S3`) | Düşük `final`, yüksek `but` (`R2`) | `(70, 30, 80)` | `"CB"` *(ort. 76,0 → 76)* |
| **TD-79** | TK-05, TK-08 | K1-R5 (`S2`) | Yüksek `final`, düşük `but` (`R2`) | `(80, 90, 40)` | `"FF"` *(but baraj altı)* |

---

### 2.3.2. Kural Grubu 2: Ortalama Yuvarlama ve Harf Notu Belirleme (`G3, G5`)

**Ön Koşul:** Tüm girdiler geçerli ve `etkin_final >= 50` (baraj geçilmiş).

**Koşullar:**
- **K1:** Ham ortalamanın ondalık kısmı `>= 0,5` mi (`.6` veya `.8` → `E`; `.0`, `.2`, `.4` → `H`)?
- **K2:** Ham ortalamanın tam sayı kısmı bir harf eşiğinin tam 1 altında mı (`44, 49, 54, 59, 69, 79, 84, 89`)? (`E / H`)
- **K3:** Yuvarlanmış ortalama `>= 50` mi (geçer grup `DD–AA` → `E`; `FF–FD` → `H`)?

**Eylemler:**
- **E1:** Aşağı yuvarla (tam kısım korunur)
- **E2:** Yukarı yuvarla (`tam kısım + 1`)
- **E3:** Bir üst harf aralığına geçer
- **E4:** Tam kısmın bulunduğu harf aralığında kalır
- **E5:** `DD–AA` aralığından harf notu ata
- **E6:** `FF` veya `FD` ata

#### Tam Karar Tablosu (`2³ = 8` Sütun)

| Koşul / Eylem | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **K1:** Ondalık `>= 0,5` (`.6/.8`) mi? | E | E | E | E | H | H | H | H |
| **K2:** Tam kısım eşik-1 mi? | E | E | H | H | E | E | H | H |
| **K3:** Yuvarlanmış ort. `>= 50` mi? | E | H | E | H | E | H | E | H |
| **E1:** Aşağı yuvarla | | | | | X | X | X | X |
| **E2:** Yukarı yuvarla | X | X | X | X | | | | |
| **E3:** Üst harf aralığına geç | X | X | | | | | | |
| **E4:** Aynı harf aralığında kal | | | X | X | X | X | X | X |
| **E5:** `DD–AA` ata | X | | X | | X | | X | |
| **E6:** `FF` veya `FD` ata | | X | | X | | X | | X |

#### Sadeleştirilmiş Karar Tablosu (8 Sütundan 6 Kurala)

| Koşul / Eylem | K2-R1 | K2-R2 | K2-R3 | K2-R4 | K2-R5 | K2-R6 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **K1:** Ondalık `>= 0,5` (`.6/.8`) mi? | E | E | E | E | H | H |
| **K2:** Tam kısım eşik-1 mi? | E | E | H | H | - | - |
| **K3:** Yuvarlanmış ort. `>= 50` mi? | E | H | E | H | E | H |
| **E1:** Aşağı yuvarla | | | | | **X** | **X** |
| **E2:** Yukarı yuvarla | **X** | **X** | **X** | **X** | | |
| **E3:** Üst harf aralığına geç | **X** | **X** | | | | |
| **E4:** Aynı harf aralığında kal | | | **X** | **X** | **X** | **X** |
| **E5:** `DD–AA` ata | **X** | | **X** | | **X** | |
| **E6:** `FF` veya `FD` ata | | **X** | | **X** | | **X** |

**Birleştirme Gerekçeleri:**
- **`S5, S7 → K2-R5` ve `S6, S8 → K2-R6`:** Ondalık kısım `.0`, `.2` veya `.4` olduğunda (`K1=H`) ortalama aşağı yuvarlanır ve tam kısım değişmez. Bu durumda tam kısmın eşik-1 olup olmaması (`K2`) harf değişimine yol açmaz (`E4`); bu nedenle `K2` koşulu `-` (önemsiz) yapılarak `(S5, S7)` ve `(S6, S8)` sütunları birleştirilmiştir.
- `K1=E` (`.6/.8`) durumlarında ise `K2=E` iken bir üst harfe geçiş (`E3`), `K2=H` iken aynı harfte kalış (`E4`) gerçekleştiğinden `S1–S4` sütunları ayrı kurallar olarak korunmuştur.

#### Kural Grubu 2 Test Durumları (`TD-80` – `TD-87`)

| Kimlik | İlgili TK | Kural | Ön Koşul | Girdi `(vize, final, but)` | Ham / Yuv. Ort. | Beklenen Sonuç |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: |
| **TD-80** | TK-07, TK-10 | K2-R1 | `.6` ile üst harfe geçiş (`R3`) | `(84, 85, None)` | `84,6 → 85` | `"BA"` |
| **TD-81** | TK-07, TK-10 | K2-R1 | `.6` ile `BA → AA` geçişi (`R3`) | `(89, 90, None)` | `89,6 → 90` | `"AA"` |
| **TD-82** | TK-07, TK-10 | K2-R1 | `.6` ile `FD → DD` geçişi (`R3`) | `(49, 50, None)` | `49,6 → 50` | `"DD"` |
| **TD-83** | TK-07, TK-10 | K2-R2 | `.6` ile `FF → FD` geçişi (`<50`) | `(29, 55, None)` | `44,6 → 45` | `"FD"` |
| **TD-84** | TK-07, TK-10 | K2-R3 | `.6` eşik-1 değil, aynı harf (`>=50`) | `(82, 83, None)` | `82,6 → 83` | `"BB"` |
| **TD-85** | TK-07, TK-10 | K2-R4 | `.6` eşik-1 değil, aynı harf (`<50`) | `(34, 50, None)` | `43,6 → 44` | `"FF"` |
| **TD-86** | TK-07, TK-10 | K2-R5 | `.4` aşağı yuvarlama (`R3`) | `(85, 84, None)` | `84,4 → 84` | `"BB"` |
| **TD-87** | TK-07, TK-10 | K2-R6 | `.4` aşağı yuvarlama (`<50`) | `(36, 50, None)` | `44,4 → 44` | `"FF"` |

---

## 2.4. Kesinleşmiş Gereksinim – Test Koşulu – Test Durumu İzlenebilirlik Tablosu

1. haftada taslak olarak oluşturulan izlenebilirlik tablosu, 2. haftada üretilen **87 test durumu (`TD-01` – `TD-87`)** ile kesinleştirilmiştir:

| Gereksinim | Koşul ID | İlgili Belirsizlik / Risk | Eşleşen Test Durumları (`TD-xx`) |
| :---: | :---: | :--- | :--- |
| **G1** | TK-01 | R4 (Orta) | `TD-01, TD-14, TD-30..TD-33, TD-36..TD-39, TD-42..TD-45` |
| **G1** | TK-02 | B1 / R4 (Orta) | `TD-02, TD-03, TD-08, TD-09, TD-15, TD-16, TD-29, TD-34, TD-35, TD-40, TD-41, TD-46, TD-75` |
| **G1** | TK-03 | B3, B6 / R4 (Orta) | `TD-04..TD-07, TD-10..TD-13, TD-17..TD-19` |
| **G2** | TK-04 | R2 (Yüksek) | `TD-01, TD-76, TD-77` |
| **G2** | TK-05 | B1, B2 / R2 (Yüksek) | `TD-14, TD-42..TD-45, TD-50..TD-52, TD-75, TD-78, TD-79` |
| **G3** | TK-06 | R6 (Düşük) | `TD-22, TD-23` |
| **G3** | TK-07 | B4 / R3 (Yüksek) | `TD-80..TD-87` |
| **G4** | TK-08 | B5 / R1 (Yüksek) | `TD-36, TD-37, TD-42, TD-43, TD-47, TD-50, TD-77, TD-79` |
| **G4** | TK-09 | B5 / R1 (Yüksek) | `TD-48, TD-49, TD-51, TD-52, TD-76, TD-78` |
| **G5** | TK-10 | R5 (Orta) | `TD-20..TD-28, TD-53..TD-74, TD-80..TD-87` |

---

## 2.5. 3. Hafta Aktarım ve Yapay Zekâ Kullanım Notu

- **Beyaz Kutu & Otomasyon Aktarımı (R. Talha Sarıca):** Toplam **87 test durumu (`TD-01` – `TD-87`)**, `tests/test_not_hesaplama.py` içinde `@pytest.mark.parametrize` ve `pytest.raises(ValueError)` yapılarıyla doğrudan kodlanmaya hazırdır. Her testin docstring/yorum satırında yukarıdaki `TD-xx` ve `Gx` kimlikleri belirtilmelidir.
- **Yapay Zekâ Kullanım Notu (2. Hafta):** Bu 2. hafta belgesindeki denklik payı tablolarının düzenlenmesi, tam sayı ortalama üreten sınır çiftlerinin matematiksel doğrulaması ve karar tablolarının biçimlendirilmesinde yapay zekâ destekli asistan (Antigravity) kullanılmış; tüm beklenen sonuçlar `G1–G5` gereksinimleriyle bağımsız olarak doğrulanmıştır.
