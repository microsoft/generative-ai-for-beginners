# Change log

Dis file document all important changes wey dem make to Generative AI for Beginners curriculum&#46;

Di format follow [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)&#46; Since dis na
learning curriculum and no be versioned software package, dem group entries by date&#46;

## [2026-12-04] — Refresh Lesson 17 agent development

### Wetin change

- Dem make Microsoft Agent Framework di main framework for Lesson 17, replacing old
  executor and research-project tutorials with Foundry Models, managed agent
  lifecycles, tool permissions, observability and an education start-up workflow.
- Dem add pinned Python 3&#46;11&#43; samples and one &#46;NET equivalent wey dey use Entra ID, typed tools
  and saved sessions; dem update shared setup guidance and image alt text&#46;
- Dem flag generated translations and image metadata make workflow generate dem again;
  translated files no change&#46;

## [2026-11-03] — Move comot from di retired Azure AI Inference SDK

### Wetin change

- Di beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK don
  [retire on 2026&#45;08&#45;26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Di Microsoft Foundry Models samples for lessons 04, 06, 07, 08, 11, and 21 (`githubmodels-*` and
  `js-githubmodels`) now dey use di stable `openai` SDK against di Foundry `/openai/v1/` endpoint:
  `client.responses.create()` for `gpt-5-mini`, and `client.chat.completions.create()` for di
  Llama `temperature` demos and Llama models for lesson 21&#46; Di lesson 11 JS tool&#45;calling sample now dey use
  Responses API `function_call` / `function_call_output` items.
- `AZURE_INFERENCE_ENDPOINT` na now di base URL for Foundry resource
  (`https://<resource-name>.services.ai.azure.com`, no `/models` suffix); samples dey add am `/openai/v1/`.
- Dem remove `azure-ai-inference` from `requirements.txt`, `pyproject.toml`, and di dev container
  environment, and `@azure-rest/ai-inference` / `@azure/core-auth` from di root and
  `js-githubmodels` `package.json` files&#46; Dem raise di Python `openai` minimum version to `>=1.66.0` (Responses API).

## [2026-07-16] — Content Validation + Lesson 09 Image Assets

### Wetin change

- **Lesson 10 (low-code AI apps):** dem update two old `docs.microsoft.com/powerapps/...` Dataverse
  links to di current `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (wey dem verify say e dey work).
- **Lesson 17 (AI agents):** dem modernize one old model example (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) and one placeholder deployment name for di Agent Framework sample
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Root `README.md`:** dem add di missing `?WT.mc_id=academic-105485-koreyst` tracking ID to di
  *Microsoft for Startups* link.
- **Lesson 09 image assets** dem regenerate dem with di `gpt-image` model: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, and
  `images/startup.png` (di before image for di editing example/and after image pair come from one real
  `client.images.edit` call wey use generated mask).

### Dem validate am

- Dem check di READMEs for lessons 01, 03, 05, 12, 14, and 16 — all dey current (correct Microsoft Foundry
  naming and links); no change dey needed&#46;
- Dem run full markdown validation for all 41 markdown files wey dey inside di repo (translations no dey inside) for
  old doc paths, `/en-us/` Microsoft locales, old product/model names, missing tracking
  IDs, and broken relative links/images&#46; Na only di one *Microsoft for Startups* tracking&#45;ID gap need action; dem confirm say all di oda flags na false positives
  — auto&#45;generated translation links, (commented&#45;out placeholders, and third&#45;party
  structural URLs `/en/` — Lesson 09).

## [2026-07-15] Image Applications (Rewrite for GPT Image Models) Wetin change

### Dem rewrite lesson 09 &#34;Building Image Generation Applications

- **around di current"** model family **`gpt-image`**
  default (dem also mark am as GA **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` , and replace di)old DALL·E 2
  3 content&#46; Di main corrections be&#58;/models dey return di image as
  - `gpt-image` base64 **, no be URL&#46; Dem update all samples make dem (`b64_json`)**, use instead of downloading one
    `base64.b64decode(...)` with `url` Dem raise di image API version to `requests`.
  - Dem replace di made&#45;up &#34;temperature&#34; section `2025-04-01-preview`.
  - image models no dey take (and di `temperature`) DALL·E&#45;2&#45;only image
    variations **content with one** image editing **mask** (inpainting/section&#46;) Dem update
  - , both `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`assignment notebooks
    , and di &#46;NET (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)notebook&#46; `.dib` Dem remove

### Dem delete di outdated

- and `python/aoai-app-variation.py` samples `python/oai-app-variation.py` na only for DALL·E 2 and no dey supported by
  (`images.create_variation` Dem delete 4 image assets wey nobody dey use again and wey connect to di temperature&#45;comparison section wey dem remove `gpt-image`).
- Dem remove di unnecessary
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- dependency from di lesson Python samples and requirements&#46; `requests` Dem validate am

### Dem run

- end&#45;to&#45;end against one deployed `aoai-app.py` model and confirm say di base64 `gpt-image-1.5` decode
  and save process dey produce PNG&#46; Dem confirm say notebooks na valid JSON&#46;/— Default Model Update &#43; Reasoning&#45;Model Guidance

## [2026-07-14] Wetin change

### Default chat model

- **for all runnable samples for di curriculum, `gpt-4o-mini` → `gpt-5-mini`** docs, and configuration&#46; Model lifecycle status cause dis change&#58; for Microsoft Foundry,
  go retire on 2026&#45;10&#45;01
  `gpt-4o-mini` (and di whole) family `gpt-4.1` , go retire on 2026&#45;10&#45;14 (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`dey) near retirement **but di**, GPT&#45;5 family **don become Generally Available
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) go retire on 2027&#45;02&#45;06** (&#46; Dem update&#58;)recommended deployment and
  - `.env.copy`, `00-course-setup/03-providers.md` (deploy commands `az cognitiveservices`
    , and di READMEs for lessons 04, 06, 07, and 15&#46;)Python samples for lesson 06
  - and scripts for lesson 08&#46; (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) TypeScript
  - JavaScript samples for lessons 06, 07, and 11, and di / &#46;NET notebooks for `.dib` lessons 06 and 07&#46;
    Assignment notebooks for lessons 04, 06, 07, and 11
  - code cells (, plus)docstring examples&#46; `shared/python/api_utils.py`
    Reasoning&#45;model parameter guidance
- **wey new (na one).** `gpt-5-mini` reasoning *model&#58; e no* support **, and e dey use**
  chat completions `temperature`/`top_p`Responses API `max_completion_tokens` (instead of) /
  `max_output_tokens` (&#46; So&#58;) Dem remove `max_tokens`from samples wey now dey use
  - , lesson 15 RAG README `temperature`/`top_p`/`max_tokens` Dem add one `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`note for lesson 06 wey explain say).
  - Reasoning models no dey use **"Dem guide reasoning models with `temperature`"** prompt engineering &#43; reasoning controls
    instead of **sampling knobs, but** still dey work well for models wey no be reasoning models
    GPT&#45;4&#46;x, Mistral, Llama, Phi, open models `temperature`/`top_p` No dey use am for fine&#45;tuning tutorial
    (lesson 18).
- **`gpt-5-mini` GPT&#45;5 only support (reinforcement fine&#45;tuning).** RFT
  ; di supervised fine&#45;tuning for lesson 18 (SFT)walkthrough still get (, wey dey support SFT) DPO&#46;
  `gpt-4.1-mini`Temperature demos dey use Llama model/To keep teaching
- **which reasoning models.** no accept `temperature` (, dem dey use one
  model through Foundry Models endpoint&#46; Dem add one new)variable to `Llama-3.3-70B-Instruct` ; di lesson 04
  `AZURE_INFERENCE_CHAT_MODEL` notebooks and `.env.copy`di/06 `githubmodels` sample read am
  if e no dey, e go use `06` `js-githubmodels` and keep dia (demos&#46; `Llama-3.3-70B-Instruct`) JS
  `temperature`/`top_p`/`max_tokens` &#46;NET samples dem update for GPT&#45;5
- **Dem remove / from di GPT&#45;5.** samples `temperature`/`top_p`/`max_tokens` TypeScript,
  &#46;NET &#45; and dis one also raise (`06` `recipe-app` so reasoning output no go cut short `06` `.dib` &#46; Di `MaxOutputTokenCount`
  sample now dey use Llama to keep im)temperature demo&#46; Di `06` `js-githubmodels` note say
  &#43; Llama model na di way to `.dib` show `Azure.AI.Inference` for &#46;NET&#46;
  Dem leave `Temperature` as dem be where dem still correct&#58;
- token&#45;encoding `gpt-4o-mini` / `gpt-5-mini` references, model&#45;catalog availability lists, and speech models for lesson 02 `tiktoken` Di lesson 20
  Mistral (`gpt-4o-transcribe`).
- and lesson 21 (Meta) samples still dey use (because dem dey target) Mistral `temperature`/`max_tokens` and Llama models, wey support dose parameters&#46;
  — Content Modernization Refresh/Broad refresh to make sure di curriculum correct for 2026&#58; modern APIs, current product names and

## [2026-07-06] model names, updated provider guidance, and new tools for better developer experience&#46;

Dem add
Microsoft Agent Framework

### section for lesson

- **wey cover single chat agents,** tools `17-ai-agents` function calling, Azure OpenAI
  Microsoft Foundry/configuration, and multi&#45;agent (workflow orchestration) Dem document Foundry Local as one offline
  on&#45;device provider (`SequentialBuilder` / `ConcurrentBuilder`).
- **alongside Ollama** for / and lesson (Continuous integration workflows) — Ruff &#43; Black
  `00-course-setup/03-providers.md` dem enforce am for di maintained `19-slm`.
- **module, and make am advisory for di rest of di curriculum**:
  - `.github/workflows/code-quality.yml` , one advisory ESLint check, and one pytest job&#46; (— CodeQL analysis `shared/`
    Python &#43; JavaScript)TypeScript
  - `.github/workflows/security.yml` and (dependency review for pull requests&#46;/Test suite) under
    — 41 pytest tests wey cover di shared utility module&#46;
- **Azure OpenAI → Responses API migration skill** under `tests/` dem use am to guide di API migration&#46;
- **Wetin change** Chat Completions API → Responses API
  `.github/skills/azure-openai-to-responses/` for all Python and TypeScript chat samples

### , including lessons 04, 06, 07, 11,

- **15, and 18, plus dia READMEs&#46;** 15, and 18, plus dia READMEs&#46;
  (`client.responses.create(...)` → `response.output_text`)15, and 18, plus dia READMEs&#46;
  15, and 18, plus dia READMEs&#46;
- **GitHub Models → Microsoft Foundry Models** for all prose, links, and samples. GitHub Models
  go retire for end of July 2026; samples now point to Microsoft Foundry model catalog and use
  di `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` environment variables.
- **`.env.copy`, `AGENTS.md`, and provider docs** don update am to show say Azure OpenAI na now part
  of Microsoft Foundry, and di default API version don increase to `2024-10-21`.
- **TypeScript samples** (lessons 06, 07, 08, 11) don move comot from di deprecated `@azure/openai`
  beta SDK go di `openai` package (chat apps dey use Responses API; di search app dey use di
  embeddings client).
- **..NET notebooks** (`dotnet/*.dib`) don standardize on `Azure.AI.OpenAI` **2.1.0**: lessons 06 and 07
  dey use di `ChatClient` API, lesson 08 dey use `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), and
  lesson 09 dey use `ImageClient` (`GenerateImage`) with `gpt-image-1`, wey replace di old
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` from `1.0.0-beta.9`.
- **Modernization of product names**: "Azure AI Studio / "Azure AI Foundry" → **Microsoft Foundry**
  (lessons 14, 16, 17) and "Bing" → **Microsoft Copilot** (lesson 12), where those refer to di
  products wey dey current.
- **DevContainer** (`.devcontainer/`) now get Pylance, Black, Ruff, ESLint, Prettier, and Copilot
  extensions, dey enable format-on-save, and install `ruff`, `black`, `mypy`, and `pytest` so di CI
  checks fit reproduce for local machine.
- **Image generation** (lesson 09) dey recommend `gpt-image-1` for Azure (di Azure catalog don remove
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** don update to show work wey don finish (API migration, CI,
  DevContainer, tests) and current facts (translations dey produce automatically by di
  Azure Co-op Translator; Assistants API don give way to Responses API).

### Fixed

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` now dey return one
  empty string for input wey get only whitespace instead of raising "too short" error (wey match di
  `None` case). Di new test suite don find and cover am.
- **Lesson 09 image samples** — don correct real bugs: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  and one variable wey shadow di `openai` module.
- **Lesson 15 RAG notebook** — don repair di client setup, replace di removed `DataFrame.append`
  with `pd.concat`, and modernize di old SDK usage.
- Deprecated / retired model names (`gpt-3.5-turbo`, `gpt-35-turbo`) replace with `gpt-4o-mini`
  for active samples; dem preserve and annotate historical fine-tuning outputs for lesson 18
  instead of rewriting dem.

### Deprecated / Notes

- **Microsoft Foundry Models samples** wey dey use di `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — di `githubmodels-*` and `js-githubmodels` samples and lessons 19, 20,
  and 21 — still dey use Model Inference API, wey no **dey** support Responses API. Dem
  intentionally leave on dat SDK.
- `AzureOpenAI()` dem intentionally keep am where e still make sense (embeddings and image generation),
  because those workflows no dey part of Responses API migration.
- `text-embedding-ada-002` dem keep references where precomputed embedding index depend on dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->