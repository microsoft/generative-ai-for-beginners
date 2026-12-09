# LLM Sağlayıcısı Seçme ve Yapılandırma 🔑

Ödevler **ayrıca** OpenAI, Azure veya Hugging Face gibi desteklenen bir hizmet sağlayıcısı aracılığıyla bir veya daha fazla Büyük Dil Modeli (LLM) dağıtımıyla çalışacak şekilde de ayarlanabilir. Bu sağlayıcılar, uygun kimlik bilgileriyle _barındırılan bir uç noktaya_ (API) program aracılığıyla erişmemizi sağlar (API anahtarı veya belirteci). Bu kursta şu sağlayıcıları ele alıyoruz:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) temel GPT serisi de dahil olmak üzere çeşitli modeller sunar.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) kurumsal kullanıma hazır OpenAI modelleri sunar
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) uç noktanın desteklediği şekilde Microsoft Entra ID veya kaynak API anahtarıyla kimlik doğrulaması kullanarak OpenAI, Meta, Mistral, Cohere, Microsoft ve diğer sağlayıcıların modellerini sunar
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) açık kaynaklı modeller ve çıkarım sunucusu sunar
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) veya [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) modelleri bulut aboneliği gerektirmeden kendi cihazınızda tamamen çevrimdışı çalıştırmayı tercih ediyorsanız

**Bu alıştırmalar için kendi hesaplarınızı kullanmanız gerekir**. Ödevler isteğe bağlıdır; ilgi alanlarınıza göre sağlayıcıların birini, tümünü veya hiçbirini ayarlamayı seçebilirsiniz. Kaydolmaya ilişkin bazı bilgiler:

| Kayıt | Maliyet | API Anahtarı | Deneme ortamı | Açıklamalar |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Fiyatlandırma](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Proje tabanlı](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Kodsuz, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Birden fazla model mevcut |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Fiyatlandırma](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK hızlı başlangıç](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio hızlı başlangıç](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Erişim için önceden başvurulmalı](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Fiyatlandırma](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Proje kurulumu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry deneme ortamı](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure aboneliği gereklidir; model/araç ücretlerini, deneme uygunluğunu ve kotaları kontrol edin |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Fiyatlandırma](https://huggingface.co/pricing) | [Erişim belirteçleri](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat'te sınırlı sayıda model bulunur](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Ücretsiz (cihazınızda çalışır) | Gerekli değil | [Yerel CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Tamamen çevrimdışı, OpenAI uyumlu uç nokta |
| | | | | |

Bu depoyu farklı sağlayıcılarla kullanılmak üzere _yapılandırmak_ için aşağıdaki yönergeleri izleyin. Belirli bir sağlayıcı gerektiren ödevlerin dosya adında şu etiketlerden biri bulunur:

- `aoai` - Azure OpenAI uç noktası ve anahtarı gerektirir
- `oai` - OpenAI uç noktası ve anahtarı gerektirir
- `hf` - Hugging Face belirteci gerektirir
- `githubmodels` - eski dosya adı öneki; taşınan bu örnekler Microsoft Foundry Models uç noktası ve anahtarı gerektirir

Sağlayıcıların birini, hiçbirini veya tümünü yapılandırabilirsiniz. İlgili ödevler, kimlik bilgileri eksikse hata verecektir.

## Bir `.env` dosyası oluşturun

Yukarıdaki bilgileri okuyup ilgili sağlayıcıya kaydolduğunuzu ve gerekli kimlik doğrulama bilgilerini aldığınızı varsayıyoruz (API_KEY veya belirteç). Azure OpenAI için, sohbet tamamlaması amacıyla en az bir GPT modelinin dağıtıldığı geçerli bir Azure OpenAI Service dağıtımına da sahip olduğunuzu varsayıyoruz (uç nokta) .

Sonraki adım, **yerel ortam değişkenlerinizi** aşağıdaki gibi yapılandırmaktır:

1. Kök klasörde, içeriği aşağıdaki gibi olması gereken bir `.env.copy` dosyası bulun:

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

2. Aşağıdaki komutu kullanarak bu dosyayı `.env` konumuna kopyalayın. Bu dosya _gitignore kapsamındadır_, böylece gizli bilgiler korunur.

   ```bash
   cp .env.copy .env
   ```

3. Değerleri (sağ tarafındaki yer tutucuları değiştirerek `=`) bir sonraki bölümde açıklandığı gibi doldurun.

4. (Seçenek) GitHub Codespaces kullanıyorsanız ortam değişkenlerini bu depoyla ilişkili _Codespaces gizli bilgileri_ olarak kaydedebilirsiniz. Bu durumda yerel bir .env dosyası oluşturmanız gerekmez. **Ancak bu seçeneğin yalnızca GitHub Codespaces kullanıyorsanız çalıştığını unutmayın.** Bunun yerine Docker Desktop kullanıyorsanız yine de .env dosyasını oluşturmanız gerekir.

## Bir `.env` dosyasını doldurun

Neyi temsil ettiklerini anlamak için değişken adlarına hızlıca göz atalım:

| Değişken  | Açıklama  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Profilinizde oluşturduğunuz kullanıcı erişim belirtecidir |
| OPENAI_API_KEY | Azure dışındaki OpenAI uç noktalarında hizmeti kullanmak için gereken yetkilendirme anahtarıdır |
| AZURE_OPENAI_API_KEY | Hizmeti kullanmak için gereken yetkilendirme anahtarıdır |
| AZURE_OPENAI_ENDPOINT | Bir Azure OpenAI kaynağı için dağıtılmış uç noktadır |
| AZURE_OPENAI_DEPLOYMENT | Bu, _metin oluşturma_ modeli dağıtım uç noktasıdır |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Bu, _metin gömme_ modeli dağıtım uç noktasıdır |
| AZURE_INFERENCE_ENDPOINT | Microsoft Foundry kaynağınızın temel uç noktasıdır (ör. `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Models için kullanılır. Örnekler buna `/openai/v1/` ekler |
| AZURE_INFERENCE_CREDENTIAL | Microsoft Foundry projenizin API anahtarıdır |
| | |

Not: Son iki Azure OpenAI değişkeni sırasıyla sohbet tamamlama (metin oluşturma) ve vektör araması (gömme) için varsayılan modelleri gösterir. Bunların ayarlanmasına ilişkin yönergeler ilgili ödevlerde belirtilecektir.

## Azure OpenAI'yi yapılandırma: Portal üzerinden

> **Not:** Azure OpenAI Service artık [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)'nin bir parçasıdır. Kaynaklar ve dağıtımlar hâlâ Azure Portal'da görünür, ancak günlük model yönetimi (dağıtımlar, deneme ortamı, izleme) artık eski bağımsız "Azure OpenAI Studio" yerine Foundry portalında yapılır.

Azure OpenAI uç noktası ve anahtar değerleri [Azure Portal'da](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) bulunur; dolayısıyla oradan başlayalım.

1. Şuraya gidin: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kenar çubuğundaki **Keys and Endpoint** seçeneğine tıklayın (soldaki menü).
1. Şuna tıklayın: **Show Keys** - Şunları görmelisiniz: KEY 1, KEY 2 ve Endpoint.
1. KEY 1 değerini şunun için kullanın: AZURE_OPENAI_API_KEY
1. Endpoint değerini şunun için kullanın: AZURE_OPENAI_ENDPOINT

Ardından, dağıttığımız belirli modellerin uç noktalarına ihtiyacımız var.

1. Azure OpenAI kaynağının kenar çubuğundaki **Model deployments** seçeneğine tıklayın (soldaki menü) .
1. Açılan sayfada şuna tıklayın: **Go to Microsoft Foundry portal** (veya **Manage Deployments**, kaynak türünüze bağlı olarak)

Bu sizi, diğer değerleri aşağıda açıklandığı gibi bulacağımız Microsoft Foundry portalına götürür.

## Azure OpenAI'yi yapılandırma: Microsoft Foundry portalı üzerinden

1. Yukarıda açıklandığı gibi [Microsoft Foundry portalına](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **kaynağınızdan** gidin.
1. Şu anda dağıtılmış modelleri görüntülemek için **Deployments** sekmesine tıklayın (soldaki kenar çubuğu) .
1. İstediğiniz model dağıtılmamışsa, **Deploy model** seçeneğini kullanarak modeli şu konumdan dağıtın: [model kataloğu](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Bir _metin oluşturma_ modeline ihtiyacınız olacak; önerimiz: **gpt-5-mini**
1. Bir _metin gömme_ modeline ihtiyacınız olacak; önerimiz: **text-embedding-3-small**

Şimdi ortam değişkenlerini kullanılan _dağıtım adını_ yansıtacak şekilde güncelleyin. Açıkça değiştirmediyseniz bu ad genellikle model adıyla aynı olacaktır. Örneğin, şöyle olabilir:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**İşiniz bittiğinde .env dosyasını kaydetmeyi unutmayın**. Artık dosyadan çıkabilir ve notebook'u çalıştırma yönergelerine dönebilirsiniz.

## OpenAI'yi yapılandırma: Profil üzerinden

OpenAI API anahtarınızı [OpenAI hesabınızda](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)bulabilirsiniz. Hesabınız yoksa kaydolabilir ve bir API anahtarı oluşturabilirsiniz. Anahtarı aldıktan sonra, `OPENAI_API_KEY` değişkenini şu dosyada doldurmak için kullanabilirsiniz: `.env` .

## Hugging Face'i yapılandırma: Profil üzerinden

Hugging Face belirtecinizi profilinizdeki [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)bölümünde bulabilirsiniz. Bunları herkese açık olarak yayımlamayın veya paylaşmayın. Bunun yerine, bu projede kullanılmak üzere yeni bir belirteç oluşturun ve bunu `.env` dosyasındaki `HUGGING_FACE_API_KEY` değişkenine kopyalayın. _Not:_ Bu teknik olarak bir API anahtarı değildir, ancak kimlik doğrulama için kullanıldığından tutarlılık amacıyla bu adlandırma kuralını koruyoruz.

## Microsoft Foundry Models'i yapılandırma: Portal üzerinden

> **Not:** Microsoft Foundry Models, birden fazla sağlayıcının modellerini içeren bir katalog sunar. Kullanım her zaman ücretsiz değildir: abonelik faturalandırmasını, model fiyatlandırmasını ve kotaları kontrol edin. Mevcut kurs örnekleri, bir kaynağın `/openai/v1/` uç noktası üzerinden standart OpenAI SDK'sını kullanır.

1. Şuraya gidin: [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ve bir Foundry projesi oluşturun (veya açın) .
1. Şuraya göz atın: [model kataloğu](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ve bir model dağıtın, örneğin `gpt-5-mini`.
1. Projenin **Overview** sayfasındaki **uç noktayı** ve **API anahtarını kopyalayın**.
1. Anahtar değerini şunun için kullanın: `AZURE_INFERENCE_CREDENTIAL` ve kaynağın temel URL'sini şunun için kullanın: `AZURE_INFERENCE_ENDPOINT` şu dosyanızda: `.env` - yalnızca `https://<resource-name>.services.ai.azure.com`kullanın; `/models` veya `/api/projects/...` son eki eklemeyin. Örnekler buna `/openai/v1/` ekler ve `openai` SDK'sını kullanır; böylece aynı uç nokta hem OpenAI modelleri (ör. `gpt-5-mini`) hem de diğer katalog modelleri için çalışır (ör. `Llama-3.3-70B-Instruct`).

### Ders 17: Anahtarsız aracı kurulumu

[Ders 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) yukarıdaki kaynak temel URL'sini değil, **proje
uç noktasını**, kullanır. Python 3.11+ (veya .NET 8
SDK'sı), bir model dağıtımı ve **Foundry User** rolüne sahip bir Entra kimliği gerektirir
(önceden **Azure AI User**) ; bu rol
uygun kapsamda olmalıdır. Kaynak/dağıtımı oluşturmak ek izinler gerektirir.
Şuradaki yönergeleri izleyin: [Foundry kaynak hızlı başlangıcı](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Şunu çalıştırın: `az login`, aboneliğinizi seçin, ardından Ders 17'nin
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) dosyasını şu ada kopyalayın: `.env` ; bunu ilgili ders dizininde yapın:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Agent Framework'ü tüm kursun
ortamına eklemek yerine dersin sabitlenmiş bağımlılıklarını yükleyin. Örnekler Python'da `AzureCliCredential` ve .NET'te
`DefaultAzureCredential` kullanır. Dağıtılmış uygulamalar için yönetilen bir
kimliği açıkça yapılandırın. Model API anahtarı veya GitHub kimlik bilgisi gerekmez.

## Çevrimdışı / Yerel Sağlayıcılar

Hiç bulut aboneliği kullanmak istemiyorsanız uyumlu açık modelleri doğrudan kendi cihazınızda çalıştırabilirsiniz:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft'un cihaz üzerinde çalışan çalışma zamanı. En iyi yürütme sağlayıcısını otomatik olarak seçer (NPU, GPU veya CPU) ve OpenAI uyumlu bir uç nokta sunar; böylece bu kurstaki örnek kodların çoğunu çok az değişiklikle yeniden kullanabilirsiniz. Başlamak için [Foundry Local belgelerine](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) bakın veya şu komutla yükleyin: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral ve Gemma gibi açık modelleri yerel olarak çalıştırmak için popüler bir alternatif.

Her iki seçeneği kullanan uygulamalı örnekler için [Ders 19: SLM'lerle Geliştirme](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) bölümüne bakın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->