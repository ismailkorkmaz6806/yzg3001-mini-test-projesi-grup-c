# 7. Hata Raporları ve Değerlendirme (Bileşen 7)

**Grup:** Grup C  
**Sistem:** Sistem 3 – Harf Notu Hesaplama (`sistemler/not_hesaplama.py`)  
**Hazırlayan:** İsmail Korkmaz (Test Yöneticisi)

---

## 7.1. Hata Raporları (Ek A Şablonu)

Yapılan kara kutu, beyaz kutu ve keşif testleri sonucunda `sistemler/not_hesaplama.py` içinde **5 ayrı kök hata (`H-01` – `H-05`)** tespit edilmiştir. Tüm hatalar aşağıda Ek A şablonuna uygun, tekrar üretilebilir biçimde raporlanmıştır.

### H-01: Bütünleme (`but`) parametresi için girdi doğrulaması yapılmıyor

| Alan | İçerik |
| :--- | :--- |
| **Kimlik** | H-01 |
| **Başlık** | Bütünleme (`but`) parametresi geçerlilik ve tip kontrolünden geçirilmediği için geçersiz girdilerde `ValueError` fırlatılmıyor |
| **Tarih ve raporlayan** | 22.12.2026 — İsmail Korkmaz |
| **Test nesnesi ve ortam** | `sistemler/not_hesaplama.py`, Python 3.13.3 (Windows 11, `pytest 9.2.0`) ve Python 3.10+ (Linux) |
| **İlgili gereksinim ve test durumu** | G1 (ve genel `ValueError` kuralı); `TD-15`, `TD-16`, `TD-17`, `TD-18`, `TD-19`, `TD-41`, `TD-46`, `TD-88` |
| **Tekrar üretme adımları** | 1. `from not_hesaplama import harf_notu` ile fonksiyonu içe aktarın.<br>2. `harf_notu(70, 70, -3)` (aralık altı), `harf_notu(70, 70, 110)` (aralık üstü), `harf_notu(70, 70, 60.5)` (`float`), `harf_notu(70, 70, True)` (`bool`), `harf_notu(70, 70, "60")` (`str`) ve `harf_notu(70, 70, -50)` çağrılarını çalıştırın. |
| **Beklenen sonuç** | G1 gereği bütünleme notu `0–100` arasında tam sayı (`int`, `bool` hariç) olmalıdır; yukarıdaki tüm geçersiz girdiler için `ValueError` fırlatılmalıdır. |
| **Gerçekleşen sonuç** | Satır 18–19'da yalnızca `vize` ve `final` doğrulanmakta, `but` için `_not_dogrula` çağrılmamaktadır. Aralık dışı ve `float`/`bool` girdilerde `ValueError` fırlatılmadan harf notu dönmektedir (ör. `but=110` → `"AA"`, `but=-50` → `"FF"`). `but="60"` çağrısında ise satır 25'te `TypeError: can't multiply sequence by non-int of type 'float'`, keşif testinde `but=float("inf")` için `OverflowError` fırlatılmaktadır. |
| **Önem derecesi (severity)** | **Yüksek** — Geçersiz bütünleme notlarıyla sistem sessizce yanlış harf notu üretmekte veya beklenmeyen `TypeError`/`OverflowError` ile çökmektedir. |
| **Öncelik (priority)** | **Yüksek** — `but is not None` koşuluyla tek satırlık `_not_dogrula(but, "Bütünleme")` çağrısı eklenerek hemen giderilmelidir. |
| **Hatayı bulan teknik** | Denklik payları (`TD-15`–`TD-19`), 2 & 3 değerli BVA (`TD-41`, `TD-46`), beyaz kutu eksik dal testi (`TD-88`) ve keşif testi / hata tahmini (`float("inf")`, `1000`, `False`) |
| **Kanıt** | `kanitlar/pytest_hata_cikti.txt`: `FAILED test_ep_gecersiz_girdiler[TD-15-G1-70-70--3] — Failed: DID NOT RAISE ValueError`; `FAILED test_ep_gecersiz_girdiler[TD-19-G1-70-70-60] — TypeError: can't multiply sequence by non-int of type 'float'` |

---

### H-02: Baraj kontrolü bütünleme notu yerine eski final notu üzerinden yapılıyor

| Alan | İçerik |
| :--- | :--- |
| **Kimlik** | H-02 |
| **Başlık** | Bütünleme notu girildiğinde baraj kontrolü `but` yerine `final` üzerinden yapılıyor |
| **Tarih ve raporlayan** | 22.12.2026 — İsmail Korkmaz |
| **Test nesnesi ve ortam** | `sistemler/not_hesaplama.py`, Python 3.13.3 (Windows 11, `pytest 9.2.0`) |
| **İlgili gereksinim ve test durumu** | G2, G4; `TD-14`, `TD-50`, `TD-51`, `TD-52`, `TD-78`, `TD-79` |
| **Tekrar üretme adımları** | 1. Düşük final + yüksek bütünleme senaryosu için `harf_notu(70, 30, 80)` çağrısını yapın.<br>2. Yüksek final + düşük bütünleme senaryosu için `harf_notu(80, 90, 40)` çağrısını yapın. |
| **Beklenen sonuç** | G2 ve G4 gereği bütünleme notu hem ortalamada hem baraj kontrolünde finalin yerine geçmelidir: `harf_notu(70, 30, 80)` → `"CB"` (ort. 76), `harf_notu(80, 90, 40)` → `"FF"` (bütünleme baraj altı). |
| **Gerçekleşen sonuç** | Satır 21'deki `if final <= BARAJ:` kontrolü `etkin_final` belirlenmeden (satır 24) önce `final` üzerinde çalışmaktadır. Bu nedenle `harf_notu(70, 30, 80)` → `"FF"` (geçmesi gereken öğrenci kaldı), `harf_notu(80, 90, 40)` → `"DC"` (kalması gereken öğrenci geçti) döndürmektedir. |
| **Önem derecesi (severity)** | **Kritik** — Bütünleme sınavının temel işlevini bozar; bütünlemeden geçen öğrencileri bırakır, bütünlemeden kalan öğrencileri geçirir. |
| **Öncelik (priority)** | **Yüksek** — Doğrudan geçme/kalma kararını etkilediği için acil düzeltilmelidir. |
| **Hatayı bulan teknik** | Denklik payları (`TD-14`), 2 & 3 değerli BVA (`TD-50`, `TD-51`, `TD-52`), Karar Tablosu Grup 1 (`TD-78`, `TD-79`) ve keşif testi |
| **Kanıt** | `kanitlar/pytest_hata_cikti.txt`: `FAILED test_karar_tablosu_grup1[TD-78-G2,G4-70-30-80-CB] — AssertionError: assert 'FF' == 'CB'`; `FAILED test_karar_tablosu_grup1[TD-79-G2,G4-80-90-40-FF] — AssertionError: assert 'DC' == 'FF'` |

---

### H-03: Baraj sınırında `< 50` yerine `<= 50` kullanılması (off-by-one hatası)

| Alan | İçerik |
| :--- | :--- |
| **Kimlik** | H-03 |
| **Başlık** | Final notu tam 50 olduğunda baraj geçilmesi gerekirken sistem doğrudan `"FF"` döndürüyor |
| **Tarih ve raporlayan** | 22.12.2026 — İsmail Korkmaz |
| **Test nesnesi ve ortam** | `sistemler/not_hesaplama.py`, Python 3.13.3 (Windows 11, `pytest 9.2.0`) |
| **İlgili gereksinim ve test durumu** | G4 (B5); `TD-23`, `TD-48`, `TD-56`, `TD-58` *(ayrıca `TD-82` üzerinde maskeleme)* |
| **Tekrar üretme adımları** | 1. `harf_notu(100, 50)` çağrısını çalıştırın.<br>2. Karşılaştırma için `harf_notu(100, 49)` ve `harf_notu(100, 51)` çağrılarını çalıştırın. |
| **Beklenen sonuç** | G4 gereği yalnızca `50`'nin altındaki (`< 50`) final notları barajdan kalır. `harf_notu(100, 50)` için ortalama `70,0` olduğundan `"CB"` dönmelidir. |
| **Gerçekleşen sonuç** | Satır 21'de `if final <= BARAJ:` (`<= 50`) yazıldığı için `harf_notu(100, 50)` doğrudan `"FF"` döndürmektedir (`49 → "FF"`, `50 → "FF"`, `51 → "CB"`). Aynı şekilde `(50, 50)` için `"DD"` yerine `"FF"`, `(40, 50)` için `"FD"` yerine `"FF"` dönmektedir. |
| **Önem derecesi (severity)** | **Kritik** — Tam baraj notu olan 50'yi alan tüm öğrenciler ortalamaları ne olursa olsun haksız yere dersten kalmaktadır. |
| **Öncelik (priority)** | **Yüksek** — Geçme/kalma sınırını doğrudan etkileyen kritik bir mantık hatasıdır. |
| **Hatayı bulan teknik** | 2 & 3 değerli BVA (`TD-48`, `TD-56`, `TD-58`), denklik payları (`TD-23`) ve keşif testi |
| **Kanıt** | `kanitlar/pytest_hata_cikti.txt`: `FAILED test_bva_baraj_sinirlari[TD-48-G4-100-50-None-CB] — AssertionError: assert 'FF' == 'CB'`; `FAILED test_bva_harf_gecis_sinirlari[TD-58-G5-50-50-None-DD] — AssertionError: assert 'FF' == 'DD'` |

---

### H-04: Bütünleme notu `0` girildiğinde *falsy* kabul edilerek yok sayılıyor

| Alan | İçerik |
| :--- | :--- |
| **Kimlik** | H-04 |
| **Başlık** | `but=0` verildiğinde Python *falsy* değerlendirmesi nedeniyle bütünleme notu yerine `final` kullanılıyor |
| **Tarih ve raporlayan** | 22.12.2026 — İsmail Korkmaz |
| **Test nesnesi ve ortam** | `sistemler/not_hesaplama.py`, Python 3.13.3 (Windows 11, `pytest 9.2.0`) |
| **İlgili gereksinim ve test durumu** | G1, G2, G4 (B2); `TD-42` |
| **Tekrar üretme adımları** | 1. `harf_notu(70, 70, 0)` çağrısını çalıştırın. |
| **Beklenen sonuç** | `but=0` geçerli bir bütünleme notudur (`0–100`); G2 ve G4 gereği finalin yerine geçmeli ve baraj (`< 50`) nedeniyle `"FF"` dönmelidir. |
| **Gerçekleşen sonuç** | Satır 24'teki `etkin_final = but if but else final` ifadesinde `0` *falsy* değerlendirildiği için `etkin_final` değeri `0` yerine `final` (`70`) olarak atanmakta ve fonksiyon `"FF"` yerine `"CB"` döndürmektedir. *(Not: Satır 21 düzeltilip `etkin_final` kullanılsa bile satır 24'te `but is not None` yazılmadıkça bu hata devam edecektir.)* |
| **Önem derecesi (severity)** | **Kritik** — Bütünleme sınavından 0 alan bir öğrenci eski final notuyla dersten geçmiş görünmektedir. |
| **Öncelik (priority)** | **Yüksek** — Basit bir `but is not None` düzeltmesiyle çözülebilir ve ciddi not hatasına yol açmaktadır. |
| **Hatayı bulan teknik** | 2 & 3 değerli BVA (`TD-42` — `but` alt sınırı `0`) ve keşif testi / hata tahmini |
| **Kanıt** | `kanitlar/pytest_hata_cikti.txt`: `FAILED test_bva_gecerli_girdi_sinirlari[TD-42-G1,G2,G4-70-70-0-FF] — AssertionError: assert 'CB' == 'FF'` |

---

### H-05: Ortalama en yakın tam sayıya yuvarlanmak yerine `int()` ile aşağı kırpılıyor

| Alan | İçerik |
| :--- | :--- |
| **Kimlik** | H-05 |
| **Başlık** | Ondalıklı ortalama değerleri en yakın tam sayıya yuvarlanmıyor, `int()` ile aşağı kırpılıyor |
| **Tarih ve raporlayan** | 22.12.2026 — İsmail Korkmaz |
| **Test nesnesi ve ortam** | `sistemler/not_hesaplama.py`, Python 3.13.3 (Windows 11, `pytest 9.2.0`) |
| **İlgili gereksinim ve test durumu** | G3, G5 (B4); `TD-80`, `TD-81`, `TD-83` *(ve `TD-82` üzerinde H-03 ile maskeli)* |
| **Tekrar üretme adımları** | 1. `harf_notu(84, 85)` (ham ortalama `84,6`) çağrısını çalıştırın.<br>2. `harf_notu(89, 90)` (ham ortalama `89,6`) ve `harf_notu(29, 55)` (ham ortalama `44,6`) çağrılarını çalıştırın. |
| **Beklenen sonuç** | G3 gereği ortalama en yakın tam sayıya yuvarlanmalıdır (`84,6 → 85 "BA"`, `89,6 → 90 "AA"`, `44,6 → 45 "FD"`). |
| **Gerçekleşen sonuç** | Satır 26'da `yuvarlanmis = int(ortalama)` kullanıldığı için ondalık kısım atılmakta (`84,6 → 84`, `89,6 → 89`, `44,6 → 44`) ve sırasıyla `"BB"`, `"BA"`, `"FF"` döndürülmektedir. |
| **Önem derecesi (severity)** | **Yüksek** — Harf notu geçiş eşiklerinin hemen altında (`.6` veya `.8`) kalan tüm öğrenciler bir alt harf notunu almaktadır (`49,6` durumunda `DD` yerine `FD` ile kalma). |
| **Öncelik (priority)** | **Yüksek** — Çok sayıda öğrenciyi etkileyen doğrudan hesaplama hatasıdır. |
| **Hatayı bulan teknik** | Karar Tablosu Grup 2 (`TD-80`, `TD-81`, `TD-83`) ve keşif testi / hata tahmini |
| **Kanıt** | `kanitlar/pytest_hata_cikti.txt`: `FAILED test_karar_tablosu_grup2[TD-80-G3,G5-84-85-None-BA] — AssertionError: assert 'BB' == 'BA'`; `FAILED test_karar_tablosu_grup2[TD-81-G3,G5-89-90-None-AA] — AssertionError: assert 'BA' == 'AA'`; `FAILED test_karar_tablosu_grup2[TD-83-G3,G5-29-55-None-FD] — AssertionError: assert 'FF' == 'FD'` |

---

## 7.2. Genel Değerlendirme

### Hangi Hatayı Hangi Teknik Buldu?

`sistemler/not_hesaplama.py` yalnızca 29 satırlık küçük bir modül olmasına rağmen içinde **5 farklı kök hata** barındırmaktadır ve çalışmamızın en önemli çıktısı, **hiçbir tekniğin tek başına bu 5 hatanın tamamını bulamadığının** somut verilerle gösterilmesi olmuştur:

| Teknik | H-01 (`but` doğr.) | H-02 (`but` baraj) | H-03 (`<= 50`) | H-04 (`but=0`) | H-05 (`int()`) | Bulunan Hata |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Denklik Payları (EP)** | ✅ | ✅ | ✅ | ❌ | ❌ | **3 / 5** |
| **2 & 3 Değerli BVA** | ✅ | ✅ | ✅ | ✅ *(Tek kara kutu)* | ❌ | **4 / 5** |
| **Karar Tablosu — Grup 1** | ❌ | ✅ | ❌ | ❌ | ❌ | **1 / 5** |
| **Karar Tablosu — Grup 2** | ❌ | ❌ | *(Maskeli)* | ❌ | ✅ *(Tek kara kutu)* | **1 / 5** |
| **Beyaz Kutu (`TD-88` ek testi)** | ✅ | ❌ | ❌ | ❌ | ❌ | **1 / 5** |
| **Keşif Testi / Hata Tahmini** | ✅ *(+ `OverflowError`)* | ✅ | ✅ | ✅ | ✅ | **5 / 5** |

* **Denklik Payları (EP)** geçersiz tiplerdeki (`H-01`), normal bütünleme kullanımındaki (`H-02`) ve tesadüfen `final=50` seçilen asimetrik testteki (`TD-23` → `H-03`) hataları bulmuş; ancak uç değer (`but=0`, `H-04`) ve yuvarlama (`H-05`) hatalarını yakalayamamıştır.
* **Sınır Değer Analizi (BVA)** sistematik teknikler içinde en yüksek yakalama oranına ulaşmıştır (`4/5`). Özellikle **3 değerli BVA**, `TD-47 (49 → FF)`, `TD-48 (50 → FF≠CB)` ve `TD-49 (51 → CB)` üçlüsüyle hatanın tam olarak `< 50` yerine `<= 50` olduğunu kanıtlamış; `TD-51 (but=50)` ve `TD-52 (but=51)` birlikte başarısız olunca sorunun baraj sınırı değil `final` değişkeni (`H-02`) olduğunu hemen ayırt ettirmiştir. `H-04` (`but=0`) hatasını kara kutuda yalnızca BVA yakalayabilmiştir.
* **Karar Tablosu (Grup 2 — Yuvarlama)** ise kara kutu teknikleri arasında **`H-05` (`int()` aşağı kırpma)** hatasını yakalayan **tek teknik** olmuştur. Harf geçiş BVA'sında yuvarlamayı izole etmek için tam sayı (`.0`) ortalamalar seçildiği için BVA bu hatayı görmemiş; ikinci karar tablosunu yuvarlama kuralları üzerine kurmamız hatayı doğrudan açığa çıkarmıştır.
* **Beyaz Kutu ve Kapsama Ölçümü**, kara kutu testleriyle `%93` (`18/19` ifade, `9/10` dal) kalan kapsamı inceleyerek satır `30`'daki erişilemez görünen `return "FF"` dalını ortaya çıkarmış ve `TD-88 (70, 70, -50)` testiyle hem `%100` dal kapsamasına ulaşmış hem de `H-01` için yeni bir kanıt üretmiştir. Ancak `3.4` bölümünde de gösterildiği gibi `%100` dal kapsaması tek başına bu 5 hatadan hiçbirini garanti etmemektedir (eksik doğrulama satırı, yanlış operatör, dalsız `int()` kırpması ve `coverage` tarafından dal sayılmayan satır içi üçlü ifade).
* **Keşif Testi ve Hata Tahmini**, Python'a özgü tuzaklara (`0` falsy, `bool`, `float("inf")`, `int()` kırpma) odaklanarak 5 hatanın tamamını kısa sürede doğrulamış ve ayrıca `but=float("inf")` ile `OverflowError` fırlatıldığını ortaya çıkarmıştır.

### Hangi Teknik Beklenenden Az Sonuç Verdi ve Hata Maskelemesi

* **Karar Tablosu Grup 1**, 5 kural içinde yalnızca `H-02`'yi (`TD-78`, `TD-79`) yakalamıştır; çünkü `K1-R1` kuralında tek temsilci olarak geçersiz `final` (`(70, -5, 80)`) seçilmiş, kod da `final`'ı doğruladığı için `H-01` bu tabloda tetiklenmemiştir.
* **Hata Maskelemesi (*Coincidental Correctness*):** 4 testte (`TD-28`, `TD-54`, `TD-85`, `TD-87`) `final=50` olduğu için kod hatalı biçimde baraj dalından `"FF"` dönmüş, ancak beklenen sonuç da `"FF"` olduğu için testler tesadüfen geçmiştir. `TD-82 (49, 50, None)` testinde ise `H-03` (`final <= 50`) hatası önce tetiklenip `"FF"` döndürerek `H-05` (`49,6` yuvarlama) hatasını maskelemiştir.

### Bir Dahaki Sefere Neyi Farklı Yapardık?

1. **Karar Tablosu Grup 1'de geçersiz girdi kuralını parametre bazında çoğaltırdık:** `K1=H` için yalnızca `final` değil, `vize` ve `but` geçersiz kombinasyonlarını da birer satırla test ederek `H-01`'in karar tablosunda da görünmesini sağlardık.
2. **Harf sınırı BVA testlerinde `final=50` yerine `final >= 51` tercih ederdik:** Böylece `TD-54`, `TD-56`, `TD-58` ve `TD-82`'de yaşanan `H-03` kaynaklı hata maskelemesi baştan engellenmiş ve her test yalnızca kendi hedeflediği gereksinimi ölçmüş olurdu.
3. **1. haftada belirlenen riskleri doğrudan test şablonlarına öncelik sırasıyla bağlardık:** Yüksek öncelikli riskler (`R1`, `R2`, `R3`) tüm hataların kaynağı olduğu için, test yürütme sırasını risk skoruna göre gruplamak hataların ilk saniyelerde görünmesini kolaylaştırırdı.

---

## 7.3. Yapay Zekâ Araçları Kullanım Beyanı

Bu dönem ödevinde ödev yönergesine uygun olarak kod yazımında ve doküman düzenlemesinde yapay zekâ destekli asistan (**Antigravity**) yardımcı araç olarak kullanılmıştır. Özellikle 1. hafta belirsizlik ve risk tablolarının yapılandırılması, 2. haftada tam sayı ortalama üreten sınır çiftlerinin matematiksel doğrulaması ve karar tablolarının biçimlendirilmesi, 3. haftada `tests/test_not_hesaplama.py` test kodunun `tests/test_ornek.py` şablonuna uygun düzenlenmesi ve 4. haftada tüm bileşenlerin tek bir `rapor.pdf` belgesinde derlenmesinde destek alınmıştır. Tüm test tasarımı kararları, `pytest` ve `coverage` yürütme sonuçları, hata raporları (`H-01`–`H-05`) ve değerlendirme yorumları grup üyeleri tarafından `G1–G5` gereksinimleri ve yerel Python çıktılarıyla birebir doğrulanmıştır; savunmada tüm bölümler grup üyeleri tarafından açıklanacaktır.
