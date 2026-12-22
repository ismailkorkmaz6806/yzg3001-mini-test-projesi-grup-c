# YZG3001 – Yazılım Testi | 3. Hafta Çıktıları (Bileşen 3: Beyaz Kutu ve Otomasyon)

**Grup:** Grup C  
**Sistem:** Sistem 3 – Harf Notu Hesaplama (`sistemler/not_hesaplama.py`)  
**Hazırlayan:** R. Talha Sarıca (Beyaz Kutu ve Otomasyon Sorumlusu)  
**Test Esası:** G1–G5 gereksinimleri, B1–B6 varsayımları ve Oğuzhan İnce'nin `TD-01` – `TD-87` kara kutu test durumları

> **Önemli Not:** `sistemler/not_hesaplama.py` dosyasında **hiçbir değişiklik yapılmamıştır**.

---

## 3.1. Ortam Kurulumu ve Otomatik Testlerin Kodlanması

- **Ortam:** Python `3.13.3` (Windows)
- **Kurulan Paketler:** `pip install pytest coverage` → `pytest 9.2.0`, `coverage 7.18.0`
- **Test Dosyası:** `tests/test_ornek.py` şablonu temel alınarak [tests/test_not_hesaplama.py](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/tests/test_not_hesaplama.py) oluşturuldu.
- **Kapsam:** Oğuzhan İnce'nin [oguzhan_2_hafta_kara_kutu.pdf](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/rapor/oguzhan_2_hafta_kara_kutu.pdf) belgesindeki **87 test durumunun tamamı** (`TD-01` – `TD-87`) ile beyaz kutu eksik dal testi (`TD-88`) `@pytest.mark.parametrize` ve `pytest.raises(ValueError)` kullanılarak kodlandı; her testte ilgili `TD-xx` ve `Gx` bilgisi yorum/docstring içinde belirtildi.
- `tests/test_ornek.py` dosyası şablon olarak korunduğu için `pytest` toplam **94** test toplar (`88` tanesi `tests/test_not_hesaplama.py`, `6` tanesi `tests/test_ornek.py`).

### Yürütülen Komutlar

```bash
pip install pytest coverage
coverage run --branch --include=sistemler/not_hesaplama.py -m pytest
coverage report -m
coverage html -d kapsama
pytest -v
```

*(Bu ortamda betik klasörü `PATH` içinde olmadığından komutlar eşdeğer `python -m pytest` ve `python -m coverage` biçiminde çalıştırılmıştır.)*

---

## 3.2. İlk İfade ve Dal Kapsaması Ölçümü (`TD-01` – `TD-87`)

Sadece kara kutu test durumları (`TD-01` – `TD-87`) çalıştırıldığında elde edilen ilk ölçüm ([ilk_kapsama_raporu.txt](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/kanitlar/ilk_kapsama_raporu.txt)):

```text
Name                         Stmts   Miss Branch BrPart  Cover   Missing
------------------------------------------------------------------------
sistemler\not_hesaplama.py      19      1     10      1    93%   30
------------------------------------------------------------------------
TOTAL                           19      1     10      1    93%
```

- **İfade Kapsaması (Statement Coverage):** `18 / 19` (**%94,7**) — Eksik satır: `30` (`return "FF"`)
- **Dal Kapsaması (Branch Coverage):** `9 / 10` (**%90,0**) — Eksik/kısmi dal: `27 -> 30` (`for alt_sinir, harf in HARF_ARALIKLARI:` döngüsünden normal çıkış)
- **Birleşik Kapsam (`coverage` `Cover`):** `27 / 29` (**%93,1 → %93**)
- **İlk Yürütme Sonucu:** `tests/test_not_hesaplama.py` içinde **65 başarılı, 22 başarısız** (`tests/test_ornek.py` dâhil toplam `71 passed, 22 failed`).

### Eksik Dalın Kök Neden İncelemesi

`sistemler/not_hesaplama.py` satır `27–30`:

```python
for alt_sinir, harf in HARF_ARALIKLARI:
    if yuvarlanmis >= alt_sinir:
        return harf
return "FF"
```

- `vize` ve `final` değerleri `0–100` aralığında doğrulandığı için geçerli girdilerde `yuvarlanmis >= 0` koşulu her zaman sağlanır; `HARF_ARALIKLARI` listesinin son elemanı `(0, "FF")` olduğundan döngü her zaman satır `29`'dan döner ve satır `30` **erişilemez** kalır.
- Ancak `but` parametresi `_not_dogrula` ile doğrulanmadığı için yeterince küçük negatif bir `but` verildiğinde (ör. `(70, 70, -50)` → `70 × 0,40 + (-50) × 0,60 = -2,0`), `yuvarlanmis = -2` olur, döngü tüm 9 aralığı tüketip `27 -> 30` dalını izleyerek satır `30`'u (`return "FF"`) yürütür.

---

## 3.3. Eksik Dallar İçin Ek Test ve Son Kapsama Ölçümü

### Hangi Dal İçin Hangi Test Eklendi?

| Eksik Dal / Satır | Kod Konumu (`not_hesaplama.py`) | Eklenen Test (ID / Fonksiyon) | Girdi `(vize, final, but)` | Gereksinim / Beklenen | Gerçekleşen Sonuç ve Açıklama |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **`27 -> 30`** ve **satır `30`** | `for alt_sinir, harf in HARF_ARALIKLARI:` döngü çıkışı → `return "FF"` | **`TD-88`** (`test_TD88_eksik_dal_negatif_ortalama_dongu_sonu`) | `(70, 70, -50)` | **G1 (TK-02):** `ValueError` | **FAILED** (`DID NOT RAISE ValueError`). `but` doğrulanmadığı için `ortalama = -2,0`, `yuvarlanmis = -2` oluştu; döngü sonlandı ve satır `30`'dan `"FF"` döndü. Hem eksik dal kapandı hem G1 doğrulama hatası kanıtlandı. |

### Son İfade ve Dal Kapsaması Ölçümü (`TD-01` – `TD-88`)

`TD-88` eklendikten sonra elde edilen son ölçüm ([son_kapsama_raporu.txt](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/kanitlar/son_kapsama_raporu.txt), HTML rapor: [kapsama/index.html](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/kapsama/index.html)):

```text
Name                         Stmts   Miss Branch BrPart  Cover   Missing
------------------------------------------------------------------------
sistemler\not_hesaplama.py      19      0     10      0   100%
------------------------------------------------------------------------
TOTAL                           19      0     10      0   100%
```

- **İfade Kapsaması:** `19 / 19` (**%100**)
- **Dal Kapsaması:** `10 / 10` (**%100**)
- **Birleşik Kapsam:** `29 / 29` (**%100**)
- **Son Yürütme Sonucu:** `tests/test_not_hesaplama.py` içinde **65 başarılı, 23 başarısız** (`tests/test_ornek.py` dâhil toplam `71 passed, 23 failed`).

---

## 3.4. "%100 Dal Kapsaması Tüm Hataları Bulduğumuz Anlamına Gelir mi?"

**Hayır, kesinlikle gelmez.** %100 ifade ve %100 dal kapsaması yalnızca koddaki mevcut ifadelerin ve ölçülen kontrol dallarının en az bir kez çalıştırıldığını gösterir; kodun **gereksinimlere (G1–G5) uygun** olduğunu veya tüm hataların yakalandığını garanti etmez. Kendi ölçüm sonuçlarımızdan 4 somut örnek bunu açıkça kanıtlamaktadır:

1. **Eksik doğrulama kodu hiçbir dalda görünmez (Satır 18–19 / G1):**  
   `_not_dogrula(but, "Bütünleme")` satırı kodda hiç yazılmadığı için `coverage` raporu burada eksik bir dal raporlamaz. Örneğin yalnızca `vize` ve `final` için geçersiz girdi testleri çalıştırılsaydı `_not_dogrula` fonksiyonu %100 dal kapsamasına ulaşır, ancak `TD-15`–`TD-19`, `TD-41`, `TD-46` ve `TD-88`'de ortaya çıkan `but` doğrulama hatası tamamen gözden kaçardı.

2. **Yanlış koşul operatörü ve yanlış değişken kullanımı dal kapsamasıyla gizlenebilir (Satır 21 / G2, G4):**  
   `if final <= BARAJ:` ifadesinde hem `<` yerine `<=` off-by-one hatası hem de `etkin_final` yerine `final` kullanılması hatası vardır. Yalnızca `TD-47 (100, 49, None)` ve `TD-49 (100, 51, None)` testleri çalıştırılsaydı satır `21`'in hem `True` (`21->22`) hem `False` (`21->24`) dalları %100 kapsanır ve her iki test de geçerdi; fakat `final=50` sınırı (`TD-48`, `TD-23`, `TD-56`, `TD-58`) ve `but` baraj etkisi (`TD-14`, `TD-50`, `TD-51`, `TD-52`, `TD-78`, `TD-79`) hiç fark edilmezdi.

3. **Dallanma içermeyen hesaplama/yuvarlama hatası tek testle %100 kapsanır (Satır 26 / G3):**  
   `yuvarlanmis = int(ortalama)` satırı hiçbir dal içermez. `TD-01 (70, 80, None)` gibi tam sayı (`76,0`) üreten tek bir test bu satırı %100 kapsar ve geçer; ancak `.6` ondalıklı değerlerde yukarı yuvarlama yerine aşağı kırpma yapıldığı yalnızca `TD-80 (84,6 → BB≠BA)`, `TD-81 (89,6 → BA≠AA)` ve `TD-83 (44,6 → FF≠FD)` testleriyle yakalanabilmiştir.

4. **Satır içi üçlü ifade (`ternary`) dal sayımına dâhil edilmemektedir (Satır 24 / G2, B2):**  
   `etkin_final = but if but else final` satırı `coverage.py 7.18.0` tarafından ayrı bir dal (`num_branches`) olarak sayılmamıştır (`num_branches = 10`, JSON raporunda satır 24 dal listesinde yoktur). Bu nedenle `but=0` değerinin *falsy* kabul edilerek `final` değerine düşmesi hatası yalnızca `TD-42 (70, 70, 0)` gibi özel bir sınır değeri testiyle tespit edilmiştir.

5. **Hata maskelemesi (Coincidental Correctness):**  
   `TD-28 (20, 50, None)`, `TD-54 (35, 50, None)`, `TD-85 (34, 50, None)` ve `TD-87 (36, 50, None)` testlerinde `final=50` olduğu için kod satır `22`'den hatalı baraj gerekçesiyle `"FF"` döndürmüş, beklenen sonuç da `"FF"` olduğu için testler **tesadüfen geçmiştir**. Benzer şekilde `TD-82 (49, 50, None)` testinde `49,6` yuvarlama hatası `final=50` baraj hatası tarafından maskelenmiştir.

---

## 3.5. Başarısız Testlerin Hata Özeti (Test Yöneticisi Ek A Girdisi)

Toplam **23 başarısız test**, `sistemler/not_hesaplama.py` içindeki **5 ayrı hatayı** doğrulamaktadır (ayrıntılı çıktılar: [pytest_hata_cikti.txt](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/kanitlar/pytest_hata_cikti.txt)):

| Hata Grubu | Konum (`not_hesaplama.py`) | İlgili Ger. | Başarısız Testler (Adet) | Gözlemlenen Hata Davranışı |
| :--- | :--- | :---: | :--- | :--- |
| **`but` doğrulaması eksik** | Satır 18–19 (`_not_dogrula(but, ...)` yok) | G1 | `TD-15`, `TD-16`, `TD-17`, `TD-18`, `TD-19`, `TD-41`, `TD-46`, `TD-88` **(8)** | Geçersiz `but` için `ValueError` fırlatılmadı; `TD-19` (`but="60"`) satır `25`'te **`TypeError`** fırlattı. |
| **Baraj kontrolü `but` yerine `final` üzerinde** | Satır 21 (`if final <= BARAJ:`) | G2, G4 | `TD-14`, `TD-50`, `TD-51`, `TD-52`, `TD-78`, `TD-79` **(6)** | Düşük `final` + yüksek `but` için hatalı `"FF"`; yüksek `final` + düşük `but` için baraj atlanarak `"CC"` (`TD-50`) / `"DC"` (`TD-79`) döndü. |
| **Baraj sınırında off-by-one (`<=` hatası)** | Satır 21 (`if final <= BARAJ:`) | G4 (B5) | `TD-23`, `TD-48`, `TD-56`, `TD-58` *(+ `TD-82` maskeli)* **(4 + 1)** | `final=50` iken ortalama yerine doğrudan `"FF"` döndü. |
| **`but=0` falsy hatası** | Satır 24 (`but if but else final`) | G2 (B2) | `TD-42` **(1)** | `(70, 70, 0)` çağrısında `0` falsy sayıldığı için `final=70` kullanıldı ve `"FF"` yerine `"CB"` döndü. |
| **Yuvarlama yerine `int()` kırpması** | Satır 26 (`int(ortalama)`) | G3, G5 | `TD-80`, `TD-81`, `TD-83` *(+ `TD-82`)* **(3 + 1)** | `84,6→84 ('BB')`, `89,6→89 ('BA')`, `44,6→44 ('FF')` dönerek en yakın tam sayıya yuvarlama yapılmadı. |

*(Toplam: `8 + 6 + 4 + 1 + 3 + 1 (TD-82)` = **23 başarısız test**.)*

---

## 3.6. Üretilen Dosyalar ve Kanıt İndeksi

| Dosya / Klasör | Açıklama |
| :--- | :--- |
| [tests/test_not_hesaplama.py](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/tests/test_not_hesaplama.py) | `TD-01`–`TD-87` kara kutu ve `TD-88` eksik dal testleri |
| [kapsama/index.html](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/kapsama/index.html) | `coverage html -d kapsama` çıktısı (%100 ifade ve dal kapsaması) |
| [kanitlar/ilk_kapsama_raporu.txt](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/kanitlar/ilk_kapsama_raporu.txt) | İlk ölçüm (`18/19` ifade, `9/10` dal, `%93`, eksik satır `30`) |
| [kanitlar/son_kapsama_raporu.txt](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/kanitlar/son_kapsama_raporu.txt) | Son ölçüm (`19/19` ifade, `10/10` dal, `%100`) |
| [kanitlar/pytest_v_cikti.txt](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/kanitlar/pytest_v_cikti.txt) | Tam `pytest -v` yürütme ve traceback çıktısı (94 test) |
| [kanitlar/pytest_hata_cikti.txt](file:///c:/Users/W11/Desktop/yzg3001-mini-test-projesi-grup-c-main/kanitlar/pytest_hata_cikti.txt) | Sadece başarısız 23 testin özet hata kanıtı |

---

## 3.7. Yapay Zekâ Kullanım Notu

Ödev yönergesi gereği final raporda belirtilmek üzere; `tests/test_not_hesaplama.py` test kodunun `tests/test_ornek.py` şablonuna göre düzenlenmesi, `coverage` eksik dal analizinin (`27->30`) yorumlanması ve bu rapor taslağının hazırlanmasında yapay zekâ destekli asistan (**Antigravity**) kullanılmıştır. Tüm test sonuçları ve kapsama oranları yerel Python ortamında (`pytest 9.2.0`, `coverage 7.18.0`) bizzat çalıştırılarak doğrulanmış ve `sistemler/not_hesaplama.py` dosyasına dokunulmamıştır.
