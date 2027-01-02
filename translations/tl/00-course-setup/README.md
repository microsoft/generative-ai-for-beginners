# Pagsisimula sa kursong ito

Nasasabik kaming simulan mo ang kursong ito at makita kung ano ang mabibigyang-inspirasyon sa iyo na buuin gamit ang Generative AI!

Para matiyak ang iyong tagumpay, inilalahad sa pahinang ito ang mga hakbang sa pagse-set up, mga teknikal na kinakailangan, at kung saan hihingi ng tulong kung kinakailangan.

## Mga Hakbang sa Pagse-set up

Para masimulan ang kursong ito, kailangan mong kumpletuhin ang mga sumusunod na hakbang.

Pumili muna kung saan tatakbo ang iyong **modelo** Tandaan na kung magpatakbo ka ng Python sa laptop mo, hindi
awtomatikong magiging offline ang isang aralin: nagpapadala pa rin ng mga kahilingan ang mga cloud sample sa
naka-configure nilang provider. Tingnan ang [gabay sa provider at lifecycle](./03-providers.md?WT.mc_id=academic-105485-koreyst)
bago pumili ng modelo o magbayad para sa deployment.

| Layunin mo | Panimulang hakbang |
| --- | --- |
| Gumamit ng mga cloud model ng Microsoft Foundry | Sundin ang [pagse-set up ng cloud provider](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Kailangan ng bawat modelo ang deployment, pinapahintulutang paraan ng pagpapatotoo, at pagsusuri sa lifecycle. |
| Gumamit ng Foundry resource na naka-disable ang mga API key | Gamitin ang [keyless na Python sample ng Lesson 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) o ang sariling pagse-set up ng Lesson 17. Kailangang iangkop ang iba pang sample na gumagamit ng key; hindi binabago ng pag-sign in sa CLI lamang ang paraan ng pagpapatotoo ng mga ito. |
| Suriin ang na-download na modelo sa sarili mong device | Sundin ang [diagnostic ng text sa Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Opsyonal itong paunang pagsusuri, hindi pamalit sa mga cloud lab na inaprubahan para sa anim na buwan. Patakbuhin ito nang native, sa labas ng Codespaces. |

### 1. I-fork ang Repo na ito

[I-fork ang buong repo na ito](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) papunta sa sarili mong GitHub account para mabago mo ang anumang code at makumpleto ang mga hamon. Maaari mo ring [lagyan ng star (🌟) ang repo na ito](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) para mas madaling mahanap ito at ang mga kaugnay na repo.

### 2. Gumawa ng codespace

Para maiwasan ang anumang isyu sa dependency kapag pinapatakbo ang code, inirerekomenda naming patakbuhin ang kursong ito sa [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Sa iyong fork: **Code -> Codespaces -> New on main**

![Dialog na nagpapakita ng mga button para gumawa ng codespace](../../../translated_images/tl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Magdagdag ng secret para sa mga halimbawa ng OpenAI

1. ⚙️ Icon na gear -> Command Pallete-> Codespaces : Manage user secret -> Magdagdag ng bagong secret.
2. Pangalan OPENAI_API_KEY, i-paste ang iyong key, at i-click ang Save.

Para sa [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), laktawan ang hakbang na ito para sa API key. Gumagamit ang mga Python at .NET sample nito ng Microsoft Entra ID para mag-sign in sa isang Foundry project. Sundin ang sariling pagse-set up ng dependency at environment ng aralin, kabilang ang Python 3.12 pataas (inirerekomenda ang 3.14.11) o .NET 8 SDK o mas bago.

### 3. Ano ang susunod?

| Gusto kong…          | Pumunta sa…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Simulan ang Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Magtrabaho offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Mag-set up ng LLM Provider | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Makakilala ng iba pang mag-aaral | [Sumali sa aming Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Pag-troubleshoot


| Sintomas                                   | Solusyon                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Natigil ang pagbuo ng container > 10 min            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Hindi kumonekta ang Terminal; i-click ang **+** ➜ *bash*                    |
| `401 Unauthorized` mula sa OpenAI            | Mali / nag-expire `OPENAI_API_KEY`                                |
| Ipinapakita ng VS Code ang “Dev container mounting…”   | I-refresh ang tab ng browser—minsan nawawalan ng koneksyon ang Codespaces   |
| Nawawala ang kernel ng notebook                   | Menu ng Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Mga sistemang Unix-based:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **I-edit ang `.env` File**: Buksan ang `.env` file sa isang text editor (hal., VS Code, Notepad++, o anumang iba pang editor). Idagdag ang mga sumusunod na linya sa file, at palitan ang mga placeholder ng aktuwal na endpoint at key ng Microsoft Foundry Models mo (tingnan ang [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) para malaman kung paano kunin ang mga ito):

   > **Tandaan:** Gamitin ang [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para sa mga naka-host na modelo. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ay gumagamit ng Microsoft Entra ID sa halip na mga model API key; sundin ang sariling pagse-set up nito sa aralin.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **I-save ang File**: I-save ang mga pagbabago at isara ang text editor.

5. **I-install `python-dotenv`**: Kung hindi mo pa ito nagagawa, kakailanganin mong i-install ang `python-dotenv` package para i-load ang mga environment variable mula sa `.env` file papunta sa Python application mo. Maaari mo itong i-install gamit ang `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **I-load ang mga Environment Variable sa Iyong Python Script**: Sa Python script mo, gamitin ang `python-dotenv` package para i-load ang mga environment variable mula sa `.env` file:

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

Ayan na!! Matagumpay kang nakagawa ng `.env` file, naidagdag ang mga kredensyal mo sa Microsoft Foundry Models, at na-load ang mga ito sa Python application mo.

## Paano Patakbuhin nang Lokal sa Iyong Computer

Para patakbuhin nang lokal ang mga Python halimbawa, [i-install ang Python 3.14.11](https://www.python.org/downloads/release/python-31411/) at sundin ang [gabay sa lokal na pagse-set up](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 ang minimum na bersyon para sa kurso. May sariling mga dependency ang Lesson 17; nangangailangan naman ang alternatibong .NET nito ng .NET 8 SDK o mas bago.

Para magamit ang repository, kailangan mo muna itong i-clone:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kapag na-check out mo na ang lahat, maaari ka nang magsimula!

## Mga Opsyonal na Hakbang

### Pag-install ng Miniconda

[Ang Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ay isang magaan na installer para mag-install ng [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, pati na rin ng ilang package.
Package manager ang Conda, na nagpapadali sa pag-set up at pagpapalit-palit ng iba't ibang [**virtual environment**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) at package ng Python. Kapaki-pakinabang din ito sa pag-install ng mga package na hindi makukuha sa `pip`.

Maaari mong sundin ang [gabay sa pag-install ng MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para i-set up ito.

Kapag na-install na ang Miniconda, kailangan mong i-clone ang [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (kung hindi mo pa ito nagagawa)

Gamitin ang ibinigay na `.devcontainer/environment.yml` file. Pinipili nito ang pinakabagong Python
3.14 patch na available sa `defaults` channel ng Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Maaaring mahuli ang mga release ng Conda kumpara sa Python.org. Para gamitin ang eksaktong release na Python 3.14.11,
sundin ang opsyong native na Python sa [gabay sa lokal na pagse-set up](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Para sa araling may sariling requirements file, gumawa ng hiwalay na environment at
i-install ang mga requirement na iyon sa halip na paghalu-haluin ang mga SDK stack.

Kapag nagawa na ito, maaari ka nang gumawa ng Conda environment sa pamamagitan ng pagpapatakbo ng mga command sa ibaba sa iyong command-line/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Sumangguni sa [gabay sa mga Conda environment](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) kung magkaroon ka ng anumang isyu.

### Paggamit ng Visual Studio Code kasama ang extension na sumusuporta sa Python

Inirerekomenda naming gamitin ang [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) editor kasama ang naka-install na [extension na sumusuporta sa Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) para sa kursong ito. Gayunman, rekomendasyon lamang ito at hindi mahigpit na kinakailangan

> **Tandaan**: Kapag binuksan mo ang repository ng kurso sa VS Code, maaari mong piliing i-set up ang proyekto sa loob ng container. Dahil ito sa [espesyal na `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) directory na nasa repository ng kurso. Higit pa tungkol dito sa susunod.

> **Tandaan**: Kapag na-clone at nabuksan mo na ang directory sa VS Code, awtomatiko nitong imumungkahing mag-install ka ng extension na sumusuporta sa Python.

> **Tandaan**: Kung imungkahi ng VS Code na buksan muli ang repository sa isang container, tanggihan ang kahilingang ito para magamit ang bersyon ng Python na naka-install sa iyong lokal na computer.

### Paggamit ng Jupyter sa Browser

Maaari mo ring gawin ang proyekto gamit ang [Jupyter environment](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direkta sa browser mo. Nagbibigay ang classic Jupyter at [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ng kaaya-ayang development environment na may mga feature gaya ng awtomatikong pagkumpleto, pag-highlight ng code, at iba pa.

Para simulan ang Jupyter nang lokal, pumunta sa/command line terminal, mag-navigate sa directory ng kurso, at patakbuhin ang:

```bash
jupyter notebook
```

o

```bash
jupyterhub
```

Magsisimula ito ng Jupyter instance, at ipapakita sa command-line window ang URL na gagamitin para ma-access ito.

Kapag na-access mo na ang URL, makikita mo ang balangkas ng kurso at makakapunta ka sa alinmang `*.ipynb` file. Halimbawa, `08-building-search-applications/python/oai-solution.ipynb`.

### Pagpapatakbo sa isang container

Ang isang alternatibo sa pagse-set up ng lahat sa iyong computer o Codespace ay ang paggamit ng [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Dahil sa espesyal na `.devcontainer` folder sa repository ng kurso, maaaring i-set up ng VS Code ang proyekto sa loob ng container. Sa labas ng Codespaces, kakailanganin mong mag-install ng Docker; sa totoo lang, nangangailangan ito ng kaunting trabaho, kaya inirerekomenda lang namin ito sa mga may karanasan sa paggamit ng mga container.

Isa sa pinakamahuhusay na paraan para mapanatiling ligtas ang iyong mga API key kapag gumagamit ng GitHub Codespaces ay ang paggamit ng Codespace Secrets. Sundin ang [gabay sa pamamahala ng mga Codespaces secret](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) para matuto pa tungkol dito.


## Mga Aralin at Teknikal na Kinakailangan

May mga araling “Learn” sa kurso na nagpapaliwanag ng mga konsepto ng Generative AI, at mga araling “Build” na may praktikal na halimbawa ng code sa **Python** at **TypeScript** kapag posible.

Maraming aralin sa pagko-code ang gumagamit ng Azure OpenAI sa Microsoft Foundry. Kailangan mo ng Azure
subscription, karapat-dapat na deployment ng modelo, at paraan ng pagpapatotoo na sinusuportahan
ng sample na iyon. Nag-iiba-iba ang access sa modelo, rehiyon, quota, at lifecycle. Sundin ang
[pagse-set up ng provider](./03-providers.md?WT.mc_id=academic-105485-koreyst) sa halip na
ipagpalagay na pinapayagan ng bawat resource ang mga API key o na puwedeng i-deploy ang bawat modelo sa catalog.

May kasama ring `README.md` file ang bawat aralin sa pagko-code kung saan maaari mong tingnan ang code at mga output nang hindi nagpapatakbo ng anuman.

## Paggamit sa Azure OpenAI Service sa unang pagkakataon

Kung unang beses mong gagamitin ang Azure OpenAI service, sundin ang gabay na ito kung paano [gumawa at mag-deploy ng Azure OpenAI Service resource.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Paggamit sa OpenAI API sa unang pagkakataon

Kung unang beses mong gagamitin ang OpenAI API, sundin ang gabay kung paano [gumawa at gumamit ng Interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Makakilala ng Iba pang Mag-aaral

Gumawa kami ng mga channel sa opisyal naming [AI Community Discord server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) para magkakilala ang mga mag-aaral. Mahusay itong paraan para makipag-ugnayan sa mga negosyante, builder, estudyante, at sinumang kapareho mo ng interes at gustong mas matuto tungkol sa Generative AI.

[![Sumali sa Discord channel](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Naroon din ang team ng proyekto sa Discord server na ito para tumulong sa mga mag-aaral.

## Mag-ambag

Inisyatibang open source ang kursong ito. Kung may makita kang puwedeng pagandahin o may isyu, gumawa ng [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) o magsumite ng [isyu sa GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Susubaybayan ng team ng proyekto ang lahat ng ambag. Napakahusay na paraan ng pag-aambag sa open source para umunlad ang iyong karera sa Generative AI.

Karamihan sa mga ambag ay nangangailangan sa iyo na sumang-ayon sa Contributor License Agreement (CLA) na nagsasaad na may karapatan kang pagkalooban kami, at talagang ipinagkakaloob mo sa amin, ng mga karapatang gamitin ang iyong ambag. Para sa mga detalye, bisitahin ang [website ng CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Mahalaga: kapag nagsasalin ng teksto sa repo na ito, tiyaking hindi ka gagamit ng machine translation. Susuriin ng komunidad ang mga salin, kaya magboluntaryo lamang magsalin sa mga wikang bihasa ka.

Kapag nagsumite ka ng pull request, awtomatikong tutukuyin ng CLA-bot kung kailangan mong magbigay ng CLA at lalagyan nito ng naaangkop na mga detalye ang PR (hal., label, komento). Sundin lamang ang mga tagubiling ibibigay ng bot. Isang beses mo lang ito kailangang gawin sa lahat ng repository na gumagamit ng aming CLA.

Pinagtibay ng proyektong ito ang [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Para sa higit pang impormasyon, basahin ang FAQ ng Code of Conduct o makipag-ugnayan sa [Mag-email sa opencode](mailto:opencode@microsoft.com) kung mayroon ka pang mga tanong o komento.

## Magsimula Na

Ngayong nakumpleto mo na ang mga kinakailangang hakbang para matapos ang kursong ito, simulan na natin sa isang [pagpapakilala sa Generative AI at mga LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->