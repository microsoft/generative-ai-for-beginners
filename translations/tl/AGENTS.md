# AGENTS.md

## Pangkalahatang-ideya ng Proyekto

Naglalaman ang repositoryong ito ng komprehensibong kurikulum na may 21 aralin tungkol sa mga pangunahing kaalaman sa Generative AI at pagbuo ng mga application. Dinisenyo ang kurso para sa mga baguhan at tinatalakay nito ang lahat mula sa mga batayang konsepto hanggang sa pagbuo ng mga application na handa na para sa produksyon.

**Mga Pangunahing Teknolohiya:**
- Python 3.9+ kasama ang mga library: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript kasama ang Node.js at mga library: `openai` (Azure OpenAI at Microsoft Foundry Models, pareho sa pamamagitan ng `/openai/v1/` endpoint)
- Ang beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ay itinigil noong 2026-08-26; huwag itong gamitin — gamitin ang `openai` SDK sa Foundry `/openai/v1/` endpoint sa halip
- Azure OpenAI Service, OpenAI API, at Microsoft Foundry Models (Itinigil ang GitHub Models sa katapusan ng Hulyo 2026)
- Jupyter Notebooks para sa interaktibong pag-aaral
- Dev Containers para sa pare-parehong kapaligiran sa pag-develop

**Istruktura ng Repositoryo:**
- 21 direktoryo ng aralin na may numero (00-21) na naglalaman ng mga README, halimbawa ng code, at mga takdang-aralin
- Maraming implementasyon: mga halimbawa sa Python, TypeScript, at kung minsan ay .NET
- Direktoryo ng mga salin na may mahigit 40 bersiyon sa iba’t ibang wika
- Sentralisadong configuration sa pamamagitan ng `.env` file (gamitin ang `.env.copy` bilang template)

## Mga Utos sa Pagse-setup

### Paunang Setup ng Repositoryo

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Pagse-setup ng Kapaligiran ng Python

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

### Node.js/Pagse-setup ng TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Pagse-setup ng Dev Container (Inirerekomenda)

May kasamang `.devcontainer` configuration ang repositoryo para sa GitHub Codespaces o VS Code Dev Containers:

1. Buksan ang repositoryo sa GitHub Codespaces o VS Code na may extension na Dev Containers
2. Awtomatikong gagawin ng Dev Container ang mga sumusunod:
   - I-install ang mga dependency ng Python mula sa `requirements.txt`
   - Patakbuhin ang post-create script (`.devcontainer/post-create.sh`)
   - I-set up ang Jupyter kernel

## Daloy ng Pag-develop

### Mga Variable ng Kapaligiran

Gumagamit ang lahat ng araling nangangailangan ng access sa API ng mga variable ng kapaligiran na tinukoy sa `.env`:

- `OPENAI_API_KEY` - Para sa OpenAI API
- `AZURE_OPENAI_API_KEY` - Para sa Azure OpenAI sa Microsoft Foundry (Bahagi na ngayon ng Microsoft Foundry ang Azure OpenAI Service: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL ng Azure OpenAI endpoint (Foundry resource endpoint)
- `AZURE_OPENAI_DEPLOYMENT` - Pangalan ng deployment ng modelo para sa chat completion (default ng kurso: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Pangalan ng deployment ng modelo para sa embeddings (default ng kurso: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Bersiyon ng API (default: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Para sa mga modelo ng Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Base URL ng Microsoft Foundry resource (hal. `https://<resource-name>.services.ai.azure.com`, walang `/models` suffix) para sa katalogo ng modelong sumusuporta sa maraming provider; idinadagdag ng mga halimbawa ang `/openai/v1/` at ginagamit ang `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - API key para sa Microsoft Foundry Models (pumapalit sa itinigil na `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Modelong hindi gumagamit ng reasoning (hal. `Llama-3.3-70B-Instruct`) na ginagamit ng mga `temperature` halimbawa, dahil hindi sinusuportahan ng mga reasoning model ang mga kontrol sa sampling

### Mga kumbensiyon sa modelo (mahalaga)

- **Ang default na chat model ay `gpt-5-mini`** - isang kasalukuyang modelong hindi pa itinitigil **pang-reasoning** modelo. Noong 2026, ang mga mas lumang modelong “mini” na kayang gumamit ng temperature (`gpt-4o-mini`, `gpt-4.1-mini`) ay *unti-unti nang itinitigil*, kaya ginagamit ng kurikulum ang GPT-5 family bilang pamantayan.
- **Tinatanggihan ng mga reasoning model ang `temperature` at `top_p`**, at gumagamit ng `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) sa halip na `max_tokens`. Huwag **talagang** magdagdag ng `temperature`/`top_p`/`max_tokens` sa mga halimbawang tumatawag sa `gpt-5-mini`.
- **Para ipakita ang `temperature`**, gumagamit ang mga halimbawa ng **Llama** modelo (`Llama-3.3-70B-Instruct`) sa pamamagitan ng Microsoft Foundry Models endpoint (`AZURE_INFERENCE_CHAT_MODEL`). Gabayan ang mga reasoning model gamit ang prompt engineering at mga kontrol sa reasoning sa halip na mga sampling knob.
- **Fine-tuning (aralin 18)** ay nagpapanatili ng `gpt-4.1-mini`: RFT lang ang sinusuportahan ng GPT-5 para sa reinforcement fine-tuning (RFT), hindi ang supervised fine-tuning (SFT) na ipinapakita roon.
- Mga aralin 20 (Mistral) at 21 (Meta) ay nagpapanatili ng `temperature`/`max_tokens` dahil para ang mga ito sa mga modelong Mistral/at Llama, na sumusuporta sa mga ito.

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

### Paggamit sa Iba’t Ibang Uri ng Aralin

- **"Mga araling “Learn”**: Nakatuon sa dokumentasyon at mga konsepto sa README.md
- **"Mga araling “Build”**: May mga gumaganang halimbawa ng code sa Python at TypeScript
- May README.md ang bawat aralin na may teorya, paliwanag sa code, at mga link sa nilalamang video

## Mga Alituntunin sa Estilo ng Code

### Python

- Gamitin ang `python-dotenv` para sa pamamahala ng mga variable ng kapaligiran
- I-import ang `openai` library para sa mga interaksiyon sa API
- Gamitin ang `pylint` para sa linting (may ilang halimbawang gumagamit ng `# pylint: disable=all` para mas simple)
- Sundin ang mga kumbensiyon sa pagbibigay-pangalan ng PEP 8
- Itago ang mga kredensiyal ng API sa `.env` file, huwag kailanman sa code

### TypeScript

- Gamitin ang `dotenv` package para sa mga variable ng kapaligiran
- Configuration ng TypeScript sa `tsconfig.json` para sa bawat app
- Gamitin ang `openai` package para sa Azure OpenAI at Microsoft Foundry Models (ituro ang client sa `/openai/v1/` endpoint). Tumawag sa `client.responses.create` para sa mga OpenAI model gaya ng `gpt-5-mini`; gamitin ang `client.chat.completions.create` para sa mga modelong hindi OpenAI (hal. Llama, Mistral) at para sa mga `temperature` demo
- Gamitin ang `nodemon` para sa pag-develop na may awtomatikong pag-reload
- I-build bago patakbuhin: `npm run build` pagkatapos ay `npm start`

### Mga Pangkalahatang Kumbensiyon

- Panatilihing simple at nakapagtuturo ang mga halimbawa ng code
- Magsama ng mga komentong nagpapaliwanag sa mahahalagang konsepto
- Dapat standalone at puwedeng patakbuhin ang code ng bawat aralin
- Gumamit ng pare-parehong pagbibigay-pangalan: `aoai-` prefix para sa Azure OpenAI, `oai-` para sa OpenAI API, `githubmodels-` para sa Microsoft Foundry Models (legacy prefix na pinanatili mula noong panahon ng GitHub Models)

## Mga Alituntunin sa Dokumentasyon

### Estilo ng Markdown

- Dapat nakabalot sa `[text](../../url)` format ang lahat ng URL, nang walang dagdag na espasyo
- Dapat magsimula sa `./` o `../`
- Dapat may tracking ID ang lahat ng link papunta sa mga domain ng Microsoft: `?WT.mc_id=academic-105485-koreyst`
- Huwag gumamit ng mga locale na para sa partikular na bansa sa mga URL (iwasan ang `/en-us/`)
- Nakaimbak ang mga larawan sa `./images` folder at may mga mapaglarawang pangalan
- Gumamit ng mga titik Ingles, numero, at gitling sa mga pangalan ng file

### Suporta sa Pagsasalin

- Sinusuportahan ng repositoryo ang mahigit 40 wika sa pamamagitan ng mga automated na GitHub Actions
- Nakaimbak ang mga salin sa `translations/` direktoryo
- Huwag magsumite ng mga bahagyang salin
- Hindi tinatanggap ang mga salin na ginawa ng machine translation
- Nakaimbak ang mga isinaling larawan sa `translated_images/` direktoryo

## Pagsubok at Pagpapatunay

### Mga Pagsusuring Gagawin Bago Magsumite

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
   - Subukan gamit ang Azure OpenAI at OpenAI API kung naaangkop
   - Tiyaking gumagana ang mga halimbawa sa Microsoft Foundry Models kung sinusuportahan

### Walang Automated na Pagsubok

Isa itong repositoryong pang-edukasyon na nakatuon sa mga tutorial at halimbawa. Walang unit test o integration test na kailangang patakbuhin. Pangunahing isinasagawa ang pagpapatunay sa pamamagitan ng:
- Manu-manong pagsubok sa mga halimbawa ng code
- GitHub Actions para sa pagpapatunay ng Markdown
- Pagsusuri ng komunidad sa nilalamang pang-edukasyon

## Mga Alituntunin sa Pull Request

### Bago Magsumite

1. Subukan ang mga pagbabago sa code sa Python at TypeScript kung naaangkop
2. Patakbuhin ang pagpapatunay ng Markdown (awtomatikong sinisimulan kapag may PR)
3. Tiyaking may tracking ID ang lahat ng Microsoft URL
4. Tiyaking wasto ang mga relative link
5. Tiyaking maayos ang pagtukoy sa mga larawan

### Format ng Pamagat ng PR

- Gumamit ng mapaglarawang mga pamagat: `[Lesson 06] Fix Python example typo` o `Update README for lesson 08`
- Isangguni ang mga numero ng issue kung naaangkop: `Fixes #123`

### Paglalarawan ng PR

- Ipaliwanag kung ano ang binago at kung bakit
- Mag-link sa mga kaugnay na issue
- Para sa mga pagbabago sa code, tukuyin kung aling mga halimbawa ang sinubukan
- Para sa mga PR ng salin, isama ang lahat ng file para makumpleto ang salin

### Mga Kinakailangan sa Kontribusyon

- Lagdaan ang Microsoft CLA (awtomatiko sa unang PR)
- I-fork ang repositoryo papunta sa account mo bago gumawa ng mga pagbabago
- Isang PR para sa bawat lohikal na pagbabago (huwag pagsamahin ang magkakaugnay na pag-aayos)
- Panatilihing nakatuon at maliit ang mga PR hangga’t maaari

## Mga Karaniwang Workflow

### Pagdaragdag ng Bagong Halimbawa ng Code

1. Pumunta sa naaangkop na direktoryo ng aralin
2. Gumawa ng halimbawa sa `python/` o `typescript/` subdirectory
3. Sundin ang kumbensiyon sa pagbibigay-pangalan: `{provider}-{example-name}.{py|ts|js}`
4. Subukan gamit ang aktuwal na mga kredensiyal ng API
5. Idokumento sa README ng aralin ang anumang bagong variable ng kapaligiran

### Pag-update ng Dokumentasyon

1. I-edit ang README.md sa direktoryo ng aralin
2. Sundin ang mga alituntunin sa Markdown (mga tracking ID, relative link)
3. Pinangangasiwaan ng GitHub Actions ang pag-update ng mga salin (huwag manu-manong i-edit)
4. Tiyaking wasto ang lahat ng link

### Paggamit ng Dev Containers

1. May kasamang `.devcontainer/devcontainer.json`
2. Awtomatikong ini-install ng post-create script ang mga dependency ng Python
3. Naka-preconfigure ang mga extension para sa Python at Jupyter
4. Nakabatay ang kapaligiran sa `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Pag-deploy at Paglalathala

Repositoryong pantuto ito — walang proseso ng deployment. Ginagamit ang kurikulum sa pamamagitan ng:

1. **GitHub Repository**: Direktang access sa code at dokumentasyon
2. **GitHub Codespaces**: Agarang kapaligiran sa pag-develop na may naka-preconfigure na setup
3. **Microsoft Learn**: Maaaring ilathala ang nilalaman sa opisyal na platform ng pag-aaral
4. **docsify**: Site ng dokumentasyon na binuo mula sa Markdown (tingnan ang `docsifytopdf.js` at `package.json`)

### Pagbuo ng Site ng Dokumentasyon

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Pag-troubleshoot

### Mga Karaniwang Isyu

**Mga Error sa Pag-import ng Python**:
- Tiyaking naka-activate ang virtual environment
- Patakbuhin ang `pip install -r requirements.txt`
- Tiyaking Python 3.9+ ang bersiyon

**Mga Error sa Pagbuo ng TypeScript**:
- Patakbuhin ang `npm install` sa direktoryo ng partikular na app
- Tiyaking tugma ang bersiyon ng Node.js
- I-clear ang `node_modules` at muling i-install kung kinakailangan

**Mga Error sa Pagpapatotoo ng API**:
- Tiyaking umiiral ang `.env` file at tama ang mga value nito
- Tiyaking wasto at hindi pa nag-e-expire ang mga API key
- Tiyaking tama ang mga URL ng endpoint para sa iyong rehiyon

**Nawawalang mga Variable ng Kapaligiran**:
- Kopyahin ang `.env.copy` papunta sa `.env`
- Punan ang lahat ng kinakailangang value para sa araling ginagawa mo
- I-restart ang application pagkatapos mag-update `.env`

## Karagdagang Mga Mapagkukunan

- [Gabay sa Pagse-setup ng Kurso](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Mga Alituntunin sa Pag-aambag](./CONTRIBUTING.md)
- [Kodigo ng Pag-uugali](./CODE_OF_CONDUCT.md)
- [Patakaran sa Seguridad](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Koleksiyon ng mga Advanced na Halimbawa ng Code](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Mga Tala para sa Partikular na Proyekto

- Isa itong **repositoryong pang-edukasyon** na nakatuon sa pag-aaral, hindi sa production code
- Sadyang simple at nakatuon sa pagtuturo ng mga konsepto ang mga halimbawa
- Binabalanse ang kalidad ng code at kalinawan sa pagtuturo
- Standalone ang bawat aralin at maaaring tapusin nang hiwalay
- Sinusuportahan ng repositoryo ang maraming provider ng API: Azure OpenAI, OpenAI, Microsoft Foundry Models, at mga offline na provider gaya ng Foundry Local at Ollama
- Maraming wika ang nilalaman at gumagamit ito ng mga automated na workflow sa pagsasalin
- Aktibo ang komunidad sa Discord para sa mga tanong at suporta

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->