# Uvod u neuronske mreže: perceptron

Jedan od prvih pokušaja izrade nečega nalik modernoj neuronskoj mreži izveo je Frank Rosenblatt iz Cornellova aeronautičkog laboratorija 1957. godine. Riječ je o hardverskoj izvedbi nazvanoj „Mark-1”, osmišljenoj za prepoznavanje jednostavnih geometrijskih likova, poput trokuta, kvadrata i krugova.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/hr/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/hr/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Slike s Wikipedije

Ulazna slika predstavljena je nizom od 20 × 20 fotoćelija, pa je neuronska mreža imala 400 ulaza i jedan binarni izlaz. Jednostavna mreža sadržavala je jedan neuron, koji se naziva i **pragovnom logičkom jedinicom**. Težine neuronske mreže funkcionirale su poput potenciometara koje je tijekom faze treniranja trebalo ručno namještati.

> ✅ Potenciometar je uređaj koji korisniku omogućuje podešavanje otpora u strujnom krugu.

> The New York Times tada je pisao o perceptronu: *zametak elektroničkog računala za koje [the Navy] očekuje da će moći hodati, govoriti, vidjeti, pisati, razmnožavati se i biti svjesno vlastitog postojanja.*

## Model perceptrona

Pretpostavimo da naš model ima N značajki; u tom bi slučaju ulazni vektor bio vektor veličine N. Perceptron je **binarni klasifikacijski** model, tj. može razlikovati dvije klase ulaznih podataka. Pretpostavit ćemo da će za svaki ulazni vektor x izlaz našeg perceptrona biti ili +1 ili -1, ovisno o klasi. Izlaz će se izračunati prema formuli:

y(x) = f(w<sup>T</sup>x)

gdje je f stepenasta aktivacijska funkcija

## Treniranje perceptrona

Da bismo istrenirali perceptron, trebamo pronaći vektor težina w koji ispravno klasificira većinu vrijednosti, odnosno daje najmanju **pogrešku**. Ta je pogreška definirana **kriterijem perceptrona** na sljedeći način:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

gdje:

* zbroj se računa za one podatkovne točke i iz skupa za treniranje koje su pogrešno klasificirane
* x<sub>i</sub> je ulazni podatak, a t<sub>i</sub> za negativne i pozitivne primjere iznosi -1, odnosno +1.

Ovaj se kriterij smatra funkcijom težina w i trebamo ga minimizirati. Često se primjenjuje metoda koja se naziva **gradijentni spust** pri čemu počinjemo s početnim težinama w<sup>(0)</sup>, a zatim u svakom koraku ažuriramo težine prema formuli:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Ovdje &eta; je takozvana **stopa učenja**, a &nabla;E(w) označava **gradijent** od E. Nakon što izračunamo gradijent, dobivamo

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritam u Pythonu izgleda ovako:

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

## Zaključak

U ovoj ste lekciji naučili što je perceptron, model binarne klasifikacije, i kako ga trenirati pomoću vektora težina.

## 🚀 Izazov

Ako želite pokušati izraditi vlastiti perceptron, isprobajte ovaj praktikum na Microsoft Learnu, koji upotrebljava Azure ML designer


## Ponavljanje i samostalno učenje

Da biste vidjeli kako perceptronom možemo riješiti jednostavan, ali i stvarni problem te nastavili učiti, otvorite bilježnicu Perceptron.

Ovdje je i zanimljiv članak o perceptronima.

## Zadatak

U ovoj smo lekciji implementirali perceptron za zadatak binarne klasifikacije i upotrijebili ga za razlikovanje dviju rukom napisanih znamenki. U ovoj vježbi trebate u potpunosti riješiti problem klasifikacije znamenki, tj. odrediti koja znamenka najvjerojatnije odgovara zadanoj slici.

* Upute
* Bilježnica

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->