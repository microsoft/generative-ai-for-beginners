# Yeni Başlayanlar İçin Üretken Yapay Zekâda Küçük Dil Modellerine Giriş
Üretken yapay zekâ, yeni içerikler oluşturabilen sistemler geliştirmeye odaklanan, yapay zekânın büyüleyici bir alanıdır. Bu içerikler metin ve görsellerden müziğe, hatta tümüyle sanal ortamlara kadar uzanabilir. Üretken yapay zekânın en heyecan verici uygulamalarından biri dil modelleri alanındadır.

## Küçük Dil Modelleri Nedir?

Küçük Dil Modeli (SLM) büyük bir dil modelinin (LLM)küçültülmüş bir çeşididir; LLM’lerin mimari ilkelerinin ve tekniklerinin çoğundan yararlanırken hesaplama kaynaklarına duyduğu ihtiyaç önemli ölçüde daha azdır. 

SLM’ler, insan benzeri metinler üretmek üzere tasarlanmış dil modellerinin bir alt kümesidir. GPT-4 gibi daha büyük modellerden farklı olarak SLM’ler daha kompakt ve verimlidir; bu da onları hesaplama kaynaklarının sınırlı olduğu uygulamalar için ideal kılar. Daha küçük boyutlarına rağmen çeşitli görevleri yerine getirebilirler. SLM’ler genellikle LLM’leri sıkıştırarak veya damıtarak oluşturulur; amaç, özgün modelin işlevselliğinin ve dil becerilerinin önemli bir bölümünü korumaktır. Model boyutundaki bu küçülme genel karmaşıklığı azaltarak SLM’leri hem bellek kullanımı hem de hesaplama gereksinimleri açısından daha verimli hâle getirir. Bu optimizasyonlara rağmen SLM’ler, doğal dil işleme alanında çok çeşitli (NLP) görevlerini yerine getirebilir:

- Metin üretimi: Tutarlı ve bağlama uygun cümleler ya da paragraflar oluşturma.
- Metin tamamlama: Verilen bir isteme göre cümlelerin devamını tahmin edip tamamlama.
- Çeviri: Metni bir dilden başka bir dile aktarma.
- Özetleme: Uzun metinleri daha kısa ve kolay anlaşılır özetlere dönüştürme.

Daha büyük modellerle karşılaştırıldığında performans veya anlama derinliğinden bir miktar ödün verilebilir. 

## Küçük Dil Modelleri Nasıl Çalışır?
SLM’ler büyük miktarda metin verisiyle eğitilir. Eğitim sırasında dilin örüntülerini ve yapılarını öğrenerek hem dilbilgisi açısından doğru hem de bağlama uygun metinler üretirler. Eğitim süreci şunları içerir:

- Veri toplama: Çeşitli kaynaklardan büyük metin veri kümeleri derleme.
- Ön işleme: Verileri eğitim için uygun hâle getirmek üzere temizleme ve düzenleme.
- Eğitim: Modele metni nasıl anlayacağını ve üreteceğini öğretmek için makine öğrenimi algoritmalarından yararlanma.
- İnce ayar: Belirli görevlerdeki performansını iyileştirmek için modeli ayarlama.

SLM’lerin geliştirilmesi; kaynak gereksinimleri yüksek olduğu için tam ölçekli LLM’lerin kullanışsız olabileceği mobil cihazlar veya uç bilişim platformları gibi kaynakların kısıtlı olduğu ortamlarda çalıştırılabilen modellere yönelik artan ihtiyaca karşılık gelir. Verimliliğe odaklanan SLM’ler, performans ile erişilebilirliği dengeler ve böylece çeşitli alanlarda daha geniş kullanım olanağı sağlar.

![slm](../../../translated_images/tr/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Öğrenme Hedefleri

Bu derste SLM bilgisini tanıtmayı ve metin içeriği, görme ve MoE alanlarındaki farklı senaryoları öğrenmek için Microsoft Phi-3 ile birlikte ele almayı amaçlıyoruz.

Bu dersin sonunda aşağıdaki soruları yanıtlayabiliyor olmalısınız:

- SLM nedir?
- SLM ile LLM arasındaki fark nedir?
- Microsoft Phi-3/3.5 Ailesi nedir?
- Microsoft Phi-3/3.5 Ailesiyle çıkarım nasıl yapılır?

Hazır mısınız? Haydi başlayalım. Aşağıdaki Phi-3/3.5 karşılaştırmaları dersin
öğrenme hedefleri olarak kalıyor. [Foundry Local metin tanılama aracı](#foundry-local-text-diagnostic)
ayrı bir önbelleğe alınmış Phi modelini denetler; görme veya
uzman karışımı alıştırmalarını tamamlamaz.

## Büyük Dil Modelleri (LLM’ler) ile Küçük Dil Modelleri (SLM’ler)

Hem LLM’ler hem de SLM’ler olasılıksal makine öğreniminin temel ilkeleri üzerine kuruludur; mimari tasarımlarında, eğitim yöntemlerinde, veri üretim süreçlerinde ve model değerlendirme tekniklerinde benzer yaklaşımları izlerler. Bununla birlikte, bu iki model türünü birbirinden ayıran birkaç önemli etken vardır.

## Küçük Dil Modellerinin Uygulamaları

SLM’lerin aşağıdakiler de dâhil olmak üzere çok çeşitli uygulamaları vardır:

- Sohbet botları: Müşteri desteği sağlama ve kullanıcılarla sohbet biçiminde etkileşim kurma.
- İçerik oluşturma: Fikir üreterek, hatta makalelerin tamamını taslak hâlinde yazarak yazarlara yardımcı olma.
- Eğitim: Öğrencilere yazılı ödevlerinde veya yeni diller öğrenmelerinde yardımcı olma.
- Erişilebilirlik: Engelli bireyler için metinden konuşmaya sistemleri gibi araçlar oluşturma.

**Boyut**
  
LLM’lerle SLM’ler arasındaki temel farklardan biri model ölçeğidir. ChatGPT (GPT-4)gibi LLM’ler tahminen 1,76 trilyon parametre içerebilirken Mistral 7B gibi açık kaynaklı SLM’ler çok daha az, yaklaşık 7 milyar parametreyle tasarlanmıştır. Bu farkın başlıca nedeni model mimarisi ve eğitim süreçlerindeki farklılıklardır. Örneğin ChatGPT, kodlayıcı-kod çözücü çerçevesinde öz dikkat mekanizması kullanırken Mistral 7B, yalnızca kod çözücü kullanan bir modelde daha verimli eğitime olanak tanıyan kayan pencere dikkatini kullanır. Bu mimari farklılık, modellerin karmaşıklığı ve performansı üzerinde önemli etkiler yaratır.

**Anlama**

SLM’ler genellikle belirli alanlarda performans gösterecek şekilde optimize edilir. Bu nedenle son derece uzmanlaşmış olsalar da birden fazla bilgi alanında geniş bağlamı anlama becerileri sınırlı olabilir. Buna karşılık LLM’ler, insan benzeri zekâyı daha kapsamlı düzeyde taklit etmeyi amaçlar. Büyük ve çeşitli veri kümeleri üzerinde eğitilen LLM’ler, farklı alanlarda başarılı olacak şekilde tasarlanır; bu da onlara daha fazla çok yönlülük ve uyarlanabilirlik kazandırır. Sonuç olarak LLM’ler, doğal dil işleme ve programlama gibi daha geniş bir yelpazedeki sonraki görevler için daha uygundur.

**Hesaplama**

LLM’lerin eğitimi ve dağıtımı, büyük ölçekli GPU kümeleri dâhil olmak üzere çoğu zaman ciddi hesaplama altyapısı gerektiren yoğun kaynak kullanımlı süreçlerdir. Örneğin ChatGPT gibi bir modeli sıfırdan eğitmek, uzun süre boyunca binlerce GPU kullanılmasını gerektirebilir. Buna karşılık parametre sayıları daha düşük olan SLM’ler, hesaplama kaynakları açısından daha erişilebilirdir. Mistral 7B gibi modeller, orta düzey GPU kapasitesine sahip yerel makinelerde eğitilip çalıştırılabilir; ancak eğitim için birden fazla GPU’da yine de birkaç saat gerekir.

**Önyargı**

Önyargı, büyük ölçüde eğitim verilerinin niteliğinden kaynaklanan ve LLM’lerde bilinen bir sorundur. Bu modeller çoğu zaman internette herkese açık ham verilere dayanır. Bu veriler bazı grupları olduğundan az gösterebilir veya yanlış yansıtabilir, hatalı etiketler içerebilir ya da lehçe, coğrafi farklılıklar ve dilbilgisi kurallarından kaynaklanan dilsel önyargıları yansıtabilir. Ayrıca, dikkatli bir ince ayar yapılmadığında LLM mimarilerinin karmaşıklığı önyargıyı istemeden artırabilir. Öte yandan, daha kısıtlı ve alana özgü veri kümeleriyle eğitilen SLM’ler bu tür önyargılara doğaları gereği daha az açıktır; ancak önyargıdan tamamen muaf değildirler.

**Çıkarım**

SLM’lerin daha küçük boyutu, çıkarım hızı açısından önemli bir avantaj sağlar; kapsamlı paralel işleme gerek kalmadan yerel donanımda verimli çıktılar üretebilirler. Buna karşılık LLM’ler boyutları ve karmaşıklıkları nedeniyle kabul edilebilir çıkarım sürelerine ulaşmak için genellikle önemli ölçüde paralel hesaplama kaynağı gerektirir. Birden fazla eşzamanlı kullanıcı, özellikle büyük ölçekte kullanıldıklarında, LLM’lerin yanıt sürelerini daha da uzatır.

Özetle, LLM’ler ve SLM’ler makine öğreniminde aynı temel dayanağı paylaşsa da model boyutu, kaynak gereksinimleri, bağlamı anlama, önyargıya açıklık ve çıkarım hızı bakımından önemli ölçüde farklılaşırlar. Bu farklılıklar, hangi kullanım senaryolarına daha uygun olduklarını belirler: LLM’ler daha çok yönlü ancak kaynak tüketimi yüksekken SLM’ler daha düşük hesaplama gereksinimleriyle belirli alanlarda verimlilik sunar.

***Not: Bu derste SLM’yi örnek olarak Microsoft Phi-3 / 3.5’i kullanarak tanıtacağız.***

## Phi-3’ü Tanıtma / Phi-3.5 Ailesi

Phi-3 / 3.5 Ailesi başlıca metin, görme ve Agent (MoE) uygulama senaryolarını hedefler:

### Phi-3 / 3.5 Instruct

Başlıca metin üretimi, sohbet tamamlama ve içerik bilgilerinin çıkarılması gibi amaçlarla kullanılır.

**Phi-3-mini**

3,8B parametreli dil modeli Microsoft Foundry’de sunulmuş ve Hugging Face ile Ollama üzerinden dağıtılmıştır. Microsoft tarafından barındırılan teklifi artık kullanım dışıdır; indirilebilir ağırlıklar ve yerel çalışma ortamları ayrıca denetlenmelidir. Phi-3 modelleri, temel kıyaslama testlerinde aynı veya daha büyük boyutlardaki dil modellerinden önemli ölçüde daha iyi performans gösterir (aşağıdaki kıyaslama değerlerine bakın; yüksek değerler daha iyidir). Phi-3-mini, kendisinin iki katı boyutundaki modellerden daha iyi performans gösterirken Phi-3-small ve Phi-3-medium, GPT-3.5 dâhil daha büyük modelleri geride bırakır.

**Phi-3-small ve medium**

Yalnızca 7B parametreyle Phi-3-small, çeşitli dil, akıl yürütme, kodlama ve matematik kıyaslama testlerinde GPT-3.5T’yi geride bırakır.

14B parametreli Phi-3-medium da bu eğilimi sürdürerek Gemini 1.0 Pro’dan daha iyi performans gösterir.

**Phi-3.5-mini**

Bunu Phi-3-mini’nin geliştirilmiş sürümü olarak düşünebiliriz. Parametre sayısı değişmese de birden fazla dili destekleme becerisi iyileştirilmiştir (20’den fazla dili destekler: Arapça, Çince, Çekçe, Danca, Felemenkçe, İngilizce, Fince, Fransızca, Almanca, İbranice, Macarca, İtalyanca, Japonca, Korece, Norveççe, Lehçe, Portekizce, Rusça, İspanyolca, İsveççe, Tayca, Türkçe ve Ukraynaca) ve uzun bağlam desteği güçlendirilmiştir.

3,8B parametreli Phi-3.5-mini, aynı boyuttaki dil modellerinden daha iyi performans gösterir ve kendisinin iki katı boyutundaki modellerle eşdeğer düzeydedir.

### Phi-3 / 3.5 Vision

Phi-3’ün Instruct modelini/Phi-3.5’in anlama becerisi olarak düşünebiliriz; Vision ise Phi’ye dünyayı anlaması için gözler kazandırır.


**Phi-3-Vision**

Yalnızca 4,2B parametreye sahip Phi-3-vision, genel görsel akıl yürütme, OCR, tablo ve diyagram anlama görevlerinde Claude-3 Haiku ve Gemini 1.0 Pro V gibi daha büyük modelleri geride bırakarak bu eğilimi sürdürür.


**Phi-3.5-Vision**

Phi-3.5-Vision da Phi-3-Vision’ın geliştirilmiş sürümüdür ve birden fazla görsel desteği ekler. Bunu görme becerisinde bir iyileştirme olarak düşünebilirsiniz: yalnızca görselleri görmekle kalmaz, videoları da görebilirsiniz.

Phi-3.5-vision, OCR, tablo ve grafik anlama görevlerinde Claude-3.5 Sonnet ve Gemini 1.5 Flash gibi daha büyük modellerden daha iyi performans gösterir; genel görsel bilgiye dayalı akıl yürütme görevlerinde ise onlarla eşdeğer düzeydedir. Çoklu kare girişi destekler; başka bir deyişle birden fazla girdi görseli üzerinde akıl yürütme yapabilir.


### Phi-3.5-MoE

***Uzman Karışımı(MoE)*** modellerin çok daha az hesaplama kaynağıyla ön eğitimden geçirilmesini sağlar. Böylece yoğun bir modelle aynı hesaplama bütçesini kullanarak model veya veri kümesi boyutunu önemli ölçüde artırabilirsiniz. Özellikle bir MoE modeli, ön eğitim sırasında yoğun modelle aynı kaliteye çok daha hızlı ulaşmalıdır.

Phi-3.5-MoE, 16 adet 3,8B uzman modülünden oluşur. Yalnızca 6,6B etkin parametreye sahip Phi-3.5-MoE, çok daha büyük modellerle benzer düzeyde akıl yürütme, dil anlama ve matematik becerisi sunar

Phi-3/3.5 Ailesi modellerini farklı senaryolara göre kullanabiliriz. LLM’lerden farklı olarak Phi-3/3.5-mini veya Phi-3/3.5-Vision’ı uç cihazlarda dağıtabilirsiniz.


## Phi-3/3.5 Ailesi Modelleri Nasıl Kullanılır?

Phi-3’ü kullanmayı/3.5’in farklı senaryolarda kullanılmasını amaçlıyoruz. Sonraki adımda Phi-3’ü/3.5’i farklı senaryolara göre kullanacağız.

![phi3](../../../translated_images/tr/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Bulut API’leri Üzerinden Çıkarım

**Microsoft Foundry Modelleri**

> **Not:** GitHub Models, Temmuz 2026’nın sonunda kullanımdan kaldırıldı. [Microsoft Foundry Modelleri](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) doğrudan yerine geçen hizmettir.

> **Yaşam döngüsü engeli (11 Aralık 2026 tarihinde denetlendi):** Phi-3/3.5’in barındırılan teklifleri Microsoft Foundry’den kaldırıldı. Barındırılan Phi-4 ardıllarının kullanım süresi **17 Ocak 2027’de**, dolacağından kursun **11 Haziran 2027** inceleme kesim tarihini karşılamazlar. Bunları altı aylık ikameler olarak kullanıma almayın. Bkz. [sağlayıcı yaşam döngüsü incelemesi](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Aşağıdaki karşılaştırmalar, güncel bir dağıtım önerisini değil, özgün eğitim senaryolarını gösterir.
İndirilebilir ağırlıkların, yerel çalışma ortamlarının ve üçüncü taraf
barındırma hizmetlerinin lisans ve destek politikaları ayrıdır; bunların hiçbiri,
Microsoft tarafından barındırılan bir teklifin kullanım dışı bırakılma tarihine göre onaylanmış değildir.

- Demo: Çince senaryolarda Phi-3-mini ile Phi-3.5-mini’nin etkilerinin karşılaştırılması

![phi3](../../../translated_images/tr/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/tr/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Bulut tabanlı metin, görme ve MoE alıştırmaları; gerekli öğrenme süresi boyunca desteklenen bir Phi
barındırma yolunun doğrulanmasına kadar engellenmiştir. Yalnızca metin işleyen bir model
görme modelinin yerini alamaz; yoğun modelle çıkarım yapmak da
MoE’yi göstermez. [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
uygulamaya ilişkin arka plan bilgileri sağlar; ancak örneklerinin de yukarıdaki yaşam döngüsü
ve yetenek denetimlerinden geçirilmesi gerekir.


**NVIDIA NIM**

Bulut tabanlı Microsoft Foundry Modelleri kataloğuna ek olarak, ilgili çağrıları tamamlamak için [NVIDIA NIM’i](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) de kullanabilirsiniz. Phi-3’ün API çağrılarını tamamlamak için NVIDIA NIM’i ziyaret edebilirsiniz./3.5 Ailesi. NVIDIA NIM (NVIDIA Inference Microservices) geliştiricilerin yapay zekâ modellerini bulutlar, veri merkezleri ve iş istasyonları dâhil çeşitli ortamlarda verimli biçimde dağıtmasına yardımcı olmak üzere tasarlanmış, hızlandırılmış çıkarım mikro hizmetlerinden oluşan bir koleksiyondur.

NVIDIA NIM'in bazı temel özellikleri şunlardır:

- **Kolay Dağıtım:** NIM, AI modellerinin tek bir komutla dağıtılmasını sağlayarak mevcut iş akışlarına entegrasyonu kolaylaştırır.
- **Optimize Edilmiş Performans:** Düşük gecikme ve yüksek verim sağlamak için TensorRT ve TensorRT-LLM gibi NVIDIA'nın önceden optimize edilmiş çıkarım motorlarından yararlanır.
- **Ölçeklenebilirlik:** NIM, Kubernetes üzerinde otomatik ölçeklendirmeyi destekleyerek değişken iş yüklerini etkili bir şekilde yönetmesini sağlar.
- **Güvenlik ve Denetim:** Kuruluşlar, NIM mikro hizmetlerini kendi yönettikleri altyapıda barındırarak verileri ve uygulamaları üzerindeki denetimi koruyabilir.
- **Standart API'ler:** NIM, sektör standardı API'ler sunarak sohbet robotları, AI asistanları ve daha fazlası gibi AI uygulamalarını oluşturmayı ve entegre etmeyi kolaylaştırır.

NIM, AI modellerinin dağıtımını ve operasyonel kullanıma alınmasını basitleştirmeyi ve NVIDIA GPU'larda verimli çalışmalarını sağlamayı amaçlayan NVIDIA AI Enterprise'ın bir parçasıdır.

- Demo: Phi-3.5-Vision-API'yi çağırmak için NVIDIA NIM kullanımı  [[Bu bağlantıya tıklayın](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3'ü Çalıştırma/3.5'i Yerel Olarak
Phi-3 veya GPT-3 gibi herhangi bir dil modeli için çıkarım, aldığı girdiye dayalı olarak yanıtlar ya da tahminler oluşturma sürecini ifade eder. Phi-3'e bir istem veya soru verdiğinizde model, eğitildiği verilerdeki örüntüleri ve ilişkileri analiz ederek en olası ve ilgili yanıtı çıkarsamak için eğitilmiş sinir ağını kullanır.

**Hugging Face Transformer**
Hugging Face Transformers, doğal dil işleme (NLP) ve diğer makine öğrenimi görevleri için tasarlanmış güçlü bir kütüphanedir. İşte kütüphaneyle ilgili bazı temel noktalar:

1. **Önceden Eğitilmiş Modeller**: Metin sınıflandırma, adlandırılmış varlık tanıma, soru yanıtlama, özetleme, çeviri ve metin oluşturma gibi çeşitli görevlerde kullanılabilecek binlerce önceden eğitilmiş model sunar.

2. **Çerçeveler Arası Birlikte Çalışabilirlik**: Kütüphane, PyTorch, TensorFlow ve JAX dahil olmak üzere birden çok derin öğrenme çerçevesini destekler. Böylece bir çerçevede model eğitip başka bir çerçevede kullanabilirsiniz.

3. **Çok Modlu Yetenekler**: Hugging Face Transformers, NLP'nin yanı sıra bilgisayarlı görü (ör. görüntü sınıflandırma, nesne algılama) ve ses işleme (ör. konuşma tanıma, ses sınıflandırma).

4. **Kullanım Kolaylığı**: Kütüphane, modelleri kolayca indirip ince ayar yapmaya yönelik API'ler ve araçlar sunarak hem yeni başlayanlar hem de uzmanlar için erişilebilir olmasını sağlar.

5. **Topluluk ve Kaynaklar**: Hugging Face, kullanıcıların başlamasına ve kütüphaneden en iyi şekilde yararlanmasına yardımcı olacak canlı bir topluluğa ve kapsamlı belgelere, öğreticilere ve kılavuzlara sahiptir.
[resmî belgeler](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) veya [GitHub deposu](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Bu, en yaygın kullanılan yöntemdir ancak GPU hızlandırması da gerektirir. Sonuçta Vision ve MoE gibi senaryolar çok fazla hesaplama gerektirir ve nicemlenmezlerse CPU'da çok yavaş çalışırlar.


- Demo: Phi-3.5-Instruct'ı çağırmak için Transformer kullanımı [Bu bağlantıya tıklayın](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Phi-3.5-Vision'ı çağırmak için Transformer kullanımı [Bu bağlantıya tıklayın](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Phi-3.5-MoE'yi çağırmak için Transformer kullanımı [Bu bağlantıya tıklayın](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) büyük dil modellerini çalıştırmayı kolaylaştırmak için tasarlanmış bir platformdur (LLM'leri) makinenizde yerel olarak çalıştırır. Llama 3.1, Phi 3, Mistral ve Gemma 2 gibi çeşitli modelleri destekler. Platform, model ağırlıklarını, yapılandırmayı ve verileri tek bir pakette bir araya getirerek süreci basitleştirir ve kullanıcıların kendi modellerini özelleştirmesini ve oluşturmasını kolaylaştırır. Ollama macOS, Linux ve Windows'ta kullanılabilir. Bulut hizmetlerine bağlı kalmadan LLM'leri denemek veya dağıtmak istiyorsanız harika bir araçtır. Ollama en doğrudan yöntemdir; yalnızca aşağıdaki komutu çalıştırmanız yeterlidir.


```bash

ollama run phi3.5

```

### Foundry Local metin tanılaması

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) çalıştırır
bulut aboneliği veya model API anahtarı gerektirmeden kendi donanımınızda çıkarım işlemini.
İlk kurulum, model indirmeleri ve yürütme sağlayıcısı indirmeleri için
ağ bağlantısı ve yeterli disk alanı gerekir. Bir **yürütme sağlayıcısı** ise
modeli CPU, GPU veya NPU üzerinde çalıştıran çalışma zamanı bileşenidir.

Bu isteğe bağlı tanılama, CLI'nin **0.14.0** ve önbelleğe alınmış CPU
varyantının **`Phi-4-mini-instruct-generic-cpu:5`**. hem CLI hem de OpenAI SDK istekleri
ile metin döndürdüğü doğrulandı. Hem [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
hem de [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
önizleme aşamasındadır: belgeleri, önceden bildirimde bulunmaksızın geriye dönük uyumsuz değişiklikler yapılabileceğini belirtir.
**Altı aylık destek süresi doğrulanmamıştır.** Bunu güncel bir metin
tanılaması olarak değerlendirin; bu dersi tamamlama veya bulut laboratuvarlarının yerine geçmez.

Çalışma zamanını şu kılavuzu kullanarak yükleyin: [Foundry Local kurulum kılavuzu](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Aşağıdakileri Codespaces içinde veya bir geliştirme
kapsayıcısında değil, yerel makinenizde çalıştırın. CLI 0.14.0'da mevcut sunucuyu ve seçili modeli inceleyin:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Çalışan bir sunucu yoksa şu komutla başlatın: `foundry server start`. Seçili
model önbelleğe alınmamışsa önce lisansını, indirme boyutunu ve desteklenen
donanımı inceleyin. İndirme ayrı ve açık bir işlemdir:

```shell
foundry model download phi-4-mini
```

Model önbelleğe alındıktan sonra kısa bir isteği deneyin. Bu, oluşturma işlemini denetler; modelin
doğruluğunu veya destek süresini değil:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Ardından, `openai` paketinin yüklü olduğu dersin Python ortamını kullanın.
Depo kök dizininden şu komutu çalıştırın: [Python tanılama betiği](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Betik, sunucunun mevcut yerel döngü adresini ve CLI tarafından seçilen gerçek model kimliğini
okur. Model indirmez, sunucu başlatmaz veya bulut kimlik bilgilerini kullanmaz.
Bağlantı noktası çalıştırmalar arasında değişebilir; bu nedenle eski bir adresi kopyalamayın.
Seçili model önbelleğe alınmamışsa veya sunucu hazır değilse, bir
açıklama vererek işlemi durdurur.

Foundry Local burada bulut `/v1/chat/completions` yolu yerine
`/openai/v1/responses` kullanılır. Yer tutucu anahtar yalnızca OpenAI
istemci arayüzü için gereklidir; Azure gizli anahtarı değildir. Yalnızca uç noktayı değiştirmek, dersin Responses geçmişi, gömmeler, görüntüler, barındırılan aracıları veya
ince ayar alıştırmalarını yerel ortama taşıyamaz.
Bu tanılamada yerel Vision, MoE veya araç yürütme alıştırmalarının hiçbiri
doğrulanmamıştır.

**Üretken AI için ONNX Runtime**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) platformlar arası bir çıkarım ve eğitim makine öğrenimi hızlandırıcısıdır. Üretken AI için ONNX Runtime (GENAI) üretken AI modellerini çeşitli platformlarda verimli bir şekilde çalıştırmanıza yardımcı olan güçlü bir araçtır. 

## ONNX Runtime nedir?
ONNX Runtime, makine öğrenimi modellerinin yüksek performanslı çıkarımını sağlayan açık kaynaklı bir projedir. Open Neural Network Exchange (ONNX) biçimindeki modelleri destekler. Bu biçim, makine öğrenimi modellerini temsil etmek için bir standarttır. ONNX Runtime çıkarımı, daha hızlı müşteri deneyimleri ve daha düşük maliyetler sağlayabilir; PyTorch ve TensorFlow/Keras gibi derin öğrenme çerçevelerinin yanı sıra scikit-learn, LightGBM, XGBoost vb. klasik makine öğrenimi kütüphanelerinden gelen modelleri de destekler. ONNX Runtime farklı donanım, sürücü ve işletim sistemleriyle uyumludur ve uygun olduğunda donanım hızlandırıcılarından, grafik optimizasyonlarından ve dönüşümlerinden yararlanarak en iyi performansı sunar.

## Üretken AI nedir?
Üretken AI, metin, görüntü veya müzik gibi yeni içerikleri, eğitildiği verilere dayanarak oluşturabilen AI sistemlerini ifade eder. GPT-3 gibi dil modelleri ve Stable Diffusion gibi görüntü oluşturma modelleri buna örnektir. GenAI için ONNX Runtime kütüphanesi; ONNX Runtime ile çıkarım, logits işleme, arama ve örnekleme ile KV önbellek yönetimi dahil olmak üzere ONNX modelleri için üretken AI döngüsünü sağlar.

## GENAI için ONNX Runtime
GENAI için ONNX Runtime, üretken AI modellerini desteklemek üzere ONNX Runtime'ın yeteneklerini genişletir. İşte bazı temel özellikleri:

- **Geniş Platform Desteği:** Windows, Linux, macOS, Android ve iOS dahil olmak üzere çeşitli platformlarda çalışır.
- **Model Desteği:** LLaMA, GPT-Neo, BLOOM ve daha fazlası gibi birçok popüler üretken AI modelini destekler.
- **Performans Optimizasyonu:** NVIDIA GPU'ları, AMD GPU'ları ve daha fazlası gibi farklı donanım hızlandırıcıları için optimizasyonlar içerir.
- **Kullanım Kolaylığı:** Uygulamalara kolay entegrasyon için API'ler sunar; böylece en az kodla metin, görüntü ve diğer içerikleri oluşturabilirsiniz.
- Kullanıcılar üst düzey bir generate() yöntemini çağırabilir veya modelin her yinelemesini bir döngüde çalıştırarak her seferinde bir belirteç oluşturabilir ve isteğe bağlı olarak döngü içinde oluşturma parametrelerini güncelleyebilir.
- ONNX Runtime ayrıca açgözlü arama/ve belirteç dizileri oluşturmak için beam search ile TopP ve TopK örneklemesini, ayrıca tekrarlama cezaları gibi yerleşik logits işlemeyi destekler. Özel puanlama da kolayca ekleyebilirsiniz.

## Başlarken
GENAI için ONNX Runtime'ı kullanmaya başlamak için şu adımları izleyebilirsiniz:

### ONNX Runtime'ı yükleyin:
```Python
pip install onnxruntime
```
### Üretken AI uzantılarını yükleyin:
```Python
pip install onnxruntime-genai
```

### Bir modeli çalıştırın: Python'da basit bir örnek:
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

ONNX Runtime, Ollama ve Foundry Local referans yöntemlerine ek olarak, farklı üreticilerin sunduğu model referans yöntemlerine dayalı nicemlenmiş modeller için de referans uygulamasını tamamlayabiliriz. Örneğin Apple Metal ile Apple MLX çerçevesi, NPU ile Qualcomm QNN, CPU/ve GPU vb. Daha fazla içeriğe şuradan da ulaşabilirsiniz: [Phi-3 Yemek Kitabı](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Daha Fazla

Phi-3'ün temellerini öğrendik/3.5 Ailesi'ni öğrendik; ancak SLM hakkında daha fazla bilgi edinmek için daha fazla bilgiye ihtiyacımız var. Yanıtları Phi-3 Yemek Kitabı'nda bulabilirsiniz. Daha fazlasını öğrenmek istiyorsanız lütfen şu adresi ziyaret edin: [Phi-3 Yemek Kitabı](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->