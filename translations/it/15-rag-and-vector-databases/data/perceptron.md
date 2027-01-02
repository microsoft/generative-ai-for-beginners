# Introduzione alle reti neurali: percettrone

Uno dei primi tentativi di implementare qualcosa di simile a una moderna rete neurale fu realizzato da Frank Rosenblatt del Cornell Aeronautical Laboratory nel 1957. Si trattava di un'implementazione hardware chiamata «Mark-1», progettata per riconoscere figure geometriche primitive, come triangoli, quadrati e cerchi.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/it/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/it/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Immagini da Wikipedia

Un'immagine di input era rappresentata da una matrice di 20x20 fotocellule, quindi la rete neurale aveva 400 input e un output binario. Una rete semplice conteneva un neurone, chiamato anche **unità logica a soglia**. I pesi della rete neurale funzionavano come potenziometri che richiedevano una regolazione manuale durante la fase di addestramento.

> ✅ Un potenziometro è un dispositivo che consente all'utente di regolare la resistenza di un circuito.

> Il New York Times scrisse allora del percettrone: *l'embrione di un computer elettronico che [the Navy] la Marina si aspetta sarà in grado di camminare, parlare, vedere, scrivere, riprodursi ed essere consapevole della propria esistenza.*

## Modello del percettrone

Supponiamo di avere N caratteristiche nel nostro modello; in tal caso, il vettore di input sarebbe un vettore di dimensione N. Un percettrone è un **modello di classificazione binaria** , cioè può distinguere tra due classi di dati di input. Supporremo che, per ogni vettore di input x, l'output del nostro percettrone sia +1 oppure -1, a seconda della classe. L'output verrà calcolato usando la formula:

y(x) = f(w<sup>T</sup>x)

dove f è una funzione di attivazione a gradino

## Addestramento del percettrone

Per addestrare un percettrone dobbiamo trovare un vettore dei pesi w che classifichi correttamente la maggior parte dei valori, cioè che produca il valore più basso possibile di **errore**. Questo errore è definito dal **criterio del percettrone** nel modo seguente:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

dove:

* la somma viene calcolata sui punti dati di addestramento i classificati in modo errato
* x<sub>i</sub> è il dato di input, e t<sub>i</sub> è -1 o +1 rispettivamente per gli esempi negativi e positivi.

Questo criterio è considerato una funzione dei pesi w e dobbiamo minimizzarlo. Spesso si usa un metodo chiamato **discesa del gradiente** , in cui si parte da alcuni pesi iniziali w<sup>(0)</sup>, per poi aggiornare i pesi a ogni passaggio secondo la formula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Qui &eta; è il cosiddetto **tasso di apprendimento**, e &nabla;E(w) indica il **gradiente** di E. Dopo aver calcolato il gradiente, otteniamo

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

L'algoritmo in Python è simile a questo:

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

## Conclusione

In questa lezione hai imparato cos'è un percettrone, un modello di classificazione binaria, e come addestrarlo usando un vettore dei pesi.

## 🚀 Sfida

Se vuoi provare a costruire il tuo percettrone, prova questo laboratorio su Microsoft Learn, che utilizza Azure ML designer


## Ripasso e studio autonomo

Per vedere come usare il percettrone per risolvere un problema semplice e problemi reali, e per continuare a imparare, vai al notebook sul percettrone.

Ecco anche un articolo interessante sui percettroni.

## Esercizio

In questa lezione abbiamo implementato un percettrone per un'attività di classificazione binaria e lo abbiamo usato per classificare due cifre scritte a mano. In questo laboratorio ti viene chiesto di risolvere completamente il problema della classificazione delle cifre, cioè di determinare quale cifra ha maggiori probabilità di corrispondere a una determinata immagine.

* Istruzioni
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->