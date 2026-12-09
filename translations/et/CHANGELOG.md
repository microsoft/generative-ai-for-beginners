# Muudatuste logi

Kõik olulised muudatused Generatiivse tehisintellekti algajatele õppekavas on dokumenteeritud selles failis.

Vorming põhineb [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) formaadil. Kuna tegemist on
õppekavaga, mitte versioonitud tarkvarapakiga, on kirjed rühmitatud kuupäeva järgi.

## [2026-12-04] — Lektsiooni 17 agendi arenduse värskendus

### Muutunud

- Microsoft Agent Framework sai peamiseks lektsiooni 17 raamistikuks, asendades vananenud
  käivitaja ja uurimisprojekti õppetunnid Foundry mudelite, hallatavate agentide
  elutsüklite, tööriista õiguste, jälgitavuse ja hariduse idufirma töövooga.
- Lisatud kinnitatud Python 3.11+ näited ja .NET ekvivalent, kasutades Entra ID-d, tüübistatud tööriistu
  ja püsivaid sessioone; uuendatud ühiseid seadistuse juhiseid ja pildi alternatiivteksti.
- Märgitud genereeritud tõlked ja pildimetadata töövoo uuendamiseks;
  tõlgitud failid jäid muutumatuks.

## [2026-11-03] — Lahkumine pensionile jäänud Azure AI Inference SDK-st

### Muutunud

- Beeta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK oli
  [pensionile jäetud 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Microsoft Foundry mudelite näited õppetundides 04, 06, 07, 08, 11 ja 21 (`githubmodels-*` ja
  `js-githubmodels`) kasutavad nüüd stabiilset `openai` SDK-d Foundry `/openai/v1/` lõpp-punkti vastu:
  `client.responses.create()` jaoks `gpt-5-mini`, ja `client.chat.completions.create()` için
  Llama `temperature` demode ja õppetunni 21 Llama mudelite jaoks. Õppetunni 11 JS tööriistakõne näide kasutab nüüd
  Responses API `function_call` / `function_call_output` elemente.
- `AZURE_INFERENCE_ENDPOINT` on nüüd Foundry ressursi baas-URL
  (`https://<resource-name>.services.ai.azure.com`, pole `/models` sufiksit); näited lisavad `/openai/v1/`.
- Eemaldatud `azure-ai-inference` `requirements.txt`, `pyproject.toml` ja arenduskonteineri
  keskkonnast ning `@azure-rest/ai-inference` / `@azure/core-auth` juurest ja
  `js-githubmodels` `package.json` failidest. Tõstetud Pythoni `openai` põhi `>=1.66.0` peale (Responses API).

## [2026-07-16] — Sisu valideerimine + õppetunni 09 pildiressursid

### Muutunud

- **Õppetund 10 (madala koodiga AI rakendused):** uuendatud kaks pensionile jäänud `docs.microsoft.com/powerapps/...` Dataverse’i
  linki praegusele `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (elus testitud).
- **Õppetund 17 (AI agendid):** moderniseeritud aegunud mudelinäide (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) ja kohatäitja juurutuse nimi Agent Framework näites
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Root `README.md`:** lisatud puuduolev `?WT.mc_id=academic-105485-koreyst` jälgimis-ID
  *Microsoft for Startups* lingile.
- **Õppetunni 09 pildiressursid** on uuesti loodud kasutades `gpt-image` mudelit: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png` ja
  `images/startup.png` (redigeerimise näite enne/pärast paar saadi tõelise
  `client.images.edit` kõne ja genereeritud maski abil).

### Valideeritud

- Auditeeritud README-d õppetundide 01, 03, 05, 12, 14 ja 16 jaoks — kõik ajakohased (õiged Microsoft Foundry
  nimed ja lingid); muudatusi ei nõutud.
- Läbiviidud täielik markdowni valideerimine kõigi 41 hoidlas olevate markdowni failide (väljaspool tõlkeid) jaoks
  aegunud dokumentide teede, `/en-us/` Microsofti lokaalide, aegunud tootemudelite nimede, puuduvate jälgimis-
  ID-de ja katkiste suhteliste linkide/piltide suhtes. Ainult *Microsoft for Startups* jälgimis-ID lünk oli
  tähelepanuväärne; kõik teised märguanded olid valepositiivsed (automaatselt genereeritud tõlkelingid,
  kommenteeritud kohatäited ja kolmanda osapoole `/en/` strukturaalsed URL-id).

## [2026-07-15] — Õppetund 09 (pildirakendused) ümberkirjutus GPT pildimudelite jaoks

### Muutunud

- **Ümber kirjutatud õppetund 09 "Pildigeneratsiooni rakendused"** ümber praeguse **`gpt-image`**
  mudelifamilja (vaikimisi **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` ka GA), asendades
  pärandunud DALL·E 2/3 sisu. Peamised parandused:
  - `gpt-image` mudelid tagastavad pildi kui **base64 (`b64_json`)**, mitte URLi. Muutis kõik näited vastavaks
    `base64.b64decode(...)` asemel, et alla laadida `url` koos `requests`.
  - Piltide API versioon tõsteti `2025-04-01-preview`-ni.
  - Asendati väljamõeldud "temperatuuri" sektsioon (pildimudelid ei kasuta `temperature`) ja
    ainult DALL·E-2'le mõeldud pildi **variatsioonide** sisu **pildi redigeerimise** (maskimine/maalimine) sektsiooniga.
  - Uuendatud `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, mõlemad
    ülesanderaamatud (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`) ja .NET `.dib` märkmik.

### Eemaldatud

- Kustutatud aegunud `python/aoai-app-variation.py` ja `python/oai-app-variation.py` näited
  (`images.create_variation` on ainult DALL·E-2 jaoks ja pole toetatud `gpt-image` poolt).
- Kustutatud 4 orvuks jäänud pildifaili, mis olid seotud eemaldatud temperatuuri- võrdlusssektsiooniga
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Eemaldatud mittevajalik `requests` sõltuvus loengu Pythoni näidetest ja nõuetest.

### Kinnitatud

- Käivitatud `aoai-app.py` lõpust-lõpuni võrreldes juurutatud `gpt-image-1.5` mudeliga ning kinnitatud, et base64
  dekodeerimise/salvestamise voog loob PNG faili. Märkmikud kinnitatud kehtivaks JSON-iks.

## [2026-07-14] — Vaikimisi mudeli uuendus + põhjendatud mudeli juhendamine

### Muudetud

- **Vaikimisi vestlusmudel `gpt-4o-mini` → `gpt-5-mini`** üle kogu õppekava käidavate näidete,
  dokumentatsiooni ja konfiguratsiooni. Seda mõjutas mudeli elutsükli staatus: Microsoft Foundry'l,
  `gpt-4o-mini` (ära jääb kasutusest 2026-10-01) ja kogu `gpt-4.1` perekond (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, ära jäävad kasutusest 2026-10-14) on **Äravõtmise faasis**, samas kui **GPT-5 perekond
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) on Üldiselt Saadaval** (ära jääb kasutusest 2027-02-06). Uuendatud:
  - `.env.copy`, `00-course-setup/03-providers.md` (soovitatavad juurutus- ja `az cognitiveservices`
    juurutamiskäsud), ning õppetundide 04, 06, 07 ja 15 README failid.
  - Pythoni näited õppetunnis 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) ja õppetunni 08 skriptid.
  - TypeScript / JavaScript näited õppetundides 06, 07 ja 11 ning `.dib` .NET märkmikud
    õppetunnid 06 ja 07.
  - Määramise märkmikud õppetundides 04, 06, 07 ja 11 (koodirakud), samuti `shared/python/api_utils.py`
    docstringi näited.
- **Põhjendusmudeli parameetrite juhised (uus).** `gpt-5-mini` on *põhjendus* mudel: see ei tee **mitte**
  toetab `temperature`/`top_p` ja kasutab `max_completion_tokens` (vestluse lõpuleviimised) /
  `max_output_tokens` (Vastuste API) asemel `max_tokens`. Järgmiselt:
  - Eemaldatud `temperature`/`top_p`/`max_tokens` proovide seast, mis nüüd vaikimisi kasutavad `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, lesson 15 RAG README).
  - Lisatud märkusele **"Põhjendusmudelid ei kasuta `temperature`"** lesson 06, selgitades, et
    mõtlemismudeleid juhitakse **prompti insenertehnika + mõtlemise kontrollidega**, mitte
    proovivõtu nuppudega, kuigi `temperature`/`top_p` kehtivad mitte-mõtlemismudelite puhul
    (GPT-4.x, Mistral, Llama, Phi, avatud mudelid).
- **`gpt-5-mini` ei kasutata peenhäälestamise juhendis (õppetund 18).** GPT-5 toetab ainult
  tugevdatud peenhäälestamist (RFT); õppetund 18 juhendatud peenhäälestamise (SFT) läbivaatus
  hoiab alles `gpt-4.1-mini`, mis toetab SFT/DPO.
- **Temperatuuri demo kasutab Llama mudelit.** Et õpetada jätkuvalt `temperature` (mida mõtlemismudelid
  tagastada), kasutatakse Foundry Models lõpp-punkti kaudu `Llama-3.3-70B-Instruct` mudelit. Lisati uus
  `AZURE_INFERENCE_CHAT_MODEL` muutuja `.env.copy`-sse; 04/06 õppetunni `githubmodels` märkmikud ja
  `06` `js-githubmodels` näidised loevad seda (tagasi langeb `Llama-3.3-70B-Instruct` peale) ja hoiavad oma
  `temperature`/`top_p`/`max_tokens` demo.
- **JS / .NET näidised uuendatud GPT-5 jaoks.** Eemaldatud `temperature`/`top_p`/`max_tokens` GPT-5
  näidetest (`06` `recipe-app` TypeScript, `06` `.dib` .NET - mis tõstab ka `MaxOutputTokenCount`,
  nii et arutluse väljundit ei kärbita). `06` `js-githubmodels` näidis kasutab nüüd Llamat, et hoida oma
  temperatuuri demo. `.dib` märgib, et `Azure.AI.Inference` + Llama mudel on viis
  demonstreerida `Temperature` .NET-iga.
- Vasakul `gpt-4o-mini` / `gpt-5-mini` paigas, kus need jäävad täpseteks: `tiktoken` tokenite kodeerimise
  viited, mudelikataloogi saadavuse nimekirjad ja õppetunni 02 kõnemudelid (`gpt-4o-transcribe`).
- Õppetunni 20 (Mistral) ja 21 (Meta) näited hoiavad `temperature`/`max_tokens`, sest need on suunatud
  Mistral/Llama mudelitele, mis toetavad neid parameetreid.

## [2026-07-06] — Sisu uuenduse värskendus

Laihaardeline värskendus õppekava täpsuse hoidmiseks aastaks 2026: kaasaegsed API-d, praegused tootemärgid ja
mudelinimed, uuendatud teenusepakkuja juhised ja uued arendajakogemuse tööriistad.

### Lisatud

- **Microsoft Agent Framework** jaotis õppetükis `17-ai-agents`, mis hõlmab üksikvestluse agente,
  tööriistu/funktsioonikõne, Azure OpenAI (Microsoft Foundry) konfigureerimist ja mitmeagendi
  töövoo orkestreerimist (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** on dokumenteeritud kui võrguühenduseta / seadmes olev pakkuja (koos Ollamaga) aadressil
  `00-course-setup/03-providers.md` ja õppetükis `19-slm`.
- **Jätkuva integreerimise töölõigud**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (kehtestatud hooldatud `shared/`
    moodulis, nõuanded ülejäänud õppekavas), ESLint'i nõuandepass ja pytest ülesanne.
  - `.github/workflows/security.yml` — CodeQL analüüs (Python + JavaScript/TypeScript) ja
    sõltuvuste ülevaade tõmbepäringutel.
- **Testikomplekt** aadressil `tests/` — 41 pytest testi, mis katavad jagatud utiliitmooduli.
- **Azure OpenAI → Responses API migratsiooni oskus** aadressil
  `.github/skills/azure-openai-to-responses/`, mida kasutatakse API migratsiooni juhendamiseks.

### Muudetud

- **Chat Completions API → Responses API** kõigi Python ja TypeScript vestlusnäidiste puhul
  (`client.responses.create(...)` → `response.output_text`), sealhulgas õppetükid 04, 06, 07, 11,
  15 ja 18, pluss nende READMEd.
- **GitHub mudelid → Microsoft Foundry mudelid** kogu teksti, linkide ja näidete ulatuses. GitHub mudelid
  lõpetatakse juuli 2026 lõpus; näited viitavad nüüd Microsoft Foundry mudelikataloogile ja kasutavad
  keskkonnamuutujaid `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL`.
- **`.env.copy`, `AGENTS.md` ja teenusepakkuja dokumentatsioon** on ajakohastatud, et peegeldada, et Azure OpenAI on nüüd osa
  Microsoft Foundryst ning vaikimisi API versioon on tõstetud versioonile `2024-10-21`.
- **TypeScripti näited** (õppetunnid 06, 07, 08, 11) on migreeritud mahakantud `@azure/openai`
  beta SDK-lt paketile `openai` (vestlusrakendused kasutavad Responses API-d; otsingurakendus kasutab
  embeddings klienti).
- **.NET märkmikud** (`dotnet/*.dib`) on standardiseeritud versioonil `Azure.AI.OpenAI` **2.1.0**: õppetunnid 06 ja 07
  kasutavad `ChatClient` API-d, õppetund 08 kasutab `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), ja
  õppetund 09 kasutab `ImageClient` (`GenerateImage`) koos `gpt-image-1`, asendades vananenud
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` paketid, mis olid kasutuses `1.0.0-beta.9`.
- **Tootenime moderniseerimine**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (õppetunnid 14, 16, 17) ja "Bing" → **Microsoft Copilot** (õppetund 12), kus need viitasid
  olemasolevatele toodetele.
- **DevContainer** (`.devcontainer/`) sisaldab nüüd Pylance'i, Blacki, Rufi, ESLinti, Prettierit ja Copiloti laiendusi,
  lubab salvestamisel vormindamist ning installib `ruff`, `black`, `mypy` ja `pytest`, et CI
  kontrollimisi saaks kohapeal reprodutseerida.
- **Pildi genereerimine** (õppetund 09) soovitab Azure’i jaoks `gpt-image-1` (Azure kataloog loobus
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** on uuendatud, et kajastada lõpetatud töid (API migratsioon, CI,
  DevContainer, testid) ja praeguseid fakte (tõlked genereeritakse automaatselt Azure Co-op Translatori
  poolt; Assistants API-d asendab Responses API).

### Parandatud

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` tagastab nüüd
  tühja stringi ainult tühikutest koosneva sisendi korral, selle asemel et visata "liiga lühikese" viga (kooskõlas
  `None` juhtumiga). Leiti ja kaetigi uue testikomplektiga.
- **Õppetunni 09 pildinäited** — parandatud tegelikud vead: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ja muutuja, mis varjas `openai` moodulit.
- **Õppetunni 15 RAG märkmik** — parandatud kliendi seadistus, asendatud eemaldatud `DataFrame.append`
  `pd.concat`-ga ning uuendatud vananenud SDK kasutusviis.
- Kasutatud mudelinimed on aegunud / eemaldatud (`gpt-3.5-turbo`, `gpt-35-turbo`) ning asendatud aktiivsetes näidetes `gpt-4o-mini`-
  ga; õppetunni 18 ajaloolised peenhäälestuse tulemused säilitati ja märgistati
  ümberkirjutamise asemel.

### Välja jäetud / Märkused

- **Microsoft Foundry Models näidised**, mis kasutavad `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK-d (`client.complete()`) — `githubmodels-*` ja `js-githubmodels` näidised ning õppetunnid 19, 20,
  ja 21 — jäävad Model Inference API-le, mis **ei toeta** Responses API-d. Need on
  teadlikult jäetud selle SDK jaoks.
- `AzureOpenAI()` säilitatakse teadlikult seal, kus see on endiselt sobiv (manused ja pildigeneratsioon),
  kuna need töövood ei ole vastuste API migreerimise osa.
- `text-embedding-ada-002` viited säilitatakse seal, kus eelhäälestatud manuste indeks nendest sõltub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->