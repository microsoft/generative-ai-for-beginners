# Pokyčių žurnalas

Visi svarbūs Generatyvinio dirbtinio intelekto pradedantiesiems mokymo plano pakeitimai yra dokumentuoti šiame faile.

Formatas pagrįstas [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Kadangi tai yra
mokymo programa, o ne versijuojama programinės įrangos paketas, įrašai grupuojami pagal datą.

## [2026-12-04] — Atnaujintas 17 pamokos agentų kūrimas

### Pakeista

- Microsoft Agent Framework tapo pagrindine 17 pamokos sistema, pakeičiant senąsias
  vykdymo ir mokslinių tyrimų projekto pamokas Foundry modeliais, valdomu agentų
  gyvavimo ciklu, įrankių leidimais, stebėjimo galimybėmis ir mokymo pradžios darbo eiga.
- Pridėti užfiksuoti Python 3.11+ pavyzdžiai ir .NET atitikmuo naudojant Entra ID, tipizuotus įrankius
  ir išsaugotas sesijas; atnaujintos bendros parengimo gairės ir paveikslėlių alternatyvusis tekstas.
- Pažymėtos sugeneruotos vertimai ir paveikslėlių metaduomenys darbo eigos atnaujinimui;
  išversti failai lieka nepakeisti.

## [2026-11-03] — Pereiti nuo pasenusių Azure AI Inference SDK

### Pakeista

- Beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK buvo
  [nutraukta 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  „Microsoft Foundry Models“ pavyzdžiai pamokose 04, 06, 07, 08, 11 ir 21 (`githubmodels-*` ir
  `js-githubmodels`) dabar naudoja stabilų `openai` SDK su Foundry `/openai/v1/` taško adresu:
  `client.responses.create()` skirtas `gpt-5-mini`, o `client.chat.completions.create()` skirta
  Llama `temperature` demonstracijoms ir 21 pamokos Llama modeliams. 11 pamokos JS įrankių kvietimo pavyzdys dabar naudoja
  Responses API `function_call` / `function_call_output` elementus.
- `AZURE_INFERENCE_ENDPOINT` dabar yra Foundry išteklių pagrindinis URL
  (`https://<resource-name>.services.ai.azure.com`, be `/models` priesagos); pavyzdžiai prideda `/openai/v1/`.
- Pašalintas `azure-ai-inference` iš `requirements.txt`, `pyproject.toml` ir kūrimo konteinerio  
  aplinkos, bei `@azure-rest/ai-inference` / `@azure/core-auth` iš šaknies ir  
  `js-githubmodels` `package.json` failų. Paketų Python `openai` riba pakelta iki `>=1.66.0` (Atsakymų API).  

## [2026-07-16] — Turinys Patikra + 9-ojo Pamokos Vaizdo Elementai

### Pakeista

- **10 pamoka (mažo kodo AI programos):** atnaujintos dvi pasenusios `docs.microsoft.com/powerapps/...` Dataverse
  nuorodos į dabartinį `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (tiesiogiai patikrintos).
- **17 pamoka (AI agentai):** modernizuotas pasenęs modelio pavyzdys (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) ir laikinosios diegimo vardas Agentų rėmelyje
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Šakninis `README.md`:** pridėtas trūkstamas `?WT.mc_id=academic-105485-koreyst` sekimo ID prie
  *Microsoft for Startups* nuorodos.
- **9 pamokos vaizdų failai** atnaujinti naudojant `gpt-image` modelį: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, ir
  `images/startup.png` (redagavimo pavyzdžio prieš/po pora sukurta realaus
  `client.images.edit` skambučio metu su sugeneruota kauke).

### Patikrinta

- Patikrinti 01, 03, 05, 12, 14 ir 16 pamokų README failai — visi dabartiniai (teisingi Microsoft Foundry
  pavadinimai ir nuorodos); pakeitimų nereikia.
- Atlikta pilna markdown validacija visuose 41 repozitorijos markdown failuose (išskyrus vertimus) dėl
  pasenusių dokumentų kelių, `/en-us/` Microsoft lokalizacijų, pasenusių produktų/modelių pavadinimų, trūkstamų sekimo
  ID ir sulaužytų reliatyvių nuorodų/vaizdų. Vienintelė veiksmų reikalaujanti problema buvo *Microsoft for Startups* sekimo ID
  spraga; visi kiti ženklai buvo patvirtinti kaip klaidingi (automatiškai sugeneruotos vertimo nuorodos,
  komentarų vietos, ir trečiųjų šalių `/en/` struktūriniai URL).

## [2026-07-15] — 9 pamoka (vaizdų taikymas) Perrašymas GPT vaizdų modeliams

### Pakeista

- **Perrašyta 9 pamoka „Vaizdų generavimo programų kūrimas“** pagal dabartinę **`gpt-image`**
  modelių šeimą (numatytasis **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` taip pat GA), pakeičiant
  pasenusį DALL·E 2/3 turinį. Pagrindiniai pataisymai:
  - `gpt-image` modeliai grąžina vaizdą kaip **base64 (`b64_json`)**, ne kaip URL. Atnaujinti visi pavyzdžiai
    naudoti `base64.b64decode(...)` vietoje atsisiuntimo `url` su `requests`.
  - Atliktas vaizdų API versijos pakėlimas iki `2025-04-01-preview`.
  - Pakeista sukurta „temperatūros“ dalis (vaizdų modeliai nepriima `temperature`) ir
    DALL·E-2 vieninteliams vaizdo **variacijoms** skirta dalis į **vaizdų redagavimo** (kaukei/užpildymui) skyrių.
  - Atnaujinti `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, tiek
    užduočių užrašų knygelės (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), ir .NET `.dib` užrašų knygelė.

### Ištrinta

- Pašalinti pasenę `python/aoai-app-variation.py` ir `python/oai-app-variation.py` pavyzdžiai
  (`images.create_variation` yra DALL·E-2 tik ir nepalaikomas `gpt-image`).
- Pašalinti 4 atskiri vaizdų failai, susieti su pašalinta temperatūros palyginimo dalimi
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Pašalinta nereikalinga `requests` priklausomybė iš pamokos Python pavyzdžių ir reikalavimų.

### Patikrinta

- Vykdytas `aoai-app.py` end-to-end testas su paskelbtu `gpt-image-1.5` modeliu ir patvirtinta, kad base64
  dekodavimo / saugojimo srautas generuoja PNG failus. Užrašų knygelės patvirtintos kaip galiojančios JSON.

## [2026-07-14] — Numatytasis modelio atnaujinimas + logikos modelio gairės

### Pakeista

- **Numatytasis pokalbių modelis `gpt-4o-mini` → `gpt-5-mini`** visose vykdomose pavyzdinėse medžiagose,
  dokumentacijoje ir konfigūracijoje. Tai buvo įtakoje modelio gyvavimo ciklo statusas: Microsoft Foundry,
  `gpt-4o-mini` (baigs galioti 2026-10-01) ir visa `gpt-4.1` šeima (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, baigs galioti 2026-10-14) yra **nutraukiami**, tuo tarpu **GPT-5 šeima
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) yra plačiai prieinama** (baigs galioti 2027-02-06). Atnaujinta:
  - `.env.copy`, `00-course-setup/03-providers.md` (rekomenduojamas diegimas ir `az cognitiveservices`
    diegimo komandos), ir README failai pamokoms 04, 06, 07 ir 15.
  - Python pavyzdžiai pamokoje 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) ir pamokos 08 skriptai.
  - TypeScript / JavaScript pavyzdžiai pamokose 06, 07 ir 11 bei `.dib` .NET užrašų knygelės
    pamokos 06 ir 07.
  - Užduočių užrašų knygelės pamokose 04, 06, 07 ir 11 (kodo langeliai), plius `shared/python/api_utils.py`
    dokumentacijos pavyzdžiai.
- **Vadovavimas logikos modelio parametrams (nauja).** `gpt-5-mini` yra *logikos* modelis: jis **ne**
  palaiko `temperature`/`top_p`, ir naudoja `max_completion_tokens` (pokalbių užbaigimai) /
  `max_output_tokens` (Atsakymų API) vietoje `max_tokens`. Atitinkamai:
  - Pašalinta `temperature`/`top_p`/`max_tokens` iš pavyzdžių, kurie dabar naudoja `gpt-5-mini` pagal nutylėjimą
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, pamoka 15 RAG README).
  - Pridėta **"Logikos modeliai nenaudoja `temperature`"** pastaba pamokoje 06, aiškinanti, kad
    logikos modeliai valdomi **prompt inžinerijos + logikos kontrolės** būdu, o ne
    atrankos reguliatoriais, tuo tarpu `temperature`/`top_p` lieka galiojantys nelogikos modeliuose
    (GPT-4.x, Mistral, Llama, Phi, atviri modeliai).
- **`gpt-5-mini` nenaudojamas tikslinimo mokymui (pamoka 18).** GPT-5 palaiko tik
  sustiprinto mokymo tikslinimą (RFT); pamokos 18 prižiūrimo mokymo (SFT) eiga paliekama
  `gpt-4.1-mini`, kuris palaiko SFT/DPO.
- **Temperatūros demonstracijose naudojamas Llama modelis.** Kad išlaikytume mokymą `temperature` (kuris yra samprotavimo modelis
  atmesti), naudojamas `Llama-3.3-70B-Instruct` modelis per Foundry Models galinį tašką. Pridėta nauja
  `AZURE_INFERENCE_CHAT_MODEL` kintamasis `.env.copy`; pamokos 04/06 `githubmodels` užrašų knygelės ir
  abu `06` `js-githubmodels` pavyzdžiai perskaityti (atsargiai grįžtant prie `Llama-3.3-70B-Instruct`) ir palaikyti jų
  `temperature`/`top_p`/`max_tokens` demonstracijas.
- **JS / .NET pavyzdžiai atnaujinti GPT-5.** Pašalinta `temperature`/`top_p`/`max_tokens` iš GPT-5
  pavyzdžių (`06` `recipe-app` TypeScript, `06` `.dib` .NET - kas taip pat kelia `MaxOutputTokenCount`
  kad samprotavimo rezultatas nebūtų sutrumpintas). `06` `js-githubmodels` pavyzdys dabar naudoja Llama, kad išlaikytų temperatūros demonstraciją.
  `.dib` pažymi, kad `Azure.AI.Inference` + Llama modelis yra būdas
  parodyti `Temperature` .NET aplinkoje.
- Palikti `gpt-4o-mini` / `gpt-5-mini` vietoje, kur jie išlieka tikslūs: `tiktoken` tokenų kodavimo
  nuorodos, modelių katalogo prieinamumo sąrašai bei 02 pamokos kalbos modeliai (`gpt-4o-transcribe`).
- 20 (Mistral) ir 21 (Meta) pamokų pavyzdžiai išlaiko `temperature`/`max_tokens`, nes jie taikomi
  Mistral/Llama modeliams, kurie palaiko šiuos parametrus.

## [2026-07-06] — Turinys Modernizavimo Atnaujinimas

Plačiai atnaujintas turinys, kad mokymo programa būtų tiksli 2026 metams: modernios API, dabartiniai produktų ir
modelių pavadinimai, atnaujintos tiekėjų gairės ir nauji įrankiai kūrėjų patirčiai.

### Pridėta

- **Microsoft Agent Framework** skyrius pamokoje `17-ai-agents` apimantis pavienius pokalbių agentus,
  įrankius/funkcijų kvietimus, Azure OpenAI (Microsoft Foundry) konfigūraciją ir daugelio agentų
  darbo srautų koordinavimą (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** dokumentuota kaip neprisijungus / įrenginyje veikianti paslauga (kartu su Ollama) 
  `00-course-setup/03-providers.md` ir pamokoje `19-slm`.
- **Nuolatinės integracijos darbo eiga**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (įtvirtinta prižiūrimą `shared/`
    modulyje, rekomendacinis žingsnis likusioje mokymo programoje), ESLint patarimas ir pytest užduotis.
  - `.github/workflows/security.yml` — CodeQL analizė (Python + JavaScript/TypeScript) ir
    priklausomybių peržiūra įtraukiamuosiuose prašymuose.
- **Testų komplektas** po `tests/` — 41 pytest testas, apimantis bendrą paslaugų modulį.
- **Azure OpenAI → Responses API migracijos įgūdis** po
  `.github/skills/azure-openai-to-responses/`, naudojamas API migracijos gairėms.

### Pakeitimai

- **Chat Completions API → Responses API** visuose Python ir TypeScript pokalbių pavyzdžiuose
  (`client.responses.create(...)` → `response.output_text`), įskaitant pamokas 04, 06, 07, 11,
  15 ir 18, taip pat jų README failus.
- **GitHub modeliui → Microsoft Foundry modeliams** visame tekste, nuorodose ir pavyzdžiuose. GitHub modeliai
  bus nutraukti 2026 m. liepos pabaigoje; pavyzdžiai dabar nukreipia į Microsoft Foundry modelių katalogą ir naudoja
  `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` aplinkos kintamuosius.
- **`.env.copy`, `AGENTS.md` ir paslaugų tiekėjų dokumentacija** atnaujinta, kad atspindėtų, jog Azure OpenAI dabar yra dalis
  iš Microsoft Foundry, o numatytoji API versija pakelta iki `2024-10-21`.
- **TypeScript pavyzdžiai** (pamokos 06, 07, 08, 11) perkelti nuo pasenusių `@azure/openai`
  beta SDK į `openai` paketą (pokalbių programėlės naudoja Responses API; paieškos programėlė naudoja
  embeddings klientą).
- **.NET bloknotai** (`dotnet/*.dib`) standartizuoti pagal `Azure.AI.OpenAI` **2.1.0**: pamokos 06 ir 07
  naudokite `ChatClient` API, 08 pamoka naudoja `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), o
  09 pamoka naudoja `ImageClient` (`GenerateImage`) su `gpt-image-1`, pakeisdama senąją
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` iš `1.0.0-beta.9`.
- **Produkto pavadinimo modernizavimas**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (14, 16, 17 pamokos) ir "Bing" → **Microsoft Copilot** (12 pamoka), kur tai nurodė
  esamus produktus.
- **DevContainer** (`.devcontainer/`) dabar įdiegia Pylance, Black, Ruff, ESLint, Prettier ir Copilot
  plėtinius, įjungia formatavimą įrašant ir įdiegia `ruff`, `black`, `mypy` ir `pytest`, kad CI
  patikrinimai būtų atkuriami lokaliai.
- **Vaizdų generavimas** (9 pamoka) rekomenduoja `gpt-image-1` Azure (Azure katalogas nutraukė
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** atnaujinta atsižvelgiant į atliktus darbus (API migracija, CI,
  DevContainer, testai) ir dabartines aplinkybes (vertimai kuriami automatiškai Azure Co-op Translator; Assistants API pakeitė Responses API).
  

### Sutvarkyta

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` dabar grąžina
  tuščią eilutę vien tik tarpus turinčiam įvesties tekstui vietoje „per trumpas“ klaidos (atitinka
  `None` atvejį). Rasta ir padengta nauju testų rinkiniu.
- **09 pamokos paveikslėlių pavyzdžiai** — ištaisyti tikri klaidų atvejai: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ir kintamasis, kuris dengė modulį `openai`.
- **15 pamokos RAG užrašinė** — pataisytas kliento nustatymas, pašalintas šalinimas `DataFrame.append`
  pakeistas į `pd.concat`, ir modernizuotas senstelėjęs SDK naudojimas.
- Nebenaudojami / pasitraukę modelių pavadinimai (`gpt-3.5-turbo`, `gpt-35-turbo`) pakeisti į `gpt-4o-mini`
  aktyviuose pavyzdžiuose; istoriniai patobulinti išvestys pamokoje 18 buvo išsaugotos ir pažymėtos
  vietoje perrašymo.

### Pasenę / Pastabos

- **„Microsoft Foundry Models“ pavyzdžiai**, kurie naudoja `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` ir `js-githubmodels` pavyzdžiai ir 19, 20,
  ir 21 pamokos — lieka Model Inference API, kuris **ne** palaiko Responses API. Tai yra
  tyčia palikta tame SDK.
- `AzureOpenAI()` yra tyčia išlaikytas ten, kur vis dar tinkamas (embeddingai ir vaizdų generavimas),
  nes šie darbo procesai nėra Responses API migracijos dalis.
- `text-embedding-ada-002` nuorodos išlaikomos, kai nuo jų priklauso iš anksto apskaičiuotas embeddingų indeksas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->