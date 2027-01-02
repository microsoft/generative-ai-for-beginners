# Meta မိသားစု မော်ဒယ်များဖြင့် တည်ဆောက်ခြင်း 

## နိဒါန်း 

ဤသင်ခန်းစာတွင် အောက်ပါတို့ကို လေ့လာပါမည်။ 

- Llama 3.1 နှင့် Llama 3.2 ဟူသော Meta မိသားစု၏ အဓိက မော်ဒယ်နှစ်မျိုးအပြင် ကုဒ်နမူနာများတွင် လက်ရှိအသုံးပြုထားသော အခြားရွေးချယ်စရာများကို လေ့လာခြင်း (Llama 3.3 နှင့် Llama 4) 
- မော်ဒယ်တစ်ခုစီ၏ အသုံးပြုပုံများနှင့် အခြေအနေများကို နားလည်ခြင်း 
- မော်ဒယ်တစ်ခုစီ၏ ထူးခြားသော လုပ်ဆောင်ချက်များကို ပြသသည့် ကုဒ်နမူနာ 


## Meta မော်ဒယ် မိသားစု 

ဤသင်ခန်းစာတွင် Meta မိသားစု သို့မဟုတ် “Llama Herd” မှ မော်ဒယ် ၂ မျိုးဖြစ်သော Llama 3.1 နှင့် Llama 3.2 ကို လေ့လာပါမည်။ ရှိပြီးသား ကုဒ်နမူနာများတွင် ဟိုစ့်ထားသော Llama 3.3 နှင့် Llama 4 ကမ်းလှမ်းချက်များကို အသုံးပြုထားသော်လည်း အောက်တွင် ဖော်ပြထားသည့် ခြောက်လကြာ သင်ယူမှုကာလအတွင်း ၎င်းတို့ကို အသုံးမပြုနိုင်ပါ။

ဤမော်ဒယ်များကို မူကွဲအမျိုးမျိုးဖြင့် ရရှိနိုင်ပြီး အောက်ပါနေရာတွင် ရနိုင်ပါသည် [Microsoft Foundry Models ကတ်တလောက်](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **မှတ်ချက်:** GitHub Models ကို 2026 ခုနှစ် ဇူလိုင်လကုန်တွင် ရပ်ဆိုင်းခဲ့သည်။ အသုံးပြုနည်းနှင့်ပတ်သက်သော အသေးစိတ်အချက်အလက်များကို ဤနေရာတွင် ကြည့်ပါ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) AI မော်ဒယ်များဖြင့် ရှေ့ပြေးပုံစံများ ဖန်တီးရန်။

> **ဘဝသက်တမ်းဆိုင်ရာ ပိတ်ဆို့မှု (2026 ခုနှစ် ဒီဇင်ဘာ 11 ရက်တွင် စစ်ဆေးထားသည်):** ဟိုစ့်ထားသော `Llama-3.3-70B-Instruct` နှင့် `Llama-4-Scout-17B-16E-Instruct` အောက်တွင် အသုံးပြုထားသော ကမ်းလှမ်းချက်များသည် 2027 ခုနှစ် ဖေဖော်ဝါရီ 3 ရက်တွင် သက်တမ်းကုန်ဆုံးမည် **2027 ခုနှစ် ဖေဖော်ဝါရီ 3 ရက်**, မတိုင်မီ **2027 ခုနှစ် ဇွန် 11 ရက်** နောက်ဆုံးရက်။ လိုအပ်သော ကာလအထိ ပံ့ပိုးနိုင်ကြောင်း အတည်ပြုထားသည့် ကိုက်ညီသော Meta အစားထိုးမော်ဒယ် မရှိသေးသောကြောင့် ၎င်းတို့၏ ဂျင်နရေးရှင်း ရွေးချယ်စရာများကို မပြောင်းလဲထားပါ။ အသေးစိတ်ကို [ဝန်ဆောင်မှုပေးသူ၏ ဘဝသက်တမ်း သုံးသပ်ချက်](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)တွင် ကြည့်ပါ။ ဤအချက်သည် ဒေါင်းလုဒ်လုပ်နိုင်သော Llama အလေးချိန်ဖိုင်များကို ရပ်ဆိုင်းခြင်း မဟုတ်သကဲ့သို့ အခြားထုတ်ဝေသူ၏ မော်ဒယ်သည် ဤ Meta သင်ခန်းစာအတွက် တူညီသော အစားထိုးမော်ဒယ်ဖြစ်သည်ဟုလည်း မဆိုလိုပါ။

ဟိုစ့်ထားသော လက်တွေ့လေ့ကျင့်ခန်းကို ပြန်လည်အသုံးပြုနိုင်စေရန်၊ ထိန်းသိမ်းသူတစ်ဦးသည် ဘဝသက်တမ်းကို မှတ်တမ်းတင်ဖော်ပြထားသည့် ထုတ်ဝေသူတစ်ဦးတည်း၏ ဟိုစ့်ဝန်ဆောင်မှုလမ်းကြောင်းကို ရွေးချယ်ရန် လိုအပ်သည်။ ယင်းမှာ အတည်ပြုထားသော စီမံခန့်ခွဲသည့် ကွန်ပျူတာရင်းမြစ်ပေါ်တွင် အသုံးပြုခြင်း သို့မဟုတ် သီးခြားပံ့ပိုးမှုရှိသော ဒေသတွင်း runtime ကို အသုံးပြုခြင်း ဖြစ်နိုင်သည်။ ကုဒ်ကို မပြောင်းလဲမီ Llama လိုင်စင်၊ အရှိန်မြှင့်စက် သို့မဟုတ် ဒေသတွင်း ဟာ့ဒ်ဝဲ လိုအပ်ချက်များ၊ ကုန်ကျစရိတ်၊ ထို့ပြင် အောက်တွင်အသုံးပြုထားသည့် tool-calling နှင့် ပုံထည့်သွင်းမှု လုပ်ဆောင်ပုံများကို အတည်ပြုပါ။ စစ်ဆေးထားသော အချိန်ဇယားတွင် ဤဟိုစ့်ကမ်းလှမ်းချက်များအတွက် အစားထိုးမော်ဒယ်ကို ဖော်ပြမထားပါ။ အခြားထုတ်ဝေသူထံ ပြောင်းမသုံးပါနှင့်၊ အလေးချိန်ဖိုင်များကို ဒေါင်းလုဒ်လုပ်ထားရုံဖြင့် ဟိုစ့်လက်တွေ့လေ့ကျင့်ခန်းသည် အလုပ်လုပ်နေဆဲဟုလည်း မယူဆပါနှင့်။

Meta/Llama မော်ဒယ်စာရင်းတစ်ခုမျှ ဤ
သုံးသပ်ချက်အတွက် စစ်ဆေးခဲ့သော Foundry Local ကတ်တလောက်တွင် မတွေ့ရပါ။ Foundry Local အစားထိုးမော်ဒယ် သို့မဟုတ် အလုပ်လုပ်သော ဒေသတွင်း tool-/vision လက်တွေ့လေ့ကျင့်ခန်း ရှိသည်ဟု မဆိုထားပါ။
ကြည့်ရန် [ဒေသတွင်း ကိုက်ညီမှု ဇယား](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

မော်ဒယ် မူကွဲများ (ဤသင်ခန်းစာတွင် မူလက ဖော်ပြထားသည့်အတိုင်း): 
- Llama 3.1 - 70B Instruct (အသုံးပြုမှု ရပ်ဆိုင်းပြီး) 
- Llama 3.1 - 405B Instruct (အသုံးပြုမှု ရပ်ဆိုင်းပြီး) 
- Llama 3.2 - 11B Vision Instruct (အသုံးပြုမှု ရပ်ဆိုင်းပြီး) 
- Llama 3.2 - 90B Vision Instruct (အသုံးပြုမှု ရပ်ဆိုင်းပြီး) 

ကုဒ်နမူနာများတွင် အသုံးပြုထားသော လက်ရှိရရှိနိုင်သည့် အစားထိုးမော်ဒယ်များမှာ- 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*မှတ်ချက်။ အထက်တွင် ဆွေးနွေးထားသော Llama 3 မူကွဲများကို သမိုင်းဆိုင်ရာ အချက်အလက်အဖြစ်သာ ထည့်သွင်းထားပြီး Microsoft Foundry Models တွင် မရရှိနိုင်တော့ပါ။.*

## Llama 3.1 

ပါရာမီတာ ၄၀၅ ဘီလီယံရှိသော Llama 3.1 သည် open-source LLM အမျိုးအစားတွင် ပါဝင်သည်။ 

ယခင်ထွက်ရှိခဲ့သော Llama 3 ကို အဆင့်မြှင့်ထားသည့် ဤမော်ဒယ်တွင် အောက်ပါတို့ ပါဝင်သည်- 

- ပိုကြီးသော context window - token 128k နှင့် 8k 
- ပိုများသော အများဆုံး Output Token - 4096 နှင့် 2048 
- လေ့ကျင့်ရေးတွင် အသုံးပြုသော token အရေအတွက် တိုးလာမှုကြောင့် ဘာသာစကားများစွာကို ပိုမိုကောင်းမွန်စွာ ပံ့ပိုးနိုင်ခြင်း 

ဤအချက်များကြောင့် Llama 3.1 သည် GenAI အက်ပ်လီကေးရှင်းများ တည်ဆောက်ရာတွင် အောက်ပါတို့အပါအဝင် ပိုမိုရှုပ်ထွေးသော အသုံးပြုပုံများကို ကိုင်တွယ်နိုင်သည်- 
- မူရင်းပါ Function Calling - LLM လုပ်ငန်းစဉ်ပြင်ပရှိ ပြင်ပကိရိယာများနှင့် လုပ်ဆောင်ချက်များကို ခေါ်ယူနိုင်ခြင်း
- ပိုမိုကောင်းမွန်သော RAG စွမ်းဆောင်ရည် - context window ပိုကြီးလာခြင်းကြောင့် 
- ဖန်တီးထုတ်လုပ်ထားသော ဒေတာ ဖန်တီးခြင်း - fine-tuning ကဲ့သို့သော လုပ်ငန်းများအတွက် အသုံးဝင်သော ဒေတာကို ဖန်တီးနိုင်ခြင်း 

### မူရင်းပါ Function Calling 

Llama 3.1 ကို function သို့မဟုတ် tool ခေါ်ယူမှုများ ပိုမိုထိရောက်စွာ လုပ်ဆောင်နိုင်ရန် fine-tune လုပ်ထားသည်။ ထို့အပြင် အသုံးပြုသူ၏ prompt အပေါ်မူတည်၍ အသုံးပြုရန် လိုအပ်သည်ဟု မော်ဒယ်က ခွဲခြားသတ်မှတ်နိုင်သည့် built-in tool နှစ်ခုလည်း ပါဝင်သည်။ ၎င်းတို့မှာ- 

- **Brave Search** - ဝဘ်ရှာဖွေမှု ပြုလုပ်၍ ရာသီဥတုကဲ့သို့သော နောက်ဆုံးရအချက်အလက်များ ရယူရန် အသုံးပြုနိုင်သည် 
- **Wolfram Alpha** - မိမိဘာသာ function များရေးရန် မလိုဘဲ ပိုမိုရှုပ်ထွေးသော သင်္ချာတွက်ချက်မှုများအတွက် အသုံးပြုနိုင်သည်။ 

LLM က ခေါ်ယူအသုံးပြုနိုင်မည့် ကိုယ်ပိုင် custom tool များကိုလည်း ဖန်တီးနိုင်သည်။ 

အောက်ပါ ကုဒ်နမူနာတွင်- 

- ရရှိနိုင်သော tool များကို သတ်မှတ်ထားသည် (brave_search, wolfram_alpha) system prompt အတွင်း။ 
- သတ်မှတ်ထားသော မြို့တစ်မြို့၏ ရာသီဥတုကို မေးမြန်းသည့် အသုံးပြုသူ prompt တစ်ခု ပို့ပါ။ 
- LLM သည် အောက်ပါပုံစံရှိမည့် Brave Search tool ကို ခေါ်ယူရန် တုံ့ပြန်မည် `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*မှတ်ချက်။ ဤနမူနာသည် tool ခေါ်ယူမှုကိုသာ ပြုလုပ်သည်။ ရလဒ်များကို ရယူလိုပါက Brave API စာမျက်နှာတွင် အခမဲ့အကောင့်ဖွင့်ပြီး function ကို ကိုယ်တိုင်သတ်မှတ်ရန် လိုအပ်သည်။

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

LLM ဖြစ်သော်လည်း Llama 3.1 ၏ ကန့်သတ်ချက်တစ်ခုမှာ multimodality မရှိခြင်း ဖြစ်သည်။ ဆိုလိုသည်မှာ ပုံများကဲ့သို့သော အဝင်အချက်အလက် အမျိုးအစားအမျိုးမျိုးကို prompt အဖြစ် အသုံးပြု၍ တုံ့ပြန်မှု ပေးနိုင်ခြင်း မရှိပါ။ ဤစွမ်းရည်သည် Llama 3.2 ၏ အဓိကလုပ်ဆောင်ချက်များထဲမှ တစ်ခုဖြစ်သည်။ အခြားလုပ်ဆောင်ချက်များမှာ- 

- Multimodality - စာသားနှင့် ပုံ prompt နှစ်မျိုးစလုံးကို အကဲဖြတ်နိုင်ခြင်း 
- အသေးစားမှ အလတ်စားအထိ အရွယ်အစား မူကွဲများ (11B နှင့် 90B) - ဖြန့်ကျက်အသုံးပြုရန် ပြောင်းလွယ်ပြင်လွယ်ရှိသော ရွေးချယ်စရာများကို ပေးစွမ်းသည်၊ 
- စာသားသီးသန့် မူကွဲများ (1B နှင့် 3B) - ၎င်းကြောင့် မော်ဒယ်ကို edge တွင် ဖြန့်ကျက်အသုံးပြုနိုင်ပြီး / မိုဘိုင်းစက်ပစ္စည်းများတွင် latency နည်းပါးစေသည် 

Multimodal ပံ့ပိုးမှုသည် open-source မော်ဒယ်လောကတွင် အရေးပါသော ခြေလှမ်းတစ်ခုဖြစ်သည်။ အောက်ပါ ကုဒ်နမူနာတွင် ပုံတစ်ပုံနှင့် စာသား prompt နှစ်မျိုးလုံးကို အသုံးပြုကာ ပုံကို ခွဲခြမ်းစိတ်ဖြာထားသည်။ Llama 3.2 90B Vision Instruct ကို ရပ်ဆိုင်းထားသောကြောင့် ဤနမူနာတွင် `Llama-4-Scout-17B-16E-Instruct`လက်ရှိရရှိနိုင်ပြီး multimodal လုပ်ဆောင်ချက်ကို မူရင်းအတိုင်း ပံ့ပိုးသည့် အစားထိုးမော်ဒယ်ကို အသုံးပြုထားသည်။ 


### Multimodal ပံ့ပိုးမှု (Llama 3.2 ၏ အယူအဆ၊ နမူနာတွင် အသုံးပြုသည်မှာ `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## သင်ယူမှုသည် ဤနေရာတွင် မရပ်ပါ၊ ဆက်လက်လေ့လာလိုက်ပါ

ဤသင်ခန်းစာကို ပြီးဆုံးပြီးနောက် ကျွန်ုပ်တို့၏ [Generative AI သင်ယူမှု စုစည်းမှု](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ကို ကြည့်ရှုပြီး Generative AI ဆိုင်ရာ အသိပညာကို ဆက်လက်တိုးချဲ့လိုက်ပါ!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->