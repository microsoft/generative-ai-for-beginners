# AGENTS.md

## A projekt áttekintése

Ez a tárház egy átfogó, 21 leckéből álló tananyagot tartalmaz, amely a generatív MI alapjait és az alkalmazásfejlesztést tanítja. A kurzus kezdőknek készült, és az alapfogalmaktól az éles környezetben használható alkalmazások létrehozásáig terjed.

**Főbb technológiák:**
- Python 3.12 vagy újabb (A Python 3.14.11 ajánlott) a következő könyvtárakkal: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript Node.js-szel és a következő könyvtárakkal: `openai` (Azure OpenAI és Microsoft Foundry Models, mindkettő a `/openai/v1/` végponton keresztül)
- A béta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK kivezetésre került 2026-08-26-án; ne használd – helyette a `openai` SDK-t használd a Foundry `/openai/v1/` végponton keresztül
- Azure OpenAI Service, OpenAI API és Microsoft Foundry Models (A GitHub Models szolgáltatás 2026. július végén megszűnt)
- Jupyter Notebooks az interaktív tanuláshoz
- Dev Containers az egységes fejlesztési környezethez

**A tárház felépítése:**
- 21 számozott leckekönyvtár (00-21) README-fájlokkal, kódpéldákkal és feladatokkal
- Többféle megvalósítás: Python-, TypeScript- és esetenként .NET-példák
- Translations könyvtár több mint 40 nyelvi változattal
- Központi konfiguráció a `.env` fájlon keresztül (használd a `.env.copy` fájlt sablonként)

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

A tárház tartalmaz egy `.devcontainer` konfigurációt a GitHub Codespaceshez vagy a VS Code Dev Containers bővítményéhez:

1. Nyisd meg a tárházat GitHub Codespacesben vagy VS Code-ban a Dev Containers bővítménnyel
2. A Dev Container automatikusan:
   - Telepíti a Python-függőségeket innen: `requirements.txt`
   - Futtatja a létrehozás utáni szkriptet (`.devcontainer/post-create.sh`)
   - Beállítja a Jupyter kernelt

## Fejlesztési munkafolyamat

### Környezeti változók

Az API-hozzáférést igénylő leckék mind a következőben megadott környezeti változókat használják: `.env`:

- `OPENAI_API_KEY` - OpenAI API-hoz
- `AZURE_OPENAI_API_KEY` - Azure OpenAI-hoz a Microsoft Foundryban (Az Azure OpenAI Service mostantól a Microsoft Foundry része: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI-végpont URL-je (Foundry-erőforrás végpontja)
- `AZURE_OPENAI_DEPLOYMENT` - Chat completions modelltelepítés neve (a kurzus alapértelmezése: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embeddings modelltelepítés neve (a kurzus alapértelmezése: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API-verzió (alapértelmezés: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face-modellekhez
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry-erőforrás alap-URL-je (pl. `https://<resource-name>.services.ai.azure.com`, nincs `/models` utótag) a több szolgáltatót támogató modellkatalógushoz; a példák hozzáfűzik a `/openai/v1/` értéket, és a `openai` SDK-t használják
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API-kulcs (a kivezetett `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Egy nem következtető modell (pl. `Llama-3.3-70B-Instruct`) amelyet a `temperature` példák használnak, mivel a következtető modellek nem támogatják a mintavételezési vezérlőket

### Modellhasználati konvenciók (fontos)

- **Az alapértelmezett chatmodell egy `gpt-5-mini`** - aktuális, nem elavult **következtető** modell. 2026-ban a régebbi, hőmérséklet-beállítást támogató „mini” modellek (`gpt-4o-mini`, `gpt-4.1-mini`) éppen *kivezetés alatt állnak*, ezért a tananyag a GPT-5 családot használja szabványként.
- **A következtető modellek elutasítják a `temperature` és a `top_p`**, használják a `max_output_tokens` (Responses API-t) / `max_completion_tokens` (chat completions helyett) a `max_tokens`helyett. Ne **add** hozzá a `temperature`/`top_p`/`max_tokens` értéket azokhoz a példákhoz, amelyek a következőt hívják meg: `gpt-5-mini`.
- **A `temperature`**, bemutatására a példák egy **Llama** modellt (`Llama-3.3-70B-Instruct`) használnak a Microsoft Foundry Models végponton keresztül (`AZURE_INFERENCE_CHAT_MODEL`). A következtető modelleket mintavételezési beállítások helyett prompttervezéssel és következtetési vezérlőkkel irányítsd.
- **Finomhangolás (A 18. lecke)** a következőt tárgyalja: `gpt-4.1-mini`: a GPT-5 csak a megerősítéses finomhangolást támogatja (RFT-t)nem pedig a felügyelt finomhangolást (SFT-t) amelyet ott mutatunk be.
- A 20. lecke (Mistral) és a 21. lecke (Meta) esetében megtartja `temperature`/`max_tokens` mert ezek a Mistral- és/Llama-modelleket célozzák, amelyek támogatják ezeket.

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

### Jupyter Notebooks-füzetek futtatása

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Különböző lecketípusok használata

- **"„Learn” leckék**: A README.md dokumentációra és a fogalmakra összpontosítanak
- **"„Build” leckék**: Működő Python- és TypeScript-kódpéldákat tartalmaznak
- Minden leckéhez tartozik egy README.md, amely elméletet, kódismertetőt és videótartalmakra mutató hivatkozásokat tartalmaz

## Kódstílus-irányelvek

### Python

- Használd a `python-dotenv` környezeti változók kezelésére
- Importáld az `openai` API-műveletekhez használható könyvtárat
- Használd a `pylint` linteléshez (néhány példa az egyszerűség kedvéért tartalmazza a `# pylint: disable=all` használatát)
- Kövesd a PEP 8 elnevezési konvencióit
- Az API-hitelesítő adatokat a `.env` fájlban tárold, soha ne a kódban

### TypeScript

- Használd a `dotenv` csomagot a környezeti változók kezelésére
- A TypeScript konfigurációja a `tsconfig.json` minden alkalmazásnál
- Használd a `openai` csomagot az Azure OpenAI és a Microsoft Foundry Models esetében is (irányítsd az ügyfelet a `/openai/v1/` végpontra). Az olyan OpenAI-modellekhez, mint a `client.responses.create` , használd a `gpt-5-mini`-t; a nem OpenAI-modellekhez pedig a `client.chat.completions.create` -t ((pl. Llama, Mistral)) és a `temperature` bemutatókhoz
- Használd a `nodemon` csomagot automatikus újratöltéssel történő fejlesztéshez
- Futtatás előtt készítsd el a buildet: `npm run build` majd `npm start`

### Általános konvenciók

- A kódpéldák legyenek egyszerűek és oktató jellegűek
- A kulcsfontosságú fogalmakat magyarázd megjegyzésekkel
- Minden lecke kódja legyen önálló és futtatható
- Használj következetes elnevezéseket: `aoai-` előtag Azure OpenAI-hoz, `oai-` OpenAI API-hoz, `githubmodels-` Microsoft Foundry Modelshez (a GitHub Models korszakából megmaradt régi előtag)

## Dokumentációs irányelvek

### Markdown-stílus

- Használj leíró Markdown-hivatkozásokat: a hivatkozás szövege szögletes zárójelbe, az URL pedig kerek zárójelbe kerüljön
- A relatív hivatkozásoknak ezzel kell kezdődniük: `./` vagy `../`
- Minden Microsoft-tartományra mutató hivatkozásnak tartalmaznia kell a követési azonosítót: `?WT.mc_id=academic-105485-koreyst`
- A létrehozott `translations/` könyvtárra mutató hivatkozásokhoz nem kell követési azonosító; a célfájloknak azonban létezniük kell
- Ne használj országonként eltérő területi beállításokat az URL-ekben (kerüld ezt: `/en-us/`)
- A képeket a `./images` mappában tárold, leíró nevekkel
- A fájlnevekben angol karaktereket, számokat és kötőjeleket használj

### Fordítási támogatás

- A tárház automatikus GitHub Actions-munkafolyamatokkal több mint 40 nyelvet támogat
- A fordításokat a `translations/` könyvtár tárolja
- Ne küldj be részleges fordításokat
- Gépi fordításokat nem fogadunk el
- A lefordított képeket a `translated_images/` könyvtár tárolja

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
   - Python-példák tesztelése: aktiváld a venvet, majd futtasd a szkripteket
   - TypeScript-példák tesztelése: `npm install`, `npm run build`, `npm start`
   - Ellenőrizd, hogy a környezeti változók megfelelően vannak-e beállítva
   - Ellenőrizd, hogy az API-kulcsok működnek-e a kódpéldákkal

3. **Kódpéldák**:
   - Győződj meg arról, hogy minden kód hibamentesen fut
   - Ha alkalmazható, tesztelj az Azure OpenAI-jal és az OpenAI API-val is
   - Ellenőrizd, hogy a példák működnek-e a Microsoft Foundry Modelsszel, ha támogatott

### Automatizált tesztek

Futtasd a megosztott segédprogramok tesztjeit és a tudományos minták regressziós ellenőrzéseit a tárház gyökérkönyvtárából:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

A tudományos ellenőrzések valódi numerikus könyvtárakkal és szintetikus
szolgáltatói válaszokkal futtatják a notebookok kódját. Nem ellenőrzik az élő modellek elérhetőségét, a hitelesítő adatokat vagy
a szolgáltatás működését. Az élő szolgáltatókat ellenőrző teszteket külön kezeld, és soha ne véglegesítsd a titkaikat.

## Pull requestekre vonatkozó irányelvek

### Beküldés előtt

1. Ha alkalmazható, teszteld a kódmódosításokat Pythonban és TypeScriptben is
2. Futtasd a Markdown-ellenőrzést (PR esetén automatikusan elindul)
3. Győződj meg arról, hogy minden Microsoft-URL tartalmaz követési azonosítót
4. Ellenőrizd, hogy a relatív hivatkozások érvényesek-e
5. Ellenőrizd, hogy a képekre megfelelően hivatkoznak-e

### PR-cím formátuma

- Használj leíró címeket: `[Lesson 06] Fix Python example typo` vagy `Update README for lesson 08`
- Ha alkalmazható, hivatkozz a probléma számára: `Fixes #123`

### PR leírása

- Magyarázd el, mi változott és miért
- Hivatkozz a kapcsolódó problémákra
- Kódmódosítás esetén sorold fel, mely példákat tesztelted
- Fordítási PR esetén a teljes fordításhoz szükséges összes fájlt mellékeld

### Közreműködési követelmények

- Írd alá a Microsoft CLA-t (az első PR beküldésekor automatikusan)
- Módosítások előtt forkoljad a tárházat a saját fiókodba
- Logikai módosításonként egy PR-t küldj be (ne vonj össze egymástól független javításokat)
- Amikor csak lehet, a PR-ek maradjanak célzottak és kis méretűek

## Gyakori munkafolyamatok

### Új kódpélda hozzáadása

1. Lépj a megfelelő leckekönyvtárba
2. Hozz létre egy példát a `python/` vagy `typescript/` alkönyvtárban
3. Kövesd az elnevezési konvenciót: `{provider}-{example-name}.{py|ts|js}`
4. Teszteld érvényes API-hitelesítő adatokkal
5. Az új környezeti változókat dokumentáld a lecke README-fájljában

### Dokumentáció frissítése

1. Szerkeszd a README.md fájlt a leckekönyvtárban
2. Kövesd a Markdown-irányelveket (követési azonosítók, relatív hivatkozások)
3. A fordítások frissítését a GitHub Actions kezeli (ne szerkeszd őket kézzel)
4. Ellenőrizd, hogy minden hivatkozás érvényes-e

### Dev Containerek használata

1. A tárház tartalmazza a `.devcontainer/devcontainer.json`
2. A létrehozás utáni szkript automatikusan telepíti a Python-függőségeket
3. A Pythonhoz és a Jupyterhez tartozó bővítmények előre be vannak állítva
4. A környezet alapja: `mcr.microsoft.com/devcontainers/universal:2.13`, a Python feature a Python 3.14.11-et választja ki

## Üzembe helyezés és közzététel

Ez egy tanulási célú tárház – nincs üzembe helyezési folyamat. A tananyagot a következők használják fel:

1. **GitHub-tárház**: Közvetlen hozzáférés a kódhoz és a dokumentációhoz
2. **GitHub Codespaces**: Azonnal használható fejlesztői környezet előre konfigurált beállításokkal
3. **Microsoft Learn**: A tartalom átkerülhet a hivatalos tanulási platformra
4. **docsify**: Markdownból létrehozott dokumentációs webhely (lásd: `docsifytopdf.js` és `package.json`)

### Dokumentációs webhely összeállítása

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Hibaelhárítás

### Gyakori problémák

**Python importálási hibák**:
- Győződj meg arról, hogy a virtuális környezet aktiválva van
- Futtasd a `pip install -r requirements.txt`
- Ellenőrizd, hogy a Python verziója legalább 3.12-e (A 3.14.11 ajánlott)

**TypeScript buildhibák**:
- Futtasd a `npm install` az adott alkalmazás könyvtárában
- Ellenőrizd, hogy a Node.js verziója kompatibilis-e
- Töröld a `node_modules` mappát, majd szükség esetén telepítsd újra

**API-hitelesítési hibák**:
- Ellenőrizd, hogy a `.env` fájl létezik-e, és a megfelelő értékeket tartalmazza-e
- Ellenőrizd, hogy az API-kulcsok érvényesek-e és nem jártak-e le
- Győződj meg arról, hogy a végpont URL-jei a régiódnak megfelelőek

**Hiányzó környezeti változók**:
- Másold át a `.env.copy` fájlba `.env`
- Töltsd ki a munkádhoz kapcsolódó lecke összes kötelező értékét
- A módosítások után indítsd újra az alkalmazást `.env`

## További források

- [Kurzusbeállítási útmutató](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Közreműködési irányelvek](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Magatartási kódex](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Biztonsági szabályzat](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Speciális kódminták gyűjteménye](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## A projektre vonatkozó megjegyzések

- Ez egy **oktatási célú tárház** amely a tanulásra, nem pedig éles kódra összpontosít
- A példák szándékosan egyszerűek, és a fogalmak tanítására összpontosítanak
- A kód minőségét az oktatási célú érthetőséggel egyensúlyozzuk
- Minden lecke önálló, és külön is elvégezhető
- A tárház több API-szolgáltatót támogat: Azure OpenAI, OpenAI, Microsoft Foundry Models, valamint olyan offline szolgáltatókat, mint a Foundry Local és az Ollama
- A tartalom többnyelvű, automatizált fordítási munkafolyamatokkal
- Aktív Discord-közösség kérdések és támogatás céljából

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->