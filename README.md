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
2. **Metin:** Slaytların sırasını konuya göre kurar ve metni yazar.
3. **Denetim:** Metni bir Python betiğiyle kontrol eder. Betik çeviri kokan cümleleri, kopuk anlatımı ve klişeleri bulur.
4. **Tasarım:** Claude slaytları Canva'da kurar. Tasarımı sonradan elle değiştirebilirsiniz.
5. **Teslim:** Canva bağlantısını ve gönderi açıklamasını verir. Gönderiyi siz paylaşırsınız.

## Kurulum

**Gerekenler:** Claude hesabı ve tasarım için Canva hesabı.

### claude.ai

1. **Settings > Capabilities** sayfasında "Code execution and file creation" ayarını açın.
2. **Plugins** sayfasında **Add > Add marketplace > Add from a repository** yolunu izleyin.
3. Depo adı olarak `Ruchanbas/hsd-carousel` yazın ve listeden **hsd-carousel** eklentisini ekleyin.
4. Aynı sayfadan Canva hesabınızı bağlayın.

Depo eklemek yerine dosyayla kurmak isterseniz [`hsd-carousel.skill`](hsd-carousel.skill) dosyasını indirip **Plugins > Add > Upload plugin** yolundan yükleyin. **Code > Download ZIP** ile inen dosya bütün depoyu içerir, Claude'a yüklenmez.

### Claude Code

```
/plugin install hsd-carousel --marketplace Ruchanbas/hsd-carousel
```

## Kullanım

Kurulumdan sonra yeni bir sohbet açıp isteğinizi yazın.

| İstek | Sonuç |
| --- | --- |
| `Algoritmayı anlatan bir gönderi hazırla.` | Claude metni yazar, tasarımı kurar. |
| `Önce metni göreyim.` | Tasarıma geçmeden metin için onayınızı bekler. |
| `Bu hafta ne paylaşalım?` | Güncel üç konu önerir. |
| `Şu metni değerlendir.` | En önemli iki sorunu söyler, düzeltilmiş hâlini gösterir. |

## Örnekler

[`ornek-metinler.md`](plugins/hsd-carousel/skills/hsd-carousel/examples/ornek-metinler.md) dosyasında baştan sona yazılmış iki gönderi metni vardır. [`ornekler.md`](plugins/hsd-carousel/skills/hsd-carousel/examples/ornekler.md) dosyası, bir cümlenin ilk hâli ile düzeltilmiş hâlini yan yana gösterir.

## Kulüp ayarları

Beceri ayar yapmadan da çalışır, Claude eksik bilgiyi sohbette sorar. Kulübünüzün bilgilerini kalıcı olarak eklemek için:

1. Depoyu fork'layın.
2. [`kulup.md`](plugins/hsd-carousel/skills/hsd-carousel/references/kulup.md) dosyasına kulübün adını, logosunu, renklerini ve varsa düzenli serilerini yazın.
3. Kurulumda `Ruchanbas` yerine kendi GitHub kullanıcı adınızı kullanın.

## Metin denetimi

Betiği kendi metinleriniz için de çalıştırabilirsiniz. Python 3 dışında bir şey kurmanız gerekmez.

```bash
cd plugins/hsd-carousel/skills/hsd-carousel/scripts
python3 denetle.py metin.txt
```

Slaytların arasında boş satır bırakın, her slaydın ilk satırına başlığını yazın. Betiği değiştirirseniz `--sina` seçeneğiyle çalıştırıp testlerin geçtiğini kontrol edin.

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

[MIT](LICENSE). Bu proje, HSD OSTİMTECH öğrenci kulübünün Instagram çalışmalarından doğdu.
