# Katkıda Bulunma

Bu proje katkıları ve önerileri memnuniyetle karşılar. Çoğu katkı, katkınızın kullanım haklarına sahip olduğunuzu ve
bu hakları bize vermeyi kabul ettiğinizi belirten bir Katkıda Bulunan Lisans Sözleşmesini (CLA) imzalamanızı gerektirir.
Ayrıntılar için şu adresi ziyaret edin:
<https://cla.microsoft.com>.

> Önemli: Bu depodaki metinleri çevirirken lütfen makine çevirisi kullanmadığınızdan emin olun. Çevirileri topluluk aracılığıyla doğrulayacağız; bu nedenle lütfen yalnızca yetkin olduğunuz dillerdeki çeviriler için gönüllü olun.

Bir pull request gönderdiğinizde, bir CLA-bot otomatik olarak CLA sağlamanız gerekip gerekmediğini belirler
ve PR'ı uygun şekilde (ör. etiket, yorum) düzenler. Bot tarafından sağlanan
talimatları uygulamanız yeterlidir. CLA'mızı kullanan tüm depolarda bunu yalnızca bir kez yapmanız gerekir.

## Davranış Kuralları

Bu proje [Microsoft Açık Kaynak Davranış Kuralları](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)'nı benimsemiştir.
Daha fazla bilgi için [Davranış Kuralları SSS'sini](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) okuyun veya ek sorularınız ya da yorumlarınız için [opencode@microsoft.com](mailto:opencode@microsoft.com) adresiyle iletişime geçin.

## Sorunuz veya Sorununuz mu Var?

Genel destek soruları için lütfen GitHub sorunları açmayın; GitHub listesi özellik istekleri ve hata raporları için kullanılmalıdır. Böylece koddaki gerçek sorunları veya hataları daha kolay takip edebilir ve genel tartışmayı kodun kendisiyle ilgili tartışmalardan ayrı tutabiliriz.

## Yazım Hataları, Sorunlar, Hatalar ve Katkılar

Generative AI for Beginners deposunda herhangi bir değişiklik gönderirken lütfen bu önerilere uyun.

* Değişikliklerinizi yapmadan önce depoyu her zaman kendi hesabınıza fork edin
* Birden fazla değişikliği tek bir pull request'te birleştirmeyin. Örneğin, hata düzeltmelerini ve belgelere yönelik güncellemeleri ayrı PR'lar kullanarak gönderin
* Pull request'inizde birleştirme çakışmaları varsa, değişikliklerinizi yapmadan önce yerel main dalınızı ana depodakiyle eşleşecek şekilde güncellediğinizden emin olun
* Çeviri gönderiyorsanız, içerik için kısmi çevirileri kabul etmediğimizden çevrilen tüm dosyalar için tek bir PR oluşturun
* Yazım hatası veya belge düzeltmesi gönderiyorsanız, uygun durumlarda değişiklikleri tek bir PR'da birleştirebilirsiniz

## Editoryal kapsam ve üçüncü taraf ürünleri

Bu müfredat, Microsoft teknolojilerine ve satıcıdan bağımsız açık standartlara odaklanır. Katkılar açık bir eğitim amacına hizmet etmeli ve öncelikli olarak üçüncü taraf ticari bir ürünü, barındırılan hizmeti, model yönlendiricisini, SDK'yı, MCP sunucusunu veya satıcıya özgü başka bir teklifi tanıtmayı ya da öne çıkarmayı amaçlamamalıdır.

Açık kaynaklı yazılımlara ve üçüncü taraf bağımlılıklarına; açık bir standardı veya birlikte çalışabilirlik senaryosunu açıklamak için gerekli olduklarında, tarafsız biçimde sunulduklarında ve bir satıcının ürünü ya da barındırılan uç noktası merkez alınmadığında atıfta bulunulabilir. Önerdiğiniz katkı satıcıya özgü bir ürün veya hizmet içeriyorsa, pull request göndermeden önce bir sorun kaydı açın ve bakım sorumlusundan onay alın.

Katkıda bulunanlar, katkılarında atıfta bulunulan bir ürün veya hizmetle ilgili istihdam, sahiplik, sponsorluk veya diğer bağlantılarını açıklamalıdır. Desteklenmeyen fiyatlandırma, performans, güvenlik, gizlilik veya karşılaştırma iddialarına yer vermeyin. Çalıştırılabilir örnekler varsayılan olarak öğrenci verilerini iletmemeli veya harici bir üçüncü taraf hizmeti üzerinden herkese açık eylemler gerçekleştirmemelidir.

## Yazım İçin Genel Rehber

- Tüm URL'lerin fazladan boşluk olmadan köşeli parantez ve ardından parantez içine alındığından emin olun `[]()`.
- Tüm göreli bağlantıların (yani depodaki diğer dosya ve klasörlere giden bağlantıların) geçerli çalışma dizininde bulunan bir dosya veya klasörü belirten bir `./` ya da üst çalışma dizininde bulunan bir dosya veya klasörü belirten bir `../` ile başladığından emin olun.
- Tüm göreli bağlantıların (yani depodaki diğer dosya ve klasörlere giden bağlantıların) sonunda bir izleme kimliği (yani `?` veya `&` ardından `wt.mc_id=` veya `WT.mc_id=`) bulunduğundan emin olun.
- Aşağıdaki etki alanlarından _github.com, microsoft.com, visualstudio.com, aka.ms ve azure.com_ herhangi birine ait tüm URL'lerin sonunda bir izleme kimliği (yani `?` veya `&` ardından `wt.mc_id=` veya `WT.mc_id=`) bulunduğundan emin olun.
- Bağlantılarınızda ülkeye özgü yerel ayarların bulunmadığından emin olun (yani `/en-us/` veya `/en/`).
- Tüm görsellerin `./images` klasöründe saklandığından emin olun.
- Görsellerinize İngilizce karakterler, sayılar ve kısa çizgiler kullanarak açıklayıcı adlar verdiğinizden emin olun.

## GitHub İş Akışları

PDF dışa aktarma kurulumu ve TypeScript bağımlılıklarının bakımı için bkz.
[Depo araçları](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Bir pull request gönderdiğinizde, önceki kuralları doğrulamak için dört farklı iş akışı tetiklenir.
İş akışı denetimlerini geçmek için burada listelenen talimatları uygulamanız yeterlidir.

- [Bozuk Göreli Yolları Denetle](#check-broken-relative-paths)
- [Yollarda İzleme Bilgisi Bulunduğunu Denetle](#check-paths-have-tracking)
- [URL'lerde İzleme Bilgisi Bulunduğunu Denetle](#check-urls-have-tracking)
- [URL'lerde Yerel Ayar Bulunmadığını Denetle](#check-urls-dont-have-locale)

### Bozuk Göreli Yolları Denetle

Bu iş akışı, dosyalarınızdaki tüm göreli yolların çalıştığından emin olur.
Bu depo GitHub Pages'te yayımlandığından, her şeyi birbirine bağlayan bağlantıları yazarken kimseyi yanlış yere yönlendirmemeye çok dikkat etmeniz gerekir.

Bağlantılarınızın düzgün çalıştığından emin olmak için VS Code'u kullanarak kontrol etmeniz yeterlidir.

Örneğin, dosyalarınızdaki herhangi bir bağlantının üzerine geldiğinizde **ctrl + tıklama** tuşlarına basarak bağlantıyı izleyebileceğiniz belirtilir.

![VS Code bağlantıları izleme ekran görüntüsü](../../translated_images/tr/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Bir bağlantının üzerine gelindiğinde bağlantıyı izleme seçeneğini gösteren VS Code isteminin ekran görüntüsü.")

Bir bağlantıya tıklarsanız ve yerel ortamda çalışmıyorsa, iş akışı kesinlikle tetiklenir ve GitHub'da da çalışmaz.

Bu sorunu düzeltmek için bağlantıyı VS Code'un yardımıyla yazmayı deneyin.

`./` veya `../` yazdığınızda, VS Code yazdıklarınıza göre kullanılabilir seçenekler arasından seçim yapmanızı ister.

![VS Code göreli yol seçme ekran görüntüsü](../../translated_images/tr/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Açılır listeden göreli bir yol seçmek için gösterilen VS Code isteminin ekran görüntüsü.")

İstediğiniz dosya veya klasöre tıklayarak yolu izleyin; böylece yolunuzun bozuk olmadığından emin olabilirsiniz.

Doğru göreli yolu ekleyip değişikliklerinizi kaydedip gönderdikten sonra, değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz işleminiz tamamdır.

### Yollarda İzleme Bilgisi Bulunduğunu Denetle

Bu iş akışı, tüm göreli yollarda izleme bilgisi bulunduğundan emin olur.
Bu depo GitHub Pages'te yayımlandığından, farklı dosya ve klasörler arasındaki hareketi izlememiz gerekir.

Göreli yollarınızda izleme bilgisi bulunduğundan emin olmak için yolun sonunda şu metnin olup olmadığını kontrol etmeniz yeterlidir: `?wt.mc_id=`.
Göreli yollarınızın sonuna eklenmişse bu denetimi geçersiniz.

Aksi takdirde aşağıdaki hatayı alabilirsiniz.

![GitHub yol izleme bilgisi eksik denetimi yorumunun ekran görüntüsü](../../translated_images/tr/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Göreli yollarda izleme bilgisinin eksik olduğunu gösteren GitHub yorumunun ekran görüntüsü")

Bu sorunu düzeltmek için iş akışının vurguladığı dosya yolunu açıp göreli yolların sonuna izleme kimliğini eklemeyi deneyin.

İzleme kimliğini ekleyip değişikliklerinizi kaydedip gönderdikten sonra, değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz işleminiz tamamdır.

### URL'lerde İzleme Bilgisi Bulunduğunu Denetle

Bu iş akışı, tüm web URL'lerinde izleme bilgisi bulunduğundan emin olur.
Bu depo herkesin erişimine açık olduğundan, trafiğin nereden geldiğini bilmek için erişimi izlediğinizden emin olmanız gerekir.

URL'lerinizde izleme bilgisi bulunduğundan emin olmak için URL'nin sonunda şu metnin olup olmadığını kontrol etmeniz yeterlidir: `?wt.mc_id=`.
URL'lerinizin sonuna eklenmişse bu denetimi geçersiniz.

Aksi takdirde aşağıdaki hatayı alabilirsiniz.

![GitHub URL izleme bilgisi eksik denetimi yorumunun ekran görüntüsü](../../translated_images/tr/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "URL'lerde izleme bilgisinin eksik olduğunu gösteren GitHub yorumunun ekran görüntüsü")

Bu sorunu düzeltmek için iş akışının vurguladığı dosya yolunu açıp URL'lerin sonuna izleme kimliğini eklemeyi deneyin.

İzleme kimliğini ekleyip değişikliklerinizi kaydedip gönderdikten sonra, değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz işleminiz tamamdır.

### URL'lerde Yerel Ayar Bulunmadığını Denetle

Bu iş akışı, web URL'lerinde ülkeye özgü yerel ayarlar bulunmadığından emin olur.
Bu depo dünyanın her yerindeki herkesin erişimine açık olduğundan, URL'lere ülkenizin yerel ayarını eklemediğinizden emin olmanız gerekir.

URL'lerinizde ülke yerel ayarı bulunmadığından emin olmak için URL'nin herhangi bir yerinde şu metinlerin olup olmadığını kontrol etmeniz yeterlidir: `/en-us/` veya `/en/` ya da başka bir dil yerel ayarı.
URL'lerinizde bulunmuyorsa bu denetimi geçersiniz.

Aksi takdirde aşağıdaki hatayı alabilirsiniz.

![GitHub ülke yerel ayarı denetimi yorumunun ekran görüntüsü](../../translated_images/tr/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "URL'lere ülke yerel ayarının eklendiğini gösteren GitHub yorumunun ekran görüntüsü")

Bu sorunu düzeltmek için iş akışının vurguladığı dosya yolunu açıp URL'lerden ülke yerel ayarını kaldırmayı deneyin.

Ülke yerel ayarını kaldırıp değişikliklerinizi kaydedip gönderdikten sonra, değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz işleminiz tamamdır.

Tebrikler! Katkınızla ilgili geri bildirimimizi mümkün olan en kısa sürede size ileteceğiz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->