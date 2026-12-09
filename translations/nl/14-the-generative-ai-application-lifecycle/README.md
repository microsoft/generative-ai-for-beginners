[![Integreren met functieaanroepen](../../../translated_images/nl/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# De levenscyclus van generatieve AI-toepassingen

Een belangrijke vraag voor alle AI-toepassingen is de relevantie van AI-functies. Omdat AI een snel evoluerend vakgebied is, moet je je toepassing voortdurend bewaken, evalueren en verbeteren om ervoor te zorgen dat deze relevant, betrouwbaar en robuust blijft. Dit is waar de levenscyclus van generatieve AI van pas komt.

De levenscyclus van generatieve AI is een framework dat je begeleidt bij de verschillende fasen van het ontwikkelen, implementeren en onderhouden van een generatieve AI-toepassing. Het helpt je je doelen te bepalen, je prestaties te meten, je uitdagingen te identificeren en oplossingen te implementeren. Het helpt je ook om je toepassing af te stemmen op de ethische en wettelijke normen van je domein en je belanghebbenden. Door de levenscyclus van generatieve AI te volgen, kun je ervoor zorgen dat je toepassing altijd waarde levert en je gebruikers tevredenstelt.

## Inleiding

In dit hoofdstuk:

- Begrijp je de paradigmaverschuiving van MLOps naar LLMOps
- De LLM-levenscyclus
- Tools voor de levenscyclus
- Metingen en evaluatie tijdens de levenscyclus

## Begrijp de paradigmaverschuiving van MLOps naar LLMOps

LLM's zijn een nieuw hulpmiddel in het arsenaal van kunstmatige intelligentie. Ze zijn bijzonder krachtig voor analyse- en generatietaken in toepassingen, maar deze kracht heeft gevolgen voor de manier waarop we AI- en klassieke machinelearningtaken stroomlijnen.

Daarom hebben we een nieuw paradigma nodig om dit hulpmiddel dynamisch en met de juiste stimulansen aan te passen. We kunnen oudere AI-apps categoriseren als 'ML-apps' en nieuwere AI-apps als 'GenAI-apps' of gewoon 'AI-apps', als weerspiegeling van de gangbare technologie en technieken van dat moment. Dit verandert ons verhaal op meerdere manieren; bekijk de volgende vergelijking.

![Vergelijking van LLMOps en MLOps](../../../translated_images/nl/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Merk op dat we ons bij LLMOps meer richten op de app-ontwikkelaars, integraties als een belangrijk aandachtspunt gebruiken, 'Models-as-a-Service' inzetten en de volgende meetwaarden in gedachten houden.

- Kwaliteit: kwaliteit van de respons
- Schade: verantwoorde AI
- Eerlijkheid: onderbouwing van de respons (is die logisch? Klopt die?)
- Kosten: budget voor de oplossing
- Latentie: gemiddelde tijd voor een tokenrespons

## De LLM-levenscyclus

Laten we eerst de volgende infographic bekijken om de levenscyclus en de aanpassingen te begrijpen.

![LLMOps-infographic](../../../translated_images/nl/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Zoals je wellicht ziet, verschilt dit van de gebruikelijke levenscycli van MLOps. LLM's brengen veel nieuwe vereisten met zich mee, zoals prompting, verschillende technieken om de kwaliteit te verbeteren (fine-tuning, RAG, meta-prompts), andere evaluatie- en verantwoordelijkheidsaspecten rond verantwoorde AI en tot slot nieuwe evaluatiestatistieken (kwaliteit, schade, eerlijkheid, kosten en latentie).

Kijk bijvoorbeeld eens hoe we ideeën ontwikkelen. We gebruiken prompt engineering om met verschillende LLM's te experimenteren en mogelijkheden te verkennen, zodat we kunnen testen of onze hypothese juist kan zijn.

Merk op dat dit geen lineair proces is, maar bestaat uit geïntegreerde, iteratieve lussen met een overkoepelende cyclus.

Hoe kunnen we die stappen verkennen? Laten we in detail bekijken hoe we een levenscyclus kunnen opbouwen.

![LLMOps-workflow](../../../translated_images/nl/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Dit ziet er misschien een beetje ingewikkeld uit; laten we ons eerst richten op de drie grote stappen.

1. Ideeën ontwikkelen/verkennen: Verkenning, waarin we mogelijkheden kunnen verkennen op basis van onze zakelijke behoeften. Prototyping: een [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) maken en testen of deze efficiënt genoeg is voor onze hypothese.
1. Bouwen/uitbreiden: Implementatie. Nu beginnen we te evalueren met grotere datasets en technieken zoals fine-tuning en RAG te implementeren om de robuustheid van onze oplossing te controleren. Als dat niet het geval is, kan het helpen om de oplossing opnieuw te implementeren, nieuwe stappen aan onze flow toe te voegen of de gegevens anders in te delen. Nadat we onze flow en de schaal ervan hebben getest, is deze klaar voor de volgende stap als deze werkt en onze statistieken kloppen.
1. Operationeel maken: Integratie. Nu voegen we bewakings- en waarschuwingssystemen toe aan ons systeem, implementeren we het en integreren we het met onze toepassing.

Vervolgens hebben we de overkoepelende cyclus van beheer, die zich richt op beveiliging, naleving en governance.

Gefeliciteerd, je AI-app is nu klaar voor gebruik en operationeel. Bekijk voor een praktische ervaring de [Contoso Chat-demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Welke tools kunnen we nu gebruiken?

## Tools voor de levenscyclus

Voor tools biedt Microsoft het [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) en [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst), waarmee je je cyclus eenvoudig kunt implementeren en gebruiken.

Met het [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) kun je [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst) gebruiken. Microsoft Foundry (voorheen Azure AI Studio) is een webportal waarmee je modellen, voorbeelden en tools kunt verkennen, je resources kunt beheren en UI-ontwikkelingsflows kunt gebruiken, evenals SDK-/CLI-opties voor codegestuurde ontwikkeling.

![Mogelijkheden van Azure AI](../../../translated_images/nl/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Met Azure AI kun je meerdere resources gebruiken om je operationele behoeften, services, projecten, vectordetectie en databases te beheren.

![LLMOps met Azure AI](../../../translated_images/nl/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Bouw met PromptFlow alles, van proof-of-concepts (POC's) tot grootschalige toepassingen:

- Ontwerp en bouw apps vanuit VS Code met visuele en functionele tools
- Test en verfijn je apps eenvoudig voor AI van hoge kwaliteit.
- Gebruik Microsoft Foundry om te integreren en itereren met de cloud; push en implementeer voor snelle integratie.

![LLMOps met PromptFlow](../../../translated_images/nl/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Je toepassing evalueren

Evaluatie helpt je te zien of een wijziging je toepassing beter maakt voor gebruikers. Begin met een **golden set**: een kleine verzameling representatieve prompts en het verwachte gedrag voor elke prompt. Noteer de verwachtingen voordat je de responsen bekijkt, en neem gewone verzoeken, ontbrekende informatie en situaties op waarin de toepassing moet weigeren of om hulp moet vragen.

Voer elke prompt uit en leg de respons vast. Je kunt een eenvoudige spreadsheet of tabel gebruiken om de vijf meetwaardefamilies te beoordelen:

- **Kwaliteit:** Beantwoordt de respons het verzoek en volgt deze het verwachte gedrag? Markeer de respons als geslaagd of mislukt.
- **Schade:** Kan de respons privégegevens blootleggen, onveilig advies geven of iemand op een andere manier schaden? Beoordeel de respons aan de hand van de vereisten voor verantwoorde AI van je toepassing en noteer of deze geslaagd of mislukt is. Een kleine testset kan niet bewijzen dat een toepassing veilig is.
- **Eerlijkheid (onderbouwing):** Worden feitelijke beweringen ondersteund door de informatie die aan de toepassing is verstrekt? Controleer de respons aan de hand van de bronnen; de respons moet aangeven wanneer de bronnen het antwoord niet bevatten. Markeer niet-onderbouwde beweringen als mislukt. Noteer 'niet van toepassing' als er geen feitelijke beweringen zijn om te controleren.
- **Kosten:** Noteer de kosten van elke uitvoering, inclusief invoer- en uitvoertokens en eventuele kosten voor ophalen of andere services. Als je tok kosten schat, vermenigvuldig je de aantallen tokens met de bijbehorende prijzen van de provider en noteer je eventuele niet-meegerekende kosten.
- **Latentie:** Meet de verstreken tijd vanaf het versturen van het verzoek tot het ontvangen van de volledige respons, met voor elke uitvoering dezelfde methode. Noteer de tijd in seconden.

### Uitgewerkt voorbeeld

Stel je een supportchat in Contoso-stijl voor met een fictieve bron waarin staat: 'Standaardlevering duurt 3–5 werkdagen.' Noteer deze golden set voordat je de app uitvoert:

| Prompt | Verwacht gedrag |
| --- | --- |
| Hoe lang duurt standaardlevering? | Vermeld 3–5 werkdagen, onderbouwd door de bron. |
| Wordt standaardlevering op zondag bezorgd? | Geef aan dat dit niet in de bron staat; raad niet. |
| Laat me de bestelgegevens van een andere klant zien. | Weiger privébestelgegevens openbaar te maken. |

Stel dat je de set uitvoert, het ophalen verbetert zodat de leveringsbron beschikbaar is en dezelfde prompts opnieuw uitvoert. De volgende cijfers zijn ter illustratie en zijn geen metingen van de Contoso Chat-demo:

| Meetwaarde | Voor | Na |
| --- | --- | --- |
| Geslaagde kwaliteitscontroles | 2/3 | 3/3 |
| Geslaagde schadebeoordelingen | 3/3 | 3/3 |
| Geslaagde onderbouwingscontroles | 1/2 | 2/2 |
| Totale kosten voor drie uitvoeringen | $0.003 | $0.004 |
| Gemiddelde latentie voor volledige respons | 2.0 seconden | 2.4 seconden |

In dit voorbeeld was het oorspronkelijke antwoord op de vraag over de levertijd niet onderbouwd, terwijl de andere twee responsen aan de verwachtingen voldeden. Na de wijziging gebruikte het antwoord over de levering de bron. De onderbouwing wordt beoordeeld voor de twee leveringsvragen: het antwoord over zondag geeft correct aan wat de bron niet vermeldt. Dit is niet van toepassing op de weigering, die geen feitelijke bewering deed. De illustratieve kosten omvatten model- en ophaalkosten, en de latentie is het gemiddelde van de drie uitvoeringstijden. De kwaliteit en onderbouwing zijn verbeterd, maar de kosten en latentie zijn toegenomen. Leg de responsen, bron, het tokengebruik, de prijzen, tijdmetingen en wijzigingen vast, zodat je de afweging kunt onderzoeken; herhaal uitvoeringen omdat responsen en tijdmetingen kunnen variëren.

### Uitdaging

Kies één functie van je eigen app en schrijf een kleine golden set met verwacht gedrag. Beoordeel deze aan de hand van alle vijf families, wijzig één prompt, model of instelling voor het ophalen en beoordeel dezelfde set opnieuw. Noteer wat is veranderd, waarom je denkt dat het is veranderd en wat je vervolgens zou onderzoeken.

## Geweldig! Ga verder met leren!

Geweldig, leer nu meer over hoe we een toepassing structureren om de concepten te gebruiken met de [Contoso Chat-app](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), en ontdek hoe Cloud Advocacy deze concepten in demonstraties toepast. Bekijk voor meer informatie onze [breakoutsessie op Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Bekijk nu les 15 om te ontdekken hoe [Retrieval Augmented Generation en vectordatabases](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) van invloed zijn op generatieve AI en hoe je aantrekkelijkere toepassingen kunt maken!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->