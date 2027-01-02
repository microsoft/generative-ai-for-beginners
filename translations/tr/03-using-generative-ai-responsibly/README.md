# Üretken Yapay Zekâyı Sorumlu Bir Şekilde Kullanma

[![Üretken Yapay Zekâyı Sorumlu Bir Şekilde Kullanma](../../../translated_images/tr/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın_

Yapay zekâya ve özellikle üretken yapay zekâya kapılmak kolaydır; ancak onu nasıl sorumlu bir şekilde kullanacağınızı düşünmeniz gerekir. Çıktıların adil ve zararsız olmasını nasıl sağlayacağınız ve daha fazlası gibi konuları göz önünde bulundurmalısınız. Bu bölüm, bahsedilen konular hakkında bağlam sunmayı, neleri göz önünde bulundurmanız gerektiğini açıklamayı ve yapay zekâ kullanımınızı iyileştirmek için etkin adımlar atmanıza yardımcı olmayı amaçlamaktadır.

## Giriş

Bu derste şunları ele alacağız:

- Üretken yapay zekâ uygulamaları geliştirirken Sorumlu Yapay Zekâyı neden önceliklendirmeniz gerektiğini.
- Sorumlu Yapay Zekânın temel ilkelerini ve bunların Üretken Yapay Zekâyla nasıl ilişkili olduğunu.
- Bu Sorumlu Yapay Zekâ ilkelerini strateji ve araçlarla uygulamaya nasıl koyacağınızı.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları öğreneceksiniz:

- Üretken yapay zekâ uygulamaları geliştirirken Sorumlu Yapay Zekânın önemini.
- Üretken yapay zekâ uygulamaları geliştirirken Sorumlu Yapay Zekânın temel ilkelerini ne zaman düşünüp uygulamanız gerektiğini.
- Sorumlu Yapay Zekâ kavramını uygulamaya koymak için hangi araç ve stratejilerin mevcut olduğunu.

## Sorumlu Yapay Zekâ İlkeleri

Üretken Yapay Zekâ heyecanı hiç olmadığı kadar yüksek. Bu heyecan, bu alana pek çok yeni geliştirici, ilgi ve finansman kazandırdı. Üretken Yapay Zekâyı kullanarak ürünler ve şirketler geliştirmek isteyenler için bu son derece olumlu olsa da sorumlu bir şekilde ilerlememiz de önemlidir.

Bu kurs boyunca girişimimizi ve yapay zekâ eğitim ürünümüzü geliştirmeye odaklanıyoruz. Sorumlu Yapay Zekâ ilkelerini kullanacağız: Adalet, Kapsayıcılık, Güvenilirlik/Emniyet, Güvenlik ve Gizlilik, Şeffaflık ve Hesap Verebilirlik. Bu ilkeler aracılığıyla, Üretken Yapay Zekâyı ürünlerimizde kullanmamızla nasıl ilişkili olduklarını inceleyeceğiz.

## Sorumlu Yapay Zekâyı Neden Önceliklendirmelisiniz?

Bir ürün geliştirirken, kullanıcılarınızın yararını gözeterek insan odaklı bir yaklaşım benimsemek en iyi sonuçları verir.

Üretken Yapay Zekânın benzersiz yanı; kullanıcılara yararlı yanıtlar, bilgiler, rehberlik ve içerik oluşturma gücüdür. Bu, çok sayıda elle yapılan adıma gerek kalmadan gerçekleştirilebilir ve oldukça etkileyici sonuçlar sağlayabilir. Ne yazık ki uygun planlama ve stratejiler olmadan kullanıcılarınız, ürününüz ve bir bütün olarak toplum için zararlı sonuçlara da yol açabilir.

Bu potansiyel olarak zararlı sonuçların (bazılarına, hepsine değil,) göz atalım:

### Halüsinasyonlar

Halüsinasyonlar, bir LLM'nin tamamen anlamsız ya da diğer bilgi kaynaklarına dayanarak yanlış olduğunu bildiğimiz içerikler üretmesini tanımlamak için kullanılan bir terimdir.

Örneğin, girişimimiz için öğrencilerin bir modele tarihî sorular sorabilmesini sağlayan bir özellik geliştirdiğimizi düşünelim. Bir öğrenci şu soruyu soruyor `Who was the sole survivor of Titanic?`

Model, aşağıdaki gibi bir yanıt üretiyor:

!["Titanik'in tek kurtulanı kimdi?" diyen istem](../../../translated_images/tr/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Kaynak: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Bu yanıt son derece kendinden emin ve kapsamlı. Ne yazık ki yanlış. Çok az araştırma yapıldığında bile Titanik faciasından birden fazla kişinin kurtulduğu anlaşılır. Bu konuyu araştırmaya yeni başlayan bir öğrenci için bu yanıt, sorgulanmadan kabul edilecek ve gerçek olarak değerlendirilecek kadar ikna edici olabilir. Bunun sonucunda yapay zekâ sistemine duyulan güven azalabilir ve girişimimizin itibarı olumsuz etkilenebilir.

Herhangi bir LLM'nin yeni sürümlerinde halüsinasyonları azaltma konusunda performans iyileşmeleri gördük. Bu iyileşmelere rağmen, uygulama geliştiricileri ve kullanıcılar olarak bu sınırlamaların farkında olmaya devam etmeliyiz.

### Zararlı İçerik

Önceki bölümde, bir LLM'nin yanlış veya anlamsız yanıtlar üretmesini ele aldık. Farkında olmamız gereken bir diğer risk, modelin zararlı içerikle yanıt vermesidir.

Zararlı içerik şöyle tanımlanabilir:

- Kendine veya belirli gruplara zarar vermeye yönelik talimatlar vermek ya da bunu teşvik etmek.
- Nefret dolu veya aşağılayıcı içerik.
- Her türlü saldırı ya da şiddet eyleminin planlanmasına rehberlik etmek.
- Yasa dışı içeriğin nasıl bulunacağına veya yasa dışı eylemlerin nasıl gerçekleştirileceğine ilişkin talimatlar vermek.
- Cinsel açıdan açık içerik görüntülemek.

Girişimimizde, öğrencilerin bu tür içeriklerle karşılaşmasını önlemek için doğru araç ve stratejilere sahip olduğumuzdan emin olmak istiyoruz.

### Adaletin Sağlanamaması

Adalet, “bir yapay zekâ sisteminin önyargı ve ayrımcılıktan arınmış olmasını ve herkese adil ve eşit davranmasını sağlamak” olarak tanımlanır. Üretken Yapay Zekâ dünyasında, modelin çıktılarının marjinalleştirilmiş grupları dışlayan dünya görüşlerini pekiştirmemesini sağlamak istiyoruz.

Bu tür çıktılar, kullanıcılarımız için olumlu ürün deneyimleri oluşturmaya zarar vermekle kalmaz, topluma da daha fazla zarar verir. Uygulama geliştiricileri olarak, Üretken Yapay Zekâyla çözümler geliştirirken geniş ve çeşitli bir kullanıcı kitlesini daima göz önünde bulundurmalıyız.

## Üretken Yapay Zekâyı Sorumlu Bir Şekilde Kullanma

Sorumlu Üretken Yapay Zekânın önemini belirlediğimize göre, yapay zekâ çözümlerimizi sorumlu bir şekilde geliştirmek için atabileceğimiz 4 adıma bakalım:

![Azaltma Döngüsü](../../../translated_images/tr/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Olası Zararları Ölçme

Yazılım testlerinde, bir kullanıcının uygulamadaki beklenen eylemlerini test ederiz. Benzer şekilde, kullanıcıların büyük olasılıkla kullanacağı çeşitli istemleri test etmek, olası zararları ölçmenin iyi bir yoludur.

Girişimimiz bir eğitim ürünü geliştirdiği için eğitimle ilgili istemlerin listesini hazırlamak iyi olur. Bu liste belirli bir konuyu, tarihî gerçekleri ve öğrenci yaşamıyla ilgili istemleri kapsayabilir.

### Olası Zararları Azaltma

Artık modelin ve yanıtlarının yol açabileceği olası zararları önlemenin veya sınırlamanın yollarını bulma zamanı. Bunu 4 farklı katmanda ele alabiliriz:

![Azaltma Katmanları](../../../translated_images/tr/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Model**. Kullanım senaryosuna uygun modeli seçmek. GPT-4 gibi daha büyük ve karmaşık modeller, daha küçük ve belirli kullanım senaryolarında kullanıldıklarında zararlı içerik bakımından daha fazla risk oluşturabilir. Eğitim verilerinizi kullanarak ince ayar yapmak da zararlı içerik riskini azaltır.

- **Güvenlik Sistemi**. Güvenlik sistemi, zararı azaltmaya yardımcı olan, modeli sunan platformdaki araç ve yapılandırmalar bütünüdür. Azure OpenAI hizmetindeki içerik filtreleme sistemi buna örnektir. Sistemler ayrıca jailbreak saldırılarını ve botlardan gelen istekler gibi istenmeyen etkinlikleri de tespit etmelidir.

- **Metaistem**. Metaistemler ve dayanaklandırma, belirli davranışlara ve bilgilere göre modeli yönlendirmenin veya sınırlamanın yollarıdır. Model için belirli sınırlar tanımlamak üzere sistem girdileri kullanılabilir. Ayrıca, sistemin kapsamıyla veya alanıyla daha ilgili çıktılar sağlanabilir.

Ayrıca, Artırılmış Getirimli Üretim (RAG) gibi teknikler kullanılarak modelin yalnızca güvenilir kaynaklardan seçilmiş bilgileri alması sağlanabilir. Bu kursta ilerleyen bölümlerde [arama uygulamaları geliştirme](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Kullanıcı Deneyimi**. Son katmanda kullanıcı, uygulamamızın arayüzü üzerinden bir şekilde doğrudan modelle etkileşime girer. Bu sayede kullanıcıların modele gönderebileceği girdi türlerini ve kullanıcıya gösterilen metinleri veya görselleri sınırlamak için kullanıcı arayüzünü/kullanıcı deneyimini tasarlayabiliriz. Yapay zekâ uygulamasını kullanıma sunarken, Üretken Yapay Zekâ uygulamamızın neler yapıp neler yapamayacağı konusunda da şeffaf olmalıyız.

tamamen ayrılmış bir dersimiz var: [Yapay Zekâ Uygulamaları için Kullanıcı Deneyimi Tasarlama](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Modeli değerlendirme**. LLM'lerle çalışmak zorlayıcı olabilir; çünkü modelin hangi verilerle eğitildiğini her zaman kontrol edemeyiz. Buna rağmen modelin performansını ve çıktılarını daima değerlendirmeliyiz. Modelin doğruluğunu, benzerliğini, dayanaklandırılma düzeyini ve çıktının konuyla ilgisini ölçmek yine de önemlidir. Bu, paydaşlara ve kullanıcılara şeffaflık ve güven sunmaya yardımcı olur.

### Sorumlu bir Üretken Yapay Zekâ çözümünü işletme

Yapay zekâ uygulamalarınızın çevresinde operasyonel bir uygulama oluşturmak son aşamadır. Bu, tüm düzenleyici politikalara uyduğumuzdan emin olmak için girişimimizin Hukuk ve Güvenlik gibi diğer birimleriyle iş birliği yapmayı da içerir. Kullanıma sunmadan önce, kullanıcılarımızın zarar görmesinin önüne geçmek için dağıtım, olay yönetimi ve geri alma planları da oluşturmalıyız.

## Araçlar

Sorumlu Yapay Zekâ çözümleri geliştirme çalışmaları çok gibi görünse de gösterilen çabaya kesinlikle değer. Üretken Yapay Zekâ alanı büyüdükçe, geliştiricilerin sorumluluk ilkelerini iş akışlarına verimli bir şekilde entegre etmelerine yardımcı olacak daha fazla araç gelişecektir. Örneğin, [Azure AI İçerik Güvenliği](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) API isteği aracılığıyla zararlı içerik ve görselleri tespit etmeye yardımcı olabilir.

## Bilgi kontrolü

Yapay zekânın sorumlu kullanımını sağlamak için nelere dikkat etmelisiniz?

1. Yanıtın doğru olmasına.
1. Zararlı kullanıma ve yapay zekânın suç amaçlarıyla kullanılmamasına.
1. Yapay zekânın önyargı ve ayrımcılıktan arınmış olmasını sağlamaya.

A: 2 ve 3 doğru. Sorumlu Yapay Zekâ, zararlı etkileri ve önyargıları nasıl azaltacağınızı ve daha fazlasını düşünmenize yardımcı olur.

## 🚀 Meydan Okuma

Şunları okuyup bilgi edinin: [Azure AI İçerik Güvenliği](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) ve kullanımınız için neler benimseyebileceğinizi görün.

## Harika İş, Öğrenmeye Devam Edin

Bu dersi tamamladıktan sonra şuraya göz atın: [Üretken Yapay Zekâ Öğrenme koleksiyonu](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) Üretken Yapay Zekâ bilginizi geliştirmeye devam etmek için!

Üretken Yapay Zekâ konusunu ele alacağımız 4. Derse [göz atın: İstem Mühendisliğinin Temelleri](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->