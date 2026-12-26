# Sahne kurmak

Her gönderi gerçek bir fotoğraf gibi duran tek bir sahnede geçer. Yazı o sahnenin içine yerleşir. Düz renk zemine kutu, ok ve ikon dizmek tasarım sayılmaz; metin ne kadar iyi olursa olsun böyle bir gönderiyi teslim etme.

## 1. Dünyayı seç

Görsel üretmeden önce şu beş satırı yaz. Bütün slaytlar bu beş satıra uyar.

| Satır | Soru | Örnek |
| --- | --- | --- |
| **Nesne** | Konunun yaptığı işi gözle görülür biçimde yapan gündelik eşya hangisi? | Yedekleme: aynı anahtarın iki kopyası |
| **Yer** | Bu eşya gerçek hayatta nerede durur? | Eski bir apartman girişindeki anahtar panosu |
| **Malzeme** | Zemin neyden yapılmış, neresi eskimiş? | Boyası yer yer kalkmış koyu yeşil ahşap |
| **Işık** | Saat kaç, güneş nereden geliyor? | Akşamüstü, sağdan alçak güneş, uzun sert gölge |
| **Değişen** | Slayttan slayda ne değişiyor? | Panodaki anahtarlar birer birer eksiliyor |

- Nesneyi `muhakeme.md` içindeki "Buluş" bölümüyle seç. Konu değişince de uyan nesne yanlış nesnedir: fikir için ampul, hız için roket kullanma.
- Yer konudan çıkar. "Ahşap masa üstünde dizüstü bilgisayar" her konuya uyduğu için hiçbirine uymaz.
- Malzeme elle tutulur olsun: çatlak sıva, boyalı ahşap, çizilmiş metal, buruşuk kâğıt, keçe, fayans. Kusursuz ve parlak yüzey yapay durur.
- Zemin rengi malzemenin kendi rengidir. SKILL.md içindeki paletlerden birini al, zemini en geniş renge, nesneyi vurgu rengine yaklaştır.
- Kulübün `kulup.md` içinde kayıtlı bir serisi ya da örnek tasarımı varsa dünya oradan gelir. Örnek tasarım açılıyorsa onu kopyala.
- Kulübün önceki gönderisi elindeyse yanına koy. Aynı serinin sayıları aynı dünyayı paylaşır. Seri dışı gönderide aynı dünyayı ikinci kez kullanma, ama yazı tipi, logo yeri ve köşe bilgileri aynı kalsın.

### İçeriğe göre görünüm

| İçerik | Görünüm |
| --- | --- |
| Ekip hikâyesi, kulis, çağrı | Fotokopi, düşük toner; gerçek el yazısı varsa defter |
| Alet, araç, masa | Gerçek nesne, numaralı envanter |
| Takvim, koşul, sponsor | İsviçre ızgarası, basılı kâğıt ya da pano üstünde |
| Dönem özeti, sayılar | Bölmeli düzen, ama kapakta değil |
| Hackathon, oyun gecesi | Piksel ya da Y2K, eski bir ekranın içinde |

Bu görünümler de gerçek bir malzemenin ve ışığın içinde durur. Akımın biçimini değil sebebini al, o sebep kulüpte yoksa akımı kullanma. Güncel akım iddiasını web'den doğrulamadan söyleme.

## 2. Slaytları sahneye dağıt

Her slaydın karşısına sahnede ne göründüğünü yaz. Aynı kareyi yedi kez kullanmak da yedi ayrı dünya kurmak da olmaz.

| Slayt | Sahne |
| --- | --- |
| Kapak | En güçlü kare. Nesne büyük, başlık ona dayanır ya da arkasına girer |
| 2. slayt | Aynı yer, daha yakın ya da başka açı. Nesne tanıtılır |
| Ortadakiler | Aynı yer ve ışık, nesnenin değişen hâli. Şema gerekiyorsa nesnelerin üstüne kurulur: etiket, numara ve ok gerçek eşyayı gösterir |
| Son slayt | Değişimin bittiği hâl. Kapağa bakan biri farkı görür |

- En az bir öğe ötekinin önünde dursun, en az bir öğe kenardan taşsın. Taşan öğe sonraki slaytta devam ederse okur kaydırır.
- Tempo değişsin: dolu slayttan sonra boş bir slayt gelsin.
- Kelime, sayı ve kod da sahnede yaşayabilir: karta, etikete, deftere, ekrana yazılmış gibi durur.

## 3. Görseli iste

Canva'da `generate-image` kullan. İstemi İngilizce yaz ve şu sırayı koru:

```
Realistic photograph, vertical 4:5. [Yer ve malzeme, aşınmış yanıyla].
[Nesne: ne, ne renk, neyden yapılmış], placed at [yatay %, dikey %], filling about [%] of the frame.
[Işığın yönü ve sertliği], long hard shadow falling to [yön]. [Saat].
The top [30-40]% is empty [zemin malzemesi] for a headline, one even tone without chips, cracks or stains; the bottom 28% is one calm even tone, also empty.
Slight imperfections only around the object and along the edges: [çizik, toz, boya kabarması]. Matte surfaces, natural colour, shallow grain.
No text, no letters, no numbers, no logos, no people's faces, no extra objects, no plastic gloss, no 3D render look.
```

- Önce kapağı üret ve beğenmeden ötekilere geçme.
- Sonraki sahnelerde kapak görselini referans ver ve "same place, same surface, same light, same camera height; only [değişen] changes" yaz.
- Gelen görsele şu gözle bak: gölgeler tek yöne mi düşüyor, nesne tanınıyor mu, uydurma yazı var mı, başlık ve gövde yeri boş ve tek tonda mı? Biri bile olmuyorsa istemi düzeltip yeniden iste.

### Az görselle çok slayt

Canva art arda isteklerde bekletir. Yedi slayt için üç ya da dört görsel yeter.

- **Kırpma:** Büyük bir kareyi başka yerinden ve başka yakınlıkta kullan.
- **Aynalama:** Aynı zemini bir düz, bir yatay aynalı koy (`flip_media`), kenarlar birleşir. Sert yan ışıkta aynalama gölgeyi ters çevirir, o durumda kırpmayı seç.
- **Kaydırma:** Nesne yanlış yükseklikte çıktıysa yeni görsel isteme, görseli kaydır. Açılan boşluğa aynı görselin dikey aynasını koy (`flip_media`, axis "vertical").
- **Panorama:** Tek yatay görseli iki slayda böl (`yerlesim.md`).
- **Boş zemin:** Nesnesiz bir kare üret. Şema ve kart slaytlarında zemin olur.

Bekleme sırasında metni yerleştir. Görsel hiç üretilemiyorsa kullanıcıdan gerçek fotoğraf iste ya da metni teslim edip tasarımın görsel beklediğini söyle. Boşluğu düz renk kutularla doldurma.

## 4. Yazıyı sahneye bağla

- Başlık bir şeye otursun: nesnenin üst kenarına dayansın, bir parçası nesnenin arkasında kalsın ya da yüzeye basılmış gibi dursun.
- Yazının rengi sahneden gelsin. Açık zeminde en koyu gölgenin rengi, koyu zeminde en açık ışığın rengi.
- Yazının altındaki zemin sakin değilse yazıyı ya da görseli kaydır. Yazının arkasına yarı saydam kutu koyma.
- Eklediğin kart ve etiketin gölgesi fotoğraftaki gölgeyle aynı yöne düşsün, kart da birkaç derece eğik dursun.
- Şema öğeleri aynı malzemeden olsun: krem kart, koyu etiket, tek vurgu rengi.

## 5. Kabul koşulu

Bütün slaytları yan yana koy ve bak. Birine bile "hayır" diyorsan teslim etme, o slayda dön.

- [ ] Her slaytta gerçek bir yer, malzeme ve ışık görünüyor mu?
- [ ] Yazıları kapatınca konu ya da değişim resimlerden seziliyor mu?
- [ ] Bütün slaytlar aynı yerde, aynı ışıkta mı?
- [ ] Kapak, akışta parmağı durduracak kadar güçlü mü?
- [ ] Yazılar silinse geriye hazır bir sunum şablonu mu kalıyor? Kalıyorsa sahne yoktur.
