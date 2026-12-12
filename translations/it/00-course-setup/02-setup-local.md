# Configurazione locale 🖥️

**Usa questa guida se preferisci eseguire tutto sul tuo laptop.**   
Hai due possibilità: **(A) Python nativo + ambiente virtuale** oppure **(B) Dev Container di VS Code con Docker**.  
Scegli l'opzione che ti sembra più semplice: entrambe seguono le stesse lezioni.

## 1. Prerequisiti

| Strumento               | Versione / Note                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) consigliata; Python 3.12 minimo |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) per gli esempi TypeScript delle lezioni 6-9 e 11 |
| **Git**            | Più recente (incluso con Xcode / Git per Windows / gestore di pacchetti Linux)                   |
| **VS Code**        | Facoltativo ma consigliato <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Solo* per l'opzione B. Installazione gratuita: <https://docs.docker.com/desktop/>                |

> 💡 **Suggerimento** – Verifica gli strumenti in un terminale:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Per gli esempi TypeScript, controlla `node --version` prima di installare le dipendenze. In ogni directory di esempio, esegui `npm ci`, `npm run build`, e `npm start`. Mantieni il compilatore TypeScript 5 incluso: gli esempi usano `ts-node`, che richiede un'API del compilatore non disponibile in TypeScript 7.

Python 3.14 riceve correzioni di bug e di sicurezza dal progetto Python. Python
3.12 e 3.13 continuano a ricevere aggiornamenti di sicurezza, ma non sono il punto di partenza consigliato
per un nuovo ambiente. Consulta lo [stato delle versioni di Python](https://devguide.python.org/versions/)
quando scegli un interprete.

Inizia con la versione consigliata invece di dare per scontato che una versione più recente di Python
abbia pacchetti per ogni lezione. In particolare, la libreria FAISS usata nella lezione 20
richiede una build compatibile con la tua versione di Python e il tuo sistema operativo.

## 2. Opzione A – Python nativo (più rapida)

### Passaggio 1 Clona questo repository

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Passaggio 2 Crea e attiva un ambiente virtuale

Per prima cosa, esegui `python --version` per verificare quale interprete usa il tuo terminale.
Se stai aggiornando un ambiente esistente, creane uno nuovo con la nuova installazione di
Python anziché copiare quello vecchio. Un ambiente virtuale
mantiene separati i pacchetti di questo corso da quelli degli altri progetti.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Il prompt dovrebbe ora iniziare con (.venv)— significa che ti trovi nell'ambiente.

### Passaggio 3 Installa le dipendenze

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Se una lezione ha un proprio `requirements.txt`, crea un ambiente virtuale separato
per quella lezione e installa invece quel file. In questo modo le relative versioni dell'SDK restano raggruppate;
per esempio, la lezione 17 usa uno stack Agent Framework con versioni bloccate separatamente.

Vai alla sezione 3 per le [chiavi API](#3-add-your-api-keys)

## 2. Opzione B – Dev Container di VS Code (Docker)

Abbiamo configurato questo repository e il corso con un [contenitore di sviluppo](https://containers.dev?WT.mc_id=academic-105485-koreyst) che include gli strumenti .NET, Node.js e Java dell'immagine Universal e seleziona Python 3.14.11. La configurazione si trova in `.devcontainer/devcontainer.json`. Quando apri un notebook, seleziona il kernel **Python (del corso GenAI)** .

>**Perché scegliere questa opzione?**
>Ambiente identico a Codespaces; nessuna variazione delle dipendenze.

### Passaggio 0 Installa i componenti aggiuntivi

Docker Desktop: verifica che ```docker --version``` funzioni.
Estensione VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Passaggio 1 Apri il repository in VS Code

File ▸ Apri cartella… → generative-ai-for-beginners

VS Code rileva .devcontainer/ e mostra una richiesta.

### Passaggio 2 Riapri nel container

Fai clic su “Riapri nel container”. La prima build può richiedere alcuni minuti, mentre vengono installati Python e i pacchetti del corso.
Quando appare il prompt del terminale, ti trovi all'interno del container.

## 2. Opzione C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) è un programma di installazione leggero per installare [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python e alcuni pacchetti.
Conda è un gestore di pacchetti che semplifica la configurazione e il passaggio da un ambiente Python all'altro [**e tra i pacchetti. È utile anche per installare pacchetti non disponibili tramite**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) . `pip`.

### Passaggio 0 Installa Miniconda

Segui la [guida all'installazione di MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) per configurarlo.

```bash
conda --version
```

### Passaggio 1 Crea un ambiente virtuale

Usa il file `.devcontainer/environment.yml` fornito nella directory radice del repository.

### Passaggio 2 Popola il file dell'ambiente

Il file seleziona l'ultima patch di Python 3.14 disponibile nel canale `defaults`
. I pacchetti Conda potrebbero arrivare più tardi rispetto a una release di Python.org; usa l'opzione A
se ti serve subito l'interprete Python 3.14.11 esatto.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Passaggio 3 Crea il tuo ambiente Conda

Esegui i comandi riportati di seguito nella/riga di comando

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

### Passaggio 1 Assicurati che Jupyter sia installato

Per avviare Jupyter in locale, apri il terminale/della riga di comando, vai alla directory del corso ed esegui:

```bash
jupyter notebook
```

oppure

```bash
jupyterhub
```

Verrà avviata un'istanza di Jupyter e l'URL per accedervi sarà mostrato nella finestra della riga di comando.

Dopo aver aperto l'URL, dovresti visualizzare l'indice del corso e poter accedere a qualsiasi `*.ipynb` file. Per esempio, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Aggiungi le tue chiavi API

Quando crei qualsiasi tipo di applicazione, è importante mantenere le chiavi API al sicuro. Ti consigliamo di non memorizzare chiavi API direttamente nel codice. Includere questi dati in un repository pubblico potrebbe causare problemi di sicurezza e persino costi indesiderati, se venissero usati da malintenzionati.
Ecco una guida dettagliata per creare un file `.env` per Python e aggiungere le credenziali dei modelli Microsoft Foundry:

> **Nota:** Questa guida usa [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [La lezione 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa lo stesso requisito minimo di versione Python e l'autenticazione Microsoft Entra ID anziché le chiavi API dei modelli; segui la configurazione specifica della lezione. Preferisci lavorare completamente offline? Consulta [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Vai alla directory del progetto**: Apri il terminale o il prompt dei comandi e vai alla directory radice del progetto in cui vuoi creare il file `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Crea il `.env` file**: Usa l'editor di testo che preferisci per creare un nuovo file chiamato `.env`. Se usi la riga di comando, puoi usare `touch` (nei sistemi basati su Unix) oppure `echo` (su Windows):

   Sistemi basati su Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Modifica il `.env` file**: Apri il file `.env` in un editor di testo (ad es. VS Code, Notepad++ o qualsiasi altro editor). Aggiungi le righe seguenti al file, sostituendo i segnaposto con l'endpoint del tuo progetto Microsoft Foundry e la tua chiave API effettivi:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salva il file**: Salva le modifiche e chiudi l'editor di testo.

5. **Installa `python-dotenv`**: Se non l'hai già fatto, dovrai installare il pacchetto `python-dotenv` per caricare le variabili d'ambiente dal file `.env` nella tua applicazione Python. Puoi installarlo con `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carica le variabili d'ambiente nel tuo script Python**: Nel tuo script Python, usa il pacchetto `python-dotenv` per caricare le variabili d'ambiente dal file `.env` :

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

Ecco fatto! Hai creato correttamente un file `.env` , aggiunto le credenziali dei modelli Microsoft Foundry e caricato le variabili nella tua applicazione Python.

🔐 Non eseguire mai il commit di .env: è già incluso in .gitignore.
Le istruzioni complete per i provider sono disponibili in [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. E adesso?

| Voglio…          | Vai a…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Inizia la lezione 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Configurare un provider LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Incontrare altri studenti | [Unisciti al nostro Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Risoluzione dei problemi

| Problema                                   | Soluzione                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Aggiungi Python a PATH o riapri il terminale dopo l'installazione            |
| `pip` impossibile creare i wheel (Windows)       | `pip install --upgrade pip setuptools wheel` quindi riprova.        |
| `ModuleNotFoundError: dotenv`             | Esegui `pip install -r requirements.txt` (ambiente non installato).   |
| La build di Docker non riesce *Spazio esaurito*        | Docker Desktop ▸ *Impostazioni* ▸ *Risorse* → aumenta lo spazio su disco. |
| VS Code continua a chiedere di riaprire         | Potresti avere entrambe le opzioni attive; scegline una: (venv **oppure** container)|
| Errore 401 di OpenAI / errori 429                   | Controlla il `OPENAI_API_KEY` valore / e i limiti di frequenza delle richieste.             |
| Conda non trova la versione di Python richiesta    | Controlla le versioni disponibili nel canale selezionato oppure usa l'opzione A per la release di Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->