# Pagsisimula sa kursong ito

Tuwang-tuwa kaming sisimulan mo ang kursong ito at makita kung ano ang mabibigyang-inspirasyon mong buuin gamit ang Generative AI!

Para matiyak ang iyong tagumpay, inilalahad sa pahinang ito ang mga hakbang sa pagse-setup, mga teknikal na kinakailangan, at kung saan hihingi ng tulong kung kailangan.

## Mga Hakbang sa Pagse-setup

Para masimulan ang kursong ito, kakailanganin mong kumpletuhin ang mga sumusunod na hakbang.

### 1. I-fork ang Repo na Ito

[I-fork ang buong repo na ito](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) sa sarili mong GitHub account para mabago mo ang anumang code at makumpleto ang mga hamon. Maaari mo ring [lagyan ng star (🌟) ang repo na ito](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) para mas madali mo itong mahanap kasama ng mga kaugnay na repo.

### 2. Gumawa ng codespace

Para maiwasan ang mga isyu sa dependency kapag pinapatakbo ang code, inirerekomenda naming patakbuhin ang kursong ito sa [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Sa iyong fork: **Code -> Codespaces -> New on main**

![Dialog na nagpapakita ng mga button para gumawa ng codespace](../../../translated_images/tl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Magdagdag ng secret para sa mga halimbawa ng OpenAI

1. ⚙️ Icon na gear -> Command Palette-> Codespaces : Manage user secret -> Magdagdag ng bagong secret.
2. Pangalan OPENAI_API_KEY, i-paste ang iyong key, at i-save.

Para sa [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), laktawan ang hakbang na ito para sa API key. Gumagamit ang mga halimbawang Python at .NET nito ng pag-sign in sa Microsoft Entra ID kasama ng isang Foundry project. Sundin ang sariling pagse-setup ng dependency at environment para sa lesson, kabilang ang Python 3.12+ (inirerekomenda ang 3.14.11) o ang .NET 8 SDK o mas bago.

### 3. Ano ang susunod?

| Gusto kong…          | Pumunta sa…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Simulan ang Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Magtrabaho offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Mag-set up ng LLM Provider | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Makakilala ng ibang mag-aaral | [Sumali sa aming Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Pag-troubleshoot


| Sintomas                                   | Solusyon                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Natigil ang pagbuo ng container > 10 min            | **Codespaces ➜ “Muling buuin ang Container”**                            |
| `python: command not found`               | Hindi nakakonekta ang Terminal; i-click ang **+** ➜ *bash*                    |
| `401 Unauthorized` mula sa OpenAI            | Mali / nag-expire `OPENAI_API_KEY`                                |
| Ipinapakita ng VS Code ang “Dev container mounting…”   | I-refresh ang tab ng browser—minsan nawawalan ng koneksyon ang Codespaces   |
| Nawawala ang notebook kernel                   | Menu ng Notebook ➜ **Kernel ▸ Pumili ng Kernel ▸ Python 3**           |

   Mga sistemang Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **I-edit ang `.env` File**: Buksan ang `.env` file sa isang text editor (hal., VS Code, Notepad++, o anumang iba pang editor). Idagdag ang mga sumusunod na linya sa file, at palitan ang mga placeholder ng aktuwal mong Microsoft Foundry Models endpoint at key (tingnan ang [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) para malaman kung paano makukuha ang mga ito):

   > **Tandaan:** Gamitin ang [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para sa mga naka-host na modelo. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ay gumagamit ng Microsoft Entra ID sa halip na mga model API key; sundin ang sariling mga tagubilin sa pagse-setup ng lesson.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **I-save ang File**: I-save ang mga pagbabago at isara ang text editor.

5. **Mag-install `python-dotenv`**: Kung hindi mo pa ito nagagawa, kakailanganin mong i-install ang `python-dotenv` package para mag-load ng mga environment variable mula sa `.env` file papunta sa iyong Python application. Maaari mo itong i-install gamit ang `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Mag-load ng mga Environment Variable sa Iyong Python Script**: Sa iyong Python script, gamitin ang `python-dotenv` package para i-load ang mga environment variable mula sa `.env` file:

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

Iyon lang! Matagumpay kang nakagawa ng `.env` file, naidagdag ang mga kredensyal mo sa Microsoft Foundry Models, at na-load ang mga ito sa iyong Python application.

## Paano Patakbuhin nang Lokal sa Iyong Computer

Para patakbuhin nang lokal ang mga halimbawa sa Python, [i-install ang Python 3.14.11](https://www.python.org/downloads/release/python-31411/) at sundin ang [gabay sa lokal na pagse-setup](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 ang minimum na bersyon para sa kurso. May sarili itong mga dependency ang Lesson 17; kailangan naman ng .NET 8 SDK o mas bago para sa alternatibong .NET nito.

Pagkatapos, para magamit ang repository, kailangan mo itong i-clone:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kapag na-check out mo na ang lahat, maaari ka nang magsimula!

## Mga Opsyonal na Hakbang

### Pag-install ng Miniconda

[Ang Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ay isang magaan na installer para mag-install ng [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, at ilang package.
Ang Conda mismo ay isang package manager na nagpapadali sa pagse-setup at pagpapalit-palit sa iba't ibang [**virtual environment**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) at package ng Python. Kapaki-pakinabang din ito sa pag-install ng mga package na hindi makukuha sa pamamagitan ng `pip`.

Maaari mong sundin ang [gabay sa pag-install ng MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para i-set up ito.

Kapag na-install na ang Miniconda, kailangan mong i-clone ang [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (kung hindi mo pa ito nagagawa)

Gamitin ang ibinigay na `.devcontainer/environment.yml` file. Pinipili nito ang pinakabagong Python
3.14 patch na available sa Conda `defaults` channel:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Maaaring mahuli ang mga release ng Conda kumpara sa Python.org. Para magamit ang eksaktong Python 3.14.11 release,
sundin ang opsyon para sa native na Python sa [gabay sa lokal na pagse-setup](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Para sa lesson na may sariling requirements file, gumawa ng hiwalay na environment at
i-install ang mga requirement na iyon sa halip na pagsamahin ang iba't ibang SDK stack.

Kapag tapos na ito, maaari ka nang gumawa ng Conda environment sa pamamagitan ng pagpapatakbo ng mga command sa ibaba sa iyong command line/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Sumangguni sa [gabay sa mga Conda environment](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) kung magkaroon ka ng anumang isyu.

### Paggamit ng Visual Studio Code kasama ang extension ng suporta sa Python

Inirerekomenda naming gamitin ang [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) editor na may naka-install na [extension ng suporta sa Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) para sa kursong ito. Gayunman, rekomendasyon lamang ito at hindi mahigpit na kinakailangan

> **Tandaan**: Kapag binuksan mo ang repository ng kurso sa VS Code, maaari mong i-set up ang proyekto sa loob ng isang container. Posible ito dahil sa [espesyal na `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) directory na nasa repository ng kurso. Higit pa tungkol dito sa susunod.

> **Tandaan**: Pagkatapos mong i-clone at buksan ang directory sa VS Code, awtomatiko nitong imumungkahing mag-install ka ng extension ng suporta sa Python.

> **Tandaan**: Kung imungkahi ng VS Code na buksan muli ang repository sa isang container, tanggihan ang kahilingang ito para magamit ang naka-install na bersyon ng Python sa iyong computer.

### Paggamit ng Jupyter sa Browser

Maaari ka ring gumawa sa proyekto gamit ang [Jupyter environment](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direkta sa browser mo. Nagbibigay ang classic Jupyter at [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ng maginhawang development environment na may mga feature gaya ng awtomatikong pagkumpleto, pag-highlight ng code, at iba pa.

Para simulan ang Jupyter nang lokal, buksan ang terminal/command line, pumunta sa directory ng kurso, at patakbuhin ang:

```bash
jupyter notebook
```

o

```bash
jupyterhub
```

Magsisimula ito ng Jupyter instance at ipapakita sa command line window ang URL na gagamitin para ma-access ito.

Kapag binuksan mo ang URL, makikita mo ang balangkas ng kurso at makakapunta ka sa alinmang `*.ipynb` file. Halimbawa, `08-building-search-applications/python/oai-solution.ipynb`.

### Pagpapatakbo sa isang container

Ang isang alternatibo sa pagse-setup ng lahat sa iyong computer o Codespace ay ang paggamit ng [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Dahil sa espesyal na `.devcontainer` folder sa repository ng kurso, maaaring i-set up ng VS Code ang proyekto sa loob ng container. Kapag hindi gumagamit ng Codespaces, kakailanganin mong mag-install ng Docker. Sa totoo lang, medyo matrabaho ito, kaya inirerekomenda lang namin ito sa mga may karanasan sa paggamit ng mga container.

Isa sa pinakamahuhusay na paraan para mapanatiling ligtas ang iyong mga API key kapag gumagamit ng GitHub Codespaces ay ang paggamit ng Codespace Secrets. Sundin ang [gabay sa pamamahala ng mga Codespaces secret](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) para matuto pa tungkol dito.


## Mga Lesson at Teknikal na Kinakailangan

May mga lesson na “Learn” sa kursong ito na nagpapaliwanag ng mga konsepto ng Generative AI at mga lesson na “Build” na may praktikal na halimbawa ng code sa **Python** at **TypeScript** kung posible.

Para sa mga lesson sa pagko-code, ginagamit namin ang Azure OpenAI sa Microsoft Foundry. Kakailanganin mo ng Azure subscription at API key. Bukas ang pag-access—hindi kailangang mag-apply—kaya maaari kang [gumawa ng Microsoft Foundry resource at mag-deploy ng modelo](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) para makuha ang iyong endpoint at key.

May kasama ring `README.md` file ang bawat lesson sa pagko-code kung saan maaari mong tingnan ang code at mga output nang hindi nagpapatakbo ng anuman.

## Paggamit sa Azure OpenAI Service sa unang pagkakataon

Kung unang beses mong gagamitin ang Azure OpenAI service, sundin ang gabay na ito kung paano [gumawa at mag-deploy ng Azure OpenAI Service resource.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Paggamit sa OpenAI API sa unang pagkakataon

Kung unang beses mong gagamitin ang OpenAI API, sundin ang gabay kung paano [gumawa at gamitin ang Interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Makakilala ng Ibang Mag-aaral

Gumawa kami ng mga channel sa aming opisyal na [AI Community Discord server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) para makakilala ng ibang mag-aaral. Mahusay itong paraan para makipag-ugnayan sa mga kapwa negosyante, builder, estudyante, at sinumang gustong higit pang matuto tungkol sa Generative AI.

[![Sumali sa channel ng Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Nasa Discord server ding ito ang pangkat ng proyekto para tulungan ang sinumang mag-aaral.

## Mag-ambag

Inisyatiba ito na open source. Kung may makita kang dapat pagbutihin o mga isyu, gumawa ng [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) o mag-ulat ng [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Susubaybayan ng pangkat ng proyekto ang lahat ng kontribusyon. Napakahusay na paraan ng pag-aambag sa open source para mapaunlad ang iyong karera sa Generative AI.

Para sa karamihan ng mga kontribusyon, kailangan mong sumang-ayon sa Contributor License Agreement (CLA) na nagsasaad na may karapatan kang ibigay, at talagang ibinibigay mo sa amin, ang mga karapatang gamitin ang iyong kontribusyon. Para sa mga detalye, bisitahin ang [website ng CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Mahalaga: kapag nagsasalin ng teksto sa repo na ito, tiyaking hindi ka gagamit ng machine translation. Beripikahin namin ang mga salin sa tulong ng komunidad, kaya magboluntaryo lamang sa pagsasalin ng mga wikang bihasa ka.

Kapag nagsumite ka ng pull request, awtomatikong tutukuyin ng CLA-bot kung kailangan mong magsumite ng CLA at lalagyan nito ng naaangkop na detalye ang PR (hal., label, komento). Sundin lamang ang mga tagubiling ibinigay ng bot. Isang beses mo lang ito kailangang gawin para sa lahat ng repository na gumagamit ng aming CLA.

Pinagtibay ng proyektong ito ang [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Para sa higit pang impormasyon, basahin ang Code of Conduct FAQ o makipag-ugnayan sa [Email opencode](mailto:opencode@microsoft.com) kung mayroon ka pang mga tanong o komento.

## Magsimula Na Tayo

Ngayong nakumpleto mo na ang mga kinakailangang hakbang para matapos ang kursong ito, magsimula na tayo sa pamamagitan ng pagkuha ng [panimula sa Generative AI at mga LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->