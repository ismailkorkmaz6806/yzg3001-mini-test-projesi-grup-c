# YZG3001 – Yazılım Testi Dönem Ödevi (3. Hafta Çalışması — Kara Kutu Hata Eşleştirme ve Doğrulama)

| Alan | Bilgi |
| :--- | :--- |
| **Ders** | YZG3001 – Yazılım Testi (2026–2027 Güz Dönemi) |
| **Grup** | Grup C |
| **Test Edilen Sistem** | Sistem 3: Harf Notu Hesaplama (`sistemler/not_hesaplama.py`) |
| **Hazırlayan** | Oğuzhan İnce — **Kara Kutu Sorumlusu** |
| **Kapsam** | 3. Hafta: Bulunan Hataların Kara Kutu Teknikleriyle Eşleştirilmesi, Doğrulama, Maskeleme Analizi ve Teknik Etkinlik Özeti |
| **Dayanak Çıktılar** | `rapor/oguzhan_2_hafta_kara_kutu.pdf` (`TD-01`–`TD-87`), `tests/test_not_hesaplama.py`, `kanitlar/pytest_hata_cikti.txt`, `rapor/3_hafta_beyaz_kutu_otomasyon.md` |

> **Temel Kural Doğrulaması:** `sistemler/not_hesaplama.py` dosyasında hiçbir değişiklik yapılmamıştır. Başarısız olan **23 testin tamamı** (`TD-01`–`TD-87` kara kutu setinden 22 test + `TD-88` beyaz kutu ek testi) `G1–G5` gereksinimlerine ve `B1–B6` varsayımlarına göre tek tek doğrulanmış; yanlış beklenen sonuç (false positive) bulunmadığı teyit edilmiştir.

---

## 3.1. Yürütme Özeti ve Doğrulama Sonucu

- **Kara Kutu Test Seti (`TD-01`–`TD-87`):** `65` başarılı, **`22` başarısız** (87 test).
- **Beyaz Kutu Ek Testi (`TD-88`):** **`1` başarısız** (eksik `27 -> 30` dalını kapatırken `but=-50` doğrulama hatasını da kanıtlamıştır).
- **Toplam (`tests/test_not_hesaplama.py`):** `65` başarılı, **`23` başarısız** (`tests/test_ornek.py` dâhil `71 passed, 23 failed`).
- **Doğrulama Kararı:** Başarısız olan 23 testin tamamı gerçek yazılım hatalarına karşılık gelmektedir; `sistemler/not_hesaplama.py` içinde **5 farklı kök hata** tespit edilmiştir ve **5 hatanın tamamı kara kutu test tasarımı (`TD-01`–`TD-87`) tarafından yakalanmıştır.**

---

## 3.2. Bulunan Hataların Kara Kutu Teknikleriyle Eşleştirilmesi

Aşağıdaki tablo, Test Yöneticisinin **Bileşen 7 (Hata Raporları `H-01`–`H-05` ve Değerlendirme)** çalışmasına doğrudan girdi olacak şekilde her hatayı yakalayan kara kutu tekniklerini, ilgili test durumlarını (`TD-xx`), gereksinimleri (`G1–G5`), belirsizlikleri (`B1–B6`) ve riskleri (`R1–R6`) eşleştirmektedir:

| Önerilen Hata ID | Hata Özeti ve Kod Konumu (`not_hesaplama.py`) | İlgili Ger. / Belirsizlik / Risk | Yakalayan Kara Kutu Teknikleri | Başarısız `TD-xx` Listesi (Adet) | Gerçekleşen vs. Beklenen Özet |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **H-01** | **`but` parametresi doğrulanmıyor** (`_not_dogrula(but, ...)` çağrısı yok — Satır 18–19) | `G1` / `B3, B6` / `R4` (Orta – 12) | **Denklik Payları (EP)**, **2 & 3 Değerli BVA** *(+ Beyaz Kutu `TD-88`)* | `TD-15, TD-16, TD-17, TD-18, TD-19` (EP), `TD-41, TD-46` (BVA) *(+ `TD-88`)* **(7 + 1)** | Aralık dışı (`-3, 110, -1, 101, -50`) ve yanlış tip (`60.5, True`) için `ValueError` fırlatılmadı; `"60"` için `ValueError` yerine **`TypeError`** fırlatıldı. |
| **H-02** | **Baraj kontrolü `but` yerine `final` üzerinde yapılıyor** (`if final <= BARAJ:` — Satır 21) | `G2, G4` / — / `R1, R2` (Yüksek – 20) | **Denklik Payları (EP)**, **2 & 3 Değerli BVA (Baraj)**, **Karar Tablosu (Grup 1)** | `TD-14` (EP), `TD-50, TD-51, TD-52` (BVA), `TD-78, TD-79` (KT-1) **(6)** | Düşük `final` + yüksek `but` (`TD-14, TD-51, TD-52, TD-78`) için `"CB"` yerine `"FF"`; yüksek `final` + düşük `but` (`TD-50, TD-79`) için `"FF"` yerine `"CC"`/`"DC"` döndü. |
| **H-03** | **Baraj sınırında off-by-one (`<` yerine `<=`) hatası** (`if final <= BARAJ:` — Satır 21) | `G4` / `B5` / `R1` (Yüksek – 20) | **Denklik Payları (EP)**, **2 & 3 Değerli BVA (Baraj & Harf)** *(+ KT-2 maskeli `TD-82`)* | `TD-23` (EP), `TD-48, TD-56, TD-58` (BVA) *(+ `TD-82`)* **(4 + 1)** | `final=50` iken baraj geçilip ortalamaya bakılması gerekirken doğrudan `"FF"` döndü (`CB/FD/DD` yerine `FF`). |
| **H-04** | **`but=0` değeri *falsy* sayılarak yok sayılıyor** (`but if but else final` — Satır 24) | `G2` / `B2` / `R2` (Yüksek – 20) | **Yalnızca 2 & 3 Değerli BVA** (`but` alt sınırı `0`) | `TD-42` **(1)** | `(70, 70, 0)` çağrısında `but=0` yerine `final=70` kullanıldı ve `"FF"` yerine `"CB"` döndü. |
| **H-05** | **En yakın tam sayıya yuvarlama yerine `int()` ile aşağı kırpma** (`int(ortalama)` — Satır 26) | `G3, G5` / `B4` / `R3` (Yüksek – 16) | **Yalnızca Karar Tablosu (Grup 2 — Yuvarlama)** | `TD-80, TD-81, TD-83` *(+ maskeli `TD-82`)* **(3 + 1)** | `.6` ondalıklı eşik geçişlerinde yukarı yuvarlama yapılmadı: `84,6 → BB≠BA`, `89,6 → BA≠AA`, `44,6 → FF≠FD`. |

*(Toplam başarısız test: `7 (H-01 EP/BVA) + 1 (TD-88) + 6 (H-02) + 4 (H-03) + 1 (H-04) + 3 (H-05) + 1 (TD-82 çift etkili)` = **23 başarısız test**.)*

---

## 3.3. Teknik Bazlı Etkinlik Matrisi (Hangi Hatayı Hangi Teknik Buldu?)

| Kara Kutu Tekniği | H-01 (`but` doğrulama) | H-02 (`but` baraj) | H-03 (`<= 50` baraj) | H-04 (`but=0` falsy) | H-05 (`int()` kırpma) | Yakalanan Toplam Hata |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Denklik Payları (EP)** | ✅ (`TD-15..19`) | ✅ (`TD-14`) | ✅ (`TD-23`) | ❌ | ❌ | **3 / 5** |
| **2 & 3 Değerli BVA** | ✅ (`TD-41, 46`) | ✅ (`TD-50..52`) | ✅ (`TD-48, 56, 58`) | ✅ (**Tek yakalayan:** `TD-42`) | ❌ | **4 / 5** |
| **Karar Tablosu — Grup 1** | ❌ *(sadece `final` geçersiz denendi)* | ✅ (`TD-78, 79`) | ❌ | ❌ | ❌ | **1 / 5** |
| **Karar Tablosu — Grup 2** | ❌ | ❌ | ⚠️ *(Maskeli: `TD-82`)* | ❌ | ✅ (**Tek yakalayan:** `TD-80, 81, 83`) | **1 / 5** *(+1 maskeli)* |
| **Tüm Kara Kutu Teknikleri Birlikte** | ✅ | ✅ | ✅ | ✅ | ✅ | **5 / 5 (%100)** |

### Teknik Değerlendirme Bulguları (Savunma ve Bileşen 7 İçin Kritik Noktalar)
1. **Tek bir teknik tüm hataları bulamamıştır:**
   - **Denklik Payları (EP)** tek başına `H-04` (`but=0`) ve `H-05` (`.6` yuvarlama) hatalarını bulamamıştır.
   - **Sınır Değer Analizi (BVA)** en yüksek yakalama gücüne ulaşmış (`4/5`), özellikle **`H-04` (`but=0` falsy)** hatasını yakalayan **tek teknik** olmuştur; ancak harf geçiş BVA'sında yuvarlamayı izole etmek için tam sayı (`.0`) ortalamalar seçildiğinden `H-05` yuvarlama hatasını yakalamamıştır.
   - **Karar Tablosu Grup 2 (Yuvarlama ve Harf Notu)** ise **`H-05` (`int()` aşağı kırpma)** hatasını yakalayan **tek teknik** olmuştur. Bu durum, Sistem 3'te durum geçişi yerine ikinci karar tablosunu yuvarlama kuralları üzerine kurmamızın ne kadar isabetli olduğunu kanıtlamaktadır.
2. **3 Değerli BVA'nın Somut Katkısı:**
   - `TD-47 (49 → FF)`, `TD-48 (50 → FF≠CB)` ve `TD-49 (51 → CB)` üçlüsü birlikte okunduğunda, `49`'un `"FF"`, `51`'in `"CB"` dönüp yalnızca `50`'nin `"FF"` dönmesi hatanın tam olarak `< 50` yerine `<= 50` (off-by-one) olduğunu doğrudan kanıtlamıştır.
   - Benzer şekilde `TD-51 (but=50 → FF≠CB)` ve `TD-52 (but=51 → FF≠CB)` birlikte başarısız olduğu için, burada sorunun yalnızca `50` sınırı değil **`final=30` üzerinden baraj kontrolü (`H-02`)** olduğu anında ayırt edilebilmiştir!

---

## 3.4. Beklenen Sonuç Doğrulaması ve Hata Maskelemesi (Coincidental Correctness) Analizi

2. haftadaki 87 test durumunun tümü `G1–G5` gereksinimlerine göre yeniden kontrol edilmiş ve **hiçbir testte yanlış beklenen sonuç bulunmadığı** doğrulanmıştır. Ayrıca 5 özel test durumunda **hata maskelemesi** tespit edilmiştir:

| Test Durumu | Girdi `(vize, final, but)` | Gereksinim Beklenen | Kodun Yaptığı | Maskeleme Analizi |
| :---: | :---: | :---: | :---: | :--- |
| **TD-28** | `(20, 50, None)` | `"FF"` *(ort. 38)* | Satır 22'den `"FF"` *(baraj!)* | **Tesadüfen geçti:** `H-03` (`final <= 50`) nedeniyle yanlış daldan `"FF"` döndü; beklenen de `"FF"` olduğu için hata maskelendi. |
| **TD-54** | `(35, 50, None)` | `"FF"` *(ort. 44)* | Satır 22'den `"FF"` *(baraj!)* | **Tesadüfen geçti:** Aynı şekilde `H-03` baraj hatası tarafından maskelendi. |
| **TD-85** | `(34, 50, None)` | `"FF"` *(ort. 43,6→44)* | Satır 22'den `"FF"` *(baraj!)* | **Tesadüfen geçti:** Hem `H-03` baraj hatası hem `H-05` yuvarlama hatası beklenen `"FF"` çıktısı nedeniyle gizlendi. |
| **TD-87** | `(36, 50, None)` | `"FF"` *(ort. 44,4→44)* | Satır 22'den `"FF"` *(baraj!)* | **Tesadüfen geçti:** `H-03` nedeniyle ortalama hesabına bile girilmeden `"FF"` döndü. |
| **TD-82** | `(49, 50, None)` | `"DD"` *(ort. 49,6→50)* | Satır 22'den `"FF"` *(baraj!)* | **Çift Hata Maskelemesi:** Test `H-05` (yuvarlama) için tasarlandı; ancak `final=50` nedeniyle `H-03` önce tetiklenip `"FF"` döndürdü ve `H-05` etkisini maskeledi (`H-03` düzeltilseydi `49,6 → 49 "FD"` dönerek `H-05`'i açığa çıkaracaktı). |

---

## 3.5. Belirsizlik (`B1–B6`) ve Risk (`R1–R6`) Gerçekleşme Özeti

- **Doğrulanan Belirsizlikler:** 1. haftada öngörülen **`B2` (`but=0` falsy)**, **`B3` (`bool`/`float`)**, **`B4` (yuvarlama)**, **`B5` (`final=50` baraj)** ve **`B6` (`str` → `TypeError` vs `ValueError`)** belirsizliklerinin **tamamı gerçek hataya dönüşmüştür!** Yalnızca `B1` (`(70, -5, 80)` → `ValueError`) kodda `final` önce doğrulandığı için başarılı geçmiştir (`TD-75`).
- **Gerçekleşen Riskler:** 1. haftada **Yüksek Öncelikli** olarak puanlanan **R1 (20), R2 (20), R3 (16)** risklerinin tamamı ile **Orta Öncelikli R4 (12)** riski gerçek hatalarla doğrulanmıştır. **R5 (harf eşik kayması)** ve **R6 (katsayı tersliği)** risklerinde ise (`TD-20..22`, `TD-53..74`) kod gereksinime uygun çalıştığı için hata gözlenmemiştir.

---

## 3.6. Yapay Zekâ Kullanım Notu (3. Hafta)

*Ödev yönergesi gereği final raporda belirtilmek üzere:* Bu 3. hafta belgesindeki hata–teknik eşleştirme tablolarının düzenlenmesi, maskeleme analizinin yapılandırılması ve Markdown/PDF çıktılarının biçimlendirilmesinde yapay zekâ destekli asistan (**Antigravity**) kullanılmış; tüm 23 başarısız test çıktısı `kanitlar/pytest_hata_cikti.txt` ve `sistemler/not_hesaplama.py` ile birebir doğrulanmıştır.
