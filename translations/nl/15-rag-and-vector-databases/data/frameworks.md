# Neurale-netwerkframeworks

Zoals we al hebben geleerd, moeten we twee dingen doen om neurale netwerken efficiënt te kunnen trainen:

* Werken met tensors, bijvoorbeeld door ze te vermenigvuldigen, op te tellen en functies zoals sigmoid of softmax te berekenen
* De gradiënten van alle expressies berekenen om optimalisatie met gradiëntafdaling uit te voeren



Hoewel de `numpy` bibliotheek het eerste deel kan uitvoeren, hebben we een mechanisme nodig om gradiënten te berekenen. In het framework dat we in de vorige sectie hebben ontwikkeld, moesten we alle afgeleide functies handmatig programmeren in de `backward` methode, die backpropagation uitvoert. Idealiter biedt een framework ons de mogelijkheid om de gradiënten van *willekeurige expressies* die we kunnen definiëren te berekenen.

Een ander belangrijk punt is dat we berekeningen op een GPU of andere gespecialiseerde rekeneenheden, zoals een TPU, moeten kunnen uitvoeren. Het trainen van diepe neurale netwerken vereist *heel veel* berekeningen, en het is heel belangrijk dat we die berekeningen op GPU's kunnen paralleliseren.

> ✅ De term 'paralleliseren' betekent dat berekeningen over meerdere apparaten worden verdeeld.

Momenteel zijn TensorFlow en PyTorch de twee populairste neurale-netwerkframeworks. Beide bieden een low-level-API om met tensors te werken op zowel CPU als GPU. Boven op de low-level-API is er ook een API op hoger niveau, respectievelijk Keras en PyTorch Lightning genoemd.

Low-level-API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API op hoog niveau| Keras| PyTorch

**Met de low-level-API's** kun je in beide frameworks zogenaamde **berekeningsgrafieken**. Deze grafiek bepaalt hoe de uitvoer wordt berekend (meestal de verliesfunctie) met de opgegeven invoerparameters, en kan voor berekeningen naar de GPU worden gestuurd, als die beschikbaar is. Er zijn functies om deze berekeningsgrafiek te differentiëren en gradiënten te berekenen, die vervolgens kunnen worden gebruikt om modelparameters te optimaliseren.

**API's op hoog niveau** beschouwen neurale netwerken grotendeels als een **reeks lagen**, en maken het samenstellen van de meeste neurale netwerken veel eenvoudiger. Voor het trainen van het model moeten de gegevens doorgaans worden voorbereid en vervolgens moet een `fit` functie worden aangeroepen om het werk te doen.

Met de API op hoog niveau kun je heel snel gangbare neurale netwerken samenstellen zonder je druk te maken over allerlei details. Tegelijkertijd biedt de low-level-API veel meer controle over het trainingsproces. Daarom wordt deze veel gebruikt in onderzoek, wanneer je met nieuwe architecturen voor neurale netwerken werkt.

Het is ook belangrijk om te begrijpen dat je beide API's samen kunt gebruiken. Je kunt bijvoorbeeld je eigen netwerklaagarchitectuur ontwikkelen met de low-level-API en die vervolgens gebruiken in een groter netwerk dat met de API op hoog niveau is samengesteld en getraind. Of je kunt met de API op hoog niveau een netwerk definiëren als een reeks lagen en vervolgens je eigen low-level-trainingslus gebruiken om het model te optimaliseren. Beide API's gebruiken dezelfde onderliggende basisconcepten en zijn ontworpen om goed samen te werken.

## Leren

In deze cursus bieden we de meeste inhoud zowel voor PyTorch als voor TensorFlow aan. Je kunt het framework van je voorkeur kiezen en alleen de bijbehorende notebooks doornemen. Als je niet zeker weet welk framework je moet kiezen, lees dan online discussies over **PyTorch versus TensorFlow**. Je kunt ook beide frameworks bekijken om een beter inzicht te krijgen.

Waar mogelijk gebruiken we API's op hoog niveau om het eenvoudig te houden. We vinden het echter belangrijk om te begrijpen hoe neurale netwerken vanaf de basis werken. Daarom beginnen we met de low-level-API en tensors. Wil je snel aan de slag en niet veel tijd besteden aan het leren van deze details, dan kun je die onderdelen overslaan en direct naar de notebooks over API's op hoog niveau gaan.

## ✍️ Oefeningen: frameworks

Ga verder met je leertraject in de volgende notebooks:

Low-level-API | TensorFlow+Keras-notebook | PyTorch
--------------|-------------------------------------|--------------------------------
API op hoog niveau| Keras | *PyTorch Lightning*

Nu je de frameworks onder de knie hebt, blikken we terug op het begrip overfitting.

# Overfitting

Overfitting is een uiterst belangrijk begrip in machine learning, en het is heel belangrijk om het goed te begrijpen!

Bekijk het volgende probleem: het benaderen van 5 punten (weergegeven door `x` in de onderstaande grafieken):

!lineair | overfit
-------------------------|--------------------------
**Lineair model, 2 parameters** | **Niet-lineair model, 7 parameters**
Trainingsfout = 5,3 | Trainingsfout = 0
Validatiefout = 5,1 | Validatiefout = 20

* Links zien we een goede benadering met een rechte lijn. Omdat het aantal parameters passend is, weet het model de verdeling van de punten goed te benaderen.
* Rechts is het model te krachtig. Omdat we maar 5 punten hebben en het model 7 parameters heeft, kan het zich zo aanpassen dat het door alle punten gaat, waardoor de trainingsfout 0 is. Hierdoor kan het model het juiste patroon in de gegevens echter niet leren, waardoor de validatiefout erg hoog is.

Het is heel belangrijk om een goede balans te vinden tussen de complexiteit van het model (het aantal parameters) en het aantal trainingsvoorbeelden.

## Waarom overfitting optreedt

  * Te weinig trainingsgegevens
  * Te krachtig model
  * Te veel ruis in de invoergegevens

## Overfitting detecteren

Zoals je in de bovenstaande grafiek kunt zien, herken je overfitting aan een zeer lage trainingsfout en een hoge validatiefout. Normaal gesproken zien we tijdens het trainen eerst dat zowel de trainingsfout als de validatiefout afneemt. Op een gegeven moment kan de validatiefout stoppen met dalen en weer gaan stijgen. Dat is een teken van overfitting en een indicatie dat we waarschijnlijk op dat moment moeten stoppen met trainen (of op zijn minst een momentopname van het model moeten maken).

overfitting

## Overfitting voorkomen

Als je ziet dat er overfitting optreedt, kun je een van de volgende dingen doen:

 * De hoeveelheid trainingsgegevens vergroten
 * De complexiteit van het model verminderen
 * Een regularisatietechniek gebruiken, zoals Dropout, die we later zullen bespreken.

## Overfitting en de bias-variantieafweging

Overfitting is eigenlijk een voorbeeld van een algemener statistisch probleem dat de bias-variantieafweging wordt genoemd. Als we de mogelijke bronnen van fouten in ons model bekijken, zien we twee soorten fouten:

* **Biasfouten** ontstaan doordat ons algoritme de relatie tussen trainingsgegevens niet goed kan vastleggen. Dit kan komen doordat ons model niet krachtig genoeg is (**underfitting**).
* **Variantiefouten**, ontstaan doordat het model ruis in de invoergegevens benadert in plaats van betekenisvolle verbanden (**overfitting**).

Tijdens het trainen neemt de biasfout af (naarmate ons model leert de gegevens te benaderen), terwijl de variantiefout toeneemt. Het is belangrijk om de training te stoppen — handmatig (wanneer we overfitting vaststellen) of automatisch (door regularisatie toe te passen) — om overfitting te voorkomen.

## Conclusie

In deze les heb je geleerd wat de verschillen zijn tussen de verschillende API's van de twee populairste AI-frameworks, TensorFlow en PyTorch. Daarnaast heb je kennisgemaakt met een zeer belangrijk onderwerp: overfitting.

## 🚀 Uitdaging

In de bijbehorende notebooks vind je onderaan 'opdrachten'; doorloop de notebooks en voer de opdrachten uit.

## Herhaling en zelfstudie

Doe wat onderzoek naar de volgende onderwerpen:

- TensorFlow
- PyTorch
- Overfitting

Stel jezelf de volgende vragen:

- Wat is het verschil tussen TensorFlow en PyTorch?
- Wat is het verschil tussen overfitting en underfitting?

## Opdracht

In dit practicum los je twee classificatieproblemen op met volledig verbonden netwerken met één en meerdere lagen, met PyTorch of TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->