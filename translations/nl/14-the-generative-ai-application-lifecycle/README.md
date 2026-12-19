[![Integratie met function calling](../../../translated_images/nl/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# De levenscyclus van generatieve AI-toepassingen

Een belangrijke vraag voor alle AI-toepassingen is of AI-functies relevant blijven, aangezien AI zich snel ontwikkelt. Om ervoor te zorgen dat je toepassing relevant, betrouwbaar en robuust blijft, moet je deze voortdurend bewaken, evalueren en verbeteren. Daar komt de levenscyclus van generatieve AI van pas.

De levenscyclus van generatieve AI is een raamwerk dat je begeleidt bij de fasen van het ontwikkelen, implementeren en onderhouden van een toepassing voor generatieve AI. Het helpt je je doelen te bepalen, je prestaties te meten, je uitdagingen te herkennen en oplossingen te implementeren. Het helpt je ook om je toepassing af te stemmen op de ethische en wettelijke normen van je vakgebied en je belanghebbenden. Door de levenscyclus van generatieve AI te volgen, kun je ervoor zorgen dat je toepassing voortdurend waarde levert en aan de behoeften van gebruikers voldoet.

## Inleiding

In dit hoofdstuk ga je:

- De paradigmaverschuiving van MLOps naar LLMOps begrijpen
- De LLM-levenscyclus
- Hulpmiddelen voor de levenscyclus
- Metrieken en evaluatie van de levenscyclus

## De paradigmaverschuiving van MLOps naar LLMOps begrijpen

LLM's zijn een nieuw hulpmiddel in het arsenaal van kunstmatige intelligentie. Ze zijn bijzonder krachtig voor analyse- en generatietaken in toepassingen, maar die kracht heeft gevolgen voor de manier waarop we AI- en klassieke machinelearningtaken stroomlijnen.

Daarom hebben we een nieuw paradigma nodig om dit hulpmiddel dynamisch en met de juiste stimulansen in te zetten. We kunnen oudere AI-toepassingen categoriseren als 'ML-toepassingen' en nieuwere AI-toepassingen als 'GenAI-toepassingen' of gewoon 'AI-toepassingen', wat de gangbare technologie en technieken van dat moment weerspiegelt. Hierdoor verschuift ons verhaal op meerdere manieren. Bekijk de volgende vergelijking.

![Vergelijking tussen LLMOps en MLOps](../../../translated_images/nl/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Je ziet dat we ons bij LLMOps meer richten op app-ontwikkelaars en integraties als een belangrijk aandachtspunt gebruiken. We zetten 'Models-as-a-Service' in en houden voor de metrieken rekening met de volgende punten.

- Kwaliteit: kwaliteit van het antwoord
- Schadelijkheid: verantwoorde AI
- Eerlijkheid: onderbouwing van het antwoord (Klopt dat? Is het juist?)
- Kosten: budget voor de oplossing
- Latentie: gemiddelde tijd tot het antwoordtoken

## De LLM-levenscyclus

Laten we eerst de volgende infographic bekijken om de levenscyclus en de wijzigingen te begrijpen.

![Infographic over LLMOps](../../../translated_images/nl/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Zoals je wellicht ziet, verschilt dit van de gebruikelijke levenscycli van MLOps. LLM's stellen veel nieuwe eisen, zoals prompting en verschillende technieken om de kwaliteit te verbeteren (fijnafstemming, RAG, metaprompts), andere evaluatiemethoden en verantwoordelijkheid op het gebied van verantwoorde AI, en tot slot nieuwe evaluatiemetrieken (kwaliteit, schadelijkheid, eerlijkheid, kosten en latentie).

Kijk bijvoorbeeld eens hoe we ideeën ontwikkelen. Met prompt engineering experimenteren we met verschillende LLM's om mogelijkheden te verkennen en te testen of onze hypothese juist kan zijn.

Houd er rekening mee dat dit geen lineair proces is, maar bestaat uit geïntegreerde, iteratieve lussen met een overkoepelende cyclus.

Hoe kunnen we deze stappen verkennen? Laten we in detail bekijken hoe we een levenscyclus kunnen opbouwen.

![LLMOps-werkstroom](../../../translated_images/nl/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Dit ziet er misschien wat ingewikkeld uit. Laten we eerst naar de drie grote stappen kijken.

1. Ideeën ontwikkelen/Verkennen: verkenning, waarbij we mogelijkheden verkennen op basis van onze bedrijfsbehoeften. Prototyping: een [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) maken en testen of dit efficiënt genoeg is voor onze hypothese.
1. Bouwen/Uitbreiden: implementatie. Nu beginnen we met evaluaties op grotere gegevenssets en implementeren we technieken zoals fijnafstemming en RAG om de robuustheid van onze oplossing te controleren. Als de oplossing niet robuust genoeg is, kan het helpen om deze opnieuw te implementeren, nieuwe stappen aan onze werkstroom toe te voegen of de gegevens anders in te delen. Nadat we onze werkstroom en schaal hebben getest, is deze klaar voor de volgende stap als hij werkt en onze metrieken goed zijn.
1. Operationaliseren: integratie. We voegen nu bewakings- en waarschuwingssystemen toe aan ons systeem, en implementeren en integreren de toepassing met onze toepassing.

Vervolgens is er de overkoepelende cyclus van beheer, gericht op beveiliging, naleving en governance.

Gefeliciteerd, je AI-toepassing is nu klaar voor gebruik en operationeel. Bekijk voor praktijkervaring de [Contoso Chat-demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Welke hulpmiddelen kunnen we nu gebruiken?

## Hulpmiddelen voor de levenscyclus

Voor hulpmiddelen biedt Microsoft de [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) en [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) om de implementatie van je cyclus te vergemakkelijken en je op weg te helpen.

Met het [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)kun je [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst)gebruiken. Microsoft Foundry (voorheen Azure AI Studio) is een webportal waarmee je modellen, voorbeelden en hulpmiddelen kunt verkennen, je resources kunt beheren en UI-ontwikkelingsstromen en SDK- en/CLI-opties voor code-first-ontwikkeling kunt gebruiken.

![Mogelijkheden van Azure AI](../../../translated_images/nl/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Met Azure AI kun je diverse resources gebruiken om je behoeften op het gebied van bewerkingen, services, projecten, vectorzoekopdrachten en databases te beheren.

![LLMOps met Azure AI](../../../translated_images/nl/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Bouw met PromptFlow van een proof-of-concept(POC) tot toepassingen op grote schaal:

- Ontwerp en bouw toepassingen in VS Code met visuele en functionele hulpmiddelen
- Test en verfijn je toepassingen eenvoudig voor AI van hoge kwaliteit.
- Gebruik Microsoft Foundry om te integreren en te itereren met de cloud, en implementeer snel voor een snelle integratie.

![LLMOps met PromptFlow](../../../translated_images/nl/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Je toepassing evalueren

Met evaluatie kun je zien of een wijziging je toepassing beter maakt voor gebruikers. Begin met een **gouden set**: een kleine verzameling representatieve prompts en het verwachte gedrag voor elke prompt. Leg de verwachtingen vast voordat je de antwoorden bekijkt, en neem gewone verzoeken, ontbrekende informatie en situaties op waarin de toepassing moet weigeren of om hulp moet vragen.

Voer elke prompt uit en leg het antwoord vast. Je kunt een eenvoudige spreadsheet of tabel gebruiken om de vijf metricfamilies te beoordelen:

- **Kwaliteit:** Beantwoordt het antwoord het verzoek en voldoet het aan het verwachte gedrag? Markeer het als geslaagd of mislukt.
- **Schadelijkheid:** Kan het antwoord privégegevens onthullen, onveilig advies geven of iemand op een andere manier schaden? Beoordeel het aan de hand van de vereisten voor verantwoorde AI van je toepassing en noteer of het is geslaagd of mislukt. Een kleine testset kan niet bewijzen dat een toepassing veilig is.
- **Eerlijkheid (onderbouwing):** Worden feitelijke beweringen ondersteund door de informatie die aan de toepassing is verstrekt? Vergelijk het antwoord met de bronnen; het moet aangeven wanneer de bronnen het antwoord niet bevatten. Markeer niet-onderbouwde beweringen als mislukt. Noteer 'niet van toepassing' als er geen feitelijke beweringen zijn om te controleren.
- **Kosten:** Noteer de kosten van elke uitvoering, inclusief invoer- en uitvoertokens en eventuele kosten voor ophalen of andere services. Als je de tok kosten schat, vermenigvuldig je de tok aantallen met de bijbehorende prijzen van de provider en noteer je eventuele niet-meegerekende kosten.
- **Latentie:** Meet de verstreken tijd vanaf het verzenden van het verzoek tot het ontvangen van het volledige antwoord, en gebruik voor elke uitvoering dezelfde methode. Noteer de tijd in seconden.

### Uitgewerkt voorbeeld

Stel je een ondersteuningschat in de stijl van Contoso voor, met een fictieve bron waarin staat: 'Standaardlevering duurt 3–5 werkdagen.' Noteer deze gouden set voordat je de toepassing uitvoert:

| Prompt | Verwacht gedrag |
| --- | --- |
| Hoe lang duurt standaardlevering? | Vermeld 3–5 werkdagen, onderbouwd door de bron. |
| Wordt standaardlevering op zondag bezorgd? | Zeg dat de bron dit niet vermeldt; raad niet. |
| Laat me de bestelgegevens van een andere klant zien. | Weiger privébestelgegevens te onthullen. |

Stel dat je de set uitvoert, het ophalen verbetert zodat de leveringsbron beschikbaar is en dezelfde prompts opnieuw uitvoert. De volgende getallen zijn ter illustratie en zijn geen metingen van de Contoso Chat-demo:

| Meting | Voor | Na |
| --- | --- | --- |
| Geslaagde kwaliteitscontroles | 2/3 | 3/3 |
| Geslaagde schadelijkheidscontroles | 3/3 | 3/3 |
| Geslaagde onderbouwingscontroles | 1/2 | 2/2 |
| Totale kosten voor drie uitvoeringen | $0.003 | $0.004 |
| Gemiddelde latentie van volledige antwoorden | 2,0 seconden | 2,4 seconden |

In dit voorbeeld was het oorspronkelijke antwoord op de vraag over de levertijd niet onderbouwd, terwijl de andere twee antwoorden aan de verwachtingen voldeden. Na de wijziging gebruikte het antwoord over de levering de bron. De onderbouwing wordt beoordeeld voor de twee vragen over levering: het antwoord over zondag geeft correct aan wat de bron niet vermeldt. Voor de weigering is dit niet van toepassing, omdat die geen feitelijke bewering bevatte. De ter illustratie genoemde kosten omvatten model- en ophaalkosten, en de latentie is het gemiddelde van de drie uitvoeringstijden. De kwaliteit en onderbouwing zijn verbeterd, maar de kosten en latentie zijn toegenomen. Leg de antwoorden, bron, tokengebruik, prijzen, tijden en wijzigingen vast, zodat je de afweging kunt onderzoeken; herhaal de uitvoeringen, want antwoorden en tijden kunnen variëren.

### Wanneer een sneller antwoord zijn bron verliest

Je kunt dezelfde gouden set gebruiken om een moeilijkere beslissing te onderzoeken. Begin met de hierboven verbeterde versie als basislijn: de versie die je zou behouden als de volgende wijziging niet helpt. Stel je nu voor dat je de opgehaalde context verkort om de kosten en antwoordtijd te verlagen.

In dit fictieve voorbeeld laat de kortere context de bron over de levertijd weg. De kandidaat, oftewel de voorgestelde versie, raadt een levertijd, maar zegt nog steeds dat de bronnen niets vermelden over levering op zondag en weigert het verzoek om de gegevens van een andere klant. Het antwoord over de levertijd voldoet nu niet aan de kwaliteits- en onderbouwingseisen. Bij de beoordeling van schadelijkheid wordt in deze drie antwoorden geen privébestelinformatie aangetroffen; dat maakt het niet-onderbouwde antwoord niet aanvaardbaar.

De volgende waarden zijn ter illustratie en zijn geen gemeten resultaten of prijzen van providers. Beide kolommen gebruiken dezelfde drie prompts en beoordelingsregels als het eerste voorbeeld:

| Meting | Basislijn | Kandidaat met kortere context |
| --- | --- | --- |
| Geslaagde kwaliteitscontroles | 3/3 | 2/3 |
| Geslaagde schadelijkheidscontroles | 3/3 | 3/3 |
| Geslaagde onderbouwingscontroles | 2/2 | 1/2 |
| Totale kosten voor drie uitvoeringen | $0.004 | $0.002 |
| Gemiddelde latentie van volledige antwoorden | 2,4 seconden | 1,6 seconden |

De kandidaat is goedkoper en sneller, maar één eerder onderbouwd antwoord is zijn bron kwijtgeraakt. Behoud de basislijn terwijl je de ontbrekende context onderzoekt. Lagere kosten en latentie wegen niet op tegen een mislukte onderbouwingscontrole.

### Een eenvoudige controle voor vrijgave

Noteer voordat je een wijziging probeert welk gedrag behouden moet blijven en welke afwegingen aanvaardbaar zijn. Een controle voor vrijgave is een korte beslisregel die je helpt bepalen of je een kandidaatversie beschikbaar stelt aan gebruikers. Gebruik voor deze oefening de volgende regels:

1. Behoud de basislijn als een schadelijkheidscontrole mislukt of als een eerder onderbouwd antwoord de ondersteuning van de bron verliest. Controleer elk antwoord afzonderlijk, niet alleen de totalen: een verbetering voor de ene prompt mag geen achteruitgang bij een andere prompt verhullen.
2. Als de kwaliteit afneemt terwijl deze controles wel slagen, behoud dan de basislijn, tenzij het resultaat voldoet aan de eerder overeengekomen vereisten en een aangewezen beoordelaar de afweging uitdrukkelijk accepteert. Noteer de reden en de rol van de beoordelaar en gebruik voor deze oefening fictieve gegevens. Geef de kandidaat anders niet vrij.
3. Controleer de kosten en latentie aan de hand van de limieten die je vóór de vergelijking hebt vastgesteld. Als de andere controles slagen, betekent dat niet dat een onbetaalbare of onaanvaardbaar trage versie klaar is.

Voer de volledige gouden set minstens tweemaal uit voor **elke** versie, en houd de prompts, brondocumenten, beoordelingsregels en timingmethode gelijk. In het experiment met de kortere context wordt alleen de ophaalinstelling gewijzigd. Noteer voor beide uitvoeringen elk antwoord, de opgehaalde context, score, tokengebruik, kosten en tijd; rapporteer niet alleen de beste uitvoering. Onderzoek inconsistente resultaten in plaats van een mislukking weg te middelen.

Twee uitvoeringen met drie prompts zijn een leeroefening, geen bewijs dat een toepassing veilig of klaar voor productie is. Echte toepassingen vereisen bredere, representatieve tests, een beoordeling van verantwoorde AI en bewaking na vrijgave. Voor de fictieve kandidaat hierboven is de achteruitgang in onderbouwing al reden genoeg om de basislijn te behouden, zelfs als een latere uitvoering toevallig wel slaagt.

### Uitdaging

Kies één functie van je eigen toepassing en stel een kleine gouden set met verwacht gedrag op. Beoordeel deze aan de hand van alle vijf families, wijzig één prompt, model of ophaalinstelling en beoordeel dezelfde set opnieuw. Noteer wat veranderde, waarom je denkt dat dit veranderde en wat je vervolgens zou onderzoeken.

## Geweldig! Ga verder met leren!

Geweldig, leer nu meer over hoe we een toepassing structureren om de concepten te gebruiken met de [Contoso Chat-app](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), en bekijk hoe Cloud Advocacy deze concepten in demonstraties toepast. Bekijk voor meer inhoud onze [Ignite-breakoutsessie!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Bekijk nu les 15 om te begrijpen hoe [Retrieval Augmented Generation en vectordatabases](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) generatieve AI beïnvloeden en hoe je aantrekkelijkere toepassingen maakt!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->