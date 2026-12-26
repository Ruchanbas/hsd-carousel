# Seri yerleşimi

Her serinin yerleşimi ayrıdır; başlık, nesne ve yazı aynı yerde durursa renk değişse de slaytlar aynı görünür. Aşağıdaki ölçüler gri taslakla ve gerçek metinle sınanmıştır. 1080 x 1350, piksel, sol üst köşe.

## Logo, dört seride de

Logo altta ortadadır, görünen işaret genişliğin yaklaşık üçte biridir. Ölçüler 440 x 154 piksellik logo görseli içindir. Ortaklı etkinlik gönderilerinde logo üstte, ortakların yanında durur; bu durumda kullanıcıya sorulur.

| Seri | Zemin | Logo görseli (440 x 154) |
| --- | --- | --- |
| 101 | Duvarın üstüne doğrudan | left 320, top 1184 |
| Gelen evrak | Kâğıdın üstüne doğrudan, kâğıdın ortasına göre | left = kâğıdın ortası - 220, top 1184 |
| Neden böyle? | Boydan boya krem şerit, y 1206, 144 yüksek, #FFF1D6 | left 320, top 1188 |
| Herkesin dilinde | Boydan boya krem şerit, y 1206, 144 yüksek, #FBEEDB | left 320, top 1188 |

- Şerit bütün eni kaplar. Ortaya konan 500 px'lik kutu sonradan eklenmiş gibi görünür.
- Logo görselin içinde ortalı değilse `kulup.md` içindeki yatay kaydırma değeri left değerine eklenir.
- Yazı ve etiketler y 1186'da biter. Figürün ayağı şeride değiyorsa sahne yukarı alınır, ayak kesilmez.
- Yukarı alınan yazı rafın ya da nesnenin gölgesine giriyorsa sahne de aynı kadar yukarı alınır (101'de 12 ile 56 px).
- **Aşağıdaki ölçülerde y 1186'nın altında kalan değer varsa logo alanıyla çakışır; bu tablo geçerlidir.**

## Neden böyle? · hesap kâğıdı

- Başlık y 150, 84 ile 116 punto. Altında **hesap alanı** y 350 ile 850: formül, tablo, çubuk, kod.
- Sarı şerit y 880 ile 1116, slayt numarası 212 punto, sol 66. Şeridin üstünde yalnız kanıt nesnesi.
- Şerit slayttan slayda süreklilik kurar: DENE'deki nesne KURAL'da değişmiş hâliyle yeniden görünür.
- HESAP slaydında şeritte nesne yoktur. Çubukların en uzunu 700'ü geçmez, sağına sayı sığar.
- Dipnot y 1140, tek satır, 36 punto. "Kaydır >" cümlenin sonunda.

**Pencereli şerit:** Görsel top 240, üst boşluk aynı görselin dikey aynalısı top -1110. İki pencerenin ortası x 297 ve 790, y 1003; rakam 116 punto, altında 34 puntoluk ad, y 1146. Baş parça tek pencerelidir, yatay aynalısı son parça olur.

## 101 · ders levhası

**Ölçüler:** iş etiketi kutusu y 66, 62 yüksek. Başlık y 168, en çok iki satır. Harf dairesi 76 piksel çapında, nesnenin üst kenarında. Üç sütunlu slaytta ad y 998, açıklama y 1070. Tek metinli slaytta yazı y 996, dört satır. ÖZET'te adlar y 972, yazı y 1040, üç satır. Yedi duraklı çizgi en üstte, y 34, 12 yüksek; altı logoya ayrılmıştır. Bütün sahneler aynı raftadır: yeni sahne, eski sahne referans verilip istemde "yalnız raftakileri değiştir" denerek üretilir.

- Sol üstte **iş etiketi**: dolu dikdörtgen, 38 punto. Tanım cümlesi 60 punto, en çok iki satır. Başlık bilerek küçüktür, ana öğe şemadır.
- Şema y 370 ile 800, kırmızı raf y 800. Nesneler 270 geniş, üç sütun: x 72, 405, 738.
- **Açıklama nesnenin tam altında,** aynı sütunda: ad 52 punto, üç kısa satır 38 punto. Ayrı bir liste yapılmaz; yazı resme yakın durduğunda okur eşleştirme yapmak zorunda kalmaz.
- **PARÇALARI'nda ok yok, NASIL ÇALIŞIR'da numaralı ok var.** Oksuz şema parçaları, oklu şema işleyişi anlatır. İkisi karıştırılmaz.
- **Numaralar okuma yönünde dizilir:** soldan sağa, yukarıdan aşağı. 3 numara 2'nin üstünde durduğunda adımlar ters okunur.
- **Ok ile cümle aynı şeyi söyler.** 1 numaralı ok nereden nereye gidiyorsa 1. cümle de onu anlatır. Gri taslakta en sık çıkan hata budur.
- En üstte yedi duraklı çizgi, y 34: her durak 120 x 12, ara 16. Bulunulan durak doludur.
- Aynı nesne bütün slaytlarda aynı harfi ve aynı biçimi taşır.

**Görsel üretmeden yeni sahne:** 101'in bütün raf sahnelerinde duvar, raf ve ışık aynıdır, bu nedenle iki sahne yan yana konabilir. İki kare de 0,725 ölçekle küçültülür (900 x 1126, top 226), her biri `crop_media` ile kendi yarısına kırpılır, ek yerine 16 px koyu dikey çizgi konur ve iki tarafa ad verilir. Üstteki boşluğu aynı karelerin dikey aynası kapatır.

**101 panoraması, tek görsel üç slayt:** LANDSCAPE_3_2 tek görsel üretilir. Solda PARÇALARI ve ÖZET nesneleri, sağda NEREDE nesneleri, raf kesintisiz. 2310 x 1540, top 0; sol yarı left -9, sağ yarı left -1230. İstemde her nesnenin yeri yüzde olarak verilir, "aynı duvar, aynı raf" yazılır, boş raf görseli referans gösterilir. Üç sütunun yazısı bu ölçüde x 72, 430, 752.

**Kart ve puan:** boş raf görselinin üstünde kartlar y 858'de rafa oturur, gölge 12 px sağa.

## Gelen evrak · kâğıt

- Kâğıt x 96 ile 984, üstten alta kesintisiz. Kenarda yalnız masa görünür.
- Bütün yazı IBM Plex Mono. Alan adı 56, noktalı çizgi y 218, cevap 150 punto, açıklama 48 punto üç satır.
- Çerçevenin altında, y 1134'te sağda "Devamı >" bulunur. Altındaki alan logoya ayrılmıştır. Son slaytta "Devamı >" yoktur.
- 150 punto en çok 9 harf alır. Uzun cevap 96'ya iner ve iki satıra bölünür.
- Archivo Black yalnız kapakta ve belgedeki dev rakamda. Renk yalnız kaşede.

**Tek görselle bütün belge:** Üstünde boş kâğıt bulunan tek görsel yedi slayt için yeterlidir. Kapakta 1296 x 1620, left -60, top -110. İçeride aynı görsel 2800 x 3500, left -877, top -1690'dan başlar, her slaytta 80 px yukarı kayar; kâğıt slaydı doldurur, iki yanda zemin görünür. İki çerçeve: üstte alan adı koyu etikette, dev cevap ve birimi (y 146-786); altta görevli notu (y 810-1118, 40 punto, satır en çok 29 harf). Son slaytta damga ve boş imza çizgisi. Tek hane 380 punto, iki satırlık cevap 148 ile 200 arası.

**Kâğıt fotoğrafın altında bitiyorsa:** İçeride görsel 1709 x 2136, left -245, top -1126'dan başlar, her slaytta 8 px yukarı kayar. Aynı görselin dikey aynası hemen altına konur, 4 px bindirilir; bindirme olmazsa ince bir çizgi çıkar. Son slaytta kâğıdın yanındaki nesne gösterilecekse left -500 olur, çerçeveler 626 px'e daralır.

## Herkesin dilinde · minik kalabalık

- Zemin mat turuncu (#E87F37), yazı koyu kahve (#23120B). Işık sol üstten, gölge sağ alta.
- Kapak: başlık y 124, 116 punto, iki satır, ikinci satır nesnenin üstüne oturur. Açıklama nesnenin solundaki boşlukta, y 420, 30 punto.
- İç slayt: başlık y 140, 74 punto, iki satır. Sahne y 380 ile 1090 arası. Açıklama 30 ile 32 punto, en çok üç satır ve y 1186'da biter; sığmıyorsa nesnenin yanındaki boşluğa dar sütun olarak girer.
- Yazı nesnenin üstüne de yazılır: kart, kitap sırtı, pankart. Bölüm etiketi kutusu yok.
- Yeni sahne için serinin kapak görseli referans verilir, istemde "aynı kâğıt zemin, aynı ışık, aynı figürler, yalnız nesne değişsin" yazılır.

**Panorama:** LANDSCAPE_3_2 tek görsel üretilir ve iki slayda bölünür: 2180 x 1453, top -30, ilkinde left 0, ikincide left -1080. İstemde nesneler panoramanın %25 ve %75'ine konur, ortaya yürüyen bir figür istenir; kaydırıldığında slayttan slayda geçer. Üst %26 ve alt %28 yazı için boş bırakılır.

## Görsel tasarrufu

101'de önce ÖZET rafı üretilir, diğer slaytlar ondan kırpılır. Herkesin dilinde'de liste (kitap sırtları) iki slaytta kullanılır: birinde yazılır, diğerinde işaretlenir.

## Sınama

Beş iç slayt griye çevrilip yan yana konur. Renksiz hâlde hangisinin hangi seri olduğu görünmüyorsa yerleşimler birbirine fazla benziyordur.

Kaynak: Heiser ve Tversky 2006 (okun şemayı parçadan işleyişe çevirmesi) · Jian ve Wu 2014 (numaralı okla işleyiş sorularında daha az yanlış) · Mayer, yakınlık ilkesi. Kaynakların özetlerinden yararlanılmıştır.
