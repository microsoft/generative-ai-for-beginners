# Välja och konfigurera en LLM-leverantör 🔑

Uppgifter **kan** också konfigureras för att fungera med en eller flera distributioner av stora språkmodeller (LLM) via en tjänsteleverantör som stöds, till exempel OpenAI, Azure eller Hugging Face. Dessa tillhandahåller en _värdbaserad slutpunkt_ (API) som vi kan komma åt programmatiskt med rätt autentiseringsuppgifter (API-nyckel eller token).

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) med olika modeller, däribland den centrala GPT-serien.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) för OpenAI-modeller med fokus på företagsanpassning
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) för modeller från OpenAI, Meta, Mistral, Cohere, Microsoft med flera, med autentisering via Microsoft Entra ID eller resursens API-nyckel, beroende på vad slutpunkten stöder
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) för modeller med öppen källkod och inferensservrar
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) eller [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) för inferens på enheten efter inledande nedladdningar, med separata kontroller av modellens/runtime-stöd

**Du behöver använda egna konton för dessa övningar**. Uppgifterna är valfria, så du kan välja att konfigurera en, alla eller ingen av leverantörerna utifrån dina intressen. Här är några tips för registrering:

| Registrering | Kostnad | API-nyckel | Testmiljö | Kommentarer |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Prissättning](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektspecifik](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Utan kod, webben](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Flera modeller tillgängliga |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Prissättning](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Snabbstart för SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Snabbstart för Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Måste ansöka i förväg om åtkomst](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Prissättning](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projektkonfiguration](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-prenumeration krävs; kontrollera modellens/verktygsavgifter, provperiodsbehörighet och kvoter |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Prissättning](https://huggingface.co/pricing) | [Åtkomsttoken](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat har ett begränsat modellutbud](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Körs på din enhet; maskinvara och/lagring krävs | Krävs inte | [Lokal CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Förhandsversion; offlineinferens efter nedladdningar, inte likvärdigt med moln-API |
| | | | | |

Följ anvisningarna nedan för att _konfigurera_ det här arkivet för användning med olika leverantörer. Uppgifter som kräver en viss leverantör har en av följande taggar i filnamnet:

- `aoai` kräver Azure OpenAI-slutpunkt, nyckel
- `oai` kräver OpenAI-slutpunkt, nyckel
- `hf` kräver Hugging Face-token
- `githubmodels` prefix från äldre filnamn; de här exemplen använder Microsoft Foundry Models. De flesta kräver en nyckel; det fristående Python-receptskriptet i Lesson 06 stöder även Entra ID.

Du kan konfigurera en, ingen eller alla leverantörer. Relaterade uppgifter ger helt enkelt ett fel om autentiseringsuppgifter saknas.

## Genomgång av modellens livscykel

Kontrollera före distributionen att den valda modellen finns kvar så länge du behöver den. **Inaktivering** kan hindra nya deltagare från att distribuera en modell även medan befintliga distributioner fortfarande fungerar; **avveckling** stoppar inferens. Den här genomgången kontrollerades den **11 december 2026** för en inlärningsperiod som slutar **11 juni 2027**.

Valen nedan bygger på för närvarande publicerad information, inte på ett löfte om att leverantörerna inte kommer med nya besked. Azure och direkta OpenAI har olika scheman. Kontrollera den exakta modellens **version**, värdtjänst, region och distributionstyp (hur Azure tillhandahåller och fakturerar din modell), i stället för att enbart förlita dig på modellnamnet.

| Exempelsökväg | Val eller befintlig begränsning | Resultat av genomgången |
| --- | --- | --- |
| Azure/Foundry-text, Responses API | `gpt-6-luna`, version `2026-09-22` | **Stöds inom livscykelfönstret enligt standardpolicy; begränsade kontroller av live-text godkända.** Dess verifierade GA-lansering den **22 september 2026** tillsammans med Azures policy på tolv månader ger en **policybaserad gräns för inaktivering den 22 september 2027**. Separat är planerad avveckling **11 mars 2028**, , vilket bekräftas av schemat och Models API. Båda datumen infaller efter granskningsgränsen; livscykeldatum validerar inte ett helt labb. Se omfattningen av snabbkontrollen nedan. |
| Temperaturövningar, lektion 04/06 | `gpt-6-luna` via Chat Completions | Ställ in `reasoning_effort="none"` och använd `max_completion_tokens`. Samplingskontrollerna är fortfarande en del av övningen; detta är ingen generell regel för alla resonemangsmodeller. |
| Direkt OpenAI-text, Responses API | `gpt-6-luna` | Aktiv utan något meddelat avstängningsdatum i det kontrollerade schemat; detta i sig **bekräftar inte sex månader utan inaktivering**. Direkt OpenAI `gpt-5-mini` stängs av den **11 december 2026**, till skillnad från Azures schema. |
| Azure-inbäddningar, inklusive lektion 20 | `text-embedding-3-small`, version `1` | För närvarande GA; planerad avveckling **9 februari 2028** stöder inferensperioden för prenumerationer som distribuerar medan de är berättigade. **Tillgänglighet för nya prenumerationer under hela inlärningsperioden är fortfarande obekräftad.** Ett senare avvecklingsdatum förlänger inte åtkomsten för nya kunder. Använd en distribution och samma dimensioner för dokument och frågor; återskapa alla lagrade vektorer och index när du byter modell. |
| Bildgenerering, lektion 09 | Python/TypeScript: `gpt-image-2.5-flare` via v1 Images API | **Blockerad för det strikta livscykelfönstret; endast offline-migrering.** Azures schema listar version `2026-09-09` och avveckling **9 september 2027**, medan API-referensen listar ögonblicksbild `2026-09-08`; dessa är inte utbytbara. Ingen Flare-post returnerades i den kontrollerade regionala katalogen för resursen. Direct OpenAI listar ögonblicksbild `gpt-image-2.5-flare-2026-09-08` utan något meddelat avstängningsdatum, men bildmodeller har endast minst tre månaders varsel före avveckling. Sökvägen för .NET SDK är fortfarande ovaliderad. |
| SFT-träning, lektion 18 | Befintlig `gpt-4.1-mini` övning | **Blockerad.** Direct OpenAI avslutar självbetjänad finjustering den **15 december 2026**. Azure anger att avveckling av träning inte sker före **14 april 2027** (befintliga kunder) och avveckling av finjusterade distributioner **14 oktober 2027**; det är olika garantier. En modell som endast stöder inferens ersätter inte SFT. |
| Mistral-generering, lektion 20 | Befintliga Mistral Small-/och Large-övningar | **Blockerad.** `mistral-small-2503` är inaktuell och avvecklas **15 februari 2027**. `Mistral-Large-3` är en förhandsversion utan publicerat avvecklingsdatum. Den föreslagna Small-ersättningen använder hanterad beräkning och är inte en verifierad direkt ersättning. |
| Meta-värdbaserad inferens, lektion 21 | Befintliga Llama 3.3/4-erbjudanden | **Blockerad.** Dessa värdbaserade erbjudanden avvecklas **3 februari 2027**. Att ersätta Meta med en annan utgivare skulle ändra lektionens mål. |
| Andra exempel från värdbaserad katalog | Phi-4-familjen; Cohere v3-inbäddningar | **Inte alternativ för den här perioden.** Värdbaserade Phi-4-erbjudanden avvecklas **17 januari 2027**; Cohere v3-inbäddningserbjudanden avvecklas **15 februari 2027**. Dessa datum gäller inte lokalt nedladdade vikter. |
| Nedladdade modeller/tokenizers, lektion 19 och lokala delar av 20/21 | Lokala vikter och tokenizer-filer | Avvecklingen av ett värdbaserat erbjudande **inte** avvecklar inte dessa nedladdningar. Kontrollera licens, maskinvara och lokal runtime separat; fortsatt tillgänglighet för nedladdning intygas inte här. |
| Foundry Local, diagnostik i lektion 19 | CLI `0.14.0`, cachad `Phi-4-mini-instruct-generic-cpu:5` | CLI- och OpenAI SDK-textförfrågningar gav svar som inte var tomma. **Godkännande av sex månaders support är fortfarande blockerat:** CLI:ns/REST API är en förhandsversion och dokumentationen tillåter brytande ändringar utan föregående meddelande. Detta visar dagens textsökväg, inte ett löfte om livscykeln eller validering av hela lektionen. |

Som jämförelse är Azure `gpt-5-mini` version `2025-08-07` för närvarande GA med
planerad avveckling av inferens **13 juli 2027**. Det datumet ligger efter granskningsgränsen,
men visar inte när inaktivering för nya kunder börjar. Direct OpenAI
meddelade inaktivering av `gpt-5-mini` / `gpt-5-mini-2025-08-07` den **11 juni 2026**
och anger avstängning den **11 december 2026**. De två schemana kan inte ersätta
varandra. OpenAI:s aktiva modeller för allmänt bruk har minst sex månaders
avvecklingsvarsel, med undantag för efterlevnad av säkerhetskrav/; detta är inget löfte
om att ingen inaktivering kommer att meddelas.

Den första skrivskyddade kontrollen hittade inga modelldistributioner. Efter separat godkännande
**klarade 7 text- och 4 inbäddningsförfrågningar** begränsade live-kontroller med tillfälliga
Azure `gpt-6-luna` och `text-embedding-3-small` distributioner. En **snabbkontroll** är ett
litet, tidsbegränsat test av utvalda beteenden, inte en fullständig körning av en lektion. Båda
tillfälliga distributionerna togs bort efter testningen.

Kontrollerna omfattade det nyckellösa receptet i Lesson 06, utvalda hjälpmetoder i Lesson 04
, jämförelsen av inbäddningar i Lesson 08 och små chatt-/funktions-API-tester.
De **inte** validerar alla sökvägar genom ett exempel, hela anteckningsböcker, TypeScript-
exempel eller hela kursen. Kontrollerna av notebook-hjälpfunktionerna använde en Entra ID-klient
som testköraren tillhandahöll, inte deras nyckelbaserade konfigurationsceller. Nyckelbaserade konfigurationer
är fortfarande inkompatibla med resurser där API-nycklar är inaktiverade, om de inte anpassas separat.
Håll uppgifter om riktiga konton, resurser och slutpunkter privata när du delar
resultat.

Använd [Foundrys avvecklingsschema](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [livscykelpolicy](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), och [Direct OpenAI-inaktiveringar](https://developers.openai.com/api/docs/deprecations) tillsammans. Azures standardpolicy inleder inaktivering efter 12 månader och avveckling efter 18 månader, med undantag som är specifika för utgivaren. Beräkna inte ett exakt inaktiveringsdatum från en modellversionssträng och anta inte att ett senare avvecklingsdatum förlänger åtkomsten för nya kunder.

För Azure Luna är [det officiella tillkännagivandet av GA-lanseringen](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) fastställer **22 september 2026** oberoende av versionssträngen. Om man lägger till policyns tolv månader får man **22 september 2027**. Detta är en policybaserad gräns, inte ett separat publicerat modellspecifikt inaktiveringsdatum. Håll det planerade avvecklingsdatumet **11 mars 2028** separat i stället för att räkna om det. Åtaganden enligt standardpolicy ger tillräckligt planeringsunderlag för den här granskningen; de undanröjer inte regionala kapacitetsbegränsningar eller exceptionell avveckling av säkerhetsskäl.

Azure definierar en befintlig kund på nivån **prenumeration och exakt modellversion** : prenumerationen måste ha distribuerat versionen tidigare. En ny prenumeration i samma klientorganisation får inte automatiskt åtkomst. Detta är viktigt för inbäddningar: distribution av den version som för närvarande är berättigad stöder fortsatt användning fram till planerad avveckling, men visar inte när en ny prenumeration för en framtida deltagare först kan distribuera den.

• **Kontrollera distributionen**: Granska `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` och varje SKU:s `deprecationDate` i [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). Läs [API-mappningen i den fullständiga livscykelpolicyn](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) definierar uttryckligen `GenerallyAvailable` som GA, `Deprecating` som inaktuell men fortfarande tillgänglig för befintliga kunder, och `Deprecated` som avvecklad. Läs status och datum tillsammans: `deprecation.inference` är gränsen för när inferens avvecklas, inte när inaktivering för nya kunder börjar. Jämför med det aktuella schemat och skilj mellan publicerade datum, policybaserade gränser och obekräftade datum.
• **Kontrollera förfrågan**: Bekräfta [stöd för Responses](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [parametrar för resonemang och sampling](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst), och [GPT-6-migreringsvägledningen](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)Använd inte `max_tokens` i stället för `max_output_tokens`.
• **Prova ett litet exempel**: Kontrollera representativa prompter, funktionsanrop, inbäddningar och bildutdata i din egen distribution innan du kör en hel lektion. Lokala syntax- eller simulerade förfrågningstester kan inte bevisa tjänstens tillgänglighet, svarskvalitet eller kostnad. Modellen [GPT-6 Luna-modellkortet](https://developers.openai.com/api/docs/models/gpt-6-luna) beskriver den som ett kostnadseffektivt alternativ; kontrollera leverantörens faktiska priser och kvoter.
• **Håll konfigurationen privat**: Lägg riktiga nycklar och slutpunkter endast i din ignorerade `.env`. Dela platshållare i källkod, skärmbilder och notebook-utdata. Kontrollera livscykeldatum på nytt före varje kurskörning och håll koll på leverantörsmeddelanden.

## Skapa `.env` fil

Vi utgår från att du redan har läst vägledningen ovan, registrerat dig hos den relevanta leverantören och skaffat de autentiseringsuppgifter (API_KEY eller den token)som krävs. För Azure OpenAI utgår vi dessutom från att du har en giltig distribution av en Azure OpenAI Service (slutpunkt) med minst en GPT-modell distribuerad för chat completion.

Nästa steg är att konfigurera dina **lokala miljövariabler** så här:

1. Leta efter en `.env.copy` fil i rotmappen som bör innehålla ungefär följande:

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

2. Kopiera den filen till `.env` med kommandot nedan. Den här filen _ignoreras av Git_, för att hålla hemligheter säkra.

   ```bash
   cp .env.copy .env
   ```

3. Fyll i värdena (genom att ersätta platshållarna på höger sida av `=`) enligt beskrivningen i nästa avsnitt.

4. (Alternativ) Om du använder GitHub Codespaces kan du spara miljövariabler som _Codespaces-hemligheter_ kopplade till det här kodförrådet. Då behöver du inte konfigurera en lokal .env-fil. **Observera dock att det här alternativet bara fungerar om du använder GitHub Codespaces.** Du måste fortfarande konfigurera .env-filen om du använder Docker Desktop i stället.

## Fyll i `.env` filen

Vi går snabbt igenom variabelnamnen för att förstå vad de står för:

| Variabel  | Beskrivning  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Det här är användarens åtkomsttoken som du konfigurerade i din profil |
| OPENAI_API_KEY | Det här är autentiseringsnyckeln för att använda tjänsten för andra slutpunkter än Azure OpenAI |
| OPENAI_IMAGE_MODEL | Valfri åsidosättning av bildmodell för det direkta OpenAI-skriptet; granska dess livscykel separat från Azure |
| AZURE_OPENAI_API_KEY | Det här är autentiseringsnyckeln för att använda tjänsten |
| AZURE_OPENAI_ENDPOINT | Det här är den distribuerade slutpunkten för en Azure OpenAI-resurs |
| AZURE_OPENAI_DEPLOYMENT | Det här är _textgenereringsmodellens_ slutpunkt för distribution |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Det här är _textinbäddningarnas_ slutpunkt för distribution |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Det här är den separata _bildgenererings_ distributionen som används av lektion 09 |
| AZURE_INFERENCE_ENDPOINT | Det här är basadressen för din Microsoft Foundry-resurs (t.ex. `https://<resource-name>.services.ai.azure.com`), används för Microsoft Foundry Models. Exemplen lägger till `/openai/v1/` till den |
| AZURE_INFERENCE_CREDENTIAL | Resursens API-nyckel för Microsoft Foundry-exempel med nyckelbaserad autentisering, endast där det är tillåtet |
| AZURE_INFERENCE_AUTH | Endast det fristående Python-exemplet i lektion 06 läser den här valfria växeln: `key` (standard) eller `entra`. Den ändrar inte andra anteckningsböcker eller appar. |
| AZURE_INFERENCE_CHAT_MODEL | Distributionsnamn för temperaturövningarna och det fristående receptskriptet i Python för lektion 06, som använder `gpt-6-luna` med resonemang inaktiverat |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Distributionsnamn för inbäddningar i lektion 20; använd samma modell för dokument och frågor |
| | |

Obs! Distributionsvariablerna för Azure OpenAI håller text-, inbäddnings- och bildmodeller åtskilda. Följ modell- och livscykelvägledningen för varje tilldelning när du anger dem; en textdistribution kan inte generera bilder.

## Konfigurera Azure OpenAI: från portalen

> **Obs:** Azure OpenAI Service ingår nu i [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resurser och distributioner visas fortfarande i Azure Portal, men den dagliga modellhanteringen (distributioner, lekplats och övervakning) sker nu i Foundry-portalen i stället för i det tidigare fristående ”Azure OpenAI Studio”.

Värdena för Azure OpenAI-slutpunkten och nyckeln finns i [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) så vi börjar där.

1. Gå till [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klicka på alternativet **Nycklar och slutpunkt** i sidofältet (till vänster).
1. Klicka på **Visa nycklar** – du bör se följande: KEY 1, KEY 2 och Endpoint.
1. Använd värdet KEY 1 för AZURE_OPENAI_API_KEY
1. Använd värdet Endpoint för AZURE_OPENAI_ENDPOINT

Nästa steg är att hämta slutpunkterna för de specifika modeller som vi har distribuerat.

1. Klicka på alternativet **Modelldistributioner** i sidofältet (till vänster) för Azure OpenAI-resursen.
1. På målsidan klickar du på **Gå till Microsoft Foundry-portalen** (eller **Hantera distributioner**, beroende på resurstyp)

Då kommer du till Microsoft Foundry-portalen, där vi hittar de övriga värdena enligt beskrivningen nedan.

## Konfigurera Azure OpenAI: från Microsoft Foundry-portalen

1. Gå till [Microsoft Foundry-portalen](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **från din resurs** enligt beskrivningen ovan.
1. Klicka på fliken **Distributioner** i (sidofältet till vänster) för att visa de modeller som för närvarande är distribuerade.
1. Om den modell du vill använda inte är distribuerad väljer du **Distribuera modell** för att distribuera den från [modellkatalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Du behöver en _textgenererings_ modell – använd **gpt-6-luna**, version **2026-09-22**, när du har slutfört livscykelkontrollerna ovan.
1. Du behöver en _textinbäddnings_ modell – vi rekommenderar **text-embedding-3-small**

Uppdatera nu miljövariablerna så att de motsvarar det _distributionsnamn_ som används. Det är vanligtvis samma namn som modellen, såvida du inte uttryckligen har ändrat det. Du kan till exempel ha:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Glöm inte att spara .env-filen när du är klar**. Nu kan du stänga filen och gå tillbaka till instruktionerna för att köra anteckningsboken.

## Konfigurera OpenAI: från profilen

Du hittar din OpenAI API-nyckel i ditt [OpenAI-konto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Om du inte har något konto kan du registrera dig och skapa en API-nyckel. När du har nyckeln kan du använda den för att fylla i `OPENAI_API_KEY` variabeln i `.env` filen.

## Konfigurera Hugging Face: från profilen

Du hittar din Hugging Face-token i profilen under [Åtkomsttoken](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Publicera eller dela inte token offentligt. Skapa i stället en ny token för det här projektet och kopiera den till `.env` filen under `HUGGING_FACE_API_KEY` variabeln. _Obs:_ Tekniskt sett är detta inte en API-nyckel, utan används för autentisering. Vi behåller ändå den namnkonventionen för konsekvensens skull.

## Konfigurera Microsoft Foundry Models: från portalen

> **Obs:** Microsoft Foundry Models erbjuder en modellkatalog med flera leverantörer. Användningen är inte nödvändigtvis kostnadsfri: kontrollera prenumerationsfakturering, modellpriser och kvoter. Befintliga kurs exempel använder standard-SDK:n för OpenAI via resursens `/openai/v1/` slutpunkt.

1. Gå till [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) och skapa (eller öppna) ett Foundry-projekt.
1. Bläddra i [modellkatalogen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) och distribuera `gpt-6-luna` version `2026-09-22` i en region och distributionstyp som stöds.
1. Kopiera **resursens bas-URL** för `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, utan `/models` eller `/api/projects/...`.
1. För ett exempel med nyckelbaserad autentisering hämtar du resursnyckeln endast om organisationen tillåter lokal/nyckelautentisering och anger `AZURE_INFERENCE_CREDENTIAL`. Om nycklar är inaktiverade använder du det nyckellösa exemplet nedan i stället för att ändra resursens säkerhetsinställningar. Exemplen lägger till `/openai/v1/`; varje modell behöver fortfarande en egen distribution och kompatibilitetskontroll.

### Lektion 06: nyckellös textgenerering

Det [fristående receptexemplet](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
stöder **Microsoft Entra ID**, som använder din inloggade identitet i stället för en
lagrad modellnyckel. Då kan receptövningen genomföras även med en resurs där nycklar
är inaktiverade. Andra `githubmodels-*` exempel kräver fortfarande de nycklar som anges i dokumentationen;
den här växeln flyttar dem inte automatiskt över till en annan autentiseringsmetod.

Använd en identitet med behörighet att anropa modellen, till exempel **Cognitive Services
OpenAI-användare** på lämplig resursnivå, och följ
[exemplet på en nyckellös begäran](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Logga in med `az login` vid behov och välj din prenumeration. En administratör
måste hantera eventuell saknad åtkomst; det här exemplet skapar inte roller, resurser eller
distributioner.

I kodförrådets ignorerade `.env`, anger du:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Det första värdet väljer autentiseringsmetod. Det andra är resursadressen, inte
projektadressen. Det tredje är ett **befintligt distributionsnamn**, som kan skilja sig
från modellnamnet i katalogen. `AZURE_INFERENCE_CREDENTIAL` Ignoreras i Entra-läge.

Skapa den separata Python-miljön för lektion 06 som beskrivs i den lokala installations
guiden och kör sedan de här kommandona från kodförrådets rotmapp:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Exemplet använder `AzureCliCredential` och en tokenleverantör som kan uppdatera token för
`https://cognitiveservices.azure.com/.default` omfånget. Det skickar en fakturerbar
Responses-begäran med en begränsad utdatalängd. Behåll det nyckelbaserade standardalternativet om
du använder en befintlig, tillåten nyckelkonfiguration. Ogiltiga autentiseringsalternativ ger
ett tydligt fel i stället för att automatiskt falla tillbaka på en annan identitet.

### Lektion 17: nyckellös agentkonfiguration

[Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) använder **projektets
slutpunkt**, inte resursens bas-URL ovan. Den kräver Python 3.12+ (eller .NET 8
SDK), en modelldistribution och en Entra-identitet med rollen **Foundry-användare** rollen
(tidigare **Azure AI-användare**) på
lämplig nivå. Att skapa resurser/och distributioner kräver ytterligare behörigheter.
Följ [snabbstartsguiden för Foundry-resurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Kör `az login`, välj din prenumeration och kopiera sedan lektion 17:s
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) till `.env` i den lektionens katalog:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Installera lektionens versionslåsta krav i stället för att lägga till Agent Framework i
kursens gemensamma miljö. Exemplen använder `AzureCliCredential` i Python och
`DefaultAzureCredential` i .NET. Konfigurera en hanterad
identitet uttryckligen för distribuerade program. Ingen modell-API-nyckel eller GitHub-autentiseringsuppgift behövs.

## Offline / Lokala leverantörer

Inferens på enheten innebär att modellen bearbetar prompten på din dator i stället
för att skicka den till en molnresurs. Det kan vara användbart för att utforska små
språkmodeller, men att installera en lokal körmiljö innebär inte att alla kursens
uppgifter är kompatibla med den.

Börja med [textdiagnostiken i lektion 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
på din vanliga dator. Foundry Local behöver internetåtkomst för att hämta modeller och
körningsprovidrar första gången. Dess [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
och [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
är fortfarande i förhandsversion; någon supportperiod på sex månader har inte fastställts.

| Kursmål | Status för Foundry Local i den här granskningen |
| --- | --- |
| Grundläggande textgenerering och en enkel prompt | Diagnostik av cachad Phi-text godkänd via CLI och OpenAI Chat Completions; endast valfri förhandsversionsväg. |
| Temperaturjämförelser i lektion 04/06 | Ett enstaka lokalt svar är inte en jämförelseövning eller en validering av modellkvalitet. Molnvägen för GPT-6-provtagning är fortfarande separat. |
| Inbäddningar och RAG i lektion 07/08/15/20 | Inte validerat lokalt. Kontrollera en faktisk inbäddningsmodell och återskapa alla lagrade vektorer; stöd för textgenerering räcker inte. |
| Bildgenerering/och redigering i lektion 09 | Ingen likvärdig lokal labbövning för bildgenerering har validerats. Bildinmatning till en visionsmodell är inte bildutmatning. |
| Funktionsverktyg och värdbaserade agenter i lektion 11/17 | Inte validerat lokalt. En katalog `supportsToolCalling` flagga bevisar inte att verktygsanrop fungerar. I den här granskningen hade `mistral-nemo-12b-instruct-generic-cpu:1` den flaggan, men Foundry Local returnerade ett serverfel när begäran innehöll ett funktionsverktyg. Ingen lokal verktygsslinga, värdbaserad tjänst eller test av tillståndshantering klarade sig. |
| SFT i lektion 18 | Tillhandahålls inte av den lokala textdiagnostiken; ersätt inte träning med inferens. |
| Mistral-generering i lektion 20 | Den nedladdade `mistral-nemo-12b-instruct-generic-cpu:1` varianten (på ungefär 7 GB) besvarade en kort prompt och en spansk översättningsprompt. Begäran om funktionsverktyg misslyckades. De här kontrollerna kan inte intyga att Large/Small-jämförelsen eller RAG-övningen fungerar. |
| Meta-verktyg/vision i lektion 21 | Ingen Meta/Llama-post fanns i den lokala katalog som kontrollerades. Vi hävdar inte att Foundry Local kan ersätta den. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) är en separat lokal
körmiljö som tas upp i lektion 19. Dess modellstöd och livscykel behöver egna
kontroller; den är inte en automatiskt godkänd reservlösning för blockerade Foundry-labbar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->