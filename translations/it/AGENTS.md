# AGENTS.md

## Panoramica del progetto

Questo repository contiene un programma completo di 21 lezioni che insegna i fondamenti dell’IA generativa e lo sviluppo di applicazioni. Il corso è pensato per principianti e copre tutto, dai concetti di base alla creazione di applicazioni pronte per la produzione.

**Tecnologie principali:**
- Python 3.12+ (Python 3.14.11 consigliato) con librerie: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript con Node.js e librerie: `openai` (Azure OpenAI e Microsoft Foundry Models, entrambi tramite l' `/openai/v1/` endpoint)
- La versione beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK è stato ritirato il 26 agosto 2026; non usarlo: usa l' `openai` SDK con Foundry `/openai/v1/` invece
- Azure OpenAI Service, OpenAI API e Microsoft Foundry Models (GitHub Models è stato ritirato alla fine di luglio 2026)
- Notebook Jupyter per l'apprendimento interattivo
- Dev Containers per un ambiente di sviluppo coerente

**Struttura del repository:**
- 21 directory delle lezioni numerate (00-21) contenenti README, esempi di codice e compiti
- Implementazioni multiple: esempi in Python, TypeScript e talvolta .NET
- Directory delle traduzioni con versioni in oltre 40 lingue
- Configurazione centralizzata tramite il file `.env` (usa `.env.copy` come modello)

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

### Configurazione dell’ambiente Python

Usa Python 3.14.11 per i nuovi ambienti. Python 3.12 è la versione minima supportata.
Crea un ambiente separato per le lezioni, con il proprio file dei requisiti.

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

### Configurazione di Node.js/TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Configurazione del Dev Container (consigliata)

Il repository include una configurazione `.devcontainer` per GitHub Codespaces o VS Code Dev Containers:

1. Apri il repository in GitHub Codespaces o in VS Code con l’estensione Dev Containers
2. Il Dev Container automaticamente:
   - Installa le dipendenze Python da `requirements.txt`
   - Esegue lo script post-creazione (`.devcontainer/post-create.sh`)
   - Configura il kernel Jupyter

## Flusso di lavoro di sviluppo

### Variabili d’ambiente

Tutte le lezioni che richiedono l’accesso alle API usano le variabili d’ambiente definite in `.env`:

- `OPENAI_API_KEY` - Per l'API OpenAI
- `AZURE_OPENAI_API_KEY` - Per Azure OpenAI in Microsoft Foundry (Azure OpenAI Service fa ora parte di Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL dell'endpoint Azure OpenAI (endpoint della risorsa Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nome della distribuzione del modello di completamento chat (predefinito del corso: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nome della distribuzione del modello di embedding (predefinito del corso: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Versione API (predefinita: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Per i modelli Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL di base della risorsa Microsoft Foundry (ad es. `https://<resource-name>.services.ai.azure.com`senza `/models` suffisso) per il catalogo di modelli multi-provider; gli esempi aggiungono `/openai/v1/` e utilizzano l' `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Chiave API di Microsoft Foundry Models (sostituisce la precedente `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Un modello non di ragionamento (ad es. `Llama-3.3-70B-Instruct`) utilizzato dagli `temperature` esempi, poiché i modelli di ragionamento non supportano i controlli di campionamento

### Convenzioni sui modelli (importante)

- **Il modello di chat predefinito è `gpt-5-mini`** - un modello di **ragionamento** attuale e non deprecato. A partire dal 2026, i vecchi modelli «mini» che supportano la temperatura (`gpt-4o-mini`, `gpt-4.1-mini`) sono *in fase di deprecazione*, quindi il programma adotta come standard la famiglia GPT-5.
- **I modelli di ragionamento rifiutano `temperature` e `top_p`**, e usano `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) anziché `max_tokens`. Non **aggiungere** a `temperature`/`top_p`/`max_tokens` agli esempi che chiamano `gpt-5-mini`.
- **Per dimostrare `temperature`**, gli esempi usano un **Llama** modello (`Llama-3.3-70B-Instruct`) tramite l'endpoint Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Guidare i modelli di ragionamento con l'ingegneria dei prompt e i controlli di ragionamento anziché con i parametri di campionamento.
- **Il fine-tuning (la lezione 18)** mantiene `gpt-4.1-mini`: GPT-5 supporta solo il fine-tuning con reinforcement learning (RFT), non il fine-tuning supervisionato (SFT) illustrato lì.
- Le lezioni 20 (Mistral) e 21 (Meta) mantengono `temperature`/`max_tokens` perché hanno come target i modelli Mistral/e Llama, che li supportano.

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

### Lavorare con diversi tipi di lezione

- **"Le lezioni "Learn**: si concentrano sulla documentazione e sui concetti in README.md
- **"Le lezioni "Build**: includono esempi di codice funzionanti in Python e TypeScript
- Ogni lezione ha un README.md con teoria, spiegazioni dettagliate del codice e link ai contenuti video

## Linee guida sullo stile del codice

### Python

- Usare `python-dotenv` per gestire le variabili d'ambiente
- Importare la `openai` libreria per le interazioni con l'API
- Usare `pylint` per il linting (alcuni esempi includono `# pylint: disable=all` per semplicità)
- Seguire le convenzioni di denominazione PEP 8
- Memorizzare le credenziali API nel file `.env` , mai nel codice

### TypeScript

- Usa `dotenv` il pacchetto per le variabili d'ambiente
- Configurazione TypeScript in `tsconfig.json` per ogni app
- Usa `openai` come pacchetto sia per Azure OpenAI che per Microsoft Foundry Models (indirizza il client all' `/openai/v1/` endpoint). Chiama `client.responses.create` per i modelli OpenAI come `gpt-5-mini`; usa `client.chat.completions.create` per i modelli non OpenAI ((ad es. Llama, Mistral)) e per le `temperature` demo
- Usa `nodemon` per lo sviluppo con ricaricamento automatico
- Esegui la build prima dell'avvio: `npm run build` poi `npm start`

### Convenzioni generali

- Mantenere gli esempi di codice semplici e didattici
- Includere commenti che spieghino i concetti chiave
- Il codice di ogni lezione dovrebbe essere autonomo ed eseguibile
- Usare una nomenclatura coerente: `aoai-` prefisso per Azure OpenAI, `oai-` per l'API OpenAI, `githubmodels-` per Microsoft Foundry Models (prefisso legacy mantenuto dall'epoca di GitHub Models)

## Linee guida per la documentazione

### Stile Markdown

- Usa link Markdown descrittivi, con il testo del link tra parentesi quadre e l’URL tra parentesi tonde
- I link relativi devono iniziare con `./` oppure `../`
- Tutti i link ai domini Microsoft devono includere l’ID di tracciamento: `?WT.mc_id=academic-105485-koreyst`
- I link alla directory generata `translations/` non devono includere ID di tracciamento; i file di destinazione devono comunque esistere
- Nessuna localizzazione specifica per paese negli URL (evitare `/en-us/`)
- Immagini archiviate nella `./images` cartella con nomi descrittivi
- Usa caratteri inglesi, numeri e trattini nei nomi dei file

### Supporto alle traduzioni

- Il repository supporta oltre 40 lingue tramite GitHub Actions automatizzate
- Traduzioni archiviate nella `translations/` directory
- Non inviare traduzioni parziali
- Le traduzioni automatiche non sono accettate
- Immagini tradotte archiviate nella `translated_images/` directory

## Test e convalida

### Controlli prima dell'invio

Questo repository usa GitHub Actions per la convalida. Prima di inviare PR:

1. **Controllare i link Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Test manuali**:
   - Testare gli esempi Python: attivare venv ed eseguire gli script
   - Testare gli esempi TypeScript: `npm install`, `npm run build`, `npm start`
   - Verificare che le variabili di ambiente siano configurate correttamente
   - Verificare che le chiavi API funzionino con gli esempi di codice

3. **Esempi di codice**:
   - Assicurarsi che tutto il codice venga eseguito senza errori
   - Testare sia con Azure OpenAI sia con l'API OpenAI, ove applicabile
   - Verificare che gli esempi funzionino con Microsoft Foundry Models, ove supportato

### Test automatizzati

Esegui i test delle utility condivise e i controlli di regressione degli esempi scientifici dalla directory radice del repository:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

I controlli scientifici eseguono il codice dei notebook con librerie numeriche reali e risposte simulate dei
provider. Non verificano la disponibilità dei modelli live, le credenziali o il
comportamento del servizio. Mantieni separati i controlli sui provider live e non includere mai i relativi segreti nei commit.

## Linee guida per le pull request

### Prima dell'invio

1. Testare le modifiche al codice sia in Python sia in TypeScript, ove applicabile
2. Eseguire la convalida Markdown (avviata automaticamente nella PR)
3. Assicurarsi che gli ID di tracciamento siano presenti in tutti gli URL Microsoft
4. Verificare che i link relativi siano validi
5. Verificare che le immagini siano referenziate correttamente

### Formato del titolo della PR

- Usare titoli descrittivi: `[Lesson 06] Fix Python example typo` o `Update README for lesson 08`
- Fare riferimento ai numeri delle issue, ove applicabile: `Fixes #123`

### Descrizione della PR

- Spiegare cosa è stato modificato e perché
- Inserire un link alle issue correlate
- Per le modifiche al codice, specificare quali esempi sono stati testati
- Per le PR di traduzione, includere tutti i file per una traduzione completa

### Requisiti per contribuire

- Firmare il CLA Microsoft (automaticamente alla prima PR)
- Creare un fork del repository nel proprio account prima di apportare modifiche
- Una PR per ogni modifica logica (non combinare correzioni non correlate)
- Quando possibile, mantenere le PR mirate e concise

## Flussi di lavoro comuni

### Aggiungere un nuovo esempio di codice

1. Accedere alla directory della lezione appropriata
2. Creare l'esempio nella sottodirectory `python/` o `typescript/`
3. Seguire la convenzione di denominazione: `{provider}-{example-name}.{py|ts|js}`
4. Testare con credenziali API effettive
5. Documentare le nuove variabili di ambiente nel README della lezione

### Aggiornare la documentazione

1. Modificare README.md nella directory della lezione
2. Seguire le linee guida Markdown (ID di tracciamento, link relativi)
3. Gli aggiornamenti delle traduzioni sono gestiti da GitHub Actions (non modificarli manualmente)
4. Verificare che tutti i link siano validi

### Lavorare con i Dev Container

1. Il repository include `.devcontainer/devcontainer.json`
2. Lo script post-creazione installa automaticamente le dipendenze di Python
3. Le estensioni per Python e Jupyter sono preconfigurate
4. L'ambiente è basato su `mcr.microsoft.com/devcontainers/universal:2.13`, con Python 3.14.11 selezionato dalla funzionalità Python

## Distribuzione e pubblicazione

Questo è un repository didattico: non è previsto alcun processo di distribuzione. Il programma didattico è utilizzato tramite:

1. **Repository GitHub**: accesso diretto al codice e alla documentazione
2. **GitHub Codespaces**: ambiente di sviluppo immediato con configurazione preimpostata
3. **Microsoft Learn**: i contenuti potrebbero essere distribuiti sulla piattaforma didattica ufficiale
4. **docsify**: sito della documentazione generato da Markdown (vedere `docsifytopdf.js` e `package.json`)

### Creare il sito della documentazione

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Risoluzione dei problemi

### Problemi comuni

**Errori di importazione Python**:
- Assicurati che l'ambiente virtuale sia attivato
- Esegui `pip install -r requirements.txt`
- Verifica che la versione di Python sia 3.12 o successiva (3.14.11 consigliata)

**Errori di compilazione TypeScript**:
- Eseguire `npm install` nella directory dell'app specifica
- Verificare che la versione di Node.js sia compatibile
- Se necessario, svuotare `node_modules` e reinstallare

**Errori di autenticazione API**:
- Verificare che il file `.env` esista e contenga i valori corretti
- Verificare che le chiavi API siano valide e non siano scadute
- Assicurarsi che gli URL degli endpoint siano corretti per la propria area geografica

**Variabili di ambiente mancanti**:
- Copiare `.env.copy` in `.env`
- Inserire tutti i valori obbligatori per la lezione a cui si sta lavorando
- Riavviare l'applicazione dopo aver aggiornato `.env`

## Risorse aggiuntive

- [Guida alla configurazione del corso](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Linee guida per contribuire](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Codice di condotta](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Politica di sicurezza](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord di Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Raccolta di esempi di codice avanzati](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Note specifiche del progetto

- Si tratta di un **repository didattico** incentrato sull'apprendimento, non di codice per la produzione
- Gli esempi sono volutamente semplici e incentrati sull'insegnamento dei concetti
- La qualità del codice è bilanciata con la chiarezza didattica
- Ogni lezione è autonoma e può essere completata indipendentemente
- Il repository supporta più provider API: Azure OpenAI, OpenAI, Microsoft Foundry Models e provider offline come Foundry Local e Ollama
- I contenuti sono multilingue e si avvalgono di flussi di lavoro di traduzione automatizzati
- Comunità attiva su Discord per domande e assistenza

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->