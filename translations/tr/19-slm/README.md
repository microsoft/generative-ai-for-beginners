# Yeni Başlayanlar İçin Üretken Yapay Zekâda Küçük Dil Modellerine Giriş
Üretken yapay zekâ, yeni içerikler oluşturabilen sistemler yaratmaya odaklanan büyüleyici bir yapay zekâ alanıdır. Bu içerikler metin ve görsellerden müziğe, hatta tümüyle sanal ortamlara kadar uzanabilir. Üretken yapay zekânın en heyecan verici uygulamalarından biri de dil modelleri alanındadır.

## Küçük Dil Modelleri Nedir?

Küçük Dil Modeli (SLM), büyük dil modelinin (LLM) küçültülmüş bir çeşididir; LLM'lerin mimari ilkelerinin ve tekniklerinin birçoğundan yararlanırken çok daha düşük bir hesaplama ayak izine sahiptir.

SLM'ler, insana benzer metinler oluşturmak üzere tasarlanmış dil modellerinin bir alt kümesidir. GPT-4 gibi daha büyük muadillerinden farklı olarak SLM'ler daha kompakt ve verimlidir; bu da onları hesaplama kaynaklarının sınırlı olduğu uygulamalar için ideal kılar. Daha küçük boyutlarına rağmen çeşitli görevleri yerine getirebilirler. SLM'ler genellikle LLM'lerin sıkıştırılması veya damıtılmasıyla oluşturulur ve özgün modelin işlevselliğinin ve dil becerilerinin önemli bir bölümünü korumayı hedefler. Model boyutundaki bu küçülme genel karmaşıklığı azaltarak SLM'leri hem bellek kullanımı hem de hesaplama gereksinimleri açısından daha verimli hâle getirir. Bu optimizasyonlara rağmen SLM'ler hâlâ çok çeşitli doğal dil işleme (NLP) görevlerini yerine getirebilir:

- Metin Oluşturma: Tutarlı ve bağlama uygun cümleler veya paragraflar oluşturma.
- Metin Tamamlama: Verilen bir isteme göre cümleleri tahmin edip tamamlama.
- Çeviri: Metni bir dilden diğerine dönüştürme.
- Özetleme: Uzun metinleri daha kısa ve kolay anlaşılır özetlere dönüştürme.

Ancak bu işlemler, daha büyük muadillerine kıyasla performans veya anlama derinliği açısından bazı ödünleşmeleri beraberinde getirebilir.

## Küçük Dil Modelleri Nasıl Çalışır?
SLM'ler çok büyük miktarlarda metin verisi üzerinde eğitilir. Eğitim sırasında dilin örüntülerini ve yapılarını öğrenerek hem dil bilgisi açısından doğru hem de bağlama uygun metinler oluşturmaları sağlanır. Eğitim süreci şunları içerir:

- Veri Toplama: Çeşitli kaynaklardan büyük metin veri kümeleri toplama.
- Ön İşleme: Verileri eğitim için uygun hâle getirmek amacıyla temizleyip düzenleme.
- Eğitim: Modele metni nasıl anlayacağını ve oluşturacağını öğretmek için makine öğrenimi algoritmalarından yararlanma.
- İnce Ayar: Belirli görevlerdeki performansını artırmak için modeli ayarlama.

SLM'lerin geliştirilmesi, yoğun kaynak gereksinimleri nedeniyle tam ölçekli LLM'lerin kullanışsız olabileceği mobil cihazlar veya uç bilişim platformları gibi kaynakların kısıtlı olduğu ortamlarda dağıtılabilecek modellere yönelik artan ihtiyaçla örtüşmektedir. Verimliliğe odaklanan SLM'ler, performans ile erişilebilirliği dengeleyerek çeşitli alanlarda daha geniş uygulama olanağı sunar.

![slm](../../../translated_images/tr/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Öğrenme Hedefleri

Bu derste SLM hakkında bilgi vermeyi ve metin içeriği, görme ve MoE alanlarındaki farklı senaryoları öğrenmek için bu bilgiyi Microsoft Phi-3 ile birleştirmeyi umuyoruz.

Bu dersin sonunda aşağıdaki soruları yanıtlayabiliyor olmalısınız:

- SLM nedir?
- SLM ile LLM arasındaki fark nedir?
- Microsoft Phi-3/3.5 Ailesi nedir?
- Microsoft Phi-3/3.5 Ailesi ile çıkarım nasıl yapılır?

Hazır mısınız? Haydi başlayalım.

## Büyük Dil Modelleri (LLM'ler) ile Küçük Dil Modelleri (SLM'ler) Arasındaki Farklar

Hem LLM'ler hem de SLM'ler olasılıksal makine öğreniminin temel ilkeleri üzerine kuruludur ve mimari tasarım, eğitim metodolojileri, veri oluşturma süreçleri ve model değerlendirme teknikleri açısından benzer yaklaşımları izler. Bununla birlikte, bu iki model türünü birbirinden ayıran birkaç önemli etken vardır.

## Küçük Dil Modellerinin Uygulamaları

SLM'lerin aşağıdakiler de dâhil olmak üzere çok çeşitli uygulamaları vardır:

- Sohbet Botları: Müşteri desteği sağlama ve kullanıcılarla sohbet eder gibi etkileşim kurma.
- İçerik Oluşturma: Fikirler üreterek, hatta makalelerin tamamını taslak hâlinde hazırlayarak yazarlara yardımcı olma.
- Eğitim: Öğrencilere yazılı ödevlerinde veya yeni diller öğrenmelerinde yardımcı olma.
- Erişilebilirlik: Metinden konuşmaya sistemleri gibi, engelli bireylere yönelik araçlar oluşturma.

**Boyut**

LLM'ler ile SLM'ler arasındaki temel farklardan biri modellerin ölçeğidir. ChatGPT (GPT-4) gibi LLM'ler tahminen 1,76 trilyon parametre içerebilirken Mistral 7B gibi açık kaynaklı SLM'ler çok daha az, yaklaşık 7 milyar parametreyle tasarlanmıştır. Bu farkın başlıca nedeni model mimarisi ve eğitim süreçlerindeki farklılıklardır. Örneğin ChatGPT, kodlayıcı-kod çözücü çerçevesinde öz dikkat mekanizmasını kullanırken Mistral 7B, yalnızca kod çözücüden oluşan bir modelde daha verimli eğitim olanağı sağlayan kayan pencere dikkatini kullanır. Bu mimari farklılığın, modellerin karmaşıklığı ve performansı üzerinde önemli etkileri vardır.

**Anlama**

SLM'ler genellikle belirli alanlarda performans gösterecek şekilde optimize edilir. Bu onları son derece uzmanlaşmış hâle getirir, ancak birden fazla bilgi alanında geniş bir bağlamsal anlayış sunma becerilerini sınırlayabilir. Buna karşılık LLM'ler, daha kapsamlı bir düzeyde insan benzeri zekâyı taklit etmeyi amaçlar. Büyük ve çeşitli veri kümeleriyle eğitilen LLM'ler, çeşitli alanlarda başarılı olacak şekilde tasarlanmıştır ve daha fazla çok yönlülük ve uyarlanabilirlik sunar. Bu nedenle LLM'ler, doğal dil işleme ve programlama gibi daha geniş bir aşağı akış görevleri yelpazesi için daha uygundur.

**Hesaplama**

LLM'lerin eğitimi ve dağıtımı, büyük ölçekli GPU kümeleri de dâhil olmak üzere önemli bir hesaplama altyapısı gerektiren, yoğun kaynak kullanan süreçlerdir. Örneğin ChatGPT gibi bir modeli sıfırdan eğitmek için uzun süreler boyunca binlerce GPU gerekebilir. Buna karşılık SLM'ler, daha az sayıda parametreye sahip olduklarından hesaplama kaynakları bakımından daha erişilebilirdir. Mistral 7B gibi modeller, orta düzey GPU özelliklerine sahip yerel makinelerde eğitilebilir ve çalıştırılabilir; ancak eğitim yine de birden fazla GPU'da birkaç saat sürer.

**Yanlılık**

Yanlılık, başlıca eğitim verilerinin doğasından kaynaklanan ve LLM'lerde bilinen bir sorundur. Bu modeller çoğu zaman internetten alınan ham ve herkese açık verilere dayanır. Bu veriler bazı grupları yetersiz temsil edebilir veya yanlış temsil edebilir, hatalı etiketlemeler içerebilir ya da lehçe, coğrafi farklılıklar ve dil bilgisi kurallarından etkilenen dilsel yanlılıkları yansıtabilir. Ayrıca LLM mimarilerinin karmaşıklığı, dikkatli bir ince ayar yapılmadığında fark edilmeyebilecek biçimde yanlılığı istemeden artırabilir. Öte yandan, daha kısıtlı ve belirli alanlara özgü veri kümeleriyle eğitilen SLM'ler bu tür yanlılıklara doğaları gereği daha az açıktır; ancak yanlılıktan tamamen muaf değildir.

**Çıkarım**

SLM'lerin daha küçük boyutları, çıkarım hızı açısından onlara önemli bir avantaj sağlar. Böylece kapsamlı paralel işlemeye gerek kalmadan yerel donanımlarda verimli bir şekilde çıktı üretebilirler. Buna karşılık LLM'ler, boyutları ve karmaşıklıkları nedeniyle kabul edilebilir çıkarım sürelerine ulaşmak için çoğu zaman önemli ölçüde paralel hesaplama kaynağı gerektirir. Aynı anda birden fazla kullanıcının bulunması, özellikle geniş ölçekte dağıtıldıklarında LLM'lerin yanıt sürelerini daha da yavaşlatır.

Özetle, LLM'ler ile SLM'ler makine öğreniminde ortak bir temele dayansalar da model boyutu, kaynak gereksinimleri, bağlamsal anlayış, yanlılığa yatkınlık ve çıkarım hızı açısından önemli farklılıklar gösterir. Bu farklar, farklı kullanım durumlarına ne ölçüde uygun olduklarını yansıtır: LLM'ler daha çok yönlü, ancak kaynak açısından daha yoğunken SLM'ler daha düşük hesaplama gereksinimleriyle belirli alanlarda daha verimli çözümler sunar.

***Not: Bu derste SLM'yi Microsoft Phi-3 / 3.5'i örnek olarak kullanarak tanıtacağız.***

## Phi-3 / Phi-3.5 Ailesiyle Tanışın

Phi-3 / 3.5 Ailesi başlıca metin, görme ve Agent (MoE) uygulama senaryolarını hedefler:

### Phi-3 / 3.5 Instruct

Başlıca metin oluşturma, sohbet tamamlama ve içerik bilgisi çıkarma gibi görevler içindir.

**Phi-3-mini**

3.8B dil modeli Microsoft Foundry, Hugging Face ve Ollama'da kullanılabilir. Phi-3 modelleri, temel kıyaslamalarda aynı veya daha büyük boyuttaki dil modellerinden önemli ölçüde daha iyi performans gösterir (kıyaslama sonuçları aşağıda verilmiştir; daha yüksek değerler daha iyidir). Phi-3-mini, kendisinin iki katı boyuttaki modellerden daha iyi performans gösterirken Phi-3-small ve Phi-3-medium, GPT-3.5 dâhil daha büyük modellerden daha iyi performans gösterir.

**Phi-3-small & medium**

Yalnızca 7B parametreye sahip Phi-3-small; çeşitli dil, akıl yürütme, kodlama ve matematik kıyaslamalarında GPT-3.5T'yi geride bırakır.

14B parametreye sahip Phi-3-medium bu eğilimi sürdürür ve Gemini 1.0 Pro'dan daha iyi performans gösterir.

**Phi-3.5-mini**

Bunu Phi-3-mini'nin yükseltilmiş bir sürümü olarak düşünebiliriz. Parametre sayısı değişmeden kalırken birden fazla dili destekleme becerisi geliştirilmiştir (20'den fazla dil desteği: Arapça, Çince, Çekçe, Danca, Felemenkçe, İngilizce, Fince, Fransızca, Almanca, İbranice, Macarca, İtalyanca, Japonca, Korece, Norveççe, Lehçe, Portekizce, Rusça, İspanyolca, İsveççe, Tayca, Türkçe, Ukraynaca) ​​ve uzun bağlam desteği güçlendirilmiştir.

3.8B parametreye sahip Phi-3.5-mini, aynı boyuttaki dil modellerinden daha iyi performans gösterir ve kendisinin iki katı boyuttaki modellerle aynı düzeydedir.

### Phi-3 / 3.5 Vision

Phi-3/3.5'nin Instruct modelini Phi'nin anlama yeteneği olarak düşünebiliriz; Vision ise Phi'ye dünyayı anlaması için gözler kazandırır.


**Phi-3-Vision**

Yalnızca 4.2B parametreye sahip Phi-3-vision bu eğilimi sürdürür ve genel görsel akıl yürütme görevlerinde, OCR'da, tablo ve diyagramları anlama görevlerinde Claude-3 Haiku ve Gemini 1.0 Pro V gibi daha büyük modellerden daha iyi performans gösterir.


**Phi-3.5-Vision**

Phi-3.5-Vision da Phi-3-Vision'ın yükseltilmiş bir sürümüdür ve birden fazla görüntü desteği ekler. Bunu görme becerisinde bir gelişme olarak düşünebilirsiniz: artık yalnızca resimleri değil, videoları da görebilirsiniz.

Phi-3.5-vision, OCR, tablo ve grafik anlama görevlerinde Claude-3.5 Sonnet ve Gemini 1.5 Flash gibi daha büyük modellerden daha iyi performans gösterirken genel görsel bilgiyle akıl yürütme görevlerinde onlarla aynı düzeydedir. Çok kareli girişi destekler; başka bir deyişle birden fazla giriş görüntüsü üzerinde akıl yürütme yapabilir


### Phi-3.5-MoE

***Uzman Karışımı (MoE)*** modellerin çok daha az hesaplama gücüyle önceden eğitilmesini sağlar; bu da yoğun bir modelle aynı hesaplama bütçesini kullanarak model veya veri kümesi boyutunu önemli ölçüde artırabileceğiniz anlamına gelir. Özellikle bir MoE modeli, ön eğitim sırasında yoğun muadiliyle aynı kaliteye çok daha hızlı ulaşabilir.

Phi-3.5-MoE, 16x3.8B uzman modülünden oluşur. Yalnızca 6.6B etkin parametreye sahip Phi-3.5-MoE, çok daha büyük modellerle benzer düzeyde akıl yürütme, dil anlama ve matematik becerileri sunar

Phi-3/3.5 Ailesi modellerini farklı senaryolara göre kullanabiliriz. LLM'lerden farklı olarak Phi-3/3.5-mini veya Phi-3/3.5-Vision'ı uç cihazlara dağıtabilirsiniz.


## Phi-3/3.5 Ailesi Modelleri Nasıl Kullanılır?

Phi-3/3.5'yi farklı senaryolarda kullanmayı amaçlıyoruz. Şimdi farklı senaryolara göre Phi-3/3.5'yi kullanacağız.

![phi3](../../../translated_images/tr/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Bulut API'leri Üzerinden Çıkarım

**Microsoft Foundry Modelleri**

> **Not:** GitHub Models, Temmuz 2026'nın sonunda kullanımdan kaldırıldı. Doğrudan yerine [Microsoft Foundry Modelleri](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) kullanılabilir.

> **Not:** Phi-3/3.5 ailesinin tamamı (Instruct, Vision ve MoE varyantları) 2025-08-30 tarihinde Microsoft Foundry Modelleri kataloğundan kaldırıldı. Bunun yerine orada `Phi-4` (Instruct) veya `Phi-4-mini-instruct` kullanın — aşağıdaki Phi-3/3.5 örnekleri Hugging Face, Ollama, ONNX Runtime ve NVIDIA NIM üzerinden çalışmaya devam eder.

Microsoft Foundry Modelleri artık Phi-4 halef modellerini sunuyor. Bulut API'si örneklerini izlerken kullanımdan kaldırılan Phi-3/3.5 modelleri yerine `Phi-4` veya `Phi-4-mini-instruct` kullanın.

- Demo: Çin dili senaryolarında Phi-3-mini ve Phi-3.5-mini'nin etkilerinin karşılaştırılması

![phi3](../../../translated_images/tr/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/tr/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Bulutta görme (çok modlu) modeller kullanmak istiyorsanız, kullanımdan kaldırılan Phi-3/3.5 Vision modelleri yerine Microsoft Foundry üzerinden şu anda kullanılabilen `Phi-4-multimodal-instruct` modelini kullanın; metin görevleri için `Phi-4` veya `Phi-4-mini-instruct` kullanın. Phi-3.5 MoE modeli Microsoft Foundry'den kaldırılmıştır; bu nedenle modeli denemek istiyorsanız bu derste açıklanan diğer seçenekleri (örneğin Hugging Face) kullanın. İlgileniyorsanız Phi Cookbook'u okuyarak Phi modellerinin Microsoft Foundry üzerinden nasıl çağrılacağını öğrenebilirsiniz [Bu bağlantıya tıklayın](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Bulut tabanlı Microsoft Foundry Modelleri kataloğuna ek olarak, ilgili çağrıları gerçekleştirmek için [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) de kullanabilirsiniz. Phi-3/3.5 Ailesi için API çağrılarını gerçekleştirmek üzere NVIDIA NIM'i ziyaret edebilirsiniz. NVIDIA NIM (NVIDIA Inference Microservices), geliştiricilerin yapay zekâ modellerini bulutlar, veri merkezleri ve iş istasyonları dâhil çeşitli ortamlarda verimli bir şekilde dağıtmasına yardımcı olmak üzere tasarlanmış hızlandırılmış çıkarım mikro hizmetlerinden oluşan bir settir.

NVIDIA NIM'in bazı temel özellikleri şunlardır:

- **Dağıtım Kolaylığı:** NIM, yapay zekâ modellerinin tek bir komutla dağıtılmasını sağlayarak mevcut iş akışlarına entegrasyonu kolaylaştırır.
- **Optimize Edilmiş Performans:** Düşük gecikme ve yüksek aktarım hızı sağlamak için TensorRT ve TensorRT-LLM gibi NVIDIA tarafından önceden optimize edilmiş çıkarım motorlarından yararlanır.
- **Ölçeklenebilirlik:** NIM, Kubernetes üzerinde otomatik ölçeklendirmeyi destekleyerek değişken iş yüklerini etkili bir şekilde yönetmesini sağlar.
- **Güvenlik ve Denetim:** Kuruluşlar, NIM mikro hizmetlerini kendi yönettikleri altyapılarında barındırarak verileri ve uygulamaları üzerindeki denetimi koruyabilir.
- **Standart API'ler:** NIM, sektör standardı API'ler sunarak sohbet robotları, yapay zekâ asistanları ve daha fazlası gibi yapay zekâ uygulamalarının oluşturulmasını ve entegrasyonunu kolaylaştırır.

NIM, yapay zekâ modellerinin dağıtımını ve operasyonelleştirilmesini basitleştirmeyi, NVIDIA GPU'larında verimli bir şekilde çalışmasını sağlamayı amaçlayan NVIDIA AI Enterprise'ın bir parçasıdır.

- Demo: Phi-3.5-Vision-API'yi çağırmak için NVIDIA NIM kullanımı  [[Bu bağlantıya tıklayın](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3/3.5'i Yerel Olarak Çalıştırma
Phi-3 veya GPT-3 gibi herhangi bir dil modeli bağlamında çıkarım, aldığı girdiye dayalı olarak yanıtlar veya tahminler üretme sürecini ifade eder. Phi-3'e bir istem veya soru verdiğinizde, eğitim aldığı verilerdeki örüntüleri ve ilişkileri analiz ederek en olası ve alakalı yanıtı çıkarsamak için eğitilmiş sinir ağını kullanır.

**Hugging Face Transformer**
Hugging Face Transformers, doğal dil işleme (NLP) ve diğer makine öğrenimi görevleri için tasarlanmış güçlü bir kütüphanedir. İşte bu kütüphaneyle ilgili bazı önemli noktalar:

1. **Önceden Eğitilmiş Modeller**: Metin sınıflandırma, adlandırılmış varlık tanıma, soru yanıtlama, özetleme, çeviri ve metin oluşturma gibi çeşitli görevlerde kullanılabilecek binlerce önceden eğitilmiş model sunar.

2. **Çerçeveler Arası Birlikte Çalışabilirlik**: Kütüphane, PyTorch, TensorFlow ve JAX dahil olmak üzere birden fazla derin öğrenme çerçevesini destekler. Bu sayede bir modeli bir çerçevede eğitip başka bir çerçevede kullanabilirsiniz.

3. **Çok Modlu Yetenekler**: Hugging Face Transformers, NLP'nin yanı sıra bilgisayarla görme (ör. görüntü sınıflandırma, nesne algılama) ve ses işleme (ör. konuşma tanıma, ses sınıflandırma) görevlerini de destekler.

4. **Kullanım Kolaylığı**: Kütüphane, modelleri kolayca indirip ince ayar yapmaya yönelik API'ler ve araçlar sunarak hem yeni başlayanlar hem de uzmanlar için erişilebilir hale gelir.

5. **Topluluk ve Kaynaklar**: Hugging Face, kullanıcıların başlangıç yapmasına ve kütüphaneden en iyi şekilde yararlanmasına yardımcı olacak canlı bir topluluğa ve kapsamlı belgelere, öğreticilere ve kılavuzlara sahiptir.
[resmî belgelere](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) veya [GitHub deposuna](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst) göz atın.

Bu, en sık kullanılan yöntemdir; ancak GPU hızlandırması da gerektirir. Sonuçta Vision ve MoE gibi senaryolar çok fazla hesaplama gerektirir ve nicelleştirilmedikleri takdirde CPU'da çok yavaş çalışırlar.


- Demo: Phi-3.5-Instruct'i çağırmak için Transformer kullanımı [Bu bağlantıya tıklayın](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Phi-3.5-Vision'ı çağırmak için Transformer kullanımı [Bu bağlantıya tıklayın](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Phi-3.5-MoE'yi çağırmak için Transformer kullanımı [Bu bağlantıya tıklayın](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst), büyük dil modellerini (LLM'ler) makinenizde yerel olarak çalıştırmayı kolaylaştırmak için tasarlanmış bir platformdur. Llama 3.1, Phi 3, Mistral ve Gemma 2 gibi çeşitli modelleri destekler. Platform; model ağırlıklarını, yapılandırmayı ve verileri tek bir pakette bir araya getirerek süreci basitleştirir ve kullanıcıların modelleri özelleştirip kendi modellerini oluşturmasını kolaylaştırır. Ollama macOS, Linux ve Windows için kullanılabilir. Bulut hizmetlerine güvenmeden LLM'leri denemek veya dağıtmak istiyorsanız harika bir araçtır. Ollama en doğrudan yöntemdir; aşağıdaki komutu çalıştırmanız yeterlidir.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst), Phi gibi modelleri tamamen kendi donanımınızda çalıştırmak için Microsoft'un çevrimdışı, cihaz üzerinde çalışan çalışma zamanıdır; Azure aboneliği, API anahtarı veya ağ bağlantısı gerekmez. Kullanılabilir en iyi yürütme sağlayıcısını (NPU, GPU veya CPU) otomatik olarak seçer ve OpenAI uyumlu bir uç nokta sunar; böylece mevcut `openai`/Azure AI Inference SDK kodunuzda çok az değişiklikle kullanılabilir. Başlamak için [Foundry Local belgelerine](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) göz atın.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Alternatif olarak SDK'yı doğrudan Python'da kullanın:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**GenAI için ONNX Runtime**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst), platformlar arası bir çıkarım ve eğitim makine öğrenimi hızlandırıcısıdır. Üretken Yapay Zekâ için ONNX Runtime (GENAI), üretken yapay zekâ modellerini çeşitli platformlarda verimli bir şekilde çalıştırmanıza yardımcı olan güçlü bir araçtır. 

## ONNX Runtime nedir?
ONNX Runtime, makine öğrenimi modellerinin yüksek performanslı çıkarımını sağlayan açık kaynaklı bir projedir. Makine öğrenimi modellerini temsil etmek için standart olan Open Neural Network Exchange (ONNX) biçimindeki modelleri destekler. ONNX Runtime çıkarımı, daha hızlı müşteri deneyimleri ve daha düşük maliyetler sağlayabilir; PyTorch ve TensorFlow/Keras gibi derin öğrenme çerçevelerinin yanı sıra scikit-learn, LightGBM, XGBoost gibi klasik makine öğrenimi kütüphanelerindeki modelleri de destekler. ONNX Runtime farklı donanım, sürücü ve işletim sistemleriyle uyumludur; grafik optimizasyonları ve dönüşümlerinin yanı sıra uygun durumlarda donanım hızlandırıcılarından yararlanarak en iyi performansı sunar.

## Üretken Yapay Zekâ nedir?
Üretken yapay zekâ, eğitildiği verilere dayanarak metin, görüntü veya müzik gibi yeni içerikler üretebilen yapay zekâ sistemlerini ifade eder. GPT-3 gibi dil modelleri ve Stable Diffusion gibi görüntü oluşturma modelleri buna örnektir. GenAI için ONNX Runtime kütüphanesi; ONNX Runtime ile çıkarım, logits işleme, arama ve örnekleme ile KV önbellek yönetimi dahil olmak üzere ONNX modelleri için üretken yapay zekâ döngüsünü sağlar.

## GENAI için ONNX Runtime
GENAI için ONNX Runtime, üretken yapay zekâ modellerini desteklemek üzere ONNX Runtime'ın yeteneklerini genişletir. İşte bazı önemli özellikleri:

- **Geniş Platform Desteği:** Windows, Linux, macOS, Android ve iOS dahil olmak üzere çeşitli platformlarda çalışır.
- **Model Desteği:** LLaMA, GPT-Neo, BLOOM ve daha fazlası gibi birçok popüler üretken yapay zekâ modelini destekler.
- **Performans Optimizasyonu:** NVIDIA GPU'ları, AMD GPU'ları ve daha fazlası2 gibi farklı donanım hızlandırıcıları için optimizasyonlar içerir.
- **Kullanım Kolaylığı:** Uygulamalara kolay entegrasyon sağlayan API'ler sunar; böylece çok az kodla metin, görüntü ve diğer içerikleri oluşturabilirsiniz
- Kullanıcılar üst düzey bir generate() yöntemini çağırabilir veya modelin her yinelemesini bir döngüde çalıştırarak her seferinde bir belirteç oluşturabilir ve isteğe bağlı olarak döngü içinde oluşturma parametrelerini güncelleyebilir.
- ONNX Runtime ayrıca belirteç dizileri oluşturmak için greedy/beam search ve TopP, TopK örnekleme desteğine ve tekrarlama cezaları gibi yerleşik logits işleme özelliklerine sahiptir. Özel puanlamayı da kolayca ekleyebilirsiniz.

## Başlarken
GENAI için ONNX Runtime'ı kullanmaya başlamak için şu adımları izleyebilirsiniz:

### ONNX Runtime'ı yükleyin:
```Python
pip install onnxruntime
```
### Üretken Yapay Zekâ Uzantılarını yükleyin:
```Python
pip install onnxruntime-genai
```

### Bir Model Çalıştırın: İşte Python'da basit bir örnek:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Demo: Phi-3.5-Vision'ı çağırmak için ONNX Runtime GenAI kullanımı


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Diğerleri**

ONNX Runtime, Ollama ve Foundry Local referans yöntemlerine ek olarak, farklı üreticilerin sunduğu model referans yöntemlerini kullanarak nicelleştirilmiş modeller için de referans uygulamasını tamamlayabiliriz. Örneğin, Apple Metal ile Apple MLX çerçevesi, NPU ile Qualcomm QNN, CPU/GPU ile Intel OpenVINO vb. Daha fazla içeriğe [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst) üzerinden de ulaşabilirsiniz.


## Daha Fazla

Phi-3/3.5 Ailesi'nin temellerini öğrendik, ancak SLM hakkında daha fazla bilgi edinmek için daha fazlasını öğrenmemiz gerekiyor. Yanıtları Phi-3 Cookbook'ta bulabilirsiniz. Daha fazla bilgi edinmek isterseniz lütfen [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst) sayfasını ziyaret edin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->