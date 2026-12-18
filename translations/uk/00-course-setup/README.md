# Початок роботи з цим курсом

Ми дуже раді, що ви починаєте цей курс, і з нетерпінням чекаємо, що надихне вас створити за допомогою генеративного ШІ!

Щоб допомогти вам досягти успіху, на цій сторінці описано етапи налаштування, технічні вимоги та способи отримати допомогу, якщо вона знадобиться.

## Етапи налаштування

Щоб розпочати цей курс, виконайте наведені нижче дії.

### 1. Створіть форк цього репозиторію

[Створіть форк усього репозиторію](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) у своєму обліковому записі GitHub, щоб мати змогу змінювати код і виконувати завдання. Також можна [поставити зірочку (🌟) цьому репозиторію](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) — так його та пов’язані репозиторії буде легше знайти.

### 2. Створіть codespace

Щоб уникнути проблем із залежностями під час запуску коду, рекомендуємо проходити цей курс у [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

У своєму форку виберіть: **Code -> Codespaces -> New on main**

![Діалогове вікно з кнопками для створення codespace](../../../translated_images/uk/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Додайте секрет для прикладів OpenAI

1. ⚙️ Значок шестерні -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Name OPENAI_API_KEY, вставте свій ключ і натисніть Save.

Для [уроку 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)пропустіть цей крок із ключем API. У прикладах Python і .NET використовується вхід за допомогою Microsoft Entra ID і проєкту Foundry. Виконайте власні для цього уроку інструкції з налаштування залежностей і середовища, зокрема встановіть Python 3.12 або новішої версії (рекомендовано 3.14.11) або .NET 8 SDK чи новішої версії.

### 3. Що далі?

| Я хочу…          | Перейти до…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Розпочати урок 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Працювати офлайн        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Налаштувати постачальника LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Познайомитися з іншими учасниками | [Приєднатися до нашого Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Усунення несправностей


| Проблема                                   | Вирішення                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Збирання контейнера зависло > 10 хв            | **Codespaces ➜ «Rebuild Container»”**                            |
| `python: command not found`               | Термінал не підключився; натисніть **+** ➜ *bash*                    |
| `401 Unauthorized` з OpenAI            | Неправильний / прострочений `OPENAI_API_KEY`                                |
| У VS Code відображається «Dev container mounting…»   | Оновіть вкладку браузера — іноді Codespaces втрачає з’єднання   |
| Відсутнє ядро Notebook                   | Меню Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Системи на основі Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Відредагуйте `.env` файл**: Відкрийте `.env` файл у текстовому редакторі (наприклад, VS Code, Notepad++ або будь-якому іншому редакторі). Додайте до файлу наведені нижче рядки, замінивши заповнювачі на адресу кінцевої точки та ключ Microsoft Foundry Models (див. [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) щоб дізнатися, як їх отримати):

   > **Примітка:** Використовуйте [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) для розміщених моделей. [Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) використовує Microsoft Entra ID замість ключів API моделей; дотримуйтеся інструкцій із налаштування в самому уроці.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Збережіть файл**: Збережіть зміни та закрийте текстовий редактор.

5. **Установіть `python-dotenv`**: Якщо ви ще цього не зробили, потрібно встановити `python-dotenv` пакет для завантаження змінних середовища з `.env` файлу у вашу програму Python. Його можна встановити за допомогою `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Завантаження змінних середовища у скрипті Python**: У скрипті Python скористайтеся `python-dotenv` пакетом, щоб завантажити змінні середовища з `.env` файлу:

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

Ось і все! Ви успішно створили `.env` файл, додали облікові дані Microsoft Foundry Models і завантажили їх у свою програму Python.

## Як запустити локально на комп’ютері

Щоб запускати приклади Python локально, [установіть Python 3.14.11](https://www.python.org/downloads/release/python-31411/) і дотримуйтеся [посібника з локального налаштування](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Мінімальна версія Python для курсу — 3.12. Для уроку 17 потрібні окремі залежності; для його варіанта на .NET потрібен .NET 8 SDK або новішої версії.

Потім, щоб використовувати репозиторій, потрібно клонувати його:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Після того як ви клонували репозиторій, можна починати!

## Необов’язкові кроки

### Встановлення Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) — це полегшений інсталятор для встановлення [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python та кількох пакетів.
Conda — це система керування пакетами, яка спрощує налаштування та перемикання між різними середовищами Python [**і пакетами**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Вона також корисна для встановлення пакетів, недоступних через `pip`.

Щоб налаштувати Miniconda, дотримуйтеся [посібника зі встановлення MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) .

Після встановлення Miniconda потрібно клонувати [репозиторій](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (якщо ви ще цього не зробили)

Використовуйте наданий `.devcontainer/environment.yml` файл. Він вибирає найновішу версію Python
3.14, доступну в каналі Conda `defaults` :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Випуски Conda можуть з’являтися із затримкою порівняно з Python.org. Щоб використовувати саме Python 3.14.11,
дотримуйтеся інструкцій щодо нативного Python у [посібнику з локального налаштування](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Для уроку з окремим файлом вимог створіть окреме середовище та
встановіть у нього відповідні залежності, не змішуючи стеки SDK.

Після цього можна створити середовище Conda, виконавши наведені нижче команди в командному рядку/терміналі

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Якщо виникнуть проблеми, перегляньте [посібник із середовищ Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Використання Visual Studio Code із розширенням для підтримки Python

Для цього курсу рекомендуємо використовувати редактор [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) із установленим [розширенням для підтримки Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Однак це лише рекомендація, а не обов’язкова вимога

> **Примітка**: Відкривши репозиторій курсу у VS Code, ви можете налаштувати проєкт у контейнері. Це можливо завдяки [спеціальному `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) каталогу в репозиторії курсу. Докладніше про це — далі.

> **Примітка**: Коли ви клонуєте та відкриєте каталог у VS Code, програма автоматично запропонує встановити розширення для підтримки Python.

> **Примітка**: Якщо VS Code запропонує повторно відкрити репозиторій у контейнері, відхиліть цю пропозицію, щоб використовувати локально встановлену версію Python.

### Використання Jupyter у браузері

Також можна працювати над проєктом у середовищі [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) безпосередньо у браузері. І класичний Jupyter, і [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) пропонують зручне середовище розробки з такими функціями, як автодоповнення, підсвічування коду тощо.

Щоб запустити Jupyter локально, відкрийте термінал/командного рядка, перейдіть до каталогу курсу та виконайте:

```bash
jupyter notebook
```

або

```bash
jupyterhub
```

Буде запущено екземпляр Jupyter, а URL-адреса для доступу до нього з’явиться у вікні командного рядка.

Перейшовши за URL-адресою, ви побачите план курсу та зможете перейти до будь-якого `*.ipynb` файлу. Наприклад, `08-building-search-applications/python/oai-solution.ipynb`.

### Запуск у контейнері

Альтернативою налаштуванню всього на комп’ютері чи в Codespace є використання [контейнера](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Спеціальний `.devcontainer` каталог у репозиторії курсу дає змогу VS Code налаштувати проєкт у контейнері. Якщо ви працюєте не в Codespaces, потрібно буде встановити Docker. Відверто кажучи, це потребує певних зусиль, тому рекомендуємо цей варіант лише тим, хто має досвід роботи з контейнерами.

Один із найкращих способів захистити ключі API під час використання GitHub Codespaces — скористатися секретами Codespace. Докладніше читайте в [посібнику з керування секретами Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Уроки й технічні вимоги

У курсі є уроки «Навчання», присвячені концепціям генеративного ШІ, та уроки «Створення» з практичними прикладами коду мовами **Python** і **TypeScript** де це можливо.

Для уроків із програмування ми використовуємо Azure OpenAI у Microsoft Foundry. Вам знадобляться підписка Azure та ключ API. Доступ відкритий — подавати заявку не потрібно, тож ви можете [створити ресурс Microsoft Foundry і розгорнути модель](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) щоб отримати адресу кінцевої точки та ключ.

Кожен урок із програмування також містить `README.md` файл, у якому можна переглянути код і результати, не запускаючи нічого.

## Перше використання служби Azure OpenAI

Якщо ви вперше працюєте зі службою Azure OpenAI, дотримуйтеся цього посібника, щоб [створити й розгорнути ресурс служби Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Перше використання API OpenAI

Якщо ви вперше працюєте з API OpenAI, дотримуйтеся посібника, щоб [створити інтерфейс і користуватися ним.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Познайомтеся з іншими учасниками

Ми створили канали на нашому офіційному сервері [AI Community у Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) для знайомства з іншими учасниками. Це чудова нагода поспілкуватися з однодумцями — підприємцями, розробниками, студентами та всіма, хто хоче поглибити свої знання з генеративного ШІ.

[![Приєднатися до каналу Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Команда проєкту також буде на цьому сервері Discord, щоб допомагати учасникам курсу.

## Долучайтеся

Цей курс — проєкт із відкритим кодом. Якщо ви помітили, що можна покращити, або виявили проблему, створіть [запит на злиття](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) або повідомте про [проблему на GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Команда проєкту відстежуватиме всі внески. Участь у проєктах із відкритим кодом — чудовий спосіб побудувати кар’єру в галузі генеративного ШІ.

Для більшості внесків потрібно погодитися з Ліцензійною угодою учасника (CLA) , у якій зазначається, що ви маєте право надати нам і справді надаєте права на використання свого внеску. Докладніше див. [на вебсайті CLA — Ліцензійної угоди учасника](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Важливо: перекладаючи текст у цьому репозиторії, не використовуйте машинний переклад. Ми перевірятимемо переклади за допомогою спільноти, тому долучайтеся до перекладу лише мовами, якими добре володієте.

Коли ви надішлете запит на злиття, бот CLA автоматично визначить, чи потрібно вам надати CLA, і відповідно позначить запит на злиття (наприклад, міткою чи коментарем). Просто виконайте вказівки бота. Це потрібно буде зробити лише один раз для всіх репозиторіїв, що використовують нашу CLA.

У цьому проєкті прийнято [Кодекс поведінки Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Докладнішу інформацію можна знайти в розділі поширених запитань про Кодекс поведінки або отримати, звернувшись за адресою [Email opencode](mailto:opencode@microsoft.com) із додатковими запитаннями чи коментарями.

## Почнімо

Тепер, коли ви виконали необхідні кроки для проходження курсу, почнімо з [вступу до генеративного ШІ та LLM.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->