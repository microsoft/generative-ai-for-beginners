# Per iniziare questo corso

Siamo davvero entusiasti che tu inizi questo corso e di vedere cosa ti ispirerà a creare con l'IA generativa!

Per aiutarti a raggiungere il tuo obiettivo, questa pagina illustra i passaggi di configurazione, i requisiti tecnici e dove chiedere aiuto, se necessario.

## Passaggi di configurazione

Per iniziare questo corso, dovrai completare i seguenti passaggi.

Per prima cosa, scegli dove verrà eseguito il tuo **modello** . Eseguire Python sul tuo portatile non significa
automaticamente che una lezione sia offline: gli esempi cloud continuano a inviare richieste al
provider configurato. Consulta la [guida a provider e ciclo di vita](./03-providers.md?WT.mc_id=academic-105485-koreyst)
prima di scegliere un modello o pagare per una distribuzione.

| Il tuo obiettivo | Punto di partenza |
| --- | --- |
| Usare modelli cloud di Microsoft Foundry | Segui la [configurazione del provider cloud](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Ogni modello richiede una distribuzione, un metodo di autenticazione consentito e una verifica del ciclo di vita. |
| Usare una risorsa Foundry con le chiavi API disabilitate | Usa l'esempio Python senza chiave della [Lezione 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) oppure la configurazione specifica della Lezione 17. Gli altri esempi basati su chiavi richiedono modifiche; il solo accesso alla CLI non cambia il metodo di autenticazione. |
| Esaminare un modello scaricato sul proprio dispositivo | Segui la [diagnostica testuale di Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). È una verifica di anteprima facoltativa, non un sostituto approvato per sei mesi dei laboratori cloud. Eseguila in locale, fuori da Codespaces. |

### 1. Crea un fork di questo repository

[Crea un fork dell'intero repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) sul tuo account GitHub per poter modificare il codice e completare le sfide. Puoi anche [aggiungere una stella a (🌟) questo repository](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) per trovarlo più facilmente, insieme ai repository correlati.

### 2. Crea un codespace

Per evitare problemi di dipendenze durante l'esecuzione del codice, ti consigliamo di seguire questo corso in [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Nel tuo fork: **Code -> Codespaces -> New on main**

![Finestra di dialogo con i pulsanti per creare un codespace](../../../translated_images/it/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Aggiungi un segreto per gli esempi OpenAI

1. ⚙️ Icona a forma di ingranaggio -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Name OPENAI_API_KEY, incolla la chiave e fai clic su Save.

Per la [Lezione 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), salta questo passaggio relativo alla chiave API. Gli esempi Python e .NET usano l'accesso con Microsoft Entra ID a un progetto Foundry. Segui la configurazione specifica della lezione per le dipendenze e l'ambiente, inclusa Python 3.12 o versione successiva (consigliata la 3.14.11) oppure .NET 8 SDK o versione successiva.

### 3. Qual è il prossimo passo?

| Voglio…          | Vai a…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Iniziare la Lezione 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Lavorare offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Configurare un provider LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Incontrare altri studenti | [Unisciti al nostro Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Risoluzione dei problemi


| Sintomo                                   | Soluzione                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Creazione del container bloccata > 10 min            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Il terminale non si è collegato; fai clic su **+** ➜ *bash*                    |
| `401 Unauthorized` da OpenAI            | Errata / scaduta `OPENAI_API_KEY`                                |
| VS Code mostra “Dev container mounting…”   | Aggiorna la scheda del browser: a volte Codespaces perde la connessione   |
| Kernel del notebook mancante                   | Menu Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sistemi basati su Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Modifica il `.env` file**: Apri il `.env` file in un editor di testo (ad esempio VS Code, Notepad++ o qualsiasi altro editor). Aggiungi le righe seguenti al file, sostituendo i segnaposto con l'endpoint e la chiave effettivi di Microsoft Foundry Models (consulta [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) per sapere come ottenerli):

   > **Nota:** Usa [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) per i modelli ospitati. [La Lezione 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa Microsoft Entra ID anziché le chiavi API dei modelli; segui la configurazione specifica della lezione.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salva il file**: Salva le modifiche e chiudi l'editor di testo.

5. **Installa `python-dotenv`**: Se non l'hai già fatto, dovrai installare il `python-dotenv` pacchetto per caricare le variabili d'ambiente dal `.env` file nell'applicazione Python. Puoi installarlo usando `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carica le variabili d'ambiente nello script Python**: Nel tuo script Python, usa il `python-dotenv` pacchetto per caricare le variabili d'ambiente dal `.env` file:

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

Ecco fatto! Hai creato correttamente un `.env` file, aggiunto le credenziali di Microsoft Foundry Models e caricatole nell'applicazione Python.

## Come eseguire il codice in locale sul computer

Per eseguire gli esempi Python in locale, [installa Python 3.14.11](https://www.python.org/downloads/release/python-31411/) e segui la [guida alla configurazione locale](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 è la versione minima richiesta dal corso. La Lezione 17 ha dipendenze specifiche; l'alternativa .NET richiede .NET 8 SDK o versione successiva.

Per usare il repository, devi quindi clonarlo:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Una volta scaricati tutti i file, puoi iniziare!

## Passaggi facoltativi

### Installazione di Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) è un programma di installazione leggero per [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python e alcuni pacchetti.
Conda è un gestore di pacchetti che semplifica la configurazione e il passaggio tra diversi [**ambienti virtuali**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python e pacchetti. È anche utile per installare pacchetti non disponibili tramite `pip`.

Puoi seguire la [guida all'installazione di Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) per configurarlo.

Dopo aver installato Miniconda, devi clonare il [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (se non l'hai già fatto)

Usa il file `.devcontainer/environment.yml` . Seleziona la versione più recente di Python
3.14 disponibile nel canale `defaults` di Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Le versioni di Conda possono essere rilasciate in ritardo rispetto a Python.org. Per usare esattamente Python 3.14.11,
segui l'opzione di installazione nativa di Python nella [guida alla configurazione locale](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Per una lezione con un file dei requisiti specifico, crea un ambiente separato e
installa tali requisiti invece di mescolare stack SDK.

A questo punto, puoi creare l'ambiente Conda eseguendo i comandi seguenti nella/terminale

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consulta la [guida agli ambienti Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) se riscontri problemi.

### Usare Visual Studio Code con l'estensione di supporto per Python

Ti consigliamo di usare l'editor [Visual Studio Code ((VS Code))](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) con l'estensione di supporto per [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installata per questo corso. Si tratta tuttavia di un consiglio, non di un requisito tassativo

> **Nota**: Aprendo il repository del corso in VS Code, puoi configurare il progetto all'interno di un container. Questo è possibile grazie alla [speciale `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) directory presente nel repository del corso. Ne parleremo più avanti.

> **Nota**: Quando cloni e apri la directory in VS Code, verrà suggerito automaticamente di installare un'estensione di supporto per Python.

> **Nota**: Se VS Code ti suggerisce di riaprire il repository in un container, rifiuta la richiesta per usare la versione di Python installata in locale.

### Usare Jupyter nel browser

Puoi anche lavorare al progetto usando l'ambiente [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direttamente nel browser. Sia Jupyter classico sia [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) offrono un ambiente di sviluppo molto pratico, con funzionalità come il completamento automatico, l'evidenziazione del codice e altro.

Per avviare Jupyter in locale, apri il terminale/dalla riga di comando, vai alla directory del corso ed esegui:

```bash
jupyter notebook
```

oppure

```bash
jupyterhub
```

Verrà avviata un'istanza di Jupyter e l'URL per accedervi verrà mostrato nella finestra della riga di comando.

Una volta aperto l'URL, dovresti vedere la struttura del corso e poter navigare fino a qualsiasi `*.ipynb` file. Ad esempio, `08-building-search-applications/python/oai-solution.ipynb`.

### Esecuzione in un container

Un'alternativa alla configurazione di tutto sul computer o in Codespace consiste nell'usare un [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). La speciale `.devcontainer` cartella nel repository del corso permette a VS Code di configurare il progetto all'interno di un container. Al di fuori di Codespaces, sarà necessario installare Docker e, a dire il vero, la procedura richiede un po' di lavoro; perciò la consigliamo solo a chi ha esperienza con i container.

Uno dei modi migliori per proteggere le chiavi API quando usi GitHub Codespaces è ricorrere ai segreti di Codespace. Consulta la [guida alla gestione dei segreti di Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) per saperne di più.


## Lezioni e requisiti tecnici

Il corso comprende lezioni "Learn", che spiegano i concetti dell'IA generativa, e lezioni "Build", con esempi pratici di codice in **Python** e **TypeScript** quando possibile.

Molte lezioni di programmazione usano Azure OpenAI in Microsoft Foundry. Ti servono una sottoscrizione Azure, una distribuzione di un modello idoneo e il metodo di autenticazione supportato
da quell'esempio. L'accesso ai modelli, l'area geografica, la quota e il ciclo di vita variano. Segui la
configurazione del provider
[anziché](./03-providers.md?WT.mc_id=academic-105485-koreyst) presumere che ogni risorsa consenta le chiavi API o che sia possibile distribuire ogni modello del catalogo.
Ogni lezione di programmazione include anche un file

che consente di visualizzare il codice e i risultati senza eseguire nulla. `README.md` Uso del servizio Azure OpenAI per la prima volta

## Se è la prima volta che usi il servizio Azure OpenAI, segui questa guida per

creare e distribuire una risorsa del servizio Azure OpenAI. [Uso dell'API OpenAI per la prima volta](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Se è la prima volta che usi l'API OpenAI, segui la guida per

creare e usare l'interfaccia. [Incontra altri studenti](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Abbiamo creato dei canali nel nostro server ufficiale

AI Community Discord [per incontrare altri studenti. È un ottimo modo per entrare in contatto con imprenditori, sviluppatori, studenti e chiunque voglia migliorare le proprie competenze nell'IA generativa.](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) Unisciti al canale Discord

[![Unisciti al canale Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Anche il team del progetto sarà presente su questo server Discord per aiutare gli studenti.

## Contribuisci

Questo corso è un'iniziativa open source. Se noti margini di miglioramento o problemi, crea una [richiesta pull](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) oppure apri una [segnalazione su GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Il team del progetto terrà traccia di tutti i contributi. Contribuire a progetti open source è un modo straordinario per costruire la tua carriera nell'IA generativa.

Per la maggior parte dei contributi è necessario accettare un Contributor License Agreement ((CLA)) dichiarando di avere il diritto di concederci, e di concederci effettivamente, i diritti di utilizzo del tuo contributo. Per i dettagli, visita il sito [del CLA, il Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Importante: quando traduci il testo di questo repository, assicurati di non usare la traduzione automatica. Verificheremo le traduzioni tramite la community, quindi candidati a tradurre solo nelle lingue che conosci bene.

Quando invii una richiesta pull, un bot CLA determinerà automaticamente se devi fornire un CLA e contrassegnerà la richiesta pull di conseguenza (ad esempio con un'etichetta o un commento). Segui semplicemente le istruzioni fornite dal bot. Dovrai farlo una sola volta per tutti i repository che usano il nostro CLA.

Questo progetto ha adottato il [Codice di condotta Open Source di Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Per ulteriori informazioni, leggi le FAQ sul Codice di condotta o contatta [l'indirizzo email opencode](mailto:opencode@microsoft.com) per qualsiasi altra domanda o commento.

## Iniziamo

Ora che hai completato i passaggi necessari per completare questo corso, iniziamo con un' [introduzione all'IA generativa e agli LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->