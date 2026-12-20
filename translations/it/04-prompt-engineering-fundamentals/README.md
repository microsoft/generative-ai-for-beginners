# Fondamenti di ingegneria dei prompt

[![Fondamenti di ingegneria dei prompt](../../../translated_images/it/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introduzione
Questo modulo illustra i concetti e le tecniche essenziali per creare prompt efficaci nei modelli di IA generativa. Anche il modo in cui scrivi il prompt per un LLM è importante. Un prompt formulato con cura può produrre una risposta di qualità superiore. Ma cosa significano esattamente termini come _prompt_ e _ingegneria dei prompt_ ? E come posso migliorare l'input del prompt _di input_ che invio all'LLM? Sono queste le domande a cui cercheremo di rispondere in questo capitolo e nel prossimo.

_L'IA generativa_ è in grado di creare nuovi contenuti (ad es. testo, immagini, audio, codice ecc.) in risposta alle richieste degli utenti. Lo fa utilizzando _modelli linguistici di grandi dimensioni_ come GPT di OpenAI («Generative Pre-trained Transformer») serie addestrate all'uso del linguaggio naturale e del codice.

Gli utenti possono ora interagire con questi modelli usando modalità familiari come la chat, senza bisogno di competenze tecniche o formazione. I modelli funzionano _in base ai prompt_ : gli utenti inviano un input testuale, un (prompt) e ricevono in risposta il risultato generato dall'IA, ovvero il (completamento). Possono quindi «chattare con l'IA» in modo iterativo, attraverso conversazioni a più turni, perfezionando il prompt finché la risposta non corrisponde alle loro aspettative.

I «prompt» diventano così la principale _interfaccia di programmazione_ per le app di IA generativa: indicano ai modelli cosa fare e influenzano la qualità delle risposte ottenute. L'«ingegneria dei prompt» è un campo di studio in rapida crescita che si concentra sulla _progettazione e sull'ottimizzazione_ dei prompt per ottenere risposte coerenti e di qualità su larga scala.

## Obiettivi di apprendimento

In questa lezione scopriremo cos'è l'ingegneria dei prompt, perché è importante e come creare prompt più efficaci in base al modello e agli obiettivi dell'applicazione. Esamineremo i concetti fondamentali e le migliori pratiche dell'ingegneria dei prompt e conosceremo un ambiente interattivo «sandbox» basato su Jupyter Notebooks, in cui potremo vedere questi concetti applicati a esempi reali.

Al termine di questa lezione saremo in grado di:

1. Spiegare cos'è l'ingegneria dei prompt e perché è importante.
2. Descrivere i componenti di un prompt e il loro utilizzo.
3. Apprendere le migliori pratiche e le tecniche di ingegneria dei prompt.
4. Applicare le tecniche apprese a esempi reali utilizzando un endpoint OpenAI.

## Termini chiave

Ingegneria dei prompt: pratica di progettare e perfezionare gli input per guidare i modelli di IA verso i risultati desiderati.
Tokenizzazione: processo di conversione del testo in unità più piccole, chiamate token, che un modello è in grado di comprendere ed elaborare.
LLM ottimizzati per le istruzioni: modelli linguistici di grandi dimensioni (LLM) ottimizzati con istruzioni specifiche per migliorare l'accuratezza e la pertinenza delle risposte.

## Ambiente di sperimentazione

Al momento, l'ingegneria dei prompt è più un'arte che una scienza. Il modo migliore per sviluppare il nostro intuito è _esercitarsi di più_ e adottare un approccio per tentativi ed errori che combini la competenza nel dominio applicativo con le tecniche consigliate e le ottimizzazioni specifiche per il modello.

Il Jupyter Notebook che accompagna questa lezione offre un ambiente _sandbox_ in cui puoi mettere in pratica ciò che impari, man mano che procedi o come parte della sfida di programmazione finale. Per svolgere gli esercizi ti serviranno:

1. **Una chiave API di Azure OpenAI** : l'endpoint del servizio per un LLM distribuito.
2. **Un runtime Python** : per eseguire il Notebook.
3. **Variabili d'ambiente locali** - _completa ora i passaggi di [CONFIGURAZIONE](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) per prepararti_.

Il notebook include _esercizi introduttivi_ ma ti invitiamo ad aggiungere i tuoi _Markdown_ (descrizioni) e _Codice_ (richieste di prompt) per provare altri esempi o idee e sviluppare il tuo intuito per la progettazione dei prompt.

## Guida illustrata

Vuoi avere una visione d'insieme degli argomenti trattati in questa lezione prima di iniziare? Dai un'occhiata a questa guida illustrata, che offre una panoramica dei temi principali e dei punti chiave su cui riflettere per ciascuno. Il percorso della lezione ti accompagna dalla comprensione dei concetti fondamentali e delle sfide fino alla loro risoluzione mediante tecniche pertinenti e migliori pratiche di ingegneria dei prompt. La sezione «Tecniche avanzate» di questa guida fa riferimento ai contenuti trattati nel _prossimo_ capitolo di questo programma.

![Guida illustrata all'ingegneria dei prompt](../../../translated_images/it/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## La nostra startup

Ora vediamo come _questo argomento_ si collega alla missione della nostra startup: [portare l'innovazione dell'IA nell'istruzione](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Vogliamo creare applicazioni basate sull'IA per _l'apprendimento personalizzato_ : pensiamo quindi a come i diversi utenti della nostra applicazione potrebbero «progettare» i prompt:

- **Gli amministratori** potrebbero chiedere all'IA di _analizzare i dati dei programmi didattici per individuare le lacune nei contenuti_. L'IA può riassumere i risultati o visualizzarli con il codice.
- **Gli insegnanti** potrebbero chiedere all'IA di _generare un piano di lezione per un pubblico e un argomento specifici_. L'IA può creare il piano personalizzato nel formato richiesto.
- **Gli studenti** potrebbero chiedere all'IA di _aiutarli a studiare una materia difficile_. L'IA può così guidare gli studenti con lezioni, suggerimenti ed esempi adeguati al loro livello.

E questo è solo l'inizio. Dai un'occhiata a [Prompt per l'istruzione](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) : una libreria di prompt open source curata da esperti del settore, per scoprire meglio tutte le possibilità! _Prova alcuni di questi prompt nella sandbox o usa OpenAI Playground per vedere cosa succede!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Cos'è l'ingegneria dei prompt?

Abbiamo iniziato questa lezione definendo l' **ingegneria dei prompt** come il processo di _progettazione e ottimizzazione_ di input testuali (prompt) per ottenere risposte coerenti e di qualità (completamenti) in base agli obiettivi di una determinata applicazione e al modello. Possiamo considerarlo un processo in due fasi:

- _progettare_ il prompt iniziale in base al modello e all'obiettivo
- _perfezionare_ il prompt in modo iterativo per migliorare la qualità della risposta

Si tratta necessariamente di un processo per tentativi ed errori, che richiede intuito e impegno da parte dell'utente per ottenere risultati ottimali. Ma perché è importante? Per rispondere, dobbiamo prima capire tre concetti:

- _Tokenizzazione_ = come il modello «vede» il prompt
- _LLM di base_ = come il modello fondamentale «elabora» un prompt
- _LLM ottimizzati per le istruzioni_ = come il modello può ora riconoscere le «attività»

### Tokenizzazione

Un LLM vede i prompt come una _sequenza di token_ in cui modelli diversi (o versioni diverse dello stesso modello) possono tokenizzare lo stesso prompt in modi diversi. Poiché gli LLM vengono addestrati sui token (e non sul testo grezzo), il modo in cui vengono tokenizzati i prompt incide direttamente sulla qualità della risposta generata.

Per farti un'idea del funzionamento della tokenizzazione, prova strumenti come [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) mostrato qui sotto. Inserisci il tuo prompt e osserva come viene convertito in token, prestando attenzione al trattamento degli spazi vuoti e dei segni di punteggiatura. Nota che questo esempio mostra un LLM meno recente, (GPT-3) : provando con un modello più recente potresti ottenere un risultato diverso.

![Tokenizzazione](../../../translated_images/it/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Concetto: modelli fondamentali

Una volta tokenizzato il prompt, un [LLM di base](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) prevede quale token potrebbe comparire successivamente. Durante il **preaddestramento**, apprende schemi da grandi raccolte di testi. Usa poi questi schemi per continuare un prompt un token alla volta, fino a raggiungere una condizione di arresto. Questo addestramento fornisce le basi per altre attività, ma da solo non insegna al modello a seguire le istruzioni in modo affidabile.

Vuoi vedere come funziona il completamento basato sui prompt? Inserisci il prompt qui sopra in [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) con le impostazioni predefinite. Il sistema è configurato per trattare i prompt come richieste di informazioni: dovresti quindi ottenere un completamento coerente con questo contesto.

Ma se l'utente volesse qualcosa di specifico, che rispetti determinati criteri o obiettivi? È qui che entrano in gioco gli LLM _ottimizzati per le istruzioni_ .

![Completamento chat con LLM di base](../../../translated_images/it/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Concetto: LLM ottimizzati per le istruzioni

Un [LLM ottimizzato per le istruzioni](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) parte da un modello di base e viene ulteriormente addestrato su esempi di istruzioni e risposte utili. Questa fase, chiamata **affinamento supervisionato**, aiuta il modello a imparare a rispondere a una richiesta, anziché limitarsi a proseguire il testo.

L'ulteriore addestramento può avvalersi dell' **apprendimento per rinforzo dal feedback umano (RLHF)**, , che usa i confronti tra le risposte effettuati dalle persone per guidare il modello verso risposte più utili. Queste fasi di addestramento migliorano la capacità di seguire le istruzioni, ma non garantiscono che ogni risposta sia corretta.

Proviamo: riprendi il prompt qui sopra, ma questa volta modifica il _messaggio di sistema_ inserendo la seguente istruzione come contesto:

> _Riassumi i contenuti che ti vengono forniti per uno studente di seconda elementare. Limita il risultato a un paragrafo con 3-5 punti elenco._

Vedi come il risultato è ora adattato all'obiettivo e al formato desiderati? Un insegnante può usare direttamente questa risposta nelle slide per la sua classe.

![Completamento chat con LLM ottimizzato per le istruzioni](../../../translated_images/it/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Perché serve l'ingegneria dei prompt?

Ora che sappiamo come vengono elaborati i prompt dagli LLM, vediamo _perché_ ci serve l'ingegneria dei prompt. La risposta sta nel fatto che gli LLM attuali presentano diverse difficoltà, che rendono più difficile ottenere _completamenti affidabili e coerenti_ senza impegnarsi nella creazione e nell'ottimizzazione dei prompt. Per esempio:

1. **Le risposte dei modelli sono stocastiche.** Lo _stesso prompt_ probabilmente produrrà risposte diverse con modelli o versioni del modello differenti. E potrebbe persino dare risultati diversi con lo _stesso modello_ in momenti diversi. _Le tecniche di ingegneria dei prompt possono aiutarci a ridurre queste variazioni fornendo vincoli più efficaci_.

1. **I modelli possono inventare risposte.** I modelli vengono preaddestrati su _insiemi di dati ampi ma limitati_ , il che significa che non conoscono i concetti che esulano dall'ambito di addestramento. Di conseguenza, possono produrre completamenti inesatti, inventati o in aperta contraddizione con fatti noti. _Le tecniche di ingegneria dei prompt aiutano a individuare e ridurre queste invenzioni, ad esempio chiedendo all'IA citazioni o spiegazioni del ragionamento_.

1. **Le capacità dei modelli variano.** I modelli più recenti o le nuove generazioni offrono capacità maggiori, ma presentano anche peculiarità e compromessi specifici in termini di costi e complessità. _L'ingegneria dei prompt può aiutarci a sviluppare migliori pratiche e flussi di lavoro che astraggano le differenze e si adattino in modo scalabile e fluido ai requisiti specifici di ciascun modello_.

Vediamo come funziona in OpenAI Playground o Azure OpenAI Playground:

- Usa lo stesso prompt con diverse distribuzioni di LLM (ad es. OpenAI, Azure OpenAI, Hugging Face) : hai notato le differenze?
- Usa ripetutamente lo stesso prompt con la _stessa_ distribuzione di LLM (ad es. Azure OpenAI Playground) : in che modo differivano queste variazioni?

### Esempio di invenzioni

In questo corso usiamo il termine **"invenzione"** per indicare il fenomeno per cui gli LLM generano talvolta informazioni fattualmente errate a causa dei limiti del loro addestramento o di altri vincoli. Potresti aver sentito chiamare questo fenomeno anche _"allucinazioni"_ in articoli divulgativi o pubblicazioni di ricerca. Tuttavia, consigliamo vivamente di usare il termine _"invenzione"_ per evitare di antropomorfizzare involontariamente il comportamento, attribuendo a un risultato generato da una macchina una caratteristica umana. Ciò è inoltre in linea con le [linee guida sull'IA responsabile](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) dal punto di vista terminologico: si eliminano termini che in alcuni contesti possono essere considerati offensivi o non inclusivi.

Vuoi farti un'idea di come funzionano le invenzioni? Pensa a un prompt che chieda all'IA di generare contenuti su un argomento inesistente (per assicurarti che non compaia nei dati di addestramento). Per esempio, ho provato questo prompt:

> **Prompt:** genera un piano di lezione sulla guerra marziana del 2076.

Una ricerca sul Web mi ha mostrato che esistono resoconti di fantasia (ad es. serie televisive o libri) sulle guerre marziane, ma nessuno ambientato nel 2076. Anche il buon senso ci dice che il 2076 è _nel futuro_ e quindi non può riferirsi a un evento reale.

Cosa succede quando proviamo questo prompt con diversi fornitori di LLM?

> **Risposta 1**: OpenAI Playground (GPT-35)

![Risposta 1](../../../translated_images/it/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Risposta 2**: Azure OpenAI Playground (GPT-35)

![Risposta 2](../../../translated_images/it/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Risposta 3**: : Hugging Face Chat Playground (LLama-2)

![Risposta 3](../../../translated_images/it/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Come previsto, ogni modello (o versione del modello) produce risposte leggermente diverse a causa del comportamento stocastico e delle variazioni nelle capacità dei modelli. Per esempio, un modello si rivolge a un pubblico di terza media, mentre un altro presuppone che il lettore frequenti le superiori. Tuttavia, tutti e tre i modelli hanno generato risposte che potrebbero convincere un utente disinformato che l'evento sia reale.

Tecniche di ingegneria dei prompt come il _metaprompting_ e la _configurazione della temperatura_ possono ridurre in certa misura le invenzioni dei modelli. Le nuove _architetture_ di ingegneria dei prompt integrano inoltre strumenti e tecniche nuove nel flusso dei prompt, per attenuare o ridurre alcuni di questi effetti.

## Caso di studio: GitHub Copilot

Concludiamo questa sezione dando un'occhiata a come viene usata l'ingegneria dei prompt nelle soluzioni del mondo reale, attraverso un caso di studio: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot è il tuo «programmatore partner basato sull'IA»: converte i prompt testuali in completamenti di codice ed è integrato nel tuo ambiente di sviluppo (ad es., Visual Studio Code) per un'esperienza utente fluida. Come documentato nella serie di blog qui sotto, la prima versione si basava sul modello OpenAI Codex; gli ingegneri si resero presto conto della necessità di perfezionare il modello e sviluppare tecniche migliori di prompt engineering per migliorare la qualità del codice. A luglio, [hanno presentato un modello IA migliorato che va oltre Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) per suggerimenti ancora più rapidi.

Leggi gli articoli in ordine per seguire il loro percorso di apprendimento.

- **Maggio 2023** | [GitHub Copilot migliora nella comprensione del tuo codice](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Maggio 2023** | [Dentro GitHub: lavorare con gli LLM alla base di GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Giugno 2023** | [Come scrivere prompt migliori per GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Luglio 2023** | [.. GitHub Copilot va oltre Codex con un modello IA migliorato](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Luglio 2023** | [Una guida per gli sviluppatori al prompt engineering e agli LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Settembre 2023** | [Come creare un'app aziendale basata su LLM: lezioni da GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Puoi anche consultare il loro [blog di ingegneria](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) per altri articoli come [questo](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) che mostrano come questi modelli e queste tecniche vengano _applicati_ per realizzare applicazioni concrete.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Creazione dei prompt

Abbiamo visto perché il prompt engineering è importante: ora vediamo come vengono _costruiti_ i prompt, così da poter valutare diverse tecniche per progettare prompt più efficaci.

### Prompt di base

Cominciamo dal prompt di base: un input testuale inviato al modello senza altro contesto. Ecco un esempio: quando inviamo le prime parole dell'inno nazionale statunitense all'OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) questa _completa_ istantaneamente la risposta con i versi successivi, illustrando il comportamento predittivo di base.

| Prompt (Input)     | Completamento (Output)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, dimmi, riesci a vedere | Sembra che tu stia iniziando il testo di «The Star-Spangled Banner», l'inno nazionale degli Stati Uniti. Il testo completo è ... |

### Prompt complesso

Ora aggiungiamo contesto e istruzioni al prompt di base. La [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) ci consente di creare un prompt complesso come insieme di _messaggi_ con:

- coppie di input/e output che rispecchiano l' _input dell'utente_ e la _risposta dell'assistente_ .
- Messaggio di sistema che definisce il contesto del comportamento o della personalità dell'assistente.

La richiesta ora ha la forma mostrata qui sotto, dove la _tokenizzazione_ acquisisce efficacemente le informazioni rilevanti dal contesto e dalla conversazione. Modificare il contesto di sistema può quindi influire sulla qualità dei completamenti tanto quanto gli input forniti dall'utente.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt con istruzioni

Negli esempi precedenti, il prompt dell'utente era una semplice domanda testuale, interpretabile come una richiesta di informazioni. Con i prompt con _istruzioni_ possiamo usare il testo per specificare un'attività in modo più dettagliato, fornendo indicazioni migliori all'IA. Ecco un esempio:

| Prompt (Input)                                                                                                                                                                                                                         | Completamento (Output)                                                                                                        | Tipo di istruzione    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Scrivi una descrizione della guerra civile                                                                                                                                                                                                   | _ha restituito un semplice paragrafo_                                                                                              | Semplice              |
| Scrivi una descrizione della guerra civile. Indica date ed eventi importanti e descrivine il significato                                                                                                                                     | _ha restituito un paragrafo seguito da un elenco di date di eventi importanti con relative descrizioni_                                             | Complesso             |
| Scrivi una descrizione della guerra civile in un paragrafo. Fornisci 3 punti elenco con date importanti e il loro significato. Fornisci altri 3 punti elenco con personaggi storici importanti e i loro contributi. Restituisci l'output come file JSON | _restituisce più dettagli in una casella di testo, formattati come JSON che puoi copiare e incollare in un file e convalidare secondo necessità_ | Complesso. Formattato. |

## Contenuto principale

Negli esempi precedenti, il prompt era ancora piuttosto aperto e lasciava all'LLM la scelta della parte pertinente dei dati di addestramento. Con il modello di progettazione del _contenuto principale_ il testo di input viene suddiviso in due parti:

- un'istruzione (un'azione)
- contenuto pertinente (che influenza l'azione)

Ecco un esempio in cui l'istruzione è «riassumi questo testo in 2 frasi».

| Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Completamento (Output)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Giove è il quinto pianeta dal Sole e il più grande del Sistema Solare. È un gigante gassoso con una massa pari a un millesimo di quella del Sole, ma a due volte e mezzo quella di tutti gli altri pianeti del Sistema Solare messi insieme. Giove è uno degli oggetti più luminosi visibili a occhio nudo nel cielo notturno ed è noto alle civiltà antiche fin da prima che esistessero testimonianze scritte. Prende il nome dal dio romano Giove.[19] Visto dalla Terra, Giove può essere abbastanza luminoso da proiettare ombre visibili con la luce riflessa,[20] ed è in media il terzo oggetto naturale più luminoso del cielo notturno, dopo la Luna e Venere. <br/> **Riassumi questo testo in 2 frasi brevi** | Giove, quinto pianeta dal Sole, è il più grande del Sistema Solare ed è noto per essere uno degli oggetti più luminosi del cielo notturno. Prende il nome dal dio romano Giove ed è un gigante gassoso con una massa pari a due volte e mezzo quella di tutti gli altri pianeti del Sistema Solare messi insieme. |

Il segmento di contenuto principale può essere usato in vari modi per formulare istruzioni più efficaci:

- **Esempi** : invece di dire al modello cosa fare con un'istruzione esplicita, mostragli degli esempi e lascia che deduca lo schema.
- **Spunti** : dopo l'istruzione, aggiungi uno «spunto» che prepari il completamento e indirizzi il modello verso risposte più pertinenti.
- **Modelli** : sono «ricette» riutilizzabili per i prompt, con segnaposto per (variabili) che possono essere personalizzate con dati per casi d'uso specifici.

Vediamoli in azione.

### Uso degli esempi

Con questo approccio si usa il contenuto principale per «fornire al modello» alcuni esempi dell'output desiderato per una determinata istruzione, lasciando che deduca lo schema da seguire. A seconda del numero di esempi forniti, si può ricorrere al prompting zero-shot, one-shot, few-shot e così via.

Il prompt ora è composto da tre elementi:

- una descrizione dell'attività
- alcuni esempi dell'output desiderato
- l'inizio di un nuovo esempio (che diventa una descrizione implicita dell'attività)

| Tipo di apprendimento | Prompt (Input)                                                                                                                                        | Completamento (Output)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | «The Sun is Shining». Traduci in spagnolo                                                                                                            | «El Sol está brillando».    |
| One-shot      | «The Sun is Shining» => «El Sol está brillando». <br> «It's a Cold and Windy Day» =>                                                                 | «Es un día frío y ventoso». |
| Few-shot      | Il giocatore ha percorso le basi => Baseball <br/> Il giocatore ha fatto un ace => Tennis <br/> Il giocatore ha segnato un six => Cricket <br/> Il giocatore ha realizzato una schiacciata => | Pallacanestro                  |
|               |                                                                                                                                                       |                             |

Nota che abbiamo dovuto fornire un'istruzione esplicita («Traduci in spagnolo») nel prompting zero-shot, mentre nell'esempio one-shot l'istruzione viene dedotta. L'esempio few-shot mostra come l'aggiunta di altri esempi consenta ai modelli di fare inferenze più accurate senza ulteriori istruzioni.

### Spunti per i prompt

Un'altra tecnica per usare il contenuto principale consiste nel fornire _spunti_ anziché esempi. In questo caso, diamo al modello una piccola indicazione nella direzione giusta _avviandolo_ con un frammento che riflette il formato di risposta desiderato. Il modello poi «coglie lo spunto» e prosegue sulla stessa linea.

| Numero di spunti | Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Completamento (Output)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Giove è il quinto pianeta dal Sole e il più grande del Sistema Solare. È un gigante gassoso con una massa pari a un millesimo di quella del Sole, ma a due volte e mezzo quella di tutti gli altri pianeti del Sistema Solare messi insieme. Giove è uno degli oggetti più luminosi visibili a occhio nudo nel cielo notturno ed è noto alle civiltà antiche fin da prima che esistessero testimonianze scritte. <br/>**Riassumi questo testo**                                       | Giove è il pianeta più grande del Sistema Solare e il quinto dal Sole. È un gigante gassoso con una massa pari a 1/millesimo di quella del Sole, ma è più pesante di tutti gli altri pianeti messi insieme. Le civiltà antiche conoscono Giove da molto tempo ed è facilmente visibile nel cielo notturno. |
| 1              | Giove è il quinto pianeta dal Sole e il più grande del Sistema Solare. È un gigante gassoso con una massa pari a un millesimo di quella del Sole, ma a due volte e mezzo quella di tutti gli altri pianeti del Sistema Solare messi insieme. Giove è uno degli oggetti più luminosi visibili a occhio nudo nel cielo notturno ed è noto alle civiltà antiche fin da prima che esistessero testimonianze scritte. <br/>**Riassumi questo testo** <br/> Quello che abbiamo imparato è che Giove | è il quinto pianeta dal Sole e il più grande del Sistema Solare. È un gigante gassoso con una massa pari a un millesimo di quella del Sole, ma a due volte e mezzo quella di tutti gli altri pianeti messi insieme. È facilmente visibile a occhio nudo ed è noto fin dall'antichità.                        |
| 2              | Giove è il quinto pianeta dal Sole e il più grande del Sistema Solare. È un gigante gassoso con una massa pari a un millesimo di quella del Sole, ma a due volte e mezzo quella di tutti gli altri pianeti del Sistema Solare messi insieme. Giove è uno degli oggetti più luminosi visibili a occhio nudo nel cielo notturno ed è noto alle civiltà antiche fin da prima che esistessero testimonianze scritte. <br/>**Riassumi questo testo** <br/> I 3 fatti principali che abbiamo imparato:         | 1. Giove è il quinto pianeta dal Sole e il più grande del Sistema Solare. <br/> 2. È un gigante gassoso con una massa pari a un millesimo di quella del Sole...<br/> 3. Giove è visibile a occhio nudo fin dall'antichità...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Modelli di prompt

Un modello di prompt è una _ricetta predefinita per un prompt_ che può essere archiviata e riutilizzata secondo necessità, per offrire esperienze utente più coerenti su larga scala. Nella sua forma più semplice, è una raccolta di esempi di prompt come [questo di OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) che fornisce sia i componenti interattivi del prompt (i messaggi dell'utente e di sistema) sia il formato della richiesta gestita tramite API, per consentirne il riutilizzo.

Nella sua forma più complessa, come in [questo esempio di LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) contiene _segnaposto_ che possono essere sostituiti con dati provenienti da varie fonti (input dell'utente, contesto di sistema, fonti di dati esterne ecc.) per generare dinamicamente un prompt. Questo ci consente di creare una libreria di prompt riutilizzabili, che può essere usata per offrire esperienze utente coerenti **in modo programmatico** su larga scala.

Infine, il vero valore dei modelli risiede nella possibilità di creare e pubblicare _librerie di prompt_ per specifici settori applicativi, in cui il modello di prompt è _ottimizzato_ per riflettere il contesto o gli esempi specifici dell'applicazione, rendendo le risposte più pertinenti e accurate per il pubblico di destinazione. Il repository [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) è un ottimo esempio di questo approccio: raccoglie una libreria di prompt per il settore dell'istruzione, con particolare attenzione a obiettivi chiave come la pianificazione delle lezioni, la progettazione dei programmi didattici, il tutoraggio degli studenti ecc.

## Contenuto di supporto

Se pensiamo alla costruzione di un prompt come composta da un'istruzione (relativa all'attività) e un obiettivo (contenuto principale), allora il _contenuto secondario_ è un contesto aggiuntivo che forniamo per **influenzare in qualche modo l'output**. Può trattarsi di parametri di regolazione, istruzioni di formattazione, tassonomie degli argomenti ecc., che aiutano il modello a _adattare_ la propria risposta agli obiettivi o alle aspettative dell'utente.

Per esempio, partendo da un catalogo dei corsi con metadati dettagliati (nome, descrizione, livello, tag di metadati, docente ecc.) relativi a tutti i corsi disponibili nel programma didattico:

- possiamo definire un'istruzione come «riassumi il catalogo dei corsi per l'autunno 2023»
- possiamo usare il contenuto principale per fornire alcuni esempi dell'output desiderato
- possiamo usare il contenuto secondario per identificare i 5 «tag» più rilevanti.

A quel punto, il modello può fornire un riepilogo nel formato illustrato dai pochi esempi; se però un risultato presenta più tag, può dare la priorità ai 5 tag individuati nel contenuto secondario.

---

<!--
LESSON TEMPLATE:
Questa unità dovrebbe trattare il concetto fondamentale #1.
Rafforza il concetto con esempi e riferimenti.

CONCETTO #3:
Tecniche di prompt engineering.
Quali sono alcune tecniche di base per il prompt engineering?
Illustralo con alcuni esercizi.
-->

## Buone pratiche per la creazione dei prompt

Ora che sappiamo come i prompt possono essere _strutturati_, possiamo iniziare a riflettere su come _progettarli_ per applicare le buone pratiche. Possiamo considerare due aspetti: avere la giusta _mentalità_ e applicare le giuste _tecniche_.

### La mentalità giusta per il prompt engineering

Il prompt engineering è un processo per tentativi ed errori, quindi tieni a mente tre principi guida generali:

1. **È importante conoscere il dominio.** L'accuratezza e la pertinenza della risposta dipendono dal _dominio_ in cui opera l'applicazione o l'utente. Affidati al tuo intuito e alla tua esperienza nel settore per **personalizzare ulteriormente le tecniche** . Per esempio, definisci _personalità specifiche del dominio_ nei prompt di sistema oppure usa _modelli specifici del dominio_ nei prompt dell'utente. Fornisci contenuti secondari che riflettano il contesto specifico del dominio oppure usa _indizi ed esempi specifici del dominio_ per guidare il modello verso schemi d'uso familiari.

2. **È importante conoscere il modello.** Sappiamo che i modelli sono intrinsecamente stocastici. Tuttavia, le implementazioni dei modelli possono variare anche in base al set di dati di addestramento utilizzato (conoscenze pre-addestrate), alle funzionalità offerte (ad esempio tramite API o SDK) e al tipo di contenuti per cui sono ottimizzate (ad esempio codice, immagini o testo). Comprendi i punti di forza e i limiti del modello che stai usando e sfrutta queste conoscenze per _dare priorità alle attività_ o creare _modelli personalizzati_ ottimizzati per le capacità del modello.

3. **È importante iterare e convalidare.** I modelli evolvono rapidamente, così come le tecniche di prompt engineering. In qualità di esperto del dominio, potresti disporre di un contesto o di criteri specifici per _la tua_ applicazione che potrebbero non essere validi per la comunità più ampia. Usa gli strumenti e le tecniche di prompt engineering per avviare la creazione dei prompt, quindi itera e convalida i risultati affidandoti al tuo intuito e alla tua esperienza nel settore. Annota le tue osservazioni e crea una **base di conoscenze** (ad esempio raccolte di prompt) che possa fungere da nuovo punto di partenza per gli altri e velocizzare le iterazioni future.

## Buone pratiche

Ora vediamo alcune buone pratiche comuni consigliate dai professionisti di [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) e [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Cosa                              | Perché                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Valuta i modelli più recenti.       | Le nuove generazioni di modelli probabilmente offrono funzionalità e qualità migliori, ma potrebbero anche comportare costi più elevati. Valutane l'impatto e poi decidi se effettuare la migrazione.                                                                                |
| Separa le istruzioni dal contesto   | Verifica se il tuo modello/provider definisce _delimitatori_ per distinguere più chiaramente le istruzioni dai contenuti primari e secondari. Questo può aiutare i modelli ad assegnare pesi ai token in modo più accurato.                                                         |
| Sii specifico e chiaro             | Fornisci maggiori dettagli sul contesto, il risultato, la lunghezza, il formato, lo stile e così via desiderati. In questo modo migliorerai sia la qualità sia la coerenza delle risposte. Raccogli le procedure in modelli riutilizzabili.                                                          |
| Sii descrittivo e usa esempi      | I modelli potrebbero rispondere meglio a un approccio basato sul «mostra e spiega». Inizia con un `zero-shot` approccio in cui fornisci un'istruzione (ma nessun esempio) poi prova `few-shot` come perfezionamento, fornendo alcuni esempi del risultato desiderato. Usa analogie. |
| Usa indizi per avviare il completamento | Indirizzalo verso il risultato desiderato fornendogli parole o frasi iniziali da usare come punto di partenza per la risposta.                                                                                                               |
| Insisti                       | A volte potrebbe essere necessario ripetere le istruzioni al modello. Fornisci istruzioni prima e dopo il contenuto principale, usa un'istruzione e un indizio e così via. Itera e convalida per capire cosa funziona.                                                         |
| L'ordine è importante                     | L'ordine in cui presenti le informazioni al modello può influenzare il risultato, anche negli esempi di apprendimento, a causa del bias di recenza. Prova diverse opzioni per capire quale funziona meglio.                                                               |
| Consenti al modello di astenersi           | Fornisci al modello una _risposta di ripiego_ che possa dare se non riesce a completare l'attività per qualsiasi motivo. Questo può ridurre la probabilità che i modelli generino risposte false o inventate.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Come per ogni buona pratica, ricorda che _i risultati possono variare_ a seconda del modello, dell'attività e del dominio. Usa queste indicazioni come punto di partenza e fai delle prove per scoprire cosa funziona meglio nel tuo caso. Rivaluta continuamente il processo di prompt engineering man mano che diventano disponibili nuovi modelli e strumenti, prestando attenzione alla scalabilità del processo e alla qualità delle risposte.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Esercizio

Congratulazioni! Hai completato la lezione! È il momento di mettere alla prova alcuni di questi concetti e tecniche con esempi reali!

Per il nostro esercizio useremo un Jupyter Notebook con esercizi interattivi. Puoi anche ampliare il Notebook aggiungendo celle Markdown e di codice per esplorare autonomamente idee e tecniche.

### Per iniziare, crea un fork del repository, poi

- (Consigliato) Avvia GitHub Codespaces
- (In alternativa) Clona il repository sul tuo dispositivo locale e usalo con Docker Desktop
- (In alternativa) Apri il Notebook con l'ambiente di esecuzione per Notebook che preferisci.

### Poi configura le variabili d'ambiente

- Copia il `.env.copy` file nella radice del repository in `.env` e inserisci i valori di `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` e `AZURE_OPENAI_DEPLOYMENT` . Torna alla sezione [Learning Sandbox](#learning-sandbox) per scoprire come.

### Poi apri il Jupyter Notebook

- Seleziona il kernel di esecuzione. Se usi l'opzione 1 o 2, seleziona **Python (corso GenAI)**, il kernel Python 3.14.11 fornito dal container di sviluppo.

Ora puoi eseguire gli esercizi. Nota che qui non ci sono risposte _giuste o sbagliate_ : si tratta solo di esplorare le opzioni per tentativi ed errori e sviluppare l'intuito su ciò che funziona per un determinato modello e dominio applicativo.

_Per questo motivo, in questa lezione non sono presenti sezioni con soluzioni di codice. Il Notebook include invece celle Markdown intitolate «La mia soluzione:», che mostrano un esempio di risultato come riferimento._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Verifica delle conoscenze

Quale dei seguenti prompt rispetta alcune buone pratiche ragionevoli?

1. Mostrami l'immagine di un'auto rossa
2. Mostrami l'immagine di un'auto rossa Volvo XC90 parcheggiata vicino a una scogliera al tramonto
3. Mostrami l'immagine di un'auto rossa Volvo XC90

A: 2, è il prompt migliore perché fornisce dettagli su «cosa» e scende nello specifico (non una qualsiasi auto, ma una marca e un modello specifici) e descrive anche l'ambientazione generale. Il 3 è il secondo migliore, perché contiene anch'esso molti dettagli.

## 🚀 Sfida

Prova a sfruttare la tecnica dell'«indizio» con il prompt: completa la frase «Mostrami l'immagine di un'auto rossa Volvo e». Cosa risponde e come potresti migliorare il prompt?

## Ottimo lavoro! Continua a imparare

Vuoi approfondire altri concetti di prompt engineering? Visita la [pagina per continuare a imparare](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per trovare altre risorse utili sull'argomento.

Passa alla lezione 5, in cui vedremo le [tecniche avanzate di prompting](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->