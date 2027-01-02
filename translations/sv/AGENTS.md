# AGENTS.md

## Projektöversikt

Det här kodarkivet innehåller en omfattande läroplan med 21 lektioner om grunderna i generativ AI och utveckling av applikationer. Kursen riktar sig till nybörjare och täcker allt från grundläggande begrepp till att bygga produktionsklara applikationer.

**Viktig teknik:**
- Python 3.12+ (Python 3.14.11 rekommenderas) med biblioteken: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript med Node.js och biblioteken: `openai` (Azure OpenAI och Microsoft Foundry Models, båda via `/openai/v1/` slutpunkten)
- Beta-SDK:t för `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) fasades ut den 2026-08-26. Använd det inte – använd i stället `openai` SDK:t mot Foundry `/openai/v1/` slutpunkten
- Azure OpenAI Service, OpenAI API och Microsoft Foundry Models (GitHub Models fasades ut i slutet av juli 2026)
- Jupyter Notebooks för interaktiv inlärning
- Dev Containers för en konsekvent utvecklingsmiljö

**Kodarkivets struktur:**
- 21 numrerade lektionskataloger (00-21) med README-filer, kodexempel och uppgifter
- Flera implementationer: exempel i Python, TypeScript och ibland .NET
- Översättningskatalog med versioner på över 40 språk
- Centraliserad konfiguration via `.env` filen (använd `.env.copy` som mall)

## Installationskommandon

### Inledande konfiguration av kodarkivet

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Konfigurera Python-miljön

Använd Python 3.14.11 i nya miljöer. Python 3.12 är den lägsta version som stöds.
Skapa en separat miljö för lektioner med en egen requirements-fil.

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

### Node.js/Konfigurera TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Konfigurera Dev Container (Rekommenderas)

Kodarkivet innehåller en `.devcontainer` konfiguration för GitHub Codespaces eller VS Code Dev Containers:

1. Öppna kodarkivet i GitHub Codespaces eller VS Code med tillägget Dev Containers
2. Dev Container utför automatiskt följande:
   - Installera Python-beroenden från `requirements.txt`
   - Köra skriptet efter att containern skapats (`.devcontainer/post-create.sh`)
   - Konfigurera Jupyter-kärnan

## Utvecklingsflöde

### Miljövariabler

Alla lektioner som kräver API-åtkomst använder miljövariabler som definieras i `.env`:

- `OPENAI_API_KEY` – för OpenAI API
- `OPENAI_IMAGE_MODEL` – valfri direkt åsidosättning av OpenAI-bildögonblicksbild (standard: `gpt-image-2.5-flare-2026-09-08`; livscykelgrinden förblir öppen)
- `AZURE_OPENAI_API_KEY` – för Azure OpenAI i Microsoft Foundry (Azure OpenAI Service ingår nu i Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` – Azure OpenAI-slutpunktens URL (Foundry-resursens slutpunkt)
- `AZURE_OPENAI_DEPLOYMENT` – textmodellens distributionsnamn (kurskandidat: `gpt-6-luna`, Azure-version `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` – inbäddningsmodellens distributionsnamn (standard för kursen: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` – separat bilddistribution för lektion 09; använd aldrig textdistributionen
- `AZURE_OPENAI_API_VERSION` – API-version (standard: `2024-10-21`)
- `HUGGING_FACE_API_KEY` – för Hugging Face-modeller
- `AZURE_INFERENCE_ENDPOINT` – Microsoft Foundry-resursens bas-URL (t.ex. `https://<resource-name>.services.ai.azure.com`, utan `/models` suffix) för modellkatalogen med flera leverantörer; exemplen lägger till `/openai/v1/` och använder `openai` SDK:t
- `AZURE_INFERENCE_CREDENTIAL` – API-nyckel för Microsoft Foundry Models (ersätter den utfasade `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` – endast för det fristående Python-receptexemplet i lektion 06: `key` (standard) eller `entra` med autentiseringsuppgifter från Azure CLI. Andra exempel som använder nycklar läser inte den här inställningen.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` distribution som används av det fristående receptet i lektion 06 och `temperature` exempel med resonemang inaktiverat
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` distribution som används för både dokument- och frågeinbäddningar i lektion 20

### Modellkonventioner (viktigt)

- **Granska inaktuella funktioner och avveckling separat.** Granskningen daterad **2026-12-11** avser **2027-06-11**. Anteckna leverantören, värdvägen, den exakta versionen, distributionstypen, livscykelstadiet och datumen. En GA-etikett eller ett saknat datum är ingen garanti för support. Se [leverantörens checklista för livscykeln](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Kandidaten för textmigrering är `gpt-6-luna`**, med Responses API. Den verifierade GA-lanseringen på Azure den `2026-09-22` plus den normala tolvmånaderspolicyn ger en policybaserad gräns för avveckling den `2027-09-22`; planerad indragning är separat `2028-03-11`. Detta stöder granskningsperioden, inte slutförandet av praktiska labbar. Dra inte slutsatser om datum enbart från versionssträngar. Indragningsdatumet för inbäddningsversion 1 visar inte att den är tillgänglig för nya prenumerationer under hela perioden. OpenAI direkt har en separat livscykel.
- **Stöd för sampling beror på modellen.** Lektion 04/och övningarna i lektion 06 använder `gpt-6-luna` via Chat Completions med `reasoning_effort="none"`, `temperature`/`top_p` och `max_completion_tokens`. Skicka inte `max_tokens` och anta inte att andra resonemangsmodeller godtar dessa inställningar.
- **Se till att små utdatatak går att använda.** Enkla textövningar med snäva tokenbegränsningar inaktiverar resonemang (`reasoning={"effort": "none"}` för Responses). Övningar som kräver resonemang behöver utrymme både för resonemangstoken och synlig utdata. Bevara alla objekt i svaret när funktionsresultat returneras.
- **Bevara blockerade lärandemål.** SFT-övningen i lektion 18 och lektionerna 20 och/21:s Mistral- och/Meta-generering förblir blockerade under granskningsperioden. Stöd för inferens eller RFT ersätter inte SFT; en annan utgivare är inte likvärdig med ett Mistral- och/Meta-labb. Lektion 20 återskapar alla dokument- och/frågevektorer och sitt FAISS-index med samma inbäddningsdistribution.
- **Bilder använder en separat distribution och ett separat API.** Python-kandidaten för lektion 09:s/TypeScript-migrering använder `gpt-image-2.5-flare` med v1 Images API, medelkvalitet och PNG/utdata i base64-format, utan daterad API-version eller äldre `response_format`. Exakt livscykel och validering av bilder i realtid är fortsatt blockerade; .NET-vägen är inte validerad.
- **Foundry Local är inte en direkt ersättning för en molnslutpunkt.** Den verifierade textdiagnostiken med CLI 0.14.0 använder `/v1/chat/completions`, inte molnets `/openai/v1/responses`. Stödperioden för förhandsversionen är inte fastställd. Ett cachat Phi-textsvar validerar inte inbäddningar, bilder, värdbaserade agenter, SFT, Mistral eller Meta. Tillämpa aldrig avvecklingsdatum för Azure-värdtjänster på nedladdade vikter.
- **Begränsa lokal diagnostik.** `19-slm/python/foundrylocal-chat.py` hittar den befintliga serverns dynamiska port och ett cachat modell-ID utan att starta en server eller ladda ned modeller. Använd värddatorns inbyggda miljö, inte loopback-gränssnittet i Codespace eller en container.

### Köra Python-exempel

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Köra TypeScript-exempel

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Köra Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Arbeta med olika lektionstyper

- **"Lär dig-**: Fokusera på dokumentation och begrepp i README.md
- **"Bygg-**: Inkludera fungerande kodexempel i Python och TypeScript
- Varje lektion har en README.md med teori, kodgenomgångar och länkar till videoinnehåll

## Riktlinjer för kodstil

### Python

- Använd `python-dotenv` för hantering av miljövariabler
- Importera `openai` biblioteket för API-interaktioner
- Använd `pylint` för lintning (vissa exempel inkluderar `# pylint: disable=all` för enkelhetens skull)
- Följ PEP 8:s namngivningskonventioner
- Lagra API-autentiseringsuppgifter i `.env` filen, aldrig i koden

### TypeScript

- Använd `dotenv` paketet för miljövariabler
- TypeScript-konfiguration i `tsconfig.json` för varje app
- Använd `openai` paketet för Azure OpenAI och Microsoft Foundry Models (peka klienten mot `/openai/v1/` slutpunkten). Anropa `client.responses.create` för text- och funktionsanropsexempel med `gpt-6-luna`; använd `client.chat.completions.create` för leverantörsspecifika modeller och temperaturdemonstrationer med uttrycklig konfiguration
- Använd `nodemon` för utveckling med automatisk omladdning
- Bygg före körning: `npm run build` därefter `npm start`

### Allmänna konventioner

- Håll kodexemplen enkla och pedagogiska
- Lägg till kommentarer som förklarar viktiga begrepp
- Koden i varje lektion ska vara fristående och körbar
- Använd konsekvent namngivning: `aoai-` prefix för Azure OpenAI, `oai-` för OpenAI API, `githubmodels-` för Microsoft Foundry Models (äldre prefix från GitHub Models-eran behålls)

## Dokumentationsriktlinjer

### Markdown-format

- Använd beskrivande Markdown-länkar med länktext inom hakparenteser och URL:en inom parenteser
- Relativa länkar måste börja med `./` eller `../`
- Alla länkar till Microsoft-domäner måste innehålla spårnings-ID:t: `?WT.mc_id=academic-105485-koreyst`
- Länkar till den genererade `translations/` katalogen behöver inte spårnings-ID:n; målfilen måste ändå finnas
- Använd inte landsspecifika språkversioner i URL:er (undvik `/en-us/`)
- Bilder lagras i `./images` katalogen med beskrivande namn
- Använd engelska bokstäver, siffror och bindestreck i filnamn

### Översättningsstöd

- Kodarkivet stöder över 40 språk via automatiserade GitHub Actions
- Översättningar lagras i `translations/` katalogen
- Skicka inte in ofullständiga översättningar
- Maskinöversättningar godtas inte
- Översatta bilder lagras i `translated_images/` katalogen

## Testning och validering

### Kontroller före inskickning

Det här kodarkivet använder GitHub Actions för validering. Innan du skickar in PR:er:

1. **Kontrollera Markdown-länkar**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Manuell testning**:
   - Testa Python-exempel: aktivera venv och kör skripten
   - Testa TypeScript-exempel: `npm install`, `npm run build`, `npm start`
   - Kontrollera att miljövariablerna är korrekt konfigurerade
   - Kontrollera att API-nycklarna fungerar med kodexemplen

3. **Kodexempel**:
   - Kontrollera att all kod körs utan fel
   - Testa med både Azure OpenAI och OpenAI API där det är tillämpligt
   - Kontrollera att exemplen fungerar med Microsoft Foundry Models där det stöds

### Automatiserade tester

Kör testerna för delade verktyg och regressionstesterna för vetenskapliga exempel från kodarkivets rot:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

De vetenskapliga kontrollerna kör notebook-kod med riktiga numeriska bibliotek och syntetiska
svar från leverantörer. De validerar inte tillgänglighet för live-modeller, autentiseringsuppgifter eller
tjänstens beteende. Håll kontroller av live-leverantörer separata och checka aldrig in deras hemligheter.
Modellförfrågningstesterna använder det riktiga OpenAI-SDK:t för Python med en simulerad HTTP-transport;
de validerar serialisering av förfrågningar och hantering av svar, inte inferens på värdtjänsten.

## Riktlinjer för pull requests

### Innan du skickar in

1. Testa kodändringar i både Python och TypeScript där det är tillämpligt
2. Kör Markdown-validering (körs automatiskt för PR:er)
3. Kontrollera att spårnings-ID:n finns i alla Microsoft-URL:er
4. Kontrollera att relativa länkar är giltiga
5. Kontrollera att bilder refereras korrekt

### Format för PR-titlar

- Använd beskrivande titlar: `[Lesson 06] Fix Python example typo` eller `Update README for lesson 08`
- Ange ärendenummer där det är tillämpligt: `Fixes #123`

### PR-beskrivning

- Förklara vad som ändrats och varför
- Länka till relaterade ärenden
- Ange vilka exempel som testats för kodändringar
- Ta med alla filer för en fullständig översättning i översättnings-PR:er

### Krav för bidrag

- Underteckna Microsoft CLA (sker automatiskt vid den första PR:en)
- Förgrena kodarkivet till ditt konto innan du gör ändringar
- En PR per logisk ändring (kombinera inte orelaterade korrigeringar)
- Håll PR:er fokuserade och små när det är möjligt

## Vanliga arbetsflöden

### Lägga till ett nytt kodexempel

1. Gå till den aktuella lektionskatalogen
2. Skapa exemplet i `python/` eller `typescript/` underkatalogen
3. Följ namngivningskonventionen: `{provider}-{example-name}.{py|ts|js}`
4. Testa med faktiska API-autentiseringsuppgifter
5. Dokumentera nya miljövariabler i lektionens README

### Uppdatera dokumentation

1. Redigera README.md i lektionskatalogen
2. Följ riktlinjerna för Markdown (spårnings-ID:n och relativa länkar)
3. Uppdateringar av översättningar hanteras av GitHub Actions (redigera dem inte manuellt)
4. Kontrollera att alla länkar är giltiga

### Arbeta med Dev Containers

1. Kodarkivet innehåller `.devcontainer/devcontainer.json`
2. Skriptet efter att containern skapats installerar Python-beroenden automatiskt
3. Tillägg för Python och Jupyter är förkonfigurerade
4. Miljön baseras på `mcr.microsoft.com/devcontainers/universal:2.13`, med Python 3.14.11 valt av Python-funktionen

## Distribution och publicering

Det här är ett utbildningskodarkiv – det finns ingen distributionsprocess. Läroplanen används via:

1. **GitHub-kodarkiv**: Direkt åtkomst till kod och dokumentation
2. **GitHub Codespaces**: Omedelbar utvecklingsmiljö med förkonfigurerad konfiguration
3. **Microsoft Learn**: Innehåll kan syndikeras till den officiella lärplattformen
4. **docsify**: Dokumentationswebbplats byggd från Markdown (se `docsifytopdf.js` och `package.json`)

### Bygga en dokumentationswebbplats

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Felsökning

### Vanliga problem

**Python-importfel**:
- Se till att den virtuella miljön är aktiverad
- Kör `pip install -r requirements.txt`
- Kontrollera att Python-versionen är 3.12 eller senare (3.14.11 rekommenderas)

**TypeScript-byggfel**:
- Kör `npm install` i den specifika appkatalogen
- Kontrollera att Node.js-versionen är kompatibel
- Rensa `node_modules` och installera om vid behov

**API-autentiseringsfel**:
- Verifiera `.env` filen finns och har korrekta värden
- Kontrollera att API-nycklarna är giltiga och inte har gått ut
- Säkerställ att slutpunktsadresserna är korrekta för din region

**Miljövariabler som saknas**:
- Kopiera `.env.copy` till `.env`
- Fyll i alla obligatoriska värden för lektionen du arbetar med
- Starta om programmet efter uppdatering `.env`

## Ytterligare resurser

- [Kursens installationsguide](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Riktlinjer för bidrag](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Uppförandekod](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Säkerhetspolicy](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Samling avancerade kodexempel](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projektspecifika anteckningar

- Detta är ett **utbildningsarkiv** med fokus på lärande, inte produktionskod
- Exemplen är avsiktligt enkla och fokuserar på att lära ut koncept
- Kodkvalitet vägs mot pedagogisk tydlighet
- Varje lektion är fristående och kan genomföras självständigt
- Kodförrådet stöder flera API-leverantörer: Azure OpenAI, OpenAI, Microsoft Foundry Models och offlineleverantörer som Foundry Local och Ollama
- Innehållet är flerspråkigt och använder automatiserade översättningsflöden
- Aktiv community på Discord för frågor och support

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->