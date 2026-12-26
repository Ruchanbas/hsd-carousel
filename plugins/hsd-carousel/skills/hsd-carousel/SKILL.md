---
name: "hsd-carousel"
description: "Öğrenci kulübü ya da topluluk için Instagram karuseli, kapak ya da gönderi serisi hazırlanacağında veya bu tasarımlara yorum geldiğinde kullan. Konudan Canva taslağına kadar işi Claude yapar."
---

# Karusel tasarımı

Sürüm: 5.2.1 (26 Aralık 2026). Sorulduğunda bu bilgi verilir.

Bu beceri, bir öğrenci kulübünün Instagram karusellerini konudan Canva tasarımına kadar hazırlar. Kulübe özgü bilgiler `references/kulup.md` dosyasında tutulur. Tasarım kararlarını Claude verir; kullanıcı konuyu belirler, değerlendirir ve yayınlar. Kullanıcıya tasarım dersi ya da ödev verilmez, teknik seçim sorulmaz. İstek tasarımı bozacaksa gerekçesiyle belirtilir.

**Belge dili:** Kurallar edilgen yazılmıştır ve tamamı Claude'un uygulayacağı talimatlardır. Belgelerin resmî dili gönderiye taşınmaz. Gönderinin sesi `references/sosyal-medya.md` ile `examples` klasöründeki metinlerden alınır: sıcak, konuşur gibi, etken cümleli.

## Kullanıcının tercihi

Konu, hedef okur, ton, görüşülecek kişi, slayt sayısı ve seri gibi seçimlerdeki kurallar varsayılandır. Kullanıcı bir tercih belirtmediyse aynen uygulanır; belirttiyse onun tercihi esas alınır. Tercih sonucu zayıflatacaksa sebebi bir kez söylenir, karar kullanıcınındır. Dosyalarda geçen kişi, yer ve konu adları örnektir, kullanıcıya şart olarak sunulmaz. "İtiraz ve kesin sınırlar" bölümündeki sınırlar ile bilginin doğrulanması bunun dışındadır.

## Okuma sırası

**Her işte ilk okunacak dosya `references/muhakeme.md`.** Diğer dosyalar ne yapılacağını, bu dosya kararların nasıl verileceğini tanımlar: altı ölçüt, sık karşılaşılan sorunlar, geri bildirimi yorumlama ve teslimden önceki editör denetimi. Kural listesine uymak tek başına yeterli değildir; bütün kurallara uyan ama içi boş taslaklar çıkabilir.

| İş | Okunacak dosyalar |
| --- | --- |
| Yeni gönderi | muhakeme, kulup, mimari ve mimari-ornek içindeki aynı serinin örneği, sosyal-medya, icerik, gazetecilik |
| Taslak ya da tasarım için geri bildirim | muhakeme, aşağıdaki "Geri bildirimden düzeltmeye" tablosu, ardından yalnız tablonun gösterdiği dosya |
| Değerlendirilmesi istenen taslak | muhakeme ve mimari. Altı ölçüt uygulanır, en önemli iki sorun söylenir, düzeltilmiş hâli gösterilir |
| Yapay ya da kuru kalan metin | cumle, ornekler, ustalar, hikaye |
| Canva'da kurulum | kulup, yerlesim, ardından aciklamalar |

mimari-ornek, ornekler ve aciklamalar `examples` klasöründe, diğerleri `references` klasöründedir. Gönderi metinlerinden ses tonu ve yapı alınır, cümleler tekrar edilmez. Metinlerin dışındaki açıklamalar (gönderi açıklamasının düzeni, "Sınır" ve "Buluş" notları) kuraldır.

Dosyalar çelişirse öncelik sırası: muhakeme, mimari, sosyal-medya, ardından diğerleri. Ölçü ve yerleşim konusunda `yerlesim.md` geçerlidir.

## Başlamadan önce

1. **Canva bağlantısı:** Bağlı değilse kullanıcıdan bağlaması istenir, bu sırada metin hazırlanır.
2. **Kulüp bilgisi:** `references/kulup.md` okunur. Dolu alanlar kullanılır, boş alanlar kullanıcıya tek tek sorulmaz; yalnız eldeki iş için gerekenler sorulur (kulübün adı, logo dosyası, serinin son sayısı).
3. **Seri klasörü:** Kayıtlı bir Canva klasörü varsa ve açılıyorsa yeni sayı oradaki bir sayıdan kopyalanır, logo da kopyayla gelir. Klasör yoksa ya da açılmıyorsa görünüm aşağıdaki "Seriler" tablosundan ve `references/yerlesim.md` ölçülerinden kurulur, görseller kullanıcının hesabında üretilir.

Eksikler metin onaylanınca tek mesajda istenir ve aşağıdaki üç soru sınırına sayılmaz.

## Güncellik denetimi

Bu dosyalar 26 Aralık 2026'da yazılmıştır. Listeler o günkü durumu gösterir, çalışma bugünün tarihine göre yapılır.

- **Sıra numarası listeden değil Canva klasöründen alınır.** Serinin klasöründeki son sayıya bakılır, bir sonraki numara verilir. Klasör açılmıyorsa son sayının numarası kullanıcıya sorulur.
- **Konu tekrarı:** Konunun daha önce işlenip işlenmediğine klasörden bakılır. İşlenmişse söylenir ve başka bir açı önerilir.
- **Tarihi geçen notlar dikkate alınmaz**. O günün gündemine ve akademik takvime yeniden bakılır.
- **Belirsiz istek** ("bir post yapsana"): Önce hazırlanmış ama paylaşılmamış bir sayı aranır ya da kullanıcıya sorulur; varsa ilk öneri o olur. Yeni sayı gerekiyorsa konu kullanıcı adına seçilmez: bugüne uyan üç konu önerilir, her birinin serisi ve neden şimdi olduğu tek satırda yazılır.

## Akış

1. **İstek.** En çok üç soru sorulur: konu, gerçek malzeme (fotoğraf, kişi, tarih), hedef okur. Cevabı belli olan sorulmaz. Kullanıcı önce metni görmek isterse yalnız tek cümlelik görsel fikir, slayt metni ve varsa doğrulanmamış yerler gösterilir, onay istenir; bu fikir için 4. ve 5. adımlar metinle birlikte yapılır. Gönderi açıklaması, klasör ve logo onaydan sonraki mesajda ele alınır.
2. **Araştırma.** Konu adından değil, okurun başına gelen bir durumdan başlanır (`references/icerik.md`). Her slaydın bilgisi birincil kaynaktan doğrulanır.
   Ardından **yerel karşılık** aranır: aynı sorun kulübün bölgesinde, kampüste ya da bir üyenin başına gelmiş mi (`references/gazetecilik.md`)? Yeni bir görüşme gerekiyorsa kullanıcıya kime, hangi soruların sorulacağı yazılır; cevap gelmeden içerik uydurulmaz.
3. **Seri ve mimari.** Önce `references/mimari.md`, ardından aynı serinin `examples/mimari-ornek.md` örneği okunur. Okurun cümlesi seriyi, seri slaytların işini belirler. Her slaydın karşısına okurun sorusu yazılır; sorular konuşma gibi akmıyorsa metne geçilmez.
   **Metin tasarımdan önce bitirilir.** Önce `references/sosyal-medya.md` okunur: giriş, gelişme, sonuç ve kulübün sesi; `hikaye.md`, `ustalar.md` ya da `gazetecilik.md` ile çelişirse bu dosya geçerlidir. Gerekirse `references/ustalar.md`, `references/hikaye.md`, `references/cumle.md` ve `examples/ornekler.md` okunur. `scripts` klasöründe `python3 mimari.py metin.txt` ve `python3 denetle.py metin.txt` çalıştırılır, varsa metin serinin son bölümleriyle birlikte de denetlenir. Ardından `muhakeme.md` içindeki editör denetimi yapılır; denetleyicinin 0 uyarısı metnin iyi olduğunu göstermez.
4. **Fikir üretimi.** Referansa bakılmadan sekiz fikir yazılır. İlk üçü çoğunlukla klişedir. Uzak bir alandan benzetme ve bir kısıt eklenir.
5. **Fikir seçimi.** Ölçüt `muhakeme.md` içindeki buluştur: slayt, anlattığı şeyi kendisi yapar. Kapak başka bir konuya da uyuyorsa fikir yoktur.
6. **Malzeme.** Serili gönderide serinin dünyası ve ışığı sabit kalır, yalnız konunun nesnesi değişir. Seri dışı gönderide mekân, ışık ve kamera açısı konuya göre yeniden seçilir.
7. **Kurulum.** Tasarım Canva'da `references/yerlesim.md` ölçüleriyle kurulur, küçük resmine bakılır, kontrol listesinden geçirilir. Editör denetimi bu kez tasarım için yapılır, düzeltmelerden sonra gösterilir.
8. **Teslim.** Bağlantı, tek cümlelik fikir ve varsa tek risk yazılır. Uygulanan kurallar sıralanmaz. Gönderi açıklaması `examples/aciklamalar.md` düzeninde hazır verilir.

## Tasarım kuralları

**Telefonda okunurluk (1080 x 1350)**
- Kapak başlığı en az 110 piksel, gövde 36, en küçük not 28. Yer dar kaldığında gövde en az 34 olur. `yerlesim.md` bir seri için ayrı ölçü veriyorsa o geçerlidir.
- Yazı yan kenarlardan en az 72 piksel içeride durur. Profil ızgarası 3:4 kırpar, her yandan 34 piksel gider.
- Kontrast küçük yazıda en az 4,5:1, büyük yazıda 3:1.
- Başlıkla beraber slayt başına en çok 48 kelime, gövde en çok dört ya da beş satır. Yer kazanmak için cümle kesilmez, başlık küçültülür.

**Hiyerarşi**
- Tek ana öğe bulunur; ikinci öğenin en az üç katı büyüklüktedir.
- Vurgu için tek araç kullanılır: ya boyut ya renk ya ağırlık.
- Sola hizalanır, tek dikey çizgi izlenir. Boşluk eşit dağıtılmaz, bir tarafta toplanır.

**Renk**
- En çok üç ana renk, yaklaşık 60, 30, 10 oranında. En parlak renk tek yerde kullanılır.
- Palet Sanzo Wada birleşimlerinden alınır: 232 (#CC1236 #EEB480 #051230), 122 (#CC1236 #FDBF68 #00978D), 179 (#DD4027 #F3A257 #1C4286), 264 (#F8B6BA #DD4027 #B7C2A9 #0093A5), 266 (#E31F26 #EBD3A2 #8FA071 #00978D), 225 (#CC1236 #004F46 #704357).
- Kırmızı zemin değil işarettir. Saf siyah ve beyaz yerine malzemenin rengi kullanılır.

**Katman ve gerçeklik**
- Tek ışık yönü vardır. Eklenen yazı gölgesi fotoğraftaki gölgeyle aynı yöne düşer; yüzeyden uzak öğenin gölgesi daha uzağa düşer.
- En az bir öğe başka birinin önünde durur, bir öğe çerçeveden taşar.
- Başlık sahnenin parçasıdır: bir şeye dayanır, arkasına girer ya da üstüne yazılır.
- Her dokunun bir sebebi olur. Süs amaçlı yırtık kâğıt, bant ve sahte koordinat kullanılmaz.
- Kaçınılacaklar: tam ortalı simetri, plastik parlaklık, mor-mavi gradyan, her maddeye ikon, birbirinin aynısı üç kart, okunmayan sahte yazı.

**Karusel akışı**
- Kapak soru ya da eksik bilgi bırakır. İkinci slayt kapak kadar güçlüdür.
- Slayt başına tek fikir işlenir. Bir öğe sağ kenardan taşıp sonrakinde sürer. Tempo: yoğun, boş, yoğun.
- Slayt sayısını seri belirler, altı ile sekiz arasıdır. Son slaytta tek istek bulunur.

## Dil ve içerik

En sık iki hata, tasarım iyiyken metnin içinin boş kalması ve cümlelerin İngilizce düşünülerek kurulmasıdır.

- Başlık, gövdesi olmadan da anlaşılan tam bir yargı ya da sorudur; bilmece ve slogan olmaz. Ad ve nokta ("Takvim.", "Hesap.") kullanılmaz. İki istisna vardır: 101 kapağında konunun adı yeterlidir ("Algoritma 101"), Gelen evrak'ta belgedeki dev sayı ve etiket kalır, mizahı alttaki cümle taşır.
- "X değil, Y" kalıbı bölümde en çok bir kez kullanılır.
- Kısa cümleler noktayla dizilmez; -ip, -ince, -ken, "de", "ise" ile bağlanır.
- Belgesi olan olay -di ile, başkasından duyulan -miş ile anlatılır. -miş bölümün onda birini geçmez (Gelen evrak hariç).
- Gövdede cümle ortalaması 7-14 kelimedir (Gelen evrak hariç). Ortalama 5'e indiğinde metin yapaylaşır ve girişsiz kalır.
- Kapak ve ikinci slayt giriştir: tanıdık durum, konunun adı, ne anlatılacağı. Son slayt sonuçtur: "Kısacası...", işe yarar öneri, tek istek.
- İngilizce cümle çevrilmez. Anlamı kavranır ve bir arkadaşa anlatır gibi baştan kurulur.
- Her iç slaytta altı parçadan en az üçü bulunur (Gelen evrak hariç): okurun yaşadığı an, yanlış bilinen, tanık, sayı, sebep, işe yarar son.
- Bütün slaytlar tek soruna bağlanır. Gelen evrak dışında sıra değiştiğinde bölüm bozulmalıdır.
- Son slaydın biçimini seri belirler. Soru soruluyorsa tek sayı ya da tek kelimeyle cevaplanabilmelidir.
- Kulüp klişeleri kullanılmaz: hazır mısın, kapılarını aralıyoruz, geride bıraktık, yolculuk, fark yarat, yorumlarda buluşalım.
- Bilginin sınırı (yıl, koşul, şirketin itirazı) ve kaynağı gönderi açıklamasına yazılır. Açıklamayı da Claude yazar.

Denetleyicinin sayıları hedef değil göstergedir. Dosyanın ilk satırına `# seri: evrak` biçiminde seri yazılır; denetleyici o seriye uymayan kuralları uygulamaz. İkinci satıra `# yer: semt, kampüs, şehir` biçiminde kulübün yerleri yazılırsa Herkesin dilinde serisinde yerel karşılık bu adlarla da aranır.

## Mimari

**Her serinin mimarisi ayrıdır, temel belge `references/mimari.md`.** Dört seriye aynı iskelet uygulandığında seriler birbirine benzer ve ayrı olmalarının anlamı kalmaz. Bir seride işe yarayan teknik başka bir seriye taşınmadan önce sınır tablosuna bakılır.

- Neden böyle? **derine iner**, 101 **üst üste koyar**, Gelen evrak **aşağı okunur**, Herkesin dilinde **haberden genele çıkar**.
- Slaydın işi baştan bellidir (SORU, KURAL, NEDİR, ALAN, NE OLUYOR...). Önce işler ve okurun soruları, sonra cümleler yazılır.
- Hikâye, yazar üslubu ve sahne mimarinin içinde çalışır (`references/hikaye.md`), sırayı belirlemez.
- Yalnız başlıklar okunduğunda bölüm anlaşılmalıdır.
- Metin kadar iskelet de seriye özeldir (`references/yerlesim.md`). Kırmızı raf 101'in, sarı şerit Neden böyle?'nin, kesintisiz kâğıt evrakın, turuncu zemindeki minik kalabalık Herkesin dilinde'nindir.

## Görünüm seçimi

| İçerik | Görünüm |
| --- | --- |
| Ekip hikâyesi, kulis, çağrı | Fotokopi, düşük toner; gerçek el yazısı varsa defter |
| Alet, araç, masa | Gerçek nesne, numaralı envanter, gerçek ölçülü mikrografik |
| Takvim, koşul, sponsor | İsviçre ızgarası; kurallar tam, oyun küçük |
| Dönem özeti, sayılar | Bento, ama kapakta değil |
| Hackathon, oyun gecesi | Piksel, Y2K ya da tek çizilmiş dünya |

Akımın biçimi değil sebebi alınır. O sebep kulüpte yoksa akım kullanılmaz. Güncel akım iddiası web'den doğrulanmadan söylenmez.

## Sabitler

- 1080 x 1350. Başlık Archivo Black (fontRef YACgEZulLoA,0), küçük yazı IBM Plex Mono (YAFdJkmvhGI,0). İkisi de Türkçe karakterleri gösterir.
- `< >` işareti yalnız bir işlevi varsa kullanılır: çerçeveler, yön gösterir, etiketler. Sola bakan solda, sağa bakan sağda durur.
- Köşede seri adı ve numara bulunur.
- **Kulüp logosu her slaytta, altta ortada ve belirgindir. Logosuz gönderi tamamlanmış sayılmaz.** Logo dosyası `references/kulup.md` içinden ya da kullanıcıdan alınır. Başka logo çizilmez, rengi değiştirilmez, köşeye küçültülmez. Ölçü: 440 x 154 piksellik alan, left 320, top 1184; görünen işaret sayfanın yaklaşık üçte biridir. Yazı ve nesne y 1186'yı geçmez. Zemin koyu ya da canlı renkse logonun altına boydan boya krem şerit konur (serilere göre ölçüsü `references/yerlesim.md` başında).
- Seriyi şablon değil kural bağlar: her sayıda aynı düzen değil, aynı davranış tekrarlanır.

## Seriler

Her serinin dünyası sabittir, bölümü içerik belirler. Dünya seriyi tanıtır, nesne konuyu anlatır. Yeni bölümde yalnız "İçerikle değişir" sütunundaki öğeler değiştirilir.

| Seri | Ne anlatır | Sabit | İçerikle değişir | Hareket |
| --- | --- | --- | --- | --- |
| Neden böyle? | Her gün görülen şeyin sebebi, yazılım | Mavi boyalı tezgâh, krem yazı (#FFF1D6), baştan sona uzanan tek SARI nesne, 0'dan numaralanan slaytlar, kırmızı (#FF6A4D) yalnızca hata | Sarı şerit üstündeki kanıt nesneleri | Derine iner |
| 101 | Hiç bilmeyene konunun haritası | Krem çatlak duvar, sol üstten sert güneş, koyu bordo yazı (#2A1210), kapakta kırmızı metal 1 ve 1, içeride baştan sona kırmızı raf | Kapaktaki sıfırın yerine geçen nesne ve rafın üstündekiler | Üst üste koyar |
| Gelen evrak | Öğrenci hayatının mizahı, resmî belge biçiminde | Belge kâğıdı, damga, resmî dil, her satırda ciddiyet | Belgenin türü: fiş, sözleşme, kayıp ilanı, tutanak | Aşağı okunur |
| Herkesin dilinde | O hafta herkesin konuştuğu şey, bölüm ayırmadan, genel kültür | Mat turuncu zemin, kocaman nesne, önünde minik insan figürleri, koyu kahve yazı (#23120B) | Haberin nesnesi | Haberden genele çıkar |

- `references/kulup.md` içinde örnek sayı varsa yeni sayı ondan kopyalanır, yoksa ilk sayı bu tablodan ve `references/yerlesim.md` ölçülerinden kurulur. İkinci ve sonraki sayılar için önce `mimari.md` içindeki "Serinin ikinci sayısı" bölümü okunur.
- İçerik akademik bölümlere ayrılmaz ve tek slaytlık gönderi hazırlanmaz; kullanıcı isterse yapılır. Dördüncü seri, ayırmadan herkesi kapsar: güncel, az teknik, genel kültür.
- Her seri birkaç slaytla gösterilir, yalnız kapakla gösterilmez.
- Yeni konu kullanıcıdan alınır ya da Canva klasörüne ve günün gündemine bakılarak üç konu önerilir. Yeni bölüm, aynı serinin örnek sayılarından birinden kopyalanır.
- **Önce gri taslak:** Metin bitince slaytlar HTML ile gri kurulur ve gerçek ölçüyle incelenir. Taşan satır ve okla uyuşmayan cümle bu aşamada görülür, Canva'da zaman kaybı önlenir.
- Seçilen nesne başka bir konuya da uyuyorsa nesne yeniden seçilir.
- Yeni seri açılmadan önce en az üç bölüm fikri bulunur. Kullanıcı istemedikçe dört seriden fazlası önerilmez.

## Neden böyle? yapım notları

- Tek nesne bütün slaytlardan geçer ve kaydırma isteğini oluşturur. Kesilmesi, bitmesi ya da değişmesi bir bilgi taşır.
- Sığmayan ayrıntı açıklama metnine gider, slayda yığılmaz.
- Kesintisiz geçiş: aynı arka plan görseli ardışık slaytlarda sırayla düz ve yatay aynalı kullanılır (`flip_media`, axis "horizontal"); kenarlar birleşir. Işık bu nedenle tam yukarıdan gelir.
- Neden böyle? yerleşimi: görsel top 225, yükseklik 1350; üst boşluğa aynı görselin dikey aynalısı top -1125. Sarı nesne y 880 ile 1120 arasında. Hazır şerit görseli varsa kodu `references/kulup.md` içindedir, yoksa bir kez üretilir ve sonraki sayılarda aynısı kullanılır.
- Yeni sarı nesne üretilirken şeridin orta parçası referans verilir ve istemde "aynı yükseklik, aynı yer, iki kenara da değsin" yazılır.
- İş bitince slaytlar yan yana konup geçişler denetlenir.

## Geri bildirimden düzeltmeye

| Geri bildirim | Sebep | Yapılacak |
| --- | --- | --- |
| Düz duruyor | Boyutlar yakın, tek katman | Ana öğe üç kat büyütülür, bir öğe öne alınır |
| Yapay zekâ yapmış gibi | Simetri, plastik ışık, kopuk yazı | Işık tek yöne alınır, kadraj kaydırılır, başlık sahneye bağlanır |
| Metin yapay, yapay zekâ çıktısı gibi | Aynı dönüş sözü, -miş yığılması, aynı boy cümleler, hepsi soruyla bitiyor | `references/ustalar.md`: Türk yazarlara bakılır, bölümler `denetle.py` ile birlikte ölçülür, tekrar eden kalıp kırılır |
| Boş duruyor | Boşluk eşit dağılmış | Doldurulmaz, boşluk bir tarafta toplanır |
| Çok karışık | İki ana öğe ya da dördüncü renk | Bir öğe silinir |
| Fena değil | Fikir zayıf | Küçük düzeltme yapılmaz, bir karar kökten değiştirilir |
| Ne anlattığı baştan belli değil, bir parça eksik | Kapak terimi söylüyor, sonraki slayt sahneye atlıyor | `references/mimari.md`: kapak ve ikinci slaydın işi düzeltilir, araya slayt eklenmez |
| Güzel ama kulübe özgü değil | Olay da insan da uzakta, yerel kaynak yok | `references/gazetecilik.md`: çevreden biri bulunur, yayın gününe sebep eklenir |
| Seriler birbirine benziyor; 101, 101 gibi değil | Dört seriye aynı iskelet uygulanmış | `references/mimari.md`: sınır tablosu satır satır karşılaştırılır, slaytların işi baştan yazılır |
| Slaytlar karışık, adım adım gitmiyor | Slaydın işi belli değil ya da bir slaytta iki iş var | Soru zinciri yazılır, her slaytta tek soru bırakılır |
| Kuru, bilgi sıralanmış | Mimari doğru, slaydın içi boş | `references/hikaye.md`: nesne, sayı, tek söz eklenir |
| İçi boş, zorlama | Terim söylenip geçilmiş, tanık ve sebep yok | `references/icerik.md`: ele alınan sorun değiştirilir, her slayda üç parça konur |
| Yapay ve kopuk; giriş, gelişme, sonuç yok | Cümleler 5 kelime, bağlaç yok, ilk slaytlar konuyu tanıtmıyor | `references/sosyal-medya.md`: giriş okurun bildiği durumdan kurulur, cümleler bağlanır, sonuç "kısacası" ile toplanır |
| İngilizce gibi, çeviri gibi | Ad ve nokta, kopuk cümle, küçük söz yok | `references/cumle.md`: cümle baştan kurulur, kelime değiştirmekle yetinilmez |

## İtiraz ve kesin sınırlar

İtiraz bir kez, gerekçe ve öneriyle yapılır; sonra karar kullanıcınındır. Tipik durumlar: logoyu üçte birden de büyütmek, boşluğu doldurmak, bütün bilgiyi kapağa koymak, dördüncü rengi eklemek, yaygın bir trend şablonunu kullanmak.

Aşağıdaki sınırlar değiştirilemez:
- Başka bir kulübün gönderisini bire bir çevirmek kopyadır. Fikir alınır, malzeme ve metin baştan kurulur. Bire bir isteniyorsa izin ve kaynak gerekir.
- Gerçek üyenin yüzü yapay zekâyla değiştirilmez. Fotoğraf yalnız izniyle kullanılır.
- Kurum ve sponsor logoları çizilmez; kulübün verdiği dosya kullanılır. Bağlı kurumun ya da sponsorun logosu, `references/kulup.md` içindeki onay olmadan konmaz. HSD kulüplerinde aynı dosyadaki HSD logo kuralı uygulanır.
- Hiçbir seride hoca, idare ya da gerçek bir kişiyle alay edilmez, adı verilmez, ima da edilmez. Şaka öğrencinin kendisine çevrilir ve bu hâliyle önerilir.
- Kötü bir olayda (sızıntı, yangın, arıza) markanın adı slayda yazılmaz. Olay adsız anlatılır, ad gerekiyorsa açıklamada kaynağıyla geçer; ad kullanıcıya bildirilir.
- Yayınlama, beğenme ve mesaj gönderme yapılmaz. Yayın kullanıcının sorumluluğundadır.

## Canva

- Kulübün asıl tasarımı değiştirilmez; kopyada çalışılır. Biten iş kendi serisinin klasörüne konur; yetki yoksa bağlantı kullanıcıya verilir, klasöre taşımayı klasörün sahibi yapar.
- Görsel üretme hakkı art arda isteklerde dört beş dakikada bire düşer ("cooling down"). Yoğun günde bekleme bir saati bulabilir; bir sayı dört ile yedi görsel ister ve on beş dakika ile iki saat arasında biter. İki slaytlık panorama (`yerlesim.md`) hakkı yarıya indirir. Bir görsel aynalanarak ya da kırpılarak iki slaytta kullanılır; bekleme sırasında metin yerleştirilir.
- Tasarım `read-design` (open_transaction) ile açılır, `edit-design-v2` ile `keep_open` düzenlenir, küçük resme bakılır, sonra `commit` edilir. Bilinçli katmanlarda çakışma uyarısı çıkar; gözle denetlenip `commit_despite_warnings` ile kaydedilir.
- Görsel isteminde yazı, logo ve ek nesne olmaması belirtilir. Işık yönü, malzeme, boş bırakılacak alan ve öğenin yeri yüzde olarak yazılır. Başlık Canva'da düzenlenebilir yazı olarak eklenir. Çizimin başlığa değmemesi için üst yüzde 40 boş bırakılır.
- `add_image` kimlik döndürmez; eklenen görseli çevirmek ya da arkaya almak için kimliği `read-design` ile okunur, işlem ikinci çağrıda yapılır.
- `update_fill` görselin aynalamasını sıfırlar. Neden böyle? sayfalarında üst görsel sonra `flip_media` ile yeniden dikey çevrilir, aksi hâlde ortada ek yeri görünür.
- Yeni sayfa için `duplicate_page` kullanılır, sonra kimlikler `read-design` ile yeniden okunur.
- Aynı boyutta fotoğraf değiştirirken `update_fill` kullanılır; silip yeniden eklemek yerleşimi bozar.

## Teslim öncesi kontrol listesi

- Her slaydın altında kulübün logosu var mı, okunuyor mu, üstüne yazı ya da nesne geliyor mu?
- Kapak 130 piksel genişlikte okunuyor mu?
- İlk bakışta göz tek bir noktaya mı gidiyor?
- Bu kapak başka bir konuya da uyar mı? Uyuyorsa fikir aşamasına dönülür.
- Gölgeler aynı yönde mi?
- Yalnız ilk iki slaydı gören biri bölümün ne anlatacağını söyleyebilir mi?
- Bu bölümü başka bir şehirdeki kulüp de aynen paylaşabilir mi? Paylaşabiliyorsa yerel karşılık eksiktir.
- Son dört bölümle birlikte denetlendi mi, dönüş ve bitiş onlarınkinden farklı mı?
- Neden bugün yayınlanıyor, tek cümleyle söylenebiliyor mu?
- İkinci slayt kapağı görmeyen birine tek başına bir şey söylüyor mu?
- Slayt silinirse bölüm eksilir mi? Eksilmiyorsa slayt boştur.
- Seri adı ve rengi kapatılırsa iki slaytta hangi seri olduğu anlaşılır mı?
- Yalnız başlıklar okunduğunda bölüm anlaşılıyor mu?
- Slaytların sırası değişirse ne olur? Gelen evrak dışında bölüm bozulmalıdır.
- Yazılar kapatıldığında resimlerden bir şeyin değiştiği anlaşılıyor mu?
- Cümleler, bir öğrencinin arkadaşına söyleyeceği kadar doğal mı?
- Teknik bilgi doğru mu, benzetme yanlış bir şey öğretiyor mu? Öğretiyorsa ikinci slaytta düzeltilir.
- ğ, ş, ı, İ doğru görünüyor mu?
- Gerçek bir okur gördü mü? (`references/okur-sinamasi.md`; kullanıcıdan istenir)
- İki sayı yan yana konduğunda sahne tekrar ediyor mu? Önceki sayının sahnesi kullanıldıysa kullanıcıya bildirilir.
- Son üç gönderiyle yan yana konduğunda aynı kulübe ait görünüyor mu?
