# HSD Carousel

Öğrenci kulüplerinin Instagram hesabı için kaydırmalı gönderi hazırlayan bir Claude becerisi (skill). Konuyu siz verirsiniz; Claude araştırır, metni yazar, Canva'da tasarımını kurar, gönderinin altına konacak açıklamayı da hazırlar.

*A Claude skill that turns a topic into a Turkish Instagram carousel for student clubs: researched copy, an editable Canva design and a caption.*

## Ne işe yarıyor?

Yapay zekâya gönderi yazdırınca çoğu zaman İngilizceden çevrilmiş gibi duran, hangi kulübün paylaştığı da belli olmayan metinler çıkıyor. Bu beceri Claude'a hem Türkçe düşünüp yazmayı hem de her gönderide aynı tasarım düzenini tutturmayı öğretiyor.

| Sık karşılaşılan metin | Bu beceriyle yazılan |
| --- | --- |
| Algoritma, problem çözme adımları bütünüdür. | Algoritma, bir işi bitiren adımların listesi. |
| Bilgisayarlar kesinlik gerektirir. | Tarif “biraz tuz” diyebiliyor, bilgisayara ise birazın kaç gram olduğunu söylemen gerekiyor. |

## Dört seri

Her konu aynı kalıba girmesin diye dört ayrı seri var. Hangisinin uyacağını Claude konuya bakıp kendisi seçiyor.

| Seri | Ne anlatır? | Örnek |
| --- | --- | --- |
| **Neden böyle?** | Her gün gördüğümüz bir şeyin sebebini | Şubat neden bazen 29 çekiyor? |
| **101** | Bir konuyu, hiç bilmeyen birine en baştan | Algoritma 101 |
| **Gelen evrak** | Öğrencilik hâllerini, resmî belge kılığında | Geri gelmeyen kalem için tutulan tutanak |
| **Herkesin dilinde** | O günlerde herkesin konuştuğu konuyu | Dünya kaç gram? |

Bu dört örneğin tamamını [buradan okuyabilirsiniz](plugins/hsd-carousel/skills/hsd-carousel/examples/mimari-ornek.md).

## Kurulum

Bilgisayardan [claude.ai](https://claude.ai) adresine girin:

1. **Settings > Capabilities** sayfasında "Code execution and file creation" ayarını açın.
2. **Plugins** sayfasında **Add > Add marketplace > Add from a repository** yolunu izleyip `Ruchanbas/hsd-carousel` yazın.
3. Listede çıkan **hsd-carousel** eklentisini ekleyin.
4. Tasarım da istiyorsanız aynı sayfadan Canva hesabınızı bağlayın. Bağlamazsanız Claude yalnızca metni yazar.

Claude Code kullanıyorsanız tek satır yeter:

```
/plugin install hsd-carousel --marketplace Ruchanbas/hsd-carousel
```

## Nasıl kullanılır?

Yeni bir sohbet açıp ne istediğinizi yazın, eksik kalan bir şey olursa Claude sorar. Örneğin:

- *Algoritma hakkında bir 101 hazırla, önce metni göreyim.*
- *Bu hafta ne paylaşsak? Üç konu öner.*
- *Şu taslağa bak, sence neresi olmamış?*

## Kendi kulübünüz için

Depoyu fork'layıp [`kulup.md`](plugins/hsd-carousel/skills/hsd-carousel/references/kulup.md) dosyasına kulübünüzün adını, şehrini, logosunu ve etiketini yazın. Kurarken de `Ruchanbas` yerine kendi GitHub adınızı kullanın, yoksa sizin doldurduğunuz dosya yerine buradaki boş hâli kurulur.

Bununla uğraşmak istemezseniz dosyayı boş bırakın, Claude lazım olan bilgiyi sırası gelince sorar. HSD kulüplerinin logoyu nereye ve nasıl koyacağı ise dosyada hazır yazıyor.

## Metni kontrol eden betikler

Claude metni bitirince iki küçük Python betiği çalıştırıyor. `denetle.py` çeviri kokan cümleleri, kopuk anlatımı ve kulüp klişelerini yakalıyor; `mimari.py` de slaytların o serinin sırasına uyup uymadığına bakıyor. Çalışmaları için Python yeterli, ayrıca bir şey kurmanız gerekmiyor.

Kendi yazdığınız metni de kontrol edebilirsiniz. İlk satıra seriyi, her slaydın başına da o slaydın işini yazın:

```
# seri: 101
[KAPAK] Algoritma 101
Makarnayı paketin arkasına bakıp yapıyorsun ya, aslında bir algoritmayı uyguluyorsun.

[NEDİR] Algoritma, bir işi bitiren adımların listesi.
...
```

Sonra betikleri çalıştırın:

```
cd plugins/hsd-carousel/skills/hsd-carousel/scripts
python3 denetle.py metin.txt
python3 mimari.py metin.txt
```

Betiklerde bir şey değiştirirseniz ikisini de `--sina` ile çalıştırıp testlerin geçtiğine bakın.

## Bilmekte fayda var

- Claude sizin yerinize hiçbir şey paylaşmaz. Paylaşmadan önce metni bir arkadaşınıza okutun, sizin gözünüzden kaçanı o görür.
- Görseller Canva hesabınızdaki yapay zekâ hakkıyla üretilir.

## Nereden çıktı?

HSD OSTİMTECH öğrenci kulübünün Instagram hesabı için hazırlandı, sonra başka kulüpler de kullanabilsin diye açık kaynak oldu. Kulübün kendi logosu ve tasarımları burada yer almıyor.

Bir hata görürseniz ya da aklınıza bir fikir gelirse issue açın. Proje [MIT lisanslı](LICENSE), dilediğiniz gibi kullanıp değiştirebilirsiniz.
