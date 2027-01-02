# Inleiding tot neurale netwerken. Meerlagige perceptron

In het vorige onderdeel heb je kennisgemaakt met het eenvoudigste neurale netwerkmodel: de perceptron met één laag, een lineair classificatiemodel voor twee klassen.

In dit onderdeel breiden we dit model uit tot een flexibeler raamwerk, waarmee we:

* uitvoeren **classificatie van meerdere klassen** naast classificatie van twee klassen
* oplossen **regressieproblemen** naast classificatie
* klassen scheiden die niet lineair scheidbaar zijn

We ontwikkelen ook ons eigen modulaire raamwerk in Python, waarmee we verschillende neurale-netwerkarchitecturen kunnen samenstellen.

## Formalisering van machine learning

Laten we beginnen met het formaliseren van het machine-learningprobleem. Stel dat we een trainingsdataset hebben **X** met labels **Y**, en dat we een model *f* moeten bouwen dat zo nauwkeurig mogelijke voorspellingen doet. De kwaliteit van voorspellingen wordt gemeten met een **verliesfunctie** &lagran;. De volgende verliesfuncties worden vaak gebruikt:

* Voor regressieproblemen, waarbij we een getal moeten voorspellen, kunnen we de **absolute fout** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|of de **kwadratische fout** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Voor classificatie gebruiken we **0-1-verlies** (dat in wezen hetzelfde is als de **nauwkeurigheid** van het model), of het **logistische verlies**.

Voor de perceptron met één laag werd de functie *f* gedefinieerd als een lineaire functie *f(x)=wx+b* (hierbij *w* is de gewichtsmatrix, *x* is de vector met invoerkenmerken en *b* is de biasvector). Bij verschillende neurale-netwerkarchitecturen kan deze functie een complexere vorm aannemen.

> Bij classificatie is het vaak wenselijk om de kansen van de bijbehorende klassen als uitvoer van het netwerk te krijgen. Om willekeurige getallen om te zetten in kansen (bijvoorbeeld om de uitvoer te normaliseren), gebruiken we vaak de **softmax** functie &sigma;, en wordt de functie *f* als volgt *f(x)=&sigma;(wx+b)*

In de definitie van *f* hierboven worden *w* en *b* genoemd **parameters** &theta;=⟨*w,b*⟩. Gegeven de dataset ⟨**X**,**Y**⟩, kunnen we de totale fout op de hele dataset berekenen als functie van de parameters &theta;.

> ✅ **Het doel van het trainen van een neuraal netwerk is om de fout te minimaliseren door de parameters te variëren &theta;**

## Optimalisatie met gradiëntafdaling

Er bestaat een bekende methode voor functieoptimalisatie die **gradiëntafdaling**. heet. Het idee is dat we een afgeleide kunnen berekenen (in meerdere dimensies ook wel de **gradiënt**) van de verliesfunctie ten opzichte van de parameters, en de parameters zo kunnen variëren dat de fout afneemt. Dit kunnen we als volgt formaliseren:

* Initialiseer de parameters met willekeurige waarden w<sup>(0)</sup>, b<sup>(0)</sup>
* Herhaal de volgende stap vele malen:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Tijdens het trainen worden de optimalisatiestappen geacht te worden berekend op basis van de volledige dataset (onthoud dat het verlies wordt berekend als een som over alle trainingsvoorbeelden). In de praktijk nemen we echter kleine delen van de dataset, die **minibatches**, worden genoemd, en berekenen we de gradiënten op basis van een subset van de gegevens. Omdat de subset telkens willekeurig wordt gekozen, heet deze methode **stochastische gradiëntafdaling** (SGD).

## Meerlagige perceptrons en backpropagation

Zoals we hierboven hebben gezien, kan een netwerk met één laag lineair scheidbare klassen classificeren. Om een rijker model te bouwen, kunnen we meerdere netwerklagen combineren. Wiskundig betekent dit dat de functie *f* een complexere vorm krijgt en in meerdere stappen wordt berekend:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Hierbij, &alpha; is een **niet-lineaire activatiefunctie**, &sigma; is een softmaxfunctie, en de parameters &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Het algoritme voor gradiëntafdaling blijft hetzelfde, maar het wordt moeilijker om de gradiënten te berekenen. Met de kettingregel kunnen we de afgeleiden als volgt berekenen:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ De kettingregel wordt gebruikt om afgeleiden van de verliesfunctie ten opzichte van de parameters te berekenen.

Merk op dat het meest linkse deel van al deze uitdrukkingen hetzelfde is. Daardoor kunnen we de afgeleiden efficiënt berekenen vanaf de verliesfunctie en vervolgens "achteruit" door de rekenkundige graaf werken. Daarom heet de trainingsmethode voor een meerlagige perceptron **backpropagation**, of 'backprop'.



> TODO: bronvermelding van afbeelding

> ✅ We behandelen backprop uitgebreider in het voorbeeld in ons notebook.  

## Conclusie

In deze les hebben we onze eigen bibliotheek voor neurale netwerken gebouwd en die gebruikt voor een eenvoudige classificatietaak in twee dimensies.

## 🚀 Uitdaging

In het bijbehorende notebook implementeer je je eigen raamwerk voor het bouwen en trainen van meerlagige perceptrons. Je krijgt zo in detail te zien hoe moderne neurale netwerken werken.

Ga naar het notebook OwnFramework en werk het door.



## Herhaling en zelfstudie

Backpropagation is een veelgebruikt algoritme in AI en ML en is de moeite waard om uitgebreider te bestuderen

## Opdracht

In deze practicumopdracht gebruik je het raamwerk dat je in deze les hebt gebouwd om handgeschreven cijfers uit MNIST te classificeren.

* Instructies
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->