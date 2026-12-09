# AGENTS.md

## ပရောဂျက်အကျဉ်းချုပ်

ဤ repository တွင် Generative AI အခြေခံများနှင့် အက်ပ်ဖန်တီးမှုကို သင်ကြားပေးသည့် သင်ခန်းစာ ၂၁ ခုပါ ပြည့်စုံသော သင်ရိုးညွှန်းတမ်း ပါဝင်သည်။ အစပြုသူများအတွက် ရည်ရွယ်ထားပြီး အခြေခံသဘောတရားများမှ စတင်ကာ ထုတ်လုပ်မှုအတွက် အသင့်ဖြစ်သော အက်ပ်များ တည်ဆောက်ခြင်းအထိ အကြောင်းအရာအားလုံးကို လွှမ်းခြုံထားသည်။

**အဓိကနည်းပညာများ:**
- စာကြည့်တိုက်များပါဝင်သော Python 3.9 နှင့်အထက် `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- စာကြည့်တိုက်များပါဝင်သော Node.js နှင့် JavaScript ကိုအသုံးပြုသည့် TypeScript/JavaScript `openai` (နှစ်မျိုးလုံးကို အသုံးပြုနိုင်ပြီး `/openai/v1/` endpoint မှတစ်ဆင့်)
- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ကို 2026-08-26 တွင် အသုံးပြုမှုရပ်ဆိုင်းခဲ့သည်။ ၎င်းကို မသုံးပါနှင့်။ ၎င်းအစား `openai` SDK ကို Foundry `/openai/v1/` endpoint နှင့် တွဲဖက်အသုံးပြုပါ
- Azure OpenAI Service၊ OpenAI API နှင့် Microsoft Foundry Models (GitHub Models ကို 2026 ဇူလိုင်လကုန်တွင် အသုံးပြုမှုရပ်ဆိုင်းခဲ့သည်)
- အပြန်အလှန်လေ့လာနိုင်ရန် Jupyter Notebooks
- ဖွံ့ဖြိုးမှုပတ်ဝန်းကျင် တစ်သမတ်တည်းဖြစ်စေရန် Dev Containers

**Repository ဖွဲ့စည်းပုံ:**
- နံပါတ်စဉ်တပ်ထားသော သင်ခန်းစာဖိုင်တွဲ ၂၁ ခု (00-21) README များ၊ ကုဒ်နမူနာများနှင့် လေ့ကျင့်ခန်းများ ပါဝင်သည်
- Python၊ TypeScript နှင့် တစ်ခါတစ်ရံ .NET နမူနာများဖြင့် အကောင်အထည်ဖော်ထားသည်
- ဘာသာစကားဗားရှင်း ၄၀ ကျော်ပါဝင်သော ဘာသာပြန်ဖိုင်တွဲ
- ဗဟိုမှ စီမံသည့် ဖွဲ့စည်းမှုပုံစံကို `.env` ဖိုင်မှတစ်ဆင့် (ကို `.env.copy` နမူနာပုံစံအဖြစ် အသုံးပြုပါ)

## တပ်ဆင်ရန် အမိန့်များ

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

Repository တွင် `.devcontainer` GitHub Codespaces သို့မဟုတ် VS Code Dev Containers အတွက် ဖွဲ့စည်းမှုပုံစံ ပါဝင်သည်။

1. Repository ကို GitHub Codespaces သို့မဟုတ် Dev Containers extension ပါသော VS Code တွင် ဖွင့်ပါ
2. Dev Container သည် အလိုအလျောက်
   - မှ Python dependencies များကို တပ်ဆင်ပေးမည် `requirements.txt`
   - ဖန်တီးပြီးနောက် လုပ်ဆောင်မည့် script ကို လုပ်ဆောင်မည် (`.devcontainer/post-create.sh`)
   - Jupyter kernel ကို ပြင်ဆင်မည်

## ဖွံ့ဖြိုးရေးလုပ်ငန်းစဉ်

### ပတ်ဝန်းကျင်ပြောင်းလဲနိုင်သော ကိန်းရှင်များ

API အသုံးပြုခွင့်လိုအပ်သော သင်ခန်းစာအားလုံးသည် `.env`:

- `OPENAI_API_KEY` OpenAI API အတွက်
- `AZURE_OPENAI_API_KEY` Microsoft Foundry ရှိ Azure OpenAI အတွက် (Azure OpenAI Service သည် ယခုအခါ Microsoft Foundry ၏ အစိတ်အပိုင်းဖြစ်သည်။ https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` Azure OpenAI endpoint URL (Foundry ရင်းမြစ် endpoint)
- `AZURE_OPENAI_DEPLOYMENT` Chat completion မော်ဒယ် deployment အမည် (သင်ရိုးညွှန်းတမ်းတွင် ပုံသေအဖြစ် `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` Embeddings မော်ဒယ် deployment အမည် (သင်ရိုးညွှန်းတမ်းတွင် ပုံသေအဖြစ် `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` API ဗားရှင်း (ပုံသေ `2024-10-21`)
- `HUGGING_FACE_API_KEY` Hugging Face မော်ဒယ်များအတွက်
- `AZURE_INFERENCE_ENDPOINT` Microsoft Foundry ရင်းမြစ်၏ အခြေခံ URL (ဥပမာ `https://<resource-name>.services.ai.azure.com`နောက်ဆက်တွဲ `/models` မပါဘဲ) ပံ့ပိုးသူအများအပြားပါသော မော်ဒယ်ကတ်တလောက်အတွက်၊ နမူနာများတွင် `/openai/v1/` ကို ထပ်ဖြည့်ပြီး `openai` SDK ကို အသုံးပြုသည်
- `AZURE_INFERENCE_CREDENTIAL` Microsoft Foundry Models API key (အသုံးပြုမှုရပ်ဆိုင်းထားသော `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` Reasoning မလုပ်သော မော်ဒယ် (ဥပမာ `Llama-3.3-70B-Instruct`) နမူနာများတွင် အသုံးပြုသော `temperature` reasoning မော်ဒယ်များသည် sampling ထိန်းချုပ်မှုများကို မပံ့ပိုးသောကြောင့်

### မော်ဒယ်အသုံးပြုမှုဆိုင်ရာ သတ်မှတ်ချက်များ (အရေးကြီး)

- **ပုံသေ chat မော်ဒယ်မှာ `gpt-5-mini`** လက်ရှိအသုံးပြုနိုင်ပြီး မရပ်ဆိုင်းရသေးသော **reasoning** မော်ဒယ်ဖြစ်သည်။ 2026 ခုနှစ်အထိ အပူချိန်သတ်မှတ်နိုင်သော အဟောင်း “mini” မော်ဒယ်များ (`gpt-4o-mini`, `gpt-4.1-mini`) သည် *အသုံးပြုမှုရပ်ဆိုင်းတော့မည်ဖြစ်သောကြောင့်*, သင်ရိုးညွှန်းတမ်းတွင် GPT-5 မိသားစုကို စံအဖြစ် သတ်မှတ်ထားသည်။
- **Reasoning မော်ဒယ်များသည် `temperature` နှင့် `top_p`**, ကို လက်မခံဘဲ `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) အစား အသုံးပြုသည်။ `max_tokens`ခေါ်သည့် နမူနာများတွင် **မလုပ်ပါနှင့်** ထည့်ပါ `temperature`/`top_p`/`max_tokens` ကို `gpt-5-mini`.
- **သရုပ်ပြရန် `temperature`**, နမူနာများသည် Microsoft Foundry Models endpoint မှတစ်ဆင့် **Llama** မော်ဒယ်ကို အသုံးပြုသည် (`Llama-3.3-70B-Instruct`) ဖြင့် (`AZURE_INFERENCE_CHAT_MODEL`)Reasoning မော်ဒယ်များကို sampling ချိန်ညှိမှုများအစား prompt engineering နှင့် reasoning ထိန်းချုပ်မှုများဖြင့် လမ်းညွှန်ပါ။
- **Fine-tuning (သင်ခန်းစာ ၁၈ တွင်)** ပါဝင်သည် `gpt-4.1-mini`GPT-5 သည် reinforcement fine-tuning ကိုသာ ပံ့ပိုးသည် (RFT)ဖြစ်ပြီး supervised fine-tuning (SFT) မဟုတ်ပါ။
- သင်ခန်းစာ ၂၀ တွင် (Mistral) နှင့် ၂၁ တွင် (Meta) ကို ဆက်လက်အသုံးပြုသည် `temperature`/`max_tokens` အဘယ်ကြောင့်ဆိုသော် ၎င်းတို့သည်/ပံ့ပိုးသည့် Llama မော်ဒယ်များကို ရည်ရွယ်ထားသောကြောင့်ဖြစ်သည်။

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

### Jupyter Notebooks ကို လုပ်ဆောင်ခြင်း

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### သင်ခန်းစာအမျိုးအစားအမျိုးမျိုးနှင့် လုပ်ဆောင်ခြင်း

- **"လေ့လာရန်” သင်ခန်းစာများ**: README.md စာရွက်စာတမ်းနှင့် သဘောတရားများကို အဓိကထားသည်
- **"တည်ဆောက်ရန်” သင်ခန်းစာများ**: Python နှင့် TypeScript တို့တွင် အလုပ်လုပ်နိုင်သော ကုဒ်နမူနာများ ပါဝင်သည်
- သင်ခန်းစာတိုင်းတွင် သီအိုရီ၊ ကုဒ်အဆင့်ဆင့် ရှင်းလင်းချက်များနှင့် ဗီဒီယိုအကြောင်းအရာများသို့ လင့်ခ်များပါသော README.md ရှိသည်

## ကုဒ်စတိုင် လမ်းညွှန်ချက်များ

### Python

- ကို အသုံးပြု၍ `python-dotenv` ပတ်ဝန်းကျင်ကိန်းရှင်များကို စီမံပါ
- API နှင့် အပြန်အလှန်လုပ်ဆောင်ရန် `openai` စာကြည့်တိုက်ကို ထည့်သွင်းပါ
- ကို အသုံးပြု၍ `pylint` linting လုပ်ပါ (ရိုးရှင်းစေရန်အတွက် နမူနာအချို့တွင် `# pylint: disable=all` ပါဝင်သည်)
- PEP 8 အမည်ပေးစည်းမျဉ်းများကို လိုက်နာပါ
- API အထောက်အထားများကို `.env` ဖိုင်တွင် သိမ်းဆည်းပြီး ကုဒ်ထဲတွင် ဘယ်တော့မှ မသိမ်းပါနှင့်

### TypeScript

- ကို အသုံးပြု၍ `dotenv` ပတ်ဝန်းကျင်ကိန်းရှင်များအတွက် package ကို အသုံးပြုပါ
- အက်ပ်တစ်ခုစီအတွက် TypeScript ဖွဲ့စည်းမှုပုံစံကို `tsconfig.json` တွင် ထည့်ပါ
- ကို အသုံးပြု၍ `openai` Azure OpenAI နှင့် Microsoft Foundry Models နှစ်မျိုးစလုံးအတွက် package ကို အသုံးပြုပါ (client ကို `/openai/v1/` endpoint သို့ ညွှန်ပြပါ)ကို ခေါ်ပါ `client.responses.create` ကဲ့သို့သော OpenAI မော်ဒယ်များအတွက် `gpt-5-mini`ကို အသုံးပြုပါ `client.chat.completions.create` OpenAI မဟုတ်သော မော်ဒယ်များအတွက် (ဥပမာ Llama၊ Mistral) နှင့် `temperature` သရုပ်ပြမှုများအတွက်
- ကို အသုံးပြု၍ `nodemon` အလိုအလျောက် ပြန်လည်စတင်ကာ ဖွံ့ဖြိုးရေးလုပ်ပါ
- မလုပ်ဆောင်မီ build လုပ်ပါ။ `npm run build` ထို့နောက် `npm start`

### အထွေထွေ စည်းမျဉ်းများ

- ကုဒ်နမူနာများကို ရိုးရှင်းပြီး သင်ကြားရေးအတွက် тохиромжтойအောင် ထားပါ
- အဓိကသဘောတရားများကို ရှင်းပြသည့် မှတ်ချက်များ ထည့်ပါ
- သင်ခန်းစာတစ်ခုစီ၏ ကုဒ်သည် သီးခြားဖြစ်ပြီး လုပ်ဆောင်နိုင်ရမည်
- အမည်ပေးပုံကို တစ်သမတ်တည်းထားပါ။ `aoai-` Azure OpenAI အတွက် ရှေ့ဆက်စာလုံး `oai-` OpenAI API အတွက် `githubmodels-` Microsoft Foundry Models အတွက် (GitHub Models ခေတ်က ကျန်ရှိသော အဟောင်းရှေ့ဆက်စာလုံး)

## စာရွက်စာတမ်း ရေးသားမှုလမ်းညွှန်ချက်များ

### Markdown ပုံစံ

- URL အားလုံးကို `[text](../../url)` ပုံစံဖြင့် ထည့်သွင်းပြီး အပိုနေရာလွတ်များ မထားရပါ
- ဆက်စပ်လင့်ခ်များသည် `./` သို့မဟုတ် `../`
- ဖြင့် စရမည်။ Microsoft domain များသို့ ညွှန်သော လင့်ခ်အားလုံးတွင် tracking ID ပါရမည်။ `?WT.mc_id=academic-105485-koreyst`
- URL များတွင် နိုင်ငံအလိုက် locale များ မထည့်ပါနှင့် (ဥပမာ `/en-us/`)
- ပုံများကို `./images` ဖော်ပြချက်ပါသော အမည်များဖြင့် ဖိုင်တွဲထဲတွင် သိမ်းဆည်းပါ
- ဖိုင်အမည်များတွင် အင်္ဂလိပ်အက္ခရာများ၊ နံပါတ်များနှင့် တုံးတိုများကို အသုံးပြုပါ

### ဘာသာပြန်ပံ့ပိုးမှု

- Repository သည် အလိုအလျောက် GitHub Actions မှတစ်ဆင့် ဘာသာစကား ၄၀ ကျော်ကို ပံ့ပိုးသည်
- ဘာသာပြန်များကို `translations/` ဖိုင်တွဲတွင် သိမ်းဆည်းထားသည်
- မပြည့်စုံသော ဘာသာပြန်များကို တင်သွင်းခြင်းမပြုပါနှင့်
- စက်ဘာသာပြန်များကို လက်မခံပါ
- ဘာသာပြန်ထားသောပုံများကို `translated_images/` ဖိုင်တွဲတွင် သိမ်းဆည်းထားသည်

## စမ်းသပ်ခြင်းနှင့် အတည်ပြုခြင်း

### တင်သွင်းမီ စစ်ဆေးရန်

ဤ repository သည် အတည်ပြုခြင်းအတွက် GitHub Actions ကို အသုံးပြုသည်။ PR များမတင်သွင်းမီ

1. **Markdown လင့်ခ်များကို စစ်ဆေးပါ**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **လက်တွေ့စမ်းသပ်ခြင်း**:
   - Python နမူနာများကို စမ်းသပ်ပါ။ venv ကို ဖွင့်ပြီး script များကို လုပ်ဆောင်ပါ
   - TypeScript နမူနာများကို စမ်းသပ်ပါ။ `npm install`, `npm run build`, `npm start`
   - ပတ်ဝန်းကျင်ကိန်းရှင်များကို မှန်ကန်စွာ စီစဉ်ထားကြောင်း အတည်ပြုပါ
   - API key များသည် ကုဒ်နမူနာများနှင့် အလုပ်လုပ်ကြောင်း စစ်ဆေးပါ

3. **ကုဒ်နမူနာများ**:
   - ကုဒ်အားလုံးကို အမှားမရှိဘဲ လုပ်ဆောင်နိုင်ကြောင်း သေချာပါစေ
   - သင့်လျော်ပါက Azure OpenAI နှင့် OpenAI API နှစ်မျိုးစလုံးဖြင့် စမ်းသပ်ပါ
   - ပံ့ပိုးထားသည့်နေရာများတွင် နမူနာများသည် Microsoft Foundry Models နှင့် အလုပ်လုပ်ကြောင်း အတည်ပြုပါ

### အလိုအလျောက် စမ်းသပ်မှု မရှိပါ

ဤသည်မှာ သင်ခန်းစာများနှင့် နမူနာများကို အဓိကထားသော ပညာရေးဆိုင်ရာ repository ဖြစ်သည်။ လုပ်ဆောင်ရန် unit test သို့မဟုတ် integration test မရှိပါ။ အတည်ပြုခြင်းကို အဓိကအားဖြင့် အောက်ပါအတိုင်း လုပ်ဆောင်သည်။
- ကုဒ်နမူနာများကို ကိုယ်တိုင်စမ်းသပ်ခြင်း
- Markdown အတည်ပြုရန် GitHub Actions ကို အသုံးပြုခြင်း
- ပညာရေးဆိုင်ရာအကြောင်းအရာကို အသိုင်းအဝိုင်းက ပြန်လည်သုံးသပ်ခြင်း

## Pull Request လမ်းညွှန်ချက်များ

### မတင်သွင်းမီ

1. သင့်လျော်ပါက Python နှင့် TypeScript နှစ်မျိုးစလုံးတွင် ကုဒ်ပြောင်းလဲမှုများကို စမ်းသပ်ပါ
2. Markdown အတည်ပြုခြင်းကို လုပ်ဆောင်ပါ (PR တင်သည့်အခါ အလိုအလျောက် စတင်သည်)
3. Microsoft URL အားလုံးတွင် tracking ID များ ပါရှိကြောင်း သေချာပါစေ
4. ဆက်စပ်လင့်ခ်များ မှန်ကန်ကြောင်း စစ်ဆေးပါ
5. ပုံများကို မှန်ကန်စွာ ရည်ညွှန်းထားကြောင်း အတည်ပြုပါ

### PR ခေါင်းစဉ်ပုံစံ

- ဖော်ပြချက်ပြည့်စုံသော ခေါင်းစဉ်များကို အသုံးပြုပါ။ `[Lesson 06] Fix Python example typo` သို့မဟုတ် `Update README for lesson 08`
- သင့်လျော်ပါက issue နံပါတ်များကို ကိုးကားပါ။ `Fixes #123`

### PR ဖော်ပြချက်

- ဘာကို ဘာကြောင့် ပြောင်းလဲခဲ့သည်ကို ရှင်းပြပါ
- သက်ဆိုင်ရာ issue များသို့ လင့်ခ်ချိတ်ပါ
- ကုဒ်ပြောင်းလဲမှုများအတွက် မည်သည့်နမူနာများကို စမ်းသပ်ခဲ့သည်ကို ဖော်ပြပါ
- ဘာသာပြန် PR များအတွက် ဘာသာပြန်ချက်အပြည့်အစုံဖြစ်စေရန် ဖိုင်အားလုံးကို ထည့်ပါ

### ပါဝင်ကူညီရန် လိုအပ်ချက်များ

- Microsoft CLA ကို လက်မှတ်ရေးထိုးပါ (ပထမဆုံး PR တင်သည့်အခါ အလိုအလျောက် ဆောင်ရွက်သည်)
- ပြောင်းလဲမှုများမပြုလုပ်မီ repository ကို သင့်အကောင့်သို့ fork လုပ်ပါ
- သီးခြားရည်ရွယ်ချက်ရှိသော ပြောင်းလဲမှုတစ်ခုလျှင် PR တစ်ခုသာ တင်ပါ (မသက်ဆိုင်သော ပြင်ဆင်မှုများကို တစ်ခုတည်းအဖြစ် မပေါင်းပါနှင့်)
- ဖြစ်နိုင်သမျှ PR များကို ရည်ရွယ်ချက်တိကျပြီး သေးငယ်အောင်ထားပါ

## အများသုံးလုပ်ငန်းစဉ်များ

### ကုဒ်နမူနာအသစ် ထည့်ခြင်း

1. သင့်လျော်သော သင်ခန်းစာဖိုင်တွဲသို့ သွားပါ
2. နမူနာတစ်ခုကို `python/` သို့မဟုတ် `typescript/` ဖိုင်တွဲခွဲတွင် ဖန်တီးပါ
3. အမည်ပေးစည်းမျဉ်းကို လိုက်နာပါ။ `{provider}-{example-name}.{py|ts|js}`
4. အမှန်တကယ် API အထောက်အထားများဖြင့် စမ်းသပ်ပါ
5. ပတ်ဝန်းကျင်ကိန်းရှင်အသစ်များကို သင်ခန်းစာ README တွင် မှတ်တမ်းတင်ပါ

### စာရွက်စာတမ်းများကို အပ်ဒိတ်လုပ်ခြင်း

1. သင်ခန်းစာဖိုင်တွဲရှိ README.md ကို ပြင်ဆင်ပါ
2. Markdown လမ်းညွှန်ချက်များကို လိုက်နာပါ (tracking ID များ၊ ဆက်စပ်လင့်ခ်များ)
3. ဘာသာပြန်များကို အပ်ဒိတ်လုပ်ခြင်းကို GitHub Actions က ဆောင်ရွက်သည် (ကိုယ်တိုင် မပြင်ဆင်ပါနှင့်)
4. လင့်ခ်အားလုံး မှန်ကန်ကြောင်း စမ်းသပ်ပါ

### Dev Containers နှင့် လုပ်ဆောင်ခြင်း

1. Repository တွင် `.devcontainer/devcontainer.json`
2. ပါဝင်သည်
3. ဖန်တီးပြီးနောက် လုပ်ဆောင်သည့် script သည် Python dependencies များကို အလိုအလျောက် တပ်ဆင်ပေးသည်
4. Python နှင့် Jupyter အတွက် extension များကို ကြိုတင်ပြင်ဆင်ထားသည် `mcr.microsoft.com/devcontainers/universal:2.11.2`

## ဖြင့် ဖွဲ့စည်းထားသော ပတ်ဝန်းကျင်

ဤသည်မှာ သင်ယူလေ့လာရေး repository ဖြစ်သောကြောင့် deployment လုပ်ငန်းစဉ် မရှိပါ။ သင်ရိုးညွှန်းတမ်းကို အောက်ပါတို့က အသုံးပြုသည်။

1. **GitHub Repository**: ကုဒ်နှင့် စာရွက်စာတမ်းများကို တိုက်ရိုက်ကြည့်ရှုနိုင်သည်
2. **GitHub Codespaces**: ကြိုတင်ပြင်ဆင်ထားသော စနစ်ဖြင့် ဖွင့်သုံးနိုင်သည့် ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်
3. **Microsoft Learn**: အကြောင်းအရာများကို တရားဝင်သင်ယူရေးပလက်ဖောင်းတွင် ပြန်လည်ဖြန့်ဝေနိုင်သည်
4. **docsify**: Markdown မှ တည်ဆောက်ထားသော စာရွက်စာတမ်းဝဘ်ဆိုက် (ကြည့်ပါ `docsifytopdf.js` နှင့် `package.json`)

### စာရွက်စာတမ်းဝဘ်ဆိုက် တည်ဆောက်ခြင်း

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## ပြဿနာဖြေရှင်းခြင်း

### အဖြစ်များသော ပြဿနာများ

**Python Import အမှားများ**:
- virtual environment ကို ဖွင့်ထားကြောင်း သေချာပါစေ
- ကို လုပ်ဆောင်ပါ `pip install -r requirements.txt`
- Python ဗားရှင်းသည် 3.9 နှင့်အထက် ဖြစ်ကြောင်း စစ်ဆေးပါ

**TypeScript Build အမှားများ**:
- ကို လုပ်ဆောင်ပါ `npm install` သက်ဆိုင်ရာ အက်ပ်ဖိုင်တွဲအတွင်း
- Node.js ဗားရှင်းသည် ကိုက်ညီမှုရှိကြောင်း စစ်ဆေးပါ
- ကို ရှင်းလင်းပြီး `node_modules` လိုအပ်ပါက ပြန်လည်တပ်ဆင်ပါ

**API အထောက်အထား အတည်ပြုမှု အမှားများ**:
- ကို စစ်ဆေးပါ `.env` ဖိုင်ရှိပြီး မှန်ကန်သော တန်ဖိုးများ ပါဝင်ကြောင်း
- API key များ မှန်ကန်ပြီး သက်တမ်းမကုန်သေးကြောင်း စစ်ဆေးပါ
- သင့်ဒေသအတွက် endpoint URL များ မှန်ကန်ကြောင်း သေချာပါစေ

**ပတ်ဝန်းကျင်ကိန်းရှင်များ ပျောက်နေခြင်း**:
- ကို ကူးယူပြီး `.env.copy` သို့ `.env`
- သင်လုပ်ဆောင်နေသော သင်ခန်းစာအတွက် လိုအပ်သည့်တန်ဖိုးအားလုံးကို ဖြည့်ပါ
- အပ်ဒိတ်လုပ်ပြီးနောက် အက်ပ်ကို ပြန်စတင်ပါ `.env`

## ထပ်ဆောင်းအရင်းအမြစ်များ

- [သင်ရိုးညွှန်းတမ်း တပ်ဆင်မှုလမ်းညွှန်](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [ပါဝင်ကူညီမှု လမ်းညွှန်ချက်များ](./CONTRIBUTING.md)
- [ကျင့်ဝတ်စည်းမျဉ်း](./CODE_OF_CONDUCT.md)
- [လုံခြုံရေးမူဝါဒ](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [အဆင့်မြင့်ကုဒ်နမူနာများ စုစည်းမှု](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## ပရောဂျက်အလိုက် မှတ်ချက်များ

- ဤသည်မှာ **ပညာရေးဆိုင်ရာ repository ဖြစ်ပြီး** ထုတ်လုပ်မှုကုဒ်မဟုတ်ဘဲ သင်ယူလေ့လာရန် အဓိကထားသည်
- သဘောတရားများကို သင်ကြားရန် နမူနာများကို ရည်ရွယ်ချက်ရှိရှိ ရိုးရှင်းစွာ ပြုလုပ်ထားသည်
- ကုဒ်အရည်အသွေးနှင့် သင်ကြားရေးအတွက် ရှင်းလင်းမှုကို မျှတစွာ ထိန်းညှိထားသည်
- သင်ခန်းစာတစ်ခုစီသည် သီးခြားဖြစ်ပြီး တစ်ခုချင်းစီကို လွတ်လပ်စွာ ပြီးမြောက်နိုင်သည်
- Repository သည် Azure OpenAI၊ OpenAI၊ Microsoft Foundry Models နှင့် Foundry Local၊ Ollama ကဲ့သို့ အင်တာနက်မလိုသော ပံ့ပိုးသူများအပါအဝင် API ပံ့ပိုးသူအမျိုးမျိုးကို ပံ့ပိုးသည်
- အကြောင်းအရာများကို ဘာသာစကားအမျိုးမျိုးဖြင့် ရရှိနိုင်ပြီး အလိုအလျောက်ဘာသာပြန်လုပ်ငန်းစဉ်များ ပါဝင်သည်
- မေးခွန်းများနှင့် အကူအညီများအတွက် Discord တွင် တက်ကြွသော အသိုင်းအဝိုင်းရှိသည်

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->