# Първи стъпки с този курс

Много се радваме, че започвате този курс, и нямаме търпение да видим какво ще ви вдъхнови да създадете с генеративен ИИ!

За да ви помогнем да постигнете успех, на тази страница са описани стъпките за настройка, техническите изисквания и къде да потърсите помощ при нужда.

## Стъпки за настройка

За да започнете курса, трябва да изпълните следните стъпки.

### 1. Разклонирайте това хранилище

[Разклонирайте цялото това хранилище](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) към собствения си акаунт в GitHub, за да можете да променяте кода и да изпълнявате задачите. Можете също да [дадете звезда на (🌟) това хранилище](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) за да намирате по-лесно него и свързаните с него хранилища.

### 2. Създайте Codespace

За да избегнете проблеми със зависимостите при изпълнение на кода, препоръчваме да преминете курса в [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Във вашето разклонение: **Code -> Codespaces -> New on main**

![Диалогов прозорец с бутони за създаване на codespace](../../../translated_images/bg/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Добавете тайна за примерите с OpenAI

1. ⚙️ Икона на зъбно колело -> Командна палета-> Codespaces : Управление на тайните за потребителя -> Добавяне на нова тайна.
2. Име OPENAI_API_KEY, поставете ключа си и натиснете Save.

За [Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), пропуснете тази стъпка за API ключа. В примерите с Python и .NET се използва влизане с Microsoft Entra ID и проект Foundry. Следвайте специфичните за урока инструкции за настройка на зависимостите и средата, включително Python 3.12 или по-нова версия (препоръчва се 3.14.11) или .NET 8 SDK или по-нова версия.

### 3. Какво следва?

| Искам да…          | Отидете на…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Започнете урок 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Работете офлайн        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Настройте доставчик на LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Запознайте се с други обучаеми | [Присъединете се към нашия Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Отстраняване на неизправности


| Симптом                                   | Решение                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Създаването на контейнера е блокирало > 10 мин            | **Codespaces ➜ „Създаване на контейнера отново“”**                            |
| `python: command not found`               | Терминалът не се е свързал; щракнете върху **+** ➜ *bash*                    |
| `401 Unauthorized` от OpenAI            | Грешен / с изтекъл срок `OPENAI_API_KEY`                                |
| Във VS Code се показва „Монтиране на контейнера за разработка…“   | Обновете раздела на браузъра — понякога Codespaces губи връзката   |
| Липсва ядро на бележника                   | Меню на бележника ➜ **Ядро ▸ Избор на ядро ▸ Python 3**           |

   Системи, базирани на Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Редактирайте `.env` файла**: Отворете `.env` файла в текстов редактор (например VS Code, Notepad++ или друг редактор). Добавете следните редове във файла и заменете заместителите с адреса на крайна точка и ключа за Microsoft Foundry Models (вижте [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) как да ги получите):

   > **Забележка:** Използвайте [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) за хоствани модели. [Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) използва Microsoft Entra ID вместо API ключове за модели; следвайте инструкциите за настройка в самия урок.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Запазете файла**: Запазете промените и затворете текстовия редактор.

5. **Инсталирайте `python-dotenv`**: Ако все още не сте го направили, ще трябва да инсталирате `python-dotenv` пакета, за да заредите променливите на средата от `.env` файла в приложението си на Python. Можете да го инсталирате чрез `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Зареждане на променливите на средата във вашия скрипт на Python**: В скрипта си на Python използвайте `python-dotenv` пакета, за да заредите променливите на средата от `.env` файла:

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

Готово! Успешно създадохте `.env` файл, добавихте идентификационните данни за Microsoft Foundry Models и ги заредихте в приложението си на Python.

## Как да стартирате локално на компютъра си

За да стартирате примерите с Python локално, [инсталирайте Python 3.14.11](https://www.python.org/downloads/release/python-31411/) и следвайте [ръководството за локална настройка](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Минималното изискване за курса е Python 3.12. Урок 17 има собствени зависимости; алтернативата с .NET изисква .NET 8 SDK или по-нова версия.

След това, за да използвате хранилището, трябва да го клонирате:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

След като изтеглите всичко, можете да започнете!

## Незадължителни стъпки

### Инсталиране на Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) е олекотен инсталатор за инсталиране на [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, както и няколко пакета.
Самата Conda е мениджър на пакети, който улеснява настройването и превключването между различни среди на Python [**виртуални**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) и пакети. Тя е полезна и за инсталирането на пакети, които не са налични чрез `pip`.

Можете да следвате [ръководството за инсталиране на Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) за настройката ѝ.

След като инсталирате Miniconda, трябва да клонирате [хранилището](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ако още не сте го направили)

Използвайте предоставения `.devcontainer/environment.yml` файл. Той избира най-новата версия на Python
от серията 3.14, налична в канала на Conda `defaults` :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Версиите на Conda може да излизат със закъснение спрямо Python.org. За да използвате точно Python 3.14.11,
следвайте инструкциите за инсталиране на Python от [ръководството за локална настройка](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
За урок със собствен файл с изисквания създайте отделна среда и
инсталирайте изискванията в нея, вместо да смесвате набори от SDK.

След това можете да създадете средата си Conda, като изпълните командите по-долу в командния ред на/терминала

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Вижте [ръководството за среди Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ако срещнете проблеми.

### Използване на Visual Studio Code с разширението за поддръжка на Python

Препоръчваме да използвате редактора [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) с инсталирано [разширение за поддръжка на Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) за този курс. Това обаче е само препоръка, а не задължително изискване

> **Забележка**: Когато отворите хранилището на курса във VS Code, можете да настроите проекта в контейнер. Това е възможно благодарение на [специалната `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) директория в хранилището на курса. Повече за това по-нататък.

> **Забележка**: След като клонирате и отворите директорията във VS Code, програмата автоматично ще предложи да инсталирате разширение за поддръжка на Python.

> **Забележка**: Ако VS Code предложи да отворите отново хранилището в контейнер, откажете, за да използвате локално инсталираната версия на Python.

### Използване на Jupyter в браузъра

Можете също да работите по проекта чрез [средата Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) директно в браузъра си. Както класическият Jupyter, така и [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) предлагат доста удобна среда за разработка с функции като автоматично довършване, оцветяване на кода и др.

За да стартирате Jupyter локално, отворете терминала/или командния ред, отидете до директорията на курса и изпълнете:

```bash
jupyter notebook
```

или

```bash
jupyterhub
```

Това ще стартира екземпляр на Jupyter и в прозореца на командния ред ще се покаже URL адресът за достъп до него.

Когато отворите URL адреса, ще видите структурата на курса и ще можете да отворите всеки `*.ipynb` файл. Например, `08-building-search-applications/python/oai-solution.ipynb`.

### Работа в контейнер

Вместо да настройвате всичко на компютъра си или в Codespace, можете да използвате [контейнер](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Специалната `.devcontainer` папка в хранилището на курса позволява на VS Code да настрои проекта в контейнер. Извън Codespaces за целта трябва да инсталирате Docker и, честно казано, това изисква известни усилия, затова го препоръчваме само на хора с опит в работата с контейнери.

Един от най-добрите начини да защитите API ключовете си, когато използвате GitHub Codespaces, е чрез Codespace Secrets. Прочетете [ръководството за управление на тайните в Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) за да научите повече.


## Уроци и технически изисквания

В курса има уроци „Научи“, които обясняват концепциите на генеративния ИИ, и уроци „Създай“ с практически примери за код както на **Python** и **TypeScript** където е възможно.

В уроците по програмиране използваме Azure OpenAI в Microsoft Foundry. Ще ви трябва абонамент за Azure и API ключ. Достъпът е отворен — не е необходимо да подавате заявление — затова можете да [създадете ресурс Microsoft Foundry и да внедрите модел](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) за да получите адреса на крайната точка и ключа си.

Всеки урок по програмиране включва и `README.md` файл, в който можете да разгледате кода и резултатите, без да изпълнявате нищо.

## Използване на услугата Azure OpenAI за първи път

Ако използвате услугата Azure OpenAI за първи път, следвайте това ръководство, за да [създадете и внедрите ресурс на услугата Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Използване на OpenAI API за първи път

Ако използвате OpenAI API за първи път, следвайте ръководството, за да [създадете и използвате интерфейса.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Запознайте се с други обучаеми

Създадохме канали в официалния ни [Discord сървър на AI Community](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) за срещи с други обучаеми. Това е чудесен начин да създадете контакти с предприемачи, създатели, студенти и всички, които искат да развият уменията си в областта на генеративния ИИ.

[![Присъединете се към Discord канала](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Екипът на проекта също ще бъде в този Discord сървър, за да помага на обучаемите.

## Принос към проекта

Този курс е проект с отворен код. Ако забележите проблеми или възможности за подобрение, моля, създайте [заявка за изтегляне](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) или подайте [проблем в GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Екипът на проекта ще следи всички приноси. Участието в проекти с отворен код е чудесен начин да развиете кариерата си в областта на генеративния ИИ.

За повечето приноси трябва да се съгласите с лицензионното споразумение за сътрудници (CLA) и да заявите, че имате право да предоставите и действително предоставяте правата за използване на приноса си. За подробности посетете [уебсайта за CLA, лицензионното споразумение за сътрудници](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Важно: когато превеждате текст в това хранилище, не използвайте машинен превод. Общността ще проверява преводите, затова се включвайте само за езици, които владеете добре.

Когато изпратите заявка за изтегляне, CLA-bot автоматично ще определи дали трябва да предоставите CLA и ще обозначи заявката по подходящ начин (напр. етикет, коментар). Просто следвайте инструкциите на бота. Трябва да направите това само веднъж за всички хранилища, които използват нашата CLA.

Този проект е приел [Правила за поведение при проекти с отворен код на Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). За повече информация прочетете често задаваните въпроси за правилата за поведение или се свържете с [имейл адреса opencode](mailto:opencode@microsoft.com) при допълнителни въпроси или коментари.

## Да започваме

След като изпълнихте необходимите стъпки за курса, нека започнем с [въведение в генеративния ИИ и LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->