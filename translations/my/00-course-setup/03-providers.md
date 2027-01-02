# LLM ဝန်ဆောင်မှုပေးသူကို ရွေးချယ်ခြင်းနှင့် ပြင်ဆင်သတ်မှတ်ခြင်း 🔑

လေ့ကျင့်ခန်းများ **နိုင်သည်** ကြီးမားသော ဘာသာစကားမော်ဒယ် (LLM) ဝန်ဆောင်မှုပေးသူဖြစ်သည့် OpenAI၊ Azure သို့မဟုတ် Hugging Face မှတစ်ဆင့် ဖြန့်ကျက်ထားသော မော်ဒယ်တစ်ခု သို့မဟုတ် တစ်ခုထက်ပိုသော မော်ဒယ်များနှင့်လည်း အလုပ်လုပ်ရန် ပြင်ဆင်နိုင်သည်။ ၎င်းတို့သည် _လက်ခံထားသော endpoint_ (API) မှန်ကန်သော အထောက်အထားများဖြင့် ပရိုဂရမ်မှတစ်ဆင့် ကျွန်ုပ်တို့ ဝင်ရောက်အသုံးပြုနိုင်သည့် (API key သို့မဟုတ် token)ကို ပေးဆောင်သည်။ ဤသင်တန်းတွင် အောက်ပါဝန်ဆောင်မှုပေးသူများကို ဆွေးနွေးထားသည်။

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) အဓိက GPT စီးရီးအပါအဝင် မော်ဒယ်အမျိုးမျိုးကို ပေးဆောင်သည်။
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) လုပ်ငန်းသုံးရန် အဆင်သင့်ဖြစ်မှုကို အဓိကထားသော OpenAI မော်ဒယ်များအတွက်
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) endpoint က ပံ့ပိုးသည့်အတိုင်း Microsoft Entra ID သို့မဟုတ် ရင်းမြစ် API key ဖြင့် အတည်ပြုခြင်းအပါအဝင် OpenAI၊ Meta၊ Mistral၊ Cohere၊ Microsoft နှင့် အခြားကုမ္ပဏီများ၏ မော်ဒယ်များအတွက်
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) open-source မော်ဒယ်များနှင့် inference server အတွက်
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) သို့မဟုတ် [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ကနဦးဒေါင်းလုဒ်များပြီးနောက် စက်ပေါ်တွင် inference ပြုလုပ်ရန်၊ သီးခြားမော်ဒယ်/runtime ပံ့ပိုးမှုကို စစ်ဆေးရန် လိုအပ်သည်

**ဤလေ့ကျင့်ခန်းများအတွက် သင့်ကိုယ်ပိုင်အကောင့်များကို အသုံးပြုရန် လိုအပ်ပါမည်**. လေ့ကျင့်ခန်းများသည် ရွေးချယ်လုပ်ဆောင်နိုင်သည့်အတွက် သင့်စိတ်ဝင်စားမှုအပေါ်မူတည်၍ ဝန်ဆောင်မှုပေးသူများထဲမှ တစ်ခု၊ အားလုံး သို့မဟုတ် မည်သည့်တစ်ခုကိုမျှ မတပ်ဆင်ဘဲ ရွေးချယ်နိုင်သည်။ အကောင့်ဖွင့်ရန် အောက်ပါအချက်အလက်များကို ကြည့်ပါ။

| အကောင့်ဖွင့်ခြင်း | ကုန်ကျစရိတ် | API Key | Playground | မှတ်ချက်များ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [ဈေးနှုန်း](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Project အခြေပြု](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ကုဒ်မလို၊ ဝဘ်](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | မော်ဒယ်အများအပြား ရရှိနိုင်သည် |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [ဈေးနှုန်း](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [အသုံးပြုခွင့်အတွက် ကြိုတင်လျှောက်ထားရမည်](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [ဈေးနှုန်း](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Project တပ်ဆင်ပြင်ဆင်ခြင်း](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure စာရင်းသွင်းမှု လိုအပ်သည်။ မော်ဒယ်/tool ကုန်ကျစရိတ်၊ အစမ်းသုံးခွင့်ရှိမရှိနှင့် ခွဲတမ်းများကို စစ်ဆေးပါ |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [ဈေးနှုန်း](https://huggingface.co/pricing) | [အသုံးပြုခွင့် Token များ](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat တွင် မော်ဒယ်အရေအတွက် ကန့်သတ်ထားသည်](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | သင့်စက်ပေါ်တွင် လုပ်ဆောင်သည်။ ဟာ့ဒ်ဝဲနှင့်/သိုလှောင်မှု လိုအပ်သည် | မလိုအပ်ပါ | [Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | အစမ်းကြည့်ရှုဆဲ၊ ဒေါင်းလုဒ်ပြီးနောက် အင်တာနက်မလိုဘဲ inference ပြုလုပ်နိုင်သော်လည်း cloud API နှင့် တူညီခြင်းမရှိပါ |
| | | | | |

အောက်ပါညွှန်ကြားချက်များအတိုင်း ဤ repository ကို _ပြင်ဆင်သတ်မှတ်၍_ မတူညီသော ဝန်ဆောင်မှုပေးသူများနှင့် အသုံးပြုပါ။ သီးခြားဝန်ဆောင်မှုပေးသူတစ်ဦးကို လိုအပ်သော လေ့ကျင့်ခန်းဖိုင်များတွင် အောက်ပါ tag များထဲမှ တစ်ခု ပါဝင်မည်။

- `aoai` - Azure OpenAI endpoint နှင့် key လိုအပ်သည်
- `oai` - OpenAI endpoint နှင့် key လိုအပ်သည်
- `hf` - Hugging Face token လိုအပ်သည်
- `githubmodels` - ယခင်ဖိုင်အမည် prefix ဖြစ်သည်။ ဤနမူနာများတွင် Microsoft Foundry Models ကို အသုံးပြုထားသည်။ အများစုတွင် key လိုအပ်ပြီး၊ သီးခြား Lesson 06 Python recipe script သည် Entra ID ကိုလည်း ပံ့ပိုးသည်။

ဝန်ဆောင်မှုပေးသူတစ်ဦး၊ မည်သူမျှမဟုတ်သည် သို့မဟုတ် အားလုံးကို ပြင်ဆင်သတ်မှတ်နိုင်သည်။ သက်ဆိုင်ရာ လေ့ကျင့်ခန်းများတွင် အထောက်အထားများ မရှိပါက error ပြပါလိမ့်မည်။

## မော်ဒယ်၏ သက်တမ်းစက်ဝန်းကို ပြန်လည်သုံးသပ်ခြင်း

ဖြန့်ကျက်မီ၊ ရွေးချယ်ထားသော မော်ဒယ်ကို သင်လိုအပ်သည့်ကာလအထိ ဆက်လက်ရရှိနိုင်မည်ကို စစ်ဆေးပါ။ **အသုံးပြုမှုရပ်ဆိုင်းရန် ကြေညာခြင်း** ရှိပြီးသား deployment များ ဆက်လက်အလုပ်လုပ်နေသော်လည်း သင်ယူသူအသစ်များ မော်ဒယ်တစ်ခုကို ဖြန့်ကျက်ခြင်းမှ တားဆီးနိုင်သည်။ **အပြီးတိုင်ရပ်ဆိုင်းခြင်း** သည် inference ကို ရပ်တန့်စေသည်။ ဤသုံးသပ်ချက်ကို **11 December 2026** အထိ သင်ယူရန်ကာလဖြစ်ပြီး **11 June 2027**.

တွင်ပြီးဆုံးမည့်ကာလအတွက် စစ်ဆေးထားသည်။ အောက်ပါရွေးချယ်မှုများသည် လက်ရှိထုတ်ပြန်ထားသော အချက်အလက်များကို အသုံးပြုထားခြင်းဖြစ်ပြီး ဝန်ဆောင်မှုပေးသူများက ကြေညာချက်အသစ်များ ထပ်မံမထုတ်ပြန်မည်ဟု အာမခံထားခြင်းမဟုတ်ပါ။ Azure နှင့် OpenAI တိုက်ရိုက်ဝန်ဆောင်မှုတို့တွင် အချိန်ဇယား မတူညီပါ။ မော်ဒယ်၏ တိကျသော **ဗားရှင်း**, hosting ဝန်ဆောင်မှု၊ ဒေသနှင့် deployment အမျိုးအစား (Azure က သင့်မော်ဒယ်ကို ဝန်ဆောင်မှုပေးပြီး ကုန်ကျစရိတ်တွက်ချက်သည့် နည်းလမ်း)တို့ကို စစ်ဆေးပါ။ မော်ဒယ်အမည်တစ်ခုတည်းကိုသာ အားမကိုးပါနှင့်။

| နမူနာလမ်းကြောင်း | ရွေးချယ်မှု သို့မဟုတ် ရှိပြီးသား ကန့်သတ်ချက် | သုံးသပ်ချက်ရလဒ် |
| --- | --- | --- |
| Azure/Foundry စာသား၊ Responses API | `gpt-6-luna`ဗားရှင်း `2026-09-22` | **ပုံမှန်မူဝါဒအရ သတ်မှတ်ထားသော သက်တမ်းစက်ဝန်းကာလကို ပံ့ပိုးပြီး အကန့်အသတ်ရှိသော live စာသားစစ်ဆေးမှုများ အောင်မြင်ခဲ့သည်.** အတည်ပြုထားသော GA စတင်ရက်ဖြစ်သည့် **22 September 2026** နှင့် Azure ၏ ၁၂ လမူဝါဒအရ **မူဝါဒအပေါ်အခြေခံသည့် အသုံးပြုမှုရပ်ဆိုင်းရန် နောက်ဆုံးရက်မှာ 22 September 2027 ဖြစ်သည်**. သီးခြားစီအနေဖြင့် စီစဉ်ထားသော အပြီးတိုင်ရပ်ဆိုင်းမည့်ရက်မှာ **11 March 2028**, ဖြစ်ပြီး အချိန်ဇယားနှင့် Models API တို့က အတည်ပြုထားသည်။ နှစ်ရက်စလုံးသည် သုံးသပ်ချက်ဖြတ်တောက်ရက်ထက် ကျော်လွန်သည်။ သက်တမ်းစက်ဝန်းရက်စွဲများက ဓာတ်ခွဲခန်းတစ်ခုလုံးကို အတည်ပြုခြင်းမဟုတ်ပါ။ အောက်ပါ smoke-check အကျုံးဝင်မှုကို ကြည့်ပါ။ |
| အပူချိန်ဆိုင်ရာ လေ့ကျင့်ခန်းများ၊ သင်ခန်းစာ 04/06 | `gpt-6-luna` မှစ၍ Chat Completions မှတစ်ဆင့် | သတ်မှတ်ပါ `reasoning_effort="none"` နှင့် အသုံးပြုပါ `max_completion_tokens`။ Sampling ထိန်းချုပ်မှုများသည် လေ့ကျင့်ခန်း၏ အစိတ်အပိုင်းအဖြစ် ဆက်လက်ပါဝင်သည်။ ၎င်းသည် reasoning မော်ဒယ်အားလုံးအတွက် သတ်မှတ်ထားသော ယေဘုယျစည်းမျဉ်း မဟုတ်ပါ။ |
| OpenAI တိုက်ရိုက် စာသား၊ Responses API | `gpt-6-luna` | စစ်ဆေးထားသော အချိန်ဇယားတွင် ရပ်ဆိုင်းမည့်ကြေညာချက် မရှိဘဲ လက်ရှိအသုံးပြုနိုင်သည်။ ဤအချက်တစ်ခုတည်းဖြင့် **ခြောက်လအတွင်း အသုံးပြုမှုရပ်ဆိုင်းမည်မဟုတ်ကြောင်း အတည်ပြုမရပါ**. OpenAI တိုက်ရိုက်ဝန်ဆောင်မှု `gpt-5-mini` သည် **11 December 2026**, တွင် ရပ်ဆိုင်းမည်။ Azure ၏ အချိန်ဇယားနှင့် မတူညီပါ။ |
| သင်ခန်းစာ 20 အပါအဝင် Azure embeddings | `text-embedding-3-small`ဗားရှင်း `1` | လက်ရှိ GA ဖြစ်ပြီး စီစဉ်ထားသော အပြီးတိုင်ရပ်ဆိုင်းမည့်ရက်မှာ **9 February 2028** ဖြစ်သည်။ အသုံးပြုခွင့်ရှိနေစဉ် ဖြန့်ကျက်ထားသော စာရင်းသွင်းမှုများအတွက် inference ကာလကို ပံ့ပိုးပေးသည်။ **သင်ယူရန်ကာလတစ်လျှောက် စာရင်းသွင်းမှုအသစ်များအတွက် ရရှိနိုင်မှုကို အတည်မပြုနိုင်သေးပါ.** အပြီးတိုင်ရပ်ဆိုင်းမည့်ရက်ကို နောက်သို့ရွှေ့ခြင်းသည် ဖောက်သည်အသစ်များ၏ အသုံးပြုခွင့်ကို တိုးမြှင့်ပေးခြင်းမဟုတ်ပါ။ စာရွက်စာတမ်းများနှင့် query များအတွက် deployment တစ်ခုနှင့် ကိုက်ညီသော dimensions များကို အသုံးပြုပါ။ မော်ဒယ်ပြောင်းသည့်အခါ သိမ်းဆည်းထားသော vector နှင့် index အားလုံးကို ပြန်တည်ဆောက်ပါ။ |
| ပုံဖန်တီးခြင်း၊ သင်ခန်းစာ 09 | Python/TypeScript: `gpt-image-2.5-flare` v1 Images API မှတစ်ဆင့် | **တင်းကျပ်သော သက်တမ်းစက်ဝန်းကာလအတွက် ပိတ်ပင်ထားသည်။ အော့ဖ်လိုင်းပြောင်းရွှေ့ခြင်းသာ လုပ်နိုင်သည်.** Azure ၏ အချိန်ဇယားတွင် ဗားရှင်း `2026-09-09` နှင့် အပြီးတိုင်ရပ်ဆိုင်းမည့်ရက် **9 September 2027**, ဟု ဖော်ပြထားသော်လည်း API ကိုးကားစာတမ်းတွင် snapshot `2026-09-08`ဟု ဖော်ပြထားသည်။ ၎င်းတို့ကို အပြန်အလှန် အစားထိုးအသုံးပြု၍ မရပါ။ စစ်ဆေးထားသော ရင်းမြစ်၏ ဒေသဆိုင်ရာ catalog တွင် Flare စာရင်း မတွေ့ရပါ။ OpenAI တိုက်ရိုက်ဝန်ဆောင်မှုတွင် snapshot `gpt-image-2.5-flare-2026-09-08` ကို ဖော်ပြထားပြီး ရပ်ဆိုင်းမည့်ကြေညာချက် မရှိသော်လည်း ပုံမော်ဒယ်များအတွက် အနည်းဆုံး သုံးလကြိုတင် အသိပေးရမည်။ .NET SDK လမ်းကြောင်းကို အတည်မပြုရသေးပါ။ |
| SFT လေ့ကျင့်ခြင်း၊ သင်ခန်းစာ 18 | ရှိပြီးသား `gpt-4.1-mini` လေ့ကျင့်ခန်း | **ပိတ်ပင်ထားသည်.** OpenAI ၏ ကိုယ်တိုင်ဝန်ဆောင်မှု fine-tuning ကို **15 December 2026**. တွင် ပိတ်သိမ်းမည်။ Azure တွင် လေ့ကျင့်ရေးအတွက် အပြီးတိုင်ရပ်ဆိုင်းမည့်ရက်ကို အစောဆုံး **14 April 2027** (ရှိပြီးသားဖောက်သည်များအတွက်) နှင့် fine-tuned deployment များအတွက် အပြီးတိုင်ရပ်ဆိုင်းမည့်ရက်ကို **14 October 2027**; ဟု ဖော်ပြထားသည်။ ဤအချက်များသည် မတူညီသော အာမခံချက်များဖြစ်သည်။ inference သာပြုလုပ်နိုင်သော မော်ဒယ်သည် SFT ကို အစားထိုးနိုင်မည်မဟုတ်ပါ။ |
| Mistral စာသားဖန်တီးခြင်း၊ သင်ခန်းစာ 20 | ရှိပြီးသား Mistral Small/Large လေ့ကျင့်ခန်းများ | **ပိတ်ပင်ထားသည်.** `mistral-small-2503` အသုံးပြုမှုရပ်ဆိုင်းရန် ကြေညာထားပြီး အပြီးတိုင်ရပ်ဆိုင်းမည့်ရက်မှာ **15 February 2027**. `Mistral-Large-3` ဖြစ်သည်။ ၎င်းသည် အစမ်းကြည့်ရှုဆဲဖြစ်ပြီး အပြီးတိုင်ရပ်ဆိုင်းမည့်ရက်ကို ထုတ်ပြန်ထားခြင်းမရှိပါ။ အကြံပြုထားသော Small အစားထိုးမော်ဒယ်သည် စီမံခန့်ခွဲထားသော compute ကို အသုံးပြုပြီး မူလမော်ဒယ်အစား တိုက်ရိုက်သုံးနိုင်ကြောင်း အတည်မပြုထားပါ။ |
| Meta hosted inference၊ သင်ခန်းစာ 21 | ရှိပြီးသား Llama 3.3/4 ခု ကမ်းလှမ်းထားသည် | **ပိတ်ပင်ထားသည်.** ဤ hosted ကမ်းလှမ်းချက်များကို **3 February 2027**. တွင် အပြီးတိုင်ရပ်ဆိုင်းမည်။ Meta ကို အခြားထုတ်ဝေသူတစ်ဦး၏ မော်ဒယ်ဖြင့် အစားထိုးပါက သင်ခန်းစာ၏ ရည်ရွယ်ချက် ပြောင်းလဲသွားမည်။ |
| အခြား hosted catalog နမူနာများ | Phi-4 မိသားစု၊ Cohere v3 embeddings | **ဤကာလအတွက် အစားထိုးရွေးချယ်စရာများ မဟုတ်ပါ.** Hosted Phi-4 ကမ်းလှမ်းချက်များကို **17 January 2027**; တွင် Cohere v3 embedding ကမ်းလှမ်းချက်များကို **15 February 2027**. တွင် အပြီးတိုင်ရပ်ဆိုင်းမည်။ ဤရက်စွဲများသည် စက်ထဲသို့ ဒေါင်းလုဒ်လုပ်ထားသော weight များနှင့် မသက်ဆိုင်ပါ။ |
| ဒေါင်းလုဒ်လုပ်ထားသော မော်ဒယ်များ/tokenizer များ၊ သင်ခန်းစာ 19 နှင့် သင်ခန်းစာ 20 ၏ local အပိုင်းများ/21 | Local weight များနှင့် tokenizer ဖိုင်များ | Hosted ကမ်းလှမ်းချက်တစ်ခုကို အပြီးတိုင်ရပ်ဆိုင်းခြင်းသည် **ဤဒေါင်းလုဒ်များကို** အပြီးတိုင်ရပ်ဆိုင်းစေခြင်း မဟုတ်ပါ။ လိုင်စင်၊ ဟာ့ဒ်ဝဲနှင့် local runtime တို့ကို သီးခြားစီ စစ်ဆေးပါ။ ဤနေရာတွင် ဆက်လက်ဒေါင်းလုဒ်ရရှိနိုင်မှုကို အတည်ပြုထားခြင်း မရှိပါ။ |
| Foundry Local၊ သင်ခန်းစာ 19 ရောဂါရှာဖွေစစ်ဆေးမှု | CLI `0.14.0`cache ထဲရှိ `Phi-4-mini-instruct-generic-cpu:5` | CLI နှင့် OpenAI SDK မှ စာသားတောင်းဆိုမှုများက ဗလာမဟုတ်သော တုံ့ပြန်ချက်များ ပြန်ပေးခဲ့သည်။ **ခြောက်လတာ ပံ့ပိုးမှုအတွက် အတည်ပြုချက် မရသေးပါ:** CLI/REST API သည် အစမ်းကြည့်ရှုဆဲဖြစ်ပြီး ၎င်း၏စာတမ်းများအရ ကြိုတင်အသိပေးခြင်းမရှိဘဲ ပြောင်းလဲမှုကြီးများ ပြုလုပ်နိုင်သည်။ ဤအချက်သည် ယနေ့အသုံးပြုနိုင်သော စာသားလမ်းကြောင်းကိုသာ သက်သေပြခြင်းဖြစ်ပြီး သက်တမ်းစက်ဝန်းအာမခံချက် သို့မဟုတ် သင်ခန်းစာတစ်ခုလုံးကို အတည်ပြုခြင်း မဟုတ်ပါ။ |

နှိုင်းယှဉ်ရန်၊ Azure `gpt-5-mini` ဗားရှင်း `2025-08-07` သည် လက်ရှိ GA ဖြစ်ပြီး
စီစဉ်ထားသော inference အပြီးတိုင်ရပ်ဆိုင်းမည့်ရက်မှာ **13 July 2027**. ဖြစ်သည်။ ထိုရက်သည် ဖြတ်တောက်ရက်ထက် ကျော်လွန်သော်လည်း
ဖောက်သည်အသစ်များအတွက် အသုံးပြုမှုရပ်ဆိုင်းမည့်အချိန်ကို မသတ်မှတ်ပေးပါ။ OpenAI တိုက်ရိုက်ဝန်ဆောင်မှုက
အသုံးပြုမှုရပ်ဆိုင်းရန် ကြေညာခဲ့သည့်ရက်မှာ `gpt-5-mini` / `gpt-5-mini-2025-08-07` ဖြစ်ပြီး **11 June 2026**
တွင် အပြီးတိုင်ပိတ်သိမ်းမည်ဟု ဖော်ပြထားသည်။ **11 December 2026**. အချိန်ဇယားတစ်ခုကို အခြားတစ်ခုအစား အသုံးမပြုနိုင်ပါ။ OpenAI ၏ လက်ရှိအသုံးပြုနိုင်သော အထွေထွေရည်ရွယ်ချက် မော်ဒယ်များအတွက် အနည်းဆုံး ခြောက်လ
ကြိုတင်ရပ်ဆိုင်းအသိပေးချက် လိုအပ်ပြီး၊ ဘေးကင်းရေး
နှင့် လိုက်နာမှုဆိုင်ရာ ခြွင်းချက်များ ရှိနိုင်သည်။ ၎င်းသည် အသုံးပြုမှုရပ်ဆိုင်းမည့် ကြေညာချက် မထုတ်ပြန်ကြောင်း အာမခံခြင်း/မဟုတ်ပါ။
ကနဦးဖတ်ရှုရန်သာ စစ်ဆေးမှုတွင် မော်ဒယ် deployment များ မတွေ့ရှိခဲ့ပါ။ သီးခြားအတည်ပြုချက်ရပြီးနောက်

ယာယီ
**deployment များကို အသုံးပြုပြီး အကန့်အသတ်ရှိသော live စစ်ဆေးမှုများတွင် စာသားတောင်းဆိုမှု 7 ခုနှင့် embedding တောင်းဆိုမှု 4 ခု အောင်မြင်ခဲ့သည်။** Azure
နှင့် `gpt-6-luna` deployment များကို အသုံးပြုခဲ့သည်။ `text-embedding-3-small` smoke check **သည်** ရွေးချယ်ထားသော လုပ်ဆောင်ချက်များကို အချိန်ကန့်သတ်၍ စမ်းသပ်သည့် အသေးစားစမ်းသပ်မှုဖြစ်ပြီး သင်ခန်းစာတစ်ခုလုံးကို လုပ်ဆောင်ခြင်း မဟုတ်ပါ။ စမ်းသပ်ပြီးနောက် ယာယီ
deployment နှစ်ခုစလုံးကို ဖျက်လိုက်သည်။
ဤစစ်ဆေးမှုများတွင် key မလိုသော Lesson 06 recipe၊ ရွေးချယ်ထားသော Lesson 04

helper များ၊ Lesson 08 embedding နှိုင်းယှဉ်မှုနှင့် အသေးစား chat
function API စမ်းသပ်မှုများ ပါဝင်သည်။/၎င်းတို့သည်
နမူနာတစ်ခု၏ လမ်းကြောင်းအားလုံး၊ notebook တစ်ခုလုံး၊ TypeScript **နမူနာများ** သို့မဟုတ် သင်တန်းတစ်ခုလုံးကို အတည်မပြုပါ။ Notebook helper စစ်ဆေးမှုများတွင် ၎င်းတို့၏ key သုံးသည့် setup cell များကို မဟုတ်ဘဲ စမ်းသပ်မှုလုပ်ဆောင်သူက ပေးထားသော Entra ID client ကို အသုံးပြုခဲ့သည်။ Key အသုံးပြုသည့် setup များသည် API key ပိတ်ထားသော ရင်းမြစ်များနှင့် သီးခြား
ပြင်ဆင်မထားပါက ကိုက်ညီမှုမရှိသေးပါ။ ရလဒ်များကို မျှဝေသည့်အခါ အကောင့်၊ ရင်းမြစ်နှင့် endpoint အစစ်အမှန်အသေးစိတ်များကို လျှို့ဝှက်ထားပါ။
ရလဒ်များ။
အတူတကွ အသုံးပြုပါ။
Azure ၏ စံမူဝါဒအရ ၁၂ လတွင် အသုံးပြုမှုရပ်ဆိုင်းရန် ကြေညာပြီး ၁၈ လတွင် အပြီးတိုင်ရပ်ဆိုင်းသည်။ ထုတ်ဝေသူအလိုက် ခြွင်းချက်များ ရှိနိုင်သည်။ မော်ဒယ်ဗားရှင်းစာသားမှ တိကျသော အသုံးပြုမှုရပ်ဆိုင်းရက်ကို တွက်ချက်ခြင်း သို့မဟုတ် အပြီးတိုင်ရပ်ဆိုင်းရက် တိုးခြင်းသည် ဖောက်သည်အသစ်များ၏ အသုံးပြုခွင့်ကို တိုးမြှင့်ပေးသည်ဟု ယူဆခြင်း မပြုပါနှင့်။
Azure Luna အတွက်

တရားဝင် GA စတင်ကြောင်း ကြေညာချက် [သည်](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [ကို ဗားရှင်းစာသားနှင့် သီးခြားစီ အတည်ပြုသည်။ မူဝါဒ၏ ၁၂ လကို ပေါင်းထည့်ပါက](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)22 September 2027 [ရရှိမည်ဖြစ်သည်။](https://developers.openai.com/api/docs/deprecations) ဤသည်မှာ မူဝါဒအပေါ်အခြေခံ၍ သတ်မှတ်ထားသော နောက်ဆုံးရက်ဖြစ်ပြီး မော်ဒယ်တစ်ခုချင်းအလိုက် သီးခြားထုတ်ပြန်ထားသည့် အသုံးပြုမှုရပ်ဆိုင်းရက် မဟုတ်ပါ။ စီစဉ်ထားသော အပြီးတိုင်ရပ်ဆိုင်းမည့်ရက်

11 March 2028 [ကို သီးခြားထားပြီး ထပ်မံတွက်ချက်ခြင်း မပြုပါနှင့်။ ဤသုံးသပ်ချက်အတွက် ပုံမှန်မူဝါဒက ပေးထားသော ကတိကဝတ်များသည် လုံလောက်သော စီမံကိန်းရေးဆွဲမှု အထောက်အထားဖြစ်သော်လည်း ဒေသတွင်းစွမ်းဆောင်ရည် ကန့်သတ်ချက်များ သို့မဟုတ် လုံခြုံရေးကြောင့် ခြွင်းချက်အဖြစ် အပြီးတိုင်ရပ်ဆိုင်းမှုများကို မပယ်ဖျက်ပါ။](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) Azure သည် ရှိပြီးသားဖောက်သည်ကို **စာရင်းသွင်းမှုနှင့် မော်ဒယ်ဗားရှင်းအတိအကျ** အဆင့်တွင် သတ်မှတ်သည်။ ထိုစာရင်းသွင်းမှုသည် ဗားရှင်းကို ယခင်က ဖြန့်ကျက်ထားရမည်။ tenant တစ်ခုတည်းရှိ စာရင်းသွင်းမှုအသစ်သည် အသုံးပြုခွင့်ကို အလိုအလျောက် မရရှိပါ။ ၎င်းသည် embeddings အတွက် အရေးကြီးသည်။ လက်ရှိအသုံးပြုခွင့်ရှိသော ဗားရှင်းကို ဖြန့်ကျက်ခြင်းက စီစဉ်ထားသော အပြီးတိုင်ရပ်ဆိုင်းမည့်ရက်အထိ ဆက်လက်အသုံးပြုနိုင်မှုကို ပံ့ပိုးပေးသော်လည်း သင်ယူသူအသစ်၏ စာရင်းသွင်းမှုအသစ်က ၎င်းကို မည်သည့်အချိန်တွင် စတင်ဖြန့်ကျက်နိုင်မည်ကို မသတ်မှတ်ပေးပါ။ **သင်၏ deployment ကို စစ်ဆေးပါ**. စစ်ဆေးရန် **နှင့် SKU တစ်ခုချင်းစီ၏** Models API ထဲရှိ

မော်ဒယ်များ API **ကို ကြည့်ပါ။** သက်တမ်းစက်ဝန်းမူဝါဒအပြည့်အစုံ၏ API mapping

• **တွင်**: ကို GA အဖြစ်၊ `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` ကို အသုံးပြုမှုရပ်ဆိုင်းရန် ကြေညာထားသော်လည်း ရှိပြီးသားဖောက်သည်များအတွက် ဆက်လက်ဝန်ဆောင်မှုပေးနေသည်ဟု၊ `deprecationDate` နှင့် [ကို အပြီးတိုင်ရပ်ဆိုင်းပြီးဟု ရှင်းလင်းစွာ သတ်မှတ်ထားသည်။ အခြေအနေနှင့် ရက်စွဲများကို အတူတကွ ဖတ်ရှုပါ။](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)သည် ဖောက်သည်အသစ်များအတွက် အသုံးပြုမှုရပ်ဆိုင်းမည့် စတင်ရက်မဟုတ်ဘဲ inference အပြီးတိုင်ရပ်ဆိုင်းမည့် နောက်ဆုံးရက်ဖြစ်သည်။ လက်ရှိအချိန်ဇယားနှင့် နှိုင်းယှဉ်ပြီး ထုတ်ပြန်ထားသောရက်စွဲများ၊ မူဝါဒအပေါ်အခြေခံသည့် နောက်ဆုံးရက်များနှင့် မဖြေရှင်းရသေးသော ရက်စွဲများကို ခွဲခြားပါ။ [တောင်းဆိုမှုကို စစ်ဆေးပါ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) အတည်ပြုရန် `GenerallyAvailable` Responses ပံ့ပိုးမှု `Deprecating` reasoning နှင့် sampling ပါရာမီတာများ `Deprecated` နှင့် `deprecation.inference` GPT-6 ပြောင်းရွှေ့မှု လမ်းညွှန်
• **ကို စစ်ဆေးပါ။ ကျွန်ုပ်တို့၏ တိုတောင်းပြီး token ကန့်သတ်ထားသော နမူနာများတွင် reasoning ကို ပိတ်ထားသဖြင့် သေးငယ်သော budget ဖြင့် မြင်သာသော စာသားကို ထုတ်ပေးနိုင်သည်။**: အစား [ကို အသုံးမပြုပါနှင့်](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [နမူနာငယ်တစ်ခုကို စမ်းကြည့်ပါ](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)သင်ခန်းစာတစ်ခုလုံး မလုပ်ဆောင်မီ သင့်ကိုယ်ပိုင် deployment တွင် ကိုယ်စားပြု prompt များ၊ function call များ၊ embeddings နှင့် ပုံရလဒ်များကို စစ်ဆေးပါ။ Local syntax သို့မဟုတ် အတုတောင်းဆိုမှု စမ်းသပ်မှုများက ဝန်ဆောင်မှုရရှိနိုင်မှု၊ အဖြေ၏အရည်အသွေး သို့မဟုတ် ကုန်ကျစရိတ်ကို သက်သေမပြနိုင်ပါ။ [GPT-6 Luna မော်ဒယ်အချက်အလက်စာရွက်](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)တွင် ကုန်ကျစရိတ်သက်သာသော ရွေးချယ်စရာဟု ဖော်ပြထားသည်။ သင့်ဝန်ဆောင်မှုပေးသူ၏ အမှန်တကယ်ဈေးနှုန်းများနှင့် ခွဲတမ်းများကို စစ်ဆေးပါ။ `max_tokens` ပြင်ဆင်သတ်မှတ်မှုကို လျှို့ဝှက်ထားပါ `max_output_tokens`.
• **အမှန်တကယ်အသုံးပြုသော key နှင့် endpoint များကို လျစ်လျူရှုထားသော**: ထဲတွင်သာ ထည့်ပါ။ Source၊ screenshot နှင့် notebook output များတွင် အစားထိုးစာသားများကိုသာ မျှဝေပါ။ သင်တန်းတစ်ကြိမ်စီ မလုပ်ဆောင်မီ သက်တမ်းစက်ဝန်းရက်စွဲများကို ပြန်စစ်ပြီး ဝန်ဆောင်မှုပေးသူ၏ အသိပေးချက်များကို စောင့်ကြည့်ပါ။ [ဖိုင်ကို ဖန်တီးပါ](https://developers.openai.com/api/docs/models/gpt-6-luna) ဖိုင်
• **မော်ဒယ်**: ကို `.env`တွင်

## ဖန်တီးရန် `.env` ဖိုင်

အထက်ပါလမ်းညွှန်ချက်များကို ဖတ်ပြီး သက်ဆိုင်ရာ ဝန်ဆောင်မှုပေးသူတွင် စာရင်းသွင်းကာ လိုအပ်သော အထောက်အထားအချက်အလက်များကို ရရှိထားပြီးဖြစ်သည်ဟု ယူဆပါသည် (API_KEY သို့မဟုတ် တိုကင်)Azure OpenAI အတွက်ဆိုလျှင် chat completion အတွက် GPT မော်ဒယ် အနည်းဆုံးတစ်ခု ဖြန့်ချိထားသော Azure OpenAI Service deployment မှန်ကန်တစ်ခုလည်း ရှိသည်ဟု ယူဆပါသည် (endpoint) ရှိပြီး

နောက်တစ်ဆင့်မှာ သင့် **စက်တွင်းပတ်ဝန်းကျင် ကိန်းရှင်များကို** အောက်ပါအတိုင်း သတ်မှတ်ရန်ဖြစ်သည်-

1. root folder ထဲရှိ `.env.copy` အောက်ပါအတိုင်း ပါဝင်သင့်သော ဖိုင်ကို ရှာပါ-

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. ထိုဖိုင်ကို `.env` အောက်ပါ command ကို အသုံးပြုပြီး ကူးယူပါ။ ဤဖိုင်ကို _gitignore တွင် ထည့်ထားပြီး_, လျှို့ဝှက်အချက်အလက်များကို လုံခြုံစွာ ထိန်းသိမ်းပေးသည်။

   ```bash
   cp .env.copy .env
   ```

3. တန်ဖိုးများကို ဖြည့်သွင်းပါ (ညာဘက်ရှိ placeholder များကို အစားထိုးပါ `=`) နောက်အပိုင်းတွင် ဖော်ပြထားသည့်အတိုင်း။

4. (ရွေးချယ်စရာ) GitHub Codespaces ကို အသုံးပြုပါက၊ ပတ်ဝန်းကျင်ကိန်းရှင်များကို _Codespaces လျှို့ဝှက်ချက်များ_ အဖြစ် ဤ repository နှင့် ဆက်စပ်သတ်မှတ်နိုင်သည်။ ထိုအခါ စက်တွင်း .env ဖိုင်ကို သတ်မှတ်ရန် မလိုအပ်ပါ။ **သို့သော် ဤရွေးချယ်စရာသည် GitHub Codespaces ကို အသုံးပြုသည့်အခါမှသာ အလုပ်လုပ်ကြောင်း သတိပြုပါ.** Docker Desktop ကို အသုံးပြုပါက .env ဖိုင်ကို သတ်မှတ်ရန် လိုအပ်နေဆဲဖြစ်သည်။

## ဖြည့်သွင်းရန် `.env` ဖိုင်

၎င်းတို့၏ အဓိပ္ပာယ်ကို နားလည်ရန် ကိန်းရှင်အမည်များကို အမြန်ကြည့်ကြရအောင်-

| ကိန်းရှင်  | ဖော်ပြချက်  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | ဤသည်မှာ သင့်ပရိုဖိုင်တွင် သတ်မှတ်ထားသော အသုံးပြုသူဝင်ရောက်ခွင့် တိုကင်ဖြစ်သည် |
| OPENAI_API_KEY | ဤသည်မှာ Azure မဟုတ်သော OpenAI endpoint များအတွက် ဝန်ဆောင်မှုကို အသုံးပြုရန် ခွင့်ပြုချက်သော့ဖြစ်သည် |
| OPENAI_IMAGE_MODEL | တိုက်ရိုက် OpenAI script အတွက် ရွေးချယ်နိုင်သော ပုံ snapshot အစားထိုးတန်ဖိုးဖြစ်သည်။ ၎င်း၏ lifecycle ကို Azure နှင့် သီးခြားစစ်ဆေးပါ |
| AZURE_OPENAI_API_KEY | ဤသည်မှာ ထိုဝန်ဆောင်မှုကို အသုံးပြုရန် ခွင့်ပြုချက်သော့ဖြစ်သည် |
| AZURE_OPENAI_ENDPOINT | ဤသည်မှာ Azure OpenAI resource တစ်ခုအတွက် ဖြန့်ချိထားသော endpoint ဖြစ်သည် |
| AZURE_OPENAI_DEPLOYMENT | ဤသည်မှာ _စာသားထုတ်လုပ်မှု_ မော်ဒယ် deployment endpoint ဖြစ်သည် |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ဤသည်မှာ _စာသား embedding_ မော်ဒယ် deployment endpoint ဖြစ်သည် |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | ဤသည်မှာ သီးခြား _ပုံထုတ်လုပ်မှု_ ဖြစ်ပြီး lesson 09 တွင် အသုံးပြုသော deployment အမည်ဖြစ်သည် |
| AZURE_INFERENCE_ENDPOINT | ဤသည်မှာ သင့် Microsoft Foundry resource ၏ အခြေခံ endpoint ဖြစ်သည် (ဥပမာ `https://<resource-name>.services.ai.azure.com`)ဖြစ်ပြီး Microsoft Foundry Models အတွက် အသုံးပြုသည်။ နမူနာများတွင် ၎င်းနောက်သို့ `/openai/v1/` ကို ထည့်သွင်းသည် |
| AZURE_INFERENCE_CREDENTIAL | ခွင့်ပြုထားသည့်နေရာများတွင်သာ အသုံးပြုသော key အခြေပြု Microsoft Foundry နမူနာများအတွက် Resource API key |
| AZURE_INFERENCE_AUTH | သီးခြားအသုံးပြုသော Lesson 06 Python နမူနာကသာ ဤရွေးချယ်နိုင်သော switch ကို ဖတ်သည်- `key` (မူလတန်ဖိုး) သို့မဟုတ် `entra`။ ၎င်းသည် အခြား notebook များ သို့မဟုတ် app များကို မပြောင်းလဲစေပါ။ |
| AZURE_INFERENCE_CHAT_MODEL | temperature လေ့ကျင့်ခန်းများနှင့် သီးခြား Lesson 06 recipe script အတွက် deployment အမည်၊ ၎င်းက `gpt-6-luna` reasoning ကို ပိတ်ထားသည် |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | lesson 20 embeddings အတွက် deployment အမည်၊ စာရွက်စာတမ်းများနှင့် query များတွင် မော်ဒယ်တစ်မျိုးတည်းကို အသုံးပြုပါ |
| | |

မှတ်ချက်- Azure OpenAI deployment ကိန်းရှင်များတွင် စာသား၊ embeddings နှင့် ပုံမော်ဒယ်များကို သီးခြားထားသည်။ ၎င်းတို့ကို သတ်မှတ်သည့်အခါ assignment တစ်ခုချင်းစီ၏ မော်ဒယ်နှင့် lifecycle လမ်းညွှန်ချက်များကို လိုက်နာပါ။ စာသား deployment တစ်ခုသည် ပုံများကို မထုတ်လုပ်နိုင်ပါ။

## Azure OpenAI ကို ပြင်ဆင်သတ်မှတ်ခြင်း- Portal မှ

> **မှတ်ချက်:** Azure OpenAI Service သည် ယခုအခါ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)၏ အစိတ်အပိုင်းဖြစ်သည်။ Resource များနှင့် deployment များကို Azure Portal တွင် တွေ့နိုင်ဆဲဖြစ်သော်လည်း နေ့စဉ် မော်ဒယ်စီမံခန့်ခွဲမှု (deployment များ၊ playground၊ စောင့်ကြည့်မှု) တို့ကို ယခင်သီးခြားဖြစ်သော "Azure OpenAI Studio" အစား Foundry portal တွင် ပြုလုပ်သည်။

Azure OpenAI endpoint နှင့် key တန်ဖိုးများကို [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) တွင် တွေ့နိုင်သောကြောင့် ထိုနေရာမှ စတင်ကြရအောင်။

1. သို့ သွားပါ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. ကို နှိပ်ပါ **Keys and Endpoint** ရွေးချယ်စရာကို ဘေးဘက် (ဘယ်ဘက်ရှိ မီနူး).
1. ကို နှိပ်ပါ **Show Keys** ကို နှိပ်ပါ - အောက်ပါအရာများကို တွေ့ရပါမည်- KEY 1၊ KEY 2 နှင့် Endpoint။
1. အတွက် KEY 1 တန်ဖိုးကို အသုံးပြုပါ AZURE_OPENAI_API_KEY
1. အတွက် Endpoint တန်ဖိုးကို အသုံးပြုပါ AZURE_OPENAI_ENDPOINT

နောက်တစ်ဆင့်မှာ ဖြန့်ချိထားသော သီးခြားမော်ဒယ်များအတွက် endpoint များကို ရယူရန်ဖြစ်သည်။

1. ကို နှိပ်ပါ **Model deployments** ရွေးချယ်စရာကို ဘေးဘက် (ဘယ်ဘက်ရှိ မီနူး) ရှိ Azure OpenAI resource အတွက်။
1. ရောက်ရှိလာသည့် စာမျက်နှာတွင် **Go to Microsoft Foundry portal** (သို့မဟုတ် **Manage Deployments**, ကို သင့် resource အမျိုးအစားအလိုက် နှိပ်ပါ)

ဤလုပ်ဆောင်ချက်က အောက်တွင်ဖော်ပြထားသည့် အခြားတန်ဖိုးများကို ရှာတွေ့နိုင်သော Microsoft Foundry portal သို့ ခေါ်ဆောင်သွားပါမည်။

## Azure OpenAI ကို ပြင်ဆင်သတ်မှတ်ခြင်း- Microsoft Foundry portal မှ

1. သင့် resource မှ [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **သို့ သွားပါ** အထက်တွင် ဖော်ပြထားသည့်အတိုင်း။
1. ကို နှိပ်ပါ **Deployments** တက်ဘ် (ဘယ်ဘက်ဘေးမီနူးရှိ) ဖြန့်ချိထားသော လက်ရှိမော်ဒယ်များကို ကြည့်ရန်။
1. သင်လိုချင်သော မော်ဒယ်ကို မဖြန့်ချိရသေးပါက **Deploy model** ကို အသုံးပြုပြီး ၎င်းကို [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. မှ ဖြန့်ချိပါ။ _စာသားထုတ်လုပ်မှု_ မော်ဒယ်တစ်ခု လိုအပ်သည် - **gpt-6-luna**, ဗားရှင်းကို အသုံးပြုပါ **2026-09-22**, အထက်ပါ lifecycle စစ်ဆေးမှုများ ပြီးဆုံးပြီးနောက်။
1. သင်သည် _စာသား embedding_ မော်ဒယ်တစ်ခု လိုအပ်မည်ဖြစ်ပြီး ကျွန်ုပ်တို့ အကြံပြုသည်မှာ **text-embedding-3-small**

ယခု ပတ်ဝန်းကျင်ကိန်းရှင်များကို အသုံးပြုခဲ့သော _deployment အမည်_ နှင့် ကိုက်ညီစေရန် ပြင်ဆင်ပါ။ အမည်ကို ကိုယ်တိုင် မပြောင်းထားလျှင် ပုံမှန်အားဖြင့် မော်ဒယ်အမည်နှင့် တူညီလေ့ရှိသည်။ ဥပမာအားဖြင့် သင့်တွင် အောက်ပါအတိုင်း ရှိနိုင်သည်-

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env ဖိုင်ကို ပြီးသွားသည့်အခါ သိမ်းရန် မမေ့ပါနှင့်**. ယခု ဖိုင်မှ ထွက်ပြီး notebook ကို လုပ်ဆောင်ရန် လမ်းညွှန်ချက်များသို့ ပြန်သွားနိုင်ပါပြီ။

## OpenAI ကို ပြင်ဆင်သတ်မှတ်ခြင်း- Profile မှ

သင့် OpenAI API key ကို သင့် [OpenAI account](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)တွင် တွေ့နိုင်သည်။ အကောင့်မရှိပါက စာရင်းသွင်းပြီး API key တစ်ခု ဖန်တီးနိုင်သည်။ Key ရရှိသည်နှင့် ၎င်းကို အသုံးပြုပြီး `OPENAI_API_KEY` ကိန်းရှင်ကို `.env` ဖိုင်တွင် ဖြည့်သွင်းနိုင်သည်။

## Hugging Face ကို ပြင်ဆင်သတ်မှတ်ခြင်း- Profile မှ

သင့် Hugging Face token ကို သင့်ပရိုဖိုင်ရှိ [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)အောက်တွင် တွေ့နိုင်သည်။ ၎င်းတို့ကို အများမြင်အောင် မတင်ပါနှင့်၊ မျှဝေခြင်းလည်း မပြုပါနှင့်။ ယင်းအစား ဤပရောဂျက်အတွက် token အသစ်တစ်ခု ဖန်တီးပြီး `.env` ဖိုင်ရှိ `HUGGING_FACE_API_KEY` ကိန်းရှင်အောက်တွင် ကူးထည့်ပါ။ _မှတ်ချက်:_ နည်းပညာအရ ၎င်းသည် API key မဟုတ်သော်လည်း အထောက်အထားစစ်ဆေးရန် အသုံးပြုသဖြင့် တစ်သမတ်တည်းဖြစ်စေရန် ထိုအမည်ပေးစနစ်ကို ဆက်လက်အသုံးပြုထားသည်။

## Microsoft Foundry Models ကို ပြင်ဆင်သတ်မှတ်ခြင်း- Portal မှ

> **မှတ်ချက်:** Microsoft Foundry Models တွင် ပံ့ပိုးသူအများအပြား၏ မော်ဒယ် catalog ပါဝင်သည်။ အသုံးပြုမှုသည် အခမဲ့ဖြစ်မည်ဟု မဆိုနိုင်ပါ- subscription ငွေတောင်းခံမှု၊ မော်ဒယ်စျေးနှုန်းနှင့် quota များကို စစ်ဆေးပါ။ ရှိပြီးသား သင်တန်းနမူနာများသည် resource ၏ `/openai/v1/` endpoint

1. သို့ သွားပါ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ကို ဖန်တီးပါ (သို့မဟုတ် ဖွင့်ပါ) Foundry project တစ်ခု။
1. ကို ရှာဖွေပါ [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) မှ ဖြန့်ချိပါ `gpt-6-luna` ဗားရှင်းကို `2026-09-22` ပံ့ပိုးထားသော ဒေသနှင့် deployment အမျိုးအစားတွင်။
1. ကို ကူးယူပါ **resource ၏ အခြေခံ URL** ကို `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`အတွက်၊ `/models` သို့မဟုတ် `/api/projects/...`.
1. key အခြေပြုနမူနာအတွက်၊ သင့်အဖွဲ့အစည်းက စက်တွင်း key/အထောက်အထားစစ်ဆေးမှုကို ခွင့်ပြုမှသာ resource key ကို ရယူပြီး `AZURE_INFERENCE_CREDENTIAL`ကို သတ်မှတ်ပါ။ Key များကို ပိတ်ထားပါက resource ၏ လုံခြုံရေးဆက်တင်များကို ပြောင်းမည့်အစား အောက်ပါ keyless နမူနာကို အသုံးပြုပါ။ နမူနာများတွင် ၎င်းနောက်သို့ `/openai/v1/`ကို ထည့်သွင်းသည်။ မော်ဒယ်တစ်ခုစီအတွက် ၎င်း၏ကိုယ်ပိုင် deployment နှင့် ကိုက်ညီမှုစစ်ဆေးမှု လိုအပ်နေဆဲဖြစ်သည်။

### Lesson 06: keyless စာသားထုတ်လုပ်မှု

ဤ [သီးခြား recipe နမူနာသည်](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
ကို ပံ့ပိုးသည် **Microsoft Entra ID**, ဖြစ်ပြီး သိမ်းဆည်းထားသော မော်ဒယ် key အစား သင်ဝင်ရောက်ထားသော အထောက်အထားကို အသုံးပြုသည်။
၎င်းက key များ
ကို `githubmodels-*` ပိတ်ထားသော resource တွင် recipe လေ့ကျင့်ခန်းကို မပျက်မကွက် လုပ်ဆောင်နိုင်စေသည်။ အခြား
နမူနာများသည် ၎င်းတို့တွင် မှတ်တမ်းတင်ထားသော key များကို လိုအပ်နေဆဲဖြစ်ပြီး၊ ဤ switch က ၎င်းတို့ကို အသိပေးခြင်းမရှိဘဲ ပြောင်းရွှေ့မပေးပါ။

ကဲ့သို့သော မော်ဒယ်ကို ခေါ်ယူအသုံးပြုခွင့်ရှိသည့် အထောက်အထားကို အသုံးပြုပါ **Cognitive Services
OpenAI User** သင့်လျော်သော resource scope တွင်ရှိပြီး
[keyless request ဥပမာ](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
ဖြင့် ဝင်ရောက်ပါ `az login` လိုအပ်ပါက သင့် subscription ကို ရွေးချယ်ပါ။ စီမံခန့်ခွဲသူ
က လိုအပ်နေသော ဝင်ရောက်ခွင့်များကို စီမံပေးရမည်ဖြစ်ပြီး၊ ဤနမူနာသည် role များ၊ resource များ သို့မဟုတ်
deployment များကို ဖန်တီးမပေးပါ။

repository ၏ လျစ်လျူရှုထားသော `.env`တွင် အောက်ပါအတိုင်း သတ်မှတ်ပါ-

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

ပထမတန်ဖိုးသည် အထောက်အထားစစ်ဆေးမှုနည်းလမ်းကို ရွေးချယ်သည်။ ဒုတိယတန်ဖိုးသည် resource လိပ်စာဖြစ်ပြီး
project လိပ်စာ မဟုတ်ပါ။ တတိယတန်ဖိုးသည် **ရှိပြီးသား deployment အမည်**, ဖြစ်ပြီး ကွဲပြားနိုင်သည်
catalog မော်ဒယ်အမည်နှင့်။ `AZURE_INFERENCE_CREDENTIAL` Entra mode တွင် လျစ်လျူရှုထားသည်။

စက်တွင်းတပ်ဆင်မှုလမ်းညွှန်တွင် ဖော်ပြထားသော သီးခြား Lesson 06 Python ပတ်ဝန်းကျင်ကို ဖန်တီးပါ
ပြီးလျှင် repository root မှ ဤ command များကို လုပ်ဆောင်ပါ-

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

နမူနာသည် `AzureCliCredential` နှင့် refresh လုပ်နိုင်သော token provider ကို အသုံးပြုသည်
`https://cognitiveservices.azure.com/.default` scope အတွက်။ ၎င်းသည် ငွေကောက်ခံသည့်
Responses request တစ်ကြိမ်ကို ကန့်သတ်ထားသော output budget ဖြင့် ပြုလုပ်သည်။ ခွင့်ပြုထားသော ရှိပြီးသား key စနစ်ကို အသုံးပြုသည့်အခါ key အခြေပြု မူလဆက်တင်ကို ဆက်ထားပါ။
အထောက်အထားစစ်ဆေးမှု ရွေးချယ်မှု မမှန်ကန်ပါက အခြားအထောက်အထားသို့ အလိုအလျောက်ပြောင်းခြင်းမရှိဘဲ
ရှင်းလင်းစွာ အမှားပြပါမည်။

### Lesson 17: keyless agent တပ်ဆင်မှု

[Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) သည် **project
endpoint ကို အသုံးပြုပြီး**, အထက်ရှိ resource အခြေခံ URL ကို မသုံးပါ။ Python 3.12+ (သို့မဟုတ် .NET 8
SDK)၊ မော်ဒယ် deployment တစ်ခုနှင့် အောက်ပါ role ရှိသော Entra အထောက်အထားတစ်ခု လိုအပ်သည် **Foundry User** role
(ယခင်က **Azure AI User**) ဖြစ်ပြီး
သင့်လျော်သော scope တွင်ရှိရမည်။ Resource/deployment ဖန်တီးရန် ထပ်ဆောင်းခွင့်ပြုချက်များ လိုအပ်သည်။
ကို လိုက်နာပါ [Foundry resource အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

လုပ်ဆောင်ပါ `az login`၊ သင့် subscription ကို ရွေးချယ်ပြီး Lesson 17 ၏
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ကို `.env` ထိုသင်ခန်းစာ၏ directory တွင် ကူးထည့်ပါ-

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

သင်ခန်းစာတွင် သတ်မှတ်ထားသော requirements များကို တပ်ဆင်ပါ။ Agent Framework ကို
သင်တန်းတစ်ခုလုံး၏ ပတ်ဝန်းကျင်ထဲသို့ ထည့်မည့်အစား၊ ဥပမာများသည် Python တွင် `AzureCliCredential` နှင့် .NET တွင်
`DefaultAzureCredential` ကို အသုံးပြုသည်။ ဖြန့်ချိထားသော application များအတွက် managed
identity ကို ကိုယ်တိုင်ပြင်ဆင်သတ်မှတ်ပါ။ မော်ဒယ် API key သို့မဟုတ် GitHub အထောက်အထား မလိုအပ်ပါ။

## အော့ဖ်လိုင်း / စက်တွင်း ပံ့ပိုးပေးသူများ

စက်ပေါ် inference ဆိုသည်မှာ prompt ကို cloud resource သို့ ပို့မည့်အစား မော်ဒယ်က သင့်ကွန်ပျူတာပေါ်တွင် လုပ်ဆောင်ခြင်းကို ဆိုလိုသည်။
၎င်းသည် ဘာသာစကားမော်ဒယ်အသေးစားများကို စူးစမ်းလေ့လာရာတွင် အသုံးဝင်နိုင်သော်လည်း
စက်တွင်း runtime တစ်ခုကို တပ်ဆင်လိုက်ရုံဖြင့် သင်တန်း၏ assignment အားလုံးသည်
၎င်းနှင့် ကိုက်ညီလာမည် မဟုတ်ပါ။

ဤအရာဖြင့် စတင်ပါ [Lesson 19 စာသားရှာဖွေစစ်ဆေးမှု](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
သင့်စက်တွင်။ Foundry Local သည် မော်ဒယ်နှင့် execution provider များကို ပထမဆုံးအကြိမ် ဒေါင်းလုဒ်လုပ်ရန် အင်တာနက်အသုံးပြုခွင့် လိုအပ်သည်။ ၎င်း၏
ကို [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
နှင့် [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
တို့သည် preview အဆင့်တွင်သာ ရှိနေဆဲဖြစ်ပြီး၊ ခြောက်လတာ ပံ့ပိုးမှုကာလကို အတည်ပြုထားခြင်း မရှိပါ။

| သင်တန်းရည်ရွယ်ချက် | ဤသုံးသပ်ချက်တွင် Foundry Local ၏ အခြေအနေ |
| --- | --- |
| အခြေခံစာသားထုတ်လုပ်မှုနှင့် ရိုးရှင်းသော prompt | CLI နှင့် OpenAI Chat Completions ကို အသုံးပြု၍ cache လုပ်ထားသော Phi စာသားရှာဖွေစစ်ဆေးမှု အောင်မြင်ခဲ့သည်။ ရွေးချယ်နိုင်သော preview နည်းလမ်းတစ်ခုသာ ဖြစ်သည်။ |
| သင်ခန်းစာ 04 ရှိ Temperature နှိုင်းယှဉ်မှုများ/06 | စက်တွင်းတုံ့ပြန်မှုတစ်ခုတည်းသည် နှိုင်းယှဉ်လေ့ကျင့်ခန်း သို့မဟုတ် မော်ဒယ်အရည်အသွေး အတည်ပြုချက် မဟုတ်ပါ။ cloud GPT-6 sampling နည်းလမ်းမှာ သီးခြားရှိနေဆဲဖြစ်သည်။ |
| သင်ခန်းစာ 07 ရှိ Embeddings နှင့် RAG/08/15/20 | စက်တွင်းတွင် အတည်မပြုရသေးပါ။ တကယ့် embedding မော်ဒယ်ကို စစ်ဆေးပြီး သိမ်းဆည်းထားသော vector အားလုံးကို ပြန်လည်ထုတ်လုပ်ပါ။ စာသားထုတ်လုပ်မှု ပံ့ပိုးမှုတစ်ခုတည်းနှင့် မလုံလောက်ပါ။ |
| ပုံထုတ်လုပ်မှု/သင်ခန်းစာ 09 ရှိ ပုံတည်းဖြတ်မှု | ညီမျှသော စက်တွင်းပုံထုတ်လုပ်ရေး လေ့ကျင့်ခန်းကို အတည်ပြုထားခြင်း မရှိပါ။ vision မော်ဒယ်တွင် ပုံထည့်သွင်းခြင်းသည် ပုံထုတ်ပေးခြင်း မဟုတ်ပါ။ |
| သင်ခန်းစာ 11 ရှိ Function tool များနှင့် host လုပ်ထားသော agent များ/17 | စက်တွင်းတွင် အတည်မပြုရသေးပါ။ catalog ထဲရှိ `supportsToolCalling` flag တစ်ခုက tool call များ အလုပ်လုပ်ကြောင်း သက်သေမပြပါ။ ဤသုံးသပ်ချက်တွင် `mistral-nemo-12b-instruct-generic-cpu:1` ထို flag ရှိသော်လည်း request တွင် function tool တစ်ခု ပါဝင်လာသောအခါ Foundry Local က server error ပြန်ပေးခဲ့သည်။ စက်တွင်း tool loop၊ host လုပ်ထားသော ဝန်ဆောင်မှု သို့မဟုတ် state management စမ်းသပ်မှု တစ်ခုမျှ မအောင်မြင်ခဲ့ပါ။ |
| သင်ခန်းစာ 18 ရှိ SFT | စက်တွင်းစာသားရှာဖွေစစ်ဆေးမှုတွင် မပါဝင်ပါ။ လေ့ကျင့်မှုအစား inference ကို အစားထိုးမသုံးပါနှင့်။ |
| သင်ခန်းစာ 20 ရှိ Mistral ထုတ်လုပ်မှု | ဒေါင်းလုဒ်လုပ်ထားသော `mistral-nemo-12b-instruct-generic-cpu:1` မူကွဲသည် (ခန့်မှန်းခြေ 7 GB ရှိပြီး) တိုတောင်းသော prompt တစ်ခုနှင့် စပိန်ဘာသာပြန်တစ်ခုကို ဖြေဆိုခဲ့သည်။ ၎င်း၏ function-tool request မအောင်မြင်ခဲ့ပါ။ ဤစစ်ဆေးမှုများက Large/Small နှိုင်းယှဉ်မှု သို့မဟုတ် RAG လေ့ကျင့်ခန်းကို အတည်ပြုမပေးနိုင်ပါ။ |
| Meta tool များ/သင်ခန်းစာ 21 ရှိ vision | စစ်ဆေးထားသော စက်တွင်း catalog တွင် Meta/Llama entry မတွေ့ရှိခဲ့ပါ။ Foundry Local အစားထိုးဖြေရှင်းချက်ရှိသည်ဟု မဆိုထားပါ။ |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) သည် သီးခြားစက်တွင်း
runtime တစ်ခုဖြစ်ပြီး Lesson 19 တွင် ဆွေးနွေးထားသည်။ ၎င်း၏ မော်ဒယ်ပံ့ပိုးမှုနှင့် lifecycle ကို သီးခြား
စစ်ဆေးရမည်ဖြစ်ပြီး၊ ပိတ်ဆို့ထားသော Foundry lab များအတွက် အလိုအလျောက် အတည်ပြုထားသည့် အစားထိုးနည်းလမ်း မဟုတ်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->