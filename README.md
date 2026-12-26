# HSD Carousel

Öğrenci kulüplerinin Instagram hesabı için kaydırmalı gönderi hazırlayan bir Claude becerisi. Siz konuyu yazıyorsunuz, Claude metni yazıp tasarımı Canva'da kuruyor.

*A Claude skill that makes Turkish Instagram carousels for student clubs.*

## Nasıl bir şey çıkıyor?

"Algoritma hakkında bir 101 hazırla" deyince şöyle bir metin yazıyor:

> **Algoritma 101**
> Makarnayı paketin arkasına bakıp yapıyorsun ya, aslında bir algoritmayı uyguluyorsun. Peki ne demek bu?
>
> **Algoritma, bir işi bitiren adımların listesi.**
> Adımların sırası belli, her biri açık ve hepsi bitince ortaya bir sonuç çıkıyor.

Devamı ve öteki örnekler [burada](plugins/hsd-carousel/skills/hsd-carousel/examples/mimari-ornek.md).

## Hangi gönderileri hazırlıyor?

- **Neden böyle?** Her gün gördüğümüz bir şeyin sebebini anlatıyor.
- **101:** Bir konuyu hiç bilmeyen birine en baştan anlatıyor.
- **Gelen evrak:** Öğrencilik hâllerini resmî belge gibi yazıp güldürüyor.
- **Herkesin dilinde:** O hafta herkesin konuştuğu konuyu ele alıyor.

## Kurulum

[claude.ai](https://claude.ai) adresini bilgisayardan açın:

1. **Settings > Capabilities** sayfasında "Code execution and file creation" ayarını açın.
2. **Plugins** sayfasında **Add > Add marketplace > Add from a repository** deyip `Ruchanbas/hsd-carousel` yazın.
3. Listeden **hsd-carousel** eklentisini ekleyin.
4. Tasarım da istiyorsanız Canva hesabınızı bağlayın.

Claude Code kullanıyorsanız şu komut yeter:

```
/plugin install hsd-carousel --marketplace Ruchanbas/hsd-carousel
```

## Nasıl kullanılır?

Yeni bir sohbet açıp ne istediğinizi yazın:

- *Algoritma hakkında bir 101 hazırla.*
- *Bu hafta ne paylaşsak?*
- *Şu metne bak, sence neresi olmamış?*

Claude hiçbir şeyi kendisi paylaşmaz, son hâline bakıp siz paylaşırsınız.

## Kendi kulübüme nasıl uyarlarım?

Repoyu fork'layın, [kulup.md](plugins/hsd-carousel/skills/hsd-carousel/references/kulup.md) dosyasına kulübünüzün adını ve logosunu yazın. Kurarken de `Ruchanbas` yerine kendi kullanıcı adınızı kullanın.

## Katkıda bulunmak

Bir hata görürseniz ya da aklınıza bir fikir gelirse issue açabilir, pull request gönderebilirsiniz.

HSD OSTİMTECH öğrenci kulübü için hazırlandı. Lisansı [MIT](LICENSE).
