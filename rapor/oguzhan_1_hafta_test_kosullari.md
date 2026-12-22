# YZG3001 – Yazılım Testi Dönem Ödevi (1. Hafta Çalışması — Kara Kutu)

| Alan | Bilgi |
| :--- | :--- |
| **Ders** | YZG3001 – Yazılım Testi (2026–2027 Güz Dönemi) |
| **Grup** | Grup C |
| **Test Edilen Sistem** | Sistem 3: Harf Notu Hesaplama (`sistemler/not_hesaplama.py`) |
| **Hazırlayan** | Oğuzhan İnce — **Kara Kutu Sorumlusu** |
| **Kapsam** | 1. Hafta: Gereksinim İncelemesi, Test Koşulları (`TK-01`–`TK-10`) ve İzlenebilirlik Taslağı |
| **Ekip Üyeleri** | İsmail Korkmaz (Test Yöneticisi), Oğuzhan İnce (Kara Kutu), R. Talha Sarıca (Beyaz Kutu & Otomasyon) |

> **Temel Kural:** `sistemler/not_hesaplama.py` kaynak kodunda hiçbir değişiklik yapılmaz. Tüm test koşulları ve beklenen sonuçlar yalnızca test esası olan gereksinimlere (`G1–G5`) göre belirlenmiştir.

---

## 1. Test Esası Özeti (`G1–G5`)

**Fonksiyon İmzası:**
```python
harf_notu(vize: int, final: int, but: int | None = None) -> str
```

**Genel Kural:** Ödev yönergesine göre tüm geçersiz girdiler için sistem `ValueError` fırlatmalıdır.

| ID | Gereksinim Metni |
| :--- | :--- |
| **G1** | Vize, final ve bütünleme notları `0–100` arasında tam sayılardır. (Geçersiz girdiler için `ValueError` fırlatılmalıdır.) |
| **G2** | Bütünleme notu verilmişse final notunun yerine geçer; hem ortalamada hem baraj kontrolünde final yerine bütünleme notu kullanılır. |
| **G3** | `Ortalama = vize × 0,40 + final × 0,60`. Ortalama en yakın tam sayıya yuvarlanır (örneğin `84,6 → 85`; `84,4 → 84`). |
| **G4** | Final (veya bütünleme) notu `50`'nin altındaysa ortalamadan bağımsız olarak not `FF`'tir. |
| **G5** | Yuvarlanmış ortalamaya göre harf notu: `90–100 AA`, `85–89 BA`, `80–84 BB`, `70–79 CB`, `60–69 CC`, `55–59 DC`, `50–54 DD`, `45–49 FD`, `0–44 FF`. |

---

## 2. Gereksinim Belirsizlikleri İncelemesi (Kara Kutu Perspektifi)

Test Yöneticisi İsmail Korkmaz tarafından belirlenen `B1–B5` belirsizlikleri kara kutu test tasarımı açısından incelenmiş, her birinin 2. haftadaki tekniklere etkisi ve ek gözlem (`B6`) aşağıda kayıt altına alınmıştır:

| No | İlgili Ger. | Belirsiz Nokta | Grup Varsayımı | Kara Kutu Tasarımına Etkisi |
| :--- | :---: | :--- | :--- | :--- |
| **B1** | G1, G2 | Bütünleme notu geçerli girildiğinde, kullanılmayacak olan `final` notu geçersizse (ör. `-5` veya `105`) hata fırlatılmalı mı? | `G1` tüm girdiler için geçerlidir. `but` geçerli olsa bile `final` geçersizse `ValueError` fırlatılır. | Karar Tablosu (Grup 1) ve geçersiz denklik paylarında `(vize=70, final=-5, but=80)` gibi kombinasyonlar test edilecektir. |
| **B2** | G1, G2 | `but=0` verildiğinde (Python'da falsy) bütünleme girilmiş mi sayılır, yoksa `None` gibi mi davranılır? | `but=0` geçerli bir tam sayı nottur; `final` yerine geçer ve baraj (`< 50`) nedeniyle `FF` döner. | Sınır Değer Analizi (`but=0`) ve Karar Tablosu (Grup 1) içinde mutlaka ayrı test durumu olarak yer alacaktır. |
| **B3** | G1 | Python'da `bool` tipi `int` alt sınıfıdır (`True/False`). `bool` veya `80.0` gibi `float` girdiler geçerli sayılır mı? | `bool` ve `float` tipleri geçerli not değildir; `ValueError` fırlatılmalıdır. | Denklik paylarında her parametre için `bool` (`True`/`False`) ve `float` (`80.0`, `75.5`) ayrı geçersiz paylar olarak tanımlanacaktır. |
| **B4** | G3 | Ondalık kısmı `.5` olan değerlerin yuvarlama yönü metinde belirtilmemiştir. | Girdiler tam sayı olduğundan `(2×vize + 3×etkin_final) / 5` işleminin ondalık kısmı yalnızca `.0, .2, .4, .6, .8` olabilir; `.5` oluşmaz. `.2/.4` aşağı, `.6/.8` yukarı yuvarlanır. | Karar Tablosu (Grup 2) ve BVA'da özellikle `.4` ve `.6` üreten `(vize, final)` çiftleri seçilerek aşağı kırpma (`int()`/`floor`) hataları yakalanacaktır. |
| **B5** | G4 | "50'nin altındaysa" ifadesinde `50` değerinin barajdan geçip geçmediği sınır olarak netleştirilmelidir. | `50` değeri 50'nin altı değildir (`< 50` kalır, `>= 50` geçer). Etkin final tam `50` ise ortalamaya göre harf notu verilir. | Baraj sınırı için 3 değerli BVA (`49, 50, 51`) uygulanacaktır. |
| **B6** *(Ek)* | G1 | Sayısal görünümlü metin (`"80"`), boş metin (`""`) veya `vize`/`final` için `None` verilmesi durumunda beklenen hata tipi nedir? | Ödev yönergesindeki *"Tüm geçersiz girdiler için sistem ValueError fırlatmalıdır"* kuralı gereği `TypeError` yerine `ValueError` beklenir. | Denklik paylarında `str` ve `None` (`vize`/`final` için) geçersiz payları `ValueError` beklentisiyle test edilecektir. |

---

## 3. Test Koşulları (`TK-01` – `TK-10`)

Her gereksinimden (`G1–G5`) en az bir test koşulu türetilmiştir. Koşul numaraları, 1. Hafta Test Yöneticisi taslağıyla birebir uyumludur:

| Koşul ID | Gereksinim | Test Koşulu | Kara Kutu Doğrulama Odağı |
| :---: | :---: | :--- | :--- |
| **TK-01** | G1 | `vize`, `final` ve `but` için `0–100` aralığındaki geçerli tam sayıların kabul edilmesi | Alt/üst sınır (`0`, `100`) ve orta geçerli değerler; `but=None` dâhil geçerli çağrılar |
| **TK-02** | G1 | `vize`, `final` ve `but` için aralık dışı (`< 0` veya `> 100`) değerlerde `ValueError` fırlatılması | Her parametre için `-1`, `101` (sınır dışı) ve uç negatif/pozitif değerler (`B1` dâhil) |
| **TK-03** | G1 | `vize`, `final` ve `but` için tam sayı olmayan tiplerde (`float`, `str`, `bool`; `vize`/`final` için `None`) `ValueError` fırlatılması | `True`, `False`, `80.0`, `75.5`, `"80"`, `None` girdileri (`B3`, `B6`) |
| **TK-04** | G2 | `but` verilmediğinde (`None`) hem ortalamada hem baraj kontrolünde `final` notunun kullanılması | 2 parametreli çağrı ve açıkça `but=None` çağrısının eşdeğer davranması |
| **TK-05** | G2 | `but` verildiğinde (`but=0` dâhil) hem ortalamada hem barajda `final` yerine `but` notunun kullanılması | Düşük final + yüksek büt, yüksek final + düşük büt ve `but=0` (`B2`) senaryoları |
| **TK-06** | G3 | Ortalamanın `vize × 0,40 + etkin_final × 0,60` formülüyle hesaplanması | Asimetrik çiftlerle (ör. `vize=100, final=50 → 70` vs `vize=50, final=100 → 80`) ağırlıkların ters uygulanmadığının doğrulanması |
| **TK-07** | G3 | Ondalıklı ortalamaların en yakın tam sayıya yuvarlanması (`.2` ve `.4` aşağı; `.6` ve `.8` yukarı) | Harf geçiş sınırlarında `.4` ve `.6` üreten çiftler (ör. `84,4 → 84 BB`, `84,6 → 85 BA`) (`B4`) |
| **TK-08** | G4 | Etkin final `50`'nin altındaysa ortalamadan bağımsız olarak `FF` dönmesi | Yüksek vize ile ortalama `>= 50` olsa bile (ör. `vize=100, final=49 → ort=69,4`) `FF` dönmesi |
| **TK-09** | G4 | Etkin final `50` veya üzeri olduğunda barajdan kalınmayıp ortalamaya göre harf notu dönmesi | `etkin_final=50` ve `51` değerlerinde barajın aşılarak ortalamaya göre harf notu üretilmesi (`B5`) |
| **TK-10** | G5 | Yuvarlanmış ortalamanın 9 harf aralığına (`AA, BA, BB, CB, CC, DC, DD, FD, FF`) doğru eşlenmesi | 9 harf aralığının tamamı ve 8 iç geçiş sınırındaki (`45, 50, 55, 60, 70, 80, 85, 90`) 2 ve 3 değerli sınır testleri |

---

## 4. Gereksinim – Test Koşulu – Risk – Test Durumu İzlenebilirlik Tablosu (1. Hafta Taslağı)

> **Not:** `TD-xx` sütunu, 2. haftada oluşturulacak test durumlarının planlanan kimlik aralıklarını gösterir. 2. hafta sonunda kesinleşen her `TD-xx` kimliği bu tabloya işlenecek ve 3. hafta başında Beyaz Kutu & Otomasyon Sorumlusuna (`tests/test_not_hesaplama.py`) aktarılacaktır.

| Gereksinim | Koşul ID | İlgili Belirsizlik | İlgili Risk (Öncelik) | Uygulanacak Kara Kutu Teknikleri (2. Hafta) | Planlanan `TD-xx` Grubu |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **G1** | TK-01 | — | R4 (Orta – 12) | Denklik Payları (Geçerli), 2 & 3 Değerli BVA (`0, 1, 99, 100`) | `TD-01` – `TD-06` *(Taslak)* |
| **G1** | TK-02 | B1 | R4 (Orta – 12) | Denklik Payları (Geçersiz Aralık), 2 & 3 Değerli BVA (`-1, 101`), Karar Tablosu (Grup 1) | `TD-07` – `TD-14` *(Taslak)* |
| **G1** | TK-03 | B3, B6 | R4 (Orta – 12) | Denklik Payları (Geçersiz Tip: `float, bool, str, None`) | `TD-15` – `TD-22` *(Taslak)* |
| **G2** | TK-04 | — | R2 (Yüksek – 20) | Karar Tablosu (Grup 1) | `TD-23` – `TD-25` *(Taslak)* |
| **G2** | TK-05 | B1, B2 | R2 (Yüksek – 20) | Denklik Payları, 3 Değerli BVA (`but=0`), Karar Tablosu (Grup 1) | `TD-26` – `TD-31` *(Taslak)* |
| **G3** | TK-06 | — | R6 (Düşük – 8) | Denklik Payları (Asimetrik vize–final çiftleri) | `TD-32` – `TD-34` *(Taslak)* |
| **G3** | TK-07 | B4 | R3 (Yüksek – 16) | Karar Tablosu (Grup 2), Sınır Yuvarlama Testleri (`.2, .4, .6, .8`) | `TD-35` – `TD-42` *(Taslak)* |
| **G4** | TK-08 | B5 | R1 (Yüksek – 20) | 2 & 3 Değerli BVA (`etkin_final=49`), Karar Tablosu (Grup 1) | `TD-43` – `TD-46` *(Taslak)* |
| **G4** | TK-09 | B5 | R1 (Yüksek – 20) | 2 & 3 Değerli BVA (`etkin_final=50, 51`), Karar Tablosu (Grup 1) | `TD-47` – `TD-50` *(Taslak)* |
| **G5** | TK-10 | — | R5 (Orta – 12) | Denklik Payları (9 Harf Payı), 2 & 3 Değerli BVA (Tüm Harf Sınırları), Karar Tablosu (Grup 2) | `TD-51` – `TD-75` *(Taslak)* |

---

## 5. 2. Hafta Kara Kutu Tasarımı İçin Ön Hazırlık Kapsamı

Ödev yönergesine göre Sistem 3 durum geçişi içermediğinden **Bileşen 2** aşağıdaki alt başlıklarla hazırlanacaktır:

1. **Bileşen 2.1 — Denklik Payları (EP):**
   - `vize`: Geçerli `[0, 100]` tam sayı; Geçersiz `< 0`, `> 100`, `float`, `bool`, `str`, `None`.
   - `final`: Geçerli `[0, 100]` tam sayı; Geçersiz `< 0`, `> 100`, `float`, `bool`, `str`, `None`.
   - `but`: Geçerli `None`, `[0, 100]` tam sayı (`0` dâhil); Geçersiz `< 0`, `> 100`, `float`, `bool`, `str`.
   - Çıktı (Harf Notu): 9 geçerli harf payı (`AA, BA, BB, CB, CC, DC, DD, FD, FF`) + geçersiz girdi (`ValueError`).
   - Her pay en az bir test durumuyla kapsanacak ve Denklik Payı Kapsama Oranı (`%100`) hesaplanacaktır.
2. **Bileşen 2.2 — Sınır Değer Analizi (2 Değerli ve 3 Değerli BVA):**
   - Girdi geçerlilik sınırları: `(-1, 0, 1)` ve `(99, 100, 101)`.
   - Baraj sınırı (`G4`): `(49, 50, 51)` (hem `final` hem `but` için).
   - Harf notu geçiş sınırları (`G5`): `44/45/46`, `49/50/51`, `54/55/56`, `59/60/61`, `69/70/71`, `79/80/81`, `84/85/86`, `89/90/91`, `99/100`.
   - 2 değerli ve 3 değerli BVA arasındaki fark somut bir örnekle açıklanacaktır.
3. **Bileşen 2.3 — Karar Tablosu (İki Farklı Kural Grubu):**
   - **1. Kural Grubu:** Girdi geçerliliği (`vize`, `final`, `but`), bütünleme kullanımı (`but` var/yok) ve baraj kontrolü (`etkin_final < 50`).
   - **2. Kural Grubu:** Ortalama yuvarlama (`.0`, `.2/.4` aşağı, `.6/.8` yukarı) ve harf notu eşiği atama kuralları.
   - Her iki grup için önce tam tablo çıkarılacak, ardından sadeleştirme yapılacak ve hangi sütunların neden birleştirildiği açıklanacaktır.
4. **Test Durumu Standardı:** Her test durumu en az `Kimlik (TD-xx) | İlgili Test Koşulu (TK-xx) | Ön Koşul | Girdi | Beklenen Sonuç` alanlarını içerecektir.

---

## 6. Yapay Zekâ Kullanım Notu (1. Hafta)

*Ödev yönergesindeki yapay zekâ kullanım kuralı gereği final raporda birleştirilmek üzere not:* Bu 1. hafta belgesinin taslak yapısının oluşturulması, gereksinim belirsizliklerinin kara kutu perspektifinden kontrol edilmesi ve izlenebilirlik matrisinin düzenlenmesinde yapay zekâ destekli asistan (Antigravity) kullanılmış; tüm gereksinimler, test koşulları ve varsayımlar yönerge ile birebir karşılaştırılarak doğrulanmıştır.
