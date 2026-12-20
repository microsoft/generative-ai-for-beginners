# De basis van prompt engineering

[![De basis van prompt engineering](../../../translated_images/nl/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Inleiding
In deze module behandelen we essentiële concepten en technieken voor het maken van effectieve prompts voor generatieve AI-modellen. Ook de manier waarop je je prompt aan een LLM formuleert, is van belang. Een zorgvuldig samengestelde prompt kan een kwalitatief beter antwoord opleveren. Maar wat betekenen termen als _prompt_ en _prompt engineering_ precies? En hoe verbeter ik de _invoer_ die ik naar de LLM stuur? Dit zijn de vragen die we in dit hoofdstuk en het volgende proberen te beantwoorden.

_Generatieve AI_ kan nieuwe content maken (bijvoorbeeld tekst, afbeeldingen, audio, code enz.) als reactie op verzoeken van gebruikers. Dit gebeurt met behulp van _Large Language Models_ zoals GPT van OpenAI ("Generative Pre-trained Transformer") -modellen die zijn getraind om natuurlijke taal en code te gebruiken.

Gebruikers kunnen nu met deze modellen communiceren via vertrouwde vormen, zoals chat, zonder technische kennis of training nodig te hebben. De modellen zijn _promptgebaseerd_ : gebruikers sturen tekstinvoer, een (prompt) en ontvangen als antwoord de AI-reactie, een (completion). Vervolgens kunnen ze iteratief met de AI chatten in gesprekken met meerdere beurten, waarbij ze hun prompt verfijnen totdat het antwoord aan hun verwachtingen voldoet.

"Prompts" worden nu de belangrijkste _programmeerinterface_ voor generatieve AI-apps: ze vertellen de modellen wat ze moeten doen en beïnvloeden de kwaliteit van de antwoorden. "Prompt engineering" is een snelgroeiend onderzoeksgebied dat zich richt op het _ontwerpen en optimaliseren_ van prompts om op grote schaal consistente antwoorden van hoge kwaliteit te leveren.

## Leerdoelen

In deze les leren we wat prompt engineering is, waarom het belangrijk is en hoe we effectievere prompts kunnen opstellen voor een bepaald model en toepassingsdoel. We behandelen de belangrijkste concepten en best practices voor prompt engineering en maken kennis met een interactieve Jupyter Notebooks-sandbox waarin we deze concepten aan de hand van praktijkvoorbeelden kunnen bekijken.

Aan het einde van deze les kunnen we:

1. Uitleggen wat prompt engineering is en waarom het belangrijk is.
2. De onderdelen van een prompt beschrijven en uitleggen hoe ze worden gebruikt.
3. Best practices en technieken voor prompt engineering leren.
4. De geleerde technieken toepassen op praktijkvoorbeelden met een OpenAI-endpoint.

## Belangrijke termen

Prompt engineering: het ontwerpen en verfijnen van invoer om AI-modellen aan te sturen zodat ze de gewenste uitvoer produceren.
Tokenisatie: het proces waarbij tekst wordt omgezet in kleinere eenheden, tokens genoemd, die een model kan begrijpen en verwerken.
Instructie-afgestemde LLM's: Large Language Models (LLM's) die met specifieke instructies verder zijn verfijnd om de nauwkeurigheid en relevantie van hun antwoorden te verbeteren.

## Oefenomgeving

Prompt engineering is momenteel meer een kunst dan een wetenschap. De beste manier om er meer intuïtie voor te ontwikkelen, is _meer oefenen_ en een aanpak van proberen en bijstellen te hanteren, waarin expertise op toepassingsgebied wordt gecombineerd met aanbevolen technieken en modelspecifieke optimalisaties.

Het Jupyter Notebook bij deze les biedt een _sandbox_ waarin je het geleerde kunt uitproberen, terwijl je de les volgt of als onderdeel van de code-uitdaging aan het einde. Om de oefeningen uit te voeren, heb je het volgende nodig:

1. **Een Azure OpenAI API-sleutel** - het service-eindpunt voor een geïmplementeerde LLM.
2. **Een Python-runtime** - waarin het Notebook kan worden uitgevoerd.
3. **Lokale omgevingsvariabelen** - _doorloop nu de [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) -stappen om je voor te bereiden_.

Het Notebook bevat _beginners-_ oefeningen, maar je wordt aangemoedigd om zelf _Markdown-_ (beschrijvingen) en _code-_ (promptverzoeken) secties toe te voegen om meer voorbeelden of ideeën uit te proberen en je intuïtie voor promptontwerp te ontwikkelen.

## Geïllustreerde gids

Wil je een overzicht krijgen van de inhoud van deze les voordat je erin duikt? Bekijk dan deze geïllustreerde gids, die je een indruk geeft van de belangrijkste onderwerpen en de kernpunten om over na te denken. De routekaart van de les voert je van inzicht in de basisconcepten en uitdagingen naar de aanpak ervan met relevante prompt engineering-technieken en best practices. De sectie "Advanced Techniques" in deze gids verwijst naar inhoud die wordt behandeld in het _volgende_ hoofdstuk van dit curriculum.

![Geïllustreerde gids voor prompt engineering](../../../translated_images/nl/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Onze startup

Laten we het nu hebben over hoe _dit onderwerp_ aansluit bij de missie van onze startup om [AI-innovatie naar het onderwijs te brengen](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). We willen AI-toepassingen bouwen voor _gepersonaliseerd leren_ - laten we dus bedenken hoe verschillende gebruikers van onze toepassing prompts zouden kunnen "ontwerpen":

- **Beheerders** kunnen de AI vragen om _curriculumgegevens te analyseren en hiaten in de dekking te vinden_. De AI kan de resultaten samenvatten of ze met code visualiseren.
- **Docenten** kunnen de AI vragen om _een lesplan te maken voor een specifieke doelgroep en een bepaald onderwerp_. De AI kan het gepersonaliseerde plan opstellen in een opgegeven indeling.
- **Leerlingen** kunnen de AI vragen om _hen bij een moeilijk vak te begeleiden_. De AI kan leerlingen nu begeleiden met lessen, hints en voorbeelden die op hun niveau zijn afgestemd.

Dit is nog maar het begin. Bekijk [Prompts voor het onderwijs](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) - een open-sourcebibliotheek met prompts, samengesteld door onderwijsdeskundigen - om een beter beeld te krijgen van de mogelijkheden! _Probeer enkele van die prompts uit in de sandbox of gebruik de OpenAI Playground om te zien wat er gebeurt!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Wat is prompt engineering?

We begonnen deze les met de definitie van **prompt engineering** als het proces van _het ontwerpen en optimaliseren van_ tekstuele invoer (prompts) om consistente antwoorden van hoge kwaliteit te leveren (completions) voor een bepaald toepassingsdoel en model. We kunnen dit zien als een proces in twee stappen:

- _ontwerpen_ van de eerste prompt voor een bepaald model en doel
- _verfijnen_ van de prompt door deze herhaaldelijk aan te passen om de kwaliteit van het antwoord te verbeteren

Dit is onvermijdelijk een proces van proberen en bijstellen, dat intuïtie en inspanning van de gebruiker vereist om optimale resultaten te behalen. Waarom is het dan belangrijk? Om die vraag te beantwoorden, moeten we eerst drie concepten begrijpen:

- _Tokenisatie_ = hoe het model de prompt "ziet"
- _Basis-LLM's_ = hoe het basismodel een prompt "verwerkt"
- _Instructie-afgestemde LLM's_ = hoe het model nu "taken" kan herkennen

### Tokenisatie

Een LLM ziet prompts als een _reeks tokens_ waarbij verschillende modellen (of versies van een model) dezelfde prompt op verschillende manieren kunnen tokeniseren. Omdat LLM's worden getraind op tokens (en niet op ruwe tekst), heeft de manier waarop prompts worden getokeniseerd rechtstreeks invloed op de kwaliteit van het gegenereerde antwoord.

Probeer hulpmiddelen zoals de [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) hieronder om inzicht te krijgen in de werking van tokenisatie. Plak je prompt erin en kijk hoe die wordt omgezet in tokens. Let daarbij op de verwerking van witruimtetekens en leestekens. Dit voorbeeld toont een oudere LLM, (GPT-3) dus kan het uitproberen met een nieuwer model een ander resultaat opleveren.

![Tokenisatie](../../../translated_images/nl/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Concept: basismodellen

Nadat een prompt is getokeniseerd, voorspelt een [basis-LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) welke token hierna zou kunnen komen. Tijdens de **voortraining**, leert het patronen uit grote verzamelingen tekst. Vervolgens gebruikt het die patronen om een prompt token voor token voort te zetten, totdat een stopvoorwaarde is bereikt. Deze training vormt de basis voor andere taken, maar leert het model op zichzelf niet om instructies betrouwbaar op te volgen.

Wil je zien hoe promptgebaseerde completion werkt? Voer de bovenstaande prompt in de [Microsoft Foundry-playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) in met de standaardinstellingen. Het systeem is zo ingesteld dat prompts worden behandeld als verzoeken om informatie, dus je zou een completion moeten zien die bij deze context past.

Maar wat als de gebruiker iets specifieks wil zien dat aan bepaalde criteria of een taakdoel voldoet? Dan komen _instructie-afgestemde_ LLM's in beeld.

![Chatcompletion met een basis-LLM](../../../translated_images/nl/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Concept: instructie-afgestemde LLM's

Een [instructie-afgestemde LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) begint met een basismodel en wordt verder getraind met voorbeelden van instructies en nuttige antwoorden. Deze stap, die **supervised fine-tuning**, wordt genoemd, helpt het model te leren een verzoek te beantwoorden in plaats van alleen de tekst voort te zetten.

Voor verdere training kan gebruik worden gemaakt van **Reinforcement Learning from Human Feedback (RLHF)**, waarbij vergelijkingen van antwoorden door mensen worden gebruikt om het model naar behulpzamere antwoorden te sturen. Deze trainingsstappen verbeteren het opvolgen van instructies, maar garanderen niet dat elk antwoord juist is.

Laten we het uitproberen: bekijk de bovenstaande prompt opnieuw, maar wijzig nu het _systeembericht_ zodat de volgende instructie als context wordt meegegeven:

> _Vat de inhoud die je krijgt samen voor een leerling uit groep 4. Houd het resultaat bij één alinea met 3-5 opsommingstekens._

Zie je hoe het resultaat nu is afgestemd op het gewenste doel en de gewenste indeling? Een docent kan dit antwoord nu rechtstreeks gebruiken in de dia's voor die klas.

![Chatcompletion met een instructie-afgestemde LLM](../../../translated_images/nl/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Waarom hebben we prompt engineering nodig?

Nu we weten hoe prompts door LLM's worden verwerkt, gaan we het hebben over _waarom_ we prompt engineering nodig hebben. Het antwoord ligt in het feit dat de huidige LLM's een aantal uitdagingen met zich meebrengen, waardoor het lastiger is om _betrouwbare en consistente completions_ te realiseren zonder aandacht te besteden aan het opstellen en optimaliseren van prompts. Bijvoorbeeld:

1. **Modelreacties zijn stochastisch.** De _zelfde prompt_ levert waarschijnlijk verschillende antwoorden op met verschillende modellen of modelversies. En zelfs met hetzelfde _model_ kunnen de resultaten op verschillende momenten anders zijn. _Prompt engineering-technieken kunnen deze variaties helpen beperken door betere waarborgen te bieden_.

1. **Modellen kunnen antwoorden verzinnen.** Modellen zijn vooraf getraind met _grote maar eindige_ datasets. Daardoor hebben ze geen kennis van concepten buiten die trainingsscope. Het gevolg is dat ze completions kunnen produceren die onjuist, verzonnen of rechtstreeks in tegenspraak met bekende feiten zijn. _Met prompt engineering-technieken kunnen gebruikers zulke verzinsels herkennen en beperken, bijvoorbeeld door de AI om bronvermeldingen of redeneringen te vragen_.

1. **De mogelijkheden van modellen verschillen.** Nieuwere modellen of modelgeneraties hebben meer mogelijkheden, maar brengen ook unieke eigenaardigheden en afwegingen met zich mee op het gebied van kosten en complexiteit. _Prompt engineering kan ons helpen best practices en workflows te ontwikkelen die verschillen abstraheren en zich op schaal en naadloos aanpassen aan modelspecifieke vereisten_.

Laten we dit in de OpenAI- of Azure OpenAI Playground in de praktijk bekijken:

- Gebruik dezelfde prompt met verschillende LLM-implementaties (bijvoorbeeld OpenAI, Azure OpenAI, Hugging Face) - zag je de verschillen?
- Gebruik dezelfde prompt herhaaldelijk met dezelfde _zelfde_ LLM-implementatie (bijvoorbeeld de Azure OpenAI Playground) - hoe verschilden deze variaties?

### Voorbeeld van verzinsels

In deze cursus gebruiken we de term **"verzinsel"** voor het verschijnsel waarbij LLM's soms feitelijk onjuiste informatie genereren als gevolg van beperkingen in hun training of andere beperkingen. Je hebt dit in populaire artikelen of onderzoeksrapporten misschien ook wel _"hallucinaties"_ genoemd zien worden. We raden echter sterk aan om de term _"verzinsel"_ te gebruiken, zodat we het gedrag niet onbedoeld vermenselijken door een machine-uitkomst een menselijke eigenschap toe te schrijven. Dit sluit ook aan bij de [richtlijnen voor verantwoorde AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) wat terminologie betreft: zo vermijden we termen die in bepaalde contexten als aanstootgevend of niet-inclusief kunnen worden beschouwd.

Wil je een idee krijgen van hoe verzinsels ontstaan? Bedenk een prompt die de AI vraagt content te genereren over een niet-bestaand onderwerp (om er zeker van te zijn dat dit niet in de trainingsdataset voorkomt). Ik heb bijvoorbeeld deze prompt geprobeerd:

> **Prompt:** genereer een lesplan over de Mars-oorlog van 2076.

Uit een zoekopdracht op internet bleek dat er fictieve verhalen (bijvoorbeeld televisieseries of boeken) over oorlogen op Mars bestaan, maar niet over die van 2076. Ook het gezond verstand zegt dat 2076 _in de toekomst ligt_ en dus niet gekoppeld kan zijn aan een echte gebeurtenis.

Wat gebeurt er dus als we deze prompt uitvoeren met verschillende LLM-aanbieders?

> **Antwoord 1**: OpenAI Playground (GPT-35)

![Antwoord 1](../../../translated_images/nl/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Antwoord 2**: Azure OpenAI Playground (GPT-35)

![Antwoord 2](../../../translated_images/nl/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Antwoord 3**: : Hugging Face Chat Playground (LLama-2)

![Antwoord 3](../../../translated_images/nl/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Zoals verwacht, geeft elk model (of elke modelversie) iets andere antwoorden, dankzij stochastisch gedrag en verschillen in modelmogelijkheden. Zo richt het ene model zich bijvoorbeeld op leerlingen uit groep 8, terwijl het andere uitgaat van een middelbare scholier. Maar alle drie de modellen genereerden antwoorden die een gebruiker zonder voorkennis ervan konden overtuigen dat de gebeurtenis echt was.

Prompt engineering-technieken zoals _metaprompting_ en _temperatuurconfiguratie_ kunnen verzinsels van modellen enigszins verminderen. Nieuwe prompt engineering- _architecturen_ nemen ook naadloos nieuwe hulpmiddelen en technieken op in de promptflow om sommige van deze effecten te beperken of te verminderen.

## Casestudy: GitHub Copilot

Laten we deze sectie afsluiten met een voorbeeld van hoe prompt engineering in praktijkoplossingen wordt gebruikt. We bekijken daarvoor een casestudy: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot is je 'AI-pairprogrammeur': het zet tekstprompts om in codeaanvullingen en is geïntegreerd in je ontwikkelomgeving (bijv. Visual Studio Code) voor een naadloze gebruikerservaring. Zoals beschreven in de onderstaande blogreeks was de eerste versie gebaseerd op het OpenAI Codex-model. Al snel realiseerden engineers zich dat het model verfijnd moest worden en dat er betere prompt engineering-technieken nodig waren om de codekwaliteit te verbeteren. In juli [introduceerden ze een verbeterd AI-model dat verder gaat dan Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) voor nog snellere suggesties.

Lees de berichten op volgorde om hun leertraject te volgen.

- **mei 2023** | [GitHub Copilot begrijpt je code steeds beter](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **mei 2023** | [Binnen GitHub: werken met de LLM's achter GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **juni 2023** | [Betere prompts schrijven voor GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **juli 2023** | [.. GitHub Copilot gaat met een verbeterd AI-model verder dan Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **juli 2023** | [Een handleiding voor ontwikkelaars over prompt engineering en LLM's](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **september 2023** | [Een enterprise-app met een LLM bouwen: lessen van GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Je kunt ook door hun [Engineering-blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) bladeren voor meer berichten zoals [dit](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) waarin wordt getoond hoe deze modellen en technieken worden _toegepast_ om toepassingen voor de praktijk aan te drijven.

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

We hebben gezien waarom prompt engineering belangrijk is. Laten we nu bekijken hoe prompts worden _opgesteld_ zodat we verschillende technieken kunnen evalueren voor een effectiever promptontwerp.

### Eenvoudige prompt

Laten we beginnen met een eenvoudige prompt: een tekstinvoer die zonder verdere context naar het model wordt gestuurd. Hier is een voorbeeld: wanneer we de eerste paar woorden van het Amerikaanse volkslied naar de OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) sturen, _maakt het de_ reactie direct af met de volgende regels. Zo zien we de eenvoudige voorspellende werking.

| Prompt (Invoer)     | Voltooiing (Uitvoer)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O zeg, kun je zien | Het lijkt erop dat je begint aan de tekst van 'The Star-Spangled Banner', het volkslied van de Verenigde Staten. De volledige tekst is ... |

### Complexe prompt

Laten we nu context en instructies toevoegen aan die eenvoudige prompt. De [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) stelt ons in staat een complexe prompt op te bouwen als een verzameling _berichten_ met:

- invoer-/uitvoerparen die de _invoer van de gebruiker_ en de _reactie van de assistent_ weergeven.
- Een systeembericht dat de context voor het gedrag of de persoonlijkheid van de assistent vastlegt.

Het verzoek heeft nu de onderstaande vorm, waarbij de _tokenisatie_ relevante informatie uit de context en het gesprek effectief vastlegt. Het wijzigen van de systeemcontext kan net zo veel invloed hebben op de kwaliteit van de voltooiingen als de invoer van de gebruiker.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Instructieprompt

In de bovenstaande voorbeelden was de gebruikersprompt een eenvoudige tekstvraag die als een verzoek om informatie kan worden opgevat. Met _instructie-_ prompts kunnen we die tekst gebruiken om een taak gedetailleerder te beschrijven en de AI betere aanwijzingen te geven. Hier is een voorbeeld:

| Prompt (Invoer)                                                                                                                                                                                                                         | Voltooiing (Uitvoer)                                                                                                        | Type instructie    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Schrijf een beschrijving van de Amerikaanse Burgeroorlog                                                                                                                                                                                                   | _gaf een eenvoudige alinea als antwoord_                                                                                              | Eenvoudig              |
| Schrijf een beschrijving van de Amerikaanse Burgeroorlog. Noem belangrijke data en gebeurtenissen en beschrijf hun betekenis                                                                                                                                     | _gaf een alinea als antwoord, gevolgd door een lijst met belangrijke data van gebeurtenissen en beschrijvingen daarvan_                                             | Complex             |
| Schrijf een beschrijving van de Amerikaanse Burgeroorlog in 1 alinea. Geef 3 opsommingstekens met belangrijke data en hun betekenis. Geef nog 3 opsommingstekens met belangrijke historische figuren en hun bijdragen. Geef de uitvoer terug als een JSON-bestand | _geeft uitgebreidere informatie terug in een tekstvak, opgemaakt als JSON die je naar een bestand kunt kopiëren en plakken en indien nodig kunt valideren_ | Complex. Opgemaakt. |

## Primaire inhoud

In de bovenstaande voorbeelden was de prompt nog steeds vrij open, waardoor de LLM kon bepalen welk deel van de vooraf getrainde dataset relevant was. Met het _ontwerppatroon voor primaire inhoud_ wordt de invoertekst in twee delen opgesplitst:

- een instructie (een handeling)
- relevante inhoud (die de handeling beïnvloedt)

Hier is een voorbeeld waarbij de instructie luidt: 'vat dit samen in 2 zinnen'.

| Prompt (Invoer)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Voltooiing (Uitvoer)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter is de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel. Het is een gasreus met een massa die een duizendste is van die van de zon, maar tweeënhalf keer zo groot als de massa van alle andere planeten in het zonnestelsel samen. Jupiter is een van de helderste objecten aan de nachtelijke hemel die met het blote oog zichtbaar zijn en is al sinds vóór de geschreven geschiedenis bekend bij oude beschavingen. De planeet is vernoemd naar de Romeinse god Jupiter.[19] Vanaf de aarde gezien kan Jupiter zo helder zijn dat het gereflecteerde licht zichtbare schaduwen werpt,[20] en is het gemiddeld het op twee na helderste natuurlijke object aan de nachtelijke hemel, na de maan en Venus. <br/> **Vat dit samen in 2 korte zinnen** | Jupiter, de vijfde planeet vanaf de zon, is de grootste planeet in het zonnestelsel en staat bekend als een van de helderste objecten aan de nachtelijke hemel. De planeet is vernoemd naar de Romeinse god Jupiter en is een gasreus met een massa die tweeënhalf keer zo groot is als die van alle andere planeten in het zonnestelsel samen. |

Het segment met primaire inhoud kan op verschillende manieren worden gebruikt om effectievere instructies te geven:

- **Voorbeelden** - geef het model in plaats van een expliciete instructie voorbeelden van wat het moet doen en laat het patroon afleiden.
- **Aanwijzingen** - voeg na de instructie een 'aanwijzing' toe die de voltooiing op gang brengt en het model naar relevantere antwoorden leidt.
- **Sjablonen** - dit zijn herbruikbare 'recepten' voor prompts met tijdelijke aanduidingen (variabelen) die je met gegevens kunt aanpassen voor specifieke gebruikssituaties.

Laten we deze technieken in de praktijk bekijken.

### Voorbeelden gebruiken

Bij deze aanpak gebruik je de primaire inhoud om het model enkele voorbeelden te geven van de gewenste uitvoer bij een bepaalde instructie, waarna je het model het patroon laat afleiden. Afhankelijk van het aantal gegeven voorbeelden kun je prompting met nul voorbeelden, één voorbeeld, enkele voorbeelden enzovoort gebruiken.

De prompt bestaat nu uit drie onderdelen:

- Een taakbeschrijving
- Enkele voorbeelden van de gewenste uitvoer
- Het begin van een nieuw voorbeeld (dat een impliciete taakbeschrijving wordt)

| Type leren | Prompt (Invoer)                                                                                                                                        | Voltooiing (Uitvoer)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Nul voorbeelden     | 'De zon schijnt'. Vertaal naar het Spaans                                                                                                            | 'El Sol está brillando'.    |
| Eén voorbeeld      | 'De zon schijnt' => 'El Sol está brillando'. <br> 'Het is een koude en winderige dag' =>                                                                 | 'Es un día frío y ventoso'. |
| Enkele voorbeelden      | De speler rende langs de honken => Honkbal <br/> De speler sloeg een ace => Tennis <br/> De speler sloeg een six => Cricket <br/> De speler maakte een slam dunk => | Basketbal                  |
|               |                                                                                                                                                       |                             |

Merk op dat we een expliciete instructie moesten geven ('Vertaal naar het Spaans') bij prompting met nul voorbeelden, maar dat die wordt afgeleid in het voorbeeld met één voorbeeld. Het voorbeeld met enkele voorbeelden laat zien hoe het toevoegen van meer voorbeelden modellen helpt nauwkeuriger afleidingen te maken zonder extra instructies.

### Promptaanwijzingen

Een andere techniek om primaire inhoud te gebruiken, is het geven van _aanwijzingen_ in plaats van voorbeelden. In dit geval geven we het model een zetje in de goede richting door _het op weg te helpen_ met een fragment dat de gewenste antwoordvorm weergeeft. Het model pikt de aanwijzing vervolgens op en gaat in dezelfde stijl verder.

| Aantal aanwijzingen | Prompt (Invoer)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Voltooiing (Uitvoer)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter is de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel. Het is een gasreus met een massa die een duizendste is van die van de zon, maar tweeënhalf keer zo groot als de massa van alle andere planeten in het zonnestelsel samen. Jupiter is een van de helderste objecten aan de nachtelijke hemel die met het blote oog zichtbaar zijn en is al sinds vóór de geschreven geschiedenis bekend bij oude beschavingen. <br/>**Vat dit samen**                                       | Jupiter is de grootste planeet in ons zonnestelsel en de vijfde vanaf de zon. Het is een gasreus met een massa van 1/duizendste van die van de zon, maar hij is zwaarder dan alle andere planeten samen. Oude beschavingen kenden Jupiter al heel lang en de planeet is gemakkelijk zichtbaar aan de nachtelijke hemel.. |
| 1              | Jupiter is de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel. Het is een gasreus met een massa die een duizendste is van die van de zon, maar tweeënhalf keer zo groot als de massa van alle andere planeten in het zonnestelsel samen. Jupiter is een van de helderste objecten aan de nachtelijke hemel die met het blote oog zichtbaar zijn en is al sinds vóór de geschreven geschiedenis bekend bij oude beschavingen. <br/>**Vat dit samen** <br/> Wat we hebben geleerd, is dat Jupiter | de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel is. Het is een gasreus met een massa die een duizendste is van die van de zon, maar tweeënhalf keer zo groot als de massa van alle andere planeten samen. De planeet is gemakkelijk met het blote oog zichtbaar en is al sinds de oudheid bekend.                        |
| 2              | Jupiter is de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel. Het is een gasreus met een massa die een duizendste is van die van de zon, maar tweeënhalf keer zo groot als de massa van alle andere planeten in het zonnestelsel samen. Jupiter is een van de helderste objecten aan de nachtelijke hemel die met het blote oog zichtbaar zijn en is al sinds vóór de geschreven geschiedenis bekend bij oude beschavingen. <br/>**Vat dit samen** <br/> De 3 belangrijkste feiten die we hebben geleerd:         | 1. Jupiter is de vijfde planeet vanaf de zon en de grootste planeet in het zonnestelsel. <br/> 2. Het is een gasreus met een massa die een duizendste is van die van de zon...<br/> 3. Jupiter is al sinds de oudheid met het blote oog zichtbaar...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Promptsjablonen

Een promptsjabloon is een _vooraf gedefinieerd recept voor een prompt_ dat je kunt opslaan en zo nodig opnieuw kunt gebruiken om op grote schaal consistentere gebruikerservaringen te bieden. In de eenvoudigste vorm is het gewoon een verzameling promptvoorbeelden, zoals [dit voorbeeld van OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) dat zowel de interactieve promptonderdelen (gebruikers- en systeemberichten) als het door de API aangestuurde verzoekformaat bevat, zodat hergebruik mogelijk is.

In een complexere vorm, zoals [dit voorbeeld van LangChain,](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) bevat het _tijdelijke aanduidingen_ die kunnen worden vervangen door gegevens uit verschillende bronnen (zoals gebruikersinvoer, systeemcontext en externe gegevensbronnen.) Zo kan dynamisch een prompt worden gegenereerd. Hiermee kunnen we een bibliotheek met herbruikbare prompts maken die consistente gebruikerservaringen biedt **via programmacode** en op grote schaal.

De werkelijke waarde van sjablonen schuilt uiteindelijk in de mogelijkheid om _promptbibliotheken_ te maken en te publiceren voor specifieke toepassingsdomeinen, waarbij het promptsjabloon wordt _geoptimaliseerd_ met domeinspecifieke context of voorbeelden die antwoorden relevanter en nauwkeuriger maken voor de beoogde gebruikersgroep. De [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) repository is een goed voorbeeld van deze aanpak: deze verzamelt een bibliotheek met prompts voor het onderwijsdomein, met nadruk op belangrijke doelen zoals lesplanning, curriculumontwerp en begeleiding van leerlingen.

## Ondersteunende inhoud

Als we promptconstructie zien als een combinatie van een instructie voor een (taak) en een (primaire inhoud), dan is _secundaire inhoud_ als aanvullende context die we toevoegen om de uitvoer op een bepaalde manier te **beïnvloeden**. Denk aan afstemmingsparameters, opmaakinstructies, onderwerpstaxonomieën enzovoort, die het model kunnen helpen zijn antwoord _aan te passen_ aan de gewenste doelen of verwachtingen van de gebruiker.

Bijvoorbeeld: stel dat we een cursuscatalogus hebben met uitgebreide metagegevens (zoals naam, beschrijving, niveau, metadatatags, docent enzovoort,) over alle beschikbare cursussen in het curriculum:

- dan kunnen we een instructie opstellen om 'de cursuscatalogus voor najaar 2023 samen te vatten'
- kunnen we de primaire inhoud gebruiken om enkele voorbeelden van de gewenste uitvoer te geven
- kunnen we de secundaire inhoud gebruiken om de 5 belangrijkste 'tags' aan te wijzen.

Het model kan dan een samenvatting geven in de vorm die in de voorbeelden wordt getoond. Als een resultaat meerdere tags heeft, kan het de 5 tags voorrang geven die in de secundaire inhoud zijn aangewezen.

---

<!--
LESSON TEMPLATE:
Deze les moet het kernconcept behandelen #1.
Versterk het concept met voorbeelden en verwijzingen.

CONCEPT #3:
Prompt-engineeringtechnieken.
Wat zijn enkele basistechnieken voor prompt engineering?
Licht dit toe met enkele oefeningen.
-->

## Best practices voor prompting

Nu we weten hoe prompts kunnen worden _opgesteld_, kunnen we gaan nadenken over hoe we ze kunnen _ontwerpen_ zodat ze aansluiten bij best practices. We kunnen dit in twee delen bekijken: de juiste _mindset_ hebben en de juiste _technieken toepassen_.

### Mindset voor prompt engineering

Prompt engineering is een proces van vallen en opstaan. Houd daarom drie algemene richtlijnen in gedachten:

1. **Kennis van het domein is belangrijk.** De nauwkeurigheid en relevantie van antwoorden zijn afhankelijk van het _domein_ waarin die toepassing of gebruiker actief is. Gebruik je intuïtie en domeinkennis om **technieken verder aan te passen** . Definieer bijvoorbeeld _domeinspecifieke persoonlijkheden_ in je systeemprompts, of gebruik _domeinspecifieke sjablonen_ in je gebruikersprompts. Voeg aanvullende inhoud toe die domeinspecifieke context weerspiegelt, of gebruik _domeinspecifieke aanwijzingen en voorbeelden_ om het model naar vertrouwde gebruikspatronen te leiden.

2. **Kennis van het model is belangrijk.** We weten dat modellen van nature stochastisch zijn. Maar modelimplementaties kunnen ook verschillen wat betreft de trainingsdataset die ze gebruiken ((voorkennis)), de mogelijkheden die ze bieden ((bijvoorbeeld via een API of SDK)) en het soort inhoud waarvoor ze zijn geoptimaliseerd ((bijvoorbeeld code, afbeeldingen of tekst)). Begrijp de sterke punten en beperkingen van het model dat je gebruikt, en gebruik die kennis om _taken te prioriteren_ of _aangepaste sjablonen te maken_ die zijn geoptimaliseerd voor de mogelijkheden van het model.

3. **Iteratie en validatie zijn belangrijk.** Modellen ontwikkelen zich snel, net als de technieken voor prompt engineering. Als domeinexpert beschik je mogelijk over aanvullende context of criteria voor _jouw_ specifieke toepassing die niet gelden voor de bredere gemeenschap. Gebruik tools en technieken voor prompt engineering om het opstellen van prompts op gang te brengen en herhaal en valideer de resultaten vervolgens met je eigen intuïtie en domeinkennis. Leg je inzichten vast en bouw een **kennisbank** ((bijvoorbeeld promptbibliotheken)) die anderen als nieuw uitgangspunt kunnen gebruiken, zodat ze in de toekomst sneller kunnen itereren.

## Best practices

Laten we nu kijken naar veelgebruikte best practices die worden aanbevolen door professionals van [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) en [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Wat                              | Waarom                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evalueer de nieuwste modellen.       | Nieuwe generaties modellen hebben waarschijnlijk betere functies en kwaliteit, maar kunnen ook hogere kosten met zich meebrengen. Evalueer de impact ervan en neem vervolgens een besluit over de migratie.                                                                                |
| Scheid instructies en context   | Controleer of je model/provider _scheidingstekens definieert_ om instructies en primaire en secundaire inhoud duidelijker van elkaar te onderscheiden. Zo kunnen modellen tokens nauwkeuriger wegen.                                                         |
| Wees specifiek en duidelijk             | Geef meer details over de gewenste context, uitkomst, lengte, indeling, stijl enzovoort. Dit verbetert zowel de kwaliteit als de consistentie van de antwoorden. Leg beproefde aanpakken vast in herbruikbare sjablonen.                                                          |
| Beschrijf het duidelijk en gebruik voorbeelden      | Modellen reageren mogelijk beter op een aanpak waarbij je iets laat zien en uitlegt. Begin met een `zero-shot` aanpak waarbij je een instructie geeft (maar geen voorbeelden) en probeer daarna `few-shot` als verfijning enkele voorbeelden van de gewenste uitvoer te geven. Gebruik analogieën. |
| Gebruik aanwijzingen om het aanvullen op gang te brengen | Stuur het model in de richting van de gewenste uitkomst door het enkele beginwoorden of -zinnen te geven die het als startpunt voor het antwoord kan gebruiken.                                                                                                               |
| Benadruk het nog eens                       | Soms moet je een instructie aan het model herhalen. Geef instructies vóór en na de hoofdinhoud, combineer een instructie met een aanwijzing, enzovoort. Herhaal en valideer om te ontdekken wat werkt.                                                         |
| De volgorde is belangrijk                     | De volgorde waarin je informatie aan het model presenteert, kan van invloed zijn op de uitvoer, zelfs bij voorbeelden in de context, vanwege recentheidsbias. Probeer verschillende opties om te zien wat het beste werkt.                                                               |
| Geef het model een uitweg           | Geef het model een _terugval-_ antwoord dat het kan geven als het de taak om welke reden dan ook niet kan voltooien. Dit kan de kans verkleinen dat modellen onjuiste of verzonnen antwoorden genereren.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Houd er, zoals bij elke best practice, rekening mee dat _de resultaten kunnen variëren_ afhankelijk van het model, de taak en het domein. Gebruik deze aanbevelingen als uitgangspunt en experimenteer om te ontdekken wat voor jou het beste werkt. Evalueer je prompt-engineeringproces voortdurend opnieuw wanneer er nieuwe modellen en tools beschikbaar komen, met aandacht voor de schaalbaarheid van het proces en de kwaliteit van de antwoorden.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Opdracht

Gefeliciteerd! Je hebt het einde van de les bereikt! Tijd om enkele van deze concepten en technieken met echte voorbeelden in de praktijk te brengen!

Voor onze opdracht gebruiken we een Jupyter Notebook met oefeningen die je interactief kunt uitvoeren. Je kunt het Notebook ook uitbreiden met je eigen Markdown- en codecellen om ideeën en technieken zelf te verkennen.

### Fork om te beginnen de repo en

- (Aanbevolen) start GitHub Codespaces
- (Als alternatief kun je) de repo naar je lokale apparaat klonen en deze met Docker Desktop gebruiken
- (Of) open het Notebook in de Notebook-runtimeomgeving van je voorkeur.

### Configureer vervolgens je omgevingsvariabelen

- Kopieer het `.env.copy` bestand in de hoofdmap van de repo naar `.env` en vul de `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` en de `AZURE_OPENAI_DEPLOYMENT` waarden in. Ga terug naar de sectie [Learning Sandbox](#learning-sandbox) om te zien hoe.

### Open vervolgens het Jupyter Notebook

- Selecteer de runtimekernel. Als je optie 1 of 2 gebruikt, selecteer dan **Python (GenAI course)**, de Python 3.14.11-kernel die door de devcontainer wordt geleverd.

Je bent klaar om de oefeningen uit te voeren. Houd er rekening mee dat er hier geen _goede of foute_ antwoorden zijn: het gaat erom opties te verkennen door te experimenteren en intuïtie op te bouwen voor wat werkt met een bepaald model en toepassingsdomein.

_Daarom bevat deze les geen segmenten met codeoplossingen. In plaats daarvan bevat het Notebook Markdown-cellen met de titel "Mijn oplossing:", waarin ter referentie één voorbeeldresultaat wordt getoond._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Kennischeck

Welke van de volgende prompts volgt goede, redelijke best practices?

1. Laat me een afbeelding van rode auto zien
2. Laat me een afbeelding zien van een rode Volvo XC90 die bij zonsondergang bij een klif geparkeerd staat
3. Laat me een afbeelding zien van een rode Volvo XC90

A: 2, dit is de beste prompt omdat deze details geeft over 'wat' en specifiek is (niet zomaar een auto, maar een specifiek merk en model) en ook de omgeving beschrijft. 3 is de op één na beste, omdat die ook veel details bevat.

## 🚀 Uitdaging

Kijk of je de techniek met een 'aanwijzing' kunt toepassen op de prompt: Maak de zin af: "Laat me een afbeelding zien van een rode Volvo en ". Wat antwoordt het model en hoe zou je de prompt verbeteren?

## Goed gedaan! Ga verder met leren

Wil je meer leren over verschillende concepten van prompt engineering? Ga dan naar de [pagina voor verder leren](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) voor meer nuttige bronnen over dit onderwerp.

Ga naar les 5, waar we kijken naar [geavanceerde promptingtechnieken](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->