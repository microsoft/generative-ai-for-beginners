# Почетак рада на овом курсу

Веома нам је драго што почињете овај курс и једва чекамо да видимо шта ће вас инспирисати да направите уз генеративну вештачку интелигенцију!

Да бисмо вам помогли да успешно завршите курс, на овој страници су наведени кораци за подешавање, технички захтеви и начини да потражите помоћ ако вам затреба.

## Кораци за подешавање

Да бисте почели да похађате овај курс, треба да обавите следеће кораке.

### 1. Направите форк овог репозиторијума

[Направите форк целог овог репозиторијума](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) на свом GitHub налогу да бисте могли да мењате код и решавате изазове. Можете и да [означите звездицом (🌟) овај репозиторијум](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) како бисте га лакше пронашли, као и сродне репозиторијуме.

### 2. Направите Codespace

Да бисте избегли проблеме са зависностима приликом покретања кода, препоручујемо да овај курс похађате у окружењу [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

У свом форку изаберите: **Code -> Codespaces -> New on main**

![Дијалог са дугмадима за прављење Codespace окружења](../../../translated_images/sr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Додајте тајну за OpenAI примере

1. ⚙️ Икона зупчаника -> Command Pallete-> Codespaces : Manage user secret -> Додајте нову тајну.
2. Назив OPENAI_API_KEY, налепите свој кључ и изаберите Save.

За [лекцију 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), прескочите овај корак са API кључем. Њени примери за Python и .NET користе пријављивање преко Microsoft Entra ID-а са пројектом Foundry. Пратите упутства за подешавање зависности и окружења у самој лекцији, укључујући Python 3.12+ (препоручује се 3.14.11) или .NET 8 SDK или новији.

### 3. Шта даље?

| Желим да…          | Идите на…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Почнем лекцију 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Радим ван мреже        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Подесим добављача LLM-а | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Упознам друге полазнике | [Придружите се нашем Discord серверу](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Решавање проблема


| Симптом                                   | Решење                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Изградња контејнера је заглављена > 10 мин            | **Codespaces ➜ „Rebuild Container“”**                            |
| `python: command not found`               | Терминал се није повезао; кликните на **+** ➜ *bash*                    |
| `401 Unauthorized` из OpenAI-а            | Погрешан / истекао `OPENAI_API_KEY`                                |
| У VS Code-у пише „Dev container mounting…“   | Освежите картицу прегледача — Codespaces понекад изгуби везу   |
| Недостаје језгро бележнице                   | Мени бележнице ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Системи засновани на Unix-у:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Измените `.env` датотеку**: Отворите `.env` датотеку у уређивачу текста (нпр. VS Code, Notepad++ или било који други уређивач). Додајте следеће редове у датотеку, тако што ћете заменити чуваре места стварном крајњом тачком и кључем за Microsoft Foundry Models (погледајте [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) како да их набавите):

   > **Напомена:** Користите [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) за моделе чији се хостинг обезбеђује. [Лекција 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) користи Microsoft Entra ID уместо API кључева за модел; пратите упутства за подешавање у самој лекцији.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Сачувајте датотеку**: Сачувајте измене и затворите уређивач текста.

5. **Инсталирајте `python-dotenv`**: Ако то већ нисте урадили, треба да инсталирате `python-dotenv` пакет за учитавање променљивих окружења из `.env` датотеке у своју Python апликацију. Можете га инсталирати помоћу `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Учитајте променљиве окружења у Python скрипту**: У својој Python скрипти користите `python-dotenv` пакет да бисте учитали променљиве окружења из `.env` датотеке:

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

То је то! Успешно сте направили `.env` датотеку, додали акредитиве за Microsoft Foundry Models и учитали их у своју Python апликацију.

## Како локално покренути курс на рачунару

Да бисте локално покренули примере за Python, [инсталирајте Python 3.14.11](https://www.python.org/downloads/release/python-31411/) и пратите [водич за локално подешавање](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Минимална верзија Python-а за курс је 3.12. Лекција 17 има сопствене зависности; њена .NET алтернатива захтева .NET 8 SDK или новији.

Затим, да бисте користили репозиторијум, треба да га клонирате:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Када све преузмете, можете почети!

## Опциони кораци

### Инсталирање Miniconda-е

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) је лагани инсталатер за инсталирање [Conda-е](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python-а и неколико пакета.
Conda је менаџер пакета који олакшава подешавање и пребацивање између различитих Python [**виртуелних окружења**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) и пакета. Корисна је и за инсталирање пакета који нису доступни преко `pip`.

Можете пратити [водич за инсталацију MiniConda-е](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) да бисте је подесили.

Када инсталирате Miniconda-у, треба да клонирате [репозиторијум](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ако то већ нисте урадили)

Користите приложену `.devcontainer/environment.yml` датотеку. Она бира најновију доступну верзију Python-а
3.14 из Conda-иног `defaults` канала:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Издања Conda-е могу каснити за Python.org. Да бисте користили тачно издање Python 3.14.11,
пратите упутства за изворни Python у [водичу за локално подешавање](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
За лекцију која има сопствену датотеку са захтевима, направите засебно окружење и
инсталирајте те захтеве уместо да мешате различите SDK-ове.

Када то обавите, можете направити Conda окружење покретањем следећих команди у командној линији/терминала

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Погледајте [водич за Conda окружења](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ако наиђете на проблеме.

### Коришћење Visual Studio Code-а са додатком за Python

Препоручујемо да за овај курс користите уређивач [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) са инсталираним додатком за подршку за [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Ипак, ово је само препорука, а не обавезан услов

> **Напомена**: Када отворите репозиторијум курса у VS Code-у, можете да подесите пројекат у контејнеру. То је могуће захваљујући директоријуму [посебном `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) који се налази у репозиторијуму курса. Више о томе касније.

> **Напомена**: Када клонирате и отворите директоријум у VS Code-у, програм ће вам аутоматски предложити да инсталирате додатак за подршку за Python.

> **Напомена**: Ако VS Code предложи да поново отворите репозиторијум у контејнеру, одбијте то да бисте користили локално инсталирану верзију Python-а.

### Коришћење Jupyter-а у прегледачу

На пројекту можете радити и помоћу окружења [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) директно у прегледачу. И класични Jupyter и [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) пружају веома пријатно развојно окружење са функцијама као што су аутоматско довршавање, истицање кода итд.

Да бисте локално покренули Jupyter, отворите терминал/командну линију, пређите у директоријум курса и покрените:

```bash
jupyter notebook
```

или

```bash
jupyterhub
```

Ово ће покренути Jupyter инстанцу, а URL за приступ биће приказан у прозору командне линије.

Када отворите URL, требало би да видите садржај курса и да можете да приступите било којој `*.ipynb` датотеци. На пример, `08-building-search-applications/python/oai-solution.ipynb`.

### Покретање у контејнеру

Уместо да све подешавате на рачунару или у Codespace окружењу, можете користити [контејнер](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Посебна `.devcontainer` фасцикла у репозиторијуму курса омогућава VS Code-у да подеси пројекат у контејнеру. Ако не користите Codespaces, биће потребно да инсталирате Docker, а искрено говорећи, то захтева нешто труда, па ову опцију препоручујемо само онима који имају искуства у раду са контејнерима.

Један од најбољих начина да заштитите своје API кључеве у GitHub Codespaces-у јесте да користите Codespace Secrets. Пратите [водич за управљање тајнама у Codespaces-у](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) да бисте сазнали више о томе.


## Лекције и технички захтеви

Курс садржи лекције „Учи“, које објашњавају концепте генеративне вештачке интелигенције, и лекције „Гради“, са практичним примерима кода у **Python-у** и **TypeScript-у** када год је то могуће.

У лекцијама са кодирањем користимо Azure OpenAI у Microsoft Foundry-у. Биће вам потребни Azure претплата и API кључ. Приступ је отворен — пријава није потребна — зато можете [да направите Microsoft Foundry ресурс и примените модел](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) како бисте добили крајњу тачку и кључ.

У свакој лекцији са кодирањем налази се и `README.md` датотека у којој можете да погледате код и излазе без покретања било чега.

## Прво коришћење услуге Azure OpenAI

Ако први пут користите услугу Azure OpenAI, пратите овај водич да бисте сазнали како да [направите и примените ресурс услуге Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Прво коришћење OpenAI API-ја

Ако први пут користите OpenAI API, пратите водич да бисте сазнали како да [направите и користите интерфејс.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Упознајте друге полазнике

На нашем званичном серверу [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) направили смо канале за упознавање других полазника. То је одличан начин да се повежете са предузетницима, ствараоцима, студентима и свима који желе да унапреде своје знање о генеративној вештачкој интелигенцији.

[![Придружите се Discord каналу](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Пројектни тим ће такође бити на овом Discord серверу и помагати полазницима.

## Допринесите пројекту

Овај курс је пројекат отвореног кода. Ако уочите могућности за побољшање или проблеме, пошаљите [захтев за повлачење измена](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) или пријавите [GitHub проблем](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Пројектни тим ће пратити све доприносе. Доприношење пројектима отвореног кода је изванредан начин да изградите каријеру у области генеративне вештачке интелигенције.

За већину доприноса потребно је да прихватите Уговор о лиценци доприносиоца (CLA) којим изјављујете да имате право да нам уступите права на свој допринос и да то заиста чините. Детаље потражите на [веб-сајту CLA, Уговора о лиценци доприносиоца](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Важно: када преводите текст у овом репозиторијуму, немојте користити машински превод. Преводе ће проверавати заједница, па се прихватите превођења само на језике које добро познајете.

Када пошаљете захтев за повлачење измена, CLA-бот ће аутоматски утврдити да ли треба да прихватите CLA и у складу с тим означити захтев (нпр. ознаком или коментаром). Једноставно пратите упутства која вам бот да. То ћете морати да урадите само једном за све репозиторијуме који користе наш CLA.

Овај пројекат је усвојио [Microsoft-ов кодекс понашања за отворени код](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). За више информација прочитајте честа питања о Кодексу понашања или контактирајте [Email opencode](mailto:opencode@microsoft.com) ако имате додатних питања или коментара.

## Хајде да почнемо

Сада када сте обавили потребне кораке за похађање овог курса, хајде да почнемо са [уводом у генеративну вештачку интелигенцију и LLM-ове](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->