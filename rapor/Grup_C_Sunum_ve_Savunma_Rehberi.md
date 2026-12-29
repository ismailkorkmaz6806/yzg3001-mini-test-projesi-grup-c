# YZG3001 – Yazılım Testi | Grup C Sunum ve Savunma Rehberi (40 Puan)

**Sistem 3:** Harf Notu Hesaplama (`sistemler/not_hesaplama.py`)  
**Üyeler:** İsmail Korkmaz (Test Yöneticisi) · Oğuzhan İnce (Kara Kutu) · R. Talha Sarıca (Beyaz Kutu & Otomasyon)  
**Toplam Süre:** 15 dakika = **6 dk Sunum (10p)** + **4 dk Canlı Görev (10p)** + **5 dk Soru-Cevap (20p)**

---

## 1. 6 Dakikalık Sunum Konuşma Kartları (Üye Başına 2 Dakika)

### 1.1. İsmail Korkmaz — Test Yöneticisi (00:00 – 02:00)
* **Giriş (20 sn):** Sistem 3 (`harf_notu(vize, final, but=None)`) için 5 gereksinimi (`G1–G5`) test esası aldık, koda hiç dokunmadık. En başta 6 belirsizlik (`B1–B6`) ve 6 ürün riski (`R1–R6`) belirledik. Özellikle `R1` (baraj, skor 20), `R2` (bütünleme, skor 20) ve `R3` (yuvarlama, skor 16) en yüksek risklerimizdi.
* **Keşif Testi & Hata Raporları (60 sn):** 40 dakikalık keşif oturumunda Python tuzaklarına (`but=0` falsy, `bool`, `float("inf")`, `int()` kırpma) odaklandık. Tüm tekniklerin sonunda kodda **5 kök hata (`H-01`–`H-05`)** bulduk:
  1. **H-01:** `but` doğrulanmıyor (`str` → `TypeError`, `float("inf")` → `OverflowError`).
  2. **H-02:** Baraj kontrolü `but` yerine `final` üzerinde yapılıyor (`(70, 30, 80) → FF`).
  3. **H-03:** Barajda `< 50` yerine `<= 50` kullanılmış (`final=50` haksız yere `FF`).
  4. **H-04:** `but=0` falsy sayılıp yok sayılıyor (`(70, 70, 0) → CB`).
  5. **H-05:** En yakın tam sayı yerine `int()` ile aşağı kırpma yapılıyor (`84,6 → BB`).
* **Değerlendirme (40 sn):** Hiçbir teknik tek başına 5 hatanın tamamını bulamadı. BVA `4/5` ile en güçlüydü (`H-04`'ü tek yakalayan), ama `H-05`'i yalnızca 2. Karar Tablosu buldu. Karar Tablosu Grup 1 ise geçersiz girdide sadece `final` denediği için `H-01`'i kaçırdı. Bir dahaki sefere harf sınırı BVA'sında `final=50` yerine `final >= 51` seçerek hata maskelemesini baştan önlerdik.

### 1.2. Oğuzhan İnce — Kara Kutu Sorumlusu (02:00 – 04:00)
* **Test Koşulları & Denklik Payları (35 sn):** G1–G5'ten 10 test koşulu (`TK-01`–`TK-10`) türettik. 3 parametre için 21 girdi payı (4 geçerli, 17 geçersiz) ve 10 çıktı payı (9 harf + `ValueError`) olmak üzere **31/31 (%100)** denklik payı kapsamasına ulaştık (`TD-01`–`TD-28`). Tek geçersiz girdi prensibiyle hata maskelemesini önledik.
* **2 ve 3 Değerli BVA (45 sn):** Geçerlilik (`0, 100`), baraj (`50`) ve 8 harf geçiş sınırında hem 2 değerli hem 3 değerli BVA uyguladık (`TD-29`–`TD-74`). 3 değerli BVA'nın katkısını somut gördük: `final` için `49→FF, 50→FF, 51→CB` üçlüsü hatanın tam olarak `<= 50` (`H-03`) olduğunu kanıtladı; `but` için `50` ve `51` birlikte `FF` dönünce sorunun `final` değişkeni (`H-02`) olduğunu hemen ayırt ettik. Ayrıca `H-04` (`but=0`) hatasını kara kutuda yalnızca BVA yakaladı.
* **İki Karar Tablosu & Maskeleme (40 sn):** Sistem 3 durum içermediği için 2 karar tablosu yaptık: Grup 1 (geçerlilik, bütünleme, baraj: 16 sütun → 5 kural) `H-02`'yi yakaladı; Grup 2 (yuvarlama ve harf notu: 8 sütun → 6 kural) ise `H-05` (`int()` kırpma) hatasını yakalayan **tek kara kutu tekniği** oldu. Toplam 87 testin 22'si başarısız oldu, tamamını doğruladık ve 5 testte (`TD-28, 54, 82, 85, 87`) `final=50` kaynaklı hata maskelemesini tespit ettik.

### 1.3. R. Talha Sarıca — Beyaz Kutu ve Otomasyon Sorumlusu (04:00 – 06:00)
* **Otomasyon & İlk Ölçüm (35 sn):** Oğuzhan'ın 87 test durumunu `tests/test_not_hesaplama.py` dosyasında `@pytest.mark.parametrize` ve `pytest.raises(ValueError)` ile kodladım, her teste `TD-xx` ve `Gx` izlenebilirliği ekledim. `coverage run --branch` ile ilk ölçümde **%93** kapsam çıktı (`18/19` ifade, `9/10` dal).
* **Eksik Dal & `TD-88` (40 sn):** Kodu incelediğimizde satır `30`'daki `return "FF"` satırının (`27 -> 30` döngü çıkışı) geçerli notlarla erişilemez olduğunu gördük; ancak `but` doğrulanmadığı için `TD-88 (70, 70, -50)` ile `ortalama = -2` üreterek döngüden çıkıp satır `30`'u çalıştırdık. Böylece **%100 ifade (`19/19`) ve %100 dal (`10/10`)** kapsamasına ulaştık (`65 passed, 23 failed`).
* **%100 Dal Kapsaması Yeterli mi? (45 sn):** Kesinlikle hayır; kendi sonuçlarımızdan 4 kanıtımız var: (1) `but` doğrulaması hiç yazılmadığı için dal olarak görünmez (`H-01`), (2) `49` ve `51` ile `if final <= 50:` iki dalı da %100 kapsanır ama `50` hatası (`H-03`) kaçar, (3) `int(ortalama)` dal içermez, tam sayı üreten tek testle %100 kapsanır (`H-05`), (4) `but if but else final` üçlü ifadesi `coverage.py` tarafından dal sayılmadığı için `but=0` hatası (`H-04`) dal kapsamasıyla yakalanamaz.

---

## 2. Canlı Görev (4 Dakika — 10 Puan) Hazırlık Şablonu

Hoca anlık bir gereksinim değişikliği verdiğinde **her zaman şu 4 adımlı kalıpla** cevap verin:
1. **Hangi gereksinim (`Gx`) ve test koşulu (`TK-xx`) değişti?**
2. **Denklik payları (`EP`) nasıl güncellenir?**
3. **2 değerli ve 3 değerli BVA sınırları ne olur?** *(En çok puan getiren kısım!)*
4. **Karar tablosu ve `pytest` testlerinde hangi `TD-xx` satırları güncellenir?**

### Olası 5 Canlı Görev Senaryosu ve Hazır Cevapları

| Senaryo (Hoca Ne Diyebilir?) | Değişen Ger. & TK | Yeni 2 Değerli BVA | Yeni 3 Değerli BVA | Değişen TD / Tablo |
| :--- | :---: | :--- | :--- | :--- |
| **1. "Baraj 50 değil 60 olsun"** | `G4`, `TK-08`, `TK-09` | `59, 60` (hem `final` hem `but`) | `59, 60, 61` (hem `final` hem `but`) | `TD-47..52` güncellenir; Karar Tablosu Grup 1'de `K3/K4` koşulu `>= 60` olur; `FD/DD/DC` harf BVA testleri için `final >= 60` olacak şekilde yeni `(vize, final)` çiftleri seçilir. |
| **2. "AA sınırı 90 değil 88 olsun (BA: 85–87, AA: 88–100)"** | `G5`, `TK-10` | `BA\|AA`: `87, 88` | `BA\|AA`: `86, 87, 88, 89` | `EP-C1` (`88–100`), `EP-C2` (`85–87`) güncellenir; `TD-70..72` yeni sınıra çekilir; Karar Tablosu Grup 2'de `K2` eşik-1 listesinde `89` yerine `87` olur (`87,6 → 88 AA` testi eklenir). |
| **3. "Ağırlık %40/%60 değil %30 vize / %70 final olsun"** | `G3`, `TK-06`, `TK-07` | Sınır noktaları aynı (`0..100`, `50`, harf eşikleri), ama bu ortalamaları üreten `(vize, final)` çiftleri değişir | Aynı şekilde `s-1, s, s+1` üreten yeni çiftler hesaplanır | **Kritik nokta:** `(3v + 7f)/10` artık `.1, .2, ..., .9` üretebilir — yani **`.5` durumu artık oluşur!** `B4` belirsizliği yeniden açılır (`.5` yukarı mı yoksa banker's rounding mi?) ve `.5` için yeni yuvarlama testleri eklenir! |
| **4. "Bütünleme notu finalden düşükse yüksek olan (max) alınsın"** | `G2`, `TK-05` | `but = final - 1`, `but = final`, `but = final + 1` | `{final-1, final, final+1}` karşılaştırma sınırları | Karar Tablosu Grup 1'e yeni koşul (`but > final mi?`) eklenir; `TD-50 (100, 80, 49)` ve `TD-79 (80, 90, 40)` artık `FF` değil `final` üzerinden geçer not bekler; `TD-42 (70, 70, 0)` artık `CB` bekler. |
| **5. "Vize notu da 30 barajına tabi olsun (`vize < 30 → FF`)"** | `G4` (yeni kural), yeni `TK-11` | `vize`: `29, 30` | `vize`: `29, 30, 31` | Karar Tablosu Grup 1'e `K5: vize >= 30 mi?` koşulu eklenir (sütun sayısı `2^5 = 32` olur ve sadeleştirilir); `TD-28 (20, 50)`, `TD-30 (0, 70)`, `TD-31 (1, 70)` artık ortalama yerine vize barajından `FF` döner. |

---

## 3. Soru-Cevap (5 Dakika — 20 Puan) En Olası 10 Hoca Sorusu

*(Unutmayın: Hoca her üyeye diğer üyelerin bölümünden de soru sorabilir!)*

1. **Soru: Neden durum geçiş testi yapmadınız?**  
   *Cevap:* Yönergeye göre durum geçişi yalnızca durum tutan Sistem 5 ve 8'de zorunlu; `harf_notu` durumsuz (*stateless*) bir fonksiyon olduğu için bunun yerine iki farklı kural grubu için karar tablosu yaptık.
2. **Soru: Neden iki ayrı karar tablosu yaptınız, neyi ayırdınız?**  
   *Cevap:* 1. tablo geçerlilik, bütünleme ve baraj kurallarını (`G1, G2, G4` — 16 sütundan 5 kurala); 2. tablo ise baraj geçildikten sonraki yuvarlama ve harf notu geçişlerini (`G3, G5` — 8 sütundan 6 kurala) kapsıyor. `H-05` (`int()` kırpma) hatasını kara kutuda yalnızca 2. tablo yakaladı.
3. **Soru: 2 değerli ve 3 değerli BVA arasındaki farkı kendi projenizden örnekle anlatın.**  
   *Cevap:* Baraj sınırı `50` için 2 değerli BVA `{49, 50}`, 3 değerli BVA `{49, 50, 51}` dener. `49→FF`, `50→FF`, `51→CB` çıkınca hatanın tam olarak `< 50` yerine `<= 50` olduğu kesinleşti; `but` tarafında `50` ve `51` ikisi de `FF` dönünce sorunun `50` sınırı değil `final` değişkeni (`H-02`) olduğu anında ayrıştı.
4. **Soru: G3'te `.5` yuvarlama belirsizliğini nasıl çözdünüz?**  
   *Cevap:* `vize` ve `etkin_final` tam sayı olduğu için `0,40×v + 0,60×f = (2v + 3f) / 5` işleminin ondalık kısmı matematiksel olarak yalnızca `{.0, .2, .4, .6, .8}` olabilir; yani `.5` hiç oluşmaz. `.2/.4` aşağı, `.6/.8` yukarı yuvarlanır.
5. **Soru: İlk kapsamınız neden %93 çıktı, %100'e nasıl çıkardınız?**  
   *Cevap:* Satır `30`'daki `return "FF"` (`27 -> 30` döngü çıkışı) geçerli notlarda (`>= 0`) erişilemezdi. Ancak `but` doğrulanmadığı için `TD-88 (70, 70, -50)` ile `ortalama = -2` üretip satır `30`'u çalıştırdık; hem %100 ifade (`19/19`) ve %100 dal (`10/10`) oldu hem `H-01` doğrulandı.
6. **Soru: %100 dal kapsaması tüm hataları bulduğumuz anlamına gelir mi?**  
   *Cevap:* Hayır. Bizim kodumuzda: (a) eksik `_not_dogrula(but)` satırı dal olarak görünmez, (b) `49` ve `51` ile `if final <= 50:` iki dalı da kapsanır ama `50` hatası kaçar, (c) `int(ortalama)` dal içermez, (d) `but if but else final` üçlü ifadesini `coverage.py` dal saymaz.
7. **Soru: Hata maskelemesi (coincidental correctness) yaşadınız mı?**  
   *Cevap:* Evet, 5 testte. Örneğin `TD-28 (20, 50, None)` beklenen `"FF"` idi ama kod ortalama `38` yerine `final <= 50` baraj hatasından yanlış dalda `"FF"` dönüp tesadüfen geçti. `TD-82 (49, 50, None)` ise `49,6` yuvarlama hatasını test ediyordu ama `final=50` baraj hatası önce tetiklenip yuvarlama hatasını maskeledi.
8. **Soru: `but=0` neden özel bir hata çıkardı, hangi teknik buldu?**  
   *Cevap:* Kodda `but if but else final` yazılmış; Python'da `0` *falsy* olduğu için `but=0` yok sayılıp `final` kullanıldı (`(70, 70, 0) → CB`). Bunu kara kutuda yalnızca BVA (`TD-42`) ve ayrıca keşif testi/hata tahmini buldu.
9. **Soru: Denklik payı kapsamınız kaç, nasıl hesapladınız?**  
   *Cevap:* `vize` (7), `final` (7), `but` (7) için 21 girdi payı ve 10 çıktı payı (9 harf + `ValueError`) = toplam 31 pay. Hepsi `TD-01`–`TD-28` ile kapsandı: `31 / 31 × 100 = %100`.
10. **Soru: Keşif testi otomatik testlere ek olarak ne kattı?**  
    *Cevap:* 5 kök hatanın tamamını 40 dakikada doğruladı ve ayrıca `but=float("inf")` girdisiyle `ValueError` yerine `OverflowError`, `but=False` ile `final`'a düşme davranışını ortaya çıkardı.
