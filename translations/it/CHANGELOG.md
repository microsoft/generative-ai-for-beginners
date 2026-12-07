# Registro delle modifiche

Tutte le modifiche rilevanti al percorso didattico Generative AI for Beginners sono documentate in questo file.

Il formato si basa su [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Poiché si tratta di un
percorso didattico e non di un pacchetto software con versioni, le voci sono raggruppate per data.

## [2026-12-04] — Aggiornamento dello sviluppo di agenti nella lezione 17

### Modifiche

- Microsoft Agent Framework è ora il framework principale della lezione 17 e sostituisce i tutorial precedenti
  su executor e progetti di ricerca con Foundry Models, cicli di vita degli agenti
  gestiti, autorizzazioni degli strumenti, osservabilità e un workflow per una start-up nel settore dell'istruzione.
- Aggiunti esempi con versioni fissate per Python 3.11+ e un equivalente .NET che usa Entra ID, strumenti tipizzati
  e sessioni persistenti; aggiornate le istruzioni di configurazione condivise e il testo alternativo delle immagini.
- Segnalate le traduzioni generate e i metadati delle immagini per la rigenerazione tramite workflow;
  i file tradotti rimangono invariati.

## [2026-11-03] — Migrazione dall'SDK Azure AI Inference ritirato

### Modifiche

- L'SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) è stato
  [ritirato il 26 agosto 2026](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Gli esempi di Microsoft Foundry Models nelle lezioni 04, 06, 07, 08, 11 e 21 (`githubmodels-*` e
  `js-githubmodels`) usano ora l'SDK stabile `openai` con l'endpoint Foundry `/openai/v1/` :
  `client.responses.create()` per `gpt-5-mini`, e `client.chat.completions.create()` per le
  dimostrazioni Llama `temperature` e i modelli Llama della lezione 21. L'esempio JS di chiamata degli strumenti della lezione 11 usa ora
  elementi della Responses API `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` è ora l'URL di base della risorsa Foundry
  (`https://<resource-name>.services.ai.azure.com`, senza `/models` suffisso); gli esempi aggiungono `/openai/v1/`.
- Rimosso `azure-ai-inference` da `requirements.txt`, `pyproject.toml`, e dall'ambiente
  del dev container, e `@azure-rest/ai-inference` / `@azure/core-auth` dai file nella root e
  `js-githubmodels` `package.json` . Il requisito minimo di Python `openai` è stato portato a `>=1.66.0` (Responses API).

## [2026-07-16] — Convalida dei contenuti e risorse immagine della lezione 09

### Modifiche

- **Lezione 10 (app di IA low-code):** aggiornati due link Dataverse `docs.microsoft.com/powerapps/...` ritirati
  con quelli attuali `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verificati e funzionanti).
- **Lezione 17 (agenti IA):** modernizzato un esempio di modello datato (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) e un nome di distribuzione segnaposto nell'esempio di Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Root `README.md`:** aggiunto l'ID di tracciamento `?WT.mc_id=academic-105485-koreyst` mancante al link
  *Microsoft for Startups* .
- **Risorse immagine della lezione 09** rigenerate con il modello `gpt-image` : `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, e
  `images/startup.png` (la coppia prima/dopo dell'esempio di modifica è stata prodotta tramite una vera chiamata
  `client.images.edit` con una maschera generata).

### Verifiche

- Esaminati i README delle lezioni 01, 03, 05, 12, 14 e 16: tutti aggiornati (con nomi e link Microsoft Foundry
  corretti); non sono state necessarie modifiche.
- Eseguita una convalida Markdown completa su tutti i 41 file Markdown nel repository (traduzioni escluse) per individuare
  percorsi di documentazione obsoleti, `/en-us/` impostazioni locali Microsoft, nomi di prodotti/modelli obsoleti, ID di tracciamento
  mancanti e link relativi interrotti/immagini. Solo l'unica mancanza dell'ID di tracciamento *Microsoft for Startups* richiedeva
  un intervento; tutte le altre segnalazioni sono risultate falsi positivi (link a traduzioni generate automaticamente,
  segnaposto commentati e URL strutturali `/en/` di terze parti).

## [2026-07-15] — Lezione 09 (Applicazioni per immagini) Riscrittura per i modelli GPT Image

### Modifiche

- **Riscritta la lezione 09 "Creazione di applicazioni per la generazione di immagini"** sulla base dell'attuale famiglia di modelli **`gpt-image`**
  . (predefinito **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` anch'essi in disponibilità generale), sostituendo i
  contenuti precedenti su DALL·E 2/3. Correzioni principali:
  - `gpt-image` i modelli restituiscono l'immagine come **base64 (`b64_json`)**, non come URL. Aggiornati tutti gli esempi per usare
    `base64.b64decode(...)` invece di scaricare un `url` con `requests`.
  - Aggiornata la versione dell'API per le immagini a `2025-04-01-preview`.
  - Sostituita la sezione fittizia sulla "temperature" (i modelli di immagini non accettano `temperature`) e il
    contenuto sulle **variazioni** di immagini disponibili solo in DALL·E 2 con una sezione sulla **modifica delle immagini** (maschera/inpainting) .
  - Aggiornati `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, entrambi i
    notebook degli esercizi (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), e il notebook .NET `.dib` .

### Rimozioni

- Eliminati gli esempi obsoleti `python/aoai-app-variation.py` e `python/oai-app-variation.py` :
  (`images.create_variation` è disponibile solo per DALL·E 2 e non è supportato da `gpt-image`).
- Eliminate 4 risorse immagine orfane legate alla sezione rimossa sul confronto della temperatura
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Rimossa la dipendenza non necessaria `requests` dagli esempi Python e dai requisiti della lezione.

### Verifiche

- Eseguito `aoai-app.py` end-to-end su un modello `gpt-image-1.5` distribuito e verificato che il flusso di
  decodifica/salvataggio base64 produca un PNG. Verificato che i notebook siano JSON validi.

## [2026-07-14] — Aggiornamento del modello predefinito e indicazioni sui modelli di ragionamento

### Modifiche

- **Modello di chat predefinito `gpt-4o-mini` → `gpt-5-mini`** negli esempi eseguibili, nella
  documentazione e nella configurazione del percorso. La modifica è dovuta allo stato del ciclo di vita dei modelli: su Microsoft Foundry,
  `gpt-4o-mini` (verrà ritirato il 1° ottobre 2026) e l'intera famiglia `gpt-4.1` , (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, verranno ritirati il 14 ottobre 2026) sono **in dismissione**, mentre la **famiglia GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) è in disponibilità generale** (verrà ritirato il 6 febbraio 2027). Aggiornati:
  - `.env.copy`, `00-course-setup/03-providers.md` (distribuzione consigliata e comandi `az cognitiveservices`
    di distribuzione), e i README delle lezioni 04, 06, 07 e 15.
  - Esempi Python della lezione 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) e script della lezione 08.
  - Esempi TypeScript / JavaScript delle lezioni 06, 07 e 11 e notebook .NET `.dib` per le
    lezioni 06 e 07.
  - Notebook degli esercizi delle lezioni 04, 06, 07 e 11 (celle di codice), oltre agli esempi di docstring `shared/python/api_utils.py`
    .
- **Indicazioni sui parametri dei modelli di ragionamento (nuove).** `gpt-5-mini` è un modello di *ragionamento* : **non**
  supporta `temperature`/`top_p`, e usa `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) anziché `max_tokens`. Di conseguenza:
  - Rimossi `temperature`/`top_p`/`max_tokens` dagli esempi che ora usano per impostazione predefinita `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README RAG della lezione 15).
  - Aggiunta alla lezione 06 una nota **"I modelli di ragionamento non usano `temperature`"** che spiega che
    i modelli di ragionamento sono guidati tramite **prompt engineering e controlli di ragionamento** anziché
    parametri di campionamento, mentre `temperature`/`top_p` rimangono validi per i modelli non di ragionamento
    (GPT-4.x, Mistral, Llama, Phi, modelli aperti).
- **`gpt-5-mini` non viene usato per il tutorial di fine-tuning (lezione 18).** GPT-5 supporta solo il
  fine-tuning per rinforzo (RFT); il tutorial sul fine-tuning supervisionato della lezione 18 (SFT) mantiene
  `gpt-4.1-mini`, che supporta SFT/DPO.
- **Le dimostrazioni della temperatura usano un modello Llama.** Per continuare a illustrare `temperature` (che i modelli di ragionamento
  rifiutano), viene usato un modello `Llama-3.3-70B-Instruct` tramite l'endpoint Foundry Models. Aggiunta una nuova variabile
  `AZURE_INFERENCE_CHAT_MODEL` a `.env.copy`; i notebook della lezione 04/06 `githubmodels` e
  l'esempio `06` `js-githubmodels` la leggono (ripiegando su `Llama-3.3-70B-Instruct`) e mantengono le loro dimostrazioni
  `temperature`/`top_p`/`max_tokens` .
- **Esempi JS / .NET aggiornati per GPT-5.** Rimossi `temperature`/`top_p`/`max_tokens` dagli esempi GPT-5
  : (`06` `recipe-app` TypeScript, `06` `.dib` .NET, che aumenta anche `MaxOutputTokenCount`
  per evitare che l'output di ragionamento venga troncato). L'esempio `06` `js-githubmodels` usa ora Llama per mantenere la sua dimostrazione
  della temperatura. Il file `.dib` indica che `Azure.AI.Inference` più un modello Llama è il modo per
  dimostrare `Temperature` in .NET.
- Lasciati `gpt-4o-mini` / `gpt-5-mini` dove rimangono corretti: riferimenti alla codifica dei token `tiktoken` ,
  elenchi di disponibilità del catalogo dei modelli e modelli vocali della lezione 02 (`gpt-4o-transcribe`).
- Gli esempi della lezione 20 (Mistral) e della lezione 21 (Meta) mantengono `temperature`/`max_tokens` perché usano modelli
  Mistral/Llama, che supportano quei parametri.

## [2026-07-06] — Modernizzazione dei contenuti

Un ampio aggiornamento per mantenere il percorso didattico accurato nel 2026: API moderne, nomi attuali di prodotti e
modelli, indicazioni aggiornate sui provider e nuovi strumenti per l'esperienza degli sviluppatori.

### Aggiunte

- **Microsoft Agent Framework** sezione nella lezione `17-ai-agents` che tratta singoli agenti di chat,
  strumenti/chiamate di funzioni, configurazione di Azure OpenAI (Microsoft Foundry) e orchestrazione di workflow
  multi-agente (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** documentato come provider offline / sul dispositivo (insieme a Ollama) in
  `00-course-setup/03-providers.md` e nella lezione `19-slm`.
- **Workflow di integrazione continua**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (obbligatori per il modulo `shared/`
    mantenuto, consultivi per il resto del percorso), un controllo ESLint consultivo e un job pytest.
  - `.github/workflows/security.yml` — analisi CodeQL (Python + JavaScript/TypeScript) e
    revisione delle dipendenze sulle pull request.
- **Suite di test** in `tests/` — 41 test pytest per il modulo di utilità condiviso.
- **Skill per la migrazione da Azure OpenAI a Responses API** in
  `.github/skills/azure-openai-to-responses/` usata per guidare la migrazione dell'API.

### Modifiche

- **Chat Completions API → Responses API** in tutti gli esempi di chat Python e TypeScript
  (`client.responses.create(...)` → `response.output_text`), comprese le lezioni 04, 06, 07, 11,
  15 e 18, oltre ai relativi README.
- **GitHub Models → Microsoft Foundry Models** nel testo, nei link e negli esempi. GitHub Models
  verrà ritirato alla fine di luglio 2026; gli esempi ora rimandano al catalogo dei modelli Microsoft Foundry e usano
  le `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` variabili d'ambiente.
- **`.env.copy`, `AGENTS.md`, e la documentazione dei provider** aggiornata per riflettere che Azure OpenAI è ora parte
  di Microsoft Foundry e la versione API predefinita è stata aggiornata a `2024-10-21`.
- **Esempi TypeScript** (lezioni 06, 07, 08, 11) migrati dall'obsoleto `@azure/openai`
  SDK beta al `openai` pacchetto (le app di chat usano la Responses API; l'app di ricerca usa il client
  per gli embedding).
- **.NET notebook** (`dotnet/*.dib`) uniformati alla `Azure.AI.OpenAI` **2.1.0**: lezioni 06 e 07
  usano l'API `ChatClient` API, la lezione 08 usa `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), e
  la lezione 09 usa `ImageClient` (`GenerateImage`) con `gpt-image-1`, sostituendo la versione legacy
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` da `1.0.0-beta.9`.
- **Modernizzazione dei nomi dei prodotti**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lezioni 14, 16, 17) e "Bing" → **Microsoft Copilot** (lezione 12), dove si riferivano ai
  prodotti attuali.
- **DevContainer** (`.devcontainer/`) ora include Pylance, Black, Ruff, ESLint, Prettier e Copilot
  estensioni, abilita la formattazione al salvataggio e installa `ruff`, `black`, `mypy`, e `pytest` così che i controlli CI
  possano essere riprodotti localmente.
- **Generazione di immagini** (lezione 09) consiglia `gpt-image-1` per Azure (il catalogo Azure ha rimosso
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** aggiornati per riflettere il lavoro completato (migrazione API, CI,
  DevContainer, test) e informazioni aggiornate (le traduzioni sono generate automaticamente da Azure Co-op Translator; l'Assistants API è stata sostituita dalla Responses API
  la Responses API).

### Correzioni

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` ora restituisce una
  stringa vuota per gli input contenenti solo spazi bianchi, invece di generare un errore «troppo breve» (in linea con il
  `None` caso). Individuato e coperto dalla nuova suite di test.
- **Esempi di immagini della lezione 09** — corretti bug reali: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  e una variabile che nasconde il `openai` modulo.
- **Notebook RAG della lezione 15** — ripristinata la configurazione del client, sostituito il rimosso `DataFrame.append`
  con `pd.concat`, e modernizzato l'uso dell'SDK legacy.
- Nomi di modelli / deprecati / ritirati (`gpt-3.5-turbo`, `gpt-35-turbo`) sostituiti con `gpt-4o-mini`
  negli esempi attivi; gli output storici del fine-tuning nella lezione 18 sono stati conservati e annotati
  anziché riscritti.

### Deprecati / Note

- **Esempi di Microsoft Foundry Models** che utilizzano l' `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — gli `githubmodels-*` e `js-githubmodels` esempi e lezioni 19, 20,
  e 21 — restano sull'API Model Inference, che non **supporta** la Responses API. Questi sono
  lasciati intenzionalmente su tale SDK.
- `AzureOpenAI()` viene mantenuto intenzionalmente ove ancora appropriato (gli embedding e la generazione di immagini),
  poiché questi flussi di lavoro non fanno parte della migrazione alla Responses API.
- `text-embedding-ada-002` I riferimenti vengono mantenuti quando un indice di embedding precalcolato dipende da essi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->