# UX ontwerpen voor AI-toepassingen

[![UX ontwerpen voor AI-toepassingen](../../../translated_images/nl/12-lesson-banner.c53c3c7c802e8f56.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/VKbCejSICA8?si=MKj7GQYHfXRZyWW6)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

Gebruikerservaring is een zeer belangrijk aspect van het bouwen van apps. Gebruikers moeten je app efficiënt kunnen gebruiken om taken uit te voeren. Efficiëntie is één ding, maar je moet apps ook zo ontwerpen dat iedereen ze kan gebruiken en ze _toegankelijk worden_. In dit hoofdstuk richten we ons op dit aspect, zodat je hopelijk een app ontwerpt die mensen kunnen én willen gebruiken.

## Inleiding

Gebruikerservaring is de manier waarop een gebruiker interactie heeft met en gebruikmaakt van een bepaald product of een bepaalde dienst, of dat nu een systeem, hulpmiddel of ontwerp is. Bij het ontwikkelen van AI-toepassingen richten ontwikkelaars zich niet alleen op een effectieve gebruikerservaring, maar ook op ethiek. In deze les bespreken we hoe je toepassingen voor kunstmatige intelligentie (AI) bouwt die inspelen op de behoeften van gebruikers.

De les behandelt de volgende onderwerpen:

- Inleiding tot gebruikerservaring en inzicht in de behoeften van gebruikers
- AI-toepassingen ontwerpen die vertrouwen en transparantie bevorderen
- AI-toepassingen ontwerpen die samenwerking en feedback bevorderen

## Leerdoelen

Na deze les kun je:

- begrijpen hoe je AI-toepassingen bouwt die voldoen aan de behoeften van gebruikers.
- AI-toepassingen ontwerpen die vertrouwen en samenwerking bevorderen.

### Vereiste voorkennis

Neem de tijd om meer te lezen over [gebruikerservaring en design thinking.](https://learn.microsoft.com/training/modules/ux-design?WT.mc_id=academic-105485-koreyst)

## Inleiding tot gebruikerservaring en inzicht in de behoeften van gebruikers

In onze fictieve onderwijsstartup hebben we twee hoofdgroepen gebruikers: docenten en leerlingen. Beide groepen hebben unieke behoeften. Bij gebruikersgericht ontwerpen staan de gebruikers centraal, zodat producten relevant en nuttig zijn voor de mensen voor wie ze bedoeld zijn.

De toepassing moet **nuttig, betrouwbaar, toegankelijk en prettig** zijn om een goede gebruikerservaring te bieden.

### Bruikbaarheid

Nuttig zijn betekent dat de toepassing functionaliteit biedt die aansluit op het beoogde doel, zoals het automatiseren van het nakijkproces of het maken van flashcards om te studeren. Een toepassing die het nakijkproces automatiseert, moet het werk van leerlingen nauwkeurig en efficiënt kunnen beoordelen op basis van vooraf vastgestelde criteria. Een toepassing die flashcards maakt om te studeren, moet op basis van de gegevens relevante en gevarieerde vragen kunnen genereren.

### Betrouwbaarheid

Betrouwbaar zijn betekent dat de toepassing de taak consistent en zonder fouten kan uitvoeren. AI is echter, net als mensen, niet perfect en kan fouten maken. Toepassingen kunnen fouten of onverwachte situaties tegenkomen waarvoor menselijke tussenkomst of correctie nodig is. Hoe ga je met fouten om? In het laatste gedeelte van deze les bespreken we hoe AI-systemen en -toepassingen worden ontworpen om samenwerking en feedback mogelijk te maken.

### Toegankelijkheid

Toegankelijk zijn betekent dat de gebruikerservaring ook beschikbaar is voor gebruikers met uiteenlopende mogelijkheden, waaronder mensen met een beperking, zodat niemand wordt buitengesloten. Door de richtlijnen en principes voor toegankelijkheid te volgen, worden AI-oplossingen inclusiever, bruikbaarder en nuttiger voor alle gebruikers.

### Prettig gebruik

Prettig zijn betekent dat de toepassing fijn is om te gebruiken. Een aantrekkelijke gebruikerservaring kan een positief effect hebben op gebruikers, hen aanmoedigen om terug te keren naar de toepassing en de bedrijfsomzet verhogen.

![afbeelding die UX-aandachtspunten bij AI illustreert](../../../translated_images/nl/uxinai.d5b4ed690f5cefff.webp?WT.mc_id=academic-105485-koreyst)

Niet elke uitdaging kan met AI worden opgelost. AI kan je gebruikerservaring verbeteren, bijvoorbeeld door handmatige taken te automatiseren of gebruikerservaringen te personaliseren.

## AI-toepassingen ontwerpen voor vertrouwen en transparantie

Vertrouwen opbouwen is essentieel bij het ontwerpen van AI-toepassingen. Vertrouwen zorgt ervoor dat een gebruiker erop kan rekenen dat de toepassing het werk uitvoert, consistent resultaten levert en resultaten geeft die aansluiten op de behoeften van de gebruiker. Op dit gebied bestaat het risico op wantrouwen en overmatig vertrouwen. Wantrouwen ontstaat wanneer een gebruiker weinig of geen vertrouwen heeft in een AI-systeem, waardoor die de toepassing afwijst. Overmatig vertrouwen ontstaat wanneer een gebruiker de mogelijkheden van een AI-systeem overschat en er daardoor te veel op vertrouwt. Een geautomatiseerd beoordelingssysteem kan bijvoorbeeld bij overmatig vertrouwen ertoe leiden dat een docent sommige werkstukken niet controleert om na te gaan of het systeem goed werkt. Dit kan leiden tot oneerlijke of onjuiste cijfers voor leerlingen, of tot gemiste kansen om feedback te geven en verbeteringen aan te brengen.

Twee manieren om vertrouwen centraal te stellen in het ontwerp zijn uitlegbaarheid en controle.

### Uitlegbaarheid

Wanneer AI helpt bij het nemen van beslissingen, zoals het overdragen van kennis aan toekomstige generaties, is het essentieel dat docenten en ouders begrijpen hoe AI-beslissingen tot stand komen. Dat is uitlegbaarheid: begrijpen hoe AI-toepassingen beslissingen nemen. Bij het ontwerpen voor uitlegbaarheid voeg je details toe die laten zien hoe AI tot de uitvoer is gekomen. Gebruikers moeten weten dat de uitvoer door AI is gegenereerd en niet door een mens. Zeg bijvoorbeeld niet: "Begin nu een chat met je docent", maar: "Gebruik een AI-docent die zich aanpast aan je behoeften en je helpt in je eigen tempo te leren."

![een startpagina van een app met een duidelijke illustratie van uitlegbaarheid bij AI-toepassingen](../../../translated_images/nl/explanability-in-ai.134426a96b498fbf.webp?WT.mc_id=academic-105485-koreyst)

Een ander voorbeeld is de manier waarop AI gebruikersgegevens en persoonlijke gegevens gebruikt. Een gebruiker met de persona leerling kan bijvoorbeeld beperkingen hebben die bij die persona horen. De AI kan mogelijk geen antwoorden op vragen geven, maar kan de gebruiker wel helpen na te denken over hoe die een probleem kan oplossen.

![AI beantwoordt vragen op basis van de persona](../../../translated_images/nl/solving-questions.b7dea1604de0cbd2.webp?WT.mc_id=academic-105485-koreyst)

Een laatste belangrijk onderdeel van uitlegbaarheid is het vereenvoudigen van uitleg. Leerlingen en docenten zijn mogelijk geen AI-experts. Daarom moet uitleg over wat de toepassing wel en niet kan eenvoudig en begrijpelijk zijn.

![vereenvoudigde uitleg over de mogelijkheden van AI](../../../translated_images/nl/simplified-explanations.4679508a406c3621.webp?WT.mc_id=academic-105485-koreyst)

### Controle

Generatieve AI zorgt voor samenwerking tussen AI en de gebruiker. Een gebruiker kan bijvoorbeeld prompts aanpassen om verschillende resultaten te krijgen. Nadat een resultaat is gegenereerd, moeten gebruikers het ook kunnen aanpassen, zodat ze een gevoel van controle hebben. Wanneer je bijvoorbeeld Microsoft Copilot gebruikt (voorheen Bing Chat), kun je je prompt aanpassen aan de gewenste indeling, toon en lengte. Je kunt ook wijzigingen aanbrengen en het resultaat aanpassen, zoals hieronder te zien is:

![Bing-zoekresultaten met opties om de prompt en uitvoer aan te passen](../../../translated_images/nl/bing1.293ae8527dbe2789.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

Een andere functie van Microsoft Copilot waarmee gebruikers controle over de toepassing krijgen, is de mogelijkheid om toestemming te geven voor of af te zien van het gebruik van gegevens door AI. Bij een schooltoepassing wil een leerling misschien zowel de eigen aantekeningen als het lesmateriaal van docenten gebruiken om te studeren.

![Bing-zoekresultaten met opties om de prompt en uitvoer aan te passen](../../../translated_images/nl/bing2.309f4845528a88c2.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

> Bij het ontwerpen van AI-toepassingen is het belangrijk om bewust te voorkomen dat gebruikers er te veel op vertrouwen en onrealistische verwachtingen van de mogelijkheden ervan krijgen. Een manier om dit te doen is enige wrijving in te bouwen tussen de prompts en de resultaten. Herinner de gebruiker eraan dat dit AI is en geen medemens

## AI-toepassingen ontwerpen voor samenwerking en feedback

Zoals eerder vermeld, zorgt generatieve AI voor samenwerking tussen de gebruiker en AI. Meestal voert een gebruiker een prompt in en genereert de AI een resultaat. Wat als het resultaat onjuist is? Hoe gaat de toepassing om met fouten? Geeft de AI de gebruiker de schuld of neemt die de tijd om de fout uit te leggen?

AI-toepassingen moeten zo worden gebouwd dat ze feedback kunnen ontvangen en geven. Dit helpt niet alleen het AI-systeem te verbeteren, maar bouwt ook vertrouwen op bij gebruikers. Neem een feedbacklus op in het ontwerp. Een voorbeeld is een eenvoudige duim omhoog of omlaag bij het resultaat.

Een andere manier om hiermee om te gaan, is duidelijk te communiceren over de mogelijkheden en beperkingen van het systeem. Wanneer een gebruiker een fout maakt door iets te vragen wat buiten de mogelijkheden van AI valt, moet er ook een manier zijn om daarmee om te gaan, zoals hieronder te zien is.

![Feedback geven en fouten afhandelen](../../../translated_images/nl/feedback-loops.7955c134429a9466.webp?WT.mc_id=academic-105485-koreyst)

Systeemfouten komen vaak voor bij toepassingen. Soms heeft de gebruiker hulp nodig met informatie die buiten het bereik van AI valt, of is er een limiet aan het aantal vragen/of onderwerpen waarvoor een gebruiker samenvattingen kan genereren. Een AI-toepassing die is getraind met gegevens over een beperkt aantal onderwerpen, bijvoorbeeld geschiedenis en wiskunde, kan mogelijk geen vragen over aardrijkskunde beantwoorden. Om dit te voorkomen, kan het AI-systeem bijvoorbeeld reageren met: "Sorry, ons product is getraind met gegevens over de volgende onderwerpen: .... Ik kan je vraag niet beantwoorden."

AI-toepassingen zijn niet perfect en zullen daarom fouten maken. Zorg er bij het ontwerpen van je toepassingen voor dat gebruikers feedback kunnen geven en dat fouten op een eenvoudige en begrijpelijke manier worden afgehandeld.

## Opdracht

Neem een AI-app die je tot nu toe hebt gebouwd en overweeg de onderstaande stappen erin toe te passen:

- **Prettig gebruik:** Bedenk hoe je je app prettiger kunt maken. Voeg je overal uitleg toe? Moedig je de gebruiker aan om op ontdekking te gaan? Hoe formuleer je je foutmeldingen?

- **Bruikbaarheid:** Bouw een webapp. Zorg ervoor dat je app zowel met een muis als met een toetsenbord te bedienen is.

- **Vertrouwen en transparantie:** Vertrouw de AI en de uitvoer ervan niet volledig. Bedenk hoe je een mens aan het proces kunt toevoegen om de uitvoer te controleren. Overweeg en implementeer ook andere manieren om vertrouwen en transparantie te bevorderen.

- **Controle:** Geef de gebruiker controle over de gegevens die die aan de toepassing verstrekt. Implementeer een manier waarop een gebruiker toestemming kan geven voor of afzien van gegevensverzameling in de AI-toepassing.

<!-- ## [Post-lecture quiz](../../../12-designing-ux-for-ai-applications/quiz-url) -->

## Ga verder met leren!

Bekijk na het afronden van deze les onze [leercollectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

Ga naar les 13. Daar bekijken we hoe je [AI-toepassingen beveiligt](../13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->