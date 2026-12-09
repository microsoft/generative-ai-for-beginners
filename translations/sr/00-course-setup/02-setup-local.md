# Локално подешавање 🖥️

**Користите овај водич ако желите да све покрећете на свом лаптопу.**   
Имате два начина: **(A) изворни Python + виртуелно окружење** или **(B) VS Code Dev Container са Docker-ом**.  
Изаберите оно што вам делује лакше — оба начина воде до истих лекција.

## 1.  Предуслови

| Алат               | Верзија / напомене                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (преузмите га са <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) за примере у TypeScript-у у лекцијама 6–9 и 11 |
| **Git**            | Најновији (долази уз Xcode / Git for Windows / менаџер пакета за Linux)                   |
| **VS Code**        | Није обавезан, али се препоручује <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Само* за опцију B. Бесплатна инсталација: <https://docs.docker.com/desktop/>                |

> 💡 **Савет** – Проверите алате у терминалу:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

За примере у TypeScript-у, проверите `node --version` пре инсталирања зависности. У сваком директоријуму са примерима покрените `npm ci`, `npm run build` и `npm start`. Задржите приложени компајлер TypeScript 5: примери користе `ts-node`, коме је потребан API компајлера који TypeScript 7 не пружа.

## 2.  Опција A – Изворни Python (најбрже)

### Корак 1  Клонирајте овај репозиторијум

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Корак 2 Направите и активирајте виртуелно окружење

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Упит треба да почиње са (.venv)—то значи да сте унутар окружења.

### Корак 3 Инсталирајте зависности

```bash
pip install -r requirements.txt
```

Пређите на одељак 3 о [API кључевима](#3-add-your-api-keys)

## 2. Опција B – VS Code Dev Container (Docker)

Овај репозиторијум и курс подесили смо помоћу [развојног контејнера](https://containers.dev?WT.mc_id=academic-105485-koreyst) који има универзално окружење за извршавање, са подршком за развој у Python 3, .NET-у, Node.js-у и Java-и. Одговарајућа конфигурација је дефинисана у датотеци `devcontainer.json` која се налази у фасцикли `.devcontainer/` у корену овог репозиторијума.

>**Зашто изабрати ово?**
>Идентично окружење као у Codespaces-у; зависности се не разилазе.

### Корак 0 Инсталирајте додатке

Docker Desktop – проверите да ли ```docker --version``` ради.
VS Code Remote – додатак Containers (ID: ms-vscode-remote.remote-containers).

### Корак 1 Отворите репозиторијум у VS Code-у

Датотека ▸ Отвори фасциклу…  → generative-ai-for-beginners

VS Code препознаје .devcontainer/ и приказује упит.

### Корак 2 Поново отворите у контејнеру

Кликните на „Reopen in Container“. Docker прави слику (≈ 3 минута први пут).
Када се појави упит терминала, налазите се у контејнеру.

## 2.  Опција C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) је лагани инсталатер за инсталирање [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python-а и неколико пакета.
Conda је менаџер пакета који олакшава подешавање и пребацивање између различитих [**виртуелних окружења**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) и пакета за Python. Такође је користан за инсталирање пакета који нису доступни преко `pip`.

### Корак 0  Инсталирајте Miniconda

Пратите [водич за инсталацију MiniConda-е](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) да бисте је подесили.

```bash
conda --version
```

### Корак 1 Направите виртуелно окружење

Направите нову датотеку окружења (*environment.yml*). Ако пратите упутства помоћу Codespaces-а, направите је у директоријуму `.devcontainer`, дакле `.devcontainer/environment.yml`.

### Корак 2  Попуните датотеку окружења

Додајте следећи исечак у `environment.yml`

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### Корак 3 Направите Conda окружење

Покрените наредбе у наставку у командној линији/терминалу

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Ако наиђете на проблеме, погледајте [водич за Conda окружења](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

## 2  Опција D – Класични Jupyter / Jupyter Lab (у прегледачу)

> **Коме је ово намењено?**  
> Свима који воле класични Jupyter интерфејс или желе да покрећу бележнице без VS Code-а.  

### Корак 1  Проверите да ли је Jupyter инсталиран

Да бисте покренули Jupyter локално, отворите терминал/командну линију, идите у директоријум курса и извршите:

```bash
jupyter notebook
```

или

```bash
jupyterhub
```

Ово ће покренути Jupyter инстанцу, а URL адреса за приступ биће приказана у прозору командне линије.

Када приступите URL адреси, требало би да видите преглед курса и да можете да отворите било коју датотеку `*.ipynb`. На пример, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Додајте API кључеве

Важно је да API кључеве чувате безбедно када правите било коју врсту апликације. Препоручујемо да API кључеве не складиштите директно у коду. Постављање тих података у јавни репозиторијум може довести до безбедносних проблема, па чак и нежељених трошкова ако их злонамерни актер искористи.
Ево водича корак по корак за креирање датотеке `.env` за Python и додавање акредитива за Microsoft Foundry Models:

> **Напомена:** Овај водич користи [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). За [лекцију 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) потребан је Python 3.11+ и користи се потврда идентитета Microsoft Entra ID уместо API кључева модела; пратите упутства за подешавање у самој лекцији. Желите да радите потпуно ван мреже? Погледајте [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Идите у директоријум пројекта**: Отворите терминал или командну линију и идите у основни директоријум пројекта у ком желите да направите датотеку `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Направите датотеку `.env`**: Помоћу жељеног уређивача текста направите нову датотеку под називом `.env`. Ако користите командну линију, можете да користите `touch` (на системима заснованим на Unix-у) или `echo` (на Windows-у):

   Системи засновани на Unix-у:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Уредите датотеку `.env`**: Отворите датотеку `.env` у уређивачу текста (нпр. VS Code, Notepad++ или било ком другом уређивачу). Додајте следеће редове у датотеку, замењујући чуваре места стварном крајњом тачком Microsoft Foundry пројекта и API кључем:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Сачувајте датотеку**: Сачувајте измене и затворите уређивач текста.

5. **Инсталирајте `python-dotenv`**: Ако то већ нисте урадили, треба да инсталирате пакет `python-dotenv` да бисте учитали променљиве окружења из датотеке `.env` у Python апликацију. Можете да га инсталирате помоћу `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Учитајте променљиве окружења у Python скрипти**: У Python скрипти користите пакет `python-dotenv` да бисте учитали променљиве окружења из датотеке `.env`:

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

То је то! Успешно сте направили датотеку `.env`, додали акредитиве за Microsoft Foundry Models и учитали их у Python апликацију.

🔐 Никада не постављајте .env у репозиторијум — већ је у .gitignore.
Комплетна упутства за добављаче налазе се у [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Шта даље?

| Желим да…          | Идите на…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Започнем лекцију 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Подесим добављача LLM-а | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Упознам друге полазнике | [Придружите се нашем Discord-у](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Решавање проблема

| Симптом                                   | Решење                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Додајте Python у PATH или поново отворите терминал након инсталације            |
| `pip` не може да направи wheels (Windows)       | `pip install --upgrade pip setuptools wheel`, па покушајте поново.        |
| `ModuleNotFoundError: dotenv`             | Покрените `pip install -r requirements.txt` (окружење није инсталирано).   |
| Docker прављење слике не успева *Нема више простора*        | Docker Desktop ▸ *Подешавања* ▸ *Ресурси* → повећајте величину диска. |
| VS Code стално тражи да поново отворите         | Можда су обе опције активне; изаберите једну (venv **или** контејнер)|
| Грешке OpenAI 401 / 429                   | Проверите вредност `OPENAI_API_KEY` / ограничења стопе захтева.             |
| Грешке при коришћењу Conda-е                        | Инсталирајте Microsoft AI библиотеке помоћу `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->