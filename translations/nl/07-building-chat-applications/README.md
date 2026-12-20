# Chatapplicaties bouwen met generatieve AI

[![Chatapplicaties bouwen met generatieve AI](../../../translated_images/nl/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

Nu we hebben gezien hoe we apps voor tekstgeneratie kunnen bouwen, gaan we kijken naar chatapplicaties.

Chatapplicaties zijn geïntegreerd geraakt in ons dagelijks leven en bieden meer dan alleen een manier om een informeel gesprek te voeren. Ze zijn onmisbaar in klantenservice, technische ondersteuning en zelfs geavanceerde adviessystemen. Waarschijnlijk heb je nog niet zo lang geleden hulp gekregen van een chatapplicatie. Naarmate we geavanceerdere technologieën, zoals generatieve AI, in deze platforms integreren, neemt de complexiteit toe en daarmee ook de uitdagingen.

Enkele vragen die we moeten beantwoorden zijn:

- **De app bouwen**. Hoe bouwen en integreren we deze AI-aangedreven applicaties efficiënt en naadloos voor specifieke gebruikssituaties?
- **Monitoring**. Hoe kunnen we, zodra de applicaties zijn geïmplementeerd, controleren of ze op het hoogste kwaliteitsniveau functioneren en voldoen aan de [zes principes van verantwoorde AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

Nu we steeds verder een tijdperk ingaan dat wordt gekenmerkt door automatisering en naadloze interacties tussen mens en machine, wordt het essentieel om te begrijpen hoe generatieve AI het bereik, de diepgang en het aanpassingsvermogen van chatapplicaties verandert. In deze les onderzoeken we de architectuuraspecten die deze complexe systemen ondersteunen, verdiepen we ons in methoden om ze af te stemmen op domeinspecifieke taken en evalueren we de meetgegevens en aandachtspunten die van belang zijn om een verantwoorde inzet van AI te waarborgen.

## Inleiding

In deze les behandelen we:

- Technieken om chatapplicaties efficiënt te bouwen en te integreren.
- Hoe je applicaties kunt aanpassen en verfijnen.
- Strategieën en aandachtspunten om chatapplicaties effectief te monitoren.

## Leerdoelen

Aan het einde van deze les kun je:

- Aandachtspunten beschrijven voor het bouwen van chatapplicaties en de integratie ervan in bestaande systemen.
- Chatapplicaties aanpassen voor specifieke gebruikssituaties.
- Belangrijke meetgegevens en aandachtspunten herkennen om de kwaliteit van AI-aangedreven chatapplicaties effectief te monitoren en te onderhouden.
- Ervoor zorgen dat chatapplicaties AI op verantwoorde wijze gebruiken.

## Generatieve AI integreren in chatapplicaties

Chatapplicaties verbeteren met generatieve AI draait niet alleen om ze slimmer te maken; het gaat ook om het optimaliseren van hun architectuur, prestaties en gebruikersinterface voor een hoogwaardige gebruikerservaring. Hiervoor moeten de architecturale grondslagen, API-integraties en aandachtspunten voor de gebruikersinterface worden onderzocht. Dit gedeelte wil je een uitgebreide routekaart bieden om je weg te vinden in deze complexe materie, of je de toepassingen nu in bestaande systemen integreert of als zelfstandige platforms bouwt.

Aan het einde van dit gedeelte beschik je over de benodigde expertise om chatapplicaties efficiënt te bouwen en te integreren.

### Chatbot of chatapplicatie?

Voordat we beginnen met het bouwen van chatapplicaties, vergelijken we ‘chatbots’ met ‘AI-aangedreven chatapplicaties’, die verschillende rollen en functies vervullen. Het belangrijkste doel van een chatbot is het automatiseren van specifieke gesprekstaken, zoals het beantwoorden van veelgestelde vragen of het volgen van een pakket. Chatbots worden doorgaans aangestuurd door regelgebaseerde logica of complexe AI-algoritmen. Een AI-aangedreven chatapplicatie is daarentegen een veel bredere omgeving die verschillende vormen van digitale communicatie tussen menselijke gebruikers mogelijk maakt, zoals tekst-, spraak- en videogesprekken. Het kenmerkende ervan is de integratie van een generatief AI-model dat genuanceerde, mensachtige gesprekken simuleert en antwoorden genereert op basis van een grote verscheidenheid aan invoer en contextuele signalen. Een chatapplicatie op basis van generatieve AI kan deelnemen aan gesprekken over uiteenlopende onderwerpen, zich aanpassen aan veranderende gesprekscontexten en zelfs creatieve of complexe dialogen produceren.

In de onderstaande tabel staan de belangrijkste verschillen en overeenkomsten die ons helpen hun unieke rol in digitale communicatie te begrijpen.

| Chatbot                               | Chatapplicatie op basis van generatieve AI |
| ------------------------------------- | -------------------------------------- |
| Taakgericht en regelgebaseerd           | Contextbewust                          |
| Vaak geïntegreerd in grotere systemen  | Kan een of meerdere chatbots bevatten      |
| Beperkt tot geprogrammeerde functies       | Maakt gebruik van generatieve AI-modellen      |
| Gespecialiseerde en gestructureerde interacties | Kan gesprekken over uiteenlopende onderwerpen voeren     |

### Vooraf gebouwde functionaliteit benutten met SDK's en API's

Een goede eerste stap bij het bouwen van een chatapplicatie is nagaan wat er al beschikbaar is. Het gebruik van SDK's en API's om chatapplicaties te bouwen is om verschillende redenen een voordelige strategie. Door goed gedocumenteerde SDK's en API's te integreren, positioneer je je applicatie strategisch voor succes op de lange termijn en pak je vraagstukken rond schaalbaarheid en onderhoud aan.

- **Versnelt het ontwikkelproces en vermindert de overhead**: Door gebruik te maken van vooraf gebouwde functionaliteit in plaats van de kostbare moeite te doen om die zelf te bouwen, kun je je richten op andere aspecten van je applicatie die je belangrijker vindt, zoals de bedrijfslogica.
- **Betere prestaties**: Wanneer je functionaliteit vanaf nul bouwt, vraag je je vroeg of laat af: ‘Hoe schaalt dit? Kan deze applicatie een plotselinge toestroom van gebruikers aan?’ Goed onderhouden SDK's en API's hebben vaak ingebouwde oplossingen voor deze vraagstukken.
- **Eenvoudiger onderhoud**: Updates en verbeteringen zijn eenvoudiger te beheren, omdat voor de meeste API's en SDK's alleen een bibliotheek hoeft te worden bijgewerkt wanneer er een nieuwere versie beschikbaar komt.
- **Toegang tot geavanceerde technologie**: Door modellen te benutten die zijn verfijnd en getraind met uitgebreide datasets, krijgt je applicatie mogelijkheden voor natuurlijke taalverwerking.

Om de functionaliteit van een SDK of API te gebruiken, moet je doorgaans toestemming verkrijgen voor de aangeboden services. Dit gebeurt vaak met een unieke sleutel of een authenticatietoken. We gebruiken de OpenAI Python Library om te laten zien hoe dit werkt. Je kunt het ook zelf uitproberen in het volgende [notebook voor OpenAI](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) of [notebook voor Azure OpenAI Services](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) bij deze les.

```python
import os
from openai import OpenAI

API_KEY = os.getenv("OPENAI_API_KEY","")

client = OpenAI(
    api_key=API_KEY
    )

response = client.responses.create(model="gpt-6-luna", input="Suggest two titles for an instructional lesson on chat applications for generative AI.", store=False)
print(response.output_text)
```

In het bovenstaande voorbeeld wordt het GPT-5 mini-model met de Responses API gebruikt om de prompt te verwerken. Let wel: de API-sleutel wordt vooraf ingesteld. Als je de sleutel niet instelt, krijg je een foutmelding.

## Gebruikerservaring (UX)

Algemene UX-principes zijn van toepassing op chatapplicaties, maar door de betrokken machinelearningcomponenten zijn de volgende aanvullende aandachtspunten bijzonder belangrijk.

- **Een manier om onduidelijkheid aan te pakken**: Generatieve AI-modellen geven soms dubbelzinnige antwoorden. Een functie waarmee gebruikers om verduidelijking kunnen vragen, kan van pas komen als ze hiermee te maken krijgen.
- **Context behouden**: Geavanceerde generatieve AI-modellen kunnen de context binnen een gesprek onthouden, wat een belangrijk voordeel kan zijn voor de gebruikerservaring. Gebruikers de mogelijkheid geven de context te beheren en er controle over uit te oefenen, verbetert de gebruikerservaring, maar brengt het risico met zich mee dat gevoelige gebruikersinformatie wordt bewaard. Aandachtspunten zoals de bewaartermijn van deze informatie, bijvoorbeeld door een bewaarbeleid in te voeren, kunnen de behoefte aan context in balans brengen met privacy.
- **Personalisatie**: Dankzij hun vermogen om te leren en zich aan te passen, bieden AI-modellen gebruikers een gepersonaliseerde ervaring. De gebruikerservaring aanpassen met functies zoals gebruikersprofielen zorgt er niet alleen voor dat gebruikers zich begrepen voelen, maar helpt hen ook bij het vinden van specifieke antwoorden, voor een efficiëntere en prettigere interactie.

Een voorbeeld van personalisatie zijn de instellingen voor ‘Aangepaste instructies’ in ChatGPT van OpenAI. Hiermee kun je informatie over jezelf opgeven die belangrijke context voor je prompts kan zijn. Hier volgt een voorbeeld van een aangepaste instructie.

![Instellingen voor aangepaste instructies in ChatGPT](../../../translated_images/nl/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

Dit ‘profiel’ vraagt ChatGPT om een lesplan over gelinkte lijsten te maken. Merk op dat ChatGPT er rekening mee houdt dat de gebruiker op basis van haar ervaring mogelijk een uitgebreider lesplan wil.

![Een prompt in ChatGPT voor een lesplan over gelinkte lijsten](../../../translated_images/nl/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Het systeemberichtenframework van Microsoft voor grote taalmodellen

[Microsoft heeft richtlijnen gegeven](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) voor het schrijven van effectieve systeemberichten voor het genereren van antwoorden door LLM's, onderverdeeld in vier onderdelen:

1. Bepalen voor wie het model bedoeld is en wat de mogelijkheden en beperkingen ervan zijn.
2. De uitvoerindeling van het model bepalen.
3. Specifieke voorbeelden geven die het beoogde gedrag van het model laten zien.
4. Aanvullende waarborgen voor het gedrag bieden.

### Toegankelijkheid

Of een gebruiker nu een visuele, auditieve, motorische of cognitieve beperking heeft, een goed ontworpen chatapplicatie moet voor iedereen bruikbaar zijn. In de volgende lijst staan specifieke functies die de toegankelijkheid voor gebruikers met verschillende beperkingen verbeteren.

- **Functies voor visuele beperkingen**: Thema's met hoog contrast en aanpasbare tekstgrootte; compatibiliteit met schermlezers.
- **Functies voor auditieve beperkingen**: Tekst-naar-spraak- en spraak-naar-tekstfuncties; visuele signalen voor geluidsmeldingen.
- **Functies voor motorische beperkingen**: Ondersteuning voor toetsenbordnavigatie en spraakopdrachten.
- **Functies voor cognitieve beperkingen**: Opties voor vereenvoudigde taal.

## Aanpassing en verfijning voor domeinspecifieke taalmodellen

Stel je een chatapplicatie voor die het jargon van je bedrijf begrijpt en kan anticiperen op vragen die vaak bij de gebruikers voorkomen. Er zijn een paar benaderingen die het vermelden waard zijn:

- **DSL-modellen benutten**. DSL staat voor domeinspecifieke taal. Je kunt een zogenaamd DSL-model gebruiken dat op een specifiek domein is getraind om de bijbehorende concepten en scenario's te begrijpen.
- **Verfijning toepassen**. Verfijning is het proces waarbij je je model verder traint met specifieke gegevens.

## Aanpassing: een DSL gebruiken

Een domeinspecifiek taalmodel benutten (DSL-modellen) kunnen de betrokkenheid van gebruikers vergroten door gespecialiseerde, contextueel relevante interacties te bieden. Het is een model dat is getraind of verfijnd om tekst over een specifiek vakgebied, een specifieke sector of een specifiek onderwerp te begrijpen en te genereren. Je kunt een DSL-model op verschillende manieren gebruiken: je kunt er zelf een vanaf nul trainen of bestaande modellen gebruiken via SDK's en API's. Een andere optie is verfijning: daarbij neem je een bestaand, vooraf getraind model en pas je het aan een specifiek domein aan.

## Aanpassing: verfijning toepassen

Verfijning wordt vaak overwogen wanneer een vooraf getraind model tekortschiet in een gespecialiseerd domein of bij een specifieke taak.

Medische vragen zijn bijvoorbeeld complex en vereisen veel context. Wanneer een medisch professional een patiënt diagnosticeert, is dat gebaseerd op uiteenlopende factoren, zoals diens levensstijl of bestaande aandoeningen, en kunnen zelfs recente medische tijdschriften worden geraadpleegd om de diagnose te toetsen. In zulke genuanceerde situaties is een chatapplicatie met AI voor algemene doeleinden geen betrouwbare bron.

### Scenario: een medische applicatie

Stel je een chatapplicatie voor die medische zorgverleners ondersteunt door snel informatie te bieden over behandelrichtlijnen, geneesmiddelinteracties of recente onderzoeksresultaten.

Een model voor algemene doeleinden is wellicht geschikt om eenvoudige medische vragen te beantwoorden of algemeen advies te geven, maar kan moeite hebben met het volgende:

- **Zeer specifieke of complexe gevallen**. Een neuroloog kan de applicatie bijvoorbeeld vragen: ‘Wat zijn de huidige beste praktijken voor de behandeling van therapieresistente epilepsie bij pediatrische patiënten?’
- **Ontbrekende recente ontwikkelingen**. Een model voor algemene doeleinden kan moeite hebben om een actueel antwoord te geven waarin de meest recente ontwikkelingen in de neurologie en farmacologie zijn verwerkt.

In zulke gevallen kan het verfijnen van het model met een gespecialiseerde medische dataset het vermogen om deze complexe medische vragen nauwkeuriger en betrouwbaarder te behandelen aanzienlijk verbeteren. Hiervoor is toegang nodig tot een grote, relevante dataset die de domeinspecifieke uitdagingen en vragen weerspiegelt die moeten worden aangepakt.

## Aandachtspunten voor een hoogwaardige chatervaring op basis van AI

In dit gedeelte worden de criteria voor chatapplicaties van ‘hoge kwaliteit’ beschreven. Deze omvatten het verzamelen van bruikbare meetgegevens en het naleven van een framework voor verantwoord gebruik van AI-technologie.

### Belangrijke meetgegevens

Om de hoogwaardige prestaties van een applicatie te behouden, is het essentieel om belangrijke meetgegevens en aandachtspunten bij te houden. Deze metingen waarborgen niet alleen de functionaliteit van de applicatie, maar beoordelen ook de kwaliteit van het AI-model en de gebruikerservaring. Hieronder staat een lijst met basismeetgegevens, AI-meetgegevens en meetgegevens voor de gebruikerservaring waarmee je rekening moet houden.

| Meetgegeven                        | Definitie                                                                                                             | Aandachtspunten voor chatontwikkelaars                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Beschikbaarheid**                    | Meet de tijd waarin de applicatie operationeel en toegankelijk is voor gebruikers.                                              | Hoe beperk je de uitvaltijd?                                           |
| **Reactietijd**             | De tijd die de applicatie nodig heeft om op een vraag van een gebruiker te reageren.                                                          | Hoe kun je de verwerking van vragen optimaliseren om de reactietijd te verbeteren?           |
| **Precisie**                 | De verhouding tussen het aantal terecht positieve voorspellingen en het totale aantal positieve voorspellingen                                     | Hoe valideer je de precisie van je model?                        |
| **Recall (Sensitiviteit)**      | De verhouding tussen het aantal terecht positieve voorspellingen en het werkelijke aantal positieve gevallen                                               | Hoe meet en verbeter je de recall?                                  |
| **F1-score**                  | Het harmonisch gemiddelde van precisie en recall, dat de afweging tussen beide in balans brengt.                                   | Wat is je beoogde F1-score? Hoe breng je precisie en recall met elkaar in balans?  |
| **Perplexiteit**                | Meet hoe goed de door het model voorspelde kansverdeling overeenkomt met de werkelijke verdeling van de gegevens. | Hoe beperk je de perplexiteit?                                         |
| **Meetgegevens over gebruikerstevredenheid** | Meet hoe gebruikers de applicatie ervaren. Vaak wordt dit vastgelegd met enquêtes.                                     | Hoe vaak verzamel je feedback van gebruikers? Hoe pas je de applicatie op basis daarvan aan? |
| **Foutpercentage**                | De mate waarin het model fouten maakt bij het begrijpen of genereren van uitvoer.                                                 | Welke strategieën gebruik je om het aantal fouten te verminderen?               |
| **Hertrainingscycli**         | De frequentie waarmee het model wordt bijgewerkt om nieuwe gegevens en inzichten te verwerken.                                    | Hoe vaak train je het model opnieuw? Wat geeft aanleiding tot een hertrainingscyclus?   |
| **Anomaliedetectie**         | Hulpmiddelen en technieken om ongebruikelijke patronen te herkennen die niet overeenkomen met verwacht gedrag.                        | Hoe reageer je op anomalieën?                                        |

### Verantwoorde AI-praktijken implementeren in chatapplicaties

In de aanpak van Microsoft voor verantwoorde AI zijn zes principes vastgesteld die richting moeten geven aan de ontwikkeling en het gebruik van AI. Hieronder staan de principes, hun definities en aandachtspunten voor chatontwikkelaars, en waarom ze deze serieus moeten nemen.

| Principes             | Definitie van Microsoft                                | Aandachtspunten voor chatontwikkelaars                                      | Waarom dit belangrijk is                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Eerlijkheid               | AI-systemen moeten iedereen eerlijk behandelen.            | Zorg ervoor dat de chatapplicatie niet discrimineert op basis van gebruikersgegevens.  | Om vertrouwen en inclusiviteit onder gebruikers op te bouwen en juridische gevolgen te voorkomen.                |
| Betrouwbaarheid en veiligheid | AI-systemen moeten betrouwbaar en veilig functioneren.        | Voer tests en beveiligingsmaatregelen in om fouten en risico's tot een minimum te beperken.         | Dit zorgt voor tevreden gebruikers en voorkomt mogelijke schade.                                 |
| Privacy en beveiliging   | AI-systemen moeten veilig zijn en de privacy respecteren.      | Voer sterke versleuteling en maatregelen voor gegevensbescherming in.              | Om gevoelige gebruikersgegevens te beschermen en te voldoen aan privacywetgeving.                         |
| Inclusiviteit          | AI-systemen moeten iedereen in staat stellen om mee te doen en mensen betrekken. | Ontwerp een UI/en UX die toegankelijk en gebruiksvriendelijk zijn voor diverse doelgroepen. | Zo kunnen meer mensen de applicatie effectief gebruiken.                   |
| Transparantie           | AI-systemen moeten begrijpelijk zijn.                  | Geef duidelijke documentatie en uitleg voor AI-antwoorden.            | Gebruikers vertrouwen een systeem eerder als ze begrijpen hoe beslissingen worden genomen. |
| Verantwoordingsplicht         | Mensen moeten verantwoordelijkheid dragen voor AI-systemen.          | Stel een duidelijk proces op voor het controleren en verbeteren van AI-beslissingen.     | Dit maakt voortdurende verbetering en corrigerende maatregelen bij fouten mogelijk.               |

## Opdracht

Bekijk de [opdracht](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). Je doorloopt een reeks oefeningen, van je eerste chatprompts uitvoeren tot tekst classificeren en samenvatten, en meer. Houd er rekening mee dat de opdrachten beschikbaar zijn in verschillende programmeertalen!

## Goed gedaan! Vervolg je reis

Bekijk na het voltooien van deze les onze [leercollectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder te verdiepen!

Ga naar les 8 om te zien hoe je kunt beginnen met het [bouwen van zoekapplicaties](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->