#!/usr/bin/env python3
"""Seri mimarisi denetimi. Kullanım: python3 mimari.py metin.txt [metin2.txt ...]   |   python3 mimari.py --sina
İlk satır "# seri: neden | 101 | evrak | dil". Her slaydın başlığı işini söyler: "[KURAL] Bir yıl tam 365 gün sürmüyor."
Sıra ve sınırlar references/mimari.md'den gelir. Uyarı çıkmaması metnin serisine uyduğunu gösterir, iyi olduğunu göstermez."""
import re, sys
from denetle import kucuk, kelimeler, cumleler, slaytlar, dosya_oku, yaz

SERI = {  # sıra düzeni, en çok geçmiş zaman yüzdesi
    "neden": (r"SORU (ÖRNEK )?(TAHMİN )?(DENE )?KURAL (HESAP (ÖRNEK )?TERSİ|TERSİ (ÖRNEK )?HESAP) ÇÜNKÜ ", 35),
    "101": (r"KAPAK NEDİR NEYE_BENZER PARÇALARI NASIL_ÇALIŞIR NEREDE KARIŞTIRMA ÖZET ", 15),
    "evrak": (r"KAPAK (ALAN ){3,5}BOZAN ONAY ", 100),
    "dil": (r"KAPAK NE_OLUYOR NEREDEN_ÇIKTI (AYRINTI ){1,2}ASIL_MESELE BİZE_NE SÖZ_SENDE ", 70),
}
BOLUM = re.compile(r"\b(mühendisliği|iktisatçı|işletmeci|bölümü|bölümünden)\b")
GECMIS = re.compile(r"\w+([dt][ıiuü](m|n|k|ler|lar)?|m[ıiuü]ş(ler|lar|t[ıiuü])?|yordu|yormuş)$")
GECMIS_DEGIL = {"kendi", "şimdi", "altı", "kodu", "adı", "tadı", "yedi", "hadi"}
OLAY = re.compile(r"\b(derken|ertesi|o gece|(?<![ıiuü]n )sonunda|meğer)\b")  # "yılın sonunda" anlatı değil, zaman
TARIH = re.compile(r"\b(1[89]|20)\d\d(?=['’]| yıl)|\b(ocak|şubat|mart|nisan|mayıs|haziran|temmuz|ağustos|eylül|ekim|kasım|aralık) (1[89]|20)\d\d\b")

def oku(t):
    s = re.search(r"(?mi)^#\s*seri:\s*(\S+)", t)
    sl = []
    for bas, gov in slaytlar(t, etiketli=True):
        m = re.match(r"\[([^\]]+)\]\s*(.*)", bas)
        sl.append((m[1], m[2], gov) if m else ("?", bas, gov))
    return s and kucuk(s[1]), sl

def mimari(t):
    seri, sl = oku(t)
    if seri not in SERI:
        return [(0, f"seri belli değil, ilk satır şöyle olmalı: # seri: {' | '.join(SERI)}")]
    b, (duzen, gecmis) = [], SERI[seri]
    sira = "".join(e.replace(" ", "_") + " " for e, _, _ in sl)
    if not re.fullmatch(duzen, sira):
        b.append((0, f"slaytların işi ya da sırası bozuk: {sira.strip()}"))
    son = [kelimeler(c)[-1] for _, x, g in sl for c in [x] + cumleler(g) if kelimeler(c)]
    oran = 100 * sum(bool(GECMIS.match(k)) and k not in GECMIS_DEGIL for k in son) / max(1, len(son))
    if oran > gecmis:
        b.append((0, f"cümlelerin yüzde {oran:.0f} kadarı geçmiş zaman, bu seride en çok {gecmis}. Metin olay anlatımına kaymış"))
    for i, (e, x, g) in enumerate(sl, 1):
        h = kucuk(x + " " + g)
        if seri != "evrak" and (m := OLAY.search(h)):
            b.append((i, f"olay sözü «{m[0]}», slayt anlatıya kaymış"))
        if e == "HESAP" and not re.search(r"\d", g): b.append((i, "hesapta sayı yok"))
        if e == "ÇÜNKÜ" and not re.search(r"çünkü|kısacası|\biçin\b|yüzden", h): b.append((i, "sonuçta sebep söylenmemiş: çünkü, kısacası, için"))
        if e == "ÇÜNKÜ" and len(kelimeler(x)) > 15: b.append((i, "ÇÜNKÜ başlığı 15 kelimeyi geçiyor"))
        if seri == "101" and e not in ("NEREDE", "KARIŞTIRMA") and TARIH.search(h):
            b.append((i, "101'de tarih var, bu bir ders slaydı"))
        if e in ("ALAN", "BOZAN") and re.search(r"\b(sen|senin|sana|ben|benim)\b", h): b.append((i, "belgede «sen» ya da «ben» geçiyor"))
        if seri == "dil":
            if BOLUM.search(h): b.append((i, "bölüm adı geçiyor, bu seri kimseyi ayırmaz"))
            if e == "NE OLUYOR" and not re.search(r"\d", h): b.append((i, "haberde tarih yok"))
            if e == "SÖZ SENDE" and "?" not in x: b.append((i, "son slaytta okura soru yok"))
    return b

def sina():
    iyi = "# seri: neden\n[SORU] Neden iki kalem var?\n\n[KURAL] Biri hep ödünç gidiyor.\n\n[HESAP] Kalan kalem.\n2 - 1 = 1 kalem.\n\n[TERSİ] Tek kalem olsa sen yazamazsın.\n\n[ÇÜNKÜ] İki kalem var, çünkü biri geri gelmiyor."
    assert not mimari(iyi), mimari(iyi)
    olay = "# seri: neden\n[SORU] Neden iki kalem var?\n\n[KURAL] Adam eve geldi.\nDerken kapı kapandı.\n\n[HESAP] Hesap yaptı.\n\n[ÇÜNKÜ] Güldüler."
    m = " ".join(x for _, x in mimari(olay))
    assert all(k in m for k in ("sırası bozuk", "geçmiş zaman", "derken", "sayı yok", "sebep")), m
    dil = "# seri: dil\n[KAPAK] Ne oldu?\n\n[NE OLUYOR] Oylama açıldı.\n\n[NEREDEN ÇIKTI] Eski iş.\n\n[AYRINTI] Liste.\n\n[ASIL MESELE] Yargı.\n\n[BİZE NE] İşletme bölümü seviyor.\n\n[SÖZ SENDE] Yaz."
    assert [x[:5] for _, x in mimari(dil)] == ["haber", "bölüm", "son s"], mimari(dil)
    assert "seri belli değil" in mimari("Başlık\nGövde")[0][1]
    ders = lambda x: " ".join(m for _, m in mimari(f"# Seri: 101\n[NEDİR] Tanım.\n{x}"))
    assert "tarih var" in ders("Bu 1969'da çıktı.") and "tarih var" in ders("Kasım 2022 önemli.") and "tarih var" not in ders("2000 kelimelik özet.")
    assert "olay sözü" in ders("Sonunda eve vardı.") and "olay sözü" not in ders("Ayın sonunda biter.")
    son = lambda x: " ".join(m for _, m in mimari(f"# seri: neden\n[ÇÜNKÜ] {x}"))
    assert "sebep" in son("Bu kutunun içinde duruyor.") and "15 kelime" in son("çünkü " + "çok " * 15)
    print("sınama tamam")

if __name__ == "__main__":
    if sys.argv[1:] == ["--sina"]:
        sina()
    elif sys.argv[1:] and not sys.argv[1].startswith("-"):
        for y in sys.argv[1:]:
            t = dosya_oku(y)
            yaz(y, t, mimari(t))
    else:
        sys.exit(__doc__)
