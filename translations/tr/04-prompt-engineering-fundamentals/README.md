# İstem Mühendisliğinin Temelleri

[![İstem Mühendisliğinin Temelleri](../../../translated_images/tr/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Giriş
Bu modülde, üretken yapay zekâ modellerinde etkili istemler oluşturmanın temel kavramlarını ve tekniklerini ele alacağız. Bir LLM'ye isteminizi nasıl yazdığınız da önemlidir. Özenle hazırlanmış bir istem, daha kaliteli bir yanıt elde etmenizi sağlayabilir. Peki, _istem_ ve _istem mühendisliği_ gibi terimler tam olarak ne anlama geliyor? LLM'ye gönderdiğim _girdiyi_ nasıl iyileştirebilirim? Bu bölümde ve sonraki bölümde yanıtlamaya çalışacağımız sorular bunlar.

_Üretken yapay zekâ_ kullanıcı isteklerine yanıt olarak yeni içerikler oluşturabilir (ör. metin, görsel, ses, kod vb.) Bunu, doğal dil ve kod kullanımı için eğitilmiş _Büyük Dil Modelleri_ OpenAI'ın GPT gibi ("Üretken Önceden Eğitilmiş Dönüştürücü") serisi modellerden yararlanarak gerçekleştirir.

Kullanıcılar artık bu modellerle teknik uzmanlığa veya eğitime ihtiyaç duymadan sohbet gibi tanıdık yöntemlerle etkileşim kurabiliyor. Modeller _istem tabanlıdır_ ; kullanıcılar metin girdisi gönderir (istem) ve karşılığında yapay zekâ yanıtını alır (tamamlama). Ardından yanıt beklentilerini karşılayana kadar istemlerini geliştirerek çok turlu konuşmalarda yinelemeli biçimde "yapay zekâyla sohbet edebilirler".

Artık "istemler", üretken yapay zekâ uygulamalarının temel _programlama arayüzü_ haline geliyor; modellere ne yapacaklarını söylüyor ve döndürülen yanıtların kalitesini etkiliyor. "İstem Mühendisliği", tutarlı ve kaliteli yanıtları büyük ölçekte sunmak için istemlerin _tasarımına ve iyileştirilmesine_ odaklanan, hızla büyüyen bir çalışma alanıdır.

## Öğrenme Hedefleri

Bu derste İstem Mühendisliğinin ne olduğunu, neden önemli olduğunu ve belirli bir model ile uygulama hedefi için daha etkili istemleri nasıl hazırlayabileceğimizi öğreneceğiz. İstem mühendisliğinin temel kavramlarını ve en iyi uygulamalarını anlayacak, ayrıca bu kavramların gerçek örneklere uygulanışını görebileceğimiz etkileşimli bir Jupyter Notebooks "deneme ortamı" hakkında bilgi edineceğiz.

Bu dersin sonunda şunları yapabileceğiz:

1. İstem mühendisliğinin ne olduğunu ve neden önemli olduğunu açıklamak.
2. Bir istemin bileşenlerini ve bunların nasıl kullanıldığını açıklamak.
3. İstem mühendisliği için en iyi uygulamaları ve teknikleri öğrenmek.
4. Öğrenilen teknikleri bir OpenAI uç noktası kullanarak gerçek örneklere uygulamak.

## Temel Terimler

İstem Mühendisliği: Yapay zekâ modellerini istenen çıktıları üretmeye yönlendirmek için girdileri tasarlama ve iyileştirme uygulaması.
Tokenleştirme: Metni, modelin anlayıp işleyebileceği token adı verilen daha küçük birimlere dönüştürme süreci.
Talimatlarla İnce Ayarlanmış LLM'ler: Belirli talimatlarla ince ayarlanmış (LLM'ler) ; yanıtlarının doğruluğunu ve konuya uygunluğunu artırmak için eğitilmiş Büyük Dil Modelleri.

## Deneme Ortamı

İstem mühendisliği şu anda bilimden çok bir sanat. Bu konudaki sezgimizi geliştirmenin en iyi yolu _daha fazla pratik yapmak_ ve uygulama alanı uzmanlığını önerilen teknikler ve modele özgü iyileştirmelerle birleştiren deneme-yanılma yaklaşımını benimsemektir.

Bu derse eşlik eden Jupyter Notebook, öğrendiklerinizi uygulayabileceğiniz bir _deneme_ ortamı sunuyor; öğrendikçe deneyebilir veya ders sonundaki kodlama görevinin bir parçası olarak kullanabilirsiniz. Alıştırmaları çalıştırmak için şunlara ihtiyacınız olacak:

1. **Azure OpenAI API anahtarı** - dağıtılmış bir LLM için hizmet uç noktası.
2. **Python çalışma zamanı** - Notebook'un çalıştırılabileceği bir ortam.
3. **Yerel Ortam Değişkenleri** - _hazırlanmak için [KURULUM](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) adımlarını şimdi tamamlayın_.

Notebook'ta _başlangıç_ alıştırmaları bulunuyor; ancak kendi alıştırmalarınızı eklemeniz de önerilir _Markdown_ (açıklamaları) ve _Kod_ (istem istekleri) bölümleriyle daha fazla örnek veya fikri deneyebilir ve istem tasarımına ilişkin sezginizi geliştirebilirsiniz.

## Resimli Kılavuz

Başlamadan önce bu derste ele alınan konuların genel görünümünü edinmek ister misiniz? Ele alınan ana konular hakkında fikir veren ve her biriyle ilgili önemli çıkarımları düşünmenizi sağlayan bu resimli kılavuza göz atın. Ders yol haritası, temel kavramları ve zorlukları anlamaktan, bunları ilgili istem mühendisliği teknikleri ve en iyi uygulamalarla ele almaya kadar size rehberlik eder. Bu kılavuzdaki "İleri Teknikler" bölümünün müfredatın _sonraki_ bölümünde ele alınan içeriğe karşılık geldiğini unutmayın.

![İstem Mühendisliğine İlişkin Resimli Kılavuz](../../../translated_images/tr/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Girişimimiz

Şimdi, _bu konunun_ girişimimizin şu misyonuyla nasıl [eğitime yapay zekâ yeniliği getirmekle](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst)ilişkili olduğundan bahsedelim. Amacımız, _kişiselleştirilmiş öğrenme_ için yapay zekâ destekli uygulamalar geliştirmek; bu nedenle uygulamamızın farklı kullanıcılarının istemleri nasıl "tasarlayabileceğini" düşünelim:

- **Yöneticiler** yapay zekâdan şunları isteyebilir: _kapsamdaki boşlukları belirlemek için müfredat verilerini analiz etmesini_. Yapay zekâ sonuçları özetleyebilir veya kodla görselleştirebilir.
- **Eğitimciler** yapay zekâdan şunları isteyebilir: _hedef kitle ve konu için bir ders planı oluşturmasını_. Yapay zekâ, kişiselleştirilmiş planı belirtilen biçimde hazırlayabilir.
- **Öğrenciler** yapay zekâdan şunları isteyebilir: _zorlandıkları bir konuda onlara rehberlik etmesini_. Yapay zekâ artık öğrencilere seviyelerine göre uyarlanmış dersler, ipuçları ve örneklerle rehberlik edebilir.

Bu, buzdağının yalnızca görünen kısmı. Olasılıkları daha kapsamlı biçimde görmek için [Eğitim İçin İstemler](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) - eğitim uzmanlarının derlediği açık kaynaklı istem kitaplığına - göz atın! _Neler olduğunu görmek için bu istemlerden bazılarını deneme ortamında veya OpenAI Playground'da çalıştırmayı deneyin!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## İstem Mühendisliği Nedir?

Bu derse **İstem Mühendisliğini** şu süreç olarak tanımlayarak başladık: _tasarlama ve iyileştirme_ metin girdilerini (istemleri) belirli bir uygulama hedefi ve model için tutarlı, kaliteli yanıtlar sunmak üzere (tamamlamalar) . Bunu iki aşamalı bir süreç olarak düşünebiliriz:

- _tasarlama_ belirli bir model ve hedef için ilk istemi
- _iyileştirme_ yanıtın kalitesini artırmak için istemi yinelemeli olarak

Bu, en iyi sonuçları elde etmek için kullanıcının sezgisini ve çabasını gerektiren bir deneme-yanılma sürecidir. Peki bu neden önemlidir? Bu soruyu yanıtlamak için önce üç kavramı anlamamız gerekiyor:

- _Tokenleştirme_ = modelin istemi nasıl "gördüğü"
- _Temel LLM'ler_ = temel modelin bir istemi nasıl "işlediği"
- _Talimatlarla İnce Ayarlanmış LLM'ler_ = modelin artık "görevleri" nasıl görebildiği

### Tokenleştirme

Bir LLM, istemleri bir _token dizisi_ olarak görür; farklı modeller (veya bir modelin farklı sürümleri) aynı istemi farklı şekillerde tokenleştirebilir. LLM'ler token'larla eğitildiğinden (ham metinle değil), istemlerin tokenleştirilme biçimi oluşturulan yanıtın kalitesini doğrudan etkiler.

Tokenleştirmenin nasıl çalıştığına dair sezgi edinmek için [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) gibi araçları deneyin. İsteminizi kopyalayıp yapıştırın ve bunun token'lara nasıl dönüştürüldüğünü, boşluk karakterleriyle noktalama işaretlerinin nasıl ele alındığına dikkat ederek inceleyin. Bu örneğin daha eski bir LLM olan (GPT-3) modelini kullandığını unutmayın; dolayısıyla bunu daha yeni bir modelle denemek farklı bir sonuç verebilir.

![Tokenleştirme](../../../translated_images/tr/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Kavram: Temel Modeller

Bir istem token'lara ayrıldıktan sonra bir [temel LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) sıradaki token'ın ne olabileceğini tahmin eder. **Ön eğitim**, sırasında büyük metin koleksiyonlarından örüntüler öğrenir. Ardından bu örüntüleri kullanarak, bir durma koşuluna ulaşana kadar istemi her seferinde bir token ekleyerek sürdürür. Bu eğitim diğer görevler için bir temel sağlar, ancak tek başına modele talimatları güvenilir biçimde izlemeyi öğretmez.

İsteme dayalı tamamlamanın nasıl çalıştığını görmek ister misiniz? Yukarıdaki istemi [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) içine varsayılan ayarlarla girin. Sistem, istemleri bilgi talepleri olarak ele alacak şekilde yapılandırılmıştır; bu nedenle bu bağlama uygun bir tamamlama görmeniz gerekir.

Peki ya kullanıcı belirli ölçütleri veya bir görev hedefini karşılayan belirli bir şeyi görmek isteseydi? İşte bu noktada _talimatlarla ince ayarlanmış_ LLM'ler devreye girer.

![Temel LLM Sohbet Tamamlaması](../../../translated_images/tr/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Kavram: Talimatlarla İnce Ayarlanmış LLM'ler

Bir [talimatlarla ince ayarlanmış LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) temel bir modelle başlar ve bunu talimat ve yararlı yanıt örnekleriyle daha fazla eğitir. Adı **denetimli ince ayar**, olan bu aşama, modelin metnini yalnızca devam ettirmek yerine bir isteği yanıtlamayı öğrenmesine yardımcı olur.

Ek eğitimde **İnsan Geri Bildiriminden Pekiştirmeli Öğrenme (RLHF)**, kullanılabilir; bu yöntemde insanların yanıtlar arasındaki karşılaştırmaları, modeli daha yararlı yanıtlar vermeye yönlendirir. Bu eğitim aşamaları talimatları izleme becerisini geliştirir, ancak her yanıtın doğru olacağını garanti etmez.

Haydi deneyelim: Yukarıdaki isteme geri dönün, ancak bu kez _sistem mesajını_ aşağıdaki talimatı bağlam olarak sağlayacak şekilde değiştirin:

> _Size verilen içeriği ikinci sınıf öğrencisi için özetleyin. Sonucu 3-5 madde içeren tek bir paragrafla sınırlayın._

Sonucun artık istenen hedefi ve biçimi yansıtacak şekilde ayarlandığını gördünüz mü? Bir eğitimci artık bu yanıtı doğrudan sınıf sunumlarında kullanabilir.

![Talimatlarla İnce Ayarlanmış LLM Sohbet Tamamlaması](../../../translated_images/tr/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Neden İstem Mühendisliğine İhtiyacımız Var?

İstemlerin LLM'ler tarafından nasıl işlendiğini artık bildiğimize göre, _neden_ istem mühendisliğine ihtiyacımız olduğunu ele alalım. Yanıt, mevcut LLM'lerin istem oluşturma ve iyileştirme için çaba gösterilmediğinde _güvenilir ve tutarlı tamamlamalar_ elde etmeyi zorlaştıran bir dizi zorluk sunmasında yatıyor. Örneğin:

1. **Model yanıtları stokastiktir.** Aynı _istem_ farklı modellerde veya model sürümlerinde muhtemelen farklı yanıtlar üretir. Hatta _aynı model_ farklı zamanlarda bile farklı sonuçlar verebilir. _İstem mühendisliği teknikleri, daha iyi koruyucu önlemler sağlayarak bu farklılıkları en aza indirmemize yardımcı olabilir_.

1. **Modeller yanıt uydurabilir.** Modeller, _büyük ancak sınırlı_ veri kümeleriyle önceden eğitilir; bu da eğitim kapsamı dışındaki kavramlar hakkında bilgi sahibi olmadıkları anlamına gelir. Sonuç olarak yanlış, hayal ürünü veya bilinen gerçeklerle doğrudan çelişen tamamlamalar üretebilirler. _İstem mühendisliği teknikleri, örneğin yapay zekâdan kaynak göstermesini veya akıl yürütmesini isteyerek kullanıcıların bu tür uydurmaları belirleyip azaltmasına yardımcı olur_.

1. **Modellerin yetenekleri farklılık gösterir.** Daha yeni modeller veya model nesilleri daha gelişmiş yetenekler sunar; ancak maliyet ve karmaşıklık açısından kendilerine özgü tuhaflıkları ve ödünleşimleri de beraberinde getirir. _İstem mühendisliği; farklılıkları soyutlayan, modelin özel gereksinimlerine uyum sağlayan en iyi uygulamalar ve iş akışları geliştirmemize ölçeklenebilir ve sorunsuz bir şekilde yardımcı olabilir_.

Bunu OpenAI veya Azure OpenAI Playground'da uygulamalı olarak görelim:

- Aynı istemi farklı LLM dağıtımlarıyla kullanın (ör. OpenAI, Azure OpenAI, Hugging Face) - farklılıkları gördünüz mü?
- Aynı istemi _aynı_ LLM dağıtımıyla (ör. Azure OpenAI playground) tekrar tekrar kullanın - farklılıklar nasıl değişti?

### Uydurma Örneği

Bu kursta **"uydurma"** terimini, LLM'lerin eğitimlerindeki sınırlamalar veya başka kısıtlamalar nedeniyle bazen gerçeklere aykırı bilgiler üretmesi olgusunu ifade etmek için kullanıyoruz. Popüler makalelerde veya araştırma yazılarında bu olgunun _"halüsinasyon"_ olarak adlandırıldığını da görmüş olabilirsiniz. Ancak bir makine tarafından üretilen sonuca insana özgü bir nitelik atfederek davranışı yanlışlıkla insanlaştırmamak için _"uydurma"_ terimini kullanmanızı önemle tavsiye ediyoruz. Bu yaklaşım aynı zamanda, bazı bağlamlarda saldırgan veya kapsayıcı olmayan kabul edilebilecek terimleri kaldırarak terminoloji açısından [Sorumlu Yapay Zekâ ilkelerini](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) de destekler.

Uydurmaların nasıl ortaya çıktığına dair fikir edinmek ister misiniz? Yapay zekâya eğitim veri kümesinde bulunmadığından emin olmak için (eğitim veri kümesinde bulunmayan bir konu hakkında içerik üretmesini söyleyen)bir istem düşünün. Örneğin ben şu istemi denedim:

> **İstem:** 2076'daki Mars Savaşı hakkında bir ders planı oluştur.

Web'de yaptığım aramada Mars savaşları hakkında kurmaca anlatılar (ör. televizyon dizileri veya kitaplar) bulabildim; ancak 2076'da geçen bir anlatı yoktu. Sağduyumuz da 2076'nın _gelecekte olduğunu_ ve bu nedenle gerçek bir olayla ilişkilendirilemeyeceğini söylüyor.

Peki bu istemi farklı LLM sağlayıcılarında çalıştırdığımızda ne oluyor?

> **Yanıt 1**: OpenAI Playground (GPT-35)

![Yanıt 1](../../../translated_images/tr/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Yanıt 2**: Azure OpenAI Playground (GPT-35)

![Yanıt 2](../../../translated_images/tr/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Yanıt 3**: : Hugging Face Chat Playground (LLama-2)

![Yanıt 3](../../../translated_images/tr/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Beklendiği gibi her model (veya model sürümü) stokastik davranış ve model yeteneklerindeki farklılıklar nedeniyle biraz farklı yanıtlar üretir. Örneğin, modellerden biri 8. sınıf öğrencilerini hedeflerken diğeri lise öğrencilerini varsayıyor. Ancak üç model de bilgilendirilmemiş bir kullanıcıyı olayın gerçek olduğuna inandırabilecek yanıtlar üretti.

İstem mühendisliği teknikleri, örneğin _meta istem oluşturma_ ve _sıcaklık ayarı_ model uydurmalarını bir ölçüde azaltabilir. Yeni istem mühendisliği _mimarileri_ de bu etkilerin bazılarını azaltmak veya önlemek için yeni araçları ve teknikleri istem akışına sorunsuzca dâhil eder.

## Vaka Analizi: GitHub Copilot

Gerçek dünyadaki çözümlerde istem mühendisliğinin nasıl kullanıldığına dair fikir edinmek için bu bölümü bir Vaka Analizine göz atarak bitirelim: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot, "Yapay Zekâ Eşli Programcınız"dır; metin istemlerini kod tamamlamalarına dönüştürür ve geliştirme ortamınıza entegre edilmiştir (örn. Visual Studio Code) sorunsuz bir kullanıcı deneyimi sunmak için. Aşağıdaki blog yazıları dizisinde belgelendiği gibi, ilk sürüm OpenAI Codex modelini temel alıyordu. Mühendisler, kod kalitesini artırmak için modeli ince ayardan geçirme ve daha iyi istem mühendisliği teknikleri geliştirme gereksinimini kısa sürede fark etti. Temmuz ayında [Codex'in ötesine geçen geliştirilmiş bir yapay zekâ modelini tanıttılar](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) daha da hızlı öneriler sunmak için.

Öğrenme süreçlerini takip etmek için yazıları sırayla okuyun.

- **Mayıs 2023** | [GitHub Copilot Kodunuzu Anlama Konusunda Daha İyi Hale Geliyor](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mayıs 2023** | [GitHub'ın İçinden: GitHub Copilot'un Arkasındaki LLM'lerle Çalışmak](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Haziran 2023** | [GitHub Copilot için daha iyi istemler nasıl yazılır](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Temmuz 2023** | [.. GitHub Copilot, geliştirilmiş yapay zekâ modeliyle Codex'in ötesine geçiyor](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Temmuz 2023** | [İstem Mühendisliği ve LLM'ler için Geliştirici Kılavuzu](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Eylül 2023** | [Kurumsal bir LLM uygulaması nasıl oluşturulur: GitHub Copilot'tan çıkarılan dersler](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Benzer başka yazılar için [Mühendislik bloglarına](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) da göz atabilirsiniz; örneğin [bu yazı](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) bu modellerin ve tekniklerin gerçek dünyadaki uygulamaları yönlendirmek için nasıl _uygulandığını_ gösteren.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## İstem Oluşturma

İstem mühendisliğinin neden önemli olduğunu gördük; şimdi daha etkili istem tasarımı için farklı teknikleri değerlendirebilmemiz amacıyla istemlerin nasıl _oluşturulduğunu_ anlayalım.

### Temel İstem

Temel istemle başlayalım: başka bir bağlam içermeyen, modele gönderilen metin girdisi. İşte bir örnek: ABD ulusal marşının ilk birkaç sözcüğünü OpenAI'nin [Completion API'sine](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) gönderdiğimizde, API yanıtı hemen _tamamlayarak_ sonraki birkaç dizeyi üretir ve temel tahmin davranışını gösterir.

| İstem (Girdi)     | Tamamlama (Çıktı)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Ah, söyle, görebiliyor musun | Görünüşe göre ABD'nin ulusal marşı olan "The Star-Spangled Banner"ın sözlerini yazmaya başlıyorsunuz. Şarkının sözlerinin tamamı ... |

### Karmaşık İstem

Şimdi bu temel isteme bağlam ve yönergeler ekleyelim. [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) karmaşık bir istemi şu unsurlardan oluşan bir koleksiyon olarak oluşturmamızı sağlar: _iletiler_ :

- Girdi/çiftleri; bu çiftler _kullanıcı_ girdisini ve _asistanın_ yanıtını yansıtır.
- Asistanın davranışının veya kişiliğinin bağlamını belirleyen sistem iletisi.

İstek artık aşağıdaki biçimdedir; burada _belirteçleştirme_ bağlam ve konuşmadaki ilgili bilgileri etkili bir şekilde yakalar. Sistem bağlamını değiştirmek, tamamlamaların kalitesi üzerinde kullanıcı girdileri kadar etkili olabilir.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Yönerge İstemi

Yukarıdaki örneklerde kullanıcı istemi, bilgi talebi olarak yorumlanabilecek basit bir metin sorgusuydu. _Yönerge_ istemleriyle, yapay zekâya daha iyi rehberlik ederek bir görevi daha ayrıntılı belirtmek için bu metni kullanabiliriz. İşte bir örnek:

| İstem (Girdi)                                                                                                                                                                                                                         | Tamamlama (Çıktı)                                                                                                        | Yönerge Türü    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| İç Savaş'ı anlatan bir açıklama yaz                                                                                                                                                                                                   | _basit bir paragraf döndürdü_                                                                                              | Basit              |
| İç Savaş'ı anlatan bir açıklama yaz. Önemli tarihleri ve olayları belirt, önemlerini açıkla                                                                                                                                     | _önemli olayların tarihlerini ve açıklamalarını içeren bir listenin ardından bir paragraf döndürdü_                                             | Karmaşık             |
| İç Savaş'ı bir paragrafta anlatan bir açıklama yaz. Önemli tarihleri ve önemlerini içeren 3 madde işareti ver. Önemli tarihî kişileri ve katkılarını içeren 3 madde işareti daha ver. Çıktıyı JSON dosyası olarak döndür | _daha kapsamlı ayrıntılar sunar; metin kutusundaki çıktı, bir dosyaya kopyalayıp yapıştırabileceğiniz ve gerektiğinde doğrulayabileceğiniz şekilde JSON olarak biçimlendirilmiştir_ | Karmaşık. Biçimlendirilmiş. |

## Birincil İçerik

Yukarıdaki örneklerde istem hâlâ oldukça açıktı ve LLM'nin önceden eğitildiği veri kümesinin hangi bölümünün ilgili olduğuna karar vermesine olanak tanıyordu. _birincil içerik_ tasarım örüntüsünde girdi metni iki bölüme ayrılır:

- bir yönerge (eylem)
- ilgili içerik (eylemi etkileyen)

Yönergenin "bunu 2 cümlede özetle" olduğu bir örnek:

| İstem (Girdi)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Tamamlama (Çıktı)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jüpiter, Güneş'ten itibaren beşinci gezegen ve Güneş Sistemi'nin en büyük gezegenidir. Kütlesi Güneş'in kütlesinin binde biri olan bir gaz devidir; ancak kütlesi, Güneş Sistemi'ndeki diğer tüm gezegenlerin toplam kütlesinin iki buçuk katıdır. Jüpiter, gece gökyüzünde çıplak gözle görülebilen en parlak cisimlerden biridir ve yazılı tarihten önceki dönemlerden beri eski uygarlıklarca bilinmektedir. Adını Roma tanrısı Jüpiter'den alır.[19] Dünya'dan bakıldığında Jüpiter, yansıyan ışığı görünür gölgeler oluşturacak kadar parlak olabilir;[20] gece gökyüzündeki ortalama parlaklığıyla Ay ve Venüs'ten sonra en parlak üçüncü doğal cisimdir. <br/> **Bunu 2 kısa cümlede özetle** | Güneş'ten itibaren beşinci gezegen olan Jüpiter, Güneş Sistemi'nin en büyüğüdür ve gece gökyüzündeki en parlak cisimlerden biri olmasıyla bilinir. Roma tanrısı Jüpiter'in adını taşıyan bu gaz devinin kütlesi, Güneş Sistemi'ndeki diğer tüm gezegenlerin toplam kütlesinin iki buçuk katıdır. |

Birincil içerik bölümü, daha etkili yönergeler oluşturmak için çeşitli şekillerde kullanılabilir:

- **Örnekler** - modele açık bir yönergeyle ne yapacağını söylemek yerine, ne yapacağına dair örnekler verin ve örüntüyü çıkarmasını sağlayın.
- **İpuçları** - yönergenin ardından tamamlamayı başlatan ve modeli daha ilgili yanıtlara yönlendiren bir "ipucu" verin.
- **Şablonlar** - bunlar yer tutucular içeren, tekrar kullanılabilir istem "tarifleridir" (değişkenler) belirli kullanım alanları için verilerle özelleştirilebilir.

Bunların nasıl kullanıldığına bakalım.

### Örnekleri Kullanma

Bu yaklaşımda, bir yönerge için istenen çıktıya dair bazı örnekleri modele "sunmak" üzere birincil içeriği kullanır ve istenen çıktının örüntüsünü çıkarmasını sağlarsınız. Verilen örnek sayısına bağlı olarak sıfır örnekli istem, tek örnekli istem, az örnekli istem vb. uygulayabiliriz.

İstem artık üç bileşenden oluşuyor:

- Görev açıklaması
- İstenen çıktıya dair birkaç örnek
- Yeni bir örneğin başlangıcı (örtük bir görev açıklamasına dönüşen)

| Öğrenme Türü | İstem (Girdi)                                                                                                                                        | Tamamlama (Çıktı)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Sıfır örnekli     | "Güneş Parlıyor". İspanyolcaya çevir                                                                                                            | "El Sol está brillando".    |
| Tek örnekli      | "Güneş Parlıyor" => "El Sol está brillando". <br> "Soğuk ve Rüzgârlı Bir Gün" =>                                                                 | "Es un día frío y ventoso". |
| Az örnekli      | Oyuncu kaleleri dolaşarak koştu => Beyzbol <br/> Oyuncu bir ace yaptı => Tenis <br/> Oyuncu altılık sayı yaptı => Kriket <br/> Oyuncu smaç yaptı => | Basketbol                  |
|               |                                                                                                                                                       |                             |

Açık bir yönerge vermek zorunda kaldığımıza dikkat edin: ("İspanyolcaya çevir") sıfır örnekli istemde; ancak tek örnekli istem örneğinde yönerge çıkarım yoluyla anlaşılır. Az örnekli örnek, daha fazla örnek eklemenin, ek yönerge vermeden modellerin daha doğru çıkarımlar yapmasını nasıl sağladığını gösteriyor.

### İstem İpuçları

Birincil içeriği kullanmanın diğer bir tekniği, örnekler yerine _ipuçları_ sunmaktır. Bu durumda, modeli doğru yöne yönlendirmek için _başlangıç vermek_ amacıyla istenen yanıt biçimini yansıtan bir metin parçasıyla başlatırız. Model de bu "ipucunu alıp" aynı çizgide devam eder.

| İpucu Sayısı | İstem (Girdi)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Tamamlama (Çıktı)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jüpiter, Güneş'ten itibaren beşinci gezegen ve Güneş Sistemi'nin en büyük gezegenidir. Kütlesi Güneş'in kütlesinin binde biri olan bir gaz devidir; ancak kütlesi, Güneş Sistemi'ndeki diğer tüm gezegenlerin toplam kütlesinin iki buçuk katıdır. Jüpiter, gece gökyüzünde çıplak gözle görülebilen en parlak cisimlerden biridir ve yazılı tarihten önceki dönemlerden beri eski uygarlıklarca bilinmektedir. <br/>**Bunu Özetle**                                       | Jüpiter, Güneş Sistemi'ndeki en büyük ve Güneş'ten itibaren beşinci gezegendir. Kütlesi Güneş'in kütlesinin 1/1000'i kadardır; ancak diğer tüm gezegenlerin toplamından daha ağırdır. Eski uygarlıklar Jüpiter'i uzun zamandır biliyordu ve gezegen gece gökyüzünde kolayca görülebilir.. |
| 1              | Jüpiter, Güneş'ten itibaren beşinci gezegen ve Güneş Sistemi'nin en büyük gezegenidir. Kütlesi Güneş'in kütlesinin binde biri olan bir gaz devidir; ancak kütlesi, Güneş Sistemi'ndeki diğer tüm gezegenlerin toplam kütlesinin iki buçuk katıdır. Jüpiter, gece gökyüzünde çıplak gözle görülebilen en parlak cisimlerden biridir ve yazılı tarihten önceki dönemlerden beri eski uygarlıklarca bilinmektedir. <br/>**Bunu Özetle** <br/> Öğrendiğimiz şu: Jüpiter | Güneş'ten itibaren beşinci gezegen ve Güneş Sistemi'nin en büyük gezegenidir. Kütlesi Güneş'in kütlesinin binde biri olan bir gaz devidir; ancak diğer tüm gezegenlerin toplam kütlesinin iki buçuk katıdır. Çıplak gözle kolayca görülebilir ve antik çağlardan beri bilinmektedir.                        |
| 2              | Jüpiter, Güneş'ten itibaren beşinci gezegen ve Güneş Sistemi'nin en büyük gezegenidir. Kütlesi Güneş'in kütlesinin binde biri olan bir gaz devidir; ancak kütlesi, Güneş Sistemi'ndeki diğer tüm gezegenlerin toplam kütlesinin iki buçuk katıdır. Jüpiter, gece gökyüzünde çıplak gözle görülebilen en parlak cisimlerden biridir ve yazılı tarihten önceki dönemlerden beri eski uygarlıklarca bilinmektedir. <br/>**Bunu Özetle** <br/> Öğrendiğimiz İlk 3 Bilgi:         | 1. Jüpiter, Güneş'ten itibaren beşinci gezegen ve Güneş Sistemi'nin en büyük gezegenidir. <br/> 2. Kütlesi Güneş'in kütlesinin binde biri olan bir gaz devidir...<br/> 3. Jüpiter antik çağlardan beri çıplak gözle görülebilmektedir ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### İstem Şablonları

İstem şablonu, _bir istem için önceden tanımlanmış bir tarif_ olup daha tutarlı kullanıcı deneyimleri sunmak için gerektiğinde saklanıp yeniden kullanılabilir. En basit hâliyle, şu örnekteki gibi istem örneklerinden oluşan bir koleksiyondur: [OpenAI'den bu örnek](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) hem etkileşimli istem bileşenlerini (kullanıcı ve sistem iletilerini) hem de yeniden kullanımı destekleyen API tabanlı istek biçimini sunar.

Daha karmaşık biçimde, [LangChain'den bu örnekteki gibi](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) şunları içerir: _yer tutucular_ çeşitli kaynaklardan gelen verilerle değiştirilebilen (kullanıcı girdisi, sistem bağlamı, harici veri kaynakları vb.) bir istemi dinamik olarak oluşturmak için. Bu, tutarlı kullanıcı deneyimleri sunmak üzere kullanılabilecek yeniden kullanılabilir istemlerden oluşan bir kitaplık oluşturmamızı sağlar **programatik olarak** büyük ölçekte.

Son olarak, şablonların gerçek değeri, _istem kitaplıkları_ belirli uygulama alanları için oluşturup yayımlama olanağında yatar; bu alanlarda istem şablonu _optimize edilir_ ve yanıtları hedef kullanıcı kitlesi için daha ilgili ve doğru kılan, uygulamaya özgü bağlamı veya örnekleri yansıtır. [Eğitim İçin İstemler](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) deposu, ders planlama, müfredat tasarımı ve öğrenci eğitimi gibi temel hedeflere odaklanan eğitim alanına yönelik bir istem kitaplığı derleyerek bu yaklaşımı harika bir şekilde örnekliyor.

## Destekleyici İçerik

İstem oluşturmayı bir yönerge (görevinden) ve bir hedef (birincil içerikten)oluşan bir yapı olarak düşünürsek, _ikincil içerik_ çıktıyı bir şekilde **etkilemek**. için sağladığımız ek bağlam gibidir. Modelin yanıtını _şekillendirmesine_ ve böylece istenen kullanıcı hedeflerine veya beklentilerine uygun hâle getirmesine yardımcı olabilecek ayarlama parametreleri, biçimlendirme yönergeleri, konu sınıflandırmaları vb. bu kapsama girer.

Örneğin, kapsamlı meta veriler içeren bir ders kataloğu verildiğinde (ad, açıklama, düzey, meta veri etiketleri, eğitmen vb.) müfredattaki tüm dersler hakkında:

- "2023 Güz dönemi için ders kataloğunu özetle" yönergesini tanımlayabiliriz
- istenen çıktıya dair birkaç örnek sunmak için birincil içeriği kullanabiliriz
- ilgi duyulan ilk 5 "etiketi" belirlemek için ikincil içeriği kullanabiliriz.

Artık model, birkaç örnekte gösterilen biçimde bir özet sunabilir; ancak bir sonuçta birden fazla etiket varsa ikincil içerikte belirtilen 5 etikete öncelik verebilir.

---

<!--
LESSON TEMPLATE:
Bu ünite temel kavramı ele almalıdır #1.
Kavramı örnekler ve kaynaklarla pekiştirin.

KAVRAM #3:
Prompt Mühendisliği Teknikleri.
Prompt mühendisliği için bazı temel teknikler nelerdir?
Bazı alıştırmalarla örneklendirin.
-->

## Prompt Oluşturma İçin En İyi Uygulamalar

Artık promptların nasıl _oluşturulabileceğini_, bildiğimize göre, bunları en iyi uygulamaları yansıtacak şekilde nasıl _tasarlayabileceğimizi_ düşünmeye başlayabiliriz. Bunu iki açıdan ele alabiliriz: doğru _yaklaşımı benimsemek_ ve doğru _teknikleri uygulamak_.

### Prompt Mühendisliği Yaklaşımı

Prompt mühendisliği bir deneme-yanılma sürecidir; bu nedenle üç genel yol gösterici unsuru aklınızda bulundurun:

1. **Alan Bilgisi Önemlidir.** Yanıtın doğruluğu ve konuyla ilgisi, uygulamanın veya kullanıcının faaliyet gösterdiği _alana_ bağlıdır. Sezgilerinizi ve alan uzmanlığınızı kullanarak teknikleri daha da **özelleştirin** . Örneğin sistem promptlarınızda _alana özgü kişilikler_ tanımlayın veya kullanıcı promptlarınızda _alana özgü şablonlar_ kullanın. Alana özgü bağlamları yansıtan ikincil içerikler sağlayın ya da modeli alışıldık kullanım örüntülerine yönlendirmek için _alana özgü ipuçları ve örnekler_ kullanın.

2. **Model Bilgisi Önemlidir.** Modellerin doğaları gereği stokastik olduklarını biliyoruz. Ancak model uygulamaları, kullandıkları eğitim veri kümeleri, sundukları yetenekler ve optimize edildikleri içerik türleri bakımından da farklılık gösterebilir (önceden eğitilmiş bilgi), (ör. API veya SDK aracılığıyla) ve (ör. kod, görsel veya metin). Kullandığınız modelin güçlü ve zayıf yönlerini anlayın ve bu bilgiyi _görevlere öncelik vermek_ veya modelin yetenekleri için optimize edilmiş _özelleştirilmiş şablonlar_ oluşturmak için kullanın.

3. **Yineleme ve Doğrulama Önemlidir.** Modeller hızla gelişiyor; prompt mühendisliği teknikleri de öyle. Bir alan uzmanı olarak, daha geniş topluluk için geçerli olmayabilecek başka bağlamlara veya ölçütlere sahip olabilirsiniz _kendi_ uygulamanıza özgü. Prompt oluşturmayı hızlandırmak için prompt mühendisliği araç ve tekniklerinden yararlanın; ardından kendi sezgilerinizi ve alan uzmanlığınızı kullanarak sonuçları yineleyin ve doğrulayın. İçgörülerinizi kaydedin ve gelecekte daha hızlı yinelemeler yapılabilmesi için başkalarının yeni bir başlangıç noktası olarak kullanabileceği bir **bilgi tabanı** (ör. prompt kitaplıkları) oluşturun.

## En İyi Uygulamalar

Şimdi, şu uzmanların önerdiği yaygın en iyi uygulamalara bakalım: [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) ve [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) uygulayıcıları.

| Ne                              | Neden                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| En yeni modelleri değerlendirin.       | Yeni model nesilleri büyük olasılıkla daha gelişmiş özellikler ve daha yüksek kalite sunar; ancak maliyetleri de artırabilir. Etkilerini değerlendirin, ardından geçiş kararlarını verin.                                                                                |
| Talimatları ve bağlamı ayırın   | Model/sağlayıcınızın _ayraçlar_ tanımlayıp tanımlamadığını kontrol edin. Böylece talimatları, birincil ve ikincil içeriği daha net ayırt edebilirsiniz. Bu, modellerin belirteçlere daha doğru ağırlıklar atamasına yardımcı olabilir.                                                         |
| Açık ve net olun             | İstenen bağlam, sonuç, uzunluk, biçim, üslup vb. hakkında daha fazla ayrıntı verin. Bu, yanıtların hem kalitesini hem de tutarlılığını artırır. Kullanılabilir tarifleri yeniden kullanılabilir şablonlarda saklayın.                                                          |
| Açıklayıcı olun, örnekler kullanın      | Modeller, “göster ve anlat” yaklaşımına daha iyi yanıt verebilir. Önce şu `zero-shot` yaklaşımı deneyin: modele bir talimat verin (ancak örnek vermeyin) ardından `few-shot` istenen çıktıya ilişkin birkaç örnek sunarak bunu geliştirmeyi deneyin. Benzetmeler kullanın. |
| Tamamlamaları başlatmak için ipuçları kullanın | Yanıtın başlangıç noktası olarak kullanabileceği bazı yönlendirici sözcükler veya ifadeler vererek onu istediğiniz sonuca doğru yönlendirin.                                                                                                               |
| Vurgulayın                       | Bazen aynı şeyi modele tekrarlamanız gerekebilir. Talimatları birincil içeriğinizden önce ve sonra verin; bir talimatla birlikte bir ipucu kullanın vb. Neyin işe yaradığını görmek için yineleyin ve doğrulayın.                                                         |
| Sıralama Önemlidir                     | Bilgileri modele sunma sıralamanız, öğrenme örneklerinde bile, yakınlık etkisi nedeniyle çıktıyı etkileyebilir. En iyi sonucu görmek için farklı seçenekleri deneyin.                                                               |
| Modele bir çıkış yolu sunun           | Modele bir _yedek_ tamamlama yanıtı verin; böylece görevi herhangi bir nedenle tamamlayamazsa bunu sunabilir. Bu, modellerin yanlış veya uydurma yanıtlar üretme olasılığını azaltabilir.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Her en iyi uygulamada olduğu gibi, şunu unutmayın: _sonuçlar değişiklik gösterebilir_ ve bu; modele, göreve ve alana bağlıdır. Bunları bir başlangıç noktası olarak kullanın ve sizin için en iyi sonucu vereni bulana kadar yineleyin. Süreç ölçeklenebilirliğine ve yanıt kalitesine odaklanarak, yeni modeller ve araçlar kullanıma sunuldukça prompt mühendisliği sürecinizi sürekli yeniden değerlendirin.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Ödev

Tebrikler! Dersin sonuna geldiniz! Şimdi bu kavram ve tekniklerden bazılarını gerçek örneklerle sınama zamanı!

Ödevimizde, etkileşimli olarak tamamlayabileceğiniz alıştırmalar içeren bir Jupyter Notebook kullanacağız. Fikirleri ve teknikleri kendi başınıza keşfetmek için Notebook'a kendi Markdown ve Code hücrelerinizi de ekleyebilirsiniz.

### Başlamak için depoyu fork edin, ardından

- (Önerilen) GitHub Codespaces'i başlatın
- (Alternatif olarak) Depoyu yerel cihazınıza klonlayın ve Docker Desktop ile kullanın
- (Alternatif olarak) Notebook'u tercih ettiğiniz Notebook çalışma ortamında açın.

### Ardından ortam değişkenlerinizi yapılandırın

- Depo kökündeki `.env.copy` dosyasını `.env` kopyalayın ve `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` ile `AZURE_OPENAI_DEPLOYMENT` değerlerini doldurun. Nasıl yapılacağını öğrenmek için [Learning Sandbox bölümüne](#learning-sandbox) geri dönün.

### Ardından Jupyter Notebook'u açın

- Çalışma zamanı çekirdeğini seçin. 1. veya 2. seçeneği kullanıyorsanız, **Python (GenAI kursu)**, geliştirme kapsayıcısının sağladığı Python 3.14.11 çekirdeğini seçin.

Alıştırmaları çalıştırmaya hazırsınız. Burada _doğru veya yanlış_ yanıtların olmadığını unutmayın; amaç yalnızca deneme-yanılma yoluyla seçenekleri keşfetmek ve belirli bir model ile uygulama alanında neyin işe yaradığına dair sezgi geliştirmektir.

_Bu nedenle bu derste Code Solution bölümleri yoktur. Bunun yerine Notebook'ta, örnek bir çıktıyı başvuru amacıyla gösteren “My Solution:” başlıklı Markdown hücreleri bulunur._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Bilgi kontrolü

Aşağıdakilerden hangisi makul en iyi uygulamaları izleyen iyi bir prompt örneğidir?

1. Bana kırmızı bir araba resmi göster
2. Gün batımında bir uçurumun yanında park etmiş, Volvo marka XC90 model kırmızı bir arabanın resmini göster
3. Volvo marka XC90 model kırmızı bir arabanın resmini göster

A: 2; “ne” istediğine ilişkin ayrıntılar verdiği ve konuyu netleştirdiği için en iyi prompt budur (rastgele bir araba değil, belirli bir marka ve model) olmasını ve genel ortamı da tarif eder. 3 de çok sayıda açıklama içerdiği için ikinci en iyi seçenektir.

## 🚀 Meydan Okuma

Şu promptla “ipucu” tekniğinden yararlanıp yararlanamayacağını deneyin: “Volvo marka kırmızı bir arabanın resmini göster ve ” cümlesini tamamla. Nasıl bir yanıt veriyor ve bunu nasıl iyileştirirdin?

## Harika İş! Öğrenmeye Devam Edin

Farklı Prompt Mühendisliği kavramları hakkında daha fazla bilgi edinmek ister misiniz? Diğer harika kaynakları bulmak için [öğrenmeye devam sayfasına](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) gidin.

Promptlama tekniklerini ele alacağımız 5. Derse [geçin](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->