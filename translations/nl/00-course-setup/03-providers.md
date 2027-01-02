# Een LLM-provider kiezen en configureren 🔑

Opdrachten **kunnen** ook worden ingesteld voor gebruik met een of meer Large Language Model (LLM) implementaties via een ondersteunde serviceprovider zoals OpenAI, Azure of Hugging Face. Deze bieden een _gehost eindpunt_ (API) waartoe we programmatisch toegang hebben met de juiste inloggegevens (API-sleutel of token). In deze cursus bespreken we deze providers:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) met uiteenlopende modellen, waaronder de GPT-kernreeks.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) voor OpenAI-modellen met de nadruk op gebruik in ondernemingen
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) voor modellen van OpenAI, Meta, Mistral, Cohere, Microsoft en meer, met Microsoft Entra ID- of resource-API-sleutelauthenticatie, afhankelijk van wat het eindpunt ondersteunt
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) voor opensourcemodellen en inferentieservers
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) of [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) voor inferentie op het apparaat na de eerste downloads, met afzonderlijke controles voor model-/runtimeondersteuning

**Voor deze oefeningen heb je je eigen accounts nodig**. De opdrachten zijn optioneel. Je kunt dus op basis van je interesses een, alle of geen van de providers instellen. Enkele aanwijzingen voor het aanmelden:

| Aanmelden | Kosten | API-sleutel | Speelomgeving | Opmerkingen |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Prijzen](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Per project](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Zonder code, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Meerdere modellen beschikbaar |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Prijzen](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK-snelstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio-snelstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Toegang moet vooraf worden aangevraagd](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Prijzen](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Project instellen](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry-speelomgeving](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-abonnement vereist; controleer de model-/kosten, geschiktheid voor proefversies en quota |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Prijzen](https://huggingface.co/pricing) | [Toegangstokens](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat heeft een beperkt aantal modellen](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Draait op je apparaat; hardware en/opslagruimte vereist | Niet vereist | [Lokale CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Preview; offline inferentie na downloads, geen gelijke functionaliteit met cloud-API's |
| | | | | |

Volg de onderstaande aanwijzingen om _deze repository te_ configureren voor gebruik met verschillende providers. Opdrachten waarvoor een specifieke provider vereist is, bevatten een van deze tags in hun bestandsnaam:

- `aoai` - Azure OpenAI-eindpunt en -sleutel vereist
- `oai` - OpenAI-eindpunt en -sleutel vereist
- `hf` - Hugging Face-token vereist
- `githubmodels` - voorvoegsel uit een oude bestandsnaam; deze voorbeelden gebruiken Microsoft Foundry Models. Voor de meeste is een sleutel vereist; het zelfstandige Python-receptscript van les 06 ondersteunt ook Entra ID.

Je kunt een, geen of alle providers configureren. Bijbehorende opdrachten geven gewoon een foutmelding als inloggegevens ontbreken.

## Evaluatie van de modellevenscyclus

Controleer voordat je implementeert of het gekozen model beschikbaar blijft zolang je het nodig hebt. **Afschaffing** kan ervoor zorgen dat nieuwe cursisten een model niet meer kunnen implementeren, ook al werken bestaande implementaties nog; **buiten gebruik stellen** beëindigt inferentie. Deze evaluatie is uitgevoerd op **11 december 2026** voor een leerperiode die eindigt op **11 juni 2027**.

De onderstaande keuzes zijn gebaseerd op de momenteel gepubliceerde informatie en vormen geen belofte dat providers geen nieuwe aankondigingen zullen doen. Azure en rechtstreeks gebruik van OpenAI volgen verschillende schema's. Controleer de exacte model- **versie**, hostingservice, regio en implementatietype (de manier waarop Azure je model aanbiedt en factureert), en vertrouw niet alleen op de modelnaam.

| Voorbeeldpad | Keuze of bestaande beperking | Evaluatieresultaat |
| --- | --- | --- |
| Azure/Foundry-tekst, Responses-API | `gpt-6-luna`, versie `2026-09-22` | **Voldoet aan de levenscyclusperiode volgens het standaardbeleid; beperkte live tekstcontroles geslaagd.** De geverifieerde GA-lancering op **22 september 2026** en het beleid van Azure van twaalf maanden leveren een **op het beleid gebaseerde afschaffingsgrens op van 22 september 2027**. Afzonderlijk is de geplande buitengebruikstelling vastgesteld op **11 maart 2028**, zoals bevestigd door het schema en de Models API. Beide vallen na de einddatum van de evaluatie; levenscyclusdata valideren niet een volledige labomgeving. Zie hieronder de reikwijdte van de smokecheck. |
| Temperatuuroefeningen, lessen 04/06 | `gpt-6-luna` via Chat Completions | Stel `reasoning_effort="none"` in en gebruik `max_completion_tokens`. Samplinginstellingen blijven onderdeel van de oefening; dit is geen algemene regel voor alle redeneermodellen. |
| Rechtstreekse OpenAI-tekst, Responses-API | `gpt-6-luna` | Actief, zonder aangekondigde beëindiging in het gecontroleerde schema; dit **certificeert op zichzelf geen periode van zes maanden zonder afschaffing**. Rechtstreeks OpenAI `gpt-5-mini` wordt buiten gebruik gesteld op **11 december 2026**, anders dan volgens het schema van Azure. |
| Azure-embeddings, inclusief les 20 | `text-embedding-3-small`, versie `1` | Momenteel GA; geplande buitengebruikstelling op **9 februari 2028** ondersteunt het inferentietijdvak voor abonnementen die implementeren zolang ze daarvoor in aanmerking komen. **De beschikbaarheid voor nieuwe abonnementen gedurende de hele leerperiode is niet geverifieerd.** Een latere datum voor buitengebruikstelling verlengt de toegang voor nieuwe klanten niet. Gebruik één implementatie en overeenkomstige dimensies voor documenten en query's; bouw alle opgeslagen vectoren en indexen opnieuw op wanneer je van model verandert. |
| Afbeeldingen genereren, les 09 | Python/TypeScript: `gpt-image-2.5-flare` via de v1 Images API | **Voldoet niet aan de strikte levenscyclusperiode; alleen offline migratie mogelijk.** Het schema van Azure vermeldt versie `2026-09-09` en buitengebruikstelling op **9 september 2027**, terwijl de API-referentie snapshot vermeldt `2026-09-08`; deze zijn niet onderling uitwisselbaar. Er is geen Flare-vermelding gevonden in de regionale catalogus van de gecontroleerde resource. Rechtstreeks OpenAI vermeldt snapshot `gpt-image-2.5-flare-2026-09-08` zonder aangekondigde beëindiging, maar voor afbeeldingsmodellen geldt slechts een minimale aankondigingstermijn van drie maanden voor buitengebruikstelling. Het pad voor de .NET SDK is nog niet gevalideerd. |
| SFT-training, les 18 | Bestaande `gpt-4.1-mini` oefening | **Geblokkeerd.** De selfservice-finetuning van rechtstreeks OpenAI wordt beëindigd op **15 december 2026**. Azure vermeldt dat training niet eerder buiten gebruik wordt gesteld dan op **14 april 2027** (voor bestaande klanten) en dat finetunede implementaties buiten gebruik worden gesteld op **14 oktober 2027**; dit zijn verschillende garanties. Een model dat alleen voor inferentie wordt gebruikt, is geen vervanging voor SFT. |
| Mistral-generatie, les 20 | Bestaande oefeningen met Mistral Small/en Large | **Geblokkeerd.** `mistral-small-2503` is afgeschaft en wordt buiten gebruik gesteld op **15 februari 2027**. `Mistral-Large-3` is een preview zonder gepubliceerde datum voor buitengebruikstelling. De voorgestelde vervanging door Small maakt gebruik van beheerde rekenkracht en is geen geverifieerde directe vervanging. |
| Gehoste inferentie met Meta, les 21 | Bestaande aanbiedingen met Llama 3.3/en 4 | **Geblokkeerd.** Deze gehoste aanbiedingen worden buiten gebruik gesteld op **3 februari 2027**. Meta vervangen door een andere aanbieder zou het doel van de les veranderen. |
| Andere voorbeelden uit de gehoste catalogus | Phi-4-familie; Cohere v3-embeddings | **Geen alternatieven voor deze periode.** Gehoste Phi-4-aanbiedingen worden buiten gebruik gesteld op **17 januari 2027**; Cohere v3-embeddingaanbiedingen worden buiten gebruik gesteld op **15 februari 2027**. Deze datums gelden niet voor lokaal gedownloade gewichten. |
| Gedownloade modellen/tokenizers, les 19 en lokale onderdelen van les 20/21 | Lokale gewichten en tokenizerbestanden | De buitengebruikstelling van een gehost aanbod **maakt** deze downloads niet onbruikbaar. Controleer de licentie, hardware en lokale runtime afzonderlijk; de voortdurende beschikbaarheid van downloads is hier niet gecertificeerd. |
| Diagnose van Foundry Local, les 19 | CLI `0.14.0`, in cache opgeslagen `Phi-4-mini-instruct-generic-cpu:5` | CLI- en OpenAI SDK-tekstaanvragen leverden niet-lege antwoorden op. **Goedkeuring voor zes maanden ondersteuning blijft geblokkeerd:** De CLI/REST-API is een preview en de documentatie staat zonder kennisgeving wijzigingen toe die niet compatibel zijn. Dit is bewijs voor het huidige tekstpad, geen belofte over de levenscyclus en geen validatie van de volledige les. |

Ter vergelijking: Azure `gpt-5-mini` versie `2025-08-07` is momenteel GA, met een
geplande beëindiging van inferentie op **13 juli 2027**. Die datum valt na de einddatum,
maar geeft niet aan wanneer de afschaffing voor nieuwe klanten begint. Rechtstreeks OpenAI
heeft de afschaffing aangekondigd van `gpt-5-mini` / `gpt-5-mini-2025-08-07` op **11 juni 2026**
en vermeldt dat de service wordt beëindigd op **11 december 2026**. Het ene schema kan niet in de plaats komen
van het andere. Voor de actieve modellen voor algemeen gebruik van OpenAI geldt een minimale aankondigingstermijn van zes maanden voor
buitengebruikstelling, behoudens uitzonderingen wegens naleving en veiligheid; dit is geen belofte/dat afschaffing niet zal worden aangekondigd.
Bij de eerste controle, waarbij niets werd gewijzigd, werden geen modelimplementaties gevonden. Na afzonderlijke goedkeuring slaagden

7 tekst- en 4 embeddingaanvragen
**bij beperkte live controles met tijdelijke** Azure-
en `gpt-6-luna` implementaties. Een `text-embedding-3-small` smokecheck **is een kleine, tijdelijke test van geselecteerd gedrag, geen volledige uitvoering van een les. Beide** tijdelijke implementaties zijn na het testen verwijderd.
Bij deze controles zijn het sleutelvrije recept uit les 06, geselecteerde hulpfuncties uit les 04, de embeddingvergelijking uit les 08 en kleine API-tests voor chatfuncties uitgevoerd.
Deze controles bestreken de hulpfuncties uit les 04, de embeddingvergelijking uit les 08 en kleine API-tests voor chatfuncties.

Deze controles testten de sleutelvrije receptcode uit les 06, geselecteerde
hulpfuncties, de embeddingvergelijking uit les 08 en kleine chat-/API-tests voor functies.
Ze **valideren niet** alle paden binnen een voorbeeld, volledige notebooks, TypeScript-
voorbeelden of de hele cursus. Voor de controles van de notebookhulpfuncties is een Entra ID-client gebruikt
die door de testrunner is aangeleverd, niet de configuratiecellen met een sleutel. Configuraties met sleutels
blijven onverenigbaar met resources waarvoor API-sleutels zijn uitgeschakeld, tenzij ze afzonderlijk worden
aangepast. Houd echte account-, resource- en eindpuntgegevens privé wanneer je
resultaten deelt.

Gebruik samen het [schema voor buitengebruikstelling van Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [het levenscyclusbeleid](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), en de [afschaffingen van rechtstreeks OpenAI](https://developers.openai.com/api/docs/deprecations) . Het standaardbeleid van Azure begint met afschaffing na 12 maanden en buitengebruikstelling na 18 maanden, met uitzonderingen per uitgever. Bereken geen exacte afschaffingsdatum op basis van een modelversiestring en ga er niet van uit dat een uitgestelde datum voor buitengebruikstelling de toegang voor nieuwe klanten verlengt.

Voor Azure Luna [wordt in de officiële aankondiging van de GA-lancering](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) vastgesteld dat **22 september 2026** onafhankelijk is van de versiestring. Twaalf maanden bij de beleidsperiode optellen levert **22 september 2027**. op. Dit is een op beleid gebaseerde grens, geen afzonderlijk gepubliceerde modelspecifieke afschaffingsdatum. Houd de geplande datum voor buitengebruikstelling van **11 maart 2028** apart en bereken die niet opnieuw. De toezeggingen van het standaardbeleid bieden voldoende planningsinformatie voor deze evaluatie; ze nemen regionale capaciteitsbeperkingen of uitzonderlijke buitengebruikstellingen om veiligheidsredenen niet weg.

Azure definieert een bestaande klant op het niveau van het **abonnement en de exacte modelversie** : dat abonnement moet de versie eerder hebben geïmplementeerd. Een nieuw abonnement binnen dezelfde tenant erft de toegang niet. Dit is van belang voor embeddings: implementatie van de versie die momenteel in aanmerking komt, ondersteunt voortgezet gebruik tot de geplande buitengebruikstelling, maar zegt niet wanneer een nieuw abonnement van een toekomstige cursist de versie voor het eerst kan implementeren.

• **Controleer je implementatie**: Inspecteer `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` en de SKU van elk model via de `deprecationDate` in de [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). De [API-toewijzing in het volledige levenscyclusbeleid](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) definieert expliciet `GenerallyAvailable` als GA, `Deprecating` als afgeschaft maar nog beschikbaar voor bestaande klanten, en `Deprecated` als buiten gebruik gesteld. Bekijk de status en datums samen: `deprecation.inference` is de grens voor beëindiging van inferentie, niet het begin van de afschaffing voor nieuwe klanten. Vergelijk met het huidige schema en maak onderscheid tussen gepubliceerde datums, op beleid gebaseerde grenzen en datums die nog niet zijn vastgesteld.
• **Controleer de aanvraag**: Controleer [of Responses ondersteuning biedt voor](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [redenerings- en samplingparameters](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)en raadpleeg de [migratiehandleiding voor GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). In onze korte voorbeelden met een beperkt aantal tokens is redeneren uitgeschakeld, zodat het kleine budget zichtbare tekst kan opleveren. Vervang `max_tokens` niet `max_output_tokens`.
• **Probeer een klein voorbeeld**: Test representatieve prompts, functieaanroepen, embeddings en afbeeldingsuitvoer op je eigen implementatie voordat je een hele les uitvoert. Lokale syntaxis- of tests met gesimuleerde aanvragen kunnen de beschikbaarheid van de service, de kwaliteit van antwoorden of de kosten niet bewijzen. De [modelkaart voor GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) beschrijft het als een kostenefficiënte optie; controleer de werkelijke prijzen en quota van je provider.
• **Houd configuratie privé**: Plaats echte sleutels en eindpunten alleen in je genegeerde `.env`. Gebruik plaatsaanduidingen in broncode, schermafbeeldingen en notebookuitvoer. Controleer de levenscyclusdatums opnieuw vóór elke uitvoering van de cursus en houd aankondigingen van providers in de gaten.

## Maak `.env` bestand

We gaan ervan uit dat je de bovenstaande richtlijnen al hebt gelezen, je hebt aangemeld bij de relevante provider en de vereiste verificatiegegevens hebt verkregen (API_KEY of token). In het geval van Azure OpenAI gaan we er ook van uit dat je een geldige implementatie van een Azure OpenAI Service hebt (endpoint) met ten minste één GPT-model dat is geïmplementeerd voor chatvoltooiing.

De volgende stap is het configureren van je **lokale omgevingsvariabelen** als volgt:

1. Zoek in de hoofdmap naar een `.env.copy` bestand dat ongeveer de volgende inhoud moet hebben:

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

2. Kopieer dat bestand naar `.env` met de onderstaande opdracht. Dit bestand wordt _door git genegeerd_, om geheimen veilig te houden.

   ```bash
   cp .env.copy .env
   ```

3. Vul de waarden in (vervang de tijdelijke aanduidingen aan de rechterkant van `=`) zoals beschreven in de volgende sectie.

4. (Optie) Als je GitHub Codespaces gebruikt, kun je omgevingsvariabelen opslaan als _Codespaces-geheimen_ die aan deze repository zijn gekoppeld. In dat geval hoef je geen lokaal .env-bestand in te stellen. **Houd er echter rekening mee dat deze optie alleen werkt als je GitHub Codespaces gebruikt.** Als je in plaats daarvan Docker Desktop gebruikt, moet je nog steeds het .env-bestand instellen.

## Vul het `.env` bestand in

Laten we de namen van de variabelen kort bekijken om te begrijpen waar ze voor staan:

| Variabele  | Beschrijving  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Dit is het toegangstoken voor gebruikers dat je in je profiel hebt ingesteld |
| OPENAI_API_KEY | Dit is de autorisatiesleutel voor het gebruik van de service voor andere eindpunten dan Azure OpenAI |
| OPENAI_IMAGE_MODEL | Optionele overschrijving van de afbeeldingsnapshot voor het rechtstreekse OpenAI-script; bekijk de levenscyclus ervan los van Azure |
| AZURE_OPENAI_API_KEY | Dit is de autorisatiesleutel voor het gebruik van die service |
| AZURE_OPENAI_ENDPOINT | Dit is het geïmplementeerde eindpunt voor een Azure OpenAI-resource |
| AZURE_OPENAI_DEPLOYMENT | Dit is het _tekstgeneratie_ implementatie-eindpunt voor het model |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Dit is het _tekstinsluitingen_ implementatie-eindpunt voor het model |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Dit is de afzonderlijke _afbeeldingsgeneratie_ implementatienaam die door les 09 wordt gebruikt |
| AZURE_INFERENCE_ENDPOINT | Dit is het basiseindpunt van je Microsoft Foundry-resource (bijv. `https://<resource-name>.services.ai.azure.com`), gebruikt voor Microsoft Foundry Models. De voorbeelden voegen `/openai/v1/` eraan toe |
| AZURE_INFERENCE_CREDENTIAL | Resource-API-sleutel voor op sleutels gebaseerde Microsoft Foundry-voorbeelden, alleen waar toegestaan |
| AZURE_INFERENCE_AUTH | Alleen het zelfstandige Python-voorbeeld van les 06 leest deze optionele instelling: `key` (standaard) of `entra`. Dit heeft geen invloed op andere notebooks of apps. |
| AZURE_INFERENCE_CHAT_MODEL | Implementatienaam voor temperatuuroefeningen en het zelfstandige receptscript van les 06, dat `gpt-6-luna` gebruikt met redeneren uitgeschakeld |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Implementatienaam voor embeddings in les 20; gebruik hetzelfde model voor documenten en zoekopdrachten |
| | |

Opmerking: De implementatievariabelen van Azure OpenAI houden tekst-, embeddings- en afbeeldingsmodellen gescheiden. Volg bij het instellen ervan de richtlijnen voor het model en de levenscyclus van elke opdracht; een tekstimplementatie kan geen afbeeldingen genereren.

## Azure OpenAI configureren: vanuit de portal

> **Opmerking:** Azure OpenAI Service maakt nu deel uit van [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resources en implementaties zijn nog steeds zichtbaar in de Azure-portal, maar het dagelijkse modelbeheer (implementaties, playground, bewaking) vindt nu plaats in de Foundry-portal in plaats van in de oude zelfstandige "Azure OpenAI Studio".

De eindpunt- en sleutelwaarden van Azure OpenAI vind je in de [Azure-portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) dus beginnen we daar.

1. Ga naar de [Azure-portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klik op de optie **Sleutels en eindpunt** in de zijbalk (aan de linkerkant).
1. Klik op **Sleutels weergeven** - je zou het volgende moeten zien: SLEUTEL 1, SLEUTEL 2 en Eindpunt.
1. Gebruik de waarde van SLEUTEL 1 voor AZURE_OPENAI_API_KEY
1. Gebruik de waarde van Eindpunt voor AZURE_OPENAI_ENDPOINT

Vervolgens hebben we de eindpunten nodig voor de specifieke modellen die we hebben geïmplementeerd.

1. Klik op de optie **Modelimplementaties** in de zijbalk (aan de linkerkant) voor de Azure OpenAI-resource.
1. Klik op de bestemmingspagina op **Naar de Microsoft Foundry-portal gaan** (of **Implementaties beheren**, afhankelijk van het type resource)

Hiermee ga je naar de Microsoft Foundry-portal, waar we de overige waarden vinden, zoals hieronder beschreven.

## Azure OpenAI configureren: vanuit de Microsoft Foundry-portal

1. Navigeer naar de [Microsoft Foundry-portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **vanuit je resource** zoals hierboven beschreven.
1. Klik op het tabblad **Implementaties** tabblad (in de zijbalk links) om de momenteel geïmplementeerde modellen te bekijken.
1. Als het gewenste model niet is geïmplementeerd, gebruik je **Model implementeren** om het te implementeren vanuit de [modelcatalogus](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Je hebt een _tekstgeneratie-_ model nodig - gebruik **gpt-6-luna**, versie **2026-09-22**, nadat je de bovenstaande levenscycluscontroles hebt uitgevoerd.
1. Je hebt een _tekstinsluitings-_ model nodig - we raden aan **text-embedding-3-small**

Werk nu de omgevingsvariabelen bij met de _implementatienaam_ die is gebruikt. Deze is doorgaans hetzelfde als de modelnaam, tenzij je die expliciet hebt gewijzigd. Je zou bijvoorbeeld het volgende kunnen hebben:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Vergeet niet het .env-bestand op te slaan wanneer je klaar bent**. Je kunt het bestand nu sluiten en teruggaan naar de instructies voor het uitvoeren van het notebook.

## OpenAI configureren: vanuit het profiel

Je OpenAI API-sleutel vind je in je [OpenAI-account](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Als je er geen hebt, kun je een account aanmaken en een API-sleutel genereren. Zodra je de sleutel hebt, kun je die gebruiken om de `OPENAI_API_KEY` variabele in het `.env` bestand in te vullen.

## Hugging Face configureren: vanuit het profiel

Je Hugging Face-token vind je in je profiel onder [Toegangstokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Plaats of deel deze niet openbaar. Maak in plaats daarvan een nieuw token aan voor dit project en kopieer dat naar het `.env` bestand onder de `HUGGING_FACE_API_KEY` variabele. _Opmerking:_ Technisch gezien is dit geen API-sleutel, maar wordt deze wel gebruikt voor verificatie. Daarom houden we voor de consistentie dezelfde naamgevingsconventie aan.

## Microsoft Foundry Models configureren: vanuit de portal

> **Opmerking:** Microsoft Foundry Models biedt een modelcatalogus met meerdere providers. Gebruik is niet noodzakelijkerwijs gratis: controleer de facturering van je abonnement, modelprijzen en quota. De bestaande cursusvoorbeelden gebruiken de standaard OpenAI-SDK via het `/openai/v1/` eindpunt van een resource.

1. Ga naar [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) en maak (of open) een Foundry-project.
1. Blader door de [modelcatalogus](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) en implementeer `gpt-6-luna` versie `2026-09-22` in een ondersteunde regio en met een ondersteund implementatietype.
1. Kopieer de **basis-URL van de resource** voor `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, zonder `/models` of `/api/projects/...`.
1. Vraag voor een voorbeeld met sleutelauthenticatie alleen de resourcesleutel op als je organisatie lokale/sleutelauthenticatie toestaat, en stel `AZURE_INFERENCE_CREDENTIAL`in. Als sleutels zijn uitgeschakeld, gebruik dan het sleutelloze voorbeeld hieronder in plaats van de beveiligingsinstellingen van de resource te wijzigen. De voorbeelden voegen `/openai/v1/`toe; elk model heeft nog steeds een eigen implementatie en compatibiliteitscontrole nodig.

### Les 06: sleutelloze tekstgeneratie

Het [zelfstandige receptvoorbeeld](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
ondersteunt **Microsoft Entra ID**, waarbij je aangemelde identiteit wordt gebruikt in plaats van een
opgeslagen modelsleutel. Zo blijft de receptoefening bruikbaar voor een resource waarop sleutels
zijn uitgeschakeld. Voor andere `githubmodels-*` voorbeelden zijn nog steeds de gedocumenteerde sleutels vereist;
deze instelling migreert ze niet ongemerkt.

Gebruik een identiteit met toestemming om het model aan te roepen, zoals **Cognitive Services
OpenAI-gebruiker** op het juiste bereik van de resource, en volg het
[voorbeeld van een sleutelloos verzoek](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Meld je indien nodig aan met `az login` en selecteer je abonnement. Een beheerder
moet ontbrekende toegang regelen; dit voorbeeld maakt geen rollen, resources of
implementaties aan.

Stel in het genegeerde `.env`bestand in de repository het volgende in:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

De eerste waarde selecteert de verificatiemethode. De tweede is het resourceadres, niet
het projectadres. De derde is een naam van een **bestaande implementatie**, die kan verschillen
van de modelnaam in de catalogus. `AZURE_INFERENCE_CREDENTIAL` wordt genegeerd in de Entra-modus.

Maak de afzonderlijke Python-omgeving voor les 06 aan zoals beschreven in de lokale installatie-
handleiding en voer vervolgens deze opdrachten uit vanuit de hoofdmap van de repository:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Het voorbeeld gebruikt `AzureCliCredential` en een vernieuwbare tokenprovider voor het
`https://cognitiveservices.azure.com/.default` bereik. Het verstuurt één factureerbaar
Responses-verzoek met een begrensd uitvoerbudget. Gebruik de standaardinstelling met sleutels als je een bestaande, toegestane sleutelconfiguratie gebruikt. Ongeldige verificatiekeuzes mislukken
expliciet in plaats van terug te vallen op een andere identiteit.
Les 17: sleutelloze agentconfiguratie

### Les 17: sleutelloze agentconfiguratie

[Les 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) gebruikt het **project
eindpunt**, en niet de basis-URL van de resource hierboven. Python 3.12+ is vereist (of de .NET 8
SDK), een modelimplementatie en een Entra-identiteit met de rol **Foundry-gebruiker** rol
(eerder **Azure AI-gebruiker**) op het
juiste bereik. Voor het maken van resources en/implementaties zijn aanvullende machtigingen vereist.
Volg de [snelstartgids voor Foundry-resources](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Voer `az login`uit, selecteer je abonnement en kopieer vervolgens de
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) van les 17 naar `.env` in de map van die les:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Installeer de vastgezette vereisten van de les in plaats van Agent Framework toe te voegen aan de
cursusbrede omgeving. De voorbeelden gebruiken `AzureCliCredential` in Python en
`DefaultAzureCredential` in .NET. Configureer voor geïmplementeerde toepassingen expliciet een beheerde
identiteit. Er is geen modelsleutel of GitHub-verificatiegegeven nodig.

## Offline / lokale providers

Bij inferentie op het apparaat verwerkt het model de prompt op je computer, in plaats
van deze naar een cloudresource te sturen. Dit kan handig zijn om kleine
taalmodellen te verkennen, maar de installatie van een lokale runtime maakt niet elke cursus-
opdracht ermee compatibel.

Begin met de [tekstd diagnose van les 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
op je eigen computer. Foundry Local heeft internettoegang nodig om in eerste instantie modellen en
uitvoeringsproviders te downloaden. De [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
en [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
zijn nog in preview; er is geen ondersteuningsperiode van zes maanden vastgesteld.

| Cursusdoelstelling | Status van Foundry Local in deze beoordeling |
| --- | --- |
| Basis-tekstgeneratie en een eenvoudige prompt | De gecachte Phi-tekstd diagnose slaagde via CLI en OpenAI Chat Completions; alleen een optioneel preview-traject. |
| Temperatuurvergelijkingen in lessen 04/06 | Eén lokale respons is geen vergelijkende oefening of validatie van de modelkwaliteit. Het cloudtraject voor GPT-6-sampling blijft afzonderlijk. |
| Embeddings en RAG in lessen 07/08/15/20 | Lokaal niet gevalideerd. Controleer een echt embeddingmodel en genereer alle opgeslagen vectoren opnieuw; ondersteuning voor tekstgeneratie is niet voldoende. |
| Afbeeldingsgeneratie/bewerking in les 09 | Er is geen gelijkwaardige lokale lab voor afbeeldingsgeneratie gevalideerd. Afbeeldingsinvoer voor een visiemodel is geen afbeeldingsuitvoer. |
| Functietools en gehoste agents in lessen 11/17 | Lokaal niet gevalideerd. Een catalogus- `supportsToolCalling` vlag bewijst niet dat toolaanroepen werken. In deze beoordeling had `mistral-nemo-12b-instruct-generic-cpu:1` deze vlag, maar gaf Foundry Local een serverfout toen het verzoek een functietool aanbood. Er is geen lokale toolcyclus, gehoste service of test van statusbeheer geslaagd. |
| SFT in les 18 | Niet geleverd door de lokale tekstd diagnose; vervang training niet door inferentie. |
| Mistral-generatie in les 20 | De gedownloade `mistral-nemo-12b-instruct-generic-cpu:1` variant (van ongeveer 7 GB) beantwoordde één korte prompt en één Spaanse vertaalopdracht. Het verzoek met functietools mislukte. Deze controles kunnen de Large-/Small-vergelijking of RAG-oefening niet certificeren. |
| Meta-tools/visie in les 21 | Er is geen Meta-/Llama-vermelding gevonden in de gecontroleerde lokale catalogus. Er wordt geen vervanging door Foundry Local geclaimd. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) is een afzonderlijke lokale
runtime die in les 19 wordt besproken. De modelondersteuning en levenscyclus ervan moeten afzonderlijk worden
gecontroleerd; het is geen automatisch goedgekeurd alternatief voor geblokkeerde Foundry-labs.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->