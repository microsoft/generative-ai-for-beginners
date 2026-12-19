# Valg og konfiguration af en LLM-udbyder 🔑

Opgaver **kan** også konfigureres til at fungere med en eller flere udrulninger af store sprogmodeller (LLM) via en understøttet tjenesteudbyder som OpenAI, Azure eller Hugging Face. De tilbyder et _hostet slutpunkt_ (API) som vi kan tilgå programmatisk med de rette legitimationsoplysninger (API-nøgle eller token). På dette kursus gennemgår vi disse udbydere:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) med forskellige modeller, herunder GPT-seriens kernemodeller.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) til OpenAI-modeller med fokus på virksomhedskrav
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) til modeller fra OpenAI, Meta, Mistral, Cohere, Microsoft med flere, med Microsoft Entra ID- eller ressource-API-nøglegodkendelse, hvor slutpunktet understøtter det
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) til open source-modeller og inferensservere
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) eller [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) til inferens på enheden efter de indledende downloads, med separate kontroller af model/og runtime-understøttelse

**Du skal bruge dine egne konti til disse øvelser**. Opgaverne er valgfrie, så du kan vælge at konfigurere én, alle eller ingen af udbyderne, alt efter hvad du er interesseret i. Her er lidt vejledning til tilmelding:

| Tilmelding | Pris | API-nøgle | Legeplads | Kommentarer |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Priser](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektbaseret](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Uden kode, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Flere modeller tilgængelige |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Priser](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Hurtigstart til SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Hurtigstart til Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Skal søge om adgang på forhånd](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Priser](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projektopsætning](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry-legeplads](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-abonnement påkrævet; kontrollér model/værktøjsgebyrer, prøveadgang og kvoter |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Priser](https://huggingface.co/pricing) | [Adgangstokens](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat har et begrænset udvalg af modeller](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Kører på din enhed; hardware og/lagerplads påkrævet | Ikke påkrævet | [Lokal CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Forhåndsvisning; offlineinferens efter download, ikke på niveau med cloud-API |
| | | | | |

Følg vejledningen nedenfor for at _konfigurere_ dette repository til brug med forskellige udbydere. Opgaver, der kræver en bestemt udbyder, har et af disse mærker i filnavnet:

- `aoai` - kræver Azure OpenAI-slutpunkt og nøgle
- `oai` - kræver OpenAI-slutpunkt og nøgle
- `hf` - kræver Hugging Face-token
- `githubmodels` - præfiks fra ældre filnavn; disse eksempler bruger Microsoft Foundry Models. De fleste kræver en nøgle; det selvstændige Python-opskriftsscript i Lesson 06 understøtter også Entra ID.

Du kan konfigurere én, ingen eller alle udbyderne. Relaterede opgaver giver blot en fejl, hvis legitimationsoplysninger mangler.

## Gennemgang af modellens livscyklus

Før du udruller, skal du kontrollere, at den valgte model forbliver tilgængelig i den periode, du har brug for den. **Udfasning** kan forhindre nye kursister i at udrulle en model, selvom eksisterende udrulninger stadig fungerer; **tilbagetrækning** stopper inferensen. Denne gennemgang blev kontrolleret den **11. december 2026** for et læringsforløb, der slutter den **11. juni 2027**.

Valgene nedenfor bygger på aktuelt offentliggjorte oplysninger, ikke et løfte om, at udbyderne ikke offentliggør nye meddelelser. Azure og direkte OpenAI har forskellige tidsplaner. Kontrollér den nøjagtige model **version**, hostingtjeneste, region og udrulningstype (den måde, Azure leverer og fakturerer din model på), i stedet for kun at stole på modellens navn.

| Eksempelsti | Valg eller eksisterende begrænsning | Resultat af gennemgang |
| --- | --- | --- |
| Azure/Foundry-tekst, Responses API | `gpt-6-luna`, version `2026-09-22` | **Livscyklusvinduet i den normale politik er understøttet; afgrænsede livekontroller af tekst bestod.** Den verificerede GA-lancering den **22. september 2026** plus Azures politik på tolv måneder giver en **politisk beregnet udfasningsgrænse den 22. september 2027**. Den planlagte tilbagetrækning er separat den **11. marts 2028**, og bekræftes af tidsplanen og Models API. Begge datoer ligger efter skæringsdatoen for gennemgangen; livscyklusdatoer validerer ikke et helt laboratorieforløb. Se omfanget af røgtjekket nedenfor. |
| Temperaturøvelser, lektion 04/06 | `gpt-6-luna` gennem Chat Completions | Indstil `reasoning_effort="none"` og brug `max_completion_tokens`. Samplingkontroller er fortsat en del af øvelsen; dette er ikke en generel regel for alle ræsonneringsmodeller. |
| Direkte OpenAI-tekst, Responses API | `gpt-6-luna` | Aktiv uden annonceret nedlukning i den kontrollerede tidsplan; dette **certificerer ikke i sig selv seks måneder uden udfasning**. Direkte OpenAI `gpt-5-mini` lukker ned den **11. december 2026**, i modsætning til Azures tidsplan. |
| Azure-embeddings, herunder lektion 20 | `text-embedding-3-small`, version `1` | I øjeblikket GA; planlagt tilbagetrækning **9. februar 2028** understøtter inferensvinduet for abonnementer, der udruller, mens de er berettigede. **Tilgængelighed for nye abonnementer gennem hele læringsforløbet er fortsat ubekræftet.** En udskudt dato for tilbagetrækning forlænger ikke adgangen for nye kunder. Brug én udrulning og ens dimensioner for dokumenter og forespørgsler; genopbyg alle lagrede vektorer og indeks, når modellen ændres. |
| Billedgenerering, lektion 09 | Python/TypeScript: `gpt-image-2.5-flare` gennem v1 Images API | **Blokeret for det strenge livscyklusvindue; kun offlineoverførsel.** Azures tidsplan angiver version `2026-09-09` og tilbagetrækning **9. september 2027**, mens API-referencen angiver snapshot `2026-09-08`; disse kan ikke sidestilles. Der blev ikke fundet nogen Flare-post i det kontrollerede regionale katalog for ressourcen. Direkte OpenAI angiver snapshot `gpt-image-2.5-flare-2026-09-08` uden annonceret nedlukning, men billedmodeller har kun et minimumsvarsel på tre måneder før tilbagetrækning. Stien med .NET SDK er fortsat ikke valideret. |
| SFT-træning, lektion 18 | Eksisterende `gpt-4.1-mini` øvelse | **Blokeret.** Direkte OpenAI lukker for selvbetjent finjustering den **15. december 2026**. Azure angiver, at træning ikke trækkes tilbage før **14. april 2027** (for eksisterende kunder) og at udrulninger med finjusterede modeller trækkes tilbage den **14. oktober 2027**; det er forskellige garantier. En model, der kun understøtter inferens, er ikke en erstatning for SFT. |
| Mistral-generering, lektion 20 | Eksisterende Mistral Small/Large-øvelser | **Blokeret.** `mistral-small-2503` er udfaset og trækkes tilbage den **15. februar 2027**. `Mistral-Large-3` er en forhåndsvisning uden offentliggjort dato for tilbagetrækning. Den foreslåede erstatning med Small bruger administreret databehandling og er ikke en verificeret direkte erstatning. |
| Hostet inferens fra Meta, lektion 21 | Eksisterende Llama 3.3/4-tilbud | **Blokeret.** Disse hostede tilbud trækkes tilbage den **3. februar 2027**. Hvis Meta erstattes med en anden udgiver, ændres lektionens formål. |
| Andre eksempler fra hostede kataloger | Phi-4-familien; Cohere v3-embeddings | **Ikke alternativer i dette tidsvindue.** Hostede Phi-4-tilbud trækkes tilbage den **17. januar 2027**; Cohere v3-embeddingtilbud trækkes tilbage den **15. februar 2027**. Disse datoer gælder ikke for lokalt downloadede vægte. |
| Downloadede modeller/tokenizere, lektion 19 og lokale dele af 20/21 | Lokale vægte og tokenizerfiler | Tilbagetrækning af et hostet tilbud **trækker ikke** disse downloads tilbage. Kontrollér licensen, hardwaren og det lokale runtime-miljø separat; fortsat tilgængelighed af downloads er ikke certificeret her. |
| Foundry Local, diagnosticering i lektion 19 | CLI `0.14.0`, cachelagrede `Phi-4-mini-instruct-generic-cpu:5` | CLI- og OpenAI SDK-tekstforespørgsler returnerede ikke-tomme svar. **Godkendelse af seks måneders support er fortsat blokeret:** CLI'ens/REST API er en forhåndsvisning, og dokumentationen tillader ændringer, der bryder kompatibiliteten, uden varsel. Dette er dokumentation for dagens tekststi, ikke et løfte om livscyklus eller validering af hele lektionen. |

Til sammenligning er Azure `gpt-5-mini` version `2025-08-07` i øjeblikket GA med
planlagt tilbagetrækning af inferens **13. juli 2027**. Denne dato ligger efter skæringsdatoen,
men fastslår ikke, hvornår udfasning for nye kunder begynder. Direkte OpenAI
annoncerede udfasning af `gpt-5-mini` / `gpt-5-mini-2025-08-07` den **11. juni 2026**
og angiver nedlukning den **11. december 2026**. De to tidsplaner kan ikke erstatte
hinanden. OpenAIs aktive modeller til generelle formål har et minimumsvarsel på seks måneder før
tilbagetrækning, med forbehold for undtagelser af hensyn til sikkerhed og/overholdelse; dette er ikke et løfte
om, at der ikke vil blive annonceret udfasning.

Den indledende skrivebeskyttede kontrol fandt ingen modeludrulninger. Efter særskilt godkendelse
**bestod 7 tekstforespørgsler og 4 embeddingforespørgsler** i afgrænsede livekontroller med midlertidige
Azure- `gpt-6-luna` og `text-embedding-3-small` udrulninger. Et **røgtjek** er en
lille, tidsbegrænset test af udvalgt funktionalitet, ikke en komplet gennemgang af en lektion. Begge
midlertidige udrulninger blev slettet efter testen.

Disse kontroller afprøvede den nøgleløse opskrift i Lesson 06, udvalgte hjælpefunktioner i Lesson 04, embedding-sammenligningen i Lesson 08 og små chat-
hjælpefunktioner/til funktions-API-prober.
De **validerer ikke** alle stier gennem et eksempel, hele notesbøger, TypeScript-
eksempler eller hele kurset. Kontrollerne af hjælpefunktioner i notesbogen brugte en Entra ID-klient
leveret af testrunneren, ikke deres nøglebaserede opsætningsceller. Nøglebaserede opsætninger
forbliver inkompatible med ressourcer, hvor API-nøgler er deaktiveret, medmindre de
tilpasses særskilt. Hold oplysninger om rigtige konti, ressourcer og slutpunkter private, når du deler
resultater.

Brug [Foundrys tidsplan for tilbagetrækning](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [livscykluspolitikken](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)og [direkte OpenAI-udfasninger](https://developers.openai.com/api/docs/deprecations) sammen. Azures standardpolitik starter udfasning efter 12 måneder og tilbagetrækning efter 18 måneder, med undtagelser for bestemte udgivere. Beregn ikke en præcis udfasningsdato ud fra en modelversionsstreng, og antag ikke, at en udskudt dato for tilbagetrækning forlænger adgangen for nye kunder.

For Azure Luna fastslår den [officielle meddelelse om GA-lanceringen](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) datoen **22. september 2026** uafhængigt af versionsstrengen. Når politikkens tolv måneder lægges til, fås **22. september 2027**. Dette er en grænse beregnet ud fra politikken, ikke en særskilt offentliggjort modelspecifik udfasningsdato. Hold den planlagte dato for tilbagetrækning, **11. marts 2028** adskilt i stedet for at beregne den igen. Forpligtelserne i den normale politik er tilstrækkelig dokumentation til planlægning i denne gennemgang; de fjerner ikke regionale kapacitetsbegrænsninger eller ekstraordinære tilbagetrækninger af sikkerhedshensyn.

Azure definerer en eksisterende kunde på niveauet for **abonnement og præcis modelversion** : Abonnementet skal have udrullet versionen tidligere. Et nyt abonnement i samme tenant arver ikke adgangen. Det er vigtigt for embeddings: Udrulning af den version, der aktuelt er berettiget, understøtter fortsat brug frem til den planlagte tilbagetrækning, men fastslår ikke, hvornår et nyt abonnement for en kommende kursist først kan udrulle den.

• **Kontrollér din udrulning**: Undersøg `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` og hver SKU's `deprecationDate` i [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). Den [fulde API-tilknytning i livscykluspolitikken](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) definerer udtrykkeligt `GenerallyAvailable` som GA, `Deprecating` som udfaset, men stadig tilgængelig for eksisterende kunder, og `Deprecated` som tilbagetrukket. Se status og datoer samlet: `deprecation.inference` er grænsen for, hvornår inferens trækkes tilbage, ikke starten på udfasning for nye kunder. Sammenlign med den aktuelle tidsplan, og skeln mellem offentliggjorte datoer, grænser beregnet ud fra politikken og uafklarede datoer.
• **Kontrollér forespørgslen**: Bekræft [understøttelse af Responses](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [ræsonnerings- og samplingparametre](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)samt [GPT-6-vejledningen til migrering](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Vores korte eksempler med tokenbegrænsning deaktiverer ræsonnering, så det lille budget kan producere synlig tekst. Erstat ikke `max_tokens` med `max_output_tokens`.
• **Prøv et lille eksempel**: Afprøv repræsentative prompts, funktionskald, embeddings og billedoutput på din egen udrulning, før du kører en hel lektion. Lokale syntaks- eller mock-forespørgselstests kan ikke bevise tjenestetilgængelighed, svarenes kvalitet eller omkostninger. Modelkortet for [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) beskriver den som en omkostningseffektiv mulighed; kontrollér din udbyders faktiske priser og kvoter.
• **Hold konfigurationen privat**: Placér rigtige nøgler og slutpunkter kun i din ignorerede `.env`. Del pladsholdere i kildekode, skærmbilleder og output fra notesbøger. Kontrollér livscyklusdatoerne igen før hver kursuskørsel, og følg med i udbydernes meddelelser.

## Opret `.env` fil

Vi går ud fra, at du allerede har læst vejledningen ovenfor, oprettet en konto hos den relevante udbyder og fået de nødvendige godkendelsesoplysninger (API_KEY eller token). I forbindelse med Azure OpenAI går vi også ud fra, at du har en gyldig implementering af en Azure OpenAI Service (endpoint) med mindst én GPT-model implementeret til chatfuldførelse.

Næste trin er at konfigurere dine **lokale miljøvariabler** som følger:

1. Se efter en `.env.copy` fil i rodmappen, som bør indeholde noget i denne stil:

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

2. Kopiér den fil til `.env` med kommandoen nedenfor. Denne fil er _udeladt fra git_, for at beskytte hemmeligheder.

   ```bash
   cp .env.copy .env
   ```

3. Udfyld værdierne (erstat pladsholderne i højre side af `=`) som beskrevet i næste afsnit.

4. (Mulighed) Hvis du bruger GitHub Codespaces, kan du gemme miljøvariabler som _Codespaces-hemmeligheder_ knyttet til dette lager. I så fald behøver du ikke at konfigurere en lokal .env-fil. **Bemærk dog, at denne mulighed kun fungerer, hvis du bruger GitHub Codespaces.** Du skal stadig konfigurere .env-filen, hvis du i stedet bruger Docker Desktop.

## Udfyld `.env` filen

Lad os hurtigt se på variabelnavnene for at forstå, hvad de står for:

| Variabel  | Beskrivelse  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Dette er brugerens adgangstoken, som du konfigurerede i din profil |
| OPENAI_API_KEY | Dette er godkendelsesnøglen til brug af tjenesten for andre endpoints end Azure OpenAI |
| OPENAI_IMAGE_MODEL | Valgfri tilsidesættelse af billedsnapshot for det direkte OpenAI-script; gennemgå dets livscyklus separat fra Azure |
| AZURE_OPENAI_API_KEY | Dette er godkendelsesnøglen til brug af tjenesten |
| AZURE_OPENAI_ENDPOINT | Dette er det implementerede endpoint for en Azure OpenAI-ressource |
| AZURE_OPENAI_DEPLOYMENT | Dette er _tekstgenererings_ modellens deployment-endpoint |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Dette er _tekstindlejrings_ modellens deployment-endpoint |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Dette er det separate _billedgenererings_ deploymentnavn, der bruges af lektion 09 |
| AZURE_INFERENCE_ENDPOINT | Dette er basis-endpointet for din Microsoft Foundry-ressource (f.eks. `https://<resource-name>.services.ai.azure.com`), der bruges til Microsoft Foundry Models. Eksemplerne tilføjer `/openai/v1/` til det |
| AZURE_INFERENCE_CREDENTIAL | Ressource-API-nøgle til Microsoft Foundry-eksempler med nøglebaseret godkendelse, kun hvor det er tilladt |
| AZURE_INFERENCE_AUTH | Kun det selvstændige Python-eksempel i lektion 06 læser denne valgfrie indstilling: `key` (standard) eller `entra`. Den ændrer ikke andre notesbøger eller apps. |
| AZURE_INFERENCE_CHAT_MODEL | Deploymentnavn til temperaturøvelser og det selvstændige opskriftsscript i lektion 06, der bruger `gpt-6-luna` med ræsonnering deaktiveret |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Deploymentnavn til indlejringer i lektion 20; brug samme model til dokumenter og forespørgsler |
| | |

Bemærk: Azure OpenAI-deploymentvariablerne holder tekst-, indlejrings- og billedmodeller adskilt. Følg modellens tildeling og vejledningen om livscyklus, når du angiver dem; en tekstdeployment kan ikke generere billeder.

## Konfigurer Azure OpenAI: Fra portalen

> **Bemærk:** Azure OpenAI Service er nu en del af [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ressourcer og deploymenter vises stadig i Azure Portal, men den daglige modeladministration (deploymenter, legeplads, overvågning) foregår nu i Foundry-portalen i stedet for det gamle selvstændige "Azure OpenAI Studio".

Værdierne for Azure OpenAI-endpointet og -nøglen findes i [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) så lad os starte der.

1. Gå til [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klik på **Nøgler og endpoint** i sidebjælken (til venstre).
1. Klik på **Vis nøgler** - du bør se følgende: KEY 1, KEY 2 og Endpoint.
1. Brug værdien KEY 1 til AZURE_OPENAI_API_KEY
1. Brug værdien Endpoint til AZURE_OPENAI_ENDPOINT

Dernæst skal vi bruge endpoints til de specifikke modeller, vi har implementeret.

1. Klik på **Modeldeploymenter** i sidebjælken (til venstre) for Azure OpenAI-ressourcen.
1. Klik på **Gå til Microsoft Foundry-portalen** (eller **Administrer deploymenter**, afhængigt af din ressourcetype)

Dette fører dig til Microsoft Foundry-portalen, hvor vi finder de øvrige værdier som beskrevet nedenfor.

## Konfigurer Azure OpenAI: Fra Microsoft Foundry-portalen

1. Gå til [Microsoft Foundry-portalen](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **fra din ressource** som beskrevet ovenfor.
1. Klik på fanen **Deploymenter** i (sidebjælken til venstre) for at se de aktuelt implementerede modeller.
1. Hvis den ønskede model ikke er implementeret, skal du bruge **Implementer model** for at implementere den fra [modelkataloget](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Du skal bruge en _tekstgenererings_ model – brug **gpt-6-luna**, version **2026-09-22**, når du har gennemført kontrollerne af livscyklussen ovenfor.
1. Du skal bruge en _tekstindlejrings_ model – vi anbefaler **text-embedding-3-small**

Opdater nu miljøvariablerne, så de afspejler det _deploymentnavn_ der bruges. Det vil typisk være det samme som modelnavnet, medmindre du har ændret det eksplicit. Du kan for eksempel have:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Husk at gemme .env-filen, når du er færdig**. Du kan nu lukke filen og gå tilbage til vejledningen om, hvordan du kører notesbogen.

## Konfigurer OpenAI: Fra profilen

Du finder din OpenAI-API-nøgle på din [OpenAI-konto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Hvis du ikke har en konto, kan du oprette en og generere en API-nøgle. Når du har nøglen, kan du bruge den til at udfylde `OPENAI_API_KEY` variablen i `.env` filen.

## Konfigurer Hugging Face: Fra profilen

Du finder dit Hugging Face-token i din profil under [Adgangstokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Opslå eller del dem ikke offentligt. Opret i stedet et nyt token til brug for dette projekt, og kopiér det ind i `.env` filen under variablen `HUGGING_FACE_API_KEY` . _Bemærk:_ Teknisk set er dette ikke en API-nøgle, men den bruges til godkendelse, så vi bevarer denne navngivningskonvention af hensyn til ensartethed.

## Konfigurer Microsoft Foundry Models: Fra portalen

> **Bemærk:** Microsoft Foundry Models tilbyder et modelkatalog med flere udbydere. Brug er ikke nødvendigvis gratis: kontrollér abonnementsfakturering, modelpriser og kvoter. Eksisterende kursuseksempler bruger standard-OpenAI-SDK'et via en ressources `/openai/v1/` endpoint.

1. Gå til [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) og opret (eller åbn) et Foundry-projekt.
1. Gennemse [modelkataloget](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) og implementer `gpt-6-luna` versionen `2026-09-22` i et understøttet område og en understøttet deploymenttype.
1. Kopiér **ressourcens basis-URL** for `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, uden `/models` eller `/api/projects/...`.
1. Til et nøglebaseret eksempel skal du kun hente ressourcenøglen, hvis din organisation tillader lokal/nøglegodkendelse, og angive `AZURE_INFERENCE_CREDENTIAL`. Hvis nøgler er deaktiveret, skal du bruge det nøgleløse eksempel nedenfor i stedet for at ændre ressourcens sikkerhedsindstillinger. Eksemplerne tilføjer `/openai/v1/`; hver model kræver stadig sin egen deployment og kontrol af kompatibilitet.

### Lektion 06: nøgleløs tekstgenerering

Det [selvstændige opskriftseksempel](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
understøtter **Microsoft Entra ID**, som bruger din indloggede identitet i stedet for en
lagret modelnøgle. Dermed kan opskriftsøvelsen gennemføres på en ressource, hvor nøgler
er deaktiveret. Andre `githubmodels-*` eksempler kræver stadig de dokumenterede nøgler;
denne indstilling overfører dem ikke automatisk.

Brug en identitet med tilladelse til at kalde modellen, f.eks. **Cognitive Services
OpenAI User** med det relevante ressourcerettighedsomfang, og følg
[eksemplet på en nøgleløs forespørgsel](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Log ind med `az login` hvis det er nødvendigt, og vælg dit abonnement. En administrator
skal håndtere eventuel manglende adgang; dette eksempel opretter ikke roller, ressourcer eller
deploymenter.

I lagerets ignorerede `.env`, angiv:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Den første værdi vælger godkendelse. Den anden er ressourceadressen, ikke
projektadressen. Den tredje er et **eksisterende deploymentnavn**, som kan afvige
fra katalogmodellens navn. `AZURE_INFERENCE_CREDENTIAL` ignoreres i Entra-tilstand.

Opret det separate Python-miljø til lektion 06, der er beskrevet i vejledningen til lokal opsætning
og kør derefter disse kommandoer fra lagerets rodmappe:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Eksemplet bruger `AzureCliCredential` og en tokenudbyder, der kan opdatere tokenet, til
`https://cognitiveservices.azure.com/.default` omfanget. Det sender én fakturerbar
Responses-forespørgsel med et begrænset outputbudget. Behold den nøglebaserede standardindstilling, hvis du
bruger en eksisterende tilladt nøgleopsætning. Ugyldige godkendelsesvalg giver en eksplicit fejl
i stedet for at falde tilbage til en anden identitet.

### Lektion 17: nøgleløs agentopsætning

[Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) bruger **projektets
endpoint**, ikke ressourcens basis-URL ovenfor. Den kræver Python 3.12+ (eller .NET 8
SDK'et), en modeldeployment og en Entra-identitet med rollen **Foundry User** rolle
(tidligere **Azure AI User**) på det
relevante omfang. Oprettelse af ressourcer/og deploymenter kræver yderligere tilladelser.
Følg [hurtigstarten til Foundry-ressourcer](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Kør `az login`, vælg dit abonnement, og kopiér derefter Lektion 17's
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) til `.env` i den pågældende lektionsmappe:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Installér lektionens fastlåste afhængigheder i stedet for at føje Agent Framework til
kursusmiljøet. Eksemplerne bruger `AzureCliCredential` i Python og
`DefaultAzureCredential` i .NET. Konfigurer en administreret
identitet eksplicit for implementerede programmer. Der kræves ingen model-API-nøgle eller GitHub-legitimationsoplysninger.

## Offline / lokale udbydere

Inferens på enheden betyder, at modellen behandler prompten på din computer i stedet for
at sende den til en cloudressource. Det kan være nyttigt til at udforske små
sprogmodeller, men installation af et lokalt kørselsmiljø gør ikke alle kursusopgaver
kompatible med det.

Begynd med [tekstdianostikken i lektion 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
på din egen maskine. Foundry Local kræver internetadgang for at hente modeller og
eksekveringsudbydere første gang. Dens [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
og [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
er stadig i preview; der er ikke fastlagt nogen supportperiode på seks måneder.

| Kursusmål | Status for Foundry Local i denne gennemgang |
| --- | --- |
| Grundlæggende tekstgenerering og en enkel prompt | Den cachelagrede Phi-tekstdianostik bestod via CLI og OpenAI Chat Completions; kun en valgfri preview-mulighed. |
| Temperatursammenligninger i lektion 04/06 | Ét lokalt svar udgør hverken en sammenligningsøvelse eller en validering af modelkvalitet. Cloudens GPT-6-samplingsforløb er fortsat separat. |
| Indlejringer og RAG i lektion 07/08/15/20 | Ikke valideret lokalt. Kontrollér en faktisk indlejringsmodel, og generér alle gemte vektorer igen; understøttelse af tekstgenerering er ikke tilstrækkelig. |
| Billedgenerering/og redigering i lektion 09 | Intet tilsvarende lokalt billedgenereringslaboratorium er valideret. Billedinput på en visionmodel er ikke billedoutput. |
| Funktionsværktøjer og hostede agenter i lektion 11/17 | Ikke valideret lokalt. Et katalog `supportsToolCalling` flag beviser ikke, at værktøjskald virker. I denne gennemgang `mistral-nemo-12b-instruct-generic-cpu:1` havde det flag, men Foundry Local returnerede en serverfejl, da forespørgslen tilbød et funktionsværktøj. Ingen lokal værktøjsløkke, hostet tjeneste eller tilstandshåndteringstest bestod. |
| SFT i lektion 18 | Tilbydes ikke af den lokale tekstdianostik; erstat ikke træning med inferens. |
| Mistral-generering i lektion 20 | Den downloadede `mistral-nemo-12b-instruct-generic-cpu:1` variant (på omkring 7 GB) besvarede én kort prompt og én spansk oversættelse. Dens funktionsværktøjsforespørgsel mislykkedes. Disse kontroller kan ikke certificere Large/Small-sammenligningen eller RAG-øvelsen. |
| Meta-værktøjer/vision i lektion 21 | Ingen Meta/Llama-post blev returneret af det kontrollerede lokale katalog. Der påstås ikke at være nogen Foundry Local-erstatning. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) er et separat lokalt
kørselsmiljø, der omtales i lektion 19. Dets modelunderstøttelse og livscyklus skal have deres egne
kontroller; det er ikke en automatisk godkendt reserve for blokerede Foundry-laboratorier.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->