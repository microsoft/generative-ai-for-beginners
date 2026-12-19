# Išplėstinių funkcijų ir patobulinimų planas

Šiame dokumente, remiantis išsamia kodo peržiūra ir pramonės geriausios praktikos analize, pateikiamos rekomendacijos, kaip patobulinti mokymo programą „Generatyvinis DI pradedantiesiems“.

## Santrauka

Kodo bazė buvo išanalizuota saugumo, kodo kokybės ir mokymo veiksmingumo aspektais. Šiame dokumente pateikiamos rekomendacijos dėl neatidėliotinų pataisų, artimiausio laikotarpio patobulinimų ir būsimų naujovių.

---

## 1. Saugumo patobulinimai (Prioritetas: kritinis)

### 1.1 Neatidėliotinos pataisos (Užbaigta)

| Problema | Paveikti failai | Būsena |
|-------|----------------|--------|
| Kietai įrašytas SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Pataisyta |
| Trūksta aplinkos kintamųjų patikros | Keliuose JS/TS failuose | Pataisyta |
| Nesaugūs funkcijų iškvietimai | `11-integrating-with-function-calling/js-githubmodels/app.js` | Pataisyta |
| Failų deskriptorių nuotėkiai | `08-building-search-applications/scripts/` | Pataisyta |
| Trūksta užklausų skirtųjų laikų | `09-building-image-applications/python/` | Pataisyta |

### 1.2 Rekomenduojamos papildomos saugumo funkcijos

1. **Užklausų dažnio ribojimo pavyzdžiai**
   - Pridėti pavyzdinį kodą, kuriame parodyta, kaip riboti API iškvietimų dažnį
   - Parodyti eksponentinio laukimo intervalo šablonus

2. **API raktų keitimas**
   - Pridėti dokumentaciją apie geriausią API raktų keitimo praktiką
   - Pateikti „Azure Key Vault“ ar panašių paslaugų naudojimo pavyzdžių

3. **Turinio saugos integravimas**
   - Pridėti pavyzdžių, kuriuose naudojama „Azure Content Safety“ API
   - Parodyti įvesties/ir išvesties moderavimo šablonus

---

## 2. Kodo kokybės patobulinimai

### 2.1 Pridėti konfigūracijos failai

| Failas | Paskirtis |
|------|---------|
| `.eslintrc.json` | JavaScript/„TypeScript“ lintinimo taisyklės |
| `.prettierrc` | Kodo formatavimo standartai |
| `pyproject.toml` | „Python“ įrankių konfigūracija (Black, Ruff, mypy) |

### 2.2 Sukurtos bendrosios paskirties priemonės

Naujas `shared/python/` modulis, kuriame yra:
- `env_utils.py` Aplinkos kintamųjų tvarkymas
- `input_validation.py` Įvesties tikrinimas ir sanitarizavimas
- `api_utils.py` Saugios API užklausų apvalkalinės funkcijos

### 2.3 Rekomenduojami kodo patobulinimai

1. **Tipų anotacijų aprėptis**
   - Pridėti tipų anotacijas visuose „Python“ failuose
   - Visuose TS projektuose įjungti griežtą „TypeScript“ režimą

2. **Dokumentacijos standartai**
   - Pridėti docstring komentarus prie visų „Python“ funkcijų
   - Pridėti JSDoc komentarus prie visų „JavaScript“/ir „TypeScript“ funkcijų

3. **Testavimo sistema**
   - Pridėti pytest konfigūraciją ir pavyzdinių testų _(atlikta: pytest konfigūracija faile `pyproject.toml`; pavyzdiniai bendrųjų priemonių testai faile [`tests/`](../../../tests) paleidžiami CI aplinkoje)_
   - Pridėti Jest konfigūraciją „JavaScript“/ir „TypeScript“

---

## 3. Mokymo turinio patobulinimai

### 3.1 Naujos pamokų temos

1. **DI programų sauga** (Siūloma 22 pamoka)
   - Prompt injection atakos ir apsauga nuo jų
   - API raktų tvarkymas
   - Turinio moderavimas
   - Užklausų dažnio ribojimas ir piktnaudžiavimo prevencija

2. **Diegimas į produkcinę aplinką** (Siūloma 23 pamoka)
   - Konteinerizavimas naudojant „Docker“
   - CI/ir CD konvejeriai
   - Stebėsena ir žurnalai
   - Išlaidų valdymas

3. **Pažangūs RAG metodai** (Siūloma 24 pamoka)
   - Hibridinė paieška (pagal raktinius žodžius + semantika)
   - Rezultatų perrikiavimo strategijos
   - Daugiarūšis RAG
   - Vertinimo metrikos

### 3.2 Esamų pamokų patobulinimai

| Pamoka | Rekomenduojamas patobulinimas |
|--------|------------------------|
| 06 – Teksto generavimas | Pridėti srautinio atsako pavyzdžių |
| 07 – Pokalbių programos | Pridėti pokalbio atminties šablonų |
| 08 – Paieškos programos | Pridėti vektorinių duomenų bazių palyginimą |
| 09 – Vaizdų generavimas | Pridėti vaizdų redagavimo/ir variacijų pavyzdžių |
| 11 – Funkcijų iškvietimas | Pridėti lygiagretaus funkcijų iškvietimo pavyzdžių |
| 15 – RAG | Pridėti skaidymo į fragmentus strategijų palyginimą |
| 17 – DI agentai | Pridėti kelių agentų orkestravimą |

---

## 4. API modernizavimas

### 4.1 Nebenaudojami API šablonai (Migravimas užbaigtas)

Visi „Python“ ir „TypeScript“ **pokalbių** pavyzdžiai perkelti iš „Chat Completions“ API į **„Responses“ API.** (`client.responses.create(...)` → `response.output_text`).

| Senasis šablonas | Naujasis šablonas | Būsena |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (pokalbių) | `OpenAI(base_url="<endpoint>/openai/v1/")` („Responses“ API) | Užbaigta |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Užbaigta |
| `@azure/openai` `OpenAIClient.getChatCompletions()` („TypeScript“) | `openai` paketas `client.responses.create()` → `response.output_text` | Užbaigta |
| `df.append()` (pandas) | `pd.concat()` | Užbaigta |

> **Pastaba:** Beta versijos `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) nebenaudojama nuo 2026-08-26. „Microsoft Foundry Models“ pavyzdžiuose dabar naudojamas `openai` SDK su „Foundry“ `/openai/v1/` galiniu punktu: `client.responses.create()` „OpenAI“ modeliams, pvz., `gpt-5-mini`ir `client.chat.completions.create()` ne „OpenAI“ modeliams, (pvz., „Llama“) ir `temperature` demonstracijoms. `AzureOpenAI()` sąmoningai palikta ten, kur ji vis dar tinkama (įterptiniams vektoriams ir vaizdų generavimui).

### 4.2 Naujos API funkcijos, kurias verta pademonstruoti

1. **Struktūrizuotos išvestys** („OpenAI“)
   - JSON režimas
   - Funkcijų iškvietimas naudojant griežtas schemas

2. **Regėjimo galimybės**
   - Vaizdų analizė naudojant GPT-4o (regėjimo galimybę)
   - Daugiarūšės užklausos

3. **„Responses“ API integruoti įrankiai** (pakeičia senąją „Assistants“ API)
   - Kodo interpretatorius
   - Failų paieška
   - Žiniatinklio paieška ir pasirinktiniai įrankiai

---

## 5. Infrastruktūros patobulinimai

### 5.1 CI/ir CD patobulinimai

Įdiegta faile [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): „Python“ lintinimas/ir formatavimas (Ruff + Black) yra **privalomi** palaikomame `shared/` priemonių modulyje ir vykdomi **kaip rekomendacija** likusioje mokymo programos dalyje, taip pat vykdoma rekomendacinė ESLint patikra „JavaScript“/ir „TypeScript“ kodui. Pavyzdinė pradinė konfigūracija buvo tokia:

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

### 5.2 Saugumo skenavimas

Įdiegta faile [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): „CodeQL“ analizė „Python“ ir „JavaScript“/bei „TypeScript“ kodui (atliekama po kiekvieno išsiuntimo, pull request ir pagal savaitinį tvarkaraštį) taip pat pull request tikrinamos priklausomybės. Pavyzdinė pradinė konfigūracija buvo tokia:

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

## 6. Kūrėjo darbo patirties patobulinimai

### 6.1 „DevContainer“ patobulinimai

Įdiegta faile [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) ir [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): į konteinerį dabar įtraukti „Pylance“, „Black“ formatavimo įrankis, „Ruff“, „ESLint“, „Prettier“ ir „Copilot“ plėtiniai; įjungtas formatavimas išsaugant, susietas su saugyklos Black/ir „Prettier“ konfigūracija, taip pat įdiegiami kūrėjo įrankiai (`ruff`, `black`, `mypy`, `pytest`) kad [kodo kokybės darbo eiga](../../../.github/workflows/code-quality.yml) būtų atkuriama vietoje. Pagrindiniame `mcr.microsoft.com/devcontainers/universal` atvaizde jau yra „Python“ ir „Node“, todėl papildomų funkcijų nereikia. Pavyzdinė pradinė konfigūracija buvo tokia:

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

### 6.2 Interaktyvi žaidimų aikštelė

Apsvarstykite galimybę pridėti:
- „Jupyter“ bloknotų su iš anksto užpildytais API raktais (per aplinkos kintamuosius)
- „Gradio“/ir „Streamlit“ demonstracijų vizualiai informaciją geriau įsimenantiems besimokantiesiems
- Interaktyvių žinių patikrinimo viktorinų

---

## 7. Palaikymas kelioms programavimo kalboms

### 7.1 Dabartinė kalbų aprėptis

| Technologija | Pamokos | Būsena |
|------------|-----------------|--------|
| Python | Visos | Užbaigta |
| TypeScript | 06-09, 11 | Dalinė |
| JavaScript | 06-08, 11 | Dalinė |
| .NET/C# | Kai kurios | Dalinė |

### 7.2 Rekomenduojami papildymai

1. **Go** – Auga DI/ir ML įrankių populiarumas
2. **Rust** – Našumui jautrios programos
3. **Java/Kotlin** – Įmonių programos

---

## 8. Našumo optimizavimas

### 8.1 Kodo lygmens optimizavimas

1. **Async/ir Await šablonai**
   - Pridėti async pavyzdžių paketiniam apdorojimui
   - Pademonstruoti lygiagrečius API iškvietimus

2. **Spartinimo strategijos**
   - Pridėti įterptinių vektorių spartinimo pavyzdžių
   - Pademonstruoti atsakymų spartinimo šablonus

3. **Žetonų optimizavimas**
   - Pridėti tiktoken naudojimo pavyzdžių
   - Pademonstruoti užklausų glaudinimo būdus

### 8.2 Išlaidų optimizavimo pavyzdžiai

Pridėti pavyzdžių, kuriuose demonstruojama:
- Modelio pasirinkimas pagal užduoties sudėtingumą
- Užklausų inžinerija, padedanti efektyviai naudoti žetonus
- Paketinis masinių operacijų apdorojimas

---

## 9. Prieinamumas ir internacionalizavimas

### 9.1 Dabartinė vertimų būklė

Visi vertimai yra **užbaigti** ir automatiškai sugeneruojami naudojant [„Azure Co-op Translator“](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), kuris sukuria ir palaiko sinchronizuotas daugiau nei 50 mokymo programos kalbinių versijų pagal anglišką originalą. Išverstas turinys saugomas aplanke `translations/` , o lokalizuoti vaizdai – aplanke `translated_images/`; visas galimų kalbų sąrašas pateikiamas saugyklos README failo viršuje.

| Aspektas | Būsena |
|--------|--------|
| Vertimų aprėptis | Užbaigta — daugiau nei 50 kalbų, visos pamokos |
| Vertimo metodas | Automatizuotas naudojant [„Azure Co-op Translator“](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Sinchronizuojama su anglišku originalu | Taip — automatiškai sugeneruojama iš naujo |

### 9.2 Prieinamumo patobulinimai

1. Pridėti alternatyvųjį tekstą prie visų vaizdų
2. Užtikrinti tinkamą kodo pavyzdžių sintaksės paryškinimą
3. Pridėti visų vaizdo įrašų transkripcijas
4. Užtikrinti, kad spalvų kontrastas atitiktų WCAG gaires

---

## 10. Įgyvendinimo prioritetai

### 1 etapas: neatidėliotini darbai (1–2 savaitė)
- [x] Ištaisyti kritines saugumo problemas
- [x] Pridėti kodo kokybės konfigūraciją
- [x] Sukurti bendrąsias priemones
- [x] Dokumentuoti saugumo gaires

### 2 etapas: trumpalaikiai darbai (3–4 savaitė)
- [x] Atnaujinti nebenaudojamų API šablonus („Chat Completions“ → „Responses“ API, „Python“ + „TypeScript“)
- [ ] Pridėti tipų anotacijas visuose „Python“ failuose (atlikta palaikomame `shared/` modulyje; pamokų pavyzdžiai palikti paprasti)
- [x] Pridėti CI/ir CD darbo eigas kodo kokybei užtikrinti
- [x] Sukurti saugumo skenavimo darbo eigą

### 3 etapas: vidutinės trukmės darbai (2–3 mėnuo)
- [ ] Pridėti naują saugumo pamoką
- [ ] Pridėti pamoką apie diegimą į produkcinę aplinką
- [x] Patobulinti „DevContainer“ sąranką
- [ ] Pridėti interaktyvių demonstracijų

### 4 etapas: ilgalaikiai darbai (4 mėnuo ir vėliau)
- [ ] Pridėti pažangaus RAG pamoką
- [ ] Išplėsti palaikomų kalbų aprėptį
- [ ] Pridėti išsamų testų rinkinį
- [ ] Sukurti sertifikavimo programą

---

## Išvada

Šiame plane pateikiamas struktūruotas požiūris į mokymo programos „Generatyvinis DI pradedantiesiems“ tobulinimą. Sprendžiant saugumo problemas, modernizuojant API ir papildant mokymo turinį, kursas geriau parengs studentus kurti realias DI programas.

Jei turite klausimų ar norite prisidėti, atidarykite problemą „GitHub“ saugykloje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->