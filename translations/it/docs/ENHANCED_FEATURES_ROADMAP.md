# Roadmap delle funzionalità e dei miglioramenti avanzati

Questo documento illustra i miglioramenti e gli aggiornamenti consigliati per il programma Generative AI for Beginners, sulla base di un'analisi completa del codice e delle migliori pratiche del settore.

## Riepilogo esecutivo

La base di codice è stata analizzata sotto il profilo della sicurezza, della qualità del codice e dell'efficacia didattica. Questo documento presenta raccomandazioni per correzioni immediate, miglioramenti a breve termine e sviluppi futuri.

---

## 1. Miglioramenti della sicurezza (Priorità: critica)

### 1.1 Correzioni immediate (Completato)

| Problema | File interessati | Stato |
|-------|----------------|--------|
| Hardcoded SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Corretto |
| Convalida delle variabili d'ambiente mancante | Più file JS/TS | Corretto |
| Chiamate a funzioni non sicure | `11-integrating-with-function-calling/js-githubmodels/app.js` | Corretto |
| Perdite di handle di file | `08-building-search-applications/scripts/` | Corretto |
| Timeout delle richieste mancanti | `09-building-image-applications/python/` | Corretto |

### 1.2 Ulteriori funzionalità di sicurezza consigliate

1. **Esempi di limitazione della frequenza**
   - Aggiungere codice di esempio che mostri come implementare la limitazione della frequenza per le chiamate API
   - Mostrare schemi di backoff esponenziale

2. **Rotazione delle chiavi API**
   - Aggiungere documentazione sulle procedure consigliate per la rotazione delle chiavi API
   - Includere esempi di utilizzo di Azure Key Vault o servizi simili

3. **Integrazione della sicurezza dei contenuti**
   - Aggiungere esempi che utilizzino l'API Azure Content Safety
   - Mostrare schemi di moderazione dell'input/e dell'output

---

## 2. Miglioramenti della qualità del codice

### 2.1 File di configurazione aggiunti

| File | Scopo |
|------|---------|
| `.eslintrc.json` | JavaScript/Regole di linting TypeScript |
| `.prettierrc` | Standard di formattazione del codice |
| `pyproject.toml` | Configurazione degli strumenti Python (Black, Ruff, mypy) |

### 2.2 Utility condivise create

Nuovo `shared/python/` modulo con:
- `env_utils.py` - Gestione delle variabili d'ambiente
- `input_validation.py` - Convalida e sanificazione dell'input
- `api_utils.py` - Wrapper sicuri per le richieste API

### 2.3 Miglioramenti consigliati al codice

1. **Copertura dei suggerimenti di tipo**
   - Aggiungere suggerimenti di tipo a tutti i file Python
   - Abilitare la modalità TypeScript rigorosa in tutti i progetti TS

2. **Standard di documentazione**
   - Aggiungere docstring a tutte le funzioni Python
   - Aggiungere commenti JSDoc a tutte le funzioni/JavaScript e TypeScript

3. **Framework di test**
   - Aggiungere la configurazione di pytest e test di esempio _(completato: configurazione pytest in `pyproject.toml`; test di esempio per le utility condivise in [`tests/`](../../../tests) eseguiti in CI)_
   - Aggiungere la configurazione di Jest per JavaScript/e TypeScript

---

## 3. Miglioramenti didattici

### 3.1 Nuovi argomenti delle lezioni

1. **Sicurezza nelle applicazioni IA** (Lezione 22 proposta)
   - Attacchi di prompt injection e difese
   - Gestione delle chiavi API
   - Moderazione dei contenuti
   - Limitazione della frequenza e prevenzione degli abusi

2. **Distribuzione in produzione** (Lezione 23 proposta)
   - Containerizzazione con Docker
   - Pipeline CI/CD
   - Monitoraggio e registrazione
   - Gestione dei costi

3. **Tecniche RAG avanzate** (Lezione 24 proposta)
   - Ricerca ibrida (per parole chiave + semantica)
   - Strategie di riordinamento
   - RAG multimodale
   - Metriche di valutazione

### 3.2 Miglioramenti alle lezioni esistenti

| Lezione | Miglioramento consigliato |
|--------|------------------------|
| 06 - Generazione di testo | Aggiungere esempi di risposte in streaming |
| 07 - Applicazioni di chat | Aggiungere schemi per la memoria delle conversazioni |
| 08 - Applicazioni di ricerca | Aggiungere un confronto tra database vettoriali |
| 09 - Generazione di immagini | Aggiungere esempi di modifica/e variazione delle immagini |
| 11 - Chiamata di funzioni | Aggiungere la chiamata parallela di funzioni |
| 15 - RAG | Aggiungere un confronto tra strategie di suddivisione in chunk |
| 17 - Agenti IA | Aggiungere l'orchestrazione di più agenti |

---

## 4. Modernizzazione delle API

### 4.1 Schemi API deprecati (Migrazione completata)

Tutti gli esempi Python e TypeScript **chat** sono stati migrati dall'API Chat Completions all' **API Responses** (`client.responses.create(...)` → `response.output_text`).

| Schema precedente | Nuovo schema | Stato |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (API Responses) | Completato |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Completato |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` pacchetto `client.responses.create()` → `response.output_text` | Completato |
| `df.append()` (pandas) | `pd.concat()` | Completato |

> **Nota:** La versione beta dell' `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) è stata ritirata il 2026-08-26. Gli esempi di Microsoft Foundry Models ora utilizzano l' `openai` SDK con l'endpoint Foundry `/openai/v1/` : `client.responses.create()` per modelli OpenAI come `gpt-5-mini`, e `client.chat.completions.create()` per modelli non OpenAI (ad es. Llama) e le `temperature` demo. `AzureOpenAI()` viene intenzionalmente mantenuto dove è ancora valido (embeddings e generazione di immagini).

### 4.2 Nuove funzionalità API da illustrare

1. **Output strutturati** (OpenAI)
   - Modalità JSON
   - Chiamata di funzioni con schemi rigorosi

2. **Funzionalità di visione**
   - Analisi di immagini con GPT-4o (vision)
   - Prompt multimodali

3. **Strumenti integrati dell'API Responses** (sostituisce la vecchia API Assistants)
   - Interprete di codice
   - Ricerca di file
   - Ricerca sul Web e strumenti personalizzati

---

## 5. Miglioramenti dell'infrastruttura

### 5.1 CI/Miglioramenti CD

Implementato in [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting Python/e formattazione (Ruff + Black) è **obbligatorio** nel modulo `shared/` utilities mantenuto e viene eseguito **a titolo consultivo** sul resto del programma, oltre a un controllo ESLint consultivo per JavaScript/e TypeScript. La configurazione di riferimento illustrativa era:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 Analisi della sicurezza

Implementata in [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analisi CodeQL per Python e JavaScript/e TypeScript (a ogni push, pull request e con cadenza settimanale) oltre a una revisione delle dipendenze nelle pull request. La configurazione di riferimento illustrativa era:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. Miglioramenti dell'esperienza degli sviluppatori

### 6.1 Miglioramenti di DevContainer

Implementati in [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) e [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): il container include ora le estensioni Pylance, il formattatore Black, Ruff, ESLint, Prettier e Copilot, abilita la formattazione al salvataggio collegata alla configurazione Black/e Prettier del repository e installa gli strumenti per sviluppatori (`ruff`, `black`, `mypy`, `pytest`) così che il [flusso di lavoro per la qualità del codice](../../../.github/workflows/code-quality.yml) possa essere riprodotto localmente. L' `mcr.microsoft.com/devcontainers/universal` immagine di base include già Python e Node, quindi non servono funzionalità aggiuntive. La configurazione di riferimento illustrativa era:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 Ambiente interattivo

Valutare l'aggiunta di:
- Notebook Jupyter con chiavi API precompilate (tramite variabili d'ambiente)
- Demo Gradio/e Streamlit per chi apprende visivamente
- Quiz interattivi per la verifica delle conoscenze

---

## 7. Supporto multilingue

### 7.1 Copertura linguistica attuale

| Tecnologia | Lezioni coperte | Stato |
|------------|-----------------|--------|
| Python | Tutte | Completo |
| TypeScript | 06-09, 11 | Parziale |
| JavaScript | 06-08, 11 | Parziale |
| .NET/C# | Alcune | Parziale |

### 7.2 Aggiunte consigliate

1. **Go** - Ecosistema in crescita di strumenti IA/e ML
2. **Rust** - Applicazioni critiche per le prestazioni
3. **Java/Kotlin** - Applicazioni aziendali

---

## 8. Ottimizzazioni delle prestazioni

### 8.1 Ottimizzazioni a livello di codice

1. **Schemi/async/await**
   - Aggiungere esempi asincroni per l'elaborazione in batch
   - Mostrare chiamate API concorrenti

2. **Strategie di caching**
   - Aggiungere esempi di caching degli embedding
   - Mostrare schemi di caching delle risposte

3. **Ottimizzazione dei token**
   - Aggiungere esempi di utilizzo di tiktoken
   - Mostrare tecniche di compressione dei prompt

### 8.2 Esempi di ottimizzazione dei costi

Aggiungere esempi che illustrino:
- La selezione del modello in base alla complessità dell'attività
- Il prompt engineering per ridurre il numero di token
- L'elaborazione in batch per operazioni in blocco

---

## 9. Accessibilità e internazionalizzazione

### 9.1 Stato attuale delle traduzioni

Tutte le traduzioni sono **complete** e generate automaticamente da [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), che produce e mantiene sincronizzate con la versione inglese oltre 50 versioni linguistiche del programma. I contenuti tradotti si trovano in `translations/` e le immagini localizzate in `translated_images/`; l'elenco completo delle lingue disponibili è pubblicato all'inizio del README del repository.

| Aspetto | Stato |
|--------|--------|
| Copertura delle traduzioni | Completa — oltre 50 lingue, tutte le lezioni |
| Metodo di traduzione | Automatizzato tramite [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Sincronizzato con la versione inglese | Sì — rigenerato automaticamente |

### 9.2 Miglioramenti dell'accessibilità

1. Aggiungere testo alternativo a tutte le immagini
2. Assicurarsi che gli esempi di codice abbiano un'evidenziazione della sintassi appropriata
3. Aggiungere trascrizioni per tutti i contenuti video
4. Assicurarsi che il contrasto dei colori soddisfi le linee guida WCAG

---

## 10. Priorità di implementazione

### Fase 1: Immediata (Settimana 1-2)
- [x] Correggere i problemi di sicurezza critici
- [x] Aggiungere la configurazione per la qualità del codice
- [x] Creare utility condivise
- [x] Documentare le linee guida di sicurezza

### Fase 2: A breve termine (Settimana 3-4)
- [x] Aggiornare gli schemi API deprecati (Chat Completions → Responses API, Python + TypeScript)
- [ ] Aggiungere suggerimenti di tipo a tutti i file Python (completato per il modulo `shared/` utilities mantenuto; gli esempi delle lezioni restano semplici)
- [x] Aggiungere flussi di lavoro CI/e CD per la qualità del codice
- [x] Creare un flusso di lavoro per l'analisi della sicurezza

### Fase 3: Medio termine (Mese 2-3)
- [ ] Aggiungere una nuova lezione sulla sicurezza
- [ ] Aggiungere una lezione sulla distribuzione in produzione
- [x] Migliorare la configurazione di DevContainer
- [ ] Aggiungere demo interattive

### Fase 4: Lungo termine (Mese 4+)
- [ ] Aggiungere una lezione avanzata su RAG
- [ ] Ampliare la copertura linguistica
- [ ] Aggiungere una suite di test completa
- [ ] Creare un programma di certificazione

---

## Conclusione

Questa roadmap offre un approccio strutturato al miglioramento del programma Generative AI for Beginners. Affrontando i problemi di sicurezza, modernizzando le API e aggiungendo contenuti didattici, il corso preparerà meglio gli studenti allo sviluppo di applicazioni IA nel mondo reale.

Per domande o contributi, aprire una segnalazione nel repository GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->