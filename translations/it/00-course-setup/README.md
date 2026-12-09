# Per iniziare questo corso

Siamo davvero entusiasti che tu inizi questo corso e scopra cosa ti ispirerà a creare con l’IA generativa!

Per aiutarti ad avere successo, questa pagina illustra i passaggi di configurazione, i requisiti tecnici e dove chiedere aiuto, se necessario.

## Passaggi di configurazione

Per iniziare questo corso, dovrai completare i seguenti passaggi.

### 1. Crea un fork di questo repository

[Crea un fork dell’intero repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) sul tuo account GitHub per poter modificare il codice e completare le sfide. Puoi anche [aggiungere questo repository ai preferiti (🌟)](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) per ritrovarlo più facilmente insieme ai repository correlati.

### 2. Crea un codespace

Per evitare problemi con le dipendenze durante l’esecuzione del codice, ti consigliamo di seguire questo corso in un [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Nel tuo fork: **Code -> Codespaces -> New on main**

![Finestra di dialogo con i pulsanti per creare un codespace](../../../translated_images/it/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Aggiungi un segreto per gli esempi OpenAI

1. ⚙️ Icona a forma di ingranaggio -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Nome OPENAI_API_KEY, incolla la tua chiave, Salva.

Per la [Lezione 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), salta questo passaggio relativo alla chiave API. Gli esempi Python e .NET usano l’accesso con Microsoft Entra ID a un progetto Foundry. Segui le istruzioni specifiche della lezione per configurare le dipendenze e l’ambiente, inclusi Python 3.11+ oppure .NET 8 SDK o versioni successive.

### 3.  E adesso?

| Voglio…          | Vai a…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Iniziare la Lezione 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Lavorare offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Configurare un provider LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Incontrare altri studenti | [Unisciti al nostro Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Risoluzione dei problemi


| Sintomo                                   | Soluzione                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Creazione del container bloccata per > 10 min            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | Il terminale non si è collegato; fai clic su **+** ➜ *bash*                    |
| `401 Unauthorized` da OpenAI            | `OPENAI_API_KEY` errata / scaduta                                |
| VS Code mostra “Dev container mounting…”   | Aggiorna la scheda del browser: a volte Codespaces perde la connessione   |
| Kernel del notebook mancante                   | Menu del notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sistemi basati su Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Modifica il file `.env`**: apri il file `.env` in un editor di testo (ad esempio VS Code, Notepad++ o un altro editor). Aggiungi al file le righe seguenti, sostituendo i segnaposto con l’endpoint e la chiave effettivi dei tuoi modelli Microsoft Foundry (consulta [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) per sapere come ottenerli):

   > **Nota:** usa [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) per i modelli ospitati. La [Lezione 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa Microsoft Entra ID anziché le chiavi API dei modelli; segui le istruzioni di configurazione specifiche della lezione.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salva il file**: salva le modifiche e chiudi l’editor di testo.

5. **Installa `python-dotenv`**: se non l’hai già fatto, dovrai installare il pacchetto `python-dotenv` per caricare le variabili d’ambiente dal file `.env` nella tua applicazione Python. Puoi installarlo usando `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carica le variabili d’ambiente nello script Python**: nel tuo script Python, usa il pacchetto `python-dotenv` per caricare le variabili d’ambiente dal file `.env`:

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

Ecco fatto! Hai creato correttamente un file `.env`, aggiunto le credenziali di Microsoft Foundry Models e caricatole nella tua applicazione Python.

## Come eseguire il corso in locale sul tuo computer

Per eseguire gli esempi Python in locale, [installa Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) e verifica i requisiti della lezione. La Lezione 17 richiede Python 3.11+ e le proprie dipendenze; l’alternativa .NET richiede .NET 8 SDK o versioni successive.

Per usare il repository, devi prima clonarlo:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Una volta completato il checkout, puoi iniziare!

## Passaggi facoltativi

### Installazione di Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) è un programma di installazione leggero per installare [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python e alcuni pacchetti.
Conda è un gestore di pacchetti che semplifica la configurazione e il passaggio tra diversi [**ambienti virtuali**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python e pacchetti. È inoltre utile per installare pacchetti non disponibili tramite `pip`.

Puoi seguire la [guida all’installazione di MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) per configurarlo.

Dopo aver installato Miniconda, devi clonare il [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (se non l’hai già fatto)

Poi devi creare un ambiente virtuale. Per farlo con Conda, crea un nuovo file di ambiente (_environment.yml_). Se stai seguendo il corso con Codespaces, crealo all’interno della directory `.devcontainer`, ovvero `.devcontainer/environment.yml`.

Inserisci nel file di ambiente il frammento seguente:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

Se riscontri errori usando conda, puoi installare manualmente le librerie Microsoft AI usando il seguente comando in un terminale.

```
conda install -c microsoft azure-ai-ml
```

Il file di ambiente specifica le dipendenze necessarie. `<environment-name>` è il nome che vuoi assegnare all’ambiente Conda, mentre `<python-version>` è la versione di Python che vuoi usare. Per la Lezione 17, scegli `3.11` o una versione successiva e installa i requisiti specifici della lezione, invece di affidarti solo a questo ambiente generico.

Fatto questo, puoi creare l’ambiente Conda eseguendo i comandi seguenti nella riga di comando/terminale

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Consulta la [guida agli ambienti Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) in caso di problemi.

### Uso di Visual Studio Code con l’estensione di supporto per Python

Per questo corso consigliamo di usare l’editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) con l’[estensione di supporto per Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installata. Si tratta comunque di un consiglio, non di un requisito obbligatorio

> **Nota**: aprendo il repository del corso in VS Code, puoi configurare il progetto all’interno di un container. Questo è possibile grazie alla [cartella speciale `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) presente nel repository del corso. Ne parleremo più avanti.

> **Nota**: dopo aver clonato e aperto la directory in VS Code, ti verrà suggerito automaticamente di installare un’estensione di supporto per Python.

> **Nota**: se VS Code ti suggerisce di riaprire il repository in un container, rifiuta la richiesta per usare la versione di Python installata localmente.

### Uso di Jupyter nel browser

Puoi anche lavorare al progetto usando l’[ambiente Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direttamente nel browser. Sia Jupyter classico sia [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) offrono un ambiente di sviluppo molto piacevole, con funzioni come il completamento automatico, l’evidenziazione del codice e altro.

Per avviare Jupyter in locale, apri il terminale/la riga di comando, spostati nella directory del corso ed esegui:

```bash
jupyter notebook
```

oppure

```bash
jupyterhub
```

Verrà avviata un’istanza di Jupyter e l’URL per accedervi sarà mostrato nella finestra della riga di comando.

Una volta aperto l’URL, dovresti vedere la struttura del corso e poter accedere a qualsiasi file `*.ipynb`. Ad esempio, `08-building-search-applications/python/oai-solution.ipynb`.

### Esecuzione in un container

Un’alternativa alla configurazione di tutto sul tuo computer o in Codespace è usare un [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). La cartella speciale `.devcontainer` all’interno del repository del corso consente a VS Code di configurare il progetto in un container. Fuori da Codespaces, sarà necessario installare Docker e, a dire il vero, la procedura richiede un po’ di lavoro; perciò la consigliamo solo a chi ha esperienza con i container.

Uno dei modi migliori per proteggere le chiavi API quando si usa GitHub Codespaces è utilizzare i segreti di Codespaces. Consulta la guida alla [gestione dei segreti di Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) per saperne di più.


## Lezioni e requisiti tecnici

Il corso comprende lezioni "Learn", che spiegano i concetti dell’IA generativa, e lezioni "Build", con esempi di codice pratici in **Python** e **TypeScript**, ove possibile.

Per le lezioni di programmazione usiamo Azure OpenAI in Microsoft Foundry. Ti serviranno una sottoscrizione Azure e una chiave API. L’accesso è aperto e non richiede alcuna richiesta: puoi [creare una risorsa Microsoft Foundry e distribuire un modello](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) per ottenere l’endpoint e la chiave.

Ogni lezione di programmazione include anche un file `README.md` in cui puoi visualizzare il codice e i risultati senza eseguire nulla.

## Usare il servizio Azure OpenAI per la prima volta

Se è la prima volta che usi il servizio Azure OpenAI, segui questa guida per [creare e distribuire una risorsa del servizio Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Usare l’API OpenAI per la prima volta

Se è la prima volta che usi l’API OpenAI, segui la guida per [creare e usare l’interfaccia.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Incontra altri studenti

Abbiamo creato dei canali nel nostro [server Discord ufficiale della community AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) per incontrare altri studenti. È un ottimo modo per entrare in contatto con imprenditori, sviluppatori, studenti e chiunque voglia approfondire l’IA generativa, condividendo interessi simili ai tuoi.

[![Unisciti al canale Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Anche il team del progetto sarà su questo server Discord per aiutare gli studenti.

## Contribuisci

Questo corso è un’iniziativa open source. Se noti aspetti da migliorare o problemi, crea una [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) o segnala un [problema su GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Il team del progetto terrà traccia di tutti i contributi. Contribuire a progetti open source è un modo straordinario per costruire la tua carriera nell’IA generativa.

Per la maggior parte dei contributi è necessario accettare un Contributor License Agreement (CLA), che dichiara che hai il diritto di concederci, e che effettivamente ci concedi, i diritti di usare il tuo contributo. Per i dettagli, visita il [sito web del CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Importante: quando traduci i testi in questo repository, assicurati di non usare la traduzione automatica. Verificheremo le traduzioni tramite la community, quindi candidati a tradurre solo nelle lingue che conosci bene.

Quando invii una pull request, un bot CLA determinerà automaticamente se devi fornire un CLA e contrassegnerà la PR di conseguenza (ad esempio con un’etichetta o un commento). Segui semplicemente le istruzioni fornite dal bot. Dovrai farlo una sola volta per tutti i repository che usano il nostro CLA.

Questo progetto ha adottato il [Codice di condotta Open Source di Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Per ulteriori informazioni, leggi le FAQ sul Codice di condotta oppure contatta [Email opencode](mailto:opencode@microsoft.com) per qualsiasi altra domanda o commento.

## Iniziamo

Ora che hai completato i passaggi necessari per seguire questo corso, iniziamo con un’[introduzione all’IA generativa e agli LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->