[![AI agentleri dersi videosu (Aralık 2026 güncellemesinden önce kaydedildi)](../../../translated_images/tr/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Yapay zekâ ajanları oluşturma

## Giriş

Yapay zekâ ajanları, bir dil modelini araçlar ve konuşma durumuyla birleştirir. Bir ajan yalnızca
ne yapılacağını önermek yerine, kullanılabilir bir aracı seçebilir, sonucunu inceleyebilir ve
sonra ne yapacağına karar verebilir. Geliştirici olarak hangi eylemleri gerçekleştirebileceğine siz karar verirsiniz.

Bu ders, Microsoft platformundaki birbirini tamamlayan üç yapı taşını ele alıyor:

- **Microsoft Agent Framework**: Python veya .NET'te ajanlar yazıp düzenleyin.
- **Foundry Agent Service**: ajan tanımları, konuşmalar ve araçlar için yönetilen bir hizmet kullanın.
- **Microsoft Foundry Models**: ajanlarınızın çağırdığı modelleri keşfedin ve dağıtın.

Özgün video, önceki çerçeveleri tanıtıyor. Güncel uygulama için aşağıdaki örnekleri izleyin.
Ürün ve paket bilgileri şu tarihte kontrol edildi: **4 Aralık 2026**.

## Öğrenme hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Bir ajanın **LLM + durum + araçlar** tanımını açıklamak.
- Türlenmiş işlev aracı ve Microsoft Entra ID kimlik doğrulamasıyla bir Agent Framework ajanı oluşturmak.
- Konuşma durumunu korumak ve birkaç ajanı koordine etmek.
- Kendi ajan uygulamanızı çalıştırmak ile Foundry Agent Service kullanmak arasında seçim yapmak.
- Ajan davranışını değerlendirmek ve araçları izinler ile insan onayıyla korumak.

## Yapay zekâ ajanları nedir?

**Yapay zekâ ajanları, büyük dil modellerinin (LLM'lerin) erişim vererek görevleri yerine getirmesini sağlar
durum ve araçlara.**

![Bir ajan, kullanıcının isteği doğrultusunda eyleme geçmek için bir dil modelini, konuşma durumunu ve araçları birleştirir.](../../../translated_images/tr/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Büyük dil modeli** - Model, isteği yorumlar ve sonraki eylemi önerir.
Foundry kataloğundaki örnekler arasında `gpt-5-mini` (sürüm `2025-08-07`),
`gpt-5.4-mini` (sürüm `2026-03-17`) ve `Llama-3.3-70B-Instruct`bulunur. Bunlar, kontrol edilen
genel kullanıma açık (GA) durumundadır
[model yaşam döngüsü tablosunda](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA olması, her bölgede kullanılabileceği veya her araçla uyumlu olduğu anlamına gelmez. Bu derste
kursun varsayılan modeli `gpt-5-mini`kullanılır ve seçtiğiniz bir adla dağıtılır.

**Durum** - Konuşma geçmişi, araç sonuçları ve uygulama verileri sonraki tur için bağlam sağlar.
Durum, model eğitimiyle aynı şey değildir ve
bir işlem yeniden başlatıldığında otomatik olarak korunmaz.

**Araçlar** - İşlevler, arama hizmetleri, API'ler veya diğer ajanlar belirli görevleri yerine getirir.
Model bir araç çağrısı ister; uygulamanız veya hizmet çağrıyı yürütür.
Bir modele araç vermek, uygulamanızın erişim denetimlerini atlama izni vermez.

## Ajanları ne zaman kullanmalı?

Bir görevin sonraki adımı, görev sırasında keşfedilen bilgilere bağlı olduğunda ajanlar yararlıdır.
Bir eğitim asistanı ders yönergelerini getirebilir, ders ön koşullarını kontrol edebilir ve
öğrenciye açıklayıcı bir soru sorabilir. Bir destek ajanı sorunu teşhis edip bir kişinin
onaylaması için destek kaydı taslağı hazırlayabilir.

Sabit bir hesaplama veya öngörülebilir bir sıra için sıradan kod kullanın. Yalnızca belgelere dayalı
bir yanıt gerekiyorsa bilgi getirme ve tek bir model çağrısı kullanın. Birden çok ajan
gecikme, maliyet ve hata olasılıklarını artırır: tek ajanla başlayın, yalnızca açık bir gerekçe varsa çoğaltın.

| İhtiyacınız | Uygun bir başlangıç noktası | İşlettiğiniz bileşenler |
| --- | --- | --- |
| Özel Python/.NET mantığı, açık iş akışları ve yerel araçlar | Microsoft Agent Framework | Uygulamanız, barındırma, durum depolama ve telemetri |
| Yönetilen ajan tanımları, hizmet tarafındaki araçlar ve konuşmalar | Foundry Agent Service | Ajan yapılandırması, erişim, değerlendirmeler ve bağlı kaynaklar; Foundry ajan hizmetini işletir |
| Mevcut grafik tabanlı bir uygulama veya başka bir ekosistem | LangGraph gibi diğer çerçeveler | Uygulamanız ve çerçeve tümleştirmeleri; Foundry yine de model sağlayabilir |

Bunlar birbirini dışlamaz. Agent Framework, Foundry Agent Service'i çağırabilir;
Agent Framework kodu da Foundry'de barındırılan bir ajan olarak paketlenebilir.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
Microsoft, OpenAI ve diğer sağlayıcılardan modeller içeren bir katalog sunar. Bir
modelin lisansı, yaşam döngüsü, desteklenen API'leri, araç çağırma desteği, bölgeleri ve fiyatlandırması için kartını inceleyin.
Model adını değiştirmenin ajan davranışını koruyacağını varsaymayın.

### Model dağıtma ve kimlik doğrulama

1. İzleyin: [kurs sağlayıcısı kurulumu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ve [Foundry kaynağı hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   Azure aboneliğinizde bir Foundry kaynağı ve projesi oluşturmak için.
2. Şuradaki [Foundry kataloğunda](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   öğesini seçin `gpt-5-mini` ve mevcut bir **Global Standard** dağıtımını kullanarak dağıtın.
   Şunu kaydedin: **dağıtım adı**, yalnızca katalog model kimliğini değil.
3. Şunu kopyalayın: **proje uç noktası** projenizin karşılama/genel bakış sayfasından. Şuna benzer:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Yöneticinizden şu rolü isteyin: **Foundry User** rolünü (önceden **Azure AI User**) uygun Foundry kapsamı için
   modelleri ve ajanları çağırmak üzere. Kaynak veya dağıtım oluşturmak için ek
   izinler gerekir; bkz. [hızlı başlangıç ön koşulları](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Şunu yükleyin: [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   çalıştırın `az login`ve amaçlanan aboneliği şununla seçin: `az account set --subscription <subscription-id>`.
   Örnekler, yerel olarak `AzureCliCredential` kullanır. Azure'da geliştiricinin CLI oturumu yerine bilinçli olarak
   yapılandırılmış yönetilen kimlik kullanın.

> [!IMPORTANT]
> Foundry, modelleri keşfetmeyi kolaylaştırır; ancak **çıkarımın ücretsiz olacağı garantisini vermez**.
> Örnekleri çalıştırmadan önce deneme uygunluğunu, abonelik faturalandırmasını, model ve araç ücretlerini ve kotaları kontrol edin.
> Bütçe belirleyin ve artık ihtiyaç duymadığınız kaynakları kaldırın.

### Dağıtım seçeneklerini anlama

**Sunucusuz API** çıkarım altyapısının Microsoft tarafından işletildiği anlamına gelir. Bu
seçenekte **Standard** dağıtımlarda belirteç başına ücret alınırken, **Provisioned** dağıtımlarda
aktarımı işleme konumunu Global, Data Zone ve coğrafyaya dayalı seçenekler belirler.
Bu alıştırma için genellikle Provisioned kapasite gerekmez.
Yönetilen işlem, özel işlem gücü gerektiren modeller için ayrı bir seçenektir.
Bkz. [dağıtım türü karşılaştırması](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router'ın**, sürümü `2025-11-18`GA'dır ve desteklenen temel
modeller arasından seçim yapar. Araç uyumluluğunu kontrol etmenin veya sonuçları değerlendirmenin yerini tutmaz.
Karşılaştırmaları daha kolay yorumlamak için bu derste belirli bir dağıtım kullanın.

> [!NOTE]
> **Daha önce GitHub Models mı kullanıyordunuz? Geçiş yapma yöntemi burada.** Hizmet,
> **30 Temmuz 2026'da**, çıkarım API'si de dahil olmak üzere kullanımdan kaldırıldı. Bir Foundry projesi oluşturun, bir
> model dağıtın, uç noktayı değiştirin ve eski model erişim belirtecini Entra ID
> kimlik doğrulamasıyla değiştirin. Eski model erişim gizli anahtarını ortamınızdan kaldırın.
> Bkz. [resmî geçiş kılavuzu](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Aşağıdaki, geçiş karşılaştırmasıdır; **çalıştırılabilir eski bir örnek değildir**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Eksiksiz [model erişimi örneği](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) şunları yükler: `.env`kimlik doğrulaması yapar,
dağıtılan modeli çağırır ve istemcilerini kapatır. Proje uç noktaları ile kaynak
uç noktaları farklıdır: tahmin yürüterek bir proje yolunu kaynak uç noktasına eklemeyin.

**API anahtarı alternatifi:** bir kaynağın `/openai/v1/`
uç noktasını kullanan mevcut kurs örnekleri, OpenAI istemcisine `AZURE_INFERENCE_CREDENTIAL` bir anahtar iletebilir.
Burada varsayılan yöntem bu değildir. Anahtarı Entra kimlik bilgisi olarak iletmeyin veya
kaynak anahtarının proje ajanı yönetimi API'lerine erişim sağladığını varsaymayın.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
Python ve .NET'te ajanlar ve çok ajanlı iş akışları için Microsoft'un açık kaynaklı
çerçevesidir. Bu ders için önerilen, Microsoft'un kod öncelikli başlangıç noktasıdır.
Çerçeve uygulamanızda çalışır; onu seçmek, kodunuzu otomatik olarak barındırmaz veya
durumunuzu kalıcı olarak saklamaz.

### Bu dersi kurma

Yeni bir ortam için **Python 3.14.11** kullanın; **Python 3.12** kursun asgari sürümüdür.
Bu dersin sabitlenmiş Agent Framework paketlerini ayrı bir sanal
ortamda tutun; kök kurs bağımlılıklarıyla karıştırmayın.

Şuradan `17-ai-agents`bir sanal ortam oluşturup etkinleştirin;
[yerel kurulum yönergelerini](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)izleyin ve ardından şunu çalıştırın:

```bash
python -m pip install -r python/requirements.txt
```

Şunu kopyalayın: [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) şuraya `.env` **bu dersin dizinindeki**, ardından
`FOUNDRY_PROJECT_ENDPOINT` ve `FOUNDRY_MODEL` değerlerini proje uç noktanız ve dağıtım
adınızla ayarlayın. Model API anahtarı gerekmez. Python betikleri bu dosyayı,
mevcut ortam değişkenlerinin üzerine yazmadan yükler.

Örnekler şu sürümleri sabitler: `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ve
`python-dotenv==1.2.4`. Yükseltmeden önce
[PyPI paketini](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ve [yukarı akış deposunu](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
kontrol edin: paket sürümleri tüm bileşenlerde aynı değildir.

### Türlenmiş işlev aracıyla tek bir ajan

Eksiksiz [Python örneğini](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

çalıştırın. Bu `get_course_policy(topic: str) -> str` işlev, açıkça etiketlenmiş küçük bir
kurgusal eğitim ilkesi döndürür. Şu `@tool` dekoratör, parametre tür bildirimi ve belge dizgesi
aracı modele açıklar. `FoundryChatClient` projenize
`AzureCliCredential`; `Agent` bağlanır ve araç çağrısı döngüsünü yönetir.

Bu, sabit içerikli salt okunur bir araçtır; gerçek bir okul politikası hizmeti değildir.
Gerçek bir uygulamada araç bağımsız şekilde, araç bağımsız olarak model talimatlarından ayrı biçimde
araç bağımsız olarak araç bağımsız şekilde, aracın bağımsız olarak imzalı kullanıcının izinlerini denetleyin.

Eşdeğer .NET örneği için **.NET 8 SDK veya daha yenisini**, yükleyin, ardından
`17-ai-agents`şunu çalıştırın:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) şunları kullanır: `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` ve `DefaultAzureCredential`ve aynı ders `.env`.
Öğe [proje dosyası](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) şu sürümü sabitler: `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ve `dotenv.net` 4.2.0.
Öğe [NuGet paketi](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
temel Agent Framework bağımlılıklarını ekler.

### İş parçacıkları, oturumlar ve kalıcılık

Eski eğitimlerde konuşma kapsayıcısına *iş parçacığı*. denir. Güncel Agent
Framework API'sinde bu bir **AgentSession**. Oturumları turlar arasında yeniden kullanın; aksi takdirde
takip sorusunda bağlam bulunmayabilir.

Python örneği, şu öğeyle bir oturum oluşturur: `agent.create_session()`, iki tur çalıştırır,
şununla serileştirir: `session.to_dict()` ve şununla geri yükler: `AgentSession.from_dict()`.
Kaydedilmiş oturumdan devam etmek için örneği yeniden çalıştırın. Eşdeğer .NET örneği bir oturumu
`CreateSessionAsync()`şununla oluşturur: `SerializeSessionAsync()` şununla serileştirir ve şununla geri yükler:
`DeserializeSessionAsync()`.

Örnekler durumu, dersin yoksayılan `.state` dizinine kaydeder. Bu bir
öğretim kolaylığıdır, **çok kullanıcılı bir kalıcılık tasarımı değildir**. Üretim depolamasını koruyup şifreleyin, saklama sınırları belirleyin ve
kullanıcının/görüşmeyi sürdürmeden önce kiracı sahipliğini kontrol edin. Yerel bir oturum, sunucu tarafındaki geçmişe başvurabilir;
bu başvuruyu kaydetmek, hizmet verilerinin bağımsız bir yedeğini oluşturmaz.
Bkz.
oturum depolama yönergeleri [oturum depolama yönergeleri](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP ve barındırılan araçlar

İsteğe bağlı [araçlar örneği](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) iki farklı seçeneği gösterir:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** Python'u dizüstü bilgisayarınızda değil, hizmet tarafından yönetilen bir ortamda
çalıştırır. İstatistikleri hesaplayabilir veya grafik oluşturabilir; araç ücretleri ayrıdır.
Örnek şunu kullanır: `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** araçları standart bir arayüz üzerinden sunar.
`FoundryChatClient.get_mcp_tool()` Foundry'ye uzak bir MCP sunucusunu çağırmasını söyler.
Örnek yalnızca şuna izin verir: `microsoft_docs_search` genel Microsoft Learn sunucusunda
ve salt okunur bu arama için otomatik yürütmeye açıkça izin verir. Bu, rastgele araçlara veya özel verilere
erişim izni vermez. Uzak bir MCP sunucusunu yine de birinin işletmesi gerekir: barındırılan
araç yürütme *Foundry'nin her* üçüncü taraf MCP sunucusunu
barındırdığı anlamına gelmez.

Yan etkileri olan araçlarda onay isteyin ve yürütmeden önce onay sürecinin tamamını
uygulayın. Güvenilmeyen bir MCP sunucusu için hiçbir zaman kapsamlı otomatik onay kullanmayın.
Bkz. [barındırılan MCP araçları](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Çok ajanlı iş akışları

Güncel Python düzenleme oluşturucuları şunlardır: `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ve `GroupChatBuilder` içinde `agent_framework.orchestrations`.
Sıralı işleme, bağlamı bir işlem hattı boyunca aktarır; eşzamanlı işleme işi paralel kollara dağıtır;
devir, denetimi aktarır; grup sohbeti ise ortak bir tartışmayı koordine eder.
Daha karmaşık örüntüler eklemeden önce [sıralı iş akışı öğreticisine](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
bakın.

Eksiksiz [iş toplantısı örneği](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) sıralı bir
iş akışı kullanır: eğitim lideri, mühendislik lideri, ardından başkan. Her katılımcı
önceki tartışmayı görür ve başkan, bir iş kararının onaylandığını iddia etmek yerine
çözümlenmemiş soruları özetler.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry gözlemlenebilirliği

Python aracısı ve iş akışı `configure_otel_providers()`. İzleri
yerel olarak incelemek için `ENABLE_CONSOLE_EXPORTERS=true` derste `.env`. Bir collector için,
şunu yapılandırın: `OTEL_EXPORTER_OTLP_ENDPOINT` ve uygun dışa aktarıcı kimlik doğrulamasını ayarlayın.
Hassas içerik yakalamayı devre dışı bırakın: istemler, öğrenci verileri ve araç sonuçları
kişisel bilgiler içerebilir.

Application Insights'ı Foundry projesine bağlamak **yerel uygulamanızı** otomatik olarak izlemez. Uygulamanızın dışa aktarıcısını, uygulamanın izlerini gönderecek şekilde yapılandırın; ardından araç seçimlerini, hataları, gecikmeyi,
maliyeti ve yanıt kalitesini incelemek için Foundry izleme
izlerini/değerlendirmesini kullanın
Python ve .NET gözlemlenebilirlik kılavuzunu izleyin: [Python ve .NET gözlemlenebilirlik kılavuzu](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
aracılar oluşturmak, dağıtmak ve işletmek için yönetilen platformdur. Bir **istem
aracısı** sürümlenmiş bir tanımı (modeli, yönergeleri ve araçları) Foundry'de depolar.
Bir **barındırılan aracı** kendi kodunuzu Foundry tarafından yönetilen altyapıda çalışacak şekilde paketler.
Bir **geçici aracı**, Agent Framework örneğimizde olduğu gibi, tanımını
uygulamanızda tutarken Foundry projesi Responses API'sini çağırır.

Bir model, yönergeler ve yönetilen araçlar
yeterliyse yönetilen bir istem aracısı seçin. Özel uygulama
mantığına, yerel araçlara veya barındırma üzerinde denetime ihtiyacınız varsa kendi Agent Framework sürecinizi seçin. Bu yollar modelleri ve
hizmet tarafındaki araçları paylaşabilir; bunlar birbirine rakip SDK'lar değildir.

### Bir projede aracı oluşturma

Foundry portalında projenizi ve projenin **Aracılar** sayfasını açın, bir istem
aracısı oluşturun, dağıtımınızı seçin, yönergeler ekleyin ve bunu oyun alanında deneyin.
Yalnızca ihtiyaç duyduğu araçları ve bağlantıları ekleyin. Portal etiketleri değişebilir;
[istem aracısı hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
güncel adımları içerir.

SDK karşılığı için:

```bash
python python/managed_agent.py
```

Bu [eksiksiz örnek](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) şunları kullanır: `AIProjectClient`,
`PromptAgentDefinition` ve `project.agents.create_version()`. Benzersiz bir adla eğitim aracısı oluşturur, Responses uç noktasını açıkça yeni sürüme yönlendirir, iki tur çalıştırır ve sonrasında konuşmasını, yanıtlarını ve geçici aracısını siler.
Kod içinde
Geçici aracı, benzersiz bir adla oluşturur ve Responses uç noktasını açıkça yeni sürüme yönlendirir; iki tur çalıştırır, ardından konuşmasını, yanıtlarını ve geçici aracısını siler.
Yerel işlev aracınızı dağıtmaz:
yerel kod bir çağırıcıda kalmalı veya ayrı olarak barındırılmalıdır.

### İletiler ve yürütme yaşam döngüsü

Yeni aracılar **için**, bir aracı sürümü oluşturun, bir **konuşma**, oluşturun ve
şunu kullanarak girdi gönderin: **Responses**. Bir konuşma, iletileri ve araç çağrıları dâhil diğer öğeleri depolar;
araç çağrılarının/sonuçlarını içerir; bir yanıt ise bir yürütmeyi ve çıktısını temsil eder. Sonraki bir adım için aynı
konuşma kimliğini yeniden kullanın. Yerel bir araç veya onay gerektiren yanıt, çağıran istenen sonucu ya da onayı sağlayana kadar
tamamlanmış sayılmaz.

Şunlarla da karşılaşabilirsiniz: **iş parçacıkları, iletiler ve çalıştırmalar** Foundry *klasik sürümünde (bir iş parçacığı oluşturun, kullanıcı iletisi ekleyin, bir çalıştırma başlatın, gerekli eylemleri gerçekleştirin ve asistan iletilerini okumadan önce)*:
tamamlanma durumunu
inceleyin;/başarısızlık durumunu da. Bu
SDK nesnelerini veya yaşam döngüsü çağrılarını güncel konuşmalar ve/Responses örnekleriyle karıştırmayın.
Buradaki yeni geliştirmelerde şu kılavuz izlenir:
[proje Responses API hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Yerleşik araçlar ve bağlantılar

Aşağıdakiler, açıkça önizleme olarak işaretlenenler dışında, güncel belgelerde GA durumundaki araç yollarıdır.
Her birinin
aracın model ve/bölge gereksinimlerini ve bağlantı izinlerini kontrol edin; hizmetin GA olması, ilişkili her özelliğin
GA olduğu anlamına gelmez.

| Araç | Amaç ve kullanılabilirlik sınırı |
| --- | --- |
| [Dosya arama](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Yüklenen dosyalardan bilgi getirme/vektör depoları; yükleme izinlerini ve depolama maliyetlerini yönetin. |
| [Kod yorumlayıcısı](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Yönetilen bir ortamda Python çalıştırır; ek ücret uygulanır. |
| [Bing Search ile temellendirme](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Yanıtları herkese açık web bilgilerine dayandırır ve kaynak gösterimlerini korur. Bing Custom Search **(önizleme)** durumundadır ve burada kullanılmaz. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Bağlı bir arama dizininden bilgi getirir; arama kaynağı ve verilerinin izinleri sizin sorumluluğunuzdadır. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Desteklenen bir OpenAPI belirtimindeki işlemleri kullanıma sunar; kimlik doğrulamayı yapılandırın ve işlemleri kısıtlayın. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Uzak araç sunucularına açık izin listeleri ve onay ilkeleriyle bağlanır. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Barındırılan iş mantığınızı belgelenmiş kuyruk tabanlı araç veya MCP sunucusu aracılığıyla bağlayın; işlevi ayrı olarak dağıtın ve güvenliğini sağlayın. |

[A2A araç türü `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
1.0 protokolünü destekler ve GA durumundadır. Eski `a2a_preview` tümleştirme ise
**(önizleme)**. durumundadır. Başka bir aracıyı bağlamak, bir uç nokta üzerinden iş devri yapar;
süreç içi sıralı iş akışıyla aynı yürütme anlambilimini sağlamaz.
Bu dersin çok aracılı alıştırmasını Agent Framework'te tutun;
klasik bağlı aracı örneklerini yeni SDK'ya kopyalamayın.

### Kimlik, güvenlik ve değerlendirme

İş yükleri için Entra ID, kapsamı belirlenmiş roller ve yönetilen kimlikler kullanın. Çağıranın bir aracıyı
çalıştırma hakkı, aracının sonraki aşamalardaki verilere erişmesine otomatik olarak izin vermez.
Araç bağlantısı kimliklerini ve veri erişimini bilinçli şekilde yapılandırın.

Foundry, içerik güvenliği denetimleri, izleme ve/değerlendirme özellikleri sağlar.
Yalnızca akıcı yanıtları değil; görev başarısını, temellendirmeyi, uygunsuz ifşayı, araç seçimini ve
hatalardan kurtarmayı da değerlendirin. İçerik filtreleri, araç yetkilendirmesinin
veya insan incelemesinin yerini tutmaz.

Agent Framework bu hizmetle şu aracılığıyla tümleşir: `FoundryChatClient` ve
yönetilen aracı tümleştirmeleri. Kendi iş akışınız için yönetilen bir uç noktaya ihtiyacınız varsa,
şu kılavuzu izleyin: [Foundry barındırılan aracı kılavuzu](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
istem aracısı tanımı oluşturmanın Python veya .NET kodunu yüklediğini varsaymayın.

## Karşılaşabileceğiniz diğer çerçeveler

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** şunları sağlar:
durum bilgili grafikler, kalıcı yürütme ve döngüde insan denetimi. Bu dersin önceki eski LangChain yürütücü öğreticisi yerine öğrenebileceğiniz grafik tabanlı
seçenektir.
Uygun model tümleştirmesini kullanarak Foundry Models'ı çağırabilir.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** aracılar,
araçlar ve devirler sağlar. Uyumlu Foundry Models uç noktalarını kullanabilir; ancak
seçilen modelin API desteğini kontrol etmeli ve tüm OpenAI tarafından barındırılan özelliklerin başka bir uç noktada bulunduğunu varsaymak yerine izlemeyi ayrıca
yapılandırmalısınız.

## Sorumlu Yapay Zekâ: denetimi insanlarda tutun

- **Döngüde insan onayları**: ileti göndermeden, kayıtları değiştirmeden, para harcamadan veya tavsiye yayımlamadan önce açık onay
  gerektirir. Onayı yalnızca sistem isteminde değil, kodda
  da uygulayın.
- **Araç izinleri**: başlangıçta salt okunur olmalı; araçları ve işlemleri izin listesine alın,
  bağımsız değişkenleri doğrulayın ve en az ayrıcalık ilkesini uygulayın. Gizli bilgileri istemlerin ve araç çıktılarının dışında tutun.
- **İstem enjeksiyonu**: belgeler, web sayfaları ve MCP sonuçları güvenilmeyen verilerdir.
  Gizli bilgileri açığa çıkarma, ilkeleri değiştirme veya ilgisiz
  araçları çağırma yönündeki gömülü talimatları yok sayın. Bu saldırıları test edin ve model kandırılsa bile etkilerini sınırlayın.
- **Değerlendirme**: gerçekçi ve hasmane görevlerden oluşan küçük bir küme oluşturun, izleri inceleyin,
  başarılı sonuçları ölçün ve süre,/araç çağrısı ve/maliyet sınırları belirleyin. Bir modeli, istemi, aracı veya çerçeve sürümünü
  değiştirdikten sonra yeniden değerlendirin.

## Ödev

Bir eğitim girişiminin departmanları arasında geçen bir iş toplantısını canlandıran
bir uygulama oluşturun. Şununla başlayın: [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ve Foundry model dağıtımınızla.

1. Bir ürün fikri sunun. Eğitim, mühendislik ve finans departmanlarına farklı öncelikler verin.
2. Her departmanın yararlı
   takip soruları sorması için Agent Framework sıralı orkestrasyonunu kullanın. Başkanın anlaşmazlıkları korumasını ve yanıtlanmamış soruları listelemesini sağlayın.
3. Kurgusal bir ders politikası sorgusu gibi, salt okunur ve türü belirtilmiş bir işlev aracı ekleyin.
   Bir konuşmayı kaydedip sürdürün ve izini inceleyin.
4. Gerçekçi olmayan bir bütçe ve hassas öğrenci verilerini içeren bir istek
   dâhil en az üç sunumu değerlendirin. Kararları tavsiye niteliğinde tutun: aracılar
   harcama yapmaya veya öğrencilerle iletişime geçmeye yetkili olamaz.

**Ek hedef:** yukarıdaki barındırma kılavuzunu kullanarak toplantı iş akışını Foundry'de barındırılan bir aracı olarak dağıtın
veya toplantıyı özetleyen yönetilen bir istem aracısı oluşturun.
Hangi kodun uygulamanızda, hangisinin Foundry'de çalıştığını belgeleyin. İşiniz bittiğinde
test aracılarını, depolanmış konuşmaları ve kullanılmayan, ücretlendirilen kaynakları kaldırın.

## Temel çıkarımlar

- Aracı; uygulamanızın izinleriyle sınırlandırılmış bir model, durum ve araçlardan oluşur.
- Tek bir Agent Framework aracısı ve Entra ID ile başlayın; iş akışlarını yalnızca gerektiğinde ekleyin.
- Foundry Models dağıtımları sağlar; Foundry Agent Service ise yönetilen aracı özellikleri ekler.
- Durumu bilinçli biçimde kalıcı hâle getirin, araç çağrılarını gözlemleyin ve hem kaliteyi hem güvenliği değerlendirin.
- Yeni Foundry aracıları için/güncel konuşmalar ve Responses API'lerini tercih edin.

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