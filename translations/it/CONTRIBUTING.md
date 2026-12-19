# Contribuire

Questo progetto accoglie contributi e suggerimenti. Per la maggior parte dei contributi è necessario
accettare un Contributor License Agreement (CLA) dichiarando di avere il diritto di
e di concederci effettivamente i diritti di utilizzare il contributo. Per i dettagli, visita
<https://cla.microsoft.com>.

> Importante: quando traduci testi in questo repository, assicurati di non usare la traduzione automatica. Verificheremo le traduzioni con la community, quindi candidati solo per tradurre in lingue che conosci bene.

Quando invii una pull request, un bot CLA determinerà automaticamente se devi
fornire un CLA e contrassegnerà la PR di conseguenza (ad esempio, con un'etichetta o un commento). Ti basterà seguire le
istruzioni fornite dal bot. Dovrai farlo una sola volta per tutti i repository che utilizzano il nostro CLA.

## Codice di condotta

Questo progetto ha adottato il [Codice di condotta Microsoft per l'open source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Per ulteriori informazioni, leggi le [domande frequenti sul Codice di condotta](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) oppure contatta [opencode@microsoft.com](mailto:opencode@microsoft.com) per qualsiasi altra domanda o commento.

## Domande o problemi?

Non aprire issue su GitHub per domande generiche di supporto, poiché l'elenco di GitHub va usato per richieste di funzionalità e segnalazioni di bug. In questo modo possiamo tenere traccia più facilmente dei problemi o dei bug effettivi nel codice e mantenere separate le discussioni generali dal codice vero e proprio.

## Refusi, problemi, bug e contributi

Quando invii modifiche al repository Generative AI for Beginners, segui queste raccomandazioni.

* Crea sempre un fork del repository sul tuo account prima di apportare modifiche
* Non includere più modifiche in una sola pull request. Ad esempio, invia le correzioni dei bug e gli aggiornamenti della documentazione in PR separate
* Se la tua pull request presenta conflitti di merge, assicurati di aggiornare la tua copia locale di main in modo che rispecchi il branch main del repository prima di apportare modifiche
* Se invii una traduzione, crea una sola PR per tutti i file tradotti, poiché non accettiamo traduzioni parziali dei contenuti
* Se invii una correzione di refusi o della documentazione, puoi riunire le modifiche in un'unica PR, se opportuno

## Ambito editoriale e prodotti di terze parti

Questo programma didattico si concentra sulle tecnologie Microsoft e sugli standard aperti indipendenti dai fornitori. I contributi devono avere un chiaro scopo didattico e non devono essere principalmente finalizzati a introdurre o promuovere prodotti commerciali di terze parti, servizi ospitati, router di modelli, SDK, server MCP o altre offerte specifiche di un fornitore.

È possibile fare riferimento a software open source e dipendenze di terze parti quando sono necessari per spiegare uno standard aperto o uno scenario di interoperabilità, sono presentati in modo imparziale e non sono incentrati sul prodotto o sull'endpoint ospitato di un fornitore. Se il contributo proposto include un prodotto o servizio specifico di un fornitore, apri un issue e ottieni l'approvazione dei responsabili della manutenzione prima di inviare una pull request.

I collaboratori devono dichiarare qualsiasi rapporto rilevante di lavoro, proprietà, sponsorizzazione o altra affiliazione con un prodotto o servizio citato nel loro contributo. Non includere affermazioni non supportate su prezzi, prestazioni, sicurezza, privacy o confronti. Gli esempi eseguibili non devono trasmettere i dati degli studenti né compiere per impostazione predefinita azioni pubbliche tramite servizi esterni di terze parti.

## Linee guida generali per la scrittura

- Assicurati che tutti gli URL siano racchiusi tra parentesi quadre, seguite da parentesi tonde, senza spazi aggiuntivi né intorno né al loro interno `[]()`.
- Assicurati che ogni link relativo (ovvero i link ad altri file e cartelle nel repository) inizi con `./` che fa riferimento a un file o a una cartella nella directory di lavoro corrente, oppure con `../` che fa riferimento a un file o a una cartella in una directory di lavoro superiore.
- Assicurati che ogni link relativo (ovvero i link ad altri file e cartelle nel repository) abbia un ID di tracciamento (ovvero `?` oppure `&` quindi `wt.mc_id=` oppure `WT.mc_id=`) alla fine. I link alla directory generata `translations/` sono esenti dagli ID di tracciamento, ma devono comunque puntare a file esistenti.
- Assicurati che ogni URL dei seguenti domini _github.com, microsoft.com, visualstudio.com, aka.ms e azure.com_ abbia un ID di tracciamento (ovvero `?` oppure `&` quindi `wt.mc_id=` oppure `WT.mc_id=`) alla fine.
- Assicurati che i link non includano una lingua regionale specifica del paese (ovvero `/en-us/` oppure `/en/`).
- Assicurati che tutte le immagini siano archiviate nella cartella `./images` .
- Assicurati che i nomi delle immagini siano descrittivi e usino caratteri inglesi, numeri e trattini.

## Workflow di GitHub

Per la configurazione dell'esportazione in PDF e la gestione delle dipendenze TypeScript, consulta
[Strumenti del repository](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Quando invii una pull request, verranno avviati quattro workflow diversi per convalidare le regole precedenti.
Segui semplicemente le istruzioni qui elencate per superare i controlli dei workflow.

- [Verifica dei percorsi relativi non validi](#check-broken-relative-paths)
- [Verifica degli ID di tracciamento nei percorsi](#check-paths-have-tracking)
- [Verifica degli ID di tracciamento negli URL](#check-urls-have-tracking)
- [Verifica dell'assenza di lingue regionali negli URL](#check-urls-dont-have-locale)

### Verifica dei percorsi relativi non validi

Questo workflow verifica che tutti i percorsi relativi nei tuoi file siano validi.
Questo repository viene distribuito su GitHub Pages, quindi devi prestare molta attenzione quando inserisci i link che collegano i vari elementi, per evitare di indirizzare qualcuno alla posizione sbagliata.

Per assicurarti che i link funzionino correttamente, usa VS Code per verificarli.

Ad esempio, passando il cursore su un link nei tuoi file, ti verrà richiesto di seguirlo premendo **ctrl + clic**

![Screenshot di VS Code che mostra come seguire i link](../../translated_images/it/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Se fai clic su un link e non funziona in locale, sicuramente il workflow verrà avviato e il link non funzionerà su GitHub.

Per risolvere il problema, prova a inserire il link con l'aiuto di VS Code.

Quando digiti `./` oppure `../` VS Code ti proporrà di scegliere tra le opzioni disponibili in base a ciò che hai digitato.

![Screenshot di VS Code che mostra la selezione di un percorso relativo](../../translated_images/it/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Segui il percorso facendo clic sul file o sulla cartella desiderati e avrai la certezza che il percorso sia valido.

Dopo aver aggiunto il percorso relativo corretto, salva e invia le modifiche: il workflow verrà avviato di nuovo per verificarle.
Se superi il controllo, è tutto a posto.

### Verifica degli ID di tracciamento nei percorsi

Questo workflow verifica che i percorsi relativi includano ID di tracciamento, tranne i link alla directory generata `translations/` . Il controllo dei percorsi non validi verifica comunque la validità delle destinazioni delle traduzioni.
Questo repository viene distribuito su GitHub Pages, quindi dobbiamo tenere traccia degli spostamenti tra i diversi file e cartelle.

Per verificare che i percorsi relativi includano l'ID di tracciamento, controlla semplicemente che alla fine del percorso sia presente `?wt.mc_id=` .
Se è aggiunto ai percorsi relativi, supererai questo controllo.

In caso contrario, potresti ricevere il seguente errore.

![Screenshot di un commento di GitHub che segnala percorsi privi di ID di tracciamento](../../translated_images/it/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Per risolvere il problema, prova ad aprire il percorso del file indicato dal workflow e ad aggiungere l'ID di tracciamento alla fine dei percorsi relativi.

Dopo aver aggiunto l'ID di tracciamento, salva e invia le modifiche: il workflow verrà avviato di nuovo per verificarle.
Se superi il controllo, è tutto a posto.

### Verifica degli ID di tracciamento negli URL

Questo workflow verifica che tutti gli URL web includano l'ID di tracciamento.
Questo repository è accessibile a tutti, quindi devi assicurarti di monitorare gli accessi per sapere da dove proviene il traffico.

Per verificare che gli URL includano l'ID di tracciamento, controlla semplicemente che alla fine dell'URL sia presente `?wt.mc_id=` .
Se è aggiunto agli URL, supererai questo controllo.

In caso contrario, potresti ricevere il seguente errore.

![Screenshot di un commento di GitHub che segnala URL privi di ID di tracciamento](../../translated_images/it/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Per risolvere il problema, prova ad aprire il percorso del file indicato dal workflow e ad aggiungere l'ID di tracciamento alla fine degli URL.

Dopo aver aggiunto l'ID di tracciamento, salva e invia le modifiche: il workflow verrà avviato di nuovo per verificarle.
Se superi il controllo, è tutto a posto.

### Verifica dell'assenza di lingue regionali negli URL

Questo workflow verifica che gli URL web non includano codici di lingua regionale specifici di un paese.
Questo repository è accessibile in tutto il mondo, quindi assicurati di non includere negli URL il codice di lingua regionale del tuo paese.

Per verificare che gli URL non includano codici di lingua regionale, controlla semplicemente che non contengano `/en-us/` oppure `/en/` o altri codici di lingua regionale in qualsiasi punto dell'URL.
Se non è presente negli URL, supererai questo controllo.

In caso contrario, potresti ricevere il seguente errore.

![Screenshot di un commento di GitHub che segnala un codice di lingua regionale di un paese](../../translated_images/it/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Per risolvere il problema, prova ad aprire il percorso del file indicato dal workflow e a rimuovere dagli URL il codice di lingua regionale del paese.

Dopo aver rimosso il codice di lingua regionale del paese, salva e invia le modifiche: il workflow verrà avviato di nuovo per verificarle.
Se superi il controllo, è tutto a posto.

Congratulazioni! Ti risponderemo il prima possibile con un riscontro sul tuo contributo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->