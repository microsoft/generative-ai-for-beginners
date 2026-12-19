# Начало работы с этим курсом

Мы очень рады, что вы начинаете этот курс, и с нетерпением ждём, что вас вдохновит создать с помощью генеративного ИИ!

Чтобы помочь вам добиться успеха, на этой странице описаны шаги по настройке, технические требования и способы получить помощь при необходимости.

## Шаги по настройке

Чтобы начать курс, выполните следующие действия.

Сначала выберите, где будет работать ваша **модель** будет работать. Запуск Python на вашем ноутбуке не
означает, что урок автоматически работает офлайн: облачные примеры по-прежнему отправляют запросы к
настроенному поставщику. Перед выбором модели или оплатой развёртывания ознакомьтесь с [руководством по поставщикам и жизненному циклу](./03-providers.md?WT.mc_id=academic-105485-koreyst)
.

| Ваша цель | С чего начать |
| --- | --- |
| Использовать облачные модели Microsoft Foundry | Следуйте [инструкции по настройке облачного поставщика](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Для каждой модели требуется развёртывание, разрешённый способ аутентификации и проверка жизненного цикла. |
| Использовать ресурс Foundry с отключёнными ключами API | Используйте [пример на Python из урока 06 без ключа](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) или инструкции по настройке в самом уроке 17. Другие примеры с ключами требуют адаптации; одного входа в CLI недостаточно, чтобы изменить используемый ими способ аутентификации. |
| Изучить загруженную модель на собственном устройстве | Следуйте [инструкциям по диагностике текста в Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Это необязательная предварительная проверка, а не замена облачным лабораторным работам, одобренная на ближайшие шесть месяцев. Запускайте её в нативной среде, вне Codespaces. |

### 1. Создайте форк этого репозитория

[Создайте форк всего репозитория](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) в своей учётной записи GitHub, чтобы иметь возможность изменять код и выполнять задания. Вы также можете [поставить звезду (🌟) этому репозиторию](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) , чтобы вам было проще находить его и связанные с ним репозитории.

### 2. Создайте codespace

Чтобы избежать проблем с зависимостями при запуске кода, рекомендуем проходить курс в [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

В своём форке выберите: **Code —> Codespaces —> New on main**

![Диалоговое окно с кнопками для создания codespace](../../../translated_images/ru/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Добавьте секрет для примеров OpenAI

1. ⚙️ значок шестерёнки —> Command Pallete —> Codespaces : Manage user secret —> Add a new secret.
2. Имя OPENAI_API_KEY, вставьте свой ключ и нажмите Save.

Для [урока 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)пропустите этот шаг с ключом API. В примерах на Python и .NET используется вход с Microsoft Entra ID и проект Foundry. Следуйте инструкциям по настройке зависимостей и среды в самом уроке, включая Python 3.12+ (рекомендуется 3.14.11) или .NET 8 SDK либо более поздняя версия.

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
| Сборка контейнера зависла > 10 мин            | **Codespaces ➜ «Rebuild Container»”**                            |
| `python: command not found`               | Терминал не подключился; нажмите **+** ➜ *bash*                    |
| `401 Unauthorized` из OpenAI            | Неверный / истёкший срок действия `OPENAI_API_KEY`                                |
| В VS Code отображается «Dev container mounting…»   | Обновите вкладку браузера — иногда Codespaces теряет подключение   |
| Ядро ноутбука отсутствует                   | Меню ноутбука ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Системы на базе Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Отредактируйте `.env` файл**: Откройте `.env` файл в текстовом редакторе (например, в VS Code, Notepad++ или любом другом редакторе). Добавьте в файл следующие строки, заменив заполнители на адрес конечной точки и ключ Microsoft Foundry Models (см. [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) инструкции о том, как их получить):

   > **Примечание:** Используйте [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) для размещённых моделей. [В уроке 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) используется Microsoft Entra ID, а не ключи API моделей; следуйте инструкциям по настройке в самом уроке.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Сохраните файл**: Сохраните изменения и закройте текстовый редактор.

5. **Установите `python-dotenv`**: Если вы ещё не сделали этого, установите `python-dotenv` пакет для загрузки переменных среды из `.env` файла в приложение Python. Его можно установить с помощью `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Загрузка переменных среды в скрипте Python**: В скрипте Python используйте `python-dotenv` пакет, чтобы загрузить переменные среды из `.env` файла:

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

## Как запускать локально на компьютере

Чтобы запускать примеры на Python локально, [установите Python 3.14.11](https://www.python.org/downloads/release/python-31411/) и следуйте [руководству по локальной настройке](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Минимально допустимая версия Python для курса — 3.12. Для урока 17 нужны отдельные зависимости; для варианта на .NET требуется .NET 8 SDK или более поздняя версия.

Затем, чтобы работать с репозиторием, его нужно клонировать:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Когда всё будет скопировано на ваш компьютер, можно приступать!

## Необязательные шаги

### Установка Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) — это лёгкий установщик для установки [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python и нескольких пакетов.
Conda — это менеджер пакетов, который упрощает настройку и переключение между различными [**виртуальными средами**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python и пакетами. Он также удобен для установки пакетов, недоступных через `pip`.

Чтобы настроить Miniconda, [следуйте руководству по установке MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) .

После установки Miniconda клонируйте [репозиторий](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (, если вы ещё этого не сделали)

Используйте предоставленный `.devcontainer/environment.yml` файл. В нём выбирается последняя версия Python
3.14, доступная в канале `defaults` Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Выпуски Conda могут выходить позже, чем на Python.org. Чтобы использовать именно Python 3.14.11,
следуйте инструкции для нативной установки Python в [руководстве по локальной настройке](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Для урока с отдельным файлом требований создайте отдельную среду и
установите необходимые зависимости, не смешивая стеки SDK.

После этого можно создать среду Conda, выполнив следующие команды в командной строке/терминала

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Если возникнут проблемы, обратитесь к [руководству по средам Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Использование Visual Studio Code с расширением для поддержки Python

Для этого курса мы рекомендуем использовать редактор [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) с установленным [расширением для поддержки Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Однако это лишь рекомендация, а не обязательное требование

> **Примечание**: Открыв репозиторий курса в VS Code, вы можете настроить проект в контейнере. Это возможно благодаря [специальному `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) каталогу в репозитории курса. Подробнее об этом — далее.

> **Примечание**: После клонирования и открытия каталога в VS Code появится автоматическое предложение установить расширение для поддержки Python.

> **Примечание**: Если VS Code предложит повторно открыть репозиторий в контейнере, откажитесь, чтобы использовать установленную локально версию Python.

### Использование Jupyter в браузере

Вы также можете работать над проектом в [среде Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) прямо в браузере. И классический Jupyter, и [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) предоставляют довольно удобную среду разработки с такими функциями, как автодополнение, подсветка кода и т. д.

Чтобы запустить Jupyter локально, откройте терминал/командной строки, перейдите в каталог курса и выполните:

```bash
jupyter notebook
```

или

```bash
jupyterhub
```

Будет запущен экземпляр Jupyter, а URL для доступа к нему отобразится в окне командной строки.

Перейдя по URL, вы увидите структуру курса и сможете открыть любой `*.ipynb` файл. Например, `08-building-search-applications/python/oai-solution.ipynb`.

### Запуск в контейнере

Вместо настройки всего на компьютере или в Codespace можно использовать [контейнер](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Специальная `.devcontainer` папка в репозитории курса позволяет VS Code настроить проект в контейнере. Вне Codespaces для этого потребуется установить Docker; откровенно говоря, это довольно трудоёмко, поэтому такой вариант мы рекомендуем только тем, у кого есть опыт работы с контейнерами.

Один из лучших способов защитить ключи API при работе с GitHub Codespaces — использовать секреты Codespace. Подробнее об этом читайте в [руководстве по управлению секретами Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Уроки и технические требования

В курсе есть уроки «Изучаем», посвящённые понятиям генеративного ИИ, и уроки «Создаём» с практическими примерами кода на **Python** и **TypeScript** там, где это возможно.

Во многих уроках по программированию используется Azure OpenAI в Microsoft Foundry. Вам потребуются подписка Azure, подходящее развёртывание модели и способ аутентификации, поддерживаемый
соответствующим примером. Доступ к моделям, регион, квоты и жизненный цикл различаются. Следуйте инструкциям по настройке
поставщика
[и не](./03-providers.md?WT.mc_id=academic-105485-koreyst) предполагайте, что в каждом ресурсе разрешены ключи API или что каждую модель из каталога можно развернуть.
В каждом уроке по программированию также есть

файл, в котором можно посмотреть код и результаты, ничего не запуская. `README.md` Первое использование Azure OpenAI Service

## Если вы впервые работаете с Azure OpenAI Service, ознакомьтесь с этим руководством о том, как

создать и развернуть ресурс Azure OpenAI Service. [Первое использование API OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Если вы впервые работаете с API OpenAI, ознакомьтесь с руководством о том, как

создать интерфейс и использовать его. [Познакомьтесь с другими учащимися](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Мы создали каналы на нашем официальном

Discord-сервере сообщества ИИ [для общения с другими учащимися. Это отличный способ познакомиться с предпринимателями, создателями, студентами и всеми, кто хочет углубить свои знания в области генеративного ИИ.](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) Присоединиться к каналу Discord

[![Команда проекта тоже будет на этом сервере Discord и поможет учащимся.](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Внести вклад

## Этот курс — проект с открытым исходным кодом. Если вы заметили, что можно улучшить, или нашли проблему, создайте

запрос на включение изменений [или заведите](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) задачу на GitHub [.](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Команда проекта будет отслеживать все внесённые изменения. Участие в проектах с открытым исходным кодом — прекрасный способ развивать карьеру в области генеративного ИИ.

Для большинства вкладов необходимо принять лицензионное соглашение участника ((CLA),) подтверждающее, что вы имеете право передать нам права на использование своего вклада и действительно их передаёте. Подробнее см. на сайте [лицензионного соглашения участника (CLA)](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Важно: при переводе текста в этом репозитории не используйте машинный перевод. Мы будем проверять переводы силами сообщества, поэтому беритесь за перевод только на языки, которыми хорошо владеете.

При отправке запроса на включение изменений бот CLA автоматически определит, нужно ли вам предоставить CLA, и соответствующим образом оформит запрос (например, добавит метку или комментарий). Просто следуйте инструкциям бота. Это нужно будет сделать только один раз для всех репозиториев, использующих нашу CLA.

В этом проекте принят [кодекс поведения Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Подробнее см. в разделе часто задаваемых вопросов о кодексе поведения или свяжитесь с [командой opencode по электронной почте](mailto:opencode@microsoft.com) если у вас есть дополнительные вопросы или комментарии.

## Приступим

Теперь, когда вы выполнили необходимые шаги для завершения этого курса, давайте начнём со знакомства с [генеративным ИИ и большими языковыми моделями](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->