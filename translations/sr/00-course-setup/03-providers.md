# Избор и конфигурисање LLM провајдера 🔑

Задаци **могу** такође да се подесе за рад са једним или више великих језичких модела (LLM) преко подржаног добављача услуга као што су OpenAI, Azure или Hugging Face. Они обезбеђују _хостовану крајњу тачку_ (API) којој програмски можемо да приступимо уз одговарајуће акредитиве (API кључ или токен). У овом курсу разматрамо следеће провајдере:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) са разноврсним моделима, укључујући основну GPT серију.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) за OpenAI моделе, са фокусом на спремност за предузећа
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) за моделе компанија OpenAI, Meta, Mistral, Cohere, Microsoft и других, уз Microsoft Entra ID или аутентификацију помоћу кључа API-ја ресурса, у зависности од подршке крајње тачке
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) за моделе отвореног кода и сервер за закључивање
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) или [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ако бисте радије покретали моделе потпуно ван мреже на сопственом уређају, без потребе за претплатом на услугу у облаку

**За ове вежбе мораћете да користите сопствене налоге**. Задаци нису обавезни, па можете да изаберете да подесите једног, све или ниједног провајдера, у зависности од својих интересовања. Неколико смерница за регистрацију:

| Регистрација | Цена | API кључ | Окружење за експериментисање | Напомене |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Цене](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Засновано на пројекту](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Без кода, веб](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Доступно је више модела |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Цене](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Брзи почетак за SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Брзи почетак за Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Приступ треба затражити унапред](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Цене](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Подешавање пројекта](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry окружење за експериментисање](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Потребна је Azure претплата; проверите трошкове/коришћења алата, испуњавање услова за пробни период и квоте |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Цене](https://huggingface.co/pricing) | [Токени за приступ](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat има ограничен избор модела](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Бесплатно (покреће се на вашем уређају) | Није потребно | [Локални CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Потпуно ван мреже, крајња тачка компатибилна са OpenAI-јем |
| | | | | |

Пратите упутства у наставку да бисте _конфигурисали_ ово спремиште за коришћење са различитим провајдерима. Задаци за које је потребан одређени провајдер имаће једну од ових ознака у имену датотеке:

- `aoai` - захтева Azure OpenAI крајњу тачку и кључ
- `oai` - захтева OpenAI крајњу тачку и кључ
- `hf` - захтева Hugging Face токен
- `githubmodels` - застарели префикс имена датотеке; ови мигрирани примери захтевају крајњу тачку и кључ за Microsoft Foundry Models

Можете да конфигуришете једног, ниједног или све провајдере. Повезани задаци ће једноставно пријавити грешку ако недостају акредитиви.

## Креирање `.env` датотеке

Претпостављамо да сте већ прочитали горенаведене смернице, регистровали се код одговарајућег провајдера и прибавили потребне акредитиве за аутентификацију (API_KEY или токен). За Azure OpenAI претпостављамо и да имате важећу инстанцу Azure OpenAI Service-а (крајњу тачку) са најмање једним GPT моделом распоређеним за довршавање ћаскања.

Следећи корак је конфигурисање **локалних променљивих окружења** на следећи начин:

1. У основној фасцикли потражите `.env.copy` датотеку која би требало да има садржај попут овог:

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

2. Копирајте ту датотеку у `.env` помоћу наредбе у наставку. Ова датотека је _искључена из праћења помоћу gitignore-а_, како би тајне остале безбедне.

   ```bash
   cp .env.copy .env
   ```

3. Попуните вредности (замените резервна места на десној страни датотеке `=`) као што је описано у следећем одељку.

4. (Опција) Ако користите GitHub Codespaces, можете да сачувате променљиве окружења као _Codespaces тајне_ повезане са овим спремиштем. У том случају нећете морати да подешавате локалну .env датотеку. **Међутим, имајте на уму да ова опција функционише само ако користите GitHub Codespaces.** И даље ћете морати да подесите .env датотеку ако уместо тога користите Docker Desktop.

## Попуњавање `.env` датотеке

Хајде да укратко погледамо називе променљивих да бисмо разумели шта представљају:

| Променљива  | Опис  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ово је кориснички приступни токен који сте подесили у свом профилу |
| OPENAI_API_KEY | Ово је ауторизациони кључ за коришћење услуге за OpenAI крајње тачке које нису Azure |
| AZURE_OPENAI_API_KEY | Ово је ауторизациони кључ за коришћење те услуге |
| AZURE_OPENAI_ENDPOINT | Ово је распоређена крајња тачка Azure OpenAI ресурса |
| AZURE_OPENAI_DEPLOYMENT | Ово је крајња тачка распоређивања _модела за генерисање текста_ модела |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ово је крајња тачка распоређивања _модела за уграђивање текста_ модела |
| AZURE_INFERENCE_ENDPOINT | Ово је основна крајња тачка вашег Microsoft Foundry ресурса (нпр. `https://<resource-name>.services.ai.azure.com`), која се користи за Microsoft Foundry Models. Примери јој додају `/openai/v1/` на крај |
| AZURE_INFERENCE_CREDENTIAL | Ово је API кључ за ваш Microsoft Foundry пројекат |
| | |

Напомена: Последње две Azure OpenAI променљиве означавају подразумевани модел за довршавање ћаскања (генерисање текста) и претрагу вектора (уграђивања) редом. Упутства за њихово подешавање биће наведена у одговарајућим задацима.

## Конфигурисање Azure OpenAI-ја: преко портала

> **Напомена:** Azure OpenAI Service је сада део услуге [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ресурси и распоређивања су и даље приказани на Azure порталу, али се свакодневно управљање моделима (распоређивање, окружење за експериментисање, надгледање) сада обавља на порталу Foundry уместо у старом самосталном окружењу „Azure OpenAI Studio“.

Вредности крајње тачке и кључа за Azure OpenAI пронаћи ћете на [Azure порталу](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) па почнимо одатле.

1. Идите на [Azure портал](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Кликните на **Кључеви и крајња тачка** опцију на бочној траци (са леве стране).
1. Кликните на **Прикажи кључеве** — требало би да видите следеће: KEY 1, KEY 2 и Endpoint.
1. Користите вредност KEY 1 за AZURE_OPENAI_API_KEY
1. Користите вредност Endpoint за AZURE_OPENAI_ENDPOINT

Затим су нам потребне крајње тачке за конкретне моделе које смо распоредили.

1. Кликните на **Распоређивања модела** опцију на бочној траци (менија са леве стране) за Azure OpenAI ресурс.
1. На одредишној страници кликните на **Иди на портал Microsoft Foundry** (или **Управљај распоређивањима**, у зависности од типа ресурса)

Тако ћете отићи на портал Microsoft Foundry, где ћемо пронаћи остале вредности описане у наставку.

## Конфигурисање Azure OpenAI-ја: преко портала Microsoft Foundry

1. Идите на [портал Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **из свог ресурса** као што је описано изнад.
1. Кликните на картицу **Распоређивања** на бочној траци (са леве стране) да бисте видели тренутно распоређене моделе.
1. Ако жељени модел није распоређен, користите опцију **Распореди модел** да бисте га распоредили из [каталога модела](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Биће вам потребан модел за _генерисање текста_ — препоручујемо: **gpt-5-mini**
1. Биће вам потребан модел за _уграђивање текста_ — препоручујемо **text-embedding-3-small**

Сада ажурирајте променљиве окружења тако да одговарају коришћеном _називу распоређивања_ . То ће обично бити исти назив као назив модела, осим ако га нисте изричито променили. На пример, могли бисте да имате:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Не заборавите да сачувате .env датотеку када завршите**. Сада можете да затворите датотеку и вратите се на упутства за покретање бележнице.

## Конфигурисање OpenAI-ја: преко профила

Свој OpenAI API кључ можете да пронађете на свом [OpenAI налогу](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ако га немате, можете да отворите налог и направите API кључ. Када добијете кључ, можете да га унесете у променљиву `OPENAI_API_KEY` у `.env` датотеци.

## Конфигурисање Hugging Face-а: преко профила

Свој Hugging Face токен можете да пронађете у профилу, у одељку [Токени за приступ](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Немојте их јавно објављивати нити делити. Уместо тога, направите нови токен за овај пројекат и копирајте га у `.env` датотеку, у променљиву `HUGGING_FACE_API_KEY` . _Напомена:_ Технички гледано, ово није API кључ, али се користи за аутентификацију, па ради доследности задржавамо тај назив.

## Конфигурисање Microsoft Foundry Models-а: преко портала

> **Напомена:** Microsoft Foundry Models нуди каталог модела више провајдера. Коришћење није нужно бесплатно: проверите обрачун претплате, цене модела и квоте. Постојећи примери из курса користе стандардни OpenAI SDK преко крајње тачке ресурса `/openai/v1/` .

1. Идите на [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) и направите (или отворите) Foundry пројекат.
1. Прегледајте [каталог модела](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) и распоредите модел, на пример `gpt-5-mini`.
1. На страници **Преглед** пројекта копирајте **крајњу тачку** и **API кључ**.
1. Користите вредност кључа за `AZURE_INFERENCE_CREDENTIAL` а основни URL ресурса за `AZURE_INFERENCE_ENDPOINT` у својој `.env` датотеци — само `https://<resource-name>.services.ai.azure.com`, без наставка `/models` или `/api/projects/...` . Примери јој додају `/openai/v1/` и користе `openai` SDK, па иста крајња тачка функционише за OpenAI моделе (нпр. `gpt-5-mini`) и друге моделе из каталога (нпр. `Llama-3.3-70B-Instruct`).

### Лекција 17: подешавање агента без кључа

[Лекција 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) користи **пројектну
крајњу тачку**, уместо горенаведене основне URL адресе ресурса. Потребан је Python 3.12+ (или .NET 8
SDK), распоређени модел и Entra идентитет са улогом **Foundry User** на одговарајућем опсегу
(раније названа **Azure AI User**) на
одговарајућем опсегу. Креирање распоређивања ресурса/захтева додатне дозволе.
Пратите упутства у [брзом почетку за Foundry ресурс](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Покрените `az login`, изаберите своју претплату, а затим копирајте крајњу тачку из лекције 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) у `.env` у фасцикли те лекције:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Инсталирајте закачене зависности лекције уместо да додајете Agent Framework у
окружење за цео курс. Примери користе `AzureCliCredential` у Python-у и
`DefaultAzureCredential` у .NET-у. За распоређене апликације изричито конфигуришите управљани
идентитет. Није потребан API кључ модела нити GitHub акредитив.

## Ван мреже / Локални провајдери

Ако бисте радије уопште избегли претплату на услугу у облаку, компатибилне отворене моделе можете да покрећете директно на сопственом уређају:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — Microsoft-ово локално окружење за извршавање. Оно аутоматски бира најбољи добављач извршавања (NPU, GPU или CPU) и обезбеђује крајњу тачку компатибилну са OpenAI-јем, па већину примера кода из овог курса можете поново да користите уз минималне измене. Погледајте [документацију за Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) за почетак, или инсталирајте помоћу `winget install Microsoft.FoundryLocal` (Windows-а) / `brew install microsoft/foundrylocal/foundrylocal` (macOS-а).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — популарна алтернатива за локално покретање отворених модела као што су Llama, Phi, Mistral и Gemma.

Погледајте [Лекцију 19: Израда решења помоћу SLM-ова](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) за практичне примере коришћења обе опције.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->