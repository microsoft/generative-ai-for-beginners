# Introduzione ai piccoli modelli linguistici per l'IA generativa per principianti
L'IA generativa è un affascinante campo dell'intelligenza artificiale che si concentra sulla creazione di sistemi in grado di generare nuovi contenuti. Questi contenuti possono spaziare da testi e immagini alla musica e persino a interi ambienti virtuali. Una delle applicazioni più entusiasmanti dell'IA generativa riguarda i modelli linguistici.

## Cosa sono i piccoli modelli linguistici?

Un piccolo modello linguistico (SLM) rappresenta una variante ridotta di un modello linguistico di grandi dimensioni (LLM): sfrutta molti dei principi e delle tecniche architetturali degli LLM, pur avendo un ingombro computazionale notevolmente inferiore. 

Gli SLM sono un sottoinsieme di modelli linguistici progettati per generare testi simili a quelli umani. A differenza delle loro controparti più grandi, come GPT-4, gli SLM sono più compatti ed efficienti, il che li rende ideali per le applicazioni in cui le risorse computazionali sono limitate. Nonostante le dimensioni ridotte, possono comunque svolgere una varietà di attività. In genere, gli SLM vengono creati comprimendo o distillando gli LLM, con l'obiettivo di conservare una parte sostanziale delle funzionalità e delle capacità linguistiche del modello originale. Questa riduzione delle dimensioni del modello ne diminuisce la complessità complessiva, rendendo gli SLM più efficienti sia in termini di utilizzo della memoria sia di requisiti computazionali. Nonostante queste ottimizzazioni, gli SLM possono comunque svolgere un'ampia gamma di attività di elaborazione del linguaggio naturale (NLP):

- Generazione di testo: creazione di frasi o paragrafi coerenti e pertinenti al contesto.
- Completamento del testo: previsione e completamento di frasi sulla base di un prompt fornito.
- Traduzione: conversione di testo da una lingua a un'altra.
- Riassunto: condensazione di lunghi testi in riassunti più brevi e facilmente fruibili.

Sebbene presentino alcuni compromessi in termini di prestazioni o profondità di comprensione rispetto alle controparti più grandi. 

## Come funzionano i piccoli modelli linguistici?
Gli SLM vengono addestrati su enormi quantità di dati testuali. Durante l'addestramento, apprendono gli schemi e le strutture del linguaggio, consentendo loro di generare testi grammaticalmente corretti e appropriati al contesto. Il processo di addestramento comprende:

- Raccolta dei dati: acquisizione di grandi set di dati testuali provenienti da varie fonti.
- Preelaborazione: pulizia e organizzazione dei dati per renderli adatti all'addestramento.
- Addestramento: utilizzo di algoritmi di apprendimento automatico per insegnare al modello a comprendere e generare testo.
- Ottimizzazione: regolazione del modello per migliorarne le prestazioni in attività specifiche.

Lo sviluppo degli SLM è in linea con la crescente necessità di modelli che possano essere distribuiti in ambienti con risorse limitate, come dispositivi mobili o piattaforme di edge computing, dove gli LLM su vasta scala possono risultare poco pratici a causa delle loro elevate esigenze di risorse. Puntando sull'efficienza, gli SLM bilanciano prestazioni e accessibilità, consentendo un'applicazione più ampia in vari ambiti.

![slm](../../../translated_images/it/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Obiettivi di apprendimento

In questa lezione, speriamo di introdurre i concetti relativi agli SLM e di abbinarli a Microsoft Phi-3 per apprendere diversi scenari che riguardano contenuti testuali, visione e MoE.

Al termine di questa lezione, dovresti essere in grado di rispondere alle seguenti domande:

- Che cos'è un SLM?
- Qual è la differenza tra SLM e LLM?
- Che cos'è la famiglia Microsoft Phi-3/3.5?
- Come eseguire l'inferenza con la famiglia Microsoft Phi-3/3.5?

Pronto? Iniziamo.

## Le differenze tra i modelli linguistici di grandi dimensioni (LLM) e i piccoli modelli linguistici (SLM)

Sia gli LLM sia gli SLM si basano sui principi fondamentali dell'apprendimento automatico probabilistico e adottano approcci simili nella progettazione architetturale, nelle metodologie di addestramento, nei processi di generazione dei dati e nelle tecniche di valutazione dei modelli. Tuttavia, diversi fattori chiave distinguono questi due tipi di modelli.

## Applicazioni dei piccoli modelli linguistici

Gli SLM hanno un'ampia gamma di applicazioni, tra cui:

- Chatbot: fornitura di assistenza clienti e interazione con gli utenti in modo conversazionale.
- Creazione di contenuti: assistenza agli autori nella generazione di idee o persino nella stesura di articoli interi.
- Istruzione: aiuto agli studenti con i compiti di scrittura o nell'apprendimento di nuove lingue.
- Accessibilità: creazione di strumenti per persone con disabilità, come i sistemi di sintesi vocale.

**Dimensioni**
  
Una differenza fondamentale tra LLM e SLM riguarda la scala dei modelli. Gli LLM, come ChatGPT (GPT-4), possono comprendere circa 1,76 trilioni di parametri, mentre gli SLM open source come Mistral 7B sono progettati con un numero di parametri notevolmente inferiore, circa 7 miliardi. Questa disparità è dovuta principalmente alle differenze nell'architettura dei modelli e nei processi di addestramento. Ad esempio, ChatGPT utilizza un meccanismo di autoattenzione all'interno di un framework codificatore-decodificatore, mentre Mistral 7B usa l'attenzione a finestra scorrevole, che consente un addestramento più efficiente all'interno di un modello solo decodificatore. Questa variazione architetturale ha profonde implicazioni sulla complessità e sulle prestazioni di questi modelli.

**Comprensione**

Gli SLM sono in genere ottimizzati per le prestazioni in ambiti specifici, il che li rende altamente specializzati, ma potenzialmente limitati nella capacità di fornire una comprensione contestuale ampia tra diversi campi del sapere. Al contrario, gli LLM mirano a simulare un'intelligenza simile a quella umana a un livello più ampio. Addestrati su set di dati vasti e diversificati, gli LLM sono progettati per funzionare bene in una varietà di ambiti, offrendo maggiore versatilità e adattabilità. Di conseguenza, gli LLM sono più adatti a una gamma più ampia di attività a valle, come l'elaborazione del linguaggio naturale e la programmazione.

**Calcolo**

L'addestramento e la distribuzione degli LLM sono processi che richiedono molte risorse e spesso necessitano di infrastrutture computazionali significative, compresi grandi cluster di GPU. Ad esempio, per addestrare da zero un modello come ChatGPT potrebbero essere necessarie migliaia di GPU per periodi prolungati. Al contrario, gli SLM, con il loro numero inferiore di parametri, sono più accessibili in termini di risorse computazionali. Modelli come Mistral 7B possono essere addestrati ed eseguiti su macchine locali dotate di GPU di potenza moderata, anche se l'addestramento richiede comunque diverse ore su più GPU.

**Distorsioni**

Le distorsioni sono un problema noto negli LLM, dovuto principalmente alla natura dei dati di addestramento. Questi modelli spesso si basano su dati grezzi e disponibili pubblicamente su Internet, che potrebbero rappresentare in modo insufficiente o inesatto determinati gruppi, introdurre etichette errate o riflettere distorsioni linguistiche influenzate da dialetti, variazioni geografiche e regole grammaticali. Inoltre, la complessità delle architetture degli LLM può esacerbare involontariamente le distorsioni, che potrebbero passare inosservate senza un'attenta ottimizzazione. D'altra parte, gli SLM, essendo addestrati su set di dati più circoscritti e specifici di un dominio, sono intrinsecamente meno suscettibili a tali distorsioni, anche se non ne sono immuni.

**Inferenza**

Le dimensioni ridotte degli SLM offrono loro un vantaggio significativo in termini di velocità di inferenza, consentendo di generare risultati in modo efficiente sull'hardware locale senza la necessità di un'elaborazione parallela estesa. Al contrario, gli LLM, a causa delle loro dimensioni e complessità, spesso richiedono notevoli risorse computazionali parallele per raggiungere tempi di inferenza accettabili. La presenza di più utenti simultanei rallenta ulteriormente i tempi di risposta degli LLM, soprattutto quando vengono distribuiti su larga scala.

In sintesi, sebbene LLM e SLM condividano le stesse basi nell'apprendimento automatico, differiscono notevolmente per dimensioni del modello, requisiti di risorse, comprensione contestuale, suscettibilità alle distorsioni e velocità di inferenza. Queste differenze riflettono la loro idoneità a diversi casi d'uso: gli LLM sono più versatili ma richiedono molte risorse, mentre gli SLM offrono una maggiore efficienza specifica per dominio con minori esigenze computazionali.

***Nota: in questa lezione presenteremo gli SLM usando Microsoft Phi-3 / 3.5 come esempio.***

## Presentazione della famiglia Phi-3 / Phi-3.5

La famiglia Phi-3 / 3.5 è destinata principalmente a scenari applicativi che riguardano testo, visione e agenti (MoE):

### Phi-3 / 3.5 Instruct

Principalmente per la generazione di testo, il completamento di conversazioni e l'estrazione di informazioni dai contenuti, ecc.

**Phi-3-mini**

Il modello linguistico da 3,8B è disponibile su Microsoft Foundry, Hugging Face e Ollama. I modelli Phi-3 superano nettamente i modelli linguistici di dimensioni uguali o maggiori nei benchmark principali (vedi i risultati dei benchmark qui sotto: valori più alti sono migliori). Phi-3-mini supera modelli con dimensioni doppie, mentre Phi-3-small e Phi-3-medium superano modelli più grandi, incluso GPT-3.5.

**Phi-3-small e medium**

Con soli 7B parametri, Phi-3-small supera GPT-3.5T in una varietà di benchmark linguistici, di ragionamento, programmazione e matematica.

Phi-3-medium, con 14B parametri, prosegue questa tendenza e supera Gemini 1.0 Pro.

**Phi-3.5-mini**

Possiamo considerarlo un aggiornamento di Phi-3-mini. Pur mantenendo invariato il numero di parametri, migliora il supporto per più lingue (oltre 20 lingue: arabo, cinese, ceco, danese, olandese, inglese, finlandese, francese, tedesco, ebraico, ungherese, italiano, giapponese, coreano, norvegese, polacco, portoghese, russo, spagnolo, svedese, thailandese, turco e ucraino) ​​e offre un supporto più solido per contesti lunghi.

Phi-3.5-mini, con 3,8B parametri, supera i modelli linguistici delle stesse dimensioni ed è alla pari con modelli che hanno dimensioni doppie.

### Phi-3 / 3.5 Vision

Possiamo considerare il modello Instruct di Phi-3/3.5 come la capacità di comprensione di Phi, mentre Vision è ciò che dà a Phi gli occhi per capire il mondo.


**Phi-3-Vision**

Phi-3-vision, con soli 4,2B parametri, prosegue questa tendenza e supera modelli più grandi come Claude-3 Haiku e Gemini 1.0 Pro V nelle attività generali di ragionamento visivo, OCR e comprensione di tabelle e diagrammi.


**Phi-3.5-Vision**

Anche Phi-3.5-Vision è un aggiornamento di Phi-3-Vision e aggiunge il supporto per più immagini. Puoi considerarlo un miglioramento della capacità visiva: non solo può vedere immagini, ma anche video.

Phi-3.5-vision supera modelli più grandi come Claude-3.5 Sonnet e Gemini 1.5 Flash nelle attività di OCR e comprensione di tabelle e grafici, ed è alla pari con loro nelle attività generali di ragionamento basato sulla conoscenza visiva. Supporta input multi-frame, ovvero consente di ragionare su più immagini in input


### Phi-3.5-MoE

***La miscela di esperti (MoE)*** consente di preaddestrare i modelli con molte meno risorse computazionali, il che significa che è possibile aumentare notevolmente le dimensioni del modello o del set di dati con lo stesso budget computazionale di un modello denso. In particolare, durante il preaddestramento, un modello MoE dovrebbe raggiungere la stessa qualità della controparte densa molto più rapidamente.

Phi-3.5-MoE è composto da moduli esperti 16x3.8B. Phi-3.5-MoE, con soli 6,6B parametri attivi, raggiunge un livello simile di ragionamento, comprensione del linguaggio e matematica a quello di modelli molto più grandi

Possiamo usare i modelli della famiglia Phi-3/3.5 in base ai diversi scenari. A differenza degli LLM, è possibile distribuire Phi-3/3.5-mini o Phi-3/3.5-Vision su dispositivi edge.


## Come usare i modelli della famiglia Phi-3/3.5

Vogliamo usare Phi-3/3.5 in diversi scenari. Di seguito useremo Phi-3/3.5 in base ai diversi scenari.

![phi3](../../../translated_images/it/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferenza tramite API cloud

**Modelli Microsoft Foundry**

> **Nota:** GitHub Models è stato ritirato alla fine di luglio 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) è il sostituto diretto.

> **Nota:** l'intera famiglia Phi-3/3.5 (varianti Instruct, Vision e MoE) è stata ritirata dal catalogo Microsoft Foundry Models il 2025-08-30. Usa invece `Phi-4` (Instruct) o `Phi-4-mini-instruct`; gli esempi Phi-3/3.5 qui sotto funzionano ancora tramite Hugging Face, Ollama, ONNX Runtime e NVIDIA NIM.

Microsoft Foundry Models ora offre i successori Phi-4. Quando segui gli esempi delle API cloud, usa `Phi-4` o `Phi-4-mini-instruct` al posto dei modelli Phi-3/3.5 ritirati.

- Demo: confronto degli effetti di Phi-3-mini e Phi-3.5-mini in scenari in lingua cinese

![phi3](../../../translated_images/it/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/it/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Se vuoi usare modelli di visione (multimodali) nel cloud, usa l'attuale `Phi-4-multimodal-instruct` tramite Microsoft Foundry invece dei modelli Phi-3/3.5 Vision ritirati; per le attività testuali usa `Phi-4` o `Phi-4-mini-instruct`. Il modello Phi-3.5 MoE è stato ritirato da Microsoft Foundry; quindi, se vuoi sperimentarlo, usa le altre opzioni descritte in questa lezione (ad esempio Hugging Face). Se ti interessa, puoi leggere il Phi Cookbook per scoprire come chiamare i modelli Phi tramite Microsoft Foundry [fai clic su questo link](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Oltre al catalogo cloud Microsoft Foundry Models, puoi usare anche [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) per effettuare le chiamate correlate. Puoi visitare NVIDIA NIM per effettuare le chiamate API della famiglia Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) è un insieme di microservizi di inferenza accelerata progettati per aiutare gli sviluppatori a distribuire in modo efficiente modelli di IA in vari ambienti, tra cui cloud, data center e workstation.

Ecco alcune delle funzionalità principali di NVIDIA NIM:

- **Facilità di distribuzione:** NIM consente di distribuire modelli di IA con un solo comando, semplificando l'integrazione nei flussi di lavoro esistenti.
- **Prestazioni ottimizzate:** sfrutta i motori di inferenza preottimizzati di NVIDIA, come TensorRT e TensorRT-LLM, per garantire una bassa latenza e un throughput elevato.
- **Scalabilità:** NIM supporta la scalabilità automatica su Kubernetes, consentendogli di gestire efficacemente carichi di lavoro variabili.
- **Sicurezza e controllo:** le organizzazioni possono mantenere il controllo sui propri dati e applicazioni ospitando autonomamente i microservizi NIM sulla propria infrastruttura gestita.
- **API standard:** NIM fornisce API standard del settore, semplificando la creazione e l'integrazione di applicazioni di IA come chatbot, assistenti IA e altro ancora.

NIM fa parte di NVIDIA AI Enterprise, che mira a semplificare la distribuzione e la messa in produzione dei modelli di IA, assicurando che funzionino in modo efficiente sulle GPU NVIDIA.

- Demo: uso di NVIDIA NIM per chiamare Phi-3.5-Vision-API  [[Fai clic su questo link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Esecuzione locale di Phi-3/3.5
L'inferenza, in relazione a Phi-3 o a qualsiasi modello linguistico come GPT-3, è il processo di generazione di risposte o previsioni in base all'input ricevuto. Quando fornisci a Phi-3 un prompt o una domanda, il modello usa la rete neurale su cui è stato addestrato per dedurre la risposta più probabile e pertinente, analizzando gli schemi e le relazioni nei dati di addestramento.

**Hugging Face Transformer**
Hugging Face Transformers è una potente libreria progettata per l'elaborazione del linguaggio naturale (NLP) e altre attività di apprendimento automatico. Ecco alcuni punti chiave:

1. **Modelli preaddestrati**: fornisce migliaia di modelli preaddestrati che possono essere utilizzati per varie attività, come la classificazione del testo, il riconoscimento di entità nominate, la risposta a domande, la sintesi, la traduzione e la generazione di testo.

2. **Interoperabilità tra framework**: la libreria supporta diversi framework di deep learning, tra cui PyTorch, TensorFlow e JAX. Questo consente di addestrare un modello con un framework e utilizzarlo con un altro.

3. **Funzionalità multimodali**: oltre all'NLP, Hugging Face Transformers supporta anche attività di visione artificiale (ad es. classificazione di immagini, rilevamento di oggetti) ed elaborazione audio (ad es. riconoscimento vocale, classificazione audio).

4. **Facilità d'uso**: la libreria offre API e strumenti per scaricare e ottimizzare facilmente i modelli, rendendola accessibile sia ai principianti sia agli esperti.

5. **Community e risorse**: Hugging Face vanta una community vivace e un'ampia documentazione, oltre a tutorial e guide per aiutare gli utenti a iniziare e a sfruttare al meglio la libreria.
[documentazione ufficiale](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) o il loro [repository GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

È il metodo più utilizzato, ma richiede anche l'accelerazione GPU. Dopotutto, scenari come Vision e MoE richiedono molti calcoli, che saranno molto lenti su CPU se i modelli non vengono quantizzati.


- Demo: uso di Transformer per chiamare Phi-3.5-Instruct [Fai clic su questo link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: uso di Transformer per chiamare Phi-3.5-Vision [Fai clic su questo link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: uso di Transformer per chiamare Phi-3.5-MoE [Fai clic su questo link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) è una piattaforma progettata per semplificare l'esecuzione locale di modelli linguistici di grandi dimensioni (LLM) sul proprio computer. Supporta vari modelli, tra cui Llama 3.1, Phi 3, Mistral e Gemma 2. La piattaforma semplifica il processo raggruppando i pesi del modello, la configurazione e i dati in un unico pacchetto, rendendo più semplice per gli utenti personalizzare e creare i propri modelli. Ollama è disponibile per macOS, Linux e Windows. È un ottimo strumento se si desidera sperimentare con gli LLM o distribuirli senza dipendere dai servizi cloud. Ollama è il metodo più diretto: basta eseguire il comando seguente.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) è il runtime offline di Microsoft che viene eseguito sul dispositivo e consente di eseguire modelli come Phi interamente sul proprio hardware, senza bisogno di un abbonamento Azure, di una chiave API o di una connessione di rete. Seleziona automaticamente il provider di esecuzione disponibile più adatto (NPU, GPU o CPU) ed espone un endpoint compatibile con OpenAI, così il codice esistente di `openai`/Azure AI Inference SDK può essere utilizzato con modifiche minime. Consulta la [documentazione di Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) per iniziare.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Oppure usa direttamente l'SDK in Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime per GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) è un acceleratore multipiattaforma per l'inferenza e l'addestramento nell'apprendimento automatico. ONNX Runtime for Generative AI (GENAI) è un potente strumento che consente di eseguire in modo efficiente modelli di IA generativa su diverse piattaforme.

## Che cos'è ONNX Runtime?
ONNX Runtime è un progetto open source che consente l'inferenza ad alte prestazioni dei modelli di apprendimento automatico. Supporta i modelli nel formato Open Neural Network Exchange (ONNX), uno standard per la rappresentazione dei modelli di apprendimento automatico.L'inferenza con ONNX Runtime può offrire esperienze utente più rapide e costi inferiori, supportando modelli provenienti da framework di deep learning come PyTorch e TensorFlow/Keras, nonché da librerie di apprendimento automatico classico come scikit-learn, LightGBM, XGBoost ecc. ONNX Runtime è compatibile con diversi hardware, driver e sistemi operativi e offre prestazioni ottimali sfruttando, ove applicabile, gli acceleratori hardware insieme alle ottimizzazioni e trasformazioni dei grafi.

## Che cos'è l'IA generativa?
L'IA generativa si riferisce a sistemi di IA in grado di generare nuovi contenuti, come testo, immagini o musica, sulla base dei dati su cui sono stati addestrati. Tra gli esempi figurano modelli linguistici come GPT-3 e modelli di generazione di immagini come Stable Diffusion. La libreria ONNX Runtime for GenAI fornisce il ciclo di IA generativa per i modelli ONNX, includendo l'inferenza con ONNX Runtime, l'elaborazione dei logits, la ricerca e il campionamento, nonché la gestione della cache KV.

## ONNX Runtime per GENAI
ONNX Runtime per GENAI estende le funzionalità di ONNX Runtime per supportare i modelli di IA generativa. Ecco alcune caratteristiche principali:

- **Ampio supporto delle piattaforme:** funziona su diverse piattaforme, tra cui Windows, Linux, macOS, Android e iOS.
- **Supporto dei modelli:** supporta molti modelli di IA generativa diffusi, come LLaMA, GPT-Neo, BLOOM e altri.
- **Ottimizzazione delle prestazioni:** include ottimizzazioni per diversi acceleratori hardware, come le GPU NVIDIA, le GPU AMD e altri2.
- **Facilità d'uso:** fornisce API per una facile integrazione nelle applicazioni, consentendo di generare testo, immagini e altri contenuti con poche righe di codice
- Gli utenti possono chiamare un metodo di alto livello generate() oppure eseguire ogni iterazione del modello in un ciclo, generando un token alla volta e, facoltativamente, aggiornando i parametri di generazione all'interno del ciclo.
- ONNX Runtime supporta anche la ricerca greedy/beam e il campionamento TopP e TopK per generare sequenze di token, oltre all'elaborazione integrata dei logits, come le penalità di ripetizione. È inoltre possibile aggiungere facilmente punteggi personalizzati.

## Per iniziare
Per iniziare a usare ONNX Runtime per GENAI, segui questi passaggi:

### Installa ONNX Runtime:
```Python
pip install onnxruntime
```
### Installa le estensioni di IA generativa:
```Python
pip install onnxruntime-genai
```

### Esegui un modello: ecco un semplice esempio in Python:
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
### Demo: uso di ONNX Runtime GenAI per chiamare Phi-3.5-Vision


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


**Altri**

Oltre a ONNX Runtime, Ollama e ai metodi di riferimento di Foundry Local, possiamo anche completare il riferimento ai modelli quantizzati basandoci sui metodi di riferimento dei modelli forniti dai diversi produttori. Ad esempio, il framework Apple MLX con Apple Metal, Qualcomm QNN con NPU, Intel OpenVINO con CPU/GPU e così via. Puoi trovare altri contenuti nel [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Altro

Abbiamo appreso le nozioni di base della famiglia Phi-3/3.5, ma per saperne di più sugli SLM occorrono ulteriori conoscenze. Puoi trovare le risposte nel Phi-3 Cookbook. Per saperne di più, visita il [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->