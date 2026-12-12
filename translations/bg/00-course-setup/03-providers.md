# Избор и конфигуриране на доставчик на LLM 🔑

Задачите **могат** също да бъдат настроени за работа с едно или повече големи езикови модели (LLM) внедрявания чрез поддържан доставчик на услуги като OpenAI, Azure или Hugging Face. Те предоставят _хоствана крайна точка_ (API) до която можем да осъществяваме програматичен достъп с правилните идентификационни данни (API ключ или токен). В този курс разглеждаме следните доставчици:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) с разнообразни модели, включително основната серия GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) за модели на OpenAI с фокус върху готовността за корпоративна употреба
 - [Модели на Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) за модели от OpenAI, Meta, Mistral, Cohere, Microsoft и други, с удостоверяване чрез Microsoft Entra ID или API ключ за ресурс, когато крайната точка го поддържа
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) за модели с отворен код и сървър за инференция
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) или [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ако предпочитате да изпълнявате моделите изцяло офлайн на собственото си устройство, без да е необходим абонамент за облачна услуга

**За тези упражнения ще трябва да използвате собствени акаунти**. Задачите са незадължителни, така че можете да изберете да настроите един, всички или нито един от доставчиците според интересите си. Ето някои насоки за регистрация:

| Регистрация | Цена | API ключ | Площадка за тестване | Коментари |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Цени](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [На ниво проект](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Без код, уеб](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Налични са множество модели |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Цени](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Кратко ръководство за SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Кратко ръководство за Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Трябва предварително да подадете заявка за достъп](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Цени](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Настройка на проект](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Изисква се абонамент за Azure; проверете таксите за модела/за инструмента, условията за пробен достъп и квотите |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Цени](https://huggingface.co/pricing) | [Токени за достъп](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat предлага ограничен брой модели](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Безплатно (изпълнява се на вашето устройство) | Не се изисква | [Локален CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Изцяло офлайн, крайна точка, съвместима с OpenAI |
| | | | | |

Следвайте инструкциите по-долу, за да _конфигурирате_ това хранилище за използване с различни доставчици. Задачите, за които е необходим конкретен доставчик, ще съдържат един от следните маркери в името на файла:

- `aoai` - изисква крайна точка и ключ за Azure OpenAI
- `oai` - изисква крайна точка и ключ за OpenAI
- `hf` - изисква токен за Hugging Face
- `githubmodels` - остарял префикс на името на файла; тези мигрирани примери изискват крайна точка и ключ за Microsoft Foundry Models

Можете да конфигурирате един, нито един или всички доставчици. Свързаните задачи просто ще върнат грешка, ако липсват идентификационни данни.

## Създаване на `.env` файл

Предполагаме, че вече сте прочели насоките по-горе, регистрирали сте се при съответния доставчик и сте получили необходимите идентификационни данни за удостоверяване (API_KEY или токен). В случая с Azure OpenAI предполагаме също, че имате валидно внедряване на Azure OpenAI Service (крайна точка) с внедрен поне един GPT модел за генериране на чат.

Следващата стъпка е да конфигурирате **локалните си променливи на средата** по следния начин:

1. Потърсете в основната папка `.env.copy` файл, който трябва да съдържа нещо подобно:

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

2. Копирайте този файл в `.env` с помощта на командата по-долу. Този файл е _включен в .gitignore_, за да се пазят тайните данни.

   ```bash
   cp .env.copy .env
   ```

3. Попълнете стойностите (като замените заместителите от дясната страна на `=`) както е описано в следващия раздел.

4. (Вариант) Ако използвате GitHub Codespaces, можете да запазите променливите на средата като _тайни данни в Codespaces_ свързани с това хранилище. В такъв случай няма да е необходимо да настройвате локален файл .env. **Имайте предвид обаче, че този вариант работи само ако използвате GitHub Codespaces.** Ако вместо това използвате Docker Desktop, пак ще трябва да настроите файла .env.

## Попълване на `.env` файл

Нека набързо разгледаме имената на променливите, за да разберем какво означават:

| Променлива  | Описание  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Това е токенът за достъп на потребителя, който сте настроили в профила си |
| OPENAI_API_KEY | Това е ключът за удостоверяване при използване на услугата за крайни точки, различни от Azure OpenAI |
| AZURE_OPENAI_API_KEY | Това е ключът за удостоверяване при използване на тази услуга |
| AZURE_OPENAI_ENDPOINT | Това е внедрената крайна точка за ресурс Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Това е _генерирането на текст_ крайна точка за внедряване на модел |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Това е _вгражданията на текст_ крайна точка за внедряване на модел |
| AZURE_INFERENCE_ENDPOINT | Това е базовата крайна точка на вашия ресурс Microsoft Foundry (напр. `https://<resource-name>.services.ai.azure.com`), използвана за Microsoft Foundry Models. Примерите добавят към нея `/openai/v1/` към нея |
| AZURE_INFERENCE_CREDENTIAL | Това е API ключът за вашия проект Microsoft Foundry |
| | |

Забележка: Последните две променливи за Azure OpenAI задават модел по подразбиране съответно за генериране на чат (генериране на текст) и векторно търсене (вграждания) . Инструкциите за настройването им ще бъдат описани в съответните задачи.

## Конфигуриране на Azure OpenAI: от портала

> **Забележка:** Azure OpenAI Service вече е част от [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ресурсите и внедряванията все още се показват в Azure Portal, но ежедневното управление на моделите (внедряванията, площадката за тестване и мониторинга) вече се извършва в портала Foundry, а не в стария самостоятелен „Azure OpenAI Studio“.

Стойностите за крайната точка и ключа на Azure OpenAI ще намерите в [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) затова нека започнем оттам.

1. Отидете в [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Щракнете върху **Keys and Endpoint** в страничното меню (отляво).
1. Щракнете върху **Show Keys** — трябва да видите следното: KEY 1, KEY 2 и Endpoint.
1. Използвайте стойността KEY 1 за AZURE_OPENAI_API_KEY
1. Използвайте стойността Endpoint за AZURE_OPENAI_ENDPOINT

След това ни трябват крайните точки за конкретните модели, които сме внедрили.

1. Щракнете върху **Model deployments** в страничното меню (отляво) за ресурса Azure OpenAI.
1. На целевата страница щракнете върху **Go to Microsoft Foundry portal** (или **Manage Deployments**, в зависимост от типа на ресурса)

Така ще отворите портала Microsoft Foundry, където ще намерим останалите стойности, както е описано по-долу.

## Конфигуриране на Azure OpenAI: от портала Microsoft Foundry

1. Отидете в [портала Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **от вашия ресурс** както е описано по-горе.
1. Щракнете върху раздела **Deployments** в (страничното меню отляво) за да видите внедрените в момента модели.
1. Ако желаният модел не е внедрен, използвайте **Deploy model** за да го внедрите от [каталога с модели](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Ще ви е необходим модел за _генериране на текст_ — препоръчваме: **gpt-5-mini**
1. Ще ви е необходим модел за _вграждане на текст_ — препоръчваме **text-embedding-3-small**

Сега актуализирайте променливите на средата, така че да отразяват използваното _име на внедряване_ . Обикновено то съвпада с името на модела, освен ако не сте го променили изрично. Например може да имате:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Не забравяйте да запазите файла .env, когато приключите**. Сега можете да затворите файла и да се върнете към инструкциите за изпълнение на бележника.

## Конфигуриране на OpenAI: от профила

Вашият API ключ за OpenAI ще намерите във вашия [акаунт в OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ако нямате такъв, можете да си създадете акаунт и API ключ. След като получите ключа, можете да го използвате, за да попълните променливата `OPENAI_API_KEY` във файла `.env` .

## Конфигуриране на Hugging Face: от профила

Токенът ви за Hugging Face ще намерите в профила си в раздела [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Не публикувайте и не споделяйте тези данни. Вместо това създайте нов токен за този проект и го копирайте във файла `.env` под променливата `HUGGING_FACE_API_KEY` . _Забележка:_ Технически погледнато, това не е API ключ, а се използва за удостоверяване; запазваме това име за последователност.

## Конфигуриране на Microsoft Foundry Models: от портала

> **Забележка:** Microsoft Foundry Models предлага каталог с модели от множество доставчици. Използването не е непременно безплатно: проверете таксуването по абонамент, цените на моделите и квотите. Съществуващите примери в курса използват стандартния OpenAI SDK чрез `/openai/v1/` крайната точка на ресурс.

1. Отидете в [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) и създайте (или отворете) проект Foundry.
1. Разгледайте [каталога с модели](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) и внедрете модел, например `gpt-5-mini`.
1. На страницата **Overview** на проекта копирайте **крайната точка** и **API ключа**.
1. Използвайте стойността на ключа за `AZURE_INFERENCE_CREDENTIAL` а базовия URL адрес на ресурса — за `AZURE_INFERENCE_ENDPOINT` във вашия `.env` файл — просто `https://<resource-name>.services.ai.azure.com`, без никакъв суфикс `/models` или `/api/projects/...` . Примерите добавят към нея `/openai/v1/` и използват `openai` SDK, така че същата крайна точка работи за моделите OpenAI (напр. `gpt-5-mini`) и за другите модели в каталога (напр. `Llama-3.3-70B-Instruct`).

### Урок 17: настройка на агент без ключ

[Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) използва **крайна точка на проекта
а не базовия URL адрес на ресурса по-горе. Необходима е Python 3.12+**, или .NET 8 (SDK
, внедряване на модел и идентичност Entra с ролята)Foundry User **—** роля
(преди наричана **Azure AI User**) — в
подходящия обхват. Създаването на ресурси/и внедрявания изисква допълнителни разрешения.
Следвайте [краткото ръководство за ресурс Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Изпълнете `az login`, изберете абонамента си, след което копирайте стойността за урок 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) в `.env` в директорията на този урок:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Инсталирайте фиксираните зависимости на урока, вместо да добавяте Agent Framework към общата среда на курса. Примерите използват
в Python и `AzureCliCredential` в .NET. За внедрените приложения конфигурирайте изрично управлявана
`DefaultAzureCredential` идентичност
. Не са необходими API ключ за модел или идентификационни данни за GitHub.

## Офлайн / локални доставчици

Ако предпочитате изобщо да не използвате абонамент за облачна услуга, можете да изпълнявате съвместими модели с отворен код директно на собственото си устройство:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — среда за изпълнение на устройството от Microsoft. Тя автоматично избира най-подходящия изчислителен ускорител (NPU, GPU или CPU) и предоставя крайна точка, съвместима с OpenAI, така че можете да използвате повторно по-голямата част от примерния код в курса с минимални промени. Вижте [документацията за Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) за да започнете, или инсталирайте с `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — популярна алтернатива за локално изпълнение на модели с отворен код като Llama, Phi, Mistral и Gemma.

Вижте [Урок 19: Разработка с SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) за практически примери с двата варианта.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->