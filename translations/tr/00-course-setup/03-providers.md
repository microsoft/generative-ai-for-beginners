# Bir LLM Sağlayıcısı Seçme ve Yapılandırma 🔑

Ödevler **da** bir veya daha fazla Büyük Dil Modeliyle çalışacak şekilde yapılandırılabilir (LLM) dağıtımlarıyla OpenAI, Azure veya Hugging Face gibi desteklenen bir hizmet sağlayıcısı üzerinden. Bunlar, doğru kimlik bilgileriyle programatik olarak erişebileceğimiz bir _barındırılan uç nokta_ (API) sağlar (API anahtarı veya belirteç)Bu kursta şu sağlayıcıları ele alıyoruz:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) temel GPT serisi dahil çeşitli modellerle.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) kurumsal kullanıma hazır OpenAI modelleri için
 - [Microsoft Foundry Modelleri](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) uç noktanın desteklediği şekilde Microsoft Entra ID veya kaynak API anahtarı kimlik doğrulamasıyla OpenAI, Meta, Mistral, Cohere, Microsoft ve diğerlerinin modelleri için
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) açık kaynak modeller ve çıkarım sunucuları için
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) veya [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) bulut aboneliği gerekmeksizin modelleri tamamen çevrimdışı olarak kendi cihazınızda çalıştırmayı tercih ediyorsanız

**Bu alıştırmalar için kendi hesaplarınızı kullanmanız gerekir**. Ödevler isteğe bağlıdır; ilgi alanlarınıza göre sağlayıcılardan birini, tümünü veya hiçbirini yapılandırabilirsiniz. Kayıt için bazı yönergeler:

| Kayıt | Ücret | API Anahtarı | Oyun Alanı | Yorumlar |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Fiyatlandırma](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Proje tabanlı](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Kodsuz, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Birden Çok Model Mevcut |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Fiyatlandırma](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK Hızlı Başlangıç](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio Hızlı Başlangıç](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Erişim için Önceden Başvurulmalı](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Fiyatlandırma](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Proje kurulumu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Oyun Alanı](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure aboneliği gerekir; model/aracı ücretlerini, deneme uygunluğunu ve kotaları kontrol edin |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Fiyatlandırma](https://huggingface.co/pricing) | [Erişim Belirteçleri](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat'te sınırlı sayıda model bulunur](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Ücretsiz (cihazınızda çalışır) | Gerekli değil | [Yerel CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Tamamen çevrimdışı, OpenAI uyumlu uç nokta |
| | | | | |

Bu depoyu farklı sağlayıcılarla kullanmak üzere _yapılandırmak_ için aşağıdaki yönergeleri izleyin. Belirli bir sağlayıcı gerektiren ödevlerin dosya adlarında şu etiketlerden biri bulunur:

- `aoai` - Azure OpenAI uç noktası ve anahtarı gerekir
- `oai` - OpenAI uç noktası ve anahtarı gerekir
- `hf` - Hugging Face belirteci gerekir
- `githubmodels` - eski dosya adı öneki; taşınan bu örnekler Microsoft Foundry Models uç noktası ve anahtarı gerektirir

Bir, hiçbir veya tüm sağlayıcıları yapılandırabilirsiniz. İlgili ödevler, kimlik bilgileri eksik olduğunda hata verir.

## Oluşturma `.env` dosyası

Yukarıdaki yönergeleri zaten okuduğunuzu, ilgili sağlayıcıya kaydolduğunuzu ve gerekli kimlik doğrulama bilgilerini edindiğinizi varsayıyoruz (API_KEY veya belirteci)Azure OpenAI kullanıyorsanız geçerli bir Azure OpenAI Service dağıtımınızın da olduğunu varsayıyoruz (uç noktası) ve sohbet tamamlaması için dağıtılmış en az bir GPT modeli.

Sonraki adım, aşağıdaki gibi **yerel ortam değişkenlerinizi** yapılandırmaktır:

1. Kök klasörde şu içeriğe benzer içeriğe sahip olması gereken bir `.env.copy` dosya arayın:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Bu dosyayı aşağıdaki komutla `.env` konumuna kopyalayın. Bu dosya _gitignore ile yok sayılır; böylece_, gizli bilgiler korunur.

   ```bash
   cp .env.copy .env
   ```

3. Değerleri doldurun; (sağ taraftaki yer tutucuları `=`) sonraki bölümde açıklandığı şekilde değiştirin.

4. (Seçenek) GitHub Codespaces kullanıyorsanız ortam değişkenlerini _Codespaces gizli dizileri_ olarak bu depoyla ilişkilendirip kaydedebilirsiniz. Bu durumda yerel bir .env dosyası oluşturmanız gerekmez. **Ancak bu seçeneğin yalnızca GitHub Codespaces kullanıyorsanız işe yaradığını unutmayın.** Bunun yerine Docker Desktop kullanıyorsanız yine de .env dosyasını oluşturmanız gerekir.

## Doldurma `.env` dosyası

Ne ifade ettiklerini anlamak için değişken adlarına kısaca göz atalım:

| Değişken  | Açıklama  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Profilinizde ayarladığınız kullanıcı erişim belirtecidir |
| OPENAI_API_KEY | Azure dışındaki OpenAI uç noktalarında hizmeti kullanmak için gereken yetkilendirme anahtarıdır |
| AZURE_OPENAI_API_KEY | Bu hizmeti kullanmak için gereken yetkilendirme anahtarıdır |
| AZURE_OPENAI_ENDPOINT | Azure OpenAI kaynağı için dağıtılmış uç noktadır |
| AZURE_OPENAI_DEPLOYMENT | Bu, _metin üretimi_ modelinin dağıtım uç noktasıdır |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Bu, _metin gömmeleri_ modelinin dağıtım uç noktasıdır |
| AZURE_INFERENCE_ENDPOINT | Microsoft Foundry kaynağınızın temel uç noktasıdır (ör. `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Models için kullanılır. Örnekler buna `/openai/v1/` ekler |
| AZURE_INFERENCE_CREDENTIAL | Microsoft Foundry projenizin API anahtarıdır |
| | |

Not: Son iki Azure OpenAI değişkeni, sohbet tamamlaması için varsayılan bir modeli belirtir: (metin üretimi) ve vektör araması (gömmeleri) için sırasıyla. Bunları ayarlama yönergeleri ilgili ödevlerde verilecektir.

## Azure OpenAI'ı yapılandırma: Portal üzerinden

> **Not:** Azure OpenAI Service artık [Microsoft Foundry'nin](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)bir parçasıdır. Kaynaklar ve dağıtımlar Azure Portal'da görünmeye devam eder; ancak günlük model yönetimi (dağıtımlar, oyun alanı, izleme) artık eski bağımsız "Azure OpenAI Studio" yerine Foundry portalında yapılır.

Azure OpenAI uç noktası ve anahtar değerlerini [Azure Portal'da](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) bulabilirsiniz; o halde oradan başlayalım.

1. Şuraya gidin: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Sol kenar çubuğundaki **Anahtarlar ve Uç Nokta** seçeneğine (soldaki menüden).
1. tıklayın **Anahtarları Göster'e** — aşağıdakileri görmeniz gerekir: KEY 1, KEY 2 ve Endpoint.
1. KEY 1 değerini şu değişken için kullanın: AZURE_OPENAI_API_KEY
1. Endpoint değerini şu değişken için kullanın: AZURE_OPENAI_ENDPOINT

Ardından dağıttığımız belirli modellerin uç noktalarını bulmamız gerekiyor.

1. Sol kenar çubuğundaki **Model dağıtımları** seçeneğine (soldaki menüden) Azure OpenAI kaynağı için tıklayın.
1. Açılan sayfada **Microsoft Foundry portalına git** (veya **Dağıtımları Yönet**, seçeneğine tıklayın; hangisinin görüneceği kaynak türünüze bağlıdır)

Bu işlem sizi Microsoft Foundry portalına götürür; aşağıda açıklandığı gibi diğer değerleri burada bulacağız.

## Azure OpenAI'ı yapılandırma: Microsoft Foundry portalı üzerinden

1. Şu adrese gidin: [Microsoft Foundry portalı](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **kaynağınızdan** yukarıda açıklandığı şekilde.
1. Yan kenar çubuğundaki **Dağıtımlar** sekmesine (soldaki kenar çubuğundan) tıklayarak dağıtılmış modelleri görüntüleyin.
1. İstediğiniz model dağıtılmamışsa **Model dağıt** seçeneğini kullanarak [model kataloğundan](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. bir _metin üretimi_ modeline ihtiyacınız olacak; şunu öneriyoruz: **gpt-5-mini**
1. Bir _metin gömme_ modeline ihtiyacınız olacak; önerimiz: **text-embedding-3-small**

Şimdi ortam değişkenlerini kullanılan _dağıtım adını_ yansıtacak şekilde güncelleyin. Açıkça değiştirmediyseniz bu ad genellikle model adıyla aynıdır. Örneğin şöyle bir değeriniz olabilir:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env dosyasını işiniz bittiğinde kaydetmeyi unutmayın**. Artık dosyadan çıkıp not defterini çalıştırma yönergelerine dönebilirsiniz.

## OpenAI'ı yapılandırma: Profil üzerinden

OpenAI API anahtarınızı [OpenAI hesabınızda](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)bulabilirsiniz. Hesabınız yoksa kaydolup bir API anahtarı oluşturabilirsiniz. Anahtarı aldıktan sonra bunu `OPENAI_API_KEY` değişkenini doldurmak için `.env` dosyada kullanabilirsiniz.

## Hugging Face'i yapılandırma: Profil üzerinden

Hugging Face belirtecinizi profilinizde, [Erişim Belirteçleri](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)bölümünde bulabilirsiniz. Bunları herkese açık şekilde yayımlamayın veya paylaşmayın. Bunun yerine bu projede kullanmak üzere yeni bir belirteç oluşturup bunu `.env` değişkeninin bulunduğu `HUGGING_FACE_API_KEY` dosyaya kopyalayın. _Not:_ Teknik olarak bu bir API anahtarı değildir; ancak kimlik doğrulama için kullanılır. Tutarlılık sağlamak adına aynı adlandırma kuralını kullanıyoruz.

## Microsoft Foundry Models'ı yapılandırma: Portal üzerinden

> **Not:** Microsoft Foundry Models, birden çok sağlayıcının modellerinden oluşan bir katalog sunar. Kullanım mutlaka ücretsiz değildir: abonelik faturalandırmasını, model fiyatlarını ve kotaları kontrol edin. Mevcut kurs örnekleri, bir kaynağın `/openai/v1/` uç noktası üzerinden standart OpenAI SDK'sını kullanır.

1. Şuraya gidin: [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ve bir Foundry projesi oluşturun (veya açın) .
1. Şuraya göz atın: [model kataloğu](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ve örneğin bir model dağıtın `gpt-5-mini`.
1. Projenin **Genel Bakış** sayfasında **uç noktasını** ve **API anahtarını**.
1. Anahtar değerini şu değişken için, `AZURE_INFERENCE_CREDENTIAL` kaynağın temel URL'sini ise şu değişken için kullanın: `AZURE_INFERENCE_ENDPOINT` dosyanızdaki `.env` — yalnızca `https://<resource-name>.services.ai.azure.com`kök URL'yi kullanın; herhangi bir `/models` veya `/api/projects/...` son eki eklemeyin. Örnekler buna `/openai/v1/` ekler ve `openai` SDK'sını kullanır; bu nedenle aynı uç nokta OpenAI modellerinde (ör. `gpt-5-mini`) ve katalogdaki diğer modellerde (ör. `Llama-3.3-70B-Instruct`).

### Ders 17: Anahtarsız aracı kurulumu

[Ders 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) şu **proje
uç noktasını**, kullanır; yukarıdaki kaynak temel URL'sini kullanmaz. Python 3.12+ (veya .NET 8
SDK'sı)ile bir model dağıtımı ve **Foundry Kullanıcısı** rolüne sahip bir Entra kimliği gerektirir
(önceden **Azure AI Kullanıcısı**) olarak adlandırılan
uygun kapsamda. Kaynak/dağıtımı oluşturmak için ek izinler gerekir.
Şu yönergeleri izleyin: [Foundry kaynağı hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Çalıştırın `az login`, aboneliğinizi seçin ve ardından Ders 17'nin
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) değerini `.env` o dersin dizinindeki dosyaya kopyalayın:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Kurs genelindeki ortama Agent Framework eklemek yerine ders için sabitlenmiş gereksinimleri yükleyin. Örneklerde Python'da
ve `AzureCliCredential` kullanılır; .NET'te ise
`DefaultAzureCredential` kullanılır. Dağıtılmış uygulamalar için yönetilen bir kimliği açıkça yapılandırın. Model API anahtarı veya GitHub kimlik bilgisi gerekmez.
yönetilen kimliği açıkça yapılandırın. Model API anahtarı veya GitHub kimlik bilgisi gerekmez.

## Çevrimdışı / Yerel Sağlayıcılar

Hiç bulut aboneliği kullanmak istemiyorsanız, uyumlu açık modelleri doğrudan kendi cihazınızda çalıştırabilirsiniz:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft'un cihaz üzerinde çalışan çalışma zamanı. En iyi yürütme sağlayıcısını (NPU, GPU veya CPU) otomatik olarak seçer ve OpenAI uyumlu bir uç nokta sunar; böylece bu kurstaki örnek kodların çoğunu çok az değişiklikle yeniden kullanabilirsiniz. Başlamak için [Foundry Local belgelerine](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) bakın veya şu yöntemle yükleyin: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral ve Gemma gibi açık modelleri yerel olarak çalıştırmak için popüler bir alternatif.

Şu kaynağa [Ders 19: SLM'lerle Geliştirme](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) bakın; her iki seçeneği de kullanan uygulamalı örnekler içerir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->