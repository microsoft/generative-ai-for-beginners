# Локална настройка 🖥️

**Използвайте това ръководство, ако предпочитате да стартирате всичко на собствения си лаптоп.**   
Имате два пътя: **(А) native Python + virtual-env** или **(Б) VS Code Dev Container с Docker**.  
Изберете този, който ви се струва по-лесен – и двата водят до същите уроци.

## 1.  Предварителни условия

| Инструмент         | Версия / Бележки                                                                    |
|--------------------|------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (вземете го от <https://python.org>)                                     |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) за TypeScript примерите в уроци 6-9 и 11  |
| **Git**            | Най-новата версия (доставя се с Xcode / Git за Windows / Linux пакетен мениджър)   |
| **VS Code**        | По избор, но препоръчително <https://code.visualstudio.com>                               |
| **Docker Desktop** | *Само* за Опция Б. Свободна инсталация: <https://docs.docker.com/desktop/>                   |

> 💡 **Съвет** – Провери инструментите в терминала:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

За TypeScript примерите, проверете `node --version` преди инсталиране на зависимости. Във всяка директория на пример пуснете `npm ci`, `npm run build`, и `npm start`. Запазете включения TypeScript 5 компилатор: примерите използват `ts-node`, който изисква компилатор API, който TypeScript 7 не предоставя.

## 2.  Опция А – Native Python (най-бързо)

### Стъпка 1  Клонирай това репо

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Стъпка 2 Създай и активирай виртуална среда

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Подсказката вече трябва да започва с (.venv) – това означава, че сте в средата.

### Стъпка 3 Инсталирай зависимостите

```bash
pip install -r requirements.txt
```

Продължете към Раздел 3 за [API ключове](#3-add-your-api-keys)

## 2. Опция Б – VS Code Dev Container (Docker)

Настроили сме това репо и курса с [контейнер за разработка](https://containers.dev?WT.mc_id=academic-105485-koreyst), който има универсална среда, поддържаща Python3, .NET, Node.js и Java разработка. Свързаната конфигурация е дефинирана във файла `devcontainer.json` в папката `.devcontainer/` в корена на това репо.

>**Защо да го изберете?**
>Идентична среда с Codespaces; няма разминаване в зависимости.

### Стъпка 0 Инсталирай допълнителните неща

Docker Desktop – потвърдете, че ```docker --version``` работи.
Разширение VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Стъпка 1 Отворете репото във VS Code

File ▸ Open Folder…  → generative-ai-for-beginners

VS Code разпознава .devcontainer/ и показва подсказка.

### Стъпка 2 Регенерирай в контейнера

Натиснете „Reopen in Container“. Docker изгражда образа (≈ 3 минути при първо стартиране).
Когато се появи подсказката в терминала, вие сте вътре в контейнера.

## 2.  Опция В – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) е лек инсталатор за инсталиране на [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python и няколко пакета.
Conda е пакетен мениджър, който улеснява настройването и превключването между различни Python [**виртуални среди**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) и пакети. Той е полезен и за инсталиране на пакети, недостъпни чрез `pip`.

### Стъпка 0  Инсталирай Miniconda

Следвайте [ръководството за инсталиране на MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) за настройка.

```bash
conda --version
```

### Стъпка 1 Създайте виртуална среда

Създайте нов файл за среда (*environment.yml*). Ако следвате инструкциите с Codespaces, създайте го в директорията `.devcontainer`, т.е. `.devcontainer/environment.yml`.

### Стъпка 2  Попълнете файла за среда

Добавете следния фрагмент към  `environment.yml`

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

### Стъпка 3 Създайте Conda средата

Изпълнете командите по-долу в командния ред/терминал

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Ако имате проблеми, вижте [ръководството за Conda среди](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

## 2  Опция Г – Класически Jupyter / Jupyter Lab (в браузъра)

> **За кого е?**  
> Всеки, който харесва класическия интерфейс на Jupyter или иска да стартира тетрадки без VS Code.  

### Стъпка 1  Уверете се, че Jupyter е инсталиран

За да стартирате локално Jupyter, отворете терминала/командния ред, отидете в папката на курса и изпълнете:

```bash
jupyter notebook
```

или

```bash
jupyterhub
```

Това ще стартира Jupyter и URL адресът за достъп ще се покаже в командния прозорец.

Когато достъпите URL, ще видите структурата на курса и ще може да отваряте всеки `*.ipynb` файл. Например, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Добавете вашите API ключове

Запазването на API ключовете ви в безопасност е важно при създаването на всякакви приложения. Препоръчваме да не съхранявате API ключове директно в кода си. Качването на тези данни в публично репо може да доведе до проблеми със сигурността и дори нежелани разходи, ако попаднат в ръцете на злонамерени лица.
Ето стъпка по стъпка ръководство как да създадете `.env` файл за Python и да добавите своите Microsoft Foundry Models данни за достъп:

> **Бележка:** Това ръководство използва [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Урок 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) изисква Python 3.11+ и използва удостоверяване Microsoft Entra ID вместо API ключове на модел; следвайте неговото локално настройване. Искате да работите напълно офлайн? Вижте [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Отидете до папката на проекта:** Отворете терминала или командния ред и навигирайте до кореновата папка на проекта, където искате да създадете файла `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Създайте файла `.env`**: Използвайте предпочитания текстов редактор, за да създадете нов файл с име `.env`. Ако работите през командния ред, ползвайте `touch` (в Unix-базирани системи) или `echo` (в Windows):

   Unix-базирани системи:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Редактирайте файла `.env`**: Отворете `.env` файла в текстов редактор (напр. VS Code, Notepad++, или друг). Добавете следните редове, като замените плейсхолдерите с реалните крайни точки на Microsoft Foundry проект и API ключа:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Запазете файла**: Запазете промените и затворете редактора.

5. **Инсталирайте `python-dotenv`**: Ако още не сте го направили, ще трябва да инсталирате пакета `python-dotenv` за зареждане на променливи на средата от `.env` файла в Python приложението. Можете да го инсталирате с `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Заредете променливите на средата в Python скриптa**: В Python скрипта използвайте `python-dotenv` пакета, за да заредите променливите от `.env` файла:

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

Това е! Успешно създадохте `.env` файл, добавихте своите Microsoft Foundry Models данни и ги заредихте във вашето Python приложение.

🔐 Никога не качвайте .env – той вече е включен в .gitignore.
Пълните инструкции от доставчика са налични в [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Какво следва?

| Искам да…           | Откажи се…                                                             |
|---------------------|-----------------------------------------------------------------------|
| Започна урок 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)   |
| Настроя доставчик LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                         |
| Срещна други учащи | [Присъедини се към нашия Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Отстраняване на проблеми

| Симптом                                  | Решение                                                          |
|------------------------------------------|-----------------------------------------------------------------|
| `python not found`                       | Добавете Python в PATH или рестартирайте терминала след инсталация |
| `pip` не може да компилира wheels (Windows) | Инсталирайте `pip install --upgrade pip setuptools wheel` и опитайте отново.    |
| `ModuleNotFoundError: dotenv`            | Изпълнете `pip install -r requirements.txt` (средата не беше инсталирана).      |
| Docker build грешка *No space left*      | Docker Desktop ▸ *Settings* ▸ *Resources* → увеличете дисковото пространство. |
| VS Code продължава да иска да се рестартира  | Може да имате и двете Опции активни; изберете една (venv **или** контейнер)|
| Грешки OpenAI 401 / 429                  | Проверете стойността на `OPENAI_API_KEY` / лимити на заявки.     |
| Грешки при използване на Conda            | Инсталирайте Microsoft AI библиотеките с помощта на `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->