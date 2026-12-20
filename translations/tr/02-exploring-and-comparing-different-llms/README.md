# Farklı LLM’leri keşfetme ve karşılaştırma

[![Farklı LLM’leri keşfetme ve karşılaştırma](../../../translated_images/tr/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın_

Önceki derste, Üretken Yapay Zekânın teknoloji dünyasını nasıl değiştirdiğini, Büyük Dil Modellerinin (LLM’ler) nasıl çalıştığını ve girişimimiz gibi bir işletmenin bunları kendi kullanım senaryolarına nasıl uygulayıp büyüyebileceğini gördük! Bu bölümde, artılarını ve eksilerini anlamak için farklı büyük dil modeli (LLM) türlerini karşılaştırıp değerlendireceğiz.

Girişimimizin yolculuğundaki bir sonraki adım, mevcut LLM dünyasını keşfetmek ve kullanım senaryomuz için hangilerinin uygun olduğunu anlamaktır.

## Giriş

Bu derste ele alınacak konular:

- Mevcut LLM dünyasındaki farklı türler.
- Azure’da kullanım senaryonuz için farklı modelleri test etme, yineleme ve karşılaştırma.
- Bir LLM’nin nasıl dağıtılacağı.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Kullanım senaryonuz için doğru modeli seçmek.
- Modelinizin performansını nasıl test edeceğinizi, yineleyeceğinizi ve iyileştireceğinizi anlamak.
- İşletmelerin modelleri nasıl dağıttığını bilmek.

## Farklı LLM türlerini anlama

LLM’ler mimarilerine, eğitim verilerine ve kullanım senaryolarına göre farklı şekillerde sınıflandırılabilir. Bu farklılıkları anlamak, girişimimizin senaryoya uygun modeli seçmesine ve performansı nasıl test edip yineleyeceğini ve iyileştireceğini anlamasına yardımcı olur.

Pek çok farklı LLM modeli türü vardır; model seçiminiz onları ne amaçla kullanacağınıza, verilerinize, ne kadar ödemeye hazır olduğunuza ve daha fazlasına bağlıdır.

Modelleri metin, ses, video, görüntü üretimi ve benzeri amaçlarla kullanmayı hedeflemenize bağlı olarak farklı bir model türü seçebilirsiniz.

- **Ses ve konuşma tanıma**. Whisper tarzı modeller, genel amaçlı konuşma tanıma modelleri olarak kullanışlılığını koruyor; ancak üretim ortamlarına yönelik seçenekler arasında artık `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` gibi daha yeni konuşmayı metne dönüştürme modelleri ve konuşmacı ayrıştırma çeşitleri de bulunuyor. Senaryonuz için dil kapsamını, konuşmacı ayrıştırmayı, gerçek zamanlı desteği, gecikmeyi ve maliyeti değerlendirin. Daha fazla bilgiyi [OpenAI konuşmayı metne dönüştürme belgelerinde](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst) bulabilirsiniz.

- **Görüntü üretimi**. DALL-E ve Midjourney, bilinen görüntü üretimi seçenekleridir; ancak mevcut OpenAI görüntü API’leri, `gpt-image-2` gibi GPT Image modellerini temel alırken Stable Diffusion, Imagen, Flux ve diğer model aileleri de yaygın seçenekler arasındadır. İstemlere bağlılığı, düzenleme desteğini, stil denetimini, güvenlik gereksinimlerini ve lisans koşullarını karşılaştırın. Daha fazla bilgi için [OpenAI görüntü üretimi kılavuzuna](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) ve bu müfredatın 9. bölümüne bakın.

- **Metin üretimi**. Metin modelleri artık en gelişmiş modelleri, akıl yürütme modellerini, daha düşük gecikmeli küçük modelleri ve açık ağırlıklı modelleri kapsıyor. Güncel örnekler arasında OpenAI GPT-5.x modelleri, Anthropic Claude 4.x modelleri, Google Gemini 3.x modelleri, Meta Llama 4 modelleri ve Mistral modelleri yer alıyor. Yalnızca yayın tarihine veya fiyata göre seçim yapmayın; görev kalitesini, gecikmeyi, bağlam penceresini, araç kullanımını, güvenlik davranışını, bölgesel kullanılabilirliği ve toplam maliyeti karşılaştırın. [Microsoft Foundry model kataloğu](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst), Azure’da kullanılabilen modelleri karşılaştırmak için iyi bir yerdir.

- **Çoklu kip**. Günümüzdeki pek çok model metnin ötesindeki verileri de işleyebilir. Bazıları görüntü, ses veya video girdilerini kabul eder; bazıları araçları çağırabilir; özel modeller ise görüntü, ses veya video üretebilir. Örneğin mevcut OpenAI modelleri metin ve görüntü girdilerini destekler; Gemini modelleri çeşidine bağlı olarak metin, kod, görüntü, ses ve video girdilerini destekleyebilir; Llama 4 Scout ve Maverick ise doğal olarak çok kipli, açık ağırlıklı modellerdir. Bir iş akışını belirli bir model etrafında oluşturmadan önce desteklenen girdi ve çıktı kipleri için her zaman model kartını kontrol edin.

Bir model seçtiğinizde bazı temel özelliklere sahip olursunuz, ancak bunlar yeterli olmayabilir. Çoğu zaman, LLM’ye bir şekilde aktarmanız gereken şirkete özgü verileriniz vardır. Bunun için birkaç farklı yaklaşım bulunuyor; ayrıntılarına sonraki bölümlerde değineceğiz.

### Temel Modeller ve LLM’ler

Temel Model terimi [Stanford araştırmacıları tarafından ortaya atılmış](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) ve aşağıdaki ölçütlerden bazılarını karşılayan bir yapay zekâ modeli olarak tanımlanmıştır:

- **Gözetimsiz öğrenme veya öz denetimli öğrenme kullanılarak eğitilirler**; yani etiketsiz çok kipli veriler üzerinde eğitilirler ve eğitim sürecinde insan tarafından veri açıklaması veya etiketlemesi gerektirmezler.
- **Çok büyük modellerdir**; milyarlarca parametreyle eğitilmiş çok derin sinir ağlarını temel alırlar.
- **Genellikle diğer modeller için bir ‘temel’ görevi görmeleri amaçlanır**; yani ince ayar yapılarak üzerine başka modellerin kurulabileceği bir başlangıç noktası olarak kullanılabilirler.

![Temel Modeller ve LLM’ler](../../../translated_images/tr/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Görsel kaynağı: [Essential Guide to Foundation Models and Large Language Models | by Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Bu ayrımı daha da netleştirmek için ChatGPT’yi tarihsel bir örnek olarak ele alalım. ChatGPT’nin ilk sürümlerinde temel model olarak GPT-3.5 kullanılmıştır. OpenAI daha sonra sohbet robotları gibi konuşma senaryolarında daha iyi performans gösteren, ayarlanmış bir sürüm oluşturmak için sohbete özgü veriler ve hizalama teknikleri kullanmıştır. Modern yapay zekâ hizmetleri genellikle çeşitli model sürümleri arasında yönlendirme yapar; bu nedenle hizmetin adıyla altta yatan modelin adı her zaman aynı şey değildir.

![Temel Model](../../../translated_images/tr/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Görsel kaynağı: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Açık Ağırlıklı/Açık Kaynaklı ve Tescilli Modeller

LLM’leri sınıflandırmanın bir başka yolu, açık ağırlıklı, açık kaynaklı veya tescilli olup olmadıklarına bakmaktır.

Açık kaynaklı ve açık ağırlıklı modeller, model dosyalarını inceleme, indirme veya özelleştirme amacıyla sunar; ancak lisansları farklılık gösterir. Bazıları tamamen açık kaynaklıyken bazıları kullanım kısıtlamaları olan açık ağırlıklı modellerdir. Bir işletmenin dağıtım, veri yerelliği, maliyet veya özelleştirme üzerinde daha fazla denetime ihtiyaç duyduğu durumlarda faydalı olabilirler. Bununla birlikte, ekiplerin bunları üretim ortamında kullanmadan önce lisans koşullarını, hizmet sunma maliyetlerini, bakımı, güvenlik güncellemelerini ve değerlendirme kalitesini gözden geçirmesi gerekir. Örnekler arasında [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), bazı [Mistral modelleri](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) ve [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst) üzerinde barındırılan pek çok model bulunur.

Tescilli modeller bir sağlayıcıya aittir ve o sağlayıcı tarafından barındırılır. Bu modeller genellikle yönetilen üretim kullanımı için optimize edilmiştir; güçlü destek, güvenlik sistemleri, araç entegrasyonu ve ölçek sunabilirler. Ancak müşteriler genellikle model ağırlıklarını inceleyemez veya değiştiremez ve gizlilik, veri saklama, uyumluluk ve kabul edilebilir kullanım konularında sağlayıcının koşullarını incelemelidir. Örnekler arasında [OpenAI modelleri](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) ve [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst) bulunur.

### Gömme ve Görüntü Üretimi ile Metin ve Kod Üretimi

LLM’ler, ürettikleri çıktıya göre de sınıflandırılabilir.

Gömme vektörleri, metni gömme adı verilen ve girdi metninin sayısal bir temsili olan sayısal bir biçime dönüştürebilen model kümeleridir. Gömme vektörleri, makinelerin sözcükler veya cümleler arasındaki ilişkileri anlamasını kolaylaştırır ve sayısal verilerde daha iyi performans gösteren sınıflandırma modelleri veya kümeleme modelleri gibi diğer modeller tarafından girdi olarak kullanılabilir. Gömme modelleri, genellikle çok miktarda verinin bulunduğu yardımcı bir görev için bir modelin oluşturulduğu ve ardından model ağırlıklarının (gömme vektörleri) başka aşağı akış görevlerinde yeniden kullanıldığı aktarım öğrenimi için kullanılır. Bu kategoriden bir örnek [OpenAI gömme vektörleridir](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Gömme](../../../translated_images/tr/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Görüntü oluşturma modelleri, görüntü üreten modellerdir. Bu modeller genellikle görüntü düzenleme, görüntü sentezi ve görüntü çevirisi için kullanılır. Görüntü oluşturma modelleri genellikle [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst)gibi büyük görüntü veri kümeleri üzerinde eğitilir ve yeni görüntüler oluşturmak veya mevcut görüntüleri iç boyama, süper çözünürlük ve renklendirme teknikleriyle düzenlemek için kullanılabilir. Örnekler arasında [GPT Image modelleri](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [Stable Diffusion modelleri](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst)ve Imagen modelleri bulunur.

![Görüntü üretimi](../../../translated_images/tr/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Metin ve kod üretimi modelleri, metin veya kod üreten modellerdir. Bu modeller genellikle metin özetleme, çeviri ve soru yanıtlama için kullanılır. Metin üretimi modelleri çoğunlukla [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst) gibi büyük metin veri kümeleri üzerinde eğitilir ve yeni metinler oluşturmak ya da soruları yanıtlamak için kullanılabilir. [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst) gibi kod üretimi modelleri ise genellikle GitHub gibi büyük kod veri kümeleri üzerinde eğitilir ve yeni kod oluşturmak veya mevcut koddaki hataları düzeltmek için kullanılabilir.

![Metin ve kod üretimi](../../../translated_images/tr/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Kodlayıcı-Kod Çözücü ve Yalnızca Kod Çözücü

LLM’lerin farklı mimari türlerinden bahsetmek için bir benzetme kullanalım.

Müdürünüzün öğrencilere yönelik bir sınav hazırlama görevi verdiğini düşünün. İki iş arkadaşınız var; biri içeriği oluştururken diğeri içeriği gözden geçirmekten sorumlu.

İçerik oluşturucu, yalnızca kod çözücü kullanan bir model gibidir: konuya bakabilir, şimdiye kadar yazdıklarınızı görebilir ve ardından bu bağlamı temel alarak içerik üretmeye devam edebilir. İlgi çekici ve bilgilendirici içerik yazmakta çok iyidirler; ancak görev yalnızca bilgileri sınıflandırmak, almak veya kodlamak olduğunda her zaman en iyi seçenek olmayabilirler. Yalnızca kod çözücü kullanan model ailelerine GPT ve Llama modelleri örnek verilebilir.

Değerlendirici ise yalnızca kodlayıcı kullanan bir model gibidir; yazılan dersi ve yanıtları inceler, aralarındaki ilişkileri fark eder ve bağlamı anlar, ancak içerik üretmekte iyi değildir. Yalnızca kodlayıcı kullanan bir model örneği BERT’tir.

Hem sınavı oluşturup hem de değerlendirebilecek birini de bulabildiğimizi düşünün; bu, Kodlayıcı-Kod Çözücü modelidir. BART ve T5 bu modellere örnektir.

### Hizmet ve Model

Şimdi bir hizmet ile model arasındaki farktan bahsedelim. Hizmet, bir Bulut Hizmet Sağlayıcısı tarafından sunulan ve genellikle modellerin, verilerin ve diğer bileşenlerin birleşiminden oluşan bir üründür. Model, hizmetin temel bileşenidir ve çoğunlukla LLM gibi bir temel modeldir.

Hizmetler genellikle üretim ortamında kullanım için optimize edilmiştir ve grafik kullanıcı arayüzü sayesinde modellerden daha kolay kullanılabilir. Ancak hizmetler her zaman ücretsiz değildir; hizmet sahibinin ekipman ve kaynaklarından yararlanmak, giderleri optimize etmek ve kolayca ölçeklendirmek karşılığında kullanmak için abonelik veya ödeme gerekebilir. Bir hizmet örneği, kullandıkça öde fiyatlandırma planı sunan [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst)’tir; bu, kullanıcıların hizmeti ne kadar kullandıklarına göre orantılı ücretlendirildiği anlamına gelir. Azure OpenAI Service ayrıca modellerin yeteneklerine ek olarak kurumsal düzeyde güvenlik ve sorumlu yapay zekâ çerçevesi sunar.

Modeller; parametreler, ağırlıklar, mimari, belirteçleyici ve destekleyici yapılandırmalardan oluşan sinir ağı dosyalarıdır. Bir modeli yerel olarak veya özel bir ortamda çalıştırmak için uygun donanım, hizmet sunma altyapısı, izleme ve uyumlu bir açık kaynak/açık ağırlık lisansı ya da ticari lisans gerekir. Llama 4 veya Mistral modelleri gibi açık ağırlıklı modeller kendi sunucunuzda barındırılabilir; ancak yine de işlem gücü ve operasyonel uzmanlık gerektirir.

## Azure’da performansı anlamak için farklı modeller nasıl test edilir ve yineleme yapılır?

Ekibimiz mevcut LLM dünyasını keşfedip senaryoları için bazı iyi adayları belirledikten sonra sıradaki adım, bu modelleri kendi verileri ve iş yükleri üzerinde test etmektir. Bu, deneyler ve ölçümlerle yürütülen yinelemeli bir süreçtir.
Önceki paragraflarda bahsettiğimiz modellerin çoğu (OpenAI modelleri, Llama 4 ve Mistral gibi açık ağırlıklı modeller ve Hugging Face modelleri) [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst) içinde kullanılabilir.

Eskiden Azure AI Studio/Azure AI Foundry olarak bilinen [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), yapay zekâ uygulamaları ve aracıları oluşturmak için birleşik bir Azure platformudur. Geliştiricilerin deneme ve değerlendirmeden dağıtıma, izlemeye ve yönetişime kadar yaşam döngüsünü yönetmesine yardımcı olur. Microsoft Foundry’deki model kataloğu, kullanıcıların şunları yapmasına olanak tanır:

- Azure tarafından satılan modellerin yanı sıra iş ortaklarının ve topluluk sağlayıcılarının modellerini de içeren katalogdan ilgilendikleri temel modeli bulmak. Kullanıcılar göreve, sağlayıcıya, lisansa, dağıtım seçeneğine veya ada göre filtre uygulayabilir.

![Model kataloğu](../../../translated_images/tr/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Amaçlanan kullanımın ve eğitim verilerinin ayrıntılı açıklaması, kod örnekleri ve kurum içi değerlendirme kitaplığındaki değerlendirme sonuçları dahil olmak üzere model kartını incelemek.

![Model kartı](../../../translated_images/tr/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- İş senaryosuna hangisinin uygun olduğunu değerlendirmek için [Model Benchmarks](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) bölmesi aracılığıyla sektörde kullanılabilen modeller ve veri kümeleri arasındaki kıyaslama sonuçlarını karşılaştırmak.

![Model kıyaslamaları](../../../translated_images/tr/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Microsoft Foundry’nin deneme ve izleme özelliklerinden yararlanarak, belirli bir iş yükünde model performansını iyileştirmek için desteklenen modellerde özel eğitim verileriyle ince ayar yapmak.

![Modelde ince ayar](../../../translated_images/tr/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Uygulamaların modeli kullanabilmesi için yönetilen işlem kaynakları veya sunucusuz dağıtım seçenekleriyle özgün önceden eğitilmiş modeli ya da ince ayar yapılmış sürümünü uzak, gerçek zamanlı bir çıkarım uç noktasına dağıtmak.

![Model dağıtımı](../../../translated_images/tr/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Katalogdaki tüm modeller şu anda ince ayar ve/veya kullandıkça öde dağıtımı için kullanılamayabilir. Modelin yetenekleri ve sınırlamalarıyla ilgili ayrıntılar için model kartını kontrol edin.

## LLM sonuçlarını iyileştirme

Girişim ekibimizle farklı LLM türlerini ve farklı modelleri karşılaştırmamızı, bunları test verileriyle değerlendirmemizi, performansı iyileştirmemizi ve çıkarım uç noktalarında dağıtmamızı sağlayan bir bulut platformunu (Microsoft Foundry) inceledik.

Peki önceden eğitilmiş bir model kullanmak yerine ne zaman bir modelde ince ayar yapmayı düşünmeliler? Belirli iş yüklerinde model performansını iyileştirmek için başka yaklaşımlar var mı?

Bir işletmenin LLM'den ihtiyaç duyduğu sonuçları elde etmek için kullanabileceği çeşitli yaklaşımlar vardır. Bir LLM'yi üretimde dağıtırken farklı eğitim düzeylerine sahip farklı model türlerini, karmaşıklık, maliyet ve kalite düzeyleri değişecek şekilde seçebilirsiniz. İşte bazı farklı yaklaşımlar:

- **Bağlamla istem mühendisliği**. Buradaki fikir, ihtiyacınız olan yanıtları aldığınızdan emin olmak için isteminize yeterli bağlam eklemektir.

- **Geri Getirimle Zenginleştirilmiş Üretim (RAG)**. Örneğin verileriniz bir veritabanında veya web uç noktasında bulunabilir. Bu verilerin ya da bir alt kümesinin istem sırasında kullanılmasını sağlamak için ilgili verileri alıp kullanıcının istemine ekleyebilirsiniz.

- **İnce ayar yapılmış model**. Burada modeli kendi verilerinizle daha fazla eğitirsiniz. Bu, modelin ihtiyaçlarınıza daha uygun ve duyarlı olmasını sağlar ancak maliyetli olabilir.

![LLM dağıtımı](../../../translated_images/tr/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Görsel kaynağı: [İşletmelerin LLM'leri Dağıtmasının Dört Yolu | Fiddler AI Blogu](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Bağlamla İstem Mühendisliği

Önceden eğitilmiş LLM'ler, tamamlanması istenen bir cümle veya bir soru gibi kısa bir istemle çağrılsalar bile genelleştirilmiş doğal dil görevlerinde çok iyi sonuç verir; buna “sıfır örnekli” öğrenme denir.

Ancak kullanıcı, ayrıntılı bir istek ve örneklerle (bağlamla) sorgusunu ne kadar iyi çerçevelerse yanıt da o kadar doğru ve kullanıcının beklentilerine yakın olur. Bu durumda, istem yalnızca bir örnek içeriyorsa “tek örnekli” öğrenmeden, birden fazla örnek içeriyorsa “az örnekli” öğrenmeden söz ederiz.
Bağlamla istem mühendisliği, başlangıç için en uygun maliyetli yaklaşımdır.

### Geri Getirimle Zenginleştirilmiş Üretim (RAG)

LLM'lerin sınırlaması, yanıt oluşturmak için yalnızca eğitimleri sırasında kullanılan verileri kullanabilmeleridir. Bu, eğitim sürecinden sonra gerçekleşen olaylarla ilgili hiçbir şey bilmedikleri ve herkese açık olmayan bilgilere (şirket verileri gibi) erişemedikleri anlamına gelir.
Bu durum, istem uzunluğu sınırlarını göz önünde bulundurarak istemi belge parçaları biçimindeki harici verilerle zenginleştiren bir teknik olan RAG ile aşılabilir. Bu yöntem, çeşitli önceden tanımlanmış veri kaynaklarından yararlı parçaları alıp istemin bağlamına ekleyen Vektör veritabanı araçları (örneğin [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) tarafından desteklenir.

Bu teknik, bir işletmenin LLM'de ince ayar yapmak için yeterli verisi, zamanı veya kaynağı olmadığında; ancak belirli bir iş yükündeki performansı iyileştirmek ve halüsinasyon içeren, güncelliğini yitirmiş ya da desteklenmeyen yanıtların riskini azaltmak istediğinde çok yararlıdır.

### İnce ayar yapılmış model

İnce ayar, modeli sonraki bir göreve ‘uyarlamak’ veya belirli bir sorunu çözmek için aktarım öğrenmesinden yararlanan bir süreçtir. Az örnekli öğrenme ve RAG'den farklı olarak, güncellenmiş ağırlık ve yanlılıklarla yeni bir model oluşturulmasını sağlar. Tek bir girdi (istem) ve buna karşılık gelen çıktısından (tamamlama) oluşan bir eğitim örnekleri kümesi gerektirir.
Bu yaklaşım şu durumlarda tercih edilir:

- **Daha küçük, göreve özel modeller kullanma**. Bir işletme, daha büyük bir öncü modele tekrar tekrar istem göndermek yerine dar kapsamlı bir görev için daha küçük bir modelde ince ayar yapmak isteyebilir; böylece daha uygun maliyetli ve hızlı bir çözüm elde edilir.

- **Gecikmeyi göz önünde bulundurma**. Belirli bir kullanım senaryosu için gecikme önemlidir; bu nedenle çok uzun istemler kullanmak mümkün değildir veya modelin öğrenmesi gereken örnek sayısı istem uzunluğu sınırına sığmaz.

- **Kararlı davranışı uyarlama**. Bir işletmenin çok sayıda yüksek kaliteli örneği vardır ve modelin bir görev düzenini, çıktı biçimini, tonu veya alana özgü üslubu tutarlı biçimde izlemesini ister. Temel sorun sık değişen yeni bilgiler veya özel bilgilerse, yalnızca ince ayara güvenmek yerine RAG kullanın.

### Eğitilmiş model

Bir LLM'yi sıfırdan eğitmek, benimsenmesi en zor ve en karmaşık yaklaşımdır; muazzam miktarda veri, uzman kaynaklar ve uygun hesaplama gücü gerektirir. Bu seçenek yalnızca işletmenin alana özgü bir kullanım senaryosuna ve alanla ilgili büyük miktarda veriye sahip olduğu durumlarda değerlendirilmelidir.

## Bilgi kontrolü

LLM tamamlama sonuçlarını iyileştirmek için hangi yaklaşım iyi olabilir?

1. Bağlamla istem mühendisliği
1. RAG
1. İnce ayar yapılmış model

C: Üçü de yardımcı olabilir. Hızlı iyileştirmeler için istem mühendisliği ve bağlamla başlayın; modelin güncel bilgilere veya özel işletme verilerine ihtiyaç duyduğu durumlarda RAG kullanın. Modelin bir görevi, biçimi, tonu veya alan düzenini tutarlı biçimde izlemesi gerektiğinde ve yeterli sayıda yüksek kaliteli örneğiniz olduğunda ince ayarı tercih edin.

## 🚀 Meydan okuma

İşletmeniz için [RAG'yi nasıl kullanabileceğiniz](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) hakkında daha fazla bilgi edinin.

## Harika İş, Öğrenmeye Devam Edin

Bu dersi tamamladıktan sonra, Üretken Yapay Z zekâ bilginizi geliştirmeye devam etmek için [Üretken Yapay Zekâ Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) göz atın!

Üretken Yapay Zekâyı [Sorumlu Bir Şekilde Nasıl Geliştireceğimize](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst) bakacağımız 3. Derse geçin!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->