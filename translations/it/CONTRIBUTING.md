# Contribuire

Questo progetto accoglie contributi e suggerimenti. La maggior parte dei contributi richiede di
accettare un Contributor License Agreement (CLA), che dichiara che hai il diritto di concederci,
e che effettivamente ci concedi, i diritti di utilizzare il tuo contributo. Per maggiori dettagli, visita
<https://cla.microsoft.com>.

> Importante: quando traduci i testi in questo repository, assicurati di non utilizzare la traduzione automatica. Verificheremo le traduzioni tramite la community, quindi candidati solo per le traduzioni in lingue che conosci bene.

Quando invii una pull request, un bot CLA determinerà automaticamente se devi
fornire un CLA e contrassegnerà la PR in modo appropriato (ad es. etichetta, commento). Segui semplicemente le
istruzioni fornite dal bot. Dovrai farlo una sola volta per tutti i repository che utilizzano il nostro CLA.

## Codice di condotta

Questo progetto ha adottato il [Codice di condotta Open Source di Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Per ulteriori informazioni, leggi le [domande frequenti sul Codice di condotta](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) oppure contatta [opencode@microsoft.com](mailto:opencode@microsoft.com) per qualsiasi altra domanda o commento.

## Domande o problemi?

Non aprire issue di GitHub per domande generali di supporto, poiché l'elenco di GitHub dovrebbe essere utilizzato per richieste di funzionalità e segnalazioni di bug. In questo modo possiamo tenere traccia più facilmente dei problemi o dei bug effettivi nel codice e mantenere la discussione generale separata dal codice stesso.

## Refusi, problemi, bug e contributi

Ogni volta che invii modifiche al repository Generative AI for Beginners, segui queste raccomandazioni.

* Esegui sempre il fork del repository sul tuo account prima di apportare modifiche
* Non combinare più modifiche in un'unica pull request. Ad esempio, invia le correzioni dei bug e gli aggiornamenti alla documentazione in PR separate
* Se la tua pull request presenta conflitti di merge, assicurati di aggiornare la tua copia locale di main in modo che rispecchi quella del repository principale prima di apportare modifiche
* Se invii una traduzione, crea una PR per tutti i file tradotti, poiché non accettiamo traduzioni parziali dei contenuti
* Se invii la correzione di un refuso o una correzione alla documentazione, puoi riunire le modifiche in un'unica PR, se opportuno

## Ambito editoriale e prodotti di terze parti

Questo programma didattico si concentra sulle tecnologie Microsoft e sugli standard aperti indipendenti dai fornitori. I contributi devono avere un chiaro scopo didattico e non devono essere destinati principalmente a introdurre o promuovere prodotti commerciali di terze parti, servizi ospitati, router di modelli, SDK, server MCP o altre offerte specifiche di un fornitore.

È possibile citare software open source e dipendenze di terze parti quando sono necessari per spiegare uno standard aperto o uno scenario di interoperabilità, vengono presentati in modo neutrale e non sono incentrati sul prodotto o sull'endpoint ospitato di un fornitore. Se il contributo proposto include un prodotto o servizio specifico di un fornitore, apri un issue e ottieni l'approvazione dei maintainer prima di inviare una pull request.

I contributori devono dichiarare qualsiasi rapporto pertinente di lavoro, proprietà, sponsorizzazione o altra affiliazione con un prodotto o servizio citato nel loro contributo. Non includere affermazioni non supportate su prezzi, prestazioni, sicurezza, privacy o confronti. Gli esempi eseguibili non devono trasmettere i dati degli studenti né eseguire azioni pubbliche tramite un servizio esterno di terze parti per impostazione predefinita.

## Indicazioni generali per la scrittura

- Assicurati che tutti gli URL siano racchiusi tra parentesi quadre, seguite da parentesi tonde, senza spazi aggiuntivi intorno o al loro interno `[]()`.
- Assicurati che tutti i link relativi (ad es. i link ad altri file e cartelle nel repository) inizino con `./`, che fa riferimento a un file o a una cartella nella directory di lavoro corrente, oppure con `../`, che fa riferimento a un file o a una cartella in una directory di lavoro superiore.
- Assicurati che tutti i link relativi (ad es. i link ad altri file e cartelle nel repository) abbiano un ID di tracciamento (ad es. `?` o `&` seguito da `wt.mc_id=` o `WT.mc_id=`) alla fine.
- Assicurati che tutti gli URL dei seguenti domini _github.com, microsoft.com, visualstudio.com, aka.ms e azure.com_ abbiano un ID di tracciamento (ad es. `?` o `&` seguito da `wt.mc_id=` o `WT.mc_id=`) alla fine.
- Assicurati che i link non contengano impostazioni locali specifiche di un paese (ad es. `/en-us/` o `/en/`).
- Assicurati che tutte le immagini siano salvate nella cartella `./images`.
- Assicurati che i nomi delle immagini siano descrittivi e utilizzino caratteri inglesi, numeri e trattini.

## Flussi di lavoro GitHub

Per la configurazione dell'esportazione in PDF e la gestione delle dipendenze TypeScript, consulta
[Strumenti del repository](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Quando invii una pull request, verranno attivati quattro flussi di lavoro diversi per convalidare le regole precedenti.
Segui semplicemente le istruzioni riportate qui per superare i controlli dei flussi di lavoro.

- [Verifica dei percorsi relativi non funzionanti](#check-broken-relative-paths)
- [Verifica del tracciamento nei percorsi](#check-paths-have-tracking)
- [Verifica del tracciamento negli URL](#check-urls-have-tracking)
- [Verifica dell'assenza di impostazioni locali negli URL](#check-urls-dont-have-locale)

### Verifica dei percorsi relativi non funzionanti

Questo flusso di lavoro verifica che tutti i percorsi relativi nei tuoi file funzionino.
Questo repository è distribuito su GitHub Pages, quindi devi prestare molta attenzione quando digiti i link che collegano il tutto, per evitare di indirizzare qualcuno nel posto sbagliato.

Per assicurarti che i link funzionino correttamente, basta verificarli con VS Code.

Ad esempio, passando il puntatore su un link nei tuoi file, ti verrà proposto di seguirlo premendo **ctrl + click**

![Schermata di VS Code con l'opzione per seguire i link](../../translated_images/it/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Schermata del prompt di VS Code che propone di seguire un link quando vi passi sopra con il puntatore.")

Se fai clic su un link e non funziona in locale, sicuramente attiverà il flusso di lavoro e non funzionerà su GitHub.

Per risolvere il problema, prova a digitare il link con l'aiuto di VS Code.

Quando digiti `./` o `../`, VS Code ti proporrà di scegliere tra le opzioni disponibili in base a ciò che hai digitato.

![Schermata di VS Code con la selezione di un percorso relativo](../../translated_images/it/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Schermata del prompt di VS Code che propone di selezionare un percorso relativo da un elenco a comparsa.")

Segui il percorso facendo clic sul file o sulla cartella desiderati e avrai la certezza che il percorso non sia interrotto.

Dopo aver aggiunto il percorso relativo corretto, salva e invia le modifiche: il flusso di lavoro verrà nuovamente attivato per verificarle.
Se superi il controllo, hai finito.

### Verifica del tracciamento nei percorsi

Questo flusso di lavoro verifica che tutti i percorsi relativi contengano il tracciamento.
Questo repository è distribuito su GitHub Pages, quindi dobbiamo tracciare gli spostamenti tra i diversi file e le diverse cartelle.

Per assicurarti che i percorsi relativi contengano il tracciamento, verifica semplicemente che alla fine del percorso sia presente il testo seguente `?wt.mc_id=`.
Se è aggiunto ai tuoi percorsi relativi, supererai questo controllo.

In caso contrario, potresti ricevere il seguente errore.

![Schermata del commento di GitHub che segnala percorsi privi di tracciamento](../../translated_images/it/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Schermata di un commento di GitHub che segnala l'assenza di tracciamento nei percorsi relativi")

Per risolvere il problema, prova ad aprire il percorso del file evidenziato dal flusso di lavoro e ad aggiungere l'ID di tracciamento alla fine dei percorsi relativi.

Dopo aver aggiunto l'ID di tracciamento, salva e invia le modifiche: il flusso di lavoro verrà nuovamente attivato per verificarle.
Se superi il controllo, hai finito.

### Verifica del tracciamento negli URL

Questo flusso di lavoro verifica che tutti gli URL web contengano il tracciamento.
Questo repository è accessibile a tutti, quindi devi assicurarti di tracciare gli accessi per sapere da dove proviene il traffico.

Per assicurarti che gli URL contengano il tracciamento, verifica semplicemente che alla fine dell'URL sia presente il testo seguente `?wt.mc_id=`.
Se è aggiunto ai tuoi URL, supererai questo controllo.

In caso contrario, potresti ricevere il seguente errore.

![Schermata del commento di GitHub che segnala URL privi di tracciamento](../../translated_images/it/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Schermata di un commento di GitHub che segnala l'assenza di tracciamento negli URL")

Per risolvere il problema, prova ad aprire il percorso del file evidenziato dal flusso di lavoro e ad aggiungere l'ID di tracciamento alla fine degli URL.

Dopo aver aggiunto l'ID di tracciamento, salva e invia le modifiche: il flusso di lavoro verrà nuovamente attivato per verificarle.
Se superi il controllo, hai finito.

### Verifica dell'assenza di impostazioni locali negli URL

Questo flusso di lavoro verifica che gli URL web non contengano impostazioni locali specifiche di un paese.
Questo repository è accessibile a tutti nel mondo, quindi assicurati di non includere negli URL le impostazioni locali del tuo paese.

Per assicurarti che gli URL non contengano impostazioni locali di un paese, verifica semplicemente che il testo seguente `/en-us/` o `/en/`, o qualsiasi altra impostazione locale di lingua, non sia presente in alcun punto dell'URL.
Se non è presente nei tuoi URL, supererai questo controllo.

In caso contrario, potresti ricevere il seguente errore.

![Schermata del commento di GitHub che segnala un'impostazione locale del paese](../../translated_images/it/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Schermata di un commento di GitHub che segnala l'aggiunta di un'impostazione locale del paese agli URL")

Per risolvere il problema, prova ad aprire il percorso del file evidenziato dal flusso di lavoro e a rimuovere dagli URL l'impostazione locale del paese.

Dopo aver rimosso l'impostazione locale del paese, salva e invia le modifiche: il flusso di lavoro verrà nuovamente attivato per verificarle.
Se superi il controllo, hai finito.

Congratulazioni! Ti risponderemo il prima possibile con un riscontro sul tuo contributo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->