"""Sistem 3: Harf notu hesaplama."""

BARAJ = 50
HARF_ARALIKLARI = [
    (90, "AA"), (85, "BA"), (80, "BB"), (70, "CB"),
    (60, "CC"), (55, "DC"), (50, "DD"), (45, "FD"), (0, "FF"),
]


def _not_dogrula(deger, ad):
    if isinstance(deger, bool) or not isinstance(deger, int):
        raise ValueError(f"{ad} tam sayı olmalıdır")
    if not (0 <= deger <= 100):
        raise ValueError(f"{ad} 0-100 aralığında olmalıdır")


def harf_notu(vize, final, but=None):
    _not_dogrula(vize, "Vize")
    _not_dogrula(final, "Final")

    if final <= BARAJ:
        return "FF"

    etkin_final = but if but else final
    ortalama = vize * 0.40 + etkin_final * 0.60
    yuvarlanmis = int(ortalama)
    for alt_sinir, harf in HARF_ARALIKLARI:
        if yuvarlanmis >= alt_sinir:
            return harf
    return "FF"
