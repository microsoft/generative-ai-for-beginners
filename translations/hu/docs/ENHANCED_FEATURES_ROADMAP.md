# Továbbfejlesztési és fejlesztési ütemterv

Ez a dokumentum a Generative AI for Beginners tananyaghoz ajánlott továbbfejlesztéseket és javításokat ismerteti, átfogó kódátvizsgálás és az iparági legjobb gyakorlatok elemzése alapján.

## Vezetői összefoglaló

A kódbázist biztonsági, kódminőségi és oktatási hatékonysági szempontból elemeztük. A dokumentum azonnali javításokra, rövid távú fejlesztésekre és jövőbeli bővítésekre tesz ajánlásokat.

---

## 1. Biztonsági fejlesztések (Prioritás: kritikus)

### 1.1 Azonnali javítások (Elkészült)

| Probléma | Érintett fájlok | Állapot |
|-------|----------------|--------|
| Kódba égetett SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Javítva |
| Hiányzó környezeti változó ellenőrzése | Több JS/TS-fájl | Javítva |
| Nem biztonságos függvényhívások | `11-integrating-with-function-calling/js-githubmodels/app.js` | Javítva |
| Le nem zárt fájlkezelők | `08-building-search-applications/scripts/` | Javítva |
| Hiányzó kérési időkorlátok | `09-building-image-applications/python/` | Javítva |

### 1.2 További ajánlott biztonsági funkciók

1. **Példák a hívások gyakoriságának korlátozására**
   - Példakód hozzáadása az API-hívások gyakoriságának korlátozására
   - Exponenciális várakozási minták bemutatása

2. **API-kulcsok rotációja**
   - Dokumentáció hozzáadása az API-kulcsok rotációjának legjobb gyakorlatairól
   - Példák az Azure Key Vault vagy hasonló szolgáltatások használatára

3. **Tartalombiztonsági integráció**
   - Példák hozzáadása az Azure Content Safety API használatára
   - Bemeneti/kimeneti moderálási minták bemutatása

---

## 2. Kódminőségi fejlesztések

### 2.1 Hozzáadott konfigurációs fájlok

| Fájl | Cél |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScript lintelési szabályok |
| `.prettierrc` | Kódformázási szabványok |
| `pyproject.toml` | Python-eszközök konfigurációja (Black, Ruff, mypy) |

### 2.2 Létrehozott megosztott segédeszközök

Új `shared/python/` modul az alábbiakkal:
- `env_utils.py` - Környezeti változók kezelése
- `input_validation.py` - Bemenet ellenőrzése és tisztítása
- `api_utils.py` - Biztonságos API-kérésburkolók

### 2.3 Ajánlott kódfejlesztések

1. **Típustippek lefedettsége**
   - Típustippek hozzáadása minden Python-fájlhoz
   - Szigorú TypeScript mód engedélyezése minden TS-projektben

2. **Dokumentációs szabványok**
   - Docstringek hozzáadása minden Python-függvényhez
   - JSDoc-kommentek hozzáadása minden JavaScript/TypeScript függvényhez

3. **Tesztelési keretrendszer**
   - pytest-konfiguráció és példatesztek hozzáadása _(elkészült: pytest-konfiguráció itt: `pyproject.toml`; a megosztott segédeszközök példatesztjei itt: [`tests/`](../../../tests) a CI-ben futnak)_
   - Jest-konfiguráció hozzáadása JavaScript/TypeScript célra

---

## 3. Oktatási fejlesztések

### 3.1 Új leckék témái

1. **Biztonság a mesterséges intelligenciát használó alkalmazásokban** (Javasolt 22. lecke)
   - Promptinjekciós támadások és védekezési módok
   - API-kulcsok kezelése
   - Tartalommoderálás
   - Hívásgyakoriság-korlátozás és visszaélések megelőzése

2. **Éles környezetbe telepítés** (Javasolt 23. lecke)
   - Konténerizálás Dockerrel
   - CI/CD-folyamatok
   - Monitorozás és naplózás
   - Költségkezelés

3. **Haladó RAG-technikák** (Javasolt 24. lecke)
   - Hibrid keresés (kulcsszavas + szemantikus)
   - Újrarangsorolási stratégiák
   - Multimodális RAG
   - Értékelési mérőszámok

### 3.2 Meglévő leckék fejlesztése

| Lecke | Ajánlott fejlesztés |
|--------|------------------------|
| 06 - Szöveggenerálás | Streamelt válaszokra vonatkozó példák hozzáadása |
| 07 - Csevegőalkalmazások | Beszélgetési memória mintáinak hozzáadása |
| 08 - Keresőalkalmazások | Vektoradatbázisok összehasonlításának hozzáadása |
| 09 - Képgenerálás | Képszerkesztési/képvariációs példák hozzáadása |
| 11 - Függvényhívás | Párhuzamos függvényhívás hozzáadása |
| 15 - RAG | Darabolási stratégiák összehasonlításának hozzáadása |
| 17 - MI-ügynökök | Több ügynök összehangolásának hozzáadása |

---

## 4. API-k modernizálása

### 4.1 Elavult API-minták (Migráció befejezve)

Minden Python és TypeScript **csevegési** példa át lett állítva a Chat Completions API-ról a következőre: **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Régi minta | Új minta | Állapot |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (csevegés) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Elkészült |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Elkészült |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` csomag `client.responses.create()` → `response.output_text` | Elkészült |
| `df.append()` (pandas) | `pd.concat()` | Elkészült |

> **Megjegyzés:** A béta `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) 2026-08-26-án megszűnt. A Microsoft Foundry Models példái most a következő SDK-t használják: `openai` a Foundry következő végpontjával: `/openai/v1/` végpont: `client.responses.create()` az olyan OpenAI-modellekhez, mint `gpt-5-mini`, valamint `client.chat.completions.create()` a nem OpenAI-modellekhez (például Llama) és a következő `temperature` demókhoz. `AzureOpenAI()` szándékosan megmarad ott, ahol továbbra is használható (beágyazások és képgenerálás).

### 4.2 Bemutatandó új API-funkciók

1. **Strukturált kimenetek** (OpenAI)
   - JSON mód
   - Függvényhívás szigorú sémákkal

2. **Képfeldolgozási képességek**
   - Képelemzés GPT-4o-val (vision)
   - Multimodális promptok

3. **A Responses API beépített eszközei** (felváltja a régi Assistants API-t)
   - Kódértelmező
   - Fájlkeresés
   - Webes keresés és egyéni eszközök

---

## 5. Infrastrukturális fejlesztések

### 5.1 CI/CD-fejlesztések

Megvalósítva itt: [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): a Python lintelése/formázása (Ruff + Black) esetében **kötelező** a karbantartott `shared/` segédmodulon, és **tájékoztató jelleggel fut** a tananyag többi részén, továbbá egy tájékoztató jellegű ESLint-ellenőrzés is fut a JavaScript/TypeScript kódon. A szemléltető kiindulási alap a következő volt:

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

Megvalósítva itt: [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-elemzés Python és JavaScript/TypeScript kódhoz (push, pull request és heti ütemezés esetén) valamint függőségellenőrzés pull requesteknél. A szemléltető kiindulási alap a következő volt:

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

## 6. A fejlesztői élmény javítása

### 6.1 DevContainer-fejlesztések

Megvalósítva itt: [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) és itt: [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): a konténer tartalmazza a Pylance, Black formázó, Ruff, ESLint, Prettier és Copilot bővítményeket, engedélyezi a mentéskori formázást a tároló Black/Prettier konfigurációjával, és telepíti a fejlesztői eszközöket (`ruff`, `black`, `mypy`, `pytest`) így a [kódminőségi munkafolyamat](../../../.github/workflows/code-quality.yml) helyben is reprodukálható. A `mcr.microsoft.com/devcontainers/universal` alapkép már tartalmazza a Pythont és a Node-ot, így nincs szükség további funkciókra. A szemléltető kiindulási alap a következő volt:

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

### 6.2 Interaktív gyakorlókörnyezet

Megfontolandó elemek:
- Jupyter-jegyzetfüzetek előre kitöltött API-kulcsokkal (környezeti változókon keresztül)
- Gradio/Streamlit demók a vizuálisan tanulóknak
- Interaktív kvízek a tudás felmérésére

---

## 7. Több programozási nyelv támogatása

### 7.1 Jelenlegi nyelvi lefedettség

| Technológia | Lefedett leckék | Állapot |
|------------|-----------------|--------|
| Python | Mind | Teljes |
| TypeScript | 06-09, 11 | Részleges |
| JavaScript | 06-08, 11 | Részleges |
| .NET/C# | Néhány | Részleges |

### 7.2 Ajánlott kiegészítések

1. **Go** - Egyre nagyobb szerep az MI/ML eszközeiben
2. **Rust** - Teljesítménykritikus alkalmazások
3. **Java/Kotlin** - Vállalati alkalmazások

---

## 8. Teljesítményoptimalizálás

### 8.1 Kódszintű optimalizálás

1. **Async/Await minták**
   - Aszinkron példák hozzáadása kötegelt feldolgozáshoz
   - Egyidejű API-hívások bemutatása

2. **Gyorsítótárazási stratégiák**
   - Példák hozzáadása beágyazások gyorsítótárazására
   - Válaszok gyorsítótárazási mintáinak bemutatása

3. **Tokenhasználat optimalizálása**
   - Példák hozzáadása a tiktoken használatához
   - Prompttömörítési technikák bemutatása

### 8.2 Költségoptimalizálási példák

Az alábbiakat bemutató példák hozzáadása:
- Modellválasztás a feladat összetettsége alapján
- Prompttervezés a hatékony tokenhasználatért
- Kötegelt feldolgozás tömeges műveletekhez

---

## 9. Akadálymentesség és nemzetköziesítés

### 9.1 A fordítások jelenlegi állapota

Minden fordítás **elkészült** és automatikusan készül a következő eszközzel: [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), amely a tananyag több mint 50 nyelvi változatát hozza létre és tartja szinkronban az angol forrással. A lefordított tartalom helye: `translations/` a honosított képek helye pedig: `translated_images/`; az elérhető nyelvek teljes listája a tároló README fájljának elején található.

| Szempont | Állapot |
|--------|--------|
| Fordítási lefedettség | Teljes — több mint 50 nyelv, minden lecke |
| Fordítási módszer | Automatizált, az alábbi eszközzel: [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Szinkronban tartva az angol forrással | Igen — automatikusan újragenerálva |

### 9.2 Akadálymentességi fejlesztések

1. Alternatív szöveg hozzáadása minden képhez
2. A kódpéldák megfelelő szintaxiskiemelésének biztosítása
3. Átiratok hozzáadása minden videótartalomhoz
4. A WCAG-irányelveknek megfelelő színkontraszt biztosítása

---

## 10. Megvalósítási prioritások

### 1. szakasz: azonnali (1–2. hét)
- [x] Kritikus biztonsági problémák javítása
- [x] Kódminőségi konfiguráció hozzáadása
- [x] Megosztott segédeszközök létrehozása
- [x] Biztonsági irányelvek dokumentálása

### 2. szakasz: rövid táv (3–4. hét)
- [x] Elavult API-minták frissítése (Chat Completions → Responses API, Python + TypeScript)
- [ ] Típustippek hozzáadása minden Python-fájlhoz (elkészült a karbantartott `shared/` modulban; a leckék példái egyszerűek maradtak)
- [x] CI/CD-munkafolyamatok hozzáadása a kódminőséghez
- [x] Biztonsági vizsgálati munkafolyamat létrehozása

### 3. szakasz: középtáv (2–3. hónap)
- [ ] Új biztonsági lecke hozzáadása
- [ ] Éles környezetbe telepítésről szóló lecke hozzáadása
- [x] A DevContainer beállításának javítása
- [ ] Interaktív demók hozzáadása

### 4. szakasz: hosszú táv (4. hónaptól)
- [ ] Haladó RAG-lecke hozzáadása
- [ ] Nyelvi lefedettség bővítése
- [ ] Átfogó tesztkészlet hozzáadása
- [ ] Tanúsítási program létrehozása

---

## Összegzés

Ez az ütemterv strukturált megközelítést kínál a Generative AI for Beginners tananyag fejlesztéséhez. A biztonsági kérdések kezelésével, az API-k modernizálásával és oktatási tartalmak hozzáadásával a kurzus jobban felkészíti a tanulókat a valós MI-alkalmazások fejlesztésére.

Kérdések vagy hozzájárulások esetén kérjük, nyisson egy issue-t a GitHub-tárolóban.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->