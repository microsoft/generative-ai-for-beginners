# AGENTS.md

## Преглед пројекта

Ово спремиште садржи свеобухватан наставни програм од 21 лекције за учење основа генеративне вештачке интелигенције и развоја апликација. Курс је намењен почетницима и обухвата све, од основних појмова до израде апликација спремних за продукцију.

**Кључне технологије:**
- Python 3.9+ са библиотекама: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript са Node.js-ом и библиотекама: `openai` (Azure OpenAI и Microsoft Foundry Models, оба преко `/openai/v1/` крајње тачке)
- Бета `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK је повучен 26. августа 2026; немојте га користити — уместо њега користите `openai` SDK са Foundry `/openai/v1/` крајњом тачком
- Azure OpenAI Service, OpenAI API и Microsoft Foundry Models (GitHub Models је повучен крајем јула 2026.)
- Jupyter Notebooks за интерактивно учење
- Dev Containers за доследно развојно окружење

**Структура спремишта:**
- 21 нумерисан директоријум лекција (00-21) који садрже README датотеке, примере кода и задатке
- Више имплементација: примери за Python, TypeScript и понекад .NET
- Директоријум превода са више од 40 језичких верзија
- Централизована конфигурација преко `.env` датотеке (користите `.env.copy` као шаблон)

## Команде за подешавање

### Почетно подешавање спремишта

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Подешавање Python окружења

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/Подешавање TypeScript-а

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Подешавање Dev Container-а (Препоручено)

Спремиште садржи конфигурацију `.devcontainer` за GitHub Codespaces или VS Code Dev Containers:

1. Отворите спремиште у GitHub Codespaces-у или у VS Code-у са проширењем Dev Containers
2. Dev Container ће аутоматски:
   - Инсталирати Python зависности из `requirements.txt`
   - Покренути скрипту након креирања (`.devcontainer/post-create.sh`)
   - Подесити Jupyter кернел

## Ток рада у развоју

### Променљиве окружења

Све лекције које захтевају приступ API-ју користе променљиве окружења дефинисане у `.env`:

- `OPENAI_API_KEY` - За OpenAI API
- `AZURE_OPENAI_API_KEY` - За Azure OpenAI у Microsoft Foundry-ју (Azure OpenAI Service је сада део Microsoft Foundry-ја: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL крајње тачке Azure OpenAI-ја (Крајња тачка Foundry ресурса)
- `AZURE_OPENAI_DEPLOYMENT` - Назив примене модела за довршавање ћаскања (подразумевано у курсу: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Назив примене модела за угнежђивање (подразумевано у курсу: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Верзија API-ја (подразумевано: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - За Hugging Face моделе
- `AZURE_INFERENCE_ENDPOINT` - Основни URL ресурса Microsoft Foundry-ја (нпр. `https://<resource-name>.services.ai.azure.com`, без `/models` суфикса) за каталог модела са више добављача; примери додају `/openai/v1/` и користе `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - API кључ за Microsoft Foundry Models (замењује повучени `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Модел без резоновања (нпр. `Llama-3.3-70B-Instruct`) који користе `temperature` примери, пошто модели за резоновање не подржавају контроле узорковања

### Конвенције за моделе (важно)

- **Подразумевани модел за ћаскање је `gpt-5-mini`** - актуелни модел који није повучен **за резоновање** модела „mini“ са подршком за температуру. Од 2026. године старији (`gpt-4o-mini`, `gpt-4.1-mini`) се *повлаче*, па наставни програм као стандард користи породицу GPT-5.
- **Модели за резоновање одбијају `temperature` и `top_p`**, и користе `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) уместо `max_tokens`. Немојте **да** додајете `temperature`/`top_p`/`max_tokens` у примере који позивају `gpt-5-mini`.
- **Да би демонстрирали `temperature`**, примери користе модел **Llama** модел (`Llama-3.3-70B-Instruct`) преко крајње тачке Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Усмеравајте моделе за резоновање помоћу инжењеринга упита и контрола резоновања, а не помоћу подешавања узорковања.
- **Фино подешавање (лекција 18)** задржава `gpt-4.1-mini`: GPT-5 подржава само фино подешавање уз поткрепљивање (RFT), а не надгледано фино подешавање (SFT) приказано у тој лекцији.
- Лекције 20 (Mistral) и 21 (Meta) задржавају `temperature`/`max_tokens` јер су намењене моделима Mistral/и Llama, који их подржавају.

### Покретање Python примера

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Покретање TypeScript примера

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Покретање Jupyter Notebooks-а

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Рад са различитим врстама лекција

- **"Лекције „Learn“**: Усредсређене су на документацију и концепте у README.md датотеци
- **"Лекције „Build“**: Садрже функционалне примере кода у Python-у и TypeScript-у
- Свака лекција има README.md са теоријом, објашњењима кода и везама до видео садржаја

## Смернице за стил кода

### Python

- Користите `python-dotenv` за управљање променљивим окружења
- Увезите `openai` библиотеку за интеракцију са API-јем
- Користите `pylint` за проверу стила кода (неки примери укључују `# pylint: disable=all` ради једноставности)
- Придржавајте се PEP 8 конвенција за именовање
- Чувајте API акредитиве у `.env` датотеци, никада у коду

### TypeScript

- Користите `dotenv` пакет за променљиве окружења
- Конфигурацију TypeScript-а чувајте у `tsconfig.json` за сваку апликацију
- Користите пакет `openai` за Azure OpenAI и Microsoft Foundry Models (усмерите клијента на `/openai/v1/` крајњу тачку). Позивајте `client.responses.create` за OpenAI моделе као што је `gpt-5-mini`; користите `client.chat.completions.create` за моделе који нису OpenAI модели (нпр. Llama, Mistral) и за `temperature` демонстрације
- Користите `nodemon` за развој са аутоматским поновним учитавањем
- Изградите пре покретања: `npm run build` затим `npm start`

### Опште конвенције

- Нека примери кода буду једноставни и поучни
- Додајте коментаре који објашњавају кључне концепте
- Код сваке лекције треба да буде самосталан и да може да се покрене
- Користите доследно именовање: `aoai-` префикс за Azure OpenAI, `oai-` за OpenAI API, `githubmodels-` за Microsoft Foundry Models (застарели префикс задржан из периода коришћења GitHub Models-а)

## Смернице за документацију

### Стил Markdown-а

- Све URL адресе морају бити обухваћене форматом `[text](../../url)` без додатних размака
- Релативне везе морају почињати са `./` или `../`
- Све везе ка Microsoft доменима морају да садрже ID за праћење: `?WT.mc_id=academic-105485-koreyst`
- У URL адресама не користите локализацију за одређену земљу (избегавајте `/en-us/`)
- Слике се чувају у фасцикли `./images` са описним називима
- У називима датотека користите енглеска слова, бројеве и цртице

### Подршка за превођење

- Спремиште подржава више од 40 језика помоћу аутоматизованих GitHub Actions токова рада
- Преводи се чувају у директоријуму `translations/` директоријуму
- Не шаљите делимичне преводе
- Машински преводи нису прихватљиви
- Преведене слике се чувају у директоријуму `translated_images/` директоријуму

## Тестирање и провера

### Провере пре слања

Ово спремиште користи GitHub Actions за проверу. Пре слања PR-ова:

1. **Проверите Markdown везе**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Ручно тестирање**:
   - Тестирајте Python примере: активирајте venv и покрените скрипте
   - Тестирајте TypeScript примере: `npm install`, `npm run build`, `npm start`
   - Проверите да ли су променљиве окружења исправно конфигурисане
   - Проверите да ли API кључеви функционишу са примерима кода

3. **Примери кода**:
   - Уверите се да се сав код покреће без грешака
   - Када је примењиво, тестирајте и са Azure OpenAI-јем и са OpenAI API-јем
   - Проверите да ли примери раде са Microsoft Foundry Models-ом тамо где је подржан

### Нема аутоматизованих тестова

Ово је образовно спремиште усмерено на водиче и примере. Нема јединичних ни интеграционих тестова које треба покренути. Провера се углавном обавља на следеће начине:
- Ручно тестирање примера кода
- GitHub Actions за проверу Markdown-а
- Преглед образовног садржаја од стране заједнице

## Смернице за захтеве за спајање

### Пре слања

1. Када је примењиво, тестирајте измене кода и у Python-у и у TypeScript-у
2. Покрените проверу Markdown-а (покреће се аутоматски при отварању PR-а)
3. Уверите се да све Microsoft URL адресе садрже ID-ове за праћење
4. Проверите да ли су релативне везе исправне
5. Проверите да ли су слике исправно референциране

### Формат наслова PR-а

- Користите описне наслове: `[Lesson 06] Fix Python example typo` или `Update README for lesson 08`
- Када је примењиво, наведите бројеве проблема: `Fixes #123`

### Опис PR-а

- Објасните шта је промењено и зашто
- Наведите везе до сродних проблема
- За измене кода наведите који су примери тестирани
- За PR-ове са преводима приложите све датотеке да би превод био потпун

### Услови за допринос

- Потпишите Microsoft CLA (аутоматски при првом PR-у)
- Пре измена направите форк спремишта на свом налогу
- Један PR за сваку логичку измену (не спајајте неповезане исправке)
- Кад год је могуће, нека PR-ови буду усредсређени и мали

## Уобичајени токови рада

### Додавање новог примера кода

1. Отворите одговарајући директоријум лекције
2. Направите пример у поддиректоријуму `python/` или `typescript/` поддиректоријуму
3. Придржавајте се конвенције за именовање: `{provider}-{example-name}.{py|ts|js}`
4. Тестирајте са стварним API акредитивима
5. У README датотеци лекције документујте све нове променљиве окружења

### Ажурирање документације

1. Измените README.md у директоријуму лекције
2. Придржавајте се Markdown смерница (ID-ови за праћење, релативне везе)
3. Ажурирање превода обављају GitHub Actions (немојте их ручно уређивати)
4. Проверите исправност свих веза

### Рад са Dev Containers-има

1. Спремиште садржи `.devcontainer/devcontainer.json`
2. Скрипта након креирања аутоматски инсталира Python зависности
3. Проширења за Python и Jupyter су унапред конфигурисана
4. Окружење је засновано на `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Постављање и објављивање

Ово је спремиште за учење — нема поступка постављања. Наставни програм се користи преко:

1. **GitHub спремиште**: Непосредан приступ коду и документацији
2. **GitHub Codespaces**: Тренутно доступно развојно окружење са унапред конфигурисаним подешавањем
3. **Microsoft Learn**: Садржај може бити објављен на званичној платформи за учење
4. **docsify**: Веб-сајт документације направљен од Markdown-а (погледајте `docsifytopdf.js` и `package.json`)

### Изградња веб-сајта документације

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Решавање проблема

### Уобичајени проблеми

**Грешке при увозу у Python-у**:
- Проверите да ли је виртуелно окружење активирано
- Покрените `pip install -r requirements.txt`
- Проверите да ли је верзија Python-а 3.9 или новија

**Грешке при изградњи TypeScript-а**:
- Покрените `npm install` у директоријуму конкретне апликације
- Проверите да ли је верзија Node.js-а компатибилна
- Обришите `node_modules` и, ако је потребно, поново инсталирајте

**Грешке при аутентификацији API-ја**:
- Проверите да ли `.env` датотека постоји и да ли садржи исправне вредности
- Проверите да ли су API кључеви важећи и да им није истекао рок
- Проверите да ли су URL адресе крајњих тачака исправне за ваш регион

**Недостају променљиве окружења**:
- Копирајте `.env.copy` у `.env`
- Попуните све обавезне вредности за лекцију на којој радите
- Поново покрените апликацију након ажурирања `.env`

## Додатни ресурси

- [Водич за подешавање курса](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Смернице за доприносе](./CONTRIBUTING.md)
- [Кодекс понашања](./CODE_OF_CONDUCT.md)
- [Безбедносна политика](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Збирка напредних примера кода](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Напомене специфичне за пројекат

- Ово је **образовно спремиште** усредсређено на учење, а не на продукциони код
- Примери су намерно једноставни и усмерени на подучавање концепата
- Квалитет кода уравнотежен је са јасноћом у образовне сврхе
- Свака лекција је самостална и може се завршити независно
- Спремиште подржава више добављача API-ја: Azure OpenAI, OpenAI, Microsoft Foundry Models и офлајн добављаче као што су Foundry Local и Ollama
- Садржај је вишејезичан, а токови рада за превођење су аутоматизовани
- Активна заједница на Discord-у пружа одговоре на питања и подршку

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->