# Hatalar ve Hangi Tekniklerle Bulundukları (`H-01` – `H-05`)

**Grup:** Grup C  
**Sistem:** Sistem 3 – Harf Notu Hesaplama (`sistemler/not_hesaplama.py`)  
**Özet:** Kaynak koda dokunulmadan yürütülen 88 otomatik test (`65 passed, 23 failed`) ve 40 dakikalık keşif testi sonucunda **5 ayrı kök hata** tespit edilmiştir.

---

## 1. Hataların Özeti ve Bulunma Yöntemleri

| Hata ID | Hata Özeti & Kod Konumu (`not_hesaplama.py`) | Tekrar Üretme Örneği (Beklenen → Gerçekleşen) | Nasıl / Hangi Teknikle Bulundu? | Başarısız Testler |
| :---: | :--- | :--- | :--- | :--- |
| **H-01** | **`but` parametresi doğrulanmıyor** (Satır 18–19'da `_not_dogrula(but, ...)` eksik) | `(70, 70, -3)` → `ValueError` yerine `"FF"`<br>`(70, 70, "60")` → `ValueError` yerine `TypeError`<br>`(70, 70, float("inf"))` → `OverflowError` | **Denklik Payları (EP)** geçersiz `but` payları, **2 & 3 Değerli BVA** (`-1`, `101`), **Beyaz Kutu** eksik dal testi (`TD-88`) ve **Keşif Testi / Hata Tahmini** | `TD-15..19`, `TD-41`, `TD-46`, `TD-88` **(8)** |
| **H-02** | **Baraj kontrolü `but` yerine eski `final` üzerinde yapılıyor** (Satır 21: `if final <= BARAJ:`) | `(70, 30, 80)` → `"CB"` yerine `"FF"`<br>`(80, 90, 40)` → `"FF"` yerine `"DC"` | **Denklik Payları (EP)**, **2 & 3 Değerli BVA** (barajda `but=50, 51` ikisinin birden fail olması), **Karar Tablosu Grup 1** (`final` ve `but` zıt taraflarda) ve **Keşif Testi** | `TD-14`, `TD-50..52`, `TD-78`, `TD-79` **(6)** |
| **H-03** | **Baraj sınırında `< 50` yerine `<= 50` (off-by-one) hatası** (Satır 21: `if final <= BARAJ:`) | `(100, 50, None)` → `"CB"` yerine `"FF"`<br>`(50, 50, None)` → `"DD"` yerine `"FF"` | **2 & 3 Değerli BVA** (`49→FF`, `50→FF (Fail)`, `51→CB` üçlüsüyle tam kanıtlandı), **Denklik Payları** (`TD-23`) ve **Keşif Testi** | `TD-23`, `TD-48`, `TD-56`, `TD-58` *(+ `TD-82` maskeli)* **(4+1)** |
| **H-04** | **`but=0` değeri Python'da *falsy* kabul edilerek yok sayılıyor** (Satır 24: `but if but else final`) | `(70, 70, 0)` → `"FF"` yerine `"CB"` (`final=70` kullanıldı) | **Kara kutuda yalnızca 2 & 3 Değerli BVA** (`but` alt sınırı `0` testi `TD-42`) ve **Keşif Testi / Hata Tahmini** | `TD-42` **(1)** |
| **H-05** | **En yakın tam sayıya yuvarlama yerine `int()` ile aşağı kırpma** (Satır 26: `int(ortalama)`) | `(84, 85)` (`84,6`) → `"BA"` yerine `"BB"`<br>`(89, 90)` (`89,6`) → `"AA"` yerine `"BA"`<br>`(29, 55)` (`44,6`) → `"FD"` yerine `"FF"` | **Kara kutuda yalnızca Karar Tablosu Grup 2** (`.6` yuvarlama eşik geçişleri) ve **Keşif Testi / Hata Tahmini** | `TD-80`, `TD-81`, `TD-83` *(+ `TD-82` maskeli)* **(3+1)** |

---

## 2. Teknik Bazlı Yakalama Matrisi

| Test Tekniği | H-01 (`but` doğr.) | H-02 (`but` baraj) | H-03 (`<= 50`) | H-04 (`but=0`) | H-05 (`int()`) | Yakalanan |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Denklik Payları (EP)** | ✅ | ✅ | ✅ | ❌ | ❌ | **3 / 5** |
| **2 & 3 Değerli BVA** | ✅ | ✅ | ✅ | ✅ *(Tek kara kutu)* | ❌ | **4 / 5** |
| **Karar Tablosu — Grup 1** | ❌ | ✅ | ❌ | ❌ | ❌ | **1 / 5** |
| **Karar Tablosu — Grup 2** | ❌ | ❌ | ⚠️ *(Maskeli)* | ❌ | ✅ *(Tek kara kutu)* | **1 / 5** |
| **Beyaz Kutu (`TD-88`)** | ✅ | ❌ | ❌ | ❌ | ❌ | **1 / 5** |
| **Keşif Testi / Hata Tahmini** | ✅ *(+ `OverflowError`)* | ✅ | ✅ | ✅ | ✅ | **5 / 5** |

---

## 3. Önemli Gözlemler

1. **Hiçbir teknik tek başına tüm hataları yakalayamadı:**
   * `H-04` (`but=0`) hatasını kara kutuda **yalnızca BVA (`TD-42`)** buldu.
   * `H-05` (`int()` kırpma) hatasını kara kutuda **yalnızca Karar Tablosu Grup 2 (`TD-80, 81, 83`)** buldu.
   * **Beyaz Kutu (`coverage --branch`)** ilk ölçümde `%93` (`18/19` ifade, `9/10` dal) verdi; satır `30` (`return "FF"`) için eklenen `TD-88 (70, 70, -50)` testi hem **%100 ifade ve %100 dal kapsaması** sağladı hem de `H-01` doğrulama hatasını beyaz kutuda kanıtladı.
2. **Hata Maskelemesi (*Coincidental Correctness*):**
   * `TD-28 (20, 50)`, `TD-54 (35, 50)`, `TD-85 (34, 50)` ve `TD-87 (36, 50)` testleri `final=50` nedeniyle `H-03` baraj hatasından yanlış dalda `"FF"` dönmesine rağmen beklenen de `"FF"` olduğu için **tesadüfen geçti**.
   * `TD-82 (49, 50)` testinde `H-03` (`final <= 50`) önce tetiklenip `"FF"` döndürerek `H-05` (`49,6` yuvarlama) hatasını maskeledi.
