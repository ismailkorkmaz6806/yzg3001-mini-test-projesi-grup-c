# 5. Kullanıcı Hikâyesi ve Kabul Kriterleri (Bileşen 5)

**Grup:** Grup C  
**Sistem:** Sistem 3 – Harf Notu Hesaplama (`sistemler/not_hesaplama.py`)  
**Hazırlayan:** İsmail Korkmaz (Test Yöneticisi)

---

## 5.1. Kullanıcı Hikâyesi

> **Bir** üniversite öğrencisi **olarak**, vize, final ve (varsa) bütünleme notlarımı girerek baraj ve yuvarlama kurallarına göre dönem sonu harf notumu otomatik hesaplatmak **istiyorum**, **böylece** dersten geçip geçmediğimi ve alacağım harf notunu hatasız biçimde öğrenebilirim.

---

## 5.2. INVEST Ölçütlerine Göre Değerlendirme

| Ölçüt | Durum | Kısa Değerlendirme |
| :--- | :---: | :--- |
| **I — Independent (Bağımsız)** | Uygun | Harf notu hesaplama özelliği tek bir fonksiyon (`harf_notu`) üzerinden çalışır; başka bir ders/öğrenci modülüne bağımlı olmadan geliştirilip test edilebilir. |
| **N — Negotiable (Tartışılabilir)** | Uygun | Hikâye yalnızca kullanıcı ihtiyacını tanımlar; hesaplama yöntemi, hata mesajı metni veya arayüz biçimi ekip içinde esnek biçimde kararlaştırılabilir. |
| **V — Valuable (Değerli)** | Uygun | Öğrencinin dönem sonu başarısını ve bütünleme etkisini doğru görmesini sağlayarak doğrudan son kullanıcı değeri üretir. |
| **E — Estimable (Tahmin Edilebilir)** | Uygun | Girdi aralığı (`0–100`), ağırlıklar (`%40 / %60`), baraj (`50`) ve 9 harf aralığı net olduğundan geliştirme ve test eforu kolayca kestirilebilir. |
| **S — Small (Küçük)** | Uygun | Tek bir dönem içi sprint/hafta içinde kodlanıp tam kapsamlı test edilebilecek boyuttadır. |
| **T — Testable (Test Edilebilir)** | Uygun | Her senaryo somut girdi değerleri ve kesin beklenen çıktılarla (harf notu veya `ValueError`) doğrulanabilir. |

---

## 5.3. Kabul Kriterleri (Given / When / Then)

### KK-01: Normal Final Notu ve Yukarı Yuvarlama (Olumlu Senaryo)
* **Given (Ön Koşul):** Öğrencinin geçerli vize notu `84`, baraj üstü final notu `85` ve bütünleme notu `None` (girilmemiş) durumdadır.
* **When (Eylem):** Sistem `harf_notu(84, 85)` şeklinde çağrıldığında,
* **Then (Beklenen Sonuç):** Ortalama `84 × 0,40 + 85 × 0,60 = 84,6` olarak hesaplanır, en yakın tam sayı olan `85`'e yuvarlanır ve sistem `"BA"` döndürür.

### KK-02: Bütünleme Notunun Final Yerine Geçmesi (Olumlu Senaryo)
* **Given (Ön Koşul):** Öğrencinin vize notu `70`, baraj altında kalan final notu `30` ve barajı aşan bütünleme notu `80`'dir.
* **When (Eylem):** Sistem `harf_notu(70, 30, 80)` şeklinde çağrıldığında,
* **Then (Beklenen Sonuç):** Hem baraj kontrolünde hem ortalama hesabında final yerine bütünleme notu (`80`) kullanılır; ortalama `70 × 0,40 + 80 × 0,60 = 76,0` olur ve sistem `"CB"` döndürür.

### KK-03: Baraj Sınırında Geçme — Tam 50 (Olumlu Senaryo)
* **Given (Ön Koşul):** Öğrencinin vize notu `100`, final notu tam baraj sınırı olan `50` ve bütünleme notu `None` durumdadır.
* **When (Eylem):** Sistem `harf_notu(100, 50)` şeklinde çağrıldığında,
* **Then (Beklenen Sonuç):** Final notu `50`'nin altında olmadığı için baraj aşılır, ortalama `100 × 0,40 + 50 × 0,60 = 70,0` olarak hesaplanır ve sistem `"CB"` döndürür.

### KK-04: Baraj Altında Kalma (Olumsuz Senaryo)
* **Given (Ön Koşul):** Öğrencinin vize notu `100`, baraj altındaki final notu `49` ve bütünleme notu `None` durumdadır.
* **When (Eylem):** Sistem `harf_notu(100, 49)` şeklinde çağrıldığında,
* **Then (Beklenen Sonuç):** Ağırlıklı ortalama `69,4` olmasına rağmen final notu `50`'nin altında kaldığından ortalamadan bağımsız olarak sistem `"FF"` döndürür.

### KK-05: Geçersiz Not Girdisi (Olumsuz Senaryo)
* **Given (Ön Koşul):** Öğrencinin vize notu `70`, final notu `80`, ancak bütünleme notu geçersiz aralıkta olan `-3` (veya `101`, `60.5`, `True`) olarak verilmiştir.
* **When (Eylem):** Sistem `harf_notu(70, 80, -3)` şeklinde çağrıldığında,
* **Then (Beklenen Sonuç):** Sistem harf notu hesaplamaz ve `ValueError` hatası fırlatır.
