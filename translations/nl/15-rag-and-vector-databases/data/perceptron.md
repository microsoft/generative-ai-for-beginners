# Inleiding tot neurale netwerken: perceptron

Een van de eerste pogingen om iets te implementeren dat leek op een modern neuraal netwerk, werd in 1957 gedaan door Frank Rosenblatt van het Cornell Aeronautical Laboratory. Het was een hardwarematige implementatie, genaamd "Mark-1", ontworpen om primitieve geometrische figuren zoals driehoeken, vierkanten en cirkels te herkennen.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/nl/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/nl/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Afbeeldingen afkomstig van Wikipedia

Een invoerafbeelding werd weergegeven door een fotocelarray van 20x20, zodat het neurale netwerk 400 invoeren en één binaire uitvoer had. Een eenvoudig netwerk bevatte één neuron, ook wel een **drempellogica-eenheid**. De gewichten van het neurale netwerk werkten als potentiometers die tijdens de trainingsfase handmatig moesten worden afgesteld.

> ✅ Een potentiometer is een apparaat waarmee de gebruiker de weerstand van een circuit kan aanpassen.

> The New York Times schreef destijds over de perceptron: *het embryo van een elektronische computer die [the Navy] naar verwachting zal kunnen lopen, praten, zien, schrijven, zichzelf voortplanten en zich bewust zal zijn van zijn bestaan.*

## Perceptronmodel

Stel dat we N kenmerken in ons model hebben; in dat geval zou de invoervector een vector met grootte N zijn. Een perceptron is een **binaire classificatie-** model, d.w.z. het kan onderscheid maken tussen twee klassen invoergegevens. We gaan ervan uit dat de uitvoer van onze perceptron voor elke invoervector x +1 of -1 is, afhankelijk van de klasse. De uitvoer wordt berekend met de formule:

y(x) = f(w<sup>T</sup>x)

waarbij f een stapactiveringsfunctie is

## De perceptron trainen

Om een perceptron te trainen, moeten we een gewichtenvector w vinden die de meeste waarden correct classificeert, d.w.z. resulteert in de kleinst mogelijke **fout**. Deze fout wordt gedefinieerd door het **perceptroncriterium** op de volgende manier:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

waarbij:

* de som wordt genomen over de trainingsdatapunten i die tot een verkeerde classificatie leiden
* x<sub>i</sub> zijn de invoergegevens, en t<sub>i</sub> is -1 of +1 voor respectievelijk negatieve en positieve voorbeelden.

Dit criterium wordt beschouwd als een functie van de gewichten w, en we moeten het minimaliseren. Vaak wordt een methode genaamd **gradiëntafdaling** gebruikt. We beginnen dan met enkele initiële gewichten w<sup>(0)</sup>, en werken de gewichten vervolgens bij elke stap bij volgens de formule:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Hier &eta; is de zogenaamde **leersnelheid**, en &nabla;E(w) geeft de **gradiënt** van E aan. Nadat we de gradiënt hebben berekend, krijgen we

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Het algoritme in Python ziet er als volgt uit:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Conclusie

In deze les heb je kennisgemaakt met een perceptron, een model voor binaire classificatie, en geleerd hoe je dit traint met behulp van een gewichtenvector.

## 🚀 Uitdaging

Als je je eigen perceptron wilt bouwen, probeer dan dit lab op Microsoft Learn, waarin de Azure ML-designer wordt gebruikt


## Herhaling en zelfstudie

Als je wilt zien hoe we de perceptron kunnen gebruiken om zowel een eenvoudig probleem als problemen uit de praktijk op te lossen en verder wilt leren, ga dan naar het Perceptron-notebook.

Hier is ook een interessant artikel over perceptrons.

## Opdracht

In deze les hebben we een perceptron geïmplementeerd voor een binaire classificatietaak en deze gebruikt om onderscheid te maken tussen twee handgeschreven cijfers. In dit lab wordt je gevraagd het probleem van cijferclassificatie volledig op te lossen, d.w.z. te bepalen welk cijfer waarschijnlijk het best overeenkomt met een gegeven afbeelding.

* Instructies
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->