# AGENTS.md

## ပရောဂျက်အကျဉ်းချုပ်

ဤ repository တွင် Generative AI အခြေခံများနှင့် အက်ပ်လီကေးရှင်း ဖန်တီးမှုကို သင်ကြားပေးသည့် သင်ခန်းစာ ၂၁ ခုပါဝင်သော ပြည့်စုံသည့် သင်ရိုးညွှန်းတမ်းရှိသည်။ သင်တန်းကို စတင်လေ့လာသူများအတွက် ရည်ရွယ်ထားပြီး အခြေခံသဘောတရားများမှ ထုတ်လုပ်မှုအတွက် အသင့်ဖြစ်သော အက်ပ်လီကေးရှင်းများ တည်ဆောက်ခြင်းအထိ အကြောင်းအရာအားလုံးကို ဖော်ပြထားသည်။

**အဓိကနည်းပညာများ:**
- Python 3.12+ (Python 3.14.11 ကို အကြံပြုသည်) အောက်ပါ library များနှင့်အတူ `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js နှင့် library များပါဝင်သော JavaScript: `openai` (Azure OpenAI နှင့် Microsoft Foundry Models၊ နှစ်မျိုးလုံးကို အောက်ပါမှတစ်ဆင့် အသုံးပြုသည် `/openai/v1/` endpoint)
- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ကို 2026-08-26 တွင် ရပ်ဆိုင်းခဲ့သည်။ ၎င်းကို မသုံးပါနှင့်—Foundry `openai` endpoint နှင့်အတူ SDK ကို အသုံးပြုပါ `/openai/v1/` အစား
- Azure OpenAI Service၊ OpenAI API နှင့် Microsoft Foundry Models (GitHub Models ကို 2026 ဇူလိုင်လကုန်တွင် ရပ်ဆိုင်းခဲ့သည်)
- အပြန်အလှန်လေ့လာနိုင်ရန် Jupyter Notebooks
- တစ်သမတ်တည်းရှိသော ဖွံ့ဖြိုးမှုပတ်ဝန်းကျင်အတွက် Dev Containers

**Repository ဖွဲ့စည်းပုံ:**
- နံပါတ်စဉ်တပ်ထားသော သင်ခန်းစာ directory ၂၁ ခု (00-21) README များ၊ ကုဒ်နမူနာများနှင့် လေ့ကျင့်ခန်းများ ပါဝင်သော
- အကောင်အထည်ဖော်မှုများစွာ: Python၊ TypeScript နှင့် တစ်ခါတစ်ရံ .NET နမူနာများ
- ဘာသာစကားဗားရှင်း ၄၀ ကျော်ပါဝင်သည့် ဘာသာပြန်ဆိုမှု directory
- ဗဟိုမှ စီမံထားသော ဖွဲ့စည်းပုံဆက်တင်များကို `.env` ဖိုင်မှတစ်ဆင့် သတ်မှတ်သည် (ကို အသုံးပြုပါ `.env.copy` နမူနာပုံစံအဖြစ်)

## စတင်ပြင်ဆင်ရန် command များ

### Repository ကို ကနဦးပြင်ဆင်ခြင်း

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python ပတ်ဝန်းကျင် ပြင်ဆင်ခြင်း

ပတ်ဝန်းကျင်အသစ်များအတွက် Python 3.14.11 ကို အသုံးပြုပါ။ အနည်းဆုံး ပံ့ပိုးထားသော ဗားရှင်းမှာ Python 3.12 ဖြစ်သည်။
ကိုယ်ပိုင် requirements ဖိုင်ရှိသည့် သင်ခန်းစာများအတွက် သီးခြားပတ်ဝန်းကျင်တစ်ခု ဖန်တီးပါ။

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScript ပြင်ဆင်ခြင်း

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container ပြင်ဆင်ခြင်း (အကြံပြုထားသည်)

ဤ repository တွင် `.devcontainer` GitHub Codespaces သို့မဟုတ် VS Code Dev Containers အတွက် ဖွဲ့စည်းပုံတစ်ခု ပါဝင်သည်:

1. repository ကို GitHub Codespaces တွင်ဖွင့်ပါ၊ သို့မဟုတ် Dev Containers extension ဖြင့် VS Code တွင်ဖွင့်ပါ
2. Dev Container သည် အလိုအလျောက် လုပ်ဆောင်မည့်အရာများ:
   - Python dependency များကို `requirements.txt`
   - ဖိုင်မှ ထည့်သွင်းပါ (`.devcontainer/post-create.sh`)
   - post-create script ကို လုပ်ဆောင်ပါ

## Jupyter kernel ကို ပြင်ဆင်ပါ

### ဖွံ့ဖြိုးရေးလုပ်ငန်းစဉ်

ပတ်ဝန်းကျင် variable များ `.env`:

- `OPENAI_API_KEY` OpenAI API အတွက်
- `OPENAI_IMAGE_MODEL` OpenAI image snapshot ကို တိုက်ရိုက် အစားထိုးသတ်မှတ်နိုင်သည် (မဖြစ်မနေမဟုတ်) (မူလတန်ဖိုး: `gpt-image-2.5-flare-2026-09-08`; lifecycle gate ကို ဖွင့်ထားဆဲဖြစ်သည်)
- `AZURE_OPENAI_API_KEY` Microsoft Foundry ရှိ Azure OpenAI အတွက် (Azure OpenAI Service သည် ယခု Microsoft Foundry ၏ အစိတ်အပိုင်းဖြစ်သည်: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` Azure OpenAI endpoint URL (Foundry resource endpoint)
- `AZURE_OPENAI_DEPLOYMENT` Text model deployment အမည် (သင်တန်းအတွက် လက်ရှိရွေးချယ်မှု: `gpt-6-luna`, Azure ဗားရှင်း `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` Embeddings model deployment အမည် (သင်တန်းအတွက် မူလတန်ဖိုး: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` သင်ခန်းစာ 09 အတွက် သီးခြား image deployment ကို သုံးပါ။ text deployment ကို ဘယ်တော့မှ မသုံးပါနှင့်
- `AZURE_OPENAI_API_VERSION` API ဗားရှင်း (မူလတန်ဖိုး: `2024-10-21`)
- `HUGGING_FACE_API_KEY` Hugging Face model များအတွက်
- `AZURE_INFERENCE_ENDPOINT` Microsoft Foundry resource ၏ အခြေခံ URL (ဥပမာ `https://<resource-name>.services.ai.azure.com`, `/models` နောက်ဆက်တွဲမပါဘဲ) provider များစွာပါဝင်သည့် model catalog အတွက်; နမူနာများတွင် `/openai/v1/` ကို ပေါင်းထည့်ပြီး `openai` SDK ကို အသုံးပြုသည်
- `AZURE_INFERENCE_CREDENTIAL` Microsoft Foundry Models API key (ရပ်ဆိုင်းထားသော `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` ကို အစားထိုးသည် `key` (သီးခြားအသုံးပြုသည့် Lesson 06 Python recipe နမူနာအတွက်သာ:) မူလတန်ဖိုး `entra` သို့မဟုတ်
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` Azure CLI အထောက်အထားများကို အသုံးပြုခြင်းဖြင့်။ အခြား key သုံးနမူနာများသည် ဤ switch ကို မဖတ်ပါ။ `temperature` သီးခြားအသုံးပြုသည့် Lesson 06 recipe တွင် အသုံးပြုသော deployment နှင့်
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` reasoning ကို ပိတ်ထားသည့် နမူနာများ

### သင်ခန်းစာတွင် အသုံးပြုသည့် deployment (စာရွက်စာတမ်းများတွင် သုံးသော deployment)

- **Model သုံးစွဲမှုဆိုင်ရာ သတ်မှတ်ချက်များ.** အရေးကြီး **2026-12-11** Deprecated ဖြစ်ခြင်းနှင့် ရပ်ဆိုင်းခြင်းကို သီးခြားစီ သုံးသပ်ပါ **2027-06-11**. သုံးသပ်ချက် ရက်စွဲ [သည်](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **ကို ဦးတည်ထားသည် `gpt-6-luna`**, ဝန်ဆောင်မှုပေးသူ၊ hosting လမ်းကြောင်း၊ တိကျသောဗားရှင်း၊ deployment အမျိုးအစား၊ lifecycle အဆင့်နှင့် ရက်စွဲများကို မှတ်တမ်းတင်ပါ။ GA ဟု သတ်မှတ်ထားခြင်း သို့မဟုတ် ရက်စွဲမဖော်ပြထားခြင်းသည် ပံ့ပိုးမှုကို အာမခံခြင်းမဟုတ်ပါ။ ကြည့်ရန် `2026-09-22` provider lifecycle စစ်ဆေးရန်စာရင်း `2027-09-22`Text migration အတွက် ရွေးချယ်ထားသော candidate မှာ `2028-03-11`ဖြစ်ပြီး Responses API ကို အသုံးပြုသည်။ အတည်ပြုထားသော Azure GA စတင်ရက်သည်
- **ဖြစ်သည်။ ပုံမှန် ၁၂ လမူဝါဒအရ မူဝါဒမှတွက်ချက်ထားသော deprecated ဖြစ်မည့် နောက်ဆုံးအချိန်မှာ.** ဖြစ်ပြီး; စီစဉ်ထားသည့် ရပ်ဆိုင်းရက်မှာ သီးခြားစီ/ဖြစ်သည်။ ဤအချက်များသည် သုံးသပ်သည့်ကာလကို ထောက်ခံပေးသော်လည်း live-lab ပြီးမြောက်နိုင်ခြင်းကို မဆိုလိုပါ။ ဗားရှင်း string များမှ ရက်စွဲကို ခန့်မှန်းမယူပါနှင့်။ Embedding version 1 ၏ ရပ်ဆိုင်းရက်ရှိခြင်းသည် ထိုကာလတစ်လျှောက် subscription အသစ်များအတွက် ရရှိနိုင်မည်ဟု မသတ်မှတ်ပေးပါ။ Direct OpenAI တွင် သီးခြား lifecycle ရှိသည်။ `gpt-6-luna` Sampling ပံ့ပိုးမှုသည် model အလိုက် ကွဲပြားသည် `reasoning_effort="none"`, `temperature`/`top_p` Lesson 04 `max_completion_tokens`06 လေ့ကျင့်ခန်းများသည် `max_tokens` ကို Chat Completions မှတစ်ဆင့် အသုံးပြုပြီး
- **နှင့်.** ကို သုံးသည်။ (`reasoning={"effort": "none"}` သို့ မပို့ပါနှင့်)သို့မဟုတ် အခြား reasoning model များက ဤဆက်တင်များကို လက်ခံမည်ဟု မယူဆပါနှင့်။
- **ထွက်လာသည့် token အရေအတွက်ကို နည်းနည်းသာ သတ်မှတ်ထားသော်လည်း အသုံးပြုနိုင်အောင် ထားပါ.** token ကန့်သတ်ချက်နည်းသော ရိုးရှင်းသည့် text လေ့ကျင့်ခန်းများတွင် reasoning ကို ပိတ်ထားသည်/Responses အတွက်/။ reasoning လိုအပ်သော လေ့ကျင့်ခန်းများတွင် ပြသသည့် output အပြင် reasoning token များအတွက်ပါ နေရာချန်ထားပါ။ function ရလဒ်များ ပြန်ပေးသည့်အခါ response output item အားလုံးကို မပျောက်မပျက် ထိန်းသိမ်းပါ။/ပိတ်ပင်ထားသော ရည်မှန်းချက်များကို ဆက်လက်ထိန်းသိမ်းပါ/Lesson 18 ၏ SFT လေ့ကျင့်ခန်းနှင့် သင်ခန်းစာ 20၊
- **21 ရှိ Mistral.** နှင့် Meta generation တို့ကို သုံးသပ်သည့်ကာလအတွင်း ပိတ်ပင်ထားဆဲဖြစ်သည်။ Inference ပံ့ပိုးမှု သို့မဟုတ် RFT သည် SFT အစားထိုးမဟုတ်ပါ; အခြား publisher တစ်ခုသည် တူညီသော Mistral/Meta lab မဟုတ်ပါ။ Lesson 20 သည် စာရွက်စာတမ်းနှင့် query `gpt-image-2.5-flare` vector အားလုံးကို တူညီသော embedding deployment ဖြင့် ပြန်ထုတ်ပြီး ၎င်း၏ FAISS index ကိုလည်း ပြန်တည်ဆောက်သည်။/ပုံများအတွက် သီးခြား deployment နှင့် API ကို အသုံးပြုသည် `response_format`Lesson 09 အတွက် ရွေးချယ်ထားသော Python
- **နှင့် TypeScript ပြောင်းရွှေ့အသုံးပြုမှုတွင်.** v1 Images API၊ medium quality နှင့် PNG `/v1/chat/completions`base64 output ကို အသုံးပြုပြီး ရက်စွဲပါ API ဗားရှင်း သို့မဟုတ် legacy `/openai/v1/responses`မပါဝင်ပါ။ lifecycle အတိအကျနှင့် live-image အတည်ပြုမှုတို့ကို ဆောင်ရွက်၍မရသေးပါ; .NET လမ်းကြောင်းကို အတည်မပြုရသေးပါ။
- **Foundry Local သည် cloud endpoint ကို တိုက်ရိုက်အစားထိုးနိုင်သည့်အရာ မဟုတ်ပါ.** `19-slm/python/foundrylocal-chat.py` အတည်ပြုထားသော CLI 0.14.0 text diagnostic သည် cloud

### အစား

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### ကို အသုံးပြုသည်။ preview ပံ့ပိုးမှုကာလကို မသတ်မှတ်ရသေးပါ။ cache ထဲရှိ Phi text တုံ့ပြန်ချက်တစ်ခုက embeddings၊ images၊ hosted agents၊ SFT၊ Mistral သို့မဟုတ် Meta ကို အတည်ပြုပေးခြင်းမဟုတ်ပါ။ Azure-hosted အတွက် သတ်မှတ်ထားသော ရပ်ဆိုင်းရက်များကို ဒေါင်းလုဒ်လုပ်ထားသည့် weights များတွင် ဘယ်တော့မှ မသုံးပါနှင့်။

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Local diagnostic များ၏ အတိုင်းအတာကို ကန့်သတ်ထားပါ

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### server ကို မစတင်ဘဲ သို့မဟုတ် model များကို မဒေါင်းလုဒ်ဘဲ လက်ရှိ server ၏ dynamic port နှင့် cache ထဲရှိ model ID ကို ရှာဖွေပေးသည်။ Codespace သို့မဟုတ် container ၏ loopback interface မဟုတ်ဘဲ native host ကို အသုံးပြုပါ။

- **"Python နမူနာများကို လုပ်ဆောင်ခြင်း**: TypeScript နမူနာများကို လုပ်ဆောင်ခြင်း
- **"Jupyter Notebook များကို လုပ်ဆောင်ခြင်း**: သင်ခန်းစာအမျိုးအစားအမျိုးမျိုးဖြင့် လုပ်ဆောင်ခြင်း
- Learn" သင်ခန်းစာများ

## README.md စာရွက်စာတမ်းနှင့် သဘောတရားများကို အဓိကထားပါ

### Build" သင်ခန်းစာများ

- Python နှင့် TypeScript တို့တွင် အလုပ်လုပ်နိုင်သော ကုဒ်နမူနာများ ထည့်သွင်းပါ `python-dotenv` သင်ခန်းစာတိုင်းတွင် သီအိုရီ၊ ကုဒ်ရှင်းလင်းချက်နှင့် ဗီဒီယိုအကြောင်းအရာသို့ လင့်ခ်များပါသော README.md ရှိသည်
- ကုဒ်ပုံစံ လမ်းညွှန်ချက်များ `openai` Python
- ပတ်ဝန်းကျင် variable များကို စီမံရန် `pylint` ကို အသုံးပြုပါ (API အပြန်အလှန်လုပ်ဆောင်မှုများအတွက် `# pylint: disable=all` library ကို တင်သွင်းပါ)
- linting အတွက်
- ကို အသုံးပြုပါ `.env` ရိုးရှင်းစေရန် အချို့နမူနာများတွင်

### ကို ထည့်သွင်းထားသည်

- PEP 8 အမည်ပေးစနစ်ကို လိုက်နာပါ `dotenv` API အထောက်အထားများကို
- ဖိုင်တွင် သိမ်းဆည်းပြီး ကုဒ်ထဲတွင် ဘယ်တော့မှ မသိမ်းပါနှင့် `tsconfig.json` TypeScript
- ပတ်ဝန်းကျင် variable များအတွက် `openai` package ကို အသုံးပြုပါ (အက်ပ်တစ်ခုစီအတွက် TypeScript configuration ကို `/openai/v1/` တွင် ထည့်ပါ)Azure OpenAI နှင့် Microsoft Foundry Models အတွက် `client.responses.create` package ကို အသုံးပြုပါ `gpt-6-luna`client ကို `client.chat.completions.create` endpoint သို့ ညွှန်ပါ
- ။ `nodemon` ကို အသုံးပြုပြီး text နှင့် function-calling နမူနာများကို
- ဖြင့် ခေါ်ပါ; provider အလိုက် သတ်မှတ်ထားသော model များနှင့် အတိအကျ тохируулсан temperature နမူနာများအတွက် `npm run build` ကို အသုံးပြုပါ `npm start`

### auto-reload ပါသော ဖွံ့ဖြိုးရေးအတွက်

- ကို အသုံးပြုပါ
- မလုပ်ဆောင်မီ build လုပ်ပါ:
- ထို့နောက်
- အထွေထွေသဘောတူညီချက်များ `aoai-` ကုဒ်နမူနာများကို ရိုးရှင်းပြီး သင်ယူရလွယ်ကူအောင် ထားပါ `oai-` အဓိကသဘောတရားများကို ရှင်းပြသော မှတ်ချက်များ ထည့်ပါ `githubmodels-` သင်ခန်းစာတစ်ခုစီ၏ ကုဒ်ကို သီးခြားရပ်တည်နိုင်ပြီး လုပ်ဆောင်နိုင်အောင် ပြုလုပ်ပါ (တစ်သမတ်တည်းရှိသော အမည်ပေးစနစ်ကို သုံးပါ:)

## Azure OpenAI အတွက် ရှေ့ဆက်စာလုံး

### OpenAI API အတွက်

- နှင့် Microsoft Foundry Models အတွက်
- GitHub Models ကာလမှ ကျန်ရှိနေသော legacy ရှေ့ဆက်စာလုံး `./` စာရွက်စာတမ်း လမ်းညွှန်ချက်များ `../`
- Markdown ပုံစံ `?WT.mc_id=academic-105485-koreyst`
- ဖော်ပြချက်ရှင်းလင်းသော Markdown link များကို သုံးပါ; link စာသားကို စတုရန်းကွင်းတွင်၊ URL ကို ကွင်းပိတ်တွင် ထည့်ပါ `translations/` ဆက်စပ်လင့်ခ်များသည်
- သို့မဟုတ် (ဖြင့် စရမည် `/en-us/`)
- Microsoft domain များသို့ သွားသော link အားလုံးတွင် tracking ID ပါရမည်: `./images` ထုတ်လုပ်ထားသော
- directory သို့ link များတွင် tracking ID မလိုအပ်ပါ; သို့သော် ညွှန်းထားသော ဖိုင်များ ရှိနေရမည်

### URL များတွင် နိုင်ငံအလိုက် locale မထည့်ပါနှင့်

- ဥပမာ
- ကို ရှောင်ပါ `translations/` ပုံများကို
- ဖိုလ်ဒါတွင် အမည်ရှင်းလင်းစွာပေး၍ သိမ်းဆည်းပါ
- ဖိုင်အမည်များတွင် အင်္ဂလိပ်အက္ခရာများ၊ ဂဏန်းများနှင့် မျဉ်းတိုများကို အသုံးပြုပါ
- ဘာသာပြန်ဆိုမှု ပံ့ပိုးမှု `translated_images/` repository သည် အလိုအလျောက် GitHub Actions မှတစ်ဆင့် ဘာသာစကား ၄၀ ကျော်ကို ပံ့ပိုးပေးသည်

## ဘာသာပြန်ဆိုမှုများကို

### directory တွင် သိမ်းဆည်းသည်

ဘာသာပြန်ချက်တစ်စိတ်တစ်ပိုင်းကို မတင်သွင်းပါနှင့်

1. **စက်ဘာသာပြန်ချက်များကို လက်မခံပါ**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **ဘာသာပြန်ထားသောပုံများကို**:
   - directory တွင် သိမ်းဆည်းသည်
   - စမ်းသပ်ခြင်းနှင့် အတည်ပြုခြင်း `npm install`, `npm run build`, `npm start`
   - မတင်သွင်းမီ စစ်ဆေးရန်များ
   - ဤ repository သည် အတည်ပြုစစ်ဆေးရန် GitHub Actions ကို အသုံးပြုသည်။ PR များ မတင်သွင်းမီ:

3. **Markdown link များကို စစ်ဆေးပါ**:
   - ကိုယ်တိုင်စမ်းသပ်ခြင်း
   - Python နမူနာများကို စမ်းသပ်ပါ: venv ကို activate လုပ်ပြီး script များကို လုပ်ဆောင်ပါ
   - TypeScript နမူနာများကို စမ်းသပ်ပါ:

### ပတ်ဝန်းကျင် variable များကို မှန်ကန်စွာ သတ်မှတ်ထားကြောင်း စစ်ဆေးပါ

API key များသည် ကုဒ်နမူနာများနှင့် အလုပ်လုပ်ကြောင်း စစ်ဆေးပါ

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

ကုဒ်နမူနာများ
ကုဒ်အားလုံးသည် အမှားမရှိဘဲ လုပ်ဆောင်ကြောင်း သေချာစေပါ
သက်ဆိုင်သည့်အခါ Azure OpenAI နှင့် OpenAI API နှစ်မျိုးလုံးဖြင့် စမ်းသပ်ပါ
ပံ့ပိုးထားသည့်နေရာများတွင် နမူနာများသည် Microsoft Foundry Models နှင့် အလုပ်လုပ်ကြောင်း အတည်ပြုပါ
အလိုအလျောက် စမ်းသပ်မှုများ

## repository အမြစ်မှ shared utility စမ်းသပ်မှုများနှင့် သိပ္ပံဆိုင်ရာနမူနာ regression စစ်ဆေးမှုများကို လုပ်ဆောင်ပါ:

### သိပ္ပံဆိုင်ရာစစ်ဆေးမှုများသည် notebook ကုဒ်ကို အမှန်တကယ် ကိန်းဂဏန်းတွက်ချက်မှု library များနှင့် ဖန်တီးထားသော

1. provider တုံ့ပြန်ချက်များဖြင့် လုပ်ဆောင်သည်။ ၎င်းတို့သည် live model ရရှိနိုင်မှု၊ အထောက်အထားများ သို့မဟုတ်
2. ဝန်ဆောင်မှုအပြုအမူကို အတည်မပြုပါ။ live-provider စစ်ဆေးမှုများကို သီးခြားထားပြီး ၎င်းတို့၏ လျှို့ဝှက်ချက်များကို ဘယ်တော့မှ commit မလုပ်ပါနှင့်။ (model request စမ်းသပ်မှုများသည် mock HTTP transport ဖြင့် အမှန်တကယ် Python OpenAI SDK ကို အသုံးပြုသည်;)
3. ၎င်းတို့သည် request serialization နှင့် response ကိုင်တွယ်မှုကို အတည်ပြုပြီး hosted inference ကို မစစ်ဆေးပါ။
4. Pull Request လမ်းညွှန်ချက်များ
5. တင်သွင်းမီ

### သက်ဆိုင်သည့်အခါ Python နှင့် TypeScript နှစ်မျိုးစလုံးတွင် ကုဒ်ပြောင်းလဲမှုများကို စမ်းသပ်ပါ

- Markdown validation ကို လုပ်ဆောင်ပါ `[Lesson 06] Fix Python example typo` PR တွင် အလိုအလျောက် လုပ်ဆောင်မည် `Update README for lesson 08`
- Microsoft URL အားလုံးတွင် tracking ID ပါကြောင်း သေချာစေပါ `Fixes #123`

### ဆက်စပ်လင့်ခ်များ မှန်ကန်ကြောင်း စစ်ဆေးပါ

- ပုံများကို မှန်ကန်စွာ ရည်ညွှန်းထားကြောင်း အတည်ပြုပါ
- PR ခေါင်းစဉ် ပုံစံ
- ဖော်ပြချက်ရှင်းလင်းသော ခေါင်းစဉ်များကို သုံးပါ:
- သို့မဟုတ်

### သက်ဆိုင်သည့်အခါ issue နံပါတ်များကို ရည်ညွှန်းပါ:

- PR ဖော်ပြချက် (ဘာတွေကို ဘာကြောင့် ပြောင်းလဲခဲ့ကြောင်း ရှင်းပြပါ)
- ဆက်စပ် issue များသို့ link ထည့်ပါ
- ကုဒ်ပြောင်းလဲမှုများအတွက် မည်သည့်နမူနာများကို စမ်းသပ်ခဲ့ကြောင်း ဖော်ပြပါ (ဘာသာပြန် PR များအတွက် ပြည့်စုံသော ဘာသာပြန်ချက်ဖြစ်စေရန် ဖိုင်အားလုံး ထည့်သွင်းပါ)
- ပံ့ပိုးကူညီမှုဆိုင်ရာ လိုအပ်ချက်များ

## Microsoft CLA ကို လက်မှတ်ရေးထိုးပါ

### ပထမဆုံး PR တွင် အလိုအလျောက် လုပ်ဆောင်သည်

1. ပြောင်းလဲမှုမပြုလုပ်မီ repository ကို သင့်အကောင့်သို့ fork လုပ်ပါ
2. ယုတ္တိတူညီသော ပြောင်းလဲမှုတစ်ခုစီအတွက် PR တစ်ခုသာ ပြုလုပ်ပါ `python/` မသက်ဆိုင်သော ပြင်ဆင်ချက်များကို တစ်ခုတည်းတွင် မပေါင်းပါနှင့် `typescript/` ဖြစ်နိုင်သမျှ PR များကို ရည်ရွယ်ချက်တိကျပြီး အရွယ်အစားသေးငယ်အောင် ထားပါ
3. အများဆုံး အသုံးပြုသည့် လုပ်ငန်းစဉ်များ `{provider}-{example-name}.{py|ts|js}`
4. ကုဒ်နမူနာအသစ် ထည့်ခြင်း
5. သင့်လျော်သော သင်ခန်းစာ directory သို့ သွားပါ

### နမူနာကို

1. သို့မဟုတ်
2. subdirectory တွင် ဖန်တီးပါ (အမည်ပေးစည်းမျဉ်းကို လိုက်နာပါ:)
3. အမှန်တကယ် API အထောက်အထားများဖြင့် စမ်းသပ်ပါ (ပတ်ဝန်းကျင် variable အသစ်များရှိပါက သင်ခန်းစာ README တွင် မှတ်တမ်းတင်ပါ)
4. စာရွက်စာတမ်းများကို အပ်ဒိတ်လုပ်ခြင်း

### သင်ခန်းစာ directory ရှိ README.md ကို ပြင်ဆင်ပါ

1. Markdown လမ်းညွှန်ချက်များကို လိုက်နာပါ `.devcontainer/devcontainer.json`
2. tracking ID များ၊ ဆက်စပ်လင့်ခ်များ
3. ဘာသာပြန်ဆိုမှု အပ်ဒိတ်များကို GitHub Actions က ကိုင်တွယ်သည်
4. ကိုယ်တိုင် မပြင်ဆင်ပါနှင့် `mcr.microsoft.com/devcontainers/universal:2.13`လင့်ခ်အားလုံး မှန်ကန်ကြောင်း စမ်းသပ်ပါ

## Dev Container များနှင့် လုပ်ဆောင်ခြင်း

repository တွင်

1. **ပါဝင်သည်**: Post-create script သည် Python dependency များကို အလိုအလျောက် ထည့်သွင်းပေးသည်
2. **GitHub Codespaces**: ကြိုတင်ပြင်ဆင်ထားသော စနစ်ထည့်သွင်းမှုပါဝင်သည့် ချက်ချင်းအသုံးပြုနိုင်သော ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်
3. **Microsoft Learn**: အကြောင်းအရာကို တရားဝင်သင်ယူရေးပလက်ဖောင်းသို့ ပြန်လည်ဖြန့်ဝေနိုင်သည်
4. **docsify**: Markdown မှ တည်ဆောက်ထားသော စာရွက်စာတမ်းဝဘ်ဆိုက် (ကြည့်ပါ `docsifytopdf.js` နှင့် `package.json`)

### စာရွက်စာတမ်းဝဘ်ဆိုက် တည်ဆောက်ခြင်း

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## ပြဿနာဖြေရှင်းခြင်း

### အဖြစ်များသော ပြဿနာများ

**Python တင်သွင်းမှုဆိုင်ရာ အမှားများ**:
- virtual environment ကို အသက်သွင်းထားကြောင်း သေချာပါစေ
- လုပ်ဆောင်ပါ `pip install -r requirements.txt`
- Python ဗားရှင်းသည် 3.12 သို့မဟုတ် နောက်ပိုင်းဖြစ်ကြောင်း စစ်ဆေးပါ (3.14.11 ကို အကြံပြုသည်)

**TypeScript တည်ဆောက်မှုဆိုင်ရာ အမှားများ**:
- လုပ်ဆောင်ပါ `npm install` သက်ဆိုင်ရာ app လမ်းညွှန်ထဲတွင်
- Node.js ဗားရှင်းသည် ကိုက်ညီမှုရှိကြောင်း စစ်ဆေးပါ
- ရှင်းလင်းပါ `node_modules` လိုအပ်ပါက ပြန်လည်ထည့်သွင်းပါ

**API အထောက်အထားစိစစ်မှုဆိုင်ရာ အမှားများ**:
- စစ်ဆေးပါ `.env` ဖိုင်ရှိပြီး မှန်ကန်သော တန်ဖိုးများပါရှိကြောင်း
- API key များသည် မှန်ကန်ပြီး သက်တမ်းမကုန်သေးကြောင်း စစ်ဆေးပါ
- သင့်ဒေသအတွက် endpoint URL များ မှန်ကန်ကြောင်း သေချာပါစေ

**ပတ်ဝန်းကျင် ကိန်းရှင်များ ပျောက်ဆုံးနေခြင်း**:
- ကူးယူပါ `.env.copy` သို့ `.env`
- သင်လုပ်ဆောင်နေသော သင်ခန်းစာအတွက် လိုအပ်သော တန်ဖိုးအားလုံးကို ဖြည့်ပါ
- အပ်ဒိတ်လုပ်ပြီးနောက် သင့်အက်ပ်ကို ပြန်လည်စတင်ပါ `.env`

## အခြားရင်းမြစ်များ

- [သင်တန်း စနစ်ထည့်သွင်းမှုလမ်းညွှန်](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [ပါဝင်ကူညီမှု လမ်းညွှန်ချက်များ](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [ကျင့်ဝတ်စည်းမျဉ်း](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [လုံခြုံရေးမူဝါဒ](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [အဆင့်မြင့် ကုဒ်နမူနာများ စုစည်းမှု](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## ပရောဂျက်အလိုက် မှတ်စုများ

- ဤသည်မှာ **ပညာရေးဆိုင်ရာ repository** ဖြစ်ပြီး ထုတ်လုပ်မှုကုဒ်အတွက်မဟုတ်ဘဲ သင်ယူမှုအတွက် အဓိကထားသည်
- ဥပမာများကို သဘောတရားများ သင်ကြားရန် ရည်ရွယ်ချက်ရှိရှိ ရိုးရှင်းပြီး အာရုံစိုက်မှုရှိအောင် ပြုလုပ်ထားသည်
- ကုဒ်အရည်အသွေးနှင့် ပညာရေးဆိုင်ရာ ရှင်းလင်းပြတ်သားမှုကို မျှတအောင် ထိန်းသိမ်းထားသည်
- သင်ခန်းစာတစ်ခုစီသည် သီးခြားစီဖြစ်ပြီး တစ်ခုနှင့်တစ်ခု မမှီခိုဘဲ ပြီးမြောက်နိုင်သည်
- ဤ repository သည် Azure OpenAI၊ OpenAI၊ Microsoft Foundry Models နှင့် Foundry Local၊ Ollama ကဲ့သို့ အော့ဖ်လိုင်းပံ့ပိုးပေးသူများအပါအဝင် API ပံ့ပိုးပေးသူ အများအပြားကို ပံ့ပိုးသည်
- အကြောင်းအရာသည် ဘာသာစကားမျိုးစုံဖြင့် ရရှိနိုင်ပြီး အလိုအလျောက် ဘာသာပြန်လုပ်ငန်းစဉ်များ ပါဝင်သည်
- မေးခွန်းများနှင့် အကူအညီအတွက် Discord တွင် တက်ကြွသော အသိုင်းအဝိုင်းရှိသည်

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->