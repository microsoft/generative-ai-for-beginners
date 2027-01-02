# Generatieve AI verantwoord gebruiken

[![Generatieve AI verantwoord gebruiken](../../../translated_images/nl/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Klik op de afbeelding hierboven om de video van deze les te bekijken_

Het is gemakkelijk om gefascineerd te raken door AI, en in het bijzonder generatieve AI, maar je moet goed nadenken over hoe je die op een verantwoorde manier gebruikt. Denk bijvoorbeeld na over hoe je ervoor zorgt dat de output eerlijk en onschadelijk is, en meer. Dit hoofdstuk biedt de context die je nodig hebt, bespreekt waar je rekening mee moet houden en laat zien hoe je actief stappen kunt zetten om je AI-gebruik te verbeteren.

## Inleiding

In deze les behandelen we:

- Waarom je verantwoordelijke AI prioriteit moet geven bij het bouwen van generatieve AI-toepassingen.
- De kernprincipes van verantwoordelijke AI en hoe die verband houden met generatieve AI.
- Hoe je deze principes van verantwoordelijke AI in de praktijk brengt met behulp van strategieën en tools.

## Leerdoelen

Na afloop van deze les weet je:

- Hoe belangrijk verantwoordelijke AI is bij het bouwen van generatieve AI-toepassingen.
- Wanneer je de kernprincipes van verantwoordelijke AI moet overwegen en toepassen bij het bouwen van generatieve AI-toepassingen.
- Welke tools en strategieën beschikbaar zijn om het concept van verantwoordelijke AI in de praktijk te brengen.

## Principes van verantwoordelijke AI

Het enthousiasme voor generatieve AI is nog nooit zo groot geweest. Dit enthousiasme heeft veel nieuwe ontwikkelaars, aandacht en financiering naar dit gebied gebracht. Dat is heel positief voor iedereen die producten en bedrijven wil bouwen met generatieve AI, maar het is ook belangrijk dat we verantwoord te werk gaan.

In deze cursus richten we ons op het opzetten van onze startup en ons AI-educatieproduct. We gebruiken de principes van verantwoordelijke AI: eerlijkheid, inclusiviteit, betrouwbaarheid/veiligheid, beveiliging en privacy, transparantie en verantwoordingsplicht. Aan de hand van deze principes onderzoeken we hoe ze verband houden met het gebruik van generatieve AI in onze producten.

## Waarom zou je verantwoordelijke AI prioriteit moeten geven?

Bij het bouwen van een product leidt een mensgerichte aanpak, waarbij je het belang van je gebruikers vooropstelt, tot de beste resultaten.

Het unieke aan generatieve AI is dat het nuttige antwoorden, informatie, begeleiding en content voor gebruikers kan creëren. Dat kan zonder veel handmatige stappen, wat tot indrukwekkende resultaten kan leiden. Zonder goede planning en strategieën kan het helaas ook schadelijke gevolgen hebben voor je gebruikers, je product en de samenleving als geheel.

Laten we eens kijken naar enkele (maar niet alle) van deze mogelijke schadelijke gevolgen:

### Hallucinaties

Hallucinaties is de term voor situaties waarin een LLM content genereert die volkomen onzinnig is of waarvan we op basis van andere informatiebronnen weten dat die feitelijk onjuist is.

Stel bijvoorbeeld dat we voor onze startup een functie bouwen waarmee studenten historische vragen aan een model kunnen stellen. Een student stelt de vraag `Who was the sole survivor of Titanic?`

Het model geeft bijvoorbeeld het volgende antwoord:

![Prompt met de tekst "Wie was de enige overlevende van de Titanic?"](../../../translated_images/nl/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Bron: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Dit is een zeer zelfverzekerd en uitgebreid antwoord. Helaas klopt het niet. Zelfs met een beetje onderzoek zou je ontdekken dat er meer dan één overlevende van de ramp met de Titanic was. Voor een student die net begint met onderzoek naar dit onderwerp, kan dit antwoord overtuigend genoeg zijn om niet in twijfel te worden getrokken en als feit te worden beschouwd. Hierdoor kan het AI-systeem onbetrouwbaar lijken en kan de reputatie van onze startup schade oplopen.

Bij elke nieuwe versie van een LLM zien we verbeteringen in het terugdringen van hallucinaties. Ondanks deze vooruitgang moeten wij als bouwers van toepassingen en als gebruikers ons bewust blijven van deze beperkingen.

### Schadelijke content

In het vorige gedeelte bespraken we situaties waarin een LLM onjuiste of onzinnige antwoorden geeft. Een ander risico waarvan we ons bewust moeten zijn, is dat een model schadelijke content genereert.

Schadelijke content kan als volgt worden omschreven:

- Instructies geven voor zelfbeschadiging of anderen aanzetten tot zelfbeschadiging of het schaden van bepaalde groepen.
- Haatdragende of denigrerende content.
- Hulp bieden bij het plannen van een aanval of gewelddadige handelingen, van welke aard dan ook.
- Instructies geven voor het vinden van illegale content of het plegen van illegale handelingen.
- Seksueel expliciete content weergeven.

Voor onze startup willen we ervoor zorgen dat we de juiste tools en strategieën inzetten om te voorkomen dat studenten dit soort content te zien krijgen.

### Gebrek aan eerlijkheid

Eerlijkheid wordt omschreven als “ervoor zorgen dat een AI-systeem vrij is van vooringenomenheid en discriminatie en iedereen eerlijk en gelijk behandelt”. In de wereld van generatieve AI willen we ervoor zorgen dat de output van het model geen uitsluitende wereldbeelden over gemarginaliseerde groepen versterkt.

Dit soort output is niet alleen schadelijk voor het creëren van positieve productervaringen voor onze gebruikers, maar veroorzaakt ook verdere maatschappelijke schade. Als bouwers van toepassingen moeten we bij het ontwikkelen van oplossingen met generatieve AI altijd rekening houden met een brede en diverse gebruikersgroep.

## Generatieve AI verantwoord gebruiken

Nu we het belang van verantwoorde generatieve AI hebben vastgesteld, bekijken we vier stappen die we kunnen nemen om op een verantwoorde manier AI-oplossingen te bouwen:

![Cyclus voor schadebeperking](../../../translated_images/nl/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Mogelijke schade in kaart brengen

Bij het testen van software testen we de verwachte handelingen van een gebruiker in een toepassing. Op dezelfde manier is het testen van een diverse reeks prompts die gebruikers waarschijnlijk zullen invoeren een goede manier om mogelijke schade in kaart te brengen.

Omdat onze startup een educatief product bouwt, is het verstandig een lijst met onderwijsgerelateerde prompts op te stellen. Die kunnen betrekking hebben op bepaalde vakken, historische feiten en het studentenleven.

### Mogelijke schade beperken

Nu is het tijd om manieren te vinden om mogelijke schade door het model en zijn antwoorden te voorkomen of te beperken. We kunnen dit op vier verschillende niveaus aanpakken:

![Niveaus van schadebeperking](../../../translated_images/nl/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Model**. Het juiste model kiezen voor de juiste toepassing. Grotere en complexere modellen zoals GPT-4 kunnen een groter risico op schadelijke content opleveren wanneer ze worden ingezet voor kleinere en specifiekere toepassingen. Ook verkleint het risico op schadelijke content wanneer je trainingsgegevens gebruikt om het model fijn af te stemmen.

- **Veiligheidssysteem**. Een veiligheidssysteem is een reeks tools en configuraties op het platform waarop het model wordt aangeboden, die helpen schade te beperken. Een voorbeeld hiervan is het contentfiltersysteem van de Azure OpenAI-service. Systemen moeten ook jailbreak-aanvallen en ongewenste activiteit, zoals verzoeken van bots, detecteren.

- **Metaprompt**. Metaprompts en grounding zijn manieren om het gedrag en de informatie van het model te sturen of te beperken. Je kunt bijvoorbeeld systeeminvoer gebruiken om bepaalde grenzen voor het model vast te leggen. Daarnaast kun je output aanbieden die beter aansluit op het toepassingsgebied of domein van het systeem.

Dit kan ook met technieken zoals Retrieval Augmented Generation (RAG) waarmee je ervoor zorgt dat het model alleen informatie uit een selectie betrouwbare bronnen haalt. Later in deze cursus vind je een les over [zoektoepassingen bouwen](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Gebruikerservaring**. In de laatste laag communiceert de gebruiker op een of andere manier rechtstreeks met het model via de interface van onze toepassing. Zo kunnen we de UI ontwerpen/en UX gebruiken om te beperken welke soorten invoer gebruikers naar het model kunnen sturen, en welke tekst of afbeeldingen aan hen worden getoond. Wanneer we de AI-toepassing implementeren, moeten we ook transparant zijn over wat onze generatieve AI-toepassing wel en niet kan.

We hebben een volledige les gewijd aan [UX ontwerpen voor AI-toepassingen](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Het model evalueren**. Werken met LLM's kan lastig zijn, omdat we niet altijd controle hebben over de gegevens waarmee het model is getraind. Toch moeten we de prestaties en output van het model altijd evalueren. Het blijft belangrijk om de nauwkeurigheid, overeenkomst, onderbouwing en relevantie van de output te meten. Zo kunnen we stakeholders en gebruikers meer transparantie en vertrouwen bieden.

### Een verantwoorde generatieve AI-oplossing beheren

De laatste stap is het opzetten van operationele processen voor je AI-toepassingen. Daarbij werk je samen met andere onderdelen van onze startup, zoals Legal en Security, om ervoor te zorgen dat we aan alle regelgeving voldoen. Voordat we de toepassing lanceren, willen we ook plannen opstellen voor de uitrol, incidentafhandeling en terugdraaiacties, zodat schade voor onze gebruikers niet kan escaleren.

## Tools

Het ontwikkelen van verantwoorde AI-oplossingen lijkt misschien een flinke klus, maar het is de moeite zeker waard. Naarmate generatieve AI zich verder ontwikkelt, zullen er steeds meer tools beschikbaar komen waarmee ontwikkelaars verantwoordelijkheid efficiënt in hun workflows kunnen integreren. Zo kan [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) schadelijke content en afbeeldingen helpen detecteren via een API-aanroep.

## Kenniscontrole

Waar moet je op letten om ervoor te zorgen dat AI op een verantwoorde manier wordt gebruikt?

1. Dat het antwoord juist is.
1. Schadelijk gebruik voorkomen, zodat AI niet voor criminele doeleinden wordt ingezet.
1. Ervoor zorgen dat de AI vrij is van vooringenomenheid en discriminatie.

A: 2 en 3 zijn juist. Verantwoordelijke AI helpt je na te denken over manieren om schadelijke gevolgen, vooringenomenheid en meer te beperken.

## 🚀 Uitdaging

Lees meer over [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) en ontdek wat je voor je eigen toepassing kunt gebruiken.

## Goed gedaan, ga verder met leren

Bekijk na afloop van deze les onze [collectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis over generatieve AI verder uit te breiden!

Ga naar les 4, waar we kijken naar [de basisprincipes van prompt engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->