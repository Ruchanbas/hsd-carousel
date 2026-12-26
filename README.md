# HSD Carousel

Öğrenci kulüpleri ve topluluklar için Türkçe Instagram karuseli hazırlayan Claude becerisi. Konuyu yazarsınız; metin, Canva tasarımı ve gönderi açıklaması hazırlanır.

*A Claude skill that turns a topic into a Turkish Instagram carousel for student clubs: researched copy, an editable Canva design and a caption.*

## Neden?

Genel bir istemle hazırlanan gönderiler çoğu zaman birbirine benzer: çeviri gibi duran cümleler, her kulübün paylaşabileceği içerik. Bu beceri Claude'a dört gönderi serisi, Türkçe yazım kuralları, tasarım ölçüleri ve kalite denetimi verir.

| Sıradan taslak | Beceriyle hedeflenen |
| --- | --- |
| Algoritma, problem çözme adımları bütünüdür. | Algoritma, bir işi bitiren adımların listesi. |
| Bilgisayarlar kesinlik gerektirir. | Tarif “biraz tuz” diyebiliyor, bilgisayara ise birazın kaç gram olduğunu söylemen gerekiyor. |

## Seriler

| Seri | İçerik |
| --- | --- |
| **Neden böyle?** | Her gün görülen bir şeyin sebebi |
| **101** | Bir kavramın sıfırdan anlatımı |
| **Gelen evrak** | Resmî belge biçiminde öğrenci mizahı |
| **Herkesin dilinde** | Haftanın gündemi ve genel kültür |

Her seriden tam bir örnek metin [burada](plugins/hsd-carousel/skills/hsd-carousel/examples/mimari-ornek.md).

## Kurulum

[claude.ai](https://claude.ai) üzerinde, bilgisayardan:

1. **Settings > Capabilities** bölümünde "Code execution and file creation" ayarını açın.
2. **Plugins** sayfasında **Add > Add marketplace > Add from a repository** seçeneğine girip `Ruchanbas/hsd-carousel` yazın.
3. Listeden **hsd-carousel** eklentisini ekleyin.
4. Tasarım için aynı sayfadan **Canva** hesabınızı bağlayın. Canva yoksa yalnız metin hazırlanır.

Claude Code için:

```
/plugin install hsd-carousel --marketplace Ruchanbas/hsd-carousel
```

## Kullanım

- *Algoritma hakkında bir 101 karuseli hazırla, önce metni göster.*
- *Bu hafta ne paylaşabiliriz? Üç konu öner.*
- *Bu taslağı değerlendir.*

## Kendi kulübünüze uyarlama

Depoyu çatallayıp (fork) [`kulup.md`](plugins/hsd-carousel/skills/hsd-carousel/references/kulup.md) dosyasını doldurun: kulübün adı, logosu, şehri ve etiketi. Kurulumda `Ruchanbas` yerine kendi GitHub adınızı yazın, yoksa boş dosya kurulur. Dosya boş kalırsa Claude gereken bilgiyi iş sırasında sorar. HSD kulüpleri için logo kullanım kuralı dosyada hazırdır.

## Metin denetleyicileri

Metin, tasarıma geçmeden önce iki Python betiğinden geçer. `denetle.py` çeviri kalıplarını, kopuk cümleleri ve klişeleri; `mimari.py` slaytların serinin düzenine uyup uymadığını denetler. Ek kütüphane gerekmez. Metnin ilk satırı seriyi, köşeli ayraçlar slaydın işini belirtir:

```
# seri: 101
[KAPAK] Algoritma 101
Makarnayı paketin arkasına bakıp yapıyorsun ya, aslında bir algoritmayı uyguluyorsun.

[NEDİR] Algoritma, bir işi bitiren adımların listesi.
...
```

```
cd plugins/hsd-carousel/skills/hsd-carousel/scripts
python3 denetle.py metin.txt
python3 mimari.py metin.txt
python3 denetle.py --sina && python3 mimari.py --sina   # testler
```

## Bilinmesi gerekenler

- Gönderi yayınlanmaz, son karar size aittir. Yayından önce metni bir kişinin daha okuması önerilir.
- Görsel üretimi Canva hesabınızın yapay zekâ hakkını kullanır.

## Hakkında

HSD OSTİMTECH öğrenci kulübünün sosyal medya çalışmaları için geliştirildi, ardından her kulübün kullanabileceği hâle getirildi. Kulübün logosu ve tasarımları bu depoda yer almaz.

Öneri ve hatalar için issue açabilirsiniz. [MIT](LICENSE) lisanslıdır.
