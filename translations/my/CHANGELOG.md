# ပြောင်းလဲမှုမှတ်တမ်း

Generative AI for Beginners သင်ရိုးညွှန်းတမ်းတွင် ပြုလုပ်ခဲ့သော မှတ်သားဖွယ်ပြောင်းလဲမှုအားလုံးကို ဤဖိုင်တွင် မှတ်တမ်းတင်ထားသည်။

ဖော်မတ်ကို [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)ကို အခြေခံထားသည်။ ဤသည်မှာ
ဗားရှင်းသတ်မှတ်ထားသော ဆော့ဖ်ဝဲပက်ကေ့ချ်မဟုတ်ဘဲ သင်ယူရေးသင်ရိုးညွှန်းတမ်းဖြစ်သောကြောင့် မှတ်တမ်းများကို ရက်စွဲအလိုက် အုပ်စုဖွဲ့ထားသည်။

## [2026-12-04] — Lesson 17 အေးဂျင့်ဖွံ့ဖြိုးရေးကို အပ်ဒိတ်လုပ်ခြင်း

### ပြောင်းလဲထားသည်

- Lesson 17 တွင် မူလအသုံးပြုမည့် framework အဖြစ် Microsoft Agent Framework ကို သတ်မှတ်ပြီး အဟောင်း
  executor နှင့် သုတေသနပရောဂျက် သင်ခန်းစာများကို Foundry Models၊ စီမံခန့်ခွဲထားသော agent
  lifecycle များ၊ tool ခွင့်ပြုချက်များ၊ စောင့်ကြည့်လေ့လာနိုင်မှုနှင့် ပညာရေးလုပ်ငန်းစတင်မှု လုပ်ငန်းစဉ်တို့ဖြင့် အစားထိုးခဲ့သည်။
- Entra ID၊ typed tool များ
  နှင့် သိမ်းဆည်းထားသော session များကို အသုံးပြုသည့် Python 3.11+ နမူနာများနှင့် .NET အစားထိုးနမူနာကို ထည့်သွင်းခဲ့ပြီး မျှဝေထားသော setup လမ်းညွှန်နှင့် ပုံ alt စာသားများကို အပ်ဒိတ်လုပ်ခဲ့သည်။
- အလုပ်စဉ်ကို ပြန်လည်ထုတ်လုပ်ရန် လိုအပ်သည့် ဘာသာပြန်များနှင့် ပုံ metadata များကို အမှတ်အသားပြုခဲ့သည်။
  ဘာသာပြန်ထားသောဖိုင်များကို မပြောင်းလဲထားပါ။

## [2026-11-03] — ရပ်ဆိုင်းထားသော Azure AI Inference SDK မှ ပြောင်းရွှေ့ခြင်း

### ပြောင်းလဲထားသည်

- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ကို
  [2026-08-26 တွင် ရပ်ဆိုင်းခဲ့သည်](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  lesson 04၊ 06၊ 07၊ 08၊ 11 နှင့် 21 ရှိ Microsoft Foundry Models နမူနာများသည် (`githubmodels-*` နှင့်
  `js-githubmodels`) ယခု တည်ငြိမ်သော `openai` SDK ကို Foundry `/openai/v1/` endpoint နှင့် အသုံးပြုသည်-
  `client.responses.create()` အတွက် `gpt-5-mini`နှင့် `client.chat.completions.create()` အတွက်
  Llama `temperature` သရုပ်ပြမှုများနှင့် lesson 21 ရှိ Llama မော်ဒယ်များ။ Lesson 11 ၏ JS tool-calling နမူနာတွင် ယခု
  Responses API `function_call` / `function_call_output` item များကို အသုံးပြုသည်။
- `AZURE_INFERENCE_ENDPOINT` ယခု Foundry resource အခြေခံ URL ဖြစ်သည်
  (`https://<resource-name>.services.ai.azure.com`နောက်ဆက်တွဲ `/models` မပါဘဲ); နမူနာများက ထပ်ဖြည့်သည် `/openai/v1/`.
- ဖယ်ရှားခဲ့သည် `azure-ai-inference` မှ `requirements.txt`, `pyproject.toml`နှင့် dev container
  ပတ်ဝန်းကျင်မှလည်းကောင်း၊ `@azure-rest/ai-inference` / `@azure/core-auth` root နှင့်
  `js-githubmodels` `package.json` ဖိုင်များမှလည်းကောင်း။ Python `openai` အနည်းဆုံးဗားရှင်းကို `>=1.66.0` (Responses API).

## [2026-07-16] — အကြောင်းအရာအတည်ပြုခြင်း + Lesson 09 ပုံပိုင်ဆိုင်မှုများ

### ပြောင်းလဲထားသည်

- **Lesson 10 (low-code AI အက်ပ်များ):** အသုံးမပြုတော့သော `docs.microsoft.com/powerapps/...` Dataverse
  လင့်ခ်နှစ်ခုကို လက်ရှိ `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (အွန်လိုင်းတွင် အတည်ပြုထားသော).
- **Lesson 17 (AI အေးဂျင့်များ):** ခေတ်မမီတော့သော မော်ဒယ်နမူနာတစ်ခု (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) နှင့် Agent Framework နမူနာရှိ placeholder deployment အမည်တစ်ခုကို ခေတ်မီအောင် ပြင်ဆင်ခဲ့သည်
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Root `README.md`:** ပျောက်နေသော `?WT.mc_id=academic-105485-koreyst` ခြေရာခံ ID ကို
  *Microsoft for Startups* လင့်ခ်တွင် ထည့်သွင်းခဲ့သည်။
- **Lesson 09 ပုံပိုင်ဆိုင်မှုများကို** ဤမော်ဒယ်ဖြင့် ပြန်လည်ထုတ်လုပ်ခဲ့သည်- `gpt-image` မော်ဒယ် `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`နှင့်
  `images/startup.png` (တည်းဖြတ်မှုနမူနာ၏ မတိုင်မီ/နှင့် ပြီးနောက်ပုံများကို အမှန်တကယ်
  `client.images.edit` ထုတ်လုပ်ထားသော mask ဖြင့် ခေါ်ဆိုမှုမှ ရရှိခဲ့သည်).

### အတည်ပြုထားသည်

- lesson 01၊ 03၊ 05၊ 12၊ 14 နှင့် 16 တို့၏ README များကို စစ်ဆေးခဲ့သည် — အားလုံး လက်ရှိအခြေအနေဖြစ်သည် (မှန်ကန်သော Microsoft Foundry
  အမည်သတ်မှတ်မှုနှင့် လင့်ခ်များ)ဖြစ်ပြီး ပြောင်းလဲရန် မလိုအပ်ပါ။
- repository အတွင်းရှိ markdown ဖိုင် 41 ဖိုင်လုံးကို အပြည့်အဝ စစ်ဆေးခဲ့သည် (ဘာသာပြန်များကို ချန်လှပ်ထားသည်) အောက်ပါတို့အတွက်
  အသုံးမပြုတော့သော စာရွက်စာတမ်းလမ်းကြောင်းများ၊ `/en-us/` Microsoft locale များ၊ ခေတ်မမီတော့သော ထုတ်ကုန်/မော်ဒယ်အမည်များ၊ ပျောက်နေသော ခြေရာခံ
  ID များနှင့် ပျက်နေသော ဆက်စပ်လင့်ခ်များ/နှင့် ပုံများ။ တစ်ခုတည်းသော *Microsoft for Startups* ခြေရာခံ ID ကွာဟချက်ကိုသာ
  ပြင်ဆင်ရန်လိုကြောင်း တွေ့ရှိခဲ့သည်။ အခြားသတိပေးချက်အားလုံးသည် မှားယွင်းစွာ အပြုသဘောပြထားခြင်းဖြစ်ကြောင်း အတည်ပြုခဲ့သည် (အလိုအလျောက်ထုတ်ပေးသော ဘာသာပြန်လင့်ခ်များ၊
  မှတ်ချက်ပေးပိတ်ထားသော placeholder များနှင့် တတိယပါတီ `/en/` ဖွဲ့စည်းပုံဆိုင်ရာ URL များ).

## [2026-07-15] — Lesson 09 (ပုံအက်ပ်များ) GPT Image Models အတွက် ပြန်လည်ရေးသားခြင်း

### ပြောင်းလဲထားသည်

- **lesson 09 "Building Image Generation Applications" ကို လက်ရှိ"** မော်ဒယ်မျိုးဆက် **`gpt-image`**
  အပေါ် အခြေခံ၍ ပြန်လည်ရေးသားခဲ့သည် (မူလသတ်မှတ်ထားသည့် **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` အထွေထွေရရှိနိုင်မှုသို့ ရောက်ရှိပြီးဖြစ်သည်)ဖြင့် အစားထိုးကာ
  အဟောင်း DALL·E 2/3 အကြောင်းအရာများကို ပြင်ဆင်ခဲ့သည်။ အဓိကပြင်ဆင်ချက်များ-
  - `gpt-image` မော်ဒယ်များက ပုံကို **base64 (`b64_json`)**, အဖြစ် ပြန်ပေးပြီး URL အဖြစ်မဟုတ်ပါ။ နမူနာအားလုံးကို အောက်ပါအတိုင်း အပ်ဒိတ်လုပ်ခဲ့သည်
    `base64.b64decode(...)` ဒေါင်းလုဒ်ဆွဲမည့်အစား `url` ကို အသုံးပြုသည် `requests`.
  - ပုံ API ဗားရှင်းကို မြှင့်တင်ခဲ့သည် `2025-04-01-preview`.
  - ဖန်တီးထားသော "temperature" အပိုင်းကို ဖယ်ရှားခဲ့သည် (ပုံမော်ဒယ်များတွင် `temperature`) မပါဝင်ပါ၊ ထို့ပြင်
    DALL·E-2 သီးသန့် ပုံ **ပြောင်းလဲမှုများ** အကြောင်းအရာကို **ပုံတည်းဖြတ်ခြင်း** (mask/inpainting) အပိုင်းဖြင့် အစားထိုးခဲ့သည်။
  - အပ်ဒိတ်လုပ်ခဲ့သည် `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`နှစ်ခုစလုံး၊
    တာဝန်ပေးထားသော notebook များ (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)နှင့် .NET `.dib` notebook ကိုလည်း။

### ဖယ်ရှားခဲ့သည်

- အသုံးမပြုတော့သော `python/aoai-app-variation.py` နှင့် `python/oai-app-variation.py` နမူနာများကို ဖျက်ခဲ့သည်
  (`images.create_variation` သည် DALL·E-2 သီးသန့်ဖြစ်ပြီး `gpt-image`).
- ဖယ်ရှားထားသော temperature နှိုင်းယှဉ်မှုအပိုင်းနှင့် သက်ဆိုင်သည့် အသုံးမပြုတော့သော ပုံပိုင်ဆိုင်မှု ၄ ခုကို ဖျက်ခဲ့သည်
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- မလိုအပ်သော `requests` မှီခိုမှုကို lesson ၏ Python နမူနာများနှင့် requirements မှ ဖယ်ရှားခဲ့သည်။

### အတည်ပြုထားသည်

- အဆုံးမှအစအထိ စမ်းသပ်ခဲ့သည် `aoai-app.py` အသုံးပြုနေသော `gpt-image-1.5` မော်ဒယ်ဖြင့် စမ်းသပ်ပြီး base64
  decode/နှင့် သိမ်းဆည်းမှုလုပ်ငန်းစဉ်က PNG ဖိုင်ကို ထုတ်ပေးကြောင်း အတည်ပြုခဲ့သည်။ Notebook များသည် မှန်ကန်သော JSON ဖြစ်ကြောင်း အတည်ပြုခဲ့သည်။

## [2026-07-14] — မူလမော်ဒယ်အပ်ဒိတ် + Reasoning Model လမ်းညွှန်

### ပြောင်းလဲထားသည်

- **မူလသတ်မှတ်ထားသော chat မော်ဒယ် `gpt-4o-mini` → `gpt-5-mini`** သင်ရိုးညွှန်းတမ်းတစ်လျှောက် လုပ်ဆောင်နိုင်သော နမူနာများတွင်၊
  စာရွက်စာတမ်းများနှင့် ဖွဲ့စည်းပုံသတ်မှတ်ချက်များကို အပ်ဒိတ်လုပ်ခဲ့သည်။ Microsoft Foundry တွင် မော်ဒယ်၏ သက်တမ်းအခြေအနေကြောင့် ဤပြောင်းလဲမှုကို ပြုလုပ်ခဲ့သည်။
  `gpt-4o-mini` (2026-10-01 တွင် ရပ်ဆိုင်းမည်) နှင့် မျိုးဆက်တစ်ခုလုံး `gpt-4.1` မျိုးဆက် (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`သည် 2026-10-14 တွင် ရပ်ဆိုင်းမည်) ဖြစ်ပြီး **ရပ်ဆိုင်းရန် စီစဉ်ထားသည်**, ဖြစ်သော်လည်း **GPT-5 မျိုးဆက်
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) သည် ယေဘုယျအသုံးပြုနိုင်ပြီဖြစ်သည်** (2027-02-06 တွင် ရပ်ဆိုင်းမည်). အောက်ပါတို့ကို အပ်ဒိတ်လုပ်ခဲ့သည်-
  - `.env.copy`, `00-course-setup/03-providers.md` (အကြံပြုထားသော deployment နှင့် `az cognitiveservices`
    deploy ညွှန်ကြားချက်များ)နှင့် lesson 04၊ 06၊ 07၊ 15 တို့၏ README များ။
  - lesson 06 ရှိ Python နမူနာများ (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) နှင့် lesson 08 ရှိ script များ။
  - TypeScript / lesson 06၊ 07၊ 11 ရှိ JavaScript နမူနာများနှင့် `.dib` အတွက် .NET notebook များ
    lesson 06 နှင့် 07။
  - lesson 04၊ 06၊ 07၊ 11 ရှိ တာဝန်ပေးထားသော notebook များ (ကုဒ်ဆဲလ်များ)နှင့် `shared/python/api_utils.py`
    docstring နမူနာများ။
- **Reasoning model ပါရာမီတာ လမ်းညွှန် (အသစ်).** `gpt-5-mini` သည် *reasoning* မော်ဒယ်ဖြစ်သည်။ ၎င်းသည် **မ**
  ပံ့ပိုးပါ `temperature`/`top_p`နှင့် အသုံးပြုသည် `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) အစား `max_tokens`ဖြစ်သည်။ ထို့ကြောင့်-
  - ဖယ်ရှားခဲ့သည် `temperature`/`top_p`/`max_tokens` ယခု မူလသတ်မှတ်ထားသော နမူနာများမှ `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`နှင့် lesson 15 RAG README).
  - ထည့်သွင်းခဲ့သည် **"Reasoning model များသည် `temperature`"** ဟူသော မှတ်ချက်ကို lesson 06 တွင် ထည့်သွင်းရှင်းပြထားပြီး
    reasoning model များကို **prompt engineering + reasoning controls** ဖြင့် လမ်းညွှန်ရပြီး
    sampling ချိန်ညှိချက်များဖြင့် မဟုတ်ကြောင်း၊ သို့သော် `temperature`/`top_p` များသည် reasoning မဟုတ်သော မော်ဒယ်များတွင် ဆက်လက်အသုံးပြုနိုင်ကြောင်း
    (GPT-4.x၊ Mistral၊ Llama၊ Phi၊ open model များ).
- **`gpt-5-mini` fine-tuning သင်ခန်းစာအတွက် အသုံးမပြုပါ (lesson 18).** GPT-5 သည်
  reinforcement fine-tuning (RFT)ကိုသာ ပံ့ပိုးသည်။ lesson 18 ရှိ supervised fine-tuning (SFT) လမ်းညွှန်တွင်
  `gpt-4.1-mini`ကို ဆက်လက်အသုံးပြုထားသည်။ ၎င်းသည် SFT ကို ပံ့ပိုးပြီး/DPO ကိုလည်း ပံ့ပိုးသည်။
- **Temperature သရုပ်ပြမှုများတွင် Llama မော်ဒယ်ကို အသုံးပြုသည်.** သင်ကြားမှုကို ဆက်လက်ထိန်းသိမ်းရန် `temperature` (reasoning model များက
  ငြင်းပယ်သည့်)အကြောင်း၊ `Llama-3.3-70B-Instruct` မော်ဒယ်ကို Foundry Models endpoint မှတစ်ဆင့် အသုံးပြုထားသည်။ အသစ်တစ်ခု
  `AZURE_INFERENCE_CHAT_MODEL` variable ကို `.env.copy`ထည့်သွင်းခဲ့သည်။ lesson 04 ၏/06 `githubmodels` notebook များနှင့်
  နမူနာက `06` `js-githubmodels` ၎င်းကို ဖတ်ယူသည် (မရှိပါက `Llama-3.3-70B-Instruct`) နှင့် ၎င်းတို့၏
  `temperature`/`top_p`/`max_tokens` သရုပ်ပြမှုများကို ဆက်လက်ထားရှိသည်။
- **JS / နှင့် .NET နမူနာများကို GPT-5 အတွက် အပ်ဒိတ်လုပ်ခဲ့သည်.** ဖယ်ရှားခဲ့သည် `temperature`/`top_p`/`max_tokens` GPT-5
  နမူနာများမှ (`06` `recipe-app` TypeScript၊ `06` `.dib` .NET မှ — ၎င်းက `MaxOutputTokenCount`
  reasoning output ကို ဖြတ်တောက်မသွားစေရန်)ဖြစ်သည်။ `06` `js-githubmodels` နမူနာတွင် Llama ကို အသုံးပြုထားပြီး ၎င်း၏
  temperature သရုပ်ပြမှုကို ဆက်လက်ထားရှိသည်။ `.dib` တွင် ရှင်းပြထားသည်မှာ `Azure.AI.Inference` + Llama မော်ဒယ်ကို အသုံးပြုခြင်းသည် .NET တွင်
  သရုပ်ပြရန် `Temperature` နည်းလမ်းဖြစ်သည်။
- မပြောင်းလဲဘဲ ထားခဲ့သည် `gpt-4o-mini` / `gpt-5-mini` မှန်ကန်နေဆဲဖြစ်သည့် နေရာများတွင်- `tiktoken` token encoding
  ရည်ညွှန်းချက်များ၊ မော်ဒယ်ကတ်တလောက် ရရှိနိုင်မှုစာရင်းများနှင့် lesson 02 ၏ speech မော်ဒယ်များ (`gpt-4o-transcribe`).
- lesson 20 ရှိ (Mistral) နှင့် lesson 21 ရှိ (Meta) နမူနာများတွင် `temperature`/`max_tokens` ကို ဆက်လက်ထားရှိသည်၊ အကြောင်းမှာ ၎င်းတို့သည်
  Mistral/နှင့် ထိုပါရာမီတာများကို ပံ့ပိုးသော Llama မော်ဒယ်များအတွက်ဖြစ်သောကြောင့်။

## [2026-07-06] — အကြောင်းအရာခေတ်မီရေး ပြန်လည်ပြင်ဆင်မှု

2026 ခုနှစ်အတွက် သင်ရိုးညွှန်းတမ်း တိကျမှန်ကန်နေစေရန် ကျယ်ကျယ်ပြန့်ပြန့် ပြန်လည်ပြင်ဆင်ခဲ့သည်။ ခေတ်မီ API များ၊ လက်ရှိထုတ်ကုန်အမည်များနှင့်
မော်ဒယ်အမည်များ၊ အပ်ဒိတ်လုပ်ထားသော ဝန်ဆောင်မှုပေးသူ လမ်းညွှန်ချက်များနှင့် developer အတွေ့အကြုံတိုးတက်စေမည့် ကိရိယာအသစ်များကို ထည့်သွင်းခဲ့သည်။

### ထည့်သွင်းခဲ့သည်

- **Microsoft Agent Framework** အပိုင်းကို lesson `17-ai-agents` တွင် ထည့်သွင်းခဲ့ပြီး single chat agent များ၊
  tool များ၊/function calling၊ Azure OpenAI (Microsoft Foundry) ဖွဲ့စည်းပုံသတ်မှတ်မှုနှင့် multi-agent
  လုပ်ငန်းစဉ်ညှိနှိုင်းမှုတို့ကို လွှမ်းခြုံထားသည် (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** အင်တာနက်မလိုဘဲ အသုံးပြုနိုင်သော / စက်ပေါ်တွင် လုပ်ဆောင်သည့် ဝန်ဆောင်မှုပေးသူအဖြစ် (Ollama နှင့်အတူ) ထည့်သွင်းဖော်ပြခဲ့သည်
  `00-course-setup/03-providers.md` နှင့် lesson `19-slm`.
- **ဆက်လက်ပေါင်းစည်းမှု လုပ်ငန်းစဉ်များ**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (ထိန်းသိမ်းထားသော `shared/`
    module တွင် မဖြစ်မနေ အသုံးပြုရပြီး သင်ရိုးညွှန်းတမ်း၏ အခြားနေရာများတွင် အကြံပြုချက်အဖြစ် အသုံးပြုသည်)၊ အကြံပြုချက်အဖြစ် ESLint စစ်ဆေးမှုတစ်ခုနှင့် pytest အလုပ်တစ်ခုလည်း ပါဝင်သည်။
  - `.github/workflows/security.yml` — CodeQL ခွဲခြမ်းစိတ်ဖြာမှု (Python + JavaScript/TypeScript) နှင့်
    pull request များတွင် မှီခိုမှုများကို စစ်ဆေးသုံးသပ်ခြင်း။
- **စမ်းသပ်မှုအစုံ** အောက်တွင် `tests/` — မျှဝေသုံးစွဲသော utility module ကို လွှမ်းခြုံသည့် pytest စမ်းသပ်မှု 41 ခု။
- **Azure OpenAI → Responses API ပြောင်းရွှေ့မှု ကျွမ်းကျင်မှု** အောက်တွင်
  `.github/skills/azure-openai-to-responses/` API ပြောင်းရွှေ့မှုကို လမ်းညွှန်ရန် အသုံးပြုခဲ့သည်။

### ပြောင်းလဲထားသည်

- **Chat Completions API → Responses API** Python နှင့် TypeScript chat နမူနာအားလုံးတွင်
  (`client.responses.create(...)` → `response.output_text`)lesson 04၊ 06၊ 07၊ 11၊
  15 နှင့် 18 အပြင် ၎င်းတို့၏ README များလည်း ပါဝင်သည်။
- **GitHub Models → Microsoft Foundry Models** စာသားအကြောင်းအရာများ၊ လင့်ခ်များနှင့် နမူနာများတစ်လျှောက်။ GitHub Models
  သည် ၂၀၂၆ ခုနှစ် ဇူလိုင်လကုန်တွင် ရပ်ဆိုင်းမည်ဖြစ်သောကြောင့် နမူနာများကို ယခုအခါ Microsoft Foundry မော်ဒယ်ကတ်တလောက်သို့ ညွှန်ပြပြီး အသုံးပြုသည်
  the `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` environment variables များ။
- **`.env.copy`, `AGENTS.md`, နှင့် provider စာရွက်စာတမ်းများ** Azure OpenAI သည် ယခုအခါ Microsoft Foundry ၏ အစိတ်အပိုင်းဖြစ်ကြောင်း ထင်ဟပ်စေရန် အပ်ဒိတ်လုပ်ထားပြီး မူလ API ဗားရှင်းကိုလည်း မြှင့်တင်ထားသည်
  Microsoft Foundry ၏ အစိတ်အပိုင်းဖြစ်ကြောင်း ထင်ဟပ်စေရန်နှင့် မူလ API ဗားရှင်းကို `2024-10-21`.
- **TypeScript နမူနာများ** (သင်ခန်းစာ 06၊ 07၊ 08၊ 11) အသုံးမပြုတော့ရန် သတ်မှတ်ထားသော `@azure/openai`
  beta SDK မှ `openai` ပက်ကေ့ချ်သို့ ပြောင်းရွှေ့ထားသည် (chat အက်ပ်များသည် Responses API ကို အသုံးပြုကြပြီး search အက်ပ်သည်
  embeddings client ကို အသုံးပြုသည်).
- **..NET မှတ်စုစာအုပ်များ** (`dotnet/*.dib`) စံသတ်မှတ်အသုံးပြုထားသည် `Azure.AI.OpenAI` **2.1.0**: သင်ခန်းစာ 06 နှင့် 07
  ကို အသုံးပြုပြီး `ChatClient` API ကို အသုံးပြုသည်၊ သင်ခန်းစာ 08 က `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)ကို အသုံးပြုပြီး၊
  သင်ခန်းစာ 09 က `ImageClient` (`GenerateImage`) ကို အသုံးပြုကာ `gpt-image-1`မူလ
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` မှ `1.0.0-beta.9`.
- **ထုတ်ကုန်အမည်များကို ခေတ်မီစေရန် ပြင်ဆင်ခြင်း**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (သင်ခန်းစာ 14၊ 16၊ 17) နှင့် “Bing” → **Microsoft Copilot** (သင်ခန်းစာ 12)၌ ၎င်းတို့သည်
  လက်ရှိထုတ်ကုန်များကို ရည်ညွှန်းသည့် နေရာများတွင်။
- **DevContainer** (`.devcontainer/`) ယခုအခါ Pylance, Black, Ruff, ESLint, Prettier နှင့် Copilot
  extension များ ပါဝင်လာပြီး၊ save လုပ်ချိန်တွင် format လုပ်ခြင်းကို ဖွင့်ထားကာ `ruff`, `black`, `mypy`တို့ကို ထည့်သွင်းပေးသည်၊ ထို့ကြောင့် `pytest` CI
  စစ်ဆေးမှုများကို စက်တွင်းတွင် ပြန်လည်လုပ်ဆောင်နိုင်သည်။
- **ပုံထုတ်လုပ်ခြင်း** (သင်ခန်းစာ 09) အကြံပြုထားသည် `gpt-image-1` Azure အတွက် (Azure ကတ်တလောက်မှ ဖယ်ရှားလိုက်သည်
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** ပြီးစီးခဲ့သော လုပ်ဆောင်ချက်များကို ထင်ဟပ်စေရန် အပ်ဒိတ်လုပ်ထားသည် (API ပြောင်းရွှေ့မှု၊ CI၊
  DevContainer၊ စမ်းသပ်မှုများ) နှင့် လက်ရှိအချက်အလက်များ (ဘာသာပြန်ချက်များကို အလိုအလျောက် ထုတ်လုပ်ပေးသည်
  Azure Co-op Translator က၊ Assistants API ကို Responses API ဖြင့် အစားထိုးထားသည်).

### ပြင်ဆင်ပြီး

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` ယခုအခါ ပြန်ပေးသည်
  နေရာလွတ်များသာ ပါဝင်သော input အတွက် “တိုလွန်းသည်” ဟူသော အမှားကို ပြသမည့်အစား အလွတ်စာကြောင်းတစ်ခု (နှင့် ကိုက်ညီသည်
  `None` ကိစ္စ). တွေ့ရှိပြီး စမ်းသပ်မှုအစုအသစ်တွင် စစ်ဆေးထားသည်။
- **သင်ခန်းစာ 09 ၏ ပုံနမူနာများ** — အမှန်တကယ်ရှိသော ချို့ယွင်းချက်များကို ပြင်ဆင်ထားသည်။ `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  နှင့် `openai` မော်ဂျူးကို ဖုံးကွယ်သွားစေသော ကိန်းရှင်တစ်ခု။
- **သင်ခန်းစာ 15 ၏ RAG မှတ်စုစာအုပ်** — client စတင်ပြင်ဆင်မှုကို ပြုပြင်ပြီး၊ ဖယ်ရှားလိုက်သော `DataFrame.append`
  ကို `pd.concat`ဖြင့် အစားထိုးကာ မူလ SDK အသုံးပြုပုံကို ခေတ်မီအောင် ပြင်ဆင်ထားသည်။
- အသုံးမပြုတော့ရန် သတ်မှတ်ထားသော / ရပ်ဆိုင်းထားသော မော်ဒယ်အမည်များကို (`gpt-3.5-turbo`, `gpt-35-turbo`) ဖြင့် အစားထိုးထားသည် `gpt-4o-mini`
  လက်ရှိနမူနာများတွင်၊ သင်ခန်းစာ 18 ရှိ သမိုင်းဝင် fine-tuning ရလဒ်များကိုမူ ထိန်းသိမ်းပြီး မှတ်ချက်များ ထည့်ထားသည်
  ပြန်လည်ရေးသားမည့်အစား။

### အသုံးမပြုတော့ရန် သတ်မှတ်ထားသော / မှတ်ချက်များ

- **Microsoft Foundry Models နမူနာများ** ကို အသုံးပြုသော `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` နှင့် `js-githubmodels` နမူနာများ၊ သင်ခန်းစာ 19၊ 20၊
  နှင့် 21 — တို့သည် Model Inference API ကို ဆက်လက်အသုံးပြုနေပြီး ၎င်းသည် **မ** Responses API ကို ပံ့ပိုးပါ။ ထိုနမူနာများကို
  ရည်ရွယ်ချက်ရှိရှိ ထို SDK ပေါ်တွင် ဆက်လက်ထားရှိထားသည်။
- `AzureOpenAI()` သင့်လျော်နေသေးသည့်နေရာများတွင် ရည်ရွယ်ချက်ရှိရှိ ဆက်လက်ထိန်းသိမ်းထားသည် (embeddings နှင့် ပုံထုတ်လုပ်ခြင်း),
  အကြောင်းမှာ ထိုလုပ်ငန်းစဉ်များသည် Responses API သို့ ပြောင်းရွှေ့မှုတွင် မပါဝင်သောကြောင့်ဖြစ်သည်။
- `text-embedding-ada-002` ကြိုတင်တွက်ချက်ထားသော embedding အညွှန်းကိန်းက ၎င်းတို့အပေါ် မူတည်နေသည့်နေရာများတွင် ကိုးကားချက်များကို ဆက်လက်ထိန်းသိမ်းထားသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->