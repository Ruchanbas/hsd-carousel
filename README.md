<h1 align="center">HSD Carousel</h1>

<p align="center">
  Öğrenci kulüpleri için Instagram gönderisi hazırlayan Claude becerisi
</p>

<p align="center">
  <img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FRuchanbas%2Fhsd-carousel%2Fmain%2Fplugins%2Fhsd-carousel%2F.claude-plugin%2Fplugin.json&query=%24.version&label=s%C3%BCr%C3%BCm&style=flat-square&color=111111" alt="Sürüm">
  <img src="https://img.shields.io/badge/Claude-skill-111111?style=flat-square" alt="Claude skill">
  <img src="https://img.shields.io/badge/lisans-MIT-111111?style=flat-square" alt="MIT lisansı">
</p>

---

HSD Carousel, verdiğiniz konuyu kaydırmalı bir Instagram gönderisine (carousel) dönüştürür. Claude konuyu araştırır, metni Türkçe yazar, tasarımı Canva hesabınızda kurar ve gönderi açıklamasını hazırlar.

*A Claude skill that turns a topic into a Turkish Instagram carousel for student clubs, from research to an editable Canva design.*

## Nasıl çalışır?

1. **Araştırma:** Claude konuyu araştırır, yazacağı bilgileri kaynağından doğrular.
2. **Metin:** Konuya uyan seriyi seçer ve slaytların metnini yazar.
3. **Denetim:** Metni iki Python betiğiyle kontrol eder. Betikler çeviri kokan cümleleri, klişeleri ve slayt sırasındaki hataları bulur.
4. **Tasarım:** Claude slaytları Canva'da kurar. Tasarımı sonradan elle değiştirebilirsiniz.
5. **Teslim:** Canva bağlantısını ve gönderi açıklamasını verir. Gönderiyi siz paylaşırsınız.

## Kurulum

**Gerekenler:** Claude hesabı ve tasarım için Canva hesabı.

### claude.ai

1. **Settings > Capabilities** sayfasında "Code execution and file creation" ayarını açın.
2. **Plugins** sayfasında **Add > Add marketplace > Add from a repository** yolunu izleyin.
3. Depo adı olarak `Ruchanbas/hsd-carousel` yazın ve listeden **hsd-carousel** eklentisini ekleyin.
4. Aynı sayfadan Canva hesabınızı bağlayın.

### Claude Code

```
/plugin install hsd-carousel --marketplace Ruchanbas/hsd-carousel
```

## Kullanım

Kurulumdan sonra yeni bir sohbet açıp isteğinizi yazın.

| İstek | Sonuç |
| --- | --- |
| `Algoritma hakkında bir 101 hazırla.` | Claude metni yazar, tasarımı kurar. |
| `Önce metni göreyim.` | Tasarıma geçmeden metin için onayınızı bekler. |
| `Bu hafta ne paylaşalım?` | Güncel üç konu önerir. |
| `Şu metni değerlendir.` | En önemli iki sorunu söyler, düzeltilmiş hâlini gösterir. |

## Seriler

Her serinin kendi anlatım sırası ve görünümü vardır. Claude konuya uyan seriyi seçer, isterseniz siz de belirtebilirsiniz.

| Seri | İçerik | Örnek konu |
| --- | --- | --- |
| **Neden böyle?** | Günlük hayatta karşılaşılan bir şeyin sebebi | Şubat neden bazen 29 çekiyor? |
| **101** | Bir konunun temeli, hiç bilmeyenler için | Algoritma 101 |
| **Gelen evrak** | Resmî belge biçiminde öğrenci mizahı | Ödünç kalem tutanağı |
| **Herkesin dilinde** | O hafta gündemde olan konu | Dünya kaç gram? |

Bu dört konunun tam metinleri [`mimari-ornek.md`](plugins/hsd-carousel/skills/hsd-carousel/examples/mimari-ornek.md) dosyasındadır.

## Kulüp ayarları

Beceri ayar yapmadan da çalışır, Claude eksik bilgiyi sohbette sorar. Kulübünüzün bilgilerini kalıcı olarak eklemek için:

1. Depoyu fork'layın.
2. [`kulup.md`](plugins/hsd-carousel/skills/hsd-carousel/references/kulup.md) dosyasına kulübün adını, logosunu ve etiketini yazın.
3. Kurulumda `Ruchanbas` yerine kendi GitHub kullanıcı adınızı kullanın.

## Metin denetimi

Betikleri kendi metinleriniz için de çalıştırabilirsiniz. Python 3 dışında bir şey kurmanız gerekmez.

```bash
cd plugins/hsd-carousel/skills/hsd-carousel/scripts
python3 denetle.py metin.txt   # dil ve anlatım
python3 mimari.py metin.txt    # slayt sırası
```

Metni hangi düzende yazacağınızı betiklerin ilk satırlarında bulabilirsiniz. Betikleri değiştirirseniz ikisini de `--sina` seçeneğiyle çalıştırıp testlerin geçtiğini kontrol edin.

## Sık sorulan sorular

**Canva olmadan kullanabilir miyim?**
Evet. Claude bu durumda yalnızca metni ve gönderi açıklamasını hazırlar.

**Claude gönderiyi kendisi paylaşır mı?**
Hayır. Paylaşmadan önce metni ve bilgileri bir de siz kontrol edin.

**Yalnızca HSD kulüpleri mi kullanabilir?**
Hayır, her öğrenci kulübü kullanabilir. HSD kulüpleri için ayrıca hazır bir logo kuralı vardır.

## Katkı

Hata bildirmek ya da öneride bulunmak için issue açabilir, değişikliklerinizi pull request olarak gönderebilirsiniz.

## Lisans

[MIT](LICENSE). Bu proje HSD OSTİMTECH öğrenci kulübü için geliştirildi.
