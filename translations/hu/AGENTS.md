# AGENTS.md

## A projekt áttekintése

Ez a tárház egy átfogó, 21 leckéből álló tananyagot tartalmaz, amely a generatív MI alapjait és az alkalmazásfejlesztést tanítja. A kezdőknek szánt kurzus az alapfogalmaktól az éles környezetben használható alkalmazások készítéséig mindent lefed.

**Főbb technológiák:**
- Python 3.12+ (A Python 3.14.11 ajánlott) az alábbi könyvtárakkal: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript Node.js-szel és az alábbi könyvtárakkal: `openai` (Azure OpenAI és Microsoft Foundry Models, mindkettő a következőn keresztül: `/openai/v1/` végpont)
- A béta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK-t 2026-08-26-án kivezették; ne használd – helyette a `openai` SDK-t használd a Foundry `/openai/v1/` végponttal
- Azure OpenAI Service, OpenAI API és Microsoft Foundry Models (A GitHub Models 2026. július végén megszűnt)
- Jupyter Notebooks az interaktív tanuláshoz
- Dev Containers az egységes fejlesztői környezetért

**A tárház felépítése:**
- 21 számozott leckekönyvtár (00-21) README-kkel, kódpéldákkal és feladatokkal
- Többféle megvalósítás: Python-, TypeScript- és esetenként .NET-példák
- Fordításokat tartalmazó könyvtár, több mint 40 nyelvi változattal
- Központosított konfiguráció a `.env` fájl használatával (használd a `.env.copy` sablonjaként)

## Beállítási parancsok

### A tárház kezdeti beállítása

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python-környezet beállítása

Új környezetekhez a Python 3.14.11-et használd. A támogatott legkorábbi verzió a Python 3.12.
A saját követelményfájllal rendelkező leckékhez hozz létre külön környezetet.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScript beállítása

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container beállítása (Ajánlott)

A tárház tartalmaz egy `.devcontainer` konfigurációt a GitHub Codespaceshez vagy a VS Code Dev Containershez:

1. Nyisd meg a tárházat a GitHub Codespacesben, vagy a Dev Containers bővítménnyel rendelkező VS Code-ban
2. A Dev Container automatikusan:
   - Telepíti a Python-függőségeket innen: `requirements.txt`
   - Futtatja a létrehozás utáni szkriptet (`.devcontainer/post-create.sh`)
   - Beállítja a Jupyter-kernelt

## Fejlesztési munkafolyamat

### Környezeti változók

Az API-hozzáférést igénylő leckék mindegyike a következőben meghatározott környezeti változókat használja: `.env`:

- `OPENAI_API_KEY` - OpenAI API-hoz
- `OPENAI_IMAGE_MODEL` - Opcionális, közvetlen OpenAI-kép-pillanatfelvétel felülbírálásához (alapértelmezés: `gpt-image-2.5-flare-2026-09-08`; az életciklusra vonatkozó korlátozás továbbra is érvényes)
- `AZURE_OPENAI_API_KEY` - Azure OpenAIhoz a Microsoft Foundryban (Az Azure OpenAI Service már a Microsoft Foundry része: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI-végpont URL-je (Foundry-erőforrás végpontja)
- `AZURE_OPENAI_DEPLOYMENT` - Szöveges modell telepítési neve (a kurzusban használt jelölt: `gpt-6-luna`, Azure-verzió `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Beágyazási modell telepítési neve (a kurzus alapértelmezése: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Külön képi telepítés a 09. leckéhez; soha ne használd a szöveges telepítést
- `AZURE_OPENAI_API_VERSION` - API-verzió (alapértelmezés: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face-modellekhez
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry-erőforrás alap URL-je (például `https://<resource-name>.services.ai.azure.com`, nincs `/models` utótag) a több szolgáltatót támogató modellkatalógushoz; a minták hozzáfűzik a `/openai/v1/` értéket, és a `openai` SDK-t használják
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API-kulcs (a megszűnt `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` helyébe lép `key` (alapértelmezés) vagy `entra` Azure CLI-hitelesítő adatok használatával. A többi, kulcsalapú minta nem olvassa ezt a kapcsolót.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` a 06. lecke önálló receptjében használt telepítés, valamint `temperature` kikapcsolt következtetéssel futó példák
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` a 20. leckében dokumentum- és lekérdezés-beágyazásokhoz egyaránt használt telepítés

### Modellhasználati konvenciók (fontos)

- **A kivezetést és a megszűnést külön vizsgáld.** A felülvizsgálat dátuma **2026-12-11** célként határozza meg **2027-06-11**. Rögzítsd a szolgáltatót, a tárhelyszolgáltatás módját, a pontos verziót, a telepítés típusát, az életciklus szakaszát és a dátumokat. A GA-címke vagy a dátum hiánya nem jelent támogatási garanciát. Lásd [a szolgáltatói életciklus-ellenőrzőlistát](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **A szöveges migrációhoz javasolt modell a következő: `gpt-6-luna`**, a Responses API használatával. Az Azure GA-kiadása igazoltan ekkor indult: `2026-09-22` a szokásos tizenkét hónapos szabállyal együtt a szabályzat alapján számított kivezetési határ `2027-09-22`; a tervezett megszűnés ettől különálló `2028-03-11`. Ez a felülvizsgálati időszakot támasztja alá, nem az élő laborfeladatok elvégzését. Ne következtess dátumokra pusztán a verziókarakterláncok alapján. Az 1-es beágyazási verzió megszűnési dátuma nem bizonyítja, hogy az időszak egészében elérhető lesz az új előfizetések számára. A közvetlen OpenAI külön életciklussal rendelkezik.
- **A mintavételezés támogatása modellenként eltér.** A 04. lecke/06. feladatai a következőt használják: `gpt-6-luna` Chat Completions a következővel: `reasoning_effort="none"`, `temperature`/`top_p` és `max_completion_tokens`. Ne küldj `max_tokens` értékeket, és ne feltételezd, hogy más következtető modellek elfogadják ezeket a beállításokat.
- **A kis kimeneti keretek is legyenek használhatók.** A szűk tokenkorlátos, egyszerű szöveges feladatoknál kapcsold ki a következtetést (`reasoning={"effort": "none"}` a Responses esetében). A következtetést igénylő feladatoknál a következtetési tokenekkel és a látható kimenettel is számolj. A függvényeredmények visszaadásakor őrizd meg a teljes válaszkimenetet.
- **Őrizd meg a blokkolt tanulási célokat.** A 18. lecke SFT-feladata, valamint a 20. és/21. lecke Mistral- és/Meta-generálása a felülvizsgálati időszakban blokkolva marad. A következtetési támogatás vagy az RFT nem helyettesíti az SFT-t; egy másik kiadó nem jelent egyenértékű Mistral-/Meta-labort. A 20. lecke minden dokumentum- és/lekérdezési vektort, valamint a FAISS-indexet is újragenerálja ugyanazzal a beágyazási telepítéssel.
- **A képekhez külön telepítés és API szükséges.** A 09. lecke jelölt Python-/és TypeScript-migrációja a következőt használja: `gpt-image-2.5-flare` a v1 Images API-val, közepes minőséggel és PNG/base64-kimenettel, dátummal ellátott API-verzió vagy régi `response_format`nélkül. A pontos életciklus és az élő képekkel végzett ellenőrzés továbbra is blokkolva van; a .NET-útvonal nincs ellenőrizve.
- **A Foundry Local nem közvetlenül behelyettesíthető felhőbeli végpont.** Az ellenőrzött 0.14.0-s CLI szöveges diagnosztikája ezt használja: `/v1/chat/completions`, nem a felhőbeli `/openai/v1/responses`. Az előzetes verzió támogatási időtávja nem tisztázott. Egy gyorsítótárazott Phi szöveges válasz nem igazolja a beágyazások, képek, hosztolt ügynökök, az SFT, a Mistral vagy a Meta működését. Soha ne alkalmazd az Azure által hosztolt szolgáltatások megszűnési dátumait a letöltött súlyokra.
- **A helyi diagnosztikát tartsd korlátozott keretek között.** `19-slm/python/foundrylocal-chat.py` megkeresi a meglévő kiszolgáló dinamikus portját és egy gyorsítótárazott modellazonosítót anélkül, hogy kiszolgálót indítana vagy modelleket töltene le. A natív gazdagépet használd, ne a Codespace vagy a konténer loopback interfészét.

### Python-példák futtatása

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript-példák futtatása

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebookok futtatása

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Különböző típusú leckék használata

- **"Tanulj**: A README.md dokumentációra és a fogalmakra összpontosít
- **"Építs**: Működő Python- és TypeScript-kódpéldákat tartalmaz
- Minden leckéhez tartozik egy README.md, amely elméletet, kódmagyarázatot és videótartalmakra mutató hivatkozásokat tartalmaz

## Kódstílus-irányelvek

### Python

- Használd a `python-dotenv` környezeti változók kezeléséhez
- Importáld a `openai` könyvtárat az API-val való interakcióhoz
- Használd a `pylint` linteléshez (egyes példák az egyszerűség kedvéért a `# pylint: disable=all` értéket tartalmazzák)
- Kövesd a PEP 8 elnevezési konvencióit
- Az API-hitelesítő adatokat a `.env` fájlban tárold, soha ne a kódban

### TypeScript

- Használd a `dotenv` csomagot a környezeti változókhoz
- A TypeScript konfigurációja az `tsconfig.json` fájlban legyen minden alkalmazásnál
- Használd a `openai` csomagot az Azure OpenAIhoz és a Microsoft Foundry Modelshoz (Irányítsd az ügyfelet a `/openai/v1/` végpontra). Szöveges és függvényhívási példákhoz hívd meg a `client.responses.create` függvényt a következő használatával: `gpt-6-luna`; szolgáltatóspecifikus modellekhez és a kifejezetten konfigurált hőmérséklet-bemutatókhoz használd a `client.chat.completions.create` értéket
- Használd a `nodemon` csomagot automatikus újratöltéssel végzett fejlesztéshez
- Futtatás előtt készítsd el a buildet: `npm run build` majd `npm start`

### Általános konvenciók

- A kódpéldák legyenek egyszerűek és oktató jellegűek
- A főbb fogalmakat magyarázó megjegyzéseket fűzz hozzájuk
- Minden lecke kódja legyen önállóan futtatható
- Használj következetes elnevezéseket: `aoai-` Azure OpenAIhoz használt előtag, `oai-` OpenAI API-hoz használt előtag, `githubmodels-` Microsoft Foundry Modelshoz használt előtag (a GitHub Models korszakából megőrzött régi előtag)

## Dokumentációs irányelvek

### Markdown-stílus

- Használj leíró Markdown-hivatkozásokat: a hivatkozás szövege szögletes zárójelbe, az URL pedig kerek zárójelbe kerüljön
- A relatív hivatkozásoknak ezzel kell kezdődniük: `./` vagy `../`
- A Microsoft-tartományokra mutató összes hivatkozásnak tartalmaznia kell a követési azonosítót: `?WT.mc_id=academic-105485-koreyst`
- A generált `translations/` könyvtárra mutató hivatkozásokhoz nem szükséges követési azonosító; a célfájloknak azonban létezniük kell
- Ne használj országspecifikus területi beállításokat az URL-ekben (kerüld a `/en-us/`)
- A képeket a `./images` könyvtárban tárold, leíró nevekkel
- A fájlnevekben angol karaktereket, számokat és kötőjeleket használj

### Fordítások támogatása

- A tárház több mint 40 nyelvet támogat automatizált GitHub Actions-munkafolyamatokkal
- A fordításokat a `translations/` könyvtárban tárolja
- Ne küldj be részleges fordításokat
- Gépi fordításokat nem fogadunk el
- A lefordított képeket a `translated_images/` könyvtárban tárold

## Tesztelés és ellenőrzés

### Beküldés előtti ellenőrzések

Ez a tárház GitHub Actions-munkafolyamatokat használ az ellenőrzéshez. PR beküldése előtt:

1. **Ellenőrizd a Markdown-hivatkozásokat**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Kézi tesztelés**:
   - Teszteld a Python-példákat: aktiváld a venv-et, és futtasd a szkripteket
   - Teszteld a TypeScript-példákat: `npm install`, `npm run build`, `npm start`
   - Ellenőrizd, hogy a környezeti változók helyesen vannak-e beállítva
   - Ellenőrizd, hogy az API-kulcsok működnek-e a kódpéldákkal

3. **Kódpéldák**:
   - Győződj meg róla, hogy minden kód hiba nélkül fut
   - Ha alkalmazható, teszteld Azure OpenAIjal és OpenAI API-val is
   - Ahol támogatott, ellenőrizd, hogy a példák működnek-e a Microsoft Foundry Modelsszel

### Automatizált tesztek

Futtasd a megosztott segédprogramok tesztjeit és a tudományos minták regressziós ellenőrzéseit a tárház gyökérkönyvtárából:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

A tudományos ellenőrzések valódi numerikus könyvtárakkal és szintetikus
szolgáltatói válaszokkal futtatják a notebookok kódját. Nem ellenőrzik az élő modellek elérhetőségét, a hitelesítő adatokat vagy a
szolgáltatás viselkedését. Az élő szolgáltatói ellenőrzéseket külön végezd, és soha ne véglegesítsd a titkaikat.
A modellkérések tesztjei a valódi Python OpenAI SDK-t használják egy szimulált HTTP-átvitellel;
a kérések szerializálását és a válaszok kezelését ellenőrzik, nem a hosztolt következtetést.

## Pull request irányelvek

### Beküldés előtt

1. Ha alkalmazható, teszteld a kódmódosításokat Pythonban és TypeScriptben is
2. Futtasd a Markdown-ellenőrzést (amely PR esetén automatikusan elindul)
3. Győződj meg róla, hogy minden Microsoft-URL tartalmaz követési azonosítót
4. Ellenőrizd, hogy a relatív hivatkozások érvényesek-e
5. Ellenőrizd, hogy a képekre megfelelően hivatkoznak-e

### PR-cím formátuma

- Használj leíró címeket: `[Lesson 06] Fix Python example typo` vagy `Update README for lesson 08`
- Ha alkalmazható, hivatkozz a hibajegyek számára: `Fixes #123`

### PR leírása

- Magyarázd el, mi változott, és miért
- Hivatkozz a kapcsolódó hibajegyekre
- Kódmódosítás esetén sorold fel, mely példákat tesztelted
- Fordítási PR esetén a teljes fordítás minden fájlját mellékeld

### Közreműködési követelmények

- Írd alá a Microsoft CLA-t (az első PR során automatikusan)
- Módosítások előtt forkasd a tárházat a saját fiókodba
- Logikai változtatásonként egy PR-t nyiss (ne vonj össze egymástól független javításokat)
- Amikor csak lehet, tartsd a PR-eket célirányosnak és kisméretűnek

## Gyakori munkafolyamatok

### Új kódpélda hozzáadása

1. Lépj a megfelelő leckekönyvtárba
2. Hozz létre példát a következőben: `python/` vagy `typescript/` alkönyvtár
3. Kövesd az elnevezési konvenciót: `{provider}-{example-name}.{py|ts|js}`
4. Teszteld valódi API-hitelesítő adatokkal
5. Az új környezeti változókat dokumentáld a lecke README-fájljában

### Dokumentáció frissítése

1. Szerkeszd a README.md fájlt a lecke könyvtárában
2. Kövesd a Markdown-irányelveket (követési azonosítók, relatív hivatkozások)
3. A fordításokat a GitHub Actions frissíti (ne szerkeszd őket kézzel)
4. Ellenőrizd, hogy minden hivatkozás érvényes-e

### Dev Containerek használata

1. A tárház tartalmazza a következőt: `.devcontainer/devcontainer.json`
2. A létrehozás utáni szkript automatikusan telepíti a Python-függőségeket
3. A Pythonhoz és a Jupyterhez szükséges bővítmények előre be vannak állítva
4. A környezet alapja: `mcr.microsoft.com/devcontainers/universal:2.13`, a Python funkcióval kiválasztott Python 3.14.11-gyel

## Telepítés és közzététel

Ez egy tanulási célú tárház – nincs telepítési folyamat. A tananyagot a következők használják:

1. **GitHub-tárház**: Közvetlen hozzáférés a kódhoz és a dokumentációhoz
2. **GitHub Codespaces**: Azonnali fejlesztői környezet előre konfigurált beállításokkal
3. **Microsoft Learn**: A tartalom megjelenhet a hivatalos oktatási platformon
4. **docsify**: Markdownból készült dokumentációs webhely (lásd `docsifytopdf.js` és `package.json`)

### Dokumentációs webhely készítése

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Hibaelhárítás

### Gyakori problémák

**Python-importálási hibák**:
- Győződj meg róla, hogy a virtuális környezet aktiválva van
- Futtasd `pip install -r requirements.txt`
- Ellenőrizd, hogy a Python verziója 3.12-es vagy újabb (A 3.14.11 ajánlott)

**TypeScript-fordítási hibák**:
- Futtasd `npm install` az adott alkalmazás könyvtárában
- Ellenőrizd, hogy a Node.js verziója kompatibilis-e
- Töröld a `node_modules` tartalmát, majd szükség esetén telepítsd újra

**API-hitelesítési hibák**:
- Ellenőrizd, hogy a `.env` fájl létezik, és megfelelő értékeket tartalmaz
- Ellenőrizd, hogy az API-kulcsok érvényesek és nem jártak le
- Győződj meg róla, hogy a végpont URL-címei helyesek a régiódhoz

**Hiányzó környezeti változók**:
- Másold `.env.copy` ide: `.env`
- Tölts ki minden kötelező értéket az éppen feldolgozott leckéhez
- A módosítások után indítsd újra az alkalmazást `.env`

## További források

- [Kurzusbeállítási útmutató](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Közreműködési irányelvek](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Magatartási kódex](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Biztonsági szabályzat](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Haladó kódminták gyűjteménye](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## A projektre vonatkozó megjegyzések

- Ez egy **oktatási célú adattár** amely a tanulásra, nem pedig az éles környezetben való használatra összpontosít
- A példák szándékosan egyszerűek, és a fogalmak tanítására összpontosítanak
- A kódminőség és az oktatási célú érthetőség között egyensúlyt tartunk
- Minden lecke önálló, és külön-külön elvégezhető
- Az adattár több API-szolgáltatót is támogat: Azure OpenAI, OpenAI, Microsoft Foundry Models, valamint offline szolgáltatók, például a Foundry Local és az Ollama
- A tartalom többnyelvű, automatikus fordítási munkafolyamatokkal
- Aktív közösség a Discordon, ahol kérdéseket tehetsz fel és támogatást kaphatsz

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->