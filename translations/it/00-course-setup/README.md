# Per iniziare il corso

Siamo davvero entusiasti che tu stia per iniziare questo corso e non vediamo l’ora di scoprire cosa ti ispirerà a creare con l’IA generativa!

Per aiutarti a raggiungere i tuoi obiettivi, questa pagina descrive i passaggi di configurazione, i requisiti tecnici e dove trovare assistenza, se necessario.

## Passaggi di configurazione

Per iniziare a seguire questo corso, dovrai completare i seguenti passaggi.

### 1. Crea un fork di questo repository

[Crea un fork di tutto questo repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) sul tuo account GitHub per poter modificare il codice e completare le sfide. Puoi anche [aggiungere una stella a (🌟) questo repository](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) per trovare più facilmente questo e gli altri repository correlati.

### 2. Crea un codespace

Per evitare problemi di dipendenze durante l’esecuzione del codice, ti consigliamo di seguire questo corso in un [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Nel tuo fork: **Codice -> Codespaces -> Nuovo su main**

![Finestra di dialogo con i pulsanti per creare un codespace](../../../translated_images/it/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Aggiungi un segreto per gli esempi OpenAI

1. ⚙️ Icona a forma di ingranaggio -> Tavolozza dei comandi -> Codespaces: gestisci i segreti utente -> Aggiungi un nuovo segreto.
2. Nome OPENAI_API_KEY, incolla la tua chiave e fai clic su Salva.

Per [la lezione 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), salta questo passaggio relativo alla chiave API. Gli esempi Python e .NET usano l’accesso con Microsoft Entra ID tramite un progetto Foundry. Segui le istruzioni specifiche della lezione per configurare dipendenze e ambiente, incluso Python 3.12 o versione successiva (è consigliata la versione 3.14.11) oppure .NET 8 SDK o versione successiva.

### 3. E adesso?

| Vorrei…          | Vai a…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Inizia la lezione 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Lavorare offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Configurare un provider LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Conoscere altri partecipanti | [Unisciti al nostro Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Risoluzione dei problemi


| Sintomo                                   | Soluzione                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Creazione del container bloccata > 10 min            | **Codespaces ➜ «Ricrea il container»”**                            |
| `python: command not found`               | Il terminale non si è collegato; fai clic su **+** ➜ *bash*                    |
| `401 Unauthorized` da OpenAI            | Errata / scaduta `OPENAI_API_KEY`                                |
| VS Code mostra «Montaggio del contenitore di sviluppo in corso…»   | Aggiorna la scheda del browser: a volte Codespaces perde la connessione   |
| Kernel del notebook mancante                   | Menu Notebook ➜ **Kernel ▸ Seleziona kernel ▸ Python 3**           |

   Sistemi basati su Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Modifica il `.env` File**: Apri il `.env` file in un editor di testo (ad esempio VS Code, Notepad++ o qualsiasi altro editor). Aggiungi le seguenti righe al file, sostituendo i segnaposto con l’endpoint e la chiave effettivi di Microsoft Foundry Models (consulta [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) per sapere come ottenerli):

   > **Nota:** Usa [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) per i modelli ospitati. [La lezione 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa Microsoft Entra ID anziché le chiavi API dei modelli; segui le istruzioni di configurazione specifiche della lezione.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salva il file**: Salva le modifiche e chiudi l’editor di testo.

5. **Installa `python-dotenv`**: Se non l’hai già fatto, dovrai installare il `python-dotenv` pacchetto per caricare le variabili di ambiente dal `.env` file nella tua applicazione Python. Puoi installarlo usando `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carica le variabili di ambiente nello script Python**: Nel tuo script Python, usa il `python-dotenv` pacchetto per caricare le variabili di ambiente dal `.env` file:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Ecco fatto! Hai creato correttamente un `.env` file, aggiunto le tue credenziali di Microsoft Foundry Models e caricato queste ultime nella tua applicazione Python.

## Come eseguire il corso in locale sul tuo computer

Per eseguire gli esempi Python in locale, [installa Python 3.14.11](https://www.python.org/downloads/release/python-31411/) e segui la [guida alla configurazione locale](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 è la versione minima richiesta dal corso. La lezione 17 ha dipendenze specifiche; l’alternativa .NET richiede .NET 8 SDK o versione successiva.

Per usare il repository, devi quindi clonarlo:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Una volta scaricato tutto, puoi iniziare!

## Passaggi facoltativi

### Installazione di Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) è un programma di installazione leggero per [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python e alcuni pacchetti.
Conda è un gestore di pacchetti che semplifica la configurazione e il passaggio da un ambiente Python all’altro [**ambienti virtuali**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) e tra diversi pacchetti. È utile anche per installare pacchetti non disponibili tramite `pip`.

Puoi seguire la [guida all’installazione di Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) per configurarlo.

Dopo aver installato Miniconda, devi clonare il [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (se non l’hai già fatto)

Usa il file `.devcontainer/environment.yml` fornito. Seleziona l’ultima versione di Python
3.14 disponibile nel canale `defaults` di Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Le versioni di Conda potrebbero essere successive a quelle di Python.org. Per usare esattamente Python 3.14.11,
segui l’opzione per Python nativo nella [guida alla configurazione locale](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Per una lezione con un proprio file dei requisiti, crea un ambiente separato e
installa tali requisiti invece di mescolare gli stack SDK.

A questo punto, puoi creare il tuo ambiente Conda eseguendo i comandi seguenti nella/riga di comando del

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consulta la [guida agli ambienti Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) se riscontri problemi.

### Uso di Visual Studio Code con l’estensione di supporto per Python

Ti consigliamo di usare l’editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) con l’ [estensione di supporto per Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installata per questo corso. Si tratta comunque di un consiglio, non di un requisito obbligatorio

> **Nota**: Aprendo il repository del corso in VS Code, puoi configurare il progetto all’interno di un container. Questo è possibile grazie alla directory [speciale `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) presente nel repository del corso. Ne parleremo più avanti.

> **Nota**: Quando cloni e apri la directory in VS Code, ti verrà suggerito automaticamente di installare un’estensione di supporto per Python.

> **Nota**: Se VS Code ti suggerisce di riaprire il repository in un container, rifiuta la richiesta per usare la versione di Python installata localmente.

### Uso di Jupyter nel browser

Puoi anche lavorare al progetto usando l’ambiente [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direttamente nel browser. Sia Jupyter classico che [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) offrono un ambiente di sviluppo molto pratico, con funzionalità quali completamento automatico, evidenziazione del codice e altro.

Per avviare Jupyter localmente, apri il terminale/della riga di comando, accedi alla directory del corso ed esegui:

```bash
jupyter notebook
```

oppure

```bash
jupyterhub
```

Verrà avviata un’istanza di Jupyter e l’URL per accedervi verrà mostrato nella finestra della riga di comando.

Dopo aver aperto l’URL, dovresti vedere la struttura del corso e poter navigare in qualsiasi `*.ipynb` file. Ad esempio, `08-building-search-applications/python/oai-solution.ipynb`.

### Esecuzione in un container

Un’alternativa alla configurazione completa sul tuo computer o in Codespace è usare un [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). La cartella `.devcontainer` speciale nel repository del corso consente a VS Code di configurare il progetto all’interno di un container. Al di fuori di Codespaces, sarà necessario installare Docker e, a dire il vero, la procedura richiede un po’ di lavoro: la consigliamo quindi solo a chi ha esperienza con i container.

Uno dei modi migliori per proteggere le chiavi API quando usi GitHub Codespaces è utilizzare i segreti di Codespaces. Consulta la [guida alla gestione dei segreti di Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) per saperne di più.


## Lezioni e requisiti tecnici

Il corso include lezioni «Impara», che spiegano i concetti dell’IA generativa, e lezioni «Crea», con esempi pratici di codice in **Python** e **TypeScript** ove possibile.

Per le lezioni di programmazione usiamo Azure OpenAI in Microsoft Foundry. Ti serviranno una sottoscrizione Azure e una chiave API. L’accesso è aperto, senza bisogno di presentare una richiesta: puoi [creare una risorsa Microsoft Foundry e distribuire un modello](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) per ottenere l’endpoint e la chiave.

Ogni lezione di programmazione include anche un `README.md` file in cui puoi consultare il codice e i risultati senza eseguire nulla.

## Usare Azure OpenAI per la prima volta

Se è la prima volta che usi il servizio Azure OpenAI, segui questa guida per [creare e distribuire una risorsa del servizio Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Usare l’API OpenAI per la prima volta

Se è la prima volta che usi l’API OpenAI, segui la guida per [creare e usare l’interfaccia.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Conosci altri partecipanti

Abbiamo creato dei canali nel nostro server ufficiale [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) per conoscere altri partecipanti. È un ottimo modo per entrare in contatto con imprenditori, creatori, studenti e chiunque voglia migliorare le proprie competenze nell’IA generativa.

[![Unisciti al canale Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Anche il team del progetto sarà presente su questo server Discord per aiutare i partecipanti.

## Contribuisci

Questo corso è un’iniziativa open source. Se noti aree da migliorare o problemi, invia una [richiesta pull](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) oppure apri una [segnalazione su GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Il team del progetto seguirà tutti i contributi. Contribuire a progetti open source è un modo straordinario per costruire la tua carriera nell’IA generativa.

Per la maggior parte dei contributi è necessario accettare un Contributor License Agreement (CLA) in cui dichiari di avere il diritto di concederci, e di concederci effettivamente, i diritti per utilizzare il tuo contributo. Per i dettagli, visita [il sito del CLA (Contributor License Agreement)](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Importante: quando traduci il testo in questo repository, assicurati di non usare la traduzione automatica. Verificheremo le traduzioni con la community, quindi candidati come volontario solo per le lingue che conosci bene.

Quando invii una richiesta pull, un bot CLA determinerà automaticamente se devi fornire un CLA e contrassegnerà la richiesta di conseguenza (ad esempio, con un’etichetta o un commento). Segui semplicemente le istruzioni fornite dal bot. Dovrai farlo una sola volta per tutti i repository che usano il nostro CLA.

Questo progetto ha adottato il [Codice di condotta open source di Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Per ulteriori informazioni, leggi le FAQ sul Codice di condotta o contatta [l’indirizzo email opencode](mailto:opencode@microsoft.com) per qualsiasi altra domanda o commento.

## Iniziamo

Ora che hai completato i passaggi necessari per seguire questo corso, iniziamo con un’ [introduzione all’IA generativa e agli LLM.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->