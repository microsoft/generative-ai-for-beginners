# Introduktion till neurala nätverk: perceptron

Ett av de första försöken att implementera något som liknar ett modernt neuralt nätverk gjordes av Frank Rosenblatt vid Cornell Aeronautical Laboratory år 1957. Det var en hårdvaruimplementering som kallades ”Mark-1” och var utformad för att känna igen enkla geometriska figurer, till exempel trianglar, kvadrater och cirklar.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/sv/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/sv/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Bilder från Wikipedia

En inmatad bild representerades av en fotocelluppsättning på 20 × 20, så det neurala nätverket hade 400 indata och en binär utdata. Ett enkelt nätverk innehöll en neuron, som också kallas en **tröskellogikenhet**. Det neurala nätverkets vikter fungerade som potentiometrar som krävde manuell justering under träningsfasen.

> ✅ En potentiometer är en enhet som gör det möjligt för användaren att justera motståndet i en krets.

> The New York Times skrev om perceptronen vid den tiden: *embryot till en elektronisk dator som [the Navy] förväntas kunna gå, tala, se, skriva, reproducera sig själv och vara medveten om sin existens.*

## Perceptronmodellen

Anta att vi har N egenskaper i vår modell. Då är indatavektorn en vektor av storlek N. En perceptron är en **binärklassificerings** modell, det vill säga en modell som kan skilja mellan två klasser av indata. Vi antar att utdata för varje indatavektor x är antingen +1 eller -1, beroende på klassen. Utdata beräknas med formeln:

y(x) = f(w<sup>T</sup>x)

där f är en stegaktiveringsfunktion

## Träning av perceptronen

För att träna en perceptron behöver vi hitta en viktvektor w som klassificerar så många värden som möjligt korrekt, det vill säga ger det minsta **felet**. Detta fel definieras av **perceptronkriteriet** på följande sätt:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

där:

* summan tas över de träningsdatapunkter i som leder till felklassificering
* x<sub>i</sub> är indata, och t<sub>i</sub> är antingen -1 eller +1 för negativa respektive positiva exempel.

Detta kriterium betraktas som en funktion av vikterna w, och vi behöver minimera det. Ofta används en metod som kallas **gradientnedstigning** där vi börjar med några initiala vikter w<sup>(0)</sup>, och sedan uppdaterar vikterna vid varje steg enligt formeln:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Här &eta; är den så kallade **inlärningshastigheten**, och &nabla;E(w) betecknar **gradienten** för E. När vi har beräknat gradienten får vi

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmen i Python ser ut så här:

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

## Slutsats

I den här lektionen har du lärt dig om en perceptron, som är en modell för binär klassificering, och hur man tränar den med hjälp av en viktvektor.

## 🚀 Utmaning

Om du vill prova att bygga en egen perceptron kan du testa den här labben på Microsoft Learn, där Azure ML-designern används


## Repetition och självstudier

Gå till Perceptron-anteckningsboken om du vill se hur vi kan använda en perceptron för att lösa både ett enkelt leksaksproblem och verkliga problem, och fortsätta lära dig.

Här finns också en intressant artikel om perceptroner.

## Uppgift

I den här lektionen har vi implementerat en perceptron för en binär klassificeringsuppgift och använt den för att klassificera två handskrivna siffror. I den här labben ska du lösa hela problemet med sifferklassificering, det vill säga avgöra vilken siffra som mest sannolikt motsvarar en given bild.

* Instruktioner
* Anteckningsbok

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->