# Почетак рада са овим курсом

Веома нам је драго што започињете овај курс и радујемо се да видимо шта ће вас инспирисати да направите помоћу генеративне вештачке интелигенције!

Да бисмо вам помогли да успешно прођете курс, на овој страници су наведени кораци за подешавање, технички захтеви и места на којима можете потражити помоћ ако вам затреба.

## Кораци за подешавање

Да бисте почели са овим курсом, потребно је да обавите следеће кораке.

Најпре изаберите где ће се ваш **модел** покретати. Покретање Пајтона на вашем лаптопу не значи
аутоматски да се лекција извршава ван мреже: примери у облаку и даље шаљу захтеве
свом конфигурисаном добављачу. Пре него што изаберете модел или платите примену, погледајте [водич за добављаче и животни циклус](./03-providers.md?WT.mc_id=academic-105485-koreyst)
.

| Ваш циљ | Почетна тачка |
| --- | --- |
| Користите Microsoft Foundry моделе у облаку | Пратите [подешавање добављача у облаку](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). За сваки модел су потребни примена, дозвољени метод потврде идентитета и провера животног циклуса. |
| Користите Foundry ресурс са онемогућеним API кључевима | Користите [пример за Лекцију 06 у Пајтону без кључа](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) или засебно подешавање за Лекцију 17. Други примери који користе кључеве морају да се прилагоде; сама пријава у CLI не мења њихов начин потврде идентитета. |
| Прегледајте преузети модел на свом уређају | Пратите [дијагностику текста у Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). То је необавезна провера у пробној верзији, а не замена за лабораторијске вежбе у облаку одобрене за период од шест месеци. Покрените је изворно, изван Codespaces-а. |

### 1. Направите форк овог репозиторијума

[Направите форк целог овог репозиторијума](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) на свом GitHub налогу да бисте могли да мењате код и решавате изазове. Такође можете да [означите звездицом (🌟) овај репозиторијум](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) како бисте га лакше пронашли, као и сродне репозиторијуме.

### 2. Направите codespace

Да бисте избегли проблеме са зависностима приликом покретања кода, препоручујемо да курс покренете у [GitHub Codespaces-у](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

У свом форку изаберите: **Code -> Codespaces -> New on main**

![Дијалог са дугмадима за прављење codespace-а](../../../translated_images/sr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Додајте тајну за OpenAI примере

1. ⚙️ Икона зупчаника -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Name OPENAI_API_KEY, налепите свој кључ и изаберите Save.

За [Лекцију 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), прескочите овај корак са API кључем. Њени примери у Пајтону и .NET-у користе пријаву преко Microsoft Entra ID-а са Foundry пројектом. Пратите засебна упутства за зависности и окружење у лекцији, укључујући Пајтон 3.12+ (препоручује се 3.14.11) или .NET 8 SDK или новију верзију.

### 3. Шта даље?

| Желим да…          | Идите на…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Почнем Лекцију 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Радим ван мреже        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Подесим добављача LLM-а | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Упознам друге полазнике | [Придружите се нашем Discord серверу](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Решавање проблема


| Симптом                                   | Решење                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Изградња контејнера је заглављена > 10 мин            | **Codespaces ➜ „Rebuild Container”**                            |
| `python: command not found`               | Терминал се није повезао; кликните на **+** ➜ *bash*                    |
| `401 Unauthorized` из OpenAI-а            | Погрешан / истекао `OPENAI_API_KEY`                                |
| У VS Code-у се приказује „Dev container mounting…“   | Освежите картицу прегледача — Codespaces понекад изгуби везу   |
| Недостаје кернел бележнице                   | Мени бележнице ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Системи засновани на Unix-у:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Уредите `.env` датотеку**: Отворите `.env` датотеку у уређивачу текста (нпр. VS Code, Notepad++ или било ком другом уређивачу). Додајте следеће редове у датотеку и замените чуваре места стварном крајњом тачком и кључем за Microsoft Foundry Models (погледајте [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) како да их преузмете):

   > **Напомена:** Користите [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) за хостоване моделе. [Лекција 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) користи Microsoft Entra ID уместо API кључева модела; пратите упутства за подешавање у самој лекцији.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Сачувајте датотеку**: Сачувајте измене и затворите уређивач текста.

5. **Инсталирајте `python-dotenv`**: Ако то већ нисте урадили, потребно је да инсталирате `python-dotenv` пакет за учитавање променљивих окружења из `.env` датотеке у вашу Пајтон апликацију. Можете да га инсталирате помоћу `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Учитајте променљиве окружења у Пајтон скрипти**: У Пајтон скрипти користите `python-dotenv` пакет да бисте учитали променљиве окружења из `.env` датотеке:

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

То је све! Успешно сте направили `.env` датотеку, додали акредитиве за Microsoft Foundry Models и учитали их у своју Пајтон апликацију.

## Како да покренете курс локално на рачунару

Да бисте локално покренули примере у Пајтону, [инсталирајте Пајтон 3.14.11](https://www.python.org/downloads/release/python-31411/) и пратите [водич за локално подешавање](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Минимална верзија за курс је Пајтон 3.12. Лекција 17 има засебне зависности; за њену .NET алтернативу потребан је .NET 8 SDK или новија верзија.

Затим, да бисте користили репозиторијум, потребно је да га клонирате:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Када преузмете све датотеке, можете да почнете!

## Необавезни кораци

### Инсталирање Miniconda-е

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) је једноставан инсталатер за инсталирање [Conda-е](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Пајтона и неколико пакета.
Conda је менаџер пакета који олакшава подешавање и пребацивање између различитих Пајтон [**виртуелних окружења**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) и пакета. Корисна је и за инсталирање пакета који нису доступни преко `pip`.

Можете пратити [упутство за инсталирање MiniConda-е](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) да бисте је подесили.

Када инсталирате Miniconda-у, потребно је да клонирате [репозиторијум](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ако то већ нисте урадили)

Користите приложену `.devcontainer/environment.yml` датотеку. Она бира најновију верзију Пајтона
3.14 са исправкама која је доступна у Conda-ином `defaults` каналу:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Издања Conda-е могу да касне за издањима на Python.org. Да бисте користили тачно издање Пајтона 3.14.11,
пратите упутства за изворни Пајтон у [водичу за локално подешавање](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
За лекцију са сопственом датотеком захтева, направите засебно окружење и
инсталирајте те захтеве уместо да мешате SDK скупове.

Када све то урадите, можете да направите Conda окружење тако што ћете покренути следеће команде у свом/терминалу

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Погледајте [водич за Conda окружења](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ако наиђете на проблеме.

### Коришћење Visual Studio Code-а са додатком за Пајтон

Препоручујемо да за овај курс користите уређивач [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) са инсталираним [додатком за Пајтон](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Међутим, ово је само препорука, а не обавезан услов

> **Напомена**: Ако отворите репозиторијум курса у VS Code-у, моћи ћете да подесите пројекат унутар контејнера. То је могуће захваљујући [посебном `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) директоријуму у репозиторијуму курса. О томе више касније.

> **Напомена**: Када клонирате и отворите директоријум у VS Code-у, програм ће аутоматски предложити да инсталирате додатак за Пајтон.

> **Напомена**: Ако вам VS Code предложи да поново отворите репозиторијум у контејнеру, одбијте да бисте користили локално инсталирану верзију Пајтона.

### Коришћење Jupyter-а у прегледачу

На пројекту можете да радите и у [Jupyter окружењу](https://jupyter.org?WT.mc_id=academic-105485-koreyst) директно у прегледачу. И класични Jupyter и [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) нуде прилично пријатно развојно окружење са функцијама као што су аутоматско довршавање, истицање синтаксе и друго.

Да бисте локално покренули Jupyter, отворите терминал/командне линије, идите у директоријум курса и покрените:

```bash
jupyter notebook
```

или

```bash
jupyterhub
```

Тиме ћете покренути Jupyter инстанцу; URL за приступ биће приказан у прозору командне линије.

Када приступите URL-у, требало би да видите преглед курса и да можете да отворите било коју `*.ipynb` датотеку. На пример, `08-building-search-applications/python/oai-solution.ipynb`.

### Покретање у контејнеру

Уместо да све подешавате на рачунару или у Codespace-у, можете да користите [контејнер](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Посебан `.devcontainer` директоријум у репозиторијуму курса омогућава VS Code-у да подеси пројекат у контејнеру. Изван Codespaces-а биће потребно да инсталирате Docker, а то, искрено, захтева нешто више посла, па ову могућност препоручујемо само онима који имају искуства са контејнерима.

Један од најбољих начина да заштитите API кључеве док користите GitHub Codespaces јесте да употребите Codespace Secrets. Пратите [водич за управљање Codespaces тајнама](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) да бисте сазнали више.


## Лекције и технички захтеви

Курс садржи лекције „Учите“, које објашњавају појмове генеративне вештачке интелигенције, и лекције „Правите“, са практичним примерима кода у **Пајтону** и **TypeScript-у** где је то могуће.

У многим лекцијама са програмирањем користи се Azure OpenAI у Microsoft Foundry-у. Потребни су вам Azure
претплата, подобна примена модела и метод потврде идентитета који тај пример подржава.
Доступност модела, регион, квота и животни циклус се разликују. Пратите
[упутство за подешавање добављача](./03-providers.md?WT.mc_id=academic-105485-koreyst) уместо
да претпоставите да сваки ресурс дозвољава API кључеве или да се сваки модел из каталога може применити.

Свака лекција са програмирањем садржи и `README.md` датотеку у којој можете да погледате код и резултате без покретања било чега.

## Прво коришћење Azure OpenAI услуге

Ако први пут користите Azure OpenAI услугу, пратите ово упутство да бисте [направили и применили Azure OpenAI Service ресурс.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Прво коришћење OpenAI API-ја

Ако први пут користите OpenAI API, пратите упутство о томе како да [направите и користите интерфејс.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Упознајте друге полазнике

Направили смо канале на нашем званичном [Discord серверу AI Community](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) за упознавање других полазника. То је одличан начин да се повежете са предузетницима, ствараоцима, студентима и свима који желе да унапреде своје знање о генеративној вештачкој интелигенцији.

[![Придружите се Discord каналу](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Тим пројекта ће такође бити на овом Discord серверу да помогне полазницима.

## Допринесите пројекту

Овај курс је иницијатива отвореног кода. Ако уочите области које треба побољшати или проблеме, пошаљите [захтев за спајање измена](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) или пријавите [GitHub проблем](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Тим пројекта ће пратити све доприносе. Доприношење пројектима отвореног кода је одличан начин да изградите каријеру у области генеративне вештачке интелигенције.

За већину доприноса потребно је да прихватите Уговор о лиценци за доприносиоце (CLA) којим потврђујете да имате право да нам доделите права на коришћење свог доприноса и да нам их заиста додељујете. Детаље потражите на [веб-сајту CLA, Уговора о лиценци за доприносиоце](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Важно: када преводите текст у овом репозиторијуму, немојте користити машински превод. Заједница ће проверавати преводе, зато се пријавите за превођење само на језике које добро познајете.

Када пошаљете захтев за спајање измена, CLA бот ће аутоматски утврдити да ли треба да прихватите CLA и на одговарајући начин означити захтев (нпр. ознаком или коментаром). Само пратите упутства бота. Ово треба да урадите само једном за све репозиторијуме који користе наш CLA.

Овај пројекат је усвојио [Microsoft-ов кодекс понашања за пројекте отвореног кода](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Више информација потражите у честим питањима о кодексу понашања или контактирајте [пошаљите е-поруку на opencode](mailto:opencode@microsoft.com) ако имате додатних питања или коментара.

## Почнимо

Сада када сте завршили неопходне кораке за завршетак овог курса, започнимо са [уводом у генеративну вештачку интелигенцију и велике језичке моделе](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->