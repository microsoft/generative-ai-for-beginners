# AGENTS.md

## Pangkalahatang-ideya ng Proyekto

Naglalaman ang repositoryong ito ng komprehensibong kurikulum na may 21 aralin tungkol sa mga batayan ng Generative AI at pagbuo ng application. Idinisenyo ang kurso para sa mga nagsisimula at sinasaklaw nito ang lahat mula sa mga pangunahing konsepto hanggang sa pagbuo ng mga application na handa na para sa produksyon.

**Mga Pangunahing Teknolohiya:**
- Python 3.12+ (Inirerekomenda ang Python 3.14.11) kasama ang mga library: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript kasama ang Node.js at mga library: `openai` (Azure OpenAI at Microsoft Foundry Models, na kapwa ginagamit sa pamamagitan ng `/openai/v1/` endpoint)
- Ang beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ay itinigil noong 2026-08-26; huwag itong gamitin — gamitin ang `openai` SDK sa Foundry `/openai/v1/` endpoint sa halip
- Azure OpenAI Service, OpenAI API, at Microsoft Foundry Models (Itinigil ang GitHub Models sa katapusan ng Hulyo 2026)
- Mga Jupyter Notebook para sa interaktibong pag-aaral
- Mga Dev Container para sa pare-parehong kapaligiran sa pagbuo

**Estruktura ng Repository:**
- 21 direktoryo ng mga araling may numero (00-21) na naglalaman ng mga README, halimbawa ng code, at mga takdang-aralin
- Maramihang implementasyon: mga halimbawa sa Python, TypeScript, at kung minsan ay .NET
- Direktoryo ng mga salin na may mahigit 40 bersiyon sa iba't ibang wika
- Sentralisadong configuration sa pamamagitan ng `.env` file (gamitin ang `.env.copy` bilang template)

## Mga Utos sa Pag-setup

### Paunang Pag-setup ng Repository

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Pag-setup ng Kapaligiran sa Python

Gamitin ang Python 3.14.11 para sa mga bagong kapaligiran. Ang Python 3.12 ang minimum na sinusuportahang bersiyon.
Gumawa ng hiwalay na kapaligiran para sa mga araling may sarili nilang requirements file.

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

### Pag-setup ng Node.js/at TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Pag-setup ng Dev Container (Inirerekomenda)

May kasamang `.devcontainer` configuration ang repository para sa GitHub Codespaces o VS Code Dev Containers:

1. Buksan ang repository sa GitHub Codespaces o sa VS Code na may extension na Dev Containers
2. Awtomatikong gagawin ng Dev Container ang mga sumusunod:
   - I-install ang mga dependency ng Python mula sa `requirements.txt`
   - Patakbuhin ang post-create script (`.devcontainer/post-create.sh`)
   - I-set up ang Jupyter kernel

## Daloy ng Pagbuo

### Mga Variable ng Kapaligiran

Gumagamit ang lahat ng araling nangangailangan ng access sa API ng mga variable ng kapaligiran na tinukoy sa `.env`:

- `OPENAI_API_KEY` Para sa OpenAI API
- `OPENAI_IMAGE_MODEL` Opsyonal na direktang override ng snapshot ng larawan sa OpenAI (default: `gpt-image-2.5-flare-2026-09-08`; nananatiling bukas ang lifecycle gate)
- `AZURE_OPENAI_API_KEY` Para sa Azure OpenAI sa Microsoft Foundry (Bahagi na ngayon ng Microsoft Foundry ang Azure OpenAI Service: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` URL ng Azure OpenAI endpoint (Resource endpoint ng Foundry)
- `AZURE_OPENAI_DEPLOYMENT` Pangalan ng deployment ng text model (kandidato para sa kurso: `gpt-6-luna`, bersiyon ng Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` Pangalan ng deployment ng embeddings model (default para sa kurso: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` Hiwalay na deployment ng larawan para sa aralin 09; huwag kailanman gamitin ang text deployment
- `AZURE_OPENAI_API_VERSION` Bersiyon ng API (default: `2024-10-21`)
- `HUGGING_FACE_API_KEY` Para sa mga modelo ng Hugging Face
- `AZURE_INFERENCE_ENDPOINT` Base URL ng resource ng Microsoft Foundry (hal., `https://<resource-name>.services.ai.azure.com`, walang `/models` suffix) para sa multi-provider model catalog; idinaragdag ng mga sample ang `/openai/v1/` at ginagamit ang `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` API key ng Microsoft Foundry Models (na pumapalit sa itinigil nang `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` Para lamang sa standalone na Python recipe sample ng Aralin 06: `key` (default) o `entra` gamit ang mga kredensyal ng Azure CLI. Hindi binabasa ng ibang sample na gumagamit ng key ang switch na ito.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` deployment na ginagamit ng standalone na recipe ng Aralin 06 at `temperature` mga halimbawang hindi pinagana ang reasoning
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` deployment na ginagamit para sa parehong document at query embeddings sa aralin 20

### Mga Pamantayan sa Modelo (mahalaga)

- **Hiwalay na suriin ang pag-deprecate at paghinto.** Ang pagsusuring may petsang **2026-12-11** ay tumutukoy sa **2027-06-11**. Itala ang provider, hosting path, eksaktong bersiyon, uri ng deployment, yugto ng lifecycle, at mga petsa. Hindi garantiya ng suporta ang GA label o ang kawalan ng petsa. Tingnan ang [checklist ng lifecycle ng provider](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Ang kandidato para sa paglipat ng text ay `gpt-6-luna`**, na gumagamit ng Responses API. Ang beripikadong petsa ng paglulunsad nito bilang Azure GA noong `2026-09-22` kasama ang karaniwang patakarang labindalawang buwan ay nagbibigay ng hangganan ng pag-deprecate na hango sa patakaran na `2027-09-22`; hiwalay namang nakatakda ang paghinto nito sa `2028-03-11`. Sinusuportahan nito ang panahon ng pagsusuri, hindi ang pagkumpleto ng live lab. Huwag maghinuha ng mga petsa batay lamang sa mga string ng bersiyon. Hindi pinatutunayan ng petsa ng paghinto ng Embedding version 1 na magiging available ito sa mga bagong subscription sa buong panahong iyon. May hiwalay na lifecycle ang Direct OpenAI.
- **Nakadepende sa modelo ang suporta sa sampling.** Gumagamit ang mga pagsasanay sa Aralin 04/at 06 ng `gpt-6-luna` sa pamamagitan ng Chat Completions, kasama ang `reasoning_effort="none"`, `temperature`/`top_p` at `max_completion_tokens`. Huwag magpadala ng `max_tokens` o magpalagay na tinatanggap ng ibang reasoning model ang mga setting na ito.
- **Panatilihing magagamit ang maliliit na output budget.** Hindi pinapagana ng mga simpleng pagsasanay sa text na may mahigpit na limitasyon sa token ang reasoning (`reasoning={"effort": "none"}` para sa Responses). Para sa mga pagsasanay na nangangailangan ng reasoning, maglaan ng budget para sa mga reasoning token bukod pa sa nakikitang output. Panatilihin ang lahat ng item ng response output kapag ibinabalik ang mga resulta ng function.
- **Panatilihin ang mga layuning hindi pa natutugunan.** Nananatiling naka-block sa panahon ng pagsusuri ang SFT exercise ng Aralin 18 at ang mga aralin 20/21 na gumagamit ng Mistral/at Meta generation. Hindi kapalit ng SFT ang inference support o RFT; hindi katumbas ng Mistral/at Meta lab ng ibang publisher. Muling bubuuin ng Aralin 20 ang lahat ng document/at query vector at ang FAISS index nito gamit ang iisang embeddings deployment.
- **Gumagamit ang mga larawan ng hiwalay na deployment at API.** Ang kandidatong Python ng Aralin 09/TypeScript migration ay gumagamit ng `gpt-image-2.5-flare` kasama ang v1 Images API, katamtamang kalidad, at PNG/base64 output, nang walang may-petsang bersiyon ng API o legacy `response_format`. Nananatiling naka-block ang eksaktong lifecycle at beripikasyon ng live na larawan; hindi beripikado ang .NET path.
- **Hindi direktang kapalit ng cloud endpoint ang Foundry Local.** Gumagamit ang beripikadong text diagnostic ng CLI 0.14.0 ng `/v1/chat/completions`, hindi ng cloud `/openai/v1/responses`. Hindi pa nalulutas ang tagal ng suporta nito bilang preview. Hindi pinatutunayan ng naka-cache na Phi text response ang embeddings, mga larawan, naka-host na agent, SFT, Mistral, o Meta. Huwag kailanman ilapat sa mga na-download na weight ang mga petsa ng paghinto para sa Azure-hosted na serbisyo.
- **Panatilihing limitado ang mga lokal na diagnostic.** `19-slm/python/foundrylocal-chat.py` hinahanap nito ang dynamic na port ng umiiral na server at ang ID ng naka-cache na modelo nang hindi nagsisimula ng server o nagda-download ng mga modelo. Gamitin ang native host, hindi ang loopback interface ng Codespace o container.

### Pagpapatakbo ng mga Halimbawa sa Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Pagpapatakbo ng mga Halimbawa sa TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Pagpapatakbo ng mga Jupyter Notebook

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Paggawa sa Iba't Ibang Uri ng Aralin

- **"Mga araling “Learn”**: Ituon ang pansin sa dokumentasyon at mga konsepto sa README.md
- **"Mga araling “Build”**: Magsama ng gumaganang mga halimbawa ng code sa Python at TypeScript
- May README.md ang bawat aralin na naglalaman ng teorya, paliwanag sa code, at mga link sa nilalamang video

## Mga Alituntunin sa Estilo ng Code

### Python

- Gamitin ang `python-dotenv` para sa pamamahala ng mga variable ng kapaligiran
- I-import ang `openai` library para sa mga pakikipag-ugnayan sa API
- Gamitin ang `pylint` para sa linting (may ilang halimbawang gumagamit ng `# pylint: disable=all` para mas simple)
- Sundin ang mga kombensiyon sa pagbibigay-pangalan ng PEP 8
- Itago ang mga kredensyal ng API sa `.env` file, huwag kailanman sa code

### TypeScript

- Gamitin ang `dotenv` package para sa mga variable ng kapaligiran
- I-configure ang TypeScript sa `tsconfig.json` para sa bawat app
- Gamitin ang `openai` package para sa Azure OpenAI at Microsoft Foundry Models (ituro ang client sa `/openai/v1/` endpoint). Tawagin ang `client.responses.create` para sa mga sample ng text at function calling na gumagamit ng `gpt-6-luna`; gamitin ang `client.chat.completions.create` para sa mga modelong partikular sa provider at sa mga demo ng temperature na tahasang naka-configure
- Gamitin ang `nodemon` para sa pagbuo na may awtomatikong pag-reload
- Buuin bago patakbuhin: `npm run build` pagkatapos `npm start`

### Mga Pangkalahatang Pamantayan

- Panatilihing simple at pang-edukasyon ang mga halimbawa ng code
- Magsama ng mga komentong nagpapaliwanag sa mahahalagang konsepto
- Dapat kumpleto at mapapatakbo nang mag-isa ang code ng bawat aralin
- Gumamit ng pare-parehong pagbibigay-pangalan: `aoai-` prefix para sa Azure OpenAI, `oai-` para sa OpenAI API, `githubmodels-` para sa Microsoft Foundry Models (legacy prefix na pinanatili mula sa panahon ng GitHub Models)

## Mga Alituntunin sa Dokumentasyon

### Estilo ng Markdown

- Gumamit ng mga mapaglarawang link sa Markdown; ilagay ang teksto ng link sa mga square bracket at ang URL sa mga panaklong
- Dapat magsimula sa `./` o `../`
- ang lahat ng link sa mga Microsoft domain ay dapat may tracking ID: `?WT.mc_id=academic-105485-koreyst`
- Ang mga link papunta sa nabuong `translations/` direktoryo ay hindi nangangailangan ng tracking ID; gayunman, dapat umiiral ang mga target na file ng mga ito
- Huwag gumamit ng mga URL na may lokal na setting para sa partikular na bansa (iwasan ang `/en-us/`)
- Itago ang mga larawan sa `./images` folder at gumamit ng mga mapaglarawang pangalan
- Gumamit ng mga letrang Ingles, numero, at gitling sa mga pangalan ng file

### Suporta sa Pagsasalin

- Sinusuportahan ng repository ang mahigit 40 wika sa pamamagitan ng mga awtomatikong GitHub Actions
- Nakaimbak ang mga salin sa `translations/` direktoryo
- Huwag magsumite ng mga bahagyang salin
- Hindi tinatanggap ang mga salin ng makina
- Nakaimbak sa `translated_images/` direktoryo ang mga isinaling larawan

## Pagsubok at Pagpapatunay

### Mga Pagsusuri Bago Magsumite

Gumagamit ang repositoryong ito ng GitHub Actions para sa pagpapatunay. Bago magsumite ng mga PR:

1. **Suriin ang mga Link sa Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Manu-manong Pagsubok**:
   - Subukan ang mga halimbawa sa Python: I-activate ang venv at patakbuhin ang mga script
   - Subukan ang mga halimbawa sa TypeScript: `npm install`, `npm run build`, `npm start`
   - Tiyaking na-configure nang tama ang mga variable ng kapaligiran
   - Tiyaking gumagana ang mga API key sa mga halimbawa ng code

3. **Mga Halimbawa ng Code**:
   - Tiyaking tumatakbo ang lahat ng code nang walang error
   - Kapag naaangkop, subukan kapwa ang Azure OpenAI at OpenAI API
   - Tiyaking gumagana ang mga halimbawa sa Microsoft Foundry Models kung sinusuportahan ito

### Mga Awtomatikong Pagsubok

Patakbuhin mula sa root ng repository ang mga pagsubok sa shared utility at regression check ng mga siyentipikong sample:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Pinapatakbo ng mga siyentipikong pagsusuri ang code ng notebook gamit ang mga totoong numerical library at mga synthetic na
response mula sa provider. Hindi nito pinatutunayan ang kasalukuyang availability ng modelo, mga kredensyal, o
gawi ng serbisyo. Ihiwalay ang mga pagsusuring gumagamit ng live provider at huwag kailanman i-commit ang mga lihim nito.
Gumagamit ang mga pagsubok sa kahilingan ng modelo ng totoong Python OpenAI SDK na may mock HTTP transport;
pinatutunayan ng mga ito ang serialization ng kahilingan at paghawak sa response, hindi ang inference sa naka-host na serbisyo.

## Mga Alituntunin sa Pull Request

### Bago Magsumite

1. Kapag naaangkop, subukan ang mga pagbabago sa code sa Python at TypeScript
2. Patakbuhin ang pagpapatunay ng Markdown (awtomatikong pinapatakbo sa PR)
3. Tiyaking may tracking ID ang lahat ng URL ng Microsoft
4. Tiyaking wasto ang mga relatibong link
5. Tiyaking tama ang pagtukoy sa mga larawan

### Pormat ng Pamagat ng PR

- Gumamit ng mga mapaglarawang pamagat: `[Lesson 06] Fix Python example typo` o `Update README for lesson 08`
- Kung naaangkop, banggitin ang mga numero ng isyu: `Fixes #123`

### Paglalarawan ng PR

- Ipaliwanag kung ano ang binago at kung bakit
- Maglagay ng link sa mga kaugnay na isyu
- Para sa mga pagbabago sa code, tukuyin kung aling mga halimbawa ang sinubukan
- Para sa mga PR ng pagsasalin, isama ang lahat ng file para maging kumpleto ang salin

### Mga Kinakailangan sa Kontribusyon

- Lagdaan ang Microsoft CLA (awtomatiko sa unang PR)
- I-fork ang repository papunta sa iyong account bago gumawa ng mga pagbabago
- Isang PR para sa bawat lohikal na pagbabago (huwag pagsamahin ang mga hindi magkakaugnay na pag-aayos)
- Panatilihing nakatuon at maliit ang mga PR hangga't maaari

## Mga Karaniwang Daloy ng Gawain

### Pagdaragdag ng Bagong Halimbawa ng Code

1. Pumunta sa naaangkop na direktoryo ng aralin
2. Gumawa ng halimbawa sa `python/` o `typescript/` subdirectory
3. Sundin ang kombensiyon sa pagbibigay-pangalan: `{provider}-{example-name}.{py|ts|js}`
4. Subukan gamit ang aktuwal na mga kredensyal ng API
5. Idokumento sa README ng aralin ang anumang bagong variable ng kapaligiran

### Pag-update ng Dokumentasyon

1. I-edit ang README.md sa direktoryo ng aralin
2. Sundin ang mga alituntunin sa Markdown (mga tracking ID, relatibong link)
3. Awtomatikong pinangangasiwaan ng GitHub Actions ang pag-update ng mga salin (huwag mano-manong i-edit)
4. Tiyaking wasto ang lahat ng link

### Paggawa sa mga Dev Container

1. Kasama sa repository ang `.devcontainer/devcontainer.json`
2. Awtomatikong nag-i-install ng mga dependency ng Python ang post-create script
3. Paunang naka-configure ang mga extension para sa Python at Jupyter
4. Nakabatay ang kapaligiran sa `mcr.microsoft.com/devcontainers/universal:2.13`, at pinili ang Python 3.14.11 sa pamamagitan ng feature ng Python

## Deployment at Paglalathala

Repository ito para sa pag-aaral — walang proseso ng deployment. Ginagamit ang kurikulum sa pamamagitan ng:

1. **GitHub Repository**: Direktang pag-access sa code at dokumentasyon
2. **GitHub Codespaces**: Agarang kapaligiran sa pag-develop na may paunang na-configure na setup
3. **Microsoft Learn**: Maaaring i-syndicate ang nilalaman sa opisyal na platform ng pagkatuto
4. **docsify**: Site ng dokumentasyon na binuo mula sa Markdown (tingnan `docsifytopdf.js` at `package.json`)

### Pagbuo ng Site ng Dokumentasyon

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Pag-troubleshoot

### Mga Karaniwang Isyu

**Mga Error sa Pag-import ng Python**:
- Tiyaking naka-activate ang virtual environment
- Patakbuhin `pip install -r requirements.txt`
- Tiyaking bersyon 3.12 o mas bago ang Python (Inirerekomenda ang 3.14.11)

**Mga Error sa Pagbuo ng TypeScript**:
- Patakbuhin `npm install` sa partikular na direktoryo ng app
- Tiyaking tugma ang bersyon ng Node.js
- I-clear `node_modules` at muling i-install kung kinakailangan

**Mga Error sa Pagpapatotoo ng API**:
- Tiyaking umiiral ang `.env` file at tama ang mga value nito
- Tiyaking wasto at hindi pa nag-e-expire ang mga API key
- Tiyaking tama ang mga URL ng endpoint para sa iyong rehiyon

**Mga Nawawalang Variable ng Kapaligiran**:
- Kopyahin `.env.copy` papunta sa `.env`
- Punan ang lahat ng kinakailangang value para sa araling ginagawa mo
- I-restart ang iyong application pagkatapos mag-update `.env`

## Mga Karagdagang Mapagkukunan

- [Gabay sa Pag-set Up ng Kurso](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Mga Alituntunin sa Pag-aambag](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Kodigo ng Pag-uugali](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Patakaran sa Seguridad](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Koleksiyon ng mga Advanced na Halimbawa ng Code](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Mga Tala para sa Partikular na Proyekto

- Isa itong **pang-edukasyong repositoryo** na nakatuon sa pagkatuto, hindi sa production code
- Sadyang simple ang mga halimbawa at nakatuon sa pagtuturo ng mga konsepto
- Binabalanse ang kalidad ng code at ang kalinawan sa pagtuturo
- Sariling kumpleto ang bawat aralin at maaari itong tapusin nang hiwalay
- Sinusuportahan ng repositoryo ang maraming provider ng API: Azure OpenAI, OpenAI, Microsoft Foundry Models, at mga offline na provider gaya ng Foundry Local at Ollama
- Maraming wika ang nilalaman at gumagamit ito ng mga awtomatikong workflow sa pagsasalin
- Aktibong komunidad sa Discord para sa mga tanong at suporta

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->