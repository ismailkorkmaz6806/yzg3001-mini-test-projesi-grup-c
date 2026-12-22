"""Sistem 3 (Harf Notu Hesaplama) için otomatik pytest test paketi.

Hazırlayan: R. Talha Sarıca (Beyaz Kutu ve Otomasyon Sorumlusu)
Kaynak: Oğuzhan İnce - 2. Hafta Kara Kutu Test Tasarımı (TD-01 – TD-87)
Şablon: tests/test_ornek.py

Not: Test esası G1–G5 gereksinimleri ve B1–B6 grup varsayımlarıdır.
sistemler/not_hesaplama.py dosyasında hiçbir değişiklik yapılmamıştır.
"""
import pytest

from not_hesaplama import harf_notu


# =============================================================================
# 1. Denklik Payları (EP) — Geçerli Girdiler (TD-01, TD-14)
# =============================================================================

def test_TD01_gecerli_normal_but_none():
    """TD-01 / G1, G2 (TK-01, TK-04): but=None iken (70, 80, None) -> 76,0 -> 'CB'."""
    assert harf_notu(70, 80, None) == "CB"


def test_TD14_gecerli_but_final_yerine_gecer():
    """TD-14 / G1, G2 (TK-01, TK-05): but verildiğinde (70, 40, 85) -> 79,0 -> 'CB'."""
    assert harf_notu(70, 40, 85) == "CB"


# =============================================================================
# 2. Denklik Payları (EP) — Geçersiz Girdiler (TD-02..TD-13, TD-15..TD-19)
# =============================================================================

@pytest.mark.parametrize("td, gereksinim, vize, final, but", [
    # TD-02..TD-07 / G1: vize için geçersiz denklik payları
    ("TD-02", "G1", -10, 70, None),    # TD-02 / G1 (TK-02): vize < 0
    ("TD-03", "G1", 120, 70, None),    # TD-03 / G1 (TK-02): vize > 100
    ("TD-04", "G1", 75.5, 70, None),   # TD-04 / G1 (TK-03): vize float
    ("TD-05", "G1", True, 70, None),   # TD-05 / G1 (TK-03, B3): vize bool
    ("TD-06", "G1", "70", 70, None),   # TD-06 / G1 (TK-03, B6): vize str
    ("TD-07", "G1", None, 70, None),   # TD-07 / G1 (TK-03, B6): vize None
    # TD-08..TD-13 / G1: final için geçersiz denklik payları
    ("TD-08", "G1", 70, -5, None),     # TD-08 / G1 (TK-02): final < 0
    ("TD-09", "G1", 70, 105, None),    # TD-09 / G1 (TK-02): final > 100
    ("TD-10", "G1", 70, 80.0, None),   # TD-10 / G1 (TK-03, B3): final float
    ("TD-11", "G1", 70, False, None),  # TD-11 / G1 (TK-03, B3): final bool
    ("TD-12", "G1", 70, "80", None),   # TD-12 / G1 (TK-03, B6): final str
    ("TD-13", "G1", 70, None, None),   # TD-13 / G1 (TK-03, B6): final None
    # TD-15..TD-19 / G1: but için geçersiz denklik payları
    ("TD-15", "G1", 70, 70, -3),       # TD-15 / G1 (TK-02): but < 0
    ("TD-16", "G1", 70, 70, 110),      # TD-16 / G1 (TK-02): but > 100
    ("TD-17", "G1", 70, 70, 60.5),     # TD-17 / G1 (TK-03, B3): but float
    ("TD-18", "G1", 70, 70, True),     # TD-18 / G1 (TK-03, B3): but bool
    ("TD-19", "G1", 70, 70, "60"),     # TD-19 / G1 (TK-03, B6): but str
])
def test_ep_gecersiz_girdiler(td, gereksinim, vize, final, but):
    """TD-02..TD-13, TD-15..TD-19 / G1 (TK-02, TK-03): Geçersiz girdilerde ValueError."""
    with pytest.raises(ValueError):
        harf_notu(vize, final, but)


# =============================================================================
# 3. Denklik Payları (EP) — 9 Harf Notu Çıktı Payı ve Ağırlık Kontrolü (TD-20..TD-28)
# =============================================================================

@pytest.mark.parametrize("td, gereksinim, vize, final, but, beklenen", [
    ("TD-20", "G5", 95, 95, None, "AA"),     # TD-20 / G5 (TK-10): ort. 95 -> AA
    ("TD-21", "G5", 87, 87, None, "BA"),     # TD-21 / G5 (TK-10): ort. 87 -> BA
    ("TD-22", "G3,G5", 50, 100, None, "BB"), # TD-22 / G3, G5 (TK-06, TK-10): asimetrik 20+60=80 -> BB
    ("TD-23", "G3,G5", 100, 50, None, "CB"), # TD-23 / G3, G5 (TK-06, TK-10): asimetrik 40+30=70 -> CB
    ("TD-24", "G5", 65, 65, None, "CC"),     # TD-24 / G5 (TK-10): ort. 65 -> CC
    ("TD-25", "G5", 57, 57, None, "DC"),     # TD-25 / G5 (TK-10): ort. 57 -> DC
    ("TD-26", "G5", 52, 52, None, "DD"),     # TD-26 / G5 (TK-10): ort. 52 -> DD
    ("TD-27", "G5", 40, 52, None, "FD"),     # TD-27 / G5 (TK-10): 47,2 -> 47 -> FD
    ("TD-28", "G5", 20, 50, None, "FF"),     # TD-28 / G5 (TK-10): 8+30=38 -> FF
])
def test_ep_harf_notu_cikti_paylari(td, gereksinim, vize, final, but, beklenen):
    """TD-20..TD-28 / G3, G5 (TK-06, TK-10): 9 harf notu çıktı payı ve ağırlık kontrolü."""
    assert harf_notu(vize, final, but) == beklenen


# =============================================================================
# 4. Sınır Değer Analizi (BVA) — Geçerlilik Sınırları (TD-29..TD-46)
# =============================================================================

@pytest.mark.parametrize("td, gereksinim, vize, final, but", [
    ("TD-29", "G1", -1, 70, None),   # TD-29 / G1 (TK-02): vize alt sınır dışı (-1)
    ("TD-34", "G1", 101, 70, None),  # TD-34 / G1 (TK-02): vize üst sınır dışı (101)
    ("TD-35", "G1", 70, -1, None),   # TD-35 / G1 (TK-02): final alt sınır dışı (-1)
    ("TD-40", "G1", 70, 101, None),  # TD-40 / G1 (TK-02): final üst sınır dışı (101)
    ("TD-41", "G1", 70, 70, -1),     # TD-41 / G1 (TK-02): but alt sınır dışı (-1)
    ("TD-46", "G1", 70, 70, 101),    # TD-46 / G1 (TK-02): but üst sınır dışı (101)
])
def test_bva_gecersiz_sinirlar(td, gereksinim, vize, final, but):
    """TD-29, TD-34, TD-35, TD-40, TD-41, TD-46 / G1 (TK-02): Sınır dışı girdilerde ValueError."""
    with pytest.raises(ValueError):
        harf_notu(vize, final, but)


@pytest.mark.parametrize("td, gereksinim, vize, final, but, beklenen", [
    # vize geçerlilik sınırları (0, 1, 99, 100)
    ("TD-30", "G1", 0, 70, None, "FF"),       # TD-30 / G1 (TK-01): vize alt sınır (0), 42,0 -> 42
    ("TD-31", "G1", 1, 70, None, "FF"),       # TD-31 / G1 (TK-01): vize alt iç komşu (1), 42,4 -> 42
    ("TD-32", "G1", 99, 70, None, "BB"),      # TD-32 / G1 (TK-01): vize üst iç komşu (99), 81,6 -> 82
    ("TD-33", "G1", 100, 70, None, "BB"),     # TD-33 / G1 (TK-01): vize üst sınır (100), 82,0 -> 82
    # final geçerlilik sınırları (0, 1, 99, 100)
    ("TD-36", "G1,G4", 70, 0, None, "FF"),    # TD-36 / G1, G4 (TK-01, TK-08): final alt sınır (0)
    ("TD-37", "G1,G4", 70, 1, None, "FF"),    # TD-37 / G1, G4 (TK-01, TK-08): final alt iç komşu (1)
    ("TD-38", "G1", 70, 99, None, "BA"),      # TD-38 / G1 (TK-01): final üst iç komşu (99), 87,4 -> 87
    ("TD-39", "G1", 70, 100, None, "BA"),     # TD-39 / G1 (TK-01): final üst sınır (100), 88,0 -> 88
    # but geçerlilik sınırları (0, 1, 99, 100)
    ("TD-42", "G1,G2,G4", 70, 70, 0, "FF"),   # TD-42 / G1, G2, G4 (TK-01, TK-05, TK-08, B2): but=0 falsy
    ("TD-43", "G1,G2,G4", 70, 70, 1, "FF"),   # TD-43 / G1, G2, G4 (TK-01, TK-05, TK-08): but alt iç komşu (1)
    ("TD-44", "G1,G2", 70, 70, 99, "BA"),     # TD-44 / G1, G2 (TK-01, TK-05): but üst iç komşu (99), 87,4 -> 87
    ("TD-45", "G1,G2", 70, 70, 100, "BA"),    # TD-45 / G1, G2 (TK-01, TK-05): but üst sınır (100), 88,0 -> 88
])
def test_bva_gecerli_girdi_sinirlari(td, gereksinim, vize, final, but, beklenen):
    """TD-30..TD-33, TD-36..TD-39, TD-42..TD-45 / G1, G2, G4: 2 ve 3 değerli girdi sınırları."""
    assert harf_notu(vize, final, but) == beklenen


# =============================================================================
# 5. Sınır Değer Analizi (BVA) — Baraj Sınırları (TD-47..TD-52)
# =============================================================================

@pytest.mark.parametrize("td, gereksinim, vize, final, but, beklenen", [
    ("TD-47", "G4", 100, 49, None, "FF"),     # TD-47 / G4 (TK-08): final=49 baraj altı
    ("TD-48", "G4", 100, 50, None, "CB"),     # TD-48 / G4 (TK-09, B5): final=50 barajı geçer, ort. 70
    ("TD-49", "G4", 100, 51, None, "CB"),     # TD-49 / G4 (TK-09): final=51 baraj üst komşu, 70,6 -> 71
    ("TD-50", "G2,G4", 100, 80, 49, "FF"),    # TD-50 / G2, G4 (TK-05, TK-08): but=49 baraj altı
    ("TD-51", "G2,G4", 100, 30, 50, "CB"),    # TD-51 / G2, G4 (TK-05, TK-09): but=50 barajı geçer, ort. 70
    ("TD-52", "G2,G4", 100, 30, 51, "CB"),    # TD-52 / G2, G4 (TK-05, TK-09): but=51 baraj üst komşu, 70,6 -> 71
])
def test_bva_baraj_sinirlari(td, gereksinim, vize, final, but, beklenen):
    """TD-47..TD-52 / G2, G4 (TK-05, TK-08, TK-09): Baraj sınırı (49, 50, 51) testleri."""
    assert harf_notu(vize, final, but) == beklenen


# =============================================================================
# 6. Sınır Değer Analizi (BVA) — Harf Notu Geçiş Sınırları (TD-53..TD-74)
# =============================================================================

@pytest.mark.parametrize("td, gereksinim, vize, final, but, beklenen", [
    ("TD-53", "G5", 31, 51, None, "FF"),   # TD-53 / G5 (TK-10): FF|FD (3) ort. 43,0 -> FF
    ("TD-54", "G5", 35, 50, None, "FF"),   # TD-54 / G5 (TK-10): FF|FD (2&3) ort. 44,0 -> FF
    ("TD-55", "G5", 36, 51, None, "FD"),   # TD-55 / G5 (TK-10): FF|FD (2&3) ort. 45,0 -> FD
    ("TD-56", "G5", 40, 50, None, "FD"),   # TD-56 / G5 (TK-10): FF|FD (3) ort. 46,0 -> FD
    ("TD-57", "G5", 46, 51, None, "FD"),   # TD-57 / G5 (TK-10): FD|DD (2&3) ort. 49,0 -> FD
    ("TD-58", "G5", 50, 50, None, "DD"),   # TD-58 / G5 (TK-10): FD|DD (2&3) ort. 50,0 -> DD
    ("TD-59", "G5", 51, 51, None, "DD"),   # TD-59 / G5 (TK-10): FD|DD (3) ort. 51,0 -> DD
    ("TD-60", "G5", 54, 54, None, "DD"),   # TD-60 / G5 (TK-10): DD|DC (2&3) ort. 54,0 -> DD
    ("TD-61", "G5", 55, 55, None, "DC"),   # TD-61 / G5 (TK-10): DD|DC (2&3) ort. 55,0 -> DC
    ("TD-62", "G5", 59, 59, None, "DC"),   # TD-62 / G5 (TK-10): DC|CC (2&3) ort. 59,0 -> DC
    ("TD-63", "G5", 60, 60, None, "CC"),   # TD-63 / G5 (TK-10): DC|CC (2&3) ort. 60,0 -> CC
    ("TD-64", "G5", 69, 69, None, "CC"),   # TD-64 / G5 (TK-10): CC|CB (2&3) ort. 69,0 -> CC
    ("TD-65", "G5", 70, 70, None, "CB"),   # TD-65 / G5 (TK-10): CC|CB (2&3) ort. 70,0 -> CB
    ("TD-66", "G5", 79, 79, None, "CB"),   # TD-66 / G5 (TK-10): CB|BB (2&3) ort. 79,0 -> CB
    ("TD-67", "G5", 80, 80, None, "BB"),   # TD-67 / G5 (TK-10): CB|BB (2&3) ort. 80,0 -> BB
    ("TD-68", "G5", 84, 84, None, "BB"),   # TD-68 / G5 (TK-10): BB|BA (2&3) ort. 84,0 -> BB
    ("TD-69", "G5", 85, 85, None, "BA"),   # TD-69 / G5 (TK-10): BB|BA (2&3) ort. 85,0 -> BA
    ("TD-70", "G5", 89, 89, None, "BA"),   # TD-70 / G5 (TK-10): BA|AA (2&3) ort. 89,0 -> BA
    ("TD-71", "G5", 90, 90, None, "AA"),   # TD-71 / G5 (TK-10): BA|AA (2&3) ort. 90,0 -> AA
    ("TD-72", "G5", 91, 91, None, "AA"),   # TD-72 / G5 (TK-10): BA|AA (3) ort. 91,0 -> AA
    ("TD-73", "G5", 99, 99, None, "AA"),   # TD-73 / G5 (TK-10): AA üst (3) ort. 99,0 -> AA
    ("TD-74", "G5", 100, 100, None, "AA"), # TD-74 / G5 (TK-10): AA üst (2&3) ort. 100,0 -> AA
])
def test_bva_harf_gecis_sinirlari(td, gereksinim, vize, final, but, beklenen):
    """TD-53..TD-74 / G5 (TK-10): Tam sayı ortalamalı harf notu geçiş sınırları."""
    assert harf_notu(vize, final, but) == beklenen


# =============================================================================
# 7. Karar Tablosu — Kural Grubu 1: Geçerlilik, Bütünleme ve Baraj (TD-75..TD-79)
# =============================================================================

def test_TD75_karar_tablosu_k1_r1_but_gecerli_final_gecersiz():
    """TD-75 / G1, G2 (TK-02, TK-05, B1, K1-R1): but geçerli, final geçersiz -> ValueError."""
    with pytest.raises(ValueError):
        harf_notu(70, -5, 80)


@pytest.mark.parametrize("td, gereksinim, vize, final, but, beklenen", [
    ("TD-76", "G2,G4", 60, 70, None, "CC"),  # TD-76 / G2, G4 (TK-04, TK-09, K1-R2): but=None, final>=50 -> 66,0 -> CC
    ("TD-77", "G2,G4", 90, 45, None, "FF"),  # TD-77 / G2, G4 (TK-04, TK-08, K1-R3): but=None, final<50 -> baraj altı FF
    ("TD-78", "G2,G4", 70, 30, 80, "CB"),    # TD-78 / G2, G4 (TK-05, TK-09, K1-R4): düşük final, yüksek but -> 76,0 -> CB
    ("TD-79", "G2,G4", 80, 90, 40, "FF"),    # TD-79 / G2, G4 (TK-05, TK-08, K1-R5): yüksek final, düşük but -> baraj altı FF
])
def test_karar_tablosu_grup1(td, gereksinim, vize, final, but, beklenen):
    """TD-76..TD-79 / G2, G4 (TK-04, TK-05, TK-08, TK-09): Karar Tablosu Kural Grubu 1."""
    assert harf_notu(vize, final, but) == beklenen


# =============================================================================
# 8. Karar Tablosu — Kural Grubu 2: Yuvarlama ve Harf Notu (TD-80..TD-87)
# =============================================================================

@pytest.mark.parametrize("td, gereksinim, vize, final, but, beklenen", [
    ("TD-80", "G3,G5", 84, 85, None, "BA"),  # TD-80 / G3, G5 (TK-07, TK-10, K2-R1): 84,6 -> 85 -> BA
    ("TD-81", "G3,G5", 89, 90, None, "AA"),  # TD-81 / G3, G5 (TK-07, TK-10, K2-R1): 89,6 -> 90 -> AA
    ("TD-82", "G3,G5", 49, 50, None, "DD"),  # TD-82 / G3, G5 (TK-07, TK-10, K2-R1): 49,6 -> 50 -> DD
    ("TD-83", "G3,G5", 29, 55, None, "FD"),  # TD-83 / G3, G5 (TK-07, TK-10, K2-R2): 44,6 -> 45 -> FD
    ("TD-84", "G3,G5", 82, 83, None, "BB"),  # TD-84 / G3, G5 (TK-07, TK-10, K2-R3): 82,6 -> 83 -> BB
    ("TD-85", "G3,G5", 34, 50, None, "FF"),  # TD-85 / G3, G5 (TK-07, TK-10, K2-R4): 43,6 -> 44 -> FF
    ("TD-86", "G3,G5", 85, 84, None, "BB"),  # TD-86 / G3, G5 (TK-07, TK-10, K2-R5): 84,4 -> 84 -> BB
    ("TD-87", "G3,G5", 36, 50, None, "FF"),  # TD-87 / G3, G5 (TK-07, TK-10, K2-R6): 44,4 -> 44 -> FF
])
def test_karar_tablosu_grup2(td, gereksinim, vize, final, but, beklenen):
    """TD-80..TD-87 / G3, G5 (TK-07, TK-10): Karar Tablosu Kural Grubu 2 (yuvarlama)."""
    assert harf_notu(vize, final, but) == beklenen


# =============================================================================
# 9. Beyaz Kutu Eksik Dal Testi (TD-88)
# =============================================================================

def test_TD88_eksik_dal_negatif_ortalama_dongu_sonu():
    """TD-88 / G1 (TK-02): Eksik dal 27->30 ve satır 30 (return 'FF') için ek test.

    Kaynak kod incelemesi:
      - `vize` ve `final` 0-100 aralığında doğrulandığından geçerli girdilerle
        `yuvarlanmis >= 0` olur ve `HARF_ARALIKLARI` sonundaki `(0, "FF")`
        nedeniyle satır 27->30 dalı (satır 30: `return "FF"`) asla çalışmaz.
      - Ancak `but` parametresi `_not_dogrula` ile doğrulanmadığı için
        yeterince küçük negatif bir `but` değeri (ör. -50) verildiğinde:
        ortalama = 70*0.40 + (-50)*0.60 = -2.0 -> `yuvarlanmis = -2` olur.
        Döngü tüm aralıkları tüketir, 27->30 dalı ve satır 30 yürütülür.
      - Test esası G1 gereği geçersiz `but=-50` için `ValueError` beklenir;
        kod `ValueError` fırlatmak yerine satır 30'dan `'FF'` döndürdüğü için
        test başarısız olur ve hatayı (G1 eksik doğrulama) kanıtlar.
    """
    with pytest.raises(ValueError):
        harf_notu(70, 70, -50)

