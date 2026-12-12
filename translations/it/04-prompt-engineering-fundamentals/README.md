# Fondamenti di prompt engineering

[![Fondamenti di prompt engineering](../../../translated_images/it/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introduzione
Questo modulo tratta i concetti e le tecniche essenziali per creare prompt efficaci per i modelli di IA generativa. Anche il modo in cui si scrive il prompt per un LLM è importante. Un prompt formulato con cura può produrre una risposta di qualità migliore. Ma cosa significano esattamente termini come _prompt_ e _prompt engineering_ ? E come posso migliorare l’input del prompt _input_ che invio all’LLM? Sono queste le domande a cui cercheremo di rispondere in questo capitolo e nel prossimo.

_L’IA generativa_ è in grado di creare nuovi contenuti (ad es. testo, immagini, audio, codice ecc.) in risposta alle richieste degli utenti. Ci riesce grazie ai _modelli linguistici di grandi dimensioni_ come la serie GPT di OpenAI («Generative Pre-trained Transformer») addestrati all’uso del linguaggio naturale e del codice.

Oggi gli utenti possono interagire con questi modelli usando modalità familiari come la chat, senza bisogno di competenze tecniche o formazione. I modelli sono _basati su prompt_ : gli utenti inviano un input testuale (prompt) e ricevono in risposta l’output dell’IA (completamento). Possono poi «chattare con l’IA» in modo iterativo, attraverso conversazioni con più turni, perfezionando il prompt finché la risposta non corrisponde alle loro aspettative.

I «prompt» diventano così la principale _interfaccia di programmazione_ per le app di IA generativa: indicano ai modelli cosa fare e influenzano la qualità delle risposte ottenute. Il «prompt engineering» è un campo di studio in rapida crescita che si concentra sulla _progettazione e ottimizzazione_ dei prompt, per fornire risposte coerenti e di qualità su larga scala.

## Obiettivi di apprendimento

In questa lezione scopriremo cos’è il prompt engineering, perché è importante e come formulare prompt più efficaci in base a un determinato modello e all’obiettivo dell’applicazione. Approfondiremo i concetti fondamentali e le migliori pratiche del prompt engineering e conosceremo un ambiente interattivo «sandbox» basato su Jupyter Notebooks, in cui vedremo questi concetti applicati a esempi concreti.

Al termine di questa lezione saremo in grado di:

1. Spiegare cos’è il prompt engineering e perché è importante.
2. Descrivere i componenti di un prompt e il loro utilizzo.
3. Apprendere le migliori pratiche e le tecniche di prompt engineering.
4. Applicare le tecniche apprese a esempi concreti, usando un endpoint OpenAI.

## Termini chiave

Prompt engineering: pratica che consiste nel progettare e perfezionare gli input per guidare i modelli di IA verso la produzione degli output desiderati.
Tokenizzazione: processo di conversione del testo in unità più piccole, chiamate token, che un modello può comprendere ed elaborare.
LLM ottimizzati con istruzioni: modelli linguistici di grandi dimensioni (LLM) ottimizzati ulteriormente con istruzioni specifiche per migliorare l’accuratezza e la pertinenza delle risposte.

## Sandbox di apprendimento

Attualmente il prompt engineering è più un’arte che una scienza. Il modo migliore per sviluppare l’intuito in questo ambito è _fare più pratica_ e adottare un approccio per tentativi, che combini la competenza nel dominio applicativo con le tecniche consigliate e le ottimizzazioni specifiche per il modello.

Il Jupyter Notebook che accompagna questa lezione offre un ambiente _sandbox_ in cui puoi mettere in pratica ciò che impari, man mano che procedi oppure come parte della sfida di programmazione finale. Per svolgere gli esercizi, ti serviranno:

1. **Una chiave API di Azure OpenAI** : l’endpoint del servizio per un LLM distribuito.
2. **Un ambiente runtime Python** in cui eseguire il Notebook.
3. **Variabili d’ambiente locali** - _completa subito i passaggi di [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) per prepararti_.

Il notebook include _esercizi iniziali_ , ma ti invitiamo ad aggiungere i tuoi _Markdown_ (descrittivi) e _di codice_ (richieste di prompt) per provare altri esempi o idee e sviluppare l’intuito per la progettazione dei prompt.

## Guida illustrata

Vuoi avere una visione d’insieme degli argomenti trattati in questa lezione prima di iniziare? Dai un’occhiata a questa guida illustrata, che offre una panoramica dei temi principali e dei punti chiave su cui riflettere per ciascuno. Il percorso della lezione ti accompagna dai concetti fondamentali e dalle relative sfide fino alle tecniche di prompt engineering e alle migliori pratiche per affrontarle. Nota che la sezione «Tecniche avanzate» di questa guida fa riferimento ai contenuti trattati nel _prossimo_ capitolo di questo programma.

![Guida illustrata al prompt engineering](../../../translated_images/it/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## La nostra startup

Ora vediamo come _questo argomento_ si collega alla missione della nostra startup: [portare l’innovazione dell’IA nel mondo dell’istruzione](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Vogliamo creare applicazioni basate sull’IA per un _apprendimento personalizzato_ : pensiamo quindi a come i diversi utenti della nostra applicazione potrebbero «progettare» i prompt:

- **Gli amministratori** potrebbero chiedere all’IA di _analizzare i dati dei programmi didattici per individuare lacune nei contenuti_. L’IA può riassumere i risultati o visualizzarli con il codice.
- **Gli educatori** potrebbero chiedere all’IA di _generare un piano di lezione per un pubblico e un argomento specifici_. L’IA può elaborare il piano personalizzato in un formato specificato.
- **Gli studenti** potrebbero chiedere all’IA di _aiutarli a studiare una materia difficile_. L’IA può ora guidare gli studenti con lezioni, suggerimenti ed esempi adatti al loro livello.

Questo è solo l’inizio. Dai un’occhiata a [Prompt per l’istruzione](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) , una raccolta open source di prompt curata da esperti del settore, per farti un’idea più ampia delle possibilità! _Prova alcuni di questi prompt nella sandbox o usa OpenAI Playground per vedere cosa succede!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Cos’è il prompt engineering?

Abbiamo iniziato questa lezione definendo il **prompt engineering** come il processo di _progettazione e ottimizzazione_ di input testuali (prompt) per fornire risposte coerenti e di qualità (completamenti) in base a uno specifico obiettivo applicativo e a un determinato modello. Possiamo considerarlo un processo in due fasi:

- _progettare_ il prompt iniziale per un determinato modello e obiettivo
- _perfezionare_ il prompt in modo iterativo per migliorare la qualità della risposta

Si tratta necessariamente di un processo per tentativi, che richiede intuito e impegno da parte dell’utente per ottenere risultati ottimali. Perché è importante? Per rispondere, dobbiamo prima comprendere tre concetti:

- _Tokenizzazione_ = come il modello «vede» il prompt
- _LLM di base_ = come il modello fondamentale «elabora» un prompt
- _LLM ottimizzati con istruzioni_ = come il modello può ora riconoscere le «attività»

### Tokenizzazione

Un LLM vede i prompt come una _sequenza di token_ in cui modelli diversi (o versioni diverse dello stesso modello) possono tokenizzare lo stesso prompt in modi diversi. Poiché gli LLM vengono addestrati sui token (e non sul testo grezzo), il modo in cui i prompt vengono tokenizzati influisce direttamente sulla qualità della risposta generata.

Per farti un’idea di come funziona la tokenizzazione, prova strumenti come [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) mostrato qui sotto. Inserisci il tuo prompt e osserva come viene convertito in token, prestando attenzione alla gestione degli spazi e dei segni di punteggiatura. Nota che questo esempio mostra un LLM meno recente (GPT-3) : provando con un modello più recente potresti ottenere un risultato diverso.

![Tokenizzazione](../../../translated_images/it/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Concetto: modelli fondamentali

Una volta tokenizzato un prompt, la funzione principale dell’ [«LLM di base»](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (o modello fondamentale) è prevedere il token successivo della sequenza. Poiché gli LLM sono addestrati su enormi insiemi di dati testuali, hanno un’ottima percezione delle relazioni statistiche tra i token e possono fare previsioni con una certa sicurezza. Tieni presente che non comprendono il _significato_ delle parole del prompt o dei token: vedono soltanto uno schema che possono «completare» con la previsione successiva. Possono continuare a prevedere la sequenza finché non vengono fermati dall’utente o da una condizione predefinita.

Vuoi vedere come funziona il completamento basato su prompt? Inserisci il prompt qui sopra nel [playground di Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) con le impostazioni predefinite. Il sistema è configurato per trattare i prompt come richieste di informazioni, quindi dovresti ottenere un completamento coerente con questo contesto.

Ma cosa succede se l’utente vuole ottenere qualcosa di specifico, che soddisfi determinati criteri o obiettivi? È qui che entrano in gioco gli LLM _ottimizzati con istruzioni_ .

![Completamento di chat con LLM di base](../../../translated_images/it/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Concetto: LLM ottimizzati con istruzioni

Un [LLM ottimizzato con istruzioni](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) parte dal modello fondamentale e lo ottimizza ulteriormente con esempi o coppie di input e/output (ad es. «messaggi» con più turni) che possono contenere istruzioni chiare, che la risposta generata dall’IA cerca di seguire.

A questo scopo si usano tecniche come il Reinforcement Learning with Human Feedback (RLHF) che permettono di addestrare il modello a _seguire le istruzioni_ e _imparare dal feedback_ così da generare risposte più adatte alle applicazioni pratiche e più pertinenti agli obiettivi degli utenti.

Proviamo: riprendi il prompt qui sopra, ma modifica il _messaggio di sistema_ per fornire il seguente contesto sotto forma di istruzione:

> _Riassumi i contenuti che ti vengono forniti per uno studente di seconda elementare. Limita il risultato a un paragrafo con 3-5 punti elenco._

Noti che il risultato è ora calibrato sull’obiettivo e sul formato desiderati? Un educatore può usare direttamente questa risposta nelle diapositive per la classe.

![Completamento di chat con LLM ottimizzato con istruzioni](../../../translated_images/it/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Perché ci serve il prompt engineering?

Ora che sappiamo come vengono elaborati i prompt dagli LLM, vediamo _perché_ ci serve il prompt engineering. Il motivo è che gli LLM attuali presentano diverse sfide, che rendono più difficile ottenere _completamenti affidabili e coerenti_ senza dedicare impegno alla formulazione e all’ottimizzazione dei prompt. Per esempio:

1. **Le risposte dei modelli sono stocastiche.** Lo _stesso prompt_ probabilmente produrrà risposte diverse con modelli o versioni di modello diversi. E potrebbe persino dare risultati diversi con lo _stesso modello_ in momenti diversi. _Le tecniche di prompt engineering possono aiutarci a ridurre queste variazioni, fornendo vincoli più efficaci_.

1. **I modelli possono inventare risposte.** I modelli vengono preaddestrati su insiemi di dati _ampi ma finiti_ , quindi non conoscono i concetti che esulano dall’ambito dell’addestramento. Di conseguenza, possono generare completamenti inaccurati, inventati o in diretta contraddizione con fatti noti. _Le tecniche di prompt engineering aiutano gli utenti a individuare e mitigare queste invenzioni, ad esempio chiedendo all’IA di fornire citazioni o ragionamenti_.

1. **Le capacità dei modelli variano.** I modelli o le generazioni più recenti offrono capacità più ampie, ma presentano anche peculiarità e compromessi specifici in termini di costi e complessità. _Il prompt engineering può aiutarci a sviluppare best practice e flussi di lavoro che astraggono le differenze e si adattano ai requisiti specifici dei modelli in modo scalabile e fluido_.

Vediamo come funziona in OpenAI Playground o Azure OpenAI Playground:

- Usa lo stesso prompt con distribuzioni LLM diverse (ad es. OpenAI, Azure OpenAI, Hugging Face) : hai notato le differenze?
- Usa ripetutamente lo stesso prompt con la _stessa_ distribuzione LLM (ad es. Azure OpenAI Playground) : in che modo differivano i risultati?

### Esempio di invenzioni

In questo corso usiamo il termine **"invenzione"** per descrivere il fenomeno per cui gli LLM a volte generano informazioni fattualmente errate a causa dei limiti dell’addestramento o di altri vincoli. Potresti aver sentito chiamare questo fenomeno anche _"allucinazioni"_ in articoli divulgativi o pubblicazioni di ricerca. Tuttavia, consigliamo vivamente di usare il termine _"invenzione"_ per evitare di antropomorfizzare involontariamente questo comportamento, attribuendo a un esito prodotto da una macchina una caratteristica umana. Inoltre, questa scelta è in linea con le [linee guida per un’IA responsabile](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) sotto il profilo terminologico, evitando termini che in alcuni contesti potrebbero essere considerati offensivi o non inclusivi.

Vuoi capire come funzionano le invenzioni? Pensa a un prompt che chieda all’IA di generare contenuti su un argomento inesistente (per assicurarti che non sia presente nei dati di addestramento). Per esempio, ho provato questo prompt:

> **Prompt:** genera un piano di lezione sulla guerra marziana del 2076.

Una ricerca sul web ha mostrato che esistono racconti di fantasia (ad es. serie televisive o libri) sulle guerre marziane, ma nessuno ambientato nel 2076. Inoltre, è evidente che il 2076 è _nel futuro_ e quindi non può essere associato a un evento reale.

Cosa succede, allora, quando eseguiamo questo prompt con diversi fornitori di LLM?

> **Risposta 1**: OpenAI Playground (GPT-35)

![Risposta 1](../../../translated_images/it/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Risposta 2**: Azure OpenAI Playground (GPT-35)

![Risposta 2](../../../translated_images/it/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Risposta 3**: : Hugging Face Chat Playground (LLama-2)

![Risposta 3](../../../translated_images/it/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Come previsto, ogni modello (o versione del modello) produce risposte leggermente diverse a causa del comportamento stocastico e delle differenze nelle capacità dei modelli. Per esempio, un modello si rivolge a un pubblico di terza media, mentre un altro presume che si tratti di studenti delle superiori. Eppure, tutti e tre i modelli hanno generato risposte che potrebbero convincere un utente non informato che l’evento sia reale.

Tecniche di prompt engineering come il _metaprompting_ e la _configurazione della temperatura_ possono ridurre in parte le invenzioni dei modelli. Le nuove _architetture_ di prompt engineering integrano inoltre nuovi strumenti e tecniche nel flusso dei prompt, per mitigare o ridurre alcuni di questi effetti.

## Caso di studio: GitHub Copilot

Concludiamo questa sezione facendoci un'idea di come l'ingegneria dei prompt venga utilizzata nelle soluzioni del mondo reale, esaminando un caso di studio: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot è il tuo «programmatore in coppia basato sull'IA»: converte i prompt testuali in completamenti di codice ed è integrato nel tuo ambiente di sviluppo (ad es., Visual Studio Code) per un'esperienza utente fluida. Come documentato nella serie di articoli qui sotto, la versione iniziale era basata sul modello OpenAI Codex: gli ingegneri si sono subito resi conto della necessità di perfezionare il modello e sviluppare tecniche migliori di ingegneria dei prompt, per migliorare la qualità del codice. A luglio, hanno [presentato un modello di IA migliorato che va oltre Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) per suggerimenti ancora più rapidi.

Leggi gli articoli in ordine per seguire il loro percorso di apprendimento.

- **Maggio 2023** | [GitHub Copilot migliora nella comprensione del codice](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Maggio 2023** | [Dentro GitHub: lavorare con gli LLM alla base di GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Giugno 2023** | [Come scrivere prompt migliori per GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Luglio 2023** | [.. GitHub Copilot va oltre Codex con un modello di IA migliorato](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Luglio 2023** | [Guida per sviluppatori all'ingegneria dei prompt e agli LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Settembre 2023** | [Come creare un'app aziendale basata su LLM: lezioni da GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Puoi anche consultare il loro [blog di ingegneria](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) per altri articoli come [questo](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) che mostra come questi modelli e queste tecniche vengano _applicati_ per realizzare applicazioni del mondo reale.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Costruzione dei prompt

Abbiamo visto perché l'ingegneria dei prompt è importante; ora vediamo come vengono _costruiti_ i prompt, così da poter valutare diverse tecniche per progettare prompt più efficaci.

### Prompt di base

Iniziamo con il prompt di base: un testo inviato al modello senza altro contesto. Ecco un esempio: quando inviamo le prime parole dell'inno nazionale degli Stati Uniti all'API OpenAI [Completion](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) completa immediatamente _il testo_ con i versi successivi, illustrando il comportamento di base della previsione.

| Prompt (Input)     | Completamento (Output)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, dimmi, riesci a vedere | Sembra che tu stia iniziando il testo di «The Star-Spangled Banner», l'inno nazionale degli Stati Uniti. Il testo completo è ... |

### Prompt complesso

Ora aggiungiamo contesto e istruzioni a quel prompt di base. L'API [Chat Completion](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) ci permette di costruire un prompt complesso come insieme di _messaggi_ con:

- coppie di/input e output che rispecchiano _l'input_ dell'utente e la _risposta dell'assistente._ risposta.
- Un messaggio di sistema che definisce il contesto del comportamento o della personalità dell'assistente.

La richiesta assume ora la forma riportata di seguito, in cui la _tokenizzazione_ cattura efficacemente le informazioni rilevanti dal contesto e dalla conversazione. Modificare il contesto di sistema può quindi avere un impatto sulla qualità dei completamenti tanto quanto gli input forniti dall'utente.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt con istruzioni

Negli esempi precedenti, il prompt dell'utente era una semplice query testuale interpretabile come una richiesta di informazioni. Con i prompt con _istruzioni_ possiamo usare quel testo per specificare un'attività in modo più dettagliato, fornendo indicazioni migliori all'IA. Ecco un esempio:

| Prompt (Input)                                                                                                                                                                                                                         | Completamento (Output)                                                                                                        | Tipo di istruzione    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Scrivi una descrizione della guerra civile                                                                                                                                                                                                   | _ha restituito un semplice paragrafo_                                                                                              | Semplice              |
| Scrivi una descrizione della guerra civile. Indica le date e gli eventi principali e descrivine l'importanza                                                                                                                                     | _ha restituito un paragrafo seguito da un elenco delle date degli eventi principali con le relative descrizioni_                                             | Complesso             |
| Scrivi una descrizione della guerra civile in un paragrafo. Fornisci 3 punti elenco con le date principali e la loro importanza. Fornisci altri 3 punti elenco con i personaggi storici principali e il loro contributo. Restituisci l'output come file JSON | _restituisce informazioni più dettagliate in una casella di testo, formattate come JSON, che puoi copiare e incollare in un file e convalidare secondo necessità_ | Complesso. Formattato. |

## Contenuto principale

Negli esempi precedenti, il prompt era ancora piuttosto aperto, lasciando che l'LLM decidesse quale parte dei dati di addestramento fosse rilevante. Con il modello di progettazione del _contenuto principale_ il testo di input viene diviso in due parti:

- un'istruzione (un'azione)
- contenuto rilevante (che influenza l'azione)

Ecco un esempio in cui l'istruzione è «riassumi questo in 2 frasi».

| Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Completamento (Output)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Giove è il quinto pianeta dal Sole e il più grande del Sistema solare. È un gigante gassoso con una massa pari a un millesimo di quella del Sole, ma due volte e mezzo superiore a quella di tutti gli altri pianeti del Sistema solare messi insieme. Giove è uno degli oggetti più luminosi visibili a occhio nudo nel cielo notturno ed è noto alle civiltà antiche sin da prima dell'inizio della storia documentata.[19] Se osservato dalla Terra, Giove può essere abbastanza luminoso da proiettare ombre visibili con la luce riflessa,[20] ed è in media il terzo oggetto naturale più luminoso nel cielo notturno, dopo la Luna e Venere. <br/> **Riassumi in 2 frasi brevi** | Giove, il quinto pianeta dal Sole, è il più grande del Sistema solare ed è noto per essere uno degli oggetti più luminosi del cielo notturno. Il suo nome deriva dal dio romano Giove; è un gigante gassoso con una massa due volte e mezzo superiore a quella di tutti gli altri pianeti del Sistema solare messi insieme. |

Il segmento del contenuto principale può essere utilizzato in vari modi per formulare istruzioni più efficaci:

- **Esempi** - invece di dire esplicitamente al modello cosa fare, forniscigli esempi e lascia che deduca lo schema.
- **Spunti** - dopo l'istruzione, aggiungi uno «spunto» che prepari il completamento e orienti il modello verso risposte più pertinenti.
- **Modelli** - sono «ricette» riutilizzabili per i prompt, con segnaposto (variabili) che possono essere personalizzate con dati per casi d'uso specifici.

Vediamoli in azione.

### Uso di esempi

Questo approccio consiste nell'usare il contenuto principale per «fornire al modello» alcuni esempi dell'output desiderato per una determinata istruzione e lasciare che deduca lo schema da seguire. A seconda del numero di esempi forniti, si può ricorrere a prompt zero-shot, one-shot, few-shot e così via.

Il prompt è ora composto da tre elementi:

- Una descrizione dell'attività
- Alcuni esempi dell'output desiderato
- L'inizio di un nuovo esempio (che diventa una descrizione implicita dell'attività)

| Tipo di apprendimento | Prompt (Input)                                                                                                                                        | Completamento (Output)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | «The Sun is Shining». Traduci in spagnolo                                                                                                            | «El Sol está brillando».    |
| One-shot      | «The Sun is Shining» => «El Sol está brillando». <br> «It's a Cold and Windy Day» =>                                                                 | «Es un día frío y ventoso». |
| Few-shot      | Il giocatore ha fatto il giro delle basi => Baseball <br/> Il giocatore ha fatto un ace => Tennis <br/> Il giocatore ha segnato un six => Cricket <br/> Il giocatore ha fatto una schiacciata => | Pallacanestro                  |
|               |                                                                                                                                                       |                             |

Nota che nel prompt zero-shot abbiamo dovuto fornire un'istruzione esplicita («Traduci in spagnolo») mentre nell'esempio one-shot l'istruzione viene dedotta. L'esempio few-shot mostra come l'aggiunta di altri esempi consenta ai modelli di formulare inferenze più accurate senza istruzioni aggiuntive.

### Spunti per i prompt

Un'altra tecnica per usare il contenuto principale consiste nel fornire _spunti_ anziché esempi. In questo caso, indirizziamo il modello nella direzione giusta _facendogli iniziare_ con un frammento che riflette il formato di risposta desiderato. Il modello poi «coglie lo spunto» e prosegue sulla stessa linea.

| Numero di spunti | Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Completamento (Output)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Giove è il quinto pianeta dal Sole e il più grande del Sistema solare. È un gigante gassoso con una massa pari a un millesimo di quella del Sole, ma due volte e mezzo superiore a quella di tutti gli altri pianeti del Sistema solare messi insieme. Giove è uno degli oggetti più luminosi visibili a occhio nudo nel cielo notturno ed è noto alle civiltà antiche sin da prima dell'inizio della storia documentata. <br/>**Riassumi questo**                                       | Giove è il pianeta più grande del Sistema solare e il quinto a partire dal Sole. È un gigante gassoso con una massa pari a 1/millesimo di quella del Sole, ma è più pesante di tutti gli altri pianeti messi insieme. Le civiltà antiche conoscono Giove da molto tempo ed è facilmente visibile nel cielo notturno.. |
| 1              | Giove è il quinto pianeta dal Sole e il più grande del Sistema solare. È un gigante gassoso con una massa pari a un millesimo di quella del Sole, ma due volte e mezzo superiore a quella di tutti gli altri pianeti del Sistema solare messi insieme. Giove è uno degli oggetti più luminosi visibili a occhio nudo nel cielo notturno ed è noto alle civiltà antiche sin da prima dell'inizio della storia documentata. <br/>**Riassumi questo** <br/> Quello che abbiamo appreso è che Giove | è il quinto pianeta dal Sole e il più grande del Sistema solare. È un gigante gassoso con una massa pari a un millesimo di quella del Sole, ma due volte e mezzo superiore a quella di tutti gli altri pianeti messi insieme. È facilmente visibile a occhio nudo ed è noto fin dall'antichità.                        |
| 2              | Giove è il quinto pianeta dal Sole e il più grande del Sistema solare. È un gigante gassoso con una massa pari a un millesimo di quella del Sole, ma due volte e mezzo superiore a quella di tutti gli altri pianeti del Sistema solare messi insieme. Giove è uno degli oggetti più luminosi visibili a occhio nudo nel cielo notturno ed è noto alle civiltà antiche sin da prima dell'inizio della storia documentata. <br/>**Riassumi questo** <br/> I 3 fatti principali che abbiamo appreso:         | 1. Giove è il quinto pianeta dal Sole e il più grande del Sistema solare. <br/> 2. È un gigante gassoso con una massa pari a un millesimo di quella del Sole...<br/> 3. Giove è visibile a occhio nudo fin dall'antichità...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Modelli di prompt

Un modello di prompt è una _ricetta predefinita per un prompt_ che può essere archiviata e riutilizzata secondo necessità per offrire esperienze utente più coerenti su larga scala. Nella sua forma più semplice, è semplicemente una raccolta di esempi di prompt, come [questo di OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) che include sia gli elementi interattivi del prompt (i messaggi dell'utente e di sistema) sia il formato della richiesta basata sull'API, per consentirne il riutilizzo.

Nella sua forma più complessa, come in [questo esempio di LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) contiene _segnaposto_ che possono essere sostituiti con dati provenienti da diverse fonti (input dell'utente, contesto di sistema, fonti di dati esterne e così via) per generare un prompt dinamicamente. Questo ci consente di creare una raccolta di prompt riutilizzabili, che possono essere usati per offrire esperienze utente coerenti **in modo programmatico** su larga scala.

Infine, il vero valore dei modelli sta nella possibilità di creare e pubblicare _raccolte di prompt_ per specifici settori applicativi, in cui il modello di prompt è _ottimizzato_ per riflettere il contesto o gli esempi specifici dell'applicazione, rendendo le risposte più pertinenti e accurate per il pubblico di riferimento. Il [repository Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) è un ottimo esempio di questo approccio: raccoglie una serie di prompt per il settore dell'istruzione, con particolare attenzione a obiettivi chiave come la pianificazione delle lezioni, la progettazione dei programmi didattici, il tutoraggio degli studenti e così via.

## Contenuti di supporto

Se consideriamo la costruzione dei prompt come composta da un'istruzione (relativa all'attività) e da un obiettivo (costituito dal contenuto principale), allora _il contenuto secondario_ è come un contesto aggiuntivo che forniamo per **influenzare in qualche modo l'output**. Potrebbe trattarsi di parametri di regolazione, istruzioni di formattazione, tassonomie degli argomenti e così via, che possono aiutare il modello a _adattare_ la risposta agli obiettivi o alle aspettative dell'utente.

Ad esempio, partendo da un catalogo dei corsi con metadati dettagliati (nome, descrizione, livello, tag di metadati, docente e così via) relativi a tutti i corsi disponibili nel programma didattico:

- possiamo definire un'istruzione per «riassumere il catalogo dei corsi per l'autunno 2023»
- possiamo usare il contenuto principale per fornire alcuni esempi dell'output desiderato
- possiamo usare il contenuto secondario per individuare i 5 «tag» più pertinenti.

Ora il modello può fornire un riepilogo nel formato mostrato dai pochi esempi, ma se un risultato ha più tag può dare priorità ai 5 tag identificati nei contenuti secondari.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Buone pratiche per la creazione dei prompt

Ora che sappiamo come possono essere _formulati_, possiamo iniziare a pensare a come _progettarli_ in modo che riflettano le buone pratiche. Possiamo considerare la questione in due parti: avere la giusta _mentalità_ e applicare le giuste _tecniche_.

### Mentalità per l’ingegneria dei prompt

L’ingegneria dei prompt è un processo per tentativi ed errori, quindi tieni a mente tre ampi fattori guida:

1. **La conoscenza del dominio è importante.** La precisione e la pertinenza della risposta dipendono dal _dominio_ in cui opera l’applicazione o l’utente. Applica il tuo intuito e le tue competenze nel dominio per **personalizzare ulteriormente le tecniche** . Per esempio, definisci _personalità specifiche del dominio_ nei prompt di sistema oppure usa _modelli specifici del dominio_ nei prompt utente. Fornisci contenuti secondari che riflettano i contesti specifici del dominio oppure usa _indicazioni ed esempi specifici del dominio_ per guidare il modello verso schemi d’uso familiari.

2. **La conoscenza del modello è importante.** Sappiamo che i modelli sono per natura stocastici. Tuttavia, anche le implementazioni dei modelli possono variare in base al set di dati di addestramento utilizzato (conoscenze preaddestrate), alle funzionalità offerte (ad es. tramite API o SDK) e al tipo di contenuti per cui sono ottimizzate (ad es. codice, immagini o testo). Comprendi i punti di forza e i limiti del modello che stai usando e sfrutta queste conoscenze per _dare priorità alle attività_ oppure creare _modelli personalizzati_ ottimizzati per le funzionalità del modello.

3. **L’iterazione e la convalida sono importanti.** I modelli si evolvono rapidamente, così come le tecniche di ingegneria dei prompt. In quanto esperto del dominio, potresti avere ulteriori informazioni o criteri per _la tua_ applicazione specifica, che potrebbero non essere pertinenti per la comunità più ampia. Usa strumenti e tecniche di ingegneria dei prompt per avviare la creazione dei prompt, quindi perfeziona e convalida i risultati usando il tuo intuito e le tue competenze nel dominio. Registra le tue intuizioni e crea una **base di conoscenze** (ad es. librerie di prompt) che gli altri possano usare come nuovo punto di partenza per iterazioni future più rapide.

## Buone pratiche

Ora vediamo alcune buone pratiche comuni consigliate dai professionisti di [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) e [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Cosa                              | Perché                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Valuta i modelli più recenti.       | È probabile che le nuove generazioni di modelli offrano funzionalità e qualità migliori, ma potrebbero anche comportare costi più elevati. Valutane l’impatto e poi decidi se effettuare la migrazione.                                                                                |
| Separa le istruzioni dal contesto   | Verifica se il tuo/provider del modello definisce _delimitatori_ per distinguere più chiaramente le istruzioni dai contenuti primari e secondari. Questo può aiutare i modelli ad assegnare pesi ai token in modo più preciso.                                                         |
| Sii specifico e chiaro             | Fornisci più dettagli sul contesto, sul risultato, sulla lunghezza, sul formato, sullo stile desiderati e così via. Questo migliorerà sia la qualità sia la coerenza delle risposte. Raccogli le formule efficaci in modelli riutilizzabili.                                                          |
| Sii descrittivo e usa esempi      | I modelli potrebbero rispondere meglio a un approccio basato sul mostrare e spiegare. Inizia con un `zero-shot` approccio in cui fornisci un’istruzione (ma nessun esempio) poi prova `few-shot` come perfezionamento, fornendo alcuni esempi del risultato desiderato. Usa le analogie. |
| Usa indicazioni per avviare il completamento | Indirizzalo verso il risultato desiderato fornendogli alcune parole o frasi iniziali che possa usare come punto di partenza per la risposta.                                                                                                               |
| Insisti                       | A volte potrebbe essere necessario ripetere le istruzioni al modello. Fornisci istruzioni prima e dopo il contenuto principale, usa un’istruzione e un’indicazione e così via. Itera e convalida per capire cosa funziona.                                                         |
| L’ordine conta                     | L’ordine in cui presenti le informazioni al modello può influire sul risultato, persino negli esempi di apprendimento, a causa del bias di recenza. Prova diverse opzioni per capire quale funziona meglio.                                                               |
| Consenti al modello di non rispondere           | Fornisci al modello una _risposta di riserva_ che possa dare se, per qualsiasi motivo, non riesce a completare l’attività. Questo può ridurre la probabilità che i modelli generino risposte false o inventate.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Come per qualsiasi buona pratica, ricorda che _i risultati possono variare_ a seconda del modello, dell’attività e del dominio. Usale come punto di partenza e prova diverse soluzioni per trovare quella che funziona meglio per te. Rivaluta costantemente il processo di ingegneria dei prompt man mano che diventano disponibili nuovi modelli e strumenti, puntando alla scalabilità del processo e alla qualità delle risposte.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Esercizio

Congratulazioni! Sei arrivato alla fine della lezione! È il momento di mettere alla prova alcuni di questi concetti e tecniche con esempi reali!

Per il nostro esercizio useremo un Jupyter Notebook con attività da completare in modo interattivo. Puoi anche ampliare il Notebook con le tue celle Markdown e Code per esplorare autonomamente idee e tecniche.

### Per iniziare, crea un fork del repository, poi

- (Consigliato) Avvia GitHub Codespaces
- (In alternativa) Clona il repository sul tuo dispositivo locale e usalo con Docker Desktop
- (In alternativa) Apri il Notebook con l’ambiente di esecuzione Notebook che preferisci.

### Poi configura le variabili d’ambiente

- Copia il file `.env.copy` dalla radice del repository in `.env` e inserisci i valori di `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` e `AZURE_OPENAI_DEPLOYMENT` . Torna alla sezione [Learning Sandbox](#learning-sandbox) per scoprire come.

### Poi apri il Jupyter Notebook

- Seleziona il kernel di runtime. Se usi l’opzione 1 o 2, seleziona **Python (corso GenAI)**, , il kernel Python 3.14.11 fornito dal dev container.

Ora è tutto pronto per svolgere gli esercizi. Tieni presente che non ci sono risposte _giuste o sbagliate_ : si tratta solo di esplorare le opzioni per tentativi ed errori e sviluppare l’intuito per capire cosa funziona con un determinato modello e in un determinato dominio applicativo.

_Per questo motivo, in questa lezione non ci sono sezioni con soluzioni di codice. Il Notebook contiene invece celle Markdown intitolate «La mia soluzione:», che mostrano un esempio di risultato come riferimento._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Verifica delle conoscenze

Quale dei seguenti è un buon prompt che segue alcune ragionevoli buone pratiche?

1. Mostrami l’immagine di un’auto rossa
2. Mostrami l’immagine di un’auto rossa, marca Volvo e modello XC90, parcheggiata vicino a una scogliera al tramonto
3. Mostrami l’immagine di un’auto rossa, marca Volvo e modello XC90

A: 2, è il prompt migliore perché fornisce dettagli sul «cosa» ed è specifico (non una qualsiasi auto, ma una marca e un modello specifici) e descrive anche l’ambientazione generale. Il prompt 3 è il secondo migliore, perché contiene anch’esso molte descrizioni.

## 🚀 Sfida

Prova a usare la tecnica dell’«indicazione» con il prompt: Completa la frase «Mostrami l’immagine di un’auto rossa, marca Volvo e ». Che cosa risponde e come lo miglioreresti?

## Ottimo lavoro! Continua a imparare

Vuoi saperne di più sui diversi concetti di ingegneria dei prompt? Visita la [pagina per continuare a imparare](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) e trovare altre ottime risorse sull’argomento.

Vai alla lezione 5, dove vedremo le [tecniche avanzate di prompting](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->