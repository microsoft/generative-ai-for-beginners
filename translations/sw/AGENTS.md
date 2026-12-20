# AGENTS.md

## Muhtasari wa Mradi

Hifadhi hii ina mtaala wa kina wa masomo 21 unaofundisha misingi ya Generative AI na uundaji wa programu. Kozi hii imeundwa kwa wanaoanza na inashughulikia kila kitu kuanzia dhana za msingi hadi uundaji wa programu zilizo tayari kutumika katika uzalishaji.

**Teknolojia Muhimu:**
- Python 3.12+ (Python 3.14.11 inapendekezwa) pamoja na maktaba: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript yenye Node.js na maktaba: `openai` (Azure OpenAI na Microsoft Foundry Models, zote kupitia `/openai/v1/` endpoint ya)
- Beta ya `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ilistaafishwa tarehe 2026-08-26; usiitumie - tumia `openai` SDK dhidi ya endpoint ya Foundry `/openai/v1/` badala yake
- Azure OpenAI Service, OpenAI API, na Microsoft Foundry Models (GitHub Models ilistaafishwa mwishoni mwa Julai 2026)
- Jupyter Notebooks kwa ajili ya kujifunza kwa mwingiliano
- Dev Containers kwa mazingira thabiti ya uendelezaji

**Muundo wa Hifadhi:**
- Saraka 21 za masomo zenye nambari (00-21) zenye README, mifano ya msimbo, na kazi za mazoezi
- Utekelezaji mbalimbali: mifano ya Python, TypeScript, na wakati mwingine .NET
- Saraka ya tafsiri zenye matoleo ya lugha zaidi ya 40
- Usanidi wa kati kupitia faili ya `.env` faili (tumia `.env.copy` kama kiolezo)

## Amri za Usanidi

### Usanidi wa Awali wa Hifadhi

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Usanidi wa Mazingira ya Python

Tumia Python 3.14.11 kwa mazingira mapya. Python 3.12 ndiyo toleo la chini linalotumika.
Unda mazingira tofauti kwa masomo yenye faili zao za mahitaji.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Usanidi wa/Node.js/TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Usanidi wa Dev Container (Inapendekezwa)

Hifadhi hii inajumuisha usanidi wa `.devcontainer` GitHub Codespaces au VS Code Dev Containers:

1. Fungua hifadhi katika GitHub Codespaces au VS Code yenye kiendelezi cha Dev Containers
2. Dev Container itafanya kiotomatiki:
   - Sakinisha vitegemezi vya Python kutoka `requirements.txt`
   - Endesha hati ya baada ya uundaji (`.devcontainer/post-create.sh`)
   - Sanidi kernel ya Jupyter

## Mtiririko wa Kazi ya Uendelezaji

### Vigezo vya Mazingira

Masomo yote yanayohitaji ufikiaji wa API hutumia vigezo vya mazingira vilivyofafanuliwa katika `.env`:

- `OPENAI_API_KEY` - Kwa OpenAI API
- `OPENAI_IMAGE_MODEL` - Hiari: ubadilishaji wa moja kwa moja wa picha ya OpenAI (chaguomsingi: `gpt-image-2.5-flare-2026-09-08`; kizuizi cha mzunguko wa maisha bado kiko wazi)
- `AZURE_OPENAI_API_KEY` - Kwa Azure OpenAI katika Microsoft Foundry (Azure OpenAI Service sasa ni sehemu ya Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL ya endpoint ya Azure OpenAI (endpoint ya rasilimali ya Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Jina la uwekaji la modeli ya maandishi (mgombea wa kozi: `gpt-6-luna`, toleo la Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Jina la uwekaji la modeli ya embeddings (chaguomsingi la kozi: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Uwekaji tofauti wa picha kwa somo la 09; usitumie kamwe uwekaji wa maandishi
- `AZURE_OPENAI_API_VERSION` - Toleo la API (chaguomsingi: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Kwa modeli za Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL msingi ya rasilimali ya Microsoft Foundry (k.m. `https://<resource-name>.services.ai.azure.com`, bila kiambishi tamati cha `/models` kiambishi tamati) kwa katalogi ya modeli za watoa huduma wengi; sampuli huongeza `/openai/v1/` na kutumia `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Ufunguo wa API wa Microsoft Foundry Models (unachukua nafasi ya `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Sampuli ya kichocheo cha Python cha Somo la 06 inayojitegemea pekee: `key` (chaguomsingi) au `entra` kwa kutumia vitambulisho vya Azure CLI. Sampuli nyingine zinazotumia ufunguo hazisomi swichi hii.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` uwekaji unaotumiwa na kichocheo kinachojitegemea cha Somo la 06 na `temperature` mifano ambayo reasoning imezimwa
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` uwekaji unaotumiwa kwa embeddings za hati na hoja katika somo la 20

### Kanuni za modeli (muhimu)

- **Kagua kuondolewa kwa matumizi na kustaafishwa kando.** Ukaguzi wa tarehe **2026-12-11** unalenga **2027-06-11**. Rekodi mtoa huduma, njia ya upangishaji, toleo kamili, aina ya uwekaji, hatua ya mzunguko wa maisha na tarehe. Lebo ya GA au kukosekana kwa tarehe si dhamana ya usaidizi. Tazama [orodha hakiki ya mzunguko wa maisha ya mtoa huduma](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Mgombea wa uhamishaji wa maandishi ni `gpt-6-luna`**, unaotumia Responses API. Uzinduzi wake wa Azure GA uliothibitishwa tarehe `2026-09-22` pamoja na sera ya kawaida ya miezi kumi na miwili huweka mpaka wa kuondolewa kwa matumizi unaotokana na sera kuwa `2027-09-22`; kustaafishwa kulikopangwa ni `2028-03-11`. Hii inaunga mkono kipindi cha ukaguzi, si kukamilika kwa maabara ya moja kwa moja. Usikisie tarehe kutokana na mifuatano ya matoleo pekee. Tarehe ya kustaafishwa kwa toleo la 1 la embedding haithibitishi upatikanaji kwa usajili mpya katika kipindi chote. OpenAI ya moja kwa moja ina mzunguko tofauti wa maisha.
- **Usaidizi wa sampling hutegemea modeli husika.** Masomo ya 04/na mazoezi ya 06 hutumia `gpt-6-luna` kupitia Chat Completions zikiwa na `reasoning_effort="none"`, `temperature`/`top_p` na `max_completion_tokens`. Usitumie `max_tokens` wala kudhani kuwa modeli nyingine za reasoning zinakubali mipangilio hii.
- **Dumisha matumizi ya bajeti ndogo za matokeo.** Mazoezi rahisi ya maandishi yenye ukomo mkali wa tokeni huzima reasoning (`reasoning={"effort": "none"}` kwa Responses). Kwa mazoezi yanayohitaji reasoning, tenga bajeti ya tokeni za reasoning pamoja na matokeo yanayoonekana. Hifadhi vipengee vyote vya matokeo ya jibu unaporejesha matokeo ya utendakazi.
- **Hifadhi malengo yaliyokwama.** Zoezi la SFT la Somo la 18 na masomo ya 20/na 21 yanayotumia Mistral/na Meta bado yamezuiwa katika kipindi cha ukaguzi. Usaidizi wa inference au RFT si mbadala wa SFT; mchapishaji mwingine si sawa na maabara ya Mistral/na Meta. Somo la 20 huzalisha upya vekta zote za hati/na hoja pamoja na faharasa yake ya FAISS kwa kutumia uwekaji uleule wa embedding.
- **Picha hutumia uwekaji na API tofauti.** Mgombea wa Python wa Somo la 09/na uhamishaji wa TypeScript hutumia `gpt-image-2.5-flare` pamoja na v1 Images API, ubora wa wastani na matokeo ya base64 ya PNG/bila toleo la API lenye tarehe au `response_format`ya zamani. Uthibitishaji kamili wa mzunguko wa maisha na picha za moja kwa moja bado umezuiwa; njia ya .NET haijathibitishwa.
- **Foundry Local si endpoint ya wingu inayoweza kubadilishwa moja kwa moja.** Uchunguzi wa maandishi uliothibitishwa wa CLI 0.14.0 hutumia `/v1/chat/completions`, si `/openai/v1/responses`ya wingu. Muda wa usaidizi wa toleo la preview haujatatuliwa. Jibu la maandishi la Phi lililohifadhiwa kwenye akiba halithibitishi embeddings, picha, mawakala wanaopangishwa, SFT, Mistral, au Meta. Usitumie kamwe tarehe za kustaafishwa za Azure iliyopangishwa kwenye wingu kwa uzani uliopakuliwa.
- **Weka mipaka kwa uchunguzi wa ndani.** `19-slm/python/foundrylocal-chat.py` hugundua porti badilifu ya seva iliyopo na kitambulisho cha modeli iliyohifadhiwa kwenye akiba bila kuwasha seva au kupakua modeli. Tumia mashine mwenyeji asilia, si kiolesura cha loopback cha Codespace au kontena.

### Kuendesha Mifano ya Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Kuendesha Mifano ya TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Kuendesha Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Kufanya Kazi na Aina Tofauti za Masomo

- **"masomo ya "Jifunze"**: Zingatia nyaraka na dhana za README.md
- **"masomo ya "Jenga"**: Jumuisha mifano ya msimbo inayofanya kazi katika Python na TypeScript
- Kila somo lina README.md yenye nadharia, maelezo ya msimbo, na viungo vya maudhui ya video

## Mwongozo wa Mtindo wa Msimbo

### Python

- Tumia `python-dotenv` kwa usimamizi wa vigezo vya mazingira
- Ingiza `openai` maktaba kwa ajili ya mwingiliano na API
- Tumia `pylint` kwa ukaguzi wa lint (baadhi ya mifano hujumuisha `# pylint: disable=all` kwa urahisi)
- Fuata kanuni za majina za PEP 8
- Hifadhi vitambulisho vya API katika faili ya `.env` , kamwe ndani ya msimbo

### TypeScript

- Tumia `dotenv` kifurushi kwa vigezo vya mazingira
- Usanidi wa TypeScript katika `tsconfig.json` kwa kila programu
- Tumia kifurushi cha `openai` kwa Azure OpenAI na Microsoft Foundry Models (elekeza mteja kwenye `/openai/v1/` endpoint ya). Tumia `client.responses.create` kwa sampuli za maandishi na utendakazi wa kuita vitendaji zinazotumia `gpt-6-luna`; tumia `client.chat.completions.create` kwa modeli mahususi za mtoa huduma na maonyesho ya halijoto yaliyosanidiwa waziwazi
- Tumia `nodemon` kwa uendelezaji wenye upakiaji upya wa kiotomatiki
- Jenga kabla ya kuendesha: `npm run build` kisha `npm start`

### Kanuni za Jumla

- Weka mifano ya msimbo rahisi na yenye kufundisha
- Jumuisha maoni yanayoeleza dhana muhimu
- Msimbo wa kila somo unapaswa kujitegemea na kuweza kuendeshwa
- Tumia majina yanayolingana: kiambishi awali cha `aoai-` kwa Azure OpenAI, `oai-` kwa OpenAI API, `githubmodels-` kwa Microsoft Foundry Models (kiambishi awali cha zamani kilichobaki tangu enzi ya GitHub Models)

## Mwongozo wa Nyaraka

### Mtindo wa Markdown

- Tumia viungo vya Markdown vinavyoeleza vizuri, maandishi ya kiungo yakiwa ndani ya mabano ya mraba na URL ndani ya mabano ya kawaida
- Viungo vya njia husika lazima vianze na `./` au `../`
- Viungo vyote vya vikoa vya Microsoft lazima viwe na kitambulisho cha ufuatiliaji: `?WT.mc_id=academic-105485-koreyst`
- Viungo vinavyoelekeza ndani ya saraka ya `translations/` iliyotengenezwa havihitaji vitambulisho vya ufuatiliaji; faili lengwa lazima bado ziwepo
- Usitumie mipangilio ya lugha ya eneo maalum la nchi katika URL (epuka `/en-us/`)
- Picha zilizohifadhiwa katika folda ya `./images` ziwe na majina yanayoeleza vizuri
- Tumia herufi za Kiingereza, nambari na vistari katika majina ya faili

### Usaidizi wa Tafsiri

- Hifadhi hii inasaidia lugha zaidi ya 40 kupitia GitHub Actions za kiotomatiki
- Tafsiri zimehifadhiwa katika saraka ya `translations/` saraka
- Usiwasilishe tafsiri zisizokamilika
- Tafsiri za mashine hazikubaliwi
- Picha zilizotafsiriwa zimehifadhiwa katika saraka ya `translated_images/` saraka

## Upimaji na Uthibitishaji

### Ukaguzi Kabla ya Kuwasilisha

Hifadhi hii hutumia GitHub Actions kwa uthibitishaji. Kabla ya kuwasilisha PR:

1. **Kagua Viungo vya Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Upimaji wa Mwongozo**:
   - Jaribu mifano ya Python: Washa venv na endesha hati
   - Jaribu mifano ya TypeScript: `npm install`, `npm run build`, `npm start`
   - Thibitisha kuwa vigezo vya mazingira vimesanidiwa kwa usahihi
   - Hakikisha funguo za API zinafanya kazi na mifano ya msimbo

3. **Mifano ya Msimbo**:
   - Hakikisha msimbo wote unaendeshwa bila hitilafu
   - Jaribu kwa Azure OpenAI na OpenAI API inapofaa
   - Thibitisha kuwa mifano inafanya kazi na Microsoft Foundry Models pale inapoungwa mkono

### Majaribio ya Kiotomatiki

Endesha majaribio ya huduma za pamoja na ukaguzi wa urejeshaji wa sampuli za kisayansi kutoka mzizi wa hifadhi:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Ukaguzi wa kisayansi huendesha msimbo wa notebook kwa kutumia maktaba halisi za nambari na majibu ya kubuni ya
mtoa huduma. Hauthibitishi upatikanaji wa modeli za moja kwa moja, vitambulisho, au
tabia ya huduma. Fanya ukaguzi wa watoa huduma za moja kwa moja kando na usiwahi kuweka siri zao kwenye hifadhi.
Majaribio ya maombi ya modeli hutumia Python OpenAI SDK halisi pamoja na usafirishaji wa HTTP wa kuiga;
huthibitisha usanifishaji wa maombi na ushughulikiaji wa majibu, si inference iliyopangishwa.

## Mwongozo wa Pull Request

### Kabla ya Kuwasilisha

1. Jaribu mabadiliko ya msimbo katika Python na TypeScript inapofaa
2. Endesha uthibitishaji wa Markdown (huanzishwa kiotomatiki kwenye PR)
3. Hakikisha vitambulisho vya ufuatiliaji vipo kwenye URL zote za Microsoft
4. Hakikisha viungo vya njia husika ni halali
5. Thibitisha kuwa picha zimeunganishwa ipasavyo

### Muundo wa Kichwa cha PR

- Tumia vichwa vinavyoeleza vizuri: `[Lesson 06] Fix Python example typo` au `Update README for lesson 08`
- Rejelea nambari za masuala inapofaa: `Fixes #123`

### Maelezo ya PR

- Eleza kilichobadilishwa na sababu yake
- Weka kiungo cha masuala yanayohusiana
- Kwa mabadiliko ya msimbo, bainisha mifano iliyojaribiwa
- Kwa PR za tafsiri, jumuisha faili zote za tafsiri kamili

### Masharti ya Kuchangia

- Saini CLA ya Microsoft (hufanyika kiotomatiki kwenye PR ya kwanza)
- Nakili hifadhi kwenye akaunti yako kabla ya kufanya mabadiliko
- PR moja kwa kila mabadiliko yenye mantiki (usichanganye marekebisho yasiyohusiana)
- Weka PR zikilenga jambo moja na ziwe ndogo inapowezekana

## Mtiririko wa Kawaida wa Kazi

### Kuongeza Mfano Mpya wa Msimbo

1. Nenda kwenye saraka ya somo linalofaa
2. Unda mfano katika `python/` au `typescript/` saraka ndogo
3. Fuata kanuni ya majina: `{provider}-{example-name}.{py|ts|js}`
4. Jaribu kwa kutumia vitambulisho halisi vya API
5. Andika nyaraka za vigezo vyovyote vipya vya mazingira katika README ya somo

### Kusasisha Nyaraka

1. Hariri README.md katika saraka ya somo
2. Fuata mwongozo wa Markdown (vitambulisho vya ufuatiliaji, viungo vya njia husika)
3. Masasisho ya tafsiri hushughulikiwa na GitHub Actions (usihariri mwenyewe)
4. Jaribu ili kuhakikisha viungo vyote ni halali

### Kufanya Kazi na Dev Containers

1. Hifadhi inajumuisha `.devcontainer/devcontainer.json`
2. Hati ya baada ya uundaji husakinisha vitegemezi vya Python kiotomatiki
3. Viendelezi vya Python na Jupyter vimesanidiwa mapema
4. Mazingira yanategemea `mcr.microsoft.com/devcontainers/universal:2.13`, huku Python 3.14.11 ikiwa imechaguliwa na kipengele cha Python

## Uwekaji na Uchapishaji

Hii ni hifadhi ya kujifunzia - hakuna mchakato wa uwekaji. Mtaala hutumiwa kupitia:

1. **Hifadhi ya GitHub**: Ufikiaji wa moja kwa moja wa msimbo na nyaraka
2. **GitHub Codespaces**: Mazingira ya uendelezaji ya papo hapo yenye usanidi uliowekwa mapema
3. **Microsoft Learn**: Maudhui yanaweza kusambazwa kwenye jukwaa rasmi la kujifunzia
4. **docsify**: Tovuti ya nyaraka iliyojengwa kutoka Markdown (tazama `docsifytopdf.js` na `package.json`)

### Kujenga Tovuti ya Nyaraka

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Utatuzi wa Matatizo

### Matatizo ya Kawaida

**Hitilafu za Uingizaji wa Python**:
- Hakikisha mazingira pepe yamewashwa
- Tekeleza `pip install -r requirements.txt`
- Hakikisha toleo la Python ni 3.12 au jipya zaidi (3.14.11 inapendekezwa)

**Hitilafu za Uundaji wa TypeScript**:
- Tekeleza `npm install` kwenye saraka mahususi ya programu
- Hakikisha toleo la Node.js linaoana
- Futa `node_modules` na usakinishe upya ikihitajika

**Hitilafu za Uthibitishaji wa API**:
- Thibitisha `.env` faili ipo na ina thamani sahihi
- Hakikisha funguo za API ni halali na muda wake haujaisha
- Hakikisha URL za endpoint ni sahihi kwa eneo lako

**Vigezo vya Mazingira Vinavyokosekana**:
- Nakili `.env.copy` hadi `.env`
- Jaza thamani zote zinazohitajika kwa somo unalofanyia kazi
- Anzisha upya programu yako baada ya kusasisha `.env`

## Rasilimali za Ziada

- [Mwongozo wa Usanidi wa Kozi](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Miongozo ya Kuchangia](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Kanuni za Maadili](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Sera ya Usalama](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Mkusanyiko wa Sampuli za Kina za Msimbo](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Vidokezo Mahususi vya Mradi

- Hii ni **hazina ya kielimu** inayolenga kujifunza, si msimbo wa matumizi ya uzalishaji
- Mifano imekusudiwa kuwa rahisi na kulenga kufundisha dhana
- Ubora wa msimbo unalinganishwa na uwazi wa kielimu
- Kila somo linajitegemea na linaweza kukamilishwa kivyake
- Hazina hii inasaidia watoa huduma wengi wa API: Azure OpenAI, OpenAI, Microsoft Foundry Models, na watoa huduma wa nje ya mtandao kama Foundry Local na Ollama
- Maudhui ni ya lugha nyingi na yana mtiririko wa kazi wa tafsiri otomatiki
- Jumuiya hai kwenye Discord kwa maswali na usaidizi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->