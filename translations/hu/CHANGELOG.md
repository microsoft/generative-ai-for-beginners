# Változásnapló

A kezdőknek szóló Generatív MI tananyag minden jelentős változását ez a fájl dokumentálja.

A formátum alapja a [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Mivel ez
tananyag, nem pedig verziózott szoftvercsomag, a bejegyzések dátum szerint vannak csoportosítva.

## [2026-12-04] — A 17. lecke frissítése az ügynökök fejlesztéséről

### Módosítva

- A 17. lecke elsődleges keretrendszere mostantól a Microsoft Agent Framework; ez váltja fel az elavult
  végrehajtó- és kutatási projektet bemutató oktatóanyagokat a Foundry Models, az ügynökök felügyelt
  életciklusai, az eszközengedélyek, a megfigyelhetőség és egy oktatási startup munkafolyamata témáival.
- Rögzített Python 3.11+-minták és Entra ID-t, típusos eszközöket
  és megőrzött munkameneteket használó .NET-megfelelő hozzáadása; a közös beállítási útmutató és a képek alternatív szövegeinek frissítése.
- A munkafolyamat újragenerálásához megjelöltük a generált fordításokat és a képek metaadatait;
  a lefordított fájlok változatlanok maradnak.

## [2026-11-03] — Átállás a kivezetett Azure AI Inference SDK-ról

### Módosítva

- A béta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK
  [2026-08-26-án kivezetésre került](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  A 04., 06., 07., 08., 11. és 21. leckék Microsoft Foundry Models-mintái (`githubmodels-*` és
  `js-githubmodels`) mostantól a stabil `openai` SDK-t használják a Foundry `/openai/v1/` végponttal:
  `client.responses.create()` a `gpt-5-mini`esetében, valamint `client.chat.completions.create()` a
  Llama `temperature` bemutatókhoz és a 21. lecke Llama-modelljeihez. A 11. lecke JS-eszközhívási mintája mostantól a
  Responses API `function_call` / `function_call_output` elemeit használja.
- `AZURE_INFERENCE_ENDPOINT` mostantól a Foundry-erőforrás alap-URL-je
  (`https://<resource-name>.services.ai.azure.com`, nincs `/models` utótag); a minták fűzik hozzá `/openai/v1/`.
- Eltávolítottuk `azure-ai-inference` a `requirements.txt`, `pyproject.toml`és a fejlesztői tároló
  környezetéből, valamint `@azure-rest/ai-inference` / `@azure/core-auth` a gyökérkönyvtárban található és
  `js-githubmodels` `package.json` fájlokból. A Python minimális verzióját `openai` értékre emeltük `>=1.66.0` (Responses API).

## [2026-07-16] — Tartalomellenőrzés és a 09. lecke képi eszközei

### Módosítva

- **A 10. lecke (alacsony kódolási igényű MI-alkalmazásai):** két elavult `docs.microsoft.com/powerapps/...` Dataverse
  hivatkozását frissítettük az aktuálisra `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (ellenőrzött, működő).
- **A 17. lecke (MI-ügynökei):** egy elavult modellpéldát korszerűsítettünk (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) és egy helyőrző üzembehelyezési nevet az Agent Framework-mintában
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **A gyökérkönyvtárban `README.md`:** hozzáadtuk a hiányzó `?WT.mc_id=academic-105485-koreyst` követőkódot a
  *Microsoft for Startups* hivatkozáshoz.
- **A 09. lecke képi eszközeit** a következő modellel generáltuk újra: `gpt-image` modell: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, valamint
  `images/startup.png` (a szerkesztési példában szereplő előtte/utána képpárt valódi
  `client.images.edit` hívással, generált maszkkal állítottuk elő).

### Ellenőrizve

- Ellenőriztük az 01., 03., 05., 12., 14. és 16. leckék README-fájljait — mindegyik naprakész (a Microsoft Foundry elnevezésével és hivatkozásaival
  megfelelnek); módosításra nem volt szükség.
- Teljes Markdown-ellenőrzést futtattunk a tároló mind a 41 Markdown-fájlján (a fordításokat kizárva) a következők ellenőrzésére:
  elavult dokumentációs útvonalak, `/en-us/` Microsoft-lokalizációk, elavult termék-/és modellnevek, hiányzó követőazonosítók
  és hibás relatív hivatkozások/és képek. Csak az egyetlen *Microsoft for Startups* követőkódhiány igényelt intézkedést;
  az összes többi jelzésről kiderült, hogy téves riasztás (automatikusan generált fordítási hivatkozások,
  kommentbe tett helyőrzők és harmadik féltől származó `/en/` strukturális URL-ek).

## [2026-07-15] — 09. lecke (Képalkalmazások) Átdolgozás GPT Image-modellekhez

### Módosítva

- **A 09. leckét „Képgenerálási alkalmazások készítése” címmel írtuk újra"** a jelenlegi **`gpt-image`**
  modellcsalád köré (alapértelmezettként **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` szintén általánosan elérhető), és felváltottuk
  a régi DALL·E 2/3 tartalmat. Főbb javítások:
  - `gpt-image` a modellek base64 formátumban adják vissza a képet **base64 (`b64_json`)**, az összes mintát frissítettük, hogy
    `base64.b64decode(...)` letöltése helyett `url` használják `requests`.
  - A kép API-verzióját erre emeltük: `2025-04-01-preview`.
  - A kitalált „hőmérséklet” című részt lecseréltük (a képmodellek nem fogadnak `temperature`) paramétert, és a
    csak DALL·E-2-höz kapcsolódó kép **variációk** tartalmát egy **képszerkesztési** (maszkot/és inpaintinget bemutató) részre cseréltük.
  - Frissítettük `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`mindkettőt
    a feladatként szolgáló jegyzetfüzeteket (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)és a .NET `.dib` jegyzetfüzetet.

### Eltávolítva

- Töröltük az elavult `python/aoai-app-variation.py` és `python/oai-app-variation.py` mintákat
  (`images.create_variation` DALL·E-2-specifikus, és a `gpt-image`).
- Töröltünk 4 árva képi eszközt, amelyek az eltávolított hőmérséklet-összehasonlító részhez kapcsolódtak
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Eltávolítottuk a szükségtelen `requests` függőséget a lecke Python-mintáiból és követelménylistájából.

### Ellenőrizve

- Végpontok közötti tesztet futtattunk `aoai-app.py` egy üzembe helyezett `gpt-image-1.5` modellel, és megerősítettük, hogy a base64
  dekódolási/és mentési folyamat PNG-fájlt hoz létre. A jegyzetfüzetek érvényes JSON-formátumúak.

## [2026-07-14] — Alapértelmezett modell frissítése és útmutató az érvelő modellekhez

### Módosítva

- **Alapértelmezett csevegőmodell `gpt-4o-mini` → `gpt-5-mini`** a tananyag futtatható mintáiban
  dokumentációjában és konfigurációjában. A módosítást a modellek életciklus-állapota indokolta: a Microsoft Foundryban
  `gpt-4o-mini` (kivezetésre kerül 2026-10-01-én) és a teljes `gpt-4.1` család (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, kivezetésre kerül 2026-10-14-én) pedig **kivezetés alatt áll**, míg a **GPT-5 család
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) általánosan elérhető** (kivezetésre kerül 2027-02-06-án). Frissítettük:
  - `.env.copy`, `00-course-setup/03-providers.md` (az ajánlott üzembe helyezést és az `az cognitiveservices`
    üzembehelyezési parancsokat), valamint a 04., 06., 07. és 15. leckék README-fájljait.
  - A 06. lecke Python-mintáit (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) és a 08. lecke szkriptjeit.
  - TypeScript- / és JavaScript-minták a 06., 07. és 11. leckékben, valamint a `.dib` .NET-jegyzetfüzetek a
    06. és 07. leckékben.
  - A 04., 06., 07. és 11. leckék feladatjegyzetfüzetei (kódcelláit)és a `shared/python/api_utils.py`
    dokumentációs karakterláncok példáit.
- **Útmutató az érvelő modellek paramétereihez (új).** `gpt-5-mini` egy *érvelő* modell: nem **támogatja a**
  paramétert `temperature`/`top_p`, és a következőt használja: `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) helyett `max_tokens`. Ennek megfelelően:
  - Eltávolítottuk `temperature`/`top_p`/`max_tokens` azokból a mintákból, amelyek mostantól alapértelmezés szerint ezt használják: `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, valamint a 15. lecke RAG README-fájljából).
  - Hozzáadtunk egy **"Az érvelő modellek nem használnak `temperature`"** megjegyzést a 06. leckéhez, amely elmagyarázza, hogy
    az érvelő modelleket a következők irányítják: **prompttervezés + érvelési vezérlők** nem pedig
    mintavételezési beállítások; a következők azonban `temperature`/`top_p` nem érvelő modelleken továbbra is használhatók:
    (GPT-4.x, Mistral, Llama, Phi, nyílt modellek).
- **`gpt-5-mini` A finomhangolási oktatóanyag nem használja (a 18. lecke).** A GPT-5 csak a következőt támogatja:
  megerősítéses finomhangolás (RFT); a 18. lecke felügyelt finomhangolási (SFT) bemutatója továbbra is a következőt használja:
  `gpt-4.1-mini`, amely támogatja az SFT-t/és a DPO-t.
- **A hőmérséklet-bemutatók Llama-modellt használnak.** Azért, hogy továbbra is bemutassuk `temperature` (mely érvelő modellek
  utasítják el a)paramétert, egy `Llama-3.3-70B-Instruct` modellt használunk a Foundry Models-végponton keresztül. Új
  `AZURE_INFERENCE_CHAT_MODEL` változót adtunk a következőhöz: `.env.copy`; a 04. lecke/06 `githubmodels` jegyzetfüzetei és
  a `06` `js-githubmodels` minta ezt olvassa be (alapértelmezett értékként a következőre áll vissza: `Llama-3.3-70B-Instruct`) és megtartja a saját
  `temperature`/`top_p`/`max_tokens` bemutatóit.
- **JS- és / .NET-minták frissítve GPT-5-re.** Eltávolítottuk `temperature`/`top_p`/`max_tokens` a GPT-5
  mintáiból (`06` `recipe-app` a TypeScript- `06` `.dib` és .NET-mintákból — ez egyben növeli a `MaxOutputTokenCount`
  értéket is, hogy az érvelési kimenet ne legyen csonkolva). A `06` `js-githubmodels` minta mostantól Llamát használ, hogy megtartsa a saját
  hőmérséklet-bemutatóját. A `.dib` megjegyzi, hogy `Azure.AI.Inference` + egy Llama-modell a megfelelő választás
  bemutatására `Temperature` .NET-ben.
- Meghagytuk `gpt-4o-mini` / `gpt-5-mini` azokat, amelyek továbbra is helytállóak: `tiktoken` tokenkódolási
  hivatkozások, modellkatalógusbeli elérhetőségi listák és a 02. lecke beszédmodelljei (`gpt-4o-transcribe`).
- A 20. lecke (Mistral-) és a 21. lecke (Meta-) mintái megtartják a `temperature`/`max_tokens` paramétereket, mivel
  Mistral-/és Llama-modelleket céloznak, amelyek támogatják ezeket a paramétereket.

## [2026-07-06] — Tartalomkorszerűsítési frissítés

Átfogó frissítés, hogy a tananyag 2026-ban is pontos legyen: modern API-k, aktuális termék- és
modellnevek, frissített szolgáltatói útmutatás és új fejlesztői élményt biztosító eszközök.

### Hozzáadva

- **Microsoft Agent Framework** részt a következő leckéhez: `17-ai-agents` amely egyetlen csevegőügynököket,
  eszközöket,/függvényhívást, Azure OpenAI- (és Microsoft Foundry-) konfigurációt, valamint többügynökös
  munkafolyamat-vezénylést ismertet (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** dokumentálva offline, / eszközön futó szolgáltatóként (az Ollama mellett) a
  `00-course-setup/03-providers.md` és a leckében `19-slm`.
- **Folyamatos integrációs munkafolyamatok**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (érvényesítve a karbantartott `shared/`
    modulon, a tananyag többi részénél tájékoztató jelleggel), továbbá egy tájékoztató ESLint-ellenőrzés és egy pytest-feladat.
  - `.github/workflows/security.yml` — CodeQL-elemzés (Python + JavaScript/és TypeScript) kódra, valamint
    függőség-ellenőrzés a pull requestekben.
- **Tesztcsomag** a `tests/` alatt — 41 pytest-teszt a közös segédmodulhoz.
- **Azure OpenAI → Responses API migrációs készség** a
  `.github/skills/azure-openai-to-responses/` használatával segítettük az API-migrációt.

### Módosítva

- **Chat Completions API → Responses API** az összes Python- és TypeScript-csevegési mintában
  (`client.responses.create(...)` → `response.output_text`), beleértve a 04., 06., 07. és 11. leckét,
  a 15. és 18. leckét, valamint azok README-fájljait.
- **GitHub Models → Microsoft Foundry Models** a szövegekben, a hivatkozásokban és a mintákban. A GitHub Models
  2026. július végén megszűnik; a minták mostantól a Microsoft Foundry modellkatalógusára mutatnak, és a következőket használják:
  a `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` környezeti változókat.
- **`.env.copy`, `AGENTS.md`, valamint a szolgáltatói dokumentáció** frissült, hogy tükrözze: az Azure OpenAI immár a Microsoft Foundry része, az alapértelmezett API-verzió pedig erre frissült:
  része, az alapértelmezett API-verzió pedig erre frissült: `2024-10-21`.
- **TypeScript-minták** (06., 07., 08. és 11. lecke) áttértek az elavult `@azure/openai`
  béta SDK-ról a `openai` csomagra (a csevegőalkalmazások a Responses API-t használják; a keresőalkalmazás pedig az
  beágyazások kliensét).
- **.NET-jegyzetfüzetek** (`dotnet/*.dib`) egységesen ezt használják: `Azure.AI.OpenAI` **2.1.0**: a 06. és 07. lecke
  az `ChatClient` API-t használja, a 08. lecke pedig ezt használja: `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), a
  09. lecke pedig ezt használja: `ImageClient` (`GenerateImage`) ezzel: `gpt-image-1`, felváltva az örökölt
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` helyett: `1.0.0-beta.9`.
- **Terméknevek korszerűsítése**: "Azure AI Studio / Azure AI Foundry **Microsoft Foundry**
  (a 14., 16. és 17. lecke) és a „Bing” helyett **Microsoft Copilot** (a 12. lecke), amikor ezek a megnevezések a
  jelenlegi termékekre utaltak.
- **DevContainer** (`.devcontainer/`) mostantól a Pylance, a Black, a Ruff, az ESLint, a Prettier és a Copilot bővítményeket tartalmazza
  bővítményeket tartalmaz, bekapcsolja a mentéskori formázást, és telepíti a következőket: `ruff`, `black`, `mypy`, valamint `pytest` így a CI
  ellenőrzései helyben is megismételhetők.
- **Képgenerálás** (a 09. lecke) ezt ajánlja: `gpt-image-1` az Azure-hoz (az Azure katalógusából kikerült
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** frissült, hogy tükrözze az elvégzett munkát (API-migráció, CI,
  DevContainer, tesztek) és a naprakész információk (fordítását automatikusan az
  Azure Co-op Translator készíti; az Assistants API-t felváltotta a Responses API).

### Javítva

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` mostantól üres karakterláncot ad vissza
  üres karakterláncot ad vissza, ha a bemenet csak szóközöket tartalmaz, ahelyett, hogy „túl rövid” hibát jelezne (összhangban a
  `None` esettel). Az új tesztcsomag megtalálta és lefedi ezt az esetet.
- **A 09. lecke képmintái** — valódi hibákat javítottak: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  és egy változót, amely elfedte a `openai` modult.
- **A 15. lecke RAG-jegyzetfüzete** — kijavítottuk az ügyfél beállítását, lecseréltük az eltávolított `DataFrame.append`
  elemet erre: `pd.concat`, és korszerűsítettük az örökölt SDK használatát.
- Elavult / és kivezetett modellnevek (`gpt-3.5-turbo`, `gpt-35-turbo`) lecserélve ezekre: `gpt-4o-mini`
  az aktív mintákban; a 18. lecke korábbi finomhangolási eredményeit megőriztük és megjegyzésekkel láttuk el
  átírás helyett.

### Elavult / Megjegyzések

- **A Microsoft Foundry Models mintái** amelyek a `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK-t használják (`client.complete()`) — a `githubmodels-*` és a `js-githubmodels` minták, valamint a 19., 20.
  és 21. lecke — továbbra is a Model Inference API-t használják, amely **nem** támogatja a Responses API-t. Ezek szándékosan
  maradnak ezen az SDK-n.
- `AzureOpenAI()` szándékosan megmarad ott, ahol továbbra is megfelelő (beágyazásokhoz és képgeneráláshoz),
  mivel ezek a munkafolyamatok nem tartoznak a Responses API-ra való átállás körébe.
- `text-embedding-ada-002` a hivatkozások megmaradnak, ha egy előre kiszámított beágyazási index függ tőlük.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->