# AGENTS.md

## Преглед пројекта

Ово складиште садржи свеобухватан наставни програм од 21 лекције који подучава основама генеративне вештачке интелигенције и развоју апликација. Курс је намењен почетницима и обухвата све, од основних концепата до израде апликација спремних за продукциону употребу.

**Кључне технологије:**
- Python 3.12+ (Python 3.14.11 (препоручена верзија)) са библиотекама: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript са Node.js и библиотекама: `openai` (Azure OpenAI и Microsoft Foundry Models, оба преко `/openai/v1/` крајње тачке)
- Бета `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK је повучен из употребе 2026-08-26; немојте га користити — уместо њега користите `openai` SDK са крајњом тачком Foundry `/openai/v1/` уместо тога
- Azure OpenAI Service, OpenAI API и Microsoft Foundry Models (GitHub Models је повучен из употребе крајем јула 2026.)
- Jupyter Notebooks за интерактивно учење
- Dev Containers за доследно развојно окружење

**Структура складишта:**
- 21 нумерисани директоријум лекција (00-21) који садрже README датотеке, примере кода и задатке
- Више имплементација: примери у Python-у, TypeScript-у, а понекад и .NET-у
- Директоријум превода са верзијама на више од 40 језика
- Централизована конфигурација преко `.env` датотеке (користите `.env.copy` као шаблон)

## Команде за подешавање

### Почетно подешавање складишта

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Подешавање Python окружења

За нова окружења користите Python 3.14.11. Python 3.12 је најстарија подржана верзија.
Направите засебно окружење за лекције које имају сопствену датотеку са захтевима.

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

Складиште садржи `.devcontainer` конфигурацију за GitHub Codespaces или VS Code Dev Containers:

1. Отворите складиште у GitHub Codespaces-у или у VS Code-у са проширењем Dev Containers
2. Dev Container ће аутоматски:
   - Инсталирати Python зависности из `requirements.txt`
   - Покренути скрипту након креирања (`.devcontainer/post-create.sh`)
   - Подесити Jupyter кернел

## Ток развоја

### Променљиве окружења

У свим лекцијама које захтевају приступ API-ју користе се променљиве окружења дефинисане у `.env`:

- `OPENAI_API_KEY` - За OpenAI API
- `AZURE_OPENAI_API_KEY` - За Azure OpenAI у Microsoft Foundry-ју (Azure OpenAI Service је сада део Microsoft Foundry-ја: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL крајње тачке Azure OpenAI-ја (крајња тачка ресурса Foundry-ја)
- `AZURE_OPENAI_DEPLOYMENT` - Назив примене модела за довршавање ћаскања (подразумевано за курс: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Назив примене модела за уграђивање (подразумевано за курс: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Верзија API-ја (подразумевано: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - За Hugging Face моделе
- `AZURE_INFERENCE_ENDPOINT` - Основни URL ресурса Microsoft Foundry-ја (нпр. `https://<resource-name>.services.ai.azure.com`, без `/models` суфикса) за каталог модела са више добављача; примери додају `/openai/v1/` и користе `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - API кључ за Microsoft Foundry Models (замењује повучени из употребе `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Модел без резоновања (нпр. `Llama-3.3-70B-Instruct`) који користе `temperature` примери, јер модели за резоновање не подржавају контроле узорковања

### Конвенције за моделе (важно)

- **Подразумевани модел за ћаскање је `gpt-5-mini`** - актуелни модел који није повучен из употребе, а који подржава **резоновање** модел. Од 2026. старији модели „mini“ који подржавају temperature (`gpt-4o-mini`, `gpt-4.1-mini`) се *повлаче из употребе*, па наставни програм стандардизује употребу породице GPT-5.
- **Модели за резоновање не прихватају `temperature` и `top_p`**, и уместо тога користе `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) уместо `max_tokens`. Немојте **додавати** на узорке који позивају `temperature`/`top_p`/`max_tokens` Да бисте приказали `gpt-5-mini`.
- **узорци користе модел `temperature`**, Llama **модел** преко крајње тачке Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) . Моделе за резоновање усмеравајте помоћу инжењеринга упита и контрола резоновања, а не помоћу параметара узорковања. (`AZURE_INFERENCE_CHAT_MODEL`)Фино подешавање
- **лекција 18 (задржава)** : GPT-5 подржава само фино подешавање путем поткрепљеног учења `gpt-4.1-mini`RFT (, а не надгледано фино подешавање)SFT (које је тамо приказано.) Лекције 20
- Mistral (и 21) Meta (задржавају) јер су намењене моделима Mistral `temperature`/`max_tokens` и Llama, који их подржавају./Покретање Python примера

### Покретање TypeScript примера

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Покретање Jupyter Notebooks свески

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Рад са различитим типовима лекција

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Learn" лекције

- **"Усредсредите се на документацију и концепте у README.md датотеци**: Build" лекције
- **"Садрже функционалне примере кода у Python-у и TypeScript-у**: Свака лекција има README.md са теоријом, објашњењима кода и везама ка видео-садржају
- Смернице за стил кода

## Python

### Користите

- за управљање променљивама окружења `python-dotenv` Увезите
- библиотеку за интеракцију са API-јем `openai` Користите
- за проверу стила кода `pylint` неки примери ради једноставности укључују (Пратите конвенције именовања из PEP 8 `# pylint: disable=all` Чувајте API акредитиве у)
- датотеци, никада у коду
- TypeScript `.env` Користите

### пакет за променљиве окружења

- TypeScript конфигурацију у `dotenv` за сваку апликацију
- Користите пакет `tsconfig.json` за Azure OpenAI и Microsoft Foundry Models
- усмерите клијента на крајњу тачку `openai` крајње тачке (. Позивајте `/openai/v1/` за OpenAI моделе као што је); користите `client.responses.create` за моделе који нису OpenAI `gpt-5-mini`нпр. Llama, Mistral `client.chat.completions.create` и за (демонстрације) Користите `temperature` за развој са аутоматским поновним учитавањем
- Изградите пре покретања: `nodemon` затим
- Опште конвенције `npm run build` Нека примери кода буду једноставни и едукативни `npm start`

### Укључите коментаре који објашњавају кључне концепте

- Код сваке лекције треба да буде самосталан и да може да се покрене
- Користите доследно именовање:
- префикс за Azure OpenAI,
- за OpenAI API, `aoai-` за Microsoft Foundry Models `oai-` застарели префикс задржан из периода GitHub Models-а `githubmodels-` Смернице за документацију (Стил Markdown-а)

## Користите описне Markdown везе, са текстом везе у угластим заградама, а URL-ом у округлим заградама

### Релативне везе морају да почињу са

- или
- Све везе ка Microsoft доменима морају да садрже идентификатор за праћење: `./` Везама до генерисаног `../`
- директоријума нису потребни идентификатори за праћење; циљне датотеке и даље морају да постоје `?WT.mc_id=academic-105485-koreyst`
- Не користите URL адресе са локализацијом за одређену земљу `translations/` избегавајте
- Слике се чувају у (фасцикли и треба да имају описне називе `/en-us/`)
- У називима датотека користите енглеска слова, бројеве и цртице `./images` Подршка за преводе
- Складиште подржава више од 40 језика путем аутоматизованих GitHub Actions радњи

### Преводи се чувају у

- директоријуму
- Не шаљите делимичне преводе `translations/` Машински преводи се не прихватају
- Преведене слике се чувају у
- директоријуму
- Тестирање и валидација `translated_images/` Провере пре слања

## Ово складиште користи GitHub Actions за валидацију. Пре слања PR-ова:

### Проверите Markdown везе

Ручно тестирање

1. **Тестирајте Python примере: активирајте venv и покрените скрипте**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Тестирајте TypeScript примере:**:
   - Проверите да ли су променљиве окружења исправно подешене
   - Проверите да ли API кључеви функционишу са примерима кода `npm install`, `npm run build`, `npm start`
   - Примери кода
   - Уверите се да се сав код покреће без грешака

3. **Када је применљиво, тестирајте и са Azure OpenAI-јем и са OpenAI API-јем**:
   - Проверите да ли примери функционишу са Microsoft Foundry Models-ом тамо где је подржан
   - Аутоматизовани тестови
   - Покрените тестове заједничких услужних програма и провере регресије научних примера из основног директоријума складишта:

### Научне провере покрећу код бележнице помоћу стварних нумеричких библиотека и синтетичких

одговора добављача. Оне не проверавају доступност модела уживо, акредитиве нити

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

понашање услуге. Провере добављача уживо држите одвојено и никада не потврђујте њихове тајне у складишту.
Смернице за захтеве за повлачење
Пре слања

## Када је применљиво, тестирајте измене кода и у Python-у и у TypeScript-у

### Покрените валидацију Markdown-а

1. покреће се аутоматски при отварању PR-а
2. Уверите се да су идентификатори за праћење присутни у свим Microsoft URL адресама (Проверите исправност релативних веза)
3. Проверите да ли су слике исправно наведене
4. Формат наслова PR-а
5. Користите описне наслове:

### или

- Када је применљиво, наведите бројеве проблема: `[Lesson 06] Fix Python example typo` Опис PR-а `Update README for lesson 08`
- Објасните шта је измењено и зашто `Fixes #123`

### Додајте везе ка сродним проблемима

- За измене кода наведите који су примери тестирани
- За PR-ове са преводима укључите све датотеке потребне за комплетан превод
- Услови за допринос
- Потпишите Microsoft CLA

### аутоматски при првом PR-у

- Направите форк складишта на свом налогу пре измена (Један PR по логичкој измени)
- не комбинујте неповезане исправке
- Кад год је могуће, нека PR-ови буду усредсређени на тему и кратки (Уобичајени токови рада)
- Додавање новог примера кода

## Отворите одговарајући директоријум лекције

### Направите пример у

1. или
2. поддиректоријуму `python/` Придржавајте се конвенције именовања: `typescript/` Тестирајте помоћу стварних API акредитива
3. Документујте све нове променљиве окружења у README-у лекције `{provider}-{example-name}.{py|ts|js}`
4. Ажурирање документације
5. Измените README.md у директоријуму лекције

### Придржавајте се смерница за Markdown

1. идентификатори за праћење, релативне везе
2. Ажурирање превода обавља GitHub Actions (немојте ручно да их уређујете)
3. Проверите исправност свих веза (Рад са Dev Containers-има)
4. Складиште садржи

### Скрипта након креирања аутоматски инсталира Python зависности

1. Проширења за Python и Jupyter су унапред конфигурисана `.devcontainer/devcontainer.json`
2. Окружење је засновано на
3. , а функција Python је подесила Python 3.14.11 као изабрану верзију
4. Примена и објављивање `mcr.microsoft.com/devcontainers/universal:2.13`Ово је складиште за учење — не постоји процес примене. Наставни програм се користи путем:

## GitHub складишта

Непосредан приступ коду и документацији

1. **GitHub Codespaces-а**: Тренутно доступног развојног окружења са унапред конфигурисаним подешавањем
2. **Microsoft Learn-а**: Садржај може да се синдикује на званичну платформу за учење
3. **docsify**: Веб-сајт документације направљен од Markdown датотека
4. **погледајте**: и (Изградња веб-сајта документације `docsifytopdf.js` Решавање проблема `package.json`)

### Уобичајени проблеми

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Грешке при увозу у Python-у

### Уверите се да је виртуелно окружење активирано

**Покрените**:
- Проверите да ли је верзија Python-а 3.12 или новија
- препоручује се 3.14.11 `pip install -r requirements.txt`
- Грешке при изградњи TypeScript-а (Покрените)

**у директоријуму одговарајуће апликације**:
- Проверите да ли је верзија Node.js-а компатибилна `npm install` Обришите
- и поново инсталирајте ако је потребно
- Грешке при аутентификацији API-ја `node_modules` Проверите да ли

**датотека постоји и да ли садржи исправне вредности**:
- Проверите да ли су API кључеви важећи и да ли им није истекао рок `.env` Уверите се да су URL адресе крајњих тачака исправне за ваш регион
- Недостају променљиве окружења
- Копирајте

**у**:
- Попуните све обавезне вредности за лекцију на којој радите `.env.copy` Поново покрените апликацију након ажурирања `.env`
- Додатни ресурси
- Водич за подешавање курса `.env`

## Смернице за допринос

- [Кодекс понашања](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Безбедносна политика](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Збирка напредних примера кода](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Напомене специфичне за пројекат](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Ово је](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## образовно складиште

- усмерено на учење, а не на продукциони код **Примери су намерно једноставни и усредсређени на подучавање концепата** Квалитет кода уравнотежен је са јасноћом у образовне сврхе
- Свака лекција је самостална и може се завршити независно од осталих
- Складиште подржава више добављача API-ја: Azure OpenAI, OpenAI, Microsoft Foundry Models и добављаче који раде ван мреже, као што су Foundry Local и Ollama
- Изградња веб-сајта документације
- Решавање проблема
- Садржај је вишејезичан, уз аутоматизоване радне токове превођења
- Активна заједница на Discord-у за питања и подршку

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->