# Plán zdokonalení funkcií a zlepšení

Tento dokument načrtáva odporúčané vylepšenia a zlepšenia pre učebný plán Generatívnej AI pre začiatočníkov, založené na komplexnej kontrole kódu a analýze najlepších praktík v odbore.

## Výkonný súhrn

Kódová základňa bola analyzovaná z hľadiska bezpečnosti, kvality kódu a vzdelávacej efektívnosti. Tento dokument poskytuje odporúčania pre okamžité opravy, krátkodobé zlepšenia a budúce vylepšenia.

---

## 1. Zlepšenia bezpečnosti (Priorita: Kritická)

### 1.1 Okamžité opravy (Dokončené)

| Problém | Dotknuté súbory | Stav |
|-------|----------------|--------|
| Tvrdokódovaný SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Opravené |
| Chýbajúca validácia env | Viaceré JS/TS súbory | Opravené |
| Neisté volania funkcií | `11-integrating-with-function-calling/js-githubmodels/app.js` | Opravené |
| Úniky súborových handlerov | `08-building-search-applications/scripts/` | Opravené |
| Chýbajúce časové limity požiadaviek | `09-building-image-applications/python/` | Opravené |

### 1.2 Odporúčané doplnkové bezpečnostné funkcie

1. **Príklady obmedzovania prístupov (Rate Limiting)**
   - Pridajte ukážkový kód implementujúci obmedzovanie počtu API volaní
   - Demonštrujte vzory exponenciálneho spätného oneskorenia

2. **Rotácia API kľúčov**
   - Pridajte dokumentáciu o najlepších praktikách pre rotáciu API kľúčov
   - Zahrňte príklady použitia Azure Key Vault alebo podobných služieb

3. **Integrácia bezpečnosti obsahu**
   - Pridajte príklady použitia Azure Content Safety API
   - Demonštrujte vzory moderovania vstupov/výstupov

---

## 2. Zlepšenia kvality kódu

### 2.1 Pridané konfiguračné súbory

| Súbor | Účel |
|------|---------|
| `.eslintrc.json` | Pravidlá lintovania JavaScript/TypeScript |
| `.prettierrc` | Štandardy formátovania kódu |
| `pyproject.toml` | Konfigurácia nástrojov pre Python (Black, Ruff, mypy) |

### 2.2 Vytvorené zdieľané utilitky

Nový modul `shared/python/` so:
- `env_utils.py` - Spracovanie premenných prostredia
- `input_validation.py` - Validácia a sanitizácia vstupov
- `api_utils.py` - Bezpečné obaly pre API požiadavky

### 2.3 Odporúčané zlepšenia kódu

1. **Pokrytie typovými anotáciami**
   - Pridajte typové anotácie do všetkých Python súborov
   - Zapnite prísny režim v TypeScript vo všetkých TS projektoch

2. **Štandardy dokumentácie**
   - Pridajte docstringy ku všetkým Python funkciám
   - Pridajte JSDoc komentáre ku všetkým JavaScript/TypeScript funkciám

3. **Testovacie rámce**
   - Pridajte konfiguráciu pytest a ukážkové testy _(dokončené: pytest konfigurácia v `pyproject.toml`; ukážkové testy pre zdieľané utilitky v [`tests/`](../../../tests) bežia v CI)_
   - Pridajte konfiguráciu Jest pre JavaScript/TypeScript

---

## 3. Vzdelávacie vylepšenia

### 3.1 Nové témy lekcií

1. **Bezpečnosť v AI aplikáciách** (Navrhovaná lekcia 22)
   - Útoky injekcie promptov a obranné mechanizmy
   - Správa API kľúčov
   - Moderovanie obsahu
   - Obmedzovanie prístupov a prevencia zneužitia

2. **Produkčné nasadenie** (Navrhovaná lekcia 23)
   - Kontajnerizácia s Dockerom
   - CI/CD pipeline
   - Monitorovanie a logovanie
   - Riadenie nákladov

3. **Pokročilé RAG techniky** (Navrhovaná lekcia 24)
   - Hybridné vyhľadávanie (kľúčové slová + sémantické)
   - Strategie re-ranking-u
   - Multi-modálny RAG
   - Metódy vyhodnotenia

### 3.2 Vylepšenia existujúcich lekcií

| Lekcia | Odporúčané vylepšenie |
|--------|------------------------|
| 06 - Generovanie textu | Pridajte príklady streamovanej odozvy |
| 07 - Chat aplikácie | Pridajte vzory pamäte konverzácií |
| 08 - Vyhľadávacie aplikácie | Pridajte porovnanie vektorových databáz |
| 09 - Generovanie obrázkov | Pridajte príklady úprav a variácií obrázkov |
| 11 - Volanie funkcií | Pridajte paralelné volanie funkcií |
| 15 - RAG | Pridajte porovnanie stratégií rozdelenia na časti |
| 17 - AI agenti | Pridajte orchestráciu viacerých agentov |

---

## 4. Modernizácia API

### 4.1 Zastarané vzory API (Migrácia dokončená)

Všetky Python a TypeScript **chat** príklady boli presunuté z Chat Completions API na **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Starý vzor | Nový vzor | Stav |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Dokončené |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Dokončené |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` balík `client.responses.create()` → `response.output_text` | Dokončené |
| `df.append()` (pandas) | `pd.concat()` | Dokončené |

> **Poznámka:** Beta SDK `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) bola vyradená 26.8.2026. Vzorky modelov Microsoft Foundry teraz používajú SDK `openai` proti Foundry `/openai/v1/` endpointu: `client.responses.create()` pre OpenAI modely ako `gpt-5-mini`, a `client.chat.completions.create()` pre ne-OpenAI modely (napr. Llama) a demo aplikácie `temperature`. `AzureOpenAI()` je úmyselne ponechaný tam, kde je stále platný (embeddings a generovanie obrázkov).

### 4.2 Nové funkcie API na demonštráciu

1. **Štruktúrované výstupy** (OpenAI)
   - Režim JSON
   - Volanie funkcií s prísnymi schémami

2. **Vizionárske schopnosti**
   - Analýza obrázkov s GPT-4o (vízia)
   - Multi-modálne prompt-y

3. **Nástroje zabudované v Responses API** (nahrádza legacy Assistants API)
   - Interpret kódu
   - Vyhľadávanie súborov
   - Webové vyhľadávanie a vlastné nástroje

---

## 5. Zlepšenia infraštruktúry

### 5.1 Vylepšenia CI/CD

Implementované v [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python lintovanie/formátovanie (Ruff + Black) je **vynútené** v udržiavanom module utilitiek `shared/` a beží **doporučujúco** v zvyšnej časti učebného plánu, plus doporučujúce ESLint spustenie pre JavaScript/TypeScript. Ilustratívny základ bol:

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

### 5.2 Skener bezpečnosti

Implementované v [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL analýza pre Python a JavaScript/TypeScript (pri push, pull requestoch a týždenne) plus revízia závislostí pri pull requestoch. Ilustratívny základ bol:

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

## 6. Zlepšenia vývojárskeho zážitku

### 6.1 Vylepšenia DevContaineru

Implementované v [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) a [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontajner teraz obsahuje Pylance, Black formátovač, Ruff, ESLint, Prettier a Copilot rozšírenia, aktivuje formátovanie pri ukladaní priradené ku konfigurácii Black/Prettier v repozitári a inštaluje vývojárske nástroje (`ruff`, `black`, `mypy`, `pytest`), takže workflow kontroly kvality kódu [code-quality workflow](../../../.github/workflows/code-quality.yml) možno reprodukovať lokálne. Základný obraz `mcr.microsoft.com/devcontainers/universal` už obsahuje Python a Node, takže nie sú potrebné ďalšie funkcie. Ilustratívny základ bol:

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

### 6.2 Interaktívne ihrisko

Zamyslite sa nad pridaním:
- Jupyter notebookov s predvyplnenými API kľúčmi (cez prostredie)
- Gradio/Streamlit demonstrácií pre vizuálnych študentov
- Interaktívnych kvízov na hodnotenie znalostí

---

## 7. Podpora viacerých jazykov

### 7.1 Súčasné pokrytie jazykov

| Technológia | Pokryté lekcie | Stav |
|------------|-----------------|--------|
| Python | Všetky | Kompletné |
| TypeScript | 06-09, 11 | Čiastočné |
| JavaScript | 06-08, 11 | Čiastočné |
| .NET/C# | Niektoré | Čiastočné |

### 7.2 Odporúčané rozšírenia

1. **Go** - Rastúca podpora v AI/ML nástrojoch
2. **Rust** - Aplikácie náročné na výkon
3. **Java/Kotlin** - Podnikové aplikácie

---

## 8. Výkonové optimalizácie

### 8.1 Optimalizácie na úrovni kódu

1. **Vzory Async/Await**
   - Pridajte async príklady pre dávkové spracovanie
   - Demonštrujte súbežné API volania

2. **Caching stratégie**
   - Pridajte príklady cache-ovania embeddingov
   - Demonštrujte vzory cache-ovania odpovedí

3. **Optimalizácia tokenov**
   - Pridajte príklady použitia tiktoken
   - Demonštrujte techniky kompresie promptov

### 8.2 Príklady optimalizácie nákladov

Pridajte príklady demonštrujúce:
- Výber modelu na základe zložitosti úlohy
- Prompt engineering pre efektivitu tokenov
- Dávkové spracovanie pre hromadné operácie

---

## 9. Prístupnosť a internacionalizácia

### 9.1 Súčasný stav prekladu

Všetky preklady sú **kompletné** a generované automaticky pomocou [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), ktorý udržiava a synchronizuje viac ako 50 jazykových verzií učebného plánu s anglickým originálom. Preložený obsah je umiestnený pod `translations/` a lokalizované obrázky pod `translated_images/`; úplný zoznam dostupných jazykov je zverejnený v hornej časti README repozitára.

| Aspekt | Stav |
|--------|--------|
| Pokrytie prekladom | Kompletné — viac ako 50 jazykov, všetky lekcie |
| Metóda prekladu | Automatizovaný cez [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Synchronizované s anglickým originálom | Áno — automaticky obnovované |

### 9.2 Zlepšenia prístupnosti

1. Pridajte alt text ku všetkým obrázkom
2. Zabezpečte správne zvýraznenie syntaxe v príkladoch kódu
3. Pridajte prepisy videí ku všetkému video obsahu
4. Zabezpečte kontrast farieb v súlade s WCAG smernicami

---

## 10. Priorita implementácie

### Fáza 1: Okamžité (Týždeň 1-2)
- [x] Opraviť kritické bezpečnostné chyby
- [x] Pridať konfiguráciu kvality kódu
- [x] Vytvoriť zdieľané utilitky
- [x] Zdokumentovať bezpečnostné smernice

### Fáza 2: Krátkodobé (Týždeň 3-4)
- [x] Aktualizovať zastarané API vzory (Chat Completions → Responses API, Python + TypeScript)
- [ ] Pridať typové anotácie do všetkých Python súborov (urobené pre udržiavaný modul `shared/`; príklady lekcií ponechané jednoduché)
- [x] Pridať CI/CD workflow pre kvalitu kódu
- [x] Vytvoriť workflow pre bezpečnostné skenovanie

### Fáza 3: Strednodobé (Mesiace 2-3)
- [ ] Pridať novú bezpečnostnú lekciu
- [ ] Pridať lekciu o produkčnom nasadení
- [x] Vylepšiť nastavenie DevContaineru
- [ ] Pridať interaktívne demo aplikácie

### Fáza 4: Dlhodobé (Mesiac 4+)
- [ ] Pridať pokročilú lekciu o RAG
- [ ] Rozšíriť pokrytie jazykov
- [ ] Pridať komplexnú testovaciu sadu
- [ ] Vytvoriť certifikačný program

---

## Záver

Tento plán poskytuje štruktúrovaný prístup k vylepšeniu učebného plánu Generatívnej AI pre začiatočníkov. Riešením bezpečnostných otázok, modernizáciou API a pridaním vzdelávacieho obsahu bude kurz lepšie pripravený na rozvoj AI aplikácií v reálnom svete.

Pre otázky alebo príspevky prosím otvorte issue v GitHub repozitári.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->