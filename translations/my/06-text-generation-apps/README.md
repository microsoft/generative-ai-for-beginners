# စာသားထုတ်ပေးသည့် အက်ပ်များ တည်ဆောက်ခြင်း

[![စာသားထုတ်ပေးသည့် အက်ပ်များ တည်ဆောက်ခြင်း](../../../translated_images/my/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ဤသင်ခန်းစာ၏ ဗီဒီယိုကို ကြည့်ရန် အထက်ပါပုံကို နှိပ်ပါ)_

ဤသင်ရိုးတစ်လျှောက်တွင် prompt ကဲ့သို့သော အခြေခံသဘောတရားများနှင့် “prompt engineering” ဟုခေါ်သည့် ပညာရပ်တစ်ခုလုံးပင် ရှိကြောင်း သင်တွေ့ခဲ့ပြီးဖြစ်သည်။ ChatGPT၊ Office 365၊ Microsoft Power Platform နှင့် အခြားသော သင်အပြန်အလှန် အသုံးပြုနိုင်သည့် ကိရိယာများစွာက အလုပ်တစ်ခု ပြီးမြောက်စေရန် prompt များကို အသုံးပြုနိုင်အောင် ပံ့ပိုးပေးသည်။

ထိုသို့သော အတွေ့အကြုံမျိုးကို အက်ပ်တစ်ခုတွင် ထည့်သွင်းရန် prompt၊ completion ကဲ့သို့သော သဘောတရားများကို နားလည်ပြီး အသုံးပြုမည့် library တစ်ခုကို ရွေးချယ်ရန် လိုအပ်သည်။ ဤအခန်းတွင် ထိုအကြောင်းများကိုပင် သင်ယူရမည်ဖြစ်သည်။

## နိဒါန်း

ဤအခန်းတွင် သင်သည် -

- openai library နှင့် ၎င်း၏ အခြေခံသဘောတရားများကို လေ့လာမည်။
- openai ကို အသုံးပြု၍ စာသားထုတ်ပေးသည့် အက်ပ်တစ်ခု တည်ဆောက်မည်။
- စာသားထုတ်ပေးသည့် အက်ပ်တစ်ခု တည်ဆောက်ရန် prompt၊ temperature နှင့် token ကဲ့သို့သော သဘောတရားများကို အသုံးပြုပုံ နားလည်မည်။

## သင်ယူမှု ရည်မှန်းချက်များ

ဤသင်ခန်းစာအဆုံးတွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည် -

- စာသားထုတ်ပေးသည့် အက်ပ်ဆိုသည်မှာ အဘယ်နည်းကို ရှင်းပြနိုင်မည်။
- openai ကို အသုံးပြု၍ စာသားထုတ်ပေးသည့် အက်ပ်တစ်ခု တည်ဆောက်နိုင်မည်။
- ရလဒ်အမျိုးမျိုး ရရှိစေရန် အက်ပ်တွင် အသုံးပြုမည့် token အရေအတွက်ကို တိုးခြင်း၊ လျှော့ခြင်းနှင့် temperature ကို ပြောင်းလဲခြင်းတို့ ပြုလုပ်နိုင်မည်။

## စာသားထုတ်ပေးသည့် အက်ပ်ဆိုသည်မှာ အဘယ်နည်း။

ပုံမှန်အားဖြင့် အက်ပ်တစ်ခုကို တည်ဆောက်သည့်အခါ ၎င်းတွင် အောက်ပါကဲ့သို့သော interface တစ်မျိုးမျိုး ပါဝင်သည် -

- အမိန့်အခြေပြု။ Console အက်ပ်များသည် အမိန့်တစ်ခု ရိုက်ထည့်လိုက်လျှင် လုပ်ငန်းတစ်ခုကို ဆောင်ရွက်ပေးသည့် ပုံမှန်အက်ပ်များဖြစ်သည်။ ဥပမာ၊ `git` သည် အမိန့်အခြေပြု အက်ပ်တစ်ခုဖြစ်သည်။
- အသုံးပြုသူ အင်တာဖေ့စ် (UI)။ အချို့အက်ပ်များတွင် ရုပ်ပုံအခြေပြု အသုံးပြုသူ အင်တာဖေ့စ်များ (GUI) ပါရှိပြီး ခလုတ်များနှိပ်ခြင်း၊ စာသားရိုက်ထည့်ခြင်း၊ ရွေးချယ်စရာများ ရွေးခြင်းနှင့် အခြားအရာများကို လုပ်ဆောင်နိုင်သည်။

### Console နှင့် UI အက်ပ်များ၏ ကန့်သတ်ချက်များ

အမိန့်တစ်ခု ရိုက်ထည့်ရသည့် အမိန့်အခြေပြု အက်ပ်နှင့် နှိုင်းယှဉ်ကြည့်ပါ -

- **ကန့်သတ်ချက်ရှိခြင်း**. မည်သည့်အမိန့်ကိုမဆို ရိုက်ထည့်၍မရဘဲ အက်ပ်က ပံ့ပိုးထားသည့် အမိန့်များကိုသာ အသုံးပြုနိုင်သည်။
- **ဘာသာစကားအလိုက် သီးသန့်ဖြစ်ခြင်း**. အချို့အက်ပ်များက ဘာသာစကားများစွာကို ပံ့ပိုးသော်လည်း၊ နောက်ထပ်ဘာသာစကားများ ထည့်သွင်းနိုင်သည့်တိုင် မူလအားဖြင့် သီးခြားဘာသာစကားတစ်ခုအတွက် တည်ဆောက်ထားသည်။

### စာသားထုတ်ပေးသည့် အက်ပ်များ၏ အကျိုးကျေးဇူးများ

သို့ဆိုလျှင် စာသားထုတ်ပေးသည့် အက်ပ်သည် မည်သို့ကွာခြားသနည်း။

စာသားထုတ်ပေးသည့် အက်ပ်တွင် ပိုမိုလွတ်လပ်စွာ အသုံးပြုနိုင်ပြီး အမိန့်အစုတစ်ခု သို့မဟုတ် ထည့်သွင်းရမည့် ဘာသာစကားတစ်ခုတည်းဖြင့် ကန့်သတ်ထားခြင်း မရှိပါ။ ယင်းအစား အက်ပ်နှင့် ဆက်သွယ်ရန် သဘာဝဘာသာစကားကို အသုံးပြုနိုင်သည်။ နောက်ထပ် အကျိုးကျေးဇူးတစ်ခုမှာ သတင်းအချက်အလက်အမြောက်အမြားဖြင့် လေ့ကျင့်ထားသော ဒေတာရင်းမြစ်နှင့် ဆက်သွယ်နေခြင်းဖြစ်ပြီး၊ သမားရိုးကျ အက်ပ်တစ်ခုမှာမူ ဒေတာဘေ့စ်ထဲရှိ အချက်အလက်များသာ ကန့်သတ်ထားနိုင်သည်။

### စာသားထုတ်ပေးသည့် အက်ပ်ဖြင့် ဘာတွေ တည်ဆောက်နိုင်သနည်း။

တည်ဆောက်နိုင်သည့် အရာများစွာ ရှိသည်။ ဥပမာ -

- **Chatbot**. သင့်ကုမ္ပဏီနှင့် ၎င်း၏ထုတ်ကုန်များကဲ့သို့သော အကြောင်းအရာများနှင့် ပတ်သက်သည့် မေးခွန်းများကို ဖြေဆိုပေးသည့် chatbot တစ်ခုသည် သင့်လျော်သော အသုံးချမှုတစ်ခု ဖြစ်နိုင်သည်။
- **အကူအညီပေးသူ**. LLM များသည် စာသားအကျဉ်းချုပ်ခြင်း၊ စာသားမှ ထိုးထွင်းသိမြင်ချက်များ ရယူခြင်း၊ ကိုယ်ရေးအကျဉ်းကဲ့သို့သော စာသားများ ရေးသားခြင်းနှင့် အခြားလုပ်ငန်းများတွင် ထူးချွန်သည်။
- **ကုဒ်ရေးသားရေး အကူ**. သင်အသုံးပြုသည့် language model ပေါ်မူတည်၍ ကုဒ်ရေးသားရာတွင် ကူညီပေးသည့် code assistant တစ်ခု တည်ဆောက်နိုင်သည်။ ဥပမာ၊ ကုဒ်ရေးရန် GitHub Copilot ကဲ့သို့သော ထုတ်ကုန်အပြင် ChatGPT ကိုလည်း အသုံးပြုနိုင်သည်။

## မည်သို့ စတင်နိုင်သနည်း။

LLM တစ်ခုနှင့် ပေါင်းစပ်အသုံးပြုရန် နည်းလမ်းတစ်ခု ရှာရမည်ဖြစ်ပြီး ပုံမှန်အားဖြင့် အောက်ပါနည်းလမ်းနှစ်ခု ပါဝင်သည် -

- API ကို အသုံးပြုခြင်း။ သင့် prompt ပါဝင်သော web request များကို တည်ဆောက်ပေးပို့ပြီး ထုတ်ပေးထားသော စာသားကို ပြန်လည်ရယူသည်။
- Library ကို အသုံးပြုခြင်း။ Library များသည် API ခေါ်ဆိုမှုများကို စုစည်းဖုံးကွယ်ပေးပြီး အသုံးပြုရ ပိုမိုလွယ်ကူစေသည်။

Microsoft Foundry အတွက် deployment မလုပ်မီ [provider နှင့် lifecycle စနစ်ထည့်သွင်းမှု](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
ကို လိုက်နာပါ။ [သီးခြား Python recipe နမူနာ](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
သည် ခွင့်ပြုထားသော resource key သို့မဟုတ် [key မလိုသည့် Microsoft Entra ID အတည်ပြုမှုကို ပံ့ပိုးသည်](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
ထိုအတည်ပြုမှု ပြောင်းလဲခြင်းသည် ဤ script အတွက်သာ သက်ဆိုင်သည်။ Notebook များနှင့်
TypeScript နမူနာများတွင် မှတ်တမ်းတင်ထားသည့် key အခြေပြု စနစ်ထည့်သွင်းမှုကို ဆက်လက်အသုံးပြုသည်။

## Library များ/SDK များ

LLM များနှင့် အလုပ်လုပ်ရန် လူသိများသော library အချို့မှာ -

- **openai**, ဤ library သည် သင့် model နှင့် ချိတ်ဆက်ပြီး prompt များ ပေးပို့ရလွယ်ကူစေသည်။

ထို့အပြင် ပိုမိုမြင့်မားသောအဆင့်တွင် အလုပ်လုပ်သည့် library များလည်း ရှိသည်။ ဥပမာ -

- **Langchain**. Langchain သည် လူသိများပြီး Python ကို ပံ့ပိုးသည်။
- **Semantic Kernel**. Semantic Kernel သည် Microsoft ၏ library တစ်ခုဖြစ်ပြီး C#၊ Python နှင့် Java ဘာသာစကားများကို ပံ့ပိုးသည်။

## openai ကို အသုံးပြုသည့် ပထမဆုံးအက်ပ်

ကျွန်ုပ်တို့၏ ပထမဆုံးအက်ပ်ကို မည်သို့တည်ဆောက်မည်၊ မည်သည့် library များလိုအပ်မည်၊ မည်မျှလိုအပ်မည် စသည်တို့ကို ကြည့်ကြပါစို့။

### openai ကို ထည့်သွင်းခြင်း

OpenAI သို့မဟုတ် Azure OpenAI နှင့် အပြန်အလှန် ဆက်သွယ်ရန် library များစွာ ရှိသည်။ C#၊ Python၊ JavaScript၊ Java နှင့် အခြားသော programming language များစွာကိုလည်း အသုံးပြုနိုင်သည်။ ကျွန်ုပ်တို့သည် `openai` Python library ကို ရွေးချယ်ထားသောကြောင့် ထည့်သွင်းရန် `pip` ကို အသုံးပြုမည်။

```bash
pip install openai
```

### Resource တစ်ခု ဖန်တီးခြင်း

အောက်ပါအဆင့်များကို လုပ်ဆောင်ရန် လိုအပ်သည် -

- Azure တွင် အကောင့်တစ်ခု ဖန်တီးပါ [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI ကို အသုံးပြုခွင့် ရယူပါ။ အောက်ပါလင့်ခ်သို့ သွားပြီး [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) အသုံးပြုခွင့် တောင်းဆိုပါ။

  > [!NOTE]
  > ဤစာရေးချိန်တွင် Azure OpenAI ကို အသုံးပြုရန် လျှောက်ထားရသည်။

- Python ကို ထည့်သွင်းပါ <https://www.python.org/>
- Azure OpenAI Service resource တစ်ခု ဖန်တီးထားပါ။ မည်သို့ [resource တစ်ခု ဖန်တီးရမည်ကို ဤလမ်းညွှန်တွင် ကြည့်ပါ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API key နှင့် endpoint ကို ရှာဖွေခြင်း

ယခုအဆင့်တွင် သင့် `openai` library အား မည်သည့် API key ကို အသုံးပြုရမည်ကို ပြောပြရန် လိုအပ်သည်။ API key ကို ရှာရန် သင်၏ Azure OpenAI resource ရှိ “Keys and Endpoint” အပိုင်းသို့ သွားပြီး “Key 1” တန်ဖိုးကို ကူးယူပါ။

![Azure Portal ရှိ Keys and Endpoint resource စာမျက်နှာ](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ယခု အချက်အလက်ကို ကူးယူပြီးဖြစ်သောကြောင့် ၎င်းကို အသုံးပြုရန် library များကို သတ်မှတ်ပေးကြပါစို့။

> [!NOTE]
> သင်၏ API key ကို ကုဒ်နှင့် ခွဲထားသင့်သည်။ ထိုသို့လုပ်ရန် environment variable များကို အသုံးပြုနိုင်သည်။
>
> - Environment variable ကို `OPENAI_API_KEY` သင်၏ API key အဖြစ် သတ်မှတ်ပါ။
>   `export OPENAI_API_KEY='sk-...'`

### Azure configuration ကို စနစ်ထည့်သွင်းခြင်း

Azure OpenAI ကို အသုံးပြုနေပါက (ယခု Microsoft Foundry ၏ အစိတ်အပိုင်းဖြစ်သည်)၊ configuration ကို အောက်ပါအတိုင်း စနစ်ထည့်သွင်းနိုင်သည်။ ကျွန်ုပ်တို့သည် ပုံမှန် `OpenAI` client ကို Azure OpenAI ၏ `/openai/v1/` endpoint သို့ ညွှန်ပြ၍ အသုံးပြုသည်။ ၎င်းသည် Responses API နှင့် အလုပ်လုပ်ပြီး အောက်ပါတို့ မလိုအပ်ပါ - `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

အထက်တွင် အောက်ပါတို့ကို သတ်မှတ်ထားသည် -

- `api_key`၊ ၎င်းသည် Azure Portal သို့မဟုတ် Microsoft Foundry portal တွင် တွေ့နိုင်သော သင်၏ API key ဖြစ်သည်။
- `base_url`၊ ၎င်းသည် သင့် Foundry resource endpoint ၏ နောက်တွင် `/openai/v1/` ကို ထပ်ဆက်ထားခြင်းဖြစ်သည်။ တည်ငြိမ်သော v1 endpoint သည် OpenAI နှင့် Azure OpenAI နှစ်ခုလုံးတွင် အလုပ်လုပ်ပြီး `api_version` စီမံခန့်ခွဲမှု မလိုအပ်ပါ။

> [!NOTE] > `os.environ` သည် environment variable များကို ဖတ်ရှုသည်။ ၎င်းကို အသုံးပြု၍ `AZURE_OPENAI_API_KEY` နှင့် `AZURE_OPENAI_ENDPOINT`ကဲ့သို့သော environment variable များကို ဖတ်ရှုနိုင်သည်။ ဤ environment variable များကို သင်၏ terminal တွင်ဖြစ်စေ၊ အောက်ပါကဲ့သို့သော library ကို အသုံးပြု၍ဖြစ်စေ သတ်မှတ်ပါ - `dotenv`.

## စာသားထုတ်ပေးခြင်း

စာသားထုတ်ပေးရန် Responses API ကို `responses.create` method မှတစ်ဆင့် အသုံးပြုသည်။ ဥပမာတစ်ခုမှာ -

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

အထက်ပါကုဒ်တွင် response တစ်ခု ဖန်တီးပြီး အသုံးပြုလိုသည့် model နှင့် prompt ကို ပေးပို့ထားသည်။ ထို့နောက် ထုတ်ပေးထားသော စာသားကို အောက်ပါမှတစ်ဆင့် ဖော်ပြသည် - `response.output_text`.

### အပြန်အလှန် အလှည့်များစွာပါသော စကားဝိုင်းများ

Responses API သည် တစ်လှည့်တည်းဖြင့် စာသားထုတ်ပေးခြင်းနှင့် အလှည့်များစွာ အပြန်အလှန်ပြောဆိုသည့် chatbot များအတွက် သင့်လျော်သည်။ စကားဝိုင်းတစ်ခု တည်ဆောက်ရန် message စာရင်းကို `input` တွင် ပေးသွင်းပါ -

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

ဤလုပ်ဆောင်ချက်အကြောင်းကို နောက်လာမည့် အခန်းတစ်ခုတွင် ပိုမိုလေ့လာမည်။

## လေ့ကျင့်ခန်း - သင်၏ ပထမဆုံး စာသားထုတ်ပေးသည့် အက်ပ်

openai ကို မည်သို့ ထည့်သွင်းပြီး configure လုပ်ရမည်ကို သင်ယူခဲ့ပြီးဖြစ်သဖြင့် ယခု သင်၏ ပထမဆုံး စာသားထုတ်ပေးသည့် အက်ပ်ကို တည်ဆောက်ရန် အချိန်ကျပြီဖြစ်သည်။ အက်ပ်တည်ဆောက်ရန် အောက်ပါအဆင့်များကို လိုက်နာပါ -

1. Virtual environment တစ်ခု ဖန်တီးပြီး openai ကို ထည့်သွင်းပါ -

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Windows ကို အသုံးပြုနေပါက `venv\Scripts\activate` အစား အောက်ပါတို့ကို ရိုက်ထည့်ပါ - `source venv/bin/activate`.

   > [!NOTE]
   > သင်၏ Azure OpenAI key ကို ရှာရန် အောက်ပါလင့်ခ်သို့ သွားပြီး [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ကို ရှာဖွေကာ `Open AI` ကို ရွေးချယ်ပါ။ ထို့နောက် `Open AI resource` ကို ရွေးချယ်ပြီး `Keys and Endpoint` ၏ `Key 1` တန်ဖိုးကို ကူးယူပါ။

1. ဖိုင်တစ်ခုဖြစ်သည့် _app.py_ ကို ဖန်တီးပြီး အောက်ပါကုဒ်ကို ထည့်ပါ -

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > ရိုးရိုး OpenAI ကို အသုံးပြုနေပါက (Azure မဟုတ်ပါ)၊ `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (မပါဘဲ `base_url`) ကို အသုံးပြုပြီး deployment အမည်အစား `gpt-6-luna` ကဲ့သို့သော model အမည်ကို ပေးသွင်းပါ။ [provider အလိုက် lifecycle သုံးသပ်ချက်](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)ကို စစ်ဆေးပါ။ Azure နှင့် တိုက်ရိုက် OpenAI တို့၏ အချိန်ဇယားများ ကွဲပြားသည်။

   အောက်ပါကဲ့သို့သော ရလဒ်ကို တွေ့ရမည် -

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## လုပ်ငန်းအမျိုးမျိုးအတွက် မတူညီသော prompt အမျိုးအစားများ

Prompt တစ်ခုဖြင့် စာသားထုတ်ပေးပုံကို ယခု သင်တွေ့မြင်ခဲ့ပြီဖြစ်သည်။ မတူညီသော စာသားအမျိုးအစားများ ထုတ်ပေးရန် ပြင်ဆင်ပြောင်းလဲနိုင်သည့်၊ အလုပ်လုပ်နေသော ပရိုဂရမ်တစ်ခုလည်း သင့်တွင် ရှိနေပြီဖြစ်သည်။

Prompt များကို လုပ်ငန်းအမျိုးမျိုးအတွက် အသုံးပြုနိုင်သည်။ ဥပမာ -

- **စာသားအမျိုးအစားတစ်ခု ထုတ်ပေးခြင်း**. ဥပမာ၊ ကဗျာတစ်ပုဒ်၊ ဉာဏ်စမ်းမေးခွန်းများ စသည်တို့ကို ထုတ်ပေးနိုင်သည်။
- **အချက်အလက် ရှာဖွေခြင်း**. ‘Web development တွင် CORS ဆိုသည်မှာ ဘာကိုဆိုလိုသနည်း။’ ဟူသော အောက်ပါဥပမာကဲ့သို့ အချက်အလက်ရှာဖွေရန် prompt များကို အသုံးပြုနိုင်သည်။
- **ကုဒ်ထုတ်ပေးခြင်း**. ကုဒ်ထုတ်ပေးရန် prompt များကို အသုံးပြုနိုင်သည်။ ဥပမာ၊ အီးမေးလ်များကို စစ်ဆေးရန် regular expression တစ်ခု ရေးသားနိုင်သကဲ့သို့ web app ကဲ့သို့သော ပရိုဂရမ်တစ်ခုလုံးကိုပင် ထုတ်ပေးခိုင်းနိုင်သည်။

## ပိုမိုလက်တွေ့ကျသော အသုံးချမှု - ဟင်းချက်နည်း ထုတ်ပေးသည့် အက်ပ်

အိမ်တွင် ပါဝင်ပစ္စည်းများရှိပြီး တစ်ခုခု ချက်ပြုတ်လိုသည်ဟု စိတ်ကူးကြည့်ပါ။ ထိုသို့လုပ်ရန် ဟင်းချက်နည်းတစ်ခု လိုအပ်သည်။ ဟင်းချက်နည်းများကို ရှာရန် search engine ကို အသုံးပြုနိုင်သလို LLM ကိုလည်း အသုံးပြုနိုင်သည်။

အောက်ပါအတိုင်း prompt တစ်ခု ရေးနိုင်သည် -

> “အောက်ပါပါဝင်ပစ္စည်းများဖြစ်သည့် ကြက်သား၊ အာလူးနှင့် မုန်လာဥနီတို့ဖြင့် ချက်နိုင်သော ဟင်းချက်နည်း ၅ ခုကို ပြပါ။ ဟင်းချက်နည်းတစ်ခုစီအတွက် အသုံးပြုသည့် ပါဝင်ပစ္စည်းအားလုံးကို စာရင်းပြုစုပါ”

အထက်ပါ prompt ကို အသုံးပြုလျှင် အောက်ပါနှင့် ဆင်တူသော အဖြေကို ရရှိနိုင်သည် -

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

ဤရလဒ်သည် ကောင်းမွန်ပြီး ဘာချက်ရမည်ကို သိပြီဖြစ်သည်။ ယခုအဆင့်တွင် အသုံးဝင်မည့် တိုးတက်ပြင်ဆင်မှုများမှာ -

- မကြိုက်သော သို့မဟုတ် ဓာတ်မတည့်သော ပါဝင်ပစ္စည်းများကို စစ်ထုတ်ဖယ်ရှားခြင်း။
- အိမ်တွင် ပါဝင်ပစ္စည်းများ အားလုံးမရှိသည့်အခါအတွက် ဈေးဝယ်စာရင်း ထုတ်ပေးခြင်း။

အထက်ပါအခြေအနေများအတွက် နောက်ထပ် prompt တစ်ခု ထည့်ကြပါစို့ -

> “ကြက်သွန်ဖြူနှင့် ဓာတ်မတည့်သောကြောင့် ကြက်သွန်ဖြူပါသော ဟင်းချက်နည်းများကို ဖယ်ရှားပြီး အခြားတစ်ခုဖြင့် အစားထိုးပေးပါ။ ထို့ပြင် အိမ်တွင် ကြက်သား၊ အာလူးနှင့် မုန်လာဥနီ ရှိပြီးသားဖြစ်ကြောင်း ထည့်သွင်းစဉ်းစား၍ ဟင်းချက်နည်းများအတွက် ဈေးဝယ်စာရင်း ထုတ်ပေးပါ။”

ယခု သင်ရရှိမည့် ရလဒ်အသစ်မှာ -

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

ဤသည်မှာ ကြက်သွန်ဖြူမပါသော ဟင်းချက်နည်းငါးခုဖြစ်ပြီး အိမ်တွင် ရှိပြီးသားပစ္စည်းများကို ထည့်သွင်းစဉ်းစားထားသည့် ဈေးဝယ်စာရင်းလည်း ရရှိမည်ဖြစ်သည်။

## လေ့ကျင့်ခန်း - ဟင်းချက်နည်း ထုတ်ပေးသည့် အက်ပ်တစ်ခု တည်ဆောက်ခြင်း

အခြေအနေတစ်ခုကို နမူနာပြသခဲ့ပြီးဖြစ်သောကြောင့် ယင်းအခြေအနေနှင့် ကိုက်ညီမည့် ကုဒ်ကို ရေးကြပါစို့။ ထိုသို့လုပ်ရန် အောက်ပါအဆင့်များကို လိုက်နာပါ -

1. ရှိပြီးသား _app.py_ ဖိုင်ကို အစပြုရန် အသုံးပြုပါ
1. အောက်ပါ `prompt` variable ကို ရှာပြီး ၎င်း၏ကုဒ်ကို အောက်ပါအတိုင်း ပြောင်းလဲပါ -

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ယခု ကုဒ်ကို run လျှင် အောက်ပါနှင့် ဆင်တူသော ရလဒ်ကို တွေ့ရမည် -

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > မှတ်ချက်၊ သင်၏ LLM သည် ရလဒ်တစ်မျိုးတည်းကို အမြဲထုတ်ပေးသည်မဟုတ်သောကြောင့် ပရိုဂရမ်ကို run သည့်အကြိမ်တိုင်း ရလဒ်မတူနိုင်ပါ။

   ကောင်းပါပြီ၊ မည်သို့ ပိုမိုကောင်းမွန်အောင် လုပ်နိုင်မည်ကို ကြည့်ကြပါစို့။ ထိုသို့လုပ်ရန် ပါဝင်ပစ္စည်းများနှင့် ဟင်းချက်နည်းအရေအတွက်ကို ပြင်ဆင်ပြောင်းလဲနိုင်စေရန် ကုဒ်သည် လိုက်လျောညီထွေရှိကြောင်း သေချာစေရမည်။

1. ကုဒ်ကို အောက်ပါအတိုင်း ပြောင်းလဲကြပါစို့ -

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   ကုဒ်ကို စမ်းသပ် run ကြည့်လျှင် အောက်ပါအတိုင်း ဖြစ်နိုင်သည် -

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### စစ်ထုတ်မှုနှင့် ဈေးဝယ်စာရင်း ထည့်သွင်း၍ ပိုမိုကောင်းမွန်စေခြင်း

ယခု ကျွန်ုပ်တို့တွင် ဟင်းချက်နည်းများ ထုတ်ပေးနိုင်သော အလုပ်လုပ်သည့် အက်ပ်တစ်ခု ရှိနေပြီဖြစ်ပြီး ဟင်းချက်နည်းအရေအတွက်နှင့် အသုံးပြုမည့် ပါဝင်ပစ္စည်းများ နှစ်မျိုးလုံးကို အသုံးပြုသူက ထည့်သွင်းပေးသောကြောင့် လိုက်လျောညီထွေရှိသည်။

၎င်းကို ထပ်မံတိုးတက်စေရန် အောက်ပါတို့ကို ထည့်သွင်းလိုသည် -

- **ပါဝင်ပစ္စည်းများကို စစ်ထုတ်ဖယ်ရှားခြင်း**. မကြိုက်သော သို့မဟုတ် ဓာတ်မတည့်သော ပါဝင်ပစ္စည်းများကို စစ်ထုတ်ဖယ်ရှားနိုင်စေလိုသည်။ ထိုသို့လုပ်ရန် ရှိပြီးသား prompt ကို ပြင်ဆင်ပြီး ၎င်း၏အဆုံးတွင် စစ်ထုတ်မှုအခြေအနေတစ်ခုကို အောက်ပါအတိုင်း ထည့်နိုင်သည် -

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  အထက်တွင် `{filter}` ကို prompt ၏အဆုံး၌ ထည့်ထားပြီး အသုံးပြုသူထံမှ စစ်ထုတ်မည့်တန်ဖိုးကိုလည်း ရယူထားသည်။

  ယခု ပရိုဂရမ်ကို run သည့်အခါ ထည့်သွင်းသည့် ဥပမာမှာ အောက်ပါအတိုင်း ဖြစ်နိုင်သည် -

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  မြင်ရသည့်အတိုင်း နို့ပါသော ဟင်းချက်နည်းများကို စစ်ထုတ်ဖယ်ရှားထားသည်။ သို့သော် lactose ကို မခံနိုင်ပါက ဒိန်ခဲပါသော ဟင်းချက်နည်းများကိုလည်း စစ်ထုတ်လိုနိုင်သောကြောင့် ရှင်းလင်းစွာ သတ်မှတ်ရန် လိုအပ်သည်။

- **ဈေးဝယ်စာရင်း ထုတ်ပေးခြင်း**. အိမ်တွင် ရှိပြီးသားပစ္စည်းများကို ထည့်သွင်းစဉ်းစား၍ ဈေးဝယ်စာရင်းတစ်ခု ထုတ်ပေးလိုသည်။

  ဤလုပ်ဆောင်ချက်အတွက် အရာအားလုံးကို prompt တစ်ခုတည်းဖြင့် ဖြေရှင်းရန် ကြိုးစားနိုင်သလို prompt နှစ်ခု ခွဲ၍လည်း လုပ်နိုင်သည်။ နောက်ဆုံးနည်းလမ်းကို စမ်းကြည့်ကြပါစို့။ ဤနေရာတွင် နောက်ထပ် prompt တစ်ခု ထည့်ရန် အကြံပြုထားသော်လည်း အလုပ်လုပ်စေရန် ပထမ prompt ၏ရလဒ်ကို ဒုတိယ prompt တွင် ဆက်စပ်အချက်အလက်အဖြစ် ထည့်ပေးရန် လိုအပ်သည်။

  ပထမ prompt ၏ရလဒ်ကို ဖော်ပြသည့် ကုဒ်အပိုင်းကို ရှာပြီး အောက်ပါကုဒ်ကို ၎င်းအောက်တွင် ထည့်ပါ -

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  အောက်ပါတို့ကို သတိပြုပါ -

  1. ပထမ prompt မှ ရလဒ်ကို prompt အသစ်ထဲသို့ ထည့်ခြင်းဖြင့် prompt အသစ်တစ်ခုကို တည်ဆောက်နေပါသည်။

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. တောင်းဆိုချက်အသစ်တစ်ခု ပြုလုပ်သည့်အခါ ပထမ prompt တွင် တောင်းဆိုခဲ့သော token အရေအတွက်ကိုလည်း ထည့်သွင်းစဉ်းစားပြီး ယခုတစ်ကြိမ်တွင် `max_output_tokens` ၁၂၀၀ ဖြစ်သည်။

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     ဤကုဒ်ကို စမ်းသပ်ကြည့်ပြီးနောက် ယခုအခါ အောက်ပါရလဒ်ကို ရရှိပါသည်။

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## သင့်ပြင်ဆင်မှုကို ပိုမိုကောင်းမွန်အောင်လုပ်ပါ

ယခုအချိန်အထိ ကျွန်ုပ်တို့တွင် အလုပ်လုပ်သောကုဒ်ရှိပြီဖြစ်သော်လည်း ပိုမိုကောင်းမွန်လာစေရန် ပြင်ဆင်သင့်သည့်အချက်အချို့ ရှိပါသည်။ လုပ်ဆောင်သင့်သည့်အချက်အချို့မှာ-

- **လျှို့ဝှက်အချက်အလက်များကို ကုဒ်မှ ခွဲထားပါ**, API key ကဲ့သို့သောအရာများဖြစ်သည်။ လျှို့ဝှက်အချက်အလက်များကို ကုဒ်ထဲတွင် မထားသင့်ဘဲ လုံခြုံသောနေရာတွင် သိမ်းဆည်းသင့်သည်။ လျှို့ဝှက်အချက်အလက်များကို ကုဒ်မှခွဲထားရန် ပတ်ဝန်းကျင်ကိန်းရှင်များနှင့် `python-dotenv` ဖိုင်တစ်ခုမှ ၎င်းတို့ကို ဖတ်ယူရန်ကဲ့သို့သော စာကြည့်တိုက်များကို အသုံးပြုနိုင်သည်။ ကုဒ်ထဲတွင် ၎င်းကို အောက်ပါအတိုင်း ရေးနိုင်သည်။

  1. ဖန်တီးပါ `.env` အောက်ပါအကြောင်းအရာပါသော ဖိုင်တစ်ခုကို-

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > သတိပြုရန်၊ Microsoft Foundry ရှိ Azure OpenAI အတွက် အောက်ပါပတ်ဝန်းကျင်ကိန်းရှင်များကို အစားထိုးသတ်မှတ်ရန် လိုအပ်သည်။

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     ကုဒ်ထဲတွင် ပတ်ဝန်းကျင်ကိန်းရှင်များကို အောက်ပါအတိုင်း ဖတ်ယူနိုင်သည်။

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Token အရှည်အကြောင်း**. လိုချင်သောစာသားကို ထုတ်လုပ်ရန် token မည်မျှလိုအပ်သည်ကို စဉ်းစားသင့်သည်။ Token များသည် ငွေကုန်ကျသောကြောင့် ဖြစ်နိုင်သည့်အခါတိုင်း အသုံးပြုသည့် token အရေအတွက်ကို ချွေတာသင့်သည်။ ဥပမာအားဖြင့် token နည်းနည်းသာသုံးရအောင် prompt ကို ပြန်လည်ရေးသားနိုင်ပါသလား။

  အသုံးပြုမည့် token အရေအတွက်ကို ပြောင်းလဲရန် `max_output_tokens` ပါရာမီတာကို အသုံးပြုနိုင်သည်။ ဥပမာ၊ token ၁၀၀ သုံးလိုပါက အောက်ပါအတိုင်း လုပ်ဆောင်နိုင်သည်။

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Temperature ကို စမ်းသပ်ကြည့်ခြင်း**. ယခုအချိန်အထိ မဖော်ပြရသေးသော်လည်း Temperature သည် ကျွန်ုပ်တို့၏ ပရိုဂရမ် လုပ်ဆောင်ပုံအတွက် အရေးကြီးသောအချက်ဖြစ်သည်။ Temperature တန်ဖိုး မြင့်လေလေ ရလဒ်က ကျပန်းဆန်လေလေ ဖြစ်သည်။ အပြန်အလှန်အားဖြင့် Temperature တန်ဖိုး နိမ့်လေလေ ရလဒ်က ခန့်မှန်းရလွယ်လေလေ ဖြစ်သည်။ သင့်ရလဒ်တွင် ကွဲပြားမှုရှိစေလိုသလားဆိုသည်ကို စဉ်းစားပါ။

  Temperature ကို ပြောင်းလဲရန် `temperature` ပါရာမီတာကို အသုံးပြုနိုင်သည်။ ဥပမာ၊ Temperature ကို 0.5 ထားလိုပါက အောက်ပါအတိုင်း လုပ်ဆောင်နိုင်သည်။

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > သတိပြုရန်၊ 1.0 နှင့် ပိုနီးလေလေ ရလဒ်က ပိုမိုကွဲပြားလေလေ ဖြစ်သည်။

- **Sampling သည် မော်ဒယ်နှင့် reasoning ဆက်တင်ပေါ် မူတည်သည်**. ဤဥပမာများတွင် `gpt-6-luna` reasoning ကို ပိတ်ထားသည်။ `githubmodels-*` temperature notebooks နှင့် JavaScript နမူနာများတွင် Chat Completions ကို အသုံးပြုသောကြောင့် `reasoning_effort="none"` နှင့် `max_completion_tokens` တို့ကို အစားထိုးသတ်မှတ်ထားသည်။ Temperature များကို နှိုင်းယှဉ်သည့်အခါ ထိုဆက်တင်ကို ဆက်လက်အသုံးပြုပါ။ ယခင် `gpt-5-mini` နမူနာများတွင် ဤ sampling ထိန်းချုပ်မှုများကို မပံ့ပိုးခဲ့သလို ယခင်က host လုပ်ထားသော Llama ရွေးချယ်မှုသည် ကျွန်ုပ်တို့၏ သုံးသပ်မှုကာလမတိုင်မီ ရပ်ဆိုင်းမည်ဖြစ်သည်။ Reasoning ဖွင့်ထားသော မော်ဒယ်ကို အသုံးပြုသည့်အခါ အောက်ပါတို့ကို အသုံးပြုပါ။
  - **Prompt အင်ဂျင်နီယာပညာ** - ရှင်းလင်းသောညွှန်ကြားချက်များ၊ ဥပမာများနှင့် ဖွဲ့စည်းပုံကျသော ရလဒ် (သင်ခန်းစာကို ကြည့်ပါ [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ယခင်က sampling ထိန်းချုပ်ခလုတ်များက လုပ်ဆောင်ခဲ့သည့်အလုပ်ကို လုပ်ဆောင်ပေးသည်။
  - **Reasoning ထိန်းချုပ်မှုများ** - reasoning effort ကဲ့သို့သော ပါရာမီတာများနှင့်/verbosity တို့သည် reasoning အနက်၊ latency နှင့် ကုန်ကျစရိတ်တို့အကြား အပေးအယူကို ချိန်ညှိပေးသည်။

  မော်ဒယ်မပြောင်းမီ [GPT-6 ပါရာမီတာဆိုင်ရာ လမ်းညွှန်ချက်များ](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) နှင့် [Azure ၏ reasoning ပံ့ပိုးမှု](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) တို့ကို စစ်ဆေးပါ။ Reasoning လုပ်နိုင်သော မော်ဒယ်တိုင်းသည် sampling ထိန်းချုပ်မှုများကို အလိုအလျောက် လက်ခံမည်မဟုတ်ပါ။ Token ကန့်သတ်ချက်နည်းပါးပါက reasoning token များလည်း ထိုကန့်သတ်ချက်ထဲ ပါဝင်သောကြောင့် ဤလေ့ကျင့်ခန်းတိုများတွင် မြင်သာသောရလဒ်အတွက် နေရာချန်ထားနိုင်ရန် reasoning ကို ပိတ်ထားသည်။

## တာဝန်

ဤတာဝန်အတွက် သင်တည်ဆောက်မည့်အရာကို ကိုယ်တိုင်ရွေးချယ်နိုင်သည်။

အောက်ပါတို့ကို အကြံပြုထားပါသည်။

- Recipe generator အက်ပ်ကို ထပ်မံပြင်ဆင်ပြီး ပိုကောင်းအောင်လုပ်ပါ။ Temperature တန်ဖိုးများနှင့် prompt များကို စမ်းသပ်ကြည့်ပြီး ဘာတွေဖန်တီးနိုင်မလဲ ကြည့်ပါ။
- “စာလေ့လာဖော်” တစ်ခု တည်ဆောက်ပါ။ ဤအက်ပ်သည် ဥပမာ Python ကဲ့သို့သော အကြောင်းအရာတစ်ခုနှင့်ပတ်သက်သည့် မေးခွန်းများကို ဖြေဆိုနိုင်ရမည်။ “Python ထဲက အကြောင်းအရာတစ်ခုက ဘာလဲ။” ကဲ့သို့သော prompt များ၊ သို့မဟုတ် အကြောင်းအရာတစ်ခုအတွက် ကုဒ်ပြပေးရန် တောင်းဆိုသည့် prompt များ ထည့်နိုင်သည်။
- သမိုင်း bot တစ်ခုဖန်တီးပြီး သမိုင်းကို အသက်ဝင်လာစေပါ။ Bot ကို သမိုင်းဝင်ပုဂ္ဂိုလ်တစ်ဦးအဖြစ် သရုပ်ဆောင်ရန် ညွှန်ကြားပြီး ၎င်း၏ဘဝနှင့် ခေတ်ကာလအကြောင်း မေးခွန်းများမေးပါ။

## အဖြေ

### စာလေ့လာဖော်

အောက်တွင် စတင်အသုံးပြုနိုင်သော prompt တစ်ခုရှိသည်။ ၎င်းကို သင်မည်သို့အသုံးပြုပြီး မိမိစိတ်ကြိုက် ပြင်ဆင်နိုင်သည်ကို ကြည့်ပါ။

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### သမိုင်း bot

အောက်ပါ prompt များကို အသုံးပြုနိုင်သည်။

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## အသိပညာ စစ်ဆေးခြင်း

Temperature သဘောတရားက ဘာလုပ်ဆောင်သလဲ။

1. ရလဒ် မည်မျှကျပန်းဆန်သည်ကို ထိန်းချုပ်သည်။
1. တုံ့ပြန်ချက် မည်မျှရှည်မည်ကို ထိန်းချုပ်သည်။
1. အသုံးပြုမည့် token အရေအတွက်ကို ထိန်းချုပ်သည်။

## 🚀 စိန်ခေါ်မှု

တာဝန်ကို လုပ်ဆောင်သည့်အခါ Temperature ကို အမျိုးမျိုးပြောင်းကြည့်ပါ။ 0၊ 0.5 နှင့် 1 ဟု သတ်မှတ်ကြည့်ပါ။ 0 သည် ကွဲပြားမှုအနည်းဆုံးဖြစ်ပြီး 1 သည် အများဆုံးဖြစ်သည်ကို သတိရပါ။ သင့်အက်ပ်အတွက် မည်သည့်တန်ဖိုးက အသင့်တော်ဆုံးလဲ။

## ကောင်းမွန်စွာ လုပ်ဆောင်နိုင်ခဲ့သည်! သင်ယူမှုကို ဆက်လက်လုပ်ဆောင်ပါ

ဤသင်ခန်းစာကို ပြီးဆုံးပြီးနောက် ကျွန်ုပ်တို့၏ [Generative AI သင်ယူမှုစုစည်းမှု](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) သို့ သွားရောက်ပြီး Generative AI အသိပညာကို ဆက်လက်မြှင့်တင်ပါ။!

သင်ခန်းစာ ၇ သို့ သွားပါ။ ထိုသင်ခန်းစာတွင် [chat အက်ပ်များ တည်ဆောက်ပုံကို လေ့လာပါမည်](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->