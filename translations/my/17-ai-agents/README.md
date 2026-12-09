[![AI agent သင်ခန်းစာ ဗီဒီယို (ဤ ၂၀၂၆ ခုနှစ် ဒီဇင်ဘာလ အပ်ဒိတ်မတိုင်မီ ရိုက်ကူးထားသည်)](../../../translated_images/my/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AI agent များ တည်ဆောက်ခြင်း

## နိဒါန်း

AI agent များသည် language model ကို tool များနှင့် စကားပြောဆိုမှု အခြေအနေတို့နှင့် ပေါင်းစပ်ထားသည်။ လုပ်ဆောင်ရမည့်အရာကို
အကြံပြုရုံသာမက agent သည် ရရှိနိုင်သော tool တစ်ခုကို ရွေးချယ်ပြီး ၎င်း၏ရလဒ်ကို စစ်ဆေးကာ
နောက်ထပ် ဘာလုပ်ရမည်ကို ဆုံးဖြတ်နိုင်သည်။ မည်သည့်လုပ်ဆောင်ချက်များကို ခွင့်ပြုမည်ကို developer ဖြစ်သည့် သင်က ဆုံးဖြတ်သည်။

ဤသင်ခန်းစာတွင် Microsoft ပလက်ဖောင်းပေါ်ရှိ အပြန်အလှန် ဖြည့်စွက်ပေးသော အခြေခံအစိတ်အပိုင်း သုံးခုကို ဖော်ပြထားသည်။

- **Microsoft Agent Framework**: Python သို့မဟုတ် .NET ဖြင့် agent များကို ရေးသားပြီး စီမံညှိနှိုင်းပါ။
- **Foundry Agent Service**: agent သတ်မှတ်ချက်များ၊ စကားပြောဆိုမှုများနှင့် tool များအတွက် စီမံခန့်ခွဲပေးထားသော ဝန်ဆောင်မှုကို အသုံးပြုပါ။
- **Microsoft Foundry Models**: သင့် agent များ ခေါ်သုံးမည့် model များကို ရှာဖွေပြီး ဖြန့်ချထားပါ။

မူရင်းဗီဒီယိုတွင် အစောပိုင်း framework များကို မိတ်ဆက်ထားသည်။
လက်ရှိ အကောင်အထည်ဖော်ပုံအတွက် အောက်ပါနမူနာများကို လိုက်နာပါ။ ထုတ်ကုန်နှင့် package အချက်အလက်များကို စစ်ဆေးခဲ့သည့်နေ့မှာ **၂၀၂၆ ခုနှစ် ဒီဇင်ဘာလ ၄ ရက်**.

## သင်ယူမှု ရည်မှန်းချက်များ

ဤသင်ခန်းစာကို သင်ယူပြီးနောက် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်။

- agent တစ်ခု၏ **LLM + state + tools** ဟူသော အဓိပ္ပာယ်ဖွင့်ဆိုချက်ကို ရှင်းပြနိုင်မည်။
- type သတ်မှတ်ထားသော function tool နှင့် Microsoft Entra ID အထောက်အထားစိစစ်မှုကို အသုံးပြု၍ Agent Framework agent တစ်ခု တည်ဆောက်နိုင်မည်။
- စကားပြောဆိုမှု အခြေအနေကို ထိန်းသိမ်းပြီး agent အများအပြားကို ညှိနှိုင်းနိုင်မည်။
- မိမိ၏ agent application ကို ကိုယ်တိုင် run ခြင်းနှင့် Foundry Agent Service ကို အသုံးပြုခြင်းတို့အကြား ရွေးချယ်နိုင်မည်။
- agent ၏ အပြုအမူကို အကဲဖြတ်ပြီး ခွင့်ပြုချက်များနှင့် လူ၏ အတည်ပြုချက်ဖြင့် tool များကို ကာကွယ်နိုင်မည်။

## AI agent များဆိုသည်မှာ အဘယ်နည်း။

**AI agent များသည် large language model များ (LLM များ) ကို အသုံးပြုခွင့်ပေးခြင်းဖြင့် လုပ်ငန်းများ ဆောင်ရွက်နိုင်စေသည်။
state နှင့် tool များ.**

![agent တစ်ခုသည် အသုံးပြုသူ၏ တောင်းဆိုချက်အတိုင်း လုပ်ဆောင်ရန် language model၊ စကားပြောဆိုမှု အခြေအနေနှင့် tool များကို ပေါင်းစပ်ထားသည်။](../../../translated_images/my/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Large language model** - model သည် တောင်းဆိုချက်ကို အဓိပ္ပာယ်ဖော်ပြီး နောက်လုပ်ဆောင်ချက်ကို အဆိုပြုသည်။
Foundry catalogue ရှိ နမူနာများတွင် အောက်ပါတို့ ပါဝင်သည်။ `gpt-5-mini` (ဗားရှင်း `2025-08-07`),
`gpt-5.4-mini` (ဗားရှင်း `2026-03-17`) နှင့် `Llama-3.3-70B-Instruct`။ ၎င်းတို့ကို
အများပြည်သူအတွက် အသုံးပြုနိုင်ပြီ (GA) ဟု စစ်ဆေးထားသော အောက်ပါဇယားတွင် ဖော်ပြထားသည်။
[model lifecycle ဇယား](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA ဖြစ်ခြင်းသည် ဒေသတိုင်းတွင် ရနိုင်သည် သို့မဟုတ် tool တိုင်းနှင့် တွဲသုံးနိုင်သည်ဟု မဆိုလိုပါ။ ဤသင်ခန်းစာတွင်
သင်တန်း၏ မူလသတ်မှတ်ချက်ဖြစ်သော `gpt-5-mini`ကို သင်ရွေးချယ်သည့် အမည်ဖြင့် ဖြန့်ချအသုံးပြုသည်။

**State** - စကားပြောမှတ်တမ်း၊ tool ရလဒ်များနှင့် application ဒေတာတို့သည်
နောက်တစ်ကြိမ် အပြန်အလှန်ပြောဆိုမှုအတွက် ဆက်စပ်အချက်အလက်များ ပေးသည်။ State သည် model ကို လေ့ကျင့်ခြင်းနှင့် မတူဘဲ
process ကို ပြန်စတင်သည့်အခါ အလိုအလျောက် ကျန်ရှိနေမည် မဟုတ်ပါ။

**Tool များ** - function၊ ရှာဖွေရေးဝန်ဆောင်မှု၊ API သို့မဟုတ် အခြား agent များက သတ်မှတ်ထားသော အလုပ်များကို လုပ်ဆောင်သည်။
model က tool ကို ခေါ်သုံးရန် တောင်းဆိုပြီး သင့် application သို့မဟုတ် ဝန်ဆောင်မှုက ၎င်းကို လုပ်ဆောင်သည်။
model တစ်ခုကို tool ပေးထားခြင်းသည် သင့် application ၏ အသုံးပြုခွင့် ထိန်းချုပ်မှုများကို ကျော်လွှားခွင့်ပေးခြင်း မဟုတ်ပါ။

## agent များကို မည်သည့်အခါ အသုံးပြုမည်နည်း

လုပ်ငန်းတစ်ခု ဆောင်ရွက်စဉ် တွေ့ရှိရသည့် အချက်အလက်ပေါ်မူတည်၍ နောက်ခြေလှမ်းကို ဆုံးဖြတ်ရသည့်အခါ agent များသည် အသုံးဝင်သည်။
ပညာရေး assistant တစ်ခုသည် သင်တန်းလမ်းညွှန်ချက်များကို ရယူခြင်း၊ သင်ခန်းစာအတွက် ကြိုတင်လိုအပ်ချက်များကို စစ်ဆေးခြင်းနှင့်
သင်ယူသူကို ရှင်းလင်းချက်တောင်းသည့် မေးခွန်းမေးခြင်းတို့ ပြုလုပ်နိုင်သည်။ အကူအညီပေးသည့် agent တစ်ခုသည် ပြဿနာကို စစ်ဆေးဖော်ထုတ်ပြီး
လူတစ်ဦးက အတည်ပြုရန် ticket မူကြမ်းတစ်ခု ရေးသားနိုင်သည်။

ပုံသေတွက်ချက်မှု သို့မဟုတ် ကြိုတင်ခန့်မှန်းနိုင်သော အစီအစဉ်အတွက် သာမန် code ကို အသုံးပြုပါ။ စာရွက်စာတမ်းများကို အခြေခံထားသော
အဖြေတစ်ခုသာ လိုအပ်ပါက retrieval နှင့် model ကို တစ်ကြိမ်ခေါ်သုံးခြင်းကို အသုံးပြုပါ။ agent အများအပြားက
ကြန့်ကြာမှု၊ ကုန်ကျစရိတ်နှင့် ချို့ယွင်းနိုင်သည့် အခြေအနေများကို တိုးစေသည်။ တစ်ခုတည်းဖြင့် စတင်ပြီး ရှင်းလင်းသော အကြောင်းပြချက်ရှိမှသာ ထပ်ထည့်ပါ။

| သင့်လိုအပ်ချက် | သင့်လျော်သော စတင်ရာ | သင် လည်ပတ်စီမံရမည့်အရာ |
| --- | --- | --- |
| စိတ်ကြိုက် Python/.NET logic၊ အတိအလင်း သတ်မှတ်ထားသော workflow များနှင့် local tool များ | Microsoft Agent Framework | သင့် application၊ hosting၊ state storage နှင့် telemetry |
| စီမံခန့်ခွဲပေးထားသော agent သတ်မှတ်ချက်များ၊ service-side tool များနှင့် စကားပြောဆိုမှုများ | Foundry Agent Service | agent configuration၊ အသုံးပြုခွင့်၊ အကဲဖြတ်မှုများနှင့် ချိတ်ဆက်ထားသော resource များ၊ agent service ကို Foundry က လည်ပတ်စီမံသည် |
| ရှိပြီးသား graph အခြေပြု application သို့မဟုတ် အခြား ecosystem တစ်ခု | LangGraph ကဲ့သို့သော အခြား framework များ | သင့် application နှင့် framework ပေါင်းစပ်ချိတ်ဆက်မှုများ၊ model များကို Foundry က ပံ့ပိုးပေးနိုင်ဆဲဖြစ်သည် |

ဤရွေးချယ်မှုများကို တစ်ခုတည်းသာ ရွေးရမည် မဟုတ်ပါ။ Agent Framework သည် Foundry Agent Service ကို ခေါ်သုံးနိုင်ပြီး
Agent Framework code ကိုလည်း Foundry hosted agent အဖြစ် package လုပ်နိုင်သည်။

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
သည် Microsoft၊ OpenAI နှင့် အခြားပံ့ပိုးသူများ၏ model catalogue ကို ပံ့ပိုးပေးသည်။ model တစ်ခု၏
လိုင်စင်၊ lifecycle၊ ပံ့ပိုးထားသော API များ၊ tool ခေါ်သုံးနိုင်မှု၊ ဒေသများနှင့် ဈေးနှုန်းကို ၎င်း၏ card တွင် စစ်ဆေးပါ။
model အမည်ပြောင်းလဲသော်လည်း agent ၏ အပြုအမူ မပြောင်းလဲဟု မယူဆပါနှင့်။

### model တစ်ခု ဖြန့်ချပြီး အထောက်အထား စိစစ်ပါ

1. အောက်ပါ [သင်တန်း ပံ့ပိုးသူ စနစ်ထည့်သွင်းမှု](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   နှင့် [Foundry resource အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   တို့ကို လိုက်နာ၍ သင့် Azure subscription တွင် Foundry resource နှင့် project တစ်ခု ဖန်တီးပါ။
2. အောက်ပါ [Foundry catalogue](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   တွင် `gpt-5-mini` ကို ရွေးချယ်ပြီး ရရှိနိုင်သော **Global Standard** deployment အမျိုးအစားဖြင့် ဖြန့်ချပါ။
   အောက်ပါအမည်ကို မှတ်တမ်းတင်ပါ။ **deployment အမည်**, catalogue model ID တစ်ခုတည်းကိုသာ မမှတ်ပါနှင့်။
3. အောက်ပါကို ကူးယူပါ။ **project endpoint** သင့် project ၏ ကြိုဆိုရေး/အကျဉ်းချုပ်စာမျက်နှာမှ ဖြစ်သည်။ ၎င်း၏ပုံစံမှာ
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. သင့် administrator ထံမှ အောက်ပါ role ကို တောင်းခံပါ။ **Foundry User** role (ယခင်က **Azure AI User**) သင့်လျော်သော Foundry scope တွင်
   ရရှိမှ model နှင့် agent များကို ခေါ်သုံးနိုင်သည်။ resource သို့မဟုတ် deployment များ ဖန်တီးရန် ထပ်ဆောင်း
   ခွင့်ပြုချက်များ လိုအပ်သည်။ အောက်ပါတို့ကို ကြည့်ပါ။ [အမြန်စတင်လမ်းညွှန်၏ ကြိုတင်လိုအပ်ချက်များ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. အောက်ပါတို့ကို ထည့်သွင်းပါ။ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   ထို့နောက် အောက်ပါကို run ပါ။ `az login`၊ ထို့နောက် ရည်ရွယ်ထားသော subscription ကို အောက်ပါဖြင့် ရွေးချယ်ပါ။ `az account set --subscription <subscription-id>`.
   နမူနာများတွင် အောက်ပါကို အသုံးပြုထားသည်။ `AzureCliCredential` local တွင် ဖြစ်သည်။ Azure တွင် developer ၏ CLI session အစား ရည်ရွယ်ချက်ရှိရှိ
   သတ်မှတ်ထားသော managed identity ကို ဦးစားပေးပါ။

> [!IMPORTANT]
> Foundry သည် model များကို အလွယ်တကူ စမ်းသပ်လေ့လာနိုင်သော နည်းလမ်းဖြစ်သော်လည်း **အခမဲ့ inference ရမည်ဟု အာမခံခြင်း မဟုတ်ပါ**.
> နမူနာများကို မ run မီ အစမ်းသုံးခွင့်ရရှိနိုင်မှု၊ subscription ငွေတောင်းခံမှု၊ model နှင့် tool ကုန်ကျစရိတ်များ၊ quota များကို
> စစ်ဆေးပါ။ ဘတ်ဂျက်တစ်ခု သတ်မှတ်ပြီး မလိုအပ်တော့သော resource များကို ဖယ်ရှားပါ။

### deployment ရွေးချယ်မှုများကို နားလည်ခြင်း

**Serverless API** ဆိုသည်မှာ inference အခြေခံအဆောက်အအုံကို Microsoft က လည်ပတ်စီမံခြင်း ဖြစ်သည်။ ထို
ရွေးချယ်မှုအတွင်း **Standard** deployment များသည် token အလိုက် ကောက်ခံပြီး **Provisioned** deployment များက
throughput စွမ်းရည်ကို ကြိုတင်သီးသန့်ထားသည်။ Global၊ Data Zone နှင့် ပထဝီဒေသအခြေပြု ရွေးချယ်မှုများသည်
inference ကို မည်သည့်နေရာတွင် လုပ်ဆောင်မည်ကို သက်ရောက်စေသည်။ ဤလေ့ကျင့်ခန်းအတွက် Provisioned capacity သည် များသောအားဖြင့် မလိုအပ်ပါ။
Managed compute သည် သီးသန့် compute လိုအပ်သော model များအတွက် သီးခြားရွေးချယ်မှုတစ်ခု ဖြစ်သည်။
အောက်ပါတို့ကို ကြည့်ပါ။ [deployment အမျိုးအစား နှိုင်းယှဉ်ချက်](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, ဗားရှင်း `2025-11-18`သည် GA ဖြစ်ပြီး ပံ့ပိုးထားသော အခြေခံ
model များအနက်မှ ရွေးချယ်ပေးသည်။ ၎င်းသည် tool နှင့် တွဲသုံးနိုင်မှုကို စစ်ဆေးခြင်း သို့မဟုတ် ရလဒ်များကို အကဲဖြတ်ခြင်းအတွက် အစားထိုးမဟုတ်ပါ။
နှိုင်းယှဉ်ချက်များကို ပိုမိုလွယ်ကူစွာ အဓိပ္ပာယ်ဖော်နိုင်ရန် ဤသင်ခန်းစာတွင် သတ်မှတ်ထားသော deployment တစ်ခုကို အသုံးပြုပါ။

> [!NOTE]
> **ယခင်က GitHub Models ကို အသုံးပြုခဲ့ဖူးပါသလား။ ပြောင်းလဲအသုံးပြုပုံမှာ အောက်ပါအတိုင်း ဖြစ်သည်.** ဝန်ဆောင်မှုကို ရပ်ဆိုင်းခဲ့သည့်နေ့မှာ
> **၂၀၂၆ ခုနှစ် ဇူလိုင်လ ၃၀ ရက်**, ဖြစ်ပြီး ၎င်း၏ inference API လည်း ပါဝင်သည်။ Foundry project တစ်ခု ဖန်တီးပါ၊
> model တစ်ခု ဖြန့်ချပါ၊ endpoint ကို အစားထိုးပြီး model အသုံးပြုခွင့် token အဟောင်းကို Entra ID
> အထောက်အထားစိစစ်မှုဖြင့် အစားထိုးပါ။ model အသုံးပြုခွင့် secret အဟောင်းကို သင့် environment မှ ဖယ်ရှားပါ။
> အောက်ပါတို့ကို ကြည့်ပါ။ [တရားဝင် ရွှေ့ပြောင်းအသုံးပြုရေး လမ်းညွှန်](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

အောက်ပါတို့သည် ရွှေ့ပြောင်းအသုံးပြုမှု နှိုင်းယှဉ်ချက်ဖြစ်ပြီး **run နိုင်သော ယခင်စနစ် နမူနာမဟုတ်ပါ**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

အပြည့်အစုံဖြစ်သော [model အသုံးပြုခွင့် နမူနာ](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) သည် အောက်ပါတို့ကို load လုပ်ပြီး `.env`၊ အထောက်အထား စိစစ်သည်။
ထို့နောက် ဖြန့်ချထားသော model ကို ခေါ်သုံးပြီး client များကို ပိတ်သည်။ project endpoint နှင့် resource
endpoint တို့သည် မတူပါ။ resource endpoint တွင် project path ကို ခန့်မှန်းပြီး ထပ်မထည့်ပါနှင့်။

**API key အစားထိုးနည်း:** resource တစ်ခု၏ endpoint ကို အသုံးပြုသော ရှိပြီးသား သင်တန်းနမူနာများသည် `/openai/v1/`
အတွက် key ကို အောက်ပါမှ ယူ၍ ပေးပို့နိုင်သည်။ `AZURE_INFERENCE_CREDENTIAL` OpenAI client သို့ ဖြစ်သည်။
ဤနေရာတွင် ၎င်းသည် မူလသတ်မှတ်ချက် မဟုတ်ပါ။ key ကို Entra credential အဖြစ် မပေးပို့ပါနှင့်၊
resource key တစ်ခုက project agent-management API များသို့ အသုံးပြုခွင့်ပေးသည်ဟုလည်း မယူဆပါနှင့်။

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
သည် Python နှင့် .NET တွင် agent များနှင့် multi-agent workflow များအတွက် Microsoft ၏ open-source framework
ဖြစ်သည်။ ဤသင်ခန်းစာအတွက် Microsoft က အကြံပြုထားသော code-first စတင်ရာ ဖြစ်သည်။
framework သည် သင့် application အတွင်း run သည်။ ၎င်းကို ရွေးချယ်ခြင်းက သင့် code ကို အလိုအလျောက် host လုပ်ပေးခြင်း
သို့မဟုတ် သင့် state ကို အမြဲသိမ်းဆည်းပေးခြင်း မဟုတ်ပါ။

### ဤသင်ခန်းစာအတွက် စနစ်ထည့်သွင်းပါ

အောက်ပါတို့ကို အသုံးပြုပါ။ **Python 3.11+**. Foundry SDK အချို့သည် Python 3.10 ကို ပံ့ပိုးသော်လည်း လက်ရှိ
Agent Framework package များသည် 3.11 သို့မဟုတ် ထို့ထက်နောက်ကျသော ဗားရှင်း လိုအပ်သည်။ ဤသင်ခန်းစာအတွက် သီးသန့် dependency များသည်
သင်တန်း၏ ကျန်အစိတ်အပိုင်းများအတွက် Python လိုအပ်ချက်များကို မပြောင်းလဲစေပါ။

အောက်ပါနေရာမှ `17-ai-agents`၊ အောက်ပါညွှန်ကြားချက်များကို အသုံးပြု၍ virtual environment တစ်ခု ဖန်တီးပြီး activate လုပ်ပါ။
[local စနစ်ထည့်သွင်းမှု ညွှန်ကြားချက်များ](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)၊ ထို့နောက် အောက်ပါတို့ကို run ပါ။

```bash
python -m pip install -r python/requirements.txt
```

အောက်ပါကို ကူးယူပါ။ [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) အောက်ပါသို့ `.env` **ဤသင်ခန်းစာ directory အတွင်း**, ထို့နောက် အောက်ပါတို့ကို သတ်မှတ်ပါ။
`FOUNDRY_PROJECT_ENDPOINT` နှင့် `FOUNDRY_MODEL` သင့် project endpoint နှင့် deployment
အမည်အဖြစ် အသီးသီး သတ်မှတ်ပါ။ model API key မလိုအပ်ပါ။ Python script များသည် ဤဖိုင်ကိုပင် load လုပ်ပြီး
ရှိပြီးသား environment variable များကို အစားမထိုးပါ။

နမူနာများတွင် အောက်ပါတို့၏ ဗားရှင်းများကို ပုံသေသတ်မှတ်ထားသည်။ `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` နှင့်
`python-dotenv==1.2.4`။ အောက်ပါတို့ကို စစ်ဆေးပါ။
[PyPI package](https://pypi.org/project/agent-framework-foundry/1.16.2/)
နှင့် [upstream repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
အဆင့်မြှင့်တင်ခြင်း မပြုမီ ဖြစ်သည်။ package ဗားရှင်းများသည် အားလုံး တူညီခြင်း မရှိပါ။

### type သတ်မှတ်ထားသော function tool ပါသည့် agent တစ်ခု

အပြည့်အစုံဖြစ်သော အောက်ပါကို run ပါ။ [Python နမူနာ](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

အောက်ပါ `get_course_policy(topic: str) -> str` function သည် ရှင်းလင်းစွာ အညွှန်းတပ်ထားသော စိတ်ကူးယဉ်
ပညာရေးမူဝါဒ အတိုတစ်ခုကို ပြန်ပေးသည်။ အောက်ပါ `@tool` decorator၊ parameter annotation နှင့် docstring တို့က
tool ကို model အတွက် ဖော်ပြပေးသည်။ `FoundryChatClient` သည် အောက်ပါတို့ကို အသုံးပြု၍ သင့် project နှင့် ချိတ်ဆက်သည်။
`AzureCliCredential`; `Agent` သည် tool-call loop ကို ကိုင်တွယ်သည်။

ဤသည်မှာ ပုံသေအကြောင်းအရာပါသော ဖတ်ရှုရန်သီးသန့် tool ဖြစ်ပြီး တကယ့်ကျောင်းမူဝါဒ ဝန်ဆောင်မှု မဟုတ်ပါ။
တကယ့် application တစ်ခုတွင် tool argument များကို စစ်ဆေးပြီး ဝင်ရောက်ထားသော အသုံးပြုသူ၏
ခွင့်ပြုချက်များကို model ၏ ညွှန်ကြားချက်များနှင့် သီးခြားစီ tool အတွင်း၌ အတည်ပြုလိုက်နာစေပါ။

ညီမျှသော .NET နမူနာအတွက် အောက်ပါတို့ကို ထည့်သွင်းပါ။ **.NET 8 SDK သို့မဟုတ် ထို့ထက်နောက်ကျသောဗားရှင်း**, ထို့နောက် အောက်ပါနေရာမှ
`17-ai-agents`၊ အောက်ပါတို့ကို run ပါ။

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) သည် အောက်ပါတို့ကို အသုံးပြုသည်။ `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` နှင့် `DefaultAzureCredential`၊ ထို့အပြင် တူညီသော သင်ခန်းစာဖိုင်ကို load လုပ်သည်။ `.env`.
အောက်ပါ [project ဖိုင်](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) တွင် အောက်ပါဗားရှင်းများကို ပုံသေသတ်မှတ်ထားသည်။ `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 နှင့် `dotenv.net` 4.2.0.
အောက်ပါ [NuGet package](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
သည် အဓိက Agent Framework dependency များကို ထည့်သွင်းပေးသည်။

### Thread၊ session နှင့် အမြဲသိမ်းဆည်းမှု

ယခင် tutorial များတွင် စကားပြောဆိုမှု container ကို *thread*. ဟု ခေါ်သည်။ လက်ရှိ Agent
Framework API တွင် ၎င်းသည် **AgentSession**. ဖြစ်သည်။ အပြန်အလှန်ပြောဆိုမှုများတစ်လျှောက် session ကို ပြန်သုံးပါ။ မဟုတ်လျှင်
နောက်ဆက်တွဲမေးခွန်းတွင် ဆက်စပ်အချက်အလက် မရှိနိုင်ပါ။

Python နမူနာသည် session တစ်ခုကို အောက်ပါဖြင့် ဖန်တီးသည်။ `agent.create_session()`၊ နှစ်ကြိမ် အပြန်အလှန်ပြောဆိုပြီး
အောက်ပါဖြင့် serialize လုပ်သည်။ `session.to_dict()` ထို့နောက် အောက်ပါဖြင့် ပြန်လည်ရယူသည်။ `AgentSession.from_dict()`.
သိမ်းဆည်းထားသော session ကို ဆက်လက်အသုံးပြုရန် ထပ်မံ run ပါ။ ညီမျှသော .NET နမူနာသည် session ကို အောက်ပါဖြင့် ဖန်တီးသည်။
`CreateSessionAsync()`၊ အောက်ပါဖြင့် serialize လုပ်ပြီး `SerializeSessionAsync()` အောက်ပါဖြင့် ပြန်လည်ရယူသည်။
`DeserializeSessionAsync()`.

နမူနာများသည် state ကို သင်ခန်းစာ၏ လျစ်လျူရှုထားသော `.state` directory အောက်တွင် သိမ်းဆည်းသည်။ ၎င်းသည်
သင်ကြားရေးအတွက် အဆင်ပြေစေရန်သာဖြစ်ပြီး **အသုံးပြုသူအများအပြားအတွက် အမြဲသိမ်းဆည်းမှု ဒီဇိုင်း မဟုတ်ပါ**. ကာကွယ်ပြီး စာဝှက်ပါ။
production storage ကို ဖြစ်သည်။ သိမ်းဆည်းထားမည့်ကာလ ကန့်သတ်ချက် သတ်မှတ်ပြီး အသုံးပြုသူ/tenant ပိုင်ဆိုင်မှုကို စစ်ဆေးပါ။
စကားပြောဆိုမှုကို ပြန်မစမီ ဖြစ်သည်။ local session တစ်ခုသည် server-side history ကို ညွှန်းဆိုထားနိုင်သည်။
ထိုရည်ညွှန်းချက်ကို သိမ်းဆည်းခြင်းသည် ဝန်ဆောင်မှုဒေတာ၏ သီးခြား backup မဟုတ်ပါ။
အောက်ပါတို့ကို ကြည့်ပါ။ [session storage လမ်းညွှန်](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP နှင့် hosted tool များ

အောက်ပါ [ရွေးချယ်နိုင်သော tool နမူနာ](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) သည် သီးခြားရွေးချယ်မှုနှစ်ခုကို သရုပ်ပြထားသည်။

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** သည် သင့် laptop ပေါ်တွင် မဟုတ်ဘဲ ဝန်ဆောင်မှုက စီမံထားသော environment တွင် Python ကို
run သည်။ စာရင်းအင်းများ တွက်ချက်ခြင်း သို့မဟုတ် ဇယားပုံ ထုတ်လုပ်ခြင်း ပြုလုပ်နိုင်ပြီး tool အတွက် သီးခြား ကုန်ကျစရိတ်ရှိသည်။
နမူနာတွင် အောက်ပါကို အသုံးပြုသည်။ `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** သည် စံ interface တစ်ခုမှတစ်ဆင့် tool များကို အသုံးပြုနိုင်စေသည်။
`FoundryChatClient.get_mcp_tool()` သည် အဝေးရှိ MCP server ကို Foundry က ခေါ်သုံးရန် ညွှန်ကြားသည်။
နမူနာတွင် အောက်ပါကိုသာ ခွင့်ပြုထားသည်။ `microsoft_docs_search` အများပြည်သူသုံး Microsoft Learn server ပေါ်တွင် ဖြစ်သည်။
ထို့ပြင် ဖတ်ရှုရန်သီးသန့် ထိုရှာဖွေမှုကို အလိုအလျောက် လုပ်ဆောင်ရန် အတိအလင်း ခွင့်ပြုထားသည်။ ၎င်းသည်
ကြုံရာ tool များ သို့မဟုတ် ကိုယ်ရေးဒေတာများကို အသုံးပြုခွင့် မပေးပါ။ အဝေးရှိ MCP server ကို
တစ်စုံတစ်ဦးက လည်ပတ်စီမံရန် လိုအပ်ဆဲဖြစ်သည်။ hosted *tool လုပ်ဆောင်မှု* ဆိုသည်မှာ Foundry က
ပြင်ပ MCP server တိုင်းကို host လုပ်ပေးသည်ဟု မဆိုလိုပါ။

ဘေးထွက်သက်ရောက်မှုရှိသော tool များအတွက် အတည်ပြုချက်တောင်းခံပြီး အတည်ပြုချက် အပြန်အလှန်ပေးပို့မှုကို
မလုပ်ဆောင်မီ အကောင်အထည်ဖော်ပါ။ မယုံကြည်ရသော MCP server အတွက် အားလုံးကို ခြုံငုံ၍ အလိုအလျောက် အတည်ပြုခြင်းကို ဘယ်တော့မျှ မသုံးပါနှင့်။
အောက်ပါတို့ကို ကြည့်ပါ။ [hosted MCP tool များ](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Multi-agent workflow များ

လက်ရှိ Python orchestration builder များမှာ အောက်ပါတို့ ဖြစ်သည်။ `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` နှင့် `GroupChatBuilder` တို့ဖြစ်ပြီး တည်နေရာမှာ `agent_framework.orchestrations`.
Sequential processing သည် context ကို pipeline တစ်လျှောက် ပေးပို့သည်။ concurrent processing သည်
အလုပ်များကို ခွဲဖြန့်သည်။ handoff သည် ထိန်းချုပ်မှုကို လွှဲပြောင်းသည်။ group chat သည် မျှဝေဆွေးနွေးမှုကို ညှိနှိုင်းပေးသည်။
ပိုမိုရှုပ်ထွေးသော ပုံစံများကို မထည့်မီ [အစဉ်လိုက် workflow သင်ခန်းစာကို](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
ကြည့်ပါ။

ပြီးပြည့်စုံသော [စီးပွားရေးအစည်းအဝေး ဥပမာတွင်](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) အစဉ်လိုက်
workflow ကို အသုံးပြုသည်။ ပညာရေးဦးဆောင်သူ၊ အင်ဂျင်နီယာဦးဆောင်သူ၊ ထို့နောက် သဘာပတိတို့ ပါဝင်သည်။ ပါဝင်သူတစ်ဦးစီသည်
အစောပိုင်း ဆွေးနွေးချက်များကို မြင်ရပြီး သဘာပတိသည် စီးပွားရေးဆုံးဖြတ်ချက်ကို
အတည်ပြုပြီးဟန် ဆောင်မည့်အစား မဖြေရှင်းရသေးသော မေးခွန်းများကို အကျဉ်းချုပ်တင်ပြသည်။

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry ဖြင့် စောင့်ကြည့်လေ့လာနိုင်မှု

Python agent နှင့် workflow သည် အောက်ပါအရာကို ခေါ်သုံးသည် `configure_otel_providers()`။ Trace များကို
စက်တွင်း၌ စစ်ဆေးရန် သတ်မှတ်ပါ `ENABLE_CONSOLE_EXPORTERS=true` သင်ခန်းစာရှိ `.env`တွင်။ Collector အတွက်
သတ်မှတ်ပြင်ဆင်ပါ `OTEL_EXPORTER_OTLP_ENDPOINT` နှင့် သင့်လျော်သော exporter အထောက်အထားစစ်ဆေးမှုကို။
Prompt များ၊ သင်ယူသူဒေတာနှင့် tool ရလဒ်များတွင် ကိုယ်ရေးအချက်အလက်များ ပါဝင်နိုင်သောကြောင့်
အထိခိုက်မခံသော အကြောင်းအရာများကို ဖမ်းယူသိမ်းဆည်းခြင်းအား ပိတ်ထားပါ။

Application Insights ကို Foundry project နှင့် ချိတ်ဆက်ရုံဖြင့် **မ** လုပ်ဆောင်ပါ၊ သင့်
စက်တွင်း application ကို အလိုအလျောက် instrument လုပ်ပေးခြင်း။ သင့် application ၏ exporter ကို
trace များပို့ရန် သတ်မှတ်ပြီး tool ရွေးချယ်မှု၊ ချို့ယွင်းမှု၊ latency၊/ကုန်ကျစရိတ်နှင့် အဖြေ အရည်အသွေးတို့ကို စစ်ဆေးရန် Foundry tracing
evaluation ကို အသုံးပြုပါ။ အောက်ပါလမ်းညွှန်ကို လိုက်နာပါ [Python နှင့် .NET စောင့်ကြည့်လေ့လာနိုင်မှု လမ်းညွှန်](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
သည် agent များကို တည်ဆောက်၊ ဖြန့်ချိ၊ လည်ပတ်စေရန် စီမံပေးထားသော ပလက်ဖောင်းဖြစ်သည်။ **Prompt
agent** သည် ဗားရှင်းသတ်မှတ်ထားသော အဓိပ္ပာယ်ဖွင့်ဆိုချက်ကို (model၊ ညွှန်ကြားချက်များနှင့် tool များ) Foundry တွင် သိမ်းဆည်းသည်။
တစ်ခုသော **hosted agent** သည် သင့်ကိုယ်ပိုင် code ကို Foundry က စီမံသော infrastructure ပေါ်တွင် လုပ်ဆောင်ရန် ထုပ်ပိုးပေးသည်။
တစ်ခုသော **ephemeral agent**, ဥပမာ ကျွန်ုပ်တို့၏ Agent Framework ဥပမာသည် ၎င်း၏ အဓိပ္ပာယ်ဖွင့်ဆိုချက်ကို
သင့် application ထဲတွင် ထားရှိပြီး Foundry project Responses API ကို ခေါ်သုံးသည်။

Model၊ ညွှန်ကြားချက်များနှင့် စီမံပေးထားသော tool များ လုံလောက်ပါက
စီမံပေးထားသော prompt agent ကို ရွေးပါ။ စိတ်ကြိုက် application logic၊
စက်တွင်း tool များ သို့မဟုတ် hosting ကို ထိန်းချုပ်နိုင်မှု လိုအပ်ပါက သင့်ကိုယ်ပိုင် Agent Framework process ကို ရွေးပါ။ ဤနည်းလမ်းများသည် model နှင့်
service ဘက်ရှိ tool များကို မျှဝေအသုံးပြုနိုင်ပြီး အပြိုင်အဆိုင် SDK များ မဟုတ်ပါ။

### Project တစ်ခုတွင် agent ဖန်တီးခြင်း

Foundry portal တွင် သင့် project နှင့် ၎င်း၏ **Agents** စာမျက်နှာကို ဖွင့်ပြီး prompt
agent တစ်ခု ဖန်တီးပါ။ သင့် deployment ကို ရွေးချယ်ပြီး ညွှန်ကြားချက်များ ထည့်သွင်းကာ playground တွင် စမ်းသပ်ပါ။
လိုအပ်သော tool များနှင့် connection များကိုသာ ထည့်ပါ။ Portal ရှိ အညွှန်းများ ပြောင်းလဲနိုင်သည်။
[Prompt agent အမြန်စတင်ရန် လမ်းညွှန်တွင်](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
လက်ရှိအဆင့်များ ပါဝင်သည်။

SDK ဖြင့် အလားတူ လုပ်ဆောင်ရန်မှာ

```bash
python python/managed_agent.py
```

အဆိုပါ [ဥပမာအပြည့်အစုံသည်](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) အသုံးပြုသည် `AIProjectClient`,
`PromptAgentDefinition` နှင့် `project.agents.create_version()`။ ၎င်းသည်
အမည်မထပ်သော ပညာရေး agent တစ်ခု ဖန်တီးပြီး ၎င်း၏ Responses endpoint ကို
ဗားရှင်းအသစ်သို့ အတိအလင်း ဦးတည်စေသည်။ ထို့နောက် အပြန်အလှန် နှစ်ကြိမ် လုပ်ဆောင်ပြီး conversation၊ response များနှင့် ယာယီ agent ကို
ဖျက်ပစ်သည်။ သင့်စက်တွင်း function tool ကို deploy မလုပ်ပါ။
စက်တွင်း code သည် ခေါ်သုံးသည့်ဘက်တွင် ရှိနေရမည် သို့မဟုတ် သီးခြား host လုပ်ထားရမည်။

### မက်ဆေ့ချ်များနှင့် လုပ်ဆောင်မှု သက်တမ်းစက်ဝန်း

အတွက် **agent အသစ်များ**, agent ဗားရှင်းတစ်ခု ဖန်တီးပါ၊ **conversation**, တစ်ခု ဖန်တီးပြီး
input ကို အသုံးပြု၍ ပေးပို့ပါ **Responses**. Conversation တစ်ခုသည် မက်ဆေ့ချ်များနှင့် အခြားအရာများကို သိမ်းဆည်းသည်၊ ထိုအထဲတွင်
tool ခေါ်ဆိုမှုများ/ရလဒ်များ ပါဝင်သည်။ Response တစ်ခုသည် လုပ်ဆောင်မှုတစ်ခုနှင့် ၎င်း၏ output ကို ကိုယ်စားပြုသည်။ နောက်ဆက်တွဲအတွက်
conversation ID ကို ပြန်သုံးပါ။ စက်တွင်း tool သို့မဟုတ် အတည်ပြုချက် လိုအပ်သော response သည်
ခေါ်သုံးသူက တောင်းဆိုထားသော ရလဒ် သို့မဟုတ် အတည်ပြုချက်ကို မပေးမချင်း မပြီးစီးပါ။

သင်သည် ဆက်လက်တွေ့နိုင်သေးသည် **thread၊ message နှင့် run များကို** အောက်ပါတွင် *Foundry (classic)*:
thread တစ်ခု ဖန်တီးပါ၊ အသုံးပြုသူမက်ဆေ့ချ်တစ်ခု ထည့်ပါ၊ run တစ်ခု ဖန်တီးပါ၊ လိုအပ်သော လုပ်ဆောင်ချက်များကို ကိုင်တွယ်ပြီး
ပြီးစီးမှု/ချို့ယွင်းမှုကို စစ်ဆေးပြီးမှ assistant မက်ဆေ့ချ်များကို ဖတ်ပါ။ ထို
SDK object များ သို့မဟုတ် lifecycle ခေါ်ဆိုမှုများကို လက်ရှိ conversation များ/Responses ဥပမာများနှင့် မရောနှောပါနှင့်။
ဤနေရာရှိ ဖွံ့ဖြိုးရေးအသစ်သည် အောက်ပါလမ်းညွှန်ကို လိုက်နာသည်
[project Responses API အမြန်စတင်ရန် လမ်းညွှန်](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### ပါဝင်ပြီးသား tool များနှင့် connection များ

အောက်ပါတို့သည် preview ဟု အတိအလင်း ဖော်ပြထားသည့်အရာများမှလွဲ၍ လက်ရှိစာတမ်းများရှိ
အများပြည်သူသုံးနိုင်ပြီဖြစ်သော GA tool နည်းလမ်းများ ဖြစ်သည်။ Tool တစ်ခုစီ၏
model/region လိုအပ်ချက်များနှင့် connection ခွင့်ပြုချက်များကို စစ်ဆေးပါ။ Service သည် GA ဖြစ်ခြင်းက
ဆက်စပ် feature အားလုံးကို GA ဖြစ်စေခြင်း မဟုတ်ပါ။

| Tool | ရည်ရွယ်ချက်နှင့် ရရှိနိုင်မှု ကန့်သတ်ချက် |
| --- | --- |
| [ဖိုင်ရှာဖွေမှု](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | အပ်လုဒ်လုပ်ထားသော ဖိုင်များ/vector store များမှ ရှာဖွေရယူပါ။ အပ်လုဒ်ခွင့်ပြုချက်များနှင့် သိုလှောင်မှုကုန်ကျစရိတ်ကို စီမံပါ။ |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | စီမံပေးထားသော ပတ်ဝန်းကျင်တွင် Python ကို လုပ်ဆောင်ပါ။ အပိုကြေးများ ကျသင့်သည်။ |
| [Bing Search ဖြင့် အချက်အလက်အခြေပြုခြင်း](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | အဖြေများကို အများပြည်သူသုံး ဝဘ်အချက်အလက်များအပေါ် အခြေပြုပြီး ကိုးကားချက်များကို ထိန်းသိမ်းပါ။ Bing Custom Search သည် **(preview)** ဖြစ်ပြီး ဤနေရာတွင် အသုံးမပြုပါ။ |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | ချိတ်ဆက်ထားသော search index မှ ရှာဖွေရယူပါ။ Search resource နှင့် ၎င်း၏ ဒေတာခွင့်ပြုချက်များသည် သင့်တာဝန်အဖြစ် ဆက်လက်ရှိနေသည်။ |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | ပံ့ပိုးထားသော OpenAPI specification မှ operation များကို အသုံးပြုနိုင်အောင် ဖော်ထုတ်ပါ။ အထောက်အထားစစ်ဆေးမှုကို သတ်မှတ်ပြီး operation များကို ကန့်သတ်ပါ။ |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | အတိအကျ သတ်မှတ်ထားသော allowlist များနှင့် အတည်ပြုချက်မူဝါဒများဖြင့် အဝေးရှိ tool server များကို ချိတ်ဆက်ပါ။ |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | စာတမ်းတွင် ဖော်ပြထားသော queue အခြေပြု tool သို့မဟုတ် MCP server မှတစ်ဆင့် host လုပ်ထားသည့် သင်၏ business logic ကို ချိတ်ဆက်ပါ။ Function ကို သီးခြား deploy လုပ်ပြီး လုံခြုံအောင် ဆောင်ရွက်ပါ။ |

[A2A tool အမျိုးအစား `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
သည် protocol 1.0 ကို ပံ့ပိုးပြီး GA ဖြစ်သည်။ ပိုဟောင်းသော `a2a_preview` ပေါင်းစည်းမှုသည် ဆက်လက်
**(preview)**. ဖြစ်သည်။ အခြား agent တစ်ခုကို ချိတ်ဆက်ခြင်းသည် endpoint တစ်ခုမှတစ်ဆင့် အလုပ်လွှဲအပ်ခြင်းဖြစ်ပြီး
process တစ်ခုတည်းအတွင်းရှိ အစဉ်လိုက် workflow နှင့် တူညီသော လုပ်ဆောင်မှုသဘောတရားများကို မပေးပါ။
Classic connected-agent ဥပမာများကို SDK အသစ်ထဲသို့ ကူးယူမည့်အစား
ဤသင်ခန်းစာ၏ agent အများအပြားပါသော လေ့ကျင့်ခန်းကို Agent Framework တွင်သာ ထားပါ။

### အထောက်အထား၊ လုံခြုံမှုနှင့် အကဲဖြတ်ခြင်း

Workload များအတွက် Entra ID၊ နယ်ပယ်ကန့်သတ်ထားသော role များနှင့် managed identity များကို အသုံးပြုပါ။ ခေါ်သုံးသူတစ်ဦး၏
agent ကို ခေါ်သုံးခွင့်သည် ၎င်းနောက်ကွယ်ရှိ ဒေတာများကို အလိုအလျောက် ဝင်ရောက်ခွင့်ပေးခြင်း မဟုတ်ပါ။
Tool connection identity များနှင့် ဒေတာဝင်ရောက်ခွင့်ကို သေချာစဉ်းစား၍ သတ်မှတ်ပါ။

Foundry သည် အကြောင်းအရာလုံခြုံရေး ထိန်းချုပ်မှုများနှင့် tracing/evaluation စွမ်းရည်များကို ပံ့ပိုးပေးသည်။
ချောမွေ့သော အဖြေများကိုသာမက လုပ်ငန်းအောင်မြင်မှု၊ အချက်အလက်အပေါ် အခြေခံမှု၊ မသင့်လျော်သော ဖော်ထုတ်မှု၊ tool ရွေးချယ်မှုနှင့်
ချို့ယွင်းမှုမှ ပြန်လည်ကောင်းမွန်နိုင်မှုတို့ကို အကဲဖြတ်ပါ။ အကြောင်းအရာ filter များသည် tool
အသုံးပြုခွင့်ပေးခြင်း သို့မဟုတ် လူက ပြန်လည်စစ်ဆေးခြင်းကို အစားမထိုးနိုင်ပါ။

Agent Framework သည် ဤ service နှင့် အောက်ပါတို့မှတစ်ဆင့် ပေါင်းစည်းသည် `FoundryChatClient` နှင့် ၎င်း၏
managed-agent ပေါင်းစည်းမှုများ။ သင့်ကိုယ်ပိုင် workflow အတွက် စီမံပေးထားသော endpoint လိုအပ်ပါက
အောက်ပါလမ်းညွှန်ကို လိုက်နာပါ [Foundry hosted agent လမ်းညွှန်](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
prompt-agent အဓိပ္ပာယ်ဖွင့်ဆိုချက် ဖန်တီးခြင်းက Python သို့မဟုတ် .NET code ကို အပ်လုဒ်လုပ်ပေးသည်ဟု မယူဆပါနှင့်။

## သင်တွေ့နိုင်သော အခြား framework များ

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** သည် ပံ့ပိုးပေးသည်
state ထိန်းသိမ်းထားသော graph များ၊ ရေရှည်တည်တံ့သော လုပ်ဆောင်မှုနှင့် လူပါဝင်ထိန်းချုပ်မှုတို့ကို။ ၎င်းသည် ဤသင်ခန်းစာ၏ ယခင် legacy LangChain executor သင်ခန်းစာအစား
လေ့လာနိုင်သော graph အခြေပြု ရွေးချယ်စရာဖြစ်သည်။
သင့်လျော်သော model ပေါင်းစည်းမှုမှတစ်ဆင့် Foundry Models ကို ခေါ်သုံးနိုင်သည်။

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** သည် agent များ၊
tool များနှင့် handoff များကို ပံ့ပိုးပေးသည်။ ကိုက်ညီသော Foundry Models endpoint များကို အသုံးပြုနိုင်သော်လည်း
ရွေးချယ်ထားသော model ၏ API ပံ့ပိုးမှုကို စစ်ဆေးပြီး tracing ကို သီးခြားသတ်မှတ်ရမည်။
OpenAI က host လုပ်ထားသော စွမ်းရည်အားလုံးသည် အခြား endpoint တွင် ရှိမည်ဟု မယူဆပါနှင့်။

## တာဝန်ယူမှုရှိသော AI: လူများ၏ ထိန်းချုပ်မှုကို ဆက်လက်ထားရှိခြင်း

- **လူပါဝင်သော အတည်ပြုချက်များ**: မက်ဆေ့ချ်ပို့ခြင်း၊
  မှတ်တမ်းပြောင်းလဲခြင်း၊ ငွေသုံးစွဲခြင်း သို့မဟုတ် အကြံပြုချက်ထုတ်ပြန်ခြင်းမပြုမီ အတိအလင်း အတည်ပြုချက် ရယူရန် လိုအပ်စေပါ။ အတည်ပြုချက်ကို code တွင် မဖြစ်မနေလိုအပ်အောင် ဆောင်ရွက်ပါ၊
  system prompt တွင်သာ မထားပါနှင့်။
- **Tool ခွင့်ပြုချက်များ**: ဖတ်ရှုခွင့်သာဖြင့် စတင်ပါ၊ tool နှင့် operation များကို allowlist သတ်မှတ်ပါ၊
  argument များကို စစ်ဆေးပြီး အနည်းဆုံးလိုအပ်သော ခွင့်ပြုချက်သာ ပေးပါ။ လျှို့ဝှက်ချက်များကို prompt နှင့် tool output များအပြင်တွင် ထားပါ။
- **Prompt injection**: စာရွက်စာတမ်းများ၊ ဝဘ်စာမျက်နှာများနှင့် MCP ရလဒ်များသည် ယုံကြည်စိတ်ချ၍မရသော ဒေတာများဖြစ်သည်။
  လျှို့ဝှက်ချက်များ ဖော်ထုတ်ရန်၊ မူဝါဒပြောင်းလဲရန် သို့မဟုတ် မသက်ဆိုင်သော
  tool များကို ခေါ်သုံးရန် ထည့်သွင်းထားသည့် ညွှန်ကြားချက်များကို လျစ်လျူရှုပါ။ ထိုတိုက်ခိုက်မှုများကို စမ်းသပ်ပြီး model လှည့်စားခံရသည့်အခါတွင်ပင် သက်ရောက်မှုကို ကန့်သတ်ပါ။
- **အကဲဖြတ်ခြင်း**: လက်တွေ့ကျသော task များနှင့် တိုက်ခိုက်ရန် ရည်ရွယ်ထားသော task များကို အနည်းငယ် စုစည်းပါ၊ trace များကို စစ်ဆေးပါ၊
  အောင်မြင်သော ရလဒ်များကို တိုင်းတာပြီး အချိန်/tool ခေါ်ဆိုမှု/ကုန်ကျစရိတ် ကန့်သတ်ချက်များကို သတ်မှတ်ပါ။
  model၊ prompt၊ tool သို့မဟုတ် framework ဗားရှင်းကို ပြောင်းလဲပြီးနောက် ပြန်လည်အကဲဖြတ်ပါ။

## အိမ်စာ

ပညာရေး start-up တစ်ခု၏ ဌာနများအကြား စီးပွားရေးအစည်းအဝေးကို
ပုံဖော်သည့် application တစ်ခု တည်ဆောက်ပါ။ အောက်ပါတို့ဖြင့် စတင်ပါ [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) နှင့် သင့် Foundry model deployment။

1. ထုတ်ကုန်အကြံတစ်ခုကို တင်ပြပါ။ ပညာရေး၊ အင်ဂျင်နီယာနှင့် ဘဏ္ဍာရေးဌာနတို့ကို မတူညီသော ဦးစားပေးချက်များ ပေးပါ။
2. ဌာနတစ်ခုစီက အသုံးဝင်သော
   နောက်ဆက်တွဲမေးခွန်းများ မေးနိုင်ရန် Agent Framework ၏ အစဉ်လိုက် orchestration ကို အသုံးပြုပါ။ သဘာပတိအား သဘောထားကွဲလွဲမှုများကို ထိန်းသိမ်းဖော်ပြပြီး အဖြေမရသေးသော မေးခွန်းများကို စာရင်းပြုစုစေပါ။
3. စိတ်ကူးယဉ် သင်တန်းမူဝါဒ ရှာဖွေမှုကဲ့သို့ ဖတ်ရှုခွင့်သာရှိသော type သတ်မှတ်ထားသည့် function tool တစ်ခု ထည့်ပါ။
   Conversation တစ်ခုကို သိမ်းဆည်းပြီး ပြန်လည်ဆက်လုပ်ကာ ၎င်း၏ trace ကို စစ်ဆေးပါ။
4. လက်တွေ့မကျသော ဘတ်ဂျက်တစ်ခုနှင့် အထိခိုက်မခံသော သင်ယူသူဒေတာ ပါဝင်သည့် တောင်းဆိုချက်တစ်ခု အပါအဝင်
   အဆိုပြုချက် အနည်းဆုံး သုံးခုကို အကဲဖြတ်ပါ။ ဆုံးဖြတ်ချက်များကို အကြံပြုချက်အဆင့်တွင်သာ ထားပါ။ Agent များသည်
   ငွေသုံးစွဲမှုကို အတည်ပြုခြင်း သို့မဟုတ် သင်ယူသူများကို ဆက်သွယ်ခြင်း မပြုနိုင်ပါ။

**ထပ်ဆင့်စိန်ခေါ်မှုပန်းတိုင်:** အထက်ပါ hosting လမ်းညွှန်ကို အသုံးပြု၍
အစည်းအဝေး workflow ကို Foundry hosted agent အဖြစ် deploy လုပ်ပါ၊ သို့မဟုတ် အစည်းအဝေးကို အကျဉ်းချုပ်ပေးသော managed prompt agent တစ်ခု ဖန်တီးပါ။
မည်သည့် code သည် သင့် application တွင် လုပ်ဆောင်ပြီး မည်သည့် code သည် Foundry တွင် လုပ်ဆောင်သည်ကို မှတ်တမ်းတင်ပါ။ ပြီးဆုံးသည့်အခါ
စမ်းသပ် agent များ၊ သိမ်းဆည်းထားသော conversation များနှင့် အသုံးမပြုသည့် အခကြေးငွေကျသင့်နိုင်သော resource များကို ဖယ်ရှားပါ။

## အဓိက မှတ်သားရန်များ

- Agent တစ်ခုသည် model၊ state နှင့် tool များ ပေါင်းစပ်ထားခြင်းဖြစ်ပြီး သင့် application ၏ ခွင့်ပြုချက်များဖြင့် ကန့်သတ်ထားသည်။
- Agent Framework agent တစ်ခုနှင့် Entra ID ဖြင့် စတင်ပါ။ လိုအပ်မှသာ workflow များ ထည့်သွင်းပါ။
- Foundry Models သည် deployment များကို ပံ့ပိုးပြီး Foundry Agent Service သည် စီမံပေးထားသော agent စွမ်းရည်များကို ထပ်ဖြည့်ပေးသည်။
- State ကို ရည်ရွယ်ချက်ရှိရှိ သိမ်းဆည်းပါ၊ tool ခေါ်ဆိုမှုများကို စောင့်ကြည့်ပြီး အရည်အသွေးနှင့် လုံခြုံမှု နှစ်မျိုးစလုံးကို အကဲဖြတ်ပါ။
- Foundry agent အသစ်များအတွက် လက်ရှိ conversation/Responses API များကို ဦးစားပေးပါ။

## ဆက်လက်လေ့လာရန်

- [အစပြုသူများအတွက် AI Agent များ](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Framework စာတမ်းများ](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service စာတမ်းများ](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Models စာတမ်းများ](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->