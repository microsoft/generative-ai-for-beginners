# Változásnapló

A Generative AI for Beginners tananyag minden jelentős változását ez a fájl dokumentálja.

A formátum alapja a [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Mivel ez egy
tananyag, nem pedig verziózott szoftvercsomag, a bejegyzések dátum szerint vannak csoportosítva.

## [2026-12-04] — A 17. lecke frissítése az ügynökök fejlesztéséről

### Módosítva

- A 17. lecke elsődleges keretrendszerévé a Microsoft Agent Framework vált, a régi
  executor- és kutatási projektet bemutató oktatóanyagok helyett Foundry Models, felügyelt ügynök-életciklusok, eszközengedélyek, megfigyelhetőség és egy oktatási startup munkafolyamat került a középpontba.
  Módosítva
- Rögzített Python 3.11+ minták és egy Entra ID-t, típusos eszközöket
  és perzisztens munkameneteket használó .NET-megfelelő került hozzáadásra; frissültek a közös beállítási útmutatók és a képek alternatív szövegei.
- Jeleztük, hogy a generált fordításokat és képek metaadatait újra kell generálni a munkafolyamatban;
  a lefordított fájlok változatlanok maradtak.

## [2026-11-03] — Átállás a kivezetett Azure AI Inference SDK-ról

### Módosítva

- A béta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK kivezetése
  [2026-08-26-án történt](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  A 04., 06., 07., 08., 11. és 21. leckében található Microsoft Foundry Models-minták (`githubmodels-*` és
  `js-githubmodels`) mostantól a stabil `openai` SDK-t használják a Foundry `/openai/v1/` végponttal:
  `client.responses.create()` a `gpt-5-mini`és a `client.chat.completions.create()` a
  Llama `temperature` bemutatókhoz és a 21. lecke Llama-modelljeihez. A 11. lecke JS-eszközhívási mintája mostantól a
  Responses API `function_call` / `function_call_output` elemeit használja.
- `AZURE_INFERENCE_ENDPOINT` mostantól a Foundry-erőforrás alap-URL-je
  (`https://<resource-name>.services.ai.azure.com`, utótag nélkül `/models` utótag); a minták fűzik hozzá `/openai/v1/`.
- Eltávolítottuk a `azure-ai-inference` elemet innen: `requirements.txt`, `pyproject.toml`, valamint a fejlesztői konténer
  környezetéből és `@azure-rest/ai-inference` / `@azure/core-auth` a gyökérkönyvtárban lévő
  `js-githubmodels` `package.json` fájlokból. A Python `openai` minimális verzióját erre emeltük: `>=1.66.0` (Responses API).

## [2026-07-16] — Tartalom-ellenőrzés és a 09. lecke képi erőforrásai

### Módosítva

- **A 10. lecke (alacsony kódolásigényű MI-alkalmazások):** két elavult `docs.microsoft.com/powerapps/...` Dataverse
  hivatkozását az aktuálisra cserélte `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (ellenőrzött, működő).
- **A 17. lecke (MI-ügynökök):** egy elavult modellpéldát és egy helyőrző telepítési nevet korszerűsített (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) az Agent Framework-mintában
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **A gyökérkönyvtárhoz `README.md`:** hozzáadtuk a hiányzó `?WT.mc_id=academic-105485-koreyst` követési azonosítót a
  *Microsoft for Startups* hivatkozáshoz.
- **A 09. lecke képi erőforrásait** újrageneráltuk a `gpt-image` modellel: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, továbbá
  `images/startup.png` (a szerkesztési példa előtte/és utána képpárját egy valódi
  `client.images.edit` hívással, generált maszkkal állítottuk elő).

### Ellenőrizve

- Átvizsgáltuk a 01., 03., 05., 12., 14. és 16. leckék README-fájljait — mindegyik naprakész (a Microsoft Foundry helyes
  elnevezésével és hivatkozásaival); nem volt szükség módosításra.
- Teljes Markdown-ellenőrzést futtattunk mind a 41, adattárban lévő Markdown-fájlon (a fordítások kihagyásával) a következők ellenőrzésére:
  elavult dokumentációs útvonalak, `/en-us/` Microsoft-régiók, elavult termék-/és modellnevek, hiányzó követési
  azonosítók, valamint hibás relatív hivatkozások és/képek. Csak az egyetlen *Microsoft for Startups* követésiazonosító-hiány volt
  javítandó; az összes többi jelzésről kiderült, hogy téves riasztás (automatikusan generált fordítási hivatkozások,
  kikommentezett helyőrzők és külső felek `/en/` strukturális URL-jei).

## [2026-07-15] — 09. lecke (Képalkalmazások) A GPT Image modellekhez igazított átdolgozás

### Módosítva

- **A 09. lecke, „Képgeneráló alkalmazások készítése” átdolgozása"** az aktuális **`gpt-image`**
  modellcsalád (alapértelmezett **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` és GA is)köré; lecseréltük a
  régi DALL·E 2/3-mal kapcsolatos tartalmat. Főbb javítások:
  - `gpt-image` a modellek base64-kódolású képet adnak vissza **base64 (`b64_json`)**, nem URL-t. Minden mintát frissítettünk, hogy
    `base64.b64decode(...)` letöltés helyett `url` használja `requests`.
  - A kép API-verzióját erre emeltük: `2025-04-01-preview`.
  - Eltávolítottuk a kitalált „temperature” című részt (a képmodellek nem fogadnak `temperature`) paramétert, a
    csak DALL·E 2-höz tartozó kép **variációs** tartalmat pedig egy **képszerkesztési** (maszkolást és/inpaintinget bemutató) résszel váltottuk fel.
  - Frissítettük `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`; mindkét
    feladatfüzetet (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)és a .NET `.dib` feladatfüzetet is.

### Eltávolítva

- Töröltük az elavult `python/aoai-app-variation.py` és `python/oai-app-variation.py` mintákat
  (`images.create_variation` csak a DALL·E 2-höz használható, és nem támogatott `gpt-image`).
- Töröltünk 4 árva képi erőforrást, amelyek az eltávolított, hőmérsékletet összehasonlító részhez tartoztak
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Eltávolítottuk a szükségtelen `requests` függőséget a lecke Python-mintáiból és követelményfájljából.

### Ellenőrizve

- Végponttól végpontig futtattuk `aoai-app.py` egy telepített `gpt-image-1.5` modellen, és megerősítettük, hogy a base64
  dekódolási/és mentési folyamat PNG-fájlt állít elő. A feladatfüzetek érvényes JSON-nak bizonyultak.

## [2026-07-14] — Alapértelmezett modell frissítése és útmutató az érvelő modellekhez

### Módosítva

- **Alapértelmezett csevegési modell `gpt-4o-mini` → `gpt-5-mini`** a tananyag futtatható mintáiban,
  dokumentumaiban és konfigurációjában. Ennek oka a modellek életciklusának állapota: a Microsoft Foundryban a
  `gpt-4o-mini` (2026-10-01-jén kivezetésre kerül) és a teljes `gpt-4.1` család (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, 2026-10-14-én kerül kivezetésre) és **kivezetés alatt áll,**, miközben a **GPT-5 család
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) általánosan elérhető** (2027-02-06-án kerül kivezetésre). Frissítettük:
  - `.env.copy`, `00-course-setup/03-providers.md` (az ajánlott telepítést és a `az cognitiveservices`
    telepítési parancsokat), valamint a 04., 06., 07. és 15. leckék README-fájljait.
  - A 06. lecke Python-mintáit (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) és a 08. lecke szkriptjeit.
  - TypeScript- / JavaScript-mintáit a 06., 07. és 11. leckében, valamint a `.dib` .NET-feladatfüzeteket a
    06. és 07. leckében.
  - A 04., 06., 07. és 11. lecke feladatfüzeteinek (kódcelláit), valamint a `shared/python/api_utils.py`
    dokumentációs példákat.
- **Útmutató az érvelőmodellek paramétereihez (Az új).** `gpt-5-mini` egy *érvelő* modell: nem **támogatja**
  a `temperature`/`top_p`paramétert, hanem a `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API-t) használja helyette. Ennek megfelelően: `max_tokens`a következőket módosítottuk:
  - Eltávolítottuk a `temperature`/`top_p`/`max_tokens` paramétert azokból a mintákból, amelyek alapértelmezés szerint mostantól a `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`modellt használják, valamint a 15. lecke RAG README-fájljából).
  - Hozzáadtunk egy **"Az érvelő modellek nem használnak `temperature`"** megjegyzést a 06. leckéhez, amely elmagyarázza, hogy
    az érvelő modelleket a következőkkel lehet irányítani: **prompttervezés és érvelési vezérlők** nem pedig
    mintavételezési beállításokkal, miközben a `temperature`/`top_p` paraméterek továbbra is érvényesek a nem érvelő modelleknél
    (GPT-4.x, Mistral, Llama, Phi és nyílt modellek).
- **`gpt-5-mini` A finomhangolási oktatóanyag nem ezt használja (a 18. leckében).** A GPT-5 kizárólag a
  megerősítéses finomhangolást (RFT)támogatja; a 18. lecke felügyelt finomhangolási (SFT) útmutatója továbbra is a
  `gpt-4.1-mini`paramétert használja, amely támogatja az SFT-t és a/DPO-t.
- **A hőmérsékletet bemutató példák Llama-modellt használnak.** Annak bemutatásához, hogy `temperature` (mely érvelő modellek
  utasítják el a hőmérsékletet), a `Llama-3.3-70B-Instruct` modellt használjuk a Foundry Models-végponton keresztül. Hozzáadtunk egy új
  `AZURE_INFERENCE_CHAT_MODEL` változót a következőhöz: `.env.copy`; a 04. lecke/06 `githubmodels` feladatfüzetei és
  a `06` `js-githubmodels` minta ezt olvassa be (alapértelmezésként ezt használva `Llama-3.3-70B-Instruct`) és megtartva a
  `temperature`/`top_p`/`max_tokens` bemutatókat.
- **JS- és / .NET-minták frissítve GPT-5-höz.** Eltávolítottuk a `temperature`/`top_p`/`max_tokens` paramétert a GPT-5-öt használó
  mintákból (`06` `recipe-app` TypeScript- és `06` `.dib` .NET-mintákból — ez egyúttal azt is biztosítja, `MaxOutputTokenCount`
  hogy az érvelési kimenet ne legyen csonkolva). A `06` `js-githubmodels` minta mostantól Llama-modellt használ, hogy megtartsa a
  hőmérsékletet bemutató példáját. A `.dib` megjegyzés jelzi, hogy a `Azure.AI.Inference` és egy Llama-modell együtt alkalmas
  bemutatására `Temperature` .NET-ben.
- Meghagytuk `gpt-4o-mini` / `gpt-5-mini` azokat az eseteket, ahol továbbra is helytállóak: `tiktoken` a tokenkódolási
  hivatkozásokat, a modellkatalógus elérhetőségi listáit és a 02. lecke beszédmodelljeit (`gpt-4o-transcribe`).
- A 20. lecke (Mistral-) és a 21. lecke (Meta-) mintáiban meghagytuk a `temperature`/`max_tokens` paramétert, mert ezek a következőket használják:
  Mistral-/és Llama-modelleket, amelyek támogatják ezeket a paramétereket.

## [2026-07-06] — Tartalomkorszerűsítési frissítés

Átfogó frissítés, hogy a tananyag 2026-ban is pontos legyen: modern API-k, aktuális termék- és
modellnevek, frissített szolgáltatói útmutatók és új fejlesztői eszközök.

### Hozzáadva

- **Microsoft Agent Framework** szakasz a 17. leckéhez, amely a következőket mutatja be: `17-ai-agents` egyszerű csevegőügynökök,
  eszközök,/függvényhívás, Azure OpenAI- (és Microsoft Foundry-) konfiguráció, valamint többügynökös
  munkafolyamatok összehangolása (`SequentialBuilder` / `ConcurrentBuilder`).
- **A Foundry Local** dokumentálva offline, / eszközön futó szolgáltatóként (az Ollama mellett) a
  `00-course-setup/03-providers.md` és a leckében `19-slm`.
- **Folyamatos integrációs munkafolyamatok**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (érvényesítése a karbantartott `shared/`
    modulon, ajánlott használat a tananyag többi részében), tanácsadó jellegű ESLint-ellenőrzés és pytest-feladat.
  - `.github/workflows/security.yml` — CodeQL-elemzés (Python + JavaScript/és) TypeScript
    függőségek ellenőrzése a pull requestekben.
- **Tesztcsomag** alatt `tests/` — 41 pytest-teszt a közös segédmodulhoz.
- **Azure OpenAI → Responses API migrációs készség** a
  `.github/skills/azure-openai-to-responses/` használatával segítettük az API-migrációt.

### Módosítva

- **Chat Completions API → Responses API** átállás az összes Python- és TypeScript-csevegési mintában
  (`client.responses.create(...)` → `response.output_text`), beleértve a 04., 06., 07., 11.
  15. és 18. leckét, valamint azok README-fájljait.
- **GitHub Models → Microsoft Foundry Models** a szövegekben, hivatkozásokban és mintákban. A GitHub Models
  2026. július végén megszűnik; a minták mostantól a Microsoft Foundry modellkatalógusára mutatnak, és a
  `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` környezeti változókat használják.
- A **`.env.copy`, `AGENTS.md` és a szolgáltatói dokumentáció** frissült, hogy tükrözze, az Azure OpenAI immár a Microsoft Foundry része,
  és az alapértelmezett API-verzió `2024-10-21` értékre frissült.
- A **TypeScript-minták** (06., 07., 08. és 11. lecke) átálltak az elavult `@azure/openai`
  béta SDK-ról a `openai` csomagra (a csevegőalkalmazások a Responses API-t használják; a keresőalkalmazás az
  embeddings klienst használja).
- A **.NET-jegyzetfüzetek** (`dotnet/*.dib`) egységesen a `Azure.AI.OpenAI` **2.1.0** verziójára álltak át: a 06. és 07. lecke
  a `ChatClient` API-t használja, a 08. lecke a `EmbeddingClient`-t (`GenerateEmbedding` / `ToFloats`), a
  09. lecke pedig a `ImageClient`-t (`GenerateImage`) használja `gpt-image-1`-szel, lecserélve az elavult
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` használatát a `1.0.0-beta.9` csomagból.
- **A terméknevek korszerűsítése**: „Azure AI Studio” / „Azure AI Foundry” → **Microsoft Foundry**
  (14., 16. és 17. lecke), valamint „Bing” → **Microsoft Copilot** (12. lecke), azokban az esetekben, amikor ezek az
  aktuális termékekre utaltak.
- A **DevContainer** (`.devcontainer/`) mostantól tartalmazza a Pylance, Black, Ruff, ESLint, Prettier és Copilot
  bővítményeket, engedélyezi a mentéskori formázást, és telepíti a következőket: `ruff`, `black`, `mypy` és `pytest`, így a CI
  ellenőrzései helyben is reprodukálhatók.
- **Képgenerálás** (09. lecke): Azure esetén a `gpt-image-1` használata javasolt (az Azure katalógusából kikerült a
  `dall-e-3`).
- A **`docs/ENHANCED_FEATURES_ROADMAP.md`** frissült, hogy tükrözze az elvégzett munkát (API-migráció, CI,
  DevContainer, tesztek) és a jelenlegi tényeket (a fordítások automatikusan készülnek az
  Azure Co-op Translator segítségével; az Assistants API-t felváltotta a Responses API).

### Javítva

- **`shared/python/input_validation.py`** — A `validate_text_input(allow_empty=True)` mostantól
  üres karakterláncot ad vissza, ha a bemenet csak szóközöket tartalmaz, ahelyett, hogy „túl rövid” hibát dobna (összhangban a
  `None` esettel). Az új tesztcsomag segítségével megtaláltuk és lefedtük.
- **09. lecke képmintái** — valódi hibák javítva: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  valamint egy változó, amely elfedte a `openai` modult.
- **15. lecke RAG-jegyzetfüzete** — kijavítottuk az ügyfél beállítását, a törölt `DataFrame.append`
  helyére a `pd.concat` került, és korszerűsítettük az elavult SDK használatát.
- Az elavult / visszavont modellnevek (`gpt-3.5-turbo`, `gpt-35-turbo`) helyére az aktív mintákban a `gpt-4o-mini`
  került; a 18. leckében szereplő korábbi finomhangolási eredményeket megőriztük és megjegyzésekkel láttuk el,
  nem írtuk át.

### Elavult / Megjegyzések

- Azok a **Microsoft Foundry Models-minták**, amelyek a `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK-t (`client.complete()`) használják — a `githubmodels-*` és `js-githubmodels` minták, valamint a 19., 20.
  és 21. lecke — továbbra is a Model Inference API-t használják, amely **nem** támogatja a Responses API-t. Ezek
  szándékosan maradtak ezen az SDK-n.
- A `AzureOpenAI()` szándékosan megmarad ott, ahol továbbra is megfelelő (embeddings és képgenerálás),
  mivel ezek a munkafolyamatok nem részei a Responses API-ra való migrációnak.
- A `text-embedding-ada-002` hivatkozásokat megtartottuk ott, ahol egy előre kiszámított embedding index függ tőlük.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->