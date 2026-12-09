# Configurazione locale 🖥️

**Usa questa guida se preferisci eseguire tutto sul tuo laptop.**   
Hai due possibilità: **(A) Python nativo + ambiente virtuale** oppure **(B) Dev Container di VS Code con Docker**.  
Scegli quella che ti sembra più semplice: entrambe portano alle stesse lezioni.

## 1.  Prerequisiti

| Strumento          | Versione / Note                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (scaricalo da <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) per gli esempi TypeScript nelle lezioni 6-9 e 11 |
| **Git**            | Ultima versione (incluso con Xcode / Git per Windows / gestore pacchetti Linux)                   |
| **VS Code**        | Facoltativo ma consigliato <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Solo* per l'opzione B. Installazione gratuita: <https://docs.docker.com/desktop/>                |

> 💡 **Suggerimento** – Verifica gli strumenti in un terminale:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Per gli esempi TypeScript, controlla `node --version` prima di installare le dipendenze. In ogni directory degli esempi, esegui `npm ci`, `npm run build` e `npm start`. Mantieni il compilatore TypeScript 5 incluso: gli esempi usano `ts-node`, che richiede un'API del compilatore non disponibile in TypeScript 7.

## 2.  Opzione A – Python nativo (la più rapida)

### Passaggio 1  Clona questo repository

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Passaggio 2 Crea e attiva un ambiente virtuale

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Il prompt dovrebbe ora iniziare con (.venv)—significa che ti trovi nell'ambiente.

### Passaggio 3 Installa le dipendenze

```bash
pip install -r requirements.txt
```

Vai alla Sezione 3, [Chiavi API](#3-add-your-api-keys)

## 2. Opzione B – Dev Container di VS Code (Docker)

Abbiamo configurato questo repository e il corso con un [contenitore di sviluppo](https://containers.dev?WT.mc_id=academic-105485-koreyst) dotato di un ambiente di esecuzione universale che supporta lo sviluppo con Python3, .NET, Node.js e Java. La configurazione correlata è definita nel file `devcontainer.json`, che si trova nella cartella `.devcontainer/` alla radice di questo repository.

>**Perché scegliere questa opzione?**
>Ambiente identico a Codespaces; nessuna deriva delle dipendenze.

### Passaggio 0 Installa gli strumenti aggiuntivi

Docker Desktop – verifica che ```docker --version``` funzioni.
Estensione VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Passaggio 1 Apri il repository in VS Code

File ▸ Apri cartella…  → generative-ai-for-beginners

VS Code rileva .devcontainer/ e mostra una richiesta.

### Passaggio 2 Riapri nel contenitore

Fai clic su “Riapri nel contenitore”. Docker crea l'immagine (≈ 3 min la prima volta).
Quando compare il prompt del terminale, ti trovi all'interno del contenitore.

## 2.  Opzione C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) è un programma di installazione leggero per installare [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python e alcuni pacchetti.
Conda è un gestore di pacchetti che semplifica la configurazione e il passaggio tra diversi [**ambienti virtuali**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python e pacchetti. È utile anche per installare pacchetti non disponibili tramite `pip`.

### Passaggio 0  Installa Miniconda

Segui la [guida all'installazione di MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) per configurarlo.

```bash
conda --version
```

### Passaggio 1 Crea un ambiente virtuale

Crea un nuovo file di ambiente (*environment.yml*). Se stai seguendo il corso usando Codespaces, crealo all'interno della directory `.devcontainer`, quindi `.devcontainer/environment.yml`.

### Passaggio 2  Compila il file dell'ambiente

Aggiungi il seguente frammento a `environment.yml`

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

### Passaggio 3 Crea il tuo ambiente Conda

Esegui i comandi seguenti nella riga di comando/terminale

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Consulta la [guida agli ambienti Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) se riscontri problemi.

## 2  Opzione D – Jupyter classico / Jupyter Lab (nel browser)

> **A chi è rivolto?**  
> A chi ama l'interfaccia classica di Jupyter o vuole eseguire notebook senza VS Code.  

### Passaggio 1  Verifica che Jupyter sia installato

Per avviare Jupyter in locale, apri il terminale/la riga di comando, vai alla directory del corso ed esegui:

```bash
jupyter notebook
```

oppure

```bash
jupyterhub
```

Verrà avviata un'istanza di Jupyter e l'URL per accedervi sarà mostrato nella finestra della riga di comando.

Una volta aperto l'URL, dovresti vedere la scaletta del corso e poter navigare fino a qualsiasi file `*.ipynb`. Ad esempio, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Aggiungi le tue chiavi API

È importante mantenere sicure e protette le chiavi API quando si sviluppa qualsiasi tipo di applicazione. Ti consigliamo di non memorizzare le chiavi API direttamente nel codice. Se inserisci questi dati in un repository pubblico, potresti causare problemi di sicurezza e persino costi indesiderati qualora venissero usati da malintenzionati.
Ecco una guida dettagliata su come creare un file `.env` per Python e aggiungere le credenziali di Microsoft Foundry Models:

> **Nota:** Questa guida usa [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [La lezione 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) richiede Python 3.11+ e usa l'autenticazione Microsoft Entra ID anziché le chiavi API del modello; segui le istruzioni di configurazione specifiche della lezione. Preferisci lavorare completamente offline? Consulta [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Vai alla directory del progetto**: apri il terminale o il prompt dei comandi e vai alla directory principale del progetto in cui vuoi creare il file `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Crea il file `.env`**: usa l'editor di testo che preferisci per creare un nuovo file chiamato `.env`. Se usi la riga di comando, puoi usare `touch` (sui sistemi basati su Unix) oppure `echo` (su Windows):

   Sistemi basati su Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Modifica il file `.env`**: apri il file `.env` in un editor di testo (ad es. VS Code, Notepad++ o qualsiasi altro editor). Aggiungi le righe seguenti al file, sostituendo i segnaposto con l'endpoint del tuo progetto Microsoft Foundry e la tua chiave API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salva il file**: salva le modifiche e chiudi l'editor di testo.

5. **Installa `python-dotenv`**: se non l'hai già fatto, dovrai installare il pacchetto `python-dotenv` per caricare le variabili d'ambiente dal file `.env` nella tua applicazione Python. Puoi installarlo usando `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Carica le variabili d'ambiente nello script Python**: nel tuo script Python, usa il pacchetto `python-dotenv` per caricare le variabili d'ambiente dal file `.env`:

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

Ecco fatto! Hai creato correttamente un file `.env`, aggiunto le credenziali di Microsoft Foundry Models e caricato le credenziali nella tua applicazione Python.

🔐 Non eseguire mai il commit di .env: è già incluso in .gitignore.
Le istruzioni complete per i provider sono disponibili in [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Qual è il prossimo passo?

| Vorrei…             | Vai a…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Iniziare la lezione 1 | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Configurare un provider LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Conoscere altri studenti | [Unisciti al nostro Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Risoluzione dei problemi

| Sintomo                                   | Soluzione                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Aggiungi Python a PATH oppure riapri il terminale dopo l'installazione            |
| `pip` non riesce a creare wheel (Windows)       | `pip install --upgrade pip setuptools wheel` e riprova.        |
| `ModuleNotFoundError: dotenv`             | Esegui `pip install -r requirements.txt` (l'ambiente non è stato installato).   |
| La build di Docker non riesce *No space left*        | Docker Desktop ▸ *Settings* ▸ *Resources* → aumenta lo spazio su disco. |
| VS Code continua a chiedere di riaprire         | Potresti avere entrambe le opzioni attive; scegline una (venv **oppure** contenitore)|
| Errori OpenAI 401 / 429                   | Controlla il valore di `OPENAI_API_KEY` / i limiti di frequenza delle richieste.             |
| Errori con Conda                        | Installa le librerie Microsoft AI usando `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->