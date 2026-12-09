# Започване с този курс

Много се радваме, че започвате този курс и ще видите какво ви вдъхновява да създавате с Генеративен AI!

За да осигурим успеха ви, тази страница описва стъпките за настройка, техническите изисквания и къде да потърсите помощ, ако е необходимо.

## Стъпки за настройка

За да започнете този курс, ще трябва да изпълните следните стъпки.

### 1. Форкирайте това хранилище

[Направете Fork на целия това хранилище](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) в собствения си GitHub акаунт, за да можете да променяте кода и да изпълнявате задачите. Можете също така да [отметнете с „звезда“ (🌟) това хранилище](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst), за да го намирате по-лесно заедно с подобни хранилища.

### 2. Създаване на codespace

За да избегнете проблеми с зависимости при изпълнение на кода, препоръчваме да изпълнявате този курс в [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Във вашия fork: **Code -> Codespaces -> New on main**

![Диалогов прозорец с бутони за създаване на codespace](../../../translated_images/bg/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Добавете секрет за примерите с OpenAI

1. ⚙️ Икона на зъбно колело -> Command Pallete-> Codespaces : Управление на потребителски секрет -> Добавяне на нов секрет.
2. Име OPENAI_API_KEY, поставете вашия ключ, Запазете.

За [Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) пропуснете този етап с API ключ. Неговите Python и .NET примери използват Microsoft Entra ID вход с Foundry проекти. Следвайте локалните инструкции за зависимости и настройка на средата, включително Python 3.11+ или .NET 8 SDK или по-нова версия.

### 3. Какво следва?

| Искам да…          | Отиди на…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Започна Урок 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Работя офлайн       | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Настройка на LLM доставчик | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Срещи с други учащи | [Присъедини се към Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Отстраняване на неизправности


| Симптом                                    | Решение                                                           |
|-------------------------------------------|-----------------------------------------------------------------|
| Създаването на контейнер блокира > 10 мин  | **Codespaces ➜ „Rebuild Container“**                            |
| `python: command not found`               | Терминалът не се прикрепи; кликнете **+** ➜ *bash*                    |
| `401 Unauthorized` от OpenAI            | Грешен / изтекъл `OPENAI_API_KEY`                                |
| VS Code показва „Dev container mounting…“ | Обновете таба на браузъра — понякога Codespaces губят връзка       |
| Кернел на notebook липсва                | Меню на notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-базирани системи:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Редактирайте `.env` файла**: Отворете `.env` файла в текстов редактор (напр. VS Code, Notepad++ или друг редактор). Добавете следващите редове, заменяйки плейсхолдерите с вашия действителен Microsoft Foundry Models endpoint и ключ (вижте [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst), за да разберете как да ги вземете):

   > **Забележка:** Използвайте [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) за хоствани модели. [Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) използва Microsoft Entra ID вместо API ключове за модел; следвайте локалната инструкция на урока.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Запазете файла**: Запазете промените и затворете текстовия редактор.

5. **Инсталирайте `python-dotenv`**: Ако все още не сте, трябва да инсталирате пакета `python-dotenv`, за да може вашето приложение на Python да зареди променливите от околната среда от файла `.env`. Можете да го инсталирате с помощта на `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Заредете променливите на околната среда в Python скрипта си**: В Python скрипта използвайте пакета `python-dotenv`, за да заредите променливите от файла `.env`:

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

Това е всичко! Успешно сте създали `.env` файл, добавили сте своите Microsoft Foundry Models идентификационни данни и сте ги заредили във вашето Python приложение.

## Как да стартирате локално на компютъра си

За да стартирате Python примери локално, [инсталирайте Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) и проверете нужните зависимости за вашия урок. Урок 17 изисква Python 3.11+ и собствените си зависимости; .NET алтернативата изисква .NET 8 SDK или по-нова.

След това трябва да клонирате хранилището:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

След като разполагате с всички файлове, може да започнете!

## Незадължителни стъпки

### Инсталиране на Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) е лек инсталатор за инсталация на [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python и няколко пакета.
Conda е пакетен мениджър, който улеснява настройката и превключването между различни Python [**виртуални среди**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) и пакети. Също така помага при инсталация на пакети, които не са достъпни чрез `pip`.

Можете да следвате [ръководството за инсталиране на MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst), за да го настроите.

След инсталацията на Miniconda, трябва да клонирате [хранилището](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ако не сте го направили вече)

След това трябва да създадете виртуална среда. За да го направите с Conda, създайте нов файл за среда (_environment.yml_). Ако следвате инструкциите с Codespaces, създайте този файл в папката `.devcontainer`, т.е. `.devcontainer/environment.yml`.

Попълнете файла със следния код:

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

Ако имате грешки с conda, можете ръчно да инсталирате Microsoft AI Libraries с командата по-долу в терминала.

```
conda install -c microsoft azure-ai-ml
```

Файлът за среда указва нужните зависимости. `<environment-name>` е името, което искате да използвате за вашата Conda среда, а `<python-version>` е версията на Python, която искате. За Урок 17 изберете `3.11` или по-нова и инсталирайте локалните му зависимости, вместо да разчитате само на тази обща среда.

След това, стартирайте следните команди в командния ред/терминала, за да създадете Conda средата си

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Ако имате проблеми, вижте [руководството за Conda среди](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

### Използване на Visual Studio Code с Python разширение

Препоръчваме да използвате [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) с [Python разширението](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) за този курс. Това обаче е препоръка, а не задължително изискване.

> **Забележка**: Отваряйки хранилището на курса в VS Code, може да настроите проекта в контейнер. Това е възможно заради [специалната папка `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) в проекта. Повече за това по-късно.

> **Забележка**: След клониране и отваряне на папката в VS Code, той автоматично ще ви предложи да инсталирате Python разширение.

> **Забележка**: Ако VS Code ви предложи да преотворите хранилището в контейнер, откажете, за да използвате локално инсталирания Python.

### Работа с Jupyter в браузъра

Можете да работите върху проекта и чрез [Jupyter среда](https://jupyter.org?WT.mc_id=academic-105485-koreyst) директно в браузъра. Класическият Jupyter и [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) предлагат удобна разработка с автодовършване, оцветяване на код и други функции.

За да стартирате Jupyter локално, отворете терминал, идете в папката на курса и изпълнете:

```bash
jupyter notebook
```

или

```bash
jupyterhub
```

Това ще стартира Jupyter и в командния ред ще видите URL адреса за достъп.

След като отворите URL, ще видите съдържанието на курса и можете да навигирате до всеки `*.ipynb` файл. Например `08-building-search-applications/python/oai-solution.ipynb`.

### Стартиране в контейнер

Алтернатива на настройката на компютъра или Codespace е да използвате [контейнер](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Специалната папка `.devcontainer` в курса дава възможност на VS Code да настрои проекта в контейнер. Извън Codespaces това изисква инсталация на Docker и включва известна подготовка, затова препоръчваме това само на опитни потребители с контейнери.

Един от най-сигурните начини да пазите API ключовете си в GitHub Codespaces е чрез Secrets в Codespace. Следвайте ръководството за [управление на secrets в Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst), за повече информация.


## Уроци и технически изисквания

Курсът съдържа „Научи“ уроци с обяснения на понятия за Генеративен AI и „Практически“ уроци с примери за код както на **Python**, така и на **TypeScript**, където е възможно.

За кодовите уроци използваме Azure OpenAI в Microsoft Foundry. Трябва ви Azure абонамент и API ключ. Достъпът е отворен — без заявление, така че можете [да създадете Microsoft Foundry ресурс и да разположите модел](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst), за да получите endpoint и ключ.

Всеки урок с код включва и `README.md` файл, където можете да разгледате кода и резултатите без да изпълнявате нищо.

## Използване на Azure OpenAI за първи път

Ако работите с Azure OpenAI услуга за първи път, следвайте ръководството как да [създадете и разположите Azure OpenAI ресурс.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Използване на OpenAI API за първи път

Ако е за първи път с OpenAI API, следвайте ръководството как да [създадете и използвате интерфейса.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Срещнете други учащи

Създадохме канали в официалния [AI Community Discord сървър](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) за срещи с други учащи. Това е чудесен начин да се свържете с предприемачи, разработчици, студенти и всички, които искат да усъвършенстват уменията си в Генеративния AI.

[![Присъедини се към Discord канал](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Екипът на проекта също ще бъде в този Discord сървър, за да помага на учащите.

## Принос

Този курс е проект с отворен код. Ако откриете възможности за подобрение или проблеми, моля създайте [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) или докладвайте [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Екипът ще следи всички приноси. Приносът в open source е страхотен начин да развиете кариерата си в Генеративния AI.

Повечето приноси изискват да се съгласите с Contributor License Agreement (CLA), декларация, че имате право и действително предоставяте права за използване на вашия принос. Повече на [CLA, уебсайт на договор за приносители](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Важно: при превод на текст в това хранилище, моля не използвайте машинен превод. Ще проверяваме преводите чрез общността, затова се записвайте само ако владеете езика добре.

Когато създавате pull request, CLA-бот автоматично ще определи дали трябва да предоставите CLA и ще маркира pull request-а (напр. с етикет, коментар). Просто следвайте инструкциите на бота. Това се прави веднъж за всички хранилища, използващи нашия CLA.

Този проект прилага [Кодекса на поведение на Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). За повече информация прочетете ЧЗВ за Кодекса на поведение или се свържете с [Email opencode](mailto:opencode@microsoft.com) при въпроси или коментари.

## Нека започнем

След като приключихте нужните стъпки, нека започнем с [въведение в Генеративния AI и LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->