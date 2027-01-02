# Introduksjon til nevrale nettverk: perseptron

Et av de første forsøkene på å implementere noe som lignet et moderne nevralt nettverk, ble gjort av Frank Rosenblatt ved Cornell Aeronautical Laboratory i 1957. Det var en maskinvareimplementasjon kalt «Mark-1», utviklet for å gjenkjenne enkle geometriske figurer, som trekanter, kvadrater og sirkler.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/no/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/no/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Bilder fra Wikipedia

Et inndatabilde ble representert av et fotocellearray på 20 x 20, slik at det nevrale nettverket hadde 400 innganger og én binær utgang. Et enkelt nettverk inneholdt ett nevron, også kalt en **terskellogikkenhet**. Vektene i det nevrale nettverket fungerte som potensiometre som måtte justeres manuelt i treningsfasen.

> ✅ Et potensiometer er en enhet som lar brukeren justere motstanden i en krets.

> The New York Times skrev om perseptronen på den tiden: *fosteret til en elektronisk datamaskin som [the Navy] man forventer vil kunne gå, snakke, se, skrive, reprodusere seg selv og være bevisst på sin egen eksistens.*

## Perseptronmodellen

Anta at vi har N egenskaper i modellen vår. Da vil inndatavektoren være en vektor med størrelse N. En perseptron er en **binær klassifiseringsmodell** det vil si en modell som kan skille mellom to klasser av inndata. Vi antar at utdataene fra perseptronen for hver inndatavektor x enten er +1 eller -1, avhengig av klassen. Utdataene beregnes ved hjelp av formelen:

y(x) = f(w<sup>T</sup>x)

der f er en trinnvis aktiveringsfunksjon

## Trening av perseptronen

For å trene en perseptron må vi finne en vektvektor w som klassifiserer flest mulig av verdiene riktig, det vil si gir den minste **feilen**. Denne feilen defineres av **perseptronkriteriet** på følgende måte:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

der:

* summen beregnes over treningsdatapunktene i som klassifiseres feil
* x<sub>i</sub> er inndataene, og t<sub>i</sub> er enten -1 eller +1 for henholdsvis negative og positive eksempler.

Dette kriteriet betraktes som en funksjon av vektene w, og vi må minimere det. Ofte brukes en metode kalt **gradientnedstigning** der vi starter med noen innledende vekter w<sup>(0)</sup>, og deretter oppdaterer vektene ved hvert trinn i henhold til formelen:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Her &eta; er den såkalte **læringsraten**, og &nabla;E(w) betegner **gradienten** til E. Når vi har beregnet gradienten, får vi

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmen i Python ser slik ut:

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

## Konklusjon

I denne leksjonen lærte du om en perseptron, som er en binær klassifiseringsmodell, og hvordan du kan trene den ved hjelp av en vektvektor.

## 🚀 Utfordring

Hvis du vil prøve å bygge din egen perseptron, kan du prøve denne øvingen på Microsoft Learn, som bruker Azure ML designer


## Repetisjon og selvstudium

Hvis du vil se hvordan vi kan bruke en perseptron til å løse både et enkelt eksempelproblem og problemer fra virkeligheten, og fortsette å lære, kan du gå til perseptron-notatboken.

Her er også en interessant artikkel om perseptroner.

## Oppgave

I denne leksjonen implementerte vi en perseptron for en binær klassifiseringsoppgave, og brukte den til å skille mellom to håndskrevne sifre. I denne øvingen skal du løse hele problemet med sifferklassifisering, det vil si avgjøre hvilket siffer som mest sannsynlig tilsvarer et gitt bilde.

* Instruksjoner
* Notatbok

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->