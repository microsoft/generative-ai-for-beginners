# Introduzione alle reti neurali. Percettrone multistrato

Nella sezione precedente hai imparato a conoscere il modello di rete neurale più semplice: il percettrone a singolo strato, un modello lineare di classificazione binaria.

In questa sezione estenderemo questo modello trasformandolo in un framework più flessibile, che ci permetterà di:

* effettuare **la classificazione multiclasse** oltre alla classificazione binaria
* risolvere **problemi di regressione** oltre ai problemi di classificazione
* separare classi che non sono separabili linearmente

Svilupperemo anche un nostro framework modulare in Python che ci permetterà di costruire diverse architetture di reti neurali.

## Formalizzazione del machine learning

Iniziamo formalizzando il problema del machine learning. Supponiamo di avere un insieme di dati di addestramento **X** con etichette **Y**, e di dover costruire un modello *f* che effettui le previsioni più accurate possibile. La qualità delle previsioni si misura tramite una **funzione di perdita** &lagran;. Si usano spesso le seguenti funzioni di perdita:

* Per un problema di regressione, quando dobbiamo prevedere un numero, possiamo usare l' **errore assoluto** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|oppure l' **errore quadratico** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Per la classificazione usiamo la **perdita 0-1** (che è essenzialmente la stessa cosa dell' **accuratezza** del modello)oppure la **perdita logistica**.

Per il percettrone a singolo strato, la funzione *f* era definita come una funzione lineare *f(x)=wx+b* (dove *w* è la matrice dei pesi, *x* è il vettore delle caratteristiche in ingresso e *b* è il vettore dei bias). Per diverse architetture di reti neurali, questa funzione può assumere una forma più complessa.

> Nel caso della classificazione, spesso è desiderabile ottenere come output della rete le probabilità delle classi corrispondenti. Per convertire numeri arbitrari in probabilità (ad esempio, per normalizzare l'output)si usa spesso la funzione **softmax** e la funzione &sigma;, mentre la funzione *f* diventa *f(x)=&sigma;(wx+b)*

Nella definizione di *f* qui sopra, *w* e *b* sono chiamati **parametri** &theta;=⟨*w,b*⟩. Dato l'insieme di dati ⟨**X**,**Y**⟩, possiamo calcolare l'errore complessivo sull'intero insieme di dati in funzione dei parametri &theta;.

> ✅ **L'obiettivo dell'addestramento di una rete neurale è minimizzare l'errore variando i parametri &theta;**

## Ottimizzazione con discesa del gradiente

Esiste un metodo noto per l'ottimizzazione di funzioni chiamato **discesa del gradiente**. L'idea è che possiamo calcolare una derivata (che nel caso multidimensionale si chiama **gradiente**) della funzione di perdita rispetto ai parametri, e variare i parametri in modo che l'errore diminuisca. Questo può essere formalizzato come segue:

* Inizializzare i parametri con valori casuali w<sup>(0)</sup>, b<sup>(0)</sup>
* Ripetere molte volte il passaggio seguente:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Durante l'addestramento, i passaggi di ottimizzazione dovrebbero essere calcolati considerando l'intero insieme di dati ((ricorda che la perdita si calcola come somma su tutti i campioni di addestramento)). Tuttavia, nella pratica usiamo piccole porzioni dell'insieme di dati chiamate **mini-batch**, e calcoliamo i gradienti in base a un sottoinsieme dei dati. Poiché ogni volta il sottoinsieme viene selezionato casualmente, questo metodo si chiama **discesa stocastica del gradiente** (SGD).

## Percettroni multistrato e retropropagazione

Come abbiamo visto sopra, una rete a singolo strato è in grado di classificare classi separabili linearmente. Per costruire un modello più articolato, possiamo combinare diversi strati della rete. Dal punto di vista matematico, ciò significa che la funzione *f* assumerebbe una forma più complessa e verrebbe calcolata in più passaggi:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Qui, &alpha; è una **funzione di attivazione non lineare**, &sigma; è una funzione softmax e i parametri &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

L'algoritmo della discesa del gradiente rimane lo stesso, ma il calcolo dei gradienti diventa più difficile. Applicando la regola della derivazione delle funzioni composte, possiamo calcolare le derivate come segue:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ La regola della derivazione delle funzioni composte viene usata per calcolare le derivate della funzione di perdita rispetto ai parametri.

Si noti che la parte più a sinistra di tutte queste espressioni è la stessa; possiamo quindi calcolare in modo efficiente le derivate partendo dalla funzione di perdita e procedendo «all'indietro» nel grafo computazionale. Per questo, il metodo di addestramento di un percettrone multistrato si chiama **retropropagazione**, o «backprop».



> TODO: citazione dell'immagine

> ✅ Approfondiremo la retropropagazione nel nostro esempio di notebook.  

## Conclusione

In questa lezione abbiamo creato la nostra libreria per reti neurali e l'abbiamo usata per un semplice compito di classificazione bidimensionale.

## 🚀 Sfida

Nel notebook allegato implementerai un tuo framework per costruire e addestrare percettroni multistrato. Potrai vedere nel dettaglio come funzionano le reti neurali moderne.

Passa al notebook OwnFramework e svolgi gli esercizi.



## Ripasso e studio autonomo

La retropropagazione è un algoritmo comunemente usato nell'IA e nel machine learning, che vale la pena approfondire

## Compito

In questo laboratorio dovrai usare il framework che hai costruito in questa lezione per risolvere il problema della classificazione delle cifre manoscritte MNIST.

* Istruzioni
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->