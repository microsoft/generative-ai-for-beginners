# Valg og konfiguration af en LLM-udbyder 🔑

Opgaver **kan** også konfigureres til at fungere med en eller flere udrulninger af store sprogmodeller (LLM) via en understøttet tjenesteudbyder som OpenAI, Azure eller Hugging Face. De stiller et _hostet slutpunkt_ (API) til rådighed, som vi kan tilgå programmatisk med de rette legitimationsoplysninger (API-nøgle eller token). På dette kursus gennemgår vi disse udbydere:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) med forskellige modeller, herunder den centrale GPT-serie.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) til OpenAI-modeller med fokus på virksomhedsklarhed
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) til modeller fra OpenAI, Meta, Mistral, Cohere, Microsoft m.fl., med Microsoft Entra ID- eller ressource-API-nøglegodkendelse, afhængigt af hvad slutpunktet understøtter
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) til open source-modeller og inferensservere
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) eller [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) hvis du hellere vil køre modeller helt offline på din egen enhed uden behov for et cloudabonnement

**Du skal bruge dine egne konti til disse øvelser**. Opgaver er valgfrie, så du kan vælge at konfigurere én, alle eller ingen af udbyderne alt efter dine interesser. Her er lidt vejledning til tilmelding:

| Tilmelding | Pris | API-nøgle | Legeplads | Kommentarer |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Priser](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektbaseret](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Ingen kode, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Flere modeller tilgængelige |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Priser](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Hurtig start på SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Hurtig start på Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Skal søges om på forhånd](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Priser](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projektopsætning](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry-legeplads](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-abonnement påkrævet; tjek modellens/værktøjsgebyrer, prøveadgang og kvoter |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Priser](https://huggingface.co/pricing) | [Adgangstokens](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat har et begrænset udvalg af modeller](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Gratis (kører på din enhed) | Ikke påkrævet | [Lokal CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Helt offline, OpenAI-kompatibelt slutpunkt |
| | | | | |

Følg anvisningerne nedenfor for at _konfigurere_ dette lager til brug med forskellige udbydere. Opgaver, der kræver en bestemt udbyder, har et af disse mærker i filnavnet:

- `aoai` - kræver Azure OpenAI-slutpunkt og nøgle
- `oai` - kræver OpenAI-slutpunkt og nøgle
- `hf` - kræver Hugging Face-token
- `githubmodels` - ældre præfiks i filnavn; disse overførte eksempler kræver et Microsoft Foundry Models-slutpunkt og en nøgle

Du kan konfigurere én, ingen eller alle udbydere. Relaterede opgaver vil blot give en fejl, hvis legitimationsoplysninger mangler.

## Opret `.env` fil

Vi går ud fra, at du allerede har læst vejledningen ovenfor, tilmeldt dig hos den relevante udbyder og fået de nødvendige godkendelsesoplysninger (API_KEY eller token). For Azure OpenAI går vi også ud fra, at du har en gyldig udrulning af en Azure OpenAI-tjeneste (slutpunkt) med mindst én GPT-model udrullet til chatfuldførelse.

Næste trin er at konfigurere dine **lokale miljøvariabler** som følger:

1. Se efter en `.env.copy` fil i rodmappen, som bør indeholde noget i denne stil:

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

2. Kopiér den fil til `.env` med kommandoen nedenfor. Denne fil er _udelukket fra Git_, for at beskytte hemmeligheder.

   ```bash
   cp .env.copy .env
   ```

3. Udfyld værdierne (erstat pladsholderne i højre side af `=`) som beskrevet i næste afsnit.

4. (Mulighed) Hvis du bruger GitHub Codespaces, kan du gemme miljøvariabler som _Codespaces-hemmeligheder_ knyttet til dette lager. I så fald behøver du ikke at konfigurere en lokal .env-fil. **Bemærk dog, at denne mulighed kun fungerer, hvis du bruger GitHub Codespaces.** Du skal stadig konfigurere .env-filen, hvis du i stedet bruger Docker Desktop.

## Udfyld `.env` fil

Lad os se hurtigt på variabelnavnene for at forstå, hvad de repræsenterer:

| Variabel  | Beskrivelse  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Dette er brugeradgangstokenet, som du har konfigureret i din profil |
| OPENAI_API_KEY | Dette er godkendelsesnøglen til brug af tjenesten for OpenAI-slutpunkter, der ikke er Azure |
| AZURE_OPENAI_API_KEY | Dette er godkendelsesnøglen til brug af tjenesten |
| AZURE_OPENAI_ENDPOINT | Dette er det udrullede slutpunkt for en Azure OpenAI-ressource |
| AZURE_OPENAI_DEPLOYMENT | Dette er _tekstgenererings_ slutpunktet for modeludrulningen |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Dette er _tekstindlejrings_ slutpunktet for modeludrulningen |
| AZURE_INFERENCE_ENDPOINT | Dette er grundslutpunktet for din Microsoft Foundry-ressource (f.eks. `https://<resource-name>.services.ai.azure.com`), bruges til Microsoft Foundry Models. Eksemplerne føjer `/openai/v1/` til det |
| AZURE_INFERENCE_CREDENTIAL | Dette er API-nøglen til dit Microsoft Foundry-projekt |
| | |

Bemærk: De sidste to Azure OpenAI-variabler angiver en standardmodel til chatfuldførelse (tekstgenerering) og vektorsøgning (indlejringer) henholdsvis. Vejledning til konfiguration af dem findes i de relevante opgaver.

## Konfigurer Azure OpenAI: Fra portalen

> **Bemærk:** Azure OpenAI Service er nu en del af [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ressourcer og udrulninger vises stadig i Azure-portalen, men den daglige modeladministration (udrulninger, legeplads og overvågning) foregår nu i Foundry-portalen i stedet for det tidligere selvstændige "Azure OpenAI Studio".

Værdierne for Azure OpenAI-slutpunkt og -nøgle findes i [Azure-portalen](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) så lad os begynde dér.

1. Gå til [Azure-portalen](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klik på **Nøgler og slutpunkt** i sidepanelet (menuen til venstre).
1. Klik på **Vis nøgler** - du bør se følgende: KEY 1, KEY 2 og Endpoint.
1. Brug værdien for KEY 1 til AZURE_OPENAI_API_KEY
1. Brug værdien for Endpoint til AZURE_OPENAI_ENDPOINT

Dernæst skal vi bruge slutpunkterne for de specifikke modeller, vi har udrullet.

1. Klik på **Modeludrulninger** i sidepanelet (menuen til venstre) for Azure OpenAI-ressourcen.
1. På destinationssiden skal du klikke på **Gå til Microsoft Foundry-portalen** (eller **Administrer udrulninger**, afhængigt af din ressourcetype)

Dette fører dig til Microsoft Foundry-portalen, hvor vi finder de øvrige værdier som beskrevet nedenfor.

## Konfigurer Azure OpenAI: Fra Microsoft Foundry-portalen

1. Gå til [Microsoft Foundry-portalen](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **fra din ressource** som beskrevet ovenfor.
1. Klik på fanen **Udrulninger** i (sidepanelet til venstre) for at se de aktuelt udrullede modeller.
1. Hvis den ønskede model ikke er udrullet, skal du bruge **Udrul model** for at udrulle den fra [modelkataloget](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Du skal bruge en _tekstgenererings_ model - vi anbefaler: **gpt-5-mini**
1. Du skal bruge en _tekstindlejrings_ model - vi anbefaler **text-embedding-3-small**

Opdater nu miljøvariablerne, så de afspejler det anvendte _udrulningsnavn_ . Dette vil typisk være det samme som modelnavnet, medmindre du har ændret det specifikt. Du kunne for eksempel have:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Husk at gemme .env-filen, når du er færdig**. Du kan nu lukke filen og vende tilbage til vejledningen for at køre notesbogen.

## Konfigurer OpenAI: Fra profilen

Du finder din OpenAI API-nøgle på din [OpenAI-konto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Hvis du ikke har en konto, kan du oprette en og lave en API-nøgle. Når du har nøglen, kan du bruge den til at udfylde `OPENAI_API_KEY` variablen i `.env` filen.

## Konfigurer Hugging Face: Fra profilen

Du finder dit Hugging Face-token på din profil under [Adgangstokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Slå dem ikke op eller del dem offentligt. Opret i stedet et nyt token til brug i dette projekt, og kopiér det til `.env` filen under `HUGGING_FACE_API_KEY` variablen. _Bemærk:_ Teknisk set er dette ikke en API-nøgle, men den bruges til godkendelse, så vi beholder denne navngivningskonvention af hensyn til ensartetheden.

## Konfigurer Microsoft Foundry Models: Fra portalen

> **Bemærk:** Microsoft Foundry Models tilbyder et modelkatalog med flere udbydere. Brug er ikke nødvendigvis gratis: Tjek abonnementsfakturering, modelpriser og kvoter. De eksisterende kursuseksempler bruger standard-OpenAI-SDK'et via en ressources `/openai/v1/` slutpunkt.

1. Gå til [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) og opret (eller åbn) et Foundry-projekt.
1. Gennemse [modelkataloget](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) og udrul en model, for eksempel `gpt-5-mini`.
1. På projektets **oversigtsside** skal du kopiere **slutpunktet** og **API-nøglen**.
1. Brug nøgleværdien til `AZURE_INFERENCE_CREDENTIAL` og ressourcens grund-URL til `AZURE_INFERENCE_ENDPOINT` i din `.env` fil - kun `https://<resource-name>.services.ai.azure.com`, uden noget `/models` eller `/api/projects/...` suffiks. Eksemplerne føjer `/openai/v1/` til den og bruger `openai` SDK'et, så det samme slutpunkt fungerer til OpenAI-modeller (f.eks. `gpt-5-mini`) og andre modeller fra kataloget (f.eks. `Llama-3.3-70B-Instruct`).

### Lektion 17: Konfiguration af agent uden nøgle

[Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) bruger projektets **projekt
slutpunkt**, og ikke ressourcegrund-URL'en ovenfor. Den kræver Python 3.12+ (eller .NET 8
SDK'et), en modeludrulning og en Entra-identitet med rollen **Foundry User** rolle
(tidligere **Azure AI User**) med den
rette adgangsomfang. Oprettelse af ressource/og udrulning kræver yderligere tilladelser.
Følg [hurtigstarten til Foundry-ressourcer](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Kør `az login`, vælg dit abonnement, og kopiér derefter Lektion 17's
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) til `.env` i den pågældende lektionsmappe:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Installer lektionens fastlåste krav i stedet for at føje Agent Framework til
kursusmiljøet som helhed. Eksemplerne bruger `AzureCliCredential` i Python og
`DefaultAzureCredential` i .NET. Konfigurer en administreret
identitet eksplicit for udrullede programmer. Der kræves ingen model-API-nøgle eller GitHub-legitimationsoplysninger.

## Offline / Lokale udbydere

Hvis du helst vil undgå et cloudabonnement helt, kan du køre kompatible åbne modeller direkte på din egen enhed:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsofts runtime på enheden. Den vælger automatisk den bedste kørselsudbyder (NPU, GPU eller CPU) og stiller et OpenAI-kompatibelt slutpunkt til rådighed, så du kan genbruge det meste af eksempelkoden på dette kursus med minimale ændringer. Se [Foundry Local-dokumentationen](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) for at komme i gang, eller installer med `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - et populært alternativ til at køre åbne modeller som Llama, Phi, Mistral og Gemma lokalt.

Se [Lektion 19: Udvikling med SLM'er](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) for praktiske eksempler med begge muligheder.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->