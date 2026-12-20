# Talaan ng mga pagbabago

Nakadokumento sa file na ito ang lahat ng kapansin-pansing pagbabago sa kurikulum na Generative AI for Beginners.

Batay ang format sa [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Dahil ito ay isang
kurikulum sa pagkatuto sa halip na isang naka-bersyong software package, pinangkat ang mga entry ayon sa petsa.

## [2026-12-04] — Pag-refresh sa pagbuo ng ahente sa Aralin 17

### Binago

- Ginawang pangunahing framework sa Aralin 17 ang Microsoft Agent Framework, na pumalit sa mga lumang
  tutorial tungkol sa executor at research project; pinalitan ang mga ito ng Foundry Models, pinamamahalaang lifecycle ng ahente,
  mga pahintulot ng tool, observability, at workflow para sa isang startup sa edukasyon.
- Nagdagdag ng mga naka-pin na sample para sa Python 3.11+ at katumbas na bersyon para sa .NET na gumagamit ng Entra ID, mga naka-type na tool
  at mga nakaimbak na session; na-update ang nakabahaging gabay sa pag-setup at alt text ng larawan.
- Minarkahan ang mga nabuong pagsasalin at metadata ng larawan para muling buuin sa workflow;
  hindi binago ang mga isinaling file.

## [2026-11-03] — Paglipat mula sa itinigil nang Azure AI Inference SDK

### Binago

- Ang beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ay
  [itinigil noong 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Gumagamit na ngayon ng stable na (`githubmodels-*` at
  `js-githubmodels`) SDK ang mga sample ng Microsoft Foundry Models sa mga aralin 04, 06, 07, 08, 11, at 21 `openai` endpoint ng Foundry: `/openai/v1/` para sa
  `client.responses.create()` , at `gpt-5-mini`para sa `client.chat.completions.create()` mga demo ng
  Llama `temperature` at mga Llama model sa Aralin 21. Gumagamit na ngayon ang sample na JS tool-calling sa Aralin 11 ng
  mga item ng `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` ay ang base URL na ngayon ng resource sa Foundry
  (`https://<resource-name>.services.ai.azure.com`, walang `/models` sufix); idinadagdag ng mga sample ang `/openai/v1/`.
- Inalis ang `azure-ai-inference` mula sa `requirements.txt`, `pyproject.toml`, at ang dev container
  kapaligiran, at `@azure-rest/ai-inference` / `@azure/core-auth` mula sa root at mga
  `js-githubmodels` `package.json` file. Itinaas ang minimum na bersyon ng Python sa `openai` API ng Responses `>=1.66.0` (— Pagpapatunay ng nilalaman + mga asset ng larawan sa Aralin 09).

## [2026-07-16] — Pagpapatunay ng Nilalaman + Mga Asset ng Larawan sa Aralin 09

### Binago

- **Aralin 10 (mga low-code na AI app):** na-update ang dalawang lumang link sa `docs.microsoft.com/powerapps/...` Dataverse
  patungo sa kasalukuyang `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (na-verify na gumagana).
- **Aralin 17 (mga AI agent):** na-moderno ang isang lumang halimbawa ng modelo (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) at isang placeholder na pangalan ng deployment sa sample ng Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Root `README.md`:** idinagdag ang nawawalang `?WT.mc_id=academic-105485-koreyst` tracking ID sa link ng
  *Microsoft for Startups* .
- **Mga asset ng larawan sa Aralin 09** muling ginawa gamit ang `gpt-image` modelo: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, at
  `images/startup.png` (ang larawan bago ang pag-edit/at ang katapat nitong larawan pagkatapos ng pag-edit ay ginawa sa pamamagitan ng totoong
  `client.images.edit` tawag gamit ang nabuong mask).

### Napatunayan

- Sinuri ang mga README para sa mga aralin 01, 03, 05, 12, 14, at 16 — napapanahon ang lahat (tamang pagpapangalan at mga link sa Microsoft Foundry
  ; walang kailangang baguhin.)Nagsagawa ng buong pagpapatunay ng Markdown sa lahat ng 41 Markdown file sa repositoryo
- hindi kasama ang mga pagsasalin (para sa) hindi na ginagamit na mga path ng dokumentasyon,
  mga locale ng Microsoft, mga lumang pangalan ng produkto `/en-us/` at modelo, mga nawawalang tracking/ID, at sirang relatibong link
  at larawan. Ang nag-iisang/Microsoft for Startups *kakulangan sa tracking ID ang tanging* nangangailangan ng aksyon; napatunayang maling positibo ang lahat ng iba pang flag
  mga link sa awtomatikong nabuong pagsasalin, (mga placeholder na naka-komento, at mga URL ng istruktura ng third-party
  — Aralin 09 `/en/` Mga aplikasyon ng larawan).

## [2026-07-15] Muling pagsulat para sa mga GPT Image Model (Binago) Muling isinulat ang Aralin 09 na “Pagbuo ng mga Application para sa Image Generation

### gamit ang kasalukuyang

- **pamilya ng modelo"** default **`gpt-image`**
  available na rin sa pangkalahatan (, pinalitan ang **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` lumang nilalaman tungkol sa DALL·E 2)at DALL·E 3. Mga pangunahing pagwawasto:
  ibinabalik ng mga modelo ang larawan bilang/base64
  - `gpt-image` , hindi bilang URL. Na-update ang lahat ng sample upang **sa halip na mag-download ng (`b64_json`)**, gamit ang
    `base64.b64decode(...)` Itinaas ang bersyon ng image API sa `url` Pinalitan ang ginawang seksyong “temperature” `requests`.
  - hindi tumatanggap ng `2025-04-01-preview`.
  - ang mga image model (at ang nilalaman tungkol sa `temperature`) mga variation ng larawan na para lang sa DALL·E 2
    ng seksyong **pag-edit ng larawan** gamit ang mask **at inpainting.** (Na-update ang/, pati ang dalawang) notebook para sa takdang-aralin
  - at ang `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`notebook para sa .NET.
    Inalis (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)Tinanggal ang lipas na `.dib` at mga sample

### DALL·E-2 lang ito at hindi ito sinusuportahan ng

- Tinanggal ang 4 na naiwang asset ng larawan na kaugnay ng inalis na seksyon ng paghahambing ng temperature `python/aoai-app-variation.py` Inalis ang hindi kailangang `python/oai-app-variation.py` dependency mula sa mga Python sample at requirements ng aralin.
  (`images.create_variation` Napatunayan `gpt-image`).
- Nagsagawa ng
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- end-to-end na pagsubok laban sa naka-deploy na `requests` modelo at kinumpirmang nakakagawa ng PNG ang daloy ng pag-decode at pag-save ng base64. Napatunayang valid na JSON ang mga notebook.

### — Pag-update ng Default na Modelo + Gabay sa Reasoning Model

- Binago `aoai-app.py` Default na modelo ng chat `gpt-image-1.5` sa mga runnable sample,
  dokumento, at configuration ng kurikulum. Dahil ito sa status ng lifecycle ng modelo: sa Microsoft Foundry,/hindi na gagamitin simula 2026-10-01

## [2026-07-14] at ang buong

### pamilya

- **, hindi na gagamitin simula 2026-10-14 `gpt-4o-mini` → `gpt-5-mini`** ay
  Itinitigil na
  `gpt-4o-mini` (samantalang ang) pamilya ng GPT-5 `gpt-4.1` ay Pangkalahatang Magagamit na (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`hindi na gagamitin simula 2027-02-06) . Na-update ang: **inirerekomendang deployment at**, mga command sa pag-deploy **, at mga README para sa mga aralin 04, 06, 07, at 15.
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) Mga Python sample sa Aralin 06** (at mga script sa Aralin 08.)Mga TypeScript
  - `.env.copy`, `00-course-setup/03-providers.md` (at JavaScript sample sa mga aralin 06, 07, at 11, pati ang `az cognitiveservices`
    mga .NET notebook para sa)mga aralin 06 at 07.
  - Mga notebook ng takdang-aralin sa mga aralin 04, 06, 07, at 11 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) mga cell ng code
  - , pati ang / mga halimbawa sa docstring. `.dib` Gabay sa mga parameter ng reasoning model
    bagong
  - ay isang (reasoning)modelo: hindi ito `shared/python/api_utils.py`
    sumusuporta sa
- **, at gumagamit ito ng (chat completions).** `gpt-5-mini` sa halip na *Responses API* . Alinsunod dito: **Inalis ang**
  mula sa mga sample na gumagamit na ngayon bilang default ng `temperature`/`top_p`, at sa README ng RAG sa Aralin 15 `max_completion_tokens` (Nagdagdag ng) /
  `max_output_tokens` (paalala sa Aralin 06 na nagsasaad na) hindi gumagamit ng `max_tokens`mga reasoning model ng
  - prompt engineering + mga reasoning control `temperature`/`top_p`/`max_tokens` sa halip na `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`mga sampling knob, samantalang).
  - ay nananatiling valid sa mga modelong hindi gumagamit ng reasoning **"GPT-4.x, Mistral, Llama, Phi, mga open model `temperature`"** ay hindi ginagamit para sa tutorial ng fine-tuning
    Aralin 18 **Sinusuportahan lang ng GPT-5 ang** reinforcement fine-tuning
    RFT `temperature`/`top_p` ; pinananatili ng walkthrough ng supervised fine-tuning
    (SFT).
- **`gpt-5-mini` sa Aralin 18 ang (, na sumusuporta sa SFT).** at DPO.
  Gumagamit ng Llama model ang mga demo ng Temperature (Upang patuloy na maituro ang)mga modelong tumatanggi sa (, ginagamit ang isang) modelo sa pamamagitan ng endpoint ng Foundry Models. Nagdagdag ng bagong
  `gpt-4.1-mini`variable sa/; binabasa ito ng mga
- **notebook ng Aralin 04 at.** ng `temperature` (sample
  at ginagamit ito)kapag wala, bumabalik sa `Llama-3.3-70B-Instruct` at pinananatili ang kanilang
  `AZURE_INFERENCE_CHAT_MODEL` mga demo. `.env.copy`Mga sample na JS/06 `githubmodels` at .NET na na-update para sa GPT-5
  Inalis ang `06` `js-githubmodels` mula sa mga sample ng GPT-5 (mga sample `Llama-3.3-70B-Instruct`) TypeScript,
  `temperature`/`top_p`/`max_tokens` .NET — na nagtataas din sa
- **upang hindi maputol ang output ng reasoning / . Gumagamit na ngayon ang.** sample ng Llama upang mapanatili ang demo nito ng `temperature`/`top_p`/`max_tokens` temperature. Isinasaad ng
  mga tala na (`06` `recipe-app` + Llama model ang paraan upang `06` `.dib` ipakita ang `MaxOutputTokenCount`
  sa .NET.)Pinanatili `06` `js-githubmodels` kung saan wasto pa rin ang mga ito:
  mga sanggunian sa token-encoding `.dib` mga listahan ng availability sa model catalog, at mga speech model sa Aralin 02 `Azure.AI.Inference` Gumagamit pa rin ang mga sample sa Aralin 20 na
  Mistral `Temperature` at Aralin 21 na
- Meta `gpt-4o-mini` / `gpt-5-mini` ng `tiktoken` dahil para ang mga ito sa
  mga modelong Mistral (`gpt-4o-transcribe`).
- at Llama, na sumusuporta sa mga parameter na iyon. (— Pag-refresh para sa Modernisasyon ng Nilalaman) Malawakang pag-refresh upang matiyak na tumpak ang kurikulum para sa 2026: mga modernong API, kasalukuyang pangalan ng produkto at (modelo, na-update na gabay para sa mga provider, at mga bagong tool para sa karanasan ng developer.) Idinagdag `temperature`/`max_tokens` Seksyon ng Microsoft Agent Framework sa Aralin
  na sumasaklaw sa mga single-chat agent,/mga tool

## [2026-07-06] function calling, Azure OpenAI

Microsoft Foundry
configuration, at orkestrasyon ng workflow para sa maraming agent

### Dokumentado ang Foundry Local bilang isang offline na

- **provider sa device** kasama ng Ollama `17-ai-agents` sa
  at Aralin/Mga workflow ng tuloy-tuloy na integrasyon (— Ipinatutupad ang Ruff + Black sa pinananatiling) module; gabay lamang ang mga ito sa iba pang bahagi ng kurikulum
  , kasama ang advisory na ESLint pass at pytest job. (`SequentialBuilder` / `ConcurrentBuilder`).
- **— Pagsusuri ng CodeQL** Python + JavaScript / TypeScript (at pagsusuri ng dependency sa mga pull request.) Test suite
  `00-course-setup/03-providers.md` sa ilalim ng `19-slm`.
- **— 41 pytest test na sumasaklaw sa nakabahaging utility module.**:
  - `.github/workflows/code-quality.yml` Kasanayan sa paglipat mula Azure OpenAI → Responses API (sa ilalim ng `shared/`
    ginamit upang gabayan ang paglipat ng API.)Binago
  - `.github/workflows/security.yml` Chat Completions API → Responses API (sa lahat ng Python at TypeScript na sample ng chat/, kabilang ang mga aralin 04, 06, 07, 11,) 15, at 18, pati ang mga README ng mga ito.
    x
- **x** x `tests/` x
- **x** x
  `.github/skills/azure-openai-to-responses/` x

### x

- **x** x
  (`client.responses.create(...)` → `response.output_text`)x
  x
- **GitHub Models → Microsoft Foundry Models** sa buong teksto, mga link, at mga sample. Ititigil na ang GitHub Models
  sa katapusan ng Hulyo 2026; nakaturo na ngayon ang mga sample sa catalog ng modelo ng Microsoft Foundry at ginagamit ang
  mga `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` environment variable.
- **`.env.copy`, `AGENTS.md`at dokumentasyon ng provider** na bahagi na ngayon ng Microsoft Foundry
  at itinaas ang default na bersyon ng API sa `2024-10-21`.
- **Mga sample ng TypeScript** (mga aralin 06, 07, 08, 11) ay inilipat mula sa hindi na ginagamit na `@azure/openai`
  beta SDK papunta sa `openai` package (ginagamit ng mga chat app ang Responses API; ginagamit naman ng search app ang
  client para sa embeddings).
- **.mga notebook ng NET** (`dotnet/*.dib`) ginawang pamantayan ang paggamit ng `Azure.AI.OpenAI` **2.1.0**: mga aralin 06 at 07
  ginagamit ang `ChatClient` API, ginagamit naman ng aralin 08 ang `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)at
  ginagamit ng aralin 09 ang `ImageClient` (`GenerateImage`) kasama ng `gpt-image-1`, bilang kapalit ng hindi na ginagamit na
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` mula sa `1.0.0-beta.9`.
- **Pagpapabago sa mga pangalan ng produkto**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (mga aralin 14, 16, 17) at “Bing” → **Microsoft Copilot** (aralin 12), kung saan tumutukoy ang mga iyon sa
  mga kasalukuyang produkto.
- **DevContainer** (`.devcontainer/`) ay kasama na ngayon ang Pylance, Black, Ruff, ESLint, Prettier, at Copilot
  mga extension, pinapagana ang pag-format sa bawat pag-save, at ini-install ang `ruff`, `black`, `mypy`, at `pytest` upang ang mga pagsusuri sa CI
  ay maaaring ulitin nang lokal.
- **Pagbuo ng larawan** (inirerekomenda ng aralin 09 ang) para sa Azure `gpt-image-1` dahil inalis na sa catalog ng Azure ang (Na-update upang ipakita ang natapos nang gawain
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** paglipat ng API, CI, (DevContainer, mga pagsubok
  at kasalukuyang mga katotohanan) awtomatikong ginagawa ng (Azure Co-op Translator ang mga pagsasalin; pinalitan na ng Responses API ang Assistants API
  Naayos).

### nagbabalik na ngayon ng

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` walang lamang string para sa input na puro whitespace sa halip na maglabas ng error na “masyadong maikli”
  alinsunod sa (kaso
  `None` . Natukoy at sinaklaw ito ng bagong hanay ng pagsubok.)Mga sample ng larawan sa Aralin 09
- **— naitama ang mga totoong bug:** at isang variable na natabunan ang `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  module. `openai` Notebook ng RAG sa Aralin 15
- **— inayos ang setup ng client, pinalitan ang inalis na** ng `DataFrame.append`
  , at ginawang makabago ang paggamit sa lumang SDK. `pd.concat`Hindi na ginagamit na
- mga retiradong pangalan ng modelo / pinalitan ng (`gpt-3.5-turbo`, `gpt-35-turbo`) sa mga aktibong sample; pinanatili at nilagyan ng anotasyon ang mga makasaysayang output ng fine-tuning sa aralin 18 `gpt-4o-mini`
  sa halip na isulat muli.
  Hindi na ginagamit na

### Mga tala / Mga sample ng Microsoft Foundry Models

- **na gumagamit ng** SDK `azure-ai-inference` / `@azure-rest/ai-inference`
  — nananatili sa Model Inference API ang mga (`client.complete()`) at `githubmodels-*` sample at mga aralin 19, 20, `js-githubmodels` at 21 — na hindi
  sumusuporta sa Responses API. Sadyang **hindi** inilipat ang mga ito mula sa SDK na iyon.
  sadyang pinanatili kung naaangkop pa rin
- `AzureOpenAI()` ang embeddings at pagbuo ng larawan (dahil hindi saklaw ng paglipat sa Responses API ang mga workflow na iyon.),
  pinananatili ang mga sanggunian kung nakasalalay sa mga ito ang isang paunang nakuwentang embedding index.
- `text-embedding-ada-002` “NET notebooks”

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->