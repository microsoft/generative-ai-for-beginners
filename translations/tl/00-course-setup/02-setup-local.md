# Pag-setup sa Lokal na Makina 🖥️

**Gamitin ang gabay na ito kung mas gusto mong patakbuhin ang lahat sa sarili mong laptop.**   
May dalawang opsyon: **(A) katutubong Python + virtual environment** o **(B) VS Code Dev Container na may Docker**.  
Piliin kung alin ang mas madali para sa iyo—pareho silang magtuturo ng parehong mga aralin.

**Magkaiba ang lokal na code at lokal na inference.** Ini-install ng mga opsyon sa ibaba ang mga
tool ng kurso sa iyong makina; kailangan pa rin ng mga cloud na halimbawa ang kani-kanilang provider. Para sa inference sa device, gamitin ang katutubong environment at ang
diagnostic ng Foundry Local [diagnostic ng Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Hindi maaabot ng Codespaces ang loopback address ng laptop mo, at ang
`localhost` ay tumutukoy sa container na iyon, hindi sa host machine.

## 1. Mga Kinakailangan

| Tool               | Bersyon / Mga Tala                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) inirerekomenda; minimum ang Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) para sa mga TypeScript sample sa mga aralin 6–9 at 11 |
| **Git**            | Pinakabago (kasama sa Xcode / Git para sa Windows / package manager ng Linux)                   |
| **VS Code**        | Opsyonal pero inirerekomenda <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Para lang* sa Opsyon B. Libreng pag-install: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Suriin ang mga tool sa terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Para sa mga TypeScript sample, tingnan ang `node --version` bago mag-install ng mga dependency. Sa direktoryo ng bawat sample, patakbuhin ang `npm ci`, `npm run build`, at `npm start`. Panatilihin ang kasamang TypeScript 5 compiler: ginagamit ng mga sample ang `ts-node`, na nangangailangan ng compiler API na wala sa TypeScript 7.

Tumatanggap ang Python 3.14 ng mga pag-aayos ng bug at panseguridad mula sa proyekto ng Python. Sinusuportahan pa rin ang Python
3.12 at 3.13 para sa mga panseguridad na pag-aayos, pero hindi sila ang inirerekomenda
bilang panimulang bersyon para sa bagong environment. Tingnan ang [katayuan ng bersyon ng Python](https://devguide.python.org/versions/)
kapag pumipili ng interpreter.

Magsimula sa inirerekomendang bersyon sa halip na ipagpalagay na may mga package para sa bawat aralin ang mas bagong release ng Python.
Lalo na, kailangan ng FAISS library na ginagamit sa Aralin 20
ng build para sa bersyon ng Python at operating system mo.

## 2. Opsyon A – Katutubong Python (pinakamabilis)

### Hakbang 1 I-clone ang repo na ito

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Hakbang 2 Gumawa at mag-activate ng virtual environment

Una, patakbuhin ang `python --version` para malaman kung aling interpreter ang ginagamit ng terminal mo.
Kung mag-a-upgrade ka ng dati nang environment, gumawa ng bago gamit ang mas bagong
pagkaka-install ng Python sa halip na kopyahin ang lumang environment. Pinananatili ng virtual environment
na hiwalay sa iba pang proyekto ang mga package ng kursong ito.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Dapat magsimula ngayon ang prompt sa (.venv)—ibig sabihin, nasa loob ka na ng environment.

### Hakbang 3 I-install ang mga dependency

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Kung may sarili itong `requirements.txt`ang isang aralin, gumawa ng hiwalay na virtual environment
para sa araling iyon at i-install sa halip ang file na iyon. Pinagsasama-sama nito ang mga bersyon ng SDK;
halimbawa, gumagamit ang Aralin 17 ng hiwalay na naka-pin na Agent Framework stack.

Lumaktaw sa Seksyon 3 tungkol sa [mga API key](#3-add-your-api-keys)

## 2. Opsyon B – VS Code Dev Container (Docker)

Inihanda namin ang repositoryo at kurso gamit ang isang [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) na nagpapanatili sa mga tool ng .NET, Node.js, at Java ng Universal image at pumipili sa Python 3.14.11. Nasa `.devcontainer/devcontainer.json`ang configuration. Kapag nagbukas ng notebook, piliin ang **Python (GenAI course)** kernel.

>**Bakit ito ang pipiliin?**
>Kaparehong environment ng Codespaces; walang paglihis sa mga dependency.

### Hakbang 0 I-install ang mga dagdag

Docker Desktop – tiyaking ```docker --version``` gumagana.
VS Code Remote – Containers extension (ID: ms-vscode-remote.remote-containers).

### Hakbang 1 Buksan ang repo sa VS Code

File ▸ Open Folder… → generative-ai-for-beginners

Matutukoy ng VS Code ang .devcontainer/ at magpapakita ng prompt.

### Hakbang 2 Muling buksan sa container

I-click ang “Reopen in Container”. Maaaring tumagal nang ilang minuto ang unang build habang ini-install ang Python at mga package ng kurso.
Kapag lumitaw ang prompt ng terminal, nasa loob ka na ng container.

## 2. Opsyon C – Miniconda

[Ang Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ay isang magaan na installer para mag-install ng [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, at ilan pang package.
Ang Conda mismo ay isang package manager na nagpapadali sa pag-set up at pagpapalit-palit ng iba't ibang Python [**virtual environment**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) at package. Kapaki-pakinabang din ito sa pag-install ng mga package na hindi makukuha sa pamamagitan ng `pip`.

### Hakbang 0 I-install ang Miniconda

Sundin ang [gabay sa pag-install ng MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) para i-set up ito.

```bash
conda --version
```

### Hakbang 1 Gumawa ng virtual environment

Gamitin ang ibinigay na `.devcontainer/environment.yml` file mula sa root ng repositoryo.

### Hakbang 2 Punan ang environment file mo

Pinipili ng file ang pinakabagong patch ng Python 3.14 na makukuha sa Conda `defaults`
channel. Maaaring mas huli ang pagdating ng mga Conda package kaysa sa release sa Python.org; gamitin ang Opsyon A
kung kailangan mo agad ang eksaktong interpreter na Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Hakbang 3 Gumawa ng Conda environment mo

Patakbuhin ang mga command sa ibaba sa iyong command line/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Sumangguni sa [gabay sa mga Conda environment](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) kung magkaroon ka ng anumang problema.

## 2 Opsyon D – Classic Jupyter / Jupyter Lab (sa browser mo)

> **Para kanino ito?**  
> Para sa sinumang mahilig sa klasikong Jupyter interface o gustong magpatakbo ng mga notebook nang walang VS Code.  

### Hakbang 1 Tiyaking naka-install ang Jupyter

Para simulan ang Jupyter nang lokal, pumunta sa terminal/command line, pumunta sa direktoryo ng kurso, at isagawa ang:

```bash
jupyter notebook
```

o

```bash
jupyterhub
```

Sisimulan nito ang isang Jupyter instance at ipapakita sa command line window ang URL para ma-access ito.

Pagkatapos mong buksan ang URL, makikita mo ang balangkas ng kurso at makakapunta ka sa anumang `*.ipynb` file. Halimbawa, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Idagdag ang mga API Key Mo

Mahalagang panatilihing ligtas at protektado ang mga API key mo kapag gumagawa ng anumang uri ng application. Inirerekomenda naming huwag mag-imbak ng mga API key nang direkta sa code mo. Maaaring magdulot ng mga isyu sa seguridad at maging ng mga hindi inaasahang gastos ang pag-commit ng mga detalyeng iyon sa pampublikong repositoryo kapag ginamit ito ng masamang-loob.
Narito ang sunod-sunod na gabay kung paano gumawa ng `.env` file para sa Python at idagdag ang mga kredensyal mo sa Microsoft Foundry Models:

> **Paalala:** Kino-configure ng seksyong ito ang mga halimbawang gumagamit ng key para sa [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) Kung hindi pinapagana ng resource mo ang mga API key, huwag paganahin ang mga key para lang sa kurso: gamitin ang [setup na walang key sa Aralin 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) o [Aralin 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Hindi nangangailangan ng cloud key ang Foundry Local, pero kailangan ng koneksyon sa network para sa paunang pag-download ng modelo/at hindi pa nabeberipika ang tagal ng suporta nito sa preview.

1. **Pumunta sa Direktoryo ng Proyekto Mo**: Buksan ang terminal o command prompt mo at pumunta sa root directory ng proyekto kung saan mo gustong gawin ang `.env` file.

   ```bash
   cd path/to/your/project
   ```

2. **Gumawa ng `.env` File**: Gamit ang gusto mong text editor, gumawa ng bagong file na pinangalanang `.env`. Kung ginagamit mo ang command line, maaari mong gamitin ang `touch` (sa mga sistemang Unix-based) o `echo` (sa Windows):

   Mga sistemang Unix-based:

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

5. **I-install `python-dotenv`**: Kung hindi mo pa ito nagagawa, kakailanganin mong i-install ang `python-dotenv` package para mag-load ng mga environment variable mula sa `.env` file papunta sa Python application mo. Maaari mo itong i-install gamit ang `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **I-load ang mga Environment Variable sa Python Script Mo**: Sa Python script mo, gamitin ang `python-dotenv` package para i-load ang mga environment variable mula sa `.env` file:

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

Iyon lang!! Matagumpay kang nakagawa ng `.env` file, naidagdag ang mga kredensyal mo sa Microsoft Foundry Models, at na-load ang mga ito sa Python application mo.

🔐 Huwag kailanman i-commit ang .env—kasama na ito sa .gitignore.
Makikita sa [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Ano ang susunod?

| Gusto kong…          | Pumunta sa…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Simulan ang Aralin 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Mag-set up ng LLM Provider | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Makakilala ng iba pang nag-aaral | [Sumali sa Discord namin](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Pag-troubleshoot

| Sintomas                                   | Solusyon                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Idagdag ang Python sa PATH o buksan muli ang terminal pagkatapos mag-install            |
| `pip` hindi makabuo ng wheels (Windows)       | `pip install --upgrade pip setuptools wheel` pagkatapos ay subukang muli.        |
| `ModuleNotFoundError: dotenv`             | Patakbuhin ang `pip install -r requirements.txt` (hindi na-install ang env).   |
| Nabibigo ang Docker build *Wala nang natitirang espasyo*        | Docker Desktop ▸ *Settings* ▸ *Resources* → dagdagan ang laki ng disk. |
| Paulit-ulit na hinihiling ng VS Code na buksan muli         | Maaaring aktibo ang dalawang Opsyon; pumili ng isa (venv **o** container)|
| OpenAI 401 / 429 na error                   | Suriin ang `OPENAI_API_KEY` halaga / at mga limitasyon sa bilis ng mga request.             |
| Hindi mahanap ng Conda ang hinihiling na Python    | Suriin ang mga available na bersyon sa napiling channel, o gamitin ang Opsyon A para sa release mula sa Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->