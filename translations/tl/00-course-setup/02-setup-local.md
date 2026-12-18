# Pagse-setup nang Lokal 🖥️

**Gamitin ang gabay na ito kung mas gusto mong patakbuhin ang lahat sa sarili mong laptop.**   
May dalawang opsyon ka: **(A) katutubong Python + virtual environment** o **(B) VS Code Dev Container gamit ang Docker**.  
Piliin kung alin ang mas madali para sa iyo—pareho silang magdadala sa parehong mga aralin.

## 1. Mga Kinakailangan

| Tool               | Bersyon / Mga Tala                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) inirerekomenda; minimum ang Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) para sa mga TypeScript sample sa mga aralin 6–9 at 11 |
| **Git**            | Pinakabago (kasama sa Xcode / Git para sa Windows / manager ng package sa Linux)                   |
| **VS Code**        | Opsyonal pero inirerekomenda <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Para lamang* sa Opsyon B. Libreng i-install: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Suriin ang mga tool sa isang terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Para sa mga TypeScript sample, tingnan ang `node --version` bago mag-install ng mga dependency. Sa direktoryo ng bawat sample, patakbuhin ang `npm ci`, `npm run build`, at `npm start`. Panatilihin ang kasamang TypeScript 5 compiler: ginagamit ng mga sample ang `ts-node`, na nangangailangan ng compiler API na hindi ibinibigay ng TypeScript 7.

Tumatanggap ang Python 3.14 ng mga pag-aayos ng bug at seguridad mula sa proyektong Python. Ang Python
3.12 at 3.13 ay sinusuportahan pa rin para sa mga pag-aayos ng seguridad, pero hindi inirerekomenda bilang
panimulang bersyon para sa bagong environment. Tingnan ang [status ng bersyon ng Python](https://devguide.python.org/versions/)
kapag pumipili ng interpreter.

Magsimula sa inirerekomendang bersyon sa halip na ipagpalagay na may mga package para sa bawat aralin ang mas bagong release ng Python.
Lalo na, ang FAISS library na ginagamit sa Aralin 20
ay nangangailangan ng build para sa bersyon ng Python at operating system mo.

## 2. Opsyon A – Katutubong Python (pinakamabilis)

### Hakbang 1 I-clone ang repo na ito

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Hakbang 2 Gumawa at mag-activate ng virtual environment

Una, patakbuhin ang `python --version` para malaman kung aling interpreter ang ginagamit ng terminal mo.
Kung mag-a-upgrade ka ng kasalukuyang environment, gumawa ng bago gamit ang mas bagong
pag-install ng Python sa halip na kopyahin ang lumang environment. Inihihiwalay ng virtual environment
ang mga package ng kursong ito sa iba pang proyekto.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Dapat magsimula na ngayon ang prompt sa (.venv)—ibig sabihin, nasa loob ka ng environment.

### Hakbang 3 I-install ang mga dependency

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Kung may sarili nitong `requirements.txt`ang isang aralin, gumawa ng hiwalay na virtual environment
para sa araling iyon at i-install sa halip ang file na iyon. Pinananatili nitong magkakasama ang mga bersyon ng SDK nito;
halimbawa, gumagamit ang Aralin 17 ng hiwalay at naka-pin na Agent Framework stack.

Lumaktaw sa Seksyon 3 tungkol sa [mga API key](#3-add-your-api-keys)

## 2. Opsyon B – VS Code Dev Container (Docker)

Inihanda namin ang repository at kursong ito gamit ang isang [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) na nagpapanatili ng mga .NET, Node.js, at Java tool ng Universal image at pumipili ng Python 3.14.11. Nasa `.devcontainer/devcontainer.json`ang configuration. Kapag nagbukas ng notebook, piliin ang **Python (GenAI course)** kernel.

>**Bakit ito ang pipiliin?**
>Kaparehong environment ng Codespaces; walang paglihis ng mga dependency.

### Hakbang 0 I-install ang mga karagdagang kailangan

Docker Desktop – tiyaking ```docker --version``` gumagana ito.
VS Code Remote – Containers extension (ID: ms-vscode-remote.remote-containers).

### Hakbang 1 Buksan ang repo sa VS Code

File ▸ Open Folder… → generative-ai-for-beginners

Matutukoy ng VS Code ang .devcontainer/ at magpapakita ng prompt.

### Hakbang 2 Muling buksan sa container

I-click ang “Reopen in Container”. Maaaring tumagal nang ilang minuto ang unang build habang ini-install ang Python at mga package ng kurso.
Kapag lumitaw ang terminal prompt, nasa loob ka na ng container.

## 2. Opsyon C – Miniconda

[Ang Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ay isang magaan na installer para mag-install ng [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, pati na rin ng ilang package.
Ang Conda mismo ay isang manager ng package na nagpapadali sa pag-set up at paglipat-lipat sa iba't ibang [**virtual environment**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) at package ng Python. Kapaki-pakinabang din ito sa pag-install ng mga package na hindi makukuha sa pamamagitan ng `pip`.

### Hakbang 0 I-install ang Miniconda

Sundin ang [gabay sa pag-install ng MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para i-set up ito.

```bash
conda --version
```

### Hakbang 1 Gumawa ng virtual environment

Gamitin ang ibinigay na `.devcontainer/environment.yml` file mula sa root ng repository.

### Hakbang 2 Punan ang environment file

Pinipili ng file ang pinakabagong patch ng Python 3.14 na makukuha sa Conda `defaults`
channel. Maaaring mas huling dumating ang mga Conda package kaysa sa release sa Python.org; gamitin ang Opsyon A
kung kailangan mo agad ang eksaktong Python 3.14.11 interpreter.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Hakbang 3 Gumawa ng Conda environment

Patakbuhin ang mga command sa ibaba sa iyong/terminal ng command line

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Sumangguni sa [gabay sa mga Conda environment](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) kung magkaroon ka ng anumang problema.

## 2 Opsyon D – Klasikong Jupyter / Jupyter Lab (sa iyong browser)

> **Para kanino ito?**  
> Para sa sinumang mahilig sa klasikong interface ng Jupyter o gustong magpatakbo ng mga notebook nang walang VS Code.  

### Hakbang 1 Tiyaking naka-install ang Jupyter

Para simulan ang Jupyter nang lokal, pumunta sa/terminal ng command line, magpunta sa direktoryo ng kurso, at patakbuhin ang:

```bash
jupyter notebook
```

o

```bash
jupyterhub
```

Sisimulan nito ang isang Jupyter instance at ipapakita sa window ng command line ang URL na gagamitin para ma-access ito.

Kapag binuksan mo ang URL, makikita mo ang balangkas ng kurso at makakapunta ka sa alinmang `*.ipynb` file. Halimbawa, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Idagdag ang Iyong mga API Key

Mahalagang panatilihing ligtas at secure ang iyong mga API key kapag gumagawa ng anumang uri ng application. Inirerekomenda naming huwag mag-imbak ng anumang API key nang direkta sa iyong code. Maaaring magdulot ng mga isyu sa seguridad at maging ng mga hindi inaasahang gastos ang pag-commit ng mga detalyeng iyon sa isang pampublikong repository kung gagamitin ito ng masamang-loob.
Narito ang sunod-sunod na gabay kung paano gumawa ng `.env` file para sa Python at idagdag ang mga kredensyal mo sa Microsoft Foundry Models:

> **Tandaan:** Ginagamit ng gabay na ito ang [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Ginagamit ng Aralin 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ang parehong minimum na bersyon ng Python at Microsoft Entra ID authentication sa halip na mga model API key; sundin ang setup para sa araling iyon. Mas gusto mong magtrabaho nang ganap na offline? Tingnan ang [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Pumunta sa Direktoryo ng Iyong Proyekto**: Buksan ang iyong terminal o command prompt at pumunta sa root directory ng proyekto kung saan mo gustong gawin ang `.env` file.

   ```bash
   cd path/to/your/project
   ```

2. **Gumawa ng `.env` File**: Gamitin ang paborito mong text editor para gumawa ng bagong file na pinangalanang `.env`. Kung gumagamit ka ng command line, maaari mong gamitin ang `touch` (sa mga system na Unix-based) o `echo` (sa Windows):

   Mga system na Unix-based:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **I-edit ang `.env` File**: Buksan ang `.env` file sa isang text editor (hal., VS Code, Notepad++, o anumang iba pang editor). Idagdag ang mga sumusunod na linya sa file, at palitan ang mga placeholder ng aktuwal na endpoint ng proyekto mo sa Microsoft Foundry at API key:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **I-save ang File**: I-save ang mga pagbabago at isara ang text editor.

5. **I-install `python-dotenv`**: Kung hindi mo pa ito nagagawa, kakailanganin mong i-install ang `python-dotenv` package para i-load ang mga environment variable mula sa `.env` file papunta sa iyong Python application. Maaari mo itong i-install gamit ang `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **I-load ang mga Environment Variable sa Iyong Python Script**: Sa iyong Python script, gamitin ang `python-dotenv` package para i-load ang mga environment variable mula sa `.env` file:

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

🔐 Huwag kailanman i-commit ang .env—kasama na ito sa .gitignore.
Nasa [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Ano ang susunod?

| Gusto kong…          | Pumunta sa…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Simulan ang Aralin 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Mag-set up ng LLM Provider | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Makilala ang ibang mag-aaral | [Sumali sa aming Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Pag-troubleshoot

| Sintomas                                   | Solusyon                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Idagdag ang Python sa PATH o muling buksan ang terminal pagkatapos mag-install            |
| `pip` hindi mabuo ang wheels (Windows)       | `pip install --upgrade pip setuptools wheel` pagkatapos ay subukang muli.        |
| `ModuleNotFoundError: dotenv`             | Patakbuhin ang `pip install -r requirements.txt` (hindi na-install ang env).   |
| Nabibigo ang Docker build *Wala nang natitirang espasyo*        | Docker Desktop ▸ *Settings* ▸ *Resources* → dagdagan ang laki ng disk. |
| Paulit-ulit na hinihiling ng VS Code na muling buksan         | Maaaring aktibo ang dalawang opsyon; pumili ng isa (venv **o** container)|
| Mga error na OpenAI 401 / 429                   | Suriin ang `OPENAI_API_KEY` halaga / at mga limitasyon sa rate ng kahilingan.             |
| Hindi mahanap ng Conda ang hiniling na bersyon ng Python    | Suriin ang mga available na bersyon sa napiling channel, o gamitin ang Opsyon A para sa release mula sa Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->