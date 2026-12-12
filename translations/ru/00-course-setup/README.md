# Начало работы с этим курсом

Мы очень рады, что вы начинаете этот курс, и с нетерпением ждём, что вас вдохновит создать с помощью генеративного ИИ!

Чтобы помочь вам добиться успеха, на этой странице описаны этапы настройки, технические требования и способы получить помощь при необходимости.

## Этапы настройки

Чтобы начать этот курс, выполните следующие действия.

### 1. Создайте форк этого репозитория

[Создайте форк всего этого репозитория](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) в своём аккаунте GitHub, чтобы иметь возможность изменять код и выполнять задания. Также можно [поставить звезду (🌟) этому репозиторию](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) чтобы его и связанные репозитории было легче найти.

### 2. Создайте codespace

Чтобы избежать проблем с зависимостями при запуске кода, рекомендуем проходить этот курс в [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

В своём форке выберите: **Code —> Codespaces —> New on main**

![Диалоговое окно с кнопками для создания codespace](../../../translated_images/ru/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Добавьте секрет для примеров OpenAI

1. ⚙️ Значок шестерёнки —> Command Palette —> Codespaces: Manage user secret —> Добавить новый секрет.
2. Имя OPENAI_API_KEY, вставьте свой ключ и нажмите Save.

Для [урока 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)пропустите этот шаг с API-ключом. В примерах на Python и .NET для входа используется Microsoft Entra ID с проектом Foundry. Выполните инструкции по настройке зависимостей и окружения из самого урока, включая Python 3.12 или новее (рекомендуется версия 3.14.11) или .NET 8 SDK или новее.

### 3. Что дальше?

| Я хочу…          | Перейти к…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Начать урок 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Работать офлайн        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Настроить поставщика LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Познакомиться с другими учащимися | [Присоединиться к нашему Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Устранение неполадок


| Проблема                                   | Решение                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Сборка контейнера зависла > 10 мин            | **Codespaces ➜ «Пересобрать контейнер”**                            |
| `python: command not found`               | Терминал не подключился; нажмите **+** ➜ *bash*                    |
| `401 Unauthorized` из OpenAI            | Неверный / истёкший `OPENAI_API_KEY`                                |
| В VS Code отображается «Подключение контейнера разработки…»   | Обновите вкладку браузера — иногда Codespaces теряет подключение   |
| Отсутствует ядро Notebook                   | Меню Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Системы на базе Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Отредактируйте `.env` файл**: Откройте `.env` файл в текстовом редакторе (например, VS Code, Notepad++ или любом другом редакторе). Добавьте в файл следующие строки, заменив заполнители фактическими конечной точкой и ключом Microsoft Foundry Models (см. [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) инструкции по их получению):

   > **Примечание:** Используйте [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) для размещённых моделей. [В уроке 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) используется Microsoft Entra ID, а не ключи API моделей; следуйте инструкциям по настройке в самом уроке.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Сохраните файл**: Сохраните изменения и закройте текстовый редактор.

5. **Установите `python-dotenv`**: Если вы ещё этого не сделали, установите `python-dotenv` пакет для загрузки переменных окружения из `.env` файла в приложение Python. Установить его можно с помощью `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Загрузите переменные окружения в скрипт Python**: В скрипте Python используйте `python-dotenv` пакет, чтобы загрузить переменные окружения из `.env` файла:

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

Готово! Вы успешно создали `.env` файл, добавили в него учётные данные Microsoft Foundry Models и загрузили их в приложение Python.

## Как запускать на своём компьютере

Чтобы запускать примеры на Python локально, [установите Python 3.14.11](https://www.python.org/downloads/release/python-31411/) и следуйте [руководству по локальной настройке](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Минимально допустимая версия Python для курса — 3.12. Для урока 17 требуются собственные зависимости; для альтернативного варианта на .NET требуется .NET 8 SDK или новее.

Затем, чтобы работать с репозиторием, клонируйте его:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Когда всё будет склонировано, можно приступать!

## Необязательные шаги

### Установка Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) — это облегчённый установщик для установки [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python и нескольких пакетов.
Сама Conda — это менеджер пакетов, который упрощает настройку и переключение между разными [**виртуальными средами**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python и пакетами. Он также удобен для установки пакетов, недоступных через `pip`.

Чтобы настроить её, следуйте [руководству по установке MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) .

После установки Miniconda клонируйте [репозиторий](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (если вы ещё этого не сделали)

Используйте предоставленный `.devcontainer/environment.yml` файл. Он выбирает последнюю версию Python
3.14, доступную в канале `defaults` Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Выпуски Conda могут отставать от Python.org. Чтобы использовать именно Python 3.14.11,
воспользуйтесь вариантом установки Python напрямую из [руководства по локальной настройке](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Для урока с собственным файлом требований создайте отдельное окружение и
установите необходимые зависимости, не смешивая наборы SDK.

После этого можно создать окружение Conda, выполнив в командной строке приведённые ниже команды/терминале

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Если возникнут проблемы, обратитесь к [руководству по окружениям Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Использование Visual Studio Code с расширением поддержки Python

Рекомендуем использовать редактор [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) с установленным [расширением поддержки Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) для этого курса. Однако это рекомендация, а не обязательное требование

> **Примечание**: Открыв репозиторий курса в VS Code, вы можете настроить проект в контейнере. Это возможно благодаря [специальному `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) каталогу в репозитории курса. Подробнее об этом — ниже.

> **Примечание**: После клонирования и открытия каталога в VS Code программа автоматически предложит установить расширение поддержки Python.

> **Примечание**: Если VS Code предложит повторно открыть репозиторий в контейнере, откажитесь, чтобы использовать установленную локально версию Python.

### Использование Jupyter в браузере

Вы также можете работать над проектом в [среде Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) прямо в браузере. И классический Jupyter, и [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) предоставляют удобную среду разработки с такими функциями, как автодополнение, подсветка кода и т. д.

Чтобы запустить Jupyter локально, откройте терминал/перейдите в каталог курса и выполните команду:

```bash
jupyter notebook
```

или

```bash
jupyterhub
```

Это запустит экземпляр Jupyter; URL для доступа к нему будет показан в окне командной строки.

Перейдя по URL, вы увидите структуру курса и сможете открыть любой `*.ipynb` файл. Например, `08-building-search-applications/python/oai-solution.ipynb`.

### Запуск в контейнере

Вместо настройки всего на компьютере или в Codespace можно использовать [контейнер](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Специальная `.devcontainer` папка в репозитории курса позволяет VS Code настроить проект в контейнере. Если вы работаете не в Codespaces, потребуется установить Docker. Честно говоря, это потребует некоторых усилий, поэтому рекомендуем этот вариант только тем, кто уже имеет опыт работы с контейнерами.

Один из лучших способов защитить API-ключи при использовании GitHub Codespaces — хранить их в секретах Codespaces. Подробнее читайте в [руководстве по управлению секретами Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Уроки и технические требования

В курсе есть уроки «Изучение», объясняющие концепции генеративного ИИ, и уроки «Создание» с практическими примерами кода на **Python** и **TypeScript** там, где это возможно.

В уроках с программированием мы используем Azure OpenAI в Microsoft Foundry. Вам потребуется подписка Azure и ключ API. Доступ открыт — подавать заявку не нужно, поэтому вы можете [создать ресурс Microsoft Foundry и развернуть модель](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) чтобы получить конечную точку и ключ.

В каждом уроке с программированием также есть `README.md` файл, в котором можно просмотреть код и результаты, ничего не запуская.

## Первое использование службы Azure OpenAI

Если вы впервые работаете со службой Azure OpenAI, следуйте этому руководству, чтобы [создать и развернуть ресурс службы Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Первое использование API OpenAI

Если вы впервые работаете с API OpenAI, следуйте руководству, чтобы [создать интерфейс и начать им пользоваться.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Познакомьтесь с другими учащимися

Мы создали каналы на официальном сервере [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) для общения с другими учащимися. Это отличный способ завести полезные знакомства с предпринимателями, разработчиками, студентами и всеми, кто хочет углубить свои знания в области генеративного ИИ.

[![Присоединиться к каналу Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Команда проекта также будет на этом сервере Discord и поможет учащимся.

## Внести вклад

Этот курс — проект с открытым исходным кодом. Если вы заметили, что можно улучшить, или нашли проблему, создайте [запрос на внесение изменений](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) или сообщите о проблеме на [GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Команда проекта рассмотрит все вклады. Участие в проектах с открытым исходным кодом — отличный способ построить карьеру в области генеративного ИИ.

Для большинства вкладов необходимо согласиться с Лицензионным соглашением участника (CLA) подтверждающим, что вы имеете право предоставить нам и действительно предоставляете права на использование вашего вклада. Подробнее см. на сайте [CLA — Лицензионное соглашение участника](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Важно! При переводе текста в этом репозитории не используйте машинный перевод. Мы проверим переводы силами сообщества, поэтому беритесь за перевод только на те языки, которыми владеете.

При отправке запроса на внесение изменений бот CLA автоматически определит, нужно ли вам предоставить CLA, и соответствующим образом отметит запрос (например, добавит метку или комментарий). Просто следуйте инструкциям бота. Это нужно будет сделать только один раз для всех репозиториев, использующих нашу CLA.

В этом проекте принят [Кодекс поведения Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Подробнее читайте в разделе часто задаваемых вопросов о Кодексе поведения или обращайтесь по адресу [Email opencode](mailto:opencode@microsoft.com) если у вас есть дополнительные вопросы или комментарии.

## Приступим

Теперь, когда вы выполнили все необходимые шаги для прохождения курса, давайте начнём с [введения в генеративный ИИ и большие языковые модели](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->