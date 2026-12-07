[![Yapay zekâ ajanları ders videosu (Aralık 2026 güncellemesinden önce kaydedilmiştir)](../../../translated_images/tr/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Yapay zekâ ajanları geliştirme

## Giriş

Yapay zekâ ajanları, bir dil modelini araçlar ve konuşma durumuyla birleştirir. Bir ajan yalnızca
ne yapılacağını önermek yerine kullanılabilir bir aracı seçebilir, sonucunu inceleyebilir ve
sonraki adımına karar verebilir. Hangi eylemleri yapabileceğine geliştirici olarak siz karar verirsiniz.

Bu ders, Microsoft platformunda birbirini tamamlayan üç yapı taşını ele alır:

- **Microsoft Agent Framework**: Python veya .NET ile ajanlar yazın ve düzenleyin.
- **Foundry Agent Service**: Ajan tanımları, konuşmalar ve araçlar için yönetilen bir hizmet kullanın.
- **Microsoft Foundry Models**: Ajanlarınızın çağırdığı modelleri keşfedin ve dağıtın.

Orijinal video, önceki çerçeveleri tanıtır. Güncel uygulama için aşağıdaki
örnekleri izleyin. Ürün ve paket bilgileri şu tarihte kontrol edilmiştir: **4 Aralık 2026**.

## Öğrenme hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Bir ajanın şu tanımını açıklamak: **LLM + durum + araçlar** bileşenleri.
- Türlenmiş bir işlev aracı ve Microsoft Entra ID kimlik doğrulaması kullanan bir Agent Framework ajanı oluşturmak.
- Konuşma durumunu korumak ve birden fazla ajanı koordine etmek.
- Kendi ajan uygulamanızı çalıştırmak ile Foundry Agent Service kullanmak arasında seçim yapmak.
- Ajan davranışını değerlendirmek ve araçları izinler ve insan onayıyla korumak.

## Yapay zekâ ajanları nedir?

**Yapay zekâ ajanları, büyük dil modellerinin (LLM'ler) duruma ve araçlara erişmesini sağlayarak
görevleri yerine getirmesine olanak tanır.**

![Bir ajan, kullanıcının isteğini yerine getirmek için bir dil modelini, konuşma durumunu ve araçları birleştirir.](../../../translated_images/tr/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Büyük dil modeli** - Model, bir isteği yorumlar ve sonraki eylemi önerir.
Foundry kataloğundaki örnekler arasında şunlar bulunur: `gpt-5-mini` (sürüm `2025-08-07`),
`gpt-5.4-mini` (sürüm `2026-03-17`) ve `Llama-3.3-70B-Instruct`. Bunlar,
genel kullanıma sunulmuş (GA) olarak yer alır; kontrol edilen kaynak:
[model yaşam döngüsü tablosu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA, her bölgede kullanılabilir veya her araçla uyumlu olduğu anlamına gelmez. Bu ders,
kursun varsayılan modelini kullanır: `gpt-5-mini`. Bu model seçtiğiniz bir adla dağıtılır.

**Durum** - Konuşma geçmişi, araç sonuçları ve uygulama verileri bir sonraki tur için
bağlam sağlar. Durum, model eğitimiyle aynı şey değildir ve
işlem yeniden başlatıldığında otomatik olarak korunmaz.

**Araçlar** - İşlevler, arama hizmetleri, API'ler veya diğer ajanlar belirli görevleri yerine getirir.
Model bir araç çağrısı ister; uygulamanız veya hizmet bu çağrıyı yürütür.
Bir modele araç vermek, uygulamanızın erişim denetimlerini aşma izni vermek değildir.

## Ajanlar ne zaman kullanılmalı?

Ajanlar, sonraki adımın bir görev sırasında keşfedilen bilgilere bağlı olduğu durumlarda yararlıdır.
Bir eğitim asistanı kurs rehberliğini getirebilir, ders ön koşullarını kontrol edebilir ve
öğrenciye açıklayıcı bir soru sorabilir. Bir destek ajanı bir sorunu teşhis edebilir ve
bir kişinin onaylaması için destek kaydı taslağı hazırlayabilir.

Sabit bir hesaplama veya öngörülebilir bir dizi işlem için sıradan kod kullanın. Yalnızca
belgelere dayalı bir yanıta ihtiyacınız varsa bilgi getirme ve tek bir model çağrısı kullanın. Birden fazla ajan
gecikme, maliyet ve hata olasılıkları ekler: bir ajanla başlayın ve yalnızca açık bir gerekçe varsa daha fazlasını ekleyin.

| İhtiyacınız | Uygun bir başlangıç noktası | Sizin yönettikleriniz |
| --- | --- | --- |
| Özel Python/.NET mantığı, açık iş akışları ve yerel araçlar | Microsoft Agent Framework | Uygulamanız, barındırma, durum depolama ve telemetri |
| Yönetilen ajan tanımları, hizmet tarafı araçları ve konuşmalar | Foundry Agent Service | Ajan yapılandırması, erişim, değerlendirmeler ve bağlı kaynaklar; ajan hizmetini Foundry işletir |
| Mevcut bir grafik tabanlı uygulama veya başka bir ekosistem | LangGraph gibi diğer çerçeveler | Uygulamanız ve çerçeve entegrasyonları; Foundry yine de modeller sağlayabilir |

Bunlar birbirini dışlamaz. Agent Framework, Foundry Agent Service'i çağırabilir
ve Agent Framework kodu, Foundry'de barındırılan bir ajan olarak paketlenebilir.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
Microsoft, OpenAI ve diğer sağlayıcılara ait bir model kataloğu sunar. Bir
modelin lisansını, yaşam döngüsünü, desteklenen API'lerini, araç çağırma desteğini, bölgelerini ve fiyatlandırmasını kartından inceleyin.
Model adını değiştirmenin ajan davranışını koruyacağını varsaymayın.

### Bir model dağıtın ve kimlik doğrulaması yapın

1. Şu yönergeleri izleyin: [kurs sağlayıcısı kurulum yönergeleri](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ve [Foundry kaynağı hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   Bunları kullanarak Azure aboneliğinizde bir Foundry kaynağı ve projesi oluşturun.
2. Şurada: [Foundry kataloğu](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   şu modeli seçin: `gpt-5-mini` ve kullanılabilir bir **Global Standard** dağıtımı kullanarak dağıtın.
   Şunu kaydedin: **dağıtım adı**, yalnızca katalog model kimliğini değil.
3. Şunu kopyalayın: **proje uç noktası** Bunu projenizin karşılama/genel bakış sayfasında bulabilirsiniz. Şuna benzer:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Yöneticinizden şu rolü isteyin: **Foundry User** rolü (eski adıyla **Azure AI User**) uygun Foundry kapsamında
   Bu rol, modelleri ve ajanları çağırmanızı sağlar. Kaynak veya dağıtım oluşturmak için ek
   izinler gerekir; bkz. [hızlı başlangıç ön koşulları](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Şunu yükleyin: [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   şu komutu çalıştırın: `az login`ve şu komutla kullanmak istediğiniz aboneliği seçin: `az account set --subscription <subscription-id>`.
   Örnekler şunu kullanır: `AzureCliCredential` yerel olarak. Azure'da, bir geliştiricinin CLI oturumu yerine bilinçli olarak
   yapılandırılmış bir yönetilen kimliği tercih edin.

> [!IMPORTANT]
> Foundry, modelleri kolayca keşfetmenin bir yoludur; **ücretsiz çıkarım vaadi değildir**.
> Örnekleri çalıştırmadan önce deneme uygunluğunu, abonelik faturalandırmasını, model ve araç ücretlerini ve kotaları
> kontrol edin. Bir bütçe belirleyin ve artık ihtiyacınız olmayan kaynakları kaldırın.

### Dağıtım seçeneklerini anlayın

**Serverless API** çıkarım altyapısını Microsoft'un işlettiği anlamına gelir. Bu
seçenekte **Standard** dağıtımları token başına ücretlendirilirken **Provisioned** dağıtımları
işleme kapasitesi ayırır. Global, Data Zone ve coğrafya tabanlı seçenekler
çıkarımın nerede işlendiğini etkiler. Bu alıştırma için ayrılmış kapasite genellikle gerekli değildir.
Yönetilen işlem, özel işlem gücü gerektiren modeller için ayrı bir seçenektir.
Bkz. [dağıtım türü karşılaştırması](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, sürüm `2025-11-18`, genel kullanıma sunulmuştur ve desteklenen temel
modeller arasından seçim yapar. Araç uyumluluğunu kontrol etmenin veya sonuçları değerlendirmenin yerini almaz.
Karşılaştırmaların yorumlanmasını kolaylaştırmak için bu derste belirli bir dağıtım kullanın.

> [!NOTE]
> **Daha önce GitHub Models mı kullandınız? Geçiş yöntemi.** Hizmet şu tarihte kullanımdan kaldırıldı:
> **30 Temmuz 2026**, Çıkarım API'si de buna dahildir. Bir Foundry projesi oluşturun, bir
> model dağıtın, uç noktayı değiştirin ve eski model erişim token'ı yerine Entra ID
> kimlik doğrulaması kullanın. Eski model erişim gizli anahtarını ortamınızdan kaldırın.
> Bkz. [resmî geçiş kılavuzu](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Aşağıdaki bir geçiş karşılaştırmasıdır, **çalıştırılabilir bir eski sistem örneği değildir**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Eksiksiz [model erişimi örneği](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) şunu yükler: `.env`, kimlik doğrulaması yapar,
dağıtılan modeli çağırır ve istemcilerini kapatır. Proje uç noktaları ile kaynak
uç noktaları farklıdır: bir kaynak uç noktasına tahminde bulunarak proje yolu eklemeyin.

**API anahtarı alternatifi:** bir kaynağın şu uç noktasını kullanan mevcut kurs örnekleri: `/openai/v1/`
OpenAI istemcisine şu kaynaktan bir anahtar aktarabilir: `AZURE_INFERENCE_CREDENTIAL` üzerinden.
Burada varsayılan yöntem bu değildir. Bir anahtarı Entra kimlik bilgisi olarak aktarmayın veya
kaynak anahtarının proje ajan yönetimi API'lerine erişim sağladığını varsaymayın.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
Microsoft'un Python ve .NET ortamlarında ajanlar ve çok ajanlı iş akışları için sunduğu
açık kaynaklı çerçevedir. Bu ders için Microsoft'un önerdiği kod öncelikli başlangıç noktasıdır.
Çerçeve uygulamanızda çalışır; onu seçmek kodunuzu otomatik olarak barındırmaz
veya durumunuzu kalıcı hâle getirmez.

### Bu ders için kurulum yapın

Şunu kullanın: **Python 3.11+**. Bazı Foundry SDK'ları Python 3.10'u desteklese de mevcut
Agent Framework paketleri 3.11 veya sonraki bir sürümü gerektirir. Bu derse özgü bağımlılıklar
kursun geri kalanının Python gereksinimlerini değiştirmez.

Şu konumdan: `17-ai-agents`, aşağıdaki yönergeleri kullanarak bir sanal ortam oluşturun ve etkinleştirin:
[yerel kurulum yönergeleri](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), ardından şunu çalıştırın:

```bash
python -m pip install -r python/requirements.txt
```

Şunu kopyalayın: [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) şu konuma: `.env` **bu dersin dizininde**, ardından şunları ayarlayın:
`FOUNDRY_PROJECT_ENDPOINT` ve `FOUNDRY_MODEL` proje uç noktanız ve dağıtım
adınız olarak. Model API anahtarı gerekmez. Python betikleri, mevcut ortam değişkenlerini
geçersiz kılmadan tam olarak bu dosyayı yükler.

Örnekler şu paketlerin sürümlerini sabitler: `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ve
`python-dotenv==1.2.4`. Şunları kontrol edin:
[PyPI paketi](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ve [kaynak depo](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
Yükseltme yapmadan önce bunları inceleyin: paket sürümlerinin hepsi aynı değildir.

### Türlenmiş işlev aracına sahip tek bir ajan

Eksiksiz örneği çalıştırın: [Python örneği](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Şu işlev: `get_course_policy(topic: str) -> str` kısa ve açıkça etiketlenmiş
kurgusal bir eğitim politikası döndürür. Şu dekoratör: `@tool` parametre anotasyonu ve docstring ile birlikte
aracı modele açıklar. Şu bileşen: `FoundryChatClient` şunu kullanarak projenize bağlanır:
`AzureCliCredential`; `Agent` araç çağrısı döngüsünü yönetir.

Bu, sabit içerikli ve salt okunur bir araçtır; canlı bir okul politikası hizmeti değildir.
Gerçek bir uygulamada, araç argümanlarını doğrulayın ve oturum açmış kullanıcının
izinlerini modelin talimatlarından bağımsız olarak aracın içinde uygulayın.

Eşdeğer .NET örneği için şunu yükleyin: **.NET 8 SDK veya sonrası**, ardından şu konumdan:
`17-ai-agents`, şunu çalıştırın:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) şunları kullanır: `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` ve `DefaultAzureCredential`ve derse ait aynı dosyayı yükler: `.env`.
Şu dosya: [proje dosyası](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) şu sürümleri sabitler: `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ve `dotenv.net` 4.2.0.
Şu paket: [NuGet paketi](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
temel Agent Framework bağımlılıklarını getirir.

### Konuşma dizileri, oturumlar ve kalıcılık

Eski eğitimlerde konuşma kapsayıcısına şu ad verilir: *konuşma dizisi*. Güncel Agent
Framework API'sinde ise adı **AgentSession**. Oturumu turlar arasında yeniden kullanın; aksi takdirde
bir takip mesajının bağlamı olmayabilir.

Python örneği şu yöntemle bir oturum oluşturur: `agent.create_session()`, iki tur çalıştırır,
şununla serileştirir: `session.to_dict()` ve şununla geri yükler: `AgentSession.from_dict()`.
Kaydedilmiş oturumu sürdürmek için örneği yeniden çalıştırın. .NET eşdeğeri şu yöntemle oturum oluşturur:
`CreateSessionAsync()`, şununla serileştirir: `SerializeSessionAsync()` ve şununla geri yükler:
`DeserializeSessionAsync()`.

Örnekler durumu dersin yok sayılan şu dizinine kaydeder: `.state` Bu,
öğretim amaçlı bir kolaylıktır, **çok kullanıcılı bir kalıcılık tasarımı değildir**. Üretim ortamındaki
depolamayı koruyun ve şifreleyin, saklama sınırları belirleyin ve bir konuşmayı sürdürmeden önce kullanıcı/kiracı sahipliğini kontrol edin.
Yerel bir oturum, sunucu tarafındaki geçmişe başvurabilir; bu
başvuruyu kaydetmek, hizmet verilerinin bağımsız bir yedeği değildir.
Bkz. [oturum depolama rehberi](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP ve barındırılan araçlar

Şu örnek: [isteğe bağlı araçlar örneği](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) iki farklı seçeneği gösterir:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Kod yorumlayıcısı** Python kodunu dizüstü bilgisayarınızda değil, hizmet tarafından yönetilen bir ortamda
çalıştırır. İstatistik hesaplayabilir veya grafik oluşturabilir ve ayrı araç ücretleri vardır.
Örnek şunu kullanır: `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** araçları standart bir arayüz üzerinden sunar.
`FoundryChatClient.get_mcp_tool()` Foundry'ye uzak bir MCP sunucusunu çağırmasını söyler.
Örnek yalnızca şuna izin verir: `microsoft_docs_search` herkese açık Microsoft Learn sunucusunda
ve bu salt okunur aramanın otomatik yürütülmesine açıkça izin verir.
Rastgele araçlara veya özel verilere erişim vermez. Uzak bir MCP sunucusunu yine
birinin işletmesi gerekir: barındırılan *araç yürütme* Foundry'nin her
üçüncü taraf MCP sunucusunu barındırdığı anlamına gelmez.

Yan etkileri olan araçlar için onay isteyin ve yürütmeden önce onay
gidiş dönüşünü uygulayın. Güvenilmeyen bir MCP sunucusu için asla genel otomatik onay kullanmayın.
Bkz. [barındırılan MCP araçları](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Çok ajanlı iş akışları

Güncel Python orkestrasyon oluşturucuları şunlardır: `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ve `GroupChatBuilder` şu paket içinde: `agent_framework.orchestrations`.
Sıralı işleme, bağlamı bir işlem hattı boyunca aktarır; eş zamanlı işleme işi
dağıtır; devir kontrolü aktarır; grup sohbeti ortak bir tartışmayı koordine eder.
Şunları inceleyin: [sıralı iş akışı öğreticisi](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
daha karmaşık örüntüler eklemeden önce.

Eksiksiz [iş toplantısı örneğinde](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) sıralı bir
iş akışı kullanılır: önce eğitim lideri, sonra mühendislik lideri, ardından başkan. Her katılımcı
önceki görüşmeleri görür; başkan da bir iş kararının onaylandığını varsaymak yerine
çözümlenmemiş soruları özetler.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry gözlemlenebilirliği

Python aracısı ve iş akışı çağrısı `configure_otel_providers()`. İzleri incelemek için
yerel olarak, ayarlayın `ENABLE_CONSOLE_EXPORTERS=true` derste `.env`. Bir toplayıcı için,
yapılandırın `OTEL_EXPORTER_OTLP_ENDPOINT` ve uygun dışa aktarıcı kimlik doğrulamasını.
Hassas içerik yakalamayı devre dışı bırakın: istemler, öğrenci verileri ve araç sonuçları
kişisel bilgiler içerebilir.

Application Insights'ı bir Foundry projesine bağlamak **şu anlama** gelmez: yerel uygulamanız otomatik olarak izlenmeye başlar. Uygulamanızın dışa aktarıcısını
izlerini gönderecek şekilde yapılandırın ve araç seçimlerini, hataları, gecikmeyi,
maliyeti ve yanıt kalitesini incelemek için Foundry izleme/değerlendirmesini kullanın.
Şu kılavuzu izleyin: [Python ve .NET gözlemlenebilirliği kılavuzu](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
aracı oluşturmak, dağıtmak ve işletmek için yönetilen platformdur. Bir **istem
aracısı** sürüm oluşturulmuş bir tanımı (modeli, yönergeleri ve araçları) Foundry'de saklar.
Bir **barındırılan aracı** kendi kodunuzu Foundry tarafından yönetilen altyapıda çalışacak şekilde paketler.
Bir **geçici aracı**, (Agent Framework örneğimizdeki gibi), tanımını
uygulamanızda tutarken Foundry projesinin Responses API'sini çağırır.

Model, yönergeler ve yönetilen araçlar yeterliyse yönetilen bir istem aracısı seçin.
Özel uygulama mantığına, yerel araçlara veya barındırma üzerinde denetime ihtiyacınız varsa
kendi Agent Framework sürecinizi seçin. Bu yollar modelleri ve hizmet tarafındaki
araçları paylaşabilir; birbirleriyle yarışan SDK'lar değildir.

### Projede aracı oluşturma

Foundry portalında projenizi ve **Aracılar** sayfasını açın, bir istem
aracısı oluşturun, dağıtımınızı seçin, yönergeleri ekleyin ve deneme alanında deneyin.
Yalnızca ihtiyaç duyduğu araçları ve bağlantıları ekleyin. Portal etiketleri değişebilir;
[istem aracısı hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
güncel adımları içerir.

SDK'deki karşılığı için:

```bash
python python/managed_agent.py
```

Eksiksiz [örnek](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) şunları kullanır: `AIProjectClient`,
`PromptAgentDefinition` ve `project.agents.create_version()`. Benzersiz bir ad taşıyan
eğitim aracısı oluşturur, Responses uç noktasını açıkça yeni sürüme yönlendirir,
iki tur çalıştırır ve sonrasında görüşmesini, yanıtlarını ve geçici aracıyı siler.
Yerel işlev aracınızı dağıtmaz:
yerel kod, çağıran tarafta kalmalı veya ayrıca barındırılmalıdır.

### İletiler ve yürütme yaşam döngüsü

Yeni **aracılar için**, bir aracı sürümü oluşturun, bir **görüşme**, oluşturun ve
girdiyi **Responses**. kullanarak gönderin. Görüşme, araç çağrıları ve sonuçları da içeren iletileri ve diğer öğeleri
saklar;/yanıt ise bir yürütmeyi ve çıktısını temsil eder. Takip mesajı için
görüşme kimliğini yeniden kullanın. Yerel bir araca veya onaya ihtiyaç duyan yanıt, çağıran
taraf istenen sonucu veya onayı sağlayana kadar tamamlanmış sayılmaz.

Foundry **klasik sürümünde** iş parçacıkları, iletiler ve çalıştırmalarla *karşılaşabilirsiniz: (önce bir iş parçacığı oluşturun, kullanıcı iletisi ekleyin, çalıştırma başlatın, gerekli eylemleri yönetin ve)*:
yardımcı iletilerini okumadan önce tamamlanma durumunu
veya hatayı inceleyin. Bu/SDK nesnelerini veya yaşam döngüsü çağrılarını güncel conversations
ve/Responses örnekleriyle karıştırmayın.
Yeni geliştirmelerde
[proje Responses API hızlı başlangıç kılavuzunu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Yerleşik araçlar ve bağlantılar

Açıkça önizleme olarak belirtilenler dışındaki aşağıdaki araç yolları, güncel belgelerde GA'dır.
Her aracın
model/ve bölge gereksinimlerini, ayrıca bağlantı izinlerini kontrol edin; hizmetin GA olması
ilişkili her özelliğin GA olduğu anlamına gelmez.

| Araç | Amacı ve kullanılabilirlik sınırı |
| --- | --- |
| [Dosya arama](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Yüklenen dosyalardan bilgi alın/vektör depoları; yükleme izinlerini ve depolama maliyetlerini yönetin. |
| [Kod yorumlayıcısı](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Yönetilen bir ortamda Python çalıştırır; ek ücretler uygulanır. |
| [Bing Arama ile temellendirme](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Yanıtları herkese açık web bilgilerine dayandırır ve kaynakları korur. Bing Custom Search **(önizleme aşamasındadır)** ve burada kullanılmaz. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Bağlı bir arama dizininden bilgi alır; arama kaynağı ve verilerine ilişkin izinler sizin sorumluluğunuzdadır. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Desteklenen bir OpenAPI belirtimindeki işlemleri kullanıma sunar; kimlik doğrulamayı yapılandırın ve işlemleri kısıtlayın. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Uzak araç sunucularına açık izin listeleri ve onay ilkeleriyle bağlanır. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Barındırılan iş mantığınızı belgelenmiş kuyruk tabanlı araç veya MCP sunucusu üzerinden bağlayın; işlevi ayrıca dağıtın ve güvenliğini sağlayın. |

[A2A araç türü `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
1.0 protokolünü destekler ve GA'dır. Eski `a2a_preview` tümleştirme ise
**(önizleme aşamasındadır)**. . Başka bir aracıyı bağlamak, bir uç nokta üzerinden iş devri yapar;
süreç içindeki sıralı iş akışıyla aynı yürütme semantiğini sağlamaz.
Bu dersin çok aracılı alıştırmasını Agent Framework'te tutun;
klasik bağlı aracı örneklerini yeni SDK'ya kopyalamayın.

### Kimlik, güvenlik ve değerlendirme

İş yükleri için Entra ID, kapsamı belirlenmiş roller ve yönetilen kimlikler kullanın. Çağıranın bir aracıyı
çalıştırma yetkisi, aracının sonraki aşamalardaki verilere erişimini otomatik olarak yetkilendirmez.
Araç bağlantılarının kimliklerini ve veri erişimini dikkatle yapılandırın.

Foundry, içerik güvenliği denetimleri ve izleme/değerlendirme özellikleri sunar.
Yalnızca akıcı yanıtları değil; görev başarısını, temellendirmeyi, uygunsuz bilgi ifşasını, araç seçimini ve
hatalardan kurtarmayı değerlendirin. İçerik filtreleri, araç yetkilendirmesinin
veya insan incelemesinin yerini tutmaz.

Agent Framework, bu hizmetle `FoundryChatClient` ve
yönetilen aracı tümleştirmeleri aracılığıyla tümleşir. Kendi iş akışınız için yönetilen bir uç noktaya
ihtiyacınız varsa [Foundry barındırılan aracı kılavuzunu](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
izleyin; bir istem aracısı tanımı oluşturmanın Python veya .NET kodunu yüklediği varsayımında bulunmayın.

## Karşılaşabileceğiniz diğer çerçeveler

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** durum bilgili grafikler, kalıcı yürütme ve insanı sürece dahil eden denetim
sunar. Bu, bu derste daha önce yer alan eski LangChain yürütücü öğreticisi yerine
öğrenebileceğiniz grafik tabanlı seçenektir.
Uygun model tümleştirmesiyle Foundry Models'ı çağırabilir.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** aracılar, araçlar ve
devirler sunar. Uyumlu Foundry Models uç noktalarını kullanabilir; ancak
her OpenAI tarafından barındırılan özelliğin başka bir uç noktada bulunduğunu varsaymak yerine,
seçilen modelin API desteğini kontrol etmeli ve izlemeyi ayrıca yapılandırmalısınız.

## Sorumlu Yapay Zekâ: denetimi insanlarda tutun

- **İnsan onayları**: ileti göndermeden, kayıtları
  değiştirmeden, para harcamadan veya tavsiye yayımlamadan önce açık onay alınmasını gerektirir. Onayı
  yalnızca sistem isteminde değil, kodda uygulayın.
- **Araç izinleri**: salt okunur başlayın, araçları ve işlemleri izin listesine alın,
  bağımsız değişkenleri doğrulayın ve en az ayrıcalık ilkesini uygulayın. Gizli bilgileri istemlerin ve araç çıktılarının dışında tutun.
- **İstem enjeksiyonu**: belgeler, web sayfaları ve MCP sonuçları güvenilmeyen verilerdir.
  Gizli bilgileri açığa çıkarma, ilkeleri değiştirme veya ilgisiz araçları çağırma yönündeki gömülü talimatları
  yok sayın. Bu saldırıları sınayın ve model kandırılsa bile etkilerini sınırlandırın.
- **Değerlendirme**: gerçekçi ve kötü niyetli görevlerden oluşan küçük bir küme hazırlayın, izleri inceleyin,
  başarılı sonuçları ölçün ve süre,/araç çağrısı ve/maliyet sınırları belirleyin. Bir
  modeli, istemi, aracı veya çerçeve sürümünü değiştirdikten sonra yeniden değerlendirin.

## Ödev

Bir eğitim girişiminin departmanları arasında geçen bir iş toplantısını simüle eden
bir uygulama oluşturun. Şunlarla başlayın: [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ve Foundry model dağıtımınız.

1. Bir ürün fikri sunun. Eğitim, mühendislik ve finans bölümlerine farklı öncelikler verin.
2. Her bölümün yararlı takip soruları sorması için Agent Framework sıralı düzenlemesini
   kullanın. Başkanın fikir ayrılıklarını korumasını ve yanıtlanmamış soruları listelemesini sağlayın.
3. Örneğin hayalî bir kurs politikasını sorgulayan, salt okunur ve türü belirlenmiş bir işlev aracı ekleyin.
   Bir görüşmeyi kaydedip sürdürün ve izini inceleyin.
4. Gerçekçi olmayan bir bütçe ve hassas öğrenci verilerini
   içeren bir istek de dahil olmak üzere en az üç sunumu değerlendirin. Kararları tavsiye niteliğinde tutun: aracılar
   harcama yetkisi veremez veya öğrencilerle iletişime geçemez.

**İleri hedef:** yukarıdaki barındırma kılavuzunu kullanarak toplantı iş akışını Foundry'de barındırılan bir aracı olarak dağıtın
veya toplantıyı özetleyen yönetilen bir istem aracısı oluşturun.
Hangi kodun uygulamanızda, hangisinin Foundry'de çalıştığını belgeleyin. İşiniz bitince
test aracılarını, saklanan görüşmeleri ve kullanılmayan ücretli kaynakları kaldırın.

## Temel çıkarımlar

- Aracı; uygulamanızın izinleriyle sınırlandırılmış bir model, durum ve araçlar bütünüdür.
- Tek bir Agent Framework aracısı ve Entra ID ile başlayın; iş akışlarını yalnızca gerektiğinde ekleyin.
- Foundry Models dağıtımları sağlar; Foundry Agent Service ise yönetilen aracı özellikleri ekler.
- Durumu bilinçli biçimde kalıcılaştırın, araç çağrılarını gözlemleyin, kaliteyi ve güvenliği değerlendirin.
- Yeni Foundry aracıları için güncel/conversations ve Responses API'lerini tercih edin.

## Öğrenmeye devam edin

- [Yeni Başlayanlar için Yapay Zekâ Aracıları](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Framework belgeleri](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service belgeleri](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Models belgeleri](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->