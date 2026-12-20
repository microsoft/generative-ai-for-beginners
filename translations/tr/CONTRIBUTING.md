# Katkıda Bulunma

Bu proje katkıları ve önerileri memnuniyetle karşılar. Çoğu katkı için
Katkıda Bulunan Lisans Sözleşmesi'ni kabul etmeniz (CLA) katkınızı kullanma hakkına sahip olduğunuzu beyan etmeniz
ve katkınızın kullanım haklarını bize fiilen vermeniz gerekir. Ayrıntılar için
<https://cla.microsoft.com>.

> Önemli: Bu depodaki metinleri çevirirken lütfen makine çevirisi kullanmayın. Çevirileri topluluk aracılığıyla doğrulayacağız. Bu nedenle lütfen yalnızca yetkin olduğunuz dillerdeki çeviriler için gönüllü olun.

Bir çekme isteği gönderdiğinizde CLA botu,
CLA sağlamanız gerekip gerekmediğini otomatik olarak belirler ve PR'ı uygun şekilde işaretler (ör. etiket, yorum). Botun verdiği
talimatları uygulamanız yeterlidir. CLA'yı kullanan tüm depolarda bunu yalnızca bir kez yapmanız gerekir.

## Davranış Kuralları

Bu proje, [Microsoft Açık Kaynak Davranış Kuralları'nı](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
benimsemiştir. Daha fazla bilgi için [Davranış Kuralları SSS'sini](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) okuyun veya [opencode@microsoft.com](mailto:opencode@microsoft.com) adresine ek soru ya da yorumlarınızı iletin.

## Sorunuz veya Sorununuz mu Var?

Genel destek soruları için lütfen GitHub'da sorun kaydı açmayın; GitHub listesini özellik istekleri ve hata raporları için kullanmalısınız. Böylece koddaki gerçek sorunları veya hataları daha kolay izleyebilir ve genel tartışmaları kodla ilgili tartışmalardan ayrı tutabiliriz.

## Yazım Hataları, Sorunlar, Hatalar ve Katkılar

Generative AI for Beginners deposunda herhangi bir değişiklik gönderirken lütfen şu önerileri uygulayın.

* Değişiklik yapmadan önce depoyu daima kendi hesabınıza çatallayın
* Birden fazla değişikliği tek bir çekme isteğinde birleştirmeyin. Örneğin, hata düzeltmelerini ve belge güncellemelerini ayrı PR'lar olarak gönderin
* Çekme isteğinizde birleştirme çakışmaları varsa, değişiklik yapmadan önce yerel main dalınızın ana depodaki main dalının bir kopyası olduğundan emin olun
* Çeviri gönderiyorsanız, tüm çevrilmiş dosyalar için tek bir PR oluşturun; içerik için kısmi çevirileri kabul etmiyoruz
* Yazım hatası veya belge düzeltmesi gönderiyorsanız, uygun olduğu durumlarda değişiklikleri tek bir PR'da birleştirebilirsiniz

## Editoryal Kapsam ve Üçüncü Taraf Ürünleri

Bu müfredat Microsoft teknolojilerine ve satıcıdan bağımsız açık standartlara odaklanır. Katkılar açık bir eğitim amacına hizmet etmeli ve öncelikli olarak üçüncü taraf bir ticari ürünü, barındırılan hizmeti, model yönlendiricisini, SDK'yı, MCP sunucusunu veya satıcıya özgü başka bir hizmeti tanıtmayı ya da tanıtımını yapmayı amaçlamamalıdır.

Açık kaynaklı yazılımlara ve üçüncü taraf bağımlılıklarına, açık bir standardı veya birlikte çalışabilirlik senaryosunu açıklamak için gerekli olduklarında, tarafsız biçimde sunulduklarında ve bir satıcının ürünü ya da barındırılan uç noktası odağa alınmadığında atıfta bulunulabilir. Önerdiğiniz katkı satıcıya özgü bir ürün veya hizmet içeriyorsa, çekme isteği göndermeden önce bir sorun kaydı açıp bakım sorumlularından onay alın.

Katkıda bulunanlar, katkılarında atıfta bulunulan bir ürün veya hizmetle ilgili istihdam, sahiplik, sponsorluk ya da diğer bağlantılarını açıklamalıdır. Desteklenmeyen fiyatlandırma, performans, güvenlik, gizlilik veya karşılaştırma iddialarına yer vermeyin. Çalıştırılabilir örnekler, varsayılan olarak öğrenenlerin verilerini aktarmamalı veya harici bir üçüncü taraf hizmeti aracılığıyla herkese açık işlemler gerçekleştirmemelidir.

## Yazım İçin Genel Yönergeler

- Tüm URL'leri, çevrelerinde veya içlerinde fazladan boşluk olmadan, köşeli parantezlerin ardından parantez gelecek şekilde yazdığınızdan emin olun `[]()`.
- Her göreli bağlantının (yani depodaki diğer dosyalara ve klasörlere giden bağlantıların) şununla başladığından `./` geçerli çalışma dizininde bulunan bir dosyaya veya klasöre işaret eden `../` veya üst çalışma dizininde bulunan bir dosyaya ya da klasöre işaret eden
- Her göreli bağlantının (yani depodaki diğer dosyalara ve klasörlere giden bağlantıların) bir izleme kimliği içerdiğinden (yani `?` veya `&` sonra `wt.mc_id=` ya da `WT.mc_id=`) sonunda bulunduğundan emin olun. Oluşturulan `translations/` dizine giden bağlantılar için izleme kimliği gerekmez, ancak yine de mevcut dosyalara işaret etmelidir.
- Aşağıdaki etki alanlarına ait tüm URL'lerin _github.com, microsoft.com, visualstudio.com, aka.ms ve azure.com_ bir izleme kimliği içerdiğinden (yani `?` veya `&` sonra `wt.mc_id=` ya da `WT.mc_id=`) sonunda bulunduğundan emin olun.
- Bağlantılarınızda ülkeye özgü yerel ayarların bulunmadığından emin olun (yani `/en-us/` veya `/en/`).
- Tüm görsellerin `./images` klasöründe saklandığından emin olun.
- Görsellerin dosya adlarında İngilizce karakterler, rakamlar ve kısa çizgiler kullanarak açıklayıcı adlar verdiğinizden emin olun.

## GitHub İş Akışları

PDF dışa aktarma ayarları ve TypeScript bağımlılıklarının bakımı hakkında bilgi için bkz.
[Depo araçları](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Bir çekme isteği gönderdiğinizde, önceki kuralları doğrulamak için dört farklı iş akışı tetiklenir.
İş akışı denetimlerini geçmek için burada listelenen talimatları uygulamanız yeterlidir.

- [Bozuk Göreli Yolları Denetle](#check-broken-relative-paths)
- [Yollarda İzleme Kimliği Bulunduğunu Denetle](#check-paths-have-tracking)
- [URL'lerde İzleme Kimliği Bulunduğunu Denetle](#check-urls-have-tracking)
- [URL'lerde Yerel Ayar Bulunmadığını Denetle](#check-urls-dont-have-locale)

### Bozuk Göreli Yolları Denetle

Bu iş akışı, dosyalarınızdaki tüm göreli yolların çalıştığından emin olur.
Bu depo GitHub Pages'te yayımlandığından, her şeyi birbirine bağlayan bağlantıları yazarken kimseyi yanlış yere yönlendirmemeye çok dikkat etmeniz gerekir.

Bağlantılarınızın düzgün çalıştığından emin olmak için VS Code'u kullanarak kontrol etmeniz yeterlidir.

Örneğin, dosyalarınızdaki herhangi bir bağlantının üzerine geldiğinizde, bağlantıyı izlemek için **ctrl + tıklama**

![VS Code bağlantı izleme ekran görüntüsü](../../translated_images/tr/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Bir bağlantıya tıklayıp bağlantı yerel olarak çalışmıyorsa, iş akışı da kesinlikle tetiklenir ve bağlantı GitHub'da çalışmaz.

Bu sorunu düzeltmek için bağlantıyı VS Code'un yardımıyla yazmayı deneyin.

Yazarken `./` veya `../` VS Code, yazdıklarınıza uygun seçenekler arasından seçim yapmanızı ister.

![VS Code göreli yol seçme ekran görüntüsü](../../translated_images/tr/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

İstediğiniz dosya veya klasöre tıklayarak yolu izleyin; böylece yolunuzun bozuk olmadığından emin olabilirsiniz.

Doğru göreli yolu ekledikten sonra değişikliklerinizi kaydedip gönderin; değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz, devam edebilirsiniz.

### Yollarda İzleme Kimliği Bulunduğunu Denetle

Bu iş akışı, oluşturulan `translations/` dizine giden bağlantılar hariç, göreli yolların izleme kimlikleri içerdiğinden emin olur. Bozuk yol denetimi bu çeviri hedeflerini doğrulamaya devam eder.
Bu depo GitHub Pages'te yayımlandığından, farklı dosya ve klasörler arasındaki geçişleri izlememiz gerekir.

Göreli yollarınızın izleme bilgisi içerdiğinden emin olmak için aşağıdaki metnin `?wt.mc_id=` yolun sonunda bulunduğunu kontrol edin.
Bu metin göreli yollarınızın sonuna eklenmişse bu denetimi geçersiniz.

Aksi takdirde aşağıdaki hatayla karşılaşabilirsiniz.

![GitHub denetiminde yollarda eksik izleme bilgisi yorumunun ekran görüntüsü](../../translated_images/tr/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Bu sorunu düzeltmek için iş akışının belirttiği dosya yolunu açıp izleme kimliğini göreli yolların sonuna eklemeyi deneyin.

İzleme kimliğini ekledikten sonra değişikliklerinizi kaydedip gönderin; değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz, devam edebilirsiniz.

### URL'lerde İzleme Kimliği Bulunduğunu Denetle

Bu iş akışı, tüm web URL'lerinin izleme bilgisi içerdiğinden emin olur.
Bu depo herkese açık olduğundan, trafiğin nereden geldiğini bilmek için erişimi izlediğinizden emin olmanız gerekir.

URL'lerinizin izleme bilgisi içerdiğinden emin olmak için aşağıdaki metnin `?wt.mc_id=` URL'nin sonunda bulunduğunu kontrol edin.
Bu metin URL'lerinizin sonuna eklenmişse bu denetimi geçersiniz.

Aksi takdirde aşağıdaki hatayla karşılaşabilirsiniz.

![GitHub denetiminde URL'lerde eksik izleme bilgisi yorumunun ekran görüntüsü](../../translated_images/tr/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Bu sorunu düzeltmek için iş akışının belirttiği dosya yolunu açıp izleme kimliğini URL'lerin sonuna eklemeyi deneyin.

İzleme kimliğini ekledikten sonra değişikliklerinizi kaydedip gönderin; değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz, devam edebilirsiniz.

### URL'lerde Yerel Ayar Bulunmadığını Denetle

Bu iş akışı, web URL'lerinde ülkeye özgü yerel ayar bulunmadığından emin olur.
Bu depo dünyanın her yerinden herkesin erişimine açık olduğundan, URL'lere ülkenize özgü yerel ayarı eklememeye dikkat etmeniz gerekir.

URL'lerinizde ülkeye özgü yerel ayar bulunmadığından emin olmak için aşağıdaki metnin `/en-us/` veya `/en/` ya da URL'nin herhangi bir yerinde başka bir dil yerel ayarının bulunup bulunmadığını kontrol edin.
URL'lerinizde bulunmuyorsa bu denetimi geçersiniz.

Aksi takdirde aşağıdaki hatayla karşılaşabilirsiniz.

![GitHub denetiminde URL'lere ülke yerel ayarının eklendiğini gösteren yorumun ekran görüntüsü](../../translated_images/tr/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Bu sorunu düzeltmek için iş akışının belirttiği dosya yolunu açıp URL'lerdeki ülke yerel ayarını kaldırmayı deneyin.

Ülke yerel ayarını kaldırdıktan sonra değişikliklerinizi kaydedip gönderin; değişikliklerinizi doğrulamak için iş akışı yeniden tetiklenir.
Denetimi geçerseniz, devam edebilirsiniz.

Tebrikler! Katkınızla ilgili geri bildirimle en kısa sürede size dönüş yapacağız.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->