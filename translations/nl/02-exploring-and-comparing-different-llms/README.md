# Verschillende LLM's verkennen en vergelijken

[![Verschillende LLM's verkennen en vergelijken](../../../translated_images/nl/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Klik op de afbeelding hierboven om de video van deze les te bekijken_

In de vorige les hebben we gezien hoe generatieve AI het technologielandschap verandert en hoe grote taalmodellen (LLM's) werken en hoe een bedrijf — zoals onze startup — ze kan inzetten voor eigen toepassingen en kan groeien! In dit hoofdstuk vergelijken we verschillende soorten grote taalmodellen (LLM's) om inzicht te krijgen in hun voor- en nadelen.

De volgende stap in de ontwikkeling van onze startup is het verkennen van het huidige landschap van LLM's en bepalen welke geschikt zijn voor onze toepassing.

## Inleiding

In deze les behandelen we:

- Verschillende soorten LLM's in het huidige landschap.
- Verschillende modellen testen, verfijnen en vergelijken voor je toepassing in Azure.
- Een LLM implementeren.

## Leerdoelen

Na afloop van deze les kun je:

- Het juiste model voor je toepassing selecteren.
- Begrijpen hoe je de prestaties van je model test, verfijnt en verbetert.
- Weten hoe bedrijven modellen implementeren.

## Verschillende soorten LLM's begrijpen

LLM's kunnen op basis van hun architectuur, trainingsgegevens en toepassing op verschillende manieren worden ingedeeld. Als we deze verschillen begrijpen, kan onze startup het juiste model voor het betreffende scenario kiezen en begrijpen hoe de prestaties getest, verfijnd en verbeterd kunnen worden.

Er zijn veel verschillende soorten LLM-modellen. Welk model je kiest, hangt onder andere af van waarvoor je het wilt gebruiken, je gegevens en hoeveel je ervoor wilt betalen.

Afhankelijk van of je de modellen wilt gebruiken voor tekst, audio, video, beeldgeneratie enzovoort, kies je mogelijk voor een ander type model.

- **Audio- en spraakherkenning**. Modellen in de stijl van Whisper zijn nog steeds bruikbare algemene modellen voor spraakherkenning, maar voor productie zijn er nu ook nieuwere spraak-naar-tekstmodellen, zoals `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, en varianten voor sprekerherkenning. Beoordeel voor jouw scenario de taalondersteuning, sprekerherkenning, realtimeondersteuning, latentie en kosten. Lees meer in de [documentatie over spraak-naar-tekst van OpenAI](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Beeldgeneratie**. DALL-E en Midjourney zijn bekende opties voor beeldgeneratie, maar de huidige beeld-API's van OpenAI zijn gericht op GPT Image-modellen, zoals `gpt-image-2`, terwijl Stable Diffusion, Imagen, Flux en andere modelfamilies ook veelgebruikte opties zijn. Vergelijk hoe goed prompts worden gevolgd, de ondersteuning voor bewerking, stijlcontrole, veiligheidseisen en licenties. Lees meer in de [handleiding voor beeldgeneratie van OpenAI](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) en hoofdstuk 9 van dit lesprogramma.

- **Tekstgeneratie**. Tekstmodellen omvatten tegenwoordig geavanceerde modellen, redeneermodellen, kleinere modellen met lage latentie en modellen met open gewichten. Voorbeelden zijn de huidige OpenAI GPT-5.x-modellen, Anthropic Claude 4.x-modellen, Google Gemini 3.x-modellen, Meta Llama 4-modellen en Mistral-modellen. Kies niet alleen op basis van de releasedatum of prijs; vergelijk de kwaliteit voor je taak, latentie, contextvenster, toolgebruik, veiligheidsgedrag, regionale beschikbaarheid en totale kosten. De [modelcatalogus van Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) is een goede plek om modellen te vergelijken die beschikbaar zijn in Azure.

- **Multimodaliteit**. Veel huidige modellen kunnen meer dan alleen tekst verwerken. Sommige accepteren beeld-, audio- of video-invoer; sommige kunnen tools aanroepen; en gespecialiseerde modellen kunnen beelden, audio of video genereren. Zo ondersteunen huidige OpenAI-modellen tekst- en beeldinvoer, kunnen Gemini-modellen afhankelijk van de variant tekst, code, beeld, audio en video als invoer ondersteunen, en zijn Llama 4 Scout en Maverick multimodale modellen met open gewichten. Controleer altijd de modelkaart voor de ondersteunde invoer- en uitvoermodaliteiten voordat je er een workflow omheen bouwt.

Als je een model selecteert, krijg je bepaalde basismogelijkheden, maar die zijn mogelijk niet voldoende. Vaak beschikt een bedrijf over eigen gegevens die je op de een of andere manier aan de LLM moet meegeven. Er zijn verschillende manieren om dat aan te pakken; daarover lees je meer in de volgende onderdelen.

### Foundation Models versus LLM's

De term Foundation Model werd [bedacht door onderzoekers van Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) en gedefinieerd als een AI-model dat aan bepaalde criteria voldoet, zoals:

- **Ze zijn getraind met ongesuperviseerd of zelfgesuperviseerd leren**, wat betekent dat ze zijn getraind op ongelabelde multimodale gegevens en dat er voor het trainingsproces geen menselijke annotatie of labeling van gegevens nodig is.
- **Het zijn zeer grote modellen**, die zijn gebaseerd op zeer diepe neurale netwerken, getraind met miljarden parameters.
- **Ze zijn doorgaans bedoeld als ‘fundament’ voor andere modellen**, wat betekent dat ze als uitgangspunt kunnen dienen voor andere modellen die erop worden gebouwd, bijvoorbeeld door middel van fine-tuning.

![Foundation Models versus LLM's](../../../translated_images/nl/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Afbeeldingsbron: [Essentiële gids voor Foundation Models en grote taalmodellen | door Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Laten we ChatGPT als historisch voorbeeld nemen om dit onderscheid verder te verduidelijken. Vroege versies van ChatGPT gebruikten GPT-3.5 als Foundation Model. OpenAI gebruikte vervolgens chatgerichte gegevens en afstemmingstechnieken om een aangepaste versie te maken die beter presteerde in gesprekssituaties, zoals chatbots. Moderne AI-diensten schakelen vaak tussen verschillende modelvarianten. De naam van de dienst en de naam van het onderliggende model zijn dus niet altijd hetzelfde.

![Foundation Model](../../../translated_images/nl/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Afbeeldingsbron: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modellen met open gewichten/versus open-sourcemodellen en propriëtaire modellen

Een andere manier om LLM's in te delen, is op basis van de vraag of ze open gewichten, open source of propriëtair zijn.

Open-sourcemodellen en modellen met open gewichten maken modelartefacten beschikbaar voor inspectie, download of aanpassing, maar de licenties ervan verschillen. Sommige zijn volledig opensource, terwijl andere modellen met open gewichten gebruiksbeperkingen hebben. Ze kunnen nuttig zijn wanneer een bedrijf meer controle nodig heeft over de implementatie, gegevenslocatie, kosten of aanpassingen. Teams moeten echter nog steeds de licentievoorwaarden, serveerkosten, het onderhoud, beveiligingsupdates en de evaluatiekwaliteit beoordelen voordat ze de modellen in productie gebruiken. Voorbeelden zijn [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), bepaalde [Mistral-modellen](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst)en veel modellen die worden gehost op [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Propriëtaire modellen zijn eigendom van een aanbieder en worden door die aanbieder gehost. Deze modellen zijn vaak geoptimaliseerd voor beheerd productiegebruik en kunnen sterke ondersteuning, veiligheidssystemen, toolintegratie en schaalbaarheid bieden. Klanten kunnen de modelgewichten doorgaans echter niet inspecteren of aanpassen en moeten de voorwaarden van de aanbieder beoordelen met betrekking tot privacy, gegevensbewaring, naleving en acceptabel gebruik. Voorbeelden zijn [OpenAI-modellen](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst)en [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Embeddings versus beeldgeneratie versus tekst- en codegeneratie

LLM's kunnen ook worden ingedeeld op basis van de uitvoer die ze genereren.

Embeddings zijn een soort modellen die tekst kunnen omzetten in een numerieke vorm, een embedding genoemd, die de invoertekst numeriek weergeeft. Embeddings maken het voor machines eenvoudiger om relaties tussen woorden of zinnen te begrijpen en kunnen als invoer dienen voor andere modellen, zoals classificatie- of clusteringsmodellen die beter presteren met numerieke gegevens. Embeddingmodellen worden vaak gebruikt voor transfer learning: een model wordt dan gebouwd voor een surrogaattaak waarvoor veel gegevens beschikbaar zijn, waarna de modelgewichten van de (embeddings) opnieuw worden gebruikt voor andere vervolgtoepassingen. Een voorbeeld van deze categorie is [OpenAI-embeddings](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/nl/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Beeldgeneratiemodellen zijn modellen die beelden genereren. Ze worden vaak gebruikt voor beeldbewerking, beeldsynthese en beeldvertaling. Beeldgeneratiemodellen worden vaak getraind op grote beelddatasets, zoals [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), en kunnen worden gebruikt om nieuwe beelden te genereren of bestaande beelden te bewerken met technieken als inpainting, superresolutie en inkleuring. Voorbeelden zijn [GPT Image-modellen](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [Stable Diffusion-modellen](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst)en Imagen-modellen.

![Beeldgeneratie](../../../translated_images/nl/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Tekst- en codegeneratiemodellen zijn modellen die tekst of code genereren. Ze worden vaak gebruikt voor tek samen te vatten, te vertalen en vragen te beantwoorden. Tekstgeneratiemodellen worden vaak getraind op grote tekstdatasets, zoals [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), en kunnen worden gebruikt om nieuwe tekst te genereren of vragen te beantwoorden. Codegeneratiemodellen, zoals [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), worden vaak getraind op grote codedatasets, zoals GitHub, en kunnen worden gebruikt om nieuwe code te genereren of fouten in bestaande code te herstellen.

![Tekst- en codegeneratie](../../../translated_images/nl/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-decoder versus alleen decoder

Laten we een vergelijking gebruiken om de verschillende soorten LLM-architecturen te bespreken.

Stel dat je manager je de opdracht geeft een quiz voor de studenten te schrijven. Je hebt twee collega's: de ene houdt toezicht op het maken van de inhoud en de andere op het nakijken ervan.

De maker van de inhoud is als een model met alleen een decoder: die kan het onderwerp bekijken, zien wat je al hebt geschreven en vervolgens op basis van die context verder inhoud genereren. Deze modellen zijn erg goed in het schrijven van boeiende en informatieve inhoud, maar zijn niet altijd de beste keuze als de taak alleen bestaat uit informatie classificeren, ophalen of coderen. Voorbeelden van modelfamilies met alleen een decoder zijn GPT- en Llama-modellen.

De beoordelaar is als een model met alleen een encoder: die bekijkt de geschreven cursus en de antwoorden, merkt de onderlinge verbanden op en begrijpt de context, maar is niet goed in het genereren van inhoud. BERT is een voorbeeld van een model met alleen een encoder.

Stel dat we ook iemand hebben die zowel de quiz kan maken als beoordelen; dat is een encoder-decoder-model. BART en T5 zijn voorbeelden hiervan.

### Dienst versus model

Laten we het nu hebben over het verschil tussen een dienst en een model. Een dienst is een product dat wordt aangeboden door een cloudserviceprovider en vaak bestaat uit een combinatie van modellen, gegevens en andere componenten. Een model is het kernonderdeel van een dienst en is vaak een Foundation Model, zoals een LLM.

Diensten zijn vaak geoptimaliseerd voor productiegebruik en zijn dankzij een grafische gebruikersinterface vaak eenvoudiger te gebruiken dan modellen. Diensten zijn echter niet altijd gratis en kunnen een abonnement of betaling vereisen. In ruil daarvoor maak je gebruik van de apparatuur en middelen van de eigenaar van de dienst, kun je uitgaven optimaliseren en eenvoudig opschalen. Een voorbeeld van een dienst is [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), dat een tariefplan op basis van gebruik aanbiedt. Gebruikers betalen dan evenredig aan het gebruik van de dienst. Azure OpenAI Service biedt daarnaast beveiliging op enterprise-niveau en een verantwoord-AI-framework bovenop de mogelijkheden van de modellen.

Modellen zijn artefacten van neurale netwerken: parameters, gewichten, architectuur, tokenizer en ondersteunende configuratie. Om een model lokaal of in een privéomgeving uit te voeren, heb je geschikte hardware, een serveerinfrastructuur, monitoring en een compatibele/licentie voor open-source- of open-weightsoftware, of een commerciële licentie, nodig. Modellen met open gewichten, zoals Llama 4- of Mistral-modellen, kunnen zelf worden gehost, maar vereisen nog steeds rekenkracht en operationele expertise.

## Verschillende modellen testen en verfijnen om inzicht te krijgen in de prestaties op Azure

Nadat ons team het huidige landschap van LLM's heeft verkend en geschikte kandidaten voor de betreffende scenario's heeft gevonden, is de volgende stap om ze te testen met de eigen gegevens en werklast. Dit is een iteratief proces dat bestaat uit experimenten en metingen.
De meeste modellen die we in de vorige paragrafen hebben genoemd (OpenAI-modellen, modellen met open gewichten zoals Llama 4 en Mistral, en Hugging Face-modellen) zijn beschikbaar in [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), voorheen Azure AI Studio/Azure AI Foundry is een uniform Azure-platform voor het bouwen van AI-apps en agents. Het helpt ontwikkelaars de volledige levenscyclus te beheren, van experimenteren en evalueren tot implementatie, monitoring en governance. Met de modelcatalogus in Microsoft Foundry kan de gebruiker:

- Het gewenste Foundation Model in de catalogus vinden, waaronder modellen die door Azure worden aangeboden en modellen van partners en communityaanbieders. Gebruikers kunnen filteren op taak, aanbieder, licentie, implementatieoptie of naam.

![Modelcatalogus](../../../translated_images/nl/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- De modelkaart bekijken, met een gedetailleerde beschrijving van het beoogde gebruik en de trainingsgegevens, codevoorbeelden en evaluatieresultaten uit de interne evaluatiebibliotheek.

![Modelkaart](../../../translated_images/nl/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Benchmarks van modellen en datasets die in de sector beschikbaar zijn vergelijken om te bepalen welk model geschikt is voor het bedrijfsscenario, via het deelvenster [Modelbenchmarks](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) .

![Modelbenchmarks](../../../translated_images/nl/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Ondersteunde modellen verfijnen met aangepaste trainingsgegevens om de modelprestaties voor een specifieke werklast te verbeteren, met behulp van de mogelijkheden van Microsoft Foundry voor experimenten en tracking.

![Model fine-tunen](../../../translated_images/nl/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Het oorspronkelijke vooraf getrainde model of de verfijnde versie implementeren op een extern realtime-inferentie-eindpunt, met behulp van beheerde rekenkracht of serverloze implementatieopties, zodat applicaties het kunnen gebruiken.

![Modelimplementatie](../../../translated_images/nl/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Niet alle modellen in de catalogus zijn momenteel beschikbaar voor fine-tuning en/of implementatie op basis van betalen naar gebruik. Raadpleeg de modelkaart voor meer informatie over de mogelijkheden en beperkingen van het model.

## LLM-resultaten verbeteren

Samen met ons startupteam hebben we verschillende soorten LLM's verkend en een cloudplatform (Microsoft Foundry) waarmee we verschillende modellen kunnen vergelijken, ze op testgegevens kunnen evalueren, de prestaties kunnen verbeteren en ze op inference-eindpunten kunnen implementeren.

Maar wanneer is fine-tuning van een model beter dan het gebruik van een vooraf getraind model? Zijn er andere manieren om de modelprestaties voor specifieke workloads te verbeteren?

Een bedrijf kan verschillende benaderingen gebruiken om de gewenste resultaten met een LLM te behalen. Bij de implementatie van een LLM in productie kun je kiezen uit verschillende typen modellen met uiteenlopende trainingsniveaus, en dus verschillende niveaus van complexiteit, kosten en kwaliteit. Hier zijn enkele benaderingen:

- **Prompt engineering met context**. Het idee is om voldoende context aan je prompt toe te voegen, zodat je de gewenste antwoorden krijgt.

- **Retrieval-Augmented Generation (RAG)**. Je gegevens kunnen bijvoorbeeld in een database of op een webeindpunt staan. Om ervoor te zorgen dat deze gegevens, of een deel ervan, tijdens het opstellen van de prompt worden meegenomen, kun je de relevante gegevens ophalen en toevoegen aan de prompt van de gebruiker.

- **Een fijn-afgesteld model**. Hierbij train je het model verder met je eigen gegevens, waardoor het model nauwkeuriger wordt en beter op je behoeften reageert. Dit kan echter kostbaar zijn.

![Implementatie van LLM's](../../../translated_images/nl/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Bron van de afbeelding: [Vier manieren waarop bedrijven LLM's implementeren | Fiddler AI-blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prompt engineering met context

Vooraf getrainde LLM's presteren zeer goed op algemene taaltaken, zelfs wanneer je ze een korte prompt geeft, zoals een zin om af te maken of een vraag — dit wordt ook wel 'zero-shot'-leren genoemd.

Hoe beter de gebruiker de vraag kan formuleren met een gedetailleerd verzoek en voorbeelden — de context — hoe nauwkeuriger het antwoord is en hoe beter het aansluit bij de verwachtingen van de gebruiker. We spreken van 'one-shot'-leren als de prompt slechts één voorbeeld bevat, en van 'few-shot'-leren als de prompt meerdere voorbeelden bevat.
Prompt engineering met context is de meest kosteneffectieve aanpak om mee te beginnen.

### Retrieval-Augmented Generation (RAG)

LLM's kunnen alleen gegevens gebruiken die tijdens hun training zijn gebruikt om een antwoord te genereren. Dit betekent dat ze niets weten over feiten die zich na hun training hebben voorgedaan en geen toegang hebben tot niet-openbare informatie (zoals bedrijfsgegevens).
Dit kan worden opgelost met RAG, een techniek die de prompt aanvult met externe gegevens in de vorm van documentfragmenten, rekening houdend met de limieten voor de promptlengte. Dit wordt ondersteund door vectordatabasetools (zoals [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) die bruikbare fragmenten ophalen uit verschillende vooraf gedefinieerde gegevensbronnen en deze toevoegen aan de context van de prompt.

Deze techniek is erg nuttig wanneer een bedrijf niet genoeg gegevens, tijd of middelen heeft om een LLM fijn af te stellen, maar de prestaties voor een specifieke workload toch wil verbeteren en het risico op gehallucineerde, verouderde of niet-onderbouwde antwoorden wil verkleinen.

### Een fijn-afgesteld model

Fine-tuning is een proces waarbij transfer learning wordt gebruikt om het model aan te passen aan een vervolttaak of een specifiek probleem op te lossen. In tegenstelling tot few-shot-leren en RAG levert dit een nieuw model op met aangepaste gewichten en biases. Hiervoor zijn trainingsvoorbeelden nodig die bestaan uit één invoer (de prompt) en de bijbehorende uitvoer (de voltooiing).
Dit is de voorkeursaanpak als:

- **Kleinere taakspecifieke modellen gebruiken**. Een bedrijf een kleiner model fijn wil afstellen voor een beperkte taak in plaats van herhaaldelijk een groter frontiermodel prompts te geven. Dit levert een kosteneffectievere en snellere oplossing op.

- **Rekening houden met latentie**. Latentie belangrijk is voor een specifieke toepassing, waardoor zeer lange prompts niet mogelijk zijn, of wanneer het aantal voorbeelden waarvan het model moet leren niet binnen de promptlengtelimiet past.

- **Stabiel gedrag aanpassen**. Een bedrijf veel voorbeelden van hoge kwaliteit heeft en wil dat het model consequent een taakpatroon, uitvoerformaat, toon of domeinspecifieke stijl volgt. Als het belangrijkste probleem bestaat uit actuele feiten of privékennis die vaak verandert, gebruik dan RAG in plaats van alleen op fine-tuning te vertrouwen.

### Een getraind model

Een LLM vanaf nul trainen is zonder twijfel de moeilijkste en meest complexe aanpak. Hiervoor zijn enorme hoeveelheden gegevens, deskundige medewerkers en voldoende rekenkracht nodig. Deze optie is alleen geschikt voor situaties waarin een bedrijf een domeinspecifieke toepassing en een grote hoeveelheid domeinspecifieke gegevens heeft.

## Kennistoets

Wat is een goede aanpak om de resultaten van LLM-voltooiingen te verbeteren?

1. Prompt engineering met context
1. RAG
1. Een fijn-afgesteld model

A: Alle drie kunnen helpen. Begin met prompt engineering en context voor snelle verbeteringen, en gebruik RAG wanneer het model actuele feiten of privébedrijfsgegevens nodig heeft. Kies voor fine-tuning wanneer je voldoende voorbeelden van hoge kwaliteit hebt en wilt dat het model consequent een taak, indeling, toon of domeinpatroon volgt.

## 🚀 Uitdaging

Lees meer over hoe je [RAG kunt gebruiken](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) voor je bedrijf.

## Goed gedaan, ga verder met leren

Bekijk na het voltooien van deze les onze [collectie over Generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van Generatieve AI verder uit te breiden!

Ga naar les 3, waar we bekijken hoe je [verantwoordelijk kunt bouwen met Generatieve AI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->