# LLM ဝန်ဆောင်မှုပေးသူကို ရွေးချယ်ခြင်းနှင့် စီစဉ်သတ်မှတ်ခြင်း 🔑

တာဝန်ပေးချက်များကို **လည်း** Large Language Model တစ်ခု သို့မဟုတ် တစ်ခုထက်ပိုသော မော်ဒယ် (LLM) များကို OpenAI၊ Azure သို့မဟုတ် Hugging Face ကဲ့သို့ ပံ့ပိုးထားသော ဝန်ဆောင်မှုပေးသူမှတစ်ဆင့် အသုံးပြုနိုင်ရန် စီစဉ်သတ်မှတ်နိုင်သည်။ ၎င်းတို့တွင် မှန်ကန်သော အထောက်အထားများဖြင့် ပရိုဂရမ်မှတစ်ဆင့် ဝင်ရောက်အသုံးပြုနိုင်သည့် _လက်ခံထားသော endpoint_ (API) တစ်ခု ပါဝင်ပြီး (API key သို့မဟုတ် token)လိုအပ်သည်။ ဤသင်ခန်းစာတွင် အောက်ပါဝန်ဆောင်မှုပေးသူများကို ဆွေးနွေးထားသည်။

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) အဓိက GPT စီးရီးအပါအဝင် မော်ဒယ်အမျိုးမျိုးကို ပေးသည်။
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) လုပ်ငန်းသုံးအဆင့်နှင့် ကိုက်ညီမှုကို အလေးပေးသည့် OpenAI မော်ဒယ်များအတွက်
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI၊ Meta၊ Mistral၊ Cohere၊ Microsoft နှင့် အခြားကုမ္ပဏီများ၏ မော်ဒယ်များအတွက်ဖြစ်ပြီး endpoint က ပံ့ပိုးသည့်အတိုင်း Microsoft Entra ID သို့မဟုတ် resource API key ဖြင့် အထောက်အထားစစ်ဆေးနိုင်သည်
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) open-source မော်ဒယ်များနှင့် inference server များအတွက်
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) သို့မဟုတ် [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) သင့်စက်ပေါ်တွင် မော်ဒယ်များကို cloud စာရင်းသွင်းမှုမလိုဘဲ အော့ဖ်လိုင်းအပြည့်အဝ အသုံးပြုလိုပါက

**ဤလေ့ကျင့်ခန်းများအတွက် သင့်ကိုယ်ပိုင်အကောင့်များကို အသုံးပြုရမည်**. တာဝန်ပေးချက်များသည် ရွေးချယ်လုပ်ဆောင်နိုင်သောကြောင့် သင့်စိတ်ဝင်စားမှုအလိုက် ဝန်ဆောင်မှုပေးသူတစ်ဦး၊ အားလုံး သို့မဟုတ် တစ်ဦးမျှမဟုတ်ဘဲ စီစဉ်နိုင်သည်။ စာရင်းသွင်းရန် လမ်းညွှန်ချက်အချို့မှာ-

| စာရင်းသွင်းရန် | ကုန်ကျစရိတ် | API Key | စမ်းသပ်အသုံးပြုရန် | မှတ်ချက်များ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [ဈေးနှုန်း](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [ပရောဂျက်အလိုက်](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ကုဒ်မလို၊ ဝဘ်](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | မော်ဒယ်များစွာ ရရှိနိုင်သည် |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [ဈေးနှုန်း](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [ဝင်ရောက်ခွင့်အတွက် ကြိုတင်လျှောက်ထားရမည်](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [ဈေးနှုန်း](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ပရောဂျက်စီစဉ်သတ်မှတ်မှု](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry စမ်းသပ်အသုံးပြုရန်](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure စာရင်းသွင်းမှု လိုအပ်သည်။ မော်ဒယ်/ကိရိယာအသုံးပြုခ၊ အစမ်းအသုံးပြုခွင့်နှင့် ကန့်သတ်ပမာဏများကို စစ်ဆေးပါ |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [ဈေးနှုန်း](https://huggingface.co/pricing) | [ဝင်ရောက်အသုံးပြုခွင့် တိုကင်များ](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat တွင် ရရှိနိုင်သော မော်ဒယ်များ ကန့်သတ်ထားသည်](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | အခမဲ့ (သင့်စက်ပေါ်တွင် လုပ်ဆောင်သည်) | မလိုအပ်ပါ | [Local CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | အော့ဖ်လိုင်းအပြည့်အဝ၊ OpenAI နှင့် ကိုက်ညီသော endpoint |
| | | | | |

အောက်ပါညွှန်ကြားချက်များအတိုင်း _စီစဉ်သတ်မှတ်ပါ_ ဤ repository ကို မတူညီသော ဝန်ဆောင်မှုပေးသူများနှင့် အသုံးပြုရန်။ သီးခြားဝန်ဆောင်မှုပေးသူတစ်ဦး လိုအပ်သည့် တာဝန်ပေးချက်များတွင် ဖိုင်အမည်၌ အောက်ပါ tag များထဲမှ တစ်ခု ပါဝင်မည်-

- `aoai` - Azure OpenAI endpoint နှင့် key လိုအပ်သည်
- `oai` - OpenAI endpoint နှင့် key လိုအပ်သည်
- `hf` - Hugging Face token လိုအပ်သည်
- `githubmodels` - ယခင်ဖိုင်အမည်ရှေ့ဆက်စာသား၊ ပြောင်းရွှေ့ထားသော ဤနမူနာများအတွက် Microsoft Foundry Models endpoint နှင့် key လိုအပ်သည်

ဝန်ဆောင်မှုပေးသူ တစ်ဦး၊ မည်သူမျှမဟုတ်၊ သို့မဟုတ် အားလုံးကို စီစဉ်သတ်မှတ်နိုင်သည်။ သက်ဆိုင်ရာ တာဝန်ပေးချက်များသည် အထောက်အထားများ မရှိပါက အမှားပြမည်သာဖြစ်သည်။

## ဖန်တီးရန် `.env` ဖိုင်

အထက်ပါလမ်းညွှန်ချက်များကို ဖတ်ပြီး သက်ဆိုင်ရာ ဝန်ဆောင်မှုပေးသူထံ စာရင်းသွင်းကာ လိုအပ်သော အထောက်အထားများကို ရယူပြီးဖြစ်သည်ဟု ယူဆထားသည် (API_KEY သို့မဟုတ် token)။ Azure OpenAI အတွက် Azure OpenAI Service တွင် အသုံးပြုနိုင်သော deployment တစ်ခုလည်း ရှိသည်ဟု ယူဆထားသည် (endpoint) တစ်ခုနှင့် chat completion အတွက် အနည်းဆုံး GPT မော်ဒယ်တစ်ခု deployment လုပ်ထားရမည်။

နောက်တစ်ဆင့်မှာ သင့် **စက်တွင်းပတ်ဝန်းကျင် ကိန်းရှင်များ** ကို အောက်ပါအတိုင်း စီစဉ်သတ်မှတ်ရန်ဖြစ်သည်။

1. root ဖိုလ်ဒါထဲတွင် `.env.copy` အောက်ပါအတိုင်း ပါဝင်သင့်သော ဖိုင်ကို ရှာပါ-

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. ထိုဖိုင်ကို `.env` အောက်ပါ command ကို အသုံးပြုပြီး ကူးယူပါ။ ဤဖိုင်ကို _gitignore ထဲတွင် ထည့်ထားသောကြောင့်_, လျှို့ဝှက်အချက်အလက်များကို ဘေးကင်းစေသည်။

   ```bash
   cp .env.copy .env
   ```

3. တန်ဖိုးများကို ဖြည့်ပါ (၏ ညာဘက်ခြမ်းရှိ နေရာအစားထိုးစာသားများကို `=`) နောက်အပိုင်းတွင် ဖော်ပြထားသည့်အတိုင်း အစားထိုးပါ။

4. (ရွေးချယ်စရာ) GitHub Codespaces ကို အသုံးပြုပါက ပတ်ဝန်းကျင်ကိန်းရှင်များကို _Codespaces secrets_ အဖြစ် ဤ repository နှင့် ချိတ်ဆက်သိမ်းဆည်းနိုင်သည်။ ထိုအခြေအနေတွင် စက်တွင်း .env ဖိုင်ကို စီစဉ်ရန် မလိုပါ။ **သို့သော် ဤရွေးချယ်စရာသည် GitHub Codespaces ကို အသုံးပြုမှသာ အလုပ်လုပ်ကြောင်း သတိပြုပါ.** Docker Desktop ကို အသုံးပြုပါက .env ဖိုင်ကို စီစဉ်ရန် လိုအပ်နေဆဲဖြစ်သည်။

## ဖြည့်သွင်းရန် `.env` ဖိုင်

ကိန်းရှင်အမည်များ၏ အဓိပ္ပာယ်ကို သိရှိရန် အမြန်ကြည့်ကြရအောင်-

| ကိန်းရှင်  | ဖော်ပြချက်  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | ဤသည်မှာ သင့်ပရိုဖိုင်တွင် စီစဉ်သတ်မှတ်ထားသော အသုံးပြုသူဝင်ရောက်ခွင့် token ဖြစ်သည် |
| OPENAI_API_KEY | Azure မဟုတ်သော OpenAI endpoint များအတွက် ဝန်ဆောင်မှုကို အသုံးပြုရာတွင် လိုအပ်သော ခွင့်ပြုချက် key ဖြစ်သည် |
| AZURE_OPENAI_API_KEY | ဤဝန်ဆောင်မှုကို အသုံးပြုရန် လိုအပ်သော ခွင့်ပြုချက် key ဖြစ်သည် |
| AZURE_OPENAI_ENDPOINT | Azure OpenAI resource တစ်ခုအတွက် deployment လုပ်ထားသော endpoint ဖြစ်သည် |
| AZURE_OPENAI_DEPLOYMENT | ဤသည်မှာ _စာသားဖန်တီးမှု_ မော်ဒယ် deployment endpoint ဖြစ်သည် |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ဤသည်မှာ _စာသား embedding_ မော်ဒယ် deployment endpoint ဖြစ်သည် |
| AZURE_INFERENCE_ENDPOINT | ဤသည်မှာ သင့် Microsoft Foundry resource ၏ အခြေခံ endpoint ဖြစ်သည် (ဥပမာ `https://<resource-name>.services.ai.azure.com`)၊ Microsoft Foundry Models အတွက် အသုံးပြုသည်။ နမူနာများက ၎င်းကို `/openai/v1/` နောက်ဆက်တွဲထည့်သည် |
| AZURE_INFERENCE_CREDENTIAL | ဤသည်မှာ သင့် Microsoft Foundry ပရောဂျက်အတွက် API key ဖြစ်သည် |
| | |

မှတ်ချက်- နောက်ဆုံး Azure OpenAI ကိန်းရှင်နှစ်ခုသည် chat completion (စာသားဖန်တီးမှု) နှင့် vector ရှာဖွေမှု (embeddings) တို့အတွက် ပုံမှန်မော်ဒယ်ကို သတ်မှတ်ပေးသည်။ ၎င်းတို့ကို စီစဉ်နည်းကို သက်ဆိုင်ရာ တာဝန်ပေးချက်များတွင် ဖော်ပြမည်။

## Azure OpenAI ကို စီစဉ်သတ်မှတ်ခြင်း- Portal မှတစ်ဆင့်

> **မှတ်ချက်:** Azure OpenAI Service သည် ယခုအခါ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)၏ အစိတ်အပိုင်းဖြစ်သည်။ Resource များနှင့် deployment များကို Azure Portal တွင် တွေ့နိုင်သေးသော်လည်း နေ့စဉ်မော်ဒယ်စီမံခန့်ခွဲမှု (deployment များ၊ စမ်းသပ်အသုံးပြုမှုနှင့် စောင့်ကြည့်မှု) တို့ကို ယခင်သီးခြား "Azure OpenAI Studio" အစား Foundry portal တွင် လုပ်ဆောင်သည်။

Azure OpenAI endpoint နှင့် key တန်ဖိုးများကို [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) တွင် တွေ့နိုင်သည်။ ထို့ကြောင့် ထိုနေရာမှ စတင်ကြပါစို့။

1. သွားပါ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. ကို နှိပ်ပါ **Keys and Endpoint** ဘေးဘက်မီနူးရှိ ရွေးချယ်စရာကို (ဘယ်ဘက်ရှိ).
1. ကို နှိပ်ပါ **Show Keys** - အောက်ပါတို့ကို မြင်ရမည်- KEY 1၊ KEY 2 နှင့် Endpoint။
1. အတွက် KEY 1 တန်ဖိုးကို အသုံးပြုပါ AZURE_OPENAI_API_KEY
1. အတွက် Endpoint တန်ဖိုးကို အသုံးပြုပါ AZURE_OPENAI_ENDPOINT

ထို့နောက် deployment လုပ်ထားသော သီးခြားမော်ဒယ်များအတွက် endpoint များကို ရယူရမည်။

1. ကို နှိပ်ပါ **Model deployments** ဘေးဘက်မီနူးရှိ ရွေးချယ်စရာကို (ဘယ်ဘက်မီနူးရှိ) Azure OpenAI resource အတွက်။
1. ဖွင့်လာသော စာမျက်နှာတွင် **Go to Microsoft Foundry portal** (သို့မဟုတ် **Manage Deployments**, သင့် resource အမျိုးအစားအလိုက် ကို နှိပ်ပါ)

ဤနည်းဖြင့် Microsoft Foundry portal သို့ ရောက်သွားမည်ဖြစ်ပြီး အောက်တွင် ဖော်ပြထားသည့်အတိုင်း အခြားတန်ဖိုးများကို ရှာတွေ့နိုင်မည်။

## Azure OpenAI ကို စီစဉ်သတ်မှတ်ခြင်း- Microsoft Foundry portal မှတစ်ဆင့်

1. သွားပါ [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **သင့် resource မှတစ်ဆင့်** အထက်တွင် ဖော်ပြထားသည့်အတိုင်း။
1. ကို နှိပ်ပါ **Deployments** တက်ဘ်ကို (ဘေးဘက်၊ ဘယ်ဘက်ရှိ) လက်ရှိ deployment လုပ်ထားသော မော်ဒယ်များကို ကြည့်ရန်။
1. လိုချင်သော မော်ဒယ်ကို deployment မလုပ်ရသေးပါက **Deploy model** ကို အသုံးပြုပြီး ၎င်းကို [မော်ဒယ်ကတ်တလောက်မှ deployment လုပ်ပါ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. သင်သည် _စာသားဖန်တီးမှု_ မော်ဒယ်တစ်ခု လိုအပ်မည်ဖြစ်ပြီး အောက်ပါတစ်ခုကို အကြံပြုပါသည်- **gpt-5-mini**
1. သင်သည် _စာသား embedding_ မော်ဒယ်တစ်ခု လိုအပ်မည်ဖြစ်ပြီး အောက်ပါတစ်ခုကို အကြံပြုပါသည် **text-embedding-3-small**

ယခု ပတ်ဝန်းကျင်ကိန်းရှင်များကို အသုံးပြုထားသော _Deployment name_ နှင့် ကိုက်ညီအောင် အပ်ဒိတ်လုပ်ပါ။ အမည်ကို သီးသန့်ပြောင်းလဲထားခြင်းမရှိပါက မော်ဒယ်အမည်နှင့် တူညီလေ့ရှိသည်။ ဥပမာအားဖြင့် အောက်ပါအတိုင်း ဖြစ်နိုင်သည်-

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env ဖိုင်ကို ပြီးသောအခါ သိမ်းရန် မမေ့ပါနှင့်**. ယခု ဖိုင်ကို ပိတ်ပြီး notebook ကို လုပ်ဆောင်ရန် ညွှန်ကြားချက်များသို့ ပြန်သွားနိုင်ပါပြီ။

## OpenAI ကို စီစဉ်သတ်မှတ်ခြင်း- ပရိုဖိုင်မှတစ်ဆင့်

သင့် OpenAI API key ကို [OpenAI အကောင့်](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)တွင် ရှာနိုင်သည်။ အကောင့်မရှိပါက စာရင်းသွင်းပြီး API key တစ်ခု ဖန်တီးနိုင်သည်။ key ရရှိပြီးပါက ၎င်းကို အသုံးပြုပြီး `OPENAI_API_KEY` ကိန်းရှင်ကို `.env` ဖိုင်တွင် ဖြည့်နိုင်သည်။

## Hugging Face ကို စီစဉ်သတ်မှတ်ခြင်း- ပရိုဖိုင်မှတစ်ဆင့်

သင့် Hugging Face token ကို ပရိုဖိုင်ရှိ [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)အောက်တွင် တွေ့နိုင်သည်။ ၎င်းတို့ကို အများမြင်နိုင်အောင် မတင်ပါနှင့်၊ မျှဝေခြင်းလည်း မပြုပါနှင့်။ ယင်းအစား ဤပရောဂျက်အတွက် token အသစ်တစ်ခု ဖန်တီးပြီး ၎င်းကို `.env` ဖိုင်ရှိ `HUGGING_FACE_API_KEY` ကိန်းရှင်အောက်တွင် ကူးထည့်ပါ။ _မှတ်ချက်:_ နည်းပညာအရ ၎င်းသည် API key မဟုတ်သော်လည်း အထောက်အထားစစ်ဆေးရန် အသုံးပြုသောကြောင့် တစ်သမတ်တည်းဖြစ်စေရန် ထိုအမည်ပေးပုံကို ဆက်လက်အသုံးပြုထားသည်။

## Microsoft Foundry Models ကို စီစဉ်သတ်မှတ်ခြင်း- Portal မှတစ်ဆင့်

> **မှတ်ချက်:** Microsoft Foundry Models တွင် ဝန်ဆောင်မှုပေးသူအများအပြား၏ မော်ဒယ်ကတ်တလောက် ရှိသည်။ အသုံးပြုမှုသည် အခမဲ့ဖြစ်မည်ဟု အာမမခံနိုင်ပါ- စာရင်းသွင်းမှုငွေတောင်းခံမှု၊ မော်ဒယ်ဈေးနှုန်းနှင့် ကန့်သတ်ပမာဏများကို စစ်ဆေးပါ။ လက်ရှိသင်တန်းနမူနာများသည် resource တစ်ခု၏ `/openai/v1/` endpoint မှတစ်ဆင့် ပုံမှန် OpenAI SDK ကို အသုံးပြုသည်။

1. သွားပါ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) သို့ သွားပြီး ဖန်တီးပါ (သို့မဟုတ် ဖွင့်ပါ) Foundry ပရောဂျက်တစ်ခုကို။
1. ကြည့်ရှုပါ [မော်ဒယ်ကတ်တလောက်ကို](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ပြီး မော်ဒယ်တစ်ခုကို deployment လုပ်ပါ၊ ဥပမာ `gpt-5-mini`.
1. ပရောဂျက်၏ **Overview** စာမျက်နှာတွင် **endpoint** နှင့် **API key**.
1. ကို ကူးယူပါ `AZURE_INFERENCE_CREDENTIAL` key တန်ဖိုးကို၊ resource ၏ အခြေခံ URL ကို `AZURE_INFERENCE_ENDPOINT` အတွက် အသုံးပြုပြီး `.env` သင့် `https://<resource-name>.services.ai.azure.com`သာ `/models` သို့မဟုတ် `/api/projects/...` နောက်ဆက်တွဲစာသားမပါဘဲ `/openai/v1/` နမူနာများက ၎င်းကို နောက်ဆက်တွဲထည့်ကာ `openai` SDK ကို အသုံးပြုသောကြောင့် တူညီသော endpoint ကို OpenAI မော်ဒယ်များ (ဥပမာ `gpt-5-mini`) နှင့် အခြားကတ်တလောက်မော်ဒယ်များ (ဥပမာ `Llama-3.3-70B-Instruct`).

### သင်ခန်းစာ 17- key မလိုသော agent စီစဉ်မှု

[သင်ခန်းစာ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) သည် အသုံးပြုသည် **ပရောဂျက်
endpoint ကို**, အထက်ပါ resource အခြေခံ URL မဟုတ်ပါ။ Python 3.12+ (သို့မဟုတ် .NET 8
SDK)၊ မော်ဒယ် deployment တစ်ခုနှင့် **Foundry User** အခန်းကဏ္ဍရှိသော Entra identity တစ်ခု လိုအပ်သည်
(ယခင်က **Azure AI User**) ဟုခေါ်သော အခန်းကဏ္ဍကို
သင့်လျော်သော scope တွင် သတ်မှတ်ပါ။ Resource/နှင့် deployment ဖန်တီးရန် ထပ်ဆောင်းခွင့်ပြုချက်များ လိုအပ်သည်။
လိုက်နာပါ [Foundry resource အမြန်စတင်လမ်းညွှန်ကို](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

လုပ်ဆောင်ပါ `az login`၊ သင့်စာရင်းသွင်းမှုကို ရွေးချယ်ပြီးနောက် သင်ခန်းစာ 17 ၏
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ကို `.env` ထိုသင်ခန်းစာ၏ ဖိုလ်ဒါအတွင်း ကူးထည့်ပါ-

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

သင်ခန်းစာအတွက် သတ်မှတ်ထားသော လိုအပ်ချက်များကို ထည့်သွင်းပါ။ Agent Framework ကို
သင်တန်းတစ်ခုလုံး၏ ပတ်ဝန်းကျင်တွင် ထည့်သွင်းခြင်းအစား။ နမူနာများသည် Python တွင် `AzureCliCredential` နှင့် .NET တွင်
`DefaultAzureCredential` ကို အသုံးပြုသည်။ deployment လုပ်ထားသော အပလီကေးရှင်းများအတွက် managed
identity ကို ကိုယ်တိုင်စီစဉ်ပါ။ မော်ဒယ် API key သို့မဟုတ် GitHub အထောက်အထား မလိုအပ်ပါ။

## အော့ဖ်လိုင်း / ဒေသတွင်း ဝန်ဆောင်မှုပေးသူများ

cloud စာရင်းသွင်းမှုကို လုံးဝမသုံးလိုပါက ကိုက်ညီသော open မော်ဒယ်များကို သင့်စက်ပေါ်တွင် တိုက်ရိုက် လုပ်ဆောင်နိုင်သည်-

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft ၏ စက်ပေါ်တွင် လုပ်ဆောင်သည့် runtime ဖြစ်သည်။ ၎င်းသည် အကောင်းဆုံးလုပ်ဆောင်မှုပေးသူကို အလိုအလျောက် ရွေးချယ်ပေးသည် (NPU၊ GPU သို့မဟုတ် CPU) နှင့် OpenAI နှင့် ကိုက်ညီသော endpoint တစ်ခုကို ပေးထားသောကြောင့် သင်တန်းရှိ နမူနာကုဒ်အများစုကို အနည်းငယ်သာ ပြင်ဆင်ပြီး ပြန်လည်အသုံးပြုနိုင်သည်။ စတင်ရန် [Foundry Local စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) ကို ကြည့်ပါ၊ သို့မဟုတ် ထည့်သွင်းပါ `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama၊ Phi၊ Mistral နှင့် Gemma ကဲ့သို့သော open မော်ဒယ်များကို စက်တွင်းတွင် လုပ်ဆောင်ရန် လူကြိုက်များသည့် အခြားရွေးချယ်စရာတစ်ခုဖြစ်သည်။

ကြည့်ပါ [သင်ခန်းစာ 19- SLM များဖြင့် တည်ဆောက်ခြင်း](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) ရွေးချယ်စရာနှစ်ခုစလုံးကို လက်တွေ့အသုံးပြုသည့် နမူနာများအတွက်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->