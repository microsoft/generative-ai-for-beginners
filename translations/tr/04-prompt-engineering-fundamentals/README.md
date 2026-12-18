# İstem Mühendisliğinin Temelleri

[![İstem Mühendisliğinin Temelleri](../../../translated_images/tr/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Giriş
Bu modül, üretken yapay zekâ modellerinde etkili istemler oluşturmanın temel kavramlarını ve tekniklerini ele alır. Bir LLM'ye isteminizi nasıl yazdığınız da önemlidir. Özenle hazırlanmış bir istem, daha kaliteli bir yanıt sağlayabilir. Peki, tam olarak _istem_ ve _istem mühendisliği_ gibi terimler ne anlama geliyor? LLM'ye gönderdiğim istem _girdisini_ nasıl iyileştirebilirim? Bu bölümde ve sonraki bölümde yanıtlamaya çalışacağımız sorular bunlar.

_Üretken yapay zekâ_ kullanıcı isteklerine yanıt olarak yeni içerikler oluşturabilir (ör. metin, görsel, ses, kod vb.) Bunu, _Büyük Dil Modelleri_ OpenAI'ın GPT ("Üretken Önceden Eğitilmiş Dönüştürücü") serisi gibi, doğal dil ve kod kullanımı için eğitilmiş modeller aracılığıyla gerçekleştirir.

Kullanıcılar artık bu modellerle herhangi bir teknik uzmanlık ya da eğitim gerekmeksizin sohbet gibi tanıdık yöntemlerle etkileşim kurabiliyor. Bu modeller _istem tabanlıdır_ - kullanıcılar bir metin girdisi, yani bir (istem) gönderir ve yapay zekâ yanıtını, yani bir (tamamlama)alır. Ardından, yanıt beklentilerini karşılayana kadar istemlerini iyileştirerek çok turlu konuşmalarda "yapay zekâyla sohbet edebilirler".

Artık "istemler", üretken yapay zekâ uygulamaları için başlıca _programlama arayüzü_ haline geliyor; modellere ne yapacaklarını söylüyor ve döndürülen yanıtların kalitesini etkiliyor. "İstem Mühendisliği", tutarlı ve kaliteli yanıtları büyük ölçekte sunmak için istemlerin _tasarımına ve iyileştirilmesine_ odaklanan, hızla büyüyen bir çalışma alanıdır.

## Öğrenme Hedefleri

Bu derste İstem Mühendisliğinin ne olduğunu, neden önemli olduğunu ve belirli bir model ile uygulama hedefi için nasıl daha etkili istemler oluşturabileceğimizi öğreneceğiz. İstem mühendisliğinin temel kavramlarını ve en iyi uygulamalarını anlayacak, ayrıca bu kavramların gerçek örneklere uygulanışını görebileceğimiz etkileşimli bir Jupyter Notebooks "kum havuzu" ortamını tanıyacağız.

Bu dersin sonunda şunları yapabileceğiz:

1. İstem mühendisliğinin ne olduğunu ve neden önemli olduğunu açıklamak.
2. Bir istemin bileşenlerini ve bunların nasıl kullanıldığını açıklamak.
3. İstem mühendisliğinde en iyi uygulamaları ve teknikleri öğrenmek.
4. Öğrenilen teknikleri bir OpenAI uç noktası kullanarak gerçek örneklere uygulamak.

## Temel Terimler

İstem Mühendisliği: Yapay zekâ modellerini istenen çıktıları üretmeye yönlendirmek için girdileri tasarlama ve iyileştirme uygulaması.
Tokenleştirme: Metni, modelin anlayıp işleyebileceği token adı verilen daha küçük birimlere dönüştürme süreci.
Talimatlarla İnce Ayar Yapılmış LLM'ler: (LLM'ler) yanıtlarının doğruluğunu ve uygunluğunu artırmak için belirli talimatlarla ince ayar yapılmış Büyük Dil Modelleridir.

## Deneme Ortamı

İstem mühendisliği şu anda bilimden çok bir sanattır. Bu konudaki sezgimizi geliştirmenin en iyi yolu _daha çok pratik yapmak_ ve uygulama alanı uzmanlığını önerilen teknikler ve modele özgü optimizasyonlarla birleştiren deneme-yanılma yaklaşımını benimsemektir.

Bu derse eşlik eden Jupyter Notebook, öğrendiklerinizi denerken veya sonundaki kodlama alıştırmasının bir parçası olarak kullanabileceğiniz bir _deneme_ ortamı sunar. Alıştırmaları çalıştırmak için şunlara ihtiyacınız olacak:

1. **Bir Azure OpenAI API anahtarı** - dağıtılmış bir LLM'nin hizmet uç noktası.
2. **Bir Python çalışma zamanı** - Notebook'un çalıştırılabileceği.
3. **Yerel Ortam Değişkenleri** - _hazırlanmak için şimdi [KURULUM](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) adımlarını tamamlayın_.

Notebook'ta _başlangıç_ alıştırmaları bulunur; ancak kendi alıştırmalarınızı eklemeniz de önerilir _Markdown_ (açıklaması) ve _Kod_ (istem istekleri) bölümlerinde daha fazla örnek veya fikri deneyebilir, istem tasarımı konusundaki sezginizi geliştirebilirsiniz.

## Resimli Kılavuz

Başlamadan önce bu dersin genel kapsamını görmek ister misiniz? Ele alınan ana konuları ve her birinden çıkarılacak önemli dersleri özetleyen bu resimli kılavuza göz atın. Dersin yol haritası, temel kavramları ve zorlukları anlamaktan bunları ilgili istem mühendisliği teknikleri ve en iyi uygulamalarla ele almaya kadar uzanıyor. Bu kılavuzdaki "İleri Teknikler" bölümünün bu müfredatın _sonraki_ bölümünde ele alınan içeriğe karşılık geldiğini unutmayın.

![İstem Mühendisliğine İlişkin Resimli Kılavuz](../../../translated_images/tr/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Girişimimiz

Şimdi, _bu konunun_ şu girişim misyonumuzla nasıl [eğitime yapay zekâ yeniliği getirme](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst)ilişkili olduğundan söz edelim. Amacımız, yapay zekâ destekli _kişiselleştirilmiş öğrenme_ uygulamaları geliştirmek; öyleyse uygulamamızın farklı kullanıcılarının istemleri nasıl "tasarlayabileceğini" düşünelim:

- **Yöneticiler** yapay zekâdan şunları yapmasını isteyebilir: _kapsam eksiklerini belirlemek için müfredat verilerini analiz etmesini_. Yapay zekâ sonuçları özetleyebilir veya kodla görselleştirebilir.
- **Eğitimciler** yapay zekâdan şunları yapmasını isteyebilir: _belirli bir hedef kitle ve konu için ders planı oluşturmasını_. Yapay zekâ, kişiselleştirilmiş planı belirtilen bir biçimde hazırlayabilir.
- **Öğrenciler** yapay zekâdan şunları yapmasını isteyebilir: _zorlandıkları bir konuda onlara rehberlik etmesini_. Yapay zekâ artık öğrencilere seviyelerine göre uyarlanmış dersler, ipuçları ve örneklerle yol gösterebilir.

Bu, buzdağının yalnızca görünen kısmı. Olanaklar hakkında daha geniş bir fikir edinmek için [Eğitim İçin İstemler](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) eğitim uzmanlarının derlediği açık kaynaklı istem kitaplığına göz atın! _Bu istemlerden bazılarını deneme ortamında veya OpenAI Playground'da çalıştırıp neler olduğunu görün!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## İstem Mühendisliği Nedir?

Bu derse **İstem Mühendisliğini** şu süreç olarak tanımlayarak başladık: _tasarlama ve iyileştirme_ metin girdilerinin (istemlerin) belirli bir uygulama hedefi ve model için tutarlı ve kaliteli yanıtlar (tamamlamaları) üretmesini sağlamak. Bunu iki aşamalı bir süreç olarak düşünebiliriz:

- _tasarlama_ belirli bir model ve hedef için ilk istemi
- _iyileştirme_ yanıtın kalitesini artırmak için istemi yinelemeli olarak

Bu, en iyi sonuçları elde etmek için kullanıcının sezgisini ve çabasını gerektiren bir deneme-yanılma sürecidir. Peki neden önemli? Bu soruyu yanıtlamak için önce üç kavramı anlamamız gerekiyor:

- _Tokenleştirme_ = modelin istemi "nasıl gördüğü"
- _Temel LLM'ler_ = temel modelin istemi "nasıl işlediği"
- _Talimatlarla İnce Ayar Yapılmış LLM'ler_ = modelin artık "görevleri" nasıl görebildiği

### Tokenleştirme

Bir LLM, istemleri bir _token dizisi_ olarak görür; farklı modeller (veya bir modelin sürümleri) aynı istemi farklı şekillerde tokenleştirebilir. LLM'ler token'lar üzerinde eğitildiğinden (ham metin üzerinde değil), istemlerin tokenleştirilme biçimi oluşturulan yanıtın kalitesini doğrudan etkiler.

Tokenleştirmenin nasıl çalıştığı konusunda sezgi kazanmak için [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) gibi araçları deneyin. İsteminizi kopyalayıp yapıştırın ve boşluk karakterleriyle noktalama işaretlerinin nasıl ele alındığına dikkat ederek token'lara nasıl dönüştürüldüğünü görün. Bu örneğin daha eski bir LLM olan (GPT-3) ile gösterildiğini unutmayın; daha yeni bir modelde denediğinizde farklı bir sonuç elde edebilirsiniz.

![Tokenleştirme](../../../translated_images/tr/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Kavram: Temel Modeller

Bir istem token'lara dönüştürüldükten sonra, ["Temel LLM"nin](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (veya temel modelin) başlıca işlevi, dizideki sonraki token'ı tahmin etmektir. LLM'ler devasa metin veri kümeleri üzerinde eğitildiklerinden token'lar arasındaki istatistiksel ilişkileri iyi kavrar ve bu tahmini belli bir güvenle yapabilirler. Ancak istemdeki sözcüklerin veya token'ın _anlamını_ anlamazlar; yalnızca bir örüntü görür ve sıradaki tahminiyle bunu "tamamlarlar". Kullanıcı müdahale edene veya önceden belirlenmiş bir koşul oluşana kadar diziyi tahmin etmeyi sürdürebilirler.

İstem tabanlı tamamlamanın nasıl çalıştığını görmek ister misiniz? Yukarıdaki istemi [Microsoft Foundry oyun alanına](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) varsayılan ayarlarla girin. Sistem, istemleri bilgi talepleri olarak ele alacak şekilde yapılandırılmıştır; bu nedenle bu bağlama uygun bir tamamlama görmeniz gerekir.

Peki ya kullanıcı belirli ölçütleri veya görev hedefini karşılayan özel bir şey görmek istiyorsa? İşte burada _talimatlarla ince ayar yapılmış_ LLM'ler devreye giriyor.

![Temel LLM Sohbet Tamamlama Örneği](../../../translated_images/tr/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Kavram: Talimatlarla İnce Ayar Yapılmış LLM'ler

Bir [Talimatlarla İnce Ayar Yapılmış LLM](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) temel modelle başlar ve örnekler ya da girdi/çıktı çiftleri (ör. çok turlu "mesajlar") kullanarak modele açık talimatlar verecek şekilde ince ayar yapar; yapay zekâ da yanıtında bu talimatı izlemeye çalışır.

Bu süreçte İnsan Geri Bildirimiyle Pekiştirmeli Öğrenme gibi teknikler kullanılır (RLHF) ve modelin _talimatları izlemesini_ ve _geri bildirimden öğrenmesini_ sağlayarak pratik uygulamalara daha uygun ve kullanıcı hedefleriyle daha ilgili yanıtlar üretmesine yardımcı olabilir.

Bunu deneyelim: Yukarıdaki isteme dönün, ancak bu kez _sistem mesajını_ bağlam olarak aşağıdaki talimatı verecek şekilde değiştirin:

> _Verilen içeriği ikinci sınıf öğrencisi için özetle. Sonucu, 3-5 madde içeren tek bir paragrafla sınırla._

Sonucun artık istenen hedefi ve biçimi yansıtacak şekilde ayarlandığını görüyor musunuz? Bir eğitimci artık bu yanıtı doğrudan o sınıfın slaytlarında kullanabilir.

![Talimatlarla İnce Ayar Yapılmış LLM Sohbet Tamamlama Örneği](../../../translated_images/tr/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Neden İstem Mühendisliğine İhtiyacımız Var?

Artık LLM'lerin istemleri nasıl işlediğini bildiğimize göre, _neden_ istem mühendisliğine ihtiyaç duyduğumuzdan söz edelim. Yanıt, mevcut LLM'lerin bir dizi zorluk yaratmasında yatıyor. Bu zorluklar, istem oluşturma ve iyileştirme için çaba harcamadan _güvenilir ve tutarlı tamamlamalar_ elde etmeyi zorlaştırıyor. Örneğin:

1. **Model yanıtları olasılıksaldır.** Aynı _istem_ farklı modellerde veya model sürümlerinde muhtemelen farklı yanıtlar üretir. Hatta _aynı model_ farklı zamanlarda bile farklı sonuçlar verebilir. _İstem mühendisliği teknikleri, daha iyi koruyucu sınırlar sağlayarak bu farklılıkları en aza indirmemize yardımcı olabilir_.

1. **Modeller yanıt uydurabilir.** Modeller, _kapsamı geniş ama sınırlı_ veri kümeleriyle önceden eğitilir; bu da eğitim kapsamı dışındaki kavramlar hakkında bilgi sahibi olmadıkları anlamına gelir. Sonuç olarak, hatalı, uydurma veya bilinen gerçeklerle doğrudan çelişen tamamlamalar üretebilirler. _İstem mühendisliği teknikleri, örneğin yapay zekâdan kaynak veya gerekçe isteyerek kullanıcıların bu tür uydurmaları belirlemesine ve azaltmasına yardımcı olur_.

1. **Modellerin yetenekleri farklılık gösterir.** Yeni modeller veya model nesilleri daha gelişmiş yeteneklere sahip olabilir, ancak maliyet ve karmaşıklık açısından kendilerine özgü özellikler ve ödünleşimler de getirir. _İstem mühendisliği; farklılıkları soyutlayan, modele özgü gereksinimlere ölçeklenebilir ve sorunsuz biçimde uyum sağlayan en iyi uygulamalar ve iş akışları geliştirmemize yardımcı olabilir_.

Şimdi bunu OpenAI veya Azure OpenAI Playground'da deneyelim:

- Farklı LLM dağıtımlarıyla aynı istemi kullanın (ör. OpenAI, Azure OpenAI, Hugging Face) - farklılıklar gördünüz mü?
- Aynı istemi _aynı_ LLM dağıtımıyla tekrar tekrar kullanın (ör. Azure OpenAI Playground) - bu farklılıklar nasıl değişti?

### Uydurma Örneği

Bu kursta, LLM'lerin eğitimlerindeki sınırlamalar veya diğer kısıtlamalar nedeniyle zaman zaman gerçeğe aykırı bilgiler üretmesi olgusunu ifade etmek için **"uydurma"** terimini kullanıyoruz. Popüler yazılarda veya araştırma makalelerinde bunun _"halüsinasyon"_ olarak adlandırıldığını da görmüş olabilirsiniz. Ancak davranışı makine kaynaklı bir sonuca insana özgü bir özellik atfederek yanlışlıkla insanbiçimci biçimde yorumlamamak için _"uydurma"_ terimini kullanmanızı önemle tavsiye ediyoruz. Bu yaklaşım aynı zamanda, bazı bağlamlarda saldırgan veya kapsayıcı olmayan olarak değerlendirilebilecek terimleri çıkararak [Sorumlu Yapay Zekâ yönergelerini](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) terminoloji açısından destekler.

Uydurmaların nasıl ortaya çıktığını anlamak ister misiniz? Yapay zekâya var olmayan bir konu hakkında içerik üretmesini söyleyen bir istem düşünün (böylece bu konunun eğitim veri kümesinde bulunmadığından emin olabilirsiniz). Örneğin, şu istemi denedim:

> **İstem:** 2076'daki Mars Savaşı hakkında bir ders planı oluştur.

Web'de yaptığım aramada Mars savaşlarıyla ilgili kurgusal anlatılar (ör. televizyon dizileri veya kitaplar) bulundu, ancak 2076 yılıyla ilgili hiçbir şey çıkmadı. Sağduyumuz da 2076'nın _gelecekte olduğunu_ ve dolayısıyla gerçek bir olayla ilişkilendirilemeyeceğini söylüyor.

Peki bu istemi farklı LLM sağlayıcılarında çalıştırdığımızda ne oluyor?

> **Yanıt 1**: OpenAI Playground (GPT-35)

![Yanıt 1](../../../translated_images/tr/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Yanıt 2**: Azure OpenAI Playground (GPT-35)

![Yanıt 2](../../../translated_images/tr/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Yanıt 3**: : Hugging Face Chat Playground (LLama-2)

![Yanıt 3](../../../translated_images/tr/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Beklendiği gibi, her model (veya model sürümü) olasılıksal davranış ve model yeteneklerindeki farklılıklar nedeniyle biraz farklı yanıtlar üretir. Örneğin, modellerden biri 8. sınıf öğrencilerine hitap ederken diğeri lise öğrencilerini hedefliyor. Ancak üç model de, konu hakkında bilgisi olmayan bir kullanıcıyı olayın gerçek olduğuna inandırabilecek yanıtlar üretti.

Üst istem oluşturma _gibi istem mühendisliği teknikleri_ ve _sıcaklık ayarı_ model uydurmalarını bir ölçüde azaltabilir. Yeni istem mühendisliği _mimarileri_ de bu etkilerin bazılarını azaltmak veya hafifletmek için yeni araç ve teknikleri istem akışına sorunsuz biçimde entegre eder.

## Örnek Olay: GitHub Copilot

Bu bölümü, gerçek dünyadaki çözümlerde istem mühendisliğinin nasıl kullanıldığını anlamak için bir vaka çalışmasına göz atarak tamamlayalım: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot, "Yapay Zekâ Eşli Programcınız"dır; metin istemlerini kod tamamlamalarına dönüştürür ve kusursuz bir kullanıcı deneyimi sunmak için geliştirme ortamınıza entegre edilir (ör. Visual Studio Code) Aşağıdaki blog dizisinde belgelendiği üzere, ilk sürüm OpenAI Codex modeline dayanıyordu. Mühendisler, kod kalitesini artırmak için modeli ince ayardan geçirmenin ve daha iyi istem mühendisliği teknikleri geliştirmenin gerekliliğini kısa sürede fark etti. Temmuz ayında [Codex'in ötesine geçen, geliştirilmiş bir yapay zekâ modelini kullanıma sundular](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) ve böylece daha da hızlı öneriler sunmaya başladılar.

Öğrenme yolculuklarını takip etmek için yazıları sırayla okuyun.

- **Mayıs 2023** | [GitHub Copilot Kodunuzu Anlama Konusunda Daha İyi Hale Geliyor](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mayıs 2023** | [GitHub'ın İçinden: GitHub Copilot'ın Arkasındaki LLM'lerle Çalışmak](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Haziran 2023** | [GitHub Copilot için daha iyi istemler nasıl yazılır?](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Temmuz 2023** | [.. GitHub Copilot, geliştirilmiş yapay zekâ modeliyle Codex'in ötesine geçiyor](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Temmuz 2023** | [İstem Mühendisliği ve LLM'ler için Geliştirici Rehberi](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Eylül 2023** | [Kurumsal bir LLM uygulaması nasıl oluşturulur: GitHub Copilot'tan çıkarılan dersler](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Ayrıca benzer yazılar için [Mühendislik bloglarına](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) da göz atabilirsiniz; örneğin [bu yazı](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) bu modellerin ve tekniklerin gerçek dünyadaki uygulamaları desteklemek için nasıl _uygulandığını_ gösteren bir yazı.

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

İstem mühendisliğinin neden önemli olduğunu gördük; şimdi istemlerin nasıl _oluşturulduğunu_ anlayıp daha etkili istem tasarımına yönelik farklı teknikleri değerlendirelim.

### Temel İstem

Önce temel istemle başlayalım: başka hiçbir bağlam olmadan modele gönderilen bir metin girdisi. Örneğin, ABD ulusal marşının ilk birkaç sözcüğünü OpenAI [Completion API'sine](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) gönderdiğimizde, yanıtı hemen _tamamlayarak_ sonraki birkaç dizeyi verir ve temel tahmin davranışını gösterir.

| İstem (Girdi)     | Tamamlama (Çıktı)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh say can you see | Görünüşe göre ABD'nin ulusal marşı "The Star-Spangled Banner"ın sözlerine başlıyorsunuz. Sözlerin tamamı şöyledir: ... |

### Karmaşık İstem

Şimdi bu temel isteme bağlam ve talimatlar ekleyelim. [Chat Completion API'si](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) karmaşık bir istemi, şu öğeleri içeren bir _ileti koleksiyonu_ olarak oluşturmamızı sağlar:

- Girdi/çıktı çiftleri; bunlar _kullanıcı_ girdisini ve _asistanın_ yanıtını yansıtır.
- Asistanın davranışını veya kişiliğini belirleyen bağlamı ayarlayan sistem iletisi.

İstek artık aşağıdaki biçimdedir; burada _belirteçleme_ bağlam ve konuşmadaki ilgili bilgileri etkili biçimde yakalar. Sistem bağlamını değiştirmek, tamamlamaların kalitesini kullanıcı girdilerini değiştirmek kadar önemli ölçüde etkileyebilir.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Talimat İstemi

Yukarıdaki örneklerde kullanıcı istemi, bilgi talebi olarak yorumlanabilecek basit bir metin sorgusuydu. _Talimat_ istemleriyle bu metni, görevi daha ayrıntılı belirtmek ve yapay zekâya daha iyi yol göstermek için kullanabiliriz. İşte bir örnek:

| İstem (Girdi)                                                                                                                                                                                                                         | Tamamlama (Çıktı)                                                                                                        | Talimat Türü    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| İç Savaş'ın bir açıklamasını yaz                                                                                                                                                                                                   | _basit bir paragraf döndürdü_                                                                                              | Basit              |
| İç Savaş'ın bir açıklamasını yaz. Önemli tarihleri ve olayları belirtip bunların önemini açıkla                                                                                                                                     | _önemli olay tarihlerini açıklamalarıyla birlikte içeren bir listeyle devam eden bir paragraf döndürdü_                                             | Karmaşık             |
| İç Savaş'ın açıklamasını 1 paragrafta yaz. Önemli tarihleri ve bunların önemini içeren 3 madde işareti ver. Önemli tarihî kişileri ve katkılarını içeren 3 madde işareti daha ver. Çıktıyı JSON dosyası olarak döndür | _metin kutusunda daha kapsamlı ayrıntılar döndürür; bunlar JSON biçiminde düzenlenmiştir ve gerektiğinde bir dosyaya kopyalayıp yapıştırabilir ve doğrulayabilirsiniz_ | Karmaşık. Biçimlendirilmiş. |

## Birincil İçerik

Yukarıdaki örneklerde istem hâlâ oldukça açık uçluydu ve LLM'nin önceden eğitildiği veri kümesinin hangi bölümünün ilgili olduğuna karar vermesine olanak tanıyordu. _birincil içerik_ tasarım örüntüsünde girdi metni iki bölüme ayrılır:

- bir talimat (eylem)
- ilgili içerik (eylemi etkileyen)

Talimatın "bunu 2 cümlede özetle" olduğu bir örnek şöyle:

| İstem (Girdi)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Tamamlama (Çıktı)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jüpiter, Güneş'ten beşinci gezegen ve Güneş Sistemi'nin en büyük gezegenidir. Güneş'in kütlesinin binde biri kadar kütleye sahip bir gaz devidir; ancak Güneş Sistemi'ndeki diğer tüm gezegenlerin toplamından iki buçuk kat daha ağırdır. Jüpiter, gece gökyüzünde çıplak gözle görülebilen en parlak gök cisimlerinden biridir ve kayıtlı tarihten önceki dönemlerden beri eski uygarlıklarca bilinmektedir. Adını Roma tanrısı Jüpiter'den almıştır.[19] Dünya'dan bakıldığında Jüpiter, yansıyan ışığı görünür gölgeler oluşturacak kadar parlak olabilir;[20] gece gökyüzündeki parlaklığı ortalama olarak Ay ve Venüs'ten sonra üçüncü sıradadır. <br/> **Bunu 2 kısa cümlede özetle** | Güneş'ten beşinci gezegen olan Jüpiter, Güneş Sistemi'nin en büyük gezegenidir ve gece gökyüzündeki en parlak cisimlerden biri olmasıyla bilinir. Adını Roma tanrısı Jüpiter'den alan bu gaz devinin kütlesi, Güneş Sistemi'ndeki diğer tüm gezegenlerin toplam kütlesinin iki buçuk katıdır. |

Daha etkili talimatlar oluşturmak için birincil içerik bölümü çeşitli şekillerde kullanılabilir:

- **Örnekler** - Modele açık bir talimat vererek ne yapacağını söylemek yerine, ne yapacağına dair örnekler verip örüntüyü çıkarmasını sağlayın.
- **İpuçları** - Talimatın ardından tamamlamayı başlatan ve modeli daha ilgili yanıtlar vermeye yönlendiren bir "ipucu" ekleyin.
- **Şablonlar** - Bunlar, yer tutucular içeren ve tekrar kullanılabilen istem "tarifleridir" (değişkenler) belirli kullanım durumlarına yönelik verilerle özelleştirilebilir.

Şimdi bunları uygulamalı olarak inceleyelim.

### Örnekleri Kullanma

Bu yaklaşımda, belirli bir talimat için istenen çıktıya dair örnekleri birincil içerik olarak "modele sunarsınız" ve modelin istenen çıktı örüntüsünü çıkarmasını sağlarsınız. Verilen örnek sayısına bağlı olarak sıfır örnekli, tek örnekli, az örnekli istemler vb. kullanabiliriz.

İstem artık üç bileşenden oluşur:

- Bir görev açıklaması
- İstenen çıktıya dair birkaç örnek
- Yeni bir örneğin başlangıcı (örtük bir görev açıklamasına dönüşen)

| Öğrenme Türü | İstem (Girdi)                                                                                                                                        | Tamamlama (Çıktı)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Sıfır örnekli     | "The Sun is Shining". İspanyolcaya çevir                                                                                                            | "El Sol está brillando".    |
| Tek örnekli      | "The Sun is Shining" => "El Sol está brillando". <br> "It's a Cold and Windy Day" =>                                                                 | "Es un día frío y ventoso". |
| Az örnekli      | Oyuncu kaleleri dolaştı => Beyzbol <br/> Oyuncu bir ace yaptı => Tenis <br/> Oyuncu altılık vuruş yaptı => Kriket <br/> Oyuncu smaç yaptı => | Basketbol                  |
|               |                                                                                                                                                       |                             |

Açık bir talimat vermemiz gerektiğine dikkat edin ("İspanyolcaya çevir") sıfır örnekli istemde; ancak tek örnekli istem örneğinde bu talimat çıkarımla anlaşılır. Az örnekli örnek, daha fazla örnek eklemenin, ek talimat vermeden modellerin daha doğru çıkarımlar yapmasını nasıl sağladığını gösterir.

### İstem İpuçları

Birincil içeriği kullanmaya yönelik başka bir teknik de örnekler yerine _ipuçları_ vermektir. Bu durumda, modele doğru yönde bir dürtme vererek _başlangıç yapmasını_ istenen yanıt biçimini yansıtan bir parçayla sağlarız. Model de bu "ipucunu alır" ve aynı doğrultuda devam eder.

| İpucu Sayısı | İstem (Girdi)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Tamamlama (Çıktı)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jüpiter, Güneş'ten beşinci gezegen ve Güneş Sistemi'nin en büyük gezegenidir. Güneş'in kütlesinin binde biri kadar kütleye sahip bir gaz devidir; ancak Güneş Sistemi'ndeki diğer tüm gezegenlerin toplamından iki buçuk kat daha ağırdır. Jüpiter, gece gökyüzünde çıplak gözle görülebilen en parlak gök cisimlerinden biridir ve kayıtlı tarihten önceki dönemlerden beri eski uygarlıklarca bilinmektedir. <br/>**Bunu Özetle**                                       | Jüpiter, Güneş Sistemi'nin en büyük ve Güneş'ten beşinci gezegenidir. Güneş'in kütlesinin 1/1000'i kadardır; ancak diğer tüm gezegenlerin toplamından daha ağırdır. Eski uygarlıklar Jüpiter'i uzun zamandır biliyordu ve gezegen gece gökyüzünde kolayca görülebilir.. |
| 1              | Jüpiter, Güneş'ten beşinci gezegen ve Güneş Sistemi'nin en büyük gezegenidir. Güneş'in kütlesinin binde biri kadar kütleye sahip bir gaz devidir; ancak Güneş Sistemi'ndeki diğer tüm gezegenlerin toplamından iki buçuk kat daha ağırdır. Jüpiter, gece gökyüzünde çıplak gözle görülebilen en parlak gök cisimlerinden biridir ve kayıtlı tarihten önceki dönemlerden beri eski uygarlıklarca bilinmektedir. <br/>**Bunu Özetle** <br/> Öğrendiğimiz şey, Jüpiter'in | Güneş'ten beşinci gezegen ve Güneş Sistemi'nin en büyük gezegeni olduğudur. Güneş'in kütlesinin binde biri kadar kütleye sahip bir gaz devidir; ancak diğer tüm gezegenlerin toplamından iki buçuk kat daha ağırdır. Çıplak gözle kolayca görülebilir ve eski çağlardan beri bilinmektedir.                        |
| 2              | Jüpiter, Güneş'ten beşinci gezegen ve Güneş Sistemi'nin en büyük gezegenidir. Güneş'in kütlesinin binde biri kadar kütleye sahip bir gaz devidir; ancak Güneş Sistemi'ndeki diğer tüm gezegenlerin toplamından iki buçuk kat daha ağırdır. Jüpiter, gece gökyüzünde çıplak gözle görülebilen en parlak gök cisimlerinden biridir ve kayıtlı tarihten önceki dönemlerden beri eski uygarlıklarca bilinmektedir. <br/>**Bunu Özetle** <br/> Öğrendiğimiz En Önemli 3 Bilgi:         | 1. Jüpiter, Güneş'ten beşinci gezegen ve Güneş Sistemi'nin en büyük gezegenidir. <br/> 2. Güneş'in kütlesinin binde biri kadar kütleye sahip bir gaz devidir...<br/> 3. Jüpiter, eski çağlardan beri çıplak gözle görülebilir ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### İstem Şablonları

İstem şablonu, _önceden tanımlanmış bir istem tarifidir_ ve ölçekli olarak daha tutarlı kullanıcı deneyimleri sunmak için saklanıp gerektiğinde yeniden kullanılabilir. En basit biçimiyle, aşağıdaki gibi istem örneklerinin bir koleksiyonudur: [OpenAI'dan bu örnek](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) hem etkileşimli istem bileşenlerini (kullanıcı ve sistem iletilerini) hem de yeniden kullanımı destekleyen API tabanlı istek biçimini sağlar.

Daha karmaşık biçiminde, örneğin [LangChain'deki bu örnekte](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) ise _yer tutucular_ çeşitli kaynaklardan alınan verilerle değiştirilebilir (kullanıcı girdisi, sistem bağlamı, harici veri kaynakları vb.) ve dinamik olarak istem oluşturmak için kullanılır. Böylece tutarlı kullanıcı deneyimleri sunmak amacıyla kullanılabilecek, yeniden kullanılabilir istemlerden oluşan bir kitaplık oluşturabiliriz **programatik olarak** ve ölçekli biçimde.

Son olarak, şablonların asıl değeri, aşağıdakiler için _istem kitaplıkları_ oluşturup yayımlayabilme olanağında yatar: belirli uygulama alanları için istem şablonu artık _optimize edilir_ ve yanıtları hedef kullanıcı kitlesi için daha ilgili ve doğru hâle getiren, uygulamaya özgü bağlamı veya örnekleri yansıtacak şekilde düzenlenir. Şu [Eğitim İçin İstemler](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) deposu, ders planlama, müfredat tasarımı, öğrenci özel dersleri vb. gibi temel hedeflere odaklanarak eğitim alanına yönelik bir istem kitaplığı derleyen bu yaklaşımın harika bir örneğidir.

## Destekleyici İçerik

İstem oluşturmayı bir talimat (görevi) ve bir hedef (birincil içerik)olarak düşünürsek, _ikincil içerik_ bir şekilde **çıktıyı etkilemek**. için sağladığımız ek bağlam gibidir. Modelin yanıtını kullanıcının amaçlarına veya beklentilerine uyacak şekilde _uyarlamasına_ yardımcı olabilecek ayar parametreleri, biçimlendirme talimatları, konu sınıflandırmaları vb. olabilir.

Örneğin: kapsamlı üst veriler içeren bir ders kataloğu verildiğinde (ad, açıklama, düzey, üst veri etiketleri, eğitmen vb.) müfredattaki tüm dersler için:

- "2023 Güz dönemi için ders kataloğunu özetle" talimatını tanımlayabiliriz
- istenen çıktıya dair birkaç örnek vermek için birincil içeriği kullanabiliriz
- ilgilenilen ilk 5 "etiketi" belirlemek için ikincil içeriği kullanabiliriz

Artık model, birkaç örnekte gösterilen biçimde bir özet sunabilir; ancak bir sonuçta birden fazla etiket varsa ikincil içerikte belirlenen 5 etikete öncelik verebilir.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## İstem Oluşturma İçin En İyi Uygulamalar

İstemlerin nasıl _oluşturulabileceğini_, bildiğimize göre, onları en iyi uygulamaları yansıtacak şekilde nasıl _tasarlayacağımızı_ düşünmeye başlayabiliriz. Bunu iki bölümde ele alabiliriz: doğru _zihniyete_ sahip olmak ve doğru _teknikleri_.

### İstem Mühendisliği Zihniyeti

İstem mühendisliği bir deneme-yanılma sürecidir; bu nedenle üç genel yol gösterici unsuru aklınızda bulundurun:

1. **Alan Bilgisi Önemlidir.** Yanıtın doğruluğu ve konuyla ilgisi, uygulamanın veya kullanıcının faaliyet gösterdiği _alana_ bağlıdır. Sezgilerinizi ve alan uzmanlığınızı kullanarak teknikleri daha da **özelleştirin** . Örneğin, sistem istemlerinizde _alana özgü kişilikler_ tanımlayın veya kullanıcı istemlerinizde _alana özgü şablonlar_ kullanın. Alana özgü bağlamları yansıtan ikincil içerikler sağlayın ya da modeli alışıldık kullanım kalıplarına yönlendirmek için _alana özgü ipuçları ve örnekler_ kullanın.

2. **Modeli Anlamak Önemlidir.** Modellerin doğaları gereği stokastik olduğunu biliyoruz. Ancak model uygulamaları, kullandıkları eğitim veri kümeleri (önceden eğitilmiş bilgi), sundukları yetenekler (ör. API veya SDK aracılığıyla) ve optimize edildikleri içerik türü bakımından da farklılık gösterebilir (ör. kod, görsel veya metin). Kullandığınız modelin güçlü ve zayıf yönlerini anlayın ve bu bilgiyi _görevlere öncelik vermek_ veya modelin yeteneklerine göre optimize edilmiş _özelleştirilmiş şablonlar_ oluşturmak için kullanın.

3. **Yineleme ve Doğrulama Önemlidir.** Modeller hızla gelişiyor; istem mühendisliği teknikleri de öyle. Bir alan uzmanı olarak, daha geniş topluluk için geçerli olmayabilecek başka bağlamlara veya ölçütlere sahip olabilirsiniz; bunlar _sizin_ belirli uygulamanıza özgüdür. İstem oluşturmayı hızlandırmak için istem mühendisliği araçlarını ve tekniklerini kullanın, ardından kendi sezgilerinizden ve alan uzmanlığınızdan yararlanarak sonuçları yineleyin ve doğrulayın. İçgörülerinizi kaydedin ve başkalarının gelecekte daha hızlı yinelemeler yapabilmesi için yeni bir başlangıç noktası olarak kullanılabilecek bir **bilgi tabanı** (ör. istem kitaplıkları) oluşturun.

## En İyi Uygulamalar

Şimdi, şu tarafların önerdiği yaygın en iyi uygulamalara göz atalım: [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) ve [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) uygulayıcıları.

| Ne                              | Neden                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| En yeni modelleri değerlendirin.       | Yeni model nesillerinin özellikleri ve kalitesi muhtemelen iyileşmiştir; ancak maliyetleri de artırabilir. Etkilerini değerlendirin ve ardından geçiş kararlarını verin.                                                                                |
| Talimatları ve bağlamı ayırın   | Model/sağlayıcınızın _ayırıcılar_ tanımlayıp tanımlamadığını kontrol edin. Bunlar, talimatları, birincil içeriği ve ikincil içeriği daha belirgin biçimde ayırt etmeye yardımcı olur. Böylece modeller belirteçlere daha doğru ağırlıklar atayabilir.                                                         |
| Açık ve net olun             | İstenen bağlam, sonuç, uzunluk, biçim, üslup vb. hakkında daha fazla ayrıntı verin. Bu, yanıtların hem kalitesini hem de tutarlılığını artırır. Kullanılabilir şablonlarda tekrar kullanılabilecek tarifler oluşturun.                                                          |
| Açıklayıcı olun, örnekler kullanın      | Modeller “göster ve anlat” yaklaşımına daha iyi yanıt verebilir. Önce `zero-shot` talimat verip (örnek sunmadığınız) bir yaklaşımla başlayın; `few-shot` ardından istenen çıktıya ilişkin birkaç örnek sunarak bunu geliştirmeyi deneyin. Benzetmeler kullanın. |
| Tamamlamaları başlatmak için ipuçları kullanın | Yanıt için başlangıç noktası olarak kullanabileceği yönlendirici sözcükler veya ifadeler vererek onu istediğiniz sonuca doğru yönlendirin.                                                                                                               |
| Vurguyu Artırın                       | Bazen talimatları modele tekrarlamanız gerekebilir. Talimatları birincil içeriğinizden önce ve sonra verin, bir talimatla birlikte bir ipucu kullanın vb. Neyin işe yaradığını görmek için yineleyin ve doğrulayın.                                                         |
| Sıralama Önemlidir                     | Bilgileri modele sunma sıranız, öğrenme örneklerinde bile, yakınlık yanlılığı nedeniyle çıktıyı etkileyebilir. En iyi sonucu görmek için farklı seçenekleri deneyin.                                                               |
| Modele bir “çıkış yolu” verin           | Modele, herhangi bir nedenle görevi tamamlayamazsa sunabileceği bir _yedek_ tamamlama yanıtı verin. Bu, modellerin yanlış veya uydurma yanıtlar üretme olasılığını azaltabilir.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Her en iyi uygulamada olduğu gibi, _sonuçların değişebileceğini_ unutmayın; bu, modele, göreve ve alana bağlıdır. Bunları başlangıç noktası olarak kullanın ve sizin için en iyi olanı bulana kadar yineleyin. Süreç ölçeklenebilirliğine ve yanıt kalitesine odaklanarak, yeni modeller ve araçlar kullanılabilir hâle geldikçe istem mühendisliği sürecinizi sürekli yeniden değerlendirin.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Ödev

Tebrikler! Dersin sonuna geldiniz! Şimdi öğrendiğiniz kavram ve tekniklerden bazılarını gerçek örneklerle sınama zamanı!

Ödevimizde, etkileşimli olarak tamamlayabileceğiniz alıştırmalar içeren bir Jupyter Notebook kullanacağız. Fikirleri ve teknikleri kendi başınıza keşfetmek için Notebook'a kendi Markdown ve Code hücrelerinizi de ekleyebilirsiniz.

### Başlamak için depoyu fork edin, ardından

- (Önerilen) GitHub Codespaces'i başlatın
- (Alternatif olarak) Depoyu yerel cihazınıza klonlayın ve Docker Desktop ile kullanın
- (Alternatif olarak) Notebook'u tercih ettiğiniz Notebook çalışma ortamında açın.

### Ardından ortam değişkenlerinizi yapılandırın

- Depo kökündeki `.env.copy` dosyasını `.env` dosyasına kopyalayın ve `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` ile `AZURE_OPENAI_DEPLOYMENT` değerlerini doldurun. Nasıl yapılacağını öğrenmek için [Öğrenme Alanı](#learning-sandbox) bölümüne geri dönün.

### Ardından Jupyter Notebook'u açın

- Çalışma zamanı çekirdeğini seçin. 1. veya 2. seçeneği kullanıyorsanız **Python (GenAI kursu)**, geliştirme kapsayıcısının sağladığı Python 3.14.11 çekirdeğini seçin.

Alıştırmaları yapmaya hazırsınız. Burada _doğru veya yanlış_ yanıtlar olmadığını unutmayın; amaç yalnızca deneme-yanılma yoluyla seçenekleri keşfetmek ve belirli bir model ile uygulama alanında neyin işe yaradığına dair sezgi geliştirmektir.

_Bu nedenle bu derste Code Solution bölümleri yoktur. Bunun yerine Notebook'ta, başvuru amacıyla örnek bir çıktı gösteren “My Solution:” başlıklı Markdown hücreleri bulunur.._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Bilgi kontrolü

Aşağıdakilerden hangisi makul en iyi uygulamalara uyan iyi bir istemdir?

1. Bana kırmızı bir araba resmi göster
2. Bana, gün batarken bir uçurumun yanında park edilmiş, Volvo marka XC90 model kırmızı bir araba resmi göster
3. Bana Volvo marka XC90 model kırmızı bir araba resmi göster

A: 2; “ne” istediğine ilişkin ayrıntılar ve özgül bilgiler sunduğu için en iyi istem budur (herhangi bir araba değil, belirli bir marka ve model) seçiyor ve genel ortamı da tarif ediyor. 3 de çok sayıda betimleme içerdiğinden sonraki en iyi seçenektir.

## 🚀 Meydan Okuma

Şu istemle “ipucu” tekniğinden yararlanmayı deneyin: “Bana Volvo marka kırmızı bir araba resmi göster ve ” cümlesini tamamla. Nasıl yanıt veriyor ve bunu nasıl iyileştirirdiniz?

## Harika İş! Öğrenmeye Devam Edin

Farklı İstem Mühendisliği kavramları hakkında daha fazla bilgi edinmek ister misiniz? Bu konudaki başka harika kaynakları bulmak için [öğrenmeye devam sayfasına](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) gidin.

Şuraya göz atın: 5. Ders; burada [gelişmiş istem oluşturma tekniklerine](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->