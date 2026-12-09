# စာသားထုတ်လုပ်သည့် အက်ပ်များ တည်ဆောက်ခြင်း

[![စာသားထုတ်လုပ်သည့် အက်ပ်များ တည်ဆောက်ခြင်း](../../../translated_images/my/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ဤသင်ခန်းစာ၏ ဗီဒီယိုကို ကြည့်ရန် အပေါ်ရှိပုံကို နှိပ်ပါ)_

ဤသင်ရိုးမှတစ်ဆင့် ယခုအချိန်အထိ prompt များနှင့် “prompt engineering” ဟုခေါ်သော နယ်ပယ်တစ်ခုလုံးကဲ့သို့သော အဓိကသဘောတရားများကို သင်တွေ့မြင်ခဲ့ပြီးဖြစ်သည်။ ChatGPT၊ Office 365၊ Microsoft Power Platform နှင့် အခြားကိရိယာများစွာတွင် တစ်စုံတစ်ရာလုပ်ဆောင်ရန် prompt များကို အသုံးပြုနိုင်သည်။

အက်ပ်တစ်ခုတွင် ထိုကဲ့သို့သော အတွေ့အကြုံကို ထည့်သွင်းရန် prompt များ၊ completion များကဲ့သို့သော သဘောတရားများကို နားလည်ပြီး အသုံးပြုမည့် library ကို ရွေးချယ်ရန် လိုအပ်သည်။ ဤအခန်းတွင် သင်လေ့လာရမည့်အရာများမှာ ထိုအချက်များပင်ဖြစ်သည်။

## မိတ်ဆက်

ဤအခန်းတွင် သင်သည်-

- openai library နှင့် ၎င်း၏ အဓိကသဘောတရားများအကြောင်း လေ့လာမည်။
- openai ကို အသုံးပြု၍ စာသားထုတ်လုပ်သည့် အက်ပ်တစ်ခု တည်ဆောက်မည်။
- စာသားထုတ်လုပ်သည့် အက်ပ်တစ်ခု တည်ဆောက်ရန် prompt၊ temperature နှင့် tokens ကဲ့သို့သော သဘောတရားများကို မည်သို့အသုံးပြုရမည်ကို နားလည်မည်။

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာအပြီးတွင် သင်သည်-

- စာသားထုတ်လုပ်သည့် အက်ပ်ဆိုသည်မှာ အဘယ်နည်းကို ရှင်းပြနိုင်မည်။
- openai ကို အသုံးပြု၍ စာသားထုတ်လုပ်သည့် အက်ပ်တစ်ခု တည်ဆောက်နိုင်မည်။
- ရလဒ်အမျိုးမျိုးရရှိရန် အက်ပ်တွင် အသုံးပြုမည့် tokens အရေအတွက်ကို ချိန်ညှိနိုင်ပြီး temperature ကိုလည်း ပြောင်းလဲနိုင်မည်။

## စာသားထုတ်လုပ်သည့် အက်ပ်ဆိုသည်မှာ အဘယ်နည်း။

ပုံမှန်အားဖြင့် အက်ပ်တစ်ခု တည်ဆောက်သောအခါ အောက်ပါကဲ့သို့သော အင်တာဖေ့စ်တစ်မျိုးမျိုး ပါဝင်တတ်သည်-

- Command အခြေပြု။ Console အက်ပ်များသည် command တစ်ခု ရိုက်ထည့်လိုက်သည့်အခါ လုပ်ဆောင်ချက်တစ်ခုကို လုပ်ဆောင်ပေးသော ပုံမှန်အက်ပ်များဖြစ်သည်။ ဥပမာ၊ `git` သည် command အခြေပြု အက်ပ်တစ်ခုဖြစ်သည်။
- အသုံးပြုသူအင်တာဖေ့စ် (UI)။ အချို့အက်ပ်များတွင် ဂရပ်ဖစ်အသုံးပြုသူအင်တာဖေ့စ်များ (GUIs) ပါဝင်ပြီး ခလုတ်များကို နှိပ်ခြင်း၊ စာသားထည့်ခြင်း၊ ရွေးချယ်စရာများ ရွေးခြင်းနှင့် အခြားအရာများကို လုပ်ဆောင်နိုင်သည်။

### Console နှင့် UI အက်ပ်များတွင် ကန့်သတ်ချက်များရှိသည်

Command တစ်ခု ရိုက်ထည့်ရသော command အခြေပြု အက်ပ်နှင့် နှိုင်းယှဉ်ကြည့်ပါ-

- **လုပ်ဆောင်နိုင်မှု ကန့်သတ်ထားသည်**. မည်သည့် command ကိုမဆို ရိုက်ထည့်၍မရဘဲ အက်ပ်က ပံ့ပိုးထားသော command များကိုသာ ရိုက်ထည့်နိုင်သည်။
- **ဘာသာစကား သတ်မှတ်ထားသည်**. အချို့အက်ပ်များသည် ဘာသာစကားများစွာကို ပံ့ပိုးသော်လည်း ပုံမှန်အားဖြင့် အက်ပ်ကို ဘာသာစကားတစ်ခုအတွက်သာ တည်ဆောက်ထားသည်။ နောက်ထပ်ဘာသာစကားများကို ပံ့ပိုးအောင် ထည့်နိုင်သော်လည်း ထိုသို့ဖြစ်သည်။

### စာသားထုတ်လုပ်သည့် အက်ပ်များ၏ အကျိုးကျေးဇူးများ

ဒါဆို စာသားထုတ်လုပ်သည့် အက်ပ်တစ်ခုက ဘာကွာခြားသလဲ။

စာသားထုတ်လုပ်သည့် အက်ပ်တစ်ခုတွင် ပိုမိုလွတ်လပ်စွာ အသုံးပြုနိုင်ပြီး command အစုတစ်ခု သို့မဟုတ် ထည့်သွင်းအသုံးပြုရမည့် ဘာသာစကားတစ်ခုအတွက် ကန့်သတ်မထားပါ။ ယင်းအစား အက်ပ်နှင့် အပြန်အလှန်ဆက်သွယ်ရန် သဘာဝဘာသာစကားကို အသုံးပြုနိုင်သည်။ နောက်ထပ်အကျိုးကျေးဇူးတစ်ခုမှာ အချက်အလက်အမြောက်အမြားဖြင့် လေ့ကျင့်ထားသော ဒေတာရင်းမြစ်တစ်ခုနှင့် အပြန်အလှန်ဆက်သွယ်နေခြင်းဖြစ်သည်။ ရိုးရာအက်ပ်တစ်ခုမှာမူ ဒေတာဘေ့စ်ထဲရှိ အချက်အလက်များကြောင့် ကန့်သတ်မှုရှိနိုင်သည်။

### စာသားထုတ်လုပ်သည့် အက်ပ်ဖြင့် ဘာတွေတည်ဆောက်နိုင်သလဲ။

တည်ဆောက်နိုင်သည့်အရာများစွာရှိသည်။ ဥပမာ-

- **ချက်ဘော့**. သင့်ကုမ္ပဏီနှင့် ၎င်း၏ထုတ်ကုန်များကဲ့သို့သော အကြောင်းအရာများအကြောင်း မေးခွန်းများကို ဖြေဆိုပေးသည့် ချက်ဘော့တစ်ခုသည် အသုံးဝင်နိုင်သည်။
- **အကူအညီပေးသည့်ကိရိယာ**. LLM များသည် စာသားအကျဉ်းချုပ်ခြင်း၊ စာသားထဲမှ အသိအမြင်များ ရယူခြင်း၊ ကိုယ်ရေးရာဇဝင်ကဲ့သို့သော စာသားများ ထုတ်လုပ်ခြင်းတို့တွင် အလွန်ကောင်းမွန်သည်။
- **ကုဒ်ရေးသားမှု အကူအညီပေးသည့်ကိရိယာ**. အသုံးပြုမည့် language model ပေါ်မူတည်၍ ကုဒ်ရေးသားရာတွင် ကူညီပေးမည့် ကုဒ်ရေးသားမှု အကူအညီပေးသည့်ကိရိယာတစ်ခုကို တည်ဆောက်နိုင်သည်။ ဥပမာ၊ ကုဒ်ရေးသားရာတွင် အကူအညီရရန် GitHub Copilot ကဲ့သို့သော ထုတ်ကုန်တစ်ခုအပြင် ChatGPT ကိုလည်း အသုံးပြုနိုင်သည်။

## ဘယ်လိုစတင်ရမလဲ။

LLM နှင့် ချိတ်ဆက်ရန် နည်းလမ်းတစ်ခုကို ရှာဖွေရမည်ဖြစ်ပြီး ပုံမှန်အားဖြင့် အောက်ပါနည်းလမ်းနှစ်မျိုးထဲမှ တစ်ခုကို အသုံးပြုရသည်-

- API ကို အသုံးပြုပါ။ ဤနည်းတွင် prompt ပါဝင်သည့် web request များကို တည်ဆောက်ပြီး ထုတ်လုပ်ပေးသော စာသားကို ပြန်လည်ရယူသည်။
- Library ကို အသုံးပြုပါ။ Library များသည် API ခေါ်ဆိုမှုများကို စုစည်းပေးပြီး အသုံးပြုရ ပိုမိုလွယ်ကူစေသည်။

## Library များ/SDK များ

LLM များနှင့် အလုပ်လုပ်ရန် လူသိများသော library အချို့မှာ-

- **openai**, ဤ library သည် သင့် model နှင့် အလွယ်တကူ ချိတ်ဆက်ကာ prompt များ ပေးပို့နိုင်စေသည်။

ထို့နောက် ပိုမိုမြင့်မားသောအဆင့်တွင် လုပ်ဆောင်ပေးသည့် library များလည်း ရှိသည်၊ ဥပမာ-

- **Langchain**. Langchain သည် လူသိများပြီး Python ကို ပံ့ပိုးသည်။
- **Semantic Kernel**. Semantic Kernel သည် C#, Python နှင့် Java ဘာသာစကားများကို ပံ့ပိုးပေးသော Microsoft ၏ library တစ်ခုဖြစ်သည်။

## openai ကို အသုံးပြုသည့် ပထမဆုံးအက်ပ်

ပထမဆုံးအက်ပ်ကို မည်သို့တည်ဆောက်နိုင်သည်၊ မည်သည့် library များ လိုအပ်သည်၊ မည်မျှလိုအပ်သည် စသည်တို့ကို ကြည့်ကြပါစို့။

### openai ကို ထည့်သွင်းပါ

OpenAI သို့မဟုတ် Azure OpenAI နှင့် အပြန်အလှန်ဆက်သွယ်ရန် library များစွာရှိသည်။ C#, Python၊ JavaScript၊ Java နှင့် အခြားဘာသာစကားများစွာကိုလည်း အသုံးပြုနိုင်သည်။ ကျွန်ုပ်တို့သည် `openai` Python library ကို အသုံးပြုရန် ရွေးချယ်ထားသောကြောင့် ၎င်းကို ထည့်သွင်းရန် `pip` ကို အသုံးပြုပါမည်။

```bash
pip install openai
```

### ရင်းမြစ်တစ်ခု ဖန်တီးပါ

အောက်ပါအဆင့်များကို လုပ်ဆောင်ရန် လိုအပ်သည်-

- Azure အကောင့်တစ်ခု ဖန်တီးပါ [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI ကို အသုံးပြုခွင့်ရယူပါ။ သွားရန် [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ပြီး အသုံးပြုခွင့် တောင်းဆိုပါ။

  > [!NOTE]
  > ဤစာကို ရေးသားချိန်တွင် Azure OpenAI ကို အသုံးပြုခွင့်ရရန် လျှောက်ထားရမည်ဖြစ်သည်။

- Python ကို ထည့်သွင်းပါ <https://www.python.org/>
- Azure OpenAI Service ရင်းမြစ်တစ်ခု ဖန်တီးထားပါ။ ဖန်တီးပုံအတွက် ဤလမ်းညွှန်ကို ကြည့်ပါ- [ရင်းမြစ်တစ်ခု ဖန်တီးရန်](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API key နှင့် endpoint ကို ရှာပါ

ဤအချိန်တွင် မည်သည့် API key ကို အသုံးပြုရမည်ကို သင့် `openai` library ကို ပြောပြရန် လိုသည်။ API key ကို ရှာရန် Azure OpenAI ရင်းမြစ်ရှိ “Keys and Endpoint” ကဏ္ဍသို့ သွားပြီး “Key 1” တန်ဖိုးကို ကူးယူပါ။

![Azure Portal ရှိ Keys and Endpoint ရင်းမြစ်စာမျက်နှာ](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ဤအချက်အလက်များကို ကူးယူပြီးပြီဆိုလျှင် ၎င်းကို အသုံးပြုရန် library များကို ညွှန်ကြားကြပါစို့။

> [!NOTE]
> သင့် API key ကို ကုဒ်နှင့် သီးခြားခွဲထားခြင်းက ပိုကောင်းသည်။ ပတ်ဝန်းကျင် variable များကို အသုံးပြုခြင်းဖြင့် ထိုသို့လုပ်နိုင်သည်။
>
> - ပတ်ဝန်းကျင် variable `OPENAI_API_KEY` ကို သင့် API key အဖြစ် သတ်မှတ်ပါ။
>   `export OPENAI_API_KEY='sk-...'`

### Azure အတွက် configuration ကို သတ်မှတ်ပါ

Azure OpenAI ကို အသုံးပြုနေပါက (ယခု Microsoft Foundry ၏ အစိတ်အပိုင်းဖြစ်သော), configuration ကို အောက်ပါအတိုင်း သတ်မှတ်ပါ။ ကျွန်ုပ်တို့သည် `OpenAI` Azure OpenAI `/openai/v1/` endpoint ကို ညွှန်ပြထားသော ပုံမှန် client ကို အသုံးပြုသည်။ ၎င်းသည် Responses API နှင့် အလုပ်လုပ်ပြီး `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

အထက်တွင် အောက်ပါအရာများကို သတ်မှတ်ထားသည်-

- `api_key`, ဤသည်မှာ Azure Portal သို့မဟုတ် Microsoft Foundry portal တွင် တွေ့ရသော သင့် API key ဖြစ်သည်။
- `base_url`, ဤသည်မှာ သင့် Foundry ရင်းမြစ် endpoint ဖြစ်ပြီး `/openai/v1/` ကို ပေါင်းထည့်ထားသည်။ တည်ငြိမ်သော v1 endpoint သည် OpenAI နှင့် Azure OpenAI နှစ်မျိုးစလုံးတွင် `api_version` စီမံခန့်ခွဲမှုမလိုဘဲ အလုပ်လုပ်သည်။

> [!NOTE] > `os.environ` သည် ပတ်ဝန်းကျင် variable များကို ဖတ်ရှုသည်။ ၎င်းကို အသုံးပြု၍ `AZURE_OPENAI_API_KEY` နှင့် `AZURE_OPENAI_ENDPOINT`ကဲ့သို့သော ပတ်ဝန်းကျင် variable များကို ဖတ်နိုင်သည်။ ဤပတ်ဝန်းကျင် variable များကို သင်၏ terminal တွင် သို့မဟုတ် `dotenv`.

## ကဲ့သို့သော library ကို အသုံးပြု၍ သတ်မှတ်ပါ။

စာသားထုတ်လုပ်ရန် `responses.create` နည်းလမ်းမှာ

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

method မှတစ်ဆင့် Responses API ကို အသုံးပြုရန်ဖြစ်သည်။ ဥပမာတစ်ခုမှာ- `response.output_text`.

### အထက်ပါကုဒ်တွင် အသုံးပြုလိုသော model နှင့် prompt ကို ပေးပို့ကာ response တစ်ခု ဖန်တီးထားသည်။ ထို့နောက် ထုတ်လုပ်ထားသော စာသားကို

မှတစ်ဆင့် ပရင့်ထုတ်သည်။ `input` အလှည့်များစွာပါဝင်သော စကားပြောဆိုမှုများ

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Responses API သည် တစ်ကြိမ်တည်း စာသားထုတ်လုပ်ခြင်းနှင့် အလှည့်များစွာပါဝင်သော chatbot များ နှစ်မျိုးစလုံးအတွက် သင့်လျော်သည်။ စကားဝိုင်းတစ်ခု တည်ဆောက်ရန်

## ထဲတွင် မက်ဆေ့ချ်စာရင်းတစ်ခုကို ပေးပို့ရသည်-

ဤလုပ်ဆောင်ချက်အကြောင်းကို လာမည့်အခန်းတွင် ထပ်မံလေ့လာမည်။

1. လက်တွေ့လေ့ကျင့်ခန်း - သင်၏ ပထမဆုံးစာသားထုတ်လုပ်သည့် အက်ပ်

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > openai ကို စနစ်ထည့်သွင်းခြင်းနှင့် ပြင်ဆင်သတ်မှတ်ခြင်းကို လေ့လာပြီးပြီဖြစ်သောကြောင့် ယခု သင်၏ ပထမဆုံးစာသားထုတ်လုပ်သည့် အက်ပ်ကို တည်ဆောက်ရန် အချိန်ရောက်ပါပြီ။ အက်ပ်တည်ဆောက်ရန် အောက်ပါအဆင့်များကို လိုက်နာပါ- `venv\Scripts\activate` Virtual environment တစ်ခု ဖန်တီးပြီး openai ကို ထည့်သွင်းပါ- `source venv/bin/activate`.

   > [!NOTE]
   > Windows အသုံးပြုပါက [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) အစား ၎င်းကို ရိုက်ထည့်ပါ။ `Open AI` Azure OpenAI key ကို ရှာရန် `Open AI resource` သို့ သွားပြီး `Keys and Endpoint` ကို ရှာကာ `Key 1` ကို ရွေးပါ၊ ထို့နောက်

1. ကို ရွေးပြီး _တန်ဖိုးကို ကူးယူပါ။_ ဖိုင်တစ်ခု ဖန်တီးပြီး အောက်ပါကုဒ်ကို ထည့်ပါ-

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
   > ပုံမှန် OpenAI (Azure မဟုတ်သော)ကို အသုံးပြုပါက `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ကို အသုံးမပြုဘဲ `base_url`) ကဲ့သို့သော model အမည်တစ်ခုကို ပေးပို့ပါ။ `gpt-5-mini` deployment အမည်အစား

   အောက်ပါကဲ့သို့သော ရလဒ်ကို မြင်ရမည်။

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## မတူညီသော အလုပ်များအတွက် မတူညီသော prompt အမျိုးအစားများ

ယခုအခါ prompt ကို အသုံးပြု၍ စာသားထုတ်လုပ်ပုံကို မြင်တွေ့ခဲ့ပြီးဖြစ်သည်။ မတူညီသော စာသားအမျိုးအစားများ ထုတ်လုပ်ရန် ပြင်ဆင်မွမ်းမံနိုင်သည့် ပရိုဂရမ်တစ်ခုလည်း အလုပ်လုပ်နေပြီဖြစ်သည်။

Prompt များကို အလုပ်အမျိုးမျိုးအတွက် အသုံးပြုနိုင်သည်။ ဥပမာ-

- **စာသားအမျိုးအစားတစ်ခု ထုတ်လုပ်ခြင်း**. ဥပမာ ကဗျာတစ်ပုဒ်၊ ဉာဏ်စမ်းပဟေဠိအတွက် မေးခွန်းများ စသည်တို့ကို ထုတ်လုပ်နိုင်သည်။
- **အချက်အလက်များ ရှာဖွေခြင်း**. အောက်ပါဥပမာကဲ့သို့ အချက်အလက်များကို ရှာဖွေရန် prompt များကို အသုံးပြုနိုင်သည်- “web development တွင် CORS ဆိုသည်မှာ ဘာကိုဆိုလိုသလဲ။”
- **ကုဒ်ထုတ်လုပ်ခြင်း**. အီးမေးလ်များကို စစ်ဆေးအတည်ပြုရန် အသုံးပြုသည့် regular expression တစ်ခု တည်ဆောက်ခြင်းကဲ့သို့သော ကုဒ်ကို prompt များဖြင့် ထုတ်လုပ်နိုင်သည်။ Web app ကဲ့သို့သော ပရိုဂရမ်တစ်ခုလုံးကိုပင် ထုတ်လုပ်နိုင်သည်။

## ပိုမိုလက်တွေ့ကျသော အသုံးပြုမှုဥပမာ - ဟင်းချက်နည်းထုတ်ပေးသည့်ကိရိယာ

သင့်အိမ်တွင် ပါဝင်ပစ္စည်းများရှိပြီး တစ်ခုခုချက်ပြုတ်လိုသည်ဟု စိတ်ကူးကြည့်ပါ။ ထိုသို့ချက်ပြုတ်ရန် ဟင်းချက်နည်းတစ်ခု လိုအပ်သည်။ ဟင်းချက်နည်းများ ရှာဖွေရန် ရှာဖွေရေးအင်ဂျင်ကို သုံးနိုင်သကဲ့သို့ LLM တစ်ခုကိုလည်း အသုံးပြုနိုင်သည်။

အောက်ပါကဲ့သို့သော prompt တစ်ခု ရေးနိုင်သည်-

> “အောက်ပါပါဝင်ပစ္စည်းများဖြင့် ပြုလုပ်နိုင်သော ဟင်းလျာအတွက် ဟင်းချက်နည်း ၅ မျိုး ပြပါ- ကြက်သား၊ အာလူးနှင့် မုန်လာဥနီ။ ဟင်းချက်နည်းတစ်ခုစီအတွက် အသုံးပြုသည့် ပါဝင်ပစ္စည်းအားလုံးကို စာရင်းပြုစုပါ”

အထက်ပါ prompt ကို အသုံးပြုလျှင် အောက်ပါကဲ့သို့သော အဖြေတစ်ခု ရရှိနိုင်သည်-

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

ဤရလဒ်က ကောင်းပါတယ်၊ ဘာချက်စားရမည်ကို သိပြီ။ ဤအချိန်တွင် အသုံးဝင်နိုင်သော တိုးတက်မှုများမှာ-

- မကြိုက်သော သို့မဟုတ် ဓာတ်မတည့်သော ပါဝင်ပစ္စည်းများကို ဖယ်ထုတ်ခြင်း။
- ပါဝင်ပစ္စည်းအားလုံး အိမ်တွင်မရှိပါက ဈေးဝယ်စာရင်းတစ်ခု ပြုလုပ်ပေးခြင်း။

အထက်ပါအခြေအနေများအတွက် နောက်ထပ် prompt တစ်ခု ထည့်ကြပါစို့-

> “ကြက်သွန်ဖြူနှင့် ဓာတ်မတည့်သောကြောင့် ကြက်သွန်ဖြူပါဝင်သည့် ဟင်းချက်နည်းများကို ဖယ်ရှားပြီး အခြားတစ်ခုခုဖြင့် အစားထိုးပေးပါ။ ထို့အပြင် အိမ်တွင် ကြက်သား၊ အာလူးနှင့် မုန်လာဥနီ ရှိပြီးသားဖြစ်သည်ကို ထည့်သွင်းစဉ်းစားကာ ဟင်းချက်နည်းများအတွက် ဈေးဝယ်စာရင်းတစ်ခု ပြုလုပ်ပေးပါ။”

ယခုအခါ အောက်ပါအတိုင်း ရလဒ်အသစ်တစ်ခု ရရှိပြီဖြစ်သည်-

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

ဤသည်မှာ သင့်ဟင်းချက်နည်းငါးမျိုးဖြစ်ပြီး ကြက်သွန်ဖြူမပါဝင်ပါ။ အိမ်တွင် ရှိပြီးသားပစ္စည်းများကို ထည့်သွင်းစဉ်းစားထားသည့် ဈေးဝယ်စာရင်းလည်း ရရှိပါသည်။

## လက်တွေ့လေ့ကျင့်ခန်း - ဟင်းချက်နည်းထုတ်ပေးသည့်ကိရိယာ တည်ဆောက်ခြင်း

အခြေအနေတစ်ခုကို စမ်းသပ်ကြည့်ပြီးပြီဖြစ်သောကြောင့် ပြသထားသည့်အခြေအနေနှင့် ကိုက်ညီသော ကုဒ်ကို ရေးကြပါစို့။ ထိုသို့လုပ်ရန် အောက်ပါအဆင့်များကို လိုက်နာပါ-

1. ရှိပြီးသား _ဖိုင်ကို_ အစပြုရန်အတွက် အသုံးပြုပါ
1. ကို ရှာပါ `prompt` variable ကို ရှာပြီး ၎င်း၏ကုဒ်ကို အောက်ပါအတိုင်း ပြောင်းပါ-

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ယခု ကုဒ်ကို လုပ်ဆောင်ပါက အောက်ပါကဲ့သို့သော ရလဒ်ကို မြင်ရမည်-

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > သတိပြုရန်၊ သင့် LLM သည် အဆုံးအဖြတ်မရနိုင်သောကြောင့် ပရိုဂရမ်ကို လုပ်ဆောင်တိုင်း ရလဒ်ကွဲပြားနိုင်သည်။

   ကောင်းပါပြီ၊ အရာများကို မည်သို့တိုးတက်အောင်လုပ်နိုင်သည်ကို ကြည့်ကြပါစို့။ ကုဒ်ကို ပြောင်းလွယ်ပြင်လွယ်ဖြစ်စေပြီး ပါဝင်ပစ္စည်းများနှင့် ဟင်းချက်နည်းအရေအတွက်ကို ပြင်ဆင်ပြောင်းလဲနိုင်စေရန် လုပ်ဆောင်လိုသည်။

1. ကုဒ်ကို အောက်ပါအတိုင်း ပြောင်းကြပါစို့-

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   ကုဒ်ကို စမ်းသပ်လုပ်ဆောင်လိုက်လျှင် အောက်ပါကဲ့သို့ ရလဒ်ရနိုင်သည်-

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### စစ်ထုတ်မှုနှင့် ဈေးဝယ်စာရင်း ထည့်သွင်း၍ တိုးတက်အောင်လုပ်ခြင်း

ယခုအခါ အသုံးပြုသူက ဟင်းချက်နည်းအရေအတွက်နှင့် အသုံးပြုမည့် ပါဝင်ပစ္စည်းများကို ထည့်သွင်းပေးနိုင်သည့်အတွက် ပြောင်းလွယ်ပြင်လွယ်ရှိပြီး ဟင်းချက်နည်းများ ထုတ်ပေးနိုင်သော အလုပ်လုပ်သည့် အက်ပ်တစ်ခု ရရှိပြီဖြစ်သည်။

ပိုမိုတိုးတက်ကောင်းမွန်စေရန် အောက်ပါအရာများကို ထည့်သွင်းလိုသည်-

- **ပါဝင်ပစ္စည်းများကို စစ်ထုတ်ခြင်း**. မကြိုက်သော သို့မဟုတ် ဓာတ်မတည့်သော ပါဝင်ပစ္စည်းများကို စစ်ထုတ်နိုင်လိုသည်။ ဤပြောင်းလဲမှုကို လုပ်ဆောင်ရန် ရှိပြီးသား prompt ကို ပြင်ဆင်ပြီး အဆုံးတွင် စစ်ထုတ်မှုအခြေအနေတစ်ခုကို အောက်ပါအတိုင်း ထည့်နိုင်သည်-

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  အထက်တွင် `{filter}` ကို prompt ၏ အဆုံးတွင် ထည့်ထားပြီး စစ်ထုတ်မည့်တန်ဖိုးကိုလည်း အသုံးပြုသူထံမှ ရယူထားသည်။

  ပရိုဂရမ်ကို လုပ်ဆောင်သည့်အခါ ထည့်သွင်းနိုင်သည့် ဥပမာတစ်ခုမှာ အောက်ပါအတိုင်းဖြစ်သည်-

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

  မြင်ရသည့်အတိုင်း နို့ပါဝင်သည့် ဟင်းချက်နည်းအားလုံးကို စစ်ထုတ်ဖယ်ရှားထားသည်။ သို့သော် lactose ကို ချေဖျက်နိုင်စွမ်းမရှိပါက ဒိန်ခဲပါဝင်သည့် ဟင်းချက်နည်းများကိုလည်း စစ်ထုတ်လိုပေမည်။ ထို့ကြောင့် တိတိကျကျ ဖော်ပြရန် လိုအပ်သည်။

- **ဈေးဝယ်စာရင်း ပြုလုပ်ခြင်း**. အိမ်တွင် ရှိပြီးသားပစ္စည်းများကို ထည့်သွင်းစဉ်းစားကာ ဈေးဝယ်စာရင်းတစ်ခု ပြုလုပ်လိုသည်။

  ဤလုပ်ဆောင်ချက်အတွက် အရာအားလုံးကို prompt တစ်ခုတည်းဖြင့် ဖြေရှင်းရန် ကြိုးစားနိုင်သကဲ့သို့ prompt နှစ်ခုအဖြစ် ခွဲနိုင်သည်။ ဒုတိယနည်းလမ်းကို စမ်းကြည့်ကြပါစို့။ ဤနေရာတွင် နောက်ထပ် prompt တစ်ခု ထည့်ရန် အကြံပြုထားသော်လည်း ထိုနည်းလမ်း အလုပ်လုပ်စေရန် ပထမ prompt ၏ ရလဒ်ကို ဒုတိယ prompt အတွက် context အဖြစ် ထည့်ပေးရန် လိုအပ်သည်။

  ပထမ prompt မှ ရလဒ်ကို ပရင့်ထုတ်သည့် ကုဒ်အပိုင်းကို ရှာပြီး အောက်ပါကုဒ်ကို ထိုအောက်တွင် ထည့်ပါ-

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  အောက်ပါအချက်များကို သတိပြုပါ-

  1. ပထမ prompt မှ ရလဒ်ကို prompt အသစ်တွင် ထည့်သွင်းခြင်းဖြင့် prompt အသစ်တစ်ခုကို တည်ဆောက်ထားသည်-

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. တောင်းဆိုချက်အသစ်တစ်ခု ပြုလုပ်ရာတွင် ပထမ prompt အတွက် တောင်းဆိုထားသည့် tokens အရေအတွက်ကိုလည်း ထည့်သွင်းစဉ်းစားသည်။ ထို့ကြောင့် ယခုအခါ `max_output_tokens` သည် 1200 ဖြစ်သည်။

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     ဤကုဒ်ကို စမ်းသပ်လုပ်ဆောင်ကြည့်လျှင် ယခုအခါ အောက်ပါရလဒ်ကို ရရှိမည်-

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## သင်၏ စနစ်ထည့်သွင်းမှုကို တိုးတက်အောင်လုပ်ပါ

ယခုအထိ ကျွန်ုပ်တို့တွင် အလုပ်လုပ်နိုင်သော code ရှိပြီးဖြစ်သော်လည်း ပိုမိုကောင်းမွန်လာစေရန် ပြင်ဆင်သင့်သည့်အချက်အချို့ ရှိပါသည်။ လုပ်ဆောင်သင့်သည်များမှာ-

- **လျှို့ဝှက်အချက်အလက်များကို code မှ ခွဲထားပါ**, ဥပမာ API key ဖြစ်သည်။ လျှို့ဝှက်အချက်အလက်များကို code ထဲတွင် မထားသင့်ဘဲ လုံခြုံသောနေရာတွင် သိမ်းဆည်းသင့်သည်။ ၎င်းတို့ကို code မှ ခွဲထားရန် environment variable များနှင့် `python-dotenv` ကဲ့သို့သော library များကို အသုံးပြုပြီး ဖိုင်တစ်ခုမှ ဖတ်ယူနိုင်သည်။ code တွင် အောက်ပါအတိုင်း ရေးနိုင်သည်-

  1. အောက်ပါအကြောင်းအရာပါဝင်သည့် `.env` ဖိုင်တစ်ခု ဖန်တီးပါ-

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > မှတ်ချက်။ Microsoft Foundry ရှိ Azure OpenAI အတွက်မူ အောက်ပါ environment variable များကို သတ်မှတ်ရန် လိုအပ်သည်-

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     code တွင် environment variable များကို အောက်ပါအတိုင်း ဖတ်ယူနိုင်သည်-

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Token အရေအတွက်အကြောင်း**. ကျွန်ုပ်တို့လိုချင်သော စာသားကို ထုတ်လုပ်ရန် token မည်မျှလိုအပ်သည်ကို စဉ်းစားသင့်သည်။ Token များအတွက် ကုန်ကျစရိတ်ရှိသဖြင့် ဖြစ်နိုင်သမျှ အသုံးပြုသည့် token အရေအတွက်ကို ချွေတာသင့်သည်။ ဥပမာ token နည်းနည်းဖြင့် အသုံးပြုနိုင်ရန် prompt ကို စကားလုံးပြောင်းရေးနိုင်မလား။

  အသုံးပြုမည့် token အရေအတွက်ကို ပြောင်းရန် `max_output_tokens` parameter ကို အသုံးပြုနိုင်သည်။ ဥပမာ token 100 အသုံးပြုလိုပါက အောက်ပါအတိုင်း လုပ်နိုင်သည်-

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Temperature ကို စမ်းသပ်ခြင်း**. Temperature ကို ယခုအထိ မဖော်ပြခဲ့သော်လည်း ၎င်းသည် ပရိုဂရမ်၏ လုပ်ဆောင်ပုံအတွက် အရေးပါသော အချက်ဖြစ်သည်။ Temperature တန်ဖိုး ပိုမြင့်လေ ရလဒ်သည် ကျပန်းဆန်လေ ဖြစ်သည်။ ဆန့်ကျင်ဘက်အားဖြင့် တန်ဖိုး ပိုနိမ့်လေ ရလဒ်ကို ပိုမိုခန့်မှန်းနိုင်လေ ဖြစ်သည်။ သင့်ရလဒ်တွင် ကွဲပြားမှု ရှိစေလိုခြင်း ရှိ၊ မရှိ စဉ်းစားပါ။

  Temperature ကို ပြောင်းရန် `temperature` parameter ကို အသုံးပြုနိုင်သည်။ ဥပမာ temperature ကို 0.5 အသုံးပြုလိုပါက အောက်ပါအတိုင်း လုပ်နိုင်သည်-

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > မှတ်ချက်။ 1.0 နှင့် ပိုနီးလေ ရလဒ်များ ပိုမိုကွဲပြားလေ ဖြစ်သည်။

- **Reasoning model များတွင် အသုံးမပြုသော `temperature`**. ဤသည် 2026 ခုနှစ်တွင် ဖြစ်ပေါ်လာသည့် အရေးပါသော ပြောင်းလဲမှုဖြစ်သည်။ Microsoft Foundry ရှိ လက်ရှိအသုံးပြုနိုင်ပြီး အသုံးပြုမှု ရပ်ဆိုင်းရန် မသတ်မှတ်ရသေးသော model များသည် **reasoning model များဖြစ်သည်** (GPT-5 အုပ်စု၊ o-series) - ၎င်းတို့သည် **မပံ့ပိုးပါ `temperature` သို့မဟုတ် `top_p`** (ထို့ပြင် မပံ့ပိုးသောအရာမှာ `max_tokens`; အသုံးပြုရန်မှာ `max_output_tokens`)။ `temperature` ကို ပေးပို့ပါက၊ `gpt-5-mini` တွင် "parameter not supported" error ရရှိမည်ဖြစ်သည်။ ထို့ကြောင့် အထက်ပါ temperature ဥပမာကို စမ်းသပ်ရန် sampling ထိန်းချုပ်မှုများကို ပံ့ပိုးဆဲ model တစ်ခုကို ရွေးပါ - ဥပမာ open **Llama** model တစ်ခုဖြစ်သည့် `Llama-3.3-70B-Instruct` ကို [Microsoft Foundry model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)မှ ရွေးပြီး Foundry Models / Azure AI Inference endpoint (ကို `githubmodels-*` နမူနာများကဲ့သို့ပင် အသုံးပြု၍ ခေါ်ဆိုပါ)။ GPT-5 ကဲ့သို့သော reasoning model များအတွက် ရလဒ်ကို အခြားနည်းဖြင့် ဦးတည်သတ်မှတ်နိုင်သည်-
  - **Prompt engineering** - ရှင်းလင်းသော ညွှန်ကြားချက်များ၊ ဥပမာများနှင့် ဖွဲ့စည်းပုံသတ်မှတ်ထားသော ရလဒ်များ (ဤသင်ခန်းစာကို ကြည့်ပါ- [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) သည် ယခင်က sampling ထိန်းချုပ်မှုများဖြင့် လုပ်ဆောင်ခဲ့သည့် အလုပ်ကို လုပ်ဆောင်ပေးသည်။
  - **Reasoning ထိန်းချုပ်မှုများ** - reasoning effort/verbosity ကဲ့သို့သော parameter များသည် reasoning ၏ အတိမ်အနက်ကို တုံ့ပြန်ချိန်နှင့် ကုန်ကျစရိတ်တို့အကြား ချိန်ညှိပေးသည်။

  အတိုချုပ်ဆိုရလျှင်- `temperature`/`top_p` တို့ကို model များစွာတွင် ဆက်လက်အသုံးပြုနိုင်သည် (Llama၊ Mistral၊ Phi နှင့် GPT-4.x အုပ်စု - သို့သော် GPT-4.x ကို အသုံးပြုမှု ရပ်ဆိုင်းရန် သတ်မှတ်ထားသည်)၊ သို့သော် ဦးတည်ချက်မှာ GPT-5 ကဲ့သို့သော reasoning model များတွင် prompt engineering နှင့် reasoning ထိန်းချုပ်မှုများကို အသုံးပြုခြင်းဖြစ်သည်။

## လေ့ကျင့်ခန်း

ဤလေ့ကျင့်ခန်းအတွက် သင်တည်ဆောက်လိုသည့်အရာကို ရွေးချယ်နိုင်သည်။

အကြံပြုချက်အချို့မှာ-

- ဟင်းချက်နည်း ဖန်တီးသည့် app ကို ပိုမိုကောင်းမွန်လာစေရန် ပြင်ဆင်ပါ။ မည်သို့သောရလဒ်များ ရနိုင်သည်ကို သိရန် temperature တန်ဖိုးများနှင့် prompt များကို စမ်းသပ်ကြည့်ပါ။
- "စာလေ့လာဖော်" တစ်ခု တည်ဆောက်ပါ။ ဤ app သည် Python ကဲ့သို့သော အကြောင်းအရာတစ်ခုနှင့် ပတ်သက်သည့် မေးခွန်းများကို ဖြေနိုင်ရမည်။ ဥပမာ "Python ရှိ အကြောင်းအရာတစ်ခုက ဘာလဲ" ဟူသော prompt သို့မဟုတ် အကြောင်းအရာတစ်ခုအတွက် code ပြခိုင်းသည့် prompt စသည်တို့ကို အသုံးပြုနိုင်သည်။
- သမိုင်း bot တစ်ခုဖြင့် သမိုင်းကို အသက်ဝင်လာစေပါ။ bot ကို သမိုင်းဝင်ပုဂ္ဂိုလ်တစ်ဦးအဖြစ် သရုပ်ဆောင်ရန် ညွှန်ကြားပြီး ၎င်း၏ဘဝနှင့် ခေတ်ကာလအကြောင်း မေးခွန်းများ မေးပါ။

## ဖြေရှင်းချက်

### စာလေ့လာဖော်

အောက်တွင် စတင်အသုံးပြုနိုင်သော prompt တစ်ခု ရှိသည်။ ၎င်းကို မည်သို့အသုံးပြုပြီး သင့်စိတ်ကြိုက် ပြင်ဆင်နိုင်မည်ကို ကြည့်ပါ။

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### သမိုင်း bot

အသုံးပြုနိုင်သည့် prompt အချို့မှာ-

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## အသိပညာ စစ်ဆေးခြင်း

Temperature သဘောတရားသည် မည်သို့ လုပ်ဆောင်သနည်း။

1. ရလဒ် မည်မျှ ကျပန်းဆန်မည်ကို ထိန်းချုပ်သည်။
1. တုံ့ပြန်ချက် မည်မျှ ကြီးမားမည်ကို ထိန်းချုပ်သည်။
1. အသုံးပြုမည့် token အရေအတွက်ကို ထိန်းချုပ်သည်။

## 🚀 စိန်ခေါ်မှု

လေ့ကျင့်ခန်းကို လုပ်ဆောင်စဉ် temperature ကို ပြောင်းလဲကြည့်ပြီး 0၊ 0.5 နှင့် 1 ဟု သတ်မှတ်စမ်းသပ်ပါ။ 0 သည် ကွဲပြားမှု အနည်းဆုံးဖြစ်ပြီး 1 သည် အများဆုံးဖြစ်ကြောင်း သတိရပါ။ သင့် app အတွက် မည်သည့်တန်ဖိုးက အကောင်းဆုံး အလုပ်လုပ်သနည်း။

## ကောင်းမွန်စွာ လုပ်ဆောင်နိုင်ခဲ့ပါသည်! ဆက်လက်လေ့လာပါ

ဤသင်ခန်းစာကို ပြီးဆုံးပြီးနောက် ကျွန်ုပ်တို့၏ [Generative AI လေ့လာရေးစုစည်းမှု](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ကို ကြည့်ရှုပြီး သင်၏ Generative AI အသိပညာကို ဆက်လက်မြှင့်တင်ပါ!

Lesson 7 သို့ ဆက်သွားပြီး အောက်ပါအကြောင်းကို လေ့လာပါ- [chat application များ တည်ဆောက်ခြင်း](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->