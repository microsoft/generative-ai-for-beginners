# Contribuire

Questo progetto accoglie contributi e suggerimenti. Per la maggior parte dei contributi è necessario
accettare un Contributor License Agreement (CLA) dichiarando di avere il diritto di concederci
e di concederci effettivamente i diritti di utilizzo del tuo contributo. Per i dettagli, visita
<https://cla.microsoft.com>.

> Importante: quando traduci i testi di questo repository, assicurati di non utilizzare la traduzione automatica. Verificheremo le traduzioni tramite la community, quindi candidati solo per traduzioni in lingue che conosci bene.

Quando invii una pull request, un bot CLA determinerà automaticamente se devi
fornire un CLA e contrassegnerà la PR di conseguenza (ad esempio, con un'etichetta o un commento). Segui semplicemente le
istruzioni fornite dal bot. Dovrai farlo una sola volta per tutti i repository che utilizzano il nostro CLA.

## Codice di condotta

Questo progetto ha adottato il [Codice di condotta per l'open source di Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Per ulteriori informazioni, leggi le [domande frequenti sul Codice di condotta](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) oppure contatta [opencode@microsoft.com](mailto:opencode@microsoft.com) per qualsiasi altra domanda o commento.

## Domande o problemi?

Non aprire issue su GitHub per domande di supporto generali: l'elenco di GitHub va utilizzato per richieste di funzionalità e segnalazioni di bug. In questo modo possiamo tenere traccia più facilmente dei problemi o dei bug effettivi nel codice e mantenere separate le discussioni generali dal codice vero e proprio.

## Refusi, problemi, bug e contributi

Quando invii modifiche al repository Generative AI for Beginners, segui queste raccomandazioni.

* Crea sempre un fork del repository nel tuo account prima di apportare modifiche
* Non combinare più modifiche in una sola pull request. Ad esempio, invia le correzioni di bug e gli aggiornamenti della documentazione in PR separate
* Se la tua pull request presenta conflitti di merge, assicurati di aggiornare la tua copia locale di main in modo che rispecchi quella del repository principale prima di apportare modifiche
* Se invii una traduzione, crea una sola PR con tutti i file tradotti: non accettiamo traduzioni parziali dei contenuti
* Se segnali un refuso o correggi la documentazione, puoi riunire le modifiche in una singola PR, quando opportuno

## Ambito editoriale e prodotti di terze parti

Questo programma didattico si concentra sulle tecnologie Microsoft e sugli standard aperti indipendenti dai fornitori. I contributi devono avere un chiaro scopo didattico e non devono essere principalmente finalizzati a introdurre o promuovere un prodotto commerciale di terze parti, un servizio ospitato, un router di modelli, un SDK, un server MCP o un'altra offerta specifica di un fornitore.

È possibile fare riferimento a software open source e dipendenze di terze parti quando sono necessari per spiegare uno standard aperto o uno scenario di interoperabilità, sono presentati in modo neutrale e non sono incentrati sul prodotto o sull'endpoint ospitato di un fornitore. Se il contributo proposto include un prodotto o servizio specifico di un fornitore, apri un issue e ottieni l'approvazione dei responsabili del progetto prima di inviare una pull request.

I collaboratori devono dichiarare qualsiasi rapporto di lavoro, proprietà, sponsorizzazione o altra affiliazione rilevante con un prodotto o servizio menzionato nel proprio contributo. Non includere affermazioni non comprovate su prezzi, prestazioni, sicurezza, privacy o confronti. Per impostazione predefinita, gli esempi eseguibili non devono trasmettere dati degli studenti né compiere azioni pubbliche tramite servizi esterni di terze parti.

## Indicazioni generali per la scrittura

- Assicurati che tutti gli URL siano racchiusi tra parentesi quadre, seguite da parentesi tonde, senza spazi aggiuntivi né all'esterno né all'interno `[]()`.
- Assicurati che ogni link relativo (cioè i link ad altri file e cartelle del repository) inizi con un `./` che faccia riferimento a un file o a una cartella nella directory di lavoro corrente oppure a un `../` che faccia riferimento a un file o a una cartella in una directory di lavoro superiore.
- Assicurati che ogni link relativo (cioè i link ad altri file e cartelle del repository) contenga un ID di tracciamento (cioè `?` oppure `&` quindi `wt.mc_id=` oppure `WT.mc_id=`) alla fine. I link alla directory `translations/` generata non richiedono ID di tracciamento, ma devono comunque puntare a file esistenti.
- Assicurati che ogni URL appartenente ai seguenti domini _github.com, microsoft.com, visualstudio.com, aka.ms e azure.com_ contenga un ID di tracciamento (cioè `?` oppure `&` quindi `wt.mc_id=` oppure `WT.mc_id=`) alla fine.
- Assicurati che i link non includano una lingua locale specifica di un paese (cioè `/en-us/` oppure `/en/`).
- Assicurati che tutte le immagini siano archiviate nella cartella `./images` .
- Assicurati che le immagini abbiano nomi descrittivi composti da caratteri inglesi, numeri e trattini.

## Workflow di GitHub

Per configurare l'esportazione in PDF e gestire la manutenzione delle dipendenze TypeScript, consulta
[Strumenti del repository](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Quando invii una pull request, verranno attivati quattro workflow diversi per verificare il rispetto delle regole indicate sopra.
Segui le istruzioni riportate qui per superare i controlli dei workflow.

- [Verifica dei percorsi relativi non validi](#check-broken-relative-paths)
- [Verifica degli ID di tracciamento nei percorsi](#check-paths-have-tracking)
- [Verifica degli ID di tracciamento negli URL](#check-urls-have-tracking)
- [Verifica che gli URL non includano una lingua locale](#check-urls-dont-have-locale)

### Verifica dei percorsi relativi non validi

Questo workflow verifica che tutti i percorsi relativi presenti nei tuoi file siano validi.
Questo repository viene distribuito su GitHub Pages, quindi devi prestare molta attenzione quando inserisci i link che collegano i contenuti, per evitare di indirizzare qualcuno al posto sbagliato.

Per assicurarti che i link funzionino correttamente, verifica con VS Code.

Ad esempio, quando passi il cursore su un link nei tuoi file, ti verrà proposto di seguirlo premendo **ctrl + clic**

![Schermata di VS Code che mostra come seguire i link](../../translated_images/it/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Se fai clic su un link e non funziona in locale, sicuramente il workflow si attiverà e il link non funzionerà su GitHub.

Per risolvere il problema, prova a inserire il link con l'aiuto di VS Code.

Quando digiti `./` oppure `../` VS Code ti proporrà di scegliere tra le opzioni disponibili, in base a ciò che hai digitato.

![Schermata di VS Code che mostra la selezione di un percorso relativo](../../translated_images/it/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Segui il percorso facendo clic sul file o sulla cartella desiderati e avrai la certezza che il percorso sia valido.

Dopo aver aggiunto il percorso relativo corretto, salva e invia le modifiche: il workflow si attiverà di nuovo per verificarle.
Se superi il controllo, hai finito.

### Verifica degli ID di tracciamento nei percorsi

Questo workflow verifica che i percorsi relativi includano ID di tracciamento, ad eccezione dei link alla directory `translations/` . Il controllo dei percorsi non validi verifica comunque che le destinazioni delle traduzioni esistano.
Questo repository viene distribuito su GitHub Pages, quindi dobbiamo tenere traccia degli spostamenti tra i diversi file e cartelle.

Per verificare che i tuoi percorsi relativi includano un ID di tracciamento, controlla semplicemente che contengano il testo seguente `?wt.mc_id=` alla fine del percorso.
Se è aggiunto ai tuoi percorsi relativi, supererai questo controllo.

In caso contrario, potresti ricevere il seguente errore.

![Schermata di un commento di GitHub che segnala percorsi senza ID di tracciamento](../../translated_images/it/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Per risolvere il problema, prova ad aprire il percorso del file indicato dal workflow e ad aggiungere l'ID di tracciamento alla fine dei percorsi relativi.

Dopo aver aggiunto l'ID di tracciamento, salva e invia le modifiche: il workflow si attiverà di nuovo per verificarle.
Se superi il controllo, hai finito.

### Verifica degli ID di tracciamento negli URL

Questo workflow verifica che tutti gli URL web includano un ID di tracciamento.
Questo repository è disponibile a tutti, quindi devi assicurarti di tracciare gli accessi per sapere da dove proviene il traffico.

Per verificare che i tuoi URL includano un ID di tracciamento, controlla semplicemente che contengano il testo seguente `?wt.mc_id=` alla fine dell'URL.
Se è aggiunto ai tuoi URL, supererai questo controllo.

In caso contrario, potresti ricevere il seguente errore.

![Schermata di un commento di GitHub che segnala URL senza ID di tracciamento](../../translated_images/it/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Per risolvere il problema, prova ad aprire il percorso del file indicato dal workflow e ad aggiungere l'ID di tracciamento alla fine degli URL.

Dopo aver aggiunto l'ID di tracciamento, salva e invia le modifiche: il workflow si attiverà di nuovo per verificarle.
Se superi il controllo, hai finito.

### Verifica che gli URL non includano una lingua locale

Questo workflow verifica che gli URL web non includano una lingua locale specifica di un paese.
Questo repository è disponibile in tutto il mondo, quindi devi assicurarti di non includere negli URL la lingua locale del tuo paese.

Per verificare che i tuoi URL non includano una lingua locale specifica di un paese, controlla semplicemente che contengano il testo seguente `/en-us/` oppure `/en/` o qualsiasi altra lingua locale in qualsiasi punto dell'URL.
Se non è presente nei tuoi URL, supererai questo controllo.

In caso contrario, potresti ricevere il seguente errore.

![Schermata di un commento di GitHub che segnala la lingua locale del paese negli URL](../../translated_images/it/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Per risolvere il problema, prova ad aprire il percorso del file indicato dal workflow e a rimuovere dagli URL la lingua locale del paese.

Dopo aver rimosso la lingua locale del paese, salva e invia le modifiche: il workflow si attiverà di nuovo per verificarle.
Se superi il controllo, hai finito.

Congratulazioni! Ti ricontatteremo il prima possibile con un riscontro sul tuo contributo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->