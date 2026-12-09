# Meta မိသားစု ပုံစံများနှင့် တည်ဆောက်ခြင်း 

## နိဒါန်း 

ဒီသင်ခန်းစာမှာ လေ့လာမှာတွေက: 

- Meta မိသားစုပုံစံများ ဒုတိယအချက်အလက် Llama 3.1 နှင့် Llama 3.2 ကို အသုံးပြုပြီး၊ လက်ရှိ ရရှိနိုင်သော ဥပမာများတွင် အသုံးပြုထားသော အခြားရွေးချယ်စရာများ (Llama 3.3 နှင့် Llama 4) ကို စူးစမ်းလေ့လာခြင်း 
- မည်သည့်ပုံစံအတွက် နောက်ခံအသုံးပြုမူများနှင့် ရှုမြင်ပုံစံများကို နားလည်ခြင်း 
- ပုံစံတစ်ခုစီ၏ ထူးခြားသောလက္ခဏာများကို ပြသရန် ကုဒ်ဥပမာ 


## Meta မိသားစုပုံစံများ 

ဒီသင်ခန်းစာမှာ Meta မိသားစု သို့မဟုတ် "Llama Herd" မှ ပုံစံ၂ခုဖြစ်တဲ့ Llama 3.1 နှင့် Llama 3.2 ကို ရှာဖွေသွားမှာဖြစ်ပါတယ်။ အသုံးပြုနိုင်သည့်ကုဒ်ဥပမာများမှာ Llama 3.3 နှင့် Llama 4 ကို အသုံးပြုထားပြီး၊ ဒီပုံစံများမှာ Microsoft Foundry Models စာမျက်နှာတွင် လက်ရှိ ရရှိနိုင်သော ဥင္လယ်များဖြစ်သည်။ 

ဒီပုံစံများသည် အမျိုးမျိုးသော အမျိုးအစားများဖြင့် ရရှိနိုင်ပြီး [Microsoft Foundry Models ထောက်ခံစာရင်း](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)တွင် ရှိသည်။ 

> **မှတ်ချက်:** GitHub Models ကို 2026 ခုနှစ် ဇူလိုင်လကုန်တွင် ပိတ်သိမ်းခဲ့သည်။ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ကို AI ပုံစံများအတွက် ပုံနမူနာ ဖန်တီးရာတွင် အသုံးပြုခြင်းအကြောင်း အပြည့်အစုံကို ဒီမှာ ဖတ်ရှုနိုင်ပါတယ်။ 

> **မှတ်ချက်:** ဒီသင်ခန်းစာမှာ အစပိုင်းမှာ အသုံးပြုထားသောပုံစံ version များ (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) ကို Microsoft Foundry Models စာရင်းမှ ပယ်ဖျက်ခဲ့ပြီး ဖြစ်သည်။ အောက်တွင် ပါရှိသောကုဒ်ဥပမာများမှာ `Llama-3.3-70B-Instruct` နှင့် `Llama-4-Scout-17B-16E-Instruct` ကို အသုံးပြုထားပြီး လက်ရှိ Microsoft Foundry Models စာရင်းထဲက ရရှိနိုင်သော ဗားရှင်းများဖြစ်သည်။ ထို့ကြောင့် ယနေ့တွင်လည်း လည်ပတ်နိုင်ပါသည်။ 

ပုံစံအမျိုးအစားများ (ဒီသင်ခန်းစာအရလေ့လာခဲ့သောအတိုင်း): 
- Llama 3.1 - 70B Instruct (ပယ်ဖျက်ပြီး) 
- Llama 3.1 - 405B Instruct (ပယ်ဖျက်ပြီး) 
- Llama 3.2 - 11B Vision Instruct (ပယ်ဖျက်ပြီး) 
- Llama 3.2 - 90B Vision Instruct (ပယ်ဖျက်ပြီး) 

လက်ရှိ အသုံးပြုနိုင်သော အခြားရွေးချယ်စရာများ (ကုဒ်ဥပမာတွင် အသုံးပြုထားသည်): 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*မှတ်ချက်: အထက်ဖော်ပြထားသော Llama 3 ဝါးရွေးများသည် သမိုင်းအချက်အလက်အတွက်သာ ထိန်းသိမ်းထားခြင်းဖြစ်ပြီး Microsoft Foundry Models တွင် မရရှိတော့ပါ။*

## Llama 3.1 

၄၀၅ ဘီလျံ Parameters ရှိသော Llama 3.1 သည် ဖွင့်လှစ်သော အတိုင်းအတာ LLM အမျိုးအစားထဲသို့ ပါဝင်သည်။ 

ဒီပုံစံမှာ ယခင်ထွက်ရှိခဲ့သော Llama 3 ထက် ထပ်မံတိုးတက်မှုများမှာ: 

- ပိုကြီးသော context ဧရိယာ - 128k token အား 8k token ထက် 
- ပိုကြီးသော Max Output Tokens - 4096 နှင့် 2048 ထက် 
- ပိုကောင်းမွန်သော ဘာသာစကားများစွမ်းဆောင်မှု - လေ့ကျင့်မှု token များ တိုးတက်မှုကြောင့် 

ဒီအချက်များကြောင့် Llama 3.1 သည် GenAI ရေးဆွဲမှုများတွင် ပိုမိုရှုပ်ထွေးသော အသုံးပြုမှုများ ကိုင်တွယ်နိုင်သည်။ 
- Native Function Calling - LLM workflow အပြင်ရှိ အင်အားစွမ်းရည်များနှင့် function များကို ခေါ်ယူနိုင်ခြင်း 
- ပိုမိုကောင်းမွန်သော RAG အောင်မြင်မှု - context window ကြီးမားခြင်းကြောင့် 
- Synthetic Data Generation - ဖိုင်(ကောင်း) အတိပြုရန် အတတ်နိုင်ဆုံး ဒေတာဖန်တီးနိုင်ခြင်း 

### Native Function Calling 

Llama 3.1 ကို function သို့မဟုတ် tool များ ခေါ်ယူရာတွင် ပိုမိုထိရောက်အောင် Fine-tune ပြုလုပ်ထားသည်။ သို့သော်မဟုတ် အသုံးပြုသူ၏ prompt အပေါ်မှ အဆိုပါ tool များ အသုံးပြုရန်လိုအပ်ကြောင်း သတ်မှတ်နိုင်သည်။ ဒီ tool များမှာ: 

- **Brave Search** - သဘာဝဘေးလေဖြတ်အခြေအနေကဲ့သို့ အပ်ဒိတ်ရသော သတင်းအချက်အလက်များကို ဝက်ဘ်ရှာဖွေရေးဖြင့် ရယူနိုင်သည် 
- **Wolfram Alpha** - ပိုမိုရှုပ်ထွေးသော သင်္ချာတွက်ချက်မှုများအတွက် အသုံးပြုနိုင်ပြီး သင်ဟာ သင့် function ကို မရေးရန်လိုအပ် 

ပြီးတော့ သင်တန်းသားသုံး ဆန်းသစ် tool များကိုလည်း LLM က ခေါ်ယူနိုင်အောင် ဖန်တီးနိုင်သည်။ 

အောက်ပါကုဒ်ဥပမာမှာ: 

- ပြင်ဆင်ထားသော tool များ (brave_search, wolfram_alpha) ကို system prompt တွင် သတ်မှတ်သည်။ 
- အသုံးပြုသူ prompt တစ်ခုကို ရေးထည့်ပြီး တစ်မြို့တည်း၏ ရာသီဥတုအခြေအနေကို မေးမြန်းသည်။ 
- LLM က Brave Search tool ကို ခေါ်ယူသော response ပြန်သည် `<|python_tag|>brave_search.call(query="Stockholm weather")`  ကဲ့သို့ ဖြစ်ပါမည်။ 

*မှတ်ချက်: ဤဥပမာသည် tool ခေါ်ယူခြင်းသာ လုပ်ဆောင်သည်၊ ရလဒ်ရယူရန် ဖြစ်ပါက Brave API နေရာတွင် အခမဲ့ အကောင့်ဖန်တီး၍ မြှင့်တင်ထားသည့် function ကို သတ်မှတ်ရန် လိုအပ်ပါသည်။*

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

Llama 3.1 သည် LLM ဖြစ်သော်လည်း Multimodality မရရှိခြင်းမှ ကန့်သတ်မှုတစ်ခု ရှိသည်။ သို့သော် Llama 3.2 ၏ အဓိကလက္ခဏာတစ်ရပ်မှာ multi-input type များကို အသုံးပြုနိုင်သော အရည်အချင်းဖြစ်သည်၊ ဥပမာ- ဓာတ်ပုံများအဖြစ် prompt များကိုလည်း အသုံးပြုပေးကာ တုံ့ပြန်ချက်များ ပေးနိုင်သည်။ ၎င်း features များမှာ - 

- Multimodality - စာသားနှင့် ဓာတ်ပုံ prompt များနှစ်မျိုးစလုံးကို တန်ဖိုးထားသုံးနိုင်ခြင်း 
- အသေးစားမှ အလယ်အလတ် အရွယ်အစား မျိုးစုံ (11B နှင့် 90B) - ပြင်ဆင်ရလွယ်ကူရေးနှင့် လွှဲပြောင်းအသုံးပြုနိုင်ရေး 
- စာသားပဲ မျိုးစိတ်များ (1B နှင့် 3B) - edge / mobile စက်များတွင် အသုံးပြုနိုင်ပြီး latency နည်းခြင်းကို ပံ့ပိုး 

မူလ open source ပုံစံများကမ္ဘာဆိုင်ရာမှာ အဖိုးတန်တိုးတက်မှုတစ်ခုဖြစ်သော multimodal မောဒယ်ပံ့ပိုးမှု။ အောက်ဖော်ပြထားသောကုဒ်ဥပမာသည် ဓာတ်ပုံနှင့် စာသား prompt နှစ်မျိုးကို ရယူပြီး ဓာတ်ပုံကို မှတ်ချက်ရေးတယ်။ Llama 3.2 90B Vision Instruct သည် ပယ်ဖျက်ပြီးဖြစ်သောကြောင့် ဤဥပမာတွင် `Llama-4-Scout-17B-16E-Instruct` ကို အသုံးပြုထားသည့် နေရာအသစ်ဖြစ်သည်။ 


### Multimodal Support (Llama 3.2 အယူအဆ; ဥပမာတွင် `Llama-4-Scout-17B-16E-Instruct` ကို အသုံးပြုထားသည်)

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

## သင်ယူမှုသည် ဒီမှာ မရပ်စဲပဲ ခရီးကို ဆက်လက်လုပ်ဆောင်ပါ 

ဒီသင်ခန်းစာပြီးပြီးအပ်ချိန်မှာ ကျွန်တော်တို့ရဲ့ [Generative AI သင်ယူမှု စုစည်းမှု](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ကို ကြည့်ပြီး Generative AI ကွန်မြူနတီမှာ စွမ်းဆောင်ရည်များကို ဆက်လက်မြှင့်တင်လိုက်ပါ! 

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->