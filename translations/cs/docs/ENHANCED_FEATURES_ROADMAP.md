# Plán vylepšení a rozšíření funkcí

Tento dokument popisuje doporučená rozšíření a vylepšení osnovy Generative AI for Beginners na základě komplexní revize kódu a analýzy osvědčených postupů v oboru.

## Shrnutí

Kódová základna byla analyzována z hlediska zabezpečení, kvality kódu a vzdělávací účinnosti. Tento dokument obsahuje doporučení pro okamžité opravy, krátkodobá vylepšení a budoucí rozšíření.

---

## 1. Vylepšení zabezpečení (priorita: kritická)

### 1.1 Okamžité opravy (dokončeno)

| Problém | Dotčené soubory | Stav |
|-------|----------------|--------|
| Natvrdo zadaný SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Opraveno |
| Chybějící ověřování env | Více souborů JS/TS | Opraveno |
| Nebezpečná volání funkcí | `11-integrating-with-function-calling/js-githubmodels/app.js` | Opraveno |
| Úniky popisovačů souborů | `08-building-search-applications/scripts/` | Opraveno |
| Chybějící časové limity požadavků | `09-building-image-applications/python/` | Opraveno |

### 1.2 Doporučené další funkce zabezpečení

1. **Příklady omezení rychlosti požadavků**
   - Přidat ukázkový kód pro implementaci omezení rychlosti volání API
   - Předvést vzorce exponenciálního prodlužování čekání

2. **Rotace klíčů API**
   - Přidat dokumentaci k osvědčeným postupům při rotaci klíčů API
   - Zahrnout příklady použití Azure Key Vault nebo podobných služeb

3. **Integrace zabezpečení obsahu**
   - Přidat příklady využívající Azure Content Safety API
   - Předvést postupy moderování vstupů a výstupů

---

## 2. Zlepšení kvality kódu

### 2.1 Přidané konfigurační soubory

| Soubor | Účel |
|------|---------|
| `.eslintrc.json` | Pravidla lintování JavaScriptu/TypeScriptu |
| `.prettierrc` | Standardy formátování kódu |
| `pyproject.toml` | Konfigurace nástrojů pro Python (Black, Ruff, mypy) |

### 2.2 Vytvořené sdílené nástroje

Nový modul `shared/python/` obsahuje:
- `env_utils.py` - Zpracování proměnných prostředí
- `input_validation.py` - Ověřování a sanitizace vstupů
- `api_utils.py` - Bezpečné obaly pro požadavky API

### 2.3 Doporučená vylepšení kódu

1. **Pokrytí typovými anotacemi**
   - Přidat typové anotace do všech souborů Pythonu
   - Ve všech projektech TS povolit přísný režim TypeScriptu

2. **Standardy dokumentace**
   - Přidat docstringy ke všem funkcím Pythonu
   - Přidat komentáře JSDoc ke všem funkcím JavaScriptu/TypeScriptu

3. **Testovací framework**
   - Přidat konfiguraci pytest a ukázkové testy _(hotovo: konfigurace pytest v `pyproject.toml`; ukázkové testy sdílených nástrojů v [`tests/`](../../../tests) se spouštějí v CI)_
   - Přidat konfiguraci Jest pro JavaScript/TypeScript

---

## 3. Vzdělávací vylepšení

### 3.1 Nová témata lekcí

1. **Zabezpečení aplikací AI** (navrhovaná lekce 22)
   - Útoky typu prompt injection a obrana proti nim
   - Správa klíčů API
   - Moderování obsahu
   - Omezení rychlosti požadavků a prevence zneužití

2. **Nasazení do produkčního prostředí** (navrhovaná lekce 23)
   - Kontejnerizace pomocí Dockeru
   - Kanály CI/CD
   - Monitorování a protokolování
   - Správa nákladů

3. **Pokročilé techniky RAG** (navrhovaná lekce 24)
   - Hybridní vyhledávání (klíčová slova + sémantika)
   - Strategie přerazení
   - Multimodální RAG
   - Metriky vyhodnocení

### 3.2 Vylepšení stávajících lekcí

| Lekce | Doporučené vylepšení |
|--------|------------------------|
| 06 – Generování textu | Přidat příklady streamovaných odpovědí |
| 07 – Chatovací aplikace | Přidat vzorce paměti konverzace |
| 08 – Vyhledávací aplikace | Přidat srovnání vektorových databází |
| 09 – Generování obrázků | Přidat příklady úprav a variací obrázků |
| 11 – Volání funkcí | Přidat paralelní volání funkcí |
| 15 – RAG | Přidat srovnání strategií dělení na části |
| 17 – Agenti AI | Přidat orchestraci více agentů |

---

## 4. Modernizace API

### 4.1 Zastaralé vzorce API (migrace dokončena)

Všechny ukázky **chatu** v Pythonu a TypeScriptu byly převedeny z Chat Completions API na **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Starý vzorec | Nový vzorec | Stav |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Dokončeno |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Dokončeno |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | Balíček `openai` `client.responses.create()` → `response.output_text` | Dokončeno |
| `df.append()` (pandas) | `pd.concat()` | Dokončeno |

> **Poznámka:** Beta SDK `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) bylo ukončeno 2026-08-26. Ukázky Microsoft Foundry Models nyní používají SDK `openai` s koncovým bodem Foundry `/openai/v1/`: `client.responses.create()` pro modely OpenAI, jako je `gpt-5-mini`, a `client.chat.completions.create()` pro modely jiných výrobců než OpenAI (např. Llama) a ukázky `temperature`. `AzureOpenAI()` záměrně zůstává v případech, kde je stále platné (vložení a generování obrázků).

### 4.2 Nové funkce API k předvedení

1. **Strukturované výstupy** (OpenAI)
   - Režim JSON
   - Volání funkcí s přísnými schématy

2. **Možnosti práce s obrazem**
   - Analýza obrázků pomocí GPT-4o (vision)
   - Multimodální prompty

3. **Vestavěné nástroje Responses API** (nahrazují zastaralé Assistants API)
   - Interpret kódu
   - Vyhledávání v souborech
   - Webové vyhledávání a vlastní nástroje

---

## 5. Vylepšení infrastruktury

### 5.1 Vylepšení CI/CD

Implementováno v [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): lintování a formátování Pythonu (Ruff + Black) se **vynucuje** u udržovaného modulu nástrojů `shared/` a v ostatní části osnovy se spouští **pouze jako doporučení**, stejně jako doporučující kontrola ESLint pro JavaScript/TypeScript. Ilustrativní základní konfigurace byla:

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

Implementováno v [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analýza CodeQL pro Python a JavaScript/TypeScript (při pushnutí, žádosti o začlenění a podle týdenního plánu) a kontrola závislostí u žádostí o začlenění. Ilustrativní základní konfigurace byla:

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

Implementováno v [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) a [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontejner nyní obsahuje rozšíření Pylance, formátovač Black, Ruff, ESLint, Prettier a Copilot, povoluje formátování při ukládání propojené s konfigurací Black/Prettier v repozitáři a instaluje vývojářské nástroje (`ruff`, `black`, `mypy`, `pytest`), aby bylo možné místně reprodukovat [pracovní postup kontroly kvality kódu](../../../.github/workflows/code-quality.yml). Základní obraz `mcr.microsoft.com/devcontainers/universal` již obsahuje Python a Node, takže nejsou potřeba žádné další funkce. Ilustrativní základní konfigurace byla:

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

### 6.2 Interaktivní prostředí

Zvažte přidání:
- Notebooků Jupyter s předvyplněnými klíči API (prostřednictvím prostředí)
- Ukázek Gradio/Streamlit pro vizuální typy studentů
- Interaktivních kvízů k ověření znalostí

---

## 7. Podpora více programovacích jazyků

### 7.1 Aktuální pokrytí programovacích jazyků

| Technologie | Pokryté lekce | Stav |
|------------|-----------------|--------|
| Python | Všechny | Dokončeno |
| TypeScript | 06-09, 11 | Částečné |
| JavaScript | 06-08, 11 | Částečné |
| .NET/C# | Některé | Částečné |

### 7.2 Doporučená rozšíření

1. **Go** – Roste jeho využití v nástrojích AI/ML
2. **Rust** – Výkonnostně kritické aplikace
3. **Java/Kotlin** – Podnikové aplikace

---

## 8. Optimalizace výkonu

### 8.1 Optimalizace na úrovni kódu

1. **Vzorce async/await**
   - Přidat asynchronní příklady dávkového zpracování
   - Předvést souběžná volání API

2. **Strategie ukládání do mezipaměti**
   - Přidat příklady ukládání vektorových reprezentací do mezipaměti
   - Předvést vzorce ukládání odpovědí do mezipaměti

3. **Optimalizace tokenů**
   - Přidat příklady použití tiktoken
   - Předvést techniky komprese promptů

### 8.2 Příklady optimalizace nákladů

Přidat příklady, které předvádějí:
- Výběr modelu podle složitosti úlohy
- Tvorbu promptů s ohledem na efektivní využití tokenů
- Dávkové zpracování hromadných operací

---

## 9. Přístupnost a internacionalizace

### 9.1 Aktuální stav překladů

Všechny překlady jsou **dokončeny** a automaticky je vytváří [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), který udržuje více než 50 jazykových verzí osnovy synchronizovaných s anglickým zdrojem. Přeložený obsah se nachází v `translations/` a lokalizované obrázky v `translated_images/`; úplný seznam dostupných jazyků je zveřejněn v horní části souboru README repozitáře.

| Oblast | Stav |
|--------|--------|
| Pokrytí překlady | Dokončeno — více než 50 jazyků, všechny lekce |
| Způsob překladu | Automaticky pomocí [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Synchronizace s anglickým zdrojem | Ano — automaticky se znovu generuje |

### 9.2 Vylepšení přístupnosti

1. Přidat alternativní text ke všem obrázkům
2. Zajistit správné zvýrazňování syntaxe v ukázkách kódu
3. Přidat přepisy všech videoobsahů
4. Zajistit, aby kontrast barev splňoval pokyny WCAG

---

## 10. Priority implementace

### Fáze 1: Okamžitě (1.–2. týden)
- [x] Opravit kritické bezpečnostní problémy
- [x] Přidat konfiguraci kvality kódu
- [x] Vytvořit sdílené nástroje
- [x] Zdokumentovat bezpečnostní pokyny

### Fáze 2: Krátkodobě (3.–4. týden)
- [x] Aktualizovat zastaralé vzorce API (Chat Completions → Responses API, Python + TypeScript)
- [ ] Přidat typové anotace do všech souborů Pythonu (hotovo pro udržovaný modul `shared/`; ukázky lekcí zůstaly jednoduché)
- [x] Přidat pracovní postupy CI/CD pro kvalitu kódu
- [x] Vytvořit pracovní postup bezpečnostního skenování

### Fáze 3: Střednědobě (2.–3. měsíc)
- [ ] Přidat lekci o zabezpečení
- [ ] Přidat lekci o nasazení do produkčního prostředí
- [x] Vylepšit nastavení DevContaineru
- [ ] Přidat interaktivní ukázky

### Fáze 4: Dlouhodobě (4. měsíc a dále)
- [ ] Přidat lekci o pokročilém RAG
- [ ] Rozšířit pokrytí programovacích jazyků
- [ ] Přidat komplexní sadu testů
- [ ] Vytvořit certifikační program

---

## Závěr

Tento plán nabízí strukturovaný přístup ke zlepšení osnovy Generative AI for Beginners. Řešením bezpečnostních problémů, modernizací API a přidáním vzdělávacího obsahu kurz lépe připraví studenty na vývoj aplikací AI v reálném světě.

V případě dotazů nebo příspěvků otevřete issue v repozitáři GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->