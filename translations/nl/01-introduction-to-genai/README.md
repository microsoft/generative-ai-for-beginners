# Inleiding tot generatieve AI en grote taalmodellen

[![Inleiding tot generatieve AI en grote taalmodellen](../../../translated_images/nl/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

Generatieve AI is kunstmatige intelligentie die tekst, afbeeldingen en andere soorten content kan genereren. Wat deze technologie fantastisch maakt, is dat AI voor iedereen toegankelijk wordt: iedereen kan ermee aan de slag met niet meer dan een tekstprompt, een zin geschreven in natuurlijke taal. Je hoeft geen taal zoals Java of SQL te leren om iets nuttigs te doen. Je hoeft alleen maar je eigen taal te gebruiken, aan te geven wat je wilt, en een AI-model doet een suggestie. De toepassingen en de impact hiervan zijn enorm: je kunt in enkele seconden rapporten schrijven of begrijpen, applicaties schrijven en nog veel meer.

In dit lesprogramma onderzoeken we hoe onze startup generatieve AI inzet om nieuwe mogelijkheden in het onderwijs te ontsluiten, en hoe we omgaan met de onvermijdelijke uitdagingen die samenhangen met de maatschappelijke gevolgen van de toepassing ervan en de beperkingen van de technologie.

## Inleiding

In deze les behandelen we:

- Inleiding tot het bedrijfsscenario: het idee en de missie van onze startup.
- Generatieve AI en hoe we bij het huidige technologische landschap zijn uitgekomen.
- De werking van een groot taalmodel.
- De belangrijkste mogelijkheden en praktische toepassingen van grote taalmodellen.

## Leerdoelen

Na afloop van deze les begrijp je:

- Wat generatieve AI is en hoe grote taalmodellen werken.
- Hoe je grote taalmodellen kunt inzetten voor verschillende toepassingen, met de nadruk op scenario's in het onderwijs.

## Scenario: onze onderwijsstartup

Generatieve kunstmatige intelligentie (AI) vertegenwoordigt het hoogtepunt van AI-technologie en verlegt de grenzen van wat ooit onmogelijk werd geacht. Generatieve AI-modellen hebben verschillende mogelijkheden en toepassingen, maar in dit lesprogramma onderzoeken we hoe ze het onderwijs revolutioneren aan de hand van een fictieve startup. We zullen naar deze startup verwijzen als _onze startup_. Onze startup is actief in het onderwijs en heeft de ambitieuze missie om

> _leren wereldwijd toegankelijker te maken, gelijke toegang tot onderwijs te waarborgen en elke leerling gepersonaliseerde leerervaringen te bieden, afgestemd op diens behoeften_.

Ons startupteam beseft dat we dit doel niet kunnen bereiken zonder een van de krachtigste hulpmiddelen van deze tijd in te zetten: grote taalmodellen (LLM's).

Generatieve AI zal naar verwachting de manier waarop we tegenwoordig leren en lesgeven revolutioneren. Leerlingen krijgen virtuele docenten tot hun beschikking die 24 uur per dag grote hoeveelheden informatie en voorbeelden kunnen bieden, terwijl docenten innovatieve hulpmiddelen kunnen inzetten om hun leerlingen te beoordelen en feedback te geven.

![Vijf jonge leerlingen kijken naar een monitor - afbeelding van DALLE2](../../../translated_images/nl/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Laten we om te beginnen enkele basisbegrippen en termen definiëren die we in dit lesprogramma zullen gebruiken.

## Hoe zijn we bij generatieve AI uitgekomen?

Ondanks de buitengewone _hype_ die de recente aankondiging van generatieve AI-modellen heeft veroorzaakt, wordt er al tientallen jaren aan deze technologie gewerkt; de eerste onderzoeksinspanningen dateren uit de jaren 60. We zijn nu op een punt gekomen waarop AI menselijke cognitieve vaardigheden heeft, zoals het voeren van gesprekken, bijvoorbeeld met [OpenAI ChatGPT](https://openai.com/chatgpt) of [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst), dat ook een GPT-model gebruikt voor de conversatiefunctie van de webzoekfunctie.

Even terug in de tijd: de allereerste prototypes van AI bestonden uit chatbots die tekst invoerden en gebruikmaakten van een kennisbank. Die kennisbank was samengesteld uit informatie van een groep experts en opgeslagen in een computer. Antwoorden uit de kennisbank werden geactiveerd door trefwoorden in de ingevoerde tekst.
Al snel werd echter duidelijk dat zo'n aanpak met chatbots die tekst invoerden niet goed schaalbaar was.

### Een statistische benadering van AI: machinelearning

In de jaren 90 kwam er een keerpunt met de toepassing van een statistische benadering voor tekstanalyse. Dit leidde tot de ontwikkeling van nieuwe algoritmen, bekend als machinelearning, die patronen uit gegevens kunnen leren zonder expliciet geprogrammeerd te zijn. Dankzij deze benadering kunnen machines het menselijk taalbegrip nabootsen: een statistisch model wordt getraind met combinaties van tekst en labels, zodat het onbekende invoertekst kan classificeren met een vooraf bepaald label dat de bedoeling van het bericht weergeeft.

### Neurale netwerken en moderne virtuele assistenten

De technologische ontwikkeling van hardware heeft de afgelopen jaren onderzoek naar AI gestimuleerd. Hardware kan steeds grotere hoeveelheden gegevens en complexere berekeningen verwerken, wat heeft geleid tot de ontwikkeling van geavanceerde machinelearningalgoritmen die bekendstaan als neurale netwerken of deep-learningalgoritmen.

Neurale netwerken (en met name recurrente neurale netwerken (RNN's)) hebben de natuurlijke taalverwerking aanzienlijk verbeterd. Hierdoor kan de betekenis van tekst beter worden weergegeven en wordt rekening gehouden met de context van een woord in een zin.

Deze technologie vormde de basis voor de virtuele assistenten die in het eerste decennium van deze eeuw ontstonden. Ze waren zeer goed in het interpreteren van mensentaal, het herkennen van een behoefte en het uitvoeren van een actie om daaraan te voldoen, bijvoorbeeld door een vooraf opgesteld script te gebruiken of een externe dienst aan te roepen.

### Generatieve AI vandaag de dag

Zo zijn we uitgekomen bij de generatieve AI van vandaag, die kan worden gezien als een deelgebied van deep learning.

![AI, ML, DL en generatieve AI](../../../translated_images/nl/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

Na tientallen jaren onderzoek op het gebied van AI heeft een nieuwe modelarchitectuur, genaamd _Transformer_ de beperkingen van RNN's overwonnen: deze architectuur kan veel langere tekstsequenties als invoer verwerken. Transformers zijn gebaseerd op het aandachtsmechanisme, waarmee het model verschillende gewichten kan toekennen aan de invoer die het ontvangt en meer aandacht kan besteden aan de plekken waar de meest relevante informatie staat, ongeacht de volgorde ervan in de tekstsequentie.

De meeste recente generatieve AI-modellen, ook bekend als grote taalmodellen (LLM's), omdat ze met tekstinvoer en -uitvoer werken, zijn inderdaad op deze architectuur gebaseerd. Interessant aan deze modellen is dat ze zijn getraind met een enorme hoeveelheid ongelabelde gegevens uit uiteenlopende bronnen, zoals boeken, artikelen en websites. Daardoor kunnen ze worden aangepast aan allerlei taken en grammaticaal correcte tekst genereren die enigszins creatief aandoet. Ze hebben niet alleen het vermogen van een machine om invoertekst te 'begrijpen' enorm verbeterd, maar ook het vermogen mogelijk gemaakt om originele antwoorden in mensentaal te genereren.

## Hoe werken grote taalmodellen?

In het volgende hoofdstuk verkennen we verschillende soorten generatieve AI-modellen. Maar laten we nu bekijken hoe grote taalmodellen werken, met de nadruk op OpenAI GPT (Generative Pre-trained Transformer) -modellen.

- **Tokenizer: tekst omzetten in getallen**: Grote taalmodellen ontvangen tekst als invoer en genereren tekst als uitvoer. Omdat het statistische modellen zijn, werken ze echter veel beter met getallen dan met tekstsequenties. Daarom wordt alle invoer eerst verwerkt door een tokenizer, voordat die naar het kernmodel gaat. Een token is een stukje tekst dat uit een variabel aantal tekens bestaat. De belangrijkste taak van de tokenizer is dan ook om de invoer op te splitsen in een reeks tokens. Vervolgens wordt elk token gekoppeld aan een tokenindex: de gehele getalcode voor het oorspronkelijke stukje tekst.

![Voorbeeld van tokenisatie](../../../translated_images/nl/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **Uitvoertokens voorspellen**: Op basis van n invoertokens (waarbij de maximale waarde van n per model verschilt), kan het model één token als uitvoer voorspellen. Dit token wordt vervolgens opgenomen in de invoer voor de volgende iteratie. Zo ontstaat een steeds groter invoervenster, wat zorgt voor een betere gebruikerservaring doordat je één (of meerdere) zinnen als antwoord krijgt. Dit verklaart waarom je misschien hebt gemerkt dat ChatGPT soms midden in een zin lijkt te stoppen, als je ermee hebt geëxperimenteerd.

- **Selectieproces en kansverdeling**: Het model kiest het uitvoertoken op basis van de kans dat het volgt op de huidige tekstsequentie. Het model voorspelt namelijk een kansverdeling over alle mogelijke 'volgende tokens', berekend op basis van de trainingsgegevens. Het token met de hoogste kans wordt echter niet altijd gekozen uit de resulterende verdeling. Bij deze keuze wordt een zekere mate van willekeur toegevoegd, waardoor het model niet-deterministisch werkt: bij dezelfde invoer krijgen we niet precies dezelfde uitvoer. Deze willekeur bootst het creatieve denkproces na en kan worden ingesteld met een modelparameter die temperatuur wordt genoemd.

## Hoe kan onze startup grote taalmodellen inzetten?

Nu we beter begrijpen hoe een groot taalmodel werkt, bekijken we enkele praktische voorbeelden van veelvoorkomende taken die deze modellen goed kunnen uitvoeren, met ons bedrijfsscenario in gedachten.
We hebben gezegd dat de belangrijkste mogelijkheid van een groot taalmodel is _tekst te genereren op basis van natuurlijke-taalinvoer, vanaf nul_.

Maar wat voor soort tekstinvoer en -uitvoer?
De invoer van een groot taalmodel wordt een prompt genoemd en de uitvoer een voltooiing. Die term verwijst naar de manier waarop het model het volgende token genereert om de huidige invoer aan te vullen. We gaan uitgebreid in op wat een prompt is en hoe je die ontwerpt om het meeste uit ons model te halen. Voor nu volstaat het om te zeggen dat een prompt het volgende kan bevatten:

- Een **instructie** die aangeeft welk soort uitvoer we van het model verwachten. Soms bevat deze instructie voorbeelden of aanvullende gegevens.

  1. Een artikel, boek of productrecensies samenvatten en inzichten halen uit ongestructureerde gegevens.
    
    ![Voorbeeld van samenvatten](../../../translated_images/nl/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Creatieve ideeën bedenken en een artikel, essay, opdracht of iets anders ontwerpen.
      
     ![Voorbeeld van creatief schrijven](../../../translated_images/nl/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- Een **vraag**, gesteld in de vorm van een gesprek met een agent.
  
  ![Voorbeeld van een gesprek](../../../translated_images/nl/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- Een stuk **aan te vullen tekst**, waarbij impliciet om schrijfhulp wordt gevraagd.
  
  ![Voorbeeld van tekst aanvullen](../../../translated_images/nl/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- Een stuk **code** met het verzoek om die uit te leggen en te documenteren, of een opmerking met het verzoek code te genereren die een specifieke taak uitvoert.
  
  ![Codeervoorbeeld](../../../translated_images/nl/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

De bovenstaande voorbeelden zijn vrij eenvoudig en vormen geen uitputtende demonstratie van de mogelijkheden van grote taalmodellen. Ze laten zien wat generatieve AI kan betekenen, in het bijzonder, maar niet uitsluitend, in onderwijscontexten.

De uitvoer van een generatief AI-model is bovendien niet perfect. Soms werkt de creativiteit van het model juist averechts, met uitvoer als resultaat die een menselijke gebruiker kan opvatten als een verdraaiing van de werkelijkheid, of die aanstootgevend kan zijn. Generatieve AI is niet intelligent, althans niet volgens de ruimere definitie van intelligentie, die kritisch en creatief redeneren en emotionele intelligentie omvat. De uitvoer is niet deterministisch en ook niet betrouwbaar: verzinsels, zoals onjuiste verwijzingen, inhoud en beweringen, kunnen worden vermengd met correcte informatie en op een overtuigende en zelfverzekerde manier worden gepresenteerd. In de volgende lessen behandelen we al deze beperkingen en bekijken we wat we kunnen doen om ze te beperken.

## Opdracht

Lees meer over [generatieve AI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) en probeer een gebied te vinden waar je generatieve AI aan zou toevoegen terwijl die er nu nog niet wordt gebruikt. Hoe zou de impact verschillen van de 'ouderwetse' aanpak? Kun je iets doen wat voorheen niet kon, of gaat het sneller? Schrijf een samenvatting van 300 woorden over hoe jouw ideale AI-startup eruit zou zien. Gebruik kopjes als 'Probleem', 'Hoe ik AI zou gebruiken' en 'Impact', en eventueel ook een bedrijfsplan.

Als je deze opdracht hebt gemaakt, ben je misschien zelfs klaar om je aan te melden bij de incubator van Microsoft: [Microsoft for Startups Founders Hub](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) we bieden tegoed voor Azure en OpenAI, begeleiding en nog veel meer. Neem een kijkje!

## Kennistest

Wat is waar over grote taalmodellen?

1. Je krijgt elke keer precies hetzelfde antwoord.
1. Het voert taken perfect uit, is goed in optellen, produceert werkende code enzovoort.
1. Het antwoord kan verschillen, zelfs als je dezelfde prompt gebruikt. Het is ook heel geschikt om een eerste versie van iets te maken, of het nu tekst of code is. Je moet het resultaat wel verbeteren.

A: 3. Een LLM is niet-deterministisch en de uitvoer varieert. Je kunt die variatie echter beïnvloeden met een temperatuurinstelling. Verwacht ook niet dat het alles perfect doet: het neemt het zware werk voor je uit handen. Vaak krijg je een goede eerste poging die je vervolgens geleidelijk moet verbeteren.

## Goed gedaan! Vervolg je reis

Bekijk na afloop van deze les onze [collectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

Ga naar les 2, waarin we bekijken hoe je [verschillende soorten LLM's kunt verkennen en vergelijken](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->