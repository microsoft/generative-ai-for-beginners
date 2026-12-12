# AGENTS.md

## Muhtasari wa Mradi

Hifadhi hii ina mtaala mpana wa masomo 21 unaofundisha misingi ya Generative AI na uundaji wa programu. Kozi hii imeundwa kwa wanaoanza na inashughulikia kila kitu kuanzia dhana za msingi hadi kuunda programu zilizo tayari kwa matumizi ya uzalishaji.

**Teknolojia Muhimu:**
- Python 3.12+ (Python 3.14.11 inapendekezwa) pamoja na maktaba: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript yenye Node.js na maktaba: `openai` (Azure OpenAI na Microsoft Foundry Models, zote kupitia `/openai/v1/` endpoint)
- Beta ya `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK iliacha kutumika tarehe 2026-08-26; usiitumie - tumia `openai` SDK kupitia Foundry `/openai/v1/` endpoint badala yake
- Azure OpenAI Service, OpenAI API na Microsoft Foundry Models (GitHub Models iliacha kutumika mwishoni mwa Julai 2026)
- Jupyter Notebooks kwa ajili ya kujifunza kwa mwingiliano
- Dev Containers kwa mazingira thabiti ya uendelezaji

**Muundo wa Hifadhi:**
- Saraka 21 za masomo zenye nambari (00-21) zenye README, mifano ya msimbo na kazi za mazoezi
- Utekelezaji mbalimbali: mifano ya Python, TypeScript na wakati mwingine .NET
- Saraka ya tafsiri yenye matoleo ya lugha zaidi ya 40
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

Tumia Python 3.14.11 kwa mazingira mapya. Python 3.12 ndiyo toleo la chini kabisa linaloungwa mkono.
Unda mazingira tofauti kwa masomo yaliyo na faili zao za mahitaji.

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

### Node.js/Usanidi wa TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Usanidi wa Dev Container (Inapendekezwa)

Hifadhi hii inajumuisha usanidi wa `.devcontainer` kwa GitHub Codespaces au VS Code Dev Containers:

1. Fungua hifadhi katika GitHub Codespaces au VS Code yenye kiendelezi cha Dev Containers
2. Dev Container itafanya kiotomatiki:
   - Sakinisha vitegemezi vya Python kutoka `requirements.txt`
   - Endesha hati ya baada ya uundaji (`.devcontainer/post-create.sh`)
   - Sanidi kernel ya Jupyter

## Mtiririko wa Kazi ya Uendelezaji

### Vigeu vya Mazingira

Masomo yote yanayohitaji ufikiaji wa API hutumia vigeu vya mazingira vilivyofafanuliwa katika `.env`:

- `OPENAI_API_KEY` - Kwa OpenAI API
- `AZURE_OPENAI_API_KEY` - Kwa Azure OpenAI katika Microsoft Foundry (Azure OpenAI Service sasa ni sehemu ya Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL ya endpoint ya Azure OpenAI (endpoint ya rasilimali ya Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Jina la deployment ya modeli ya kukamilisha gumzo (chaguomsingi ya kozi: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Jina la deployment ya modeli ya embeddings (chaguomsingi ya kozi: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Toleo la API (chaguomsingi: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Kwa modeli za Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL msingi ya rasilimali ya Microsoft Foundry (kwa mfano `https://<resource-name>.services.ai.azure.com`, bila kiambishi tamati `/models` kiambishi tamati) kwa katalogi ya modeli za watoa huduma wengi; mifano huongeza `/openai/v1/` na kutumia `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Ufunguo wa API ya Microsoft Foundry Models (unachukua nafasi ya ile iliyoacha kutumika ya `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Modeli isiyotumia reasoning (kwa mfano `Llama-3.3-70B-Instruct`) inayotumiwa na mifano ya `temperature` kwa kuwa modeli za reasoning haziungi mkono vidhibiti vya sampling

### Mikataba ya Modeli (muhimu)

- **Modeli chaguomsingi ya gumzo ni `gpt-5-mini`** - modeli ya sasa, isiyoachwa kutumika ya **reasoning** modeli. Kufikia mwaka 2026 modeli za zamani za "mini" zinazokubali temperature (`gpt-4o-mini`, `gpt-4.1-mini`) zinaanza *kuachwa kutumika*, kwa hivyo mtaala unatumia familia ya GPT-5 kama kiwango.
- **Modeli za reasoning hukataa `temperature` na `top_p`**, na hutumia `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) badala ya `max_tokens`. Us **iongeze** kwa `temperature`/`top_p`/`max_tokens` mifano inayotumia `gpt-5-mini`.
- **Ili kuonyesha `temperature`**, mifano hutumia modeli ya **Llama** kupitia endpoint ya Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) ya Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Elekeza modeli za reasoning kwa kutumia uhandisi wa vidokezo pamoja na vidhibiti vya reasoning badala ya vidhibiti vya sampling.
- **Fine-tuning (somo la 18)** linahifadhi `gpt-4.1-mini`: GPT-5 inaauni reinforcement fine-tuning pekee (RFT), si supervised fine-tuning (SFT) inayoonyeshwa humo.
- Masomo ya 20 (Mistral) na 21 (Meta) yanahifadhi `temperature`/`max_tokens` kwa sababu yanalenga modeli za Mistral/na Llama, ambazo zinaziunga mkono.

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

- **"Masomo ya "Learn**: Lenga hati za README.md na dhana
- **"Masomo ya "Build**: Jumuisha mifano ya msimbo inayofanya kazi katika Python na TypeScript
- Kila somo lina README.md yenye nadharia, maelezo ya msimbo na viungo vya maudhui ya video

## Mwongozo wa Mtindo wa Msimbo

### Python

- Tumia `python-dotenv` kwa usimamizi wa vigeu vya mazingira
- Ingiza maktaba ya `openai` kwa mawasiliano na API
- Tumia `pylint` kwa uchanganuzi tuli wa msimbo (baadhi ya mifano inajumuisha `# pylint: disable=all` kwa ajili ya kurahisisha)
- Fuata kanuni za majina za PEP 8
- Hifadhi vitambulisho vya API katika faili ya `.env` , kamwe usiviweke kwenye msimbo

### TypeScript

- Tumia kifurushi cha `dotenv` kwa vigeu vya mazingira
- Usanidi wa TypeScript katika `tsconfig.json` kwa kila programu
- Tumia kifurushi cha `openai` kwa Azure OpenAI na Microsoft Foundry Models (elekeza mteja kwenye `/openai/v1/` endpoint). Tumia `client.responses.create` kwa modeli za OpenAI kama vile `gpt-5-mini`; tumia `client.chat.completions.create` kwa modeli zisizo za OpenAI (kwa mfano Llama, Mistral) na kwa maonyesho ya `temperature` majaribio
- Tumia `nodemon` kwa uendelezaji wenye upakiaji upya wa kiotomatiki
- Jenga kabla ya kuendesha: `npm run build` kisha `npm start`

### Mikataba ya Jumla

- Weka mifano ya msimbo kuwa rahisi na yenye kuelimisha
- Jumuisha maoni yanayoeleza dhana muhimu
- Msimbo wa kila somo unapaswa kujitosheleza na kuweza kuendeshwa
- Tumia majina yanayolingana: `aoai-` kiambishi awali kwa Azure OpenAI, `oai-` kwa OpenAI API, `githubmodels-` kwa Microsoft Foundry Models (kiambishi awali cha zamani kilichobaki kutoka kipindi cha GitHub Models)

## Mwongozo wa Hati

### Mtindo wa Markdown

- Tumia viungo vya Markdown vinavyoeleza vizuri, maandishi ya kiungo yakiwa ndani ya mabano ya mraba na URL ndani ya mabano ya kawaida
- Viungo vya ndani lazima vianze na `./` au `../`
- Viungo vyote vya vikoa vya Microsoft lazima viwe na kitambulisho cha ufuatiliaji: `?WT.mc_id=academic-105485-koreyst`
- Viungo vinavyoelekea kwenye saraka ya `translations/` iliyotengenezwa havihitaji vitambulisho vya ufuatiliaji; faili lengwa lazima bado ziwepo
- Usitumie mipangilio ya lugha ya nchi mahususi katika URL (epuka `/en-us/`)
- Picha zihifadhiwe katika folda ya `./images` zikiwa na majina yanayoeleza vizuri
- Tumia herufi za Kiingereza, nambari na vistari katika majina ya faili

### Usaidizi wa Tafsiri

- Hifadhi hii inaunga mkono zaidi ya lugha 40 kupitia GitHub Actions za kiotomatiki
- Tafsiri zihifadhiwe katika saraka ya `translations/` saraka
- Usiwasilishe tafsiri zisizokamilika
- Tafsiri za mashine hazikubaliki
- Picha zilizotafsiriwa zihifadhiwe katika saraka ya `translated_images/` saraka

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
   - Jaribu mifano ya Python: Washa venv na uendeshe hati
   - Jaribu mifano ya TypeScript: `npm install`, `npm run build`, `npm start`
   - Thibitisha kuwa vigeu vya mazingira vimesanidiwa ipasavyo
   - Hakikisha funguo za API zinafanya kazi na mifano ya msimbo

3. **Mifano ya Msimbo**:
   - Hakikisha msimbo wote unaendeshwa bila hitilafu
   - Jaribu kwa Azure OpenAI na OpenAI API inapofaa
   - Thibitisha kuwa mifano inafanya kazi na Microsoft Foundry Models pale inapoungwa mkono

### Majaribio ya Kiotomatiki

Endesha majaribio ya huduma za pamoja na ukaguzi wa urejeshaji wa mifano ya kisayansi kutoka kwenye mzizi wa hifadhi:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Ukaguzi wa kisayansi huendesha msimbo wa notebook kwa kutumia maktaba halisi za nambari na majibu bandia ya
watoa huduma. Hauhakiki upatikanaji wa modeli zinazotumika moja kwa moja, vitambulisho au
tabia ya huduma. Tenganisha ukaguzi wa watoa huduma wa moja kwa moja na usiwahi kuwasilisha siri zao.

## Mwongozo wa Pull Request

### Kabla ya Kuwasilisha

1. Jaribu mabadiliko ya msimbo katika Python na TypeScript inapofaa
2. Endesha uthibitishaji wa Markdown (huanzishwa kiotomatiki kwenye PR)
3. Hakikisha vitambulisho vya ufuatiliaji vipo kwenye URL zote za Microsoft
4. Hakikisha viungo vya ndani ni sahihi
5. Thibitisha kuwa marejeleo ya picha ni sahihi

### Muundo wa Kichwa cha PR

- Tumia vichwa vinavyoeleza vizuri: `[Lesson 06] Fix Python example typo` au `Update README for lesson 08`
- Taja nambari za issue inapofaa: `Fixes #123`

### Maelezo ya PR

- Eleza kilichobadilishwa na kwa nini
- Weka kiungo cha issue zinazohusiana
- Kwa mabadiliko ya msimbo, taja mifano iliyojaribiwa
- Kwa PR za tafsiri, jumuisha faili zote ili tafsiri ikamilike

### Masharti ya Kuchangia

- Saini Microsoft CLA (hufanyika kiotomatiki kwenye PR ya kwanza)
- Nakili hifadhi kwenye akaunti yako kabla ya kufanya mabadiliko
- PR moja kwa kila mabadiliko ya kimantiki (usiunganishe marekebisho yasiyohusiana)
- Ikiwezekana, weka PR zikiwa na upeo finyu na ndogo

## Mtiririko wa Kazi wa Kawaida

### Kuongeza Mfano Mpya wa Msimbo

1. Nenda kwenye saraka ya somo husika
2. Unda mfano katika `python/` au `typescript/` saraka ndogo
3. Fuata kanuni ya majina: `{provider}-{example-name}.{py|ts|js}`
4. Jaribu kwa kutumia vitambulisho halisi vya API
5. Andika nyaraka za vigeu vipya vya mazingira katika README ya somo

### Kusasisha Hati

1. Hariri README.md katika saraka ya somo
2. Fuata miongozo ya Markdown (vitambulisho vya ufuatiliaji, viungo vya ndani)
3. Usasishaji wa tafsiri hushughulikiwa na GitHub Actions (usiuhariri mwenyewe)
4. Jaribu ili kuhakikisha viungo vyote ni sahihi

### Kufanya Kazi na Dev Containers

1. Hifadhi hii inajumuisha `.devcontainer/devcontainer.json`
2. Hati ya baada ya uundaji husakinisha vitegemezi vya Python kiotomatiki
3. Viendelezi vya Python na Jupyter vimesanidiwa mapema
4. Mazingira yanategemea `mcr.microsoft.com/devcontainers/universal:2.13`, huku Python 3.14.11 ikichaguliwa na kipengele cha Python

## Uwekaji na Uchapishaji

Hii ni hifadhi ya kujifunzia - haina mchakato wa uwekaji. Mtaala huu hutumiwa kupitia:

1. **Hifadhi ya GitHub**: Ufikiaji wa moja kwa moja wa msimbo na hati
2. **GitHub Codespaces**: Mazingira ya uendelezaji ya papo hapo yenye usanidi uliosanidiwa mapema
3. **Microsoft Learn**: Maudhui yanaweza kusambazwa kwenye jukwaa rasmi la kujifunzia
4. **docsify**: Tovuti ya hati iliyoundwa kutoka Markdown (tazama `docsifytopdf.js` na `package.json`)

### Kujenga Tovuti ya Hati

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Utatuzi wa Matatizo

### Matatizo ya Kawaida

**Hitilafu za Uingizaji wa Python**:
- Hakikisha mazingira ya mtandaoni yamewashwa
- Endesha `pip install -r requirements.txt`
- Hakikisha toleo la Python ni 3.12 au la baadaye (Python 3.14.11 inapendekezwa)

**Hitilafu za Ujenzi wa TypeScript**:
- Endesha `npm install` katika saraka mahususi ya programu
- Hakikisha toleo la Node.js linaoana
- Futa `node_modules` na usakinishe upya ikihitajika

**Hitilafu za Uthibitishaji wa API**:
- Thibitisha kuwa faili ya `.env` ipo na ina thamani sahihi
- Hakikisha funguo za API ni halali na muda wake haujaisha
- Hakikisha URL za endpoint ni sahihi kwa eneo lako

**Vigeu vya Mazingira Vinavyokosekana**:
- Nakili `.env.copy` kwenda `.env`
- Jaza thamani zote zinazohitajika kwa somo unalofanyia kazi
- Anzisha upya programu yako baada ya kusasisha `.env`

## Rasilimali za Ziada

- [Mwongozo wa Usanidi wa Kozi](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Miongozo ya Kuchangia](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Kanuni za Maadili](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Sera ya Usalama](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Mkusanyiko wa Mifano ya Msimbo ya Kina](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Vidokezo Mahususi vya Mradi

- Hii ni hifadhi ya **elimu** inayolenga kujifunza, si msimbo wa uzalishaji
- Mifano imerahisishwa kimakusudi na kulenga kufundisha dhana
- Ubora wa msimbo unasawazishwa na uwazi wa kielimu
- Kila somo linajitosheleza na linaweza kukamilishwa kivyake
- Hifadhi hii inaunga mkono watoa huduma wengi wa API: Azure OpenAI, OpenAI, Microsoft Foundry Models na watoa huduma wa nje ya mtandao kama Foundry Local na Ollama
- Maudhui yanapatikana katika lugha nyingi kupitia mtiririko wa kazi wa tafsiri otomatiki
- Jumuiya hai kwenye Discord kwa maswali na usaidizi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->