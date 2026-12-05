# Changelog

All di important changes to di Generative AI for Beginners curriculum dey documented for dis file.

Di format na based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Because dis na
learning curriculum no be versioned software package, entries dey grouped by date.

## [2026-12-04] — Refresh Lesson 17 agent development

### Changed

- Make Microsoft Agent Framework di main Lesson 17 framework, comot old
  executor and research-project tutorials put Foundry Models, managed agent
  lifecycles, tool permissions, observability plus education start-up workflow.
- Add pinned Python 3.11+ samples and .NET equivalent wey use Entra ID, typed tools
  plus persisted sessions; update shared setup guide and image alt text.
- Mark generated translations and image metadata for workflow regeneration;
  translated files dem remain the same.

## [2026-11-03] — Migrate off the retired Azure AI Inference SDK

### Changed

- The beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK don
  [retired on 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  The Microsoft Foundry Models samples for lessons 04, 06, 07, 08, 11, and 21 (`githubmodels-*` and
  `js-githubmodels`) now use di stable `openai` SDK for Foundry `/openai/v1/` endpoint:
  `client.responses.create()` for `gpt-5-mini`, and `client.chat.completions.create()` for di
  Llama `temperature` demos and lesson 21's Llama models. Di lesson 11 JS tool-calling sample now dey use
  Responses API `function_call` / `function_call_output` items.
- `AZURE_INFERENCE_ENDPOINT` na now di Foundry resource base URL
  (`https://<resource-name>.services.ai.azure.com`, no `/models` suffix); samples dey add `/openai/v1/`.
- Remove `azure-ai-inference` from `requirements.txt`, `pyproject.toml`, and di dev container
  environment, plus remove `@azure-rest/ai-inference` / `@azure/core-auth` from root and
  `js-githubmodels` `package.json` files. Increase di Python `openai` minimum to `>=1.66.0` (Responses API).

## [2026-07-16] — Content Validation + Lesson 09 Image Assets

### Changed

- **Lesson 10 (low-code AI apps):** update two retired `docs.microsoft.com/powerapps/...` Dataverse
  links to di current `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (confirm say e still dey work).
- **Lesson 17 (AI agents):** modernize one old model example (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) and one placeholder deployment name for Agent Framework sample
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Root `README.md`:** add di missing `?WT.mc_id=academic-105485-koreyst` tracking ID to di
  *Microsoft for Startups* link.
- **Lesson 09 image assets** regenerate with `gpt-image` model: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, and
  `images/startup.png` (di editing example before/after pair na from real
  `client.images.edit` call plus one generated mask).

### Validated

- Audit di READMEs for lessons 01, 03, 05, 12, 14, and 16 — all current (correct Microsoft Foundry
  naming and links); no changes needed.
- Run full markdown check for all 41 in-repo markdown files (no include translations) for
  old doc paths, `/en-us/` Microsoft locales, outdated product/model names, missing tracking
  IDs, and broken relative links/images. Only di one *Microsoft for Startups* tracking-ID gap
  fit fix; all other flags na false positives (auto-generated translation links,
  commented placeholders, and third-party `/en/` structural URLs).

## [2026-07-15] — Lesson 09 (Image Applications) Rewrite for GPT Image Models

### Changed

- **Rewrite lesson 09 "Building Image Generation Applications"** around di current **`gpt-image`**
  model family (default **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` also GA), replace di
  ogbonge DALL·E 2/3 content. Main corrections:
  - `gpt-image` models dey return di image as **base64 (`b64_json`)**, no be URL. We update all di samples make dem use
    `base64.b64decode(...)` instead of to dey download `url` with `requests`.
  - We update di image API version go `2025-04-01-preview`.
  - We change di fake "temperature" section (image models no dey take `temperature`) plus di
    DALL·E-2-only image **variations** content wit **image editing** (mask/inpainting) section.
  - We update `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, at di same time
    di assignment notebooks (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), plus di .NET `.dib` notebook dem.

### We comot am

- We delete di old `python/aoai-app-variation.py` and `python/oai-app-variation.py` samples
  (`images.create_variation` na DALL·E-2-only and `gpt-image` no dey support am).
- We comot 4 image assets wey no get connection for dat temperature-comparison section wey we delete
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- We drop di unnecessary `requests` dependency from di Python samples and requirement for di lesson.

### We check am well

- We run `aoai-app.py` from beginning to end for one deployed `gpt-image-1.5` model and we sure say di base64
  decode/save dey produce PNG. All di notebooks wey we check na valid JSON.

## [2026-07-14] — Default Model Update + Reasoning-Model Guidance

### We change am

- **Default chat model `gpt-4o-mini` → `gpt-5-mini`** for all di runnable samples,
  docs, and configuration for di curriculum. Dis one na because of model lifecycle: for Microsoft Foundry,
  `gpt-4o-mini` (e go retire 2026-10-01) and all di `gpt-4.1` family (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, dem go retire 2026-10-14) dem wan **Deprecate**, but di **GPT-5 family
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) dey Generally Available** (dem go retire 2027-02-06). We update:
  - `.env.copy`, `00-course-setup/03-providers.md` (dis na recommended deployment and `az cognitiveservices`
    deploy commands), plus di READMEs for lessons 04, 06, 07, and 15.
  - Python samples for lesson 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) plus lesson 08 scripts.
  - TypeScript / JavaScript samples inside lessons 06, 07, and 11, and di `.dib` .NET notebooks for
    lessons 06 and 07.
  - Assignment notebooks for lessons 04, 06, 07, and 11 (code cells), plus `shared/python/api_utils.py`
    docstring examples.
- **Guidance for reasoning-model parameter (new).** `gpt-5-mini` na *reasoning* model: e no **support** 
  `temperature`/`top_p`, e dey use `max_completion_tokens` (chat completions) / 
  `max_output_tokens` (Responses API) instead of `max_tokens`. As e be like dis:
  - We remove `temperature`/`top_p`/`max_tokens` from samples wey now default to `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, lesson 15 RAG README).
  - We add **"Reasoning models no dey use `temperature`"** note for lesson 06, wey go explain say
    reasoning models dey steered wit **prompt engineering + reasoning controls** instead of
    sampling knobs, while `temperature`/`top_p` still valid on non-reasoning models
    (GPT-4.x, Mistral, Llama, Phi, open models).
- **`gpt-5-mini` no dey used for the fine-tuning tutorial (lesson 18).** GPT-5 only support
  reinforcement fine-tuning (RFT); di lesson 18 supervised fine-tuning (SFT) walkthrough still dey use
  `gpt-4.1-mini`, wey support SFT/DPO.
- **Temperature demos dey use one Llama model.** To continue teach `temperature` (wey reasoning models
  no dey accept), dem dey use one `Llama-3.3-70B-Instruct` model through Foundry Models endpoint. Dem add new
  `AZURE_INFERENCE_CHAT_MODEL` variable for `.env.copy`; lesson 04/06 `githubmodels` notebooks and
  `06` `js-githubmodels` sample dem dey read am (dem go fallback to `Llama-3.3-70B-Instruct`) and still keep their
  `temperature`/`top_p`/`max_tokens` demos.
- **JS / .NET samples dem update for GPT-5.** Dem remove `temperature`/`top_p`/`max_tokens` from GPT-5
  samples (`06` `recipe-app` TypeScript, `06` `.dib` .NET - wey still carry `MaxOutputTokenCount`
  make reasoning output no too short). `06` `js-githubmodels` sample now dey use Llama to keep its
  temperature demo. `.dib` talk say `Azure.AI.Inference` + one Llama model na the way to
  show `Temperature` for .NET.
- Left `gpt-4o-mini` / `gpt-5-mini` where dem dey so e go still dey correct: `tiktoken` token-encoding
  references, model-catalog availability lists, and lesson 02 speech models (`gpt-4o-transcribe`).
- Di lesson 20 (Mistral) and 21 (Meta) samples still dey keep `temperature`/`max_tokens` becos dem dey target
  Mistral/Llama models, wey fit support dem parameters.

## [2026-07-06] — Content Modernization Refresh

One big refresh to keep di curriculum correct for 2026: updated modern APIs, current product names and
model names, better provider guidance, and new developer-experience tools dem.

### Added

- **Microsoft Agent Framework** section for lesson `17-ai-agents` wey cover single chat agents,
  tools/function calling, Azure OpenAI (Microsoft Foundry) configuration, and multi-agent
  workflow orchestration (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** kon document as offline / on-device provider (side by side with Ollama) for
  `00-course-setup/03-providers.md` and lesson `19-slm`.
- **Continuous integration workflows**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (we enforce am for di maintained `shared/`
    module, advisory for the rest of di curriculum), one advisory ESLint pass, plus pytest job.
  - `.github/workflows/security.yml` — CodeQL analysis (Python + JavaScript/TypeScript) plus
    dependency review for pull requests.
- **Test suite** for `tests/` — 41 pytest tests wey cover di shared utility module.
- **Azure OpenAI → Responses API migration skill** for
  `.github/skills/azure-openai-to-responses/` wey dem take guide API migration.

### Changed

- **Chat Completions API → Responses API** for all Python an TypeScript chat samples
  (`client.responses.create(...)` → `response.output_text`), including lessons 04, 06, 07, 11,
  15, an 18, plus their READMEs.
- **GitHub Models → Microsoft Foundry Models** for prose, links, and samples. GitHub Models
  go retire for end July 2026; samples now dey point to Microsoft Foundry model catalog and dey use
  the `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` environment variables.
- **`.env.copy`, `AGENTS.md`, and provider docs** don update to show say Azure OpenAI don become part
  of Microsoft Foundry, and the default API version don change to `2024-10-21`.
- **TypeScript samples** (lessons 06, 07, 08, 11) don move comot for deprecated `@azure/openai`
  beta SDK go `openai` package (chat apps dey use Responses API; the search app dey use
  embeddings client).
- **.NET notebooks** (`dotnet/*.dib`) standardize on `Azure.AI.OpenAI` **2.1.0**: lessons 06 and 07
  dey use `ChatClient` API, lesson 08 dey use `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), and
  lesson 09 dey use `ImageClient` (`GenerateImage`) with `gpt-image-1`, wey replace the old
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` from `1.0.0-beta.9`.
- **Product-name modernization**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lessons 14, 16, 17) and "Bing" → **Microsoft Copilot** (lesson 12), where dem dey refer to
  the current products.
- **DevContainer** (`.devcontainer/`) now get Pylance, Black, Ruff, ESLint, Prettier, and Copilot
  extensions, e dey enable format-on-save, and e dey install `ruff`, `black`, `mypy`, and `pytest` make CI
  checks fit reproduce for local machine.
- **Image generation** (lesson 09) recommend `gpt-image-1` for Azure (Azure catalog don remove
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** update show say work don finish (API migration, CI,
  DevContainer, tests) and current facts (translations dey produced automatically by
  Azure Co-op Translator; the Assistants API don replace by Responses API).

### Fixed

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` now dey return
  empty string for whitespace-only input instead of to throw "too short" error (this one consistent with
  `None` case). Na new test suite catch am and cover am.
- **Lesson 09 image samples** — fix real bugs: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  and variable wey dey shadow `openai` module.
- **Lesson 15 RAG notebook** — fix client setup, replace di wey dem remove `DataFrame.append`
  with `pd.concat`, and modernize old SDK usage.
- Deprecated / retire model names (`gpt-3.5-turbo`, `gpt-35-turbo`) don replace with `gpt-4o-mini`
  for active samples; historical fine-tuning outputs for lesson 18 still dey protected and annotated
  instead of rewrite.

### Deprecated / Notes

- **Microsoft Foundry Models samples** wey dey use `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` and `js-githubmodels` samples and lessons 19, 20,
  and 21 — still dey for Model Inference API, wey **no** support Responses API. Dem leave these ones
  for that SDK on purpose.
- `AzureOpenAI()` still dey there where e still make sense (embeddings and image generation),
  because those workflow no be part of Responses API migration.
- `text-embedding-ada-002` references still dey where precomputed embedding index depend on am.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->