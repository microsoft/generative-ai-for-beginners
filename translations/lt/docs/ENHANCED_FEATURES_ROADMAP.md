# Patobulintų funkcijų ir patobulinimų planas

Šiame dokumente pateikiami siūlomi Generatyvinio AI pradedantiesiems mokymo plano patobulinimai, pagrįsti išsamiu kodo peržiūrėjimu ir pramonės geriausių praktikų analize.

## Vykdomoji santrauka

Kodo bazė buvo analizuojama dėl saugumo, kodo kokybės ir mokymo efektyvumo. Šiame dokumente pateikiamos rekomendacijos nedelsiant taisyti, artimiausiems patobulinimams ir būsimiems papildymams.

---

## 1. Saugumo patobulinimai (Prioritetas: Kritinis)

### 1.1 Nedelsiami taisymai (baigta)

| Problema | Pažeisti failai | Būsena |
|-------|----------------|--------|
| Užkoduotas SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Ištaisyta |
| Trūksta aplinkos kintamųjų validacijos | Keli JS/TS failai | Ištaisyta |
| Nesaugūs funkcijų kvietimai | `11-integrating-with-function-calling/js-githubmodels/app.js` | Ištaisyta |
| Failų valdiklių nutekėjimas | `08-building-search-applications/scripts/` | Ištaisyta |
| Trūksta užklausų laiko limitų | `09-building-image-applications/python/` | Ištaisyta |

### 1.2 Rekomenduojamos papildomos saugumo funkcijos

1. **Ribojimo pavyzdžiai**
   - Pridėti pavyzdinį kodą, rodantį, kaip įgyvendinti ribojimą API kvietimams
   - Demonstruoti eksponentinio atidėjimo modelius

2. **API rakto keitimas**
   - Pridėti dokumentaciją apie geriausias API raktų keitimo praktikas
   - Įtraukti pavyzdžių, kaip naudoti Azure Key Vault ar panašias paslaugas

3. **Turinio saugumo integracija**
   - Pridėti pavyzdžių, naudojančių Azure Content Safety API
   - Demonstruoti įvesties/išvesties moderavimo modelius

---

## 2. Kodo kokybės patobulinimai

### 2.1 Pridėti konfigūracijos failai

| Failas | Paskirtis |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScript linterio taisyklės |
| `.prettierrc` | Kodo formatavimo standartai |
| `pyproject.toml` | Python įrankių konfigūracija (Black, Ruff, mypy) |

### 2.2 Sukurti bendri įrankiai

Naujas `shared/python/` modulis su:
- `env_utils.py` - Aplinkos kintamųjų valdymas
- `input_validation.py` - Įvesties validacija ir sanitarija
- `api_utils.py` - Saugių API užklausų pakuotės

### 2.3 Rekomenduojami kodo patobulinimai

1. **Tipų anotacijų aprėptis**
   - Pridėti tipų anotacijas visiems Python failams
   - Įjungti griežtą TypeScript režimą visuose TS projektuose

2. **Dokumentacijos standartai**
   - Pridėti docstring’us visoms Python funkcijoms
   - Pridėti JSDoc komentarus visoms JavaScript/TypeScript funkcijoms

3. **Testavimo sistema**
   - Pridėti pytest konfigūraciją ir pavyzdinius testus _(padaryta: pytest konfigūracija `pyproject.toml`; pavyzdiniai testai bendriems įrankiams [`tests/`](../../../tests) vykdomi CI)_
   - Pridėti Jest konfigūraciją JavaScript/TypeScript

---

## 3. Mokymo patobulinimai

### 3.1 Naujos pamokų temos

1. **Saugumas AI taikymuose** (Siūloma pamoka 22)
   - Užklausos injekcijos atakos ir apsauga
   - API raktų valdymas
   - Turinio moderavimas
   - Ribojimas ir piktnaudžiavimo prevencija

2. **Produkcinė diegimo aplinka** (Siūloma pamoka 23)
   - Konteinerizavimas su Docker
   - CI/CD vamzdynai
   - Monitoringo ir žurnalo kūrimas
   - Sąnaudų valdymas

3. **Pažangios RAG technikos** (Siūloma pamoka 24)
   - Hibridinis paieškos metodas (raktinis žodis + semantika)
   - Perreitingavimo strategijos
   - Multi-modalinis RAG
   - Vertinimo metrika

### 3.2 Esamų pamokų patobulinimai

| Pamoka | Rekomenduojamas patobulinimas |
|--------|------------------------|
| 06 - Teksto generavimas | Pridėti srautinio atsakymo pavyzdžius |
| 07 - Pokalbių programos | Pridėti pokalbių atminties modelius |
| 08 - Paieškos programos | Pridėti vektorinės duomenų bazės palyginimą |
| 09 - Vaizdų generavimas | Pridėti vaizdų redagavimo/variantų pavyzdžius |
| 11 - Funkcijų kvietimas | Pridėti lygiagretų funkcijų kvietimą |
| 15 - RAG | Pridėti skaidymo strategijų palyginimą |
| 17 - AI agentai | Pridėti daugiaagentės orkestracijos pavyzdžių |

---

## 4. API modernizavimas

### 4.1 Pasenę API modeliai (Migracija baigta)

Visi Python ir TypeScript **pokalbių** pavyzdžiai yra pereiti nuo Chat Completions API prie **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Senas modelis | Naujas modelis | Būsena |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (pokalbiai) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Baigta |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Baigta |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` paketas `client.responses.create()` → `response.output_text` | Baigta |
| `df.append()` (pandas) | `pd.concat()` | Baigta |

> **Pastaba:** Beta versijos `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) buvo nutrauktas 2026-08-26. Microsoft Foundry Models pavyzdžiai dabar naudoja `openai` SDK su Foundry `/openai/v1/` galu: `client.responses.create()` OpenAI modeliams, tokiems kaip `gpt-5-mini`, ir `client.chat.completions.create()` ne OpenAI modeliams (pvz., Llama) bei `temperature` demonstracijoms. `AzureOpenAI()` išlaikytas, kur dar galioja (embedinimai ir vaizdų generavimas).

### 4.2 Naujos API funkcijos demonstravimui

1. **Struktūruotos išvestys** (OpenAI)
   - JSON režimas
   - Funkcijų kvietimas su griežtais schemomis

2. **Vizijos galimybės**
   - Vaizdų analizė su GPT-4o (vizija)
   - Multi-modalūs įvesties užklausimai

3. **Responses API integruoti įrankiai** (pakeičia seną Assistants API)
   - Kodo interpretatorius
   - Failų paieška
   - Interneto paieška ir pasirinktinis įrankiai

---

## 5. Infrastruktūros patobulinimai

### 5.1 CI/CD patobulinimai

Įgyvendinta [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python lintinimas/formatavimas (Ruff + Black) yra **privalomas** palaikomam `shared/` įrankių moduliui ir veikia **patariamojo** lygio likusioje mokymo programoje, papildomai vykdomas patariamojo lygio ESLint JavaScript/TypeScript. Iliustracinė bazė buvo:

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

### 5.2 Saugumo skanavimas

Įgyvendinta [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL analizė Python ir JavaScript/TypeScript (push, pull request ir savaitinis tvarkaraštis) bei priklausomybių peržiūra pull request metu. Iliustracinė bazė buvo:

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

## 6. Kūrėjo patirties patobulinimai

### 6.1 DevContainer patobulinimai

Įgyvendinta [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) ir [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): konteineryje dabar yra Pylance, Black formatavimo įrankis, Ruff, ESLint, Prettier ir Copilot plėtiniai, įjungtas formatavimas įrašymo metu pagal repozitorijos Black/Prettier konfigūraciją, įdiegti kūrėjų įrankiai (`ruff`, `black`, `mypy`, `pytest`), kad [kodo kokybės darbo eiga](../../../.github/workflows/code-quality.yml) būtų galima atkartoti vietoje. `mcr.microsoft.com/devcontainers/universal` bazinis vaizdas jau įtraukia Python ir Node, tad papildomų funkcijų nereikia. Iliustracinė bazė buvo:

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

### 6.2 Interaktyvus žaidimų aikštelė

Apsvarstyti galimybę pridėti:
- Jupyter užrašų knygutes su iš anksto įkeltais API raktais (per aplinkos kintamuosius)
- Gradio/Streamlit demonstracijas vizualiems mokiniams
- Interaktyvius testus žinių vertinimui

---

## 7. Daugiakalbė parama

### 7.1 Dabartinė kalbų aprėptis

| Technologija | Apimtos pamokos | Būsena |
|------------|-----------------|--------|
| Python | Visos | Baigta |
| TypeScript | 06-09, 11 | Dalinė |
| JavaScript | 06-08, 11 | Dalinė |
| .NET/C# | Kai kurios | Dalinė |

### 7.2 Rekomenduojami papildymai

1. **Go** - Vis daugiau naudojama AI/ML įrankiuose
2. **Rust** - Programėlėms, kur reikalingas našumas
3. **Java/Kotlin** - Įmonių programėlėms

---

## 8. Veiklos optimizavimas

### 8.1 Kodo lygmens optimizacijos

1. **Async/Await modeliai**
   - Pridėti asinchroninius pavyzdžius masinio apdorojimo atvejams
   - Demonstruoti lygiagrečius API kvietimus

2. **Talpinimo strategijos**
   - Pridėti embedding talpinimo pavyzdžius
   - Demonstruoti atsakymų talpinimo modelius

3. **Tokenų optimizavimas**
   - Pridėti tiktoken naudojimo pavyzdžius
   - Demonstruoti užklausų suspaudimo metodus

### 8.2 Sąnaudų optimizavimo pavyzdžiai

Pridėti pavyzdžių, demonstruojančių:
- Modelio parinkimą pagal užduoties sudėtingumą
- Užklausų konstravimo metodus efektyviam tokenų naudojimui
- Masinio apdorojimo pavyzdžius daugeliui operacijų

---

## 9. Prieinamumas ir internacionalizavimas

### 9.1 Dabartinė vertimo būklė

Visi vertimai yra **baigti** ir generuojami automatiškai naudojant [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), kuris palaiko daugiau nei 50 kalbų versijų mokymo medžiagos sinchronizaciją su anglišku tekstu. Išverstas turinys yra po `translations/`, o lokalizuoti vaizdai po `translated_images/`; pilnas prieinamų kalbų sąrašas pateikiamas repozitorijos README pradžioje.

| Sritis | Būsena |
|--------|--------|
| Vertimo aprėptis | Baigta — daugiau nei 50 kalbų, visos pamokos |
| Vertimo metodas | Automatizuotas per [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Sinchronizuojama su anglų šaltiniu | Taip — automatiškai atnaujinama |

### 9.2 Prieinamumo patobulinimai

1. Pridėti alt tekstą visiems paveikslėliams
2. Užtikrinti kodo pavyzdžių teisingą sintaksės grimzdymą
3. Pridėti vaizdo įrašų transkriptus visam video turiniui
4. Užtikrinti spalvų kontrastą pagal WCAG gaires

---

## 10. Įgyvendinimo prioritetai

### 1 etapas: Nedelsiant (1-2 savaitės)
- [x] Ištaisyti kritines saugumo problemas
- [x] Pridėti kodo kokybės konfigūraciją
- [x] Sukurti bendrus įrankius
- [x] Dokumentuoti saugumo rekomendacijas

### 2 etapas: Trumpalaikis (3-4 savaitės)
- [x] Atnaujinti pasenusius API modelius (Chat Completions → Responses API, Python + TypeScript)
- [ ] Pridėti tipų anotacijas visiems Python failams (padaryta palaikomam `shared/` moduliui; pamokų pavyzdžiai išlaikyti paprastais)
- [x] Pridėti CI/CD darbo eigos kodo kokybei
- [x] Sukurti saugumo skanavimo darbo eigą

### 3 etapas: Vidutinis terminas (2-3 mėnesiai)
- [ ] Pridėti naują saugumo pamoką
- [ ] Pridėti produktinės aplinkos diegimo pamoką
- [x] Patobulinti DevContainer nustatymus
- [ ] Pridėti interaktyvias demonstracijas

### 4 etapas: Ilgalaikis (4+ mėnesiai)
- [ ] Pridėti pažangią RAG pamoką
- [ ] Išplėsti kalbų aprėptį
- [ ] Pridėti išsamų testų paketą
- [ ] Sukurti sertifikavimo programą

---

## Išvada

Šis planas pateikia struktūruotą požiūrį į Generatyvinio AI pradedantiesiems mokymo programos tobulinimą. Sprendžiant saugumo problemas, modernizuojant API ir pridedant mokomąjį turinį, kursas geriau pasiruoš realaus pasaulio AI taikymų kūrimui.

Dėl klausimų ar prisidėjimo prašome atverti problemą GitHub repozitorijoje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->