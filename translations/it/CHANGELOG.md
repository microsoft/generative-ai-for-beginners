# Registro delle modifiche

Tutte le modifiche degne di nota al curriculum Generative AI for Beginners sono documentate in questo file.

Il formato si basa su [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Poiché si tratta di un
curriculum didattico anziché di un pacchetto software con versioni, le voci sono raggruppate per data.

## [2026-12-04] — Aggiornamento dello sviluppo di agenti nella lezione 17

### Modificato

- Microsoft Agent Framework è diventato il framework principale della lezione 17, sostituendo i vecchi
  tutorial su executor e progetti di ricerca con Foundry Models, cicli di vita degli agenti gestiti,
  autorizzazioni degli strumenti, osservabilità e un flusso di lavoro per una start-up nel settore dell'istruzione.
- Aggiunti esempi con Python 3.11+ bloccato e un equivalente .NET che usa Entra ID, strumenti tipizzati
  e sessioni persistenti; aggiornate le istruzioni di configurazione condivise e il testo alternativo delle immagini.
- Segnalati per la rigenerazione tramite workflow le traduzioni generate e i metadati delle immagini;
  i file tradotti rimangono invariati.

## [2026-11-03] — Migrazione dall'SDK Azure AI Inference ritirato

### Modificato

- La versione beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) dell'SDK è stata
  [ritirata il 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Gli esempi Microsoft Foundry Models nelle lezioni 04, 06, 07, 08, 11 e 21 (`githubmodels-*` e
  `js-githubmodels`) ora usano l'SDK stabile `openai` con l'endpoint Foundry: `/openai/v1/` per
  `client.responses.create()` per `gpt-5-mini`, e `client.chat.completions.create()` per le
  Llama `temperature` demo e i modelli Llama della lezione 21. L'esempio JS di chiamata agli strumenti della lezione 11 ora usa
  Responses API `function_call` / `function_call_output` elementi.
- `AZURE_INFERENCE_ENDPOINT` è ora l'URL di base della risorsa Foundry
  (`https://<resource-name>.services.ai.azure.com`, senza `/models` suffisso); gli esempi aggiungono `/openai/v1/`.
- Rimosso `azure-ai-inference` da `requirements.txt`, `pyproject.toml`, e il contenitore di sviluppo
  ambiente, e `@azure-rest/ai-inference` / `@azure/core-auth` dai file root e
  `js-githubmodels` `package.json` file. Portato il requisito minimo di Python `openai` a `>=1.66.0` (Responses API).

## [2026-07-16] — Convalida dei contenuti e risorse per le immagini della lezione 09

### Modificato

- **Lezione 10 (app AI low-code):** aggiornati due collegamenti obsoleti a `docs.microsoft.com/powerapps/...` Dataverse
  con quelli correnti, `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verificati e funzionanti).
- **Lezione 17 (agenti AI):** modernizzato un esempio datato di modello (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) e un nome segnaposto per la distribuzione nell'esempio Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Root `README.md`:** aggiunto il `?WT.mc_id=academic-105485-koreyst` ID di tracciamento mancante al collegamento
  *Microsoft for Startups* .
- **Risorse immagini della lezione 09** rigenerate con il `gpt-image` modello: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, e
  `images/startup.png` (l'immagine prima dell'esempio di modifica/dopo è stata prodotta tramite una vera
  `client.images.edit` chiamata con una maschera generata).

### Convalidato

- Verificati i README delle lezioni 01, 03, 05, 12, 14 e 16: tutti aggiornati con la (nomenclatura corretta di Microsoft Foundry
  e i collegamenti); non sono state necessarie modifiche.
- Eseguita la convalida completa del markdown su tutti i 41 file markdown inclusi nel repository (escluse le traduzioni) per rilevare
  percorsi di documentazione obsoleti, `/en-us/` localizzazioni Microsoft, nomi di/modelli di prodotto non aggiornati, ID di tracciamento
  mancanti e collegamenti relativi non funzionanti/alle immagini. Solo la singola *Microsoft for Startups* lacuna nell'ID di tracciamento era
  da correggere; tutti gli altri avvisi erano falsi positivi confermati (collegamenti alle traduzioni generate automaticamente,
  segnaposto commentati e URL strutturali di terze parti `/en/` strutturali).

## [2026-07-15] — Lezione 09 (Applicazioni di immagini) Riscrittura per i modelli GPT Image

### Modificato

- **Riscritta la lezione 09 «Creazione di applicazioni per la generazione di immagini"** basandola sull'attuale **`gpt-image`**
  famiglia di modelli (predefinita **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` anch'essa disponibile a livello generale), sostituendo i contenuti
  obsoleti su DALL·E 2/e 3. Correzioni principali:
  - `gpt-image` i modelli restituiscono l'immagine in **base64 (`b64_json`)**, e non come URL. Aggiornati tutti gli esempi per
    `base64.b64decode(...)` anziché scaricare un'immagine `url` con `requests`.
  - Aggiornata la versione dell'API immagini a `2025-04-01-preview`.
  - Sostituita la sezione inventata sulla «temperatura» (i modelli di immagini non accettano `temperature`) e la sezione
    sulle sole **variazioni di immagini DALL·E-2** con una sezione sulla **modifica delle immagini** (e sulle maschere/per l'inpainting) .
  - Aggiornati `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, entrambi i
    notebook degli esercizi (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)e il notebook .NET `.dib` .

### Rimosso

- Eliminati gli obsoleti `python/aoai-app-variation.py` e gli `python/oai-app-variation.py` esempi
  (`images.create_variation` sono disponibili solo per DALL·E-2 e non sono supportati da `gpt-image`).
- Eliminate 4 risorse immagine orfane associate alla sezione rimossa sul confronto della temperatura
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Rimossa l'inutile `requests` dipendenza dagli esempi Python e dal file requirements della lezione.

### Convalidato

- Eseguiti `aoai-app.py` end-to-end con un modello distribuito e verificato che il flusso di decodifica `gpt-image-1.5` del base64
  e salvataggio/produca un PNG. Verificata la validità JSON dei notebook.

## [2026-07-14] — Aggiornamento del modello predefinito e indicazioni sui modelli di ragionamento

### Modificato

- **Modello di chat predefinito `gpt-4o-mini` → `gpt-5-mini`** negli esempi eseguibili, nella
  documentazione e nella configurazione del curriculum. La modifica è stata determinata dallo stato del ciclo di vita dei modelli: in Microsoft Foundry,
  `gpt-4o-mini` (verrà ritirato il 2026-10-01) e l'intera `gpt-4.1` famiglia (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, verrà ritirata il 2026-10-14) sono **in fase di deprecazione**, mentre la **famiglia GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) è disponibile a livello generale** (verrà ritirata il 2027-02-06). Aggiornati:
  - `.env.copy`, `00-course-setup/03-providers.md` (la distribuzione consigliata e i `az cognitiveservices`
    comandi di distribuzione), e i README delle lezioni 04, 06, 07 e 15.
  - Esempi Python della lezione 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) e script della lezione 08.
  - TypeScript / esempi JavaScript delle lezioni 06, 07 e 11, e i `.dib` notebook .NET delle
    lezioni 06 e 07.
  - Notebook degli esercizi delle lezioni 04, 06, 07 e 11 (celle di codice), oltre agli `shared/python/api_utils.py`
    esempi nei docstring.
- **Indicazioni sui parametri dei modelli di ragionamento (nuovo).** `gpt-5-mini` è un modello di *ragionamento* : non **supporta**
  e usa `temperature`/`top_p`, ma usa `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) invece di `max_tokens`. Di conseguenza:
  - Rimosso `temperature`/`top_p`/`max_tokens` dagli esempi che ora usano come predefinito `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README RAG della lezione 15).
  - Aggiunta una **"I modelli di ragionamento non usano `temperature`"** nota alla lezione 06, che spiega che
    i modelli di ragionamento sono guidati tramite **prompt engineering e controlli del ragionamento** anziché tramite
    parametri di campionamento, che invece `temperature`/`top_p` rimangono validi per i modelli che non usano il ragionamento
    (GPT-4.x, Mistral, Llama, Phi, modelli aperti).
- **`gpt-5-mini` non viene usato per il tutorial di fine-tuning (lezione 18).** GPT-5 supporta solo il
  fine-tuning con apprendimento per rinforzo (RFT); il tutorial di fine-tuning supervisionato della lezione 18 (SFT) mantiene
  `gpt-4.1-mini`, che supporta SFT/DPO.
- **Le demo sulla temperatura usano un modello Llama.** Per continuare a mostrare `temperature` (quali modelli di ragionamento
  rifiutano), viene usato un modello `Llama-3.3-70B-Instruct` tramite l'endpoint Foundry Models. Aggiunta una nuova
  `AZURE_INFERENCE_CHAT_MODEL` variabile a `.env.copy`; i notebook della lezione 04 e/06 `githubmodels` gli
  esempi `06` `js-githubmodels` la leggono (con fallback a `Llama-3.3-70B-Instruct`) e mantengono le loro
  `temperature`/`top_p`/`max_tokens` demo.
- **Esempi JS / ed esempi .NET aggiornati a GPT-5.** Rimosso `temperature`/`top_p`/`max_tokens` dagli esempi GPT-5
  in (`06` `recipe-app` TypeScript, `06` `.dib` .NET, il che aumenta anche `MaxOutputTokenCount`
  per evitare che l'output del ragionamento venga troncato). L'esempio `06` `js-githubmodels` usa ora Llama per mantenere la sua
  demo sulla temperatura. Il file `.dib` indica che `Azure.AI.Inference` + un modello Llama è il modo per
  mostrare `Temperature` in .NET.
- Mantenuti `gpt-4o-mini` / `gpt-5-mini` dove sono ancora corretti: `tiktoken` i riferimenti alla codifica dei token
  elenchi di disponibilità nel catalogo dei modelli e modelli vocali della lezione 02 (`gpt-4o-transcribe`).
- Gli esempi Mistral della lezione 20 (Mistral) e Meta della lezione 21 (Meta) mantengono `temperature`/`max_tokens` perché si rivolgono ai
  modelli Mistral/e Llama, che supportano questi parametri.

## [2026-07-06] — Aggiornamento di modernizzazione dei contenuti

Un aggiornamento esteso per mantenere il curriculum accurato per il 2026: API moderne, nomi di prodotto e
modelli aggiornati, indicazioni aggiornate sui provider e nuovi strumenti per l'esperienza degli sviluppatori.

### Aggiunto

- **Microsoft Agent Framework** sezione nella lezione `17-ai-agents` che illustra agenti di chat singoli,
  strumenti,/chiamate di funzione, Azure OpenAI (Microsoft Foundry) configurazione e orchestrazione di workflow
  multi-agente (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** documentato come provider offline / sul dispositivo (insieme a Ollama) in
  `00-course-setup/03-providers.md` e nella lezione `19-slm`.
- **Workflow di integrazione continua**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (applicati al `shared/`
    modulo mantenuto, consultivi nel resto del curriculum), un controllo ESLint consultivo e un job pytest.
  - `.github/workflows/security.yml` — Analisi CodeQL (Python + JavaScript/TypeScript) e
    revisione delle dipendenze sulle pull request.
- **Suite di test** con `tests/` — 41 test pytest che coprono il modulo di utilità condiviso.
- **Competenza di migrazione da Azure OpenAI a Responses API** in
  `.github/skills/azure-openai-to-responses/` usata come guida per la migrazione dell'API.

### Modificato

- **API Chat Completions → Responses API** in tutti gli esempi di chat Python e TypeScript
  (`client.responses.create(...)` → `response.output_text`), incluse le lezioni 04, 06, 07, 11,
  15 e 18, oltre ai rispettivi README.
- **GitHub Models → Microsoft Foundry Models** in tutto il testo, nei link e negli esempi. GitHub Models
  cesserà di essere disponibile alla fine di luglio 2026; gli esempi ora puntano al catalogo dei modelli Microsoft Foundry e utilizzano
  le `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` variabili d'ambiente.
- **`.env.copy`, `AGENTS.md`, e la documentazione dei provider** aggiornata per riflettere che Azure OpenAI fa ora parte
  di Microsoft Foundry e che la versione API predefinita è stata aggiornata a `2024-10-21`.
- **Esempi TypeScript** (lezioni 06, 07, 08, 11) sono stati migrati dal deprecato `@azure/openai`
  SDK beta al `openai` pacchetto (le app di chat usano l'API Responses; l'app di ricerca usa il
  client di embedding).
- **.Notebook .NET** (`dotnet/*.dib`) standardizzati su `Azure.AI.OpenAI` **2.1.0**: le lezioni 06 e 07
  utilizzano l' `ChatClient` API `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), e
  la lezione 09 usa `ImageClient` (`GenerateImage`) con `gpt-image-1`, sostituendo il legacy
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` da `1.0.0-beta.9`.
- **Modernizzazione dei nomi dei prodotti**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lezioni 14, 16, 17) e "Bing" → **Microsoft Copilot** (lezione 12), nei casi in cui si riferivano ai
  prodotti attuali.
- **DevContainer** (`.devcontainer/`) ora include Pylance, Black, Ruff, ESLint, Prettier e Copilot
  estensioni, abilita la formattazione al salvataggio e installa `ruff`, `black`, `mypy`, e `pytest` in modo che i controlli CI
  possano essere riprodotti localmente.
- **Generazione di immagini** (lezione 09) consiglia `gpt-image-1` per Azure (il catalogo Azure ha rimosso
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** aggiornato per riflettere il lavoro completato (migrazione dell'API, CI,
  DevContainer, test) e informazioni aggiornate (le traduzioni sono generate automaticamente da
  Azure Co-op Translator; l'API Assistants è stata sostituita dall'API Responses).

### Corretto

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` ora restituisce una
  stringa vuota per un input composto solo da spazi, invece di generare un errore "troppo breve" (in linea con il
  `None` caso). Individuato e coperto dalla nuova suite di test.
- **Esempi di immagini della lezione 09** — correggono bug reali: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  e una variabile che oscurava il `openai` modulo.
- **Notebook RAG della lezione 15** — ripristinata la configurazione del client, sostituito il rimosso `DataFrame.append`
  con `pd.concat`, e modernizzato l'uso dell'SDK legacy.
- Deprecati / nomi di modelli ritirati (`gpt-3.5-turbo`, `gpt-35-turbo`) sostituiti con `gpt-4o-mini`
  negli esempi attivi; gli output storici di fine-tuning della lezione 18 sono stati conservati e annotati
  anziché riscritti.

### Note / sui deprecati

- **Esempi di Microsoft Foundry Models** che usano lo `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — gli `githubmodels-*` e `js-githubmodels` esempi e lezioni 19, 20,
  e 21 — continuano a usare l'API Model Inference, che non **supporta** l'API Responses. Questi sono
  lasciati intenzionalmente su tale SDK.
- `AzureOpenAI()` viene mantenuto intenzionalmente laddove è ancora appropriato (embedding e generazione di immagini),
  poiché questi flussi di lavoro non fanno parte della migrazione all'API Responses.
- `text-embedding-ada-002` i riferimenti vengono mantenuti quando un indice di embedding precalcolato dipende da essi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->