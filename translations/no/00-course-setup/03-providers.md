# Velge og konfigurere en LLM-leverandør 🔑

Oppgaver **kan** også settes opp for å fungere med én eller flere store språkmodell- (LLM) distribusjoner via en støttet tjenesteleverandør som OpenAI, Azure eller Hugging Face. Disse tilbyr et _vertsbasert endepunkt_ (API) som vi kan få programmatisk tilgang til med riktige påloggingsopplysninger (API-nøkkel eller token). I dette kurset omtaler vi følgende leverandører:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) med ulike modeller, inkludert den sentrale GPT-serien.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) for OpenAI-modeller med fokus på virksomhetsbruk
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for modeller fra OpenAI, Meta, Mistral, Cohere, Microsoft med flere, med Microsoft Entra ID- eller ressursbasert API-nøkkelautentisering der endepunktet støtter det
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) for modeller med åpen kildekode og inferensservere
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) eller [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) hvis du heller vil kjøre modeller helt frakoblet på din egen enhet, uten behov for et skyabonnement

**Du må bruke dine egne kontoer for disse øvelsene**. Oppgavene er valgfrie, så du kan velge å sette opp én, alle eller ingen av leverandørene, ut fra hva du er interessert i. Her er noen råd om registrering:

| Registrering | Kostnad | API-nøkkel | Lekeplass | Kommentarer |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Priser](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Prosjektbasert](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Ingen kode, nett](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Flere modeller tilgjengelig |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Priser](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Hurtigstart for SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Hurtigstart for Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Må søke om tilgang på forhånd](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Priser](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Prosjektoppsett](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry-lekeplass](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-abonnement kreves; sjekk modellens/verktøykostnader, kvalifisering for prøveversjon og kvoter |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Priser](https://huggingface.co/pricing) | [Tilgangstokener](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat har et begrenset utvalg modeller](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Gratis (kjører på enheten din) | Ikke nødvendig | [Lokal CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Helt frakoblet, OpenAI-kompatibelt endepunkt |
| | | | | |

Følg instruksjonene nedenfor for å _konfigurere_ dette repositoriet for bruk med ulike leverandører. Oppgaver som krever en bestemt leverandør, har ett av disse merkene i filnavnet:

- `aoai` - krever Azure OpenAI-endepunkt og -nøkkel
- `oai` - krever OpenAI-endepunkt og -nøkkel
- `hf` - krever Hugging Face-token
- `githubmodels` - eldre filnavnprefiks; disse overførte eksemplene krever et Microsoft Foundry Models-endepunkt og -nøkkel

Du kan konfigurere én, ingen eller alle leverandørene. Tilhørende oppgaver vil ganske enkelt gi en feil hvis legitimasjonsopplysninger mangler.

## Opprett `.env` fil

Vi antar at du allerede har lest veiledningen ovenfor, registrert deg hos den aktuelle leverandøren og skaffet de nødvendige autentiseringsopplysningene (API_KEY eller token). For Azure OpenAI antar vi også at du har en gyldig distribusjon av en Azure OpenAI-tjeneste (endepunkt) med minst én GPT-modell distribuert for fullføring av chat.

Neste trinn er å konfigurere de **lokale miljøvariablene** slik:

1. Se etter en `.env.copy` fil i rotmappen. Den skal inneholde noe slikt:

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

2. Kopier denne filen til `.env` ved hjelp av kommandoen nedenfor. Denne filen er _lagt til i gitignore_, for å beskytte hemmeligheter.

   ```bash
   cp .env.copy .env
   ```

3. Fyll inn verdiene (og erstatt plassholderne på høyre side av `=`) som beskrevet i neste avsnitt.

4. (Alternativ) Hvis du bruker GitHub Codespaces, kan du lagre miljøvariabler som _Codespaces-hemmeligheter_ knyttet til dette repositoriet. Da trenger du ikke å sette opp en lokal .env-fil. **Vær imidlertid oppmerksom på at dette alternativet bare fungerer hvis du bruker GitHub Codespaces.** Du må fortsatt sette opp .env-filen hvis du bruker Docker Desktop i stedet.

## Fyll ut `.env` fil

La oss ta en rask titt på variabelnavnene for å forstå hva de står for:

| Variabel  | Beskrivelse  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Dette er brukerens tilgangstoken, som du konfigurerte i profilen din |
| OPENAI_API_KEY | Dette er autorisasjonsnøkkelen for bruk av tjenesten for OpenAI-endepunkter som ikke er Azure |
| AZURE_OPENAI_API_KEY | Dette er autorisasjonsnøkkelen for bruk av tjenesten |
| AZURE_OPENAI_ENDPOINT | Dette er det distribuerte endepunktet for en Azure OpenAI-ressurs |
| AZURE_OPENAI_DEPLOYMENT | Dette er _tekstgenererings-_ endepunktet for modelldistribusjonen |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Dette er _tekstinnbyggings-_ endepunktet for modelldistribusjonen |
| AZURE_INFERENCE_ENDPOINT | Dette er basisendepunktet for Microsoft Foundry-ressursen din (f.eks. `https://<resource-name>.services.ai.azure.com`), som brukes for Microsoft Foundry Models. Eksemplene legger til `/openai/v1/` i enden av det |
| AZURE_INFERENCE_CREDENTIAL | Dette er API-nøkkelen for Microsoft Foundry-prosjektet ditt |
| | |

Merk: De to siste Azure OpenAI-variablene angir standardmodellen for henholdsvis (tekstgenerering) og vektorsøk (innbygginger) . Instruksjoner for hvordan du angir dem, finnes i de relevante oppgavene.

## Konfigurer Azure OpenAI: Fra portalen

> **Merk:** Azure OpenAI Service er nå en del av [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ressurser og distribusjoner vises fortsatt i Azure-portalen, men den daglige modelladministrasjonen (distribusjoner, lekeplass og overvåking) foregår nå i Foundry-portalen i stedet for det gamle, frittstående «Azure OpenAI Studio».

Verdiene for Azure OpenAI-endepunktet og -nøkkelen finner du i [Azure-portalen](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) så la oss begynne der.

1. Gå til [Azure-portalen](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klikk på **Keys and Endpoint** -alternativet i sidestolpen (menyen til venstre).
1. Klikk på **Show Keys** – du skal se følgende: KEY 1, KEY 2 og Endpoint.
1. Bruk verdien for KEY 1 til AZURE_OPENAI_API_KEY
1. Bruk verdien for Endpoint til AZURE_OPENAI_ENDPOINT

Deretter trenger vi endepunktene for de bestemte modellene vi har distribuert.

1. Klikk på **Model deployments** -alternativet i sidestolpen (menyen til venstre) for Azure OpenAI-ressursen.
1. Klikk på **Go to Microsoft Foundry portal** (eller **Manage Deployments**, på målsiden, avhengig av ressurstypen din)

Dette tar deg til Microsoft Foundry-portalen, der vi finner de andre verdiene som beskrevet nedenfor.

## Konfigurer Azure OpenAI: Fra Microsoft Foundry-portalen

1. Gå til [Microsoft Foundry-portalen](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **fra ressursen din** som beskrevet ovenfor.
1. Klikk på **Deployments** -fanen (i sidestolpen til venstre) for å se modellene som for øyeblikket er distribuert.
1. Hvis ønsket modell ikke er distribuert, bruker du **Deploy model** for å distribuere den fra [modellkatalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Du trenger en modell for _tekstgenerering_ – vi anbefaler: **gpt-5-mini**
1. Du trenger en modell for _tekstinnbygging_ – vi anbefaler **text-embedding-3-small**

Oppdater nå miljøvariablene slik at de gjenspeiler _distribusjonsnavnet_ som er brukt. Dette er vanligvis det samme som modellnavnet, med mindre du har endret det uttrykkelig. For eksempel kan det se slik ut:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Husk å lagre .env-filen når du er ferdig**. Du kan nå lukke filen og gå tilbake til instruksjonene for å kjøre notatboken.

## Konfigurer OpenAI: Fra profilen

Du finner OpenAI-API-nøkkelen i [OpenAI-kontoen din](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Hvis du ikke har en konto, kan du registrere deg og opprette en API-nøkkel. Når du har nøkkelen, kan du bruke den til å fylle ut `OPENAI_API_KEY` variabelen i `.env` filen.

## Konfigurer Hugging Face: Fra profilen

Du finner Hugging Face-tokenet i profilen din under [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Ikke publiser eller del disse offentlig. Opprett i stedet et nytt token for dette prosjektet, og kopier det inn i `.env` filen under `HUGGING_FACE_API_KEY` variabelen. _Merk:_ Teknisk sett er dette ikke en API-nøkkel, men den brukes til autentisering, så vi beholder denne navnekonvensjonen for å være konsekvente.

## Konfigurer Microsoft Foundry Models: Fra portalen

> **Merk:** Microsoft Foundry Models tilbyr en modellkatalog med flere leverandører. Bruken er ikke nødvendigvis gratis: Sjekk abonnementsfakturering, modellpriser og kvoter. De eksisterende kurseksemplene bruker standard OpenAI SDK via en ressurs' `/openai/v1/` endepunkt.

1. Gå til [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) og opprett (eller åpne) et Foundry-prosjekt.
1. Bla gjennom [modellkatalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) og distribuer en modell, for eksempel `gpt-5-mini`.
1. På prosjektets **Overview** side kopierer du **endepunktet** og **API-nøkkelen**.
1. Bruk nøkkelverdien til `AZURE_INFERENCE_CREDENTIAL` og ressursens basis-URL til `AZURE_INFERENCE_ENDPOINT` i `.env` filen – bare `https://<resource-name>.services.ai.azure.com`, uten noe `/models` eller `/api/projects/...` suffiks. Eksemplene legger til `/openai/v1/` i enden av den og bruker `openai` SDK-et, så det samme endepunktet fungerer for OpenAI-modeller (f.eks. `gpt-5-mini`) og andre modeller fra katalogen (f.eks. `Llama-3.3-70B-Instruct`).

### Leksjon 17: Oppsett av agent uten nøkkel

[Leksjon 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) bruker prosjektets **prosjekt-
endepunkt**, i stedet for ressursens basis-URL ovenfor. Den krever Python 3.12+ (eller .NET 8
SDK-et), en modelldistribusjon og en Entra-identitet med rollen **Foundry User** rolle
(tidligere **Azure AI User**) med
riktig omfang. Opprettelse av ressurs/og distribusjon krever ytterligere tillatelser.
Følg [hurtigstartveiledningen for Foundry-ressurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Kjør `az login`, velg abonnementet ditt, og kopier deretter Lesson 17s
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) til `.env` i katalogen for den leksjonen:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Installer leksjonens fastlåste avhengigheter i stedet for å legge Agent Framework til
det felles kursmiljøet. Eksemplene bruker `AzureCliCredential` i Python og
`DefaultAzureCredential` i .NET. For distribuerte applikasjoner konfigurerer du en administrert
identitet uttrykkelig. Du trenger ikke noen modell-API-nøkkel eller GitHub-legitimasjon.

## Frakoblede / lokale leverandører

Hvis du helst vil unngå et skyabonnement helt, kan du kjøre kompatible åpne modeller direkte på din egen enhet:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** – Microsofts kjøremiljø på enheten. Det velger automatisk den beste kjøretidsleverandøren (NPU, GPU eller CPU) og tilbyr et OpenAI-kompatibelt endepunkt, slik at du kan bruke det meste av eksempelkoden i dette kurset på nytt med minimale endringer. Se [dokumentasjonen for Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) for å komme i gang, eller installer med `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** – et populært alternativ for å kjøre åpne modeller som Llama, Phi, Mistral og Gemma lokalt.

Se [Leksjon 19: Bygging med SLM-er](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) for praktiske eksempler med begge alternativene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->