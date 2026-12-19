# Початок роботи з цим курсом

Ми дуже раді, що ви починаєте цей курс, і хочемо побачити, що надихне вас створити за допомогою генеративного ШІ!

Щоб допомогти вам досягти успіху, на цій сторінці описано етапи налаштування, технічні вимоги та способи отримати допомогу за потреби.

## Етапи налаштування

Щоб почати проходити цей курс, потрібно виконати наведені нижче кроки.

Спершу оберіть, де працюватиме ваша **модель** Запуск Python на ноутбуці не
переводить урок в автономний режим автоматично: хмарні приклади й далі надсилають запити до
налаштованого для них постачальника. Перш ніж вибирати модель або оплачувати розгортання, перегляньте [посібник із постачальників і життєвого циклу](./03-providers.md?WT.mc_id=academic-105485-koreyst)
.

| Ваша мета | З чого почати |
| --- | --- |
| Використовувати хмарні моделі Microsoft Foundry | Дотримуйтеся [інструкцій із налаштування хмарного постачальника](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Для кожної моделі потрібні розгортання, дозволений спосіб автентифікації та перевірка життєвого циклу. |
| Використовувати ресурс Foundry з вимкненими ключами API | Скористайтеся [прикладом Python без ключа з уроку 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) або власними інструкціями з налаштування уроку 17. Інші приклади, у яких використовуються ключі, потрібно адаптувати; сам вхід через CLI не змінює спосіб автентифікації. |
| Переглянути завантажену модель на власному пристрої | Дотримуйтеся [інструкцій із діагностики тексту у Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Це необов’язкова попередня перевірка, а не заміна хмарних лабораторних робіт, схвалена на шість місяців. Запускайте її безпосередньо, поза Codespaces. |

### 1. Створіть форк цього репозиторію

[Створіть форк усього цього репозиторію](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) у своєму обліковому записі GitHub, щоб мати змогу змінювати код і виконувати завдання. Також можна [поставити зірочку (🌟) цьому репозиторію](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) , щоб легше знаходити його та пов’язані репозиторії.

### 2. Створіть codespace

Щоб уникнути проблем із залежностями під час запуску коду, рекомендуємо проходити цей курс у [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

У своєму форку виберіть: **Code —> Codespaces —> New on main**

![Діалогове вікно з кнопками для створення codespace](../../../translated_images/uk/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Додайте секрет для прикладів OpenAI

1. ⚙️ Значок шестерні —> Палітра команд —> Codespaces : Manage user secret —> Додати новий секрет.
2. Назва OPENAI_API_KEY, вставте ключ і натисніть Save.

Для [уроку 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)пропустіть цей крок із ключем API. У його прикладах Python і .NET використовується вхід за допомогою Microsoft Entra ID із проєктом Foundry. Дотримуйтеся власних інструкцій уроку щодо залежностей і налаштування середовища, зокрема Python 3.12+ (рекомендовано 3.14.11) або .NET 8 SDK чи новішої версії.

### 3. Що далі?

| Я хочу…          | Перейти до…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Почати урок 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Працювати автономно        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Налаштувати постачальника LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Познайомитися з іншими учнями | [Приєднатися до нашого Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Усунення несправностей


| Проблема                                   | Вирішення                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Збирання контейнера зависло > 10 хв            | **Codespaces ➜ «Перебудувати контейнер»”**                            |
| `python: command not found`               | Термінал не під’єднався; натисніть **+** ➜ *bash*                    |
| `401 Unauthorized` від OpenAI            | Неправильний / прострочений `OPENAI_API_KEY`                                |
| У VS Code відображається «Монтування контейнера розробки…»   | Оновіть вкладку браузера — Codespaces іноді втрачає з’єднання   |
| Ядро ноутбука відсутнє                   | Меню ноутбука ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Системи на основі Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Змініть `.env` файл**: Відкрийте `.env` файл у текстовому редакторі (наприклад, VS Code, Notepad++ чи будь-якому іншому редакторі). Додайте до файлу наведені нижче рядки, замінивши заповнювачі на фактичні кінцеву точку й ключ Microsoft Foundry Models (див. [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) інструкції, як їх отримати):

   > **Примітка:** Використовуйте [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) для розміщених моделей. [Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) використовує Microsoft Entra ID замість ключів API моделі; дотримуйтеся інструкцій із налаштування в самому уроці.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Збережіть файл**: Збережіть зміни та закрийте текстовий редактор.

5. **Установіть `python-dotenv`**: Якщо ви ще цього не зробили, потрібно встановити `python-dotenv` пакет для завантаження змінних середовища з `.env` файлу до вашої програми Python. Його можна встановити за допомогою `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Завантажте змінні середовища у скрипт Python**: У скрипті Python скористайтеся `python-dotenv` пакетом, щоб завантажити змінні середовища з `.env` файлу:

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

Щоб запускати приклади Python локально, [установіть Python 3.14.11](https://www.python.org/downloads/release/python-31411/) і дотримуйтеся [інструкцій із локального налаштування](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 — мінімальна версія для курсу. Урок 17 має власні залежності; для його альтернативного варіанта на .NET потрібна версія .NET 8 SDK або новіша.

Щоб скористатися репозиторієм, потрібно його клонувати:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Після клонування всіх файлів можна починати!

## Необов’язкові кроки

### Встановлення Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) — це легкий інсталятор для встановлення [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python і кількох пакетів.
Conda — це менеджер пакетів, який спрощує налаштування та перемикання між різними [**віртуальними середовищами**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) й пакетами. Він також стане у пригоді для встановлення пакетів, недоступних через `pip`.

Щоб налаштувати Miniconda, скористайтеся [інструкціями зі встановлення MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) .

Після встановлення Miniconda потрібно клонувати [репозиторій](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (, якщо ви ще цього не зробили)

Скористайтеся наданим `.devcontainer/environment.yml` файлом. Він вибирає найновішу версію Python
3.14, доступну в каналі `defaults` Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Випуски Conda можуть виходити із затримкою порівняно з Python.org. Щоб використовувати саме Python 3.14.11,
дотримуйтеся інструкцій щодо нативного встановлення Python у [посібнику з локального налаштування](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Для уроку з окремим файлом вимог створіть окреме середовище та
встановіть у нього ці вимоги, не змішуючи стеки SDK.

Після цього можна створити середовище Conda, виконавши наведені нижче команди в командному рядку/термінала

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Якщо виникнуть проблеми, дивіться [посібник із середовищ Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Використання Visual Studio Code з розширенням для Python

Для цього курсу рекомендуємо використовувати редактор [Visual Studio Code ((VS Code))](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) з установленим [розширенням для підтримки Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Однак це лише рекомендація, а не обов’язкова вимога

> **Примітка**: Відкривши репозиторій курсу у VS Code, ви зможете налаштувати проєкт у контейнері. Це можливо завдяки [спеціальному `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) каталогу в репозиторії курсу. Докладніше про це — далі.

> **Примітка**: Коли ви клонуєте й відкриєте каталог у VS Code, програма автоматично запропонує встановити розширення для підтримки Python.

> **Примітка**: Якщо VS Code запропонує повторно відкрити репозиторій у контейнері, відхиліть цю пропозицію, щоб використовувати локально встановлену версію Python.

### Використання Jupyter у браузері

Також можна працювати над проєктом у середовищі [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) просто у браузері. І класичний Jupyter, і [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) забезпечують зручне середовище розробки з такими функціями, як автозавершення, підсвічування коду тощо.

Щоб запустити Jupyter локально, відкрийте термінал/, перейдіть до каталогу курсу та виконайте команду:

```bash
jupyter notebook
```

або

```bash
jupyterhub
```

Буде запущено екземпляр Jupyter, а URL-адресу для доступу до нього буде показано у вікні командного рядка.

Перейшовши за URL-адресою, ви побачите структуру курсу й зможете відкрити будь-який `*.ipynb` файл. Наприклад, `08-building-search-applications/python/oai-solution.ipynb`.

### Запуск у контейнері

Замість налаштування всього на комп’ютері або в Codespace можна скористатися [контейнером](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Спеціальна `.devcontainer` папка в репозиторії курсу дає змогу VS Code налаштувати проєкт у контейнері. Поза Codespaces для цього потрібно встановити Docker, і, відверто кажучи, це потребує певних зусиль, тож рекомендуємо цей варіант лише тим, хто має досвід роботи з контейнерами.

Один із найкращих способів захистити ключі API під час використання GitHub Codespaces — скористатися секретами Codespace. Докладніше читайте в [посібнику з керування секретами Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Уроки та технічні вимоги

У курсі є уроки «Навчання», які пояснюють концепції генеративного ШІ, та уроки «Створення» з практичними прикладами коду на **Python** і **TypeScript** де це можливо.

У багатьох уроках із програмування використовується Azure OpenAI у Microsoft Foundry. Вам знадобиться підписка Azure
, розгортання доступної моделі та підтримуваний цим прикладом спосіб автентифікації
. Доступ до моделей, регіон, квота й життєвий цикл можуть відрізнятися. Дотримуйтеся
[інструкцій із налаштування постачальника](./03-providers.md?WT.mc_id=academic-105485-koreyst) , а не
виходьте з припущення, що будь-який ресурс підтримує ключі API або будь-яку модель із каталогу можна розгорнути.

Кожен урок із програмування також містить `README.md` файл, у якому можна переглянути код і результати, нічого не запускаючи.

## Перше використання служби Azure OpenAI

Якщо ви вперше працюєте зі службою Azure OpenAI, дотримуйтеся цього посібника, щоб [створити й розгорнути ресурс служби Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Перше використання API OpenAI

Якщо ви вперше працюєте з API OpenAI, дотримуйтеся посібника, щоб [створити інтерфейс і скористатися ним.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Знайомство з іншими учнями

На нашому офіційному сервері [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) ми створили канали для знайомства з іншими учнями. Це чудова нагода налагодити зв’язки з однодумцями — підприємцями, розробниками, студентами та всіма, хто прагне поглибити знання з генеративного ШІ.

[![Приєднатися до каналу Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Команда проєкту також буде на цьому сервері Discord, щоб допомогти учням.

## Внесок у проєкт

Цей курс — проєкт із відкритим кодом. Якщо ви помітили, що можна покращити, або знайшли проблему, створіть [запит на злиття](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) або повідомте про [проблему на GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

. Команда проєкту стежитиме за всіма внесками. Участь у проєктах із відкритим кодом — чудовий спосіб розвивати кар’єру в галузі генеративного ШІ.

Для більшості внесків потрібно погодитися з Ліцензійною угодою учасника ((CLA)) , підтвердивши, що ви маєте право надати нам права на використання свого внеску й фактично надаєте їх. Докладніше дивіться на сайті [CLA — Ліцензійна угода учасника](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Важливо: перекладаючи текст у цьому репозиторії, не використовуйте машинний переклад. Ми перевірятимемо переклади за участю спільноти, тож долучайтеся до перекладу лише тими мовами, якими добре володієте.

Коли ви надішлете запит на злиття, бот CLA автоматично визначить, чи потрібно вам надати CLA, і відповідно позначить запит (наприклад, міткою або коментарем). Просто дотримуйтеся інструкцій бота. Це потрібно буде зробити лише один раз для всіх репозиторіїв, які використовують нашу CLA.

У цьому проєкті діє [Кодекс поведінки Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Щоб дізнатися більше, прочитайте поширені запитання про Кодекс поведінки або зв’яжіться з [командою opencode електронною поштою](mailto:opencode@microsoft.com) якщо маєте додаткові запитання чи зауваження.

## Почнімо

Тепер, коли ви виконали необхідні кроки для завершення цього курсу, почнімо зі [вступу до генеративного ШІ та великих мовних моделей](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->