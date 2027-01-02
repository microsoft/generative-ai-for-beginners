# Velge og konfigurere en LLM-leverandør 🔑

Oppgaver **kan** også konfigureres slik at de fungerer med én eller flere distribusjoner av store språkmodeller (LLM) via en støttet tjenesteleverandør som OpenAI, Azure eller Hugging Face. Disse tilbyr et _vertsbasert endepunkt_ (API) som vi kan få programmatisk tilgang til med riktig legitimasjon (API-nøkkel eller token). I dette kurset diskuterer vi disse leverandørene:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) med forskjellige modeller, inkludert den grunnleggende GPT-serien.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) for OpenAI-modeller med vekt på bedriftsbruk
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for modeller fra OpenAI, Meta, Mistral, Cohere, Microsoft og flere, med Microsoft Entra ID- eller ressurs-API-nøkkelautentisering, avhengig av hva endepunktet støtter
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) for åpen kildekode-modeller og inferensservere
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) eller [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) for inferens på enheten etter innledende nedlasting, med separate kontroller av modell-/og kjøretidsstøtte

**Du må bruke dine egne kontoer for disse øvelsene**. Oppgavene er valgfrie, så du kan velge å konfigurere én, alle eller ingen av leverandørene, basert på interessene dine. Her er litt veiledning om registrering:

| Registrering | Kostnad | API-nøkkel | Lekeplass | Kommentarer |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Priser](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Prosjektbasert](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Kodefri, nett](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Flere modeller tilgjengelig |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Priser](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Hurtigstart for SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Hurtigstart for Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Må søke om tilgang på forhånd](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Priser](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Prosjektoppsett](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry-lekeplass](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-abonnement kreves; sjekk modellens/verktøykostnader, prøveversjonsvilkår og kvoter |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Priser](https://huggingface.co/pricing) | [Tilgangstokener](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat har et begrenset antall modeller](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Kjøres på enheten din; maskinvare og/lagringsplass kreves | Ikke nødvendig | [Lokal CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Forhåndsversjon; inferens uten nett etter nedlasting, ikke samme API-funksjonalitet som i skyen |
| | | | | |

Følg instruksjonene nedenfor for å _konfigurere_ dette repositoriet for bruk med ulike leverandører. Oppgaver som krever en bestemt leverandør, har en av disse etikettene i filnavnet:

- `aoai` - krever Azure OpenAI-endepunkt og -nøkkel
- `oai` - krever OpenAI-endepunkt og -nøkkel
- `hf` - krever Hugging Face-token
- `githubmodels` - eldre filnavnprefiks; disse eksemplene bruker Microsoft Foundry Models. De fleste krever en nøkkel; det frittstående Python-oppskriftsskriptet i Lesson 06 støtter også Entra ID.

Du kan konfigurere én, ingen eller alle leverandørene. Tilknyttede oppgaver vil ganske enkelt gi en feil hvis legitimasjon mangler.

## Gjennomgang av modellens livssyklus

Før du distribuerer modellen, må du kontrollere at den valgte modellen forblir tilgjengelig så lenge du trenger den. **Avvikling** kan hindre nye kursdeltakere i å distribuere en modell, selv om eksisterende distribusjoner fortsatt fungerer; **utfasing** stanser inferens. Denne gjennomgangen ble kontrollert **11. desember 2026** for en læringsperiode som slutter **11. juni 2027**.

Valgene nedenfor bygger på informasjon som er publisert nå, og er ingen garanti for at leverandørene ikke kommer med nye kunngjøringer. Azure og OpenAI direkte har ulike tidsplaner. Sjekk den nøyaktige modell- **versjonen**, vertsplattformen, regionen og distribusjonstypen (måten Azure leverer og fakturerer modellen på), i stedet for å basere deg utelukkende på modellnavnet.

| Eksempelfil | Valg eller eksisterende begrensning | Resultat av gjennomgang |
| --- | --- | --- |
| Azure/Foundry-tekst, Responses API | `gpt-6-luna`, versjon `2026-09-22` | **Livssyklusvinduet i den ordinære policyen støttes; avgrensede direktekontroller av tekst bestod.** Den bekreftede GA-lanseringen den **22. september 2026** pluss Azures tolv måneders policy gir en **policybasert avviklingsgrense 22. september 2027**. Separat fra dette er planlagt utfasing **11. mars 2028**, som bekreftes av tidsplanen og Models API. Begge datoene er etter skjæringsdatoen for gjennomgangen; livssyklusdatoer bekrefter ikke at et helt laboratorieopplegg fungerer. Se omfanget av røyketestene nedenfor. |
| Temperaturøvelser, Lesson 04/06 | `gpt-6-luna` via Chat Completions | Angi `reasoning_effort="none"` og bruk `max_completion_tokens`. Samplingskontroller er fortsatt en del av øvelsen; dette er ingen generell regel for alle resonneringsmodeller. |
| OpenAI-tekst direkte, Responses API | `gpt-6-luna` | Aktiv uten varslet nedstenging i den kontrollerte tidsplanen; dette alene **bekrefter ikke at modellen vil være uten avvikling i seks måneder**. OpenAI direkte `gpt-5-mini` stenges ned **11. desember 2026**, i motsetning til Azures tidsplan. |
| Azure-embeddinger, inkludert Lesson 20 | `text-embedding-3-small`, versjon `1` | For øyeblikket GA; planlagt utfasing **9. februar 2028** støtter inferensperioden for abonnementer som distribuerer mens de er kvalifisert. **Tilgjengelighet for nye abonnementer gjennom hele læringsperioden er ikke bekreftet.** En utsatt utfasing forlenger ikke tilgangen for nye kunder. Bruk én distribusjon og samsvarende dimensjoner for dokumenter og spørringer; bygg opp alle lagrede vektorer og indekser på nytt når du bytter modell. |
| Bildegenerering, Lesson 09 | Python/TypeScript: `gpt-image-2.5-flare` via v1 Images API | **Blokkert for det strenge livssyklusvinduet; bare frakoblet migrering.** Azures tidsplan oppgir versjon `2026-09-09` og utfasing **9. september 2027**, mens API-referansen oppgir øyeblikksbildet `2026-09-08`; disse kan ikke brukes om hverandre. Ingen Flare-oppføring ble funnet i den kontrollerte regionale katalogen for ressursen. OpenAI direkte oppgir øyeblikksbildet `gpt-image-2.5-flare-2026-09-08` uten varslet nedstenging, men for bildemodeller gjelder bare et minstekrav om tre måneders varsel om utfasing. Banen for .NET SDK er fortsatt ikke validert. |
| SFT-trening, Lesson 18 | Eksisterende `gpt-4.1-mini` øvelse | **Blokkert.** Selvbetjent finjustering hos OpenAI direkte stenges **15. desember 2026**. Azure oppgir at trening tidligst fases ut **14. april 2027** (for eksisterende kunder) og at finjusterte distribusjoner fases ut **14. oktober 2027**; dette er ulike garantier. En modell som bare brukes til inferens, erstatter ikke SFT. |
| Mistral-generering, Lesson 20 | Eksisterende Mistral Small/Large-øvelser | **Blokkert.** `mistral-small-2503` er avskrevet og fases ut **15. februar 2027**. `Mistral-Large-3` er en forhåndsversjon uten publisert utfasingdato. Den foreslåtte Small-erstatningen bruker administrert databehandling og er ikke en bekreftet direkte erstatning. |
| Vertsbasert inferens fra Meta, Lesson 21 | Eksisterende Llama 3.3/4-tilbud | **Blokkert.** Disse vertsbaserte tilbudene fases ut **3. februar 2027**. Å erstatte Meta med en annen utgiver ville endre målet med leksjonen. |
| Andre eksempler fra vertsbaserte kataloger | Phi-4-familien; Cohere v3-embeddinger | **Ikke alternativer i denne perioden.** Vertsbaserte Phi-4-tilbud fases ut **17. januar 2027**; Cohere v3-embeddingtilbud fases ut **15. februar 2027**. Disse datoene gjelder ikke lokalt nedlastede vekter. |
| Nedlastede modeller/tokenizere, Lesson 19 og lokale deler av 20/21 | Lokale vekter og tokenizerfiler | Utfasing av et vertsbasert tilbud **faser ikke ut** disse nedlastingene. Kontroller lisensen, maskinvaren og den lokale kjøretidsplattformen separat; fortsatt tilgjengelighet for nedlasting er ikke bekreftet her. |
| Foundry Local, diagnostikk i Lesson 19 | CLI `0.14.0`, bufret `Phi-4-mini-instruct-generic-cpu:5` | CLI- og OpenAI SDK-tekstforespørsler ga ikke-tomme svar. **Godkjenning av seks måneders støtte er fortsatt blokkert:** CLI-en/REST API er en forhåndsversjon, og dokumentasjonen tillater endringer som bryter kompatibiliteten uten varsel. Dette viser at tekstbanen fungerer i dag, men er ingen livssyklusgaranti eller validering av hele leksjonen. |

Til sammenligning er Azure `gpt-5-mini` versjon `2025-08-07` for øyeblikket GA, med
planlagt utfasing av inferens **13. juli 2027**. Denne datoen er etter skjæringsdatoen,
men fastslår ikke når avvikling for nye kunder begynner. OpenAI direkte
kunngjorde avvikling av `gpt-5-mini` / `gpt-5-mini-2025-08-07` den **11. juni 2026**
og oppgir nedstenging den **11. desember 2026**. De to tidsplanene kan ikke brukes om hverandre
. Aktive modeller for generell bruk fra OpenAI har et minimumsvarsel på seks måneder om
utfasing, med unntak for sikkerhet og/samsvar; dette er ingen garanti
for at avvikling ikke vil bli kunngjort.

Den innledende skrivebeskyttede kontrollen fant ingen modelldistribusjoner. Etter separat godkjenning
**bestod 7 tekstforespørsler og 4 embeddingforespørsler** i avgrensede direktekontroller med midlertidige
Azure- `gpt-6-luna` og `text-embedding-3-small` distribusjoner. En **røyketest** er en
liten, tidsbegrenset test av utvalgt atferd, ikke en fullstendig gjennomføring av leksjonen. Begge
midlertidige distribusjonene ble slettet etter testingen.

Disse kontrollene testet den nøkkelfrie oppskriften i Lesson 06, utvalgte hjelpere i Lesson 04
embedding-sammenligningen i Lesson 08 og små chat-/API-tester av funksjoner.
De **validerer ikke** alle baner gjennom et eksempel, hele notatbøker, TypeScript-
eksempler eller hele kurset. Kontrollene av notatbokhjelperne brukte en Entra ID-klient
levert av testkjøreren, ikke oppsettscellene deres som bruker nøkler. Nøkkelbaserte oppsett
er fortsatt inkompatible med ressurser der API-nøkler er deaktivert, med mindre de tilpasses separat.
Hold opplysninger om ekte kontoer, ressurser og endepunkter private når du deler
resultater.

Bruk [Foundrys tidsplan for utfasing](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [livssykluspolicyen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), og [avviklingene hos OpenAI direkte](https://developers.openai.com/api/docs/deprecations) sammen. Azures standardpolicy starter avvikling etter 12 måneder og utfasing etter 18 måneder, med unntak for enkelte utgivere. Ikke beregn en nøyaktig avviklingsdato ut fra en modellversjonsstreng, og ikke anta at en utsatt utfasing forlenger tilgangen for nye kunder.

For Azure Luna fastslår [den offisielle kunngjøringen av GA-lanseringen](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) at datoen er **22. september 2026** uavhengig av versjonsstrengen. Når vi legger til policyens tolv måneder, får vi **22. september 2027**. Dette er en policybasert grense, ikke en separat publisert avviklingsdato for den bestemte modellen. Hold den planlagte utfasingdatoen **11. mars 2028** atskilt, i stedet for å beregne den på nytt. Forpliktelsene i den ordinære policyen gir tilstrekkelig planleggingsgrunnlag for denne gjennomgangen; de fjerner ikke regionale kapasitetsbegrensninger eller ekstraordinær utfasing av sikkerhetshensyn.

Azure definerer en eksisterende kunde på nivået for **abonnement og nøyaktig modellversjon** : abonnementet må ha distribuert versjonen tidligere. Et nytt abonnement i samme leietaker arver ikke tilgangen. Dette er viktig for embeddinger: Distribusjon av den nå kvalifiserte versjonen støtter fortsatt bruk frem til planlagt utfasing, men fastslår ikke når en ny abonnent i fremtiden først kan distribuere den.

• **Kontroller distribusjonen din**: Undersøk `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` og hver SKU i `deprecationDate` i [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). Den [fullstendige API-tilordningen i livssykluspolicyen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) definerer uttrykkelig `GenerallyAvailable` som GA, `Deprecating` som avskrevet, men fortsatt tilgjengelig for eksisterende kunder, og `Deprecated` som faset ut. Les status og datoer samlet: `deprecation.inference` er grensen for når inferens fases ut, ikke starten på avvikling for nye kunder. Sammenlign med den gjeldende tidsplanen, og skill mellom publiserte datoer, policybaserte grenser og datoer som ikke er avklart.
• **Kontroller forespørselen**: Bekreft støtte for [Responses](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [for resonnering og samplingsparametere](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)samt [GPT-6-veiledningen for migrering](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). I de korte eksemplene våre med begrenset antall tokener deaktiveres resonnering, slik at det lille budsjettet kan produsere synlig tekst. Ikke erstatt `max_tokens` med `max_output_tokens`.
• **Prøv et lite eksempel**: Test representative ledetekster, funksjonskall, embeddinger og bildeutdata i din egen distribusjon før du kjører en hel leksjon. Lokale syntakstester eller tester med simulerte forespørsler kan ikke bevise tjenestetilgjengelighet, svarkvalitet eller kostnad. Den [GPT-6 Luna-modellbeskrivelsen](https://developers.openai.com/api/docs/models/gpt-6-luna) beskriver den som et kostnadseffektivt alternativ; sjekk de faktiske prisene og kvotene hos leverandøren din.
• **Hold konfigurasjonen privat**: Legg ekte nøkler og endepunkter bare i den ignorerte `.env`. Bruk plassholdere i kildekode, skjermbilder og utdata fra notatbøker. Kontroller livssyklusdatoer på nytt før hver kursgjennomføring, og følg med på kunngjøringer fra leverandøren.

## Opprett `.env` fil

Vi antar at du allerede har lest veiledningen ovenfor, registrert deg hos den aktuelle leverandøren og skaffet de nødvendige autentiseringsopplysningene (API_KEY eller tokenet). For Azure OpenAI antar vi at du også har en gyldig distribusjon av en Azure OpenAI-tjeneste (endepunkt) med minst én GPT-modell distribuert for chatfullføring.

Neste trinn er å konfigurere **de lokale miljøvariablene** slik:

1. Se etter en `.env.copy` fil i rotmappen. Den skal ha et innhold som ligner på dette:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Kopier filen til `.env` med kommandoen nedenfor. Denne filen er _lagt til i .gitignore, slik at_, hemmeligheter holdes trygge.

   ```bash
   cp .env.copy .env
   ```

3. Fyll inn verdiene (ved å erstatte plassholderne på høyre side av `=`) som beskrevet i neste avsnitt.

4. (Alternativ) Hvis du bruker GitHub Codespaces, kan du lagre miljøvariablene som _Codespaces-hemmeligheter_ knyttet til dette repositoriet. Da trenger du ikke å konfigurere en lokal .env-fil. **Vær imidlertid oppmerksom på at dette alternativet bare fungerer hvis du bruker GitHub Codespaces.** Du må fortsatt konfigurere .env-filen hvis du bruker Docker Desktop i stedet.

## Fyll ut `.env` filen

La oss ta en rask titt på variabelnavnene for å forstå hva de betyr:

| Variabel  | Beskrivelse  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Dette er brukerens tilgangstoken som du konfigurerte i profilen din |
| OPENAI_API_KEY | Dette er autorisasjonsnøkkelen for bruk av tjenesten for andre endepunkter enn Azure OpenAI |
| OPENAI_IMAGE_MODEL | Valgfri overstyring av øyeblikksbildemodell for det direkte OpenAI-skriptet; vurder livssyklusen separat fra Azure |
| AZURE_OPENAI_API_KEY | Dette er autorisasjonsnøkkelen for bruk av denne tjenesten |
| AZURE_OPENAI_ENDPOINT | Dette er det distribuerte endepunktet for en Azure OpenAI-ressurs |
| AZURE_OPENAI_DEPLOYMENT | Dette er _tekstgenererings-_ modellens distribusjonsendepunkt |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Dette er _tekstinnbyggings-_ modellens distribusjonsendepunkt |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Dette er det separate _bildgenererings-_ distribusjonsnavnet som brukes av leksjon 09 |
| AZURE_INFERENCE_ENDPOINT | Dette er basisendepunktet for Microsoft Foundry-ressursen din (f.eks. `https://<resource-name>.services.ai.azure.com`), brukt for Microsoft Foundry Models. Eksemplene legger til `/openai/v1/` på slutten |
| AZURE_INFERENCE_CREDENTIAL | Ressursens API-nøkkel for Microsoft Foundry-eksempler med nøkkelbasert autentisering, bare der det er tillatt |
| AZURE_INFERENCE_AUTH | Bare det frittstående Python-eksemplet i leksjon 06 leser denne valgfrie bryteren: `key` (standard) eller `entra`. Dette endrer ikke andre notatbøker eller apper. |
| AZURE_INFERENCE_CHAT_MODEL | Distribusjonsnavn for temperaturøvelser og det frittstående oppskriftsskriptet i leksjon 06, som bruker `gpt-6-luna` med resonnering deaktivert |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Distribusjonsnavn for innbygginger i leksjon 20; bruk samme modell for dokumenter og spørringer |
| | |

Merk: Azure OpenAI-distribusjonsvariablene holder tekst-, innbyggings- og bildemodeller atskilt. Følg modell- og livssyklusveiledningen for hver oppgave når du konfigurerer dem; en tekstdistibusjon kan ikke generere bilder.

## Konfigurer Azure OpenAI: Fra portalen

> **Merk:** Azure OpenAI Service er nå en del av [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ressurser og distribusjoner vises fortsatt i Azure Portal, men den daglige modelladministrasjonen (av distribusjoner, lekeplassen og overvåkingen) foregår nå i Foundry-portalen i stedet for det gamle, frittstående «Azure OpenAI Studio».

Du finner Azure OpenAI-endepunktet og nøkkelverdiene i [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) så la oss begynne der.

1. Gå til [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klikk på **Keys and Endpoint** i sidepanelet (til venstre).
1. Klikk på **Show Keys** – du skal se følgende: KEY 1, KEY 2 og Endpoint.
1. Bruk verdien for KEY 1 til AZURE_OPENAI_API_KEY
1. Bruk verdien for Endpoint til AZURE_OPENAI_ENDPOINT

Deretter trenger vi endepunktene for de spesifikke modellene vi har distribuert.

1. Klikk på **Model deployments** i sidepanelet (til venstre) for Azure OpenAI-ressursen.
1. Klikk på **Go to Microsoft Foundry portal** (eller **Manage Deployments**, på målsiden, avhengig av ressurstypen)

Da kommer du til Microsoft Foundry-portalen, der vi finner de øvrige verdiene som beskrevet nedenfor.

## Konfigurer Azure OpenAI: Fra Microsoft Foundry-portalen

1. Gå til [Microsoft Foundry-portalen](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **fra ressursen din** som beskrevet ovenfor.
1. Klikk på fanen **Deployments** i (sidepanelet til venstre) for å vise modellene som for øyeblikket er distribuert.
1. Hvis ønsket modell ikke er distribuert, bruker du **Deploy model** for å distribuere den fra [modellkatalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Du trenger en _tekstgenererings-_ modell – bruk **gpt-6-luna**, versjon **2026-09-22**, etter at du har fullført livssykluskontrollene ovenfor.
1. Du trenger en _tekstinnbyggings-_ modell – vi anbefaler **text-embedding-3-small**

Oppdater nå miljøvariablene slik at de gjenspeiler _distribusjonsnavnet_ som brukes. Dette er vanligvis det samme som modellnavnet, med mindre du har endret det uttrykkelig. Du kan for eksempel ha:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ikke glem å lagre .env-filen når du er ferdig**. Du kan nå lukke filen og gå tilbake til instruksjonene for å kjøre notatboken.

## Konfigurer OpenAI: Fra profilen

Du finner OpenAI API-nøkkelen i [OpenAI-kontoen din](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Hvis du ikke har en konto, kan du registrere deg og opprette en API-nøkkel. Når du har nøkkelen, kan du bruke den til å fylle ut `OPENAI_API_KEY` variabelen i `.env` filen.

## Konfigurer Hugging Face: Fra profilen

Du finner Hugging Face-tokenet i profilen din under [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Ikke publiser eller del disse offentlig. Opprett i stedet et nytt token for dette prosjektet, og kopier det til `.env` filen under `HUGGING_FACE_API_KEY` variabelen. _Merk:_ Teknisk sett er dette ikke en API-nøkkel, men den brukes til autentisering, så vi beholder denne navnekonvensjonen for konsekvensens skyld.

## Konfigurer Microsoft Foundry Models: Fra portalen

> **Merk:** Microsoft Foundry Models tilbyr en modellkatalog med flere leverandører. Bruk er ikke nødvendigvis gratis: Sjekk abonnementsfakturering, modellpriser og kvoter. Eksisterende kurseksempler bruker standard OpenAI SDK via ressursens `/openai/v1/` endepunkt.

1. Gå til [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) og opprett (eller åpne) et Foundry-prosjekt.
1. Bla gjennom [modellkatalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) og distribuer `gpt-6-luna` versjonen `2026-09-22` i en støttet region og distribusjonstype.
1. Kopier **ressursens basis-URL** for `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, uten `/models` eller `/api/projects/...`.
1. For et nøkkelbasert eksempel må du hente ressursnøkkelen bare hvis organisasjonen tillater lokal/nøkkelautentisering, og angi `AZURE_INFERENCE_CREDENTIAL`. Hvis nøkler er deaktivert, bruker du det nøkkelløse eksemplet nedenfor i stedet for å endre ressursens sikkerhetsinnstillinger. Eksemplene legger til `/openai/v1/`; hver modell trenger fortsatt sin egen distribusjon og kompatibilitetskontroll.

### Leksjon 06: nøkkelløs tekstgenerering

Det [frittstående oppskriftseksemplet](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
støtter **Microsoft Entra ID**, som bruker den påloggede identiteten din i stedet for en
lagret modellnøkkel. Dermed kan oppskriftsøvelsen fortsatt brukes på en ressurs der nøkler
er deaktivert. Andre `githubmodels-*` eksempler krever fortsatt de dokumenterte nøklene sine;
denne bryteren overfører dem ikke automatisk.

Bruk en identitet med tillatelse til å kalle modellen, for eksempel **Cognitive Services
OpenAI User** på riktig ressursomfang, og følg
[eksemplet på nøkkelløs forespørsel](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Logg på med `az login` om nødvendig, og velg abonnementet ditt. En administrator
må håndtere eventuell manglende tilgang; dette eksemplet oppretter ikke roller, ressurser eller
distribusjoner.

I repositoriets ignorerte `.env`fil angir du:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Den første verdien velger autentisering. Den andre er ressursadressen, ikke
prosjektadressen. Den tredje er et **eksisterende distribusjonsnavn**, som kan være forskjellig
fra modellnavnet i katalogen. `AZURE_INFERENCE_CREDENTIAL` ignoreres i Entra-modus.

Opprett det separate Python-miljøet for leksjon 06 som er beskrevet i den lokale oppsettsveiledningen
og kjør deretter disse kommandoene fra repositoriets rotmappe:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Eksemplet bruker `AzureCliCredential` og en tokenleverandør som kan oppdatere tokenet for
`https://cognitiveservices.azure.com/.default` omfanget. Det sender én fakturerbar
Responses-forespørsel med et begrenset utdataomfang. Behold det nøkkelbaserte standardvalget hvis du
bruker et eksisterende, tillatt nøkkeloppsett. Ugyldige autentiseringsvalg gir
en uttrykkelig feil i stedet for å falle tilbake på en annen identitet.

### Leksjon 17: nøkkelløst agentoppsett

[Leksjon 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) bruker **prosjektets
endepunkt**, ikke ressursens basis-URL ovenfor. Det krever Python 3.12+ (eller .NET 8
SDK-en), en modelldistribusjon og en Entra-identitet med rollen **Foundry User** også
(Azure AI User **på**) riktig omfang. Opprettelse av ressurs
og distribusjon/krever flere tillatelser.
Følg [hurtigstartveiledningen for Foundry-ressurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Kjør `az login`, velg abonnementet ditt, og kopier deretter Lesson 17s
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) til `.env` i leksjonens katalog:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Installer leksjonens fastlåste avhengigheter i stedet for å legge Agent Framework til i
kursets fellesmiljø. Eksemplene bruker `AzureCliCredential` i Python og
`DefaultAzureCredential` i .NET. For distribuerte applikasjoner må du konfigurere en administrert
identitet uttrykkelig. Ingen modell-API-nøkkel eller GitHub-legitimasjon er nødvendig.

## Frakoblet / lokale leverandører

Lokal inferens betyr at modellen behandler ledeteksten på datamaskinen din i stedet
for å sende den til en skyeressurs. Dette kan være nyttig for å utforske små
språkmodeller, men installering av et lokalt kjøremiljø gjør ikke alle kursoppgaver
kompatible med det.

Begynn med [tekstdiagnostikken i leksjon 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
på din egen maskin. Foundry Local trenger internettilgang for å laste ned modeller og
kjøringsleverandører første gang. CLI-et [og](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
REST-API-et [er fortsatt i forhåndsversjon; det er ikke fastsatt noen støtteperiode på seks måneder.](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
Kursmål

| Status for Foundry Local i denne gjennomgangen | Grunnleggende tekstgenerering og en enkel ledetekst |
| --- | --- |
| Bufret Phi-tekstdiagnostikk bestått via CLI og OpenAI Chat Completions; bare en valgfri forhåndsversjonsbane. | Temperatursammenligninger i leksjon 04 |
| Ett enkelt lokalt svar er ikke en sammenligningsøvelse eller en validering av modellkvalitet. Den skybaserte GPT-6-samplingsbanen er fortsatt separat./06 | Innbygginger og RAG i leksjon 07 |
| Ikke validert lokalt. Kontroller en faktisk innbyggingsmodell og generer alle lagrede vektorer på nytt; støtte for tekstgenerering er ikke tilstrekkelig./08/15/20 | Bildegenerering |
| og bilderedigering i leksjon 09/Ingen tilsvarende lokal lab for bildegenerering er validert. Bildeinndata til en synsmodell er ikke bildeutdata. | Funksjonsverktøy og vertsbaserte agenter i leksjon 11 |
| Ikke validert lokalt. Et/17 | flagg i katalogen `supportsToolCalling` beviser ikke at verktøykall fungerer. I denne gjennomgangen hadde `mistral-nemo-12b-instruct-generic-cpu:1` det flagget, men Foundry Local returnerte en serverfeil da forespørselen inneholdt et funksjonsverktøy. Ingen lokal verktøyløkke, vertstjeneste eller test av tilstandshåndtering besto. |
| SFT i leksjon 18 | Ikke tilgjengelig via den lokale tekstdiagnostikken; ikke erstatt trening med inferens. |
| Mistral-generering i leksjon 20 | Den nedlastede `mistral-nemo-12b-instruct-generic-cpu:1` varianten (på omtrent 7 GB) besvarte én kort ledetekst og én spansk oversettelse. Forespørselen om funksjonsverktøy mislyktes. Disse kontrollene kan ikke bekrefte Large/Small-sammenligningen eller RAG-øvelsen. |
| Meta-verktøy/og syn i leksjon 21 | Ingen Meta/Llama-oppføring ble funnet i den kontrollerte lokale katalogen. Det hevdes ikke at Foundry Local er en erstatning. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) er et separat lokalt
kjøremiljø som omtales i leksjon 19. Modellstøtten og livssyklusen må vurderes separat; det er ikke en automatisk godkjent reserve for blokkerte Foundry-laber.
kontroller

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->