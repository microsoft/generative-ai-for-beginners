# Configurazione locale 🖥️

**Usa questa guida se preferisci eseguire tutto sul tuo laptop.**   
Hai due possibilità: **(A) Python nativo + ambiente virtuale** oppure **(B) Dev Container di VS Code con Docker**.  
Scegli l'opzione che ti sembra più semplice: entrambe ti permettono di seguire le stesse lezioni.

**Il codice locale e l'inferenza locale sono due cose diverse.** Le opzioni seguenti installano gli
strumenti del corso sul tuo computer; gli esempi cloud richiedono comunque il rispettivo provider. Per l'inferenza
sul dispositivo, usa l'ambiente nativo e il [controllo diagnostico di Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces non può raggiungere l'indirizzo di loopback del tuo laptop e, in un container,
`localhost` si riferisce al container, non alla macchina host.

## 1. Prerequisiti

| Strumento               | Versione / Note                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) consigliato; minimo Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) per gli esempi TypeScript delle lezioni 6-9 e 11 |
| **Git**            | Ultima versione (incluso con Xcode / Git per Windows / gestore pacchetti Linux)                   |
| **VS Code**        | Facoltativo ma consigliato <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Solo* per l'opzione B. Installazione gratuita: <https://docs.docker.com/desktop/>                |

> 💡 **Suggerimento** – Verifica gli strumenti in un terminale:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Per gli esempi TypeScript, controlla `node --version` prima di installare le dipendenze. Nella directory di ciascun esempio, esegui `npm ci`, `npm run build`, quindi `npm start`. Mantieni il compilatore TypeScript 5 incluso: gli esempi usano `ts-node`, che richiede un'API del compilatore non disponibile in TypeScript 7.

Python 3.14 riceve correzioni di bug e di sicurezza dal progetto Python. Python
3.12 e 3.13 continuano a ricevere aggiornamenti di sicurezza, ma non sono il punto di partenza consigliato
per un nuovo ambiente. Consulta lo stato delle versioni di [Python](https://devguide.python.org/versions/)
quando scegli un interprete.

Inizia con la versione consigliata, invece di presumere che una versione più recente di Python
abbia pacchetti per tutte le lezioni. In particolare, la libreria FAISS usata nella lezione 20
richiede una build compatibile con la tua versione di Python e il tuo sistema operativo.

## 2. Opzione A – Python nativo (più rapida)

### Passaggio 1: clona questo repository

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Passaggio 2: crea e attiva un ambiente virtuale

Per prima cosa, esegui `python --version` per controllare quale interprete usa il tuo terminale.
Se stai aggiornando un ambiente esistente, creane uno nuovo con la nuova installazione di
Python invece di copiare il vecchio ambiente. Un ambiente virtuale
mantiene i pacchetti di questo corso separati da quelli degli altri progetti.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Il prompt dovrebbe ora iniziare con (.venv)— significa che ti trovi nell'ambiente virtuale.

### Passaggio 3: installa le dipendenze

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Se una lezione ha un proprio file `requirements.txt`, crea un ambiente virtuale separato
per quella lezione e installa quel file. In questo modo le versioni dell'SDK restano compatibili;
per esempio, la lezione 17 usa uno stack Agent Framework con versioni bloccate separatamente.

Vai direttamente alla sezione 3 per le [chiavi API](#3-add-your-api-keys)

## 2. Opzione B – Dev Container di VS Code (Docker)

Abbiamo configurato questo repository e il corso con un [container di sviluppo](https://containers.dev?WT.mc_id=academic-105485-koreyst) che include gli strumenti .NET, Node.js e Java dell'immagine Universal e seleziona Python 3.14.11. La configurazione si trova in `.devcontainer/devcontainer.json`. Quando apri un notebook, seleziona il kernel **Python (del corso GenAI)** .

>**Perché scegliere questa opzione?**
>Ambiente identico a Codespaces, senza differenze nelle dipendenze.

### Passaggio 0: installa gli strumenti aggiuntivi

Docker Desktop: verifica che ```docker --version``` funzioni.
Estensione VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Passaggio 1: apri il repository in VS Code

File ▸ Apri cartella… → generative-ai-for-beginners

VS Code rileva .devcontainer/ e mostra una richiesta.

### Passaggio 2: riapri nel container

Fai clic su «Riapri nel container». La prima compilazione può richiedere diversi minuti mentre vengono installati Python e i pacchetti del corso.
Quando compare il prompt del terminale, ti trovi nel container.

## 2. Opzione C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) è un programma di installazione leggero per installare [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python e alcuni pacchetti.
Conda è un gestore di pacchetti che semplifica la configurazione e il passaggio tra diversi ambienti Python [**virtuali**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) e pacchetti. È utile anche per installare pacchetti non disponibili tramite `pip`.

### Passaggio 0: installa Miniconda

Segui la [guida all'installazione di Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) per configurarlo.

```bash
conda --version
```

### Passaggio 1: crea un ambiente virtuale

Usa il file `.devcontainer/environment.yml` fornito dalla directory principale del repository.

### Passaggio 2: compila il file dell'ambiente

Il file seleziona l'ultima versione correttiva di Python 3.14 disponibile nel canale `defaults`
di Conda. I pacchetti Conda possono essere resi disponibili più tardi rispetto a una release di Python.org; usa l'opzione A
se hai bisogno subito dell'interprete Python 3.14.11 esatto.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Passaggio 3: crea l'ambiente Conda

Esegui i comandi seguenti nel/terminale della riga di comando

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consulta la [guida agli ambienti Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) se riscontri problemi.

## 2. Opzione D – Jupyter classico / Jupyter Lab (nel browser)

> **A chi è rivolto?**  
> A chi ama l'interfaccia classica di Jupyter o vuole eseguire notebook senza VS Code.  

### Passaggio 1: assicurati che Jupyter sia installato

Per avviare Jupyter in locale, apri il terminale/della riga di comando, spostati nella directory del corso ed esegui:

```bash
jupyter notebook
```

oppure

```bash
jupyterhub
```

Verrà avviata un'istanza di Jupyter e l'URL per accedervi sarà mostrato nella finestra della riga di comando.

Dopo aver aperto l'URL, dovresti vedere la struttura del corso e poter accedere a qualsiasi `*.ipynb` file. Per esempio, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Aggiungi le chiavi API

Mantenere al sicuro le chiavi API è importante quando si sviluppa qualsiasi tipo di applicazione. Ti consigliamo di non salvare direttamente le chiavi API nel codice. Il commit di questi dati in un repository pubblico potrebbe causare problemi di sicurezza e persino costi indesiderati, se venissero usati da malintenzionati.
Ecco una guida passo passo per creare un `.env` file per Python e aggiungere le credenziali di Microsoft Foundry Models:

> **Nota:** Questa sezione configura gli esempi di Microsoft Foundry Models [con autenticazione tramite chiave](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) . Se la tua risorsa disabilita le chiavi API, non abilitarle solo per seguire il corso: usa la configurazione [senza chiave della lezione 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) oppure [della lezione 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local non richiede una chiave cloud, ma i download iniziali del modello/richiedono una connessione di rete e il periodo di supporto dell'anteprima non è ancora stato verificato.

1. **Vai alla directory del progetto**: Apri il terminale o il prompt dei comandi e spostati nella directory principale del progetto in cui vuoi creare il `.env` file.

   ```bash
   cd path/to/your/project
   ```

2. **Crea il `.env` file**: Usa l'editor di testo che preferisci per creare un nuovo file chiamato `.env`. Se usi la riga di comando, puoi usare `touch` (sui sistemi basati su Unix) oppure `echo` (su Windows):

   Sistemi basati su Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Modifica il `.env` file**: Apri il file `.env` in un editor di testo (ad esempio VS Code, Notepad++ o qualsiasi altro editor). Aggiungi al file le righe seguenti, sostituendo i segnaposto con l'endpoint del progetto Microsoft Foundry e la chiave API effettivi:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salva il file**: Salva le modifiche e chiudi l'editor di testo.

5. **Installa `python-dotenv`**: Se non l'hai già fatto, dovrai installare il pacchetto `python-dotenv` per caricare le variabili d'ambiente dal file `.env` nella tua applicazione Python. Puoi installarlo con `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carica le variabili d'ambiente nello script Python**: Nel tuo script Python, usa il pacchetto `python-dotenv` per caricare le variabili d'ambiente dal file `.env` :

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

Ecco fatto! Hai creato correttamente un file `.env` , aggiunto le credenziali di Microsoft Foundry Models e caricato le variabili nell'applicazione Python.

🔐 Non eseguire mai il commit di .env: è già incluso in .gitignore.
Le istruzioni complete dei provider sono disponibili in [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Qual è il prossimo passo?

| Voglio…          | Vai a…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Iniziare la lezione 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Configurare un provider LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Incontrare altri studenti | [Unisciti al nostro Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Risoluzione dei problemi

| Problema                                   | Soluzione                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Aggiungi Python a PATH oppure riapri il terminale dopo l'installazione            |
| `pip` impossibile compilare le wheel (Windows)       | `pip install --upgrade pip setuptools wheel` e riprova.        |
| `ModuleNotFoundError: dotenv`             | Esegui `pip install -r requirements.txt` (l'ambiente non è stato installato).   |
| La compilazione di Docker non riesce *Spazio esaurito*        | Docker Desktop ▸ *Impostazioni* ▸ *Risorse* → aumenta lo spazio su disco. |
| VS Code continua a chiedere di riaprire         | Potresti avere entrambe le opzioni attive; scegline una (ambiente virtuale **oppure** container)|
| Errore 401 di OpenAI / Errori 429                   | Controlla il valore `OPENAI_API_KEY` della chiave / e i limiti di frequenza delle richieste.             |
| Conda non trova la versione di Python richiesta    | Controlla le versioni disponibili nel canale selezionato oppure usa l'opzione A per installare la versione di Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->