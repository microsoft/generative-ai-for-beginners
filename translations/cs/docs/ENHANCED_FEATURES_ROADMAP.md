# Plán vylepšených funkcí a zdokonalení

Tento dokument popisuje doporučená vylepšení a zdokonalení kurikula Generativní AI pro začátečníky na základě komplexní kontroly kódu a analýzy osvědčených postupů v oboru.

## Shrnutí

Kódová základna byla analyzována z hlediska zabezpečení, kvality kódu a efektivity výuky. Tento dokument obsahuje doporučení pro okamžité opravy, krátkodobá vylepšení a budoucí zdokonalení.

---

## 1. Vylepšení zabezpečení (Priorita: kritická)

### 1.1 Okamžité opravy (Dokončeno)

| Problém | Dotčené soubory | Stav |
|-------|----------------|--------|
| Pevně zakódovaný SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Opraveno |
| Chybí validace proměnných prostředí | Více souborů JS/a TS | Opraveno |
| Nebezpečná volání funkcí | `11-integrating-with-function-calling/js-githubmodels/app.js` | Opraveno |
| Úniky popisovačů souborů | `08-building-search-applications/scripts/` | Opraveno |
| Chybějící časové limity požadavků | `09-building-image-applications/python/` | Opraveno |

### 1.2 Další doporučené bezpečnostní funkce

1. **Příklady omezení počtu požadavků**
   - Přidat ukázkový kód, který ukazuje implementaci omezení počtu požadavků pro volání API
   - Předvést postupy exponenciálního prodlužování prodlev

2. **Rotace klíčů API**
   - Přidat dokumentaci k osvědčeným postupům při rotaci klíčů API
   - Uvést příklady použití Azure Key Vault nebo podobných služeb

3. **Integrace bezpečnosti obsahu**
   - Přidat příklady využívající Azure Content Safety API
   - Předvést moderování vstupů/a výstupů

---

## 2. Zlepšení kvality kódu

### 2.1 Přidané konfigurační soubory

| Soubor | Účel |
|------|---------|
| `.eslintrc.json` | Pravidla lintingu pro JavaScript/a TypeScript |
| `.prettierrc` | Standardy formátování kódu |
| `pyproject.toml` | Konfigurace nástrojů pro Python (Black, Ruff, mypy) |

### 2.2 Vytvořené sdílené utility

Nový `shared/python/` modul obsahující:
- `env_utils.py` - Práci s proměnnými prostředí
- `input_validation.py` - Validaci a sanitizaci vstupů
- `api_utils.py` - Bezpečné obálky pro požadavky API

### 2.3 Doporučená vylepšení kódu

1. **Pokrytí typovými anotacemi**
   - Přidat typové anotace do všech souborů Pythonu
   - Ve všech projektech TS povolit přísný režim TypeScriptu

2. **Standardy dokumentace**
   - Přidat docstringy ke všem funkcím Pythonu
   - Přidat komentáře JSDoc ke všem funkcím JavaScriptu/a TypeScriptu

3. **Testovací framework**
   - Přidat konfiguraci pytest a ukázkové testy _(hotovo: konfigurace pytest v `pyproject.toml`; ukázkové testy sdílených utilit v [`tests/`](../../../tests) spouštěné v CI)_
   - Přidat konfiguraci Jest pro JavaScript/a TypeScript

---

## 3. Vylepšení výuky

### 3.1 Nová témata lekcí

1. **Zabezpečení aplikací AI** (Navrhovaná lekce 22)
   - Útoky typu prompt injection a obrana proti nim
   - Správa klíčů API
   - Moderování obsahu
   - Omezování počtu požadavků a prevence zneužití

2. **Nasazení do produkčního prostředí** (Navrhovaná lekce 23)
   - Kontejnerizace pomocí Dockeru
   - CI/a CD pipeline
   - Monitorování a protokolování
   - Správa nákladů

3. **Pokročilé techniky RAG** (Navrhovaná lekce 24)
   - Hybridní vyhledávání (klíčová slova + sémantika)
   - Strategie změny pořadí výsledků
   - Multimodální RAG
   - Metriky vyhodnocování

### 3.2 Vylepšení stávajících lekcí

| Lekce | Doporučené vylepšení |
|--------|------------------------|
| 06 – Generování textu | Přidat příklady streamovaných odpovědí |
| 07 – Chatovací aplikace | Přidat způsoby uchovávání historie konverzace |
| 08 – Vyhledávací aplikace | Přidat srovnání vektorových databází |
| 09 – Generování obrázků | Přidat příklady úprav obrázků/a jejich variací |
| 11 – Volání funkcí | Přidat paralelní volání funkcí |
| 15 – RAG | Přidat srovnání strategií dělení na části |
| 17 – Agenti AI | Přidat orchestraci více agentů |

---

## 4. Modernizace API

### 4.1 Zastaralé vzory API (Migrace dokončena)

Všechny ukázky v Pythonu a TypeScriptu **chatovací** byly migrovány z API Chat Completions na **API Responses** (`client.responses.create(...)` → `response.output_text`).

| Starý vzor | Nový vzor | Stav |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chatovací) | `OpenAI(base_url="<endpoint>/openai/v1/")` (API Responses) | Dokončeno |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Dokončeno |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` balíček `client.responses.create()` → `response.output_text` | Dokončeno |
| `df.append()` (pandas) | `pd.concat()` | Dokončeno |

> **Poznámka:** Beta verze `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) byla vyřazena 26. 8. 2026. Ukázky Microsoft Foundry Models nyní používají `openai` SDK vůči koncovému bodu Foundry `/openai/v1/` : `client.responses.create()` pro modely OpenAI, jako je `gpt-5-mini`, a `client.chat.completions.create()` pro modely jiných poskytovatelů než OpenAI (například Llama) a `temperature` ukázky. `AzureOpenAI()` se záměrně ponechává tam, kde je stále platné (vkládání a generování obrázků).

### 4.2 Nové funkce API k předvedení

1. **Strukturované výstupy** (OpenAI)
   - Režim JSON
   - Volání funkcí s přísnými schématy

2. **Možnosti práce s obrazem**
   - Analýza obrázků pomocí GPT-4o (Vision)
   - Multimodální prompty

3. **Vestavěné nástroje API Responses** (nahrazují zastaralé API Assistants)
   - Interpret kódu
   - Vyhledávání v souborech
   - Vyhledávání na webu a vlastní nástroje

---

## 5. Vylepšení infrastruktury

### 5.1 CI/a vylepšení CD

Implementováno v [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting Pythonu/a formátování (Ruff + Black) je **vynucováno** u udržovaného modulu `shared/` utilit a spouští se **nezávazně** ve zbytku kurikula, spolu s nezávaznou kontrolou ESLint pro JavaScript/a TypeScript. Ukázková základní konfigurace byla:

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

### 5.2 Bezpečnostní skenování

Implementováno v [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analýza CodeQL pro Python a JavaScript/a TypeScript (při odeslání změn, vytvoření žádosti o začlenění a podle týdenního plánu) a také kontrola závislostí při žádostech o začlenění. Ukázková základní konfigurace byla:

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

## 6. Vylepšení prostředí pro vývojáře

### 6.1 Vylepšení DevContaineru

Implementováno v [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) a [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontejner nyní obsahuje rozšíření Pylance, formátovač Black, Ruff, ESLint, Prettier a Copilot, povoluje formátování při uložení propojené s konfigurací Black/a Prettier v repozitáři a instaluje vývojářské nástroje (`ruff`, `black`, `mypy`, `pytest`) aby bylo možné [pracovní postup kontroly kvality kódu](../../../.github/workflows/code-quality.yml) reprodukovat lokálně. Základní `mcr.microsoft.com/devcontainers/universal` obraz již obsahuje Python i Node, takže nejsou potřeba žádné další funkce. Ukázková základní konfigurace byla:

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

### 6.2 Interaktivní hřiště

Zvažte přidání:
- Poznámkové bloky Jupyter s předvyplněnými klíči API (z proměnných prostředí)
- Ukázky v Gradio/a Streamlit pro vizuálně zaměřené studenty
- Interaktivní kvízy pro ověření znalostí

---

## 7. Podpora více jazyků

### 7.1 Aktuální jazykové pokrytí

| Technologie | Pokryté lekce | Stav |
|------------|-----------------|--------|
| Python | Všechny | Dokončeno |
| TypeScript | 06-09, 11 | Částečně |
| JavaScript | 06-08, 11 | Částečně |
| .NET/C# | Některé | Částečně |

### 7.2 Doporučená rozšíření

1. **Go** – Rozvíjející se nástroje pro/AI a ML
2. **Rust** – Aplikace kritické z hlediska výkonu
3. **Java/Kotlin** – Podnikové aplikace

---

## 8. Optimalizace výkonu

### 8.1 Optimalizace na úrovni kódu

1. **Vzory/async/await**
   - Přidat příklady async pro dávkové zpracování
   - Předvést souběžná volání API

2. **Strategie ukládání do mezipaměti**
   - Přidat příklady ukládání vektorových reprezentací do mezipaměti
   - Předvést způsoby ukládání odpovědí do mezipaměti

3. **Optimalizace tokenů**
   - Přidat příklady použití tiktoken
   - Předvést techniky komprese promptů

### 8.2 Příklady optimalizace nákladů

Přidat příklady, které předvedou:
- Výběr modelu podle složitosti úlohy
- Tvorbu promptů s ohledem na efektivní využití tokenů
- Dávkové zpracování hromadných operací

---

## 9. Přístupnost a internacionalizace

### 9.1 Aktuální stav překladů

Všechny překlady jsou **kompletní** a automaticky je vytváří [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), který vytváří a udržuje synchronizované verze kurikula ve více než 50 jazycích s anglickým zdrojem. Přeložený obsah se nachází v `translations/` a lokalizované obrázky v `translated_images/`; úplný seznam dostupných jazyků je uveden v horní části souboru README repozitáře.

| Oblast | Stav |
|--------|--------|
| Pokrytí překlady | Kompletní – více než 50 jazyků, všechny lekce |
| Metoda překladu | Automaticky pomocí [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Synchronizace s anglickým zdrojem | Ano – automaticky se znovu generuje |

### 9.2 Vylepšení přístupnosti

1. Přidat alternativní text ke všem obrázkům
2. Zajistit správné zvýrazňování syntaxe v ukázkách kódu
3. Přidat přepisy ke všem videím
4. Zajistit, aby kontrast barev splňoval pokyny WCAG

---

## 10. Priority implementace

### Fáze 1: Okamžitá (1.–2. týden)
- [x] Opravit kritické bezpečnostní problémy
- [x] Přidat konfiguraci kvality kódu
- [x] Vytvořit sdílené utility
- [x] Zdokumentovat bezpečnostní pokyny

### Fáze 2: Krátkodobá (3.–4. týden)
- [x] Aktualizovat zastaralé vzory API (Chat Completions → Responses API, Python + TypeScript)
- [ ] Přidat typové anotace do všech souborů Pythonu (hotovo pro udržovaný modul `shared/` ; ukázky lekcí zůstávají jednoduché)
- [x] Přidat pracovní postupy CI/a CD pro kvalitu kódu
- [x] Vytvořit pracovní postup bezpečnostního skenování

### Fáze 3: Střednědobá (2.–3. měsíc)
- [ ] Přidat novou lekci o zabezpečení
- [ ] Přidat lekci o nasazení do produkčního prostředí
- [x] Vylepšit nastavení DevContaineru
- [ ] Přidat interaktivní ukázky

### Fáze 4: Dlouhodobá (4. měsíc a dále)
- [ ] Přidat pokročilou lekci o RAG
- [ ] Rozšířit jazykové pokrytí
- [ ] Přidat komplexní sadu testů
- [ ] Vytvořit certifikační program

---

## Závěr

Tento plán nabízí strukturovaný přístup ke zlepšení kurikula Generativní AI pro začátečníky. Řešením bezpečnostních problémů, modernizací API a přidáním výukového obsahu kurz lépe připraví studenty na vývoj aplikací AI pro reálné prostředí.

V případě dotazů nebo příspěvků prosím založte issue v repozitáři GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->