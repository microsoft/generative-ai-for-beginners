# Локальне налаштування 🖥️

**Використовуйте цей посібник, якщо ви віддаєте перевагу запускати все на власному ноутбуці.**  
У вас є два шляхи: **(A) рідний Python + virtual-env** або **(B) VS Code Dev Container з Docker**.  
Обирайте той, який здається простішим — обидва ведуть до однакових уроків.

## 1. Передумови

| Інструмент         | Версія / Примітки                                                                 |
|--------------------|----------------------------------------------------------------------------------|
| **Python**         | 3.10+ (скачуйте з <https://python.org>)                                      |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) для прикладів TypeScript в уроках 6-9 і 11 |
| **Git**            | Остання версія (є у Xcode / Git для Windows / менеджери пакетів Linux)           |
| **VS Code**        | Опціонально, але рекомендовано <https://code.visualstudio.com>                          |
| **Docker Desktop** | *Лише* для Варіанту B. Безкоштовне встановлення: <https://docs.docker.com/desktop/>         |

> 💡 **Порада** – Перевірте інструменти у терміналі:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Для прикладів на TypeScript перевірте `node --version` перед встановленням залежностей. У кожній папці з прикладом запустіть `npm ci`, `npm run build` і `npm start`. Залишайте включений компілятор TypeScript 5: приклади використовують `ts-node`, який потребує компілятор API, недоступного в TypeScript 7.

## 2. Варіант A – Рідний Python (найшвидший)

### Крок 1 Клонуйте цей репозиторій

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Крок 2 Створіть і активуйте віртуальне середовище

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Тепер у підказці має з’явитися (.venv) — це означає, що ви всередині середовища.

### Крок 3 Встановіть залежності

```bash
pip install -r requirements.txt
```

Перейдіть до Розділу 3 про [API ключі](#3-add-your-api-keys)

## 2. Варіант B – VS Code Dev Container (Docker)

Ми налаштували цей репозиторій і курс з [контейнером для розробки](https://containers.dev?WT.mc_id=academic-105485-koreyst), який має Універсальне середовище виконання, що підтримує Python3, .NET, Node.js та Java розробку. Пов’язана конфігурація визначена у файлі `devcontainer.json`, що знаходиться в папці `.devcontainer/` у корені репозиторію.

>**Чому обрати це?**
>Ідентичне середовище до Codespaces; немає зсуву залежностей.

### Крок 0 Встановіть додаткове

Docker Desktop – переконайтесь, що працює ```docker --version```.
Розширення VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Крок 1 Відкрийте репозиторій у VS Code

Файл ▸ Відкрити папку… → generative-ai-for-beginners

VS Code виявляє .devcontainer/ і показує запит.

### Крок 2 Відкрийте знову у контейнері

Натисніть «Reopen in Container». Docker створить образ (приблизно 3 хв перший раз).
Коли з’явиться термінальна підказка, ви вже всередині контейнера.

## 2. Варіант C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) — це легкий інсталятор для встановлення [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, а також деяких пакетів.
Conda сама по собі є менеджером пакетів, що полегшує налаштування і перемикання між різними [**віртуальними середовищами**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python і пакетами. Вона також корисна для встановлення пакетів, які не доступні через `pip`.

### Крок 0 Встановіть Miniconda

Дотримуйтесь [інструкції з встановлення MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) для налаштування.

```bash
conda --version
```

### Крок 1 Створіть віртуальне середовище

Створіть новий файл середовища (*environment.yml*). Якщо ви працюєте в Codespaces, створіть його у папці `.devcontainer`, тобто `.devcontainer/environment.yml`.

### Крок 2 Заповніть файл середовища

Додайте наступний фрагмент у ваш `environment.yml`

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

### Крок 3 Створіть своє Conda середовище

Запустіть нижченаведені команди у командному рядку/терміналі

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Зверніться до [посібника з Conda середовищ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst), якщо виникнуть проблеми.

## 2 Варіант D – Класичний Jupyter / Jupyter Lab (у браузері)

> **Для кого це?**  
> Для тих, хто любить класичний інтерфейс Jupyter або хоче запускати ноутбуки без VS Code.  

### Крок 1 Переконайтеся, що Jupyter встановлений

Щоб запустити Jupyter локально, відкрийте термінал/командний рядок, перейдіть у каталог курсу і виконайте:

```bash
jupyter notebook
```

або

```bash
jupyterhub
```

Це запустить інстанс Jupyter, а URL для доступу показуватиметься у командному рядку.

Після відкриття URL ви побачите огляд курсу й зможете перейти в будь-який файл `*.ipynb`. Наприклад, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Додайте Ваші API ключі

Захист ваших API ключів важливий при побудові будь-яких додатків. Рекомендуємо не зберігати API ключі безпосередньо у коді. Комітування цих даних у публічний репозиторій може викликати проблеми з безпекою і навіть небажані витрати, якщо ключами скористається зловмисник.
Ось покроковий посібник, як створити файл `.env` для Python і додати облікові дані Microsoft Foundry Models:

> **Примітка:** Цей посібник використовує [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) вимагає Python 3.11+ і використовує аутентифікацію Microsoft Entra ID замість ключів API моделей; дотримуйтесь локального налаштування уроку. Хочете працювати повністю офлайн? Дивіться [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Перейдіть до каталогу проєкту**: Відкрийте термінал або командний рядок і перейдіть до кореневого каталогу вашого проєкту, де слід створити файл `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Створіть файл `.env`**: Використайте улюблений текстовий редактор, щоб створити новий файл із ім’ям `.env`. Якщо ви працюєте через командний рядок, можна використати `touch` (на Unix-системах) або `echo` (на Windows):

   Unix-системи:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Відредагуйте файл `.env`**: Відкрийте `.env` у текстовому редакторі (наприклад, VS Code, Notepad++ чи іншому). Додайте такі рядки у файл, замінивши плейсхолдери на ваш фактичний кінцевий пункт Microsoft Foundry та API ключ:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Збережіть файл**: Збережіть зміни та закрийте редактор.

5. **Встановіть `python-dotenv`**: Якщо ще не встановлено, потрібно встановити пакет `python-dotenv`, щоб завантажити змінні середовища з файлу `.env` у ваш Python-додаток. Це можна зробити через `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Завантажте змінні середовища у вашому Python скрипті**: У скрипті Python використайте пакет `python-dotenv` для завантаження змінних середовища з файлу `.env`:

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

Ось і все! Ви успішно створили файл `.env`, додали облікові дані Microsoft Foundry Models і завантажили їх у ваш Python-додаток.

🔐 Ніколи не комітіть .env — він вже у .gitignore.
Повні інструкції провайдера знаходяться у [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Що далі?

| Я хочу…           | Перейти до…                                                            |
|---------------------|----------------------------------------------------------------------|
| Почати Урок 1       | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)                        |
| Налаштувати LLM провайдера | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                       |
| Познайомитись з іншими учнями | [Приєднатися до нашого Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)            |

## 5. Вирішення проблем

| Симптом                                    | Вирішення                                                   |
|--------------------------------------------|-------------------------------------------------------------|
| `python not found`                         | Додайте Python у PATH або знову відкрийте термінал після встановлення |
| `pip` не може збирати wheels (Windows) | `pip install --upgrade pip setuptools wheel` і спробуйте знову.                       |
| `ModuleNotFoundError: dotenv`                          | Запустіть `pip install -r requirements.txt` (середовище не було встановлено).   |
| Помилка Docker build *No space left*        | Docker Desktop ▸ *Settings* ▸ *Resources* → збільште розмір диска.     |
| VS Code постійно пропонує перепідключитися | Можливо, активні обидва варіанти; оберіть один (venv **або** контейнер)|
| Помилки OpenAI 401 / 429                     | Перевірте значення `OPENAI_API_KEY` / обмеження частоти запитів.    |
| Помилки при роботі з Conda                   | Встановіть бібліотеки Microsoft AI через `conda install -c microsoft azure-ai-ml`         |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->