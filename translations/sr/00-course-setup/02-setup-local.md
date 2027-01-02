# Локално подешавање 🖥️

**Користите овај водич ако желите да све покрећете на свом рачунару.**   
Имате две могућности: **(A) изворни Python + виртуелно окружење** или **(B) VS Code Dev Container са Docker-ом**.  
Изаберите ону која вам делује једноставније — обе воде до истих лекција.

**Локални код и локално покретање модела нису исто.** Опције у наставку инсталирају алате за курс
на ваш рачунар; за примере у облаку и даље су потребни налози код одговарајућих провајдера. За покретање модела на уређају
користите изворно окружење и [дијагностику за Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces не може да приступи loopback адреси вашег рачунара, а у контејнеру се
`localhost` односи на тај контејнер, а не на рачунар домаћин.

## 1. Предуслови

| Алат               | Верзија / Напомене                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) препоручује се; најмање Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) за TypeScript примере у лекцијама 6–9 и 11 |
| **Git**            | Најновија (долази уз Xcode / Git за Windows / менаџер пакета за Linux)                   |
| **VS Code**        | Опционо, али препоручено <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Само* за опцију B. Бесплатна инсталација: <https://docs.docker.com/desktop/>                |

> 💡 **Савет** – Проверите алате у терминалу:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

За TypeScript примере проверите `node --version` пре инсталирања зависности. У директоријуму сваког примера покрените `npm ci`, `npm run build`, па `npm start`. Задржите приложени компајлер TypeScript 5: примери користе `ts-node`, за који је потребан API компајлера који TypeScript 7 не пружа.

Python 3.14 добија исправке грешака и безбедносне исправке од Python пројекта. Python
3.12 и 3.13 и даље добијају безбедносне исправке, али се не препоручују као
почетна верзија за ново окружење. Проверите [статус верзија Python-а](https://devguide.python.org/versions/)
при избору интерпретатора.

Почните од препоручене верзије, уместо да претпоставите да новије издање Python-а
има пакете за сваку лекцију. Конкретно, библиотеци FAISS која се користи у лекцији 20
потребна је верзија изграђена за вашу верзију Python-а и оперативни систем.

## 2. Опција A – изворни Python (најбрже)

### Корак 1. Клонирајте ово складиште

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Корак 2. Направите и активирајте виртуелно окружење

Прво покрените `python --version` да бисте проверили који интерпретатор користи ваш терминал.
Ако надограђујете постојеће окружење, направите ново помоћу новије
инсталације Python-а, уместо да копирате старо окружење. Виртуелно окружење
држи пакете за овај курс одвојеним од осталих пројеката.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Командни ред би сада требало да почиње са (.venv)— то значи да сте унутар окружења.

### Корак 3. Инсталирајте зависности

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Ако лекција има сопствену датотеку `requirements.txt`, направите засебно виртуелно окружење
за ту лекцију и уместо тога инсталирајте ту датотеку. Тако ће њене верзије SDK-а остати заједно;
на пример, лекција 17 користи засебно закључан низ верзија Agent Framework-а.

Пређите на одељак 3 о [API кључевима](#3-add-your-api-keys)

## 2. Опција B – VS Code Dev Container (Docker)

Ово складиште и курс подесили смо помоћу [развојног контејнера](https://containers.dev?WT.mc_id=academic-105485-koreyst) који садржи .NET, Node.js и Java алате из универзалне слике и бира Python 3.14.11. Конфигурација се налази у `.devcontainer/devcontainer.json`. Када отворите свеску, изаберите **Python (GenAI course)** језгро.

>**Зашто изабрати ову опцију?**
>Исто окружење као у Codespaces-у; нема неусклађености зависности.

### Корак 0. Инсталирајте додатне компоненте

Docker Desktop – проверите да ```docker --version``` ради.
VS Code Remote – проширење Containers (ИД: ms-vscode-remote.remote-containers).

### Корак 1. Отворите складиште у VS Code-у

File ▸ Open Folder… → generative-ai-for-beginners

VS Code препознаје .devcontainer/ и приказује упит.

### Корак 2. Поново отворите у контејнеру

Кликните на „Reopen in Container“. Прва изградња може да потраје неколико минута док се инсталирају Python и пакети за курс.
Када се прикаже командни ред терминала, налазите се унутар контејнера.

## 2. Опција C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) је лагани инсталатер за инсталирање [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python-а, као и неколико пакета.
Conda је сама по себи менаџер пакета који олакшава подешавање и пребацивање између различитих Python [**виртуелних окружења**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) и пакета. Корисна је и за инсталирање пакета који нису доступни преко `pip`.

### Корак 0. Инсталирајте Miniconda

Пратите [упутство за инсталацију MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) да бисте је подесили.

```bash
conda --version
```

### Корак 1. Направите виртуелно окружење

Користите приложену `.devcontainer/environment.yml` датотеку из основног директоријума складишта.

### Корак 2. Попуните датотеку окружења

Датотека бира најновију исправку Python-а 3.14 доступну у Conda `defaults`
каналу. Conda пакети могу да постану доступни касније него издање на Python.org; користите опцију A
ако вам је одмах потребан тачно интерпретатор Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Корак 3. Направите Conda окружење

Покрените следеће команде у прозору командне линије/терминала

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Погледајте [водич за Conda окружења](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ако наиђете на проблеме.

## 2. Опција D – класични Jupyter / Jupyter Lab (у прегледачу)

> **Коме је ово намењено?**  
> Свима који воле класични Jupyter интерфејс или желе да покрећу свеске без VS Code-а.  

### Корак 1. Проверите да ли је Jupyter инсталиран

Да бисте покренули Jupyter локално, отворите терминал/командне линије, идите до директоријума курса и покрените:

```bash
jupyter notebook
```

или

```bash
jupyterhub
```

Ово ће покренути Jupyter инстанцу, а URL за приступ биће приказан у прозору командне линије.

Када отворите URL, требало би да видите садржај курса и да можете да отворите било коју `*.ipynb` датотеку. На пример, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Додајте API кључеве

Важно је да API кључеве чувате на сигурном када правите било коју врсту апликације. Препоручујемо да API кључеве не чувате директно у коду. Објављивање тих података у јавном складишту могло би да изазове безбедносне проблеме, па чак и нежељене трошкове ако их злонамерна особа злоупотреби.
Ево упутства корак по корак за креирање `.env` датотеке за Python и додавање акредитива за Microsoft Foundry Models:

> **Напомена:** Овај одељак подешава примере који користе [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) кључеве. Ако ваш ресурс не дозвољава API кључеве, немојте их омогућавати само за овај курс: користите [подешавање без кључа из лекције 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) или [лекцију 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). За Foundry Local није потребан кључ за облак, али за почетно преузимање модела/потребна је мрежна веза, а трајање подршке за верзију за преглед није потврђено.

1. **Идите у директоријум пројекта**: Отворите терминал или командну линију и идите у основни директоријум пројекта у ком желите да направите `.env` датотеку.

   ```bash
   cd path/to/your/project
   ```

2. **Направите `.env` датотеку**: У изабраном уређивачу текста направите нову датотеку под називом `.env`. Ако користите командну линију, можете да употребите `touch` (на системима заснованим на Unix-у) или `echo` (на Windows-у):

   Системи засновани на Unix-у:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Уредите `.env` датотеку**: Отворите `.env` датотеку у уређивачу текста (нпр. VS Code, Notepad++ или било ком другом уређивачу). Додајте следеће редове у датотеку, замењујући чуваре места стварном крајњом тачком пројекта Microsoft Foundry и API кључем:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Сачувајте датотеку**: Сачувајте измене и затворите уређивач текста.

5. **Инсталирајте `python-dotenv`**: Ако то већ нисте урадили, мораћете да инсталирате пакет `python-dotenv` за учитавање променљивих окружења из датотеке `.env` у Python апликацију. Можете да га инсталирате помоћу `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Учитајте променљиве окружења у Python скрипту**: У Python скрипти употребите пакет `python-dotenv` да бисте учитали променљиве окружења из датотеке `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

То је све! Успешно сте направили датотеку `.env` , додали акредитиве за Microsoft Foundry Models и учитали их у Python апликацију.

🔐 Никада не додајте .env у складиште — већ је наведен у .gitignore.
Комплетна упутства провајдера налазе се у [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Шта даље?

| Желим да…          | Идите на…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Почните лекцију 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Подесите LLM провајдера | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Упознајте друге полазнике | [Придружите се нашем Discord серверу](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Решавање проблема

| Симптом                                   | Решење                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Додајте Python у PATH или поново отворите терминал након инсталације            |
| `pip` није могуће изградити wheel пакете (Windows)       | `pip install --upgrade pip setuptools wheel` па покушајте поново.        |
| `ModuleNotFoundError: dotenv`             | Покрените `pip install -r requirements.txt` (окружење није инсталирано).   |
| Изградња Docker-а није успела *Нема више простора*        | Docker Desktop ▸ *Settings* ▸ *Resources* → повећајте величину диска. |
| VS Code стално тражи да поново отворите         | Можда су вам активне обе опције; изаберите једну (venv **или** контејнер)|
| OpenAI 401 / грешке 429                   | Проверите `OPENAI_API_KEY` вредност / ограничења брзине захтева.             |
| Conda не може да пронађе тражену верзију Python-а    | Проверите доступне верзије у изабраном каналу или за издање са Python.org користите опцију A. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->