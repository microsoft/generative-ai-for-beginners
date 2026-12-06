# Избор и конфигуриране на LLM доставчик 🔑

Задачите **могат** също да бъдат настроени да работят с един или повече деплойменти на големи езикови модели (LLM) чрез поддържан доставчик на услуги като OpenAI, Azure или Hugging Face. Те предоставят _хостван крайна точка_ (API), към която можем да имаме програматичен достъп с подходящи идентификационни данни (API ключ или токен). В този курс разглеждаме тези доставчици:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) с разнообразни модели, включително основната серия GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) за OpenAI модели с фокус върху готовността за използване в предприятия.
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) за модели от OpenAI, Meta, Mistral, Cohere, Microsoft и други, с удостоверяване чрез Microsoft Entra ID или API ключ на ресурс, както се поддържа от крайната точка.
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) за отворени модели и сървър за извеждане на резултати.
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) или [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst), ако предпочитате да пускате модели изцяло офлайн на собственото си устройство, без необходимост от облачен абонамент.

**Ще трябва да използвате собствени акаунти за тези упражнения**. Задачите са по избор, така че можете да изберете да настроите един, всички или нито един от доставчиците според интересите си. Някои насоки за регистрация:

| Регистрация | Цена | API ключ | Игрална среда | Коментари |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Цени](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [По проекти](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Без код, уеб](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Налични много модели |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Цени](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK Бърз старт](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio Бърз старт](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Трябва да се кандидатства предварително за достъп](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Цени](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Настройка на проект](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Игрална среда](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Необходим е абонамент в Azure; проверете таксите за модели/инструменти, възможността за пробен период и квотите |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Цени](https://huggingface.co/pricing) | [Токени за достъп](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat има ограничен брой модели](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Безплатно (работи на вашето устройство) | Не се изисква | [Локален CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Изцяло офлайн, съвместима с OpenAI крайна точка |
| | | | | |

Следвайте посочените по-долу указания, за да _конфигурирате_ това хранилище за работа с различни доставчици. Задачите, които изискват конкретен доставчик, ще съдържат един от тези тагове в името си на файла:

- `aoai` - изисква Azure OpenAI крайна точка и ключ
- `oai` - изисква OpenAI крайна точка и ключ
- `hf` - изисква Hugging Face токен
- `githubmodels` - наследствен префикс на файл; тези мигрирани образци изискват Microsoft Foundry Models крайна точка и ключ

Можете да конфигурирате един, нито един или всички доставчици. Свързаните задачи просто ще върнат грешка при липсващи идентификационни данни.

## Създайте `.env` файл

Предполагаме, че вече сте прочели горните указания, регистрирали сте се при съответния доставчик и сте получили необходимите удостоверителни данни (API_KEY или токен). В случая с Azure OpenAI, предполагаме, че имате валиден деплоймент на Azure OpenAI Service (крайна точка) с поне един GPT модел за чат изпълнение.

Следващата стъпка е да конфигурирате **местните си променливи на средата**, както следва:

1. Потърсете в основната папка файл `.env.copy`, който трябва да съдържа нещо като това:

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

2. Копирайте този файл като `.env` с помощта на командата по-долу. Този файл е _gitignor-ван_, за да запазите тайните си безопасни.

   ```bash
   cp .env.copy .env
   ```

3. Попълнете стойностите (заменете плейсхолдърите вдясно на `=`), както е описано в следващия раздел.

4. (Опция) Ако използвате GitHub Codespaces, имате възможност да запаметите променливите на средата като _Codespaces тайни_, свързани с това хранилище. В този случай няма да се налага да настройвате локален .env файл. **Обаче, имайте предвид, че тази опция работи само ако използвате GitHub Codespaces.** Вие все пак ще трябва да настроите .env файла, ако използвате Docker Desktop.

## Попълнете `.env` файла

Нека бързо разгледаме имената на променливите, за да разберем какво представляват:

| Променлива  | Описание  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Това е потребителският ви токен за достъп, който сте настроили в профила си |
| OPENAI_API_KEY | Това е ключът за упълномощаване за използване на услугата за не-Azure OpenAI крайни точки |
| AZURE_OPENAI_API_KEY | Това е ключът за упълномощаване за използване на тази услуга |
| AZURE_OPENAI_ENDPOINT | Това е разположената крайна точка за Azure OpenAI ресурс |
| AZURE_OPENAI_DEPLOYMENT | Това е крайна точка на деплоймент за _генериране на текст_ модели |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Това е крайна точка на деплоймент за _embedding_ модели (векторно вграждане на текст) |
| AZURE_INFERENCE_ENDPOINT | Това е базовата крайна точка на вашия Microsoft Foundry ресурс (напр. `https://<resource-name>.services.ai.azure.com`), използвана за Microsoft Foundry Models. Примерите добавят `/openai/v1/` към нея |
| AZURE_INFERENCE_CREDENTIAL | Това е API ключът за вашия Microsoft Foundry проект |
| | |

Забележка: Последните две променливи за Azure OpenAI отразяват подразбиращ се модел за чат изпълнение (генериране на текст) и за векторно търсене (embedding) съответно. Инструкции за тяхното задаване ще бъдат дефинирани в съответните задачи.

## Конфигуриране на Azure OpenAI: От Портала

> **Забележка:** Azure OpenAI Service вече е част от [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ресурсите и деплойментите все още се показват в Azure портала, но ежедневното управление на модели (деплойменти, игрална среда, мониторинг) вече става в портала на Foundry, вместо в старото самостоятелно приложение "Azure OpenAI Studio".

Стойностите за крайна точка и ключ за Azure OpenAI ще намерите в [Azure портала](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), така че нека започнем от там.

1. Отидете в [Azure портала](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Кликнете върху опцията **Keys and Endpoint** в страничното меню (вляво).
1. Кликнете **Show Keys** - ще видите следното: KEY 1, KEY 2 и Endpoint.
1. Използвайте стойността на KEY 1 за AZURE_OPENAI_API_KEY
1. Използвайте стойността на Endpoint за AZURE_OPENAI_ENDPOINT

След това ще ни трябват крайните точки за конкретните модели, които сме деплойнали.

1. Кликнете върху опцията **Model deployments** в страничното меню на ресурса Azure OpenAI.
1. В целевата страница кликнете **Go to Microsoft Foundry portal** (или **Manage Deployments**, в зависимост от вида на ресурса)

Това ще ви отведе в портала на Microsoft Foundry, където ще намерим другите стойности, описани по-долу.

## Конфигуриране на Azure OpenAI: От портала на Microsoft Foundry

1. Навигирайте до [портала на Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **от вашия ресурс**, както е описано по-горе.
1. Кликнете върху таба **Deployments** (странично меню, вляво), за да видите текущо деплойваните модели.
1. Ако желаният от вас модел не е деплойнат, използвайте **Deploy model**, за да го деплойнете от [каталога с модели](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Ще ви трябва модел за _генериране на текст_ – препоръчваме: **gpt-5-mini**
1. Ще ви трябва модел за _embedding_ на текст – препоръчваме **text-embedding-3-small**

Сега актуализирайте променливите на средата, за да отразяват използваното име на _Deploy-мент_. Обикновено това ще бъде същото като името на модела, освен ако не сте го променили изрично. Например, може да имате:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Не забравяйте да запазите .env файла, когато приключите**. Сега можете да излезете от файла и да се върнете към инструкциите за стартиране на ноутбука.

## Конфигуриране на OpenAI: От профила

Вашият OpenAI API ключ се намира в [от вашия OpenAI акаунт](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ако нямате такъв, можете да се регистрирате и да създадете API ключ. След като имате ключ, можете да го използвате за попълване на променливата `OPENAI_API_KEY` във файла `.env`.

## Конфигуриране на Hugging Face: От профила

Вашият Hugging Face токен може да бъде намерен във вашия профил под [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Не публикувайте или споделяйте тези публично. Вместо това създайте нов токен за използване в този проект и го копирайте във файла `.env` под променливата `HUGGING_FACE_API_KEY`. _Забележка:_ Технически това не е API ключ, но се използва за удостоверяване, затова запазваме това именуване за последователност.

## Конфигуриране на Microsoft Foundry Models: От портала

> **Забележка:** Microsoft Foundry Models предлага мулти-доставчицки каталог с модели. Използването не е задължително безплатно: проверете таксуването по абонаменти, ценообразуването на модели и квотите. Съществуващите образци от курса използват стандартния OpenAI SDK през крайна точка `/openai/v1/` на ресурс.

1. Отидете в [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) и създайте (или отворете) Foundry проект.
1. Разгледайте [каталога с модели](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) и деплойнете модел, например `gpt-5-mini`.
1. На страницата **Overview** на проекта копирайте **endpoint** и **API ключ**.
1. Използвайте стойността на ключа за `AZURE_INFERENCE_CREDENTIAL` и базовия URL на ресурса за `AZURE_INFERENCE_ENDPOINT` във вашия `.env` файл – само `https://<resource-name>.services.ai.azure.com`, без никакъв `/models` или `/api/projects/...` суфикс. Образците добавят `/openai/v1/` към него и използват SDK на `openai`, така че същата крайна точка работи както за OpenAI модели (напр. `gpt-5-mini`), така и за други модели в каталога (напр. `Llama-3.3-70B-Instruct`).

### Урок 17: настройка на агент без ключове

[Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) използва **крайната точка
на проекта**, а не горния основен URL за ресурса. Изисква Python 3.11+ (или .NET 8
SDK), разполагане на модел и идентичност Entra с ролята **Foundry User**
(преди **Azure AI User**) на
съответния обхват. Създаването на ресурс/разполагане изисква допълнителни разрешения.
Следвайте [бързия старт за ресурс Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Стартирайте `az login`, изберете вашия абонамент, след което копирайте
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) на Урок 17 в `.env` в тази директория на урока:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Инсталирайте фиксираните изисквания на урока вместо да добавяте Agent Framework към
цялостната среда на курса. Примерите използват `AzureCliCredential` в Python и
`DefaultAzureCredential` в .NET. За разположени приложения конфигурирайте управлявана
идентичност експлицитно. Не е необходим ключ за API на модела или удостоверяване в GitHub.

## Офлайн / Локални доставчици

Ако предпочитате изобщо да не използвате облачен абонамент, можете да стартирате съвместими отворени модели директно на вашето устройство:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - среда за изпълнение на устройството от Microsoft. Тя автоматично избира най-добрия доставчик на изпълнение (NPU, GPU или CPU) и предлага крайна точка, съвместима с OpenAI, така че можете да използвате повечето от примерния код в този курс с минимални промени. Вижте [документацията на Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst), за да започнете, или инсталирайте с `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - популярна алтернатива за локално стартиране на отворени модели като Llama, Phi, Mistral и Gemma.

Вижте [Урок 19: Създаване с SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) за практически примери с двата варианта.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->