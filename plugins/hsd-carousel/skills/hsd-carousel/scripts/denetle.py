#!/usr/bin/env python3
"""Karusel metni denetimi. Kullanım: python3 denetle.py metin.txt [metin2.txt ...]   |   python3 denetle.py --sina
Dosya düzeni: slaytlar boş satırla ayrılır, her slaydın ilk satırı başlıktır, # ile başlayan satır atlanır.
Birden çok dosya verilirse bölümler arasında tekrar eden kalıbı da arar.
Çıktı yalnız bakılacak yeri gösterir. Son karar, cümle sesli okunarak verilir."""
import os, re, sys, tempfile
from statistics import pstdev

kucuk = lambda s: s.replace('İ', 'i').replace('I', 'ı').lower()
KELIME = re.compile(r"[a-zçğıöşüâîû]+")
kelimeler = lambda s: KELIME.findall(kucuk(s))
SOZCUK = set("de da ki ya bile zaten işte hani meğer artık hele galiba belki tabii yani hatta üstelik sanki yoksa madem diye oysa halbuki ama hep hiç ise mi mı mu mü".split())
ULAC = re.compile(r"\w+(ıp|ip|up|üp|arak|erek|ınca|ince|unca|ünce|rken|yken|madan|meden|[dt][ıiuü]kça|[dt][ıiuü]kçe|[dt][ıiuü]ğ[ıiuü]nda|[dt][ıiuü]ğ[ıiuü]nde)$")
CEKIM = re.compile(r"\w+([ıiuü]yor(um|sun|uz|sunuz|lar)?|m[ıiuü]ş(ler|lar)?|[dt][ıiuü](m|n|k|ler|lar)?|[aeıiuü]r(sın|sin|lar|ler)?|m[ae]z(sın|sin)?|[ae]c[ae][kğ]\w*|m[ae]l[ıi])$")
CEVIRI = ["tarafından", "sahip", "bir şekilde", "olarak", "gerçekleştir", "sağlamak", "sunuyor", "yer alıyor", "anlamına gel", "söz konusu", "önemli ölçüde", "beraberinde", "deneyim", "keşfet"]
KLISE = ["hazır mısın", "kapılarını arala", "kapılarını aç", "geride bırak", "mutluluk duy", "gururla", "yolculuğumuz", "bir yolculu", "serüven", "geleceğe yön", "fark yarat", "yorumlarda buluş", "sizi bekliyor", "seni bekliyor", "perde arkası", "biliyor muydun", "dopdolu", "ilham", "kaçırma"]

YAKIN = re.compile(r"ankara|türkiye|istanbul|kampüs|odtü|erzurum|anadolu|osmanlı")
DERS = ["bu hikâye bize", "bize öğretti", "unutma ki", "asla pes", "vazgeçme", "ders alma", "başarının sırrı", "hayallerin", "küçük adımlar"]
# seriler aynı sese dönmesin diye seriye uymayan kural burada kapatılır
MUAF = {"evrak": ("kopuk", "ad", "kisa", "tanik", "kucuk", "ulac", "mis", "sapma", "okur", "yakin", "resmi"), "101": ("ad", "tanik", "ulac", "sapma", "yakin"), "dil": ("ad", "sapma"), "neden": ("yakin",)}
MIS = re.compile(r"\w*m[ıiuü]ş(ler|lar|t[ıiuü]r)?$")
DONUM = "meğer derken halbuki oysa neyse".split()

def dosya_oku(yol):
    """Not Defteri'nin BOM'lu UTF-8 dosyasını da açar, açılmayan dosyada tek satırlık hata verir."""
    try:
        t = open(yol, encoding="utf-8-sig").read()
    except OSError:
        sys.exit(f"{yol}: dosya açılamadı")
    except UnicodeDecodeError:
        sys.exit(f"{yol}: dosya UTF-8 değil, UTF-8 olarak kaydedin")
    if not list(slaytlar(t)):
        sys.exit(f"{yol}: dosyada slayt metni yok")
    return t

def yaz(yol, t, bulgu):
    sifirdan = re.search(r"(?mi)^#\s*seri:\s*neden\b", t) is not None  # bu serinin kapağı 0 numaradır
    print(f"{yol}: {len(bulgu)} uyarı")
    for i, m in bulgu:
        print(f"  slayt {i - sifirdan}: {m}" if i else f"  bölüm: {m}")

def slaytlar(t, etiketli=False):
    for blok in re.split(r"\n\s*\n", re.sub(r"(?m)^#.*$", "", t)):
        s = [x.strip() for x in blok.strip().split("\n") if x.strip()]
        if s:  # [KURAL] gibi iş etiketi yalnız mimari.py içindir, metin sayılmaz
            yield s[0] if etiketli else re.sub(r"^\[[^\]]+\]\s*", "", s[0]), " ".join(s[1:])

def cumleler(t):
    return [c for c in re.split(r"(?<=[.!?…])[\"”»’')]*\s+", t) if kelimeler(c)]

def denetle(t):
    sl, bulgu, butun = list(slaytlar(t)), [], []
    m = re.search(r"(?mi)^#\s*seri:\s*(\S+)", t)
    muaf = MUAF.get(m and kucuk(m[1]), ())
    for i, (bas, gov) in enumerate(sl, 1):
        bk, cs = kelimeler(bas), cumleler(gov)
        butun += [bas] + cs
        ek = lambda m: bulgu.append((i, m))
        soz = bas[:1] in "“\""  # başlık birinin ağzından çıkmış söz: hem yargı hem tanık
        if "ad" not in muaf and len(bk) <= 2 and "?" not in bas and not soz and not any(CEKIM.match(k) for k in bk):
            ek(f"başlık yalnız ad: «{bas}». Yargı ya da soru gerekir")
        kisa = [len(kelimeler(c)) <= 4 for c in cs]
        if "kisa" not in muaf and any(a and b for a, b in zip(kisa, kisa[1:])):
            ek("arka arkaya iki kısa cümle. Bağlanmalı ya da biri silinmeli")
        n = len(bk) + len(kelimeler(gov))
        if n > 48:
            ek(f"{n} kelime, en çok 48")
        h = kucuk(bas + " " + gov)
        for liste, ad in ((CEVIRI, "çeviri izi"), (KLISE, "kulüp klişesi"), (DERS, "öğüt dili")):
            for x in liste:
                if re.search(r"(?<!\w)" + re.escape(x), h):
                    ek(f"{ad}: «{x}»")
        if "resmi" not in muaf and re.search(r"m[ae]kt[ae]d[ıi]r", h):
            ek("çeviri izi: «-maktadır, -mektedir»")
        if "tanik" not in muaf and 1 < i < len(sl) and not soz and not re.search(r"\d|“|\"|[a-zçğıöşü,:;] [A-ZÇĞİÖŞÜ][a-zçğıöşü]+|[A-ZÇĞİÖŞÜ]\w+['’]", gov):
            ek("sayı, ad ya da söz yok. Kim, nerede, ne kadar?")
    w = kelimeler(" ".join(butun))
    n, m = max(1, len(w)), max(1, len(butun))
    parca, ulac, degil = 1000 * sum(x in SOZCUK for x in w) / n, 100 * sum(bool(ULAC.match(x)) for x in w) / m, w.count("değil")
    if "kucuk" not in muaf and parca < 30: bulgu.append((0, f"küçük sözler az: 1000 kelimede {parca:.0f} (Türkçe metinde 38-50)"))
    if "ulac" not in muaf and ulac < 12: bulgu.append((0, f"bağlayan ek az: 100 cümlede {ulac:.0f} (Türkçe metinde 20-26)"))
    if degil > 1: bulgu.append((0, f"«değil» {degil} kez, bölümde en çok 1"))
    govde = [len(kelimeler(c)) for _, g in sl for c in cumleler(g)]
    if "kopuk" not in muaf and len(govde) >= 5 and (o := sum(govde) / len(govde)) < 7:
        bulgu.append((0, f"cümleler kopuk: gövdede ortalama {o:.1f} kelime (popüler Türkçe metinde 13-14, slaytta en az 7). Cümleler bağlanmalı"))
    if len(sl) > 3 and not re.search(r"\?|bakalım|baktık|anlattık|anlatıyoruz", " ".join(b + " " + g for b, g in sl[:2])):
        bulgu.append((0, "giriş yok: ilk iki slaytta soru da vaat de geçmiyor"))
    boy = [k for c in butun if (k := kelimeler(c))]
    if len(boy) >= 12:  # az cümlede oran yanıltır
        mis = 100 * sum(bool(MIS.match(k[-1])) for k in boy) / len(boy)
        if "mis" not in muaf and mis > 10: bulgu.append((0, f"cümlelerin yüzde {mis:.0f} kadarı -miş ile bitiyor (Türk yazarlarda 1-4). Belgesi olan olay -di ile anlatılmalı"))
        if "sapma" not in muaf and (s := pstdev(map(len, boy))) < 2.5: bulgu.append((0, f"cümle boyları birbirine yakın, sapma {s:.1f} (Ömer Seyfettin 4,9). Bir slayt tek uzun cümleyle yazılmalı"))
    if w.count("meğer") > 1: bulgu.append((0, "«meğer» birden çok"))
    yer = re.search(r"(?mi)^#\s*yer:\s*(.+)", t)  # "# yer: Bornova, İzmir" kulübün kendi yerleri
    yerler = [kucuk(x.strip()) for x in yer[1].split(",") if x.strip()] if yer else []
    metin = kucuk(re.sub(r"(?m)^#.*$", "", t))
    if "yakin" not in muaf and not YAKIN.search(metin) and not any(x in metin for x in yerler):
        bulgu.append((0, "yerel karşılık yok: kulübün bölgesi, şehri ya da kampüs geçmiyor"))
    if "okur" not in muaf and not re.search(r"\b(sen|sana|seni\w*|biz|siz|gönder|yaz)\b|\w+(yorsun|rsın|rsin|dın|din|tın|tin)\b", kucuk(t)):
        bulgu.append((0, "okura hiç seslenmiyor"))
    return bulgu

def dizi(metinler):
    """Bölümler arası tekrar: tek bölümde görünmeyen, seri yan yana gelince yapay duran kalıp."""
    n, bulgu = len(metinler), []
    for d in DONUM:
        if (k := sum(d in kelimeler(t) for t in metinler)) > max(1, n / 4):
            bulgu.append(f"«{d}» {n} bölümün {k} tanesinde, dönüş başka türlü kurulmalı")
    if n > 3 and all(t.rstrip().endswith("?") for t in metinler):
        bulgu.append("bütün bölümler soruyla bitiyor, biri sözle ya da görüntüyle kapanmalı")
    return bulgu

def sina():
    kotu = "Takvim.\nİçinde saat yok. Gün sayılır.\n\nHesap.\nSüs değil. Fark çıkar.\n\nKayma.\nMevsim kayar."
    iyi = "Kalemin Ankara'da yine mi kayboldu?\nHer slayt başka yerden bakıyor.\n\nBoşuna bekliyorsun o kalemi.\nAli'ye 2016'da sormuşlar, hayır demiş; baştan sorunca daha çok kızıyor.\n\nKaç kalemin var?\nÖnce çantana bakıp sonra yaz, rengini de ekle."
    k, y = denetle(kotu), denetle(iyi)
    assert sum("başlık yalnız ad" in m for _, m in k) == 3, k
    assert any("arka arkaya" in m for _, m in k), k
    assert not y, y
    # cümle başındaki özel ad da tanık sayılır, kesme işaretinden tanınır
    ad = iyi.replace("Ali'ye 2016'da sormuşlar", "Ali'nin arkadaşı anlatmış")
    assert not any("sayı, ad" in m for _, m in denetle(ad)), denetle(ad)
    assert "okura hiç seslenmiyor" not in [m for _, m in denetle("Ucu tut.\nKablo katlanınca örgü de biter.\n\nSon.\nSeninki şu an kaç düğüm?")]
    assert not any(i == 2 for i, _ in denetle("Kim yaptı?\nDört üye.\n\n“Kalem bende.”\nİlk isteyen de geri vermeyen de oymuş.\n\nSen kaçıncı üyeydin?\nYaz da görelim.")), "tırnaklı başlık"
    tekduze = "Kim yaptı?\n" + "\n\n".join("Adam eve gelmiş.\nMeğer kapı açık kalmış. Kedi de kaçmış." for _ in range(5))
    m = " ".join(x for _, x in denetle(tekduze))
    assert "-miş ile" in m and "sapma" in m and "birden çok" in m, m
    assert len(dizi([tekduze + "\n\nSence kim?"] * 4)) == 2 and not dizi([kotu, iyi, tekduze])
    assert any("yalnız ad" in x for _, x in denetle(kotu)) and not any("yalnız ad" in x or "kısa" in x for _, x in denetle("# seri: evrak\n" + kotu)), "muafiyet"
    assert denetle("# seri: Evrak\n" + kotu) == denetle("# seri: evrak\n" + kotu), "seri adında büyük harf"
    resmi = lambda s: any("-maktadır" in x for _, x in denetle(s + "Kim yaptı?\nİş yapılmaktadır, sonuç görülmektedir."))
    assert resmi("") and not resmi("# seri: evrak\n"), "resmî ek"
    kopuk = "Neden 0?\nSayma 0'dan başlar.\n\n" + "\n\n".join(["Uzaklık bu.\nBaşta durur, bakar 5 kez."] * 5)
    m = " ".join(x for _, x in denetle(kopuk)); assert "kopuk" in m and "giriş yok" not in m, m
    assert "giriş yok" in " ".join(x for _, x in denetle(kopuk.replace("?", ".")))
    izmir = iyi.replace("Ankara'da", "Bornova'da")
    yerel = lambda x: any("yerel karşılık" in m for _, m in denetle(x))
    assert yerel(izmir) and yerel("# yer: Göztepe\n" + izmir) and not yerel("# yer: Bornova, İzmir\n" + izmir), "yer"
    assert yerel("# Seri: dil\n" + izmir) and not yerel("# seri: neden\n" + izmir), "yerel muafiyet"
    with tempfile.TemporaryDirectory() as d:
        yol = os.path.join(d, "bom.txt")
        open(yol, "w", encoding="utf-8-sig").write("# seri: 101\n" + iyi)
        assert dosya_oku(yol).startswith("# seri"), "BOM"
    print("sınama tamam")

if __name__ == "__main__":
    if sys.argv[1:] == ["--sina"]:
        sina()
    elif sys.argv[1:] and not sys.argv[1].startswith("-"):
        metinler = [dosya_oku(y) for y in sys.argv[1:]]
        for y, t in zip(sys.argv[1:], metinler):
            yaz(y, t, denetle(t))
        for m in dizi(metinler):
            print(f"seri: {m}")
    else:
        sys.exit(__doc__)
