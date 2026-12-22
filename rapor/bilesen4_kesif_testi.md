# 4. Keşif Testi (Bileşen 4)

**Grup:** Grup C  
**Sistem:** Sistem 3 – Harf Notu Hesaplama (`sistemler/not_hesaplama.py`)  
**Oturumu Yürüten:** İsmail Korkmaz (Test Yöneticisi)

---

## 4.1. Keşif Testi Şartnamesi (Ek B Şablonu)

| Alan | İçerik |
| :--- | :--- |
| **Hedef (Keşfet …)** | `sistemler/not_hesaplama.py` içindeki `harf_notu(vize, final, but=None)` fonksiyonunun bütünleme, baraj, yuvarlama ve uç girdi davranışlarını keşfet |
| **Kaynaklar (… ile)** | Python etkileşimli kabuğu, G1–G5 gereksinimleri, B1–B6 varsayımları ve deneyim temelli hata tahmini (*error guessing*) girdileri ile |
| **Amaç (… bulmak için)** | Bütünleme–final etkileşimi, Python'a özgü tip/falsy tuzakları (`0`, `bool`, `float("inf")`, `str`), sınır kaymaları ve yuvarlama kaynaklı hataları bulmak için |
| **Süre** | 40 dakika (22.12.2026, 21:15 – 21:55) |
| **Oturumu yürüten** | İsmail Korkmaz |
| **Notlar** | Oturuma önce normal final senaryolarıyla başlandı, ardından bütünleme–final geçişleri ve Python'da sık hata çıkaran uç girdiler denendi. İlk göze çarpan bulgu `final=50` değerinin her koşulda `"FF"` döndürmesi oldu; hemen ardından `final=30, but=80` çağrısında da `"FF"` gelmesi barajın `but` yerine `final`'a baktığını ortaya çıkardı. `but` parametresine negatif, aşırı büyük, `bool`, `str` ve `float("inf")` verildiğinde doğrulama yapılmadığı, özellikle `but=0` ve `but=False` değerlerinin Python'da *falsy* olduğu için yok sayılıp `final` değerine düştüğü gözlemlendi. Son bölümde `.6` ondalıklı eşik geçişlerinde (`84,6`, `89,6`) yukarı yuvarlama yapılmadığı doğrulandı. |
| **Bulgular** | Toplam 5 kök hata doğrulandı: **H-01** (`but` doğrulaması eksik; `str` için `TypeError`, `float("inf")` için `OverflowError` fırlatıyor), **H-02** (baraj kontrolü `but` yerine `final` üzerinde), **H-03** (barajda `< 50` yerine `<= 50`), **H-04** (`but=0` falsy sayılarak yok sayılıyor), **H-05** (yuvarlama yerine `int()` aşağı kırpma). Açık soru: `but=float("nan")` girdiğinde `int(nan)` dolaylı olarak `ValueError` fırlatıyor; bu hata `_not_dogrula` üzerinden değil tip dönüşümünden geldiği için rastlantısal bir doğru çıktı üretiyor. |
| **Sonraki oturum için fikirler** | Hatalar düzeltildikten sonra (bu ödev kapsamı dışında) `but=float("nan")`, `vize/final` için çok büyük tam sayılar, negatif sıfır (`-0.0`) ve maskelenen çift hata senaryoları (`(49, 50, None)` gibi) için regresyon keşif oturumu yapılabilir. |

**Şartname cümlesi:** `harf_notu` fonksiyonunun bütünleme, baraj ve yuvarlama davranışlarını; Python'a özgü uç girdiler (`0`, `bool`, `str`, `inf`, `nan`) ve sınır kombinasyonlarıyla keşfet; doğrulama eksikliği, yanlış değişken kullanımı ve yuvarlama hatalarını bulmak için.

---

## 4.2. Oturumda Denenen Hata Tahmini (*Error Guessing*) Girdileri

Keşif oturumu sırasında Python geliştiricilerinin sık yaptığı hatalar hedeflenerek aşağıdaki hata tahmini girdileri özellikle denenmiştir:

| No | Hata Tahmini Fikri | Denenen Çağrı | Beklenen (G1–G5) | Gerçekleşen Çıktı | İlgili Hata |
| :---: | :--- | :--- | :---: | :--- | :---: |
| 1 | Python'da `0` *falsy* olduğu için `if but:` kontrolüne takılma | `harf_notu(70, 70, 0)` | `"FF"` | `"CB"` *(but=0 yok sayıldı, final=70 kullanıldı)* | **H-04** |
| 2 | `bool` alt sınıf tuzağı (`True == 1`, `False == 0`) | `harf_notu(70, 70, True)` / `(70, 70, False)` | `ValueError` | `"FF"` / `"CB"` *(hata fırlatılmadı)* | **H-01** |
| 3 | Opsiyonel `but` parametresinde doğrulama unutulması | `harf_notu(50, 60, 1000)` / `(70, 70, -50)` | `ValueError` | `"AA"` / `"FF"` *(hata fırlatılmadı)* | **H-01** |
| 4 | Metin veya özel float (`inf`, `nan`) ile beklenmedik istisna | `harf_notu(70, 70, "60")` / `(70, 70, float("inf"))` | `ValueError` | `TypeError` / `OverflowError` | **H-01** |
| 5 | Baraj kontrolünün `but` atamasından önce yazılması | `harf_notu(70, 30, 80)` ve `(80, 90, 40)` | `"CB"` / `"FF"` | `"FF"` / `"DC"` | **H-02** |
| 6 | "50'nin altı" ifadesinin `<= 50` olarak kodlanması | `harf_notu(100, 50)` ve `(100, 50, 50)` | `"CB"` / `"CB"` | `"FF"` / `"FF"` | **H-03** |
| 7 | `round()` yerine `int()` ile aşağı kırpma yapılması | `harf_notu(84, 85)` ve `(89, 90)` | `"BA"` / `"AA"` | `"BB"` / `"BA"` | **H-05** |
| 8 | Maskelenmiş yuvarlama hatasının `final=50` dışına çıkarılması | `harf_notu(49, 50)` vs `harf_notu(43, 54)` | `"DD"` / `"DD"` | `"FF"` *(H-03 maskeledi)* / `"FD"` *(H-05 açığa çıktı)* | **H-03, H-05** |
