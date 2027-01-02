# AGENTS.md

## Prosjektoversikt

Dette repositoriet inneholder et omfattende pensum med 21 leksjoner som lærer bort grunnleggende generativ KI og utvikling av applikasjoner. Kurset er laget for nybegynnere og dekker alt fra grunnleggende konsepter til utvikling av produksjonsklare applikasjoner.

**Viktige teknologier:**
- Python 3.12+ (Python 3.14.11 anbefales) med biblioteker: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript med Node.js og biblioteker: `openai` (Azure OpenAI og Microsoft Foundry Models, begge via `/openai/v1/` endepunktet)
- Betaen `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK-et ble avviklet 2026-08-26; ikke bruk det – bruk `openai` SDK-et mot Foundry- `/openai/v1/` endepunktet i stedet
- Azure OpenAI Service, OpenAI API og Microsoft Foundry Models (GitHub Models ble avviklet i slutten av juli 2026)
- Jupyter Notebooks for interaktiv læring
- Dev Containers for et konsistent utviklingsmiljø

**Repositoriets struktur:**
- 21 nummererte leksjonskataloger (00-21) som inneholder README-filer, kodeeksempler og oppgaver
- Flere implementasjoner: Python, TypeScript og noen ganger .NET-eksempler
- Oversettelseskatalog med versjoner på over 40 språk
- Sentralisert konfigurasjon via `.env` filen (bruk `.env.copy` som mal)

## Oppsettskommandoer

### Førstegangsoppsett av repositoriet

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Oppsett av Python-miljø

Bruk Python 3.14.11 for nye miljøer. Python 3.12 er den laveste støttede versjonen.
Opprett et separat miljø for leksjoner med egne requirements-filer.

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

### Node.js/Oppsett av TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Oppsett av Dev Container (Anbefalt)

Repositoriet inneholder en `.devcontainer` konfigurasjon for GitHub Codespaces eller VS Code Dev Containers:

1. Åpne repositoriet i GitHub Codespaces eller VS Code med Dev Containers-utvidelsen
2. Dev Container vil automatisk:
   - Installere Python-avhengigheter fra `requirements.txt`
   - Kjøre skriptet etter opprettelse (`.devcontainer/post-create.sh`)
   - Sette opp en Jupyter-kjerne

## Arbeidsflyt for utvikling

### Miljøvariabler

Alle leksjonene som krever API-tilgang, bruker miljøvariabler definert i `.env`:

- `OPENAI_API_KEY` - For OpenAI API
- `OPENAI_IMAGE_MODEL` - Valgfri direkte overstyring av OpenAI-bildeøyeblikksbilde (standard: `gpt-image-2.5-flare-2026-09-08`; livssyklusstyringen forblir åpen)
- `AZURE_OPENAI_API_KEY` - For Azure OpenAI i Microsoft Foundry (Azure OpenAI Service er nå en del av Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL for Azure OpenAI-endepunkt (Foundry-ressursendepunkt)
- `AZURE_OPENAI_DEPLOYMENT` - Distribusjonsnavn for tekstmodell (foreslått kursverdi: `gpt-6-luna`, Azure-versjon `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Distribusjonsnavn for innebyggingsmodell (standard for kurset: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Separat bildedistribusjon for leksjon 09; bruk aldri tekstd distribusjonen
- `AZURE_OPENAI_API_VERSION` - API-versjon (standard: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - For Hugging Face-modeller
- `AZURE_INFERENCE_ENDPOINT` - Grunn-URL for Microsoft Foundry-ressurs (f.eks. `https://<resource-name>.services.ai.azure.com`, ingen `/models` suffiks) for modellkatalogen med flere leverandører; eksemplene legger til `/openai/v1/` og bruker `openai` SDK-et
- `AZURE_INFERENCE_CREDENTIAL` - API-nøkkel for Microsoft Foundry Models (erstatter det avviklede `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Kun for den frittstående Python-oppskriften i leksjon 06: `key` (standard) eller `entra` med Azure CLI-legitimasjon. Andre eksempler som bruker nøkler, leser ikke denne bryteren.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` distribusjon brukt av den frittstående oppskriften i leksjon 06 og `temperature` eksempler der resonnering er deaktivert
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` distribusjon brukt for både dokument- og spørringsinnebygginger i leksjon 20

### Konvensjoner for modeller (viktig)

- **Vurder foreldelse og avvikling separat.** Gjennomgangen datert **2026-12-11** retter seg mot **2027-06-11**. Registrer leverandør, vertsoppsett, nøyaktig versjon, distribusjonstype, livssyklusfase og datoer. En GA-merking eller manglende dato er ingen garanti for støtte. Se [sjekklisten for leverandørens livssyklus](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Kandidaten for tekstmigrering er `gpt-6-luna`**, med Responses API. Den bekreftede GA-lanseringen for Azure den `2026-09-22` pluss den vanlige tolvmånederspolicyen gir en policybasert grense for foreldelse på `2027-09-22`; planlagt avvikling er separat `2028-03-11`. Dette underbygger vurderingsperioden, ikke fullføring av den praktiske øvingen. Ikke utled datoer ut fra versjonsstrenger alene. Avviklingsdatoen for innebyggingsversjon 1 fastslår ikke at den vil være tilgjengelig for nye abonnementer gjennom hele perioden. Direct OpenAI har en egen livssyklus.
- **Støtte for sampling er modellspesifikk.** Leksjon 04/06-øvelsene bruker `gpt-6-luna` via Chat Completions med `reasoning_effort="none"`, `temperature`/`top_p` og `max_completion_tokens`. Ikke send `max_tokens` eller anta at andre resonneringsmodeller godtar disse innstillingene.
- **Sørg for at små utdatabudsjetter kan brukes.** Enkle tekstøvelser med stramme tokenbegrensninger deaktiverer resonnering (`reasoning={"effort": "none"}` for Responses). For øvelser som krever resonnering, må du budsjettere for resonneringstokener i tillegg til synlig utdata. Behold alle svarselementer når du returnerer funksjonsresultater.
- **Bevar blokkerte læringsmål.** SFT-øvelsen i leksjon 18 og leksjonene 20/21 med Mistral/Meta-generering forblir blokkert gjennom vurderingsperioden. Støtte for inferens eller RFT er ikke en erstatning for SFT; en annen utgiver gir ikke et tilsvarende Mistral/Meta-laboratorium. Leksjon 20 genererer alle dokument-/og spørringsvektorer samt FAISS-indeksen på nytt med samme innebyggingsdistribusjon.
- **Bilder bruker en separat distribusjon og et eget API.** Den foreslåtte Python-kandidaten for leksjon 09/TypeScript-migreringen bruker `gpt-image-2.5-flare` med v1 Images API, middels kvalitet og PNG/base64-utdata, uten en datert API-versjon eller det eldre `response_format`. Nøyaktig livssyklus og validering av bilder i sanntid forblir blokkert; .NET-løpet er ikke validert.
- **Foundry Local er ikke et direkte erstatningsendepunkt for skyen.** Den bekreftede tekstd diagnostikken i CLI 0.14.0 bruker `/v1/chat/completions`, ikke skyens `/openai/v1/responses`. Støtteperioden for forhåndsversjonen er uavklart. Et bufret Phi-tekstsvar validerer ikke innebygginger, bilder, vertsbaserte agenter, SFT, Mistral eller Meta. Bruk aldri avviklingsdatoer for Azure-vertstjenester på nedlastede vekter.
- **Begrens lokal diagnostikk.** `19-slm/python/foundrylocal-chat.py` finner den eksisterende serverens dynamiske port og en bufret modell-ID uten å starte en server eller laste ned modeller. Bruk den opprinnelige verten, ikke loopback-grensesnittet til en Codespace eller container.

### Kjøre Python-eksempler

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Kjøre TypeScript-eksempler

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Kjøre Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Arbeid med ulike typer leksjoner

- **"Lær"-leksjoner**: Fokuser på README.md-dokumentasjon og konsepter
- **"Bygg"-leksjoner**: Inkluder fungerende kodeeksempler i Python og TypeScript
- Hver leksjon har en README.md med teori, gjennomgang av kode og lenker til videoinnhold

## Retningslinjer for kodestil

### Python

- Bruk `python-dotenv` for håndtering av miljøvariabler
- Importer `openai` biblioteket for API-interaksjoner
- Bruk `pylint` til linting (noen eksempler inkluderer `# pylint: disable=all` for enkelhets skyld)
- Følg navnekonvensjonene i PEP 8
- Lagre API-legitimasjon i `.env` filen, aldri i kode

### TypeScript

- Bruk `dotenv` pakken for miljøvariabler
- TypeScript-konfigurasjon i `tsconfig.json` for hver app
- Bruk `openai` pakken for Azure OpenAI og Microsoft Foundry Models (pek klienten mot `/openai/v1/` endepunktet). Kall `client.responses.create` for tekster og eksempler på funksjonskall som bruker `gpt-6-luna`; bruk `client.chat.completions.create` for leverandørspesifikke modeller og demonstrasjoner med eksplisitt konfigurert temperatur
- Bruk `nodemon` for utvikling med automatisk omlasting
- Bygg før kjøring: `npm run build` deretter `npm start`

### Generelle konvensjoner

- Hold kodeeksemplene enkle og pedagogiske
- Inkluder kommentarer som forklarer viktige konsepter
- Koden i hver leksjon skal kunne kjøres selvstendig
- Bruk konsekvent navngivning: `aoai-` prefiks for Azure OpenAI, `oai-` for OpenAI API, `githubmodels-` for Microsoft Foundry Models (eldre prefiks fra tiden med GitHub Models beholdes)

## Retningslinjer for dokumentasjon

### Markdown-stil

- Bruk beskrivende Markdown-lenker, med lenketeksten i hakeparenteser og URL-en i parenteser
- Relative lenker må begynne med `./` eller `../`
- Alle lenker til Microsoft-domener må ha sporings-ID-en: `?WT.mc_id=academic-105485-koreyst`
- Lenker til den genererte `translations/` katalogen trenger ikke sporings-ID-er; målfilene må likevel finnes
- Ikke bruk landsspesifikke nasjonale innstillinger i URL-er (unngå `/en-us/`)
- Bilder lagres i `./images` mappen med beskrivende navn
- Bruk engelske bokstaver, tall og bindestreker i filnavn

### Støtte for oversettelser

- Repositoriet støtter over 40 språk via automatiserte GitHub Actions
- Oversettelser lagres i `translations/` katalogen
- Ikke send inn delvise oversettelser
- Maskinoversettelser godtas ikke
- Oversatte bilder lagres i `translated_images/` katalogen

## Testing og validering

### Kontroller før innsending

Dette repositoriet bruker GitHub Actions til validering. Før du sender inn PR-er:

1. **Kontroller Markdown-lenker**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Manuell testing**:
   - Test Python-eksempler: Aktiver venv og kjør skriptene
   - Test TypeScript-eksempler: `npm install`, `npm run build`, `npm start`
   - Kontroller at miljøvariablene er riktig konfigurert
   - Kontroller at API-nøklene fungerer med kodeeksemplene

3. **Kodeeksempler**:
   - Sørg for at all kode kjører uten feil
   - Test med både Azure OpenAI og OpenAI API når det er aktuelt
   - Kontroller at eksemplene fungerer med Microsoft Foundry Models der dette støttes

### Automatiserte tester

Kjør testene for delte verktøy og regresjonskontrollene for vitenskapelige eksempler fra repositoriets rotkatalog:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

De vitenskapelige kontrollene kjører notebook-kode med ekte numeriske biblioteker og syntetiske
svar fra leverandører. De validerer ikke tilgjengeligheten til aktive modeller, legitimasjon eller
tjenesteatferd. Hold kontroller mot aktive leverandører atskilt, og legg aldri inn hemmeligheter i repositoriet.
Modellforespørselstestene bruker den ekte Python OpenAI SDK-en med en simulert HTTP-transport;
de validerer serialisering av forespørsler og håndtering av svar, ikke vertsbasert inferens.

## Retningslinjer for pull requests

### Før innsending

1. Test kodeendringer i både Python og TypeScript når det er aktuelt
2. Kjør Markdown-validering (kjøres automatisk for PR-er)
3. Sørg for at alle Microsoft-URL-er har sporings-ID-er
4. Kontroller at relative lenker er gyldige
5. Kontroller at bildene refereres til på riktig måte

### Format for PR-tittel

- Bruk beskrivende titler: `[Lesson 06] Fix Python example typo` eller `Update README for lesson 08`
- Referer til problemmeldinger når det er aktuelt: `Fixes #123`

### PR-beskrivelse

- Forklar hva som ble endret og hvorfor
- Lenk til relaterte problemmeldinger
- For kodeendringer må du oppgi hvilke eksempler som ble testet
- For oversettelses-PR-er må du inkludere alle filene for en fullstendig oversettelse

### Krav for bidrag

- Signer Microsoft CLA (gjøres automatisk ved første PR)
- Fork repositoriet til kontoen din før du gjør endringer
- Én PR per logisk endring (ikke kombiner urelaterte rettelser)
- Hold PR-er fokuserte og små når det er mulig

## Vanlige arbeidsflyter

### Legge til et nytt kodeeksempel

1. Gå til den aktuelle leksjonskatalogen
2. Opprett eksemplet i `python/` eller `typescript/` underkatalogen
3. Følg navnekonvensjonen: `{provider}-{example-name}.{py|ts|js}`
4. Test med faktiske API-legitimasjonsopplysninger
5. Dokumenter eventuelle nye miljøvariabler i leksjonens README

### Oppdatere dokumentasjon

1. Rediger README.md i leksjonskatalogen
2. Følg retningslinjene for Markdown (sporings-ID-er, relative lenker)
3. Oppdatering av oversettelser håndteres av GitHub Actions (ikke rediger manuelt)
4. Kontroller at alle lenkene er gyldige

### Arbeid med Dev Containers

1. Repositoriet inneholder `.devcontainer/devcontainer.json`
2. Skriptet etter opprettelse installerer Python-avhengigheter automatisk
3. Utvidelser for Python og Jupyter er forhåndskonfigurert
4. Miljøet er basert på `mcr.microsoft.com/devcontainers/universal:2.13`, med Python 3.14.11 valgt av Python-funksjonen

## Distribusjon og publisering

Dette er et læringsrepositorium – det finnes ingen distribusjonsprosess. Pensumet brukes via:

1. **GitHub-repositorium**: Direkte tilgang til kode og dokumentasjon
2. **GitHub Codespaces**: Umiddelbart utviklingsmiljø med forhåndskonfigurert oppsett
3. **Microsoft Learn**: Innhold kan syndikeres til den offisielle læringsplattformen
4. **docsify**: Dokumentasjonsnettsted bygget fra Markdown (se `docsifytopdf.js` og `package.json`)

### Bygge et dokumentasjonsnettsted

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Feilsøking

### Vanlige problemer

**Python-importfeil**:
- Kontroller at det virtuelle miljøet er aktivert
- Kjør `pip install -r requirements.txt`
- Kontroller at Python-versjonen er 3.12 eller nyere (3.14.11 anbefales)

**TypeScript-byggfeil**:
- Kjør `npm install` i den aktuelle appkatalogen
- Kontroller at Node.js-versjonen er kompatibel
- Tøm `node_modules` og installer på nytt ved behov

**Feil ved API-autentisering**:
- Kontroller at `.env` filen finnes og har riktige verdier
- Kontroller at API-nøklene er gyldige og ikke har utløpt
- Kontroller at endepunktadressene er riktige for regionen din

**Manglende miljøvariabler**:
- Kopier `.env.copy` til `.env`
- Fyll ut alle obligatoriske verdier for leksjonen du jobber med
- Start programmet på nytt etter oppdateringen `.env`

## Flere ressurser

- [Veiledning for kursoppsett](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Retningslinjer for bidrag](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Atferdsregler](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Sikkerhetspolicy](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Samling med avanserte kodeeksempler](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Prosjektspesifikke merknader

- Dette er et **opplæringsarkiv** med fokus på læring, ikke produksjonskode
- Eksemplene er med vilje enkle og fokuserer på å lære bort konsepter
- Kodekvalitet balanseres mot pedagogisk tydelighet
- Hver leksjon er selvstendig og kan gjennomføres uavhengig
- Arkivet støtter flere API-leverandører: Azure OpenAI, OpenAI, Microsoft Foundry Models og frakoblede leverandører som Foundry Local og Ollama
- Innholdet er flerspråklig, med automatiserte arbeidsflyter for oversettelse
- Aktivt fellesskap på Discord for spørsmål og støtte

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->