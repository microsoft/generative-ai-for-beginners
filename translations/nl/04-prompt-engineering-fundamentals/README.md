# Grondbeginselen van prompt engineering

[![Grondbeginselen van prompt engineering](../../../translated_images/nl/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Inleiding
Deze module behandelt essentiële concepten en technieken voor het maken van effectieve prompts voor generatieve AI-modellen. Ook de manier waarop je je prompt aan een LLM formuleert, is van belang. Een zorgvuldig opgestelde prompt kan een antwoord van hogere kwaliteit opleveren. Maar wat betekenen termen als _prompt_ en _prompt engineering_ ? En hoe verbeter ik de _invoer_ die ik naar de LLM stuur? Dat zijn de vragen die we in dit hoofdstuk en het volgende proberen te beantwoorden.

_Generatieve AI_ kan nieuwe inhoud maken (bijvoorbeeld tekst, afbeeldingen, audio, code enz.) als antwoord op verzoeken van gebruikers. Dat gebeurt met behulp van _grote taalmodellen_ zoals GPT van OpenAI, de ("Generative Pre-trained Transformer"-) reeks, die zijn getraind op het gebruik van natuurlijke taal en code.

Gebruikers kunnen nu met deze modellen communiceren via vertrouwde methoden zoals chat, zonder technische kennis of training nodig te hebben. De modellen zijn _promptgebaseerd_ : gebruikers sturen een tekstinvoer, een (prompt) en ontvangen het AI-antwoord, de (voltooiing). Daarna kunnen ze in gesprekken met meerdere beurten herhaaldelijk met de AI chatten en hun prompt verfijnen totdat het antwoord aan hun verwachtingen voldoet.

"Prompts" zijn nu de belangrijkste _programmeerinterface_ voor generatieve AI-apps: ze vertellen de modellen wat ze moeten doen en beïnvloeden de kwaliteit van de gegeven antwoorden. "Prompt engineering" is een snelgroeiend studiegebied dat zich richt op het _ontwerpen en optimaliseren_ van prompts om op grote schaal consistente antwoorden van hoge kwaliteit te leveren.

## Leerdoelen

In deze les leren we wat prompt engineering is, waarom het belangrijk is en hoe we effectievere prompts kunnen maken voor een bepaald model en toepassingsdoel. We behandelen de basisconcepten en best practices voor prompt engineering en maken kennis met een interactieve Jupyter Notebooks-"sandbox" waarin we deze concepten op echte voorbeelden kunnen toepassen.

Aan het einde van deze les kunnen we:

1. Uitleggen wat prompt engineering is en waarom het belangrijk is.
2. De onderdelen van een prompt beschrijven en uitleggen hoe ze worden gebruikt.
3. Best practices en technieken voor prompt engineering leren.
4. De geleerde technieken toepassen op echte voorbeelden met een OpenAI-eindpunt.

## Belangrijke termen

Prompt engineering: de praktijk van het ontwerpen en verfijnen van invoer om AI-modellen naar gewenste uitvoer te leiden.
Tokenisatie: het proces waarbij tekst wordt omgezet in kleinere eenheden, tokens genoemd, die een model kan begrijpen en verwerken.
Op instructies afgestemde LLM's: grote taalmodellen (LLM's) die met specifieke instructies zijn verfijnd om de nauwkeurigheid en relevantie van hun antwoorden te verbeteren.

## Oefenomgeving

Prompt engineering is momenteel meer kunst dan wetenschap. De beste manier om er meer gevoel voor te krijgen, is _meer oefenen_ en een aanpak van proberen en bijstellen hanteren, waarbij kennis van het toepassingsdomein wordt gecombineerd met aanbevolen technieken en modelspecifieke optimalisaties.

Het Jupyter Notebook bij deze les biedt een _sandbox_ waarin je kunt uitproberen wat je leert, terwijl je bezig bent of als onderdeel van de code-uitdaging aan het einde. Om de oefeningen uit te voeren, heb je het volgende nodig:

1. **Een Azure OpenAI API-sleutel** - het service-eindpunt voor een geïmplementeerde LLM.
2. **Een Python-runtime** - waarin het Notebook kan worden uitgevoerd.
3. **Lokale omgevingsvariabelen** - _voltooi nu de [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) stappen om alles gereed te maken_.

Het notebook bevat _start-_ oefeningen, maar je wordt aangemoedigd om zelf _Markdown-_ (beschrijvingen) en _code-_ (promptverzoeken) secties toe te voegen om meer voorbeelden of ideeën uit te proberen en je gevoel voor promptontwerp te ontwikkelen.

## Geïllustreerde gids

Wil je een overzicht van de inhoud van deze les voordat je erin duikt? Bekijk dan deze geïllustreerde gids, die je een indruk geeft van de belangrijkste onderwerpen en de belangrijkste inzichten om over na te denken. De routekaart van de les leidt je van het begrijpen van de basisconcepten en uitdagingen naar het aanpakken ervan met relevante technieken en best practices voor prompt engineering. Houd er rekening mee dat het gedeelte "Geavanceerde technieken" in deze gids verwijst naar de inhoud in het _volgende_ hoofdstuk van dit lesprogramma.

![Geïllustreerde gids voor prompt engineering](../../../translated_images/nl/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Onze startup

Laten we het nu hebben over hoe _dit onderwerp_ verband houdt met de missie van onze startup om [AI-innovatie naar het onderwijs te brengen](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). We willen AI-toepassingen bouwen voor _gepersonaliseerd leren_ — laten we dus bedenken hoe verschillende gebruikers van onze toepassing prompts zouden kunnen "ontwerpen":

- **Beheerders** kunnen de AI vragen om _curriculumgegevens te analyseren en hiaten in de dekking te vinden_. De AI kan de resultaten samenvatten of ze met code visualiseren.
- **Onderwijsgevenden** kunnen de AI vragen om _een lesplan te maken voor een bepaalde doelgroep en een bepaald onderwerp_. De AI kan het gepersonaliseerde plan in een opgegeven indeling maken.
- **Leerlingen** kunnen de AI vragen om _hen bij een moeilijk vak te begeleiden_. De AI kan leerlingen nu begeleiden met lessen, hints en voorbeelden die op hun niveau zijn afgestemd.

Dat is nog maar het topje van de ijsberg. Bekijk [Prompts voor het onderwijs](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — een open source-bibliotheek met prompts, samengesteld door onderwijsexperts — voor een breder beeld van de mogelijkheden! _Probeer enkele van die prompts uit in de sandbox of gebruik de OpenAI Playground om te zien wat er gebeurt!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Wat is prompt engineering?

We begonnen deze les met de definitie van **prompt engineering** als het proces van _het ontwerpen en optimaliseren van_ tekstuele invoer (prompts) om consistente antwoorden van hoge kwaliteit te leveren (voltooiingen) voor een bepaald toepassingsdoel en model. We kunnen dit zien als een proces in twee stappen:

- _ontwerpen_ van de eerste prompt voor een bepaald model en doel
- _verfijnen_ van de prompt door herhaling om de kwaliteit van het antwoord te verbeteren

Dit is noodzakelijkerwijs een proces van proberen en bijstellen dat intuïtie en inspanning van de gebruiker vereist om optimale resultaten te behalen. Waarom is het dan belangrijk? Om die vraag te beantwoorden, moeten we eerst drie concepten begrijpen:

- _Tokenisatie_ = hoe het model de prompt "ziet"
- _Basismodellen van LLM's_ = hoe het basismodel een prompt "verwerkt"
- _Op instructies afgestemde LLM's_ = hoe het model nu "taken" kan herkennen

### Tokenisatie

Een LLM ziet prompts als een _reeks tokens_ waarbij verschillende modellen (of versies van een model) dezelfde prompt op verschillende manieren kunnen tokeniseren. Omdat LLM's op tokens zijn getraind (en niet op ruwe tekst), heeft de manier waarop prompts worden getokeniseerd rechtstreeks invloed op de kwaliteit van het gegenereerde antwoord.

Probeer hulpmiddelen zoals de [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) hieronder om een gevoel te krijgen voor hoe tokenisatie werkt. Voer je prompt in en kijk hoe die wordt omgezet in tokens. Let daarbij op de verwerking van witruimtetekens en leestekens. Dit voorbeeld toont een oudere LLM, (GPT-3) dus een nieuwere modelversie kan een ander resultaat opleveren.

![Tokenisatie](../../../translated_images/nl/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Concept: basismodellen

Zodra een prompt is getokeniseerd, is de belangrijkste functie van de ["basis-LLM"](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (of het basismodel) het voorspellen van de volgende token in die reeks. Omdat LLM's op enorme tekstdatasets zijn getraind, hebben ze een goed beeld van de statistische verbanden tussen tokens en kunnen ze die voorspelling met enige zekerheid doen. Houd er rekening mee dat ze de _betekenis_ van de woorden in de prompt of token niet begrijpen; ze zien alleen een patroon dat ze met hun volgende voorspelling kunnen "aanvullen". Ze kunnen de reeks blijven voorspellen totdat de gebruiker ingrijpt of een vooraf ingestelde voorwaarde is bereikt.

Wil je zien hoe aanvullen op basis van prompts werkt? Voer de bovenstaande prompt in de [Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) in met de standaardinstellingen. Het systeem is zo ingesteld dat het prompts als informatieverzoeken behandelt, dus je zou een aanvulling moeten zien die bij deze context past.

Maar wat als de gebruiker iets specifieks wil zien dat aan bepaalde criteria of een taakdoel voldoet? Dan komen _op instructies afgestemde_ LLM's in beeld.

![Chatvoltooiing met een basis-LLM](../../../translated_images/nl/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Concept: op instructies afgestemde LLM's

Een [op instructies afgestemde LLM](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) begint met het basismodel en verfijnt dit met voorbeelden of invoer-/uitvoerparen (zoals "berichten" met meerdere beurten) die duidelijke instructies kunnen bevatten, waarna de AI probeert die instructies in het antwoord te volgen.

Hiervoor worden technieken gebruikt zoals reinforcement learning met menselijke feedback (RLHF) waarmee het model kan leren om _instructies te volgen_ en _van feedback te leren_ zodat het antwoorden geeft die beter geschikt zijn voor praktische toepassingen en beter aansluiten bij de doelen van gebruikers.

Laten we het uitproberen: ga terug naar de prompt hierboven, maar wijzig nu het _systeembericht_ om de volgende instructie als context op te geven:

> _Vat de inhoud die je krijgt samen voor een leerling uit groep 4. Houd het resultaat bij één alinea met 3-5 opsommingstekens._

Zie je hoe het resultaat nu is afgestemd op het gewenste doel en de gewenste indeling? Een onderwijsgevende kan dit antwoord nu rechtstreeks gebruiken in de slides voor die les.

![Chatvoltooiing met een op instructies afgestemde LLM](../../../translated_images/nl/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Waarom hebben we prompt engineering nodig?

Nu we weten hoe LLM's prompts verwerken, gaan we het hebben over _waarom_ we prompt engineering nodig hebben. Het antwoord is dat de huidige LLM's een aantal uitdagingen met zich meebrengen, waardoor het lastiger is om _betrouwbare en consistente voltooiingen_ te verkrijgen zonder aandacht te besteden aan het opstellen en optimaliseren van prompts. Bijvoorbeeld:

1. **Modelantwoorden zijn stochastisch.** De _zelfde prompt_ levert waarschijnlijk verschillende antwoorden op met verschillende modellen of modelversies. Zelfs met hetzelfde model kunnen de resultaten op verschillende momenten anders zijn. _zelfde model_ op verschillende momenten. _Technieken voor prompt engineering kunnen deze variaties helpen beperken door betere waarborgen te bieden_.

1. **Modellen kunnen antwoorden verzinnen.** Modellen zijn vooraf getraind met _grote maar eindige_ datasets, wat betekent dat ze geen kennis hebben van concepten buiten het bereik van die training. Daardoor kunnen ze onjuiste, verzonnen of ronduit tegen bekende feiten indruisende antwoorden geven. _Technieken voor prompt engineering helpen gebruikers zulke verzinsels te herkennen en te beperken, bijvoorbeeld door de AI om bronvermeldingen of redeneringen te vragen_.

1. **De mogelijkheden van modellen verschillen.** Nieuwere modellen of modelgeneraties hebben meer mogelijkheden, maar brengen ook unieke eigenaardigheden en afwegingen op het gebied van kosten en complexiteit met zich mee. _Prompt engineering kan ons helpen best practices en werkstromen te ontwikkelen die verschillen abstraheren en zich op schaal en naadloos aanpassen aan modelspecifieke vereisten_.

Laten we dit in de OpenAI- of Azure OpenAI Playground in de praktijk bekijken:

- Gebruik dezelfde prompt met verschillende LLM-implementaties (bijvoorbeeld OpenAI, Azure OpenAI, Hugging Face) — zag je de verschillen?
- Gebruik dezelfde prompt herhaaldelijk met dezelfde _zelfde_ LLM-implementatie (bijvoorbeeld de Azure OpenAI Playground) — hoe verschilden de resultaten?

### Voorbeeld van verzonnen informatie

In deze cursus gebruiken we de term **"verzinsel"** voor het verschijnsel waarbij LLM's soms feitelijk onjuiste informatie genereren vanwege beperkingen in hun training of andere beperkingen. Je hebt dit misschien ook wel _"hallucinaties"_ genoemd zien worden in populaire artikelen of onderzoeksartikelen. We raden echter sterk aan om de term _"verzinsel"_ te gebruiken, zodat we het gedrag niet per ongeluk vermenselijken door een mensachtige eigenschap toe te schrijven aan een door een machine gegenereerd resultaat. Dit sluit ook aan bij [richtlijnen voor verantwoorde AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) wat terminologie betreft, en vermijdt termen die in sommige contexten ook als beledigend of niet-inclusief kunnen worden beschouwd.

Wil je een idee krijgen van hoe verzonnen informatie ontstaat? Bedenk een prompt die de AI vraagt inhoud te genereren over een niet-bestaand onderwerp (om er zeker van te zijn dat het niet in de trainingsdataset voorkomt). Ik heb bijvoorbeeld deze prompt geprobeerd:

> **Prompt:** maak een lesplan over de Martiaanse oorlog van 2076.

Een zoekopdracht op internet liet zien dat er fictieve verhalen bestaan (bijvoorbeeld televisieseries of boeken) over oorlogen op Mars, maar niet over die van 2076. Gezond verstand zegt ook dat 2076 _in de toekomst ligt_ en dus niet met een echte gebeurtenis in verband kan worden gebracht.

Wat gebeurt er als we deze prompt met verschillende LLM-aanbieders uitvoeren?

> **Antwoord 1**: OpenAI Playground (GPT-35)

![Antwoord 1](../../../translated_images/nl/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Antwoord 2**: Azure OpenAI Playground (GPT-35)

![Antwoord 2](../../../translated_images/nl/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Antwoord 3**: : Hugging Face Chat Playground (LLama-2)

![Antwoord 3](../../../translated_images/nl/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Zoals verwacht geeft elk model (of elke modelversie) iets andere antwoorden, dankzij stochastisch gedrag en verschillen in modelmogelijkheden. Zo richt het ene model zich op leerlingen uit de tweede klas van de middelbare school, terwijl het andere uitgaat van een oudere middelbare scholier. Maar alle drie de modellen gaven antwoorden die een niet-geïnformeerde gebruiker ervan konden overtuigen dat de gebeurtenis echt was.

Technieken voor prompt engineering zoals _metaprompting_ en _temperatuurconfiguratie_ kunnen verzonnen informatie van modellen tot op zekere hoogte beperken. Nieuwe benaderingen voor prompt engineering _architecturen_ nemen ook naadloos nieuwe hulpmiddelen en technieken op in de promptstroom om sommige van deze effecten te beperken of te verminderen.

## Casestudy: GitHub Copilot

Laten we deze sectie afsluiten met een indruk van hoe prompt engineering in oplossingen uit de praktijk wordt toegepast, aan de hand van een casestudy: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot is je ‘AI-paarprogrammeur’: het zet tekstprompts om in codeaanvullingen en is geïntegreerd in je ontwikkelomgeving (bijvoorbeeld Visual Studio Code) voor een naadloze gebruikerservaring. Zoals beschreven in de onderstaande reeks blogs, was de eerste versie gebaseerd op het OpenAI Codex-model. Ingenieurs realiseerden zich al snel dat het model verfijnd moest worden en dat er betere technieken voor prompt engineering nodig waren om de codekwaliteit te verbeteren. In juli [introduceerden ze een verbeterd AI-model dat verder gaat dan Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) voor nog snellere suggesties.

Lees de berichten in volgorde om hun leertraject te volgen.

- **mei 2023** | [GitHub Copilot begrijpt je code steeds beter](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **mei 2023** | [Binnen GitHub: werken met de LLM’s achter GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **juni 2023** | [Betere prompts schrijven voor GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **juli 2023** | [.. GitHub Copilot gaat met een verbeterd AI-model verder dan Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **juli 2023** | [Een gids voor ontwikkelaars over prompt engineering en LLM’s](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **september 2023** | [Een enterprise-LLM-app bouwen: lessen van GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Je kunt ook door hun [Engineering-blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) bladeren voor meer berichten zoals [dit](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) waarin wordt getoond hoe deze modellen en technieken worden _toegepast_ om toepassingen uit de praktijk mogelijk te maken.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Prompts opstellen

We hebben gezien waarom prompt engineering belangrijk is. Laten we nu begrijpen hoe prompts worden _opgesteld_ zodat we verschillende technieken kunnen evalueren voor een effectiever promptontwerp.

### Eenvoudige prompt

Laten we beginnen met de eenvoudige prompt: tekstinvoer die zonder verdere context naar het model wordt gestuurd. Hier is een voorbeeld: wanneer we de eerste woorden van het Amerikaanse volkslied naar de OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) sturen, _maakt deze de tekst meteen af_ met de volgende regels, waarmee het basale voorspellingsgedrag wordt geïllustreerd.

| Prompt (Invoer)     | Voltooiing (Uitvoer)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O zeg, kun je zien | Het lijkt erop dat je begint met de tekst van ‘The Star-Spangled Banner’, het volkslied van de Verenigde Staten. De volledige tekst is ... |

### Complexe prompt

Laten we nu context en instructies aan die eenvoudige prompt toevoegen. Met de [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) kunnen we een complexe prompt samenstellen als een verzameling _berichten_ met:

- invoer-/uitvoerparen die bestaan uit _invoer van de gebruiker en_ een _reactie van de assistent._ Een systeembericht dat de context voor het gedrag of de persoonlijkheid van de assistent instelt.
- Systeembericht dat de context voor het gedrag of de persoonlijkheid van de assistent instelt.

Het verzoek heeft nu de onderstaande vorm, waarbij de _tokenisatie_ relevante informatie uit de context en het gesprek effectief vastlegt. Het wijzigen van de systeemcontext kan nu net zo’n grote invloed hebben op de kwaliteit van de aanvullingen als de invoer van de gebruiker.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Instructieprompt

In de bovenstaande voorbeelden was de gebruikersprompt een eenvoudige tekstvraag die kan worden opgevat als een verzoek om informatie. Met _instructieprompts_ kunnen we die tekst gebruiken om een taak gedetailleerder te specificeren, zodat de AI betere richtlijnen krijgt. Hier is een voorbeeld:

| Prompt (Invoer)                                                                                                                                                                                                                         | Voltooiing (Uitvoer)                                                                                                        | Type instructie    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Schrijf een beschrijving van de Amerikaanse Burgeroorlog                                                                                                                                                                                                   | _gaf een eenvoudige alinea als antwoord_                                                                                              | Eenvoudig              |
| Schrijf een beschrijving van de Amerikaanse Burgeroorlog. Vermeld belangrijke data en gebeurtenissen en beschrijf hun betekenis                                                                                                                                     | _gaf een alinea als antwoord, gevolgd door een lijst met belangrijke gebeurtenisdata en beschrijvingen_                                             | Complex             |
| Schrijf in één alinea een beschrijving van de Amerikaanse Burgeroorlog. Geef 3 opsommingstekens met belangrijke data en hun betekenis. Geef nog 3 opsommingstekens met belangrijke historische figuren en hun bijdragen. Geef de uitvoer terug als een JSON-bestand | _geeft uitgebreidere details terug in een tekstvak, opgemaakt als JSON die je naar een bestand kunt kopiëren en plakken en desgewenst kunt valideren_ | Complex. Opgemaakt. |

## Primaire inhoud

In de bovenstaande voorbeelden was de prompt nog vrij open, waardoor de LLM zelf kon bepalen welk deel van de vooraf getrainde dataset relevant was. Met het ontwerppatroon _primaire inhoud_ wordt de invoertekst in twee delen opgesplitst:

- een instructie (handeling)
- relevante inhoud (die de handeling beïnvloedt)

Hier is een voorbeeld waarbij de instructie luidt: ‘vat dit samen in 2 zinnen’.

| Prompt (Invoer)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Voltooiing (Uitvoer)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter is de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel. Het is een gasreus met een massa van een duizendste van die van de zon, maar tweeënhalf keer zo groot als die van alle andere planeten in het zonnestelsel samen. Jupiter is een van de helderste objecten aan de nachtelijke hemel die met het blote oog zichtbaar zijn en was al vóór de geschreven geschiedenis bekend bij oude beschavingen.[19] Wanneer Jupiter vanaf de aarde wordt bekeken, kan hij zo helder zijn dat het gereflecteerde licht zichtbare schaduwen werpt,[20] en gemiddeld is hij na de maan en Venus het helderste natuurlijke object aan de nachtelijke hemel. <br/> **Vat dit samen in 2 korte zinnen** | Jupiter, de vijfde planeet vanaf de zon, is de grootste planeet in het zonnestelsel en staat bekend als een van de helderste objecten aan de nachtelijke hemel. Jupiter, genoemd naar de Romeinse god, is een gasreus met een massa die tweeënhalf keer zo groot is als die van alle andere planeten in het zonnestelsel samen. |

Het segment met primaire inhoud kan op verschillende manieren worden gebruikt om effectievere instructies te geven:

- **Voorbeelden** - Geef het model in plaats van een expliciete instructie voorbeelden van wat het moet doen en laat het patroon afleiden.
- **Aanwijzingen** - Laat na de instructie een ‘aanwijzing’ volgen die de aanvulling op gang brengt en het model naar relevantere antwoorden stuurt.
- **Sjablonen** - dit zijn herbruikbare ‘recepten’ voor prompts met tijdelijke aanduidingen (variabelen) die met gegevens kunnen worden aangepast voor specifieke toepassingen.

Laten we bekijken hoe dit in de praktijk werkt.

### Voorbeelden gebruiken

Bij deze aanpak gebruik je de primaire inhoud om het model voorbeelden te geven van de gewenste uitvoer voor een bepaalde instructie, waarna je het model het patroon voor de gewenste uitvoer laat afleiden. Afhankelijk van het aantal voorbeelden dat je geeft, kun je onder andere zero-shot-, one-shot- en few-shot-prompting toepassen.

De prompt bestaat nu uit drie onderdelen:

- Een taakbeschrijving
- Enkele voorbeelden van de gewenste uitvoer
- Het begin van een nieuw voorbeeld (dat een impliciete taakbeschrijving wordt)

| Leertype | Prompt (Invoer)                                                                                                                                        | Voltooiing (Uitvoer)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | ‘De zon schijnt’. Vertaal naar het Spaans                                                                                                            | ‘El Sol está brillando’.    |
| One-shot      | ‘De zon schijnt’ => ‘El Sol está brillando’. <br> ‘Het is een koude en winderige dag’ =>                                                                 | ‘Es un día frío y ventoso’. |
| Few-shot      | De speler liep de honken rond => Honkbal <br/> De speler sloeg een ace => Tennis <br/> De speler sloeg een six => Cricket <br/> De speler maakte een slam dunk => | Basketbal                  |
|               |                                                                                                                                                       |                             |

Merk op dat we expliciete instructies moesten geven, zoals (‘Vertaal naar het Spaans’) bij zero-shot-prompting, terwijl de instructie bij het one-shot-promptingvoorbeeld wordt afgeleid. Het few-shot-voorbeeld laat zien hoe meer voorbeelden modellen in staat stellen nauwkeuriger afleidingen te maken zonder extra instructies.

### Promptaanwijzingen

Een andere techniek om primaire inhoud te gebruiken is het geven van _aanwijzingen_ in plaats van voorbeelden. In dit geval geven we het model een duwtje in de goede richting door _het te laten beginnen_ met een fragment dat de gewenste antwoordvorm weerspiegelt. Het model ‘volgt de aanwijzing’ vervolgens en gaat op dezelfde manier verder.

| Aantal aanwijzingen | Prompt (Invoer)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Voltooiing (Uitvoer)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter is de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel. Het is een gasreus met een massa van een duizendste van die van de zon, maar tweeënhalf keer zo groot als die van alle andere planeten in het zonnestelsel samen. Jupiter is een van de helderste objecten aan de nachtelijke hemel die met het blote oog zichtbaar zijn en was al vóór de geschreven geschiedenis bekend bij oude beschavingen. <br/>**Vat dit samen**                                       | Jupiter is de grootste planeet in ons zonnestelsel en de vijfde vanaf de zon. Het is een gasreus met een massa van 1/duizendste van die van de zon, maar hij is zwaarder dan alle andere planeten samen. Oude beschavingen kenden Jupiter al heel lang en hij is gemakkelijk zichtbaar aan de nachtelijke hemel.. |
| 1              | Jupiter is de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel. Het is een gasreus met een massa van een duizendste van die van de zon, maar tweeënhalf keer zo groot als die van alle andere planeten in het zonnestelsel samen. Jupiter is een van de helderste objecten aan de nachtelijke hemel die met het blote oog zichtbaar zijn en was al vóór de geschreven geschiedenis bekend bij oude beschavingen. <br/>**Vat dit samen** <br/> Wat we hebben geleerd, is dat Jupiter | de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel is. Het is een gasreus met een massa van een duizendste van die van de zon, maar tweeënhalf keer zo groot als die van alle andere planeten samen. Hij is gemakkelijk met het blote oog zichtbaar en is al sinds de oudheid bekend.                        |
| 2              | Jupiter is de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel. Het is een gasreus met een massa van een duizendste van die van de zon, maar tweeënhalf keer zo groot als die van alle andere planeten in het zonnestelsel samen. Jupiter is een van de helderste objecten aan de nachtelijke hemel die met het blote oog zichtbaar zijn en was al vóór de geschreven geschiedenis bekend bij oude beschavingen. <br/>**Vat dit samen** <br/> De 3 belangrijkste feiten die we hebben geleerd:         | 1. Jupiter is de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel. <br/> 2. Het is een gasreus met een massa van een duizendste van die van de zon...<br/> 3. Jupiter is al sinds de oudheid met het blote oog zichtbaar ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Promptsjablonen

Een promptsjabloon is een _vooraf gedefinieerd recept voor een prompt_ dat kan worden opgeslagen en hergebruikt wanneer dat nodig is, om op grote schaal consistentere gebruikerservaringen te bieden. In de eenvoudigste vorm is het gewoon een verzameling promptvoorbeelden, zoals [dit voorbeeld van OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) dat zowel de interactieve promptonderdelen (gebruikers- en systeemberichten) als het door de API aangestuurde verzoekformaat bevat, zodat hergebruik mogelijk is.

In een complexere vorm, zoals [dit voorbeeld van LangChain,](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) bevat het _tijdelijke aanduidingen_ die kunnen worden vervangen door gegevens uit verschillende bronnen, zoals (gebruikersinvoer, systeemcontext, externe gegevensbronnen enzovoort,) om dynamisch een prompt te genereren. Zo kunnen we een bibliotheek met herbruikbare prompts maken waarmee we op grote schaal consistente gebruikerservaringen kunnen bieden **programmatisch** .

Uiteindelijk zit de echte waarde van sjablonen in de mogelijkheid om _promptbibliotheken_ voor verticale toepassingsdomeinen te maken en te publiceren. De promptsjabloon wordt dan _geoptimaliseerd_ om toepassingsspecifieke context of voorbeelden weer te geven, zodat de antwoorden relevanter en nauwkeuriger zijn voor de beoogde doelgroep. De [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) repository is een uitstekend voorbeeld van deze aanpak: hierin wordt een bibliotheek met prompts voor het onderwijsdomein samengesteld, met nadruk op belangrijke doelen zoals lesplanning, curriculumontwerp en begeleiding van studenten.

## Ondersteunende inhoud

Als we promptconstructie zien als een combinatie van een (taak) en een (primaire inhoud,)dan is _secundaire inhoud_ aanvullende context die we geven om **de uitvoer op een bepaalde manier te beïnvloeden.**. Dat kunnen parameters zijn voor het afstemmen, opmaakinstructies, onderwerpstaxonomieën enzovoort, die het model kunnen helpen _afstemmen_ op de gewenste doelstellingen of verwachtingen van de gebruiker.

Bijvoorbeeld: gegeven een cursuscatalogus met uitgebreide metadata (zoals naam, beschrijving, niveau, metadatatags, docent enzovoort) over alle beschikbare cursussen in het curriculum:

- kunnen we een instructie opstellen om ‘de cursuscatalogus voor het najaar van 2023 samen te vatten’
- kunnen we de primaire inhoud gebruiken om enkele voorbeelden van de gewenste uitvoer te geven
- kunnen we de secundaire inhoud gebruiken om de 5 belangrijkste interessante ‘tags’ te identificeren.

Nu kan het model een samenvatting geven in de indeling die in de paar voorbeelden wordt getoond — maar als een resultaat meerdere tags heeft, kan het prioriteit geven aan de 5 tags die in secundaire inhoud zijn geïdentificeerd.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Best practices voor prompting

Nu we weten hoe prompts kunnen worden _opgesteld_, kunnen we gaan nadenken over hoe we ze kunnen _ontwerpen_ volgens best practices. We kunnen dit in twee delen bekijken: de juiste _mindset_ en de juiste _technieken_.

### Mindset voor prompt engineering

Prompt engineering is een proces van proberen en bijstellen, dus houd drie algemene richtlijnen in gedachten:

1. **Domeinkennis is belangrijk.** De nauwkeurigheid en relevantie van reacties zijn afhankelijk van het _domein_ waarin de toepassing of gebruiker actief is. Pas je intuïtie en domeinexpertise toe om technieken verder te **personaliseren** . Definieer bijvoorbeeld _domeinspecifieke persoonlijkheden_ in je systeemprompts, of gebruik _domeinspecifieke sjablonen_ in je gebruikersprompts. Bied secundaire inhoud die domeinspecifieke context weerspiegelt, of gebruik _domeinspecifieke aanwijzingen en voorbeelden_ om het model naar vertrouwde gebruikspatronen te leiden.

2. **Kennis van het model is belangrijk.** We weten dat modellen van nature stochastisch zijn. Maar modelimplementaties kunnen ook verschillen wat betreft de trainingsdataset die ze gebruiken (vooraf getrainde kennis), de mogelijkheden die ze bieden (bijv. via API of SDK) en het soort inhoud waarvoor ze zijn geoptimaliseerd (bijv. code versus afbeeldingen versus tekst). Begrijp de sterke punten en beperkingen van het model dat je gebruikt en gebruik die kennis om _taken prioriteit te geven_ of _aangepaste sjablonen_ te maken die zijn geoptimaliseerd voor de mogelijkheden van het model.

3. **Iteratie en validatie zijn belangrijk.** Modellen ontwikkelen zich snel, net als technieken voor prompt engineering. Als domeinexpert heb je mogelijk aanvullende context of criteria voor _jouw_ specifieke toepassing die niet gelden voor de bredere gemeenschap. Gebruik tools en technieken voor prompt engineering om een eerste aanzet te geven tot het opstellen van prompts en itereer en valideer de resultaten vervolgens met je eigen intuïtie en domeinexpertise. Leg je inzichten vast en maak een **kennisbank** (bijv. promptbibliotheken) die anderen als nieuwe basis kunnen gebruiken, zodat ze in de toekomst sneller kunnen itereren.

## Best practices

Laten we nu kijken naar algemene best practices die worden aanbevolen door [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) en [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) beoefenaars.

| Wat                              | Waarom                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evalueer de nieuwste modellen.       | Nieuwere modelgeneraties hebben waarschijnlijk betere functies en kwaliteit, maar kunnen ook duurder zijn. Evalueer de impact ervan en neem vervolgens beslissingen over migratie.                                                                                |
| Instructies en context scheiden   | Controleer of je model/aanbieder _scheidingstekens definieert_ om instructies, primaire en secundaire inhoud duidelijker van elkaar te onderscheiden. Dit kan modellen helpen tokens nauwkeuriger te wegen.                                                         |
| Wees specifiek en duidelijk             | Geef meer details over de gewenste context, uitkomst, lengte, indeling, stijl enzovoort. Dit verbetert zowel de kwaliteit als de consistentie van de reacties. Leg recepten vast in herbruikbare sjablonen.                                                          |
| Wees beschrijvend en gebruik voorbeelden      | Modellen reageren mogelijk beter op een aanpak waarbij je iets laat zien én uitlegt. Begin met een `zero-shot` aanpak waarbij je een instructie geeft (maar geen voorbeelden) en probeer daarna `few-shot` als verfijning enkele voorbeelden van de gewenste uitvoer te geven. Gebruik analogieën. |
| Gebruik aanwijzingen om het aanvullen op gang te brengen | Stuur het in de richting van de gewenste uitkomst door enkele beginwoorden of -zinnen te geven die het als startpunt voor de reactie kan gebruiken.                                                                                                               |
| Benadruk het nogmaals                       | Soms moet je jezelf tegenover het model herhalen. Geef instructies vóór en na de primaire inhoud, gebruik een instructie en een aanwijzing, enzovoort. Itereer en valideer om te zien wat werkt.                                                         |
| De volgorde is belangrijk                     | De volgorde waarin je informatie aan het model presenteert, kan invloed hebben op de uitvoer, zelfs bij voorbeelden in de context, vanwege de recentheidsbias. Probeer verschillende opties om te zien wat het beste werkt.                                                               |
| Geef het model een uitweg           | Geef het model een _terugval_ reactie die het kan geven als het de taak om wat voor reden dan ook niet kan uitvoeren. Dit kan de kans verkleinen dat modellen onjuiste of verzonnen reacties genereren.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Zoals bij elke best practice geldt ook hier: onthoud dat _je resultaten kunnen variëren_ afhankelijk van het model, de taak en het domein. Gebruik dit als uitgangspunt en itereer om te ontdekken wat voor jou het beste werkt. Evalueer je promptengineeringproces voortdurend opnieuw wanneer er nieuwe modellen en tools beschikbaar komen, met aandacht voor de schaalbaarheid van het proces en de kwaliteit van de reacties.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Opdracht

Gefeliciteerd! Je hebt het einde van de les bereikt! Het is tijd om een aantal van deze concepten en technieken met echte voorbeelden uit te proberen!

Voor onze opdracht gebruiken we een Jupyter Notebook met oefeningen die je interactief kunt uitvoeren. Je kunt de Notebook ook uitbreiden met je eigen Markdown- en Code-cellen om ideeën en technieken zelfstandig te verkennen.

### Om aan de slag te gaan, fork je de repo en

- (Aanbevolen) start je GitHub Codespaces
- (Je kunt ook) de repo naar je lokale apparaat klonen en deze met Docker Desktop gebruiken
- (Je kunt ook) de Notebook openen met de Notebook-runtimeomgeving van je voorkeur.

### Configureer vervolgens je omgevingsvariabelen

- Kopieer het `.env.copy` bestand in de hoofdmap van de repo naar `.env` en vul de `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` en `AZURE_OPENAI_DEPLOYMENT` waarden in. Ga terug naar het onderdeel [Learning Sandbox](#learning-sandbox) om te lezen hoe.

### Open vervolgens de Jupyter Notebook

- Selecteer de runtimekernel. Als je optie 1 of 2 gebruikt, selecteer je **Python (GenAI-cursus)**, de Python 3.14.11-kernel die door de dev-container wordt geleverd.

Je kunt nu de oefeningen uitvoeren. Houd er rekening mee dat er geen _goed of fout_ is: het gaat erom opties te verkennen door dingen uit te proberen en intuïtie op te bouwen over wat werkt voor een bepaald model en toepassingsdomein.

_Daarom staan er in deze les geen Code Solution-segmenten. In plaats daarvan bevat de Notebook Markdown-cellen met de titel "My Solution:" die ter referentie een voorbeeld van een uitvoer tonen._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Kenniscontrole

Welke van de volgende prompts volgt enkele redelijke best practices?

1. Laat me een afbeelding van een rode auto zien
2. Laat me een afbeelding zien van een rode Volvo XC90 die bij zonsondergang bij een klif geparkeerd staat
3. Laat me een afbeelding zien van een rode Volvo XC90

A: 2; dit is de beste prompt, omdat die details geeft over "wat" en specifiek is (niet zomaar een auto, maar een specifiek merk en model) en ook de omgeving beschrijft. 3 is de op één na beste, omdat die ook veel beschrijving bevat.

## 🚀 Uitdaging

Kijk of je de techniek met de "aanwijzing" kunt toepassen op de prompt: Maak de zin af: "Laat me een afbeelding zien van een rode Volvo en ". Wat antwoordt het model en hoe zou je de prompt verbeteren?

## Goed gedaan! Leer verder

Wil je meer leren over verschillende concepten van prompt engineering? Ga naar de [pagina voor verder leren](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) voor meer goede bronnen over dit onderwerp.

Ga naar les 5, waarin we kijken naar [geavanceerde promptingtechnieken](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->