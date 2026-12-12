# Katkıda Bulunma

Bu proje katkıları ve önerileri memnuniyetle karşılar. Katkıların çoğu,
Katkıda Bulunan Lisans Sözleşmesi'ni kabul etmenizi (CLA) katkınızı kullanma hakkına sahip olduğunuzu beyan etmenizi
ve gerçekten de katkınızı kullanma haklarını bize vermenizi gerektirir. Ayrıntılar için şu adresi ziyaret edin
<https://cla.microsoft.com>.

> Önemli: Bu depodaki metinleri çevirirken lütfen makine çevirisi kullanmayın. Çevirileri topluluk aracılığıyla doğrulayacağız; bu nedenle lütfen yalnızca yeterli düzeyde bildiğiniz dillere çeviri yapmak için gönüllü olun.

Bir pull request gönderdiğinizde, CLA botu otomatik olarak
CLA sağlamanız gerekip gerekmediğini belirler ve PR'ı uygun şekilde işaretler (ör. etiket, yorum). Yalnızca
botun verdiği talimatları uygulayın. CLA kullanan tüm depolarda bunu yalnızca bir kez yapmanız yeterlidir.

## Davranış Kuralları

Bu proje, [Microsoft Açık Kaynak Davranış Kuralları'nı](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
benimsemiştir. Daha fazla bilgi için [Davranış Kuralları SSS'sini](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) okuyun veya [opencode@microsoft.com](mailto:opencode@microsoft.com) adresinden ek soru ya da yorumlarınızı iletin.

## Sorunuz veya Sorununuz mu Var?

Genel destek soruları için lütfen GitHub sorunları açmayın; GitHub listesi özellik istekleri ve hata raporları için kullanılmalıdır. Böylece koddaki gerçek sorunları veya hataları daha kolay izleyebilir ve genel tartışmaları kodla ilgili tartışmalardan ayrı tutabiliriz.

## Yazım Hataları, Sorunlar, Hatalar ve Katkılar

Generative AI for Beginners deposunda herhangi bir değişiklik gönderirken lütfen şu önerileri izleyin.

* Değişiklik yapmadan önce depoyu her zaman kendi hesabınıza forklayın
* Birden fazla değişikliği tek bir pull request'te birleştirmeyin. Örneğin, hata düzeltmelerini ve belge güncellemelerini ayrı PR'lar olarak gönderin
* Pull request'inizde birleştirme çakışmaları görünüyorsa, değişiklik yapmadan önce yerel main dalınızı ana depodaki main dalıyla eşleşecek şekilde güncellediğinizden emin olun
* Çeviri gönderiyorsanız, içerik için kısmi çevirileri kabul etmediğimizden çevrilen tüm dosyaları tek bir PR'da gönderin
* Yazım hatası veya belge düzeltmesi gönderiyorsanız, uygun olduğunda değişiklikleri tek bir PR'da birleştirebilirsiniz

## Editoryal Kapsam ve Üçüncü Taraf Ürünler

Bu müfredat, Microsoft teknolojilerine ve satıcıdan bağımsız açık standartlara odaklanır. Katkılar açık bir eğitim amacına hizmet etmeli ve öncelikli olarak üçüncü taraf ticari bir ürünü, barındırılan hizmeti, model yönlendiricisini, SDK'yı, MCP sunucusunu veya satıcıya özgü başka bir ürünü tanıtmayı ya da desteklemeyi amaçlamamalıdır.

Açık kaynaklı yazılımlardan ve üçüncü taraf bağımlılıklardan, açık bir standardı veya birlikte çalışabilirlik senaryosunu açıklamak için gerekli olduklarında, tarafsız biçimde sunulduklarında ve bir satıcının ürününe ya da barındırılan uç noktasına odaklanmadıklarında söz edilebilir. Önerdiğiniz katkı satıcıya özgü bir ürün veya hizmet içeriyorsa pull request göndermeden önce bir sorun açın ve bakım sorumlusunun onayını alın.

Katkıda bulunanlar, katkılarında adı geçen bir ürün veya hizmetle ilgili istihdam, mülkiyet, sponsorluk veya diğer bağlantılarını açıklamalıdır. Dayanağı olmayan fiyatlandırma, performans, güvenlik, gizlilik veya karşılaştırma iddialarına yer vermeyin. Çalıştırılabilir örnekler, varsayılan olarak öğrenci verilerini harici bir üçüncü taraf hizmetine göndermemeli veya bu hizmet üzerinden herkese açık işlemler gerçekleştirmemelidir.

## Yazım İçin Genel İlkeler

- Tüm URL'lerin köşeli parantez içine alındığından ve ardından, çevresinde ya da içinde fazladan boşluk olmadan parantez geldiğinden emin olun `[]()`.
- Her göreli bağlantının (yani depodaki diğer dosya ve klasörlere verilen bağlantıların) şununla başladığından emin olun: `./` geçerli çalışma dizininde bulunan bir dosyaya veya klasöre başvuran ya da `../` üst çalışma dizininde bulunan bir dosyaya veya klasöre başvuran.
- Her göreli bağlantının (yani depodaki diğer dosya ve klasörlere verilen bağlantıların) bir izleme kimliği içerdiğinden emin olun (yani `?` veya `&` ardından `wt.mc_id=` ya da `WT.mc_id=`) oluşturulan dizine giden bağlantılar izleme kimliği gerektirmez, ancak yine de mevcut dosyalara yönelmelidir. `translations/` dizini izleme kimliği gerektirmez, ancak yine de mevcut dosyalara yönelmelidir.
- Aşağıdaki etki alanlarından herhangi birine ait her URL'nin _github.com, microsoft.com, visualstudio.com, aka.ms ve azure.com_ bir izleme kimliği içerdiğinden emin olun (yani `?` veya `&` ardından `wt.mc_id=` ya da `WT.mc_id=`) sonunda bulunmalıdır.
- Bağlantılarınızda ülkeye özgü yerel ayar bulunmadığından emin olun (yani `/en-us/` veya `/en/`).
- Tüm görsellerin şu klasörde depolandığından emin olun: `./images` klasör.
- Görsellerin açıklayıcı adlar taşıdığından ve görsel adlarında İngilizce karakterler, rakamlar ve tireler kullandığından emin olun.

## GitHub İş Akışları

PDF dışa aktarma kurulumu ve TypeScript bağımlılıklarının bakımı için şu kaynağa bakın:
[Depo araçları](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Bir pull request gönderdiğinizde, önceki kurallara uygunluğu doğrulamak için dört farklı iş akışı tetiklenir.
İş akışı denetimlerini geçmek için burada listelenen talimatları uygulamanız yeterlidir.

- [Bozuk Göreli Yolları Denetle](#check-broken-relative-paths)
- [Yollarda İzleme Bilgisi Bulunduğunu Denetle](#check-paths-have-tracking)
- [URL'lerde İzleme Bilgisi Bulunduğunu Denetle](#check-urls-have-tracking)
- [URL'lerde Yerel Ayar Bulunmadığını Denetle](#check-urls-dont-have-locale)

### Bozuk Göreli Yolları Denetle

Bu iş akışı, dosyalarınızdaki tüm göreli yolların çalıştığını doğrular.
Bu depo GitHub Pages'te yayımlanıyor; bu nedenle her şeyi birbirine bağlayan bağlantıları yazarken kimseyi yanlış yere yönlendirmemeye çok dikkat etmelisiniz.

Bağlantılarınızın düzgün çalıştığından emin olmak için bunu VS Code kullanarak kolayca denetleyebilirsiniz.

Örneğin, dosyalarınızdaki herhangi bir bağlantının üzerine geldiğinizde, şu tuşlara basarak bağlantıyı açmanız istenir: **ctrl + tıklama**

![Bağlantıları izleme VS Code ekran görüntüsü](../../translated_images/tr/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Bir bağlantıya tıklayıp bağlantı yerel ortamda çalışmıyorsa, iş akışının da başarısız olacağı ve bağlantının GitHub'da çalışmayacağı kesindir.

Bu sorunu düzeltmek için bağlantıyı VS Code'un yardımıyla yazmayı deneyin.

Yazarken `./` veya `../` VS Code, yazdıklarınıza göre mevcut seçenekler arasından seçim yapmanızı ister.

![Göreli yolu seçme VS Code ekran görüntüsü](../../translated_images/tr/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

İstenen dosya veya klasöre tıklayarak yolu izleyin; böylece yolunuzun bozuk olmadığından emin olabilirsiniz.

Doğru göreli yolu ekleyip değişikliklerinizi kaydedip gönderdiğinizde, değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz tamamdır.

### Yollarda İzleme Bilgisi Bulunduğunu Denetle

Bu iş akışı, oluşturulan dizine giden bağlantılar dışında, göreli yolların izleme kimlikleri içerdiğini doğrular `translations/` dizin. Bozuk yol denetimi bu çeviri hedeflerini yine de doğrular.
Bu depo GitHub Pages'te yayımlanıyor; bu nedenle farklı dosya ve klasörler arasındaki hareketi izlememiz gerekiyor.

Göreli yollarınızda izleme bilgisi bulunduğundan emin olmak için şu metnin `?wt.mc_id=` yolun sonunda bulunduğunu denetleyin.
Göreli yollarınıza eklenmişse bu denetimi geçersiniz.

Eklenmemişse aşağıdaki hatayla karşılaşabilirsiniz.

![GitHub'da yollarda eksik izleme bilgisi uyarısı yorumunun ekran görüntüsü](../../translated_images/tr/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Bu sorunu düzeltmek için iş akışının işaretlediği dosya yolunu açıp göreli yolların sonuna izleme kimliğini eklemeyi deneyin.

İzleme kimliğini ekleyip değişikliklerinizi kaydedip gönderdiğinizde, değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz tamamdır.

### URL'lerde İzleme Bilgisi Bulunduğunu Denetle

Bu iş akışı, tüm web URL'lerinde izleme bilgisi bulunduğunu doğrular.
Bu depo herkese açıktır; bu nedenle trafiğin nereden geldiğini öğrenmek için erişimi izlediğinizden emin olmanız gerekir.

URL'lerinizde izleme bilgisi bulunduğundan emin olmak için şu metnin `?wt.mc_id=` URL'nin sonunda bulunduğunu denetleyin.
URL'lerinize eklenmişse bu denetimi geçersiniz.

Eklenmemişse aşağıdaki hatayla karşılaşabilirsiniz.

![GitHub'da URL'lerde eksik izleme bilgisi uyarısı yorumunun ekran görüntüsü](../../translated_images/tr/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Bu sorunu düzeltmek için iş akışının işaretlediği dosya yolunu açıp URL'lerin sonuna izleme kimliğini eklemeyi deneyin.

İzleme kimliğini ekleyip değişikliklerinizi kaydedip gönderdiğinizde, değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz tamamdır.

### URL'lerde Yerel Ayar Bulunmadığını Denetle

Bu iş akışı, hiçbir web URL'sinde ülkeye özgü yerel ayar bulunmadığını doğrular.
Bu depo dünyanın her yerinden erişilebilir; bu nedenle URL'lere ülkenizin yerel ayarını eklemediğinizden emin olmanız gerekir.

URL'lerinizde ülke yerel ayarı bulunmadığından emin olmak için şu metinlerin `/en-us/` veya `/en/` ya da URL'nin herhangi bir yerinde başka bir dil yerel ayarının bulunup bulunmadığını denetleyin.
URL'lerinizde yoksa bu denetimi geçersiniz.

Varsa aşağıdaki hatayla karşılaşabilirsiniz.

![GitHub'da URL'lere ülke yerel ayarı eklendiğini gösteren yorumun ekran görüntüsü](../../translated_images/tr/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Bu sorunu düzeltmek için iş akışının işaretlediği dosya yolunu açıp URL'lerden ülke yerel ayarını kaldırmayı deneyin.

Ülke yerel ayarını kaldırıp değişikliklerinizi kaydedip gönderdiğinizde, değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz tamamdır.

Tebrikler! Katkınızla ilgili geri bildirimimizi en kısa sürede size ileteceğiz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->