# Introducere în rețelele neuronale: perceptronul

Una dintre primele încercări de a implementa ceva asemănător unei rețele neuronale moderne a fost realizată de Frank Rosenblatt de la Cornell Aeronautical Laboratory, în 1957. A fost o implementare hardware numită „Mark-1”, concepută să recunoască forme geometrice simple, precum triunghiuri, pătrate și cercuri.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/ro/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/ro/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Imagini de pe Wikipedia

O imagine de intrare era reprezentată de o matrice de fotocelule de 20×20, astfel că rețeaua neuronală avea 400 de intrări și o ieșire binară. O rețea simplă conținea un neuron, numit și o **unitate logică cu prag**. Ponderile rețelei neuronale funcționau precum potențiometrele, care necesitau ajustare manuală în timpul etapei de antrenare.

> ✅ Un potențiometru este un dispozitiv care permite utilizatorului să ajusteze rezistența unui circuit.

> The New York Times scria atunci despre perceptron: *embrionul unui computer electronic despre care [the Navy] se așteaptă că va putea să meargă, să vorbească, să vadă, să scrie, să se reproducă și să fie conștient de propria existență.*

## Modelul perceptronului

Să presupunem că avem N caracteristici în modelul nostru; în acest caz, vectorul de intrare ar fi un vector de dimensiune N. Un perceptron este un model de **clasificare binară** adică poate distinge între două clase de date de intrare. Vom presupune că, pentru fiecare vector de intrare x, ieșirea perceptronului nostru va fi fie +1, fie -1, în funcție de clasă. Ieșirea se va calcula folosind formula:

y(x) = f(w<sup>T</sup>x)

unde f este o funcție de activare de tip treaptă

## Antrenarea perceptronului

Pentru a antrena un perceptron, trebuie să găsim un vector al ponderilor w care clasifică corect cât mai multe valori, adică produce cea mai mică **eroare**. Această eroare este definită de **criteriul perceptronului** în felul următor:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

unde:

* suma se calculează pentru acele puncte de date de antrenare i care duc la o clasificare incorectă
* x<sub>i</sub> reprezintă datele de intrare, iar t<sub>i</sub> este fie -1, fie +1 pentru exemplele negative și, respectiv, pozitive.

Acest criteriu este considerat o funcție a ponderilor w și trebuie să-l minimizăm. Deseori se folosește o metodă numită **coborâre de gradient** în care pornim de la niște ponderi inițiale w<sup>(0)</sup>și apoi, la fiecare pas, actualizăm ponderile conform formulei:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Aici &eta; este așa-numita **rată de învățare**, iar &nabla;E(w) reprezintă **gradientul** lui E. După ce calculăm gradientul, obținem

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmul în Python arată astfel:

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

## Concluzie

În această lecție, ai învățat despre perceptron, un model de clasificare binară, și despre cum îl poți antrena folosind un vector al ponderilor.

## 🚀 Provocare

Dacă vrei să încerci să-ți construiești propriul perceptron, încearcă acest laborator de pe Microsoft Learn, care folosește Azure ML designer


## Recapitulare și studiu individual

Pentru a vedea cum putem folosi perceptronul pentru a rezolva atât o problemă simplă, cât și probleme din viața reală, și pentru a continua să înveți, accesează notebookul Perceptron.

Iată și un articol interesant despre perceptroni.

## Temă

În această lecție, am implementat un perceptron pentru o sarcină de clasificare binară și l-am folosit pentru a clasifica două cifre scrise de mână. În acest laborator, ți se cere să rezolvi complet problema clasificării cifrelor, adică să determini care cifră este cel mai probabil să corespundă unei imagini date.

* Instrucțiuni
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->