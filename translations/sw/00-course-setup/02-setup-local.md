# Usanidi wa Ndani 🖥️

**Tumia mwongozo huu ikiwa unapendelea kuendesha kila kitu kwenye kompyuta yako ya mkononi.**   
Una njia mbili: **(A) Python asilia + mazingira pepe** au **(B) VS Code Dev Container yenye Docker**.  
Chagua iliyo rahisi zaidi kwako—zote zinafundisha masomo yale yale.

## 1. Mahitaji ya awali

| Zana               | Toleo / Maelezo                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) inapendekezwa; kiwango cha chini ni Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) kwa sampuli za TypeScript katika masomo ya 6-9 na 11 |
| **Git**            | Toleo jipya zaidi (huja pamoja na Xcode / Git for Windows / kidhibiti vifurushi cha Linux)                   |
| **VS Code**        | Si lazima, lakini inapendekezwa <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Kwa* Chaguo B pekee. Usakinishaji wa bila malipo: <https://docs.docker.com/desktop/>                |

> 💡 **Kidokezo** – Thibitisha zana kwenye terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Kwa sampuli za TypeScript, angalia `node --version` kabla ya kusakinisha vitegemezi. Katika kila saraka ya sampuli, endesha `npm ci`, `npm run build`, na `npm start`. Hifadhi mkusanyaji wa TypeScript 5 uliojumuishwa: sampuli hutumia `ts-node`, ambayo inahitaji API ya mkusanyaji ambayo TypeScript 7 haitoi.

Python 3.14 hupokea marekebisho ya hitilafu na usalama kutoka kwa mradi wa Python. Python
3.12 na 3.13 bado zinaungwa mkono kwa marekebisho ya usalama, lakini hazipendekezwi
kama mahali pa kuanzia kwa mazingira mapya. Angalia [hali ya matoleo ya Python](https://devguide.python.org/versions/)
unapochagua mkalimani.

Anza na toleo linalopendekezwa badala ya kudhani kuwa toleo jipya zaidi la Python
lina vifurushi vya kila somo. Hasa, maktaba ya FAISS inayotumika katika Somo la 20
inahitajika ijengwe kwa toleo lako la Python na mfumo wako wa uendeshaji.

## 2. Chaguo A – Python asilia (ya haraka zaidi)

### Hatua ya 1 Nakili repo hii

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Hatua ya 2 Unda na uwashe mazingira pepe

Kwanza, endesha `python --version` ili kuangalia ni mkalimani gani unaotumiwa na terminal yako.
Ikiwa unasasisha mazingira yaliyopo, tengeneza mapya kwa kutumia usakinishaji mpya wa
Python badala ya kunakili mazingira ya zamani. Mazingira pepe
hutenganisha vifurushi vya kozi hii na miradi mingine.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Kidokezo kinapaswa kuanza sasa na (.venv)—hiyo inamaanisha uko ndani ya mazingira.

### Hatua ya 3 Sakinisha vitegemezi

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Ikiwa somo lina faili yake ya `requirements.txt`, tengeneza mazingira pepe tofauti
kwa somo hilo na usakinishe faili hiyo badala yake. Hii huweka pamoja matoleo ya SDK yake;
kwa mfano, Somo la 17 hutumia mkusanyiko wa Agent Framework ambao matoleo yake yamebainishwa kando.

Ruka hadi Sehemu ya 3 kuhusu [funguo za API](#3-add-your-api-keys)

## 2. Chaguo B – VS Code Dev Container (Docker)

Tumeweka hazina hii na kozi hii kwa kutumia [kontena la usanidi](https://containers.dev?WT.mc_id=academic-105485-koreyst) ambalo huhifadhi zana za .NET, Node.js na Java za picha ya Universal na kuchagua Python 3.14.11. Usanidi uko katika `.devcontainer/devcontainer.json`. Unapofungua daftari, chagua kerneli ya **Python (kozi ya GenAI)** .

>**Kwa nini uchague hili?**
>Mazingira yanafanana na ya Codespaces; hakuna mkengeuko wa vitegemezi.

### Hatua ya 0 Sakinisha vitu vya ziada

Docker Desktop – thibitisha kuwa ```docker --version``` inafanya kazi.
Kiendelezi cha VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Hatua ya 1 Fungua repo katika VS Code

Faili ▸ Fungua Folda… → generative-ai-for-beginners

VS Code hutambua .devcontainer/ na kuonyesha kidokezo.

### Hatua ya 2 Fungua upya ndani ya kontena

Bofya “Fungua Upya Ndani ya Kontena”. Ujenzi wa kwanza unaweza kuchukua dakika kadhaa huku Python na vifurushi vya kozi vikisakinishwa.
Kidokezo cha terminal kinapoonekana, utakuwa ndani ya kontena.

## 2. Chaguo C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ni kisakinishi chepesi cha kusakinisha [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, pamoja na vifurushi vichache.
Conda yenyewe ni kidhibiti vifurushi kinachorahisisha kusanidi na kubadilisha kati ya mazingira tofauti ya [**Python pepe**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) na vifurushi. Pia ni muhimu kusakinisha vifurushi ambavyo havipatikani kupitia `pip`.

### Hatua ya 0 Sakinisha Miniconda

Fuata [mwongozo wa usakinishaji wa MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ili kuisanidi.

```bash
conda --version
```

### Hatua ya 1 Unda mazingira pepe

Tumia faili ya `.devcontainer/environment.yml` iliyotolewa kutoka kwenye mzizi wa repo.

### Hatua ya 2 Jaza faili ya mazingira yako

Faili huchagua kiraka cha hivi karibuni zaidi cha Python 3.14 kinachopatikana katika `defaults`
chaneli. Vifurushi vya Conda vinaweza kutolewa baadaye kuliko toleo la Python.org; tumia Chaguo A
ikiwa unahitaji mkalimani halisi wa Python 3.14.11 mara moja.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Hatua ya 3 Unda mazingira yako ya Conda

Endesha amri zilizo hapa chini kwenye/terminal ya

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Rejelea [mwongozo wa mazingira ya Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ukikumbana na matatizo yoyote.

## 2. Chaguo D – Jupyter ya Kawaida / Jupyter Lab (kwenye kivinjari chako)

> **Hii ni ya nani?**  
> Kwa yeyote anayependa kiolesura cha kawaida cha Jupyter au anayetaka kuendesha madaftari bila VS Code.  

### Hatua ya 1 Hakikisha Jupyter imesakinishwa

Ili kuanzisha Jupyter ndani ya kompyuta yako, fungua/mstari wa amri wa terminal, nenda kwenye saraka ya kozi, kisha tekeleza:

```bash
jupyter notebook
```

au

```bash
jupyterhub
```

Hii itaanzisha mfano wa Jupyter na URL ya kuufikia itaonyeshwa kwenye dirisha la mstari wa amri.

Ukishaingia kwenye URL, unapaswa kuona muhtasari wa kozi na uweze kwenda kwenye faili yoyote `*.ipynb` kwa mfano, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Ongeza Funguo Zako za API

Ni muhimu kuweka funguo zako za API salama unapounda aina yoyote ya programu. Tunapendekeza usihifadhi funguo zozote za API moja kwa moja kwenye msimbo wako. Kuweka maelezo hayo kwenye hazina ya umma kunaweza kusababisha matatizo ya usalama na hata gharama zisizotakikana ikiwa yatatumiwa na mtu mwenye nia mbaya.
Huu hapa mwongozo wa hatua kwa hatua wa jinsi ya kuunda faili ya `.env` ya Python na kuongeza vitambulisho vyako vya Microsoft Foundry Models:

> **Kumbuka:** Mwongozo huu unatumia [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) linatumia kiwango cha chini kilekile cha Python na uthibitishaji wa Microsoft Entra ID badala ya funguo za API za modeli; fuata usanidi wa somo hilo. Unapendelea kufanya kazi bila mtandao kabisa? Tazama [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Nenda kwenye Saraka ya Mradi Wako**: Fungua terminal au kidokezo cha amri na uende kwenye saraka kuu ya mradi wako ambako ungependa kuunda `.env` faili.

   ```bash
   cd path/to/your/project
   ```

2. **Unda Faili ya `.env` Faili**: Tumia kihariri maandishi unachopendelea kuunda faili mpya inayoitwa `.env`. Ikiwa unatumia mstari wa amri, unaweza kutumia `touch` (kwenye mifumo inayotumia Unix) au `echo` (kwenye Windows):

   Mifumo inayotumia Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Hariri Faili ya `.env` Faili**: Fungua faili ya `.env` kwenye kihariri maandishi (kwa mfano, VS Code, Notepad++ au kihariri kingine chochote). Ongeza mistari ifuatayo kwenye faili, ukibadilisha vishikilia nafasi kwa endpoint ya mradi wako wa Microsoft Foundry na ufunguo halisi wa API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Hifadhi Faili**: Hifadhi mabadiliko na ufunge kihariri maandishi.

5. **Sakinisha `python-dotenv`**: Ikiwa bado hujafanya hivyo, utahitaji kusakinisha kifurushi cha `python-dotenv` ili kupakia vigeu vya mazingira kutoka kwenye faili ya `.env` kwenye programu yako ya Python. Unaweza kukisakinisha kwa kutumia `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Pakia Vigeu vya Mazingira katika Hati Yako ya Python**: Katika hati yako ya Python, tumia kifurushi cha `python-dotenv` kupakia vigeu vya mazingira kutoka kwenye faili ya `.env` :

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

Ni hayo tu! Umefaulu kuunda faili ya `.env` , kuongeza vitambulisho vyako vya Microsoft Foundry Models na kuvipakia kwenye programu yako ya Python.

🔐 Usihifadhi .env kwenye commit—tayari imo kwenye .gitignore.
Maelekezo kamili ya watoa huduma yako katika [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Nini kinafuata?

| Ninataka…          | Nenda…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Anza Somo la 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Sanidi Mtoa Huduma wa LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Kutana na wanafunzi wengine | [Jiunge na Discord yetu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Utatuzi wa matatizo

| Dalili                                   | Suluhisho                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Ongeza Python kwenye PATH au fungua upya terminal baada ya usakinishaji            |
| `pip` haiwezi kuunda wheels (Windows)       | `pip install --upgrade pip setuptools wheel` kisha ujaribu tena.        |
| `ModuleNotFoundError: dotenv`             | Endesha `pip install -r requirements.txt` (mazingira hayakusakinishwa).   |
| Ujenzi wa Docker umeshindwa *Nafasi imeisha*        | Docker Desktop ▸ *Mipangilio* ▸ *Rasilimali* → ongeza ukubwa wa diski. |
| VS Code inaendelea kukuomba ufungue upya         | Huenda una chaguo zote mbili zinazotumika; chagua moja (venv **au** kontena)|
| OpenAI 401 / makosa ya 429                   | Angalia `OPENAI_API_KEY` thamani / vikomo vya kasi ya maombi.             |
| Conda haiwezi kupata toleo la Python lililoombwa    | Angalia matoleo yanayopatikana katika chaneli iliyochaguliwa, au tumia Chaguo A kwa toleo la Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->