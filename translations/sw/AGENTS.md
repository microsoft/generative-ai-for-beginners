# AGENTS.md

## Muhtasari wa Mradi

Hifadhi hii ina mtaala mpana wa masomo 21 unaofundisha misingi ya Generative AI na uundaji wa programu. Kozi hii imeundwa kwa wanaoanza na inashughulikia kila kitu kuanzia dhana za msingi hadi kutengeneza programu zilizo tayari kwa matumizi halisi.

**Teknolojia Muhimu:**
- Python 3.9+ pamoja na maktaba: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript yenye Node.js na maktaba: `openai` (Azure OpenAI na Microsoft Foundry Models, zote zikitumia `/openai/v1/` endpoint)
- Beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ilistaafishwa tarehe 2026-08-26; usiitumie — tumia `openai` SDK dhidi ya Foundry `/openai/v1/` endpoint badala yake
- Azure OpenAI Service, OpenAI API, na Microsoft Foundry Models (GitHub Models ilistaafishwa mwishoni mwa Julai 2026)
- Jupyter Notebooks kwa ajili ya kujifunza kwa vitendo
- Dev Containers kwa mazingira thabiti ya uendelezaji

**Muundo wa Hifadhi:**
- Saraka 21 za masomo zilizo na nambari (00-21) zenye README, mifano ya msimbo, na kazi za kufanya
- Utekelezaji mbalimbali: mifano ya Python, TypeScript, na wakati mwingine .NET
- Saraka ya tafsiri zenye matoleo katika lugha zaidi ya 40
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

### Usanidi wa Node.js/na TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Usanidi wa Dev Container (Unaopendekezwa)

Hifadhi hii ina faili ya `.devcontainer` usanidi kwa GitHub Codespaces au VS Code Dev Containers:

1. Fungua hifadhi katika GitHub Codespaces au VS Code yenye kiendelezi cha Dev Containers
2. Dev Container itafanya kiotomatiki:
   - Sakinisha vitegemezi vya Python kutoka `requirements.txt`
   - Tekeleza hati ya baada ya kuunda (`.devcontainer/post-create.sh`)
   - Sanidi kernel ya Jupyter

## Mtiririko wa Uendelezaji

### Vigeu vya Mazingira

Masomo yote yanayohitaji ufikiaji wa API hutumia vigeu vya mazingira vilivyoainishwa katika `.env`:

- `OPENAI_API_KEY` - Kwa OpenAI API
- `AZURE_OPENAI_API_KEY` - Kwa Azure OpenAI katika Microsoft Foundry (Azure OpenAI Service sasa ni sehemu ya Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL ya endpoint ya Azure OpenAI (endpoint ya rasilimali ya Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Jina la deployment la modeli ya Chat completion (chaguomsingi la kozi: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Jina la deployment la modeli ya embeddings (chaguomsingi la kozi: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Toleo la API (chaguomsingi: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Kwa modeli za Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL ya msingi ya rasilimali ya Microsoft Foundry (kwa mfano, `https://<resource-name>.services.ai.azure.com`, bila kiambishi tamati `/models` kiambishi tamati) kwa katalogi ya modeli za watoa huduma wengi; mifano huongeza `/openai/v1/` na kutumia `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Ufunguo wa API wa Microsoft Foundry Models (unachukua nafasi ya ile iliyoondolewa `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Modeli isiyotumia reasoning (kwa mfano, `Llama-3.3-70B-Instruct`) inayotumiwa na mifano ya `temperature` kwani modeli za reasoning hazitumii vidhibiti vya sampling

### Mikataba ya Modeli (muhimu)

- **Modeli chaguomsingi ya chat ni `gpt-5-mini`** - modeli ya sasa, ambayo haijaondolewa, ya **reasoning** modeli za zamani za "mini" zilizoweza kutumia temperature. Kufikia 2026 (`gpt-4o-mini`, `gpt-4.1-mini`) zinaondolewa *kuondolewa*, kwa hiyo mtaala unatumia familia ya GPT-5 kama kiwango.
- **Modeli za reasoning hukataa `temperature` na `top_p`**, na hutumia `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) badala ya `max_tokens`. Usi **ongeza** kuongeza `temperature`/`top_p`/`max_tokens` kwenye mifano inayotumia `gpt-5-mini`.
- **Ili kuonyesha `temperature`**, mifano hutumia modeli ya **Llama** kupitia (`Llama-3.3-70B-Instruct`) endpoint ya Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`)Badala ya vidhibiti vya sampling, elekeza modeli za reasoning kwa kutumia uhandisi wa vidokezo na vidhibiti vya reasoning.
- **Fine-tuning (somo la 18)** linahifadhi `gpt-4.1-mini`: GPT-5 inatumia reinforcement fine-tuning pekee (RFT), si supervised fine-tuning (SFT) inayoonyeshwa humo.
- Masomo ya 20 (Mistral) na 21 (Meta) yanahifadhi `temperature`/`max_tokens` kwa sababu yanalenga modeli za Mistral/na Llama, ambazo huzitumia.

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

- **"Masomo ya "Jifunze"**: Huzingatia nyaraka za README.md na dhana
- **"Masomo ya "Jenga"**: Hujumuisha mifano ya msimbo inayofanya kazi katika Python na TypeScript
- Kila somo lina README.md yenye nadharia, maelezo ya msimbo, na viungo vya maudhui ya video

## Miongozo ya Mtindo wa Msimbo

### Python

- Tumia `python-dotenv` kwa usimamizi wa vigeu vya mazingira
- Ingiza `openai` maktaba kwa ajili ya mawasiliano ya API
- Tumia `pylint` kwa ukaguzi wa msimbo (baadhi ya mifano inajumuisha `# pylint: disable=all` kwa urahisi)
- Fuata kanuni za majina za PEP 8
- Hifadhi vitambulisho vya API katika `.env` faili, kamwe usiviweke kwenye msimbo

### TypeScript

- Tumia `dotenv` kifurushi cha vigeu vya mazingira
- Sanidi TypeScript katika `tsconfig.json` kwa kila programu
- Tumia `openai` kifurushi kwa Azure OpenAI na Microsoft Foundry Models (elekeza mteja kwenye `/openai/v1/` endpoint). Ita `client.responses.create` kwa modeli za OpenAI kama vile `gpt-5-mini`; tumia `client.chat.completions.create` kwa modeli zisizo za OpenAI (kwa mfano, Llama, Mistral) na kwa `temperature` mifano ya maonyesho
- Tumia `nodemon` kwa uendelezaji unaojipakia upya kiotomatiki
- Jenga kabla ya kuendesha: `npm run build` kisha `npm start`

### Mikataba ya Jumla

- Weka mifano ya msimbo rahisi na yenye kufundisha
- Jumuisha maelezo yanayofafanua dhana muhimu
- Msimbo wa kila somo unapaswa kujitegemea na kuweza kuendeshwa
- Tumia majina yanayolingana: `aoai-` kiambishi awali cha Azure OpenAI, `oai-` cha OpenAI API, `githubmodels-` cha Microsoft Foundry Models (kiambishi awali cha zamani kilichobaki kutoka enzi ya GitHub Models)

## Miongozo ya Nyaraka

### Mtindo wa Markdown

- URL zote lazima ziwekwe ndani ya `[text](../../url)` umbizo bila nafasi za ziada
- Viungo vya ndani lazima vianze na `./` au `../`
- Viungo vyote vya vikoa vya Microsoft lazima vijumuishe kitambulisho cha ufuatiliaji: `?WT.mc_id=academic-105485-koreyst`
- Usitumie URL zenye mipangilio maalum ya nchi (epuka `/en-us/`)
- Picha zihifadhiwe katika folda ya `./images` zikiwa na majina yanayoeleza
- Tumia herufi za Kiingereza, nambari na vistari katika majina ya faili

### Usaidizi wa Tafsiri

- Hifadhi hii inasaidia lugha zaidi ya 40 kupitia GitHub Actions za kiotomatiki
- Tafsiri huhifadhiwa katika saraka ya `translations/` saraka
- Usiwasilishe tafsiri zisizokamilika
- Tafsiri za mashine hazikubaliki
- Picha zilizotafsiriwa huhifadhiwa katika saraka ya `translated_images/` saraka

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

2. **Upimaji wa Mkono**:
   - Jaribu mifano ya Python: Washa venv na uendeshe hati
   - Jaribu mifano ya TypeScript: `npm install`, `npm run build`, `npm start`
   - Thibitisha kuwa vigeu vya mazingira vimesanidiwa ipasavyo
   - Hakikisha funguo za API zinafanya kazi pamoja na mifano ya msimbo

3. **Mifano ya Msimbo**:
   - Hakikisha msimbo wote unaendeshwa bila hitilafu
   - Jaribu Azure OpenAI na OpenAI API inapofaa
   - Thibitisha kuwa mifano inafanya kazi na Microsoft Foundry Models pale inapoungwa mkono

### Hakuna Majaribio ya Kiotomatiki

Hii ni hifadhi ya kielimu inayolenga mafunzo na mifano. Hakuna majaribio ya unit au integration ya kuendesha. Uthibitishaji hufanywa hasa kupitia:
- Upimaji wa mkono wa mifano ya msimbo
- GitHub Actions kwa uthibitishaji wa Markdown
- Ukaguzi wa maudhui ya kielimu na jamii

## Miongozo ya Pull Request

### Kabla ya Kuwasilisha

1. Jaribu mabadiliko ya msimbo katika Python na TypeScript inapofaa
2. Tekeleza uthibitishaji wa Markdown (huanzishwa kiotomatiki kwenye PR)
3. Hakikisha vitambulisho vya ufuatiliaji vipo kwenye URL zote za Microsoft
4. Hakikisha viungo vya ndani ni sahihi
5. Thibitisha kuwa picha zimeunganishwa ipasavyo

### Muundo wa Kichwa cha PR

- Tumia vichwa vinavyoeleza: `[Lesson 06] Fix Python example typo` au `Update README for lesson 08`
- Rejelea nambari za issue inapofaa: `Fixes #123`

### Maelezo ya PR

- Eleza kilichobadilishwa na sababu yake
- Weka kiungo cha issues zinazohusiana
- Kwa mabadiliko ya msimbo, taja mifano iliyojaribiwa
- Kwa PR za tafsiri, jumuisha faili zote ili tafsiri iwe kamili

### Masharti ya Kuchangia

- Saini Microsoft CLA (hufanyika kiotomatiki kwenye PR ya kwanza)
- Fanya fork ya hifadhi kwenye akaunti yako kabla ya kufanya mabadiliko
- PR moja kwa kila mabadiliko yanayohusiana (usichanganye marekebisho yasiyohusiana)
- Ikiwezekana, PR ziwe na wigo maalum na ndogo

## Mtiririko wa Kawaida wa Kazi

### Kuongeza Mfano Mpya wa Msimbo

1. Nenda kwenye saraka ya somo husika
2. Unda mfano katika saraka ya `python/` au `typescript/` ndani yake
3. Fuata kanuni ya majina: `{provider}-{example-name}.{py|ts|js}`
4. Jaribu kwa kutumia vitambulisho halisi vya API
5. Andika vigeu vipya vya mazingira kwenye README ya somo

### Kusasisha Nyaraka

1. Hariri README.md katika saraka ya somo
2. Fuata miongozo ya Markdown (vitambulisho vya ufuatiliaji na viungo vya ndani)
3. Masasisho ya tafsiri hushughulikiwa na GitHub Actions (usihariri mwenyewe)
4. Jaribu ili kuhakikisha viungo vyote ni sahihi

### Kufanya Kazi na Dev Containers

1. Hifadhi hii inajumuisha `.devcontainer/devcontainer.json`
2. Hati ya baada ya kuunda husakinisha vitegemezi vya Python kiotomatiki
3. Viendelezi vya Python na Jupyter vimesanidiwa awali
4. Mazingira yanategemea `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Usambazaji na Uchapishaji

Hii ni hifadhi ya kujifunzia — haina mchakato wa usambazaji. Mtaala hutumiwa kupitia:

1. **Hifadhi ya GitHub**: Ufikiaji wa moja kwa moja wa msimbo na nyaraka
2. **GitHub Codespaces**: Mazingira ya uendelezaji ya papo hapo yenye usanidi uliowekwa tayari
3. **Microsoft Learn**: Maudhui yanaweza kusambazwa kwenye jukwaa rasmi la kujifunzia
4. **docsify**: Tovuti ya nyaraka iliyojengwa kutoka Markdown (tazama `docsifytopdf.js` na `package.json`)

### Kujenga Tovuti ya Nyaraka

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Utatuzi wa Matatizo

### Matatizo ya Kawaida

**Hitilafu za Uingizaji za Python**:
- Hakikisha mazingira pepe yamewashwa
- Tekeleza `pip install -r requirements.txt`
- Hakikisha toleo la Python ni 3.9+

**Hitilafu za Ujenzi wa TypeScript**:
- Tekeleza `npm install` katika saraka mahususi ya programu
- Hakikisha toleo la Node.js linaoana
- Futa `node_modules` na usakinishe upya ikihitajika

**Hitilafu za Uthibitishaji wa API**:
- Thibitisha kuwa `.env` faili lipo na lina thamani sahihi
- Hakikisha funguo za API ni halali na muda wake haujaisha
- Hakikisha URL za endpoint ni sahihi kwa eneo lako

**Vigeu vya Mazingira Vinavyokosekana**:
- Nakili `.env.copy` kwenda `.env`
- Jaza thamani zote zinazohitajika kwa somo unalofanyia kazi
- Anzisha upya programu yako baada ya kusasisha `.env`

## Nyenzo za Ziada

- [Mwongozo wa Usanidi wa Kozi](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Miongozo ya Kuchangia](./CONTRIBUTING.md)
- [Kanuni za Maadili](./CODE_OF_CONDUCT.md)
- [Sera ya Usalama](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Mkusanyiko wa Sampuli za Msimbo wa Kina](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Maelezo Mahususi ya Mradi

- Hii ni hifadhi ya **kielimu** inayolenga kujifunza, si msimbo wa matumizi ya uzalishaji
- Mifano imefanywa iwe rahisi kimakusudi na inalenga kufundisha dhana
- Ubora wa msimbo unasawazishwa na uwazi wa kielimu
- Kila somo linajitegemea na linaweza kukamilishwa kivyake
- Hifadhi hii inasaidia watoa huduma mbalimbali wa API: Azure OpenAI, OpenAI, Microsoft Foundry Models, na watoa huduma wa nje ya mtandao kama Foundry Local na Ollama
- Maudhui yanapatikana katika lugha nyingi kupitia mifumo ya kiotomatiki ya tafsiri
- Jumuiya hai kwenye Discord kwa maswali na usaidizi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->