# Pagsisimula sa kursong ito

Tuwang-tuwa kami na sisimulan mo na ang kursong ito at makita kung ano ang maiinspirasyon mong gawin gamit ang Generative AI!

Para matiyak ang iyong tagumpay, inilalahad sa pahinang ito ang mga hakbang sa pagse-set up, mga teknikal na kinakailangan, at kung saan hihingi ng tulong kung kinakailangan.

## Mga Hakbang sa Pagse-set up

Para simulang kunin ang kursong ito, kakailanganin mong kumpletuhin ang mga sumusunod na hakbang.

### 1. I-fork ang Repo na ito

[I-fork ang buong repo na ito](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) papunta sa sarili mong GitHub account para mabago mo ang anumang code at makumpleto ang mga hamon. Maaari mo ring [lagyan ng star (🌟) ang repo na ito](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) para mas madaling mahanap ito at ang mga kaugnay na repo.

### 2. Gumawa ng codespace

Para maiwasan ang anumang isyu sa mga dependency kapag pinapatakbo ang code, inirerekomenda naming patakbuhin ang kursong ito sa isang [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Sa iyong fork: **Code -> Codespaces -> Bago sa main**

![Dialog na nagpapakita ng mga button para gumawa ng codespace](../../../translated_images/tl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Magdagdag ng lihim para sa mga halimbawa ng OpenAI

1. ⚙️ Icon na gear -> Command Pallete-> Codespaces : Manage user secret -> Magdagdag ng bagong lihim.
2. Pangalanan itong OPENAI_API_KEY, i-paste ang iyong key, at i-save.

Para sa [Aralin 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), laktawan ang hakbang na ito para sa API key. Gumagamit ang mga sample nito sa Python at .NET ng pag-sign in sa Microsoft Entra ID gamit ang isang Foundry project. Sundin ang sarili nitong pagse-set up ng mga dependency at environment sa aralin, kabilang ang Python 3.11+ o ang .NET 8 SDK o mas bago.

### 3.  Ano ang susunod?

| Gusto kong…          | Pumunta sa…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Simulan ang Aralin 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Magtrabaho offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Mag-set up ng LLM Provider | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Makilala ang ibang mag-aaral | [Sumali sa aming Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Pag-troubleshoot


| Sintomas                                   | Solusyon                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Na-stuck ang pagbuo ng container nang > 10 min            | **Codespaces ➜ “Muling buuin ang Container”**                            |
| `python: command not found`               | Hindi nakakonekta ang Terminal; i-click ang **+** ➜ *bash*                    |
| `401 Unauthorized` mula sa OpenAI            | Mali / nag-expire na `OPENAI_API_KEY`                                |
| Ipinapakita ng VS Code ang “Dev container mounting…”   | I-refresh ang tab ng browser—minsan nawawalan ng koneksyon ang Codespaces   |
| Nawawala ang kernel ng Notebook                   | Menu ng Notebook ➜ **Kernel ▸ Pumili ng Kernel ▸ Python 3**           |

   Mga sistemang Unix-based:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **I-edit ang File na `.env`**: Buksan ang file na `.env` sa isang text editor (hal., VS Code, Notepad++, o anumang iba pang editor). Idagdag ang mga sumusunod na linya sa file, at palitan ang mga placeholder ng aktuwal na endpoint at key ng iyong Microsoft Foundry Models (tingnan ang [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) kung paano makuha ang mga ito):

   > **Tandaan:** Gamitin ang [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para sa mga naka-host na modelo. Gumagamit ang [Aralin 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ng Microsoft Entra ID sa halip na mga API key ng modelo; sundin ang setup para sa araling iyon.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **I-save ang File**: I-save ang mga pagbabago at isara ang text editor.

5. **I-install ang `python-dotenv`**: Kung hindi mo pa ito nagagawa, kakailanganin mong i-install ang package na `python-dotenv` para i-load ang mga variable ng environment mula sa file na `.env` papunta sa iyong Python application. Maaari mo itong i-install gamit ang `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **I-load ang mga Variable ng Environment sa Iyong Python Script**: Sa iyong Python script, gamitin ang package na `python-dotenv` para i-load ang mga variable ng environment mula sa file na `.env`:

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

Iyon lang! Matagumpay kang nakagawa ng file na `.env`, naidagdag ang iyong mga kredensyal sa Microsoft Foundry Models, at na-load ang mga ito sa iyong Python application.

## Paano Patakbuhin nang Lokal sa Iyong Computer

Para patakbuhin nang lokal ang mga halimbawa sa Python, [i-install ang Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) at tingnan ang mga kinakailangan para sa iyong aralin. Nangangailangan ang Aralin 17 ng Python 3.11+ at sarili nitong mga dependency; nangangailangan naman ang alternatibong .NET nito ng .NET 8 SDK o mas bago.

Para magamit ang repository, kailangan mo itong i-clone:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kapag na-check out mo na ang lahat, maaari ka nang magsimula!

## Mga Opsyonal na Hakbang

### Pag-install ng Miniconda

Ang [Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ay isang magaan na installer para mag-install ng [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, pati na rin ng ilang package.
Ang Conda mismo ay isang package manager na nagpapadali sa pagse-set up at pagpapalit-palit sa iba't ibang Python [**virtual environment**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) at package. Madali rin itong gamitin sa pag-install ng mga package na hindi makukuha sa pamamagitan ng `pip`.

Maaari mong sundin ang [gabay sa pag-install ng MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para i-set up ito.

Kapag na-install na ang Miniconda, kailangan mong i-clone ang [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (kung hindi mo pa ito nagagawa)

Susunod, kailangan mong gumawa ng virtual environment. Para gawin ito gamit ang Conda, gumawa ng bagong environment file (_environment.yml_). Kung susundan mo ito gamit ang Codespaces, gawin ito sa loob ng direktoryong `.devcontainer`, kaya `.devcontainer/environment.yml`.

Punan ang iyong environment file gamit ang snippet sa ibaba:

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

Kung nagkakaroon ka ng mga error sa paggamit ng conda, maaari mong manu-manong i-install ang Microsoft AI Libraries gamit ang sumusunod na command sa isang terminal.

```
conda install -c microsoft azure-ai-ml
```

Tinutukoy ng environment file ang mga dependency na kailangan natin. Tinutukoy ng `<environment-name>` ang pangalang gusto mong gamitin para sa iyong Conda environment, at ang `<python-version>` naman ang bersyon ng Python na gusto mong gamitin. Para sa Aralin 17, piliin ang `3.11` o mas bago at i-install ang mga kinakailangan para sa araling iyon sa halip na umasa lamang sa pangkalahatang environment na ito.

Kapag nagawa na ito, maaari ka nang gumawa ng Conda environment sa pamamagitan ng pagpapatakbo sa mga command sa ibaba sa iyong command line/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Sumangguni sa [gabay sa mga Conda environment](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) kung makaranas ka ng anumang isyu.

### Paggamit ng Visual Studio Code kasama ang extension ng suporta para sa Python

Inirerekomenda naming gamitin ang editor na [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) na may naka-install na [extension ng suporta para sa Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) para sa kursong ito. Gayunpaman, rekomendasyon lamang ito at hindi mahigpit na kinakailangan

> **Tandaan**: Kapag binuksan mo ang repository ng kurso sa VS Code, may opsyon kang i-set up ang proyekto sa loob ng container. Posible ito dahil sa [espesyal na direktoryong `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) na makikita sa repository ng kurso. Tatalakayin pa ito sa susunod.

> **Tandaan**: Kapag na-clone at nabuksan mo na ang direktoryo sa VS Code, awtomatiko nitong imumungkahing mag-install ka ng extension ng suporta para sa Python.

> **Tandaan**: Kung iminumungkahi ng VS Code na buksan mong muli ang repository sa isang container, tanggihan ang kahilingang ito para magamit ang bersyon ng Python na lokal na naka-install.

### Paggamit ng Jupyter sa Browser

Maaari mo ring gawin ang proyekto gamit ang [Jupyter environment](https://jupyter.org?WT.mc_id=academic-105485-koreyst) sa mismong browser mo. Nagbibigay ang classic Jupyter at [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ng kaaya-ayang development environment na may mga feature gaya ng awtomatikong pagkumpleto, pag-highlight ng code, atbp.

Para simulan ang Jupyter nang lokal, pumunta sa terminal/command line, mag-navigate sa direktoryo ng kurso, at isagawa ang:

```bash
jupyter notebook
```

o

```bash
jupyterhub
```

Sisimulan nito ang isang Jupyter instance at ipapakita sa command line window ang URL para ma-access ito.

Kapag na-access mo na ang URL, makikita mo ang balangkas ng kurso at makakapag-navigate ka sa anumang file na `*.ipynb`. Halimbawa, `08-building-search-applications/python/oai-solution.ipynb`.

### Pagpapatakbo sa isang container

Isang alternatibo sa pagse-set up ng lahat sa iyong computer o Codespace ang paggamit ng [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Dahil sa espesyal na folder na `.devcontainer` sa loob ng repository ng kurso, maaaring i-set up ng VS Code ang proyekto sa loob ng container. Kung hindi ka gumagamit ng Codespaces, kakailanganin mong mag-install ng Docker. Sa totoo lang, mangangailangan ito ng kaunting pagsisikap, kaya inirerekomenda lamang namin ito sa mga may karanasan sa paggamit ng mga container.

Isa sa pinakamahuhusay na paraan para mapanatiling ligtas ang iyong mga API key kapag gumagamit ng GitHub Codespaces ay ang paggamit ng Codespace Secrets. Sundin ang gabay na [Pamamahala ng mga lihim sa Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) para matuto pa tungkol dito.


## Mga Aralin at Teknikal na Kinakailangan

May mga araling "Learn" ang kurso na nagpapaliwanag ng mga konsepto ng Generative AI, at mga araling "Build" na may mga halimbawa ng code na maaari mong subukan gamit ang **Python** at **TypeScript** kung posible.

Para sa mga aralin sa pag-code, ginagamit namin ang Azure OpenAI sa Microsoft Foundry. Kakailanganin mo ng Azure subscription at API key. Bukas ang access—hindi kailangang mag-apply—kaya maaari kang [gumawa ng Microsoft Foundry resource at mag-deploy ng modelo](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) para makuha ang iyong endpoint at key.

May kasama ring file na `README.md` ang bawat aralin sa pag-code kung saan maaari mong tingnan ang code at mga output nang walang kailangang patakbuhin.

## Paggamit ng Azure OpenAI Service sa unang pagkakataon

Kung ito ang unang pagkakataon mong gumamit ng Azure OpenAI service, sundin ang gabay na ito kung paano [gumawa at mag-deploy ng resource ng Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Paggamit ng OpenAI API sa unang pagkakataon

Kung ito ang unang pagkakataon mong gumamit ng OpenAI API, sundin ang gabay kung paano [gumawa at gumamit ng Interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Makilala ang Ibang Mag-aaral

Gumawa kami ng mga channel sa aming opisyal na [AI Community Discord server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) para makilala ang ibang mag-aaral. Mahusay itong paraan para makipag-ugnayan sa iba pang mga entrepreneur, builder, estudyante, at sinumang gustong mas matuto tungkol sa Generative AI at mapaunlad ang kanilang mga kakayahan.

[![Sumali sa channel ng Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Makikita rin sa Discord server na ito ang pangkat ng proyekto para tumulong sa mga mag-aaral.

## Mag-ambag

Inisyatiba ito ng open source na kurso. Kung may makita kang mga bahaging dapat pagbutihin o mga isyu, mangyaring gumawa ng [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) o mag-ulat ng [isyu sa GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Susubaybayan ng pangkat ng proyekto ang lahat ng kontribusyon. Napakahusay na paraan ng pag-aambag sa open source para mapaunlad ang iyong karera sa Generative AI.

Kinakailangan sa karamihan ng mga kontribusyon na sumang-ayon ka sa Contributor License Agreement (CLA) na nagsasaad na may karapatan kang ibigay, at talagang ibinibigay mo, sa amin ang mga karapatang gamitin ang iyong kontribusyon. Para sa mga detalye, bisitahin ang [website ng CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Mahalaga: kapag nagsasalin ng teksto sa repo na ito, tiyaking hindi ka gagamit ng machine translation. Beripikahin namin ang mga pagsasalin sa pamamagitan ng komunidad, kaya magboluntaryo lamang na magsalin sa mga wikang mahusay mong nalalaman.

Kapag nagsumite ka ng pull request, awtomatikong tutukuyin ng CLA-bot kung kailangan mong magbigay ng CLA at angkop nitong lalagyan ng mga detalye ang PR (hal., label, komento). Sundin lamang ang mga tagubiling ibibigay ng bot. Isang beses mo lang itong kailangang gawin para sa lahat ng repositoryong gumagamit ng aming CLA.

Pinagtibay ng proyektong ito ang [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Para sa higit pang impormasyon, basahin ang FAQ ng Code of Conduct o makipag-ugnayan sa [Email opencode](mailto:opencode@microsoft.com) kung mayroon kang iba pang tanong o komento.

## Magsimula Na Tayo

Ngayong nakumpleto mo na ang mga kinakailangang hakbang para matapos ang kursong ito, magsimula na tayo sa pamamagitan ng pagkuha ng [panimula sa Generative AI at LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->