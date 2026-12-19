# Usanidi wa Ndani 🖥️

**Tumia mwongozo huu ikiwa unapendelea kuendesha kila kitu kwenye kompyuta yako ndogo.**   
Una njia mbili: **(A) Python asilia + mazingira pepe** au **(B) Dev Container ya VS Code yenye Docker**.  
Chagua iliyo rahisi zaidi kwako—zote zinaongoza kwenye masomo yale yale.

**Msimbo wa ndani na uendeshaji wa ndani ni vitu tofauti.** Chaguo zilizo hapa chini husakinisha zana za kozi
kwenye mashine yako; mifano ya wingu bado inahitaji mtoa huduma husika. Kwa uendeshaji
wa ndani ya kifaa, tumia mazingira asilia na [uchunguzi wa Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces haiwezi kufikia anwani ya loopback ya kompyuta yako ndogo, na
`localhost` inarejelea kontena hilo, si mashine mwenyeji.

## 1. Mahitaji ya awali

| Zana               | Toleo / Maelezo                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) inapendekezwa; kiwango cha chini ni Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) kwa mifano ya TypeScript katika masomo ya 6–9 na 11 |
| **Git**            | Toleo jipya zaidi (huja pamoja na Xcode / Git for Windows / kidhibiti vifurushi cha Linux)                   |
| **VS Code**        | Si lazima, lakini inapendekezwa <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Kwa* Chaguo B pekee. Usakinishaji wa bila malipo: <https://docs.docker.com/desktop/>                |

> 💡 **Dokezo** – Thibitisha zana kwenye terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Kwa mifano ya TypeScript, angalia `node --version` kabla ya kusakinisha vitegemezi. Katika saraka ya kila mfano, endesha `npm ci`, `npm run build`, na `npm start`. Tumia kikusanyaji cha TypeScript 5 kilichojumuishwa: mifano hutumia `ts-node`, ambayo inahitaji API ya kikusanyaji ambayo TypeScript 7 haitoi.

Python 3.14 hupokea marekebisho ya hitilafu na usalama kutoka kwa mradi wa Python. Python
3.12 na 3.13 bado yanaungwa mkono kwa marekebisho ya usalama, lakini hayapendekezwi
kama mahali pa kuanzia kwa mazingira mapya. Angalia [hali ya matoleo ya Python](https://devguide.python.org/versions/)
unapochagua mkalimani.

Anza na toleo linalopendekezwa badala ya kudhani kuwa toleo jipya zaidi la Python
lina vifurushi vya kila somo. Hasa, maktaba ya FAISS inayotumika katika Somo la 20
inahitaji muundo unaolingana na toleo lako la Python na mfumo wako wa uendeshaji.

## 2. Chaguo A – Python Asilia (la haraka zaidi)

### Hatua ya 1: Nakili repo hii

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Hatua ya 2: Unda na uwashe mazingira pepe

Kwanza, endesha `python --version` ili uangalie mkalimani gani terminal yako inatumia.
Ikiwa unasasisha mazingira yaliyopo, tengeneza jipya kwa kutumia usakinishaji mpya wa
Python badala ya kunakili mazingira ya zamani. Mazingira pepe
hutenganisha vifurushi vya kozi hii na miradi mingine.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Kidokezo kinapaswa sasa kuanza na (.venv)—hii inamaanisha uko ndani ya mazingira.

### Hatua ya 3: Sakinisha vitegemezi

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Ikiwa somo lina faili yake ya `requirements.txt`, tengeneza mazingira pepe tofauti
kwa ajili ya somo hilo na usakinishe faili hiyo badala yake. Hii huweka pamoja matoleo ya SDK yake;
kwa mfano, Somo la 17 hutumia mkusanyiko wa Agent Framework wenye matoleo yaliyobainishwa tofauti.

Ruka hadi Sehemu ya 3 kuhusu [funguo za API](#3-add-your-api-keys)

## 2. Chaguo B – Dev Container ya VS Code (Docker)

Tumeusanidi hazina hii na kozi kwa kutumia [kontena la usanidi](https://containers.dev?WT.mc_id=academic-105485-koreyst) linaloweka pamoja zana za .NET, Node.js na Java za picha ya Universal na kuchagua Python 3.14.11. Usanidi uko kwenye `.devcontainer/devcontainer.json`. Unapofungua daftari, chagua kernel ya **Python (ya kozi ya GenAI)** .

>**Kwa nini uchague hili?**
>Mazingira yanayofanana kabisa na Codespaces; hakuna tofauti za vitegemezi.

### Hatua ya 0: Sakinisha viongezi

Docker Desktop – thibitisha kuwa ```docker --version``` inafanya kazi.
Kiendelezi cha VS Code Remote – Containers (Kitambulisho: ms-vscode-remote.remote-containers).

### Hatua ya 1: Fungua repo katika VS Code

Faili ▸ Fungua Folda… → generative-ai-for-beginners

VS Code hutambua .devcontainer/ na kuonyesha kidokezo.

### Hatua ya 2: Fungua upya ndani ya kontena

Bofya “Fungua Upya Ndani ya Kontena”. Muundo wa kwanza unaweza kuchukua dakika kadhaa Python na vifurushi vya kozi vinaposakinishwa.
Kidokezo cha terminal kinapoonekana, utakuwa ndani ya kontena.

## 2. Chaguo C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ni kisakinishi chepesi cha kusakinisha [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, pamoja na vifurushi vichache.
Conda yenyewe ni kidhibiti vifurushi kinachorahisisha kusanidi na kubadilisha kati ya mazingira tofauti ya Python [**ya mtandaoni**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) na vifurushi. Pia husaidia kusakinisha vifurushi ambavyo havipatikani kupitia `pip`.

### Hatua ya 0: Sakinisha Miniconda

Fuata [mwongozo wa usakinishaji wa MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ili kukisanidi.

```bash
conda --version
```

### Hatua ya 1: Unda mazingira pepe

Tumia faili ya `.devcontainer/environment.yml` iliyotolewa kutoka kwenye mzizi wa hazina.

### Hatua ya 2: Jaza faili yako ya mazingira

Faili hii huchagua toleo dogo la hivi karibuni la Python 3.14 linalopatikana katika `defaults`
chaneli ya Conda. Vifurushi vya Conda vinaweza kuwasili baada ya toleo la Python.org; tumia Chaguo A
ikiwa unahitaji mkalimani halisi wa Python 3.14.11 mara moja.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Hatua ya 3: Unda mazingira yako ya Conda

Endesha amri zilizo hapa chini kwenye/terminal ya mstari wa amri

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Rejelea [mwongozo wa mazingira ya Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ukikumbana na matatizo yoyote.

## 2. Chaguo D – Jupyter ya Kawaida / Jupyter Lab (kwenye kivinjari chako)

> **Hili ni kwa ajili ya nani?**  
> Kwa yeyote anayependa kiolesura cha kawaida cha Jupyter au anayetaka kuendesha daftari bila VS Code.  

### Hatua ya 1: Hakikisha Jupyter imesakinishwa

Ili kuanzisha Jupyter ndani ya kompyuta yako, fungua/mstari wa amri kwenye terminal, nenda kwenye saraka ya kozi, kisha utekeleze:

```bash
jupyter notebook
```

au

```bash
jupyterhub
```

Hii itaanzisha Jupyter na URL ya kuifikia itaonyeshwa kwenye dirisha la mstari wa amri.

Ukishaingia kwenye URL, utaona muhtasari wa kozi na utaweza kwenda kwenye `*.ipynb` faili yoyote. Kwa mfano, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Ongeza Funguo Zako za API

Ni muhimu kuweka funguo zako za API salama unapounda aina yoyote ya programu. Tunapendekeza usihifadhi funguo zozote za API moja kwa moja kwenye msimbo wako. Kuweka maelezo hayo kwenye hazina ya umma kunaweza kusababisha matatizo ya usalama na hata gharama zisizotarajiwa ikiwa yatatumiwa na mtu mwenye nia mbaya.
Huu hapa mwongozo wa hatua kwa hatua wa jinsi ya kuunda faili ya `.env` ya Python na kuongeza vitambulisho vyako vya Microsoft Foundry Models:

> **Kumbuka:** Sehemu hii husanidi mifano inayotumia [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) funguo. Ikiwa rasilimali yako imezima funguo za API, usiziwashe kwa ajili ya kozi hii tu: tumia [usanidi usiotumia funguo wa Somo la 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) au [Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local haihitaji ufunguo wa wingu, lakini upakuaji wa awali wa/runtime ya modeli unahitaji muunganisho wa mtandao na muda wa usaidizi wa toleo lake la onyesho la awali bado haujathibitishwa.

1. **Nenda kwenye Saraka ya Mradi Wako**: Fungua terminal au kidokezo cha amri na uende kwenye saraka ya mzizi wa mradi wako ambako unataka kuunda faili ya `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Unda `.env` Faili**: Tumia kihariri cha maandishi unachopendelea kuunda faili mpya inayoitwa `.env`. Ikiwa unatumia mstari wa amri, unaweza kutumia `touch` (kwenye mifumo inayotegemea Unix) au `echo` (kwenye Windows):

   Mifumo inayotegemea Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Hariri `.env` Faili**: Fungua faili ya `.env` kwenye kihariri cha maandishi (kwa mfano, VS Code, Notepad++ au kihariri kingine chochote). Ongeza mistari ifuatayo kwenye faili, ukibadilisha viambishi vya nafasi kwa endpoint ya mradi wako halisi wa Microsoft Foundry na ufunguo wa API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Hifadhi Faili**: Hifadhi mabadiliko na ufunge kihariri cha maandishi.

5. **Sakinisha `python-dotenv`**: Ikiwa bado hujasakinisha, utahitaji kusakinisha kifurushi cha `python-dotenv` ili kupakia vigeu vya mazingira kutoka kwenye faili ya `.env` kwenye programu yako ya Python. Unaweza kukisakinisha kwa kutumia `pip`:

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

Basi, umemaliza! Umefanikiwa kuunda faili ya `.env` , kuongeza vitambulisho vyako vya Microsoft Foundry Models na kuvipakia kwenye programu yako ya Python.

🔐 Usikabidhi .env kamwe—tayari imo kwenye .gitignore.
Maelekezo kamili ya watoa huduma yako kwenye [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Nini kinafuata?

| Ninataka…          | Nenda kwenye…                                                                  |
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
| Muundo wa Docker umeshindwa *Hakuna nafasi iliyobaki*        | Docker Desktop ▸ *Mipangilio* ▸ *Rasilimali* → ongeza ukubwa wa diski. |
| VS Code inaendelea kukuomba ufungue upya         | Huenda una Chaguo zote mbili zikiwa zimewashwa; chagua moja (venv **au** kontena)|
| Hitilafu ya OpenAI 401 / hitilafu za 429                   | Angalia `OPENAI_API_KEY` thamani ya / viwango vya juu vya maombi.             |
| Conda haiwezi kupata Python iliyoombwa    | Angalia matoleo yanayopatikana kwenye chaneli iliyochaguliwa, au tumia Chaguo A kwa toleo la Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->