# AGENTS.md

## ပရောဂျက်အကျဉ်းချုပ်

ဤ repository တွင် Generative AI ၏ အခြေခံများနှင့် အက်ပ်လီကေးရှင်း ဖန်တီးမှုကို သင်ကြားပေးသည့် သင်ခန်းစာ ၂၁ ခုပါဝင်သော ပြည့်စုံသည့် သင်ရိုးညွှန်းတမ်းရှိသည်။ အခြေခံသဘောတရားများမှ စတင်ကာ ထုတ်လုပ်မှုအဆင့်အတွက် အသင့်ဖြစ်သော အက်ပ်လီကေးရှင်းများ တည်ဆောက်ခြင်းအထိ အကြောင်းအရာအားလုံးကို လွှမ်းခြုံထားပြီး စတင်လေ့လာသူများအတွက် ရည်ရွယ်ထားသည်။

**အဓိကနည်းပညာများ:**
- Python 3.12+ (Python 3.14.11 ကို အသုံးပြုရန် အကြံပြုသည်) အောက်ပါ library များနှင့်အတူ: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js နှင့် အောက်ပါ library များကို အသုံးပြုသော JavaScript: `openai` (Azure OpenAI နှင့် Microsoft Foundry Models နှစ်မျိုးလုံးကို အောက်ပါ `/openai/v1/` endpoint မှတစ်ဆင့် အသုံးပြုသည်)
- beta ဖြစ်သော `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ကို 2026-08-26 တွင် ရပ်ဆိုင်းခဲ့သည်။ ၎င်းကို မသုံးပါနှင့် — Foundry `openai` endpoint ကို အသုံးပြုသည့် `/openai/v1/` SDK ကိုသာ အသုံးပြုပါ
- Azure OpenAI Service၊ OpenAI API နှင့် Microsoft Foundry Models (GitHub Models ကို 2026 ခုနှစ် ဇူလိုင်လကုန်တွင် ရပ်ဆိုင်းခဲ့သည်)
- အပြန်အလှန် လေ့လာနိုင်ရန် Jupyter Notebooks
- ဖွံ့ဖြိုးတိုးတက်မှုပတ်ဝန်းကျင် တစ်သမတ်တည်းဖြစ်စေရန် Dev Containers

**Repository ဖွဲ့စည်းပုံ:**
- နံပါတ်စဉ်တပ်ထားသော သင်ခန်းစာလမ်းညွှန် ၂၁ ခု (00-21) README များ၊ ကုဒ်နမူနာများနှင့် လေ့ကျင့်ခန်းများ ပါဝင်သည်
- ဘာသာစကားအမျိုးမျိုးဖြင့် အကောင်အထည်ဖော်ထားသည်- Python၊ TypeScript နှင့် တစ်ခါတစ်ရံ .NET နမူနာများ
- ဘာသာစကားဗားရှင်း ၄၀ ကျော်ပါဝင်သော ဘာသာပြန်လမ်းညွှန်
- ဗဟိုမှ စီမံထားသော ဖွဲ့စည်းမှုပုံစံကို `.env` ဖိုင်မှတစ်ဆင့် သတ်မှတ်သည် (ကို `.env.copy` နမူနာပုံစံအဖြစ် အသုံးပြုပါ)

## တပ်ဆင်မှုအတွက် အမိန့်များ

### Repository ကို ကနဦးတပ်ဆင်ခြင်း

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python ပတ်ဝန်းကျင် တပ်ဆင်ခြင်း

ပတ်ဝန်းကျင်အသစ်များအတွက် Python 3.14.11 ကို အသုံးပြုပါ။ အနည်းဆုံး ပံ့ပိုးထားသည့်ဗားရှင်းမှာ Python 3.12 ဖြစ်သည်။
ကိုယ်ပိုင် requirements ဖိုင်ရှိသော သင်ခန်းစာတစ်ခုစီအတွက် သီးခြားပတ်ဝန်းကျင်တစ်ခု ဖန်တီးပါ။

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

### Node.js/TypeScript တပ်ဆင်ခြင်း

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container တပ်ဆင်ခြင်း (အကြံပြုထားသည်)

ဤ repository တွင် `.devcontainer` GitHub Codespaces သို့မဟုတ် VS Code Dev Containers အတွက် ဖွဲ့စည်းမှုပုံစံ ပါဝင်သည်-

1. Dev Containers extension ဖြင့် repository ကို GitHub Codespaces သို့မဟုတ် VS Code တွင် ဖွင့်ပါ
2. Dev Container သည် အလိုအလျောက်-
   - မှ Python dependencies များကို တပ်ဆင်ပေးမည် `requirements.txt`
   - ဖန်တီးပြီးနောက် လုပ်ဆောင်ရမည့် script ကို လုပ်ဆောင်မည် (`.devcontainer/post-create.sh`)
   - Jupyter kernel ကို ပြင်ဆင်သတ်မှတ်မည်

## ဖွံ့ဖြိုးတိုးတက်ရေး လုပ်ငန်းစဉ်

### ပတ်ဝန်းကျင် ကိန်းရှင်များ

API အသုံးပြုခွင့်လိုအပ်သော သင်ခန်းစာအားလုံးသည် အောက်ပါနေရာတွင် သတ်မှတ်ထားသော ပတ်ဝန်းကျင်ကိန်းရှင်များကို အသုံးပြုသည် `.env`:

- `OPENAI_API_KEY` - OpenAI API အတွက်
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry ရှိ Azure OpenAI အတွက် (Azure OpenAI Service သည် ယခုအခါ Microsoft Foundry ၏ အစိတ်အပိုင်းဖြစ်သည်- https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI endpoint URL (Foundry ရင်းမြစ် endpoint)
- `AZURE_OPENAI_DEPLOYMENT` - Chat completion မော်ဒယ် deployment အမည် (သင်ရိုးညွှန်းတမ်း၏ မူလတန်ဖိုး- `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embeddings မော်ဒယ် deployment အမည် (သင်ရိုးညွှန်းတမ်း၏ မူလတန်ဖိုး- `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API ဗားရှင်း (မူလတန်ဖိုး- `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face မော်ဒယ်များအတွက်
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry ရင်းမြစ်၏ အခြေခံ URL (ဥပမာ `https://<resource-name>.services.ai.azure.com`, နောက်ဆက်တွဲ `/models` မပါပါ) ဝန်ဆောင်မှုပေးသူများစွာပါဝင်သော မော်ဒယ်စာရင်းအတွက်၊ နမူနာများတွင် `/openai/v1/` ကို ထပ်ဖြည့်ပြီး `openai` SDK ကို အသုံးပြုသည်
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API ကီး (ရပ်ဆိုင်းခဲ့သော `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - reasoning မလုပ်သော မော်ဒယ်တစ်ခု (ဥပမာ `Llama-3.3-70B-Instruct`) ကို အသုံးပြုသော `temperature` နမူနာများတွင်၊ အကြောင်းမှာ reasoning မော်ဒယ်များသည် sampling ထိန်းချုပ်မှုများကို မပံ့ပိုးသောကြောင့်ဖြစ်သည်

### မော်ဒယ်အသုံးပြုမှုဆိုင်ရာ စည်းမျဉ်းများ (အရေးကြီးသည်)

- **မူလ chat မော်ဒယ်မှာ `gpt-5-mini`** - လက်ရှိအသုံးပြုနေပြီး ရပ်ဆိုင်းရန် သတ်မှတ်မထားသော **reasoning** မော်ဒယ်ဖြစ်သည်။ 2026 ခုနှစ်အရ အပူချိန်သတ်မှတ်နိုင်သော အဟောင်း “mini” မော်ဒယ်များသည် (`gpt-4o-mini`, `gpt-4.1-mini`) ရပ်ဆိုင်းရန် *သတ်မှတ်ခံနေရသောကြောင့်*, သင်ရိုးညွှန်းတမ်းတွင် GPT-5 မိသားစုကို စံအဖြစ် သတ်မှတ်ထားသည်။
- **Reasoning မော်ဒယ်များသည် `temperature` နှင့် `top_p`**, ကို ပယ်ချပြီး `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) အစား အသုံးပြုသည် `max_tokens`. ထို့ကြောင့် **မ** ကို `temperature`/`top_p`/`max_tokens` ခေါ်သော နမူနာများတွင် ထည့်ပါနှင့် `gpt-5-mini`.
- **ပြသရန် `temperature`**, နမူနာများတွင် **Llama** မော်ဒယ်ကို (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models endpoint မှတစ်ဆင့် အသုံးပြုသည် (`AZURE_INFERENCE_CHAT_MODEL`). Reasoning မော်ဒယ်များကို sampling ချိန်ညှိချက်များဖြင့်မဟုတ်ဘဲ prompt engineering နှင့် reasoning ထိန်းချုပ်မှုများဖြင့် ညှိနှိုင်းပါ။
- **Fine-tuning (သင်ခန်းစာ ၁၈)** တွင် `gpt-4.1-mini`: GPT-5 သည် reinforcement fine-tuning ကိုသာ ပံ့ပိုးသည် (RFT)ဖြစ်ပြီး supervised fine-tuning ကို (SFT) မဟုတ်ပါ၊ ထိုနေရာတွင် ဖော်ပြထားသည့်အတိုင်းဖြစ်သည်။
- သင်ခန်းစာ ၂၀၊ (Mistral) နှင့် ၂၁၊ (Meta) တို့တွင် `temperature`/`max_tokens` ကို ထားရှိထားသည်၊ အကြောင်းမှာ ၎င်းတို့သည်/ကို ပံ့ပိုးသော Mistral နှင့် Llama မော်ဒယ်များအတွက် ရည်ရွယ်ထားသောကြောင့်ဖြစ်သည်။

### Python နမူနာများကို လုပ်ဆောင်ခြင်း

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript နမူနာများကို လုပ်ဆောင်ခြင်း

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks များကို လုပ်ဆောင်ခြင်း

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### သင်ခန်းစာအမျိုးအစားအလိုက် လုပ်ဆောင်ခြင်း

- **"Learn” သင်ခန်းစာများ**: README.md စာရွက်စာတမ်းနှင့် အယူအဆများကို အဓိကထားသည်
- **"Build” သင်ခန်းစာများ**: Python နှင့် TypeScript တို့တွင် အလုပ်လုပ်နိုင်သော ကုဒ်နမူနာများ ပါဝင်သည်
- သင်ခန်းစာတိုင်းတွင် သီအိုရီ၊ ကုဒ်ရှင်းလင်းချက်နှင့် ဗီဒီယိုအကြောင်းအရာသို့ လင့်ခ်များပါဝင်သော README.md ရှိသည်

## ကုဒ်ရေးသားမှုပုံစံ လမ်းညွှန်ချက်များ

### Python

- ကို အသုံးပြုပါ `python-dotenv` ပတ်ဝန်းကျင်ကိန်းရှင်များကို စီမံရန်
- API အပြန်အလှန်လုပ်ဆောင်မှုများအတွက် `openai` library ကို import လုပ်ပါ
- ကို အသုံးပြုပါ `pylint` linting အတွက် (အချို့နမူနာများတွင် ရိုးရှင်းစေရန် `# pylint: disable=all` ကို ထည့်သွင်းထားသည်)
- PEP 8 အမည်ပေးစည်းမျဉ်းများကို လိုက်နာပါ
- API အထောက်အထားများကို `.env` ဖိုင်တွင် သိမ်းဆည်းပြီး ကုဒ်အတွင်း ဘယ်တော့မှ မထည့်ပါနှင့်

### TypeScript

- ကို အသုံးပြုပါ `dotenv` ပတ်ဝန်းကျင်ကိန်းရှင်များအတွက် package ကို
- အက်ပ်တစ်ခုစီ၏ `tsconfig.json` တွင် TypeScript ဖွဲ့စည်းမှုပုံစံ သတ်မှတ်ပါ
- ကို အသုံးပြုပါ `openai` Azure OpenAI နှင့် Microsoft Foundry Models နှစ်မျိုးလုံးအတွက် package ကို (client ကို `/openai/v1/` endpoint သို့ ညွှန်ပြပါ). OpenAI မော်ဒယ်များဖြစ်သော `client.responses.create` ကဲ့သို့သော မော်ဒယ်များအတွက် `gpt-5-mini`ကို အသုံးပြုပါ `client.chat.completions.create` OpenAI မဟုတ်သော မော်ဒယ်များအတွက် (ဥပမာ Llama၊ Mistral) နှင့် `temperature` သရုပ်ပြမှုများအတွက်
- ကို အသုံးပြုပါ `nodemon` အလိုအလျောက် ပြန်လည်စတင်သည့် ဖွံ့ဖြိုးတိုးတက်မှုအတွက်
- မလုပ်ဆောင်မီ build လုပ်ပါ- `npm run build` ထို့နောက် `npm start`

### ယေဘုယျ စည်းမျဉ်းများ

- ကုဒ်နမူနာများကို ရိုးရှင်းပြီး ပညာပေးနိုင်အောင် ထားပါ
- အဓိကသဘောတရားများကို ရှင်းပြသည့် မှတ်ချက်များ ထည့်ပါ
- သင်ခန်းစာတစ်ခုစီ၏ ကုဒ်သည် သီးခြားဖြစ်ပြီး လုပ်ဆောင်နိုင်ရမည်
- အမည်ပေးပုံစံကို တစ်သမတ်တည်း အသုံးပြုပါ- `aoai-` Azure OpenAI အတွက် ရှေ့ဆက်စာလုံး၊ `oai-` OpenAI API အတွက်၊ `githubmodels-` Microsoft Foundry Models အတွက် (GitHub Models ကာလမှ အမွေအနှစ်အဖြစ် ကျန်ခဲ့သော ရှေ့ဆက်စာလုံး)

## စာရွက်စာတမ်းရေးသားမှု လမ်းညွှန်ချက်များ

### Markdown ပုံစံ

- ဖော်ပြချက်ရှင်းလင်းသော Markdown လင့်ခ်များကို အသုံးပြုပြီး လင့်ခ်စာသားကို စတုရန်းကွင်းများအတွင်း၊ URL ကို ကွင်းစက်များအတွင်း ထည့်ပါ
- ဆက်စပ်လင့်ခ်များသည် `./` သို့မဟုတ် `../`
- ဖြင့် စတင်ရမည်။ Microsoft ဒိုမိန်းအားလုံးသို့ လင့်ခ်များတွင် tracking ID ပါရမည်- `?WT.mc_id=academic-105485-koreyst`
- ထုတ်လုပ်ထားသော `translations/` လမ်းညွှန်ထဲသို့ ညွှန်ပြသော လင့်ခ်များတွင် tracking ID မလိုပါ။ သို့သော် ပစ်မှတ်ဖိုင်များ ရှိနေရမည်
- URL များတွင် နိုင်ငံအလိုက် သတ်မှတ်ထားသော locale များ မသုံးပါနှင့် (ကို ရှောင်ပါ `/en-us/`)
- ပုံများကို `./images` လမ်းညွှန်ထဲတွင် ဖော်ပြချက်ရှင်းလင်းသော အမည်များဖြင့် သိမ်းဆည်းပါ
- ဖိုင်အမည်များတွင် အင်္ဂလိပ်အက္ခရာများ၊ ဂဏန်းများနှင့် တုံးတိုများကို အသုံးပြုပါ

### ဘာသာပြန်ပံ့ပိုးမှု

- Repository သည် အလိုအလျောက် GitHub Actions များမှတစ်ဆင့် ဘာသာစကား ၄၀ ကျော်ကို ပံ့ပိုးသည်
- ဘာသာပြန်များကို `translations/` လမ်းညွှန်တွင် သိမ်းဆည်းထားသည်
- ဘာသာပြန်ချက်တစ်စိတ်တစ်ပိုင်းကို မတင်သွင်းပါနှင့်
- စက်ဘာသာပြန်ချက်များကို လက်မခံပါ
- ဘာသာပြန်ထားသော ပုံများကို `translated_images/` လမ်းညွှန်တွင် သိမ်းဆည်းထားသည်

## စမ်းသပ်ခြင်းနှင့် အတည်ပြုခြင်း

### မတင်သွင်းမီ စစ်ဆေးရန်

ဤ repository သည် အတည်ပြုစစ်ဆေးရန် GitHub Actions ကို အသုံးပြုသည်။ PR များ မတင်သွင်းမီ-

1. **Markdown လင့်ခ်များကို စစ်ဆေးပါ**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **ကိုယ်တိုင် စမ်းသပ်ခြင်း**:
   - Python နမူနာများကို စမ်းသပ်ပါ- venv ကို အသက်သွင်းပြီး script များကို လုပ်ဆောင်ပါ
   - TypeScript နမူနာများကို စမ်းသပ်ပါ- `npm install`, `npm run build`, `npm start`
   - ပတ်ဝန်းကျင်ကိန်းရှင်များကို မှန်ကန်စွာ ပြင်ဆင်ထားကြောင်း အတည်ပြုပါ
   - API ကီးများသည် ကုဒ်နမူနာများနှင့် အလုပ်လုပ်ကြောင်း စစ်ဆေးပါ

3. **ကုဒ်နမူနာများ**:
   - ကုဒ်အားလုံးသည် အမှားမရှိဘဲ လုပ်ဆောင်ကြောင်း သေချာပါစေ
   - သက်ဆိုင်ပါက Azure OpenAI နှင့် OpenAI API နှစ်မျိုးလုံးဖြင့် စမ်းသပ်ပါ
   - ပံ့ပိုးထားသည့်နေရာများတွင် နမူနာများသည် Microsoft Foundry Models နှင့် အလုပ်လုပ်ကြောင်း အတည်ပြုပါ

### အလိုအလျောက် စမ်းသပ်မှုများ

repository ၏ အမြစ်လမ်းညွှန်မှ မျှဝေသုံး utility စမ်းသပ်မှုများနှင့် သိပ္ပံနမူနာ regression စစ်ဆေးမှုများကို လုပ်ဆောင်ပါ-

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

သိပ္ပံဆိုင်ရာ စစ်ဆေးမှုများသည် notebook ကုဒ်ကို အမှန်တကယ် ကိန်းဂဏန်းတွက်ချက်မှု library များနှင့် ဖန်တီးထားသော
provider တုံ့ပြန်ချက်များကို အသုံးပြုပြီး လုပ်ဆောင်သည်။ ၎င်းတို့သည် တိုက်ရိုက်မော်ဒယ်ရရှိနိုင်မှု၊ အထောက်အထားများ သို့မဟုတ်
ဝန်ဆောင်မှု၏ လုပ်ဆောင်ပုံကို အတည်မပြုပါ။ တိုက်ရိုက် provider စစ်ဆေးမှုများကို သီးခြားထားပြီး ၎င်းတို့၏ လျှို့ဝှက်အချက်အလက်များကို ဘယ်တော့မှ commit မလုပ်ပါနှင့်။

## Pull Request လမ်းညွှန်ချက်များ

### မတင်သွင်းမီ

1. သက်ဆိုင်ပါက ကုဒ်ပြောင်းလဲမှုများကို Python နှင့် TypeScript နှစ်မျိုးလုံးဖြင့် စမ်းသပ်ပါ
2. Markdown အတည်ပြုစစ်ဆေးမှုကို လုပ်ဆောင်ပါ (PR တွင် အလိုအလျောက် စတင်လုပ်ဆောင်သည်)
3. Microsoft URL အားလုံးတွင် tracking ID ပါဝင်ကြောင်း သေချာပါစေ
4. ဆက်စပ်လင့်ခ်များ မှန်ကန်ကြောင်း စစ်ဆေးပါ
5. ပုံများကို မှန်ကန်စွာ ရည်ညွှန်းထားကြောင်း အတည်ပြုပါ

### PR ခေါင်းစဉ်ပုံစံ

- ဖော်ပြချက်ရှင်းလင်းသော ခေါင်းစဉ်များကို အသုံးပြုပါ- `[Lesson 06] Fix Python example typo` သို့မဟုတ် `Update README for lesson 08`
- သက်ဆိုင်ပါက issue နံပါတ်များကို ကိုးကားပါ- `Fixes #123`

### PR ဖော်ပြချက်

- ဘာကို ပြောင်းလဲခဲ့ပြီး ဘာကြောင့်လဲဆိုသည်ကို ရှင်းပြပါ
- သက်ဆိုင်ရာ issue များသို့ လင့်ခ်ချိတ်ပါ
- ကုဒ်ပြောင်းလဲမှုများအတွက် မည်သည့်နမူနာများကို စမ်းသပ်ခဲ့ကြောင်း ဖော်ပြပါ
- ဘာသာပြန် PR များအတွက် ပြည့်စုံသော ဘာသာပြန်ချက်ဖြစ်စေရန် ဖိုင်အားလုံး ထည့်သွင်းပါ

### ပံ့ပိုးကူညီမှုဆိုင်ရာ လိုအပ်ချက်များ

- Microsoft CLA ကို လက်မှတ်ထိုးပါ (ပထမဆုံး PR တင်သွင်းသည့်အခါ အလိုအလျောက် ဆောင်ရွက်သည်)
- ပြောင်းလဲမှုများ မပြုလုပ်မီ repository ကို သင့်အကောင့်သို့ fork လုပ်ပါ
- ယုတ္တိတန်သော ပြောင်းလဲမှုတစ်ခုစီအတွက် PR တစ်ခုသာ တင်ပါ (မသက်ဆိုင်သော ပြင်ဆင်မှုများကို ပေါင်းမထည့်ပါနှင့်)
- ဖြစ်နိုင်သမျှ PR များကို အာရုံစိုက်ထားပြီး သေးငယ်စွာ ထားပါ

## အသုံးများသော လုပ်ငန်းစဉ်များ

### ကုဒ်နမူနာအသစ် ထည့်ခြင်း

1. သင့်လျော်သော သင်ခန်းစာလမ်းညွှန်သို့ သွားပါ
2. အောက်ပါနေရာတွင် နမူနာဖန်တီးပါ `python/` သို့မဟုတ် `typescript/` လမ်းညွှန်ခွဲတွင်
3. အမည်ပေးစည်းမျဉ်းကို လိုက်နာပါ- `{provider}-{example-name}.{py|ts|js}`
4. အမှန်တကယ် API အထောက်အထားများဖြင့် စမ်းသပ်ပါ
5. သင်ခန်းစာ README တွင် ပတ်ဝန်းကျင်ကိန်းရှင်အသစ်များကို မှတ်တမ်းတင်ပါ

### စာရွက်စာတမ်းများကို အပ်ဒိတ်လုပ်ခြင်း

1. သင်ခန်းစာလမ်းညွှန်ရှိ README.md ကို တည်းဖြတ်ပါ
2. Markdown လမ်းညွှန်ချက်များကို လိုက်နာပါ (tracking ID များ၊ ဆက်စပ်လင့်ခ်များ)
3. ဘာသာပြန်များကို အပ်ဒိတ်လုပ်ခြင်းကို GitHub Actions က ဆောင်ရွက်သည် (ကိုယ်တိုင် မတည်းဖြတ်ပါနှင့်)
4. လင့်ခ်အားလုံး မှန်ကန်ကြောင်း စမ်းသပ်ပါ

### Dev Containers နှင့် အလုပ်လုပ်ခြင်း

1. Repository တွင် ပါဝင်သည် `.devcontainer/devcontainer.json`
2. ဖန်တီးပြီးနောက် လုပ်ဆောင်သည့် script သည် Python dependencies များကို အလိုအလျောက် တပ်ဆင်ပေးသည်
3. Python နှင့် Jupyter အတွက် extension များကို ကြိုတင်ပြင်ဆင်ထားသည်
4. ပတ်ဝန်းကျင်သည် `mcr.microsoft.com/devcontainers/universal:2.13`ကို အခြေခံထားပြီး Python feature မှ Python 3.14.11 ကို ရွေးချယ်ထားသည်

## ဖြန့်ချိခြင်းနှင့် ထုတ်ဝေခြင်း

ဤသည် လေ့လာရေး repository ဖြစ်သဖြင့် ဖြန့်ချိမှုလုပ်ငန်းစဉ် မရှိပါ။ သင်ရိုးညွှန်းတမ်းကို အောက်ပါနေရာများတွင် အသုံးပြုသည်-

1. **GitHub Repository**: ကုဒ်နှင့် စာရွက်စာတမ်းများကို တိုက်ရိုက်ရယူနိုင်သည်
2. **GitHub Codespaces**: ကြိုတင်ပြင်ဆင်ထားသော တပ်ဆင်မှုပါဝင်သည့် ချက်ချင်းအသုံးပြုနိုင်သော ဖွံ့ဖြိုးတိုးတက်ရေးပတ်ဝန်းကျင်
3. **Microsoft Learn**: အကြောင်းအရာများကို တရားဝင်သင်ယူရေးပလက်ဖောင်းသို့ ပြန်လည်ထုတ်လွှင့်နိုင်သည်
4. **docsify**: Markdown မှ တည်ဆောက်ထားသော စာရွက်စာတမ်းဆိုက် (ကို ကြည့်ပါ `docsifytopdf.js` နှင့် `package.json`)

### စာရွက်စာတမ်းဆိုက် တည်ဆောက်ခြင်း

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## ပြဿနာဖြေရှင်းခြင်း

### အဖြစ်များသော ပြဿနာများ

**Python Import အမှားများ**:
- virtual environment ကို အသက်သွင်းထားကြောင်း သေချာပါစေ
- ကို လုပ်ဆောင်ပါ `pip install -r requirements.txt`
- Python ဗားရှင်းသည် 3.12 သို့မဟုတ် ထို့ထက်နောက်ပိုင်းဖြစ်ကြောင်း စစ်ဆေးပါ (3.14.11 ကို အကြံပြုသည်)

**TypeScript Build အမှားများ**:
- ကို လုပ်ဆောင်ပါ `npm install` သက်ဆိုင်ရာ app လမ်းညွှန်တွင်
- Node.js ဗားရှင်း ကိုက်ညီမှုရှိကြောင်း စစ်ဆေးပါ
- ကို ရှင်းလင်းပြီး `node_modules` လိုအပ်ပါက ပြန်လည်တပ်ဆင်ပါ

**API အထောက်အထားစိစစ်မှု အမှားများ**:
- ကို စစ်ဆေးပါ `.env` ဖိုင်ရှိပြီး တန်ဖိုးများ မှန်ကန်ကြောင်း စစ်ဆေးပါ
- API ကီးများ မှန်ကန်ပြီး သက်တမ်းမကုန်ကြောင်း စစ်ဆေးပါ
- သင့်ဒေသအတွက် endpoint URL များ မှန်ကန်ကြောင်း သေချာပါစေ

**ပတ်ဝန်းကျင်ကိန်းရှင်များ ပျောက်နေခြင်း**:
- ကို ကူးယူပါ `.env.copy` သို့ `.env`
- သင်လုပ်ဆောင်နေသော သင်ခန်းစာအတွက် လိုအပ်သည့် တန်ဖိုးအားလုံးကို ဖြည့်ပါ
- အပ်ဒိတ်လုပ်ပြီးနောက် အက်ပ်လီကေးရှင်းကို ပြန်စတင်ပါ `.env`

## အပိုဆောင်းရင်းမြစ်များ

- [သင်ရိုးညွှန်းတမ်း တပ်ဆင်မှုလမ်းညွှန်](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [ပံ့ပိုးကူညီမှု လမ်းညွှန်ချက်များ](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [ကျင့်ဝတ်ဆိုင်ရာ စည်းမျဉ်း](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [လုံခြုံရေးမူဝါဒ](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [အဆင့်မြင့်ကုဒ်နမူနာများ စုစည်းမှု](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## ပရောဂျက်အလိုက် မှတ်ချက်များ

- ဤသည် **ပညာရေးဆိုင်ရာ repository** ဖြစ်ပြီး ထုတ်လုပ်မှုကုဒ်ထက် လေ့လာသင်ယူမှုကို ဦးစားပေးထားသည်
- သဘောတရားများ သင်ကြားရန် နမူနာများကို ရည်ရွယ်ချက်ရှိရှိ ရိုးရှင်းစွာထားပြီး အဓိကအကြောင်းအရာကို ဦးစားပေးထားသည်
- ကုဒ်အရည်အသွေးနှင့် သင်ယူရလွယ်ကူမှုကို မျှတအောင် ထိန်းညှိထားသည်
- သင်ခန်းစာတစ်ခုစီသည် သီးခြားဖြစ်ပြီး အခြားသင်ခန်းစာများမလိုဘဲ လေ့လာပြီးမြောက်နိုင်သည်
- Repository သည် Azure OpenAI၊ OpenAI၊ Microsoft Foundry Models နှင့် Foundry Local၊ Ollama ကဲ့သို့ အော့ဖ်လိုင်း provider များအပါအဝင် API provider အမျိုးမျိုးကို ပံ့ပိုးသည်
- အကြောင်းအရာများကို အလိုအလျောက်ဘာသာပြန်ဆိုမှုလုပ်ငန်းစဉ်များဖြင့် ဘာသာစကားမျိုးစုံဖြင့် ရရှိနိုင်သည်
- မေးခွန်းများမေးမြန်းရန်နှင့် အကူအညီရယူရန် Discord တွင် တက်ကြွသောအသိုင်းအဝိုင်း

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->