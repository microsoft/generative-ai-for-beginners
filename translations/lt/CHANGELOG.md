# Pakeitimų žurnalas

Visi reikšmingi „Generative AI for Beginners“ mokymo programos pakeitimai dokumentuojami šiame faile.

Formatas pagrįstas [„Keep a Changelog“](https://keepachangelog.com/en/1.1.0/). Kadangi tai yra
mokymo programa, o ne versijuojamas programinės įrangos paketas, įrašai grupuojami pagal datą.

## [2026-12-04] — 17 pamokos apie agentų kūrimą atnaujinimas

### Pakeista

- Pagrindine 17 pamokos sistema tapo „Microsoft Agent Framework“, pakeitusi pasenusias
  vykdytojų ir tyrimų projektų mokymo programas, kuriose dabar naudojami „Foundry Models“, valdomas agentų
  gyvavimo ciklas, įrankių leidimai, stebimumas ir mokymo apie švietimo startuolį eiga.
- Pridėti prisegti Python 3.11+ pavyzdžiai ir lygiavertis .NET pavyzdys, kuriame naudojami „Entra ID“, tipizuoti įrankiai
  ir išsaugotos sesijos; atnaujintos bendrosios sąrankos instrukcijos ir vaizdų alternatyvieji tekstai.
- Pažymėta, kad sugeneruotus vertimus ir vaizdų metaduomenis reikia iš naujo generuoti vykdant darbo eigą;
  išversti failai nepakeisti.

## [2026-11-03] — Perėjimas nuo nebepalaikomo „Azure AI Inference SDK“

### Pakeista

- Beta versijos `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK nebepalaikomas nuo
  [2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  „Microsoft Foundry Models“ pavyzdžiuose 04, 06, 07, 08, 11 ir 21 pamokose (`githubmodels-*` ir
  `js-githubmodels`) dabar naudojamas stabilus `openai` SDK su „Foundry“ `/openai/v1/` galiniu punktu:
  `client.responses.create()` skirta `gpt-5-mini`, o `client.chat.completions.create()` skirta
  „Llama“ `temperature` demonstracijoms ir 21 pamokos „Llama“ modeliams. 11 pamokos JS įrankių iškvietimo pavyzdyje dabar naudojami
  „Responses API“ `function_call` / `function_call_output` elementai.
- `AZURE_INFERENCE_ENDPOINT` dabar yra „Foundry“ ištekliaus bazinis URL
  (`https://<resource-name>.services.ai.azure.com`, be `/models` priesagos); pavyzdžiuose pridedama `/openai/v1/`.
- Pašalinta `azure-ai-inference` iš `requirements.txt`, `pyproject.toml`, o kūrimo konteinerio
  aplinkos ir `@azure-rest/ai-inference` / `@azure/core-auth` iš šakninių ir
  `js-githubmodels` `package.json` failų. Python versijos minimumas padidintas iki `openai` „Responses API“ `>=1.66.0` („Responses API“).

## [2026-07-16] — Turinio tikrinimas ir 09 pamokos vaizdų ištekliai

### Pakeista

- **10 pamokoje (mažo kodo DI programos):** atnaujintos dvi nebeveikiančios `docs.microsoft.com/powerapps/...` „Dataverse“
  nuorodos į šiuo metu galiojančias ir `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (patikrintas veikiančias).
- **17 pamokoje (DI agentai):** atnaujintas pasenęs modelio pavyzdys (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) ir vietos rezervavimo diegimo pavadinimas „Agent Framework“ pavyzdyje
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Šaknyje `README.md`:** pridėtas trūkstamas `?WT.mc_id=academic-105485-koreyst` stebėjimo ID prie
  *„Microsoft for Startups“* nuorodos.
- **09 pamokos vaizdų ištekliai** iš naujo sugeneruoti naudojant `gpt-image` modelį: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, o
  `images/startup.png` (redagavimo pavyzdžio pradinis/ir galutinis vaizdai sukurti atlikus tikrą
  `client.images.edit` iškvietimą su sugeneruota kauke).

### Patikrinta

- Peržiūrėti 01, 03, 05, 12, 14 ir 16 pamokų README failai — visi atnaujinti (teisingais „Microsoft Foundry“
  pavadinimais ir nuorodomis); pakeitimų nereikia.
- Atliktas visų 41 saugykloje esančių Markdown failų išsamus tikrinimas (išskyrus vertimus) ieškant
  pasenusių dokumentacijos kelių, `/en-us/` „Microsoft“ lokalizacijų, pasenusių produktų/modelių pavadinimų, trūkstamų stebėjimo
  ID ir neveikiančių santykinių nuorodų/į vaizdus. Tik vienas *„Microsoft for Startups“* stebėjimo ID trūkumas buvo
  taisytinas; visi kiti įspėjimai patvirtinti kaip klaidingi teigiami rezultatai (automatiškai sugeneruotos vertimų nuorodos,
  komentuoti vietos rezervavimo elementai ir trečiųjų šalių `/en/` struktūriniai URL).

## [2026-07-15] — 09 pamoka (Vaizdų programos) Perrašymas, skirtas GPT Image modeliams

### Pakeista

- **Perrašyta 09 pamoka „Vaizdų generavimo programų kūrimas"** pritaikant ją dabartinei **`gpt-image`**
  modelių šeimai (numatytieji **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` taip pat visuotinai prieinami), pakeičiant
  pasenusį DALL·E 2/ir 3 turinį. Pagrindiniai pataisymai:
  - `gpt-image` modeliai grąžina vaizdą kaip **base64 (`b64_json`)**, Atnaujinti visi pavyzdžiai, kad vietoj vaizdo atsisiuntimo būtų naudojamas
    `base64.b64decode(...)` o ne būtų atsisiunčiamas `url` su `requests`.
  - Vaizdų API versija padidinta iki `2025-04-01-preview`.
  - Pašalintas išgalvotas skyrius apie „temperatūrą“ (vaizdų modeliai nepriima `temperature`) ir
    tik DALL·E-2 skirtą vaizdų **variantų** turinys pakeistas **vaizdų redagavimo** (kaukės/ir vaizdų užpildymo) skyriumi.
  - Atnaujinti `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, abu
    užduočių sąsiuviniai (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)ir .NET `.dib` užrašinė.

### Pašalinta

- Pašalinti pasenę `python/aoai-app-variation.py` ir `python/oai-app-variation.py` pavyzdžiai
  (`images.create_variation` skirti tik DALL·E-2 ir nepalaikomi `gpt-image`).
- Pašalinti 4 nebenaudojami vaizdų ištekliai, susieti su pašalintu temperatūros palyginimo skyriumi
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Pašalinta nereikalinga `requests` priklausomybė iš pamokos Python pavyzdžių ir reikalavimų failo.

### Patikrinta

- Atliktas `aoai-app.py` galinis patikrinimas su įdiegtu `gpt-image-1.5` modeliu ir patvirtinta, kad base64
  dekodavimo/ir išsaugojimo eiga sukuria PNG failą. Patvirtinta, kad užrašinės yra galiojantis JSON.

## [2026-07-14] — Numatytųjų modelių atnaujinimas ir rekomendacijos dėl samprotavimo modelių

### Pakeista

- **Numatytasis pokalbių modelis `gpt-4o-mini` → `gpt-5-mini`** visuose vykdomuose mokymo programos pavyzdžiuose,
  dokumentacijoje ir konfigūracijoje. Pakeitimą lėmė modelių gyvavimo ciklo būsena: „Microsoft Foundry“ platformoje
  `gpt-4o-mini` (nebebus naudojamas nuo 2026-10-01) ir visa `gpt-4.1` šeima (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, nebebus naudojama nuo 2026-10-14) yra **nebenaudojama**, o **GPT-5 šeima
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) yra visuotinai prieinama** (nebebus naudojama nuo 2027-02-06). Atnaujinta:
  - `.env.copy`, `00-course-setup/03-providers.md` (rekomenduojamas diegimas ir `az cognitiveservices`
    diegimo komandos), taip pat 04, 06, 07 ir 15 pamokų README failai.
  - 06 pamokos Python pavyzdžiai (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) ir 08 pamokos scenarijai.
  - TypeScript / 06, 07 ir 11 pamokų JavaScript pavyzdžiai bei `.dib` .NET užrašinės, skirtos
    06 ir 07 pamokoms.
  - 04, 06, 07 ir 11 pamokų užduočių sąsiuviniai (kodo langeliai), taip pat `shared/python/api_utils.py`
    docstring pavyzdžiai.
- **Rekomendacijos dėl samprotavimo modelių parametrų (naujasis).** `gpt-5-mini` yra *samprotavimo* modelis: jis **nepalaiko**
  ir naudoja `temperature`/`top_p`, o ne `max_completion_tokens` (pokalbių užbaigimus) /
  `max_output_tokens` („Responses API“) vietoj `max_tokens`. Todėl:
  - Pašalinta `temperature`/`top_p`/`max_tokens` iš pavyzdžių, kuriuose dabar numatytasis yra `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, taip pat iš 15 pamokos RAG README failo).
  - Pridėta **"Samprotavimo modeliai nenaudoja `temperature`"** pastaba 06 pamokoje, kurioje paaiškinama, kad
    samprotavimo modeliai valdomi naudojant **užklausų inžineriją ir samprotavimo valdiklius** o ne
    atrankos parametrus, o `temperature`/`top_p` ir toliau tinka ne samprotavimo modeliams
    (GPT-4.x, „Mistral“, „Llama“, „Phi“ ir atviriesiems modeliams).
- **`gpt-5-mini` nenaudojamas tiksliojo derinimo mokymo programoje (18 pamokoje).** GPT-5 palaiko tik
  pastiprinamąjį tikslųjį derinimą (RFT); 18 pamokos prižiūrimo tiksliojo derinimo (SFT) paaiškinime paliekamas
  `gpt-4.1-mini`, kuris palaiko SFT/ir DPO.
- **Temperatūros demonstracijoms naudojamas „Llama“ modelis.** Kad būtų galima ir toliau mokyti apie `temperature` (kuriuos samprotavimo modelius
  atmeta), naudojamas `Llama-3.3-70B-Instruct` modelis per „Foundry Models“ galinį punktą. Pridėtas naujas
  `AZURE_INFERENCE_CHAT_MODEL` kintamasis, skirtas `.env.copy`; 04 pamokos/06 `githubmodels` užrašinės ir
  jo `06` `js-githubmodels` pavyzdys nuskaito jį (naudodamas atsarginę reikšmę `Llama-3.3-70B-Instruct`) ir išlaiko savo
  `temperature`/`top_p`/`max_tokens` demonstracijas.
- **JS / atnaujinti .NET pavyzdžiai, skirti GPT-5.** Pašalinta `temperature`/`top_p`/`max_tokens` iš GPT-5
  pavyzdžių (`06` `recipe-app` TypeScript ir `06` `.dib` .NET pavyzdžių — taip pat padidinama `MaxOutputTokenCount`
  kad samprotavimo išvestis nebūtų sutrumpinta). `06` `js-githubmodels` pavyzdyje dabar naudojama „Llama“, kad būtų išlaikyta jos
  temperatūros demonstracija. „ `.dib` pastaboje nurodoma, kad `Azure.AI.Inference` ir „Llama“ modelis yra būdas
  pademonstruoti `Temperature` sistemoje .NET.
- Palikta `gpt-4o-mini` / `gpt-5-mini` ten, kur informacija tebėra teisinga: `tiktoken` žetonų kodavimo
  nuorodos, modelių katalogo prieinamumo sąrašai ir 02 pamokos kalbos modeliai (`gpt-4o-transcribe`).
- 20 pamokos („Mistral“) ir 21 pamokos („Meta“) pavyzdžiuose palikti `temperature`/`max_tokens` nes jie skirti
  „Mistral“/ir „Llama“ modeliams, kurie palaiko šiuos parametrus.

## [2026-07-06] — Turinio modernizavimo atnaujinimas

Plataus masto atnaujinimai, kad 2026 m. mokymo programa būtų tiksli: šiuolaikinės API, dabartiniai produktų ir
modelių pavadinimai, atnaujintos rekomendacijos dėl tiekėjų ir nauji kūrėjų darbo eigos įrankiai.

### Pridėta

- **„Microsoft Agent Framework“** skyrius 17 pamokoje, `17-ai-agents` apimantis pavienius pokalbių agentus,
  įrankius,/funkcijų iškvietimą, „Azure OpenAI“ ir („Microsoft Foundry“) konfigūraciją bei kelių agentų
  darbo eigos orkestravimą (`SequentialBuilder` / `ConcurrentBuilder`).
- **„Foundry Local“** aprašytas kaip autonominis / vietinio įrenginio tiekėjas (šalia „Ollama“) 26 pamokoje
  `00-course-setup/03-providers.md` ir pamokoje `19-slm`.
- **Nuolatinės integracijos darbo eigos**:
  - `.github/workflows/code-quality.yml` — „Ruff“ ir „Black“ (privalomai taikomi prižiūrimam `shared/`
    moduliui, o likusiai mokymo programos daliai pateikiamos rekomendacijos), taip pat taikomas rekomendacinis ESLint tikrinimas ir pytest užduotis.
  - `.github/workflows/security.yml` — „CodeQL“ analizė (Python ir JavaScript/TypeScript) bei
    priklausomybių peržiūra kuriant ištraukimo užklausas.
- **Testų rinkinys** naudojant `tests/` — 41 pytest testas, apimantis bendro naudojimo paslaugų modulį.
- **„Azure OpenAI“ → „Responses API“ migravimo įgūdis** naudojamas
  `.github/skills/azure-openai-to-responses/` API migracijai valdyti.

### Pakeista

- **„Chat Completions API“ → „Responses API“** visuose Python ir TypeScript pokalbių pavyzdžiuose
  (`client.responses.create(...)` → `response.output_text`), įskaitant 04, 06, 07, 11,
  15 ir 18 pamokas bei jų README failus.
- **GitHub Models → Microsoft Foundry Models** visame tekste, nuorodose ir pavyzdžiuose. GitHub Models
  bus nutraukta 2026 m. liepos pabaigoje; pavyzdžiai dabar nukreipia į Microsoft Foundry modelių katalogą ir naudoja
  atitinkamus `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` aplinkos kintamuosius.
- **`.env.copy`, `AGENTS.md`, o teikėjo dokumentacija** atnaujinta atsižvelgiant į tai, kad Azure OpenAI dabar yra
  Microsoft Foundry dalis, o numatytoji API versija pakelta iki `2024-10-21`.
- **TypeScript pavyzdžiai** (06, 07, 08 ir 11 pamokose) perkelti nuo nebenaudojamo `@azure/openai`
  beta versijos SDK prie `openai` paketo (pokalbių programos naudoja Responses API; paieškos programa naudoja
  įterpinių klientą).
- **..NET užrašinės** (`dotnet/*.dib`) suvienodintos ir naudoja `Azure.AI.OpenAI` **2.1.0**: 06 ir 07 pamokose
  naudojama `ChatClient` API, 08 pamokoje naudojama `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), o
  09 pamokoje naudojama `ImageClient` (`GenerateImage`) su `gpt-image-1`, pakeičiant senąją
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` iš `1.0.0-beta.9`.
- **Produktų pavadinimų atnaujinimas**: "Azure AI Studio“ / „Azure AI Foundry“ → **Microsoft Foundry**
  (14, 16 ir 17 pamokose) ir „Bing“ → **Microsoft Copilot** (12 pamokoje), kai šie pavadinimai reiškė
  dabartinius produktus.
- **DevContainer** (`.devcontainer/`) dabar pateikiami Pylance, Black, Ruff, ESLint, Prettier ir Copilot
  plėtiniai, įjungiamas formatavimas išsaugant ir įdiegiami `ruff`, `black`, `mypy`, ir `pytest` taip CI
  patikras galima atkartoti vietoje.
- **Vaizdų generavimas** (09 pamokoje) rekomenduojamas `gpt-image-1` Azure aplinkai (Azure kataloge nebėra
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** atnaujinta, kad atspindėtų užbaigtus darbus (API perkėlimas, CI,
  DevContainer ir testai) bei dabartiniai faktai (vertimus automatiškai parengia Azure Co-op Translator; Assistants API pakeitė Responses API
  o Assistants API pakeitė Responses API).

### Pataisymai

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` dabar grąžina
  tuščią eilutę, kai įvestį sudaro vien tarpai, užuot pateikusi klaidą „per trumpa“ (kaip ir
  `None` atveju). Tai aptikta ir padengta nauju testų rinkiniu.
- **09 pamokos vaizdų pavyzdžiai** — ištaisytos tikros klaidos: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ir kintamasis, kuris užgožė `openai` modulį.
- **15 pamokos RAG užrašinė** — pataisyta kliento sąranka, pašalintas nebeprieinamas `DataFrame.append`
  pakeistas į `pd.concat`, o pasenusio SDK naudojimas atnaujintas.
- Nebenaudojami / panaikintų modelių pavadinimai (`gpt-3.5-turbo`, `gpt-35-turbo`) pakeisti `gpt-4o-mini`
  aktyviuose pavyzdžiuose; istoriniai 18 pamokos tikslinimo rezultatai išsaugoti ir pažymėti
  užuot juos perrašius.

### Pasenusios / pastabos

- **Microsoft Foundry Models pavyzdžiai** kurie naudoja `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) ir `githubmodels-*` pavyzdžiai bei 19, 20 `js-githubmodels` ir 21 pamokos — vis dar naudoja Model Inference API, kuris
  ne **palaiko Responses API. Šie pavyzdžiai** sąmoningai palikti naudoti šį SDK.
  sąmoningai palikti naudoti šį SDK.
- `AzureOpenAI()` sąmoningai paliekamas, kai vis dar tinkamas (įterpiniams ir vaizdų generavimui),
  nes šios darbo eigos nėra Responses API perkėlimo dalis.
- `text-embedding-ada-002` nuorodos paliekamos, jei nuo jų priklauso iš anksto apskaičiuotų įterpinių indeksas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->