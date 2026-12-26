# Yerleşim ölçüleri

Ölçüler 1080 x 1350 piksellik sayfa içindir, sol üst köşeden başlar.

## Alanlar

| Alan | Yeri |
| --- | --- |
| Yan boşluk | Her iki yanda en az 72 px |
| Üst satır (kulüp adı, slayt numarası) | y 66 ile 110 |
| Başlık | Kapakta y 124, içeride y 132 ile 176 arasından başlar; iki, en çok üç satır |
| Nesne ve gövde yazısı | Başlığın altından y 1186'ya kadar |
| Logo | y 1186'nın altı, ortada |

- Instagram profil ızgarası sayfayı 3:4 kırpar, iki yandan 34'er piksel gider.
- Fotoğraf bütün sayfayı kaplar, yazı onun boş yerine gelir. Gövde yazısı **nesnenin** üstüne binmez. Yer yetmiyorsa cümleyi kesmek yerine başlığı küçült.
- Yazı, anlattığı nesnenin hemen yanında ya da altında durur.

## Yazı ve sahne ölçüleri

| Öğe | Kapak | İç slayt |
| --- | --- | --- |
| Başlık | 116 ile 200 punto, y 124'ten başlar | 66 ile 98 punto, y 132 ile 176 arasından başlar |
| Gövde | 38 punto, en çok üç satır | 34 ile 38 punto, en çok dört satır |
| Sahne | Bütün sayfa, nesne y 460 ile 1000 arasında | Bütün sayfa, nesne y 380 ile 950 arasında |
| Gövdenin yeri | Nesnenin altı ya da yanındaki boşluk | Nesnenin altı, son satır y 1186'da biter |

- Fotoğraf her slaytta sayfayı kenardan kenara kaplar. Sayfanın ortasına çerçeveli resim koyma.
- Kart 12 piksel kaymış yüzde 30 koyu gölgeyle zeminden ayrılır. Gölgenin yönünü fotoğraftan al.
- Etiket ve numara dairesi 58 ile 76 piksel, anlattığı nesnenin üst kenarına dokunur.

## Çizim yardımcısı

`edit-design-v2` kodunun başına koy. Yazı tipi, kalınlık ve hizalama unutulmaz.

```js
const PAGE="SAYFA_KIMLIGI";            // read-design sonucundaki sayfa kimliği
const AB="YACgEZulLoA,0", MONO="YAFdJkmvhGI,0", ops=[];
const baslik=(text,top,left,width,font_size,color,o={})=>ops.push(add_text({page_id:PAGE,text,top,left,width,font_size,color,font_ref:AB,font_weight:"normal",line_height:1.05,letter_spacing:-0.03,text_align:"start",...o}));
const yazi=(text,top,left,width,font_size,color,o={})=>ops.push(add_text({page_id:PAGE,text,top,left,width,font_size,color,font_ref:MONO,font_weight:"bold",line_height:1.36,text_align:"start",...o}));
const kutu=(top,left,width,height,color,o={})=>ops.push(add_shape({page_id:PAGE,top,left,width,height,color,...o}));
const kart=(top,left,width,height,color,dx=12,dy=10,o={})=>{kutu(top+dy,left+dx,width,height,"#1A0A08",{opacity:0.3,...o});kutu(top,left,width,height,color,o);};
const foto=(media_id,top=0,left=0,width=1080,height=1350)=>ops.push(add_image({page_id:PAGE,media_id,top,left,width,height}));

// sıra: fotoğraf, yazı, logo
foto("FOTOGRAF_KODU");
baslik("Birinci satır\nikinci satır",150,66,960,120,"YAZI_RENGI");
yazi("Gövdenin ilk satırı\nikinci satırı",1088,72,936,38,"YAZI_RENGI");
foto("LOGO_KODU",1184,320,440,154);
return ops;
```

Kod boş sayfa içindir; sayfa bir kopyaysa eski öğeleri önce sil, yoksa yenileri üstlerine gelir. Büyük harfli yerleri kendi değerlerinle doldur. Kartın gölgesini fotoğraftaki yöne göre `dx` ve `dy` ile ayarla, eğmek için son değere `{rotation: 2}` yaz. Kodun `return ops;` ile bittiğine dikkat et. Satırları elle böl (`\n`), köşe bilgisini y 78'e 32 puntoyla yaz.

## Logo

- Logo görseli 440 x 154 pikselse left 320, top 1184. Başka ölçüdeki logoda görünen işaret sayfanın üçte biri kadar olur.
- Logonun arkası saydam olsun. Beyaz zeminli dosya geldiyse kullanıcıdan saydam PNG iste. Yoksa logoyu boydan boya beyaz şeridin üstüne koy, sahnenin ortasında beyaz kutu bırakma.
- Logo görselin içinde ortalı değilse `kulup.md` dosyasındaki yatay kaydırma değerini left değerine ekle.
- Zemin koyu ya da canlı renkliyse logonun altına boydan boya açık renkli bir şerit koy: y 1206, 144 yüksek. Ortaya konan küçük kutu sonradan eklenmiş gibi görünür.
- Ortak etkinlik gönderilerinde logonun yerini kullanıcıya sor.

## Slaytlar arası bağ

- Bir öğe sağ kenardan taşıp sonraki slaytta devam ederse okur kaydırmak ister.
- **Aynalama:** Aynı arka planı art arda gelen slaytlarda bir düz, bir yatay aynalı kullan (`flip_media`, axis "horizontal"). Kenarlar birleşir. Bunun için ışık tam yukarıdan gelmelidir.
- **Panorama:** LANDSCAPE_3_2 ölçüsünde tek görsel üretip iki slayda böl: 2180 x 1453, top -30, ilkinde left 0, ikincisinde left -1080. Nesneleri görselin %25 ve %75'ine yerleştir, yazı için üstte ve altta boşluk bırak.

## Şema ve ok

- Parçaları tanıtan şemada ok kullanma, işleyişi anlatan şemada numaralı ok kullan.
- Numaralar okuma yönünde dizilir. 1 numaralı ok neyi gösteriyorsa 1. cümle de onu anlatır.

## Sınama

Slaytları önce gri kutular ve gerçek metinle HTML'de kur. Taşan satır ve okla uyuşmayan cümle burada görünür. Sonra bütün slaytları yan yana koyup griye çevir: başrol hâlâ tek bakışta seçiliyorsa yerleşim çalışıyordur.
