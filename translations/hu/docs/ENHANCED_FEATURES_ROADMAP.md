# Továbbfejlesztett funkciók és fejlesztési ütemterv

Ez a dokumentum a Generative AI for Beginners tananyag ajánlott továbbfejlesztéseit és javításait ismerteti, egy átfogó kódellenőrzés és az iparági bevált gyakorlatok elemzése alapján.

## Vezetői összefoglaló

A kódbázist biztonsági, kódminőségi és oktatási hatékonysági szempontból elemeztük. Ez a dokumentum az azonnali javításokra, a rövid távú fejlesztésekre és a jövőbeli továbbfejlesztésekre vonatkozó ajánlásokat tartalmazza.

---

## 1. Biztonsági fejlesztések (Prioritás: kritikus)

### 1.1 Azonnali javítások (Befejezve)

| Probléma | Érintett fájlok | Állapot |
|-------|----------------|--------|
| Beégetett SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Javítva |
| Hiányzó környezeti változó-ellenőrzés | Több JS-/TS-fájl | Javítva |
| Nem biztonságos függvényhívások | `11-integrating-with-function-calling/js-githubmodels/app.js` | Javítva |
| Fájlkezelő-szivárgások | `08-building-search-applications/scripts/` | Javítva |
| Hiányzó kérés-időtúllépések | `09-building-image-applications/python/` | Javítva |

### 1.2 További ajánlott biztonsági funkciók

1. **Példák sebességkorlátozásra**
   - Példakód hozzáadása az API-hívások sebességkorlátozásának megvalósításához
   - Exponenciális visszalépési minták bemutatása

2. **API-kulcsok rotálása**
   - Útmutató hozzáadása az API-kulcsok rotálásának bevált gyakorlatairól
   - Példák hozzáadása az Azure Key Vault vagy hasonló szolgáltatások használatára

3. **Tartalombiztonsági integráció**
   - Példák hozzáadása az Azure Content Safety API használatára
   - A bemenet/és a kimenet moderálási mintáinak bemutatása

---

## 2. Kódminőségi fejlesztések

### 2.1 Hozzáadott konfigurációs fájlok

| Fájl | Cél |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScript-lintelési szabályok |
| `.prettierrc` | Kódformázási szabványok |
| `pyproject.toml` | Python-eszközök konfigurációja (Black, Ruff, mypy) |

### 2.2 Létrehozott megosztott segédprogramok

Új `shared/python/` modul a következőkkel:
- `env_utils.py` - Környezeti változók kezelése
- `input_validation.py` - Bemenet-ellenőrzés és -tisztítás
- `api_utils.py` - Biztonságos API-kérésburkolók

### 2.3 Ajánlott kódfejlesztések

1. **Típusannotációk lefedettsége**
   - Típusannotációk hozzáadása minden Python-fájlhoz
   - A szigorú TypeScript-mód bekapcsolása minden TS-projektben

2. **Dokumentációs szabványok**
   - Docstringek hozzáadása minden Python-függvényhez
   - JSDoc-megjegyzések hozzáadása minden JavaScript-/és TypeScript-függvényhez

3. **Tesztelési keretrendszer**
   - pytest-konfiguráció és példatesztek hozzáadása _(kész: pytest-konfiguráció a `pyproject.toml`fájlban; példatesztek a megosztott segédprogramokhoz a [`tests/`](../../../tests) folyamatos integrációban futtatva)_
   - Jest-konfiguráció hozzáadása JavaScripthez/és TypeScripthez

---

## 3. Oktatási fejlesztések

### 3.1 Új lecketémák

1. **Biztonság az AI-alkalmazásokban** (Javasolt 22. lecke)
   - Prompt injection támadások és védekezés
   - API-kulcsok kezelése
   - Tartalommoderálás
   - Sebességkorlátozás és visszaélések megelőzése

2. **Éles környezetbe történő telepítés** (Javasolt 23. lecke)
   - Konténerizálás Dockerrel
   - CI-/és CD-folyamatok
   - Monitorozás és naplózás
   - Költségkezelés

3. **Haladó RAG-technikák** (Javasolt 24. lecke)
   - Hibrid keresés (kulcsszó + szemantikus keresés)
   - Újrarangsorolási stratégiák
   - Többmodalitású RAG
   - Értékelési metrikák

### 3.2 Meglévő leckék fejlesztései

| Lecke | Ajánlott fejlesztés |
|--------|------------------------|
| 06 – Szöveggenerálás | Példák hozzáadása a streamelt válaszokra |
| 07 – Csevegőalkalmazások | Beszélgetési memóriaminták hozzáadása |
| 08 – Keresőalkalmazások | Vektoradatbázisok összehasonlításának hozzáadása |
| 09 – Képgenerálás | Képszerkesztési/és variációs példák hozzáadása |
| 11 – Függvényhívás | Párhuzamos függvényhívás hozzáadása |
| 15 – RAG | Darabolási stratégiák összehasonlításának hozzáadása |
| 17 – AI-ügynökök | Többügynökös koordináció hozzáadása |

---

## 4. API-korszerűsítés

### 4.1 Elavult API-minták (Migráció befejezve)

Az összes Python- és TypeScript- **csevegési** minta át lett állítva a Chat Completions API-ról a **Responses API-ra** (`client.responses.create(...)` → `response.output_text`).

| Régi minta | Új minta | Állapot |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (csevegés) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Befejezve |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Befejezve |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` csomag `client.responses.create()` → `response.output_text` | Befejezve |
| `df.append()` (pandas) | `pd.concat()` | Befejezve |

> **Megjegyzés:** A béta `azure-ai-inference` / `@azure-rest/ai-inference` SDK-t (`client.complete()`) 2026-08-26-án kivezették. A Microsoft Foundry Models mintái mostantól az `openai` SDK-t használják a Foundry `/openai/v1/` végponttal: `client.responses.create()` az olyan OpenAI-modellekhez, mint a `gpt-5-mini`, és a `client.chat.completions.create()` nem OpenAI-modellekhez (például a Llama) valamint a `temperature` bemutatókhoz. `AzureOpenAI()` szándékosan megmarad ott, ahol továbbra is megfelelő (beágyazásokhoz és képgeneráláshoz).

### 4.2 Bemutatandó új API-funkciók

1. **Strukturált kimenetek** (OpenAI)
   - JSON-mód
   - Függvényhívás szigorú sémákkal

2. **Látási képességek**
   - Képelemzés GPT-4o-val (vision)
   - Többmodalitású promptok

3. **A Responses API beépített eszközei** (a régi Assistants API helyébe lép)
   - Kódértelmező
   - Fájlkeresés
   - Webes keresés és egyéni eszközök

---

## 5. Infrastruktúra-fejlesztések

### 5.1 CI-/és CD-fejlesztések

Megvalósítva itt: [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python-lintelés/és formázás (Ruff + Black) kikényszerítése **megtörténik** a karbantartott `shared/` segédprogram-modulban, és figyelmeztető jelleggel fut **tájékoztató** módon a tananyag többi részén, valamint egy figyelmeztető jellegű ESLint-ellenőrzés is fut a JavaScript-/és TypeScript-kódon. A szemléltető alapkörnyezet:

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

### 5.2 Biztonsági vizsgálat

Megvalósítva itt: [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-elemzés Pythonhoz és JavaScripthez/és TypeScripthez (push, pull request és heti ütemezés esetén) valamint függőségi felülvizsgálat pull requesteknél. A szemléltető alapkörnyezet:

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

## 6. Fejlesztői élmény fejlesztései

### 6.1 DevContainer-fejlesztések

Megvalósítva itt: [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) és [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): a konténerben mostantól megtalálható a Pylance, a Black formázó, a Ruff, az ESLint, a Prettier és a Copilot-bővítmények; a mentéskori formázás a repó Black-/és Prettier-konfigurációjához van kötve, továbbá települnek a fejlesztői eszközök (`ruff`, `black`, `mypy`, `pytest`) így a [kódminőségi munkafolyamat](../../../.github/workflows/code-quality.yml) helyben is megismételhető. Az `mcr.microsoft.com/devcontainers/universal` alaplemezkép már tartalmazza a Pythont és a Node-ot, ezért nincs szükség további funkciókra. A szemléltető alapkörnyezet:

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

### 6.2 Interaktív játszótér

Érdemes megfontolni a következők hozzáadását:
- Jupyter-jegyzetfüzetek előre kitöltött API-kulcsokkal (környezeti változókon keresztül)
- Gradio-/és Streamlit-demók a vizuális tanulóknak
- Interaktív kvízek az ismeretek felmérésére

---

## 7. Többnyelvű támogatás

### 7.1 Jelenlegi nyelvi lefedettség

| Technológia | Lefedett leckék | Állapot |
|------------|-----------------|--------|
| Python | Összes | Teljes |
| TypeScript | 06-09, 11 | Részleges |
| JavaScript | 06-08, 11 | Részleges |
| .NET/C# | Néhány | Részleges |

### 7.2 Javasolt kiegészítések

1. **Go** - Növekvő érdeklődés az AI-/és ML-eszközök iránt
2. **Rust** - Teljesítménykritikus alkalmazások
3. **Java/Kotlin** - Vállalati alkalmazások

---

## 8. Teljesítményoptimalizálás

### 8.1 Kódszintű optimalizálások

1. **Async/és await minták**
   - Aszinkron példák hozzáadása kötegelt feldolgozáshoz
   - Párhuzamos API-hívások bemutatása

2. **Gyorsítótárazási stratégiák**
   - Példák hozzáadása a beágyazások gyorsítótárazására
   - Válaszok gyorsítótárazási mintáinak bemutatása

3. **Tokenoptimalizálás**
   - Példák hozzáadása a tiktoken használatára
   - Prompttömörítési technikák bemutatása

### 8.2 Költségoptimalizálási példák

Példák hozzáadása a következők bemutatására:
- Modellválasztás a feladat összetettsége alapján
- Prompttervezés a tokenhatékonyság érdekében
- Kötegelt feldolgozás tömeges műveletekhez

---

## 9. Akadálymentesség és nemzetköziesítés

### 9.1 A fordítás jelenlegi állapota

Az összes fordítás **elkészült,** és automatikusan készül az [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)segítségével, amely több mint 50 nyelvi verziót állít elő és tart szinkronban a tananyag angol forrásával. A lefordított tartalom itt található: `translations/` a lokalizált képek pedig itt: `translated_images/`; az elérhető nyelvek teljes listája a repó README-fájljának tetején található.

| Szempont | Állapot |
|--------|--------|
| Fordítási lefedettség | Teljes — több mint 50 nyelv, minden lecke |
| Fordítási módszer | Automatizálva ezzel: [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Szinkronban tartva az angol forrással | Igen — automatikus újragenerálással |

### 9.2 Akadálymentességi fejlesztések

1. Alternatív szöveg hozzáadása minden képhez
2. A kódminták megfelelő szintaxiskiemelésének biztosítása
3. Videóátiratok hozzáadása minden videótartalomhoz
4. A színkontraszt megfeleltetése a WCAG-irányelveknek

---

## 10. Megvalósítási prioritások

### 1. fázis: Azonnali (1–2. hét)
- [x] Kritikus biztonsági problémák javítása
- [x] Kódminőségi konfiguráció hozzáadása
- [x] Megosztott segédprogramok létrehozása
- [x] Biztonsági irányelvek dokumentálása

### 2. fázis: Rövid távú (3–4. hét)
- [x] Elavult API-minták frissítése (Chat Completions → Responses API, Python + TypeScript)
- [ ] Típusannotációk hozzáadása minden Python-fájlhoz (elkészült a karbantartott `shared/` modulban; a leckék mintái egyszerűek maradtak)
- [x] CI-/és CD-munkafolyamatok létrehozása a kódminőséghez
- [x] Biztonsági vizsgálati munkafolyamat létrehozása

### 3. fázis: Középtávú (2–3. hónap)
- [ ] Új biztonsági lecke hozzáadása
- [ ] Éles környezetbe történő telepítésről szóló lecke hozzáadása
- [x] A DevContainer-beállítás fejlesztése
- [ ] Interaktív demók hozzáadása

### 4. fázis: Hosszú távú (4. hónaptól)
- [ ] Haladó RAG-lecke hozzáadása
- [ ] A nyelvi lefedettség bővítése
- [ ] Átfogó tesztcsomag hozzáadása
- [ ] Tanúsítási program létrehozása

---

## Összegzés

Ez az ütemterv strukturált megközelítést kínál a Generative AI for Beginners tananyag fejlesztéséhez. A biztonsági problémák kezelésével, az API-k korszerűsítésével és az oktatási tartalom bővítésével a kurzus jobban felkészíti a tanulókat a valós AI-alkalmazások fejlesztésére.

Kérdés vagy közreműködési szándék esetén nyiss egy issue-t a GitHub-repóban.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->