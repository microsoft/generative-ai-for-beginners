# Lokal na Setup 🖥️

**Gamitin ang gabay na ito kung mas gusto mong patakbuhin ang lahat sa sarili mong laptop.**   
Mayroon kang dalawang opsyon: **(A) native Python + virtual-env** o **(B) VS Code Dev Container gamit ang Docker**.  
Piliin kung alin ang mas madali para sa iyo—pareho silang magtuturo ng parehong mga aralin.

## 1.  Mga Kinakailangan

| Tool               | Bersyon / Mga Tala                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (kunin ito mula sa <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) para sa mga TypeScript sample sa mga aralin 6-9 at 11 |
| **Git**            | Pinakabago (kasama sa Xcode / Git for Windows / manager ng package ng Linux)                   |
| **VS Code**        | Opsyonal pero inirerekomenda <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Para lang* sa Opsyon B. Libreng pag-install: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Tiyakin ang mga tool sa isang terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Para sa mga TypeScript sample, tingnan ang `node --version` bago mag-install ng mga dependency. Sa bawat sample directory, patakbuhin ang `npm ci`, `npm run build`, at `npm start`. Panatilihin ang kasamang TypeScript 5 compiler: ginagamit ng mga sample ang `ts-node`, na nangangailangan ng compiler API na hindi ibinibigay ng TypeScript 7.

## 2.  Opsyon A – Native Python (pinakamabilis)

### Hakbang 1  I-clone ang repo na ito

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Hakbang 2 Gumawa at i-activate ang virtual environment

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Dapat magsimula na ngayon ang prompt sa (.venv)—ibig sabihin, nasa loob ka ng env.

### Hakbang 3 I-install ang mga dependency

```bash
pip install -r requirements.txt
```

Lumaktaw sa Seksyon 3 tungkol sa [mga API key](#3-add-your-api-keys)

## 2. Opsyon B – VS Code Dev Container (Docker)

Inihanda namin ang repository at kurso na ito gamit ang isang [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) na may Universal runtime na sumusuporta sa development gamit ang Python3, .NET, Node.js at Java. Nakasaad ang kaugnay na configuration sa file na `devcontainer.json` na nasa folder na `.devcontainer/` sa root ng repository na ito.

>**Bakit ito ang pipiliin?**
>Kapareho ng environment sa Codespaces; walang paglihis ng dependency.

### Hakbang 0 I-install ang mga karagdagang kailangan

Docker Desktop – tiyaking gumagana ang ```docker --version```.
VS Code Remote – extension ng Containers (ID: ms-vscode-remote.remote-containers).

### Hakbang 1 Buksan ang repo sa VS Code

File ▸ Open Folder…  → generative-ai-for-beginners

Makikita ng VS Code ang .devcontainer/ at magpapakita ng prompt.

### Hakbang 2 Muling buksan sa container

I-click ang “Reopen in Container”. Bubuuin ng Docker ang image (≈ 3 minuto sa unang pagkakataon).
Kapag lumitaw ang terminal prompt, nasa loob ka na ng container.

## 2.  Opsyon C – Miniconda

Ang [Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ay isang magaan na installer para i-install ang [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, at ilang package.
Ang Conda mismo ay isang package manager na nagpapadali sa pag-set up at pagpapalit-palit sa iba't ibang [**virtual environment**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) at package ng Python. Kapaki-pakinabang din ito sa pag-install ng mga package na hindi makukuha sa pamamagitan ng `pip`.

### Hakbang 0  I-install ang Miniconda

Sundin ang [gabay sa pag-install ng MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para i-set up ito.

```bash
conda --version
```

### Hakbang 1 Gumawa ng virtual environment

Gumawa ng bagong environment file (*environment.yml*). Kung sumusunod ka gamit ang Codespaces, gawin ito sa loob ng directory na `.devcontainer`, kaya `.devcontainer/environment.yml`.

### Hakbang 2  Punan ang environment file

Idagdag ang sumusunod na snippet sa iyong  `environment.yml`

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

### Hakbang 3 Gumawa ng Conda environment

Patakbuhin ang mga command sa ibaba sa command line/terminal mo

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Sumangguni sa [gabay sa mga Conda environment](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) kung magkaroon ka ng anumang isyu.

## 2  Opsyon D – Classic Jupyter / Jupyter Lab (sa browser mo)

> **Para kanino ito?**  
> Para sa sinumang mahilig sa klasikong interface ng Jupyter o gustong magpatakbo ng mga notebook nang walang VS Code.  

### Hakbang 1  Tiyaking naka-install ang Jupyter

Para simulan ang Jupyter nang lokal, buksan ang terminal/command line, pumunta sa directory ng kurso, at isagawa ang:

```bash
jupyter notebook
```

o

```bash
jupyterhub
```

Sisimulan nito ang isang Jupyter instance at ipapakita ang URL para ma-access ito sa command line window.

Kapag na-access mo na ang URL, dapat makita mo ang balangkas ng kurso at makapunta sa anumang `*.ipynb` file. Halimbawa, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Idagdag ang Iyong mga API Key

Mahalagang panatilihing ligtas at secure ang mga API key mo kapag bumubuo ng anumang uri ng application. Inirerekomenda naming huwag mag-imbak ng anumang API key nang direkta sa code mo. Ang pag-commit ng mga detalyeng iyon sa isang pampublikong repository ay maaaring magdulot ng mga isyu sa seguridad at maging ng mga hindi inaasahang gastos kung magamit ito ng masasamang tao.
Narito ang sunod-sunod na gabay kung paano gumawa ng `.env` file para sa Python at idagdag ang mga kredensyal mo sa Microsoft Foundry Models:

> **Tandaan:** Ginagamit ng gabay na ito ang [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). Nangangailangan ang [Aralin 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ng Python 3.11+ at gumagamit ito ng authentication sa Microsoft Entra ID sa halip na mga model API key; sundin ang setup na nakasaad sa mismong aralin. Mas gusto mong magtrabaho nang ganap na offline? Tingnan ang [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Pumunta sa Directory ng Proyekto Mo**: Buksan ang terminal o command prompt mo at pumunta sa root directory ng proyekto kung saan mo gustong gumawa ng `.env` file.

   ```bash
   cd path/to/your/project
   ```

2. **Gumawa ng `.env` File**: Gamitin ang gusto mong text editor para gumawa ng bagong file na pinangalanang `.env`. Kung gumagamit ka ng command line, maaari mong gamitin ang `touch` (sa mga sistemang batay sa Unix) o `echo` (sa Windows):

   Mga sistemang batay sa Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **I-edit ang `.env` File**: Buksan ang `.env` file sa isang text editor (hal., VS Code, Notepad++, o anumang iba pang editor). Idagdag ang mga sumusunod na linya sa file, at palitan ang mga placeholder ng aktuwal na endpoint ng Microsoft Foundry project mo at API key:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **I-save ang File**: I-save ang mga pagbabago at isara ang text editor.

5. **I-install ang `python-dotenv`**: Kung hindi mo pa ito nagagawa, kakailanganin mong i-install ang package na `python-dotenv` para mag-load ng mga environment variable mula sa `.env` file papunta sa Python application mo. Maaari mo itong i-install gamit ang `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **I-load ang mga Environment Variable sa Python Script Mo**: Sa Python script mo, gamitin ang package na `python-dotenv` para i-load ang mga environment variable mula sa `.env` file:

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

Iyon lang! Matagumpay kang nakagawa ng `.env` file, naidagdag ang mga kredensyal mo sa Microsoft Foundry Models, at na-load ang mga ito sa Python application mo.

🔐 Huwag kailanman mag-commit ng .env—nakalagay na ito sa .gitignore.
Makikita ang kumpletong tagubilin para sa provider sa [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Ano ang susunod?

| Gusto kong…          | Pumunta sa…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Simulan ang Aralin 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Mag-set up ng LLM Provider | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Makakilala ng ibang mag-aaral | [Sumali sa aming Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Pag-troubleshoot

| Sintomas                                   | Solusyon                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Idagdag ang Python sa PATH o buksan muli ang terminal pagkatapos mag-install            |
| Hindi makabuo ng wheels ang `pip` (Windows)       | `pip install --upgrade pip setuptools wheel` saka subukan muli.        |
| `ModuleNotFoundError: dotenv`             | Patakbuhin ang `pip install -r requirements.txt` (hindi na-install ang env).   |
| Nabigo ang Docker build dahil sa *Wala nang espasyo*        | Docker Desktop ▸ *Settings* ▸ *Resources* → dagdagan ang laki ng disk. |
| Paulit-ulit na sinasabihan ng VS Code na buksan muli         | Maaaring aktibo ang dalawang Opsyon; pumili ng isa (venv **o** container)|
| Mga error sa OpenAI 401 / 429                   | Suriin ang halaga ng `OPENAI_API_KEY` / mga limitasyon sa rate ng request.             |
| Mga error sa paggamit ng Conda                        | I-install ang mga Microsoft AI library gamit ang `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->