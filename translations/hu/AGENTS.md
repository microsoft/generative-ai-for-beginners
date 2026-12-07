# AGENTS.md

## A projekt áttekintése

Ez a tárház egy átfogó, 21 leckéből álló tananyagot tartalmaz, amely a generatív MI alapjait és az alkalmazásfejlesztést tanítja. A kurzus kezdőknek készült, és az alapfogalmaktól az éles környezetben használható alkalmazások elkészítéséig terjed.

**Főbb technológiák:**
- Python 3.9+ a következő könyvtárakkal: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript Node.js-szel és a következő könyvtárakkal: `openai` (Azure OpenAI és Microsoft Foundry Models, mindkettő a következőn keresztül: `/openai/v1/` végpont)
- A béta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK kivezetésre került 2026-08-26-án; ne használd – helyette használd a `openai` SDK-t a Foundry `/openai/v1/` végponttal
- Azure OpenAI Service, OpenAI API és Microsoft Foundry Models (A GitHub Models 2026. július végén kivezetésre került)
- Jupyter Notebookok interaktív tanuláshoz
- Dev Containerek az egységes fejlesztői környezetért

**A tárház felépítése:**
- 21 számozott leckekönyvtár (00-21) README-kkel, kódpéldákkal és feladatokkal
- Többféle megvalósítás: Python-, TypeScript- és esetenként .NET-példák
- Fordítások könyvtára több mint 40 nyelvi változattal
- Központosított konfiguráció a következőn keresztül: `.env` fájl (használd a `.env.copy` sablonként)

## Telepítési parancsok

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

A tárház tartalmaz egy `.devcontainer` konfigurációt a GitHub Codespaceshez vagy a VS Code Dev Containersekkel való használatához:

1. Nyisd meg a tárházat a GitHub Codespacesben vagy a VS Code-ban, a Dev Containers bővítménnyel
2. A Dev Container automatikusan elvégzi a következőket:
   - Telepíti a Python-függőségeket innen: `requirements.txt`
   - Futtatja a létrehozás utáni parancsfájlt (`.devcontainer/post-create.sh`)
   - Beállítja a Jupyter kernelt

## Fejlesztési munkafolyamat

### Környezeti változók

Az API-hozzáférést igénylő összes lecke a következőben meghatározott környezeti változókat használja: `.env`:

- `OPENAI_API_KEY` - OpenAI API-hoz
- `AZURE_OPENAI_API_KEY` - Azure OpenAI-hoz a Microsoft Foundryban (Az Azure OpenAI Service mostantól a Microsoft Foundry része: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI-végpont URL-je (Foundry-erőforrás végpontja)
- `AZURE_OPENAI_DEPLOYMENT` - Csevegéskiegészítési modell telepítésének neve (kurzusbeli alapértelmezés: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Beágyazási modell telepítésének neve (kurzusbeli alapértelmezés: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API-verzió (alapértelmezés: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face-modellekhez
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry-erőforrás alap-URL-je (például `https://<resource-name>.services.ai.azure.com`, utótag nélkül `/models` utótag) a több szolgáltatót támogató modellkatalógushoz; a minták hozzáfűzik a `/openai/v1/` és a `openai` SDK-t használják
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API-kulcs (a kivezetett `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` Egy nem érvelő modell (például `Llama-3.3-70B-Instruct`) amelyet a `temperature` példák használnak, mivel az érvelő modellek nem támogatják a mintavételezési vezérlőket

### Modellhasználati konvenciók (fontos)

- **Az alapértelmezett csevegési modell a következő: `gpt-5-mini`** – egy aktuális, nem elavult **érvelő** modell. 2026-ban a régebbi, hőmérséklet-beállítást támogató „mini” modellek (`gpt-4o-mini`, `gpt-4.1-mini`) éppen *elavulnak*, ezért a tananyag a GPT-5 családot használja egységesen.
- **Az érvelő modellek elutasítják a `temperature` és a `top_p`**, paramétereket, helyettük a következőt használják: `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) helyett `max_tokens`. Ne **adj hozzá** paramétereket `temperature`/`top_p`/`max_tokens` azokhoz a mintákhoz, amelyek a következőt hívják meg: `gpt-5-mini`.
- **A `temperature`**, bemutatására a minták egy **Llama** modellt használnak (`Llama-3.3-70B-Instruct`) a Microsoft Foundry Models végpontján keresztül (`AZURE_INFERENCE_CHAT_MODEL`). Az érvelő modelleket mintavételezési paraméterek helyett prompttervezéssel és érvelési vezérlőkkel irányítsd.
- **Finomhangolás (a 18. lecke)** a következőt használja: `gpt-4.1-mini`A GPT-5 csak megerősítéses finomhangolást támogat (RFT-t), felügyelt finomhangolást (SFT-t) nem, ahogy az ott szerepel.
- A 20. (Mistral) és a 21. (Meta) leckék megtartják a `temperature`/`max_tokens` modellt, mert a Mistral-/és Llama-modellek támogatják ezeket.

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

### Különböző lecketípusok használata

- **"„Tanulj” leckék**: A README.md dokumentációra és a fogalmakra összpontosítanak
- **"„Építs” leckék**: Működő Python- és TypeScript-kódpéldákat tartalmaznak
- Minden leckéhez tartozik egy README.md, amely elméletet, kódismertetőt és videótartalomra mutató hivatkozásokat tartalmaz

## Kódstílus-irányelvek

### Python

- Használd a `python-dotenv` környezeti változók kezeléséhez
- Importáld a `openai` könyvtárat az API-műveletekhez
- Használd a `pylint` linteléshez (egyes példák az egyszerűség kedvéért a következőt is tartalmazzák: `# pylint: disable=all` az egyszerűség kedvéért)
- Kövesd a PEP 8 elnevezési konvencióit
- Az API-hitelesítő adatokat a következőben tárold: `.env` fájlban, soha ne a kódban

### TypeScript

- Használd a `dotenv` csomagot a környezeti változók kezeléséhez
- A TypeScript-konfigurációt a következőben tárold: `tsconfig.json` minden alkalmazás esetében
- Használd a `openai` csomagot az Azure OpenAI és a Microsoft Foundry Models használatához (irányítsd az ügyfelet a `/openai/v1/` végpontra). OpenAI-modellekhez, például a következőhöz, hívd meg a `client.responses.create` ; nem OpenAI-modellekhez használd a `gpt-5-mini`modellt, például a `client.chat.completions.create` nem OpenAI-modellekhez (például Llama, Mistral) és a `temperature` bemutatókhoz
- Használd a `nodemon` automatikus újratöltéssel történő fejlesztéshez
- Futtatás előtt készítsd el a buildet: `npm run build` majd `npm start`

### Általános konvenciók

- A kódpéldák legyenek egyszerűek és tanító jellegűek
- A főbb fogalmakat magyarázó megjegyzéseket is írj
- Minden lecke kódja legyen önálló és futtatható
- Használj következetes elnevezéseket: `aoai-` előtag Azure OpenAI-hoz, `oai-` OpenAI API-hoz, `githubmodels-` Microsoft Foundry Modelshoz (a GitHub Models korszakából megőrzött régi előtag)

## Dokumentációs irányelvek

### Markdown-stílus

- Minden URL-t a következő formátumban kell megadni: `[text](../../url)` formátumban, szóközök nélkül
- A relatív hivatkozások kezdődjenek ezzel: `./` vagy `../`
- A Microsoft-tartományokra mutató összes hivatkozásnak tartalmaznia kell a követési azonosítót: `?WT.mc_id=academic-105485-koreyst`
- Az URL-ekben ne használj országspecifikus területi beállításokat (kerüld például a következőt: `/en-us/`)
- A képeket a következő helyen tárold: `./images` könyvtárban, beszédes fájlnevekkel
- A fájlnevekben angol betűket, számokat és kötőjeleket használj

### Fordítási támogatás

- A tárház több mint 40 nyelvet támogat automatizált GitHub Actions-munkafolyamatokkal
- A fordításokat a következő helyen tárold: `translations/` könyvtár
- Ne küldj be részleges fordításokat
- A gépi fordítások nem elfogadhatók
- A lefordított képeket a következő helyen tárold: `translated_images/` könyvtár

## Tesztelés és ellenőrzés

### Beküldés előtti ellenőrzések

Ez a tárház GitHub Actions-munkafolyamatokat használ az ellenőrzéshez. PR beküldése előtt:

1. **Markdown-hivatkozások ellenőrzése**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Kézi tesztelés**:
   - Python-példák tesztelése: aktiváld a venvet, és futtasd a parancsfájlokat
   - TypeScript-példák tesztelése: `npm install`, `npm run build`, `npm start`
   - Ellenőrizd, hogy a környezeti változók megfelelően vannak-e beállítva
   - Ellenőrizd, hogy az API-kulcsok működnek-e a kódpéldákkal

3. **Kódpéldák**:
   - Győződj meg róla, hogy minden kód hibamentesen fut
   - Ahol lehetséges, teszteld Azure OpenAI API-val és OpenAI API-val is
   - Ellenőrizd, hogy a példák működnek-e a Microsoft Foundry Models szolgáltatással, ahol az támogatott

### Nincsenek automatizált tesztek

Ez egy oktatási célú tárház, amely oktatóanyagokra és példákra összpontosít. Nincsenek futtatandó egység- vagy integrációs tesztek. Az ellenőrzés főként a következőkből áll:
- Kódpéldák kézi tesztelése
- GitHub Actions a Markdown ellenőrzéséhez
- Az oktatási tartalom közösségi áttekintése

## Pull requestekre vonatkozó irányelvek

### Beküldés előtt

1. Adott esetben teszteld a kódmódosításokat Pythonban és TypeScriptben is
2. Futtasd a Markdown-ellenőrzést (amely PR esetén automatikusan elindul)
3. Győződj meg róla, hogy minden Microsoft-URL tartalmaz követési azonosítót
4. Ellenőrizd, hogy a relatív hivatkozások érvényesek-e
5. Ellenőrizd, hogy a képhivatkozások megfelelőek-e

### PR-cím formátuma

- Használj beszédes címeket: `[Lesson 06] Fix Python example typo` vagy `Update README for lesson 08`
- Adott esetben hivatkozz az issue számára: `Fixes #123`

### PR leírása

- Írd le, mi változott, és miért
- Hivatkozz a kapcsolódó issue-kra
- Kódmódosítás esetén add meg, mely példákat tesztelted
- Fordítási PR esetén a teljes fordításhoz szükséges összes fájlt csatold

### Közreműködési követelmények

- Írd alá a Microsoft CLA-t (az első PR esetén automatikus)
- Módosítások előtt forkolj tárházat a fiókodba
- Egy PR egy logikai módosításhoz (ne vonj össze egymástól független javításokat)
- A PR-ek lehetőleg legyenek célirányosak és kisméretűek

## Gyakori munkafolyamatok

### Új kódpélda hozzáadása

1. Lépj a megfelelő leckekönyvtárba
2. Készíts példát a következőben: `python/` vagy `typescript/` alkönyvtár
3. Kövesd az elnevezési konvenciót: `{provider}-{example-name}.{py|ts|js}`
4. Teszteld valódi API-hitelesítő adatokkal
5. Dokumentáld az új környezeti változókat a lecke README-fájljában

### Dokumentáció frissítése

1. Szerkeszd a lecke könyvtárában található README.md fájlt
2. Kövesd a Markdown-irányelveket (követési azonosítók, relatív hivatkozások)
3. A fordítások frissítését a GitHub Actions végzi (ne szerkeszd kézzel)
4. Ellenőrizd, hogy minden hivatkozás érvényes-e

### Dev Containerek használata

1. A tárház tartalmazza a következőt: `.devcontainer/devcontainer.json`
2. A létrehozás utáni parancsfájl automatikusan telepíti a Python-függőségeket
3. A Python- és Jupyter-bővítmények előre be vannak állítva
4. A környezet alapja: `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Telepítés és közzététel

Ez egy tanulási célú tárház – nincs telepítési folyamat. A tananyagot a következő módokon használják:

1. **GitHub-tárház**: Közvetlen hozzáférés a kódhoz és a dokumentációhoz
2. **GitHub Codespaces**: Azonnal használható fejlesztői környezet előre konfigurált beállításokkal
3. **Microsoft Learn**: A tartalom átkerülhet a hivatalos tanulási platformra
4. **docsify**: Markdownból készülő dokumentációs webhely (lásd: `docsifytopdf.js` és `package.json`)

### Dokumentációs webhely létrehozása

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Hibaelhárítás

### Gyakori problémák

**Python-importálási hibák**:
- Győződj meg róla, hogy a virtuális környezet aktiválva van
- Futtasd a következőt: `pip install -r requirements.txt`
- Ellenőrizd, hogy a Python verziója 3.9-es vagy újabb-e

**TypeScript-buildelési hibák**:
- Futtasd a következőt: `npm install` az adott alkalmazás könyvtárában
- Ellenőrizd, hogy a Node.js verziója kompatibilis-e
- Töröld a következőt: `node_modules` és szükség esetén telepítsd újra

**API-hitelesítési hibák**:
- Ellenőrizd, hogy a `.env` fájl létezik-e, és a megfelelő értékeket tartalmazza-e
- Ellenőrizd, hogy az API-kulcsok érvényesek-e és nem jártak-e le
- Ellenőrizd, hogy a végpont URL-jei megfelelőek-e a régiódhoz

**Hiányzó környezeti változók**:
- Másold le a következőt: `.env.copy` ide: `.env`
- Tölts ki minden, az adott leckéhez szükséges értéket
- Frissítés után indítsd újra az alkalmazást `.env`

## További források

- [Kurzusbeállítási útmutató](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Közreműködési irányelvek](./CONTRIBUTING.md)
- [Magatartási kódex](./CODE_OF_CONDUCT.md)
- [Biztonsági szabályzat](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Haladó kódminták gyűjteménye](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## A projektre vonatkozó megjegyzések

- Ez egy **oktatási célú tárház** amely a tanulásra, nem pedig éles kódra összpontosít
- A példák szándékosan egyszerűek, és a fogalmak tanítására összpontosítanak
- A kód minősége az oktatási érthetőséggel egyensúlyoz
- Minden lecke önálló, és egymástól függetlenül elvégezhető
- A tárház több API-szolgáltatót támogat: Azure OpenAI, OpenAI, Microsoft Foundry Models, valamint offline szolgáltatókat, például Foundry Local és Ollama
- A tartalom többnyelvű, automatizált fordítási munkafolyamatokkal
- Aktív közösség a Discordon, kérdések és támogatás céljából

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->