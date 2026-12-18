# Plán rozšírených funkcií a vylepšení

Tento dokument uvádza odporúčané rozšírenia a vylepšenia učebných materiálov Generative AI for Beginners na základe komplexnej kontroly kódu a analýzy osvedčených postupov v odvetví.

## Zhrnutie pre vedenie

Kódová základňa bola analyzovaná z hľadiska zabezpečenia, kvality kódu a efektívnosti výučby. Tento dokument obsahuje odporúčania na okamžité opravy, krátkodobé vylepšenia a budúce rozšírenia.

---

## 1. Vylepšenia zabezpečenia (Priorita: Kritická)

### 1.1 Okamžité opravy (Dokončené)

| Problém | Dotknuté súbory | Stav |
|-------|----------------|--------|
| Pevne zakódovaný SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Opravené |
| Chýba overenie env | Viaceré súbory JS/TS | Opravené |
| Nebezpečné volania funkcií | `11-integrating-with-function-calling/js-githubmodels/app.js` | Opravené |
| Úniky popisovačov súborov | `08-building-search-applications/scripts/` | Opravené |
| Chýbajú časové limity požiadaviek | `09-building-image-applications/python/` | Opravené |

### 1.2 Ďalšie odporúčané bezpečnostné funkcie

1. **Príklady obmedzovania rýchlosti**
   - Pridajte ukážkový kód, ktorý demonštruje implementáciu obmedzovania rýchlosti pri volaniach API
   - Ukážte vzory exponenciálneho čakania medzi opakovaniami

2. **Striedanie kľúčov API**
   - Pridajte dokumentáciu o osvedčených postupoch pri striedaní kľúčov API
   - Zahrňte príklady používania Azure Key Vault alebo podobných služieb

3. **Integrácia bezpečnosti obsahu**
   - Pridajte príklady používania Azure Content Safety API
   - Ukážte vzory moderovania vstupu/a výstupu

---

## 2. Vylepšenia kvality kódu

### 2.1 Pridané konfiguračné súbory

| Súbor | Účel |
|------|---------|
| `.eslintrc.json` | Pravidlá lintovania JavaScriptu/a TypeScriptu |
| `.prettierrc` | Štandardy formátovania kódu |
| `pyproject.toml` | Konfigurácia nástrojov Pythonu (Black, Ruff, mypy) |

### 2.2 Vytvorené zdieľané pomocné nástroje

Nový `shared/python/` modul s týmito funkciami:
- `env_utils.py` - Spracovanie premenných prostredia
- `input_validation.py` - Overovanie a sanitizácia vstupu
- `api_utils.py` - Bezpečné obaly pre požiadavky API

### 2.3 Odporúčané vylepšenia kódu

1. **Pokrytie typovými anotáciami**
   - Pridajte typové anotácie do všetkých súborov Pythonu
   - Zapnite prísny režim TypeScriptu vo všetkých projektoch TS

2. **Štandardy dokumentácie**
   - Pridajte docstringy do všetkých funkcií Pythonu
   - Pridajte komentáre JSDoc do všetkých funkcií JavaScriptu/a TypeScriptu

3. **Testovacie prostredie**
   - Pridajte konfiguráciu pytest a ukážkové testy _(hotové: konfigurácia pytest v `pyproject.toml`; ukážkové testy zdieľaných pomocných nástrojov v [`tests/`](../../../tests) sa spúšťajú v CI)_
   - Pridajte konfiguráciu Jest pre JavaScript/a TypeScript

---

## 3. Vylepšenia výučby

### 3.1 Témy nových lekcií

1. **Zabezpečenie aplikácií AI** (Navrhovaná lekcia 22)
   - Útoky typu prompt injection a obrana proti nim
   - Správa kľúčov API
   - Moderovanie obsahu
   - Obmedzovanie rýchlosti a prevencia zneužitia

2. **Nasadenie do produkcie** (Navrhovaná lekcia 23)
   - Kontajnerizácia pomocou Dockeru
   - CI/a CD kanály
   - Monitorovanie a zaznamenávanie udalostí
   - Správa nákladov

3. **Pokročilé techniky RAG** (Navrhovaná lekcia 24)
   - Hybridné vyhľadávanie (podľa kľúčových slov + sémantické)
   - Stratégie zmeny poradia
   - Multimodálne RAG
   - Metriky vyhodnocovania

### 3.2 Vylepšenia existujúcich lekcií

| Lekcia | Odporúčané vylepšenie |
|--------|------------------------|
| 06 – Generovanie textu | Pridajte príklady streamovaných odpovedí |
| 07 – Chatovacie aplikácie | Pridajte vzory pamäte konverzácie |
| 08 – Vyhľadávacie aplikácie | Pridajte porovnanie vektorových databáz |
| 09 – Generovanie obrázkov | Pridajte úpravu obrázkov/a príklady variácií |
| 11 – Volanie funkcií | Pridajte paralelné volanie funkcií |
| 15 – RAG | Pridajte porovnanie stratégií delenia na časti |
| 17 – Agenti AI | Pridajte orchestráciu viacerých agentov |

---

## 4. Modernizácia API

### 4.1 Zastarané vzory API (Migrácia dokončená)

Všetky ukážky Pythonu a TypeScriptu **chat** boli migrované z rozhrania Chat Completions API na rozhranie **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Starý vzor | Nový vzor | Stav |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Dokončené |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Dokončené |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` balík `client.responses.create()` → `response.output_text` | Dokončené |
| `df.append()` (pandas) | `pd.concat()` | Dokončené |

> **Poznámka:** Beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) bolo vyradené 2026-08-26. Ukážky Microsoft Foundry Models teraz používajú `openai` SDK voči koncovému bodu Foundry `/openai/v1/` : `client.responses.create()` pre modely OpenAI, ako napríklad `gpt-5-mini`, a `client.chat.completions.create()` pre modely iné než OpenAI (napr. Llama) a ukážky `temperature` . `AzureOpenAI()` sa zámerne ponecháva tam, kde je stále platné (vkladanie a generovanie obrázkov).

### 4.2 Nové funkcie API na ukážku

1. **Štruktúrované výstupy** (OpenAI)
   - Režim JSON
   - Volanie funkcií s prísnymi schémami

2. **Možnosti spracovania obrazu**
   - Analýza obrázkov pomocou GPT-4o (Vision)
   - Multimodálne výzvy

3. **Vstavané nástroje Responses API** (nahrádza zastarané Assistants API)
   - Interpret kódu
   - Vyhľadávanie súborov
   - Webové vyhľadávanie a vlastné nástroje

---

## 5. Vylepšenia infraštruktúry

### 5.1 CI/a vylepšenia CD

Implementované v [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): lintovanie Pythonu/a formátovanie (Ruff + Black) sa **vynucuje** v udržiavanom `shared/` module s pomocnými nástrojmi a spúšťa sa v odporúčacom režime **nezáväzne** vo zvyšku učebných materiálov a navyše sa pre JavaScript spúšťa odporúčacia kontrola ESLint/a TypeScriptu. Ilustračný základ vyzeral takto:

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

### 5.2 Bezpečnostné skenovanie

Implementované v [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analýza CodeQL pre Python a JavaScript/a TypeScript (pri odoslaní zmien, požiadavke na zlúčenie a podľa týždenného plánu) plus kontrola závislostí pri požiadavkách na zlúčenie. Ilustračný základ vyzeral takto:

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

## 6. Vylepšenia používateľskej skúsenosti vývojárov

### 6.1 Vylepšenia DevContainer

Implementované v [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) a [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontajner teraz obsahuje rozšírenia Pylance, formátovač Black, Ruff, ESLint, Prettier a Copilot, povoľuje formátovanie pri ukladaní nastavené podľa konfigurácie Black/a Prettier v repozitári a inštaluje vývojárske nástroje (`ruff`, `black`, `mypy`, `pytest`) takže [pracovný postup na kontrolu kvality kódu](../../../.github/workflows/code-quality.yml) možno lokálne zopakovať. Základný `mcr.microsoft.com/devcontainers/universal` obraz už obsahuje Python a Node, takže nie sú potrebné žiadne ďalšie funkcie. Ilustračný základ vyzeral takto:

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

Zvážte pridanie:
- Notebookov Jupyter s vopred vyplnenými kľúčmi API (prostredníctvom premenných prostredia)
- Ukážok Gradio/a Streamlit pre vizuálnych študentov
- Interaktívnych kvízov na overenie vedomostí

---

## 7. Podpora viacerých jazykov

### 7.1 Aktuálne jazykové pokrytie

| Technológia | Pokryté lekcie | Stav |
|------------|-----------------|--------|
| Python | Všetky | Dokončené |
| TypeScript | 06-09, 11 | Čiastočne |
| JavaScript | 06-08, 11 | Čiastočne |
| .NET/C# | Niektoré | Čiastočne |

### 7.2 Odporúčané doplnenia

1. **Go** - Rastúci počet nástrojov AI/a ML
2. **Rust** - Aplikácie citlivé na výkon
3. **Java/a Kotlin** - Podnikové aplikácie

---

## 8. Optimalizácia výkonu

### 8.1 Optimalizácie na úrovni kódu

1. **Vzory Async/a Await**
   - Pridajte asynchrónne príklady dávkového spracovania
   - Ukážte súbežné volania API

2. **Stratégie ukladania do vyrovnávacej pamäte**
   - Pridajte príklady ukladania vektorových reprezentácií do vyrovnávacej pamäte
   - Ukážte vzory ukladania odpovedí do vyrovnávacej pamäte

3. **Optimalizácia tokenov**
   - Pridajte príklady používania tiktoken
   - Ukážte techniky kompresie výziev

### 8.2 Príklady optimalizácie nákladov

Pridajte príklady, ktoré demonštrujú:
- Výber modelu podľa zložitosti úlohy
- Konštrukciu výziev na efektívne využitie tokenov
- Dávkové spracovanie hromadných operácií

---

## 9. Prístupnosť a internacionalizácia

### 9.1 Aktuálny stav prekladov

Všetky preklady sú **dokončené** a generuje ich automaticky [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), ktorý vytvára a udržiava viac než 50 jazykových verzií učebných materiálov synchronizovaných s anglickým zdrojom. Preložený obsah sa nachádza v `translations/` a lokalizované obrázky v `translated_images/`; úplný zoznam dostupných jazykov je zverejnený v hornej časti súboru README v repozitári.

| Aspekt | Stav |
|--------|--------|
| Pokrytie prekladov | Dokončené — viac než 50 jazykov, všetky lekcie |
| Metóda prekladu | Automaticky pomocou [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Udržiavané v synchronizácii s anglickým zdrojom | Áno — automaticky sa znova generujú |

### 9.2 Vylepšenia prístupnosti

1. Pridajte alternatívny text ku všetkým obrázkom
2. Zabezpečte správne zvýrazňovanie syntaxe v ukážkach kódu
3. Pridajte prepisy ku všetkým videosúborom
4. Zabezpečte, aby kontrast farieb spĺňal pokyny WCAG

---

## 10. Priority implementácie

### Fáza 1: Okamžite (1. – 2. týždeň)
- [x] Opravte kritické bezpečnostné problémy
- [x] Pridajte konfiguráciu kvality kódu
- [x] Vytvorte zdieľané pomocné nástroje
- [x] Zdokumentujte bezpečnostné pokyny

### Fáza 2: Krátkodobo (3. – 4. týždeň)
- [x] Aktualizujte zastarané vzory API (Chat Completions → Responses API, Python + TypeScript)
- [ ] Pridajte typové anotácie do všetkých súborov Pythonu (hotové v udržiavanom `shared/` module; ukážky v lekciách zostávajú jednoduché)
- [x] Pridajte pracovné postupy CI/a CD na kontrolu kvality kódu
- [x] Vytvorte pracovný postup bezpečnostného skenovania

### Fáza 3: Strednodobo (2. – 3. mesiac)
- [ ] Pridajte novú lekciu o zabezpečení
- [ ] Pridajte lekciu o nasadení do produkcie
- [x] Vylepšite nastavenie DevContainer
- [ ] Pridajte interaktívne ukážky

### Fáza 4: Dlhodobo (4. mesiac a neskôr)
- [ ] Pridajte pokročilú lekciu o RAG
- [ ] Rozšírte jazykové pokrytie
- [ ] Pridajte komplexnú sadu testov
- [ ] Vytvorte certifikačný program

---

## Záver

Tento plán ponúka štruktúrovaný prístup k vylepšovaniu učebných materiálov Generative AI for Beginners. Riešením bezpečnostných problémov, modernizáciou rozhraní API a doplnením vzdelávacieho obsahu kurz lepšie pripraví študentov na vývoj reálnych aplikácií AI.

V prípade otázok alebo príspevkov otvorte požiadavku v repozitári GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->