# YZG3001 – Yazılım Testi Dönem Ödevi (Grup C)

**Sistem 3:** Harf Notu Hesaplama (`sistemler/not_hesaplama.py`)  
**Dönem:** 2026–2027 Güz Dönemi  

> **Önemli Kural:** `sistemler/not_hesaplama.py` dosyasında **hiçbir değişiklik yapılmayacaktır**. Amaç kodda bilerek bırakılmış hataları gereksinimlere göre bulmak, kanıtlamak ve raporlamaktır.

---

## Grup Üyeleri ve Roller

| Üye | Rol | Birincil Sorumluluk |
| :--- | :--- | :--- |
| **İsmail Korkmaz** *(Lider)* | Test Yöneticisi | Risk analizi, keşif testi, kullanıcı hikâyesi & kabul kriterleri, hata raporları, değerlendirme ve final `rapor.pdf` |
| **Oğuzhan İnce** | Kara Kutu Sorumlusu | Test koşulları, denklik payları, 2 ve 3 değerli BVA, iki kural grubu için karar tablosu, `TD-xx` test durumları |
| **R. Talha Sarıca** | Beyaz Kutu ve Otomasyon Sorumlusu | `pytest` otomatik testleri, `coverage` ifade & dal kapsaması ölçümü, eksik dal testleri ve yürütme kanıtları |

---

## Klasör Yapısı

```text
.
├── conftest.py              # sistemler/ klasörünü Python yoluna ekler
├── sistemler/
│   └── not_hesaplama.py     # Test edilecek sistem (DEĞİŞTİRMEYİN)
├── tests/
│   ├── test_ornek.py        # Şablon
│   └── test_not_hesaplama.py # Otomatik pytest testleri
├── kapsama/                 # coverage html çıktıları
├── kanitlar/                # pytest -v ve hata kanıt çıktıları
└── rapor/                   # Haftalık taslaklar ve final rapor.pdf
```

---

## Kurulum ve Çalıştırma

```bash
pip install pytest coverage
pytest -v
```

İfade ve dal kapsaması ölçümü:

```bash
coverage run --branch --include=sistemler/not_hesaplama.py -m pytest
coverage report -m
coverage html -d kapsama
```

---

## Görev Takibi (Güncel Durum)

### İsmail Korkmaz — Test Yöneticisi
- [x] **1. Hafta:** Grup listesi & rol dağılımı, Bileşen 1 (Test esası & belirsizlikler), Bileşen 6 (Risk analizi taslağı)
- [x] **2. Hafta:** Bileşen 5 (Kullanıcı hikâyesi, INVEST kontrolü, 5 Given/When/Then kabul kriteri)
- [x] **3. Hafta:** Bileşen 4 (Ek B keşif testi şartnamesi + 40 dk oturum notları + hata tahmini → `rapor/bilesen4_kesif_testi.md`)
- [x] **3. Hafta:** Bileşen 7 (Bulunan 5 kök hata için Ek A hata raporları `H-01` – `H-05` → `rapor/bilesen7_hata_raporlari_ve_degerlendirme.md`)
- [x] **4. Hafta:** 1–2 sayfalık değerlendirme raporu, AI kullanım paragrafı, final `rapor/rapor.pdf` ve `Grup_C_Mini_Test_Projesi_Teslim.zip` derlemesi

### Oğuzhan İnce — Kara Kutu Sorumlusu
- [x] **1. Hafta:** Gereksinim incelemesi, belirsizliklerin kara kutu analizi (`B1–B6`), test koşulları (`TK-01`–`TK-10`) ve izlenebilirlik taslağı (`rapor/oguzhan_1_hafta_test_kosullari.pdf` / `.md`)
- [x] **2. Hafta:** Denklik payları tablosu (geçerli/geçersiz) ve kapsama oranı hesabı (`31/31 — %100`)
- [x] **2. Hafta:** 2 değerli ve 3 değerli BVA değerleri + farkın örnekle açıklaması
- [x] **2. Hafta:** İki farklı kural grubu için karar tablosu (tam tablo + sadeleştirme + gerekçeler)
- [x] **2. Hafta:** Tüm `TD-01` – `TD-87` test durumlarını hazırlayıp `rapor/oguzhan_2_hafta_kara_kutu.pdf` / `.md` olarak eklemek
- [x] **3. Hafta:** Bulunan 5 hatanın kara kutu teknikleriyle eşleştirilmesi, doğrulama ve maskeleme analizi (`rapor/oguzhan_3_hafta_hata_eslestirme_ve_dogrulama.pdf` / `.md`)

### R. Talha Sarıca — Beyaz Kutu ve Otomasyon Sorumlusu
- [x] **3. Hafta:** Oğuzhan'ın `TD-xx` tablosuna göre `tests/test_not_hesaplama.py` dosyasını yazmak (`TD-01`–`TD-88`)
- [x] **3. Hafta:** `coverage run --branch` ile ifade ve dal kapsaması ölçmek, çıktıyı `kapsama/` klasörüne koymak
- [x] **3. Hafta:** Dal kapsaması %100 değilse eksik dallar için ek test (`TD-88`) yazmak ve tabloda göstermek (`%100` ifade & dal)
- [x] **3. Hafta:** *"%100 dal kapsaması tüm hataları bulur mu?"* yorumunu yazmak (`rapor/3_hafta_beyaz_kutu_otomasyon.md`)
- [x] **3. Hafta:** `pytest -v` ve başarısız test çıktılarını `kanitlar/` klasörüne kaydetmek
