# Muudatuste logi

Selles failis dokumenteeritakse kõik Generative AI for Beginnersi õppekava märkimisväärsed muudatused&#46;

Vorming põhineb juhendil [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)&#46; Kuna tegemist on
õppekavaga, mitte versioonitud tarkvarapaketiga, on kirjed rühmitatud kuupäeva järgi&#46;

## [2026-12-04] — 17&#46; õppetunni agentide arenduse värskendus

### Muudetud

- 17&#46; õppetunni peamiseks raamistikuks sai Microsoft Agent Framework, asendades pärandatud
  executor&#45; ja uurimisprojekti õpetused Foundry Modelsiga, hallatavate agentide
  elutsüklite, tööriistaõiguste, jälgitavuse ja haridusiduettevõtte töövooga&#46;
- Lisatud on kinnitatud Python 3&#46;11&#43; näited ja Entra ID&#45;d, tüübistatud tööriistu
  ning püsivaid seansse kasutav &#46;NET&#45;i vaste; uuendatud on ühiseid häälestusjuhiseid ja piltide asetekste&#46;
- Tõlgitud failid ja piltide metaandmed märgiti töövoos uuesti genereeritavaks;
  tõlgitud failid jäid muutmata&#46;

## [2026-11-03] — Üleminek kasutuselt kõrvaldatud Azure AI Inference SDK&#45;lt

### Muudetud

- Beeta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK
  [kõrvaldati kasutuselt 2026&#45;08&#45;26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Microsoft Foundry Modelsi näited õppetundides 04, 06, 07, 08, 11 ja 21 (`githubmodels-*` ja
  `js-githubmodels`) kasutavad nüüd stabiilset `openai` SDK&#45;d koos Foundry `/openai/v1/` lõpp&#45;punktiga&#58;
  `client.responses.create()` jaoks `gpt-5-mini`, ja `client.chat.completions.create()` järgmise
  Llama `temperature` demod ja 21&#46; õppetunni Llama mudeleid&#46; 11&#46; õppetunni JS&#45;i tööriistakutse näide kasutab nüüd
  Responses API `function_call` / `function_call_output` üksusi&#46;
- `AZURE_INFERENCE_ENDPOINT` on nüüd Foundry ressursi baasaadress
  (`https://<resource-name>.services.ai.azure.com`, ilma `/models` järelliiteta); näited lisavad `/openai/v1/`.
- Eemaldati `azure-ai-inference` asukohast `requirements.txt`, `pyproject.toml`ja arenduskonteineri
  keskkonnast ning `@azure-rest/ai-inference` / `@azure/core-auth` juur&#45; ja
  `js-githubmodels` `package.json` failidest&#46; Tõsteti Pythoni `openai` miinimumversioon väärtusele `>=1.66.0` (Responses API).

## [2026-07-16] — sisu valideerimine &#43; 09&#46; õppetunni pildimaterjalid

### Muudetud

- **10&#46; õppetunni (väikese koodihulgaga tehisintellektirakendusi):** uuendati kahe aegunud `docs.microsoft.com/powerapps/...` Dataverse&#39;i
  lingi asemele kehtivad `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (kontrollitud töötavad lingid).
- **17&#46; õppetund (tehisintellektiagendid):** ajakohastati aegunud mudelinäidet (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) ja kohatäiteks olnud juurutusnime Agent Frameworki näites
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Juures `README.md`:** lisati puudunud `?WT.mc_id=academic-105485-koreyst` jälgimis&#45;ID
  *Microsoft for Startups* lingile&#46;
- **09&#46; õppetunni pildimaterjalid** genereeriti uuesti `gpt-image` mudeliga&#58; `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`ning
  `images/startup.png` (redigeerimisnäite algseisundi/lõppseisundi paar loodi päris
  `client.images.edit` genereeritud maskiga tehtud päringuga).

### Valideeritud

- Kontrolliti õppetundide 01, 03, 05, 12, 14 ja 16 README&#45;faile — kõik on ajakohased (Microsoft Foundry õige
  nimetuse ja linkidega); muudatusi polnud vaja teha&#46;
- Kõigis 41 hoidlas olevas Markdown&#45;failis tehti täielik valideerimine (tõlked jäeti välja) järgmiste probleemide suhtes&#58;
  aegunud dokumentatsiooniteed, `/en-us/` Microsofti lokaadid, aegunud toote&#45;/ja mudelinimed, puuduvad jälgimis&#45;
  ID&#45;d ja katkised suhtelised lingid/piltidele&#46; Ainult üks *Microsoft for Startups* jälgimis&#45;ID puudujääk oli
  tegelik probleem; kõik muud märgised osutusid valepositiivseteks (automaatselt genereeritud tõlkelinkideks,
  kommenteeritud kohatäideteks ja kolmanda osapoole `/en/` struktuurseteks URL&#45;ideks).

## [2026-07-15] — 09&#46; õppetund (pildirakendused) GPT Image Modelsi ümberkirjutus

### Muudetud

- **Kirjutati 09&#46; õppetund „Pildirakenduste loomine"** ümber, lähtudes praegusest **`gpt-image`**
  mudeliperekonnast (vaikimisi **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` on samuti üldiselt saadaval), asendades
  pärandatud DALL·E 2/ja 3 käsitluse&#46; Peamised parandused&#58;
  - `gpt-image` mudelid tagastavad pildi **base64&#45;vormingus (`b64_json`)**, mitte URL&#45;ina&#46; Kõik näited uuendati nii, et need kasutaksid
    `base64.b64decode(...)` allalaadimise asemel `url` koos `requests`.
  - Pildi API versioon tõsteti väärtusele `2025-04-01-preview`.
  - Väljamõeldud jaotis „temperatuur” asendati (pildimudelid ei kasuta `temperature`) ning
    ainult DALL·E&#45;2 jaoks mõeldud piltide **variantide** sisu asemel lisati **pilditöötluse** (maski/sisu täitmise) jaotis&#46;
  - Uuendati `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, mõlemad
    ülesande märkmikud (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)ja &#46;NET&#45;i `.dib` märkmik&#46;

### Eemaldatud

- Kustutati aegunud `python/aoai-app-variation.py` ja `python/oai-app-variation.py` näited
  (`images.create_variation` on mõeldud ainult DALL·E&#45;2 jaoks ja seda ei toetata `gpt-image`).
- Kustutati 4 orvuks jäänud pildifaili, mis olid seotud eemaldatud temperatuuride võrdlemise jaotisega
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Eemaldati tarbetu `requests` sõltuvus õppetunni Pythoni näidetest ja requirements&#45;failist&#46;

### Valideeritud

- Testiti `aoai-app.py` otsast lõpuni juurutatud `gpt-image-1.5` mudeliga ja kinnitati, et base64&#45;andmete
  dekodeerimise/ja salvestamise töövoog loob PNG&#45;faili&#46; Kinnitati, et märkmikud on kehtiv JSON&#46;

## [2026-07-14] — Vaikemudeli uuendus &#43; juhised arutlusmudelite kohta

### Muudetud

- **Vaikimisi vestlusmudel `gpt-4o-mini` → `gpt-5-mini`** kogu õppekava käivitatavates näidetes,
  dokumentatsioonis ja konfiguratsioonis&#46; Muudatuse ajendiks oli mudeli elutsükli olek&#58; Microsoft Foundrys
  `gpt-4o-mini` (kõrvaldatakse kasutuselt 2026&#45;10&#45;01) ja kogu `gpt-4.1` perekond (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`kõrvaldatakse kasutuselt 2026&#45;10&#45;14) on **kasutuselt kõrvaldamisel**, samas kui **GPT&#45;5 perekond
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) on üldiselt saadaval** (kõrvaldatakse kasutuselt 2027&#45;02&#45;06)&#46; Uuendati järgmist&#58;
  - `.env.copy`, `00-course-setup/03-providers.md` (soovitatud juurutus ja `az cognitiveservices`
    juurutuskäsud)ning õppetundide 04, 06, 07 ja 15 README&#45;failid&#46;
  - 06&#46; õppetunni Pythoni näited (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) ja 08&#46; õppetunni skriptid&#46;
  - TypeScripti / JavaScripti näited õppetundides 06, 07 ja 11 ning `.dib` &#46;NET&#45;i märkmikud õppetundides
    06 ja 07&#46;
  - Ülesannete märkmikud õppetundides 04, 06, 07 ja 11 (koodilahtrid)ning `shared/python/api_utils.py`
    docstring&#39;i näited&#46;
- **Arutlusmudelite parameetrijuhised (uus).** `gpt-5-mini` on *arutlus* mudel&#58; see ei **toeta**
  ning toetab `temperature`/`top_p`, kasutades `max_completion_tokens` (vestluste lõpetamise) /
  `max_output_tokens` (Responses API&#45;t) asemel `max_tokens`&#46; Sellest tulenevalt&#58;
  - Eemaldati `temperature`/`top_p`/`max_tokens` näidetest, mis kasutavad nüüd vaikimisi mudelit `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, 15&#46; õppetunni RAG&#45;i README&#45;failist).
  - Lisati **"Arutlusmudelid ei kasuta `temperature`"** märkus 06&#46; õppetundi, selgitamaks, et
    arutlusmudeleid suunatakse **viipade koostamise ja arutlusjuhtelementidega** mitte
    valimi moodustamise sätetega, samas kui `temperature`/`top_p` jäävad arutluseta mudelite puhul kehtivaks
    (GPT&#45;4&#46;x, Mistral, Llama, Phi ja avatud mudelid).
- **`gpt-5-mini` ei kasutata peenhäälestuse õpetuses (18&#46; õppetund).** GPT&#45;5 toetab ainult
  tugevdatud peenhäälestust (RFT); 18&#46; õppetunni juhendatud peenhäälestuse (SFT) juhendis kasutatakse endiselt
  `gpt-4.1-mini`, mis toetab SFT&#45;d/ja DPO&#45;d&#46;
- **Temperatuuri demodes kasutatakse Llama mudelit.** õpetamise jätkamiseks `temperature` (milliseid arutlusmudeleid
  tagasi lükkavad), kasutatakse Foundry Modelsi lõpp&#45;punkti kaudu `Llama-3.3-70B-Instruct` mudelit&#46; Lisati uus
  `AZURE_INFERENCE_CHAT_MODEL` muutuja `.env.copy`; 04&#46; õppetunni/06 `githubmodels` märkmikud ja
  näidis `06` `js-githubmodels` loevad selle sisse (kasutades vaikeväärtusena `Llama-3.3-70B-Instruct`) ning jätkavad oma
  `temperature`/`top_p`/`max_tokens` demodega&#46;
- **JS&#45;i / &#46;NET&#45;i näited uuendati GPT&#45;5 jaoks.** Eemaldati `temperature`/`top_p`/`max_tokens` GPT&#45;5
  näidetest (`06` `recipe-app` TypeScripti ja `06` `.dib` &#46;NET&#45;i näidetest – ühtlasi suurendati `MaxOutputTokenCount`
  väärtust, et arutlusväljundit enneaegselt ei kärbitaks)&#46; `06` `js-githubmodels` näide kasutab nüüd Llamat, et säilitada oma
  temperatuuridemo&#46; &#46;NET&#45;i `.dib` märkustes öeldakse, et `Azure.AI.Inference` &#43; Llama mudel on viis, kuidas
  demonstreerida `Temperature` &#46;NET&#45;is&#46;
- Jäeti alles `gpt-4o-mini` / `gpt-5-mini` seal, kus need on jätkuvalt asjakohased&#58; `tiktoken` tokenite kodeerimise
  viited, mudelikataloogi saadavuse loendid ja 02&#46; õppetunni kõnemudelid (`gpt-4o-transcribe`).
- 20&#46; õppetunni (Mistrali) ja 21&#46; õppetunni (Meta) näidetes kasutatakse endiselt `temperature`/`max_tokens` parameetreid, kuna need on mõeldud
  Mistrali/ja Llama mudelite jaoks, mis neid parameetreid toetavad&#46;

## [2026-07-06] — Sisu ajakohastamise värskendus

Laiaulatuslik värskendus, et õppekava oleks 2026&#46; aastal täpne&#58; ajakohased API&#45;d, praegused tootenimed ja
mudelinimed, uuendatud teenusepakkuja juhised ning uued arenduskogemuse tööriistad&#46;

### Lisatud

- **Microsoft Agent Frameworki** jaotis 17&#46; õppetundi, `17-ai-agents` mis käsitleb üksikuid vestlusagente,
  tööriistu,/funktsioonikutseid, Azure OpenAI (ja Microsoft Foundry) konfiguratsiooni ning mitme agendiga
  töövoo korraldamist (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** dokumenteeriti võrguühenduseta / seadmesisese teenusepakkujana (Ollama kõrval) õppetunnis
  `00-course-setup/03-providers.md` ja õppetunnis `19-slm`.
- **Pideva integratsiooni töövood**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (on jõustatud hooldatava `shared/`
    mooduli puhul ja soovituslikud kogu ülejäänud õppekava puhul), lisaks soovituslik ESLinti kontroll ja pytesti töö&#46;
  - `.github/workflows/security.yml` — CodeQL&#45;i analüüs (Pythoni ja JavaScripti/ning TypeScripti) koodile
    ja pull&#45;päringute sõltuvuste ülevaatus&#46;
- **Testikomplekt** asub `tests/` — 41 pytesti testi ühise utiliidimooduli katmiseks&#46;
- **Azure OpenAI → Responses API üleminekuoskus** asub
  `.github/skills/azure-openai-to-responses/` ja seda kasutati API ülemineku suunamiseks&#46;

### Muudetud

- **Chat Completions API → Responses API** kõigis Pythoni ja TypeScripti vestlusnäidetes
  (`client.responses.create(...)` → `response.output_text`), sealhulgas õppetundides 04, 06, 07 ja 11,
  15 ja 18 ning nende README&#45;failides&#46;
- **GitHub Models → Microsoft Foundry Models** läbivalt proosatekstis, linkides ja näidetes. GitHub Models
  suletakse 2026. aasta juuli lõpus; näited viitavad nüüd Microsoft Foundry mudelikataloogile ja kasutavad
  vajalikke `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` keskkonnamuutujaid.
- **`.env.copy`, `AGENTS.md`ning teenusepakkuja dokumentatsioon** uuendati, et kajastada, et Azure OpenAI on nüüd osa
  Microsoft Foundryst ning vaikimisi API versioon tõsteti `2024-10-21`.
- **TypeScripti näited** (õppetükid 06, 07, 08, 11) viidi üle aegunud `@azure/openai`
  beeta-SDK-lt `openai` paketile (vestlusrakendused kasutavad Responses API-t; otsingurakendus kasutab
  manustuste klienti).
- **..NET-i märkmikud** (`dotnet/*.dib`) standardiseeriti versioonile `Azure.AI.OpenAI` **2.1.0**: õppetükid 06 ja 07
  kasutavad `ChatClient` API-t, 8. õppetükk kasutab `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), samas
  9. õppetükk kasutab `ImageClient` (`GenerateImage`) koos `gpt-image-1`, asendades pärand-
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` versiooniga `1.0.0-beta.9`.
- **Tootenimede ajakohastamine**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (õppetükid 14, 16, 17) ja „Bing” → **Microsoft Copilot** (12. õppetükk), kui need tähistasid
  praeguseid tooteid.
- **DevContainer** (`.devcontainer/`) sisaldab nüüd Pylance’i, Blacki, Ruffi, ESLinti, Prettieri ja Copiloti
  laiendusi, lubab salvestamisel vormindamise ning installib `ruff`, `black`, `mypy`, samuti `pytest` et CI
  kontrolle saaks kohapeal korrata.
- **Pildi genereerimine** (9. õppetükk) soovitab `gpt-image-1` Azure’i jaoks (Azure’i kataloogist eemaldati
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** uuendati, et kajastada lõpetatud töid (API migratsioon, CI,
  DevContainer, testid) ja ajakohane teave (tõlked loob automaatselt
  Azure Co-op Translator; Assistants API on asendatud Responses API-ga).

### Parandatud

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` tagastab nüüd
  tühja stringi, kui sisend sisaldab ainult tühimärke, selle asemel et anda viga „liiga lühike” (kooskõlas
  `None` juhtumiga). Uus testikomplekt leidis selle ja katab selle.
- **9. õppetüki pildinäited** — parandati tegelikud vead: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ja muutuja, mis varjutas `openai` moodulit.
- **15. õppetüki RAG-märkmik** parandati kliendi seadistus, eemaldatud `DataFrame.append`
  asemel kasutati `pd.concat`, ning ajakohastati aegunud SDK kasutust.
- Aegunud / kasutuselt kõrvaldatud mudelite nimed (`gpt-3.5-turbo`, `gpt-35-turbo`) asendati `gpt-4o-mini`
  aktiivsetes näidetes; 18. õppetüki ajaloolised peenhäälestuse väljundid säilitati ja varustati märkustega
  ümberkirjutamise asemel.

### Aegunud / Märkused

- **Microsoft Foundry Modelsi näited** mis kasutavad `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK-d (`client.complete()`) — ning `githubmodels-*` ja `js-githubmodels` näited ja õppetükid 19, 20
  ja 21 — kasutavad endiselt Model Inference API-t, mis ei **toeta** Responses API-t. Need on
  teadlikult selle SDK kasutajaks jäetud.
- `AzureOpenAI()` jäetakse teadlikult alles seal, kus see on endiselt asjakohane (manustuste ja piltide genereerimine),
  sest need töövood ei kuulu Responses API-le ülemineku alla.
- `text-embedding-ada-002` viited säilitatakse seal, kus eelarvutatud manustusindeks neist sõltub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->