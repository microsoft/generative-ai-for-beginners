# AGENTS.md

## Projektoversigt

Dette repository indeholder et omfattende pensum med 21 lektioner, der underviser i grundlæggende generativ AI og udvikling af applikationer. Kurset er designet til begyndere og dækker alt fra grundlæggende begreber til udvikling af produktionsklare applikationer.

**Nøgleteknologier:**
- Python 3.12+ (Python 3.14.11 anbefales) med biblioteker: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript med Node.js og biblioteker: `openai` (Azure OpenAI og Microsoft Foundry Models, begge via `/openai/v1/` slutpunktet)
- Betaen `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK'et blev udfaset den 2026-08-26; brug det ikke – brug `openai` SDK'et mod Foundry `/openai/v1/` slutpunktet i stedet
- Azure OpenAI Service, OpenAI API og Microsoft Foundry Models (GitHub Models blev udfaset i slutningen af juli 2026)
- Jupyter Notebooks til interaktiv læring
- Dev Containers til et ensartet udviklingsmiljø

**Repository-struktur:**
- 21 nummererede lektionsmapper (00-21) med README-filer, kodeeksempler og opgaver
- Flere implementeringer: eksempler i Python, TypeScript og nogle gange .NET
- Oversættelsesmappe med versioner på mere end 40 sprog
- Centraliseret konfiguration via `.env` filen (brug `.env.copy` som skabelon)

## Opsætningskommandoer

### Indledende opsætning af repository

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Opsætning af Python-miljø

Brug Python 3.14.11 til nye miljøer. Python 3.12 er den ældste understøttede version.
Opret et separat miljø til lektioner med deres egen requirements-fil.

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

### Node.js/Opsætning af TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Opsætning af Dev Container (Anbefalet)

Repository'et indeholder en `.devcontainer` konfiguration til GitHub Codespaces eller VS Code Dev Containers:

1. Åbn repository'et i GitHub Codespaces eller VS Code med udvidelsen Dev Containers
2. Dev Container vil automatisk:
   - Installere Python-afhængigheder fra `requirements.txt`
   - Køre efteroprettelsesscriptet (`.devcontainer/post-create.sh`)
   - Konfigurere Jupyter-kernen

## Udviklingsarbejdsgang

### Miljøvariabler

Alle lektioner, der kræver API-adgang, bruger miljøvariabler, som er defineret i `.env`:

- `OPENAI_API_KEY` - Til OpenAI API
- `OPENAI_IMAGE_MODEL` - Valgfri direkte tilsidesættelse af OpenAI-billedsnapshot (standard: `gpt-image-2.5-flare-2026-09-08`; livscyklusporten forbliver åben)
- `AZURE_OPENAI_API_KEY` - Til Azure OpenAI i Microsoft Foundry (Azure OpenAI Service er nu en del af Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL til Azure OpenAI-slutpunkt (Foundry-ressourceslutpunkt)
- `AZURE_OPENAI_DEPLOYMENT` - Navn på tekmodelimplementering (kursuskandidat: `gpt-6-luna`, Azure-version `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Navn på indlejringsmodelimplementering (standard for kurset: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Separat billedimplementering til lektion 09; brug aldrig tekstimplementeringen
- `AZURE_OPENAI_API_VERSION` - API-version (standard: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Til Hugging Face-modeller
- `AZURE_INFERENCE_ENDPOINT` - Basis-URL til Microsoft Foundry-ressource (f.eks. `https://<resource-name>.services.ai.azure.com`, intet `/models` suffiks) til modelkataloget med flere udbydere; eksemplerne tilføjer `/openai/v1/` og bruger `openai` SDK'et
- `AZURE_INFERENCE_CREDENTIAL` - API-nøgle til Microsoft Foundry Models (erstatter det udfasede `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Kun til den selvstændige Python-opskriftseksempel i lektion 06: `key` (standard) eller `entra` med Azure CLI-legitimationsoplysninger. Andre eksempler, der bruger nøgler, læser ikke denne indstilling.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` implementering, der bruges af den selvstændige opskrift i lektion 06 og `temperature` eksempler med deaktiveret ræsonnering
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` implementering, der bruges til både dokument- og forespørgselsindlejringer i lektion 20

### Modelkonventioner (vigtigt)

- **Gennemgå udfasning og ophør separat.** Gennemgangen dateret **2026-12-11** sigter mod **2027-06-11**. Registrér udbyderen, hostingstien, den nøjagtige version, implementeringstypen, livscyklusfasen og datoerne. En GA-mærkning eller manglende dato er ingen garanti for support. Se [udbyderens livscyklustjekliste](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Kandidaten til tekstmigrering er `gpt-6-luna`**, med Responses API. Den verificerede GA-lancering på Azure den `2026-09-22` giver sammen med den normale tolvmånederspolitik en politikbaseret grænse for udfasning på `2027-09-22`; planlagt ophør er separat `2028-03-11`. Dette understøtter gennemgangsperioden, ikke gennemførelsen af det praktiske laboratoriearbejde. Udled ikke datoer alene fra versionsstrenge. Ophørsdatoen for indlejringsversion 1 fastslår ikke tilgængelighed for nye abonnementer i hele perioden. Direkte OpenAI har en separat livscyklus.
- **Understøttelse af sampling er modelspecifik.** Lektion 04/06-øvelserne bruger `gpt-6-luna` via Chat Completions med `reasoning_effort="none"`, `temperature`/`top_p` og `max_completion_tokens`. Send ikke `max_tokens` og antag ikke, at andre ræsonneringsmodeller accepterer disse indstillinger.
- **Sørg for, at små outputbudgetter kan bruges.** Simple tekstøvelser med stramme tokenbegrænsninger deaktiverer ræsonnering (`reasoning={"effort": "none"}` for Responses). Ved øvelser, der kræver ræsonnering, skal der afsættes tokens til ræsonnering såvel som synligt output. Bevar alle responselementer, når funktionsresultater returneres.
- **Bevar blokerede læringsmål.** SFT-øvelsen i lektion 18 og lektion 20/21's Mistral/Meta-generering er fortsat blokeret i gennemgangsperioden. Inferencesupport eller RFT kan ikke erstatte SFT; en anden udgiver giver ikke et tilsvarende Mistral/Meta-laboratoriearbejde. Lektion 20 genskaber alle dokument-/og forespørgselsvektorer samt FAISS-indekset med den samme indlejringsimplementering.
- **Billeder bruger en separat implementering og API.** Kandidaten i Python til lektion 09/TypeScript-migreringen bruger `gpt-image-2.5-flare` med v1 Images API, medium kvalitet og PNG/base64-output uden en dateret API-version eller den ældre `response_format`. Den nøjagtige livscyklus og validering af billeder i drift er fortsat blokeret; .NET-stien er ikke valideret.
- **Foundry Local er ikke et direkte substitut for et cloud-slutpunkt.** Den verificerede tekstd diagnosticering i CLI 0.14.0 bruger `/v1/chat/completions`, ikke cloud `/openai/v1/responses`. Supporthorisonten for preview er uafklaret. Et cachelagret Phi-tekstresultat validerer ikke indlejringer, billeder, hostede agenter, SFT, Mistral eller Meta. Anvend aldrig ophørsdatoer for Azure-hostede tjenester på downloadede vægte.
- **Hold lokal diagnostik afgrænset.** `19-slm/python/foundrylocal-chat.py` finder den eksisterende servers dynamiske port og et cachelagret model-id uden at starte en server eller downloade modeller. Brug den oprindelige værtsmaskine, ikke loopback-grænsefladen i et Codespace eller en container.

### Kørsel af Python-eksempler

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Kørsel af TypeScript-eksempler

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Kørsel af Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Arbejde med forskellige lektionstyper

- **"Læringslektioner**: Fokusér på README.md-dokumentation og begreber
- **"Byggelektionsforløb**: Medtag fungerende kodeeksempler i Python og TypeScript
- Hver lektion har en README.md med teori, gennemgang af kode og links til videoindhold

## Retningslinjer for kodestil

### Python

- Brug `python-dotenv` til håndtering af miljøvariabler
- Importér `openai` biblioteket til API-interaktioner
- Brug `pylint` til linting (nogle eksempler indeholder `# pylint: disable=all` for enkelhedens skyld)
- Følg PEP 8-navngivningskonventionerne
- Gem API-legitimationsoplysninger i `.env` filen, aldrig i kode

### TypeScript

- Brug `dotenv` pakken til miljøvariabler
- TypeScript-konfiguration i `tsconfig.json` for hver app
- Brug `openai` pakken til Azure OpenAI og Microsoft Foundry Models (ret klienten mod `/openai/v1/` slutpunktet). Kald `client.responses.create` til tekste- og funktionskaldseksempler med `gpt-6-luna`; brug `client.chat.completions.create` til udbyderspecifikke modeller og demonstrationer med eksplicit konfigureret temperatur
- Brug `nodemon` til udvikling med automatisk genindlæsning
- Byg før kørsel: `npm run build` derefter `npm start`

### Generelle konventioner

- Hold kodeeksempler enkle og lærerige
- Medtag kommentarer, der forklarer centrale begreber
- Koden i hver lektion skal være selvstændig og kunne køres
- Brug ensartet navngivning: `aoai-` præfiks til Azure OpenAI, `oai-` til OpenAI API, `githubmodels-` til Microsoft Foundry Models (ældre præfiks fra GitHub Models-perioden)

## Retningslinjer for dokumentation

### Markdown-stil

- Brug beskrivende Markdown-links med linktekst i kantede parenteser og URL'en i parenteser
- Relative links skal begynde med `./` eller `../`
- Alle links til Microsoft-domæner skal indeholde sporings-id: `?WT.mc_id=academic-105485-koreyst`
- Links til den genererede `translations/` mappe behøver ikke sporings-id'er; målfilerne skal stadig findes
- Brug ikke landespecifikke lokaliteter i URL'er (undgå `/en-us/`)
- Billeder gemmes i `./images` mappen med beskrivende navne
- Brug engelske bogstaver, tal og bindestreger i filnavne

### Understøttelse af oversættelser

- Repository'et understøtter mere end 40 sprog via automatiserede GitHub Actions
- Oversættelser gemmes i `translations/` mappen
- Indsend ikke delvise oversættelser
- Maskinoversættelser accepteres ikke
- Oversatte billeder gemmes i `translated_images/` mappen

## Test og validering

### Kontroller før indsendelse

Dette repository bruger GitHub Actions til validering. Før du indsender pull requests:

1. **Kontrollér Markdown-links**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Manuel test**:
   - Test Python-eksempler: Aktivér venv, og kør scripts
   - Test TypeScript-eksempler: `npm install`, `npm run build`, `npm start`
   - Kontrollér, at miljøvariablerne er konfigureret korrekt
   - Kontrollér, at API-nøglerne fungerer med kodeeksemplerne

3. **Kodeeksempler**:
   - Sørg for, at al kode kører uden fejl
   - Test med både Azure OpenAI og OpenAI API, hvor det er relevant
   - Kontrollér, at eksempler fungerer med Microsoft Foundry Models, hvor det understøttes

### Automatiserede tests

Kør testene af delte hjælpeprogrammer og regressionstjek af videnskabelige eksempler fra repository'ets rodmappe:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

De videnskabelige kontroller kører notebook-kode med rigtige numeriske biblioteker og syntetiske
udbydersvar. De validerer ikke tilgængeligheden af live-modeller, legitimationsoplysninger eller
tjenesteadfærd. Hold kontroller af live-udbydere adskilt, og indsend aldrig deres hemmeligheder.
Modelanmodningstestene bruger det rigtige Python OpenAI SDK med en mock HTTP-transport;
de validerer serialisering af anmodninger og håndtering af svar, ikke hostet inferens.

## Retningslinjer for pull requests

### Før indsendelse

1. Test kodeændringer i både Python og TypeScript, hvor det er relevant
2. Kør Markdown-validering (startes automatisk ved en pull request)
3. Sørg for, at sporings-id'er findes i alle Microsoft-URL'er
4. Kontrollér, at relative links er gyldige
5. Kontrollér, at billeder er refereret korrekt

### Format for pull request-titel

- Brug beskrivende titler: `[Lesson 06] Fix Python example typo` eller `Update README for lesson 08`
- Henvis til sagsnumre, hvor det er relevant: `Fixes #123`

### Beskrivelse af pull request

- Forklar, hvad der er ændret, og hvorfor
- Link til relaterede sager
- Angiv, hvilke eksempler der er testet ved kodeændringer
- Medtag alle filer for en fuldstændig oversættelse i oversættelses-pull requests

### Krav til bidrag

- Underskriv Microsoft CLA (automatisk ved den første pull request)
- Fork repository'et til din konto, før du foretager ændringer
- Én pull request pr. logisk ændring (saml ikke uvedkommende rettelser)
- Hold pull requests fokuserede og små, når det er muligt

## Almindelige arbejdsgange

### Tilføjelse af et nyt kodeeksempel

1. Gå til den relevante lektionsmappe
2. Opret eksemplet i `python/` eller `typescript/` undermappen
3. Følg navngivningskonventionen: `{provider}-{example-name}.{py|ts|js}`
4. Test med faktiske API-legitimationsoplysninger
5. Dokumentér eventuelle nye miljøvariabler i lektionens README

### Opdatering af dokumentation

1. Rediger README.md i lektionsmappen
2. Følg retningslinjerne for Markdown (sporings-id'er, relative links)
3. Opdatering af oversættelser håndteres af GitHub Actions (redigér dem ikke manuelt)
4. Kontrollér, at alle links er gyldige

### Arbejde med Dev Containers

1. Repository'et indeholder `.devcontainer/devcontainer.json`
2. Efteroprettelsesscriptet installerer automatisk Python-afhængigheder
3. Udvidelser til Python og Jupyter er forudkonfigureret
4. Miljøet er baseret på `mcr.microsoft.com/devcontainers/universal:2.13`, med Python 3.14.11 valgt af Python-funktionen

## Implementering og publicering

Dette er et læringsrepository – der er ingen implementeringsproces. Pensummet bruges via:

1. **GitHub-repository**: Direkte adgang til kode og dokumentation
2. **GitHub Codespaces**: Øjeblikkeligt udviklingsmiljø med forudkonfigureret opsætning
3. **Microsoft Learn**: Indholdet kan syndikeres til den officielle læringsplatform
4. **docsify**: Dokumentationswebsted bygget fra Markdown (se `docsifytopdf.js` og `package.json`)

### Opbygning af dokumentationswebsted

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Fejlfinding

### Almindelige problemer

**Python-importfejl**:
- Sørg for, at det virtuelle miljø er aktiveret
- Kør `pip install -r requirements.txt`
- Kontrollér, at Python-versionen er 3.12 eller nyere (3.14.11 anbefales)

**TypeScript-buildfejl**:
- Kør `npm install` i den pågældende appmappe
- Kontrollér, at Node.js-versionen er kompatibel
- Ryd `node_modules` og geninstaller om nødvendigt

**API-godkendelsesfejl**:
- Kontrollér, at `.env` filen findes og har de korrekte værdier
- Kontrollér, at API-nøglerne er gyldige og ikke er udløbet
- Sørg for, at endpoint-URL'erne er korrekte for din region

**Manglende miljøvariabler**:
- Kopiér `.env.copy` til `.env`
- Udfyld alle obligatoriske værdier for den lektion, du arbejder på
- Genstart programmet efter opdateringen `.env`

## Yderligere ressourcer

- [Vejledning til kursusopsætning](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Retningslinjer for bidrag](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Adfærdskodeks](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Sikkerhedspolitik](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Samling af avancerede kodeeksempler](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projektspecifikke bemærkninger

- Dette er et **uddannelsesrepo** med fokus på læring, ikke produktionskode
- Eksemplerne er bevidst enkle og fokuserer på at lære begreberne
- Kodekvalitet afvejes i forhold til pædagogisk tydelighed
- Hver lektion er selvstændig og kan gennemføres uafhængigt
- Repoet understøtter flere API-udbydere: Azure OpenAI, OpenAI, Microsoft Foundry Models og offlineudbydere som Foundry Local og Ollama
- Indholdet er flersproget med automatiserede oversættelsesarbejdsgange
- Aktivt fællesskab på Discord til spørgsmål og support

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->