# AGENTS.md

## Panoramica del progetto

Questo repository contiene un programma completo di 21 lezioni che insegna i fondamenti dell'IA generativa e lo sviluppo di applicazioni. Il corso è pensato per principianti e copre tutto, dai concetti di base alla creazione di applicazioni pronte per la produzione.

**Tecnologie principali:**
- Python 3.12+ (Consigliato Python 3.14.11) con librerie: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript con Node.js e librerie: `openai` (Azure OpenAI e Microsoft Foundry Models, entrambi tramite l'endpoint `/openai/v1/` endpoint)
- La versione beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK è stato ritirato il 2026-08-26; non usarlo: usa l'SDK `openai` con l'endpoint Foundry `/openai/v1/` invece
- Azure OpenAI Service, OpenAI API e Microsoft Foundry Models (GitHub Models è stato ritirato alla fine di luglio 2026)
- Notebook Jupyter per l'apprendimento interattivo
- Dev Containers per un ambiente di sviluppo coerente

**Struttura del repository:**
- 21 directory numerate delle lezioni (00-21) contenenti file README, esempi di codice e compiti
- Implementazioni multiple: esempi in Python, TypeScript e talvolta .NET
- Directory delle traduzioni con versioni in oltre 40 lingue
- Configurazione centralizzata tramite il `.env` file (usa `.env.copy` come modello)

## Comandi di configurazione

### Configurazione iniziale del repository

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Configurazione dell'ambiente Python

Usa Python 3.14.11 per i nuovi ambienti. Python 3.12 è la versione minima supportata.
Crea un ambiente separato per le lezioni che hanno un proprio file dei requisiti.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/Configurazione di TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Configurazione del Dev Container (Consigliato)

Il repository include una `.devcontainer` configurazione per GitHub Codespaces o VS Code Dev Containers:

1. Apri il repository in GitHub Codespaces o in VS Code con l'estensione Dev Containers
2. Il Dev Container eseguirà automaticamente:
   - Installazione delle dipendenze Python da `requirements.txt`
   - Esecuzione dello script post-creazione (`.devcontainer/post-create.sh`)
   - Configurazione del kernel Jupyter

## Flusso di lavoro di sviluppo

### Variabili d'ambiente

Tutte le lezioni che richiedono l'accesso API utilizzano variabili d'ambiente definite in `.env`:

- `OPENAI_API_KEY` - Per OpenAI API
- `OPENAI_IMAGE_MODEL` - Override facoltativo dello snapshot delle immagini OpenAI diretto (predefinito: `gpt-image-2.5-flare-2026-09-08`; il gate del ciclo di vita resta aperto)
- `AZURE_OPENAI_API_KEY` - Per Azure OpenAI in Microsoft Foundry (Azure OpenAI Service ora fa parte di Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL endpoint di Azure OpenAI (Endpoint della risorsa Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nome della distribuzione del modello di testo (candidato del corso: `gpt-6-luna`, versione Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nome della distribuzione del modello di embedding (predefinito del corso: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Distribuzione separata per le immagini della lezione 09; non usare mai la distribuzione di testo
- `AZURE_OPENAI_API_VERSION` - Versione API (predefinita: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Per i modelli Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL di base della risorsa Microsoft Foundry (ad es. `https://<resource-name>.services.ai.azure.com`, senza suffisso `/models` suffisso) per il catalogo dei modelli multi-provider; gli esempi aggiungono `/openai/v1/` e usano l'SDK `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Chiave API di Microsoft Foundry Models (sostituisce il ritirato `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Solo per l'esempio autonomo della ricetta Python della lezione 06: `key` (predefinito) o `entra` usando le credenziali di Azure CLI. Gli altri esempi basati su chiave non leggono questo interruttore.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` distribuzione usata dalla ricetta autonoma della lezione 06 e `temperature` esempi con ragionamento disabilitato
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` distribuzione usata per gli embedding sia dei documenti che delle query nella lezione 20

### Convenzioni per i modelli (importante)

- **Esamina separatamente la deprecazione e il ritiro.** La revisione datata **2026-12-11** è prevista per **2027-06-11**. Registra il provider, il percorso di hosting, la versione esatta, il tipo di distribuzione, la fase del ciclo di vita e le date. Un'etichetta GA o l'assenza di una data non costituiscono una garanzia di supporto. Vedi [la checklist del ciclo di vita del provider](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Il candidato per la migrazione del testo è `gpt-6-luna`**, che usa l'API Responses. Il suo lancio GA verificato su Azure il `2026-09-22` insieme alla normale policy di dodici mesi, determina un limite di deprecazione derivato dalla policy pari a `2027-09-22`; il ritiro programmato è indicato separatamente `2028-03-11`. Questo giustifica il periodo di revisione, non il completamento delle esercitazioni dal vivo. Non dedurre le date soltanto dalle stringhe di versione. La data di ritiro della versione 1 degli embedding non dimostra la disponibilità per i nuovi abbonamenti durante tutto il periodo. OpenAI diretto ha un ciclo di vita separato.
- **Il supporto al campionamento dipende dal modello.** Lezione 04/Gli esercizi 06 usano `gpt-6-luna` tramite Chat Completions con `reasoning_effort="none"`, `temperature`/`top_p` e `max_completion_tokens`. Non inviare `max_tokens` né presumere che altri modelli di ragionamento accettino queste impostazioni.
- **Mantieni utilizzabili i limiti ridotti di output.** Gli esercizi di testo semplici con limiti ristretti di token disabilitano il ragionamento (`reasoning={"effort": "none"}` per Responses). Per gli esercizi che richiedono ragionamento, considera nel budget i token di ragionamento oltre all'output visibile. Conserva tutti gli elementi della risposta quando restituisci i risultati delle funzioni.
- **Mantieni bloccati gli obiettivi non disponibili.** L'esercizio SFT della lezione 18 e le lezioni 20/21 di generazione Mistral/Meta restano bloccati per il periodo di revisione. Il supporto all'inferenza o RFT non sostituisce SFT; un altro publisher non equivale al laboratorio Mistral/Meta. La lezione 20 rigenera tutti i vettori dei documenti/e delle query, oltre al relativo indice FAISS, con la stessa distribuzione di embedding.
- **Le immagini usano una distribuzione e un'API separate.** Il candidato Python della lezione 09/La migrazione TypeScript usa `gpt-image-2.5-flare` con Images API v1, qualità media e output PNG/in base64, senza una versione API datata né la versione legacy `response_format`. Il ciclo di vita esatto e la convalida delle immagini dal vivo restano bloccati; il percorso .NET non è convalidato.
- **Foundry Local non è un endpoint cloud sostituibile direttamente.** La diagnostica del testo verificata con CLI 0.14.0 usa `/v1/chat/completions`, non il cloud `/openai/v1/responses`. L'orizzonte di supporto della versione di anteprima non è definito. Una risposta di testo Phi memorizzata nella cache non convalida embedding, immagini, agenti ospitati, SFT, Mistral o Meta. Non applicare mai le date di ritiro dell'hosting Azure ai pesi scaricati.
- **Mantieni circoscritta la diagnostica locale.** `19-slm/python/foundrylocal-chat.py` individua la porta dinamica del server esistente e un ID modello memorizzato nella cache senza avviare un server né scaricare modelli. Usa l'host nativo, non l'interfaccia loopback di Codespace o container.

### Esecuzione degli esempi Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Esecuzione degli esempi TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Esecuzione dei notebook Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Uso dei diversi tipi di lezione

- **"Lezioni "Learn**: Concentrati sulla documentazione README.md e sui concetti
- **"Lezioni "Build**: Includi esempi di codice funzionanti in Python e TypeScript
- Ogni lezione ha un README.md con teoria, spiegazioni dettagliate del codice e link ai contenuti video

## Linee guida per lo stile del codice

### Python

- Usa `python-dotenv` per la gestione delle variabili d'ambiente
- Importa la libreria `openai` per le interazioni con le API
- Usa `pylint` per l'analisi statica (alcuni esempi includono `# pylint: disable=all` per semplicità)
- Segui le convenzioni di denominazione PEP 8
- Conserva le credenziali API nel file `.env` mai nel codice

### TypeScript

- Usa il pacchetto `dotenv` per le variabili d'ambiente
- Configurazione TypeScript in `tsconfig.json` per ogni app
- Usa il pacchetto `openai` per Azure OpenAI e Microsoft Foundry Models (indirizza il client all'endpoint `/openai/v1/` endpoint). Chiama `client.responses.create` per gli esempi di testo e chiamata di funzioni usando `gpt-6-luna`; usa `client.chat.completions.create` per i modelli specifici del provider e le demo della temperatura configurate esplicitamente
- Usa `nodemon` per lo sviluppo con ricaricamento automatico
- Compila prima di eseguire: `npm run build` poi `npm start`

### Convenzioni generali

- Mantieni gli esempi di codice semplici e didattici
- Includi commenti che spieghino i concetti chiave
- Il codice di ogni lezione deve essere autonomo ed eseguibile
- Usa una denominazione coerente: prefisso `aoai-` per Azure OpenAI, `oai-` per OpenAI API, `githubmodels-` per Microsoft Foundry Models (prefisso legacy mantenuto dall'era GitHub Models)

## Linee guida per la documentazione

### Stile Markdown

- Usa link Markdown descrittivi, con il testo del link tra parentesi quadre e l'URL tra parentesi tonde
- I link relativi devono iniziare con `./` o `../`
- Tutti i link ai domini Microsoft devono includere l'ID di tracciamento: `?WT.mc_id=academic-105485-koreyst`
- I link alla directory generata `translations/` non richiedono ID di tracciamento; i file di destinazione devono comunque esistere
- Nessuna localizzazione specifica per paese negli URL (evita `/en-us/`)
- Immagini archiviate nella cartella `./images` con nomi descrittivi
- Usa caratteri inglesi, numeri e trattini nei nomi dei file

### Supporto alle traduzioni

- Il repository supporta oltre 40 lingue tramite GitHub Actions automatizzate
- Traduzioni archiviate nella directory `translations/` directory
- Non inviare traduzioni parziali
- Le traduzioni automatiche non sono accettate
- Immagini tradotte archiviate nella directory `translated_images/` directory

## Test e convalida

### Controlli prima dell'invio

Questo repository usa GitHub Actions per la convalida. Prima di inviare PR:

1. **Controlla i link Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Test manuali**:
   - Prova gli esempi Python: attiva venv ed esegui gli script
   - Prova gli esempi TypeScript: `npm install`, `npm run build`, `npm start`
   - Verifica che le variabili d'ambiente siano configurate correttamente
   - Controlla che le chiavi API funzionino con gli esempi di codice

3. **Esempi di codice**:
   - Assicurati che tutto il codice venga eseguito senza errori
   - Prova con Azure OpenAI e OpenAI API, se applicabile
   - Verifica che gli esempi funzionino con Microsoft Foundry Models, ove supportato

### Test automatizzati

Esegui i test delle utility condivise e i controlli di regressione degli esempi scientifici dalla radice del repository:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

I controlli scientifici eseguono il codice dei notebook con librerie numeriche reali e risposte sintetiche dei provider
. Non convalidano la disponibilità dei modelli dal vivo, le credenziali o
il comportamento del servizio. Tieni separati i controlli dei provider dal vivo e non inserirne mai i segreti nei commit.
I test delle richieste ai modelli usano l'SDK OpenAI Python reale con un trasporto HTTP simulato;
convalidano la serializzazione delle richieste e la gestione delle risposte, non l'inferenza ospitata.

## Linee guida per le richieste pull

### Prima dell'invio

1. Prova le modifiche al codice sia in Python che in TypeScript, se applicabile
2. Esegui la convalida Markdown (eseguita automaticamente nelle PR)
3. Assicurati che tutti gli URL Microsoft includano gli ID di tracciamento
4. Controlla che i link relativi siano validi
5. Verifica che le immagini siano referenziate correttamente

### Formato del titolo della PR

- Usa titoli descrittivi: `[Lesson 06] Fix Python example typo` oppure `Update README for lesson 08`
- Indica i numeri delle issue, se applicabile: `Fixes #123`

### Descrizione della PR

- Spiega cosa è stato modificato e perché
- Collega le issue correlate
- Per le modifiche al codice, specifica quali esempi sono stati testati
- Per le PR di traduzione, includi tutti i file per una traduzione completa

### Requisiti per contribuire

- Firma il Microsoft CLA (automatico alla prima PR)
- Forka il repository sul tuo account prima di apportare modifiche
- Una PR per ogni modifica logica (non combinare correzioni non correlate)
- Quando possibile, mantieni le PR mirate e di piccole dimensioni

## Flussi di lavoro comuni

### Aggiungere un nuovo esempio di codice

1. Vai alla directory della lezione appropriata
2. Crea l'esempio nella sottodirectory `python/` o `typescript/` sottodirectory
3. Segui la convenzione di denominazione: `{provider}-{example-name}.{py|ts|js}`
4. Prova con credenziali API effettive
5. Documenta nel README della lezione tutte le nuove variabili d'ambiente

### Aggiornare la documentazione

1. Modifica README.md nella directory della lezione
2. Segui le linee guida Markdown (ID di tracciamento, link relativi)
3. L'aggiornamento delle traduzioni è gestito da GitHub Actions (non modificare manualmente)
4. Verifica che tutti i link siano validi

### Uso dei Dev Containers

1. Il repository include `.devcontainer/devcontainer.json`
2. Lo script post-creazione installa automaticamente le dipendenze Python
3. Le estensioni per Python e Jupyter sono preconfigurate
4. L'ambiente è basato su `mcr.microsoft.com/devcontainers/universal:2.13`, con Python 3.14.11 selezionato dalla funzionalità Python

## Distribuzione e pubblicazione

Questo è un repository didattico: non esiste un processo di distribuzione. Il programma è fruito tramite:

1. **Repository GitHub**: Accesso diretto al codice e alla documentazione
2. **GitHub Codespaces**: Ambiente di sviluppo istantaneo con configurazione preimpostata
3. **Microsoft Learn**: I contenuti possono essere ripubblicati sulla piattaforma ufficiale di apprendimento
4. **docsify**: Sito di documentazione creato con Markdown (consulta `docsifytopdf.js` e `package.json`)

### Creazione di un sito di documentazione

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Risoluzione dei problemi

### Problemi comuni

**Errori di importazione Python**:
- Assicurati che l'ambiente virtuale sia attivato
- Esegui `pip install -r requirements.txt`
- Verifica che la versione di Python sia la 3.12 o successiva (si consiglia la 3.14.11)

**Errori di compilazione TypeScript**:
- Esegui `npm install` nella directory dell'app specifica
- Verifica che la versione di Node.js sia compatibile
- Svuota `node_modules` e reinstalla se necessario

**Errori di autenticazione API**:
- Verifica che il file `.env` esista e contenga i valori corretti
- Verifica che le chiavi API siano valide e non siano scadute
- Assicurati che gli URL degli endpoint siano corretti per la tua area geografica

**Variabili di ambiente mancanti**:
- Copia `.env.copy` in `.env`
- Inserisci tutti i valori richiesti per la lezione su cui stai lavorando
- Riavvia l'applicazione dopo l'aggiornamento `.env`

## Risorse aggiuntive

- [Guida alla configurazione del corso](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Linee guida per i contributi](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Codice di condotta](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Informativa sulla sicurezza](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord di Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Raccolta di esempi di codice avanzati](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Note specifiche del progetto

- Questo è un **repository didattico** incentrato sull'apprendimento, non sul codice di produzione
- Gli esempi sono volutamente semplici e incentrati sull'insegnamento dei concetti
- La qualità del codice è bilanciata con la chiarezza didattica
- Ogni lezione è autonoma e può essere completata indipendentemente
- Il repository supporta più provider API: Azure OpenAI, OpenAI, Microsoft Foundry Models e provider offline come Foundry Local e Ollama
- I contenuti sono multilingue e utilizzano flussi di lavoro di traduzione automatizzati
- Una community attiva su Discord per domande e assistenza

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->