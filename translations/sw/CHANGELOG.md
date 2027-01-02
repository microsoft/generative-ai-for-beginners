# Rekodi ya mabadiliko

Mabadiliko yote muhimu katika mtaala wa Generative AI for Beginners yameandikwa kwenye faili hili.

Muundo huu unatokana na [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Kwa kuwa huu ni
mtaala wa kujifunza badala ya kifurushi cha programu chenye matoleo, maingizo yamepangwa kwa tarehe.

## [2026-12-04] — Sasisho la uundaji wa mawakala katika Somo la 17

### Yaliyobadilishwa

- Microsoft Agent Framework imefanywa mfumo mkuu wa Somo la 17, na kuchukua nafasi ya mafunzo ya zamani ya
  executor na miradi ya utafiti kwa Foundry Models, mizunguko ya maisha ya mawakala inayosimamiwa,
  ruhusa za zana, uangalizi na mtiririko wa kazi wa kampuni changa ya elimu.
- Imeongeza sampuli za Python 3.11+ zilizobandikwa na toleo sawia la .NET linalotumia Entra ID, zana zenye aina
  na vipindi vilivyohifadhiwa; imesasisha mwongozo wa usanidi wa pamoja na maandishi mbadala ya picha.
- Imetia alama tafsiri zilizozalishwa na metadata ya picha ili mtiririko wa kazi uzalishwe upya;
  faili zilizotafsiriwa hazijabadilishwa.

## [2026-11-03] — Kuhama kutoka Azure AI Inference SDK iliyoondolewa

### Yaliyobadilishwa

- Toleo la beta la `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK lilikuwa
  [limeondolewa mnamo 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Sampuli za Microsoft Foundry Models katika masomo ya 04, 06, 07, 08, 11 na 21 (`githubmodels-*` na
  `js-githubmodels`) sasa zinatumia toleo thabiti la `openai` SDK kwenye `/openai/v1/` endpoint ya Foundry:
  `client.responses.create()` kwa `gpt-5-mini`, na `client.chat.completions.create()` kwa
  Llama `temperature` maonyesho na miundo ya Llama ya Somo la 21. Sampuli ya JS ya Somo la 11 ya kuita zana sasa inatumia
  Responses API `function_call` / `function_call_output` vipengee.
- `AZURE_INFERENCE_ENDPOINT` sasa ni URL ya msingi ya rasilimali ya Foundry
  (`https://<resource-name>.services.ai.azure.com`, bila `/models` kiambishi tamati); sampuli zinaongeza `/openai/v1/`.
- Imeondoa `azure-ai-inference` kutoka kwa `requirements.txt`, `pyproject.toml`, na kontena la usanidi wa msanidi
  mazingira, na `@azure-rest/ai-inference` / `@azure/core-auth` kutoka kwa faili za msingi na
  `js-githubmodels` `package.json` . Imepandisha kiwango cha chini cha Python `openai` hadi `>=1.66.0` (Responses API).

## [2026-07-16] — Uthibitishaji wa maudhui + Rasilimali za picha za Somo la 09

### Yaliyobadilishwa

- **Somo la 10 (programu za AI zisizohitaji msimbo mwingi):** limesasisha viungo viwili vilivyoondolewa vya `docs.microsoft.com/powerapps/...` Dataverse
  na kuweka viungo vya sasa vilivyothibitishwa na `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (kufanya kazi moja kwa moja.).
- **Somo la 17 (mawakala wa AI):** limeboresha mfano wa zamani wa modeli (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) na jina la muda la deployment katika sampuli ya Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Mizizi `README.md`:** imeongeza kitambulisho cha ufuatiliaji kilichokosekana kwenye `?WT.mc_id=academic-105485-koreyst` kiungo cha
  *Microsoft for Startups* .
- **Rasilimali za picha za Somo la 09** zimezalishwa upya kwa kutumia `gpt-image` modeli: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, na
  `images/startup.png` (mfano wa uhariri wa kabla/na baada ya picha umetengenezwa kupitia
  `client.images.edit` mwito halisi wenye mask iliyozalishwa).

### Imethibitishwa

- Imekagua README za masomo ya 01, 03, 05, 12, 14 na 16 — zote ziko (sasa na zina majina na viungo sahihi vya Microsoft Foundry
  na viungo); hakuna mabadiliko yaliyohitajika.
- Imeendesha uthibitishaji kamili wa Markdown kwenye faili zote 41 za Markdown zilizomo kwenye repo (bila kujumuisha tafsiri) ili kutafuta
  njia za nyaraka zilizopitwa na wakati, `/en-us/` lugha za Microsoft, majina ya bidhaa na/modeli zilizopitwa na wakati, vitambulisho vya ufuatiliaji vilivyokosekana
  na viungo vya ndani vilivyoharibika/pamoja na picha. Pengo moja tu *la kitambulisho cha ufuatiliaji cha Microsoft for Startups* lililohitaji kushughulikiwa; alama nyingine zote zilithibitishwa kuwa
  matokeo chanya ya uongo (ya viungo vya tafsiri vilivyozalishwa kiotomatiki,
  vishikilia nafasi vilivyoachwa kwenye maoni, na URL za kimuundo za `/en/` wahusika wengine).

## [2026-07-15] — Somo la 09 (Programu za Picha) Uandishi upya kwa GPT Image Models

### Yaliyobadilishwa

- **Limeandika upya Somo la 09, "Kutengeneza Programu za Uzalishaji wa Picha"** kwa kutumia familia ya sasa ya **`gpt-image`**
  modeli (chaguomsingi **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` pia inapatikana kwa wote), na kuchukua nafasi ya maudhui ya
  DALL·E 2 na/3 yaliyopitwa na wakati. Marekebisho muhimu:
  - `gpt-image` modeli hurejesha picha kama **base64 (`b64_json`)**, si URL. Sampuli zote zimesasishwa ili
    `base64.b64decode(...)` badala ya kupakua `url` kwa kutumia `requests`.
  - Toleo la API ya picha limepandishwa hadi `2025-04-01-preview`.
  - Sehemu ya kubuniwa ya "temperature" imeondolewa (modeli za picha hazitumii `temperature`) na
    picha za DALL·E-2 pekee za **mabadiliko** zimebadilishwa kwa maudhui ya **uhariri wa picha** (mask/na uwekaji wa picha ndani ya picha) .
  - Imesasisha `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, zote mbili
    daftari za kazi za wanafunzi (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), na daftari la .NET `.dib` .

### Imeondoa

- Imefuta za zamani `python/aoai-app-variation.py` na `python/oai-app-variation.py` sampuli
  (`images.create_variation` ni za DALL·E-2 pekee na hazitumiki tena na `gpt-image`).
- Imefuta rasilimali 4 za picha zilizokuwa hazitumiki na zilihusishwa na sehemu ya kulinganisha temperature iliyoondolewa
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Imeondoa `requests` utegemezi usiohitajika kutoka kwa sampuli za Python za somo na mahitaji yake.

### Imethibitisha

- Imeendesha `aoai-app.py` mwisho hadi mwisho dhidi ya modeli iliyowekwa na kuthibitisha kuwa mtiririko wa kusimbua `gpt-image-1.5` base64
  na kuhifadhi hutoa PNG. Daftari zimethibitishwa kuwa JSON halali./Na daftari zimethibitishwa kuwa JSON halali.

## [2026-07-14] — Sasisho la Modeli Chaguomsingi + Mwongozo wa Modeli za Kufikiri

### Yaliyobadilishwa

- **Modeli chaguomsingi ya mazungumzo `gpt-4o-mini` → `gpt-5-mini`** katika sampuli zinazoweza kuendeshwa za mtaala mzima,
  nyaraka na usanidi. Mabadiliko haya yalichochewa na hali ya mzunguko wa maisha ya modeli: kwenye Microsoft Foundry,
  `gpt-4o-mini` (itaondolewa 2026-10-01) na familia nzima ya `gpt-4.1` modeli (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, zitaondolewa 2026-10-14) zina **kuondolewa**, ilhali familia ya **GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) inapatikana kwa wote kwa ujumla** (itaondolewa 2027-02-06). Vilivyosasishwa:
  - `.env.copy`, `00-course-setup/03-providers.md` (deployment inayopendekezwa na `az cognitiveservices`
    amri za deployment), na README za masomo ya 04, 06, 07 na 15.
  - Sampuli za Python katika Somo la 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) na hati za Somo la 08.
  - TypeScript / Sampuli za JavaScript katika masomo ya 06, 07 na 11, pamoja na `.dib` daftari za .NET za
    masomo ya 06 na 07.
  - Daftari za kazi za masomo ya 04, 06, 07 na 11 (seli za msimbo), pamoja na `shared/python/api_utils.py`
    mifano ya docstring.
- **Mwongozo wa vigezo vya modeli za kufikiri (mpya).** `gpt-5-mini` ni modeli ya *kufikiri* : hai **ungi mkono**
  na inatumia `temperature`/`top_p`, na hutumia `max_completion_tokens` (ukamilishaji wa mazungumzo) /
  `max_output_tokens` (Responses API) badala ya `max_tokens`. Kwa hiyo:
  - Imeondoa `temperature`/`top_p`/`max_tokens` kutoka kwa sampuli ambazo sasa hutumia chaguomsingi ya `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, na README ya RAG ya Somo la 15).
  - Imeongeza dokezo la **"Modeli za kufikiri hazitumii `temperature`"** katika Somo la 06, likieleza kuwa
    modeli za kufikiri huelekezwa kwa kutumia **uhandisi wa vidokezo + vidhibiti vya kufikiri** badala ya
    vidhibiti vya uchukuaji sampuli, huku `temperature`/`top_p` vikiendelea kutumika kwa modeli zisizo za kufikiri
    (GPT-4.x, Mistral, Llama, Phi, modeli huria).
- **`gpt-5-mini` haitumiki kwa mafunzo ya fine-tuning (Somo la 18).** GPT-5 inasaidia tu
  fine-tuning ya uimarishaji (RFT); mwongozo wa fine-tuning inayosimamiwa wa Somo la 18 (SFT) unaendelea kutumia
  `gpt-4.1-mini`, inayotumia SFT/DPO.
- **Maonyesho ya Temperature hutumia modeli ya Llama.** Ili kuendelea kufundisha `temperature` (ni modeli zipi za kufikiri
  hukataa), modeli ya `Llama-3.3-70B-Instruct` hutumiwa kupitia endpoint ya Foundry Models. Imeongeza kigezo kipya cha
  `AZURE_INFERENCE_CHAT_MODEL` mazingira kwa `.env.copy`; daftari za Somo la 04/06 `githubmodels` na
  sampuli `06` `js-githubmodels` hukisoma (zikikosa thamani yake na hutumia `Llama-3.3-70B-Instruct`) na kuhifadhi maonyesho yao ya
  `temperature`/`top_p`/`max_tokens` .
- **JS / Sampuli za .NET zimesasishwa kwa GPT-5.** Imeondoa `temperature`/`top_p`/`max_tokens` kutoka kwa sampuli za GPT-5 za
  TypeScript, (`06` `recipe-app` .NET — jambo ambalo pia huongeza `06` `.dib` ili matokeo ya kufikiri yasikatwe `MaxOutputTokenCount`
  .)Sampuli ya `06` `js-githubmodels` sasa hutumia Llama ili ihifadhi maonyesho yake ya
  temperature. Dokezo la `.dib` linaeleza kuwa `Azure.AI.Inference` + modeli ya Llama ndiyo njia ya
  kuonyesha `Temperature` katika .NET.
- Imeacha `gpt-4o-mini` / `gpt-5-mini` mahali pake ambapo bado ni sahihi: `tiktoken` marejeo ya usimbaji wa tokeni
  , orodha za upatikanaji wa katalogi ya modeli, na modeli za matamshi za Somo la 02 (`gpt-4o-transcribe`).
- Sampuli za Somo la 20 za (Mistral) na Somo la 21 za (Meta) zinaendelea kutumia `temperature`/`max_tokens` kwa kuwa zinalenga
  modeli za Mistral/na Llama, zinazotumia vigezo hivyo.

## [2026-07-06] — Uboreshaji wa Kisasa wa Maudhui

Sasisho pana ili kuhakikisha mtaala unaendana na mwaka wa 2026: API za kisasa, majina ya sasa ya bidhaa na
modeli, mwongozo uliosasishwa wa watoa huduma, na zana mpya za uzoefu wa wasanidi programu.

### Vilivyoongezwa

- **Sehemu ya Microsoft Agent Framework** katika somo `17-ai-agents` inayohusu mawakala wa mazungumzo mmoja mmoja,
  zana/uitaji wa vitendaji, Azure OpenAI (na usanidi wa Microsoft Foundry,) pamoja na uratibu wa mtiririko wa kazi wa mawakala wengi
  . (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** imeandikwa kama mtoa huduma wa ndani ya kifaa / asiyetumia intaneti (pamoja na Ollama) katika
  `00-course-setup/03-providers.md` na Somo la `19-slm`.
- **Mitiririko ya kazi ya ujumuishaji endelevu**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (inatekelezwa kwa `shared/`
    moduli inayodumishwa, na ushauri kwa sehemu nyingine ya mtaala), ukaguzi wa ushauri wa ESLint, na kazi ya pytest.
  - `.github/workflows/security.yml` — uchanganuzi wa CodeQL (Python + JavaScript/na) TypeScript
    pamoja na ukaguzi wa vitegemezi kwenye maombi ya pull.
- **Seti ya majaribio** iliyo chini ya `tests/` — majaribio 41 ya pytest yanayohusu moduli ya matumizi ya pamoja.
- **Ujuzi wa kuhamisha Azure OpenAI → Responses API** chini ya
  `.github/skills/azure-openai-to-responses/` uliotumika kuongoza uhamishaji wa API.

### Yaliyobadilishwa

- **Chat Completions API → Responses API** katika sampuli zote za mazungumzo za Python na TypeScript
  (`client.responses.create(...)` → `response.output_text`), ikijumuisha masomo ya 04, 06, 07 na 11,
  15 na 18, pamoja na README zake.
- **GitHub Models → Microsoft Foundry Models** katika maandishi, viungo na mifano yote. GitHub Models
  itaondolewa mwishoni mwa Julai 2026; mifano sasa inaelekeza kwenye katalogi ya modeli za Microsoft Foundry na kutumia
  vigezo vya `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` mazingira.
- **`.env.copy`, `AGENTS.md`, na nyaraka za watoa huduma** zimesasishwa ili kuonyesha kuwa Azure OpenAI sasa ni sehemu
  ya Microsoft Foundry, na toleo chaguomsingi la API limeongezwa hadi `2024-10-21`.
- **Mifano ya TypeScript** (masomo ya 06, 07, 08, 11) imehamishwa kutoka `@azure/openai`
  SDK ya beta hadi kwenye `openai` kifurushi cha (programu za gumzo hutumia Responses API; programu ya utafutaji hutumia
  mteja wa embeddings).
- **.Daftari za .NET** (`dotnet/*.dib`) zimewekwa kwenye kiwango cha `Azure.AI.OpenAI` **2.1.0**: masomo ya 06 na 07
  hutumia `ChatClient` API, somo la 08 hutumia `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), na
  somo la 09 hutumia `ImageClient` (`GenerateImage`) pamoja na `gpt-image-1`, na kuchukua nafasi ya ya zamani
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` kutoka `1.0.0-beta.9`.
- **Usasishaji wa majina ya bidhaa**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (masomo ya 14, 16, 17) na “Bing” → **Microsoft Copilot** (somo la 12), pale ambapo majina hayo yalirejelea
  bidhaa za sasa.
- **DevContainer** (`.devcontainer/`) sasa inajumuisha Pylance, Black, Ruff, ESLint, Prettier na Copilot
  viendelezi, huwasha uumbizaji wakati wa kuhifadhi, na kusakinisha `ruff`, `black`, `mypy`, na `pytest` ili ukaguzi wa CI
  uweze kufanywa tena kwenye kompyuta ya ndani.
- **Uzalishaji wa picha** (somo la 09) linapendekeza `gpt-image-1` kwa Azure (katalogi ya Azure imeondoa
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** imesasishwa ili kuonyesha kazi iliyokamilishwa (uhamishaji wa API, CI,
  DevContainer, majaribio) na taarifa za sasa (tafsiri hutengenezwa kiotomatiki na
  Azure Co-op Translator; Responses API imechukua nafasi ya Assistants API).

### Marekebisho

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` sasa hurejesha
  mfuatano tupu kwa ingizo lenye nafasi tupu pekee badala ya kutoa hitilafu ya “fupi mno” (kulingana na
  `None` hali hiyo). Iligunduliwa na kufunikwa na mkusanyiko mpya wa majaribio.
- **Mifano ya picha ya somo la 09** — ilirekebisha hitilafu halisi: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  na kigezo kilichofunika `openai` moduli.
- **Daftari la RAG la somo la 15** — lilirekebisha usanidi wa mteja, likabadilisha `DataFrame.append`
  iliyoondolewa `pd.concat`na
- Majina ya modeli yaliyoondolewa / na yaliyostaafishwa (`gpt-3.5-turbo`, `gpt-35-turbo`) yamebadilishwa na `gpt-4o-mini`
  katika mifano inayotumika; matokeo ya kihistoria ya urekebishaji maalum wa modeli katika somo la 18 yamehifadhiwa na kuelezewa
  badala ya kuandikwa upya.

### Yaliyoondolewa / Maelezo

- **Mifano ya Microsoft Foundry Models** inayotumia `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` na `js-githubmodels` mifano na masomo ya 19, 20,
  na 21 — bado vinatumia Model Inference API, ambayo **hai** ungi mkono Responses API. Mifano hii
  imeachwa itumie SDK hiyo kimakusudi.
- `AzureOpenAI()` imehifadhiwa kimakusudi pale ambapo bado inafaa (embeddings na utengenezaji wa picha),
  kwa kuwa utendakazi huo si sehemu ya uhamishaji wa Responses API.
- `text-embedding-ada-002` marejeleo yanahifadhiwa pale ambapo faharasa ya embeddings iliyokokotolewa awali inazitegemea.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->