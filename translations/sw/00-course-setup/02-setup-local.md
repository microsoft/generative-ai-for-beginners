# Usanidi wa ndani 🖥️

**Tumia mwongozo huu ikiwa unapendelea kuendesha kila kitu kwenye kompyuta yako mwenyewe.**   
Una njia mbili: **(A) Python ya asili + mazingira pepe** au **(B) VS Code Dev Container yenye Docker**.  
Chagua njia unayoona ni rahisi zaidi—zote zinaongoza kwenye masomo yaleyale.

## 1. Mahitaji ya awali

| Zana               | Toleo / Maelezo                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (ipakue kutoka <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) kwa mifano ya TypeScript katika masomo ya 6–9 na 11 |
| **Git**            | La hivi karibuni (inakuja na Xcode / Git for Windows / kidhibiti cha vifurushi cha Linux)                   |
| **VS Code**        | Si lazima lakini inapendekezwa <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Kwa Chaguo B* pekee. Usakinishaji wa bure: <https://docs.docker.com/desktop/>                |

> 💡 **Kidokezo** – Hakiki zana kwenye terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Kwa mifano ya TypeScript, angalia `node --version` kabla ya kusakinisha vitegemezi. Katika kila saraka ya mfano, endesha `npm ci`, `npm run build`, na `npm start`. Hifadhi kompaila ya TypeScript 5 iliyojumuishwa: mifano inatumia `ts-node`, ambayo inahitaji API ya kompaila ambayo TypeScript 7 haitoi.

## 2. Chaguo A – Python ya asili (njia ya haraka zaidi)

### Hatua ya 1 Nakili repo hii

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Hatua ya 2 Unda na uwashe mazingira pepe

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Prompt inapaswa sasa kuanza na (.venv)—hiyo inamaanisha uko ndani ya mazingira hayo.

### Hatua ya 3 Sakinisha vitegemezi

```bash
pip install -r requirements.txt
```

Ruka hadi Sehemu ya 3 kuhusu [funguo za API](#3-add-your-api-keys)

## 2. Chaguo B – VS Code Dev Container (Docker)

Tumesanidi repository hii na kozi kwa kutumia [kontena la usanidi](https://containers.dev?WT.mc_id=academic-105485-koreyst) lenye mazingira ya Universal yanayoweza kuendesha programu za Python3, .NET, Node.js na Java. Usanidi unaohusiana umefafanuliwa katika faili la `devcontainer.json` lililo kwenye `.devcontainer/` folda katika saraka kuu ya repository hii.

>**Kwa nini uchague hili?**
>Mazingira yanafanana na Codespaces; hakuna tofauti za vitegemezi zinazojitokeza.

### Hatua ya 0 Sakinisha zana za ziada

Docker Desktop – thibitisha kuwa ```docker --version``` inafanya kazi.
Kiendelezi cha VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Hatua ya 1 Fungua repo katika VS Code

File ▸ Open Folder… → generative-ai-for-beginners

VS Code inatambua .devcontainer/ na kuonyesha ujumbe wa kuchukua hatua.

### Hatua ya 2 Fungua tena ndani ya kontena

Bofya “Reopen in Container”. Docker inajenga image (≈ dakika 3 mara ya kwanza).
Prompt ya terminal inapoonekana, utakuwa ndani ya kontena.

## 2. Chaguo C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ni kisakinishi chepesi cha kusakinisha [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, pamoja na vifurushi vichache.
Conda yenyewe ni kidhibiti cha vifurushi kinachorahisisha kusanidi na kubadili kati ya [**mazingira pepe**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) tofauti ya Python na vifurushi. Pia ni muhimu kwa kusakinisha vifurushi ambavyo havipatikani kupitia `pip`.

### Hatua ya 0 Sakinisha Miniconda

Fuata [mwongozo wa kusakinisha MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ili kuisanidi.

```bash
conda --version
```

### Hatua ya 1 Unda mazingira pepe

Unda faili jipya la mazingira (*environment.yml*). Ikiwa unafuata hatua hizi kwa kutumia Codespaces, liunde ndani ya saraka ya `.devcontainer` , yaani `.devcontainer/environment.yml`.

### Hatua ya 2 Jaza faili lako la mazingira

Ongeza kipande kifuatacho cha msimbo kwenye faili lako la  `environment.yml`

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

### Hatua ya 3 Unda mazingira yako ya Conda

Endesha amri zilizo hapa chini katika mstari wako wa amri/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Rejelea [mwongozo wa mazingira ya Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ikiwa utakumbana na matatizo yoyote.

## 2 Chaguo D – Jupyter ya kawaida / Jupyter Lab (katika kivinjari chako)

> **Hili ni kwa ajili ya nani?**  
> Mtu yeyote anayependa kiolesura cha kawaida cha Jupyter au anayetaka kuendesha notebook bila VS Code.  

### Hatua ya 1 Hakikisha Jupyter imesakinishwa

Ili kuanzisha Jupyter kwenye kompyuta yako, nenda kwenye terminal/mstari wa amri, nenda kwenye saraka ya kozi, kisha endesha:

```bash
jupyter notebook
```

au

```bash
jupyterhub
```

Hii itaanzisha Jupyter na URL ya kuifikia itaonyeshwa ndani ya dirisha la mstari wa amri.

Ukishafungua URL, unapaswa kuona muhtasari wa kozi na uweze kuelekea kwenye faili lolote la `*.ipynb` . Kwa mfano, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Ongeza funguo zako za API

Kuweka funguo zako za API salama ni muhimu unapounda aina yoyote ya programu. Tunapendekeza usihifadhi funguo zozote za API moja kwa moja katika msimbo wako. Kuweka maelezo hayo kwenye commit katika repository ya umma kunaweza kusababisha matatizo ya usalama na hata gharama zisizohitajika yakitumiwa na mtu mwenye nia mbaya.
Huu ni mwongozo wa hatua kwa hatua wa kuunda faili la `.env` kwa Python na kuongeza vitambulisho vyako vya Microsoft Foundry Models:

> **Kumbuka:** Mwongozo huu unatumia [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) linahitaji Python 3.11+ na linatumia uthibitishaji wa Microsoft Entra ID badala ya funguo za API za modeli; fuata usanidi wake wa ndani wa somo. Ungependa kufanya kazi bila intaneti kabisa? Tazama [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Nenda kwenye saraka ya mradi wako**: Fungua terminal au command prompt yako na uende kwenye saraka kuu ya mradi wako unapotaka kuunda faili la `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Unda faili la `.env` linalohitajika**: Tumia kihariri cha maandishi unachopendelea kuunda faili jipya lenye jina `.env`. Ikiwa unatumia mstari wa amri, unaweza kutumia `touch` (kwenye mifumo inayotegemea Unix) au `echo` (kwenye Windows):

   Mifumo inayotegemea Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Hariri faili la `.env` linalohitajika**: Fungua faili la `.env` katika kihariri cha maandishi (kwa mfano, VS Code, Notepad++, au kihariri kingine chochote). Ongeza mistari ifuatayo kwenye faili, ukibadilisha sehemu za kuweka thamani kwa endpoint halisi ya mradi wako wa Microsoft Foundry na ufunguo wako wa API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Hifadhi faili**: Hifadhi mabadiliko na ufunge kihariri cha maandishi.

5. **Sakinisha `python-dotenv`**: Ikiwa bado hujafanya hivyo, utahitaji kusakinisha kifurushi cha `python-dotenv` ili kupakia vigeu vya mazingira kutoka faili la `.env` kwenye programu yako ya Python. Unaweza kukisakinisha kwa kutumia `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Pakia vigeu vya mazingira katika script yako ya Python**: Katika script yako ya Python, tumia kifurushi cha `python-dotenv` kupakia vigeu vya mazingira kutoka faili la `.env` :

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

Imekamilika! Umefanikiwa kuunda faili la `.env` , kuongeza vitambulisho vyako vya Microsoft Foundry Models, na kuvipakia kwenye programu yako ya Python.

🔐 Usitie kamwe .env kwenye commit—tayari iko kwenye .gitignore.
Maelekezo kamili ya mtoa huduma yanapatikana katika [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Nini kinafuata?

| Ninataka…          | Nenda kwenye…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Kuanza Somo la 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Kusanidi mtoa huduma wa LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Kukutana na wanafunzi wengine | [Jiunge na Discord yetu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Utatuzi wa matatizo

| Dalili                                   | Suluhisho                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Ongeza Python kwenye PATH au ufungue tena terminal baada ya usakinishaji            |
| `pip` haiwezi kujenga wheels (Windows)       | `pip install --upgrade pip setuptools wheel` kisha ujaribu tena.        |
| `ModuleNotFoundError: dotenv`             | Endesha `pip install -r requirements.txt` (mazingira hayakusakinishwa).   |
| Ujenzi wa Docker unashindwa *Hakuna nafasi iliyobaki*        | Docker Desktop ▸ *Mipangilio* ▸ *Rasilimali* → ongeza ukubwa wa diski. |
| VS Code inaendelea kuomba kufungua tena         | Huenda umewasha Chaguo zote mbili; chagua moja (venv **au** kontena)|
| OpenAI 401 / makosa ya 429                   | Angalia `OPENAI_API_KEY` thamani / vikomo vya kiwango cha maombi.             |
| Makosa unapotumia Conda                        | Sakinisha maktaba za Microsoft AI kwa kutumia `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->