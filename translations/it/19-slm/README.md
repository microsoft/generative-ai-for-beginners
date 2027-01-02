# Introduzione ai piccoli modelli linguistici per l’IA generativa: una guida per principianti
L’IA generativa è un affascinante campo dell’intelligenza artificiale che si concentra sulla creazione di sistemi capaci di generare nuovi contenuti. Questi contenuti possono spaziare da testi e immagini alla musica e persino ad ambienti virtuali completi. Una delle applicazioni più entusiasmanti dell’IA generativa riguarda i modelli linguistici.

## Cosa sono i piccoli modelli linguistici?

Un piccolo modello linguistico (SLM) è una variante ridotta di un grande modello linguistico (LLM), che sfrutta molti dei principi architetturali e delle tecniche degli LLM, pur richiedendo una quantità di risorse computazionali significativamente inferiore. 

Gli SLM sono una categoria di modelli linguistici progettati per generare testi simili a quelli umani. A differenza delle loro controparti più grandi, come GPT-4, gli SLM sono più compatti ed efficienti, il che li rende ideali per le applicazioni in cui le risorse computazionali sono limitate. Nonostante le dimensioni ridotte, possono comunque svolgere una varietà di attività. In genere, gli SLM vengono creati comprimendo o distillando gli LLM, con l’obiettivo di conservare una parte sostanziale delle funzionalità e delle capacità linguistiche del modello originale. Questa riduzione delle dimensioni del modello ne diminuisce la complessità complessiva, rendendo gli SLM più efficienti sia nell’uso della memoria sia nei requisiti computazionali. Nonostante queste ottimizzazioni, gli SLM possono ancora svolgere un’ampia gamma di attività di elaborazione del linguaggio naturale (NLP) come:

- Generazione di testo: creazione di frasi o paragrafi coerenti e pertinenti al contesto.
- Completamento del testo: previsione e completamento di frasi a partire da un prompt fornito.
- Traduzione: conversione di testo da una lingua a un’altra.
- Riepilogo: sintesi di testi lunghi in riepiloghi più brevi e più facili da consultare.

Anche se ciò comporta alcuni compromessi in termini di prestazioni o profondità di comprensione rispetto alle controparti più grandi. 

## Come funzionano i piccoli modelli linguistici?
Gli SLM vengono addestrati su grandi quantità di dati testuali. Durante l’addestramento apprendono gli schemi e le strutture del linguaggio, riuscendo così a generare testi grammaticalmente corretti e adeguati al contesto. Il processo di addestramento prevede:

- Raccolta dei dati: acquisizione di grandi set di dati testuali provenienti da varie fonti.
- Preelaborazione: pulizia e organizzazione dei dati per renderli adatti all’addestramento.
- Addestramento: utilizzo di algoritmi di apprendimento automatico per insegnare al modello a comprendere e generare testi.
- Ottimizzazione: modifica del modello per migliorarne le prestazioni in attività specifiche.

Lo sviluppo degli SLM risponde alla crescente necessità di modelli utilizzabili in ambienti con risorse limitate, come i dispositivi mobili o le piattaforme di edge computing, dove gli LLM su larga scala potrebbero risultare poco pratici a causa delle loro elevate esigenze di risorse. Puntando sull’efficienza, gli SLM bilanciano prestazioni e accessibilità, consentendo una più ampia applicazione in diversi ambiti.

![slm](../../../translated_images/it/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Obiettivi di apprendimento

In questa lezione, ci proponiamo di presentare i concetti relativi agli SLM e di combinarli con Microsoft Phi-3 per esplorare diversi scenari relativi ai contenuti testuali, alla visione e a MoE.

Al termine di questa lezione, dovresti essere in grado di rispondere alle seguenti domande:

- Che cos’è uno SLM?
- Qual è la differenza tra uno SLM e un LLM?
- Che cos’è la famiglia Microsoft Phi-3/3.5?
- Come eseguire inferenze con la famiglia Microsoft Phi-3/3.5?

Pronti? Iniziamo. I confronti di Phi-3/3.5 riportati di seguito restano gli obiettivi di apprendimento della lezione.
Lo strumento [di diagnostica del testo di Foundry Local](#foundry-local-text-diagnostic)
controlla un modello Phi memorizzato nella cache separato; non completa gli esercizi di visione né quelli relativi alla
miscela di esperti.

## Le differenze tra i grandi modelli linguistici (LLM) e i piccoli modelli linguistici (SLM)

Sia gli LLM che gli SLM si basano sui principi fondamentali dell’apprendimento automatico probabilistico e seguono approcci simili nella progettazione architetturale, nelle metodologie di addestramento, nei processi di generazione dei dati e nelle tecniche di valutazione dei modelli. Tuttavia, diversi fattori chiave distinguono queste due tipologie di modelli.

## Applicazioni dei piccoli modelli linguistici

Gli SLM hanno un’ampia gamma di applicazioni, tra cui:

- Chatbot: forniscono assistenza ai clienti e interagiscono con gli utenti in modo conversazionale.
- Creazione di contenuti: aiutano gli autori generando idee o persino redigendo articoli completi.
- Istruzione: aiutano gli studenti con i compiti di scrittura o nell’apprendimento di nuove lingue.
- Accessibilità: creano strumenti per le persone con disabilità, come i sistemi di sintesi vocale.

**Dimensioni**
  
Una differenza fondamentale tra LLM e SLM riguarda le dimensioni dei modelli. Gli LLM, come ChatGPT (GPT-4), possono raggiungere una stima di 1,76 trilioni di parametri, mentre gli SLM open source come Mistral 7B sono progettati con un numero di parametri significativamente inferiore, circa 7 miliardi. Questa disparità è dovuta principalmente alle differenze nell’architettura dei modelli e nei processi di addestramento. Per esempio, ChatGPT utilizza un meccanismo di autoattenzione all’interno di un’architettura encoder-decoder, mentre Mistral 7B usa l’attenzione a finestra scorrevole, che consente un addestramento più efficiente in un modello esclusivamente decoder. Questa differenza architetturale ha profonde implicazioni sulla complessità e sulle prestazioni di questi modelli.

**Comprensione**

Gli SLM sono in genere ottimizzati per offrire prestazioni in ambiti specifici: sono quindi altamente specializzati, ma la loro capacità di fornire una comprensione contestuale ampia in più campi del sapere può essere limitata. Gli LLM, al contrario, mirano a simulare l’intelligenza umana in modo più completo. Addestrati su set di dati vasti e diversificati, sono progettati per ottenere buoni risultati in diversi ambiti, offrendo maggiore versatilità e adattabilità. Di conseguenza, gli LLM sono più adatti a una gamma più ampia di attività a valle, come l’elaborazione del linguaggio naturale e la programmazione.

**Computazione**

L’addestramento e la distribuzione degli LLM richiedono molte risorse e spesso necessitano di infrastrutture computazionali considerevoli, compresi cluster di GPU su larga scala. Per esempio, addestrare da zero un modello come ChatGPT può richiedere migliaia di GPU per periodi prolungati. Al contrario, gli SLM, avendo meno parametri, sono più accessibili in termini di risorse computazionali. Modelli come Mistral 7B possono essere addestrati ed eseguiti su macchine locali dotate di GPU di potenza moderata, anche se l’addestramento richiede comunque diverse ore su più GPU.

**Distorsioni**

Le distorsioni sono un problema noto negli LLM, dovuto principalmente alla natura dei dati di addestramento. Questi modelli spesso si basano su dati grezzi, disponibili pubblicamente su Internet, che possono rappresentare in modo insufficiente o inesatto alcuni gruppi, introdurre etichette errate o riflettere distorsioni linguistiche legate a dialetti, differenze geografiche e regole grammaticali. Inoltre, la complessità delle architetture degli LLM può involontariamente accentuare le distorsioni, che potrebbero passare inosservate senza un’attenta ottimizzazione. Gli SLM, invece, essendo addestrati su set di dati più circoscritti e specifici di un dominio, sono intrinsecamente meno soggetti a tali distorsioni, anche se non ne sono immuni.

**Inferenza**

Le dimensioni ridotte degli SLM offrono un vantaggio significativo in termini di velocità di inferenza, consentendo loro di generare risultati in modo efficiente sull’hardware locale senza richiedere un’elaborazione parallela estesa. Al contrario, a causa delle loro dimensioni e complessità, gli LLM spesso necessitano di notevoli risorse di calcolo parallelo per raggiungere tempi di inferenza accettabili. La presenza di più utenti contemporanei rallenta ulteriormente i tempi di risposta degli LLM, soprattutto quando vengono distribuiti su larga scala.

In sintesi, sebbene LLM e SLM condividano le basi dell’apprendimento automatico, differiscono notevolmente per dimensioni del modello, requisiti di risorse, comprensione contestuale, suscettibilità alle distorsioni e velocità di inferenza. Queste differenze ne determinano l’idoneità a diversi casi d’uso: gli LLM sono più versatili ma richiedono molte risorse, mentre gli SLM offrono efficienza più specifica per dominio con esigenze computazionali ridotte.

***Nota: in questa lezione presenteremo gli SLM usando Microsoft Phi-3 / 3.5 come esempio.***

## Presentazione della famiglia / Phi-3.5

La famiglia Phi-3 / 3.5 è pensata principalmente per scenari applicativi relativi a testo, visione e agenti (MoE) :

### Phi-3 / 3.5 Instruct

Principalmente per la generazione di testo, il completamento di conversazioni e l’estrazione di informazioni dai contenuti.

**Phi-3-mini**

Il modello linguistico da 3,8B era disponibile su Microsoft Foundry e distribuito tramite Hugging Face e Ollama. L’offerta ospitata da Microsoft è stata ritirata; la disponibilità dei pesi scaricabili e dei runtime locali va verificata separatamente. I modelli Phi-3 superano nettamente, nei benchmark principali, modelli linguistici di dimensioni uguali o superiori (vedi i risultati dei benchmark qui sotto; valori più alti sono migliori). Phi-3-mini supera modelli di dimensioni doppie, mentre Phi-3-small e Phi-3-medium superano modelli più grandi, incluso GPT-3.5.

**Phi-3-small e medium**

Con soli 7B parametri, Phi-3-small supera GPT-3.5T in vari benchmark linguistici, di ragionamento, programmazione e matematica.

Phi-3-medium, con 14B parametri, prosegue questa tendenza e supera Gemini 1.0 Pro.

**Phi-3.5-mini**

Possiamo considerarlo un aggiornamento di Phi-3-mini. Il numero di parametri resta invariato, ma migliora la capacità di supportare più lingue (supporta oltre 20 lingue: arabo, cinese, ceco, danese, olandese, inglese, finlandese, francese, tedesco, ebraico, ungherese, italiano, giapponese, coreano, norvegese, polacco, portoghese, russo, spagnolo, svedese, tailandese, turco e ucraino) e aggiunge un supporto più efficace per contesti lunghi.

Phi-3.5-mini, con 3,8B parametri, supera modelli linguistici della stessa dimensione ed è alla pari con modelli di dimensioni doppie.

### Phi-3 / 3.5 Vision

Possiamo considerare il modello Instruct di Phi-3/3.5 come la capacità di Phi di comprendere; Vision è ciò che dà a Phi gli occhi per capire il mondo.


**Phi-3-Vision**

Phi-3-vision, con soli 4,2B parametri, prosegue questa tendenza e supera modelli più grandi come Claude-3 Haiku e Gemini 1.0 Pro V nelle attività generali di ragionamento visivo, OCR e comprensione di tabelle e diagrammi.


**Phi-3.5-Vision**

Anche Phi-3.5-Vision è un aggiornamento di Phi-3-Vision e aggiunge il supporto per più immagini. Si può considerare un miglioramento delle capacità visive: non solo consente di vedere immagini, ma anche video.

Phi-3.5-vision supera modelli più grandi come Claude-3.5 Sonnet e Gemini 1.5 Flash nelle attività di OCR e comprensione di tabelle e grafici, ed è alla pari con loro nelle attività generali di ragionamento basato sulla conoscenza visiva. Supporta l’input multi-frame, ovvero il ragionamento su più immagini in ingresso


### Phi-3.5-MoE

***Miscela di esperti(MoE)*** consente di preaddestrare modelli con una quantità di calcolo molto inferiore; ciò significa che, a parità di budget computazionale rispetto a un modello denso, è possibile aumentare notevolmente le dimensioni del modello o del set di dati. In particolare, durante il preaddestramento un modello MoE dovrebbe raggiungere la stessa qualità della controparte densa molto più rapidamente.

Phi-3.5-MoE comprende 16 moduli esperti da 3,8B ciascuno. Con soli 6,6B parametri attivi, Phi-3.5-MoE raggiunge livelli di ragionamento, comprensione del linguaggio e matematica simili a quelli di modelli molto più grandi.

Possiamo usare il modello della famiglia Phi-3/3.5 più adatto ai diversi scenari. A differenza degli LLM, è possibile distribuire Phi-3/3.5-mini o Phi-3/3.5-Vision sui dispositivi edge.


## Come usare i modelli della famiglia Phi-3/3.5

Ci proponiamo di usare Phi-3/3.5 in diversi scenari. In seguito, useremo Phi-3/3.5 in base ai diversi scenari.

![phi3](../../../translated_images/it/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferenza tramite API cloud

**Modelli Microsoft Foundry**

> **Nota:** GitHub Models è stato ritirato alla fine di luglio 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) è il sostituto diretto.

> **Blocco dovuto al ciclo di vita (verificato l’11 dicembre 2026):** Le offerte ospitate di Phi-3/3.5 sono state ritirate da Microsoft Foundry. Le offerte ospitate dei successori Phi-4 saranno ritirate il **17 gennaio 2027**, e quindi non soddisfano la scadenza di revisione del corso del **11 giugno 2027** . Non effettuarne il provisioning come sostituti per sei mesi. Consulta la [revisione del ciclo di vita dei provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

I confronti riportati di seguito illustrano gli scenari didattici originali, non costituiscono una raccomandazione di distribuzione aggiornata. I pesi scaricabili, i runtime locali e l’hosting di terze parti
hanno licenze e criteri di supporto distinti; nessuno di essi è certificato dalla
data di ritiro di un’offerta ospitata da Microsoft.
La data di ritiro di un’offerta ospitata da Microsoft.

- Demo: confronto degli effetti di Phi-3-mini e Phi-3.5-mini negli scenari in lingua cinese

![phi3](../../../translated_images/it/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/it/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Gli esercizi cloud relativi a testo, visione e MoE restano bloccati finché non viene verificato un percorso di hosting Phi supportato
per il periodo di apprendimento richiesto. Un modello esclusivamente testuale
non può sostituire un modello di visione e l’inferenza con un modello denso non dimostra
MoE. Il [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
fornisce informazioni di contesto sull’implementazione, ma anche i suoi esempi richiedono le verifiche sul ciclo di vita
e sulle capacità indicate sopra.


**NVIDIA NIM**

Oltre al catalogo di modelli cloud Microsoft Foundry, è possibile usare anche [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) per effettuare chiamate correlate. È possibile visitare NVIDIA NIM per effettuare le chiamate API della famiglia Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) è una raccolta di microservizi di inferenza accelerata, progettata per aiutare gli sviluppatori a distribuire in modo efficiente modelli di IA in diversi ambienti, tra cui cloud, data center e workstation.

Ecco alcune delle caratteristiche principali di NVIDIA NIM:

- **Facilità di distribuzione:** NIM consente di distribuire modelli di IA con un solo comando, semplificando l'integrazione nei flussi di lavoro esistenti.
- **Prestazioni ottimizzizzate:** Sfrutta i motori di inferenza preottimizzati di NVIDIA, come TensorRT e TensorRT-LLM, per garantire bassa latenza e throughput elevato.
- **Scalabilità:** NIM supporta la scalabilità automatica su Kubernetes, consentendo di gestire efficacemente carichi di lavoro variabili.
- **Sicurezza e controllo:** Le organizzazioni possono mantenere il controllo sui propri dati e sulle proprie applicazioni ospitando autonomamente i microservizi NIM nella propria infrastruttura gestita.
- **API standard:** NIM fornisce API standard del settore, semplificando la creazione e l'integrazione di applicazioni di IA come chatbot, assistenti IA e altro ancora.

NIM fa parte di NVIDIA AI Enterprise, che mira a semplificare la distribuzione e la messa in funzione dei modelli di IA, assicurandone l'esecuzione efficiente sulle GPU NVIDIA.

- Demo: uso di NVIDIA NIM per chiamare Phi-3.5-Vision-API  [[Fai clic su questo link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Esecuzione locale/di Phi-3.5
L'inferenza, in relazione a Phi-3 o a qualsiasi modello linguistico come GPT-3, è il processo di generazione di risposte o previsioni in base all'input ricevuto. Quando fornisci un prompt o una domanda a Phi-3, il modello usa la rete neurale su cui è stato addestrato per inferire la risposta più probabile e pertinente, analizzando gli schemi e le relazioni presenti nei dati di addestramento.

**Transformers di Hugging Face**
Hugging Face Transformers è una potente libreria progettata per l'elaborazione del linguaggio naturale (NLP) e altre attività di apprendimento automatico. Ecco alcuni punti chiave:

1. **Modelli preaddestrati**: Fornisce migliaia di modelli preaddestrati utilizzabili per varie attività, come classificazione del testo, riconoscimento di entità denominate, risposta a domande, riepilogo, traduzione e generazione di testo.

2. **Interoperabilità tra framework**: La libreria supporta diversi framework di deep learning, tra cui PyTorch, TensorFlow e JAX. Ciò consente di addestrare un modello in un framework e usarlo in un altro.

3. **Funzionalità multimodali**: Oltre all'NLP, Hugging Face Transformers supporta anche attività di visione artificiale (ad es., classificazione delle immagini e rilevamento di oggetti) e di elaborazione audio (ad es., riconoscimento vocale e classificazione audio).

4. **Facilità d'uso**: La libreria offre API e strumenti per scaricare e ottimizzare facilmente i modelli, risultando accessibile sia ai principianti sia agli esperti.

5. **Community e risorse**: Hugging Face ha una community vivace e un'ampia documentazione, oltre a tutorial e guide che aiutano gli utenti a iniziare e a sfruttare al meglio la libreria.
[documentazione ufficiale](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) oppure il loro [repository GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

È il metodo più usato, ma richiede anche l'accelerazione GPU. Del resto, scenari come Vision e MoE comportano molti calcoli, che su CPU sarebbero molto lenti se non fossero quantizzati.


- Demo: uso di Transformer per chiamare Phi-3.5-Instruct [Fai clic su questo link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: uso di Transformer per chiamare Phi-3.5-Vision [Fai clic su questo link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: uso di Transformer per chiamare Phi-3.5-MoE [Fai clic su questo link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) è una piattaforma progettata per semplificare l'esecuzione locale di modelli linguistici di grandi dimensioni (LLM) sul tuo computer. Supporta diversi modelli, tra cui Llama 3.1, Phi 3, Mistral e Gemma 2. La piattaforma semplifica il processo riunendo pesi del modello, configurazione e dati in un unico pacchetto, rendendo più semplice per gli utenti personalizzare e creare i propri modelli. Ollama è disponibile per macOS, Linux e Windows. È un ottimo strumento se vuoi sperimentare con gli LLM o distribuirli senza affidarti ai servizi cloud. Ollama è il modo più diretto: basta eseguire il comando seguente.


```bash

ollama run phi3.5

```

### Diagnostica testuale di Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) esegue
l'inferenza sul tuo hardware, senza abbonamento cloud né chiave API del modello.
L'installazione iniziale, il download dei modelli e quello dei provider di esecuzione richiedono
una connessione di rete e spazio su disco sufficiente. Un **provider di esecuzione** è il componente di
runtime che esegue il modello su CPU, GPU o NPU.

Questa diagnostica facoltativa è stata verificata con la CLI **0.14.0** e con la variante CPU
memorizzata nella cache **`Phi-4-mini-instruct-generic-cpu:5`**. Le richieste sia dalla CLI sia dall'SDK OpenAI
hanno restituito testo. La [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
e l' [API REST](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
sono in anteprima: la relativa documentazione consente modifiche incompatibili senza preavviso.
**Il periodo di supporto di sei mesi non è stato verificato.** Considera questa una diagnostica testuale aggiornata
non il completamento di questa lezione né un sostituto dei laboratori cloud.

Installa il runtime seguendo la [guida alla configurazione di Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Esegui quanto segue sul computer host, non all'interno di Codespaces o di un
container di sviluppo. In CLI 0.14.0, controlla il server esistente e il modello selezionato:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Se non è in esecuzione alcun server, avvialo con `foundry server start`. Se il modello selezionato
non è nella cache, controlla prima la licenza, le dimensioni del download e l'hardware supportato. Il download è un'operazione separata ed esplicita:
Una volta che il modello è nella cache, prova una breve richiesta. In questo modo verifichi la generazione, non l'

```shell
foundry model download phi-4-mini
```

accuratezza o la durata del supporto del modello:
Successivamente, usa l'ambiente Python del corso con il pacchetto

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

installato. `openai` Dalla radice del repository, esegui la
diagnostica Python [Lo script legge l'indirizzo loopback attuale del server e l'ID effettivo del modello](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

selezionato dalla CLI. Non scarica un modello, non avvia un server e non usa credenziali cloud.
La porta può cambiare tra un'esecuzione e l'altra, quindi non copiare un vecchio indirizzo.
Se il modello selezionato non è nella cache o il server non è pronto, lo script si interrompe fornendo una spiegazione.
Foundry Local usa
qui, non il percorso cloud

Il valore segnaposto della chiave è richiesto solo dall'interfaccia client OpenAI; non è un segreto di Azure. `/v1/chat/completions` Una semplice sostituzione dell'endpoint non
`/openai/v1/responses` può trasferire gli esercizi del corso relativi alla cronologia di Responses, agli embedding, alle immagini, agli agenti ospitati o all'ottimizzazione fine.
In questa diagnostica non è stato convalidato alcun esercizio locale su visione, MoE o esecuzione di strumenti.
ONNX Runtime per GenAI
ONNX Runtime
è un acceleratore multipiattaforma per l'inferenza e l'addestramento nell'apprendimento automatico. ONNX Runtime per l'IA generativa

**GENAI**

[è un potente strumento che consente di eseguire in modo efficiente modelli di IA generativa su diverse piattaforme.](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) Che cos'è ONNX Runtime? (ONNX Runtime è un progetto open source che consente l'inferenza ad alte prestazioni dei modelli di apprendimento automatico. Supporta i modelli nel formato Open Neural Network Exchange () ONNX 

## ) , uno standard per rappresentare i modelli di apprendimento automatico. L'inferenza con ONNX Runtime può rendere più rapide le esperienze dei clienti e ridurre i costi. Supporta modelli provenienti da framework di deep learning come PyTorch e TensorFlow,
Keras, nonché da librerie classiche di apprendimento automatico come scikit-learn, LightGBM, XGBoost ecc. ONNX Runtime è compatibile con hardware, driver e sistemi operativi diversi e offre prestazioni ottimali sfruttando, ove possibile, gli acceleratori hardware, oltre alle ottimizzazioni e trasformazioni dei grafi. (Che cos'è l'IA generativa?) L'IA generativa si riferisce a sistemi di IA in grado di generare nuovi contenuti, come testo, immagini o musica, sulla base dei dati su cui sono stati addestrati. Ne sono un esempio i modelli linguistici come GPT-3 e i modelli di generazione di immagini come Stable Diffusion. La libreria ONNX Runtime per GenAI fornisce il ciclo di IA generativa per i modelli ONNX, includendo l'inferenza con ONNX Runtime, l'elaborazione dei logits, la ricerca e il campionamento, e la gestione della cache KV./ONNX Runtime per GENAI

## ONNX Runtime per GENAI amplia le funzionalità di ONNX Runtime per supportare i modelli di IA generativa. Ecco alcune caratteristiche principali:
Ampio supporto delle piattaforme

## Funziona su diverse piattaforme, tra cui Windows, Linux, macOS, Android e iOS.
Supporto dei modelli

- **Supporta molti modelli di IA generativa diffusi, come LLaMA, GPT-Neo, BLOOM e altri.:** Ottimizzazione delle prestazioni
- **Include ottimizzazioni per diversi acceleratori hardware, come le GPU NVIDIA, le GPU AMD e altro ancora2.:** Facilità d'uso
- **Fornisce API per una facile integrazione nelle applicazioni, consentendo di generare testo, immagini e altri contenuti con poche righe di codice:** Gli utenti possono chiamare un metodo generate di alto livello
- **oppure eseguire ogni iterazione del modello in un ciclo, generando un token alla volta e, facoltativamente, aggiornando i parametri di generazione all'interno del ciclo.:** ONNX Runtime supporta anche la ricerca greedy
- la ricerca beam e il campionamento TopP e TopK per generare sequenze di token, oltre all'elaborazione integrata dei logits, come le penalità di ripetizione. È anche possibile aggiungere facilmente funzioni di valutazione personalizzate.() Per iniziare
- Per iniziare a usare ONNX Runtime per GENAI, puoi seguire questi passaggi:/Installa ONNX Runtime:

## Installa le estensioni per l'IA generativa:
Esegui un modello: ecco un semplice esempio in Python:

### Demo: uso di ONNX Runtime GenAI per chiamare Phi-3.5-Vision
```Python
pip install onnxruntime
```
### Altro
```Python
pip install onnxruntime-genai
```

### Oltre ai metodi di riferimento di ONNX Runtime, Ollama e Foundry Local, possiamo anche completare il riferimento ai modelli quantizzati usando i metodi di riferimento dei modelli forniti da diversi produttori. Ad esempio, il framework Apple MLX con Apple Metal, Qualcomm QNN con NPU, Intel OpenVINO con CPU
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### GPU e così via. Puoi trovare altri contenuti nel


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Phi-3 Cookbook**

Altro/Abbiamo appreso le basi della famiglia Phi-3 [3.5, ma per approfondire gli SLM ci servono ulteriori conoscenze. Puoi trovare le risposte nel Phi-3 Cookbook. Per saperne di più, visita il](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Phi-3 Cookbook

./. [.](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->