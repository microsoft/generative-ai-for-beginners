# Usare l’IA generativa in modo responsabile

[![Usare l’IA generativa in modo responsabile](../../../translated_images/it/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Fai clic sull’immagine qui sopra per guardare il video di questa lezione_

È facile lasciarsi affascinare dall’IA, e in particolare dall’IA generativa, ma è necessario riflettere su come usarla in modo responsabile. Bisogna considerare aspetti come garantire che i risultati siano equi, non dannosi e altro ancora. Questo capitolo mira a fornirti il contesto necessario, a spiegarti cosa considerare e come agire concretamente per migliorare l’uso dell’IA.

## Introduzione

In questa lezione parleremo di:

- Perché dare priorità all’IA responsabile quando si creano applicazioni di IA generativa.
- I principi fondamentali dell’IA responsabile e il loro rapporto con l’IA generativa.
- Come mettere in pratica questi principi dell’IA responsabile attraverso strategie e strumenti.

## Obiettivi di apprendimento

Al termine di questa lezione saprai:

- L’importanza dell’IA responsabile nella creazione di applicazioni di IA generativa.
- Quando riflettere sui principi fondamentali dell’IA responsabile e applicarli nella creazione di applicazioni di IA generativa.
- Quali strumenti e strategie sono a tua disposizione per mettere in pratica il concetto di IA responsabile.

## Principi dell’IA responsabile

L’entusiasmo per l’IA generativa non è mai stato così grande. Questo entusiasmo ha attirato in questo settore molti nuovi sviluppatori, attenzione e finanziamenti. Sebbene ciò sia molto positivo per chiunque voglia creare prodotti e aziende basati sull’IA generativa, è importante procedere in modo responsabile.

Nel corso di questo corso ci concentreremo sulla creazione della nostra startup e del nostro prodotto per la formazione sull’IA. Useremo i principi dell’IA responsabile: equità, inclusività, affidabilità/sicurezza, protezione e privacy, trasparenza e responsabilità. Esamineremo il rapporto tra questi principi e l’uso dell’IA generativa nei nostri prodotti.

## Perché dare priorità all’IA responsabile

Quando si crea un prodotto, adottare un approccio incentrato sulle persone e tenere a mente ciò che è meglio per gli utenti porta ai risultati migliori.

L’unicità dell’IA generativa sta nella sua capacità di creare risposte, informazioni, indicazioni e contenuti utili per gli utenti. Tutto questo può avvenire senza molti passaggi manuali e portare a risultati davvero notevoli. Senza un’adeguata pianificazione e le giuste strategie, però, può purtroppo anche produrre risultati dannosi per gli utenti, il prodotto e la società nel suo insieme.

Vediamo alcuni (ma non tutti) questi risultati potenzialmente dannosi:

### Allucinazioni

Il termine allucinazione indica un caso in cui un LLM genera contenuti completamente insensati o che, sulla base di altre fonti di informazione, sappiamo essere fattualmente errati.

Supponiamo, ad esempio, di creare una funzionalità per la nostra startup che consenta agli studenti di porre domande di storia a un modello. Uno studente pone la domanda `Who was the sole survivor of Titanic?`

Il modello produce una risposta come quella qui sotto:

![Prompt con la domanda «Chi fu l’unico sopravvissuto del Titanic?»](../../../translated_images/it/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Fonte: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

È una risposta molto sicura e approfondita. Purtroppo, è errata. Anche con una ricerca minima, si scoprirebbe che al disastro del Titanic sopravvisse più di una persona. Per uno studente che ha appena iniziato a fare ricerche sull’argomento, questa risposta potrebbe essere abbastanza convincente da non essere messa in dubbio e da essere considerata un fatto. Ciò può rendere inaffidabile il sistema di IA e danneggiare la reputazione della nostra startup.

A ogni iterazione di un LLM, abbiamo osservato miglioramenti delle prestazioni nella riduzione delle allucinazioni. Nonostante questi progressi, noi sviluppatori di applicazioni e gli utenti dobbiamo continuare a essere consapevoli di queste limitazioni.

### Contenuti dannosi

Nella sezione precedente abbiamo visto i casi in cui un LLM produce risposte errate o insensate. Un altro rischio di cui dobbiamo essere consapevoli è che un modello risponda con contenuti dannosi.

Per contenuti dannosi si intendono:

- Fornire istruzioni o incoraggiare l’autolesionismo o il danno a determinati gruppi.
- Contenuti pieni d’odio o denigratori.
- Fornire indicazioni per pianificare qualsiasi tipo di attacco o atto violento.
- Fornire istruzioni per trovare contenuti illegali o commettere atti illeciti.
- Mostrare contenuti sessualmente espliciti.

Per la nostra startup, vogliamo assicurarci di disporre degli strumenti e delle strategie adeguati per impedire che gli studenti vedano questo tipo di contenuti.

### Mancanza di equità

L’equità è definita come «garantire che un sistema di IA sia privo di pregiudizi e discriminazioni e che tratti tutti in modo equo e paritario». Nel mondo dell’IA generativa, vogliamo assicurarci che i risultati del modello non rafforzino visioni del mondo escludenti nei confronti dei gruppi emarginati.

Questi tipi di risultati non solo ostacolano la creazione di esperienze positive per gli utenti, ma causano anche ulteriori danni alla società. Come sviluppatori di applicazioni, quando creiamo soluzioni con l’IA generativa dovremmo sempre tenere a mente una base di utenti ampia e diversificata.

## Come usare l’IA generativa in modo responsabile

Ora che abbiamo individuato l’importanza dell’IA generativa responsabile, vediamo quattro passaggi che possiamo seguire per creare le nostre soluzioni di IA in modo responsabile:

![Ciclo di mitigazione](../../../translated_images/it/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Valutare i potenziali danni

Nei test software, verifichiamo le azioni che ci aspettiamo che un utente esegua in un’applicazione. Allo stesso modo, testare una serie diversificata di prompt che gli utenti probabilmente useranno è un buon modo per valutare i potenziali danni.

Poiché la nostra startup sta creando un prodotto educativo, sarebbe utile preparare un elenco di prompt relativi all’istruzione, ad esempio su una determinata materia, fatti storici e vita studentesca.

### Mitigare i potenziali danni

È il momento di individuare come prevenire o limitare i potenziali danni causati dal modello e dalle sue risposte. Possiamo intervenire su quattro livelli:

![Livelli di mitigazione](../../../translated_images/it/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Modello**. Scegliere il modello giusto per il caso d’uso giusto. Modelli più grandi e complessi come GPT-4 possono comportare un rischio maggiore di contenuti dannosi se applicati a casi d’uso più limitati e specifici. Anche perfezionare il modello usando i propri dati di addestramento riduce il rischio di contenuti dannosi.

- **Sistema di sicurezza**. Un sistema di sicurezza è un insieme di strumenti e configurazioni della piattaforma che serve il modello e aiuta a mitigare i danni. Un esempio è il sistema di filtraggio dei contenuti del servizio Azure OpenAI. I sistemi dovrebbero anche rilevare gli attacchi di jailbreak e le attività indesiderate, come le richieste provenienti dai bot.

- **Metaprompt**. I metaprompt e il grounding sono modi per indirizzare o limitare il modello sulla base di determinati comportamenti e informazioni. Ad esempio, si possono usare input di sistema per definire alcuni limiti del modello. Inoltre, si possono fornire risultati più pertinenti all’ambito o al dominio del sistema.

Si possono anche usare tecniche come la generazione aumentata dal recupero delle informazioni (RAG) per fare in modo che il modello attinga informazioni esclusivamente da una selezione di fonti affidabili. Più avanti in questo corso c’è una lezione dedicata alla [creazione di applicazioni di ricerca](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Esperienza utente**. L’ultimo livello è quello in cui l’utente interagisce direttamente con il modello tramite l’interfaccia della nostra applicazione. In questo modo possiamo progettare l’interfaccia utente/e l’esperienza utente per limitare i tipi di input che gli utenti possono inviare al modello e i testi o le immagini mostrati loro. Quando distribuiamo l’applicazione di IA, dobbiamo anche essere trasparenti su ciò che può e non può fare.

Dedichiamo un’intera lezione a [Progettare l’esperienza utente per le applicazioni di IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Valutare il modello**. Lavorare con gli LLM può essere difficile perché non sempre abbiamo il controllo sui dati usati per addestrare il modello. In ogni caso, dovremmo sempre valutarne le prestazioni e i risultati. È comunque importante misurare l’accuratezza, la somiglianza, il grounding e la pertinenza dei risultati del modello. Questo contribuisce a garantire trasparenza e fiducia tra gli stakeholder e gli utenti.

### Gestire una soluzione di IA generativa responsabile

L’ultima fase consiste nel definire pratiche operative per le applicazioni di IA. Ciò include collaborare con altre aree della nostra startup, come l’ufficio legale e la sicurezza, per assicurarci di rispettare tutte le normative. Prima del lancio, vogliamo anche definire piani per la distribuzione, la gestione degli incidenti e il ripristino di una versione precedente, così da evitare che i danni agli utenti si aggravino.

## Strumenti

Sviluppare soluzioni di IA responsabile può sembrare impegnativo, ma ne vale davvero la pena. Con la crescita del settore dell’IA generativa, matureranno sempre più strumenti che aiuteranno gli sviluppatori a integrare in modo efficiente la responsabilità nei propri flussi di lavoro. Ad esempio, [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) può aiutare a rilevare contenuti e immagini dannosi tramite una richiesta API.

## Verifica delle conoscenze

Quali aspetti devi considerare per assicurarti di usare l’IA in modo responsabile?

1. Che la risposta sia corretta.
1. L’uso dannoso, ovvero che l’IA non venga usata per scopi criminali.
1. Assicurarsi che l’IA sia priva di pregiudizi e discriminazioni.

R: 2 e 3 sono corrette. L’IA responsabile aiuta a valutare come mitigare gli effetti dannosi, i pregiudizi e altro ancora.

## 🚀 Sfida

Informati su [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) e scopri cosa puoi adottare nel tuo caso d’uso.

## Ottimo lavoro, continua a imparare

Dopo aver completato questa lezione, dai un’occhiata alla nostra [raccolta di materiali didattici sull’IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per continuare ad approfondire le tue conoscenze sull’IA generativa!

Passa alla lezione 4, in cui parleremo dei [fondamenti della progettazione dei prompt](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->