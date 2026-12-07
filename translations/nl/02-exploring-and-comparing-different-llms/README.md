# Verschillende LLM's verkennen en vergelijken

[![Verschillende LLM's verkennen en vergelijken](../../../translated_images/nl/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Klik op de afbeelding hierboven om de video van deze les te bekijken_

In de vorige les hebben we gezien hoe generatieve AI het technologielandschap verandert, hoe Large Language Models (LLM's) werken en hoe een bedrijf, zoals onze startup, ze kan inzetten voor zijn toepassingen en kan groeien! In dit hoofdstuk vergelijken we verschillende soorten grote taalmodellen (LLM's) om inzicht te krijgen in hun voor- en nadelen.

De volgende stap in de reis van onze startup is het huidige landschap van LLM's verkennen en nagaan welke geschikt zijn voor onze toepassing.

## Inleiding

Deze les behandelt:

- Verschillende soorten LLM's in het huidige landschap.
- Verschillende modellen testen, herhaaldelijk aanpassen en vergelijken voor jouw toepassing in Azure.
- Hoe je een LLM implementeert.

## Leerdoelen

Na het voltooien van deze les kun je:

- Het juiste model voor jouw toepassing selecteren.
- Begrijpen hoe je de prestaties van je model test, herhaaldelijk aanpast en verbetert.
- Weten hoe bedrijven modellen implementeren.

## Verschillende soorten LLM's begrijpen

LLM's kunnen op basis van hun architectuur, trainingsgegevens en toepassing op verschillende manieren worden ingedeeld. Als we deze verschillen begrijpen, kan onze startup het juiste model voor de situatie selecteren en begrijpen hoe de prestaties getest, herhaaldelijk aangepast en verbeterd kunnen worden.

Er zijn veel verschillende soorten LLM-modellen. Welk model je kiest, hangt af van waar je ze voor wilt gebruiken, je gegevens, hoeveel je bereid bent te betalen en meer.

Afhankelijk van of je de modellen wilt gebruiken voor tekst, audio, video, beeldgeneratie enzovoort, kies je mogelijk een ander type model.

- **Audio- en spraakherkenning**. Modellen in de stijl van Whisper zijn nog steeds bruikbare spraakherkenningsmodellen voor algemeen gebruik, maar voor productie kun je tegenwoordig ook kiezen uit nieuwere spraak-naar-tekstmodellen zoals `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` en varianten met sprekerdiarisatie. Beoordeel voor jouw situatie de taalondersteuning, sprekerdiarisatie, realtime-ondersteuning, latentie en kosten. Lees meer in de [documentatie van OpenAI over spraak-naar-tekst](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Beeldgeneratie**. DALL-E en Midjourney zijn bekende opties voor beeldgeneratie, maar de huidige beeld-API's van OpenAI zijn gericht op GPT Image-modellen zoals `gpt-image-2`, terwijl Stable Diffusion, Imagen, Flux en andere modelfamilies ook veelgebruikte keuzes zijn. Vergelijk hoe goed ze prompts volgen, ondersteuning voor bewerkingen, stijlcontrole, veiligheidseisen en licenties. Lees meer in de [gids van OpenAI voor beeldgeneratie](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) en hoofdstuk 9 van deze lesreeks.

- **Tekstgeneratie**. Tekstmodellen omvatten tegenwoordig toonaangevende modellen, redeneermodellen, kleinere modellen met lage latentie en modellen met open gewichten. Huidige voorbeelden zijn OpenAI GPT-5.x-modellen, Anthropic Claude 4.x-modellen, Google Gemini 3.x-modellen, Meta Llama 4-modellen en Mistral-modellen. Kies niet uitsluitend op basis van de releasedatum of prijs; vergelijk de taakprestaties, latentie, contextvenster, toolgebruik, veiligheidsgedrag, regionale beschikbaarheid en totale kosten. De [modelcatalogus van Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) is een goede plek om modellen te vergelijken die beschikbaar zijn op Azure.

- **Multimodaliteit**. Veel huidige modellen kunnen meer verwerken dan alleen tekst. Sommige accepteren afbeeldingen, audio- of video-invoer; sommige kunnen tools aanroepen; en gespecialiseerde modellen kunnen afbeeldingen, audio of video genereren. Zo ondersteunen huidige OpenAI-modellen tekst- en afbeeldingsinvoer, kunnen Gemini-modellen afhankelijk van de variant tekst, code, afbeeldingen, audio en video als invoer ondersteunen, en zijn Llama 4 Scout en Maverick modellen met open gewichten die van nature multimodaal zijn. Controleer altijd op de modelkaart van elk model welke invoer- en uitvoermodaliteiten worden ondersteund voordat je er een workflow omheen bouwt.

Door een model te selecteren, krijg je bepaalde basismogelijkheden, maar die zijn mogelijk niet voldoende. Vaak beschik je over bedrijfsspecifieke gegevens waarover je de LLM op de een of andere manier moet informeren. Er zijn verschillende manieren om dit aan te pakken; daarover lees je meer in de volgende onderdelen.

### Foundationmodellen versus LLM's

De term Foundation Model werd [bedacht door onderzoekers van Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) en gedefinieerd als een AI-model dat aan bepaalde criteria voldoet, zoals:

- **Ze worden getraind met ongesuperviseerd of zelfgesuperviseerd leren**, wat betekent dat ze worden getraind met ongelabelde multimodale gegevens en dat er voor het trainingsproces geen menselijke annotatie of labeling van gegevens nodig is.
- **Het zijn zeer grote modellen**, gebaseerd op zeer diepe neurale netwerken die zijn getraind met miljarden parameters.
- **Ze zijn doorgaans bedoeld als ‘basis’ voor andere modellen**, wat betekent dat ze als startpunt kunnen dienen om andere modellen op voort te bouwen, bijvoorbeeld door middel van fine-tuning.

![Foundationmodellen versus LLM's](../../../translated_images/nl/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Afbeeldingsbron: [Essentiële gids voor Foundation-modellen en Large Language Models | door Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Laten we ChatGPT als historisch voorbeeld nemen om dit onderscheid verder te verduidelijken. Vroege versies van ChatGPT gebruikten GPT-3.5 als foundationmodel. OpenAI gebruikte vervolgens chatspecifieke gegevens en afstemmingstechnieken om een aangepaste versie te maken die beter presteerde in gesprekssituaties, zoals chatbots. Moderne AI-diensten schakelen vaak tussen meerdere modelvarianten, waardoor de naam van de dienst en de naam van het onderliggende model niet altijd hetzelfde zijn.

![Foundationmodel](../../../translated_images/nl/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Afbeeldingsbron: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modellen met open gewichten/open source versus propriëtaire modellen

Een andere manier om LLM's in te delen is op basis van de vraag of ze open gewichten hebben, open source zijn of propriëtair zijn.

Bij open-sourcemodellen en modellen met open gewichten zijn modelbestanden beschikbaar voor inzage, download of aanpassing, maar de licenties verschillen. Sommige zijn volledig open source, terwijl andere modellen met open gewichten zijn waarop gebruiksbeperkingen van toepassing zijn. Ze kunnen nuttig zijn wanneer een bedrijf meer controle nodig heeft over implementatie, gegevenslocatie, kosten of aanpassingen. Teams moeten echter nog steeds de licentievoorwaarden, de kosten voor het uitvoeren, het onderhoud, beveiligingsupdates en de kwaliteit van evaluaties controleren voordat ze de modellen in productie gebruiken. Voorbeelden zijn [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), enkele [Mistral-modellen](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) en veel modellen die worden gehost op [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Propriëtaire modellen zijn eigendom van een aanbieder en worden door die aanbieder gehost. Deze modellen zijn vaak geoptimaliseerd voor beheerd productiegebruik en kunnen sterke ondersteuning, veiligheidssystemen, toolintegratie en schaalbaarheid bieden. Klanten kunnen de modelgewichten echter meestal niet inzien of aanpassen en moeten de voorwaarden van de aanbieder controleren op privacy, gegevensbewaring, naleving van regelgeving en aanvaardbaar gebruik. Voorbeelden zijn [OpenAI-modellen](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) en [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Embeddings versus beeldgeneratie versus tekst- en codegeneratie

LLM's kunnen ook worden ingedeeld op basis van de uitvoer die ze genereren.

Embeddings zijn een verzameling modellen die tekst kunnen omzetten in een numerieke vorm, een embedding genoemd, die een numerieke representatie van de invoertekst is. Embeddings maken het voor machines eenvoudiger om de verbanden tussen woorden of zinnen te begrijpen en kunnen als invoer worden gebruikt door andere modellen, zoals classificatiemodellen of clusteringmodellen die beter presteren op numerieke gegevens. Embeddingmodellen worden vaak gebruikt voor transfer learning, waarbij een model wordt gebouwd voor een surrogaattaak waarvoor veel gegevens beschikbaar zijn, waarna de modelgewichten (embeddings) opnieuw worden gebruikt voor andere vervolgtaken. Een voorbeeld van deze categorie zijn [OpenAI-embeddings](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/nl/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Beeldgeneratiemodellen zijn modellen die afbeeldingen genereren. Deze modellen worden vaak gebruikt voor beeldbewerking, beeldsynthese en beeldtransformatie. Beeldgeneratiemodellen worden vaak getraind met grote datasets van afbeeldingen, zoals [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), en kunnen worden gebruikt om nieuwe afbeeldingen te genereren of bestaande afbeeldingen te bewerken met technieken voor inpainting, superresolutie en inkleuring. Voorbeelden zijn [GPT Image-modellen](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [Stable Diffusion-modellen](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst) en Imagen-modellen.

![Beeldgeneratie](../../../translated_images/nl/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Tekst- en codegeneratiemodellen zijn modellen die tekst of code genereren. Deze modellen worden vaak gebruikt voor het samenvatten en vertalen van tekst en voor het beantwoorden van vragen. Tekstgeneratiemodellen worden vaak getraind met grote datasets van tekst, zoals [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), en kunnen worden gebruikt om nieuwe tekst te genereren of vragen te beantwoorden. Codegeneratiemodellen, zoals [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), worden vaak getraind met grote datasets van code, zoals GitHub, en kunnen worden gebruikt om nieuwe code te genereren of bugs in bestaande code op te lossen.

![Tekst- en codegeneratie](../../../translated_images/nl/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-decoder versus alleen-decoder

Laten we een analogie gebruiken om de verschillende soorten LLM-architecturen te bespreken.

Stel je voor dat je manager je de opdracht geeft een quiz voor de studenten te schrijven. Je hebt twee collega's; de een houdt zich bezig met het maken van de inhoud en de ander met het beoordelen ervan.

De inhoudsmaker is als een model met alleen een decoder: die kan naar het onderwerp kijken, zien wat je al hebt geschreven en vervolgens op basis van die context verder inhoud genereren. Ze zijn erg goed in het schrijven van boeiende en informatieve inhoud, maar zijn niet altijd de beste keuze als de taak alleen bestaat uit het classificeren, ophalen of coderen van informatie. Voorbeelden van modelfamilies met alleen een decoder zijn GPT- en Llama-modellen.

De beoordelaar is als een model met alleen een encoder: die kijkt naar de geschreven cursus en de antwoorden, merkt de verbanden ertussen op en begrijpt de context, maar is niet goed in het genereren van inhoud. Een voorbeeld van een model met alleen een encoder is BERT.

Stel je voor dat we ook iemand hebben die de quiz zowel kan maken als beoordelen; dat is een encoder-decodermodel. BART en T5 zijn hiervan voorbeelden.

### Dienst versus model

Laten we het nu hebben over het verschil tussen een dienst en een model. Een dienst is een product dat wordt aangeboden door een cloudserviceprovider en bestaat vaak uit een combinatie van modellen, gegevens en andere componenten. Een model is het kernonderdeel van een dienst en is vaak een foundationmodel, zoals een LLM.

Diensten zijn vaak geoptimaliseerd voor productiegebruik en zijn via een grafische gebruikersinterface vaak eenvoudiger te gebruiken dan modellen. Diensten zijn echter niet altijd gratis beschikbaar en voor het gebruik ervan kan een abonnement of betaling nodig zijn. In ruil daarvoor maak je gebruik van de apparatuur en resources van de eigenaar van de dienst, kun je de kosten optimaliseren en eenvoudig opschalen. Een voorbeeld van een dienst is [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), met een tariefplan op basis van betalen naar gebruik. Dat betekent dat gebruikers evenredig betalen aan de hoeveelheid gebruik. Azure OpenAI Service biedt naast de mogelijkheden van de modellen ook beveiliging op ondernemingsniveau en een framework voor verantwoorde AI.

Modellen zijn de artefacten van het neurale netwerk: parameters, gewichten, architectuur, tokenizer en ondersteunende configuratie. Om een model lokaal of in een private omgeving uit te voeren, heb je geschikte hardware, een infrastructuur voor het aanbieden van modellen, monitoring en een compatibele open-source-/open-gewichtlicentie of commerciële licentie nodig. Modellen met open gewichten, zoals Llama 4- of Mistral-modellen, kunnen zelf worden gehost, maar vereisen nog steeds rekenkracht en operationele expertise.

## Verschillende modellen testen en herhaaldelijk aanpassen om de prestaties in Azure te begrijpen

Zodra ons team het huidige LLM-landschap heeft verkend en enkele goede kandidaten voor de eigen situaties heeft geselecteerd, is de volgende stap om ze te testen met de eigen gegevens en workloads. Dit is een iteratief proces dat bestaat uit experimenten en metingen.
De meeste modellen die we in de vorige paragrafen hebben genoemd (OpenAI-modellen, modellen met open gewichten zoals Llama 4 en Mistral, en Hugging Face-modellen) zijn beschikbaar in [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), voorheen Azure AI Studio/Azure AI Foundry, is een uniform Azure-platform voor het bouwen van AI-apps en -agents. Het helpt ontwikkelaars de volledige levenscyclus te beheren, van experimenteren en evalueren tot implementatie, monitoring en governance. Met de modelcatalogus in Microsoft Foundry kunnen gebruikers:

- Het gewenste foundationmodel in de catalogus vinden, waaronder modellen die door Azure worden verkocht en modellen van partners en communityproviders. Gebruikers kunnen filteren op taak, provider, licentie, implementatieoptie of naam.

![Modelcatalogus](../../../translated_images/nl/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- De modelkaart bekijken, met een gedetailleerde beschrijving van het beoogde gebruik en de trainingsgegevens, codevoorbeelden en evaluatieresultaten uit de interne evaluatiebibliotheek.

![Modelkaart](../../../translated_images/nl/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Benchmarks van modellen en datasets die in de branche beschikbaar zijn vergelijken om te beoordelen welk model geschikt is voor de bedrijfssituatie, via het deelvenster [Modelbenchmarks](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst).

![Modelbenchmarks](../../../translated_images/nl/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Ondersteunde modellen fine-tunen met aangepaste trainingsgegevens om de modelprestaties voor een specifieke workload te verbeteren, met behulp van de mogelijkheden van Microsoft Foundry voor experimenteren en bijhouden.

![Model fine-tunen](../../../translated_images/nl/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Het oorspronkelijke vooraf getrainde model of de gefinetunede versie implementeren op een extern realtime-inferentie-eindpunt, met beheerde rekenkracht of serverloze implementatieopties, zodat toepassingen het kunnen gebruiken.

![Modelimplementatie](../../../translated_images/nl/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Niet alle modellen in de catalogus zijn momenteel beschikbaar voor fine-tuning en/of implementatie met betalen per gebruik. Raadpleeg de modelkaart voor meer informatie over de mogelijkheden en beperkingen van het model.

## LLM-resultaten verbeteren

We hebben met ons startupteam verschillende soorten LLM's en een cloudplatform (Microsoft Foundry) verkend waarmee we verschillende modellen kunnen vergelijken, ze kunnen evalueren met testgegevens, de prestaties kunnen verbeteren en ze kunnen implementeren op inference-eindpunten.

Maar wanneer zouden ze moeten overwegen een model te fine-tunen in plaats van een vooraf getraind model te gebruiken? Zijn er andere manieren om de modelprestaties voor specifieke workloads te verbeteren?

Een bedrijf kan verschillende benaderingen gebruiken om met een LLM de gewenste resultaten te behalen. Bij het implementeren van een LLM in productie kun je kiezen uit verschillende typen modellen met uiteenlopende trainingsniveaus en verschillende niveaus van complexiteit, kosten en kwaliteit. Hier zijn enkele verschillende benaderingen:

- **Prompt engineering met context**. Het idee is om voldoende context te geven in je prompt, zodat je de gewenste antwoorden krijgt.

- **Retrieval Augmented Generation, RAG**. Je gegevens kunnen bijvoorbeeld in een database of op een webeindpunt staan. Om ervoor te zorgen dat deze gegevens, of een deel ervan, worden opgenomen wanneer je de prompt verstuurt, kun je de relevante gegevens ophalen en dat deel toevoegen aan de prompt van de gebruiker.

- **Fine-tuned model**. Hierbij train je het model verder met je eigen gegevens, waardoor het model nauwkeuriger wordt en beter op je behoeften reageert, maar dit kan kostbaar zijn.

![LLM-implementatie](../../../translated_images/nl/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Afbeeldingsbron: [Vier manieren waarop bedrijven LLM's implementeren | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prompt engineering met context

Vooraf getrainde LLM's werken erg goed voor algemene taken op het gebied van natuurlijke taal, zelfs wanneer je ze aanroept met een korte prompt, zoals een zin die moet worden afgemaakt of een vraag – het zogenaamde ‘zero-shot’-leren.

Hoe beter de gebruiker de vraag kan formuleren met een gedetailleerd verzoek en voorbeelden – de context – hoe nauwkeuriger het antwoord is en hoe beter het aansluit bij de verwachtingen van de gebruiker. In dit geval spreken we van ‘one-shot’-leren als de prompt slechts één voorbeeld bevat en van ‘few-shot learning’ als de prompt meerdere voorbeelden bevat.
Prompt engineering met context is de meest kosteneffectieve aanpak om mee te beginnen.

### Retrieval Augmented Generation (RAG)

LLM's hebben als beperking dat ze alleen gegevens kunnen gebruiken die tijdens hun training zijn gebruikt om een antwoord te genereren. Dit betekent dat ze niets weten over feiten die zich na hun trainingsproces hebben voorgedaan en geen toegang hebben tot niet-openbare informatie (zoals bedrijfsgegevens).
Dit kan worden opgelost met RAG, een techniek die de prompt aanvult met externe gegevens in de vorm van documentfragmenten, rekening houdend met limieten voor de promptlengte. Dit wordt ondersteund door vectordatabasetools (zoals [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)), die bruikbare fragmenten ophalen uit uiteenlopende vooraf gedefinieerde gegevensbronnen en deze toevoegen aan de context van de prompt.

Deze techniek is erg nuttig wanneer een bedrijf niet over voldoende gegevens, tijd of middelen beschikt om een LLM te fine-tunen, maar de prestaties voor een specifieke workload toch wil verbeteren en het risico op gehallucineerde, verouderde of niet-onderbouwde antwoorden wil verkleinen.

### Fine-tuned model

Fine-tuning is een proces waarbij transfer learning wordt gebruikt om het model aan te passen aan een downstreamtaak of een specifiek probleem op te lossen. In tegenstelling tot few-shot learning en RAG leidt dit tot een nieuw model met bijgewerkte gewichten en biases. Hiervoor is een set trainingsvoorbeelden nodig die bestaat uit één invoer (de prompt) en de bijbehorende uitvoer (de voltooiing).
Dit is de voorkeursaanpak als:

- **Kleinere taakspecifieke modellen gebruiken**. Een bedrijf wil een kleiner model fine-tunen voor een beperkte taak in plaats van herhaaldelijk een groter frontiermodel een prompt te geven, wat resulteert in een kosteneffectievere en snellere oplossing.

- **Rekening houden met latentie**. Latentie is belangrijk voor een specifieke usecase, waardoor het niet mogelijk is om zeer lange prompts te gebruiken, of het aantal voorbeelden waarvan het model moet leren past niet binnen de limiet voor de promptlengte.

- **Stabiel gedrag aanpassen**. Een bedrijf beschikt over veel voorbeelden van hoge kwaliteit en wil dat het model consequent een taakpatroon, uitvoerindeling, toon of domeinspecifieke stijl volgt. Als het belangrijkste probleem bestaat uit actuele feiten of privékennis die vaak verandert, gebruik dan RAG in plaats van alleen op fine-tuning te vertrouwen.

### Getraind model

Een LLM vanaf nul trainen is zonder twijfel de moeilijkste en meest complexe aanpak, waarvoor enorme hoeveelheden gegevens, deskundige medewerkers en voldoende rekenkracht nodig zijn. Deze optie moet alleen worden overwogen als een bedrijf een domeinspecifieke usecase en veel domeinspecifieke gegevens heeft.

## Kennistoets

Wat kan een goede aanpak zijn om de resultaten van LLM-voltooiingen te verbeteren?

1. Prompt engineering met context
1. RAG
1. Fine-tuned model

A: Alle drie kunnen helpen. Begin met prompt engineering en context voor snelle verbeteringen, en gebruik RAG wanneer het model actuele feiten of privébedrijfsgegevens nodig heeft. Kies voor fine-tuning wanneer je voldoende voorbeelden van hoge kwaliteit hebt en het model consequent een taak, indeling, toon of domeinpatroon moet volgen.

## 🚀 Uitdaging

Lees meer over hoe je [RAG kunt gebruiken](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) voor je bedrijf.

## Goed gedaan, ga verder met leren

Bekijk na het voltooien van deze les onze [leercollectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

Ga naar les 3, waar we bekijken hoe je [verantwoord kunt bouwen met generatieve AI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->