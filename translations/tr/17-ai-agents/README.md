[![Yapay zekâ aracıları dersi videosu (Aralık 2026 güncellemesinden önce kaydedildi)](../../../translated_images/tr/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Yapay zekâ aracıları oluşturma

## Giriş

Yapay zekâ aracıları, bir dil modelini araçlarla ve konuşma durumuyla birleştirir. Bir aracı yalnızca ne yapılacağını
önermek yerine, kullanılabilir bir aracı seçebilir, sonucunu inceleyebilir ve
sonra ne yapacağına karar verebilir. Hangi eylemleri gerçekleştirebileceğine siz, geliştirici olarak, karar verirsiniz.

Bu ders, Microsoft platformundaki birbirini tamamlayan üç yapı taşını ele alır:

- **Microsoft Agent Framework**: Python veya .NET'te aracılar yazın ve düzenleyin.
- **Foundry Agent Service**: Aracı tanımları, konuşmalar ve araçlar için yönetilen bir hizmet kullanın.
- **Microsoft Foundry Models**: Aracılarınızın çağırdığı modelleri keşfedin ve dağıtın.

Orijinal video, önceki çerçeveleri tanıtıyor. Güncel uygulama için aşağıdaki
örnekleri izleyin. Ürün ve paket bilgileri şu tarihte kontrol edildi: **4 Aralık 2026**.

## Öğrenme hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Bir aracının **LLM + durum + araçlar** tanımını açıklamak.
- Türlenmiş bir işlev aracı ve Microsoft Entra ID kimlik doğrulamasıyla Agent Framework aracısı oluşturmak.
- Konuşma durumunu korumak ve birden fazla aracıyı koordine etmek.
- Kendi aracı uygulamanızı çalıştırmakla Foundry Agent Service kullanmak arasında seçim yapmak.
- Aracı davranışını değerlendirmek ve araçları izinler ile insan onayı kullanarak korumak.

## Yapay zekâ aracıları nedir?

**Yapay zekâ aracıları, büyük dil modellerinin (LLM'lerin) erişim sağlayarak görevleri yerine getirmesine olanak tanır
duruma ve araçlara.**

![Bir aracı, kullanıcının isteğine göre eyleme geçmek için bir dil modelini, konuşma durumunu ve araçları birleştirir.](../../../translated_images/tr/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Büyük dil modeli** - Model, isteği yorumlar ve bir sonraki eylemi önerir.
Ders metnindeki varsayılan `gpt-6-luna` (Azure sürümü `2026-09-22`), sizin seçtiğiniz bir ad altında dağıtılır. Yayımlanan kullanımdan kaldırılma tarihi
ise **11 Mart 2028**. GA etiketi, her bölgede erişim olduğunu, araç uyumluluğunu veya altı aylık bir güvenceyi
kanıtlamaz.
Şunları izleyin: [sağlayıcının yaşam döngüsü incelemesini](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
ve ardından bu dersteki aracıları ve konuşma durumunu dağıtımınızda doğrulayın.
Araçlarla akıl yürütmek için Responses'ı kullanın; Chat Completions işlev çağrıları
`reasoning_effort="none"` bu model için.

**Durum** - Konuşma geçmişi, araç sonuçları ve uygulama verileri bir sonraki tur için bağlam
sağlar. Durum, model eğitimiyle aynı şey değildir ve
bir işlem yeniden başlatıldığında otomatik olarak korunmaz.

**Araçlar** - İşlevler, arama hizmetleri, API'ler veya diğer aracılar belirli görevleri yerine getirir.
Model bir araç çağrısı ister; uygulamanız veya hizmet bu çağrıyı yürütür.
Bir modele araç vermek, uygulamanızın erişim denetimlerini atlama izni vermez.

## Yapay zekâ aracıları ne zaman kullanılmalı?

Bir görevdeki sonraki adım, görev sırasında keşfedilen bilgilere bağlı olduğunda aracılar kullanışlıdır.
Bir eğitim asistanı ders yönergelerini getirebilir, dersin ön koşullarını denetleyebilir ve
öğrenciye açıklayıcı bir soru sorabilir. Bir destek aracısı bir sorunu teşhis edip
bir kişinin onaylaması için destek talebi taslağı hazırlayabilir.

Sabit bir hesaplama veya öngörülebilir bir işlem sırası için sıradan kod kullanın. Yalnızca belgelerdeki bilgilere dayalı bir yanıta ihtiyacınız varsa bilgi getirme ve
tek bir model çağrısı kullanın. Birden fazla aracı gecikmeyi, maliyeti ve hata olasılıklarını artırır: tek bir aracıyla başlayın ve yalnızca açık bir neden varsa yenilerini ekleyin.
Birden fazla aracı, gecikme, maliyet ve hata olasılıklarını artırır: tek bir aracıyla başlayın ve yalnızca açık bir neden varsa yenilerini ekleyin.

| İhtiyacınız | Uygun bir başlangıç noktası | İşlettiğiniz şeyler |
| --- | --- | --- |
| Özel Python//.NET mantığı, açık iş akışları ve yerel araçlar | Microsoft Agent Framework | Uygulamanız, barındırma ortamınız, durum depolama alanınız ve telemetriniz |
| Yönetilen aracı tanımları, hizmet tarafındaki araçlar ve konuşmalar | Foundry Agent Service | Aracı yapılandırması, erişim, değerlendirmeler ve bağlı kaynaklar; Foundry aracı hizmetini işletir |
| Mevcut grafik tabanlı bir uygulama veya başka bir ekosistem | LangGraph gibi diğer çerçeveler | Uygulamanız ve çerçeve tümleştirmeleri; Foundry yine de modeller sağlayabilir |

Bunlar birbirini dışlayan seçenekler değildir. Agent Framework, Foundry Agent Service'i çağırabilir
ve Agent Framework kodu, Foundry'de barındırılan bir aracı olarak paketlenebilir.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
Microsoft, OpenAI ve diğer sağlayıcılardan modeller içeren bir katalog sunar. Bir
modelin lisansını, yaşam döngüsünü, desteklenen API'lerini, araç çağırma özelliğini, bölgelerini ve fiyatlandırmasını öğrenmek için model kartını inceleyin.
Model adını değiştirmenin aracı davranışını koruyacağını varsaymayın.

### Model dağıtma ve kimlik doğrulama

1. Şunları izleyin: [kurs sağlayıcısı kurulumunu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ve [Foundry kaynak hızlı başlangıç kılavuzunu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   kullanarak Azure aboneliğinizde bir Foundry kaynağı ve projesi oluşturun.
2. Şurada: [Foundry kataloğunda](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   bir sürüm `gpt-6-luna` seçin `2026-09-22` ve mevcut bir **Global Standard** dağıtımıyla dağıtın.
   Şunu not edin: **dağıtım adı**, Yalnızca katalog model kimliğini değil.
3. Şunu kopyalayın: **proje uç noktası** projenizin karşılama/genel bakış sayfasından. Şuna benzer:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Yöneticinizden **Foundry User** rolünü (önceden **Azure AI User**) olarak biliniyordu
   model ve aracı çağırmak için uygun Foundry kapsamındaki bu rolü isteyin. Kaynak veya dağıtım oluşturmak için ek
   izinler gerekir; bkz. [hızlı başlangıç ön koşulları](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Şunu yükleyin: [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   çalıştırın `az login`ve ardından amaçlanan aboneliği şununla seçin: `az account set --subscription <subscription-id>`.
   Örnekler `AzureCliCredential` yerel olarak kullanır. Azure'da geliştiricinin CLI oturumu yerine, bilinçli olarak
   yapılandırılmış bir yönetilen kimliği tercih edin.

> [!IMPORTANT]
> Foundry, modelleri keşfetmenin kolay bir yoludur; ancak **çıkarımın ücretsiz olacağına dair bir güvence değildir**.
> Örnekleri çalıştırmadan önce deneme uygunluğunu, abonelik faturalandırmasını, model ve araç ücretlerini ve kotaları
> kontrol edin. Bir bütçe belirleyin ve artık ihtiyacınız olmayan kaynakları kaldırın.

### Dağıtım seçeneklerini anlama

**Sunucusuz API** çıkarım altyapısının Microsoft tarafından işletildiği anlamına gelir. Bu
seçenek kapsamında **Standard** dağıtımları belirteç başına ücretlendirilirken **Provisioned** dağıtımları
verim kapasitesi ayırır. Global, Data Zone ve coğrafyaya dayalı seçenekler çıkarımın
nerede işlendiğini etkiler. Bu alıştırma için genellikle Provisioned kapasiteye gerek yoktur.
Yönetilen işlem, özel işlem gücü gerektiren modeller için ayrı bir seçenektir.
Şuraya bakın: [dağıtım türü karşılaştırması](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, sürümü `2025-11-18`GA durumundadır ve desteklenen temel
modeller arasından seçim yapar. Araç uyumluluğunu denetlemenin veya sonuçları değerlendirmenin yerini tutmaz.
Karşılaştırmaları daha kolay yorumlayabilmek için bu derste belirli bir dağıtım kullanın.

> [!NOTE]
> **Daha önce GitHub Models kullandınız mı? Geçiş yapmanın yolu burada.** Hizmet şu tarihte kullanımdan kaldırıldı:
> **30 Temmuz 2026**, çıkarım API'si de bu kapsama dahildi. Bir Foundry projesi oluşturun, bir
> model dağıtın, uç noktayı değiştirin ve eski model erişim belirtecini Entra ID
> kimlik doğrulamasıyla değiştirin. Eski model erişim gizli anahtarını ortamınızdan kaldırın.
> Şuraya bakın: [resmî geçiş kılavuzu](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Aşağıdaki, geçişe ilişkin bir karşılaştırmadır; **çalıştırılabilir bir eski örnek değildir**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Eksiksiz [model erişimi örneği](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) yükler `.env`kimlik doğrulaması yapar,
dağıtılmış modeli çağırır ve istemcilerini kapatır. Proje uç noktaları ile kaynak
uç noktaları farklıdır: tahmin yürüterek bir proje yolunu kaynak uç noktasına eklemeyin.

**API anahtarı alternatifi:** bir kaynağın uç noktasını kullanan mevcut kurs örnekleri `/openai/v1/`
şuradan bir anahtar alıp OpenAI istemcisine aktarabilir: `AZURE_INFERENCE_CREDENTIAL` Bu, buradaki varsayılan yaklaşım değildir. Bir anahtarı Entra kimlik bilgisi olarak aktarmayın veya bir
kaynak anahtarının proje aracı yönetimi API'lerine erişim sağladığını varsaymayın.
Microsoft Agent Framework

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
Python ve .NET'te aracılar ve çok aracılı iş akışları için Microsoft'un açık kaynaklı
çerçevesidir. Bu ders için önerilen, Microsoft'un kod öncelikli başlangıç noktasıdır.
Çerçeve uygulamanızda çalışır; onu seçmek kodunuzun otomatik olarak barındırılacağı veya
durumunuzun kalıcı olarak saklanacağı anlamına gelmez.

### Bu dersi ayarlama

Yeni bir ortam için **Python 3.14.11** kullanın; **Python 3.12** kursun gerektirdiği en düşük sürümdür.
Bu dersteki sabitlenmiş Agent Framework paketlerini, kök kurs bağımlılıklarıyla karıştırmak yerine ayrı bir sanal
ortamda tutun.

Şuradan `17-ai-agents`başlayıp, bir sanal ortam oluşturun ve etkinleştirmek için
[yerel kurulum yönergelerini](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)izleyin; ardından şunu çalıştırın:

```bash
python -m pip install -r python/requirements.txt
```

Kopyalayın [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) şuraya `.env` **bu ders dizininde**, ardından ayarlayın:
`FOUNDRY_PROJECT_ENDPOINT` ve `FOUNDRY_MODEL` değerlerini proje uç noktanız ve dağıtım adınızla değiştirin
adı. Model API anahtarı gerekmez. Python betikleri tam olarak bu dosyayı yükler ve
mevcut ortam değişkenlerini geçersiz kılmaz.

Örnekler şu sürümü sabitler: `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ve
`python-dotenv==1.2.4`. Yükseltmeden önce şunları kontrol edin:
[PyPI paketi](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ve [yukarı akış deposu](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
çünkü paket sürümlerinin tümü aynı değildir.

### Türlenmiş işlev aracı kullanan tek bir aracı

Eksiksiz [Python örneğini](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

çalıştırın. Bu `get_course_policy(topic: str) -> str` işlev, açıkça etiketlenmiş küçük bir
kurgusal eğitim politikası döndürür. Dekoratör, parametre açıklaması ve docstring `@tool` aracı modele tanımlar.
dekoratörü, parametre açıklaması ve docstring'i aracı modele tanımlar. `FoundryChatClient` projenize şu kimlik bilgisiyle bağlanır:
`AzureCliCredential`; `Agent` araç çağrısı döngüsünü yönetir.

Bu, sabit içeriğe sahip salt okunur bir araçtır; canlı bir okul politikası hizmeti değildir.
Gerçek bir uygulamada araç bağımsız olarak, modelin talimatlarından ayrı biçimde, araç bağımsız değişkenlerini doğrulamalı ve
oturum açmış kullanıcının izinlerini uygulamalıdır.

Eşdeğer .NET örneği için **.NET 8 SDK veya sonraki bir sürümü**, yükleyin; ardından
`17-ai-agents`şuradan çalıştırın:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) şunu kullanır: `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` ve `DefaultAzureCredential`, ayrıca aynı ders `.env`.
proje dosyasını [yükler.](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) şunu sabitler: `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ve `dotenv.net` 4.2.0.
şu [NuGet paketi](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
temel Agent Framework bağımlılıklarını getirir.

### İş parçacıkları, oturumlar ve kalıcılık

Eski öğreticiler bir konuşma kapsayıcısına *iş parçacığı*. der. Güncel Agent
Framework API'sinde bu kapsayıcı bir **AgentSession'dır**. Oturumları turlar arasında yeniden kullanın; aksi takdirde bir
takip sorusu için bağlam bulunmayabilir.

Python örneği şu yöntemle bir oturum oluşturur: `agent.create_session()`, iki tur çalıştırır,
şununla serileştirir: `session.to_dict()` ve şununla geri yükler: `AgentSession.from_dict()`.
Kaydedilen oturumdan devam etmek için örneği yeniden çalıştırın. Eşdeğer .NET örneği şu yöntemle bir oturum oluşturur:
`CreateSessionAsync()`, şununla serileştirir: `SerializeSessionAsync()` ve şununla geri yükler:
`DeserializeSessionAsync()`.

Örnekler durumu, dersin yok sayılan `.state` dizininde kaydeder. Bu,
öğretim amaçlı bir kolaylıktır; **çok kullanıcılı bir kalıcılık tasarımı değildir**. Üretim depolama alanını koruyup şifreleyin, saklama sınırları belirleyin ve
bir konuşmayı sürdürmeden önce kullanıcı/kiracısının sahipliğini doğrulayın. Yerel bir oturum sunucu tarafındaki geçmişe başvurabilir;
bu başvuruyu kaydetmek, hizmetteki verilerin bağımsız bir yedeğini oluşturmaz.
Şuraya bakın:
oturum depolama yönergeleri [oturum depolama yönergeleri](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP ve barındırılan araçlar

İsteğe bağlı [araçlar örneği](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) iki farklı seçeneği gösterir:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Kod yorumlayıcı** Python kodunu dizüstü bilgisayarınızda değil, hizmet tarafından yönetilen bir ortamda
çalıştırır. İstatistikleri hesaplayabilir veya grafik oluşturabilir; ayrıca araç ücretleri vardır.
Örnek şunu kullanır: `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** araçları standart bir arayüz üzerinden sunar.
`FoundryChatClient.get_mcp_tool()` Foundry'ye uzak bir MCP sunucusunu çağırmasını söyler.
Örnek yalnızca şuna izin verir: `microsoft_docs_search` genel Microsoft Learn sunucusunda
ve salt okunur aramanın otomatik yürütülmesine açıkça izin verir. Bu, rastgele araçlara veya özel verilere
erişim sağlamaz. Uzak bir MCP sunucusunu yine de birilerinin işletmesi gerekir:
barındırılan araçların *yürütülmesi* Foundry'nin her
üçüncü taraf MCP sunucusunu barındırdığı anlamına gelmez.

Yan etkilere yol açan araçlar için onay isteyin ve yürütmeden önce onay akışını
uygulayın. Güvenilmeyen bir MCP sunucusu için hiçbir zaman genel otomatik onay kullanmayın.
Şuraya bakın: [barındırılan MCP araçları](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Çok aracılı iş akışları

Güncel Python orkestrasyon oluşturucuları şunlardır: `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ve `GroupChatBuilder` içinde `agent_framework.orchestrations`.
Sıralı işleme, bağlamı bir işlem hattı boyunca aktarır; eşzamanlı işleme ise işi birden fazla kola dağıtır.
işi tamamlar; devir kontrolü aktarır; grup sohbeti ortak bir tartışmayı koordine eder.
Şunlara göz atın: [sıralı iş akışı öğreticisi](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
daha karmaşık örüntüler eklemeden önce.

Eksiksiz [iş toplantısı örneği](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) sıralı bir
iş akışı kullanır: önce öğretim lideri, sonra mühendislik lideri, ardından başkan. Her katılımcı
önceki tartışmayı görür ve başkan, bir iş kararının onaylandığını varsaymak yerine
çözümlenmemiş soruları özetler.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry gözlemlenebilirliği

Python aracısı ve iş akışı şunu çağırır: `configure_otel_providers()`. İzleri yerel olarak incelemek için
derste `ENABLE_CONSOLE_EXPORTERS=true` şunu ayarlayın: `.env`. Bir toplayıcı için
şunu yapılandırın: `OTEL_EXPORTER_OTLP_ENDPOINT` ve uygun dışa aktarıcı kimlik doğrulamasını kullanın.
Hassas içerik yakalamayı devre dışı bırakın: istemler, öğrenen verileri ve araç sonuçları
kişisel bilgiler içerebilir.

Application Insights'ı bir Foundry projesine bağlamak **yerel uygulamanızı otomatik olarak** enstrümante etmez. Uygulamanızın dışa aktarıcısını izlerini gönderecek şekilde yapılandırın
ve araç seçimlerini, hataları, gecikmeyi,
maliyeti ve yanıt kalitesini incelemek için Foundry izleme/değerlendirmesini kullanın.
Python ve .NET gözlemlenebilirlik kılavuzunu [izleyin](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
aracıları oluşturmak, dağıtmak ve işletmek için yönetilen platformdur. Bir **istem
aracısı** sürümlenmiş bir tanım saklar: (model, yönergeler ve araçlar) Foundry'de.
Bir **barındırılan aracı** kendi kodunuzu Foundry tarafından yönetilen altyapıda çalışacak şekilde paketler.
Bir **geçici aracı**, (Agent Framework örneğimiz gibi), tanımını
uygulamanızda tutarken Foundry projesinin Responses API'sini çağırır.

Bir model, yönergeler ve yönetilen araçlar
yeterliyse yönetilen bir istem aracısı seçin. Özel uygulama mantığına, yerel araçlara
veya barındırma üzerinde denetime ihtiyacınız varsa kendi Agent Framework sürecinizi seçin. Bu yollar modelleri ve
hizmet tarafındaki araçları paylaşabilir; bunlar birbirine rakip SDK'lar değildir.

### Bir projede aracı oluşturma

Foundry portalında projenizi ve **Agents** sayfasını açın, bir istem aracısı oluşturun, dağıtımınızı seçin, yönergeler ekleyin ve bunu oyun alanında deneyin.
Yalnızca ihtiyaç duyduğu araçları ve bağlantıları ekleyin. Portal etiketleri değişebilir;
güncel adımlar
[istem aracısı hızlı başlangıç kılavuzunda](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
bulunur.

SDK'deki karşılığı:

```bash
python python/managed_agent.py
```

Eksiksiz [örnek](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) şunları kullanır: `AIProjectClient`,
`PromptAgentDefinition` ve `project.agents.create_version()`. Benzersiz adlı bir öğretim aracısı oluşturur, Responses uç noktasını açıkça yeni sürüme yönlendirir,
iki tur çalıştırır ve ardından konuşmasını, yanıtlarını ve geçici aracısını siler.
Yerel işlev aracınızı dağıtmaz:
yerel kod bir çağıran içinde kalmalı veya ayrı olarak barındırılmalıdır.
yerel kod bir çağıran içinde kalmalı veya ayrı olarak barındırılmalıdır.

### İletiler ve yürütme yaşam döngüsü

Yeni **aracılar için**, bir aracı sürümü oluşturun, bir **konuşma**, oluşturun ve
girdiyi **Responses kullanarak**. gönderin. Bir konuşma, araç çağrıları ve
sonuçları dahil olmak üzere iletileri ve diğer öğeleri depolar; bir yanıt, yürütmeyi ve çıktısını temsil eder. Takip iletisi için/aynı konuşma kimliğini yeniden kullanın. Yerel bir araç veya onay gerektiren yanıt, çağıran istenen sonucu ya da onayı sağlayana kadar
tamamlanmış sayılmaz.
tamamlanmış sayılmaz.

Şunlarla da karşılaşabilirsiniz: **iş parçacıkları, iletiler ve çalıştırmalar** Foundry *classic'te (bir iş parçacığı oluşturun, kullanıcı iletisi ekleyin, çalıştırma başlatın, gerekli eylemleri ele alın ve tamamlanmayı inceleyin;)*:
yardımcı iletiyi okumadan önce
hata durumunu da kontrol edin. Bu/SDK nesnelerini veya yaşam döngüsü çağrılarını güncel konuşmalar ve
Responses örnekleriyle/karıştırmayın.
Buradaki yeni geliştirmelerde
[proje Responses API hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### yer alır.

Aşağıdakiler, açıkça önizleme olarak işaretlenenler dışında, güncel belgelerde GA durumundaki araç yollarıdır.
Her
aracın model/bölgesi gereksinimlerini ve bağlantı izinlerini kontrol edin; hizmetin GA olması,
ilişkili her özelliğin GA olduğu anlamına gelmez.

| Araç | Amaç ve kullanılabilirlik sınırı |
| --- | --- |
| [Dosya arama](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Yüklenen dosyalardan bilgi alın/vektör depoları; yükleme izinlerini ve depolama maliyetlerini yönetin. |
| [Kod yorumlayıcısı](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Yönetilen bir ortamda Python çalıştırır; ek ücretler uygulanır. |
| [Bing Search ile temellendirme](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Yanıtları herkese açık web bilgilerine dayandırır ve alıntıları korur. Bing Custom Search **(önizleme)** durumundadır ve burada kullanılmaz. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Bağlı bir arama dizininden bilgi alır; arama kaynağı ve verilerine ilişkin izinler sizin sorumluluğunuzdadır. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Desteklenen bir OpenAPI belirtimindeki işlemleri kullanıma sunar; kimlik doğrulamayı yapılandırın ve işlemleri kısıtlayın. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Uzak araç sunucularına açık izin listeleri ve onay ilkeleriyle bağlanır. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Barındırılan iş mantığınızı belgelenen kuyruk tabanlı araç veya MCP sunucusu aracılığıyla bağlayın; işlevi ayrı olarak dağıtın ve güvenliğini sağlayın. |

[A2A araç türü `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
1.0 protokolünü destekler ve GA durumundadır. Eski `a2a_preview` tümleştirme ise
**(önizleme)**. durumundadır. Başka bir aracıyı bağlamak, bir uç nokta üzerinden iş devri yapar;
işlem açısından aynı anlambilimi, işlem içi sıralı bir iş akışıyla sunmaz.
Bu dersin çok aracılı alıştırmasını Agent Framework'te tutun;
klasik bağlı aracı örneklerini yeni SDK'ye kopyalamayın.

### Kimlik, güvenlik ve değerlendirme

İş yükleri için Entra ID, kapsamlandırılmış roller ve yönetilen kimlikler kullanın. Bir çağıranın
bir aracıyı çağırma yetkisi, sonraki aşamadaki verilerine erişimi otomatik olarak yetkilendirmez.
Araç bağlantısı kimliklerini ve veri erişimini bilinçli biçimde yapılandırın.

Foundry, içerik güvenliği denetimleri ve izleme/değerlendirme özellikleri sağlar.
Yalnızca akıcı yanıtları değil; görev başarısını, temellendirmeyi, uygunsuz bilgi ifşasını, araç seçimini ve
hatalardan kurtarmayı değerlendirin. İçerik filtreleri araç
yetkilendirmesinin veya insan incelemesinin yerini tutmaz.

Agent Framework bu hizmetle `FoundryChatClient` ve onun
yönetilen aracı tümleştirmeleri aracılığıyla tümleşir. Kendi iş akışınız için yönetilen bir uç noktaya ihtiyacınız varsa
Foundry barındırılan aracı kılavuzunu [izleyin;](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
istem aracısı tanımı oluşturmanın Python veya .NET kodunu yüklediğini varsaymayın.

## Karşılaşabileceğiniz diğer çerçeveler

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** durum bilgili grafikler, kalıcı yürütme ve insanın sürece dahil olduğu denetim
sağlar. Bu, bu derste daha önce kullanılan eski LangChain yürütücüsü öğreticisi yerine öğrenebileceğiniz grafik tabanlı
seçenektir.
Uygun model tümleştirmesiyle Foundry Models'ı çağırabilir.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** aracılar, araçlar ve devirler
sağlar. Uyumlu Foundry Models uç noktalarını kullanabilir; ancak seçilen modelin API desteğini
kontrol etmeli ve tüm OpenAI barındırılan özelliklerinin başka bir uç noktada bulunduğunu varsaymak yerine izlemeyi ayrı olarak
yapılandırmalısınız.

## Sorumlu Yapay Zekâ: denetimi insanlarda tutun

- **İnsan onayı gerektiren adımlar**: ileti göndermeden önce açık onay
  gerektirir; kayıtları değiştirmeden, para harcamadan veya tavsiye yayımlamadan önce de onay alın. Onayı yalnızca sistem isteminde değil,
  kodda uygulayın.
- **Araç izinleri**: salt okunur olarak başlayın, araçlara ve işlemlere izin listesi uygulayın,
  bağımsız değişkenleri doğrulayın ve en az ayrıcalık ilkesini uygulayın. Gizli bilgileri istemlerden ve araç çıktılarından uzak tutun.
- **İstem enjeksiyonu**: belgeler, web sayfaları ve MCP sonuçları güvenilmeyen verilerdir.
  Gizli bilgileri açığa çıkarmaya, ilkeleri değiştirmeye veya ilgisiz
  araçları çağırmaya yönelik gömülü yönergeleri yok sayın. Bu saldırıları sınayın ve model kandırılsa bile etkilerini sınırlayın.
- **Değerlendirme**: gerçekçi ve hasmane görevlerden oluşan küçük bir küme hazırlayın, izleri inceleyin,
  başarılı sonuçları ölçün ve zaman,/araç çağrısı ve/maliyet sınırları belirleyin. Bir modeli, istemi, aracı veya çerçeve sürümünü
  değiştirdikten sonra yeniden değerlendirin.

## Ödev

Bir eğitim girişiminin departmanları arasında iş toplantısını simüle eden bir uygulama oluşturun. Şununla başlayın:
meeting.py [ve Foundry model dağıtımınız.](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ve Foundry model dağıtımınız.

1. Bir ürün fikri sunun. Öğretim, mühendislik ve finans için farklı öncelikler belirleyin.
2. Her departmanın faydalı takip soruları sorması için Agent Framework sıralı düzenlemesini
   kullanın. Başkanın anlaşmazlıkları korumasını ve yanıtlanmamış soruları listelemesini sağlayın.
3. Kurgusal bir ders ilkesi sorgulaması gibi salt okunur, türü belirlenmiş bir işlev aracı ekleyin.
   Bir konuşmayı kaydedip sürdürün ve izini inceleyin.
4. Gerçekçi olmayan bütçe ve hassas öğrenen verilerini içeren bir istek dahil en az üç sunumu değerlendirin.
   Kararları tavsiye niteliğinde tutun: aracılar harcamalara izin veremez veya öğrenenlerle iletişime geçemez.
   öğrenenlerle iletişime geçemez.

**İleri düzey hedef:** Toplantı iş akışını yukarıdaki barındırma kılavuzunu kullanarak Foundry'de barındırılan bir aracı olarak
dağıtın veya toplantıyı özetleyen yönetilen bir istem aracısı oluşturun.
Hangi kodun uygulamanızda, hangisinin Foundry'de çalıştığını belgeleyin. İşiniz bittiğinde
test aracılarını, depolanan konuşmaları ve kullanılmayan, ücretlendirilen kaynakları kaldırın.

## Önemli çıkarımlar

- Bir aracı; uygulamanızın izinleriyle sınırlandırılmış, durum ve araçlar içeren bir modeldir.
- Tek bir Agent Framework aracısı ve Entra ID ile başlayın; iş akışlarını yalnızca gerektiğinde ekleyin.
- Foundry Models dağıtımları sağlar; Foundry Agent Service ise yönetilen aracı özellikleri ekler.
- Durumu bilinçli biçimde kalıcı hale getirin, araç çağrılarını gözlemleyin ve hem kaliteyi hem güvenliği değerlendirin.
- Yeni Foundry aracıları için/güncel conversations ve Responses API'lerini tercih edin.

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