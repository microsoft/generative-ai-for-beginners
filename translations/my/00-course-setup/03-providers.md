# LLM ပံ့ပိုးသူကို ရွေးချယ်ခြင်းနှင့် ပြင်ဆင်သတ်မှတ်ခြင်း 🔑

လေ့ကျင့်ခန်းများကို **လိုအပ်ပါက** Large Language Model တစ်ခု သို့မဟုတ် တစ်ခုထက်ပိုသော (LLM) deployment များနှင့် အလုပ်လုပ်ရန် OpenAI၊ Azure သို့မဟုတ် Hugging Face ကဲ့သို့သော ပံ့ပိုးထားသည့် ဝန်ဆောင်မှုပေးသူမှတစ်ဆင့်လည်း သတ်မှတ်နိုင်သည်။ ၎င်းတို့သည် _လက်ခံထားရှိသော endpoint_ (API) ကို ပေးထားပြီး မှန်ကန်သော အထောက်အထားများဖြင့် ပရိုဂရမ်မှတစ်ဆင့် အသုံးပြုနိုင်သည် (API key သို့မဟုတ် token)။ ဤသင်တန်းတွင် အောက်ပါ ပံ့ပိုးသူများကို ဆွေးနွေးထားသည်။

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) အဓိက GPT စီးရီးအပါအဝင် မော်ဒယ်အမျိုးမျိုး ရရှိနိုင်သည်။
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) လုပ်ငန်းကြီးများတွင် အသုံးပြုရန် အဆင်သင့်ဖြစ်မှုကို အလေးထားသော OpenAI မော်ဒယ်များအတွက်
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI၊ Meta၊ Mistral၊ Cohere၊ Microsoft နှင့် အခြားပံ့ပိုးသူများ၏ မော်ဒယ်များအတွက်ဖြစ်ပြီး endpoint က ပံ့ပိုးသည့်အတိုင်း Microsoft Entra ID သို့မဟုတ် resource API key ဖြင့် အထောက်အထားစစ်ဆေးနိုင်သည်။
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) open-source မော်ဒယ်များနှင့် inference server အတွက်
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) သို့မဟုတ် [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) cloud subscription မလိုဘဲ မိမိစက်ပေါ်တွင် မော်ဒယ်များကို အော့ဖ်လိုင်းဖြင့် အပြည့်အဝ လုပ်ဆောင်လိုပါက အသုံးပြုနိုင်သည်။

**ဤလေ့ကျင့်ခန်းများအတွက် သင့်ကိုယ်ပိုင်အကောင့်များကို အသုံးပြုရပါမည်**. လေ့ကျင့်ခန်းများသည် မဖြစ်မနေ လုပ်ရမည့်အရာများ မဟုတ်သဖြင့် သင့်စိတ်ဝင်စားမှုအပေါ်မူတည်၍ ပံ့ပိုးသူတစ်ခု၊ အားလုံး သို့မဟုတ် မည်သည့်ပံ့ပိုးသူကိုမျှ မသတ်မှတ်ရန် ရွေးချယ်နိုင်သည်။ အကောင့်ဖွင့်ရန် လမ်းညွှန်ချက်အချို့မှာ အောက်ပါအတိုင်းဖြစ်သည်။

| အကောင့်ဖွင့်ရန် | ကုန်ကျစရိတ် | API Key | စမ်းသပ်ခန်း | မှတ်ချက်များ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [စျေးနှုန်း](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [ပရောဂျက်အခြေပြု](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ကုဒ်ရေးရန်မလို၊ ဝဘ်](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | မော်ဒယ်အများအပြား ရရှိနိုင်သည် |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [စျေးနှုန်း](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK အမြန်စတင်ရန်](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio အမြန်စတင်ရန်](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [အသုံးပြုခွင့်အတွက် ကြိုတင်လျှောက်ထားရမည်](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [စျေးနှုန်း](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ပရောဂျက် ပြင်ဆင်သတ်မှတ်ခြင်း](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry စမ်းသပ်ခန်း](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure subscription လိုအပ်သည်။ မော်ဒယ်၏/tool ကုန်ကျစရိတ်၊ အစမ်းသုံးခွင့်နှင့် ခွဲတမ်းများကို စစ်ဆေးပါ |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [စျေးနှုန်း](https://huggingface.co/pricing) | [Access Token များ](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat တွင် မော်ဒယ်အရေအတွက် ကန့်သတ်ထားသည်](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | အခမဲ့ (သင့်စက်ပေါ်တွင် လုပ်ဆောင်သည်) | မလိုအပ်ပါ | [Local CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | အော့ဖ်လိုင်း အပြည့်အဝ အသုံးပြုနိုင်သော၊ OpenAI နှင့် တွဲဖက်အသုံးပြုနိုင်သည့် endpoint |
| | | | | |

ဤ repository ကို ပံ့ပိုးသူအမျိုးမျိုးနှင့် အသုံးပြုရန် _ပြင်ဆင်သတ်မှတ်ဖို့_ အောက်ပါညွှန်ကြားချက်များကို လိုက်နာပါ။ သီးခြားပံ့ပိုးသူတစ်ခု လိုအပ်သော လေ့ကျင့်ခန်းများ၏ ဖိုင်အမည်တွင် ဤ tag များထဲမှ တစ်ခု ပါဝင်မည်။

- `aoai` - Azure OpenAI endpoint နှင့် key လိုအပ်သည်
- `oai` - OpenAI endpoint နှင့် key လိုအပ်သည်
- `hf` - Hugging Face token လိုအပ်သည်
- `githubmodels` - ယခင်ဖိုင်အမည် ရှေ့ဆက်။ ပြောင်းရွှေ့ထားသော ဤနမူနာများအတွက် Microsoft Foundry Models endpoint နှင့် key လိုအပ်သည်

ပံ့ပိုးသူတစ်ခု၊ အားလုံး သို့မဟုတ် မည်သည့်ပံ့ပိုးသူကိုမျှ မသတ်မှတ်ဘဲ ထားနိုင်သည်။ အထောက်အထားများ မရှိပါက သက်ဆိုင်ရာ လေ့ကျင့်ခန်းများတွင် အမှားပြမည်ဖြစ်သည်။

## ဖန်တီးရန် `.env` ဖိုင်

အထက်ပါလမ်းညွှန်ချက်ကို ဖတ်ပြီး သက်ဆိုင်ရာ ပံ့ပိုးသူတွင် အကောင့်ဖွင့်ကာ လိုအပ်သော အထောက်အထားစစ်ဆေးရေး အချက်အလက်များကို ရရှိထားသည်ဟု ယူဆပါသည် (API_KEY သို့မဟုတ် token)။ Azure OpenAI အတွက်မူ တရားဝင် Azure OpenAI Service deployment တစ်ခုလည်း ရှိပြီး (endpoint) chat completion အတွက် အနည်းဆုံး GPT မော်ဒယ်တစ်ခုကို deploy လုပ်ထားသည်ဟု ယူဆပါသည်။

နောက်တစ်ဆင့်မှာ သင့် **local environment variable များကို** အောက်ပါအတိုင်း ပြင်ဆင်သတ်မှတ်ရန်ဖြစ်သည်။

1. root folder ထဲတွင် `.env.copy` ဖိုင်ကို ရှာပါ။ ၎င်းတွင် အောက်ပါကဲ့သို့ အကြောင်းအရာများ ပါရှိသင့်သည်။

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

2. ထိုဖိုင်ကို အောက်ပါ command ဖြင့် `.env` သို့ ကူးယူပါ။ ဤဖိုင်ကို _gitignore တွင် ထည့်ထားသဖြင့်_, လျှို့ဝှက်ချက်များကို လုံခြုံစွာ ထိန်းသိမ်းပေးသည်။

   ```bash
   cp .env.copy .env
   ```

3. တန်ဖိုးများကို ဖြည့်ပါ (ညာဘက်ရှိ placeholder များကို အစားထိုးပါ `=`) နောက်အပိုင်းတွင် ဖော်ပြထားသည့်အတိုင်း လုပ်ဆောင်ပါ။

4. (ရွေးချယ်နိုင်သောနည်းလမ်း) GitHub Codespaces ကို အသုံးပြုပါက environment variable များကို ဤ repository နှင့် ချိတ်ဆက်ထားသည့် _Codespaces secrets_ အဖြစ် သိမ်းဆည်းနိုင်သည်။ ထိုအခြေအနေတွင် local .env ဖိုင်ကို သတ်မှတ်ရန် မလိုပါ။ **သို့သော် ဤနည်းလမ်းသည် GitHub Codespaces ကို အသုံးပြုမှသာ အလုပ်လုပ်ကြောင်း သတိပြုပါ.** Docker Desktop ကို အသုံးပြုပါက .env ဖိုင်ကို သတ်မှတ်ရန် လိုအပ်ဆဲဖြစ်သည်။

## ဖြည့်သွင်းရန် `.env` ဖိုင်

Variable အမည်များက မည်သည်ကို ကိုယ်စားပြုကြောင်း သိရန် အမြန်ကြည့်ကြပါစို့။

| Variable  | ဖော်ပြချက်  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | ဤသည်မှာ သင့်ပရိုဖိုင်တွင် သတ်မှတ်ထားသော user access token ဖြစ်သည် |
| OPENAI_API_KEY | ဤသည်မှာ Azure မဟုတ်သော OpenAI endpoint များအတွက် ဝန်ဆောင်မှုကို အသုံးပြုခွင့်ပေးသည့် key ဖြစ်သည် |
| AZURE_OPENAI_API_KEY | ဤသည်မှာ ထိုဝန်ဆောင်မှုကို အသုံးပြုခွင့်ပေးသည့် key ဖြစ်သည် |
| AZURE_OPENAI_ENDPOINT | ဤသည်မှာ Azure OpenAI resource အတွက် deploy လုပ်ထားသော endpoint ဖြစ်သည် |
| AZURE_OPENAI_DEPLOYMENT | ဤသည်မှာ _စာသားထုတ်လုပ်သည့်_ မော်ဒယ် deployment endpoint ဖြစ်သည် |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ဤသည်မှာ _စာသား embedding ပြုလုပ်သည့်_ မော်ဒယ် deployment endpoint ဖြစ်သည် |
| AZURE_INFERENCE_ENDPOINT | ဤသည်မှာ သင့် Microsoft Foundry resource ၏ အခြေခံ endpoint ဖြစ်သည် (ဥပမာ `https://<resource-name>.services.ai.azure.com`)၊ Microsoft Foundry Models အတွက် အသုံးပြုသည်။ နမူနာများက ၎င်း၏နောက်တွင် `/openai/v1/` ကို ထပ်ပေါင်းသည် |
| AZURE_INFERENCE_CREDENTIAL | ဤသည်မှာ သင့် Microsoft Foundry ပရောဂျက်၏ API key ဖြစ်သည် |
| | |

မှတ်ချက်။ နောက်ဆုံး Azure OpenAI variable နှစ်ခုသည် chat completion (စာသားထုတ်လုပ်ခြင်း) နှင့် vector search (embedding ပြုလုပ်ခြင်း) အတွက် မူရင်းမော်ဒယ်များကို အစဉ်လိုက် ဖော်ပြသည်။ ၎င်းတို့ကို သတ်မှတ်ရန် ညွှန်ကြားချက်များကို သက်ဆိုင်ရာ လေ့ကျင့်ခန်းများတွင် ဖော်ပြထားမည်။

## Azure OpenAI ကို ပြင်ဆင်သတ်မှတ်ခြင်း - Portal မှ

> **မှတ်ချက်:** Azure OpenAI Service သည် ယခုအခါ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)၏ အစိတ်အပိုင်းဖြစ်သည်။ Resource နှင့် deployment များကို Azure Portal တွင် မြင်ရဆဲဖြစ်သော်လည်း နေ့စဉ်မော်ဒယ်စီမံခန့်ခွဲမှုကို (deployment များ၊ စမ်းသပ်ခန်း၊ စောင့်ကြည့်ခြင်း) ယခင် သီးခြားရှိခဲ့သော "Azure OpenAI Studio" အစား ယခု Foundry portal တွင် ပြုလုပ်ရသည်။

Azure OpenAI endpoint နှင့် key တန်ဖိုးများကို [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) တွင် တွေ့နိုင်သဖြင့် ထိုနေရာမှ စတင်ကြပါစို့။

1. ဤနေရာသို့ သွားပါ - [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. ဘေးဘက်ရှိ **Keys and Endpoint** ရွေးချယ်စရာကို နှိပ်ပါ (ဘယ်ဘက်မီနူး).
1. ဤအရာကို နှိပ်ပါ - **Show Keys** - အောက်ပါတို့ကို တွေ့ရမည် - KEY 1၊ KEY 2 နှင့် Endpoint။
1. KEY 1 တန်ဖိုးကို ဤအတွက် အသုံးပြုပါ - AZURE_OPENAI_API_KEY
1. Endpoint တန်ဖိုးကို ဤအတွက် အသုံးပြုပါ - AZURE_OPENAI_ENDPOINT

နောက်တစ်ဆင့်တွင် deploy လုပ်ထားသော မော်ဒယ်တစ်ခုစီ၏ endpoint များ လိုအပ်သည်။

1. Azure OpenAI resource ၏ ဘေးဘက်ရှိ **Model deployments** ရွေးချယ်စရာကို နှိပ်ပါ (ဘယ်ဘက်မီနူး) ။
1. ဖွင့်လာသော စာမျက်နှာတွင် ဤအရာကို နှိပ်ပါ - **Go to Microsoft Foundry portal** (သို့မဟုတ် **Manage Deployments**, သင့် resource အမျိုးအစားပေါ် မူတည်သည်)

၎င်းက သင့်ကို Microsoft Foundry portal သို့ ခေါ်သွားမည်ဖြစ်ပြီး အောက်တွင် ဖော်ပြထားသည့်အတိုင်း အခြားတန်ဖိုးများကို ရှာနိုင်မည်။

## Azure OpenAI ကို ပြင်ဆင်သတ်မှတ်ခြင်း - Microsoft Foundry portal မှ

1. အောက်တွင် ဖော်ပြထားသည့် [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **သို့ သင့် resource မှတစ်ဆင့်** အထက်တွင် ဖော်ပြထားသည့်အတိုင်း သွားပါ။
1. လက်ရှိ deploy လုပ်ထားသော မော်ဒယ်များကို ကြည့်ရန် **Deployments** tab ကို နှိပ်ပါ (ဘယ်ဘက်ဘေးမီနူး) ။
1. လိုချင်သော မော်ဒယ်ကို deploy မလုပ်ရသေးပါက **Deploy model** ကို အသုံးပြု၍ အောက်ပါနေရာမှ deploy လုပ်ပါ - [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. သင့်အတွက် _စာသားထုတ်လုပ်သည့်_ မော်ဒယ်တစ်ခု လိုအပ်သည် - အကြံပြုထားသည်မှာ **gpt-5-mini**
1. သင့်အတွက် _စာသား embedding ပြုလုပ်သည့်_ မော်ဒယ်တစ်ခု လိုအပ်သည် - အကြံပြုထားသည်မှာ **text-embedding-3-small**

ယခု အသုံးပြုထားသော _Deployment name_ နှင့် ကိုက်ညီစေရန် environment variable များကို အပ်ဒိတ်လုပ်ပါ။ သီးသန့်မပြောင်းလဲထားပါက ၎င်းသည် ပုံမှန်အားဖြင့် မော်ဒယ်အမည်နှင့် တူညီမည်။ ဥပမာ အောက်ပါအတိုင်း ဖြစ်နိုင်သည်။

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**ပြီးဆုံးသောအခါ .env ဖိုင်ကို သိမ်းဆည်းရန် မမေ့ပါနှင့်**. ယခု ဖိုင်မှထွက်ပြီး notebook ကို လုပ်ဆောင်ရန် ညွှန်ကြားချက်များသို့ ပြန်သွားနိုင်သည်။

## OpenAI ကို ပြင်ဆင်သတ်မှတ်ခြင်း - ပရိုဖိုင်မှ

သင့် OpenAI API key ကို သင့် [OpenAI အကောင့်](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)တွင် တွေ့နိုင်သည်။ အကောင့်မရှိပါက အကောင့်ဖွင့်ပြီး API key ဖန်တီးနိုင်သည်။ Key ရရှိပြီးနောက် ၎င်းကို `OPENAI_API_KEY` variable တွင် ဖြည့်ရန် အသုံးပြုနိုင်သည်။ ၎င်း variable သည် `.env` ဖိုင်ထဲတွင် ရှိသည်။

## Hugging Face ကို ပြင်ဆင်သတ်မှတ်ခြင်း - ပရိုဖိုင်မှ

သင့် Hugging Face token ကို ပရိုဖိုင်ရှိ [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)အောက်တွင် တွေ့နိုင်သည်။ ၎င်းတို့ကို အများမြင်နိုင်သည့်နေရာတွင် တင်ခြင်း သို့မဟုတ် မျှဝေခြင်း မပြုပါနှင့်။ ထိုအစား ဤပရောဂျက်တွင် အသုံးပြုရန် token အသစ်ဖန်တီးပြီး `.env` ဖိုင်ထဲရှိ `HUGGING_FACE_API_KEY` variable တွင် ကူးထည့်ပါ။ _မှတ်ချက်:_ နည်းပညာအရ ဤသည် API key မဟုတ်သော်လည်း အထောက်အထားစစ်ဆေးရန် အသုံးပြုသဖြင့် အမည်ပေးပုံ တစ်သမတ်တည်းဖြစ်စေရန် ထိုအတိုင်း ထားရှိသည်။

## Microsoft Foundry Models ကို ပြင်ဆင်သတ်မှတ်ခြင်း - Portal မှ

> **မှတ်ချက်:** Microsoft Foundry Models သည် ပံ့ပိုးသူအမျိုးမျိုး၏ မော်ဒယ်စာရင်းကို ပေးထားသည်။ အသုံးပြုမှုသည် အမြဲတမ်း အခမဲ့မဟုတ်ပါ။ Subscription ဘီလ်၊ မော်ဒယ်စျေးနှုန်းနှင့် ခွဲတမ်းများကို စစ်ဆေးပါ။ ရှိပြီးသား သင်တန်းနမူနာများသည် ပုံမှန် OpenAI SDK ကို resource ၏ `/openai/v1/` endpoint မှတစ်ဆင့် အသုံးပြုသည်။

1. ဤနေရာသို့ သွားပြီး [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) Foundry ပရောဂျက်တစ်ခု ဖန်တီးပါ (သို့မဟုတ် ဖွင့်ပါ) ။
1. ဤနေရာတွင် ကြည့်ရှုပြီး [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) မော်ဒယ်တစ်ခုကို deploy လုပ်ပါ၊ ဥပမာ `gpt-5-mini`.
1. ပရောဂျက်၏ **Overview** စာမျက်နှာတွင် **endpoint** နှင့် **API key**.
1. key တန်ဖိုးကို ဤနေရာအတွက် အသုံးပြုပါ - `AZURE_INFERENCE_CREDENTIAL` နှင့် resource ၏ အခြေခံ URL ကို ဤနေရာအတွက် အသုံးပြုပါ - `AZURE_INFERENCE_ENDPOINT` သင့် `.env` ဖိုင်တွင် - `https://<resource-name>.services.ai.azure.com`ကိုသာ အသုံးပြုပြီး `/models` သို့မဟုတ် `/api/projects/...` နောက်ဆက်ကို မထည့်ပါနှင့်။ နမူနာများက `/openai/v1/` ကို ၎င်း၏နောက်တွင် ပေါင်းထည့်ပြီး `openai` SDK ကို အသုံးပြုသောကြောင့် တူညီသော endpoint သည် OpenAI မော်ဒယ်များ (ဥပမာ `gpt-5-mini`) နှင့် catalog ရှိ အခြားမော်ဒယ်များအတွက်လည်း အလုပ်လုပ်သည် (ဥပမာ `Llama-3.3-70B-Instruct`).

### သင်ခန်းစာ 17 - key မလိုသော agent ပြင်ဆင်သတ်မှတ်မှု

[သင်ခန်းစာ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) သည် အထက်ပါ resource အခြေခံ URL မဟုတ်ဘဲ **project
endpoint ကို အသုံးပြုသည်**, ။ Python 3.11+ (သို့မဟုတ် .NET 8
SDK)၊ မော်ဒယ် deployment တစ်ခုနှင့် **Foundry User** role ရှိသော Entra identity တစ်ခု လိုအပ်သည်
(ယခင်က **Azure AI User**) ဟု ခေါ်သည်။ Role ကို
သင့်လျော်သော scope တွင် သတ်မှတ်ရမည်။ Resource/deployment ဖန်တီးရန် နောက်ထပ်ခွင့်ပြုချက်များ လိုအပ်သည်။
အောက်ပါလမ်းညွှန်ကို လိုက်နာပါ - [Foundry resource အမြန်စတင်ရန် လမ်းညွှန်](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

ဤ command ကို လုပ်ဆောင်ပါ - `az login`၊ သင့် subscription ကို ရွေးချယ်ပြီး သင်ခန်းစာ 17 ၏
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ကို အောက်ပါဖိုင်သို့ ကူးယူပါ - `.env` သက်ဆိုင်ရာ သင်ခန်းစာ directory ထဲတွင်

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Agent Framework ကို သင်တန်းတစ်ခုလုံးသုံး environment တွင် ထည့်မည့်အစား
သင်ခန်းစာအတွက် ဗားရှင်းသတ်မှတ်ထားသော လိုအပ်ချက်များကို ထည့်သွင်းပါ။ နမူနာများတွင် Python အတွက် `AzureCliCredential` နှင့် .NET အတွက်
`DefaultAzureCredential` ကို အသုံးပြုသည်။ Deploy လုပ်ထားသော application များအတွက် managed
identity ကို သီးသန့် သတ်မှတ်ပါ။ မော်ဒယ် API key သို့မဟုတ် GitHub အထောက်အထား မလိုအပ်ပါ။

## အော့ဖ်လိုင်း / Local ပံ့ပိုးသူများ

Cloud subscription ကို လုံးဝ မသုံးလိုပါက တွဲဖက်အသုံးပြုနိုင်သော အဖွင့်မော်ဒယ်များကို သင့်စက်ပေါ်တွင် တိုက်ရိုက် လုပ်ဆောင်နိုင်သည်။

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft ၏ စက်ပေါ်တွင် လုပ်ဆောင်သည့် runtime။ အကောင်းဆုံး execution provider ကို အလိုအလျောက် ရွေးချယ်ပေးပြီး (NPU၊ GPU သို့မဟုတ် CPU) OpenAI နှင့် တွဲဖက်အသုံးပြုနိုင်သော endpoint ကို ပေးသည်။ ထို့ကြောင့် ဤသင်တန်းရှိ နမူနာကုဒ်အများစုကို အနည်းငယ်သာ ပြောင်းလဲ၍ ပြန်သုံးနိုင်သည်။ စတင်ရန် အောက်ပါစာတမ်းကို ကြည့်ပါ - [Foundry Local စာတမ်း](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) သို့မဟုတ် အောက်ပါဖြင့် ထည့်သွင်းပါ - `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama၊ Phi၊ Mistral နှင့် Gemma ကဲ့သို့သော အဖွင့်မော်ဒယ်များကို စက်ပေါ်တွင် လုပ်ဆောင်ရန် လူသုံးများသည့် အခြားရွေးချယ်စရာ။

အောက်ပါသင်ခန်းစာကို ကြည့်ပါ - [သင်ခန်းစာ 19 - SLM များဖြင့် တည်ဆောက်ခြင်း](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) ရွေးချယ်စရာနှစ်ခုလုံးကို အသုံးပြုထားသော လက်တွေ့နမူနာများ ပါဝင်သည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->