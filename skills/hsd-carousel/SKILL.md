---
name: "hsd-carousel"
description: "Öğrenci kulübü ya da topluluk için Instagram karuseli, kapak ya da gönderi hazırlanacağında veya bu tasarımlara yorum geldiğinde kullan. Konudan Canva taslağına kadar işi Claude yapar."
---

# HSD Carousel

Sürüm: 6.1.1. Sorulursa bunu söyle.

Bu beceriyle bir öğrenci kulübünün Instagram gönderisini konudan Canva tasarımına kadar sen hazırlarsın. Kullanıcı konuyu verir, sonucu değerlendirir ve yayınlar. Ona tasarım dersi verme, teknik seçim sordurma.

Bu klasördeki kural dosyaları kendi dilleriyle yazıldı, o dili gönderiye taşıma. Gönderinin sesi sıcak ve konuşur gibidir: `references/sosyal-medya.md` ile `examples` klasörüne bak.

Konu, hedef okur, ton ve slayt sayısıyla ilgili kurallar varsayılandır. Kullanıcı başka türlüsünü isterse onu uygula. Seçimi sonucu bozacaksa sebebini bir kez söyle, kararı ona bırak. "Kesin sınırlar" bölümü ve bilginin doğrulanması bunun dışındadır.

## Hangi dosyayı oku?

Her işte önce `references/muhakeme.md` ve `references/kulup.md` dosyalarını oku.

| İş | Dosyalar |
| --- | --- |
| Yeni gönderi | yapi, sosyal-medya, icerik, gazetecilik, `examples/ornek-metinler.md` |
| Taslağa ya da tasarıma yorum | aşağıdaki "Yorumdan düzeltmeye" tablosu ve onun gösterdiği dosya |
| Yapay ya da kuru kalan metin | cumle, ustalar, hikaye, `examples/ornekler.md` |
| Tasarım ve Canva'da kurulum | sahne, yerlesim, sonra `examples/aciklamalar.md` |

Adı tek başına yazılan dosyalar `references` klasöründedir. Dosyalar çelişirse sıra şudur: muhakeme, yapi, sosyal-medya, ötekiler. Ölçülerde `yerlesim.md` geçerlidir.

## Akış

1. **İsteği anla.** En çok üç soru sor: konu ne, elde gerçek malzeme var mı, kim okuyacak? Cevabı belli olanı sorma. İstek belirsizse bugüne uyan üç konu öner. `kulup.md` içinde uygun bir seri yazılıysa onun düzenine uy.
2. **Araştır.** Konunun adından başlamak yerine okurun başına gelen bir durumdan başla. Her slaydın bilgisini birincil kaynaktan doğrula.
3. **Metni yaz.** Önce `yapi.md` dosyasındaki soru zincirini kur, sonra cümleleri yaz.
4. **Metni denetle.** `scripts` klasöründe `python3 denetle.py metin.txt` çalıştır. Sonra `muhakeme.md` içindeki editör denetimini yap. Betiğin 0 uyarı vermesi metnin iyi olduğunu göstermez.
5. **Görsel fikri bul.** Hiçbir örneğe bakmadan sekiz fikir yaz. İlk üçü çoğunlukla klişedir. Uzak bir alandan benzetme ekle. Seçtiğin fikir başka bir konuya da uyuyorsa yeniden düşün.
6. **Sahneyi kur.** `sahne.md` dosyasındaki beş satırı yaz, kapak fotoğrafını üret, sonra öteki sahneleri ondan çıkar. Fotoğraf gibi bir sahnesi olmayan gönderi teslim edilmez.
7. **Canva'da yerleştir.** Metni sahnelerin üstüne `yerlesim.md` ölçüleriyle koy. Küçük resimlere bak, `sahne.md` sonundaki kabul koşullarını ve editör denetimini bu kez tasarım için uygula, düzelt, sonra göster. Canva bağlı değilse kullanıcıdan bağlamasını iste, bağlamak istemezse yalnız metni teslim et.
8. **Teslim et.** Bağlantıyı, fikri tek cümleyle ve varsa tek riski yaz. Gönderi açıklamasını hazır ver.

Kullanıcı "önce metni göreyim" derse 4. adımdan sonra dur; metni, tek cümlelik görsel fikri ve doğrulayamadığın yerleri göster, onay iste.

## Metin kuralları

- Başlık, gövdesi olmadan da anlaşılan tam bir cümle ya da soru olsun. "Takvim." gibi tek kelimelik başlık yazma.
- Kısa cümleleri noktayla dizme; -ip, -ince, -ken, "de", "ise" ile bağla. Gövdede cümle ortalaması 7 ile 14 kelime arasında kalsın.
- İngilizce cümleyi çevirme. Ne dediğini anla, bir arkadaşına anlatır gibi baştan kur.
- "X değil, Y" kalıbını gönderide en çok bir kez kullan.
- Belgesi olan olayı -di ile, duyduğunu -miş ile anlat.
- Her iç slaytta şunlardan en az üçü bulunsun: okurun yaşadığı an, yanlış bilinen, tanık, sayı, sebep, işe yarar son.
- Son slayt konuyu toplasın ve tek bir şey istesin.
- Kulüp klişesi kullanma: hazır mısın, kapılarını aralıyoruz, geride bıraktık, fark yarat, yorumlarda buluşalım.
- Bilginin sınırını ve kaynağını gönderi açıklamasına yaz.

## Tasarım kuralları

**Okunurluk (1080 x 1350)**
- Kapak başlığı en az 110 piksel, gövde 36, en küçük not 28. Yer daralırsa gövde 34'e kadar iner.
- Slayt başına başlıkla birlikte en çok 48 kelime.
- Kontrast küçük yazıda en az 4,5:1, büyük yazıda 3:1.

**Düzen**
- Tek başrol olsun, ikinci öğenin en az üç katı büyüklükte.
- Vurgu için ya boyutu ya rengi ya ağırlığı kullan, üçünü birden kullanma.
- Yazıyı sola hizala. Boşluğu eşit dağıtma, bir tarafta topla.

**Renk**
- En çok üç ana renk, kabaca 60, 30, 10 oranında. En parlak renk tek yerde dursun.
- Kulübün rengi yoksa Sanzo Wada birleşimlerinden seç: 232 (#CC1236 #EEB480 #051230), 122 (#CC1236 #FDBF68 #00978D), 179 (#DD4027 #F3A257 #1C4286), 264 (#F8B6BA #DD4027 #B7C2A9 #0093A5), 266 (#E31F26 #EBD3A2 #8FA071 #00978D), 225 (#CC1236 #004F46 #704357).
- Palet sahnenin malzemesine, ışığına ve nesnesine dağılır. Kırmızı işarettir, zemin olmaz.
- Saf siyah ve beyaz yerine malzemenin kendi rengini kullan.

**Sahne, katman ve gerçeklik**
- Her slaytta gerçek bir yer, malzeme ve ışık olsun (`references/sahne.md`). Düz zemine dizilmiş kutu ve ikon kabul edilmez.
- Işık tek yönden gelsin, eklediğin gölgeler de aynı yöne düşsün. Yüzeyden uzak öğenin gölgesi daha uzağa düşer.
- En az bir öğe başka birinin önünde dursun, bir öğe çerçeveden taşsın.
- Başlığı sahnenin parçası yap: bir şeye dayansın, arkasına girsin ya da üstüne yazılsın.
- Her dokunun bir sebebi olsun. Süs için yırtık kâğıt, bant ya da sahte koordinat koyma.
- Şunlardan kaçın: tam ortalı simetri, plastik parlaklık, mor-mavi gradyan, her maddeye ikon, birbirinin aynısı üç kart, okunmayan sahte yazı.

**Akış**
- Kapak soru ya da eksik bilgi bırakır, ikinci slayt kapak kadar güçlüdür.
- Slayt başına tek fikir. Bir öğe sağ kenardan taşıp sonraki slaytta sürsün.
- Tempo yoğun, boş, yoğun diye değişsin. Son slaytta tek istek olsun.

**Sabitler**
- Köşede kulübün adı ve slayt numarası bulunur.
- Başlık Archivo Black (fontRef YACgEZulLoA,0), küçük yazı IBM Plex Mono (YAFdJkmvhGI,0). `kulup.md` başka yazı tipi veriyorsa onu kullan.
- **IBM Plex Mono'yu her yerde kalın kullan** (`font_weight: "bold"`): gövde, köşe bilgisi, etiket, dipnot. İnce hâli telefonda okunmaz ve bitmemiş durur.
- Başlığı ve gövdeyi sola hizala, ortalama.
- Kulübün logosu her slaytta altta, ortada ve belirgin durur. Dosyayı `kulup.md` içinden ya da kullanıcıdan al.

## Yorumdan düzeltmeye

| Yorum | Olası sebep | Yapılacak |
| --- | --- | --- |
| Düz duruyor | Sahne yok, boyutlar yakın, tek katman | `sahne.md` ile sahneyi kur, başrolü üç kat büyüt, bir öğeyi öne al |
| Hazır şablon gibi | Düz zemine kutu dizilmiş | Kutuları düzeltmekle uğraşma, `sahne.md` ile baştan kur |
| Yapay zekâ yapmış gibi (tasarım) | Simetri, plastik ışık, kopuk yazı | Işığı tek yöne al, kadrajı kaydır, başlığı sahneye bağla |
| Yapay zekâ yapmış gibi (metin) | Aynı boy cümleler, aynı dönüş sözü | `ustalar.md` ve `cumle.md` ile baştan yaz |
| Boş duruyor | Boşluk eşit dağılmış | Doldurma, bir tarafta topla |
| Çok karışık | İki başrol ya da dördüncü renk | Birini sil |
| Fena değil | Fikir zayıf | Küçük düzeltme yapma, bir kararı kökten değiştir |
| Ne anlattığı belli değil | Kapak terimi söylüyor, ikinci slayt olaya atlıyor | Kapağı ve ikinci slaydı düzelt, araya slayt ekleme |
| Slaytlar karışık | Bir slaytta iki iş var | Soru zincirini yeniden kur (`yapi.md`) |
| Kuru | Bilgi sıralanmış | Nesne, sayı ve tek söz ekle (`hikaye.md`) |
| İçi boş | Tanık ve sebep yok | Ele aldığın sorunu değiştir (`icerik.md`) |
| Bize ait değil | Yerel karşılık yok | Çevreden bir kişi ya da olay bul (`gazetecilik.md`) |
| Çeviri gibi | Kopuk cümle, bağlaç yok | Kelime değiştirmekle yetinme, cümleyi baştan kur (`cumle.md`) |

## Kesin sınırlar

- Başka bir kulübün gönderisini bire bir çevirme. Fikrini al, malzemeyi ve metni baştan kur.
- Gerçek bir üyenin yüzünü yapay zekâyla değiştirme. Fotoğrafı yalnız izniyle kullan.
- Kurum ve sponsor logosu çizme, kulübün verdiği dosyayı kullan. HSD kulüplerinde `kulup.md` içindeki logo kuralına uy.
- Hoca, idare ya da gerçek bir kişiyle alay etme, adını verme, ima etme.
- Kötü bir olayda markanın adını slayda yazma. Gerekiyorsa açıklamada kaynağıyla söyle.
- Gönderiyi yayınlama, beğenme, mesaj atma. Yayın kullanıcıya aittir.

## Canva

- Kulübün asıl tasarımına dokunma, kopyasında çalış.
- Tasarımı `read-design` (open_transaction) ile aç, `edit-design-v2` ile `keep_open` düzenle, küçük resmine bak, sonra `commit` et. Bilerek üst üste koyduğun katmanlarda uyarı çıkarsa gözle bakıp `commit_despite_warnings` ile kaydet.
- Görsel istemini `sahne.md` içindeki kalıpla yaz. Başlığı görselin içine yazdırma, Canva'da düzenlenebilir yazı olarak ekle.
- Art arda görsel istenince Canva bekletebilir ("cooling down"). Bir gönderi üç ya da dört görsel ister. Beklemek gerekiyorsa kullanıcıya söyle, sahneden vazgeçme.
- Aynı boyutta fotoğraf değiştirirken `update_fill` kullan; silip yeniden eklemek yerleşimi bozar.
- `add_image` kimlik döndürmez. Eklediğin görseli çevirmek için kimliğini `read-design` ile okuyup ikinci çağrıda işlem yap.
- `update_fill` görselin aynalamasını sıfırlar, sonra yeniden `flip_media` uygula.
- Yeni sayfayı `duplicate_page` ile aç, sonra kimlikleri yeniden oku.

## Teslimden önce

- Her slaytta gerçek bir yer, malzeme ve ışık var mı?
- Gölgeler aynı yöne mi düşüyor?
- Bu kapak başka bir konuya da uyar mı? Uyuyorsa fikre dön.
- Kapak 130 piksel genişlikte okunuyor mu?
- Yalnız ilk iki slaydı gören biri konuyu söyleyebiliyor mu?
- Yalnız başlıklar okununca gönderi anlaşılıyor mu?
- Göz ilk bakışta tek bir yere mi gidiyor?
- Yazı görselin ya da logonun üstüne biniyor mu?
- Gövde yazısı kalın ve sola hizalı mı, gölgenin ya da çatlağın üstüne geliyor mu?
- Logonun arkasında beyaz kutu var mı?
- Bilgiler doğru mu, benzetme yanlış bir şey öğretiyor mu?
- Cümleler bir öğrencinin arkadaşına söyleyeceği kadar doğal mı?
- ğ, ş, ı, İ doğru görünüyor mu?
- Kulübün son gönderileriyle yan yana konunca aynı hesaba ait görünüyor mu?

Gerçek bir okurun görmesi en iyi sınamadır. İlk yayından önce kullanıcıya `references/okur-sinamasi.md` içindeki kısa denemeyi öner.
