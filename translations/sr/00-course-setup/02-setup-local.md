# Локално подешавање 🖥️

**Користите ово упутство ако желите да све покрећете на сопственом лаптопу.**   
Имате два начина: **(A) изворни Python + виртуелно окружење** или **(B) VS Code Dev Container уз Docker**.  
Изаберите оно што вам делује једноставније — оба начина воде до истих лекција.

## 1. Предуслови

| Алат               | Верзија / Напомене                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) препоручује се; минимум је Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) за TypeScript примере у лекцијама 6–9 и 11 |
| **Git**            | Најновија (долази уз Xcode / Git за Windows / менаџер пакета за Linux)                   |
| **VS Code**        | Опционално, али препоручује се <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Само* за опцију B. Бесплатно преузимање: <https://docs.docker.com/desktop/>                |

> 💡 **Савет** – Проверите алате у терминалу:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

За TypeScript примере проверите `node --version` пре инсталирања зависности. У директоријуму сваког примера покрените `npm ci`, `npm run build`, и `npm start`. Задржите приложени компајлер TypeScript 5: примери користе `ts-node`, за који је потребан API компајлера који TypeScript 7 не пружа.

Python 3.14 добија исправке грешака и безбедносне исправке од Python пројекта. Python
3.12 и 3.13 и даље добијају безбедносне исправке, али се не препоручују као
почетна тачка за ново окружење. Проверите [статус верзија Python-а](https://devguide.python.org/versions/)
када бирате интерпретер.

Почните од препоручене верзије, уместо да претпоставите да новије издање Python-а
има пакете за сваку лекцију. Конкретно, библиотека FAISS која се користи у лекцији 20
захтева верзију изграђену за вашу верзију Python-а и оперативни систем.

## 2. Опција A – изворни Python (најбрже)

### 1. корак: клонирајте овај репозиторијум

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. корак: направите и активирајте виртуелно окружење

Прво покрените `python --version` да бисте проверили који интерпретер користи ваш терминал.
Ако надограђујете постојеће окружење, направите ново користећи новију
инсталацију Python-а, уместо да копирате старо окружење. Виртуелно окружење
држи пакете за овај курс одвојеним од осталих пројеката.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Одзивник би сада требало да почиње са (.venv)— то значи да сте у окружењу.

### 3. корак: инсталирајте зависности

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Ако лекција има сопствену датотеку `requirements.txt`, направите засебно виртуелно окружење
за ту лекцију и уместо ње инсталирајте ту датотеку. Тако ће верзије њених SDK-ова остати усклађене;
на пример, лекција 17 користи засебан, тачно одређен скуп верзија Agent Framework-а.

Пређите на одељак 3 о [API кључевима](#3-add-your-api-keys)

## 2. Опција B – VS Code Dev Container (Docker)

Овај репозиторијум и курс смо подесили помоћу [развојног контејнера](https://containers.dev?WT.mc_id=academic-105485-koreyst) који садржи .NET, Node.js и Java алате из Universal слике и бира Python 3.14.11. Конфигурација се налази у `.devcontainer/devcontainer.json`. Када отворите бележницу, изаберите **Python (GenAI course)** језгро.

>**Зашто да изаберете ово?**
>Исто окружење као у Codespaces-у; нема одступања у зависностима.

### 0. корак: инсталирајте додатне компоненте

Docker Desktop – проверите да ли ```docker --version``` ради.
VS Code екстензија Remote – Containers (ИД: ms-vscode-remote.remote-containers).

### 1. корак: отворите репозиторијум у VS Code-у

Датотека ▸ Отвори фасциклу… → generative-ai-for-beginners

VS Code препознаје .devcontainer/ и приказује упит.

### 2. корак: поново отворите у контејнеру

Кликните на „Reopen in Container“. Прва изградња може да потраје неколико минута док се инсталирају Python и пакети за курс.
Када се појави одзивник терминала, налазите се у контејнеру.

## 2. Опција C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) је лагани инсталатер за инсталирање [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python-а, као и неколико пакета.
Conda је менаџер пакета који олакшава подешавање и пребацивање између различитих [**виртуелних окружења**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) и пакета. Користан је и за инсталирање пакета који нису доступни преко `pip`.

### 0. корак: инсталирајте Miniconda

Пратите [упутство за инсталацију MiniConda-е](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) да бисте је подесили.

```bash
conda --version
```

### 1. корак: направите виртуелно окружење

Користите приложену `.devcontainer/environment.yml` датотеку из корена репозиторијума.

### 2. корак: попуните датотеку окружења

Датотека бира најновију доступну закрпну верзију Python-а 3.14 у Conda `defaults`
каналу. Conda пакети могу да постану доступни касније него издање на Python.org; користите опцију A
ако вам је одмах потребан интерпретер Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3. корак: направите Conda окружење

Покрените наредбе испод у командној линији/терминала

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Погледајте [упутство за Conda окружења](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ако наиђете на проблеме.

## 2. Опција D – класични Jupyter / Jupyter Lab (у прегледачу)

> **Коме је ово намењено?**  
> Свима који воле класични Jupyter интерфејс или желе да покрећу бележнице без VS Code-а.  

### 1. корак: проверите да ли је Jupyter инсталиран

Да бисте покренули Jupyter локално, отворите терминал/командне линије, пређите у директоријум курса и извршите:

```bash
jupyter notebook
```

или

```bash
jupyterhub
```

Ово ће покренути Jupyter инстанцу, а URL за приступ биће приказан у прозору командне линије.

Када отворите URL, требало би да видите садржај курса и да можете да пређете на било коју `*.ipynb` датотеку. На пример, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Додајте API кључеве

Важно је да API кључеве чувате безбедно када правите било коју врсту апликације. Препоручујемо да API кључеве не чувате директно у коду. Уношење тих података у јавни репозиторијум може да доведе до безбедносних проблема, па чак и нежељених трошкова ако их злоупотреби неко са лошим намерама.
Ево упутства корак по корак за креирање `.env` датотеке за Python и додавање акредитива за Microsoft Foundry Models:

> **Напомена:** У овом упутству се користи [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Лекција 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) користи исти минимални захтев за Python и аутентификацију помоћу Microsoft Entra ID-а уместо API кључева за модел; пратите подешавање у оквиру те лекције. Желите да радите потпуно без интернета? Погледајте [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Пређите у директоријум пројекта**: Отворите терминал или командни прозор и пређите у коренски директоријум пројекта у ком желите да направите `.env` датотеку.

   ```bash
   cd path/to/your/project
   ```

2. **Направите `.env` датотеку**: Помоћу жељеног уређивача текста направите нову датотеку под називом `.env`. Ако користите командну линију, можете да употребите `touch` (на системима заснованим на Unix-у) или `echo` (на Windows-у):

   Системи засновани на Unix-у:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Уредите `.env` датотеку**: Отворите `.env` датотеку у уређивачу текста (нпр. VS Code, Notepad++ или било ком другом уређивачу). Додајте следеће редове у датотеку и замените резервисана места стварном крајњом тачком пројекта Microsoft Foundry и API кључем:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Сачувајте датотеку**: Сачувајте измене и затворите уређивач текста.

5. **Инсталирајте `python-dotenv`**: Ако то већ нисте урадили, треба да инсталирате пакет `python-dotenv` за учитавање променљивих окружења из датотеке `.env` у Python апликацију. Можете да га инсталирате помоћу `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Учитајте променљиве окружења у Python скрипти**: У Python скрипти користите пакет `python-dotenv` за учитавање променљивих окружења из датотеке `.env` :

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

То је све! Успешно сте направили `.env` датотеку, додали акредитиве за Microsoft Foundry Models и учитали их у Python апликацију.

🔐 Никада не уносите .env у репозиторијум — већ је наведен у .gitignore.
Цела упутства за добављаче налазе се у [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Шта даље?

| Желим да…          | Идите на…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Започните лекцију 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Подесите LLM добављача | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Упознајте друге полазнике | [Придружите се нашем Discord серверу](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Решавање проблема

| Симптом                                   | Решење                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Додајте Python у PATH или поново отворите терминал након инсталације            |
| `pip` није могуће изградити wheels (Windows)       | `pip install --upgrade pip setuptools wheel` па покушајте поново.        |
| `ModuleNotFoundError: dotenv`             | Покрените `pip install -r requirements.txt` (окружење није инсталирано).   |
| Изградња Docker-а не успева *Нема више простора*        | Docker Desktop ▸ *Подешавања* ▸ *Ресурси* → повећајте величину диска. |
| VS Code стално тражи да поново отворите         | Можда су активне обе опције; изаберите једну (venv **или** контејнер)|
| OpenAI 401 / 429 грешке                   | Проверите `OPENAI_API_KEY` вредност / ограничења брзине захтева.             |
| Conda не може да пронађе тражену верзију Python-а    | Проверите доступне верзије у изабраном каналу или користите опцију A за издање са Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->