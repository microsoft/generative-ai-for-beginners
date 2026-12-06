# Први кораци са овим курсом

Веома нам је драго што почињете овај курс и једва чекамо да видимо шта ће вас инспирисати да направите помоћу генеративне вештачке интелигенције!

Да бисмо вам осигурали успех, на овој страници су описани кораци за подешавање, технички захтеви и где можете потражити помоћ ако вам затреба.

## Кораци за подешавање

Да бисте започели овај курс, потребно је да обавите следеће кораке.

### 1. Форкујте овај репозиторијум

[Форкујте цео овај репозиторијум](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) на свој GitHub налог да бисте могли да мењате било који код и решавате изазове. Можете и да [означите овај репозиторијум звездицом (🌟)](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) како бисте га лакше пронашли, као и повезане репозиторијуме.

### 2. Креирајте codespace

Да бисте избегли проблеме са зависностима приликом покретања кода, препоручујемо вам да овај курс похађате у окружењу [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

У свом форку: **Code -> Codespaces -> New on main**

![Дијалог са дугмадима за креирање codespace-а](../../../translated_images/sr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Додајте тајну за OpenAI примере

1. ⚙️ Икона зупчаника -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Назовите је OPENAI_API_KEY, налепите свој кључ и сачувајте.

За [Лекцију 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) прескочите овај корак са API кључем. Њени примери у Python-у и .NET-у користе пријављивање преко Microsoft Entra ID-а са Foundry пројектом. Пратите упутства саме лекције за подешавање зависности и окружења, укључујући Python 3.11+ или .NET 8 SDK или новију верзију.

### 3.  Шта даље?

| Желим да…          | Идите на…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Започнем Лекцију 1  | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Радим ван мреже     | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Подесим LLM провајдера | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Упознам друге полазнике | [Придружите се нашем Discord серверу](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Решавање проблема


| Симптом                                   | Решење                                                           |
|-------------------------------------------|-----------------------------------------------------------------|
| Изградња контејнера траје дуже од 10 минута | **Codespaces ➜ „Rebuild Container“**                            |
| `python: command not found`               | Терминал се није повезао; кликните на **+** ➜ *bash*                    |
| `401 Unauthorized` са OpenAI-а            | Погрешан / истекао `OPENAI_API_KEY`                                |
| VS Code приказује „Dev container mounting…“   | Освежите картицу прегледача—Codespaces понекад изгуби везу   |
| Недостаје језгро Notebook-а                   | Мени Notebook-а ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Системи засновани на Unix-у:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Уредите датотеку `.env`**: Отворите датотеку `.env` у уређивачу текста (нпр. VS Code, Notepad++ или било ком другом уређивачу). Додајте следеће редове у датотеку, замењујући ознаке местодржача својом Microsoft Foundry Models крајњом тачком и кључем (погледајте [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) да бисте сазнали како да их набавите):

   > **Напомена:** Користите [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) за хостоване моделе. [Лекција 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) користи Microsoft Entra ID уместо API кључева за моделе; пратите упутства за подешавање у самој лекцији.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Сачувајте датотеку**: Сачувајте измене и затворите уређивач текста.

5. **Инсталирајте `python-dotenv`**: Ако то већ нисте урадили, потребно је да инсталирате пакет `python-dotenv` како бисте учитали променљиве окружења из датотеке `.env` у своју Python апликацију. Можете га инсталирати помоћу `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Учитајте променљиве окружења у Python скрипту**: У својој Python скрипти користите пакет `python-dotenv` да бисте учитали променљиве окружења из датотеке `.env`:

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

То је све! Успешно сте креирали датотеку `.env`, додали своје акредитиве за Microsoft Foundry Models и учитали их у своју Python апликацију.

## Како локално покренути програм на рачунару

Да бисте локално покретали Python примере, [инсталирајте Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) и проверите захтеве за своју лекцију. За Лекцију 17 потребан је Python 3.11+ и њене засебне зависности; као алтернатива за .NET потребан је .NET 8 SDK или новија верзија.

Да бисте затим користили репозиторијум, потребно је да га клонирате:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Када све преузмете, можете да почнете!

## Опциони кораци

### Инсталирање Miniconda-е

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) је лагани инсталатер за инсталирање [Conda-е](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python-а и неколико пакета.
Conda је менаџер пакета који олакшава подешавање и пребацивање између различитих Python [**виртуелних окружења**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) и пакета. Корисна је и за инсталирање пакета који нису доступни преко `pip`.

Можете да пратите [упутство за инсталацију MiniConda-е](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) да бисте је подесили.

Када инсталирате Miniconda-у, потребно је да клонирате [репозиторијум](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ако то већ нисте урадили)

Затим треба да креирате виртуелно окружење. Да бисте то урадили помоћу Conda-е, креирајте нову датотеку окружења (_environment.yml_). Ако пратите упутства у Codespaces-у, креирајте је у директоријуму `.devcontainer`, односно `.devcontainer/environment.yml`.

Попуните датотеку окружења исечком кода испод:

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

Ако добијате грешке при коришћењу conda-е, можете ручно да инсталирате Microsoft AI библиотеке помоћу следеће команде у терминалу.

```
conda install -c microsoft azure-ai-ml
```

Датотека окружења наводи зависности које су нам потребне. `<environment-name>` означава назив који желите да користите за Conda окружење, а `<python-version>` верзију Python-а коју желите да користите. За Лекцију 17 изаберите `3.11` или новију верзију и инсталирајте захтеве наведене у самој лекцији, уместо да се ослањате само на ово опште окружење.

Када то завршите, можете да креирате Conda окружење покретањем следећих команди у командној линији/терминалу

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Ако наиђете на проблеме, погледајте [упутство за Conda окружења](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

### Коришћење Visual Studio Code-а са додатком за Python

За овај курс препоручујемо уређивач [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) са инсталираним [додатком за Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst). Међутим, ово је само препорука, а не обавезан услов

> **Напомена**: Отварањем репозиторијума курса у VS Code-у можете да подесите пројекат унутар контејнера. То је омогућено захваљујући [посебном директоријуму `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) који се налази у репозиторијуму курса. Више о томе касније.

> **Напомена**: Када клонирате и отворите директоријум у VS Code-у, аутоматски ће вам предложити да инсталирате додатак за Python.

> **Напомена**: Ако вам VS Code предложи да поново отворите репозиторијум у контејнеру, одбијте захтев да бисте користили локално инсталирану верзију Python-а.

### Коришћење Jupyter-а у прегледачу

На пројекту можете да радите и у [Jupyter окружењу](https://jupyter.org?WT.mc_id=academic-105485-koreyst) директно у прегледачу. И класични Jupyter и [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) пружају прилично пријатно окружење за развој са функцијама попут аутоматског довршавања, истицања синтаксе и сл.

Да бисте локално покренули Jupyter, отворите терминал/командну линију, идите у директоријум курса и покрените:

```bash
jupyter notebook
```

или

```bash
jupyterhub
```

Ово ће покренути Jupyter инстанцу, а URL адреса за приступ биће приказана у прозору командне линије.

Када отворите URL адресу, требало би да видите преглед садржаја курса и да можете да отворите било коју датотеку `*.ipynb`. На пример, `08-building-search-applications/python/oai-solution.ipynb`.

### Покретање у контејнеру

Алтернатива подешавању свега на рачунару или у Codespace-у јесте коришћење [контејнера](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Посебна фасцикла `.devcontainer` у репозиторијуму курса омогућава VS Code-у да подеси пројекат у контејнеру. Ако не користите Codespaces, за то ће бити потребна инсталација Docker-а, а искрено говорећи, то подразумева мало посла, па ову опцију препоручујемо само онима који имају искуства са контејнерима.

Један од најбољих начина да заштитите API кључеве када користите GitHub Codespaces јесте коришћење Codespace тајни. За више информација погледајте [упутство за управљање Codespaces тајнама](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst).


## Лекције и технички захтеви

Курс садржи лекције „Учи“ које објашњавају концепте генеративне вештачке интелигенције и лекције „Направи“ са практичним примерима кода у **Python-у** и **TypeScript-у**, где је то могуће.

За лекције са програмирањем користимо Azure OpenAI у Microsoft Foundry-ју. Биће вам потребни Azure претплата и API кључ. Приступ је отворен — није потребна пријава — тако да можете [да креирате Microsoft Foundry ресурс и примените модел](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) како бисте добили крајњу тачку и кључ.

Свака лекција са програмирањем садржи и датотеку `README.md` у којој можете да погледате код и излазе без покретања.

## Прво коришћење услуге Azure OpenAI

Ако први пут користите услугу Azure OpenAI, пратите ово упутство о томе како да [креирате и примените ресурс услуге Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Прво коришћење OpenAI API-ја

Ако први пут користите OpenAI API, пратите упутство о томе како да [креирате и користите интерфејс.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Упознајте друге полазнике

Направили смо канале на нашем званичном [Discord серверу AI заједнице](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) како бисте упознали друге полазнике. Ово је одличан начин да се повежете са предузетницима, креаторима, студентима и свима који желе да унапреде своје знање о генеративној вештачкој интелигенцији.

[![Придружите се Discord каналу](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Тим пројекта ће такође бити на овом Discord серверу и помагати полазницима.

## Допринесите

Овај курс је иницијатива отвореног кода. Ако уочите области за побољшање или проблеме, пошаљите [захтев за повлачење измена](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) или пријавите [GitHub проблем](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Тим пројекта ће пратити све доприносе. Допринос пројектима отвореног кода је сјајан начин да изградите каријеру у области генеративне вештачке интелигенције.

За већину доприноса потребно је да прихватите Уговор о лиценци за сараднике (CLA), којим потврђујете да имате право да нам уступите права на коришћење свог доприноса и да то заиста чините. Детаље потражите на [веб-сајту CLA, Уговора о лиценци за сараднике](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Важно: када преводите текст у овом репозиторијуму, немојте користити машински превод. Преводе ће проверити заједница, зато се пријавите за превођење само на језике које добро познајете.

Када пошаљете захтев за повлачење измена, CLA-бот ће аутоматски утврдити да ли треба да доставите CLA и на одговарајући начин означити захтев (нпр. ознаком или коментаром). Само пратите упутства бота. Ово је потребно да урадите само једном за све репозиторијуме који користе наш CLA.

Овај пројекат је усвојио [Microsoft-ов кодекс понашања за пројекте отвореног кода](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Више информација потражите у одељку „Честа питања о кодексу понашања“ или се обратите на [Email opencode](mailto:opencode@microsoft.com) ако имате додатних питања или коментара.

## Почнимо

Сада када сте обавили потребне кораке за овај курс, започнимо са [уводом у генеративну вештачку интелигенцију и LLM-ове](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->