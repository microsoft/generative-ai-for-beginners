# AGENTS.md

## Pangkalahatang-ideya ng Proyekto

Naglalaman ang repositoryong ito ng komprehensibong kurikulum na may 21 aralin tungkol sa mga batayan ng Generative AI at pagbuo ng mga application. Dinisenyo ang kurso para sa mga baguhan at saklaw nito ang lahat mula sa mga pangunahing konsepto hanggang sa pagbuo ng mga application na handa na para sa produksyon.

**Mga Pangunahing Teknolohiya:**
- Python 3.12+ (Inirerekomenda ang Python 3.14.11) na may mga library: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript na may Node.js at mga library: `openai` (Azure OpenAI at Microsoft Foundry Models, kapwa sa pamamagitan ng `/openai/v1/` endpoint)
- Ang beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ay itinigil noong 2026-08-26; huwag itong gamitin—gamitin ang `openai` SDK laban sa Foundry `/openai/v1/` endpoint sa halip
- Azure OpenAI Service, OpenAI API, at Microsoft Foundry Models (Itinigil ang GitHub Models sa katapusan ng Hulyo 2026)
- Mga Jupyter Notebook para sa interaktibong pag-aaral
- Mga Dev Container para sa pare-parehong kapaligiran sa pag-develop

**Istruktura ng Repository:**
- 21 direktoryo ng aralin na may bilang (00-21) na naglalaman ng mga README, halimbawa ng code, at takdang-aralin
- Maramihang implementasyon: mga halimbawa sa Python, TypeScript, at kung minsan ay .NET
- Direktoryo ng mga salin na may mahigit 40 wika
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

### Pag-setup ng Kapaligirang Python

Gamitin ang Python 3.14.11 para sa mga bagong kapaligiran. Ang Python 3.12 ang pinakamatandang sinusuportahang bersyon.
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

### Node.js/Pag-setup ng TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Pag-setup ng Dev Container (Inirerekomenda)

May kasamang `.devcontainer` configuration ang repository para sa GitHub Codespaces o VS Code Dev Containers:

1. Buksan ang repository sa GitHub Codespaces o VS Code na may extension na Dev Containers
2. Awtomatikong gagawin ng Dev Container ang mga sumusunod:
   - I-install ang mga dependency ng Python mula sa `requirements.txt`
   - Patakbuhin ang post-create script (`.devcontainer/post-create.sh`)
   - I-set up ang Jupyter kernel

## Daloy ng Pag-develop

### Mga Variable sa Kapaligiran

Gumagamit ang lahat ng araling nangangailangan ng API access ng mga variable sa kapaligiran na tinukoy sa `.env`:

- `OPENAI_API_KEY` - Para sa OpenAI API
- `AZURE_OPENAI_API_KEY` - Para sa Azure OpenAI sa Microsoft Foundry (Bahagi na ngayon ng Microsoft Foundry ang Azure OpenAI Service: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL ng Azure OpenAI endpoint (endpoint ng resource sa Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Pangalan ng deployment ng modelo para sa pagkumpleto ng chat (default ng kurso: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Pangalan ng deployment ng modelo para sa embeddings (default ng kurso: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Bersyon ng API (default: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Para sa mga modelo ng Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Batayang URL ng resource ng Microsoft Foundry (hal. `https://<resource-name>.services.ai.azure.com`, walang `/models` suffix) para sa katalogo ng modelong sumusuporta sa maraming provider; idinadagdag ng mga sample ang `/openai/v1/` at ginagamit ang `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - API key ng Microsoft Foundry Models (ipinapalit sa itinigil na `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Modelong hindi gumagamit ng reasoning (hal. `Llama-3.3-70B-Instruct`) na ginagamit ng mga `temperature` halimbawa, dahil hindi sinusuportahan ng mga reasoning model ang mga kontrol sa sampling

### Mga Kumbensiyon sa Modelo (mahalaga)

- **Ang default na modelo ng chat ay `gpt-5-mini`** - isang kasalukuyan at hindi pa ipinahihintong **reasoning** na modelo. Noong 2026, ang mga mas lumang modelong “mini” na kayang gumamit ng temperature (`gpt-4o-mini`, `gpt-4.1-mini`) ay *itinitigil*, kaya GPT-5 family ang ginagamit na pamantayan sa kurikulum.
- **Tinatanggihan ng mga reasoning model ang `temperature` at `top_p`**, at ginagamit ang `max_output_tokens` (Responses API) / `max_completion_tokens` (mga pagkumpleto ng chat) sa halip na `max_tokens`. Huwag **talagang** magdagdag ng `temperature`/`top_p`/`max_tokens` sa mga sample na tumatawag sa `gpt-5-mini`.
- **Para ipakita ang `temperature`**, gumagamit ang mga sample ng modelong **Llama** sa pamamagitan ng endpoint ng Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) . Gabayan ang mga reasoning model gamit ang prompt engineering at mga kontrol sa reasoning sa halip na mga sampling knob. (`AZURE_INFERENCE_CHAT_MODEL`)Fine-tuning
- **aralin 18 (pinananatili ang)** : sinusuportahan lamang ng GPT-5 ang reinforcement fine-tuning `gpt-4.1-mini`RFT (, hindi ang supervised fine-tuning)SFT (na ipinapakita roon.) Ang mga aralin 20
- Mistral (at 21) Meta (ay nagpapanatili ng) dahil para ang mga ito sa mga modelong Mistral `temperature`/`max_tokens` at Llama, na sumusuporta sa mga ito./Pagpapatakbo ng mga Halimbawa sa Python

### Pagpapatakbo ng mga Halimbawa sa TypeScript

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Pagpapatakbo ng mga Jupyter Notebook

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Paggamit sa Iba't Ibang Uri ng Aralin

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Mga araling “Learn”

- **"Ituon ang pansin sa dokumentasyon at mga konsepto sa README.md**: Mga araling “Build”
- **"May kasamang gumaganang mga halimbawa ng code sa Python at TypeScript**: May README.md ang bawat aralin na naglalaman ng teorya, paliwanag sa code, at mga link sa video
- Mga Alituntunin sa Estilo ng Code

## Python

### Gamitin ang

- para sa pamamahala ng mga variable sa kapaligiran `python-dotenv` I-import ang
- library para sa mga interaksiyon sa API `openai` Gamitin ang
- para sa linting `pylint` may ilang halimbawang gumagamit ng (para sa pagiging simple `# pylint: disable=all` Sundin ang mga kumbensiyon sa pagbibigay-pangalan ng PEP 8)
- Itago ang mga kredensiyal ng API sa
- file, huwag ilagay sa code `.env` TypeScript

### Gamitin ang

- package para sa mga variable sa kapaligiran `dotenv` I-configure ang TypeScript sa
- para sa bawat app `tsconfig.json` Gamitin ang
- package para sa Azure OpenAI at Microsoft Foundry Models `openai` ituro ang client sa (endpoint `/openai/v1/` . Tawagin ang)para sa mga OpenAI model gaya ng `client.responses.create` ; gamitin ang `gpt-5-mini`para sa mga modelong hindi mula sa OpenAI `client.chat.completions.create` hal. Llama, Mistral (at para sa mga demo ng) Gamitin ang `temperature` para sa pag-develop na may auto-reload
- I-build bago patakbuhin: `nodemon` at saka
- Mga Pangkalahatang Kumbensiyon `npm run build` Panatilihing simple at pang-edukasyon ang mga halimbawa ng code `npm start`

### Magsama ng mga komentong nagpapaliwanag sa mahahalagang konsepto

- Dapat nakapag-iisa at napapatakbo ang code ng bawat aralin
- Gumamit ng magkakatugmang pangalan:
- prefix para sa Azure OpenAI,
- para sa OpenAI API, `aoai-` para sa Microsoft Foundry Models `oai-` pinanatili ang legacy prefix mula noong panahon ng GitHub Models `githubmodels-` Mga Alituntunin sa Dokumentasyon (Estilo ng Markdown)

## Gumamit ng mga mapaglarawang Markdown link, kung saan nasa mga square bracket ang teksto ng link at nasa panaklong ang URL

### Dapat magsimula sa

- o
- ang mga relative link `./` Dapat may tracking ID na `../`
- ang lahat ng link sa mga domain ng Microsoft: `?WT.mc_id=academic-105485-koreyst`
- Hindi kailangang lagyan ng tracking ID ang mga link papunta sa nabuong direktoryong `translations/` ; gayunman, dapat umiiral ang mga target na file ng mga ito
- Huwag gumamit ng mga URL na may locale na partikular sa bansa (iwasan ang `/en-us/`)
- Nakaimbak ang mga larawan sa folder na `./images` at dapat may mapaglarawang pangalan ang mga ito
- Gumamit ng mga karakter na Ingles, numero, at gitling sa mga pangalan ng file

### Suporta sa Pagsasalin

- Sinusuportahan ng repository ang mahigit 40 wika sa pamamagitan ng mga automated na GitHub Actions
- Nakaimbak ang mga salin sa direktoryong `translations/` Huwag magsumite ng mga bahagyang salin
- Hindi tinatanggap ang mga salin na ginawa ng machine translation
- Nakaimbak ang mga isinaling larawan sa direktoryong
- Pagsubok at Pagpapatunay `translated_images/` Mga Pagsusuring Dapat Gawin Bago Magsumite

## Gumagamit ang repository na ito ng GitHub Actions para sa pagpapatunay. Bago magsumite ng PR:

### Suriin ang mga Link sa Markdown

Manu-manong Pagsubok

1. **Subukan ang mga halimbawa sa Python: I-activate ang venv at patakbuhin ang mga script**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Subukan ang mga halimbawa sa TypeScript:**:
   - Tiyaking tama ang pagkaka-configure ng mga variable sa kapaligiran
   - Tiyaking gumagana ang mga API key sa mga halimbawa ng code `npm install`, `npm run build`, `npm start`
   - Mga Halimbawa ng Code
   - Tiyaking tumatakbo ang lahat ng code nang walang error

3. **Subukan ang Azure OpenAI at OpenAI API kung naaangkop**:
   - Tiyaking gumagana ang mga halimbawa sa Microsoft Foundry Models kung sinusuportahan ito
   - Mga Automated na Pagsubok
   - Patakbuhin ang mga shared utility test at scientific sample regression check mula sa root ng repository:

### Pinapatakbo ng mga scientific check ang code ng notebook gamit ang mga totoong numerical library at sintetikong

tugon mula sa provider. Hindi nito pinatutunayan kung aktuwal na available ang mga modelo, kung tama ang mga kredensiyal, o kung paano gumagana ang

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

serbisyo. Panatilihing hiwalay ang mga live-provider check at huwag kailanman i-commit ang mga lihim nito.
Mga Alituntunin sa Pull Request
Bago Magsumite

## Subukan ang mga pagbabago sa code sa Python at TypeScript kung naaangkop

### Patakbuhin ang pagpapatunay ng Markdown

1. awtomatikong na-trigger sa PR
2. Tiyaking may tracking ID ang lahat ng URL ng Microsoft (Tiyaking wasto ang mga relative link)
3. Tiyaking tama ang mga reference sa mga larawan
4. Format ng Pamagat ng PR
5. Gumamit ng mga mapaglarawang pamagat:

### o

- Banggitin ang mga numero ng isyu kung naaangkop: `[Lesson 06] Fix Python example typo` Paglalarawan ng PR `Update README for lesson 08`
- Ipaliwanag kung ano ang binago at kung bakit `Fixes #123`

### Mag-link sa mga kaugnay na isyu

- Para sa mga pagbabago sa code, tukuyin kung aling mga halimbawa ang sinubukan
- Para sa mga PR ng pagsasalin, isama ang lahat ng file para sa kumpletong salin
- Mga Kinakailangan sa Kontribusyon
- Pirmahan ang Microsoft CLA

### awtomatiko sa unang PR

- I-fork ang repository papunta sa iyong account bago gumawa ng mga pagbabago (Isang PR para sa bawat lohikal na pagbabago)
- huwag pagsamahin ang mga walang kaugnayang pag-aayos
- Panatilihing nakatuon at maliit ang mga PR kung maaari (Mga Karaniwang Workflow)
- Pagdaragdag ng Bagong Halimbawa ng Code

## Pumunta sa naaangkop na direktoryo ng aralin

### Gumawa ng halimbawa sa

1. o
2. subdirectory `python/` Sundin ang kumbensiyon sa pagbibigay-pangalan: `typescript/` Subukan gamit ang aktuwal na mga kredensiyal ng API
3. Idokumento ang anumang bagong variable sa kapaligiran sa README ng aralin `{provider}-{example-name}.{py|ts|js}`
4. Pag-update ng Dokumentasyon
5. I-edit ang README.md sa direktoryo ng aralin

### Sundin ang mga alituntunin sa Markdown

1. mga tracking ID at relative link
2. Pinangangasiwaan ng GitHub Actions ang pag-update ng mga salin (huwag itong i-edit nang mano-mano)
3. Tiyaking wasto ang lahat ng link (Paggamit ng mga Dev Container)
4. Kasama sa repository ang

### Awtomatikong nag-i-install ng mga dependency ng Python ang post-create script

1. Paunang naka-configure ang mga extension para sa Python at Jupyter `.devcontainer/devcontainer.json`
2. Nakabatay ang kapaligiran sa
3. , at pinili ang Python 3.14.11 sa pamamagitan ng feature na Python
4. Pag-deploy at Paglalathala `mcr.microsoft.com/devcontainers/universal:2.13`Repository ito para sa pag-aaral—walang proseso ng pag-deploy. Ginagamit ang kurikulum sa pamamagitan ng:

## GitHub Repository

Direktang access sa code at dokumentasyon

1. **GitHub Codespaces**: Agarang kapaligiran sa pag-develop na may paunang naka-configure na setup
2. **Microsoft Learn**: Maaaring ilathala ang nilalaman sa opisyal na platform ng pag-aaral
3. **docsify**: Site ng dokumentasyong binuo mula sa Markdown
4. **tingnan ang**: at (Pagbuo ng Site ng Dokumentasyon `docsifytopdf.js` Pag-troubleshoot `package.json`)

### Mga Karaniwang Isyu

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Mga Error sa Pag-import ng Python

### Tiyaking naka-activate ang virtual environment

**Patakbuhin ang**:
- Tiyaking Python 3.12 o mas bago ang bersyong ginagamit
- Inirerekomenda ang 3.14.11 `pip install -r requirements.txt`
- Mga Error sa Pagbuo ng TypeScript (Patakbuhin ang)

**sa partikular na direktoryo ng app**:
- Tiyaking tugma ang bersyon ng Node.js `npm install` I-clear ang
- at muling i-install kung kinakailangan
- Mga Error sa Pagpapatotoo ng API `node_modules` Tiyaking umiiral ang

**file at tama ang mga value nito**:
- Tiyaking wasto at hindi paso ang mga API key `.env` Tiyaking tama ang mga URL ng endpoint para sa iyong rehiyon
- Mga Nawawalang Variable sa Kapaligiran
- Kopyahin ang

**papunta sa**:
- Punan ang lahat ng kinakailangang value para sa araling ginagawa mo `.env.copy` I-restart ang application pagkatapos mag-update `.env`
- Mga Karagdagang Mapagkukunan
- Gabay sa Pag-setup ng Kurso `.env`

## Mga Alituntunin sa Pag-aambag

- [Kodigo ng Asal](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Patakaran sa Seguridad](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Koleksiyon ng mga Advanced na Halimbawa ng Code](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Mga Tala para sa Partikular na Proyekto](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Isa itong](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## repositoryong pang-edukasyon

- na nakatuon sa pag-aaral, hindi sa production code **Sadyang simple at nakatuon sa pagtuturo ng mga konsepto ang mga halimbawa** Binabalanse ang kalidad ng code at kalinawan sa pagtuturo
- Nakabukod-bukod ang bawat aralin at maaaring tapusin nang mag-isa
- Sinusuportahan ng repository ang maraming API provider: Azure OpenAI, OpenAI, Microsoft Foundry Models, at mga offline provider gaya ng Foundry Local at Ollama
- Naglalaman ang repository na ito ng komprehensibong kurikulum na may 21 aralin tungkol sa mga batayan ng Generative AI at pagbuo ng mga application. Dinisenyo ang kurso para sa mga baguhan at saklaw nito ang lahat mula sa mga pangunahing konsepto hanggang sa pagbuo ng mga application na handa na para sa produksyon.
- Repository ito para sa pag-aaral—walang proseso ng pag-deploy. Ginagamit ang kurikulum sa pamamagitan ng:
- Multilingguwal ang nilalaman, na may mga awtomatikong daloy ng trabaho para sa pagsasalin
- Aktibong komunidad sa Discord para sa mga tanong at suporta

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->