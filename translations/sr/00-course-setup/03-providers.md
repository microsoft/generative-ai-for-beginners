# Избор и конфигурисање LLM провајдера 🔑

Задаци се **могу** подесити и тако да раде са једном или више имплементација великих језичких модела (LLM) преко подржаног провајдера услуге као што су OpenAI, Azure или Hugging Face. Они обезбеђују _хостовану крајњу тачку_ (API) којој можемо програмски да приступимо уз одговарајуће акредитиве (API кључ или токен). У овом курсу разматрамо следеће провајдере:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) са различитим моделима, укључујући основну GPT серију.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) за OpenAI моделе, са фокусом на спремност за предузећа
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) за моделе компанија OpenAI, Meta, Mistral, Cohere, Microsoft и других, са аутентификацијом помоћу Microsoft Entra ID-а или API кључа ресурса, у зависности од подршке крајње тачке
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) за моделе отвореног кода и сервер за инференцију
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) или [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ако бисте радије покретали моделе потпуно ван мреже на свом уређају, без потребе за претплатом на услугу у облаку

**За ове вежбе мораћете да користите сопствене налоге**. Задаци су изборни, па можете да изаберете да подесите једног, све — или ниједног — провајдера, у зависности од својих интересовања. Неколико упутстава за регистрацију:

| Регистрација | Цена | API кључ | Окружење за испробавање | Коментари |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Цене](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [На нивоу пројекта](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Без кода, веб](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Доступно је више модела |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Цене](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Брзи почетак за SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Брзи почетак за Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Потребно је унапред поднети захтев за приступ](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Цене](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Подешавање пројекта](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry окружење за испробавање](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Потребна је Azure претплата; проверите накнаде за моделе и алате, испуњеност услова за пробни период и квоте |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Цене](https://huggingface.co/pricing) | [Токени за приступ](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat има ограничен број модела](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Бесплатно (ради на вашем уређају) | Није потребан | [Локални CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Потпуно ван мреже, крајња тачка компатибилна са OpenAI-јем |
| | | | | |

Пратите упутства у наставку да бисте _конфигурисали_ ово спремиште за коришћење са различитим провајдерима. Задаци за које је потребан одређени провајдер садржаће једну од ових ознака у називу датотеке:

- `aoai` - потребна је Azure OpenAI крајња тачка и кључ
- `oai` - потребна је OpenAI крајња тачка и кључ
- `hf` - потребан је Hugging Face токен
- `githubmodels` - застарели префикс назива датотеке; за ове мигриране примере потребна је крајња тачка и кључ за Microsoft Foundry Models

Можете да конфигуришете једног, ниједног или све провајдере. Повезани задаци ће једноставно пријавити грешку ако недостају акредитиви.

## Креирање датотеке `.env`

Претпостављамо да сте већ прочитали горња упутства, регистровали се код одговарајућег провајдера и добили потребне акредитиве за потврду идентитета (API_KEY или токен). За Azure OpenAI претпостављамо и да имате важећу имплементацију услуге Azure OpenAI (крајњу тачку) са најмање једним GPT моделом имплементираним за довршавање ћаскања.

Следећи корак је конфигурисање **променљивих локалног окружења** на следећи начин:

1. Потражите у основној фасцикли датотеку `.env.copy` која би требало да садржи нешто попут овога:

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

2. Копирајте ту датотеку у `.env` помоћу доње команде. Ова датотека је _изузета из праћења у Git-у_, чиме се тајне чувају на сигурном.

   ```bash
   cp .env.copy .env
   ```

3. Унесите вредности (замените чуваре места на десној страни од `=`) као што је описано у следећем одељку.

4. (Опционо) Ако користите GitHub Codespaces, можете да сачувате променљиве окружења као _Codespaces тајне_ повезане са овим спремиштем. У том случају нећете морати да подешавате локалну .env датотеку. **Међутим, имајте на уму да ова опција функционише само ако користите GitHub Codespaces.** И даље ћете морати да подесите .env датотеку ако уместо тога користите Docker Desktop.

## Попуњавање датотеке `.env`

Хајде да укратко погледамо називе променљивих како бисмо разумели шта представљају:

| Променљива  | Опис  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ово је кориснички токен за приступ који сте подесили у свом профилу |
| OPENAI_API_KEY | Ово је кључ за овлашћивање коришћења услуге за крајње тачке OpenAI-ја које нису Azure |
| AZURE_OPENAI_API_KEY | Ово је кључ за овлашћивање коришћења те услуге |
| AZURE_OPENAI_ENDPOINT | Ово је имплементирана крајња тачка за Azure OpenAI ресурс |
| AZURE_OPENAI_DEPLOYMENT | Ово је крајња тачка имплементације модела за _генерисање текста_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ово је крајња тачка имплементације модела за _угнежђивање текста_ |
| AZURE_INFERENCE_ENDPOINT | Ово је основна крајња тачка вашег Microsoft Foundry ресурса (нпр. `https://<resource-name>.services.ai.azure.com`), која се користи за Microsoft Foundry Models. Примери јој додају `/openai/v1/` |
| AZURE_INFERENCE_CREDENTIAL | Ово је API кључ за ваш Microsoft Foundry пројекат |
| | |

Напомена: Последње две Azure OpenAI променљиве представљају подразумевани модел за довршавање ћаскања (генерисање текста) и векторску претрагу (угнежђивање), тим редоследом. Упутства за њихово подешавање биће наведена у одговарајућим задацима.

## Конфигурисање Azure OpenAI-ја: са портала

> **Напомена:** Azure OpenAI Service је сада део услуге [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ресурси и имплементације су и даље приказани на Azure порталу, али се свакодневно управљање моделима (имплементације, окружење за испробавање, надгледање) сада обавља на порталу Foundry, уместо у старом самосталном „Azure OpenAI Studio“ окружењу.

Вредности крајње тачке и кључа за Azure OpenAI налазе се на [Azure порталу](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), па хајде да почнемо одатле.

1. Идите на [Azure портал](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Кликните на опцију **Keys and Endpoint** у бочној траци (мени са леве стране).
1. Кликните на **Show Keys** — требало би да видите следеће: KEY 1, KEY 2 и Endpoint.
1. За AZURE_OPENAI_API_KEY користите вредност KEY 1
1. За AZURE_OPENAI_ENDPOINT користите вредност Endpoint

Затим су нам потребне крајње тачке за одређене моделе које смо имплементирали.

1. Кликните на опцију **Model deployments** у бочној траци (мени са леве стране) за Azure OpenAI ресурс.
1. На одредишној страници кликните на **Go to Microsoft Foundry portal** (или **Manage Deployments**, у зависности од типа вашег ресурса)

То ће вас одвести на портал Microsoft Foundry, где ћемо пронаћи остале вредности, као што је описано у наставку.

## Конфигурисање Azure OpenAI-ја: са портала Microsoft Foundry

1. Идите на [портал Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **из свог ресурса**, као што је претходно описано.
1. Кликните на картицу **Deployments** (бочна трака са леве стране) да бисте видели тренутно имплементиране моделе.
1. Ако жељени модел није имплементиран, употребите опцију **Deploy model** да бисте га имплементирали из [каталога модела](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Биће вам потребан модел за _генерисање текста_ — препоручујемо: **gpt-5-mini**
1. Биће вам потребан модел за _угнежђивање текста_ — препоручујемо **text-embedding-3-small**

Сада ажурирајте променљиве окружења тако да одражавају коришћени _назив имплементације_. То је обично исто што и назив модела, осим ако га нисте изричито променили. На пример, могли бисте да имате:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Не заборавите да сачувате .env датотеку када завршите**. Сада можете да затворите датотеку и вратите се на упутства за покретање бележнице.

## Конфигурисање OpenAI-ја: из профила

Ваш OpenAI API кључ можете пронаћи на свом [OpenAI налогу](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ако га немате, можете да отворите налог и направите API кључ. Када добијете кључ, можете да га употребите за попуњавање променљиве `OPENAI_API_KEY` у датотеци `.env`.

## Конфигурисање Hugging Face-а: из профила

Hugging Face токен можете пронаћи у свом профилу, у одељку [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Немојте га јавно објављивати нити делити. Уместо тога, направите нови токен за коришћење у овом пројекту и копирајте га у датотеку `.env`, у променљиву `HUGGING_FACE_API_KEY`. _Напомена:_ Технички, ово није API кључ, али се користи за потврду идентитета, па задржавамо ту конвенцију именовања ради доследности.

## Конфигурисање Microsoft Foundry Models-а: са портала

> **Напомена:** Microsoft Foundry Models нуди каталог модела више провајдера. Коришћење није нужно бесплатно: проверите обрачун претплате, цене модела и квоте. Постојећи примери за курс користе стандардни OpenAI SDK преко крајње тачке ресурса `/openai/v1/`.

1. Идите на [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) и направите (или отворите) Foundry пројекат.
1. Прегледајте [каталог модела](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) и имплементирајте модел, на пример `gpt-5-mini`.
1. На страници пројекта **Overview** копирајте **endpoint** и **API key**.
1. Употребите вредност кључа за `AZURE_INFERENCE_CREDENTIAL`, а основну URL адресу ресурса за `AZURE_INFERENCE_ENDPOINT` у својој датотеци `.env` — само `https://<resource-name>.services.ai.azure.com`, без суфикса `/models` или `/api/projects/...`. Примери јој додају `/openai/v1/` и користе SDK `openai`, па иста крајња тачка функционише за OpenAI моделе (нпр. `gpt-5-mini`) и друге моделе из каталога (нпр. `Llama-3.3-70B-Instruct`).

### Лекција 17: подешавање агента без кључа

[Лекција 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) користи **крајњу тачку пројекта
**, а не горњу основну URL адресу ресурса. Потребан је Python 3.11+ (или .NET 8
SDK), имплементација модела и Entra идентитет са улогом **Foundry User**
(раније **Azure AI User**) у
одговарајућем опсегу. За креирање ресурса/имплементације потребне су додатне дозволе.
Пратите [брзи почетак за Foundry ресурс](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Покрените `az login`, изаберите своју претплату, а затим копирајте
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) за Лекцију 17 у `.env` у директоријуму те лекције:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Инсталирајте захтеване пакете наведене за лекцију, уместо да додајете Agent Framework
у окружење за цео курс. Примери користе `AzureCliCredential` у Python-у и
`DefaultAzureCredential` у .NET-у. За имплементиране апликације изричито конфигуришите
управљани идентитет. API кључ за модел нити GitHub акредитиви нису потребни.

## Провајдери ван мреже / локални провајдери

Ако уопште не желите да користите претплату на услугу у облаку, компатибилне отворене моделе можете да покрећете директно на свом уређају:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — Microsoft-ово окружење за извршавање на уређају. Аутоматски бира најбољег провајдера за извршавање (NPU, GPU или CPU) и излаже крајњу тачку компатибилну са OpenAI-јем, па већину примера кода из овог курса можете поново да користите уз минималне измене. Погледајте [документацију за Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) да бисте започели или инсталирајте помоћу `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — популарна алтернатива за локално покретање отворених модела као што су Llama, Phi, Mistral и Gemma.

Погледајте [Лекцију 19: Израда помоћу SLM-ова](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) за практичне примере који користе обе опције.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->