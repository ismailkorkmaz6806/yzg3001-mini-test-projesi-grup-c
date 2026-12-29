# YZG3001 – Yazılım Testi | Grup C Detaylı Sunum ve Çapraz Savunma Çalışma Rehberi

**Grup C:** İsmail Korkmaz (Test Yöneticisi) · Oğuzhan İnce (Kara Kutu) · R. Talha Sarıca (Beyaz Kutu & Otomasyon)  
**Sistem 3:** Harf Notu Hesaplama (`sistemler/not_hesaplama.py`)  
**Amaç:** Savunmada (40 puan bireysel: 6 dk Sunum + 4 dk Canlı Görev + 5 dk Soru-Cevap) hoca **her üyeye diğer üyelerin bölümlerinden de** soru sorabilir. Bu rehberi okuyan her üye hem kendi bölümünü hem diğer iki arkadaşının yaptığı her tabloyu, kodu ve gerekçeyi adı gibi bilecektir.

---

## 1. Tek Bakışta Tüm Proje (Herkesin Ezbere Bilmesi Gereken Sayılar)

| Başlık | Kesin Değer |
| :--- | :--- |
| **Test Nesnesi** | `sistemler/not_hesaplama.py` — 29 satır, 19 çalıştırılabilir ifade, 10 dal (kod **hiç değiştirilmedi**) |
| **Test Esası** | `G1–G5` (5 gereksinim) + `G0` (tüm geçersiz girdilerde `ValueError`) |
| **Belirsizlikler & Koşullar** | `B1–B6` (6 belirsizlik ve varsayım) · `TK-01` – `TK-10` (10 test koşulu) |
| **Ürün Riskleri** | `R1–R6` (6 risk; en yüksekler: `R1=20`, `R2=20`, `R3=16`) |
| **Denklik Payları (EP)** | 21 girdi payı (4 geçerli, 17 geçersiz) + 10 çıktı payı (9 harf + `ValueError`) = **31/31 (%100)** |
| **Test Durumları** | 87 kara kutu (`TD-01`–`TD-87`) + 1 beyaz kutu ek testi (`TD-88`) = **88 test** (`test_ornek.py` dâhil 94) |
| **Yürütme Sonucu** | **65 başarılı, 23 başarısız** (`tests/test_ornek.py` dâhil `71 passed, 23 failed`) |
| **Kapsama (Coverage)** | İlk: **%93** (`18/19` ifade, `9/10` dal, eksik satır `30`) → `TD-88` sonrası: **%100 ifade (`19/19`), %100 dal (`10/10`)** |
| **Bulunan Kök Hatalar** | **5 kök hata (`H-01` – `H-05`)** — 5'i de kara kutuyla, 5'i de keşif testiyle yakalandı |
| **Hata Maskelemesi** | 5 testte (`TD-28, TD-54, TD-85, TD-87` tesadüfen geçti; `TD-82` çift hatalı maskeleme) |

### Test Edilen Kodun Satır Satır Haritası (Herkes Kodu Tanısın!)

```python
 3: BARAJ = 50
 4: HARF_ARALIKLARI = [
 5:     (90, "AA"), (85, "BA"), (80, "BB"), (70, "CB"),
 6:     (60, "CC"), (55, "DC"), (50, "DD"), (45, "FD"), (0, "FF"),
 7: ]
10: def _not_dogrula(deger, ad):
11:     if isinstance(deger, bool) or not isinstance(deger, int):
12:         raise ValueError(f"{ad} tam sayı olmalıdır")
13:     if not (0 <= deger <= 100):
14:         raise ValueError(f"{ad} 0-100 aralığında olmalıdır")
17: def harf_notu(vize, final, but=None):
18:     _not_dogrula(vize, "Vize")
19:     _not_dogrula(final, "Final")        # <-- H-01: but hic dogrulanmiyor!
21:     if final <= BARAJ:                  # <-- H-02 (but yerine final) + H-03 (< yerine <=)
22:         return "FF"
24:     etkin_final = but if but else final # <-- H-04: but=0 falsy oldugu icin final kullaniliyor!
25:     ortalama = vize * 0.40 + etkin_final * 0.60
26:     yuvarlanmis = int(ortalama)         # <-- H-05: round() yerine int() asagi kirpma!
27:     for alt_sinir, harf in HARF_ARALIKLARI:
28:         if yuvarlanmis >= alt_sinir:
29:             return harf
30:     return "FF"                         # <-- Ilk olcumde eksik kalan satir (TD-88 ile kapandi)
```

---

## 2. Temel Yazılım Testi Kavramları Sözlüğü (Kendi Projemizden Örneklerle)

Savunmada hoca *"Test esası ile test nesnesi farkı ne?"*, *"Test koşulu nedir?"*, *"Dal kapsaması ne demek?"* gibi temel kavramları sorabilir. Her kavramın **sade anlamı + bizim projeden somut örneği** aşağıdadır:

| Kavram | Sade Anlamı (Tek Cümle) | Bizim Projedeki Somut Örneği |
| :--- | :--- | :--- |
| **Test Nesnesi** *(Test Object)* | Test ettiğimiz yazılım, modül veya fonksiyonun kendisi. | `sistemler/not_hesaplama.py` içindeki `harf_notu` fonksiyonu. |
| **Test Esası** *(Test Basis)* | Sistemin **doğru olarak ne yapması gerektiğini** söyleyen kaynak doküman (kod değil, gereksinimlerdir!). | Ödev yönergesindeki `G1–G5` gereksinimleri ve *"geçersiz girdilerde `ValueError`"* kuralı. |
| **Test Koşulu** *(Test Condition)* | Test esasından çıkardığımız, *"neyi test edeceğimizi"* söyleyen genel kontrol maddesi. | `TK-01` – `TK-10` (ör. `TK-08`: *"Etkin final 50'nin altındaysa FF dönmesi"*). |
| **Test Durumu** *(Test Case)* | Bir test koşulunu somut girdi, ön koşul ve kesin beklenen sonuçla sınayan tekil senaryo. | `TD-01` – `TD-88` (ör. `TD-47`: girdi `(100, 49, None)`, beklenen `"FF"`). |
| **İzlenebilirlik** *(Traceability)* | Hangi gereksinimin hangi test koşuluna ve hangi test durumuna bağlandığını gösteren eşleşme tablosu. | `G4 → TK-08 → TD-47`. Canlı görevde bir kural değişince hangi testlerin güncelleneceğini buradan anında görürüz. |
| **Kara Kutu Testi** *(Black-Box)* | Kodun içine hiç bakmadan, yalnızca gereksinimlere göre girdi–çıktı odaklı test tasarımı. | Oğuzhan'ın hazırladığı EP, BVA ve Karar Tablosu testleri (`TD-01`–`TD-87`). |
| **Denklik Payları** *(EP)* | Aynı davranışı üretmesi beklenen girdileri gruplara (paylara) ayırıp her gruptan 1 temsilci ile test etmek. | 21 girdi payı (`0–100`, `<0`, `>100`, `float`, `bool`, `str`, `None`) + 10 çıktı payı (9 harf + `ValueError`) = **31 pay (%100)**. |
| **Sınır Değer Analizi** *(BVA)* | Hatalar en çok aralık uçlarında çıktığı için sınır noktalarını test etme tekniği. **2 değerli:** sınır + dış komşu (`49, 50`). **3 değerli:** alt + sınır + üst (`49, 50, 51`). | Barajda `49→FF`, `50→FF (Fail)`, `51→CB` üçlüsü hatanın tam `<= 50` (`H-03`) olduğunu kanıtladı. |
| **Karar Tablosu** *(Decision Table)* | Birden fazla koşulun kombinasyonlarını ve sonuçlarını tablo yapıp, sonucu değiştirmeyen koşulları `-` ile sadeleştirme tekniği. | Grup 1 (geçerlilik, büt, baraj: `16→5` kural) ve Grup 2 (yuvarlama & harf: `8→6` kural). |
| **Beyaz Kutu Testi** *(White-Box)* | Kodun iç yapısını (satırları, `if/for` dallarını) okuyarak yapılan test ve kapsama ölçümü. | Talha'nın `coverage` ölçümü ve erişilemez görünen satır 30 için yazdığı `TD-88`. |
| **İfade Kapsaması** *(Statement)* | Koddaki çalıştırılabilir satırların yüzde kaçının testler sırasında yürütüldüğü. | İlk ölçüm `18/19 (%94,7)`, `TD-88` sonrası `19/19 (%100)`. |
| **Dal Kapsaması** *(Branch)* | Koddaki her `if`/`for` kararının hem `True` hem `False` yönlerinin yüzde kaçının çalıştırıldığı (ifade kapsamından daha güçlüdür). | İlk ölçüm `9/10 (%90,0)`, `TD-88` sonrası `10/10 (%100)`. |
| **Keşif Testi & Şartname** *(Charter)* | Sabit adımlar olmadan, belirli bir süre (30–45 dk) ve hedefle testçinin deneyimiyle sistemi kurcalaması; **Şartname** bu oturumun hedef/kaynak/amaç planıdır. | İsmail'in 40 dakikalık Ek B oturumu (5 hatayı doğruladı + `float("inf") → OverflowError` buldu). |
| **Hata Tahmini** *(Error Guessing)* | *"Geliştiriciler burada genelde neyi unutur?"* tecrübesiyle özel tuzak girdiler denemek. | Python'da `but=0` falsy (`H-04`), `bool` alt sınıfı (`H-01`), `int()` kırpma (`H-05`). |
| **Hata Maskelemesi** *(Coincidental Correctness)* | Kodda hata olmasına rağmen testin yanlış daldan aynı çıktıyı vererek tesadüfen geçmesi veya bir hatanın diğerini gizlemesi. | `TD-28 (20, 50)` baraj hatasıyla `"FF"` dönüp tesadüfen geçti; `TD-82 (49, 50)`'de `H-03` hatası `H-05`'i gizledi. |
| **Önem (Severity) vs Öncelik (Priority)** | **Severity:** Hatanın kullanıcıya/sisteme verdiği zararın büyüklüğü. **Priority:** Düzeltme aciliyeti. | `H-02` (bütünleme barajı): geçen öğrenci kaldığı için Severity **Kritik**, hemen düzeltilmeli → Priority **Yüksek**. |
| **Ürün Riski** *(Product Risk)* | Sistemin hatalı çalışmasının yol açabileceği zarar olasılığı (`Risk Düzeyi = Olasılık × Etki`). Test önceliğini belirler. | `R1` Baraj (`4×5=20`), `R2` Bütünleme (`4×5=20`), `R3` Yuvarlama (`4×4=16`). |
| **Kullanıcı Hikâyesi, INVEST, Given/When/Then** | Özelliği kullanıcı gözünden anlatan cümle (*Bir… olarak…*), hikâyenin 6'lı kalite kontrolü (**INVEST**), ve test edilebilir kabul koşulları (**Given** ön koşul / **When** eylem / **Then** sonuç). | Bileşen 5'teki öğrenci harf notu hikâyesi ve `KK-01` – `KK-05` kabul kriterleri. |

---

## 3. Bulunan 5 Kök Hata (H-01 – H-05) — 30 Saniyelik Özet Kartları

| Hata | Ne Oluyor? (Tek Cümle) | Kod Satırı | Örnek Çağrı (Beklenen → Gerçekleşen) | Hangi Teknik Buldu? |
| :---: | :--- | :---: | :--- | :--- |
| **H-01** | `but` parametresi doğrulanmıyor | Satır 18–19 | `(70, 70, -3)` → `ValueError` yerine `"FF"` · `(70, 70, "60")` → `TypeError` · `(70, 70, inf)` → `OverflowError` | EP (`TD-15..19`), BVA (`TD-41, 46`), Beyaz Kutu (`TD-88`), Keşif Testi |
| **H-02** | Baraj kontrolü `but` yerine `final` üzerinden yapılıyor | Satır 21 | `(70, 30, 80)` → `"CB"` yerine `"FF"` · `(80, 90, 40)` → `"FF"` yerine `"DC"` | EP (`TD-14`), BVA (`TD-50..52`), Karar Tablosu Grup 1 (`TD-78, 79`), Keşif |
| **H-03** | Barajda `< 50` yerine `<= 50` (off-by-one) yazılmış | Satır 21 | `(100, 50, None)` → `"CB"` yerine `"FF"` · `(50, 50)` → `"DD"` yerine `"FF"` | EP (`TD-23`), BVA (`TD-48, 56, 58`), Keşif |
| **H-04** | `but=0` Python'da *falsy* olduğu için yok sayılıyor | Satır 24 | `(70, 70, 0)` → `"FF"` yerine `"CB"` *(final=70 kullanıldı)* | **Kara kutuda yalnızca BVA (`TD-42`)** + Keşif / Hata Tahmini |
| **H-05** | En yakın tam sayıya yuvarlama yerine `int()` aşağı kırpma | Satır 26 | `(84, 85)` (`84,6`) → `"BA"` yerine `"BB"` · `(89, 90)` (`89,6`) → `"AA"` yerine `"BA"` | **Kara kutuda yalnızca Karar Tablosu Grup 2 (`TD-80, 81, 83`)** + Keşif |

---

## 4. Oğuzhan'ın Bölümünü Adın Gibi Bil (İsmail & Talha İçin Kara Kutu Rehberi)

Hoca **İsmail** veya **Talha**'ya kara kutu tablolarından soru sorduğunda şu 4 noktayı net bilmeniz yeterli:

### 4.1. Denklik Payları (EP) — Neden 31 Pay?
* **Girdi payları (21):**
  * `vize` için 7 pay: 1 geçerli (`0..100 int`) + 6 geçersiz (`<0`, `>100`, `float`, `bool`, `str`, `None`).
  * `final` için 7 pay: aynı 1 geçerli + 6 geçersiz.
  * `but` için 7 pay: **2 geçerli** (`None` + `0..100 int`) + **5 geçersiz** (`<0`, `>100`, `float`, `bool`, `str`). *(Dikkat: `None` `but` için geçerlidir!)*
* **Çıktı payları (10):** 9 harf notu (`AA, BA, BB, CB, CC, DC, DD, FD, FF`) + `ValueError`.
* **Kapsama oranı:** `(31 / 31) × 100 = %100`.
* **Tek geçersiz girdi prensibi:** Aynı testte birden fazla geçersiz girdi verilirse (ör. `(-5, "80")`), ilk parametre hata fırlatıp ikinci parametrenin hatasını gizler (*hata maskelemesi*). Bu yüzden `TD-02`–`TD-19`'da her seferinde yalnızca **tek bir** parametre geçersiz seçildi.

### 4.2. 2 Değerli vs 3 Değerli BVA — Somut Farkı Nasıl Anlatırsın?
* **2 değerli BVA:** Sınırın kendisi ve hemen dışındaki komşu (`49, 50` veya `-1, 0` / `100, 101`).
* **3 değerli BVA:** Sınırın altı, kendisi ve üstü (`49, 50, 51` veya `-1, 0, 1` / `99, 100, 101`).
* **Projemizdeki altın örnek:**
  * `final` barajında `TD-47 (49 → FF)`, `TD-48 (50 → FF, FAIL!)`, `TD-49 (51 → CB)` üçlüsü: `49` ve `51` doğru çalışıp sadece `50` yanlış çalıştığı için hatanın tam olarak `< 50` yerine `<= 50` (**H-03**) olduğu kanıtlandı.
  * `but` barajında `TD-51 (100, 30, 50 → FF)` ve `TD-52 (100, 30, 51 → FF)` **ikisi birden** fail olunca, sorunun `50` sınırı değil eski `final=30` üzerinden baraj bakılması (**H-02**) olduğu anında ayırt edildi.

### 4.3. İki Karar Tablosu — Hangi Sütunlar Neden Birleştirildi?
* **Neden 2 tablo?** Yönerge gereği durum geçişi yalnızca Sistem 5 ve 8'de zorunlu; Sistem 3 durumsuz (*stateless*) olduğundan 2 farklı kural grubu için karar tablosu yaptık:
  1. **Kural Grubu 1 (Geçerlilik, Bütünleme, Baraj — `G1, G2, G4`):** 4 koşul (`K1: Girdiler geçerli mi?`, `K2: but var mı?`, `K3: final>=50?`, `K4: but>=50?`) → `2^4 = 16` sütun → **5 kurala sadeleşti**:
     * `S9–S16 → K1-R1`: Girdiler geçersizse (`K1=H`) diğer koşullar önemsiz (`-`), direkt `ValueError`.
     * `S5, S6 → K1-R2` ve `S7, S8 → K1-R3`: `but=None` (`K2=H`) iken `K4 (but>=50)` anlamsız (`-`).
     * `S1, S3 → K1-R4` ve `S2, S4 → K1-R5`: `but` verildiğinde (`K2=E`) `final` kullanılmadığı için `K3 (final>=50)` sonucu değiştirmez (`-`).
  2. **Kural Grubu 2 (Yuvarlama ve Harf Notu — `G3, G5`):** 3 koşul (`K1: ondalık >= 0,5 (.6/.8)?`, `K2: tam kısım eşik-1 mi?`, `K3: yuvarlanmış ort >= 50?`) → `2^3 = 8` sütun → **6 kurala sadeleşti**:
     * `S5, S7 → K2-R5` ve `S6, S8 → K2-R6`: Ondalık `.0/.2/.4` ise (`K1=H`) aşağı yuvarlanır ve tam kısım değişmez; dolayısıyla `K2` (eşik-1 olup olmaması) harf değiştirmez (`-`).
     * **Kritik bilgi:** `H-05` (`int()` kırpma) hatasını kara kutuda yakalayan **tek teknik** bu 2. tablo oldu (`TD-80, 81, 83`).

### 4.4. Hata Maskelemesi (*Coincidental Correctness*)
* `TD-28 (20, 50)`, `TD-54 (35, 50)`, `TD-85 (34, 50)` ve `TD-87 (36, 50)`: Hepsinde beklenen `"FF"` idi. Kod `final=50` yüzünden yanlışlıkla baraj satırından `"FF"` döndü, ortalama hesabına bile girmedi; ama çıktı `"FF"` tuttuğu için testler **tesadüfen geçti**.
* `TD-82 (49, 50)`: `49,6 → 50 "DD"` yuvarlamasını test etmek için yazılmıştı ama `final=50` olduğu için önce **H-03** tetiklenip `"FF"` döndürdü ve **H-05** yuvarlama hatasını maskeledi.

---

## 5. Talha'nın Bölümünü Adın Gibi Bil (İsmail & Oğuzhan İçin Beyaz Kutu Rehberi)

Hoca **İsmail** veya **Oğuzhan**'a beyaz kutu ve kapsama sorusu sorduğunda şu 4 noktayı net bilmeniz yeterli:

1. **Test dosyası ve yürütme:** `tests/test_not_hesaplama.py` içinde 88 test var (`TD-01`–`TD-87` kara kutu + `TD-88` beyaz kutu). `tests/test_ornek.py` (6 test) korunduğu için `pytest -v` toplam **94 test** çalıştırır (`71 passed, 23 failed`; sadece bizim sistemde `65 passed, 23 failed`).
2. **Komutlar:**
   * `coverage run --branch --include=sistemler/not_hesaplama.py -m pytest`
   * `coverage report -m`
   * `coverage html -d kapsama`
3. **İlk ölçüm neden %93 çıktı ve `TD-88` nasıl %100 yaptı?**
   * İlk ölçüm: `18/19` ifade (%94,7), `9/10` dal (%90,0), birleşik **%93**. Eksik kalan tek yer **satır 30 (`return "FF"`)** ve **`27 -> 30`** (for döngüsünden normal çıkış) dalıydı.
   * Nedeni: `HARF_ARALIKLARI` son elemanı `(0, "FF")` olduğu için geçerli notlarda (`>= 0`) döngü hep satır 29'dan çıkıyordu.
   * Çözüm: `but` doğrulanmadığı için **`TD-88 (70, 70, -50)`** yazıldı → `70×0,40 + (-50)×0,60 = -2,0` → `yuvarlanmis = -2` → tüm `>=` kontrolleri `False` oldu → döngü bitti → **satır 30 çalıştı!** Sonuç: **`19/19` ifade (%100), `10/10` dal (%100)**.
4. **"%100 dal kapsaması tüm hataları bulduğumuz anlamına gelir mi?" — 4 Somut Kanıt:**
   * **Eksik kod dalda görünmez (H-01):** `_not_dogrula(but)` hiç yazılmamış; sadece `vize/final` testleriyle `_not_dogrula` %100 kapsanır ama `but` hatası kaçar.
   * **Yanlış operatör gizlenir (H-02, H-03):** `if final <= 50:` sadece `49` ve `51` ile %100 dal kapsaması alır ve ikisi de geçer; `50` hatası görünmez.
   * **Dalsız hesaplama hatası (H-05):** `yuvarlanmis = int(ortalama)` dal içermez; `(70, 80)` gibi tam sayı üreten tek test satırı %100 kapsar.
   * **Üçlü ifade (`ternary`) dal sayılmaz (H-04):** `coverage.py 7.18.0`, `but if but else final` satırını `num_branches` (10 dal) içine dâhil etmiyor; bu yüzden `but=0` hatası dal kapsamasıyla yakalanamaz.

---

## 6. İsmail'in Bölümünü Adın Gibi Bil (Oğuzhan & Talha İçin Test Yönetimi Rehberi)

Hoca **Oğuzhan** veya **Talha**'ya belirsizlik, risk, kullanıcı hikâyesi, keşif testi veya değerlendirmeden soru sorduğunda:

1. **Belirsizlikler (`B1–B6`):**
   * `B1`: `but` geçerli ama `final` geçersizse (`(70, -5, 80)`) yine de `ValueError` beklenir *(kod bunu doğru yaptı, `TD-75` geçti)*.
   * `B2`: `but=0` falsy değil geçerli nottur → `FF` *(gerçek hata **H-04** çıktı)*.
   * `B3`: `bool` (`True/False`) ve `float` (`80.0`) geçersizdir *(gerçek hata **H-01** çıktı)*.
   * `B4`: **`.5` yuvarlama belirsizliği** — `vize` ve `etkin_final` tam sayı olduğundan `0,4v + 0,6f = (2v+3f)/5` yalnızca `{.0, .2, .4, .6, .8}` üretir, `.5` matematiksel olarak oluşmaz! *(gerçek hata **H-05** çıktı)*.
   * `B5`: "50'nin altı" `50` hariçtir (`< 50`) *(gerçek hata **H-03** çıktı)*.
   * `B6`: `"80"` gibi `str` veya `None` (`vize/final`) için `TypeError` değil `ValueError` beklenir *(gerçek hata **H-01** çıktı: `but="60"` `TypeError` verdi)*.
2. **Risk Analizi (`R1–R6`):**
   * Yüksekler: `R1` Baraj (`4×5=20`), `R2` Bütünleme (`4×5=20`), `R3` Yuvarlama (`4×4=16`) — **üçü de gerçek hataya dönüştü!**
   * Ortalar: `R4` Girdi doğrulama (`3×4=12` → `H-01` gerçekleşti), `R5` Harf eşik kayması (`3×4=12` → hata yok).
   * Düşük: `R6` Ağırlık katsayısı (`2×4=8` → hata yok).
3. **Kullanıcı Hikâyesi & INVEST & Kabul Kriterleri (Bileşen 5):**
   * Hikâye: *"Bir üniversite öğrencisi olarak, vize, final ve (varsa) bütünleme notlarımı girerek baraj ve yuvarlama kurallarına göre dönem sonu harf notumu otomatik hesaplatmak istiyorum, böylece dersten geçip geçmediğimi ve alacağım harf notunu hatasız biçimde öğrenebilirim."*
   * **INVEST açılımı:** **I**ndependent (Bağımsız), **N**egotiable (Tartışılabilir), **V**aluable (Değerli), **E**stimable (Tahmin edilebilir), **S**mall (Küçük), **T**estable (Test edilebilir).
   * **5 Kabul Kriteri (Given/When/Then):** `KK-01` Normal+yuvarlama `(84,85)→BA`, `KK-02` Bütünleme `(70,30,80)→CB`, `KK-03` Baraj sınırı `(100,50)→CB`, `KK-04` Olumsuz baraj altı `(100,49)→FF`, `KK-05` Olumsuz geçersiz `(70,80,-3)→ValueError`.
4. **Keşif Testi (Bileşen 4 — 40 dk):**
   * Hata tahmini (*error guessing*) ile 5 hatanın tamamı doğrulandı; ayrıca otomatik testlerde olmayan **`but=float("inf") → OverflowError`** ve **`but=False → CB`** davranışları bulundu.
5. **Değerlendirme (Bileşen 7):**
   * **En güçlü kara kutu tekniği:** BVA (`4/5`), `H-04`'ü tek yakalayan.
   * **H-05'i tek yakalayan kara kutu:** Karar Tablosu Grup 2 (`1/5`).
   * **Neden bir dahaki sefere farklı yapardık?** (1) Harf BVA'sında `final=50` yerine `final >= 51` seçerek maskelemeyi önlerdik; (2) Karar Tablosu Grup 1'de `K1=H` için 3 parametreyi de ayrı satırda test ederdik; (3) Testleri risk sırasına göre gruplardık.

---

## 7. Canlı Görev (4 Dakika — 10 Puan) Altın Algoritması ve 6 Senaryo

Hoca *"Şimdi şu kuralı değiştiriyorum, ne değişir?"* dediğinde **hiç paniklemeden şu 4 cümle kalıbını sırayla söyleyin:**
1. *"Bu değişiklik **G?** gereksinimini ve **TK-?** test koşulunu etkiler."*
2. *"Denklik paylarında şu aralık/pay güncellenir..."*
3. *"Sınır Değer Analizinde yeni **2 değerli BVA** değerleri `{...}`, yeni **3 değerli BVA** değerleri `{...}` olur."*
4. *"Karar tablosunda şu koşul/kural değişir; `tests/test_not_hesaplama.py` içindeki **TD-?** testlerinin beklenen sonuçları güncellenir."*

| Olası Hoca Değişikliği | Değişen Ger. & TK | Yeni 2 Değerli BVA | Yeni 3 Değerli BVA | Karar Tablosu & TD Etkisi |
| :--- | :---: | :--- | :--- | :--- |
| **1. Baraj 50 değil 60 olsun** | `G4`, `TK-08/09` | `59, 60` (`final` & `but`) | `59, 60, 61` (`final` & `but`) | `TD-47..52` güncellenir; KT-1'de `K3/K4` `>= 60` olur; harf BVA'sında `final >= 60` veren yeni çiftler seçilir. |
| **2. AA sınırı 90 değil 88 olsun** | `G5`, `TK-10` | `87, 88` | `86, 87, 88, 89` | `EP-C1 (88–100)`, `EP-C2 (85–87)` güncellenir; `TD-70..72` değişir; KT-2'de `87,6 → 88 AA` testi eklenir. |
| **3. Ağırlık %30 vize / %70 final olsun** | `G3`, `TK-06/07` | Sınırlar aynı, üreten `(vize, final)` çiftleri değişir | Aynı şekilde `s-1, s, s+1` üreten yeni çiftler | **Altın cevap:** `(3v+7f)/10` artık **`.5` üretebilir!** `B4` belirsizliği yeniden açılır ve `.5` yuvarlama testi eklenir! |
| **4. Bütünleme düşükse yüksek olan (`max`) alınsın** | `G2`, `TK-05` | `but = final-1, final` | `but = final-1, final, final+1` | KT-1'e `but > final mi?` koşulu eklenir; `TD-50`, `TD-79`, `TD-42` artık `FF` değil `final` üzerinden geçer not bekler. |
| **5. Vize de 30 barajına tabi olsun (`vize < 30 → FF`)** | `G4`, yeni `TK-11` | `vize: 29, 30` | `vize: 29, 30, 31` | KT-1'e 5. koşul (`vize >= 30?`) eklenir (`2^5=32` sütun); `TD-28, 30, 31` artık vize barajından `FF` bekler. |
| **6. Ondalık notlara (float) izin verilsin (`0.0–100.0`)** | `G1`, `TK-01/03` | `-0.1, 0.0 / 100.0, 100.1` | `-0.1, 0.0, 0.1 / 99.9, 100.0, 100.1` | `EP-V4/F4/B5` (`float`) geçersizden geçerliye taşınır; `TD-04, 10, 17` artık `ValueError` değil harf notu bekler; `.5` yuvarlama artık oluşur! |

---

## 8. Çapraz Sorgu Bankosu — 16 Hızlı Soru & Net Cevap

1. **Kodda neden değişiklik yapmadınız?** → Yönerge gereği amaç hataları düzeltmek değil, sistematik tekniklerle bulmak, kanıtlamak ve raporlamaktır.
2. **Kaç hata buldunuz, en kritikleri hangileri?** → 5 kök hata (`H-01`–`H-05`). En kritikleri doğrudan geçme/kalmayı bozan `H-02` (bütünleme barajı), `H-03` (`final=50`) ve `H-04` (`but=0`).
3. **Tek bir teknikle 5 hatanın hepsini bulabilir miydiniz?** → Hayır. EP `3/5`, BVA `4/5` (`H-05` kaçtı), KT-1 `1/5`, KT-2 `1/5` (`H-05`'i tek yakalayan), Beyaz Kutu `1/5`. Yalnızca birden fazla tekniği birlikte kullanarak 5/5 yakaladık.
4. **H-04 (`but=0`) neden sadece BVA ile yakalandı?** → EP'de geçerli `but` temsilcisi `85` seçilmişti; `0` değeri `but`'un alt sınırı olduğu için yalnızca BVA (`TD-42`) o değeri denedi.
5. **H-05 (`int()` kırpma) neden BVA'da yakalanmadı?** → Harf sınırı BVA'sında yuvarlama etkisini harf eşiğinden izole etmek için tam sayı (`.0`) üreten çiftler seçtik; yuvarlamayı kasıtlı olarak Karar Tablosu Grup 2'ye (`TD-80`–`TD-87`) ayırdık.
6. **Karar Tablosu Grup 1 neden H-01'i bulamadı?** → `K1=H` (geçersiz girdi) kuralı için tek örnek `TD-75 (70, -5, 80)` seçildi; kod `final`'ı doğruladığı için `ValueError` verdi ve `but` eksikliği burada tetiklenmedi.
7. **Neden `tests/test_ornek.py`'yi silmediniz?** → Öğrenci paketindeki şablonu koruduk; raporda 94 toplam testin 88'inin bizim sistemimize (`65 passed, 23 failed`), 6'sının örnek dosyaya ait olduğunu açıkça ayırdık.
8. **`coverage` komutunda neden `--branch` kullandınız?** → Varsayılan `coverage` yalnızca ifade (statement) kapsaması ölçer; dal (branch) kapsaması için `--branch` bayrağı zorunludur.
9. **Satır 30 (`return "FF"`) normalde erişilemezse neden `TD-88` yazdınız?** → Kodda `but` doğrulanmadığı için `but=-50` ile `ortalama=-2` üretilip satır 30'a ulaşılabildiğini gösterdik; hem %100 dal kapsamasına ulaştık hem de `H-01` doğrulama hatasını beyaz kutuda kanıtladık.
10. **Hata raporlarında severity ve priority farkı nedir, örnek verin?** → Severity hatanın teknik/kullanıcı etkisidir, priority düzeltme aciliyetidir. `H-02` (bütünleme barajı) hem Kritik severity (geçen öğrenci kalıyor) hem Yüksek priority'dir.
11. **`B1` belirsizliği (`(70, -5, 80)`) hata çıktı mı?** → Hayır, `TD-75` geçti; çünkü kod satır 19'da `final`'ı önce doğrulayıp `ValueError` fırlatıyor.
12. **`but="60"` neden `ValueError` yerine `TypeError` verdi?** → `but` doğrulanmadığı için satır 25'te `"60" * 0.60` çarpımına girdi ve Python string ile float çarpılamayacağı için `TypeError` fırlattı.
13. **`but=float("nan")` deneseniz ne olur?** → Keşif testinde denedik: `int(nan)` dolaylı olarak `ValueError` fırlatıyor ama bu `_not_dogrula` sayesinde değil tip dönüşümünden gelen rastlantısal bir sonuç.
14. **INVEST'te "E" ve "T" ne demek?** → **E**stimable (eforu tahmin edilebilir) ve **T**estable (somut girdi/çıktıyla test edilebilir).
15. **Yapay zekâ kullandınız mı, raporda belirttiniz mi?** → Evet, 7.3 bölümünde açıkça belirttik; kod düzenleme, tablo biçimlendirme ve matematiksel kontrolde yardımcı olarak kullandık, tüm test tasarımı kararlarını ve yerel yürütme sonuçlarını kendimiz doğruladık.
16. **Sunumda 15 dakikayı nasıl bölüştünüz?** → 6 dk sunum (İsmail 2 dk, Oğuzhan 2 dk, Talha 2 dk), 4 dk canlı görev, 5 dk soru-cevap.

---

## 9. 20 Dakikalık Grup Provası Planı (Sunumdan Önce Birlikte Yapın)

1. **0–6. dakika:** Kronometre açıp `Grup_C_Sunum_Slayti.pdf` üstünden sırayla 2'şer dakika konuşun (süreyi aşmayın!).
2. **6–12. dakika:** Çapraz soru alıştırması — İsmail Oğuzhan'a Talha'nın `TD-88` sorusunu, Oğuzhan Talha'ya `S5/S7` birleştirmesini, Talha İsmail'e `B4 (.5)` ve maskelemeyi sorsun.
3. **12–18. dakika:** Bölüm 7'deki canlı görev tablosundan rastgele 2 senaryo seçip 4 adımlı kalıpla 1'er dakikada sözlü anlatın.
4. **18–20. dakika:** `Grup_C_Mini_Test_Projesi_Teslim.zip` dosyasının sisteme yüklendiğini son kez kontrol edin.
