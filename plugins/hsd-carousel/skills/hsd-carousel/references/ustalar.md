# Türk yazar ve tasarımcılardan ilkeler

İçerik Türkçe olduğu için üslup örnekleri de önce Türk yazarlardan alınır; amaç metnin yapay zekâ çıktısı gibi durmamasıdır. Yabancı tekniğe yalnız Türkçe karşılığı yoksa başvurulur.

## Yapaylık tekrarda ortaya çıkar

Cümleler tek tek düzgün olsa da aynı kalıp her bölümde tekrarlanınca metin yapaylaşır. Türk yazarların metinlerinde ölçülen değerler karşılaştırma için kullanılır:

| Ölçü | Ömer Seyfettin | Sabahattin Ali | Denemeler |
| --- | --- | --- | --- |
| 1000 kelimede "meğer" | 0,1 | 0 | 0 |
| -miş ile biten cümle | %1 | %1 | %3 |
| Cümle boyunun sapması | 4,9 | 7,8 | 9,0 |

Belirleyici olan ortalama değil sapmadır. Ömer Seyfettin'de ortalama 6 kelimedir ama üç kelimelik cümlenin ardından yirmi kelimelik cümle gelir. Bütün cümleler beş altı kelime olduğunda okur bunu tekdüze bir ritim olarak algılar.

**Yedi belirti**

1. Dönüş her bölümde aynı sözle gelir ("meğer").
2. Bilinen olay -miş ile anlatılır. -miş duyulanın ve sonradan anlaşılanın kipidir; belgesi olan olay **-di** ister.
3. Bütün cümleler aynı boydadır.
4. Her başlık noktalı bir yargıdır. Arada soru, birinin sözü ve sayı içeren başlık da bulunmalıdır.
5. Her bölüm soruyla biter. Bölümler şaka, söz ve görüntüyle de kapatılır.
6. Dört seri tek iskeletle yazılır. Her birinin mimarisi ayrıdır, `mimari.md`.
7. Olayların hepsi uzakta geçer, okurun bildiği tek yer adı yoktur.

Sınama: `python3 denetle.py bolum1.txt bolum2.txt ...` bölümleri birlikte de denetler.

## Dönüşü kurmanın Türkçe yolları

Her bölümde farklı biri seçilir.

- **"çıktı":** Kalem kendi çantasından çıktı.
- **Düz olay, sözsüz:** Kalemi isteyen de kalemsiz kaldı.
- **halbuki, oysa:** Her dört yılda bir geliyor sanırdık, halbuki 2100'de yok.
- **Paylaşma bildiren "ya":** Tarifte adımlar sırayla yazılır ya, bilgisayar da...
- **Atasözünü ters çevirmek:** Damlaya damlaya göl olur derler ya, saatler de gün olmuş.
- **Birinin ağzından:** “Bir saniye alabilir miyim” diyen oydu.
- **meğer:** art arda gelen bölümlerde tekrar edilmez.

## Yöntemler ve kullanımı

**Cahit Arf, "Makine Düşünebilir mi ve Nasıl Düşünebilir?"** Erzurum'da halka verilen konferans, 1959'da basıldı. Zor soruyu herkesin evindeki eşyayla açar: çalar saat, sonra otomatik telefon, sonra tavuk ile tavşan bilmecesi. Tanımla başlamaz, tanıma eşyadan varır. 101 serisi için temel örnektir. *Kural:* Terim açıklanmadan önce okurun evinden bir eşya bulunur ve o eşya cümlede iş yapar.

**Ömer Seyfettin.** Kısa cümle, bol konuşma, geçmiş zaman -di. Uzun cümleyi seyrek ama yerinde kullanır. *Kural:* Bölümde en az bir slaydın gövdesi tek uzun cümledir (on dört kelime ve üstü), peşinden kısa cümle gelir.

**Sabahattin Ali.** Duyguyu söylemez, eşyayı sayar: çekmecede kirli bir havlu, gazeteye sarılı sabun, sefertası. *Kural:* "Çok yoruldu" yazılmaz, masadaki eşyalar sayılır.

**Sait Faik, Mahkeme Kapısı.** Çarpıcı kısa bir girişle açar, okur anlamını sonra çözer; tanıkları konuşturur, kendi sözünü sona saklar. *Kural:* Yorum sona bırakılır, ortada yalnız olay ve söz bulunur.

**Yaşar Kemal, röportajlar.** Yazacağı insanın yanında aylarca kalır, sokağın sözünü olduğu gibi alır. *Kural:* Görüşmeden gelen söz düzeltilip kitap diline çevrilmez. Söz yoksa uydurulmaz.

**Haldun Taner.** Yalın ve açık yazmayı okura karşı nezaket sayar, eleştiriyi eşyanın, hayvanın, mekânın ağzından yapar. *Kural:* Gelen evrak'ta kusur insana değil dosyaya, cihaza, sisteme söyletilir.

**Ahmet Rasim.** Şehri sohbet eder gibi anlatır, küçük şeyi yakından görür. *Kural:* Gündelik söz korunur: millet, elin kalemi, helal olsun. Bölümde bir iki tane yeterlidir, fazlası yapaydır.

**Mengü Ertel, tiyatro afişleri.** 103 afişi incelenmiştir: en çok siyah, sarı, beyaz ve kırmızı, her afişe ayrı çizilmiş harf. Baskının rastgele izini saklamaz, dokuya çevirir. *Kural:* Serinin rengi ve ışığı sabit, nesne her bölümde yenidir. Duvarın çatlağı, boyanın döküğü temizlenmez.

**İhap Hulusi Görey.** Kısa söz, yumuşak gölge, modelleri çoğunlukla yakın çevresinden. *Kural:* Kapakta tek ana öğe bulunur. Üslubu taklit edilmez, afişlerinin hakkı sürmektedir.

**Nasreddin Hoca** için `hikaye.md`.

## Yerel bağ kurma

Uzak olay bir noktada okurun çevresine bağlanır. Beş yol vardır; hep aynısı kullanılmaz, slayttaki yeri de değişir:

| Yol | Örnek | Slayt |
| --- | --- | --- |
| Aynı yıl burada ne oluyordu | Olayın yaşandığı yıl kulübün şehrinde olan bir gelişme | açıklamada |
| Türkiye'den daha eski bir örnek | Osmanlı, 1875'te Metre Sözleşmesi'ni imzaladı | 6 |
| Okurun bildiği mesafe | Kulübün şehrinden okurun bildiği bir şehre olan yol | 7 |
| Usta ya da bilim insanı | Bölgeden bir usta ya da Türkiye'den bir bilim insanı | son, sondan önceki |
| Hava, sokak, otobüs | Her gün beklenen otobüs | 2 |

- Yer adı süs olarak kullanılmaz. Çıkarıldığında cümle aynı kalıyorsa fazlalıktır.
- Hesabı kulüp yaptıysa açıklamada belirtilir (iki şehir arası kuş uçuşu gibi).
- Övünme tonu kullanılmaz. "Dünyada ilk Türkler buldu" cümlesi hem yanlış hem yapaydır.

## Sınırlar

- Yazarın metni **kopyalanmaz.** Cümlesi alınmaz, işleyişi alınır. Yaşar Kemal, Sait Faik, Haldun Taner ve Cahit Arf'ın eserlerinde telif sürmektedir.
- Eski kelimeler üslup kazandırmaz. Ömer Seyfettin'in ritmi alınır, "mamafih" gibi kelimeleri alınmaz.
- Deyimler üst üste kullanılmaz, bölümde en çok iki tanedir.
- Sayılar göstergedir. Sapmayı büyütmek için cümle uzatılmaz, metin sesli okunur.

## Kaynaklar

Ölçüm: Ömer Seyfettin hikâyeleri (Vikikaynak), Kürk Mantolu Madonna, BOUN ağaç bankasının deneme ve popüler metinleri. Okunan kaynaklar: Cahit Arf'ın konferans metni (Atatürk Üniversitesi Halk Konferansları 1, 1959); Özer 2022, Mahkeme Kapısı ve Mahkeme Röportajları çözümlemesi (DergiPark); Yavalar ve Çakır, Yaşar Kemal'in Allah'ın Askerleri üstüne (DergiPark); Mengü Ertel'in 103 afişi (DergiPark); Dikmen, İhap Hulusi Görey (DergiPark). Haldun Taner ve Ahmet Rasim için ikincil kaynaklardan yararlanılmıştır.
