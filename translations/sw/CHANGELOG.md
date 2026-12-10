# Rekodi ya Mabadiliko

Mabadiliko yote muhimu katika mtaala wa Generative AI for Beginners yameandikwa katika faili hili.

Muundo huu umezingatia [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Kwa kuwa huu ni
mtaala wa kujifunza badala ya kifurushi cha programu chenye matoleo, maingizo yamepangwa kulingana na tarehe.

## [2026-12-04] — Kuboresha somo la 17 kuhusu uundaji wa mawakala

### Yaliyobadilishwa

- Tuliifanya Microsoft Agent Framework kuwa mfumo mkuu wa somo la 17, na kuondoa
  mafunzo ya zamani ya executor na mradi wa utafiti ili kutumia Foundry Models,
  mizunguko ya maisha ya mawakala inayosimamiwa, ruhusa za zana, ufuatiliaji na mtiririko wa kazi wa kampuni changa ya elimu.
- Tumeongeza mifano ya Python 3.11+ yenye matoleo yaliyofungwa na mfano sawia wa .NET unaotumia Entra ID, zana zenye aina maalum
  na vipindi vilivyohifadhiwa; pia tumesasisha mwongozo wa usanidi wa pamoja na maandishi mbadala ya picha.
- Tumeashiria tafsiri zilizozalishwa na metadata ya picha ili vitiririko vya kazi vizalishwe upya;
  faili zilizotafsiriwa hazijabadilishwa.

## [2026-11-03] — Kuhama kutoka Azure AI Inference SDK iliyoondolewa

### Yaliyobadilishwa

- Beta ya `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK iliondolewa
  [tarehe 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Mifano ya Microsoft Foundry Models katika masomo ya 04, 06, 07, 08, 11 na 21 (`githubmodels-*` na
  `js-githubmodels`) sasa inatumia `openai` SDK thabiti dhidi ya endpoint ya Foundry: `/openai/v1/` kwa
  `client.responses.create()` , na `gpt-5-mini`kwa `client.chat.completions.create()` maonyesho ya
  Llama `temperature` na miundo ya Llama ya somo la 21. Mfano wa JS wa somo la 11 wa kuita zana sasa unatumia
  Responses API `function_call` / `function_call_output` items.
- `AZURE_INFERENCE_ENDPOINT` sasa ni URL ya msingi ya rasilimali ya Foundry
  (`https://<resource-name>.services.ai.azure.com`, bila `/models` kiambishi tamati); mifano inaongeza `/openai/v1/`.
- Tuliondoa `azure-ai-inference` kutoka `requirements.txt`, `pyproject.toml`, na mazingira ya dev container
  mazingira, na `@azure-rest/ai-inference` / `@azure/core-auth` kutoka kwenye faili za msingi na
  `js-githubmodels` `package.json` Tuliinua kiwango cha chini cha Python `openai` hadi `>=1.66.0` (Responses API).

## [2026-07-16] — Uthibitishaji wa Maudhui + Vipengee vya Picha vya Somo la 09

### Yaliyobadilishwa

- **Somo la 10 (programu za AI zisizohitaji msimbo mwingi):** lilisasisha viungo viwili vilivyoondolewa vya `docs.microsoft.com/powerapps/...` Dataverse
  na kuweka viungo vya sasa vilivyothibitishwa kuwa vinafanya kazi `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (vilivyothibitishwa kuwa vinafanya kazi).
- **Somo la 17 (Mawakala wa AI):** liliboresha mfano wa zamani wa modeli (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) na jina la uwekaji la muda katika mfano wa Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Msingi `README.md`:** uliongeza `?WT.mc_id=academic-105485-koreyst` kitambulisho cha ufuatiliaji kilichokosekana kwenye kiungo cha
  *Microsoft for Startups* .
- **Vipengee vya picha vya Somo la 09** vilizalishwa upya kwa kutumia `gpt-image` modeli: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, na
  `images/startup.png` (mfano wa uhariri wa kabla na baada ulitengenezwa kupitia/mwito halisi
  `client.images.edit` wenye mask iliyozalishwa).

### Vilithibitishwa

- Tulihakiki faili za README za masomo ya 01, 03, 05, 12, 14 na 16 — yote yana taarifa za sasa (majina na viungo sahihi vya Microsoft Foundry
  majina na viungo sahihi vya Microsoft Foundry); hakuna mabadiliko yaliyohitajika.
- Tulitekeleza uthibitishaji kamili wa markdown kwenye faili zote 41 za markdown zilizomo kwenye hifadhi (bila kujumuisha tafsiri) ili kutafuta
  njia za nyaraka zilizopitwa na wakati, `/en-us/` lugha za Microsoft, majina ya zamani ya bidhaa/na modeli, vitambulisho vya ufuatiliaji vilivyokosekana
  na viungo vya ndani vilivyovunjika/na picha. Pengo moja tu *la Microsoft for Startups* la kitambulisho cha ufuatiliaji lilihitaji kushughulikiwa;
  ishara nyingine zote zilithibitishwa kuwa si chanya za kweli (viungo vya tafsiri vilivyozalishwa kiotomatiki,
  vishikilia nafasi vilivyowekwa kwenye maoni, na URL za kimuundo `/en/` za wahusika wengine).

## [2026-07-15] — Somo la 09 (Programu za Picha) Uandishi upya kwa Miundo ya GPT Image

### Yaliyobadilishwa

- **Tuliandika upya somo la 09, “Kuunda Programu za Uzalishaji wa Picha,”"** kwa kutumia familia ya sasa ya **`gpt-image`**
  modeli (chaguomsingi **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` pia imekuwa GA), na kubadilisha maudhui ya zamani ya
  DALL·E 2/na DALL·E 3. Marekebisho muhimu:
  - `gpt-image` modeli hurejesha picha kama **base64 (`b64_json`)**, badala ya URL. Tulisasaisha mifano yote ili
    `base64.b64decode(...)` badala ya kupakua `url` kwa kutumia `requests`.
  - Tulisasisha toleo la API ya picha kuwa `2025-04-01-preview`.
  - Tulibadilisha sehemu ya kubuni kuhusu “temperature” (modeli za picha hazitumii `temperature`) na
    maudhui ya picha ya DALL·E-2 pekee kuhusu **variants** na kuweka sehemu ya **kuhariri picha** (mask/inpainting) .
  - Tulisasaisha `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, daftari zote mbili za kazi
    za kazi (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), na daftari la .NET `.dib` .

### Yaliondolewa

- Tuliondoa zilizopitwa na wakati `python/aoai-app-variation.py` na `python/oai-app-variation.py` mifano
  (`images.create_variation` hutumika kwa DALL·E-2 pekee na haitumiki na `gpt-image`).
- Tuliondoa vipengee 4 vya picha vilivyokuwa havitumiki tena, vilivyohusishwa na sehemu iliyoondolewa ya kulinganisha temperature
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Tuliondoa `requests` tegemezi lisilohitajika kutoka kwenye mifano ya Python ya somo na faili ya requirements.

### Yalithibitishwa

- Tuliendesha majaribio `aoai-app.py` kuanzia mwanzo hadi mwisho dhidi ya `gpt-image-1.5` modeli iliyowekwa na kuthibitisha kuwa mtiririko wa base64
  wa kusimbua/na kuhifadhi unazalisha PNG. Daftari zimethibitishwa kuwa JSON halali.

## [2026-07-14] — Kusasisha Modeli Chaguomsingi + Mwongozo wa Modeli za Reasoning

### Yaliyobadilishwa

- **Modeli chaguomsingi ya mazungumzo `gpt-4o-mini` → `gpt-5-mini`** katika mifano inayotekelezeka ya mtaala mzima,
  nyaraka na usanidi. Mabadiliko haya yalitokana na hali ya mzunguko wa maisha wa modeli: kwenye Microsoft Foundry,
  `gpt-4o-mini` (itaondolewa tarehe 2026-10-01) na familia nzima ya `gpt-4.1` modeli (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`itaondolewa tarehe 2026-10-14) zitakuwa **zinaondolewa**, ilhali familia ya **GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) inapatikana kwa ujumla** (itaondolewa tarehe 2027-02-06). Tulisasaisha:
  - `.env.copy`, `00-course-setup/03-providers.md` (uwekaji unaopendekezwa na `az cognitiveservices`
    amri za uwekaji), pamoja na faili za README za masomo ya 04, 06, 07 na 15.
  - Mifano ya Python katika somo la 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) na hati za somo la 08.
  - TypeScript / Mifano ya JavaScript katika masomo ya 06, 07 na 11, pamoja na `.dib` daftari za .NET za
    masomo ya 06 na 07.
  - Daftari za kazi za masomo ya 04, 06, 07 na 11 (visanduku vya msimbo), pamoja na `shared/python/api_utils.py`
    mifano ya docstring.
- **Mwongozo wa vigezo vya modeli za reasoning (mpya).** `gpt-5-mini` ni modeli ya *reasoning* : haitumii **na**
  inaunga mkono `temperature`/`top_p`, na hutumia `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) badala yake `max_tokens`. Kwa hiyo:
  - Tuliondoa `temperature`/`top_p`/`max_tokens` kutoka kwenye mifano ambayo sasa hutumia chaguomsingi ya `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, na README ya RAG ya somo la 15).
  - Tuliongeza **"Modeli za reasoning hazitumii `temperature`"** dokezo kwenye somo la 06, linaloeleza kwamba
    modeli za reasoning huelekezwa kwa kutumia **uhandisi wa vidokezo + vidhibiti vya reasoning** badala ya
    vigezo vya sampuli, ilhali `temperature`/`top_p` vinaendelea kutumika kwa modeli zisizo za reasoning
    (GPT-4.x, Mistral, Llama, Phi na modeli huria).
- **`gpt-5-mini` haitumiki katika mafunzo ya fine-tuning (somo la 18).** GPT-5 inaunga mkono tu
  reinforcement fine-tuning (RFT); mafunzo ya supervised fine-tuning ya somo la 18 (SFT) yanaendelea kutumia
  `gpt-4.1-mini`, ambayo inaunga mkono SFT/DPO.
- **Maonyesho ya Temperature hutumia modeli ya Llama.** Ili kuendelea kufundisha `temperature` (ambayo modeli za reasoning
  hukataa), tunatumia modeli ya `Llama-3.3-70B-Instruct` kupitia endpoint ya Foundry Models. Tuliongeza mpya
  `AZURE_INFERENCE_CHAT_MODEL` kinachobadilika kwenye `.env.copy`; daftari za somo la 04/06 `githubmodels` na
  sampuli `06` `js-githubmodels` imeisoma (ikitumia `Llama-3.3-70B-Instruct`) na kuacha maonyesho yake ya
  `temperature`/`top_p`/`max_tokens` .
- **JS / Mifano ya .NET iliyosasishwa kwa GPT-5.** Tuliondoa `temperature`/`top_p`/`max_tokens` kutoka kwenye mifano ya GPT-5
  mifano (`06` `recipe-app` TypeScript, `06` `.dib` na .NET - jambo ambalo pia linaongeza `MaxOutputTokenCount`
  ili matokeo ya reasoning yasikatishwe). Mfano wa `06` `js-githubmodels` sasa unatumia Llama ili kuendeleza onyesho lake la
  temperature. Maelezo ya `.dib` yanaeleza kwamba `Azure.AI.Inference` + modeli ya Llama ndiyo njia ya
  kuonyesha `Temperature` katika .NET.
- Tuliziacha `gpt-4o-mini` / `gpt-5-mini` mahali zilipo sahihi: `tiktoken` marejeleo ya usimbaji tokeni, orodha za upatikanaji wa katalogi ya modeli, na modeli za usemi za somo la 02
  marejeleo ya usimbaji tokeni, orodha za upatikanaji wa katalogi ya modeli, na modeli za usemi za somo la 02 (`gpt-4o-transcribe`).
- Mifano ya somo la 20 ya (Mistral) na ya somo la 21 ya (Meta) inaendelea kutumia `temperature`/`max_tokens` kwa kuwa inalenga modeli za
  Mistral/na Llama, zinazounga mkono vigezo hivyo.

## [2026-07-06] — Kuboresha Upya Maudhui

Uboreshaji mpana ili mtaala uendane na hali ya 2026: API za kisasa, majina ya sasa ya bidhaa na
modeli, mwongozo uliosasishwa kwa watoa huduma, na zana mpya za kuboresha uzoefu wa wasanidi programu.

### Yaliyoongezwa

- **Microsoft Agent Framework** sehemu katika somo `17-ai-agents` inayohusu mawakala wa mazungumzo mmoja mmoja,
  zana/uita wa function, Azure OpenAI (Microsoft Foundry) usanidi, na upangaji wa mtiririko wa kazi wa mawakala wengi
  upangaji wa mtiririko wa kazi (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** ilielezwa kama mtoa huduma wa nje ya mtandao / kwenye kifaa (pamoja na Ollama) katika
  `00-course-setup/03-providers.md` na somo `19-slm`.
- **Vitiririko vya kazi vya ujumuishaji endelevu**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (vilitekelezwa kwenye `shared/`
    moduli inayodumishwa, na vilitolewa kama ushauri kwa sehemu nyingine za mtaala), ukaguzi wa ushauri wa ESLint, na kazi ya pytest.
  - `.github/workflows/security.yml` — Uchambuzi wa CodeQL (Python + JavaScript/TypeScript) na
    ukaguzi wa utegemezi kwenye maombi ya kuvuta mabadiliko.
- **Seti ya majaribio** chini ya `tests/` — Majaribio 41 ya pytest yanayoshughulikia moduli ya huduma za pamoja.
- **Ujuzi wa kuhamisha Azure OpenAI → Responses API** chini ya
  `.github/skills/azure-openai-to-responses/` ulitumiwa kusaidia uhamishaji wa API.

### Yaliyobadilishwa

- **Chat Completions API → Responses API** katika mifano yote ya mazungumzo ya Python na TypeScript
  (`client.responses.create(...)` → `response.output_text`), ikijumuisha masomo ya 04, 06, 07, 11,
  15 na 18, pamoja na faili zake za README.
- **GitHub Models → Microsoft Foundry Models** katika maandishi, viungo na mifano. GitHub Models
  itaacha kutumika mwishoni mwa Julai 2026; mifano sasa inaelekeza kwenye katalogi ya modeli za Microsoft Foundry na kutumia
  vigezo `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` vya mazingira.
- **`.env.copy`, `AGENTS.md`, na nyaraka za watoa huduma** zimesasishwa ili kuonyesha kwamba Azure OpenAI sasa ni sehemu ya
  Microsoft Foundry, na toleo chaguomsingi la API limepandishwa hadi `2024-10-21`.
- **Mifano ya TypeScript** (masomo 06, 07, 08, 11) imehamishwa kutoka kwenye `@azure/openai`
  SDK ya beta hadi kwenye kifurushi cha `openai` cha (programu za gumzo hutumia Responses API; programu ya utafutaji hutumia
  kiteja cha embeddings).
- **.NET daftari** (`dotnet/*.dib`) zimesanifishwa kwa `Azure.AI.OpenAI` **2.1.0**: masomo 06 na 07
  hutumia `ChatClient` API, somo la 08 hutumia `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), na
  somo la 09 hutumia `ImageClient` (`GenerateImage`) kwa `gpt-image-1`, na kuchukua nafasi ya
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` kutoka `1.0.0-beta.9`.
- **Usasishaji wa majina ya bidhaa**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (masomo 14, 16, 17) na "Bing" → **Microsoft Copilot** (somo la 12), ambapo majina hayo yalirejelea
  bidhaa za sasa.
- **DevContainer** (`.devcontainer/`) sasa inajumuisha Pylance, Black, Ruff, ESLint, Prettier na Copilot
  viendelezi, huwasha uumbizaji wakati wa kuhifadhi, na kusakinisha `ruff`, `black`, `mypy`, na `pytest` ili ukaguzi wa CI
  uweze kurudiwa ndani ya kompyuta ya eneo lako.
- **Uzalishaji wa picha** (somo la 09) linapendekeza `gpt-image-1` kwa Azure (katalogi ya Azure iliondoa
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** imesasishwa ili kuonyesha kazi iliyokamilika (uhamishaji wa API, CI,
  DevContainer, majaribio) na taarifa za sasa (tafsiri hutengenezwa kiotomatiki na
  Azure Co-op Translator; Assistants API imechukuliwa nafasi na Responses API).

### Zisizobadilika

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` sasa hurejesha
  mfuatano tupu kwa ingizo lenye nafasi tupu pekee badala ya kutoa hitilafu ya "fupi mno" (sambamba na
  `None` hali hiyo). Ilipatikana na kufunikwa na seti mpya ya majaribio.
- **Mifano ya picha ya somo la 09** — ilirekebisha hitilafu halisi: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  na kigezo kilichofunika `openai` moduli.
- **Daftari la RAG la somo la 15** — lilirekebisha usanidi wa kiteja, likabadilisha kilichoondolewa `DataFrame.append`
  kwa `pd.concat`, na kuboresha matumizi ya SDK ya zamani.
- Majina ya modeli yaliyoacha kutumika / na yaliyoondolewa (`gpt-3.5-turbo`, `gpt-35-turbo`) yamebadilishwa na `gpt-4o-mini`
  katika mifano inayotumika; matokeo ya kihistoria ya urekebishaji mzuri katika somo la 18 yalihifadhiwa na kuwekewa maelezo
  badala ya kuandikwa upya.

### Yaliyoacha kutumika / Maelezo

- **Mifano ya Microsoft Foundry Models** inayotumia `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — mifano ya `githubmodels-*` na `js-githubmodels` masomo 19, 20,
  na 21 — bado hutumia Model Inference API, ambayo hai **ungi mkono** Responses API. Hii imeachwa kwa makusudi itumie SDK hiyo.
  zimeachwa kwa makusudi zitumie SDK hiyo.
- `AzureOpenAI()` imehifadhiwa kwa makusudi pale ambapo bado inafaa (embeddings na uzalishaji wa picha),
  kwa kuwa utendakazi huo haujumuishwi katika uhamishaji wa Responses API.
- `text-embedding-ada-002` marejeleo yamehifadhiwa pale ambapo faharasa ya embeddings iliyokokotolewa awali inategemea.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->