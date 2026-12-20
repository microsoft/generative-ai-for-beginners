# Framework per reti neurali

Come abbiamo già imparato, per poter addestrare in modo efficiente le reti neurali dobbiamo fare due cose:

* Operare sui tensori, ad esempio moltiplicarli, sommarli e calcolare alcune funzioni come sigmoid o softmax
* Calcolare i gradienti di tutte le espressioni, per eseguire l'ottimizzazione della discesa del gradiente



Sebbene la `numpy` libreria possa occuparsi della prima parte, abbiamo bisogno di un meccanismo per calcolare i gradienti. Nel framework che abbiamo sviluppato nella sezione precedente, abbiamo dovuto programmare manualmente tutte le funzioni derivate all'interno del `backward` metodo, che esegue la retropropagazione. Idealmente, un framework dovrebbe darci la possibilità di calcolare i gradienti di *qualsiasi espressione* che possiamo definire.

Un altro aspetto importante è poter eseguire calcoli su GPU o su altre unità di calcolo specializzate, come TPU. L'addestramento di reti neurali profonde richiede *molti* calcoli ed è molto importante poterli parallelizzare sulle GPU.

> ✅ Il termine «parallelizzare» significa distribuire i calcoli su più dispositivi.

Attualmente, i due framework per reti neurali più diffusi sono TensorFlow e PyTorch. Entrambi forniscono un'API di basso livello per operare con i tensori sia su CPU sia su GPU. Oltre all'API di basso livello, è disponibile anche un'API di livello superiore, chiamata rispettivamente Keras e PyTorch Lightning.

API di basso livello | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API di alto livello| Keras| PyTorch

**Le API di basso livello** di entrambi i framework consentono di creare i cosiddetti **grafi di calcolo**. Questo grafo definisce come calcolare l'output (di solito la funzione di perdita) a partire dai parametri di input e, se disponibile, può essere eseguito su GPU. Esistono funzioni per derivare questo grafo di calcolo e calcolare i gradienti, che possono poi essere usati per ottimizzare i parametri del modello.

**Le API di alto livello** considerano le reti neurali più o meno come una **sequenza di livelli**, e rendono molto più semplice costruire la maggior parte delle reti neurali. Per addestrare il modello, di solito occorre preparare i dati e poi chiamare una `fit` funzione che esegua il lavoro.

L'API di alto livello consente di costruire molto rapidamente reti neurali tipiche senza preoccuparsi di numerosi dettagli. Allo stesso tempo, l'API di basso livello offre molto più controllo sul processo di addestramento e per questo viene usata spesso nella ricerca, quando si lavora con nuove architetture di reti neurali.

È importante anche capire che è possibile usare entrambe le API insieme: ad esempio, si può sviluppare l'architettura di un proprio livello di rete usando l'API di basso livello e poi impiegarla all'interno di una rete più ampia, costruita e addestrata con l'API di alto livello. Oppure si può definire una rete usando l'API di alto livello come sequenza di livelli e poi usare un ciclo di addestramento personalizzato di basso livello per eseguire l'ottimizzazione. Entrambe le API si basano sugli stessi concetti fondamentali e sono progettate per funzionare bene insieme.

## Apprendimento

In questo corso, la maggior parte dei contenuti è disponibile sia per PyTorch sia per TensorFlow. Puoi scegliere il framework che preferisci e consultare solo i notebook corrispondenti. Se non sai quale framework scegliere, leggi alcune discussioni online su **PyTorch e TensorFlow a confronto**. Puoi anche provare entrambi i framework per comprenderli meglio.

Quando possibile, useremo le API di alto livello per semplicità. Tuttavia, riteniamo importante capire come funzionano le reti neurali dalle basi; perciò, all'inizio lavoreremo con l'API di basso livello e con i tensori. Se invece vuoi iniziare subito e non vuoi dedicare molto tempo all'apprendimento di questi dettagli, puoi saltare queste parti e passare direttamente ai notebook sulle API di alto livello.

## ✍️ Esercizi: framework

Prosegui il tuo apprendimento con i seguenti notebook:

API di basso livello | Notebook TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API di alto livello| Keras | *PyTorch Lightning*

Dopo aver acquisito familiarità con i framework, ripassiamo il concetto di overfitting.

# Overfitting

L'overfitting è un concetto estremamente importante nell'apprendimento automatico, ed è molto importante comprenderlo correttamente!

Consideriamo il seguente problema di approssimazione di 5 punti (rappresentati da `x` nei grafici qui sotto):

!lineare | sovradattato
-------------------------|--------------------------
**Modello lineare, 2 parametri** | **Modello non lineare, 7 parametri**
Errore di addestramento = 5.3 | Errore di addestramento = 0
Errore di convalida = 5.1 | Errore di convalida = 20

* A sinistra vediamo una buona approssimazione con una retta. Poiché il numero di parametri è adeguato, il modello coglie correttamente la distribuzione dei punti.
* A destra, il modello è troppo potente. Poiché abbiamo solo 5 punti e il modello ha 7 parametri, può adattarsi in modo da passare per tutti i punti, portando l'errore di addestramento a 0. Tuttavia, questo impedisce al modello di cogliere il giusto schema nei dati, perciò l'errore di convalida è molto alto.

È molto importante trovare un equilibrio adeguato tra la complessità del modello (il numero di parametri) e il numero di esempi di addestramento.

## Perché si verifica l'overfitting

  * Dati di addestramento insufficienti
  * Modello troppo potente
  * Troppo rumore nei dati di input

## Come rilevare l'overfitting

Come si può vedere dal grafico qui sopra, l'overfitting si riconosce da un errore di addestramento molto basso e da un errore di convalida elevato. Normalmente, durante l'addestramento vedremo diminuire sia l'errore di addestramento sia quello di convalida; a un certo punto, però, l'errore di convalida potrebbe smettere di diminuire e iniziare ad aumentare. Questo sarà un segnale di overfitting e un'indicazione che probabilmente dovremmo interrompere l'addestramento in quel momento (o almeno salvare un'istantanea del modello).

overfitting

## Come prevenire l'overfitting

Se noti che si verifica overfitting, puoi fare una delle seguenti cose:

 * Aumentare la quantità di dati di addestramento
 * Ridurre la complessità del modello
 * Usare una tecnica di regolarizzazione, come Dropout, che esamineremo più avanti.

## Overfitting e compromesso bias-varianza

L'overfitting è in realtà un caso di un problema statistico più generale chiamato compromesso bias-varianza. Se consideriamo le possibili fonti di errore nel nostro modello, possiamo distinguere due tipi di errore:

* **Gli errori di bias** sono causati dall'incapacità del nostro algoritmo di cogliere correttamente la relazione tra i dati di addestramento. Possono dipendere dal fatto che il nostro modello non è abbastanza potente (**underfitting**).
* **Gli errori di varianza**, sono causati dal modello che approssima il rumore nei dati di input invece di una relazione significativa (**overfitting**).

Durante l'addestramento, l'errore di bias diminuisce (man mano che il nostro modello impara ad approssimare i dati), mentre l'errore di varianza aumenta. È importante interrompere l'addestramento, manualmente (quando rileviamo l'overfitting) oppure automaticamente (introducendo la regolarizzazione) per prevenire l'overfitting.

## Conclusione

In questa lezione hai imparato le differenze tra le diverse API dei due framework di IA più diffusi, TensorFlow e PyTorch. Inoltre, hai approfondito un tema molto importante: l'overfitting.

## 🚀 Sfida

Nei notebook allegati troverai delle «attività» in fondo: svolgi i notebook e completa le attività.

## Ripasso e studio autonomo

Fai qualche ricerca sui seguenti argomenti:

- TensorFlow
- PyTorch
- Overfitting

Poniti le seguenti domande:

- Qual è la differenza tra TensorFlow e PyTorch?
- Qual è la differenza tra overfitting e underfitting?

## Compito

In questo laboratorio, ti viene chiesto di risolvere due problemi di classificazione usando reti completamente connesse a uno o più livelli con PyTorch o TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->