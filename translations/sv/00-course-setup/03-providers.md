# Välja och konfigurera en LLM-leverantör 🔑

Uppgifter **kan** också konfigureras för att fungera med en eller flera stora språkmodells- (LLM) distributioner via en tjänsteleverantör som stöds, till exempel OpenAI, Azure eller Hugging Face. Dessa tillhandahåller en _hostad slutpunkt_ (API) som vi kan komma åt programmatiskt med rätt autentiseringsuppgifter (API-nyckel eller token). I den här kursen går vi igenom följande leverantörer:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) med olika modeller, inklusive den centrala GPT-serien.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) för OpenAI-modeller med fokus på företagsbehov
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) för modeller från OpenAI, Meta, Mistral, Cohere, Microsoft med flera, med autentisering via Microsoft Entra ID eller resursens API-nyckel, beroende på vad slutpunkten stöder
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) för modeller med öppen källkod och inferensservrar
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) eller [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) om du hellre vill köra modeller helt offline på din egen enhet utan att behöva någon molnprenumeration

**Du behöver använda dina egna konton för de här övningarna**. Uppgifterna är valfria, så du kan välja att konfigurera en, alla eller ingen av leverantörerna utifrån dina intressen. Här är lite vägledning för att komma igång:

| Registrering | Kostnad | API-nyckel | Lekplats | Kommentarer |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Prissättning](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektbaserat](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Kodfritt, webben](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Flera modeller tillgängliga |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Prissättning](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Snabbstart för SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Snabbstart för Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Ansök i förväg om åtkomst](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Prissättning](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projektkonfiguration](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry-lekplats](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-prenumeration krävs; kontrollera modellens/verktygsavgifter, behörighet för provperiod och kvoter |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Prissättning](https://huggingface.co/pricing) | [Åtkomsttoken](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat har ett begränsat urval modeller](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Gratis (körs på din enhet) | Krävs inte | [Lokal CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Helt offline, OpenAI-kompatibel slutpunkt |
| | | | | |

Följ anvisningarna nedan för att _konfigurera_ det här arkivet för användning med olika leverantörer. Uppgifter som kräver en viss leverantör har en av följande taggar i filnamnet:

- `aoai` – kräver Azure OpenAI-slutpunkt och nyckel
- `oai` – kräver OpenAI-slutpunkt och nyckel
- `hf` – kräver Hugging Face-token
- `githubmodels` – äldre prefix i filnamnet; de här migrerade exemplen kräver en Microsoft Foundry Models-slutpunkt och nyckel

Du kan konfigurera en, ingen eller alla leverantörer. Relaterade uppgifter ger helt enkelt ett fel om autentiseringsuppgifter saknas.

## Skapa `.env` fil

Vi utgår från att du redan har läst vägledningen ovan, registrerat dig hos den relevanta leverantören och skaffat de autentiseringsuppgifter som krävs (API_KEY eller token). För Azure OpenAI utgår vi också från att du har en giltig distribution i en Azure OpenAI-tjänst (slutpunkt) med minst en GPT-modell distribuerad för chattkomplettering.

Nästa steg är att konfigurera dina **lokala miljövariabler** så här:

1. Leta efter en fil i rotmappen `.env.copy` som bör innehålla ungefär följande:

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

2. Kopiera den filen till `.env` med kommandot nedan. Filen är _undantagen från Git_, så att hemligheter hålls säkra.

   ```bash
   cp .env.copy .env
   ```

3. Fyll i värdena (ersätt platshållarna på höger sida av `=`) enligt beskrivningen i nästa avsnitt.

4. (Alternativ) Om du använder GitHub Codespaces kan du spara miljövariabler som _Codespaces-hemligheter_ som är kopplade till det här arkivet. Då behöver du inte konfigurera en lokal .env-fil. **Observera dock att det här alternativet bara fungerar om du använder GitHub Codespaces.** Du behöver fortfarande konfigurera .env-filen om du i stället använder Docker Desktop.

## Fyll i `.env` fil

Vi tar en snabb titt på variabelnamnen för att förstå vad de står för:

| Variabel  | Beskrivning  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Det här är användaråtkomsttokenen som du har konfigurerat i din profil |
| OPENAI_API_KEY | Det här är auktoriseringsnyckeln för att använda tjänsten för OpenAI-slutpunkter som inte är Azure |
| AZURE_OPENAI_API_KEY | Det här är auktoriseringsnyckeln för att använda tjänsten |
| AZURE_OPENAI_ENDPOINT | Det här är den distribuerade slutpunkten för en Azure OpenAI-resurs |
| AZURE_OPENAI_DEPLOYMENT | Det här är _textgenererings-_ slutpunkten för modelldistributionen |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Det här är _textinbäddningarnas_ slutpunkt för modelldistributionen |
| AZURE_INFERENCE_ENDPOINT | Det här är basadressen för din Microsoft Foundry-resurs (t.ex. `https://<resource-name>.services.ai.azure.com`), som används för Microsoft Foundry Models. Exemplen lägger till `/openai/v1/` i slutet av den |
| AZURE_INFERENCE_CREDENTIAL | Det här är API-nyckeln för ditt Microsoft Foundry-projekt |
| | |

Obs! De två sista Azure OpenAI-variablerna anger standardmodellen för chattkomplettering (textgenerering) och vektorsökning (textinbäddningar) respektive. Anvisningar för hur du ställer in dem finns i de relevanta uppgifterna.

## Konfigurera Azure OpenAI: från portalen

> **Obs:** Azure OpenAI Service ingår nu i [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resurser och distributioner visas fortfarande i Azure Portal, men den dagliga modellhanteringen (distributioner, lekplats och övervakning) sker nu i Foundry-portalen i stället för det fristående gamla ”Azure OpenAI Studio”.

Azure OpenAI-slutpunkten och nyckelvärdena finns i [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) så vi börjar där.

1. Gå till [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klicka på **Nycklar och slutpunkt** i sidofältet (till vänster).
1. Klicka på **Visa nycklar** – du bör se följande: KEY 1, KEY 2 och Endpoint.
1. Använd värdet för KEY 1 för AZURE_OPENAI_API_KEY
1. Använd värdet för Endpoint för AZURE_OPENAI_ENDPOINT

Nu behöver vi slutpunkterna för de specifika modeller som vi har distribuerat.

1. Klicka på **Modelldistributioner** i sidofältet (till vänster) för Azure OpenAI-resursen.
1. På målsidan klickar du på **Gå till Microsoft Foundry-portalen** (eller **Hantera distributioner**, beroende på resurstyp)

Då kommer du till Microsoft Foundry-portalen, där vi hittar de övriga värdena enligt beskrivningen nedan.

## Konfigurera Azure OpenAI: från Microsoft Foundry-portalen

1. Gå till [Microsoft Foundry-portalen](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **från din resurs** enligt beskrivningen ovan.
1. Klicka på fliken **Distributioner** i (sidofältet till vänster) för att visa de modeller som för närvarande är distribuerade.
1. Om modellen du vill använda inte är distribuerad väljer du **Distribuera modell** för att distribuera den från [modellkatalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Du behöver en _textgenererings-_ modell – vi rekommenderar: **gpt-5-mini**
1. Du behöver en _textinbäddnings-_ modell – vi rekommenderar **text-embedding-3-small**

Uppdatera nu miljövariablerna så att de återspeglar _distributionsnamnet_ som används. Det är vanligtvis samma namn som modellen, om du inte uttryckligen har ändrat det. Som exempel kan du alltså ha:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Glöm inte att spara .env-filen när du är klar**. Nu kan du stänga filen och återgå till anvisningarna för att köra anteckningsboken.

## Konfigurera OpenAI: från profilen

Du hittar din OpenAI API-nyckel i ditt [OpenAI-konto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Om du inte har något konto kan du registrera dig och skapa en API-nyckel. När du har nyckeln kan du använda den för att fylla i `OPENAI_API_KEY` variabeln i `.env` filen.

## Konfigurera Hugging Face: från profilen

Du hittar din Hugging Face-token i profilen under [Åtkomsttoken](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Publicera eller dela inte tokenen offentligt. Skapa i stället en ny token för det här projektet och kopiera in den i `.env` filen under `HUGGING_FACE_API_KEY` variabeln. _Obs:_ Tekniskt sett är detta inte en API-nyckel, men den används för autentisering, så vi behåller den namnkonventionen för konsekvensens skull.

## Konfigurera Microsoft Foundry Models: från portalen

> **Obs:** Microsoft Foundry Models erbjuder en modellkatalog med flera leverantörer. Användningen är inte nödvändigtvis kostnadsfri: kontrollera prenumerationsfakturering, modellpriser och kvoter. Kursens befintliga exempel använder standard-SDK:n för OpenAI via en resurs- `/openai/v1/` slutpunkt.

1. Gå till [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) och skapa (eller öppna) ett Foundry-projekt.
1. Bläddra i [modellkatalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) och distribuera en modell, till exempel `gpt-5-mini`.
1. På projektets **Översikt** sida kopierar du **slutpunkten** och **API-nyckeln**.
1. Använd nyckelvärdet för `AZURE_INFERENCE_CREDENTIAL` och resursens bas-URL för `AZURE_INFERENCE_ENDPOINT` i din `.env` fil – endast `https://<resource-name>.services.ai.azure.com`, utan något `/models` eller `/api/projects/...` suffix. Exemplen lägger till `/openai/v1/` i slutet av den och använder `openai` SDK:n, så samma slutpunkt fungerar för OpenAI-modeller (t.ex. `gpt-5-mini`) och andra modeller i katalogen (t.ex. `Llama-3.3-70B-Instruct`).

### Lektion 17: agentkonfiguration utan nyckel

[Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) använder **projektets
slutpunkt**, i stället för resursens bas-URL ovan. Den kräver Python 3.12+ (eller .NET 8:s
SDK), en modelldistribution och en Entra-identitet med rollen **Foundry User** rollen
(tidigare kallad **Azure AI User**) med
lämpligt omfång. Skapande av resurs/och distribution kräver ytterligare behörigheter.
Följ [snabbstartsguiden för Foundry-resurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Kör `az login`, välj din prenumeration och kopiera sedan slutpunkten för lektion 17:s
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) till `.env` i den lektionens katalog:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Installera lektionens låsta beroenden i stället för att lägga till Agent Framework i den
kursgemensamma miljön. Exemplen använder `AzureCliCredential` i Python och
`DefaultAzureCredential` i .NET. För distribuerade program konfigurerar du en hanterad
identitet uttryckligen. Ingen modell-API-nyckel eller GitHub-autentiseringsuppgift behövs.

## Offline / lokala leverantörer

Om du helst vill slippa molnprenumeration helt kan du köra kompatibla modeller med öppen källkod direkt på din egen enhet:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** – Microsofts körmiljö på enheten. Den väljer automatiskt den bästa körningsleverantören (NPU, GPU eller CPU) och tillhandahåller en OpenAI-kompatibel slutpunkt, så du kan återanvända det mesta av exempelkoden i kursen med minimala ändringar. Läs [dokumentationen för Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) för att komma igång, eller installera med `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** – ett populärt alternativ för att köra modeller med öppen källkod, som Llama, Phi, Mistral och Gemma, lokalt.

Se [Lektion 19: Bygga med SLM:er](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) för praktiska exempel med båda alternativen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->