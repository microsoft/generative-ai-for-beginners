# Velge og konfigurere en LLM-leverandør 🔑

Oppgaver **kan** også settes opp for å fungere mot en eller flere store språkmodell-implementasjoner (LLM) gjennom en støttet tjenesteleverandør som OpenAI, Azure eller Hugging Face. Disse tilbyr et _hostet endepunkt_ (API) som vi kan få tilgang til programmatisk med riktig legitimasjon (API-nøkkel eller token). I dette kurset diskuterer vi disse leverandørene:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) med ulike modeller, inkludert den sentrale GPT-serien.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) for OpenAI-modeller med fokus på klargjøring for bedrifter
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for modeller fra OpenAI, Meta, Mistral, Cohere, Microsoft og flere, med Microsoft Entra ID eller API-nøkkelautentisering for ressursen, der endepunktet støtter det
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) for modeller med åpen kildekode og inferensserver
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) eller [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) hvis du heller vil kjøre modeller helt frakoblet på din egen enhet, uten behov for skyabonnement

**Du må bruke dine egne kontoer for disse øvelsene**. Oppgavene er valgfrie, så du kan velge å sette opp én, alle — eller ingen — av leverandørene basert på dine interesser. Noe veiledning for registrering:

| Registrering | Kostnad | API-nøkkel | Testmiljø | Kommentarer |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Priser](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Prosjektbasert](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Ingen kode, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Flere modeller tilgjengelig |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Priser](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Hurtigstart for SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Hurtigstart for Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Må søke på forhånd for å få tilgang](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Priser](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Prosjektoppsett](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry-testmiljø](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-abonnement kreves; sjekk kostnader for modeller/verktøy, om du kvalifiserer for prøveperiode og kvoter |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Priser](https://huggingface.co/pricing) | [Tilgangstokener](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat har et begrenset utvalg modeller](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Gratis (kjører på enheten din) | Ikke nødvendig | [Lokal CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Fungerer helt uten nett, OpenAI-kompatibelt endepunkt |
| | | | | |

Følg instruksjonene nedenfor for å _konfigurere_ dette depotet for bruk med forskjellige leverandører. Oppgaver som krever en spesifikk leverandør vil inneholde en av disse taggene i filnavnet:

- `aoai` - krever Azure OpenAI-endepunkt og nøkkel
- `oai` - krever OpenAI-endepunkt og nøkkel
- `hf` - krever Hugging Face-token
- `githubmodels` - prefiks for eldre filnavn; disse migrerte eksemplene krever et Microsoft Foundry Models-endepunkt og en nøkkel

Du kan konfigurere en, ingen, eller alle leverandørene. Relaterte oppgaver vil bare feile hvis legitimasjon mangler.

## Opprett `.env`-fil

Vi antar at du allerede har lest veiledningen ovenfor og registrert deg hos den relevante leverandøren, og skaffet nødvendig autentiseringsinformasjon (API_KEY eller token). Når det gjelder Azure OpenAI, antar vi også at du har en gyldig implementasjon av en Azure OpenAI-tjeneste (endepunkt) med minst én GPT-modell utplassert for chat-fullføring.

Neste steg er å konfigurere dine **lokale miljøvariabler** som følger:

1. Se i rotmappen etter en `.env.copy`-fil som skal ha innhold omtrent som dette:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Kopier den filen til `.env` med kommandoen nedenfor. Denne filen er _ignorert av Git_, slik at hemmeligheter holdes trygge.

   ```bash
   cp .env.copy .env
   ```

3. Fyll inn verdiene (erstatt plassholderne på høyre side av `=`) som beskrevet i neste avsnitt.

4. (Valgfritt) Hvis du bruker GitHub Codespaces, kan du lagre miljøvariabler som _Codespaces-hemmeligheter_ knyttet til dette repositoriet. I så fall trenger du ikke å sette opp en lokal .env-fil. **Vær imidlertid oppmerksom på at dette alternativet bare fungerer hvis du bruker GitHub Codespaces.** Du må fortsatt sette opp .env-filen hvis du bruker Docker Desktop i stedet.

## Fyll ut `.env`-filen

La oss se raskt på variabelnavnene for å forstå hva de representerer:

| Variabel  | Beskrivelse  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Dette er brukerens tilgangstoken som du konfigurerte i profilen din |
| OPENAI_API_KEY | Dette er autorisasjonsnøkkelen for bruk av tjenesten med OpenAI-endepunkter som ikke er Azure |
| AZURE_OPENAI_API_KEY | Dette er autorisasjonsnøkkelen for bruk av tjenesten |
| AZURE_OPENAI_ENDPOINT | Dette er det distribuerte endepunktet for en Azure OpenAI-ressurs |
| AZURE_OPENAI_DEPLOYMENT | Dette er distribusjonsendepunktet for _tekstgenereringsmodellen_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Dette er distribusjonsendepunktet for _tekstinnbyggingsmodellen_ |
| AZURE_INFERENCE_ENDPOINT | Dette er basisendepunktet for Microsoft Foundry-ressursen din (f.eks. `https://<resource-name>.services.ai.azure.com`), som brukes for Microsoft Foundry Models. Eksemplene legger `/openai/v1/` til dette |
| AZURE_INFERENCE_CREDENTIAL | Dette er API-nøkkelen for Microsoft Foundry-prosjektet ditt |
| | |

Merk: De to siste Azure OpenAI-variablene angir som standardmodell for chat-fullføring (tekstgenerering) og vektorsøk (embedding) henholdsvis. Instruksjoner for å sette disse vil bli gitt i relevante oppgaver.

## Konfigurer Azure OpenAI: Fra portalen

> **Merk:** Azure OpenAI Service er nå en del av [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ressurser og implementasjoner vises fortsatt i Azure-portalen, men daglig modelladministrasjon (implementasjoner, prøveområde, overvåking) skjer nå i Foundry-portalen i stedet for den gamle frittstående "Azure OpenAI Studio".

Azure OpenAI endepunkt- og nøkkelverdier finner du i [Azure-portalen](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), så la oss starte der.

1. Gå til [Azure-portalen](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klikk på **Keys and Endpoint**-valget i sidemenyen (meny til venstre).
1. Klikk **Vis nøkler** - du skal se følgende: KEY 1, KEY 2 og Endepunkt.
1. Bruk verdien til KEY 1 for AZURE_OPENAI_API_KEY
1. Bruk Endepunkt-verdien for AZURE_OPENAI_ENDPOINT

Deretter trenger vi endepunktene for de spesifikke modellene vi har implementert.

1. Klikk på **Model deployments**-valget i sidemenyen (venstremeny) for Azure OpenAI-ressursen.
1. På destinasjonssiden klikker du **Gå til Microsoft Foundry-portalen** (eller **Administrer implementasjoner**, avhengig av ressurs type)

Dette tar deg til Microsoft Foundry-portalen, hvor vi finner de andre verdiene som beskrevet nedenfor.

## Konfigurer Azure OpenAI: Fra Microsoft Foundry-portalen

1. Naviger til [Microsoft Foundry-portalen](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **fra din ressurs** som beskrevet ovenfor.
1. Klikk på fanen **Deployments** (sidemeny, venstre) for å se nåværende implementerte modeller.
1. Hvis ønsket modell ikke er implementert, bruk **Deploy model** for å implementere den fra [modellkatalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Du trenger en _tekstgenerering_-modell — vi anbefaler: **gpt-5-mini**
1. Du trenger en _tekst-embedding_-modell — vi anbefaler **text-embedding-3-small**

Oppdater nå miljøvariablene for å reflektere det _Implementeringsnavnet_ som brukes. Dette vil vanligvis være det samme som modellnavnet med mindre det er endret eksplisitt. For eksempel kan du ha:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ikke glem å lagre .env-filen når du er ferdig**. Du kan nå lukke filen og gå tilbake til instruksjonene for å kjøre notebooken.

## Konfigurer OpenAI: Fra profil

Din OpenAI API-nøkkel finner du i din [OpenAI-konto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Hvis du ikke har en, kan du registrere deg for konto og opprette en API-nøkkel. Når du har nøkkelen, kan du bruke den til å fylle ut `OPENAI_API_KEY` variabelen i `.env`-filen.

## Konfigurer Hugging Face: Fra profil

Din Hugging Face-token finner du i profilen din under [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Del eller publiser ikke disse offentlig. Lag i stedet en ny token for dette prosjektet og kopier den inn i `.env`-filen under `HUGGING_FACE_API_KEY` variabelen. _Merk:_ Dette er teknisk sett ikke en API-nøkkel, men brukes for autentisering, så vi beholder navnekonvensjonen for konsistens.

## Konfigurer Microsoft Foundry Models: Fra portalen

> **Merk:** Microsoft Foundry Models tilbyr en modellkatalog med flere leverandører. Bruk er ikke nødvendigvis gratis: Sjekk abonnementsfakturering, modellpriser og kvoter. Eksisterende kurseksempler bruker standard OpenAI SDK via `/openai/v1/`-endepunktet til en ressurs.

1. Gå til [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) og opprett (eller åpne) et Foundry-prosjekt.
1. Bla gjennom [modellkatalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) og distribuer en modell, for eksempel `gpt-5-mini`.
1. Kopier **endepunktet** og **API-nøkkelen** på prosjektets **Overview**-side.
1. Bruk nøkkelverdien for `AZURE_INFERENCE_CREDENTIAL` og ressursens basis-URL for `AZURE_INFERENCE_ENDPOINT` i `.env`-filen din – bare `https://<resource-name>.services.ai.azure.com`, uten noe `/models`- eller `/api/projects/...`-suffiks. Eksemplene legger til `/openai/v1/` på slutten og bruker `openai` SDK, så det samme endepunktet fungerer for OpenAI-modeller (f.eks. `gpt-5-mini`) og andre modeller i katalogen (f.eks. `Llama-3.3-70B-Instruct`).

### Leksjon 17: oppsett av nøkkelløs agent

[Leksjon 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) bruker **prosjekt
endepunktet**, ikke ressursens grunn-URL ovenfor. Det krever Python 3.11+ (eller .NET 8
SDK), en modelldistribusjon og en Entra-identitet med rollen **Foundry User**
(tidligere **Azure AI User**) på riktig
omfang. Oppretting av ressurser og distribusjoner krever ytterligere tillatelser.
Følg [hurtigstarten for Foundry-ressurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Kjør `az login`, velg abonnementet ditt, og kopier Leksjon 17s
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) til `.env` i katalogen for den leksjonen:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Installer leksjonens fastlåste krav i stedet for å legge til Agent Framework i det
miljøet for hele kurset. Eksemplene bruker `AzureCliCredential` i Python og
`DefaultAzureCredential` i .NET. For distribuerte applikasjoner konfigurerer du en administrert
identitet eksplisitt. Ingen modell-API-nøkkel eller GitHub-legitimasjon er nødvendig.

## Offline / Lokale leverandører

Hvis du heller ikke vil bruke en skytjeneste i det hele tatt, kan du kjøre kompatible åpne modeller direkte på din egen enhet:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsofts lokale kjøretidsmiljø. Den velger automatisk den beste kjørings-tilbyderen (NPU, GPU, eller CPU) og eksponerer et OpenAI-kompatibelt endepunkt, slik at du kan gjenbruke mesteparten av eksempelkoden i dette kurset med minimale endringer. Se [Foundry Local-dokumentasjonen](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) for å komme i gang, eller installer med `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - et populært alternativ for å kjøre åpne modeller som Llama, Phi, Mistral og Gemma lokalt.


Se [Leksjon 19: Bygge med SLM-er](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) for praktiske eksempler som bruker begge alternativer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->