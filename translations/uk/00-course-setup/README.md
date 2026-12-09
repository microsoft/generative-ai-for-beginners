# Початок роботи з цим курсом

Ми дуже раді, що ви починаєте цей курс і побачите, що вас надихне створити за допомогою генеративного ШІ!

Щоб допомогти вам досягти успіху, на цій сторінці наведено кроки налаштування, технічні вимоги та інформацію про те, де отримати допомогу за потреби.

## Кроки налаштування

Щоб почати проходити цей курс, виконайте наведені нижче кроки.

### 1. Створіть форк цього репозиторію

[Створіть форк усього цього репозиторію](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) у власному обліковому записі GitHub, щоб мати змогу змінювати код і виконувати завдання. Також можна [поставити зірочку (🌟) цьому репозиторію](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) щоб легше знаходити його та пов’язані репозиторії.

### 2. Створіть codespace

Щоб уникнути проблем із залежностями під час запуску коду, рекомендуємо проходити цей курс у [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

У своєму форку: **Code —> Codespaces —> New on main**

![Діалогове вікно з кнопками для створення codespace](../../../translated_images/uk/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Додайте секрет для прикладів OpenAI

1. ⚙️ Значок шестерні —> Палітра команд —> Codespaces : Manage user secret —> Додайте новий секрет.
2. Ім’я OPENAI_API_KEY, вставте ключ і натисніть «Зберегти».

Для [уроку 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), пропустіть цей крок із ключем API. У прикладах Python і .NET використовується вхід через Microsoft Entra ID із проєктом Foundry. Виконайте власні вказівки уроку щодо залежностей і налаштування середовища, зокрема встановіть Python 3.11+ або .NET 8 SDK чи новішу версію.

### 3. Що далі?

| Я хочу…          | Перейти до…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Почати урок 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Працювати офлайн        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Налаштувати постачальника LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Познайомитися з іншими учасниками | [Приєднатися до нашого Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Усунення несправностей


| Проблема                                   | Рішення                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Збирання контейнера зависло > 10 хв            | **Codespaces ➜ «Перебудувати контейнер”**                            |
| `python: command not found`               | Термінал не під’єднався; натисніть **+** ➜ *bash*                    |
| `401 Unauthorized` від OpenAI            | Неправильний / термін дії минув `OPENAI_API_KEY`                                |
| У VS Code відображається «Монтування контейнера розробки…»   | Оновіть вкладку браузера — іноді Codespaces втрачає з’єднання   |
| Ядро ноутбука відсутнє                   | Меню Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Системи на базі Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Відредагуйте `.env` файл**: Відкрийте `.env` файл у текстовому редакторі (наприклад, VS Code, Notepad++ або будь-якому іншому редакторі). Додайте до файлу наведені нижче рядки, замінивши заповнювачі на адресу й ключ вашої моделі Microsoft Foundry Models (див. [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) інформацію про те, як їх отримати):

   > **Примітка:** Використовуйте [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) для розміщених моделей. [Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) використовує Microsoft Entra ID замість ключів API моделей; дотримуйтеся інструкцій із налаштування в самому уроці.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Збережіть файл**: Збережіть зміни та закрийте текстовий редактор.

5. **Встановіть `python-dotenv`**: Якщо ви ще цього не зробили, потрібно встановити пакет `python-dotenv` для завантаження змінних середовища з файлу `.env` у ваш застосунок Python. Його можна встановити за допомогою `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Завантаження змінних середовища у скрипті Python**: У скрипті Python використовуйте пакет `python-dotenv` для завантаження змінних середовища з файлу `.env` :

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

Ось і все! Ви успішно створили `.env` файл, додали облікові дані Microsoft Foundry Models і завантажили їх у свій застосунок Python.

## Як запустити локально на комп’ютері

Щоб запускати приклади Python локально, [встановіть Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) і перевірте вимоги для свого уроку. Для уроку 17 потрібен Python 3.11+ і власні залежності; як альтернатива для .NET потрібен .NET 8 SDK або новіша версія.

Щоб скористатися репозиторієм, спочатку клонуйте його:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Коли все буде отримано, можна починати!

## Додаткові кроки

### Встановлення Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) — це легкий інсталятор для встановлення [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python і кількох пакетів.
Conda — це менеджер пакетів, який спрощує налаштування та перемикання між різними середовищами Python [**і пакетами. Він також зручний для встановлення пакетів, недоступних через**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Conda сам по собі — це менеджер пакетів, який спрощує налаштування та перемикання між різними середовищами Python і пакетами. Він також зручний для встановлення пакетів, недоступних через `pip`.

Щоб налаштувати Miniconda, скористайтеся [інструкцією зі встановлення MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) .

Після встановлення Miniconda клонуйте [репозиторій](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (, якщо ви ще цього не зробили)

Далі потрібно створити віртуальне середовище. Для цього в Conda створіть файл середовища (_environment.yml_). Якщо ви працюєте в Codespaces, створіть його в каталозі `.devcontainer` , отже `.devcontainer/environment.yml`.

Заповніть файл середовища наведеним нижче фрагментом:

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

Якщо під час використання conda виникають помилки, бібліотеки Microsoft AI можна встановити вручну за допомогою наведеної нижче команди в терміналі.

```
conda install -c microsoft azure-ai-ml
```

У файлі середовища вказані потрібні нам залежності. `<environment-name>` — це назва, яку ви хочете використовувати для середовища Conda, а `<python-version>` — це версія Python, яку ви хочете використовувати. Для уроку 17 виберіть `3.11` або новішу версію та встановіть залежності, зазначені в самому уроці; не покладайтеся лише на це загальне середовище.

Після цього створіть середовище Conda, виконавши наведені нижче команди в командному рядку/термінала

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Якщо виникнуть проблеми, див. [інструкцію щодо середовищ Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Використання Visual Studio Code з розширенням для Python

Рекомендуємо використовувати редактор [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) із встановленим [розширенням для Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) для цього курсу. Однак це лише рекомендація, а не обов’язкова вимога

> **Примітка**: Якщо відкрити репозиторій курсу у VS Code, можна налаштувати проєкт у контейнері. Це можливо завдяки [спеціальному `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) каталогу в репозиторії курсу. Докладніше про це — далі.

> **Примітка**: Коли ви клонуєте й відкриєте каталог у VS Code, програма автоматично запропонує встановити розширення для Python.

> **Примітка**: Якщо VS Code запропонує повторно відкрити репозиторій у контейнері, відхиліть цю пропозицію, щоб використовувати локально встановлену версію Python.

### Використання Jupyter у браузері

Ви також можете працювати над проєктом у середовищі [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) прямо у браузері. І класичний Jupyter, і [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) надають зручне середовище розробки з такими функціями, як автозавершення, підсвічування коду тощо.

Щоб запустити Jupyter локально, відкрийте термінал/командного рядка, перейдіть до каталогу курсу й виконайте:

```bash
jupyter notebook
```

або

```bash
jupyterhub
```

Запуститься екземпляр Jupyter, а URL-адреса для доступу до нього відобразиться у вікні командного рядка.

Перейшовши за URL-адресою, ви побачите структуру курсу й зможете перейти до будь-якого `*.ipynb` файлу. Наприклад, `08-building-search-applications/python/oai-solution.ipynb`.

### Запуск у контейнері

Замість налаштування всього на комп’ютері чи в Codespace можна скористатися [контейнером](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Спеціальна `.devcontainer` папка в репозиторії курсу дає змогу VS Code налаштувати проєкт у контейнері. Для роботи поза Codespaces потрібно буде встановити Docker, а це, відверто кажучи, потребує певних зусиль. Тому ми рекомендуємо цей варіант лише тим, хто має досвід роботи з контейнерами.

Один із найкращих способів захистити ключі API під час використання GitHub Codespaces — зберігати їх у секретах Codespaces. Докладніше читайте в [інструкції з керування секретами Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Уроки й технічні вимоги

У курсі є уроки «Навчання», які пояснюють поняття генеративного ШІ, та уроки «Практика» з практичними прикладами коду мовами **Python** і **TypeScript** там, де це можливо.

У практичних уроках ми використовуємо Azure OpenAI у Microsoft Foundry. Вам знадобляться підписка Azure і ключ API. Доступ відкритий — заявку подавати не потрібно, тож ви можете [створити ресурс Microsoft Foundry і розгорнути модель](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) щоб отримати адресу й ключ.

Кожен практичний урок також містить `README.md` файл, у якому можна переглянути код і результати, нічого не запускаючи.

## Перше використання служби Azure OpenAI

Якщо ви вперше працюєте зі службою Azure OpenAI, дотримуйтеся цієї інструкції, щоб [створити й розгорнути ресурс служби Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Перше використання API OpenAI

Якщо ви вперше працюєте з API OpenAI, скористайтеся інструкцією про те, як [створити інтерфейс і користуватися ним.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Познайомтеся з іншими учасниками

Ми створили канали на нашому офіційному сервері [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) для знайомства з іншими учасниками. Це чудова нагода налагодити зв’язки з однодумцями: підприємцями, розробниками, студентами й усіма, хто прагне розвиватися у сфері генеративного ШІ.

[![Приєднатися до каналу Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Команда проєкту також буде на цьому сервері Discord, щоб допомагати учасникам.

## Долучайтеся

Цей курс — проєкт із відкритим кодом. Якщо ви помітили, що можна покращити, або знайшли проблему, створіть [запит на злиття](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) або повідомте про [проблему на GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Команда проєкту стежитиме за всіма внесками. Участь у проєктах із відкритим кодом — чудовий спосіб розвивати кар’єру у сфері генеративного ШІ.

Для більшості внесків потрібно погодитися з Ліцензійною угодою учасника (CLA) і підтвердити, що ви маєте право надати нам права на використання вашого внеску та справді надаєте їх. Докладніше див. [вебсайт CLA — Ліцензійної угоди учасника](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Важливо: перекладаючи текст у цьому репозиторії, не використовуйте машинний переклад. Ми перевірятимемо переклади разом зі спільнотою, тож долучайтеся до перекладу лише тими мовами, якими добре володієте.

Коли ви надішлете запит на злиття, бот CLA автоматично визначить, чи потрібно вам надати CLA, і відповідно позначить запит (наприклад, міткою чи коментарем). Просто виконайте вказівки бота. Це потрібно зробити лише один раз для всіх репозиторіїв, які використовують нашу CLA.

Цей проєкт дотримується [Кодексу поведінки Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Докладніше читайте у розділі поширених запитань про Кодекс поведінки або пишіть на адресу [Email opencode](mailto:opencode@microsoft.com) якщо маєте додаткові запитання чи коментарі.

## Почнімо

Тепер, коли ви виконали необхідні кроки для проходження курсу, почнімо з [вступу до генеративного ШІ та LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->