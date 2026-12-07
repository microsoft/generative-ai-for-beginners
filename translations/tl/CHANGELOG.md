# Talaan ng mga pagbabago

Lahat ng mahahalagang pagbabago sa kurikulum ng Generative AI for Beginners ay nakadokumento sa file na ito.

Ang format ay batay sa [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Dahil ito ay isang
kurikulum sa pag-aaral sa halip na isang software package na may bersyon, pinapangkat ang mga entry ayon sa petsa.

## [2026-12-04] — Pag-update sa pagbuo ng agent sa Lesson 17

### Binago

- Ginawang pangunahing framework sa Lesson 17 ang Microsoft Agent Framework, na pumalit sa mga lumang
  tutorial sa executor at research project gamit ang Foundry Models, mga pinamamahalaang
  lifecycle ng agent, pahintulot sa tool, observability at workflow para sa isang education start-up.
- Nagdagdag ng mga sample para sa Python 3.11+ na may nakapirming bersyon at katumbas na .NET na gumagamit ng Entra ID, mga typed tool
  at mga naka-save na session; na-update ang nakabahaging gabay sa pag-setup at alt text ng mga larawan.
- Minarkahan ang mga awtomatikong nabuong salin at metadata ng larawan para muling buuin sa workflow;
  hindi binago ang mga isinaling file.

## [2026-11-03] — Paglipat mula sa hindi na ginagamit na Azure AI Inference SDK

### Binago

- Ang beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ay
  [itinigil noong 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Ang mga sample ng Microsoft Foundry Models sa lessons 04, 06, 07, 08, 11, at 21 (`githubmodels-*` at
  `js-githubmodels`) ay gumagamit na ngayon ng stable na `openai` SDK sa Foundry `/openai/v1/` endpoint:
  `client.responses.create()` para sa `gpt-5-mini`, at `client.chat.completions.create()` para sa
  Llama `temperature` mga demo at mga Llama model ng lesson 21. Ang JS tool-calling sample sa lesson 11 ay gumagamit na ngayon ng
  Responses API `function_call` / `function_call_output` mga item.
- `AZURE_INFERENCE_ENDPOINT` na ngayon ang base URL ng Foundry resource
  (`https://<resource-name>.services.ai.azure.com`, walang `/models` suffix); idinaragdag ng mga sample ang `/openai/v1/`.
- Inalis ang `azure-ai-inference` mula sa `requirements.txt`, `pyproject.toml`, at sa environment ng dev container
  na environment, at `@azure-rest/ai-inference` / `@azure/core-auth` mula sa root at sa mga
  `js-githubmodels` `package.json` file. Tinaasan ang minimum na Python `openai` sa `>=1.66.0` (Responses API).

## [2026-07-16] — Pag-validate ng Nilalaman + Mga Image Asset ng Lesson 09

### Binago

- **Lesson 10 (mga low-code AI app):** na-update ang dalawang hindi na ginagamit na `docs.microsoft.com/powerapps/...` Dataverse
  link sa kasalukuyang `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (na-verify na aktibo).
- **Lesson 17 (mga AI agent):** na-modernize ang isang lumang halimbawa ng model (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) at isang placeholder na pangalan ng deployment sa Agent Framework sample
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Root `README.md`:** idinagdag ang nawawalang `?WT.mc_id=academic-105485-koreyst` tracking ID sa
  *Microsoft for Startups* link.
- **Mga image asset ng Lesson 09** muling binuo gamit ang `gpt-image` model: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, at
  `images/startup.png` (ang before/after na pares ng halimbawa ng pag-edit ay ginawa sa pamamagitan ng totoong
  `client.images.edit` call na may nabuong mask).

### Na-validate

- Sinuri ang mga README para sa lessons 01, 03, 05, 12, 14, at 16 — lahat ay napapanahon (tamang Microsoft Foundry
  pagpapangalan at mga link); walang kailangang baguhin.
- Nagpatakbo ng buong markdown validation sa lahat ng 41 markdown file sa repo (hindi kasama ang mga salin) para sa
  mga hindi na ginagamit na doc path, `/en-us/` Microsoft locale, lumang pangalan ng produkto/model, nawawalang tracking
  ID, at sirang relative link/larawan. Ang nag-iisang *Microsoft for Startups* na kakulangan sa tracking ID lamang ang
  kailangang aksyunan; nakumpirmang false positive ang lahat ng iba pang flag (mga awtomatikong nabuong link ng salin,
  mga placeholder na ginawang komento, at mga third-party `/en/` structural URL).

## [2026-07-15] — Lesson 09 (Mga Image Application) Muling Pagsulat para sa mga GPT Image Model

### Binago

- **Muling isinulat ang lesson 09 na "Building Image Generation Applications"** batay sa kasalukuyang **`gpt-image`**
  model family (default **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` GA na rin), na pumapalit sa
  lumang DALL·E 2/3 na nilalaman. Mahahalagang pagwawasto:
  - `gpt-image` ibinabalik ng mga model ang larawan bilang **base64 (`b64_json`)**, hindi bilang URL. Na-update ang lahat ng sample upang
    `base64.b64decode(...)` sa halip na mag-download ng `url` gamit ang `requests`.
  - Itinaas ang bersyon ng image API sa `2025-04-01-preview`.
  - Pinalitan ang gawa-gawang seksyong "temperature" (hindi tumatanggap ang mga image model ng `temperature`) at ang
    para lamang sa DALL·E-2 na image **variations** na nilalaman ng isang **image editing** (mask/inpainting) na seksyon.
  - Na-update ang `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, ang parehong
    assignment notebook (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), at ang .NET `.dib` notebook.

### Inalis

- Tinanggal ang mga lipas na `python/aoai-app-variation.py` at `python/oai-app-variation.py` sample
  (`images.create_variation` ay para lamang sa DALL·E-2 at hindi sinusuportahan ng `gpt-image`).
- Tinanggal ang 4 na naiwang image asset na may kaugnayan sa inalis na seksyon ng paghahambing ng temperature
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Inalis ang hindi kinakailangang `requests` dependency mula sa mga Python sample at requirement ng lesson.

### Na-validate

- Pinatakbo ang `aoai-app.py` nang end-to-end laban sa isang naka-deploy na `gpt-image-1.5` model at nakumpirmang ang base64
  decode/save na proseso ay gumagawa ng PNG. Nakumpirmang valid na JSON ang mga notebook.

## [2026-07-14] — Pag-update ng Default na Model + Gabay sa Reasoning Model

### Binago

- **Default na chat model `gpt-4o-mini` → `gpt-5-mini`** sa mga napapatakbong sample,
  dokumentasyon, at configuration ng kurikulum. Ito ay dahil sa lifecycle status ng mga model: sa Microsoft Foundry,
  `gpt-4o-mini` (ititigil sa 2026-10-01) at ang buong `gpt-4.1` family (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, ititigil sa 2026-10-14) ay **Deprecating**, samantalang ang **GPT-5 family
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) ay Generally Available** (ititigil sa 2027-02-06). Na-update ang:
  - `.env.copy`, `00-course-setup/03-providers.md` (inirerekomendang deployment at mga `az cognitiveservices`
    deploy command), at ang mga README para sa lessons 04, 06, 07, at 15.
  - Mga Python sample sa lesson 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) at mga script sa lesson 08.
  - TypeScript / JavaScript sample sa lessons 06, 07, at 11, at ang mga `.dib` .NET notebook para sa
    lessons 06 at 07.
  - Mga assignment notebook sa lessons 04, 06, 07, at 11 (mga code cell), pati ang mga `shared/python/api_utils.py`
    halimbawa ng docstring.
- **Gabay sa parameter ng reasoning model (bago).** `gpt-5-mini` ay isang *reasoning* model: **hindi**
  nito sinusuportahan ang `temperature`/`top_p`, at ginagamit ang `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) sa halip na `max_tokens`. Alinsunod dito:
  - Inalis ang `temperature`/`top_p`/`max_tokens` mula sa mga sample na default na ngayon sa `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, lesson 15 RAG README).
  - Nagdagdag ng **"Hindi gumagamit ang mga reasoning model ng `temperature`"** na tala sa lesson 06, na nagpapaliwanag na ang
    mga reasoning model ay ginagabayan gamit ang **prompt engineering + reasoning controls** sa halip na
    mga sampling knob, habang ang `temperature`/`top_p` ay nananatiling valid sa mga non-reasoning model
    (GPT-4.x, Mistral, Llama, Phi, mga open model).
- **`gpt-5-mini` ay hindi ginagamit sa fine-tuning tutorial (lesson 18).** GPT-5 ay sumusuporta lamang sa
  reinforcement fine-tuning (RFT); ang supervised fine-tuning sa lesson 18 (SFT) na walkthrough ay nagpapanatili ng
  `gpt-4.1-mini`, na sumusuporta sa SFT/DPO.
- **Gumagamit ang mga temperature demo ng Llama model.** Upang patuloy na maituro ang `temperature` (na tinatanggihan ng mga reasoning
  model), isang `Llama-3.3-70B-Instruct` model ang ginagamit sa pamamagitan ng Foundry Models endpoint. Nagdagdag ng bagong
  `AZURE_INFERENCE_CHAT_MODEL` variable sa `.env.copy`; ang mga notebook ng lesson 04 na/06 `githubmodels` at
  ang `06` `js-githubmodels` sample ay nagbabasa nito (ginagamit bilang fallback ang `Llama-3.3-70B-Instruct`) at pinananatili ang kanilang mga
  `temperature`/`top_p`/`max_tokens` demo.
- **JS / .NET sample na na-update para sa GPT-5.** Inalis ang `temperature`/`top_p`/`max_tokens` mula sa mga GPT-5
  sample (`06` `recipe-app` TypeScript, `06` `.dib` .NET - na nagtataas din ng `MaxOutputTokenCount`
  upang hindi maputol ang reasoning output). Ang `06` `js-githubmodels` sample ay gumagamit na ngayon ng Llama upang mapanatili ang
  temperature demo nito. Ang `.dib` ay nagsasaad na ang `Azure.AI.Inference` + isang Llama model ang paraan upang
  ipakita ang `Temperature` sa .NET.
- Pinanatili ang `gpt-4o-mini` / `gpt-5-mini` kung saan nananatiling tama ang mga ito: mga `tiktoken` token-encoding
  na sanggunian, mga listahan ng availability sa model catalog, at mga speech model ng lesson 02 (`gpt-4o-transcribe`).
- Ang mga sample ng lesson 20 (Mistral) at 21 (Meta) ay nagpapanatili ng `temperature`/`max_tokens` dahil ang mga ito ay para sa
  Mistral/Llama model, na sumusuporta sa mga parameter na iyon.

## [2026-07-06] — Pag-modernize ng Nilalaman

Isang malawakang pag-update upang mapanatiling tama ang kurikulum para sa 2026: mga modernong API, kasalukuyang pangalan ng produkto at
model, na-update na gabay sa provider, at mga bagong tool para sa developer experience.

### Idinagdag

- **Microsoft Agent Framework** na seksyon sa lesson `17-ai-agents` na sumasaklaw sa mga single chat agent,
  mga tool/function calling, Azure OpenAI (Microsoft Foundry) configuration, at multi-agent
  workflow orchestration (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** na nakadokumento bilang offline / on-device na provider (kasama ng Ollama) sa
  `00-course-setup/03-providers.md` at lesson `19-slm`.
- **Mga continuous integration workflow**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (ipinatutupad sa pinananatiling `shared/`
    module, advisory sa natitirang bahagi ng kurikulum), isang advisory na ESLint pass, at isang pytest job.
  - `.github/workflows/security.yml` — CodeQL analysis (Python + JavaScript/TypeScript) at
    dependency review sa mga pull request.
- **Test suite** sa ilalim ng `tests/` — 41 pytest test na sumasaklaw sa nakabahaging utility module.
- **Azure OpenAI → Responses API migration skill** sa ilalim ng
  `.github/skills/azure-openai-to-responses/` na ginamit bilang gabay sa API migration.

### Binago

- **Chat Completions API → Responses API** sa lahat ng Python at TypeScript chat sample
  (`client.responses.create(...)` → `response.output_text`), kabilang ang lessons 04, 06, 07, 11,
  15, at 18, pati ang kani-kanilang README.
- **GitHub Models → Microsoft Foundry Models** sa buong prosa, mga link, at mga sample. GitHub Models
  magreretiro sa katapusan ng Hulyo 2026; nakaturo na ngayon ang mga sample sa catalog ng modelo ng Microsoft Foundry at ginagamit ang
  mga `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` variable ng environment.
- **`.env.copy`, `AGENTS.md`, at mga dokumentasyon ng provider** na-update upang ipakita na bahagi na ngayon ng
  Microsoft Foundry ang Azure OpenAI, at itinaas ang default na bersyon ng API sa `2024-10-21`.
- **Mga sample ng TypeScript** (mga lesson 06, 07, 08, 11) inilipat mula sa hindi na ginagamit na `@azure/openai`
  beta SDK papunta sa `openai` package (ginagamit ng mga chat app ang Responses API; ginagamit naman ng search app ang
  client ng embeddings).
- **.Mga notebook ng .NET** (`dotnet/*.dib`) isinantandardisa sa `Azure.AI.OpenAI` **2.1.0**: mga lesson 06 at 07
  ginagamit ang `ChatClient` API, ginagamit naman ng lesson 08 ang `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), at
  ginagamit ng lesson 09 ang `ImageClient` (`GenerateImage`) gamit ang `gpt-image-1`, bilang kapalit ng legacy
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` mula sa `1.0.0-beta.9`.
- **Pagbabago ng mga pangalan ng produkto**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (mga lesson 14, 16, 17) at “Bing” → **Microsoft Copilot** (lesson 12), kung saan tumutukoy ang mga iyon sa
  mga kasalukuyang produkto.
- **DevContainer** (`.devcontainer/`) may kasamang Pylance, Black, Ruff, ESLint, Prettier, at Copilot na ngayon
  mga extension, pinapagana ang format-on-save, at ini-install ang `ruff`, `black`, `mypy`, at `pytest` upang ang mga pagsusuri sa CI
  ay maisagawa rin nang lokal.
- **Pagbuo ng larawan** (lesson 09) nagrerekomenda ng `gpt-image-1` para sa Azure (inalis sa catalog ng Azure ang
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** na-update upang ipakita ang mga natapos na gawain (paglipat ng API, CI,
  DevContainer, mga test) at mga kasalukuyang impormasyon (awtomatikong ginagawa ng
  Azure Co-op Translator ang mga pagsasalin; pinalitan ng Responses API ang Assistants API).

### Inayos

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` nagbabalik na ngayon ng
  walang laman na string para sa input na puro whitespace sa halip na magbigay ng error na “masyadong maikli” (alinsunod sa
  `None` kaso). Natukoy at nasaklaw ito ng bagong test suite.
- **Mga sample ng larawan sa lesson 09** — inayos ang mga totoong bug: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  at isang variable na nagtago sa `openai` module.
- **RAG notebook ng lesson 15** — inayos ang pag-set up ng client, pinalitan ang inalis na `DataFrame.append`
  ng `pd.concat`, at ginawang makabago ang paggamit sa legacy SDK.
- Hindi na ginagamit na / mga retiradong pangalan ng modelo (`gpt-3.5-turbo`, `gpt-35-turbo`) pinalitan ng `gpt-4o-mini`
  sa mga aktibong sample; pinanatili at nilagyan ng paliwanag ang mga dating output ng fine-tuning sa lesson 18
  sa halip na muling isulat.

### Hindi na ginagamit na / Mga tala

- **Mga sample ng Microsoft Foundry Models** na gumagamit ng `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — ang `githubmodels-*` at `js-githubmodels` mga sample at mga lesson 19, 20,
  at 21 — ay gumagamit pa rin ng Model Inference API, na hindi **sumusuporta sa** Responses API. Sadyang
  iniwang gumagamit ng SDK na iyon.
- `AzureOpenAI()` sadyang pinananatili kung naaangkop pa rin (embeddings at pagbuo ng larawan),
  dahil hindi saklaw ng paglipat sa Responses API ang mga prosesong ito.
- `text-embedding-ada-002` pinananatili ang mga sanggunian kung nakadepende sa mga ito ang isang paunang nakuwentang index ng embedding.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->