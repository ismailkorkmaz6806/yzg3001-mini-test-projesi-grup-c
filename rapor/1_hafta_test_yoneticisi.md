# YZG3001 – Yazılım Testi | 1. Hafta Çıktıları (Test Yöneticisi)

**Grup:** Grup C  
**Sistem:** Sistem 3 – Harf Notu Hesaplama (`sistemler/not_hesaplama.py`)  
**Hazırlayan:** İsmail Korkmaz (Test Yöneticisi / Grup Lideri)

---

## 0. Resmî 1. Hafta Teslimi: Grup Listesi ve Rol Dağılımı

| Sıra | Ad Soyad | Rol | Birincil Sorumluluk |
| :---: | :--- | :--- | :--- |
| 1 | İsmail Korkmaz | Test Yöneticisi | Risk analizi, keşif testi oturumu, hata raporları, değerlendirme raporunun derlenmesi |
| 2 | Oğuzhan İnce | Kara Kutu Sorumlusu | Denklik payları, sınır değer analizi, karar tablosu ve kapsama hesapları |
| 3 | R. Talha Sarıca | Beyaz Kutu ve Otomasyon Sorumlusu | `pytest` ile otomatik testler, ifade ve dal kapsaması ölçümü |

---

## 1. Test Esası, Belirsizlik Analizi ve Test Koşulları (Bileşen 1 Taslağı)

### 1.1. Numaralandırılmış Gereksinimler (Test Esası)

Fonksiyon imzası: `harf_notu(vize: int, final: int, but: int | None = None) -> str`  
Genel Kural (**G0**): Tüm geçersiz girdiler için sistem `ValueError` fırlatmalıdır.

* **G1:** Vize, final ve bütünleme notları `0–100` arasında tam sayılardır.
* **G2:** Bütünleme notu verilmişse final notunun yerine geçer; hem ortalamada hem baraj kontrolünde final yerine bütünleme notu kullanılır.
* **G3:** `Ortalama = vize × 0,40 + final × 0,60`. Ortalama en yakın tam sayıya yuvarlanır (örneğin `84,6 → 85`; `84,4 → 84`).
* **G4:** Final (veya bütünleme) notu `50`'nin altındaysa ortalamadan bağımsız olarak not `FF`'tir.
* **G5:** Yuvarlanmış ortalamaya göre harf notu: `90–100 AA`, `85–89 BA`, `80–84 BB`, `70–79 CB`, `60–69 CC`, `55–59 DC`, `50–54 DD`, `45–49 FD`, `0–44 FF`.

### 1.2. Gereksinimlerdeki Belirsizlikler ve Grup Varsayımları

| Belirsizlik ID | İlgili Gereksinim | Belirsiz Nokta | Grup Varsayımı |
| :---: | :---: | :--- | :--- |
| **B-01** | G1, G2 | Bütünleme notu (`but`) geçerli bir değer olarak verildiğinde, hesaplamada kullanılmayacak olan `final` notu geçersiz bir değerse (ör. `final=-5` veya `final=105`) hata mı fırlatılmalı yoksa yok mu sayılmalı? | G1 tüm parametreler için geçerlidir. `but` verilmiş olsa bile `final` değeri `0–100` aralığında tam sayı değilse `ValueError` fırlatılmalıdır. |
| **B-02** | G1, G2 | `but=0` girildiğinde (Python'da `0` *falsy* bir değerdir) bütünleme notu girilmiş mi kabul edilecek, yoksa `None` gibi işlem görüp `final` notu mu kullanılacak? | `but` parametresinin varsayılan değeri `None`'dır. `but=0` geçerli bir bütünleme notudur; finalin yerine geçer ve baraj altında kaldığı için `FF` döndürmelidir. |
| **B-03** | G1 | Python'da `bool` tipi `int`'in alt sınıfıdır (`isinstance(True, int) == True`). `True`/`False` veya tam sayıya eşit `float` değerler (ör. `80.0`) geçerli tam sayı kabul edilir mi? | `bool` ve `float` değerler not olarak geçerli tam sayı değildir; bu tipler verildiğinde `ValueError` fırlatılmalıdır. |
| **B-04** | G3 | Yarı değerlerin (`.5`) yuvarlama yönü (yukarı yuvarlama mı yoksa Python `round()` çift sayıya yuvarlama mı) belirtilmemiştir. | G1 gereği `vize` ve `etkin_final` tam sayı olduğundan `0,40 × vize + 0,60 × etkin_final = (2×vize + 3×etkin_final) / 5` ifadesinin ondalık kısmı matematiksel olarak yalnızca `{.0, .2, .4, .6, .8}` olabilir; `.5` durumu oluşmaz. `.2` ve `.4` aşağı, `.6` ve `.8` yukarı yuvarlanır. |
| **B-05** | G4 | "50'nin altındaysa" ifadesi sınır değeri olan `50`'nin durumunu yoruma açık bırakabilir mi? | `50` değeri "50'nin altı" değildir (`< 50` baraj altı, `>= 50` barajı geçer). Dolayısıyla final/bütünleme tam `50` olduğunda barajdan kalınmaz, ortalama üzerinden harf notu hesaplanır. |

### 1.3. Gereksinim – Test Koşulu İzlenebilirlik Tablosu (Taslak)

*(Kara Kutu Sorumlusu Oğuzhan İnce ile 2. haftada `TD-xx` kimlikleriyle eşleştirilecektir.)*

| Test Koşulu ID | İlgili Gereksinim | Test Koşulu Açıklaması |
| :---: | :---: | :--- |
| **TK-01** | G1 | `vize`, `final` ve `but` için `0–100` aralığındaki geçerli tam sayıların kabul edilmesi |
| **TK-02** | G1 | `vize`, `final` ve `but` için aralık dışı (`< 0`, `> 100`) değerlerde `ValueError` fırlatılması |
| **TK-03** | G1 | `vize`, `final` ve `but` için tam sayı olmayan tiplerde (`float`, `str`, `bool`, vize/final için `None`) `ValueError` fırlatılması |
| **TK-04** | G2 | `but` parametresi `None` olduğunda hem ortalamada hem barajda `final` notunun kullanılması |
| **TK-05** | G2 | `but` parametresi verildiğinde (`but=0` dâhil) hem ortalamada hem barajda `final` yerine `but` notunun kullanılması |
| **TK-06** | G3 | Ortalamanın `vize × 0,40 + etkin_final × 0,60` formülüyle doğru hesaplanması |
| **TK-07** | G3 | Ondalıklı ortalamaların en yakın tam sayıya yuvarlanması (`.2`, `.4` aşağı; `.6`, `.8` yukarı) |
| **TK-08** | G4 | Etkin final (final veya verilmişse bütünleme) `< 50` olduğunda ortalamadan bağımsız `FF` dönmesi |
| **TK-09** | G4 | Etkin final tam `50` veya üzeri olduğunda barajdan kalınmayıp ortalamaya göre harf notu dönmesi |
| **TK-10** | G5 | Yuvarlanmış ortalamanın 9 harf notu aralığının (`AA, BA, BB, CB, CC, DC, DD, FD, FF`) her birine ve geçiş sınırlarına doğru eşlenmesi |

---

## 6. Ürün Risk Analizi (Bileşen 6 Taslağı)

### 6.1. Ürün Riskleri ve Puanlama Tablosu

*Puanlama ölçeği: Olasılık (1 = Çok Düşük … 5 = Çok Yüksek), Etki (1 = Çok Düşük … 5 = Çok Yüksek), Risk Düzeyi = Olasılık × Etki (1–25).*

| Risk ID | Ürün Riski | İlgili Gereksinim | Olasılık (1–5) | Etki (1–5) | Risk Düzeyi | Öncelik |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **R-01** | **Baraj kuralının yanlış uygulanması:** Etkin final tam `50` iken haksız `FF` verilmesi veya `< 50` iken barajın atlanıp geçer not verilmesi | G4 | 4 | 5 | **20** | Kritik |
| **R-02** | **Bütünleme notunun final yerine geçmemesi:** Bütünleme notunun baraj kontrolünde kullanılmaması ya da `but=0` gibi uç değerlerin yok sayılması | G2 | 4 | 5 | **20** | Kritik |
| **R-03** | **Ortalama yuvarlama hatası:** En yakın tam sayıya yuvarlama yerine aşağı kırpma (`int`/floor) yapılmasıyla sınır öğrencilerde bir alt harf notu çıkması | G3 | 4 | 4 | **16** | Yüksek |
| **R-04** | **Geçersiz girdi doğrulama eksikliği:** Özellikle `but` parametresi veya `bool`/`float`/sınır dışı değerler için `ValueError` fırlatılmaması | G1 | 3 | 4 | **12** | Orta-Yüksek |
| **R-05** | **Harf notu geçiş sınırlarında kayma:** `90, 85, 80, 70, 60, 55, 50, 45` sınırlarında `>=` / `>` hatası nedeniyle yanlış harf notu dönmesi | G5 | 3 | 4 | **12** | Orta-Yüksek |
| **R-06** | **Ağırlık katsayısı veya kayan nokta sapması:** `%40` / `%60` ağırlıklarının ters uygulanması veya floating-point hassasiyet kaynaklı yanlış ortalama | G3 | 2 | 4 | **8** | Orta |

### 6.2. Risk Önceliklendirmesinin Test Tasarımına Yansıması

* **Kritik Riskler (R-01, R-02 — Risk Düzeyi 20):** Test tasarımında en yüksek önceliğe alınmıştır. Baraj sınırı (`49, 50, 51`) için **3 değerli BVA** uygulanacak; `final` ve `but` kombinasyonları (düşük final + yüksek bütünleme, yüksek final + düşük bütünleme, `but=0` durumu) **1. Karar Tablosu** ve **keşif testi / hata tahmini** oturumunun ana odağı olacaktır.
* **Yüksek Risk (R-03 — Risk Düzeyi 16):** Ondalık kısmı `.4` ve `.6` olan ortalama kombinasyonları (özellikle harf notu geçiş sınırlarının hemen altında kalan `89,6`, `84,6`, `79,6` gibi değerler) hem **2. Karar Tablosu** hem de sınır testleriyle özellikle hedeflenecektir.
* **Orta-Yüksek Riskler (R-04, R-05 — Risk Düzeyi 12):** Tüm parametreler (`vize`, `final`, `but`) için geçersiz denklik payları (negatif, `>100`, `float`, `bool`, `str`) ayrı ayrı test edilecek; 9 harf aralığının tamamı **2 değerli ve 3 değerli BVA** ile kapsanacaktır.
* **Orta Risk (R-06 — Risk Düzeyi 8):** Simetrik olmayan vize–final çiftleri (ör. `vize=100, final=50` → `70 CB` ile `vize=50, final=100` → `80 BB`) kullanılarak katsayıların doğru uygulandığı doğrulanacaktır.
