# Mistral မော်ဒယ်များဖြင့် တည်ဆောက်ခြင်း  

## မိတ်ဆက်  

ဒီသင်ခန်းစာမှာ အောက်ပါအချက်တွေကို ဖော်ပြပါမယ် -  
- Mistral မော်ဒယ်အမျိုးမျိုးအကြောင်း လေ့လာမည်  
- မော်ဒယ်တိုင်းအတွက် အသုံးပြုမှုနှင့် ဖြစ်နိုင်ခြေများကိုနားလည်မည်  
- မော်ဒယ်တိုင်း၏ ထူးခြားသော အင်္ဂါရပ်များကို ပြသသော ကုဒ်နမူနာများကို လေ့လာမည်။  

## Mistral မော်ဒယ်များ  

ဒီသင်ခန်းစာမှာ Mistral မော်ဒယ် ၃ မျိုးကို လေ့လာပါမယ် -  
**Mistral Large**, **Mistral Small** နှင့် **Mistral Nemo** များ။  

Mistral Large နှင့် Mistral Small ကို [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) မှာ ရနိုင်ပြီး Azure subscription တွင် pay-as-you-go အတိုင်း ငွေပေးချေရမှာဖြစ်သည်။ Mistral NeMo ကို Foundry မှာ မရရှိတော့ပါ၊ ဒီသင်ခန်းစာမှာတော့ API ခေါ်ဆိုမှုမလိုဘဲ တန်းထား ဝင်ခွင့်ရ tokenizer ကိုသာ အသုံးပြုသည်။  

> **မှတ်ချက်:** GitHub Models ကို ၂၀၂၆ ဇူလိုင်လ မှာ ပိတ်သိမ်းလိုက်ကြောင်း၊ ဒီသင်ခန်းစာမှာ Microsoft Foundry Models ကို အသုံးပြုကြောင်း သတိပြုပါ။ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ကို AI မော်ဒယ်များအတွက် prototype ပြုလုပ်ရာမှာ အသုံးပြုရန် အသေးစိတ် ဒီမှာ ရှိသည်။  


## Mistral Large 3  
Mistral Large 3 သည် လောလောဆယ် Mistral မှ ထုတ်လုပ်ထားသော ချန်ပီယံ မော်ဒယ်ဖြစ်ပြီး အဖွဲ့အစည်းအသုံးပြုမှုအတွက် ဖန်တီးထားသည်။ Microsoft Foundry တွင် model ID `Mistral-Large-3` ဖြင့် ရနိုင်ပါသည်။  

> **မှတ်ချက်:** ဒီသင်ခန်းစာက ပြီးခဲ့တဲ့ဗားရှင်းမှာ Mistral Large 2 (`Mistral-large-2407`) ကို အသုံးပြုခဲ့သည်။ အဲဒီမော်ဒယ်နဲ့ ၎င်း၏ ဆက်လက်ဖြစ်သော `Mistral-large-2411` ကို Microsoft Foundry မှ ပိတ်သိမ်းလိုက်သောကြောင့် စမ်းသပ်မှုများမှာ ယခုမှာ Mistral Large 3 အသုံးပြုနေပါသည်။  

ယခင် Mistral Large ဗားရှင်းများနှင့်နှိုင်းယှဉ်၍ မော်ဒယ်သည်  
- ပိုမိုကြီးမားသော Context Window - ၂၅၆,၀၀၀ token အထိ  
- Apache 2.0 လိုင်စင်အောက် တွင် အလွတ်ပေးထားသော sparse Mixture-of-Experts (MoE) အင်ဂျင်နီယာပုံစံကို အသုံးပြုထားသည်  
- မျိုးစုံဘာသာစကားဖြင့် ထူးချွန်သော စွမ်းဆောင်ရည် - အင်္ဂလိပ်၊ ပြင်သစ်၊ ဂျာမန်၊ စပိန်၊ အီတလီ၊ ပေါ်တူဂီ၊ ဒတ်ချ်၊ ရုရှား၊ တရုတ်၊ ဂျပန်၊ ကိုရီးယား၊ အာရပ် နှင့် ဟိန္ဒူတို့ကို မည်မျှတိကျစွာပါဝင်သည်။  

ဒီအင်္ဂါရပ်များဖြင့် Mistral Large သည် အထူးပြုလုပ်ရာမှာ  
- *Retrieval Augmented Generation (RAG)* - ပိုမိုကြီးမားသော context windowကြောင့်  
- *Function Calling* - ဒီမော်ဒယ်တွင် native function calling ပါဝင်ပြီး ကိရိယာများနှင့် API များနှင့် ပေါင်းစည်းနိုင်သည်။ အဲဒီခေါ်ဆိုမှုများကို တပြိုင်နက်တည်း သို့မဟုတ် ဆက်တိုက်စီစဉ်၍လုပ်ဆောင်နိုင်သည်။  
- *Code Generation* - Python, Java, TypeScript နှင့် C++ ကို ထူးခြားစွာ ထုတ်လုပ်နိုင်သည်။  

### Mistral Large 3 ဖြင့် RAG လေ့လာမှု ဥပမာ  

ဤဥပမာမှာ Mistral Large 3 ကို အသုံးပြု၍ စာတမ်းတစ်စောင်ပေါ်တွင် RAG ပုံစံ ပြုလုပ်သည်။ မေးခွန်းက ကိုရီးယားဘာသာဖြင့် ရေးထားပြီး စာရေးသူ၏ တက္ကသိုလ်ဝင်ခွင့်မရခင် လုပ်ဆောင်မှုများကို မေးထားသည်။  

Cohere Embed v4 မော်ဒယ် (`embed-v-4-0`) ကို စာတမ်းနှင့် မေးခွန်းတို့၏ embedding များဖန်တီးရန် အသုံးပြုသည်။ ဤနမူနာအတွက် faiss Python package ကို vector store အဖြစ် အသုံးပြုသည်။  

စမ်းသပ်မှုများကို Microsoft Foundry Models နှင့် `openai` Python package (`pip install openai`) အသုံးပြုပြီး Foundry ရင်းမြစ်၏ OpenAI-compatible `/openai/v1/` endpoint ဖြင့် ခေါ်ဆိုသည်။  

Mistral မော်ဒယ်သို့ ပို့သော prompt တွင် မေးခွန်းများနှင့် မေးခွန်းနှင့်ဆင်တူသော စာပိုဒ်များပါဝင်ပြီး၊ မော်ဒယ်သည် သဘာဝဘာသာဖြင့် အဖြေတစ်ခုကို ပေးလိမ့်မည်။  

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small  
Mistral Small သည် Mistral မော်ဒယ်စုတွင် premier/enterprise အမျိုးအစားမှ မော်ဒယ်တစ်ခုဖြစ်သည်။ အမည်အရ ပိုမိုသေးငယ်သော ဘာသာစကားမော်ဒယ် (SLM) ဖြစ်သည်။ Mistral Small ကို အသုံးပြုရာတွင် အားသာချက်များမှာ -  
- Mistral LLMs (Mistral Large နှင့် NeMo) နှင့် နှိုင်းယှဉ်လျှင် စျေးနှုန်း ၈၀% လျော့ကျခြင်း  
- တုံ့ပြန်မှု အချိန်အသေးစား - Mistral LLM များထက် မြန်မြန်ဆန်ဆန် တုံ့ပြန်မှု ရရှိခြင်း  
- သုံးစွဲသူတွေအတွက်လိုအပ်သော အရင်းအနှီး ကန့်သတ်ချက် မကြီးစွာဖြစ်၍ အမျိုးမျိုးသော ပတ်ဝန်းကျင်များတွင် ဖြန့်ချိနိုင်ခြင်း  


Mistral Small သည် အထူးသင့်တော်သည် -  
- စာသားမူတည်သော ကိစ္စများဖြစ်သော အနှစ်ချုပ်၊ စိတ်ထားသုံးသပ်ချက်နှင့် ဘာသာပြန်ခြင်း  
- အကြောင်းပြချက်အများအပြားဖြင့် ကြိုးစားလျှင် တောင်းဆိုချက်များ အခကြေးငွေသက်သာမှုကြောင့်  
- ဂုဏ်သဏ္ဍာန်နည်းသော ကုဒ်ဆိုင်ရာ ကိစ္စများဖြစ်သော ပြန်လည်သုံးသပ်ခြင်းနှင့် ကုဒ်အကြံပြုချက်များ  

> **မှတ်ချက်:** မူရင်း `Mistral-small` မော်ဒယ်ကို Microsoft Foundry မှ ပိတ်သိမ်းလိုက်သည်။ စမ်းသပ်မှုများတွင် `mistral-small-2503` (Mistral Small 3.1) ကို အသုံးပြုသည်။ မော်ဒယ်များသည် အချိန်နှင့်အမျှ ပိတ်သိမ်းခြင်း ပြုလုပ်လိုက်သည်ဖြစ်ပြီး [Foundry model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) ကို စစ်ဆေးပြီး သင့်ရဲ့ Foundry စာရင်းအခြေခံ Mistral Small မော်ဒယ်အသစ်ဆုံးကို အသုံးပြုပါ။  

## Mistral Small နှင့် Mistral Large တို့ကို နှိုင်းယှဉ်ခြင်း  

Mistral Small နှင့် Large တို့၏ တုံ့ပြန်ချိန်ကွာဟမှုကို ပြရန် အောက်ပါကွက်လပ်များကို လည်ပတ်ပါ။  

တုံ့ပြန်ချိန် ကွာခြားချက်ကို ၃ မှ ၅ စက္ကန့်အတွင်း တွေ့ရှိရမည်။ နှင့် တုံ့ပြန်ချက်ရဲ့ ရာများနှင့် ပုံစံကိုလည်း တူညီသော prompt အပေါ် မှတ်သားပါ။  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo  

Mistral NeMo သည် Apache 2.0 လိုင်စင်အောက် ရရှိထားသော အခမဲ့မော်ဒယ်ဖြစ်သည်။  

ယခင် Mistral 7B မှ တိုးတက်မှုအနေဖြင့် မြင်ကြသည်။  

NeMo မော်ဒယ်၏ အခြားအင်္ဂါရပ်များမှာ -  

- *ပိုမိုထိရောက်သော tokenization:* ဒီမော်ဒယ်သည် ပိုမိုအသုံးများသော tiktoken ထက် Tekken tokenizer ကိုအသုံးပြုသည်။ အဲဒါလို့ ဘာသာစကားများနှင့် ကုဒ်များအတွက် ပိုမိုကောင်းမွန်သော စွမ်းဆောင်ရည်ဖော်ပြနိုင်သည်။  

- *Finetuning:* အခြေခံမော်ဒယ်ကို finetuning အတွက် သုံးနိုင်သည်။ ဒီလိုလုပ်ခြင်းက အသုံးပြုမှုအမျိုးမျိုးတွင် ပိုမိုသင့်တော်မှုရှိစေပါသည်။  

- *Native Function Calling* - Mistral Large ကဲ့သို့ ဒီမော်ဒယ်မှာ သက်ဆိုင်ရာ function calling ကို သင်ကြားထားသည်။ ပြီးတော့ အခမဲ့မော်ဒယ်များအနက် ပထမတန်းစားဖြစ်သည်။  


### Tokenizer များကို နှိုင်းယှဉ်ခြင်း  

ဒီနမူနာမှာ Mistral NeMo က tokenization ကို Mistral Large နှင့် ဘယ်လို ကိုင်တွယ်သည်ကို ကြည့်ရှုမယ်။  

နမူနာနှစ်ခုစလုံးမှာ တူညီသော prompt ကို ယူသည်။ Mistral NeMo သည် Tekken tokenizer ကို မိတ်ဆက်ခဲ့ပြီး ယခင် Mistral Large ဗားရှင်းများတွင် အသုံးပြုတဲ့ SentencePiece tokenizer ထက် token အရေအတွက် နည်းသည့် အတွက် ဖြစ်သည်။ ယခု Mistral Large 3 က Tekken ကိုအသုံးပြုသည့်အတွက် နမူနာနှစ်ခုစလုံးမှာ token အရေအတွက်တူညီသည်ကို တွေ့ရမည်။  

> **မှတ်ချက်:** Mistral NeMo ကို Microsoft Foundry မော်ဒယ်စာရင်းထဲတွင် မရရှိတော့ပါ။ အောက်ပါ tokenizer နမူနာများသည် `mistral-common` package အား အသုံးပြု၍ ဒေသတွင်းမှာ လည်ပတ်သည်။ ၎င်းသည် Hugging Face မှ မော်ဒယ်တိုင်း၏ tokenizer ဖိုင်ကို ဒေါင်းလုပ်ဆွဲသွားသောကြောင့် မော်ဒယ် deployment သို့မဟုတ် API key မလိုအပ်ပါ။  

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## သင်ယူခြင်းဟာ ဒီမှာ မရပ်နားပါနဲ့၊ ခရီးစဉ်ကို ဆက်လက်လုပ်ဆောင်ပါ  

သင်ခန်းစာပြီးဆုံးလို့ပါက [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ကို သွားပြီး Generative AI အသိပညာကို နောက်တိုးတက်အောင် လေ့လာဆက်လက်ပါ။  

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->