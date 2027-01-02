# Introduktion til neurale netværk: Perceptron

Et af de første forsøg på at implementere noget, der minder om et moderne neuralt netværk, blev gjort af Frank Rosenblatt fra Cornell Aeronautical Laboratory i 1957. Det var en hardwareimplementering kaldet "Mark-1", der var designet til at genkende primitive geometriske figurer såsom trekanter, firkanter og cirkler.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/da/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/da/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Billeder fra Wikipedia

Et inputbillede blev repræsenteret af et 20x20-fotocellearray, så det neurale netværk havde 400 input og ét binært output. Et simpelt netværk indeholdt én neuron, også kaldet en **tærskellogikenhed**. Vægtene i det neurale netværk fungerede som potentiometre, der krævede manuel justering under træningsfasen.

> ✅ Et potentiometer er en enhed, der gør det muligt for brugeren at justere modstanden i et kredsløb.

> The New York Times skrev dengang om perceptronen: *det spirende elektroniske computerapparat, som [the Navy] man forventer vil kunne gå, tale, se, skrive, reproducere sig selv og være bevidst om sin egen eksistens.*

## Perceptronmodel

Antag, at vi har N egenskaber i vores model. I så fald vil inputvektoren være en vektor af størrelse N. En perceptron er en **binær klassifikations** model, dvs. den kan skelne mellem to klasser af inputdata. Vi antager, at outputtet fra vores perceptron for hver inputvektor x enten er +1 eller -1, afhængigt af klassen. Outputtet beregnes ved hjælp af formlen:

y(x) = f(w<sup>T</sup>x)

hvor f er en trinaktiveringsfunktion

## Træning af perceptronen

For at træne en perceptron skal vi finde en vægtvektor w, der klassificerer flest mulige værdier korrekt, dvs. giver den mindste **fejl**. Denne fejl defineres ved hjælp af **perceptronkriteriet** på følgende måde:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

hvor:

* summen beregnes over de træningsdatapunkter i, der klassificeres forkert
* x<sub>i</sub> er inputdataene, og t<sub>i</sub> er enten -1 eller +1 for henholdsvis negative og positive eksempler.

Dette kriterium betragtes som en funktion af vægtene w, og vi skal minimere det. Ofte bruges en metode kaldet **gradientnedstigning** hvor vi starter med nogle begyndelsesvægte w<sup>(0)</sup>, og derefter opdaterer vægtene ved hvert trin i henhold til formlen:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Her &eta; er den såkaldte **indlæringsrate**, og &nabla;E(w) betegner **gradienten** af E. Når vi har beregnet gradienten, får vi

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmen i Python ser sådan ud:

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

## Konklusion

I denne lektion har du lært om en perceptron, som er en binær klassifikationsmodel, og hvordan du træner den ved hjælp af en vægtvektor.

## 🚀 Udfordring

Hvis du vil prøve at bygge din egen perceptron, kan du prøve denne øvelse på Microsoft Learn, hvor Azure ML designer bruges


## Gennemgang og selvstudium

Hvis du vil se, hvordan vi kan bruge perceptronen til at løse et lille problem såvel som virkelige problemer, og fortsætte med at lære, skal du gå til Perceptron notebook.

Her er også en interessant artikel om perceptroner.

## Opgave

I denne lektion har vi implementeret en perceptron til en binær klassifikationsopgave, og vi har brugt den til at klassificere håndskrevne cifre i to kategorier. I denne øvelse skal du løse hele problemet med talklassifikation, dvs. afgøre, hvilket ciffer der mest sandsynligt svarer til et givet billede.

* Instruktioner
* Notesbog

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->