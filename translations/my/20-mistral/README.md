# Mistral မော်ဒယ်များဖြင့် တည်ဆောက်ခြင်း 

## မိတ်ဆက် 

ဤသင်ခန်းစာတွင် အောက်ပါတို့ကို လေ့လာပါမည်။ 
- မတူညီသော Mistral မော်ဒယ်များကို လေ့လာခြင်း 
- မော်ဒယ်တစ်ခုစီအတွက် အသုံးပြုမှုများနှင့် အခြေအနေများကို နားလည်ခြင်း 
- မော်ဒယ်တစ်ခုစီ၏ ထူးခြားသောလုပ်ဆောင်ချက်များကို ပြသသည့် ကုဒ်နမူနာများကို လေ့လာခြင်း။ 

## Mistral မော်ဒယ်များ 

ဤသင်ခန်းစာတွင် မတူညီသော Mistral မော်ဒယ် ၃ ခုကို လေ့လာပါမည်။ 
**Mistral Large**, **Mistral Small** နှင့် **Mistral Nemo**. 

အောက်ပါ လက်ခံဝန်ဆောင်မှုပေးထားသော Mistral လေ့ကျင့်ခန်းများကို ခြောက်လကြာ ပြန်လည်သုံးသပ်ကာလအတွင်း အသုံးပြုနိုင်ရန် lifecycle အချက်အလက်ကို အပ်ဒိတ်လုပ်ရန် လိုအပ်သည်။ ၂၀၂၆ ခုနှစ် ဒီဇင်ဘာ ၁၁ ရက်နေ့တွင် စစ်ဆေးခဲ့သည့်အတိုင်း **၂၀၂၆ ခုနှစ် ဒီဇင်ဘာ ၁၁ ရက်**, `Mistral-Large-3` သည် preview အဆင့်ဖြစ်ပြီး အနားပေးမည့်ရက်ကို မကြေညာရသေးသလို `mistral-small-2503` သည် အနားပေးရန် ကြေညာထားပြီးဖြစ်ကာ **၂၀၂၇ ခုနှစ် ဖေဖော်ဝါရီ ၁၅ ရက်**. ဖြန့်ချိအသုံးပြုမီ [ဝန်ဆောင်မှုပေးသူ၏ lifecycle ပြန်လည်သုံးသပ်ချက်](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ကို ကြည့်ပါ။

ကိုက်ညီသော Mistral အစားထိုးမော်ဒယ်ကို စစ်ဆေးအတည်ပြုမပြီးမချင်း generation မော်ဒယ်ရွေးချယ်မှုများကို မပြောင်းလဲပါ။ အကြံပြုထားသော Small အစားထိုးမော်ဒယ် `mistralai-mistral-small-4-119b-2603`သည် စီမံခန့်ခွဲထားသော compute ကို အသုံးပြုသည်။ [စီမံခန့်ခွဲထားသော compute လမ်းညွှန်](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) တွင် တူညီသော `/openai/v1/` request ပုံစံကို ဖော်ပြထားသော်လည်း request များတွင် catalog မော်ဒယ် ID အစား **deployment အမည်**, ကို အသုံးပြုရမည်။ API ပုံစံတူညီခြင်းက ဤမော်ဒယ်၏ sampling အပြုအမူ သို့မဟုတ် **၂၀၂၇ ခုနှစ် ဇွန်လ ၁၁ ရက်**.

လက်ခံဝန်ဆောင်မှုပေးထားသော လေ့ကျင့်ခန်းကို ဆက်လက်လုပ်ဆောင်နိုင်ရန် ထိန်းသိမ်းသူတစ်ဦးက အတည်ပြုထားသော Mistral မော်ဒယ်/ဗားရှင်းနှင့် runtime template၊ စီမံခန့်ခွဲထားသော compute accelerator ခွဲတမ်း၊ inference ဘတ်ဂျက်နှင့် ထို hosting လမ်းကြောင်းအတွက် lifecycle အထောက်အထားတို့ကို ရယူရန် လိုအပ်သည်။ စီမံခန့်ခွဲထားသော compute သည် ခွဲဝေသတ်မှတ်ထားသော accelerator များအတွက် ကောက်ခံပြီး လက်ရှိ hosting ဝန်ဆောင်မှုနှင့် မတူညီသော အကြောင်းအရာစစ်ထုတ်မှု တာဝန်များရှိသည်။ မော်ဒယ်အမည်ဟောင်း အလုပ်လုပ်စေရန်သာ ၎င်းကို မစီစဉ်အသုံးပြုပါနှင့်။ `mistral-large-4-latest` သည်လည်း စစ်ဆေးထားသော အချိန်ဇယားတွင် preview အဆင့်ဖြစ်သောကြောင့် မှတ်တမ်းတင်ထားသည့် ခြောက်လတာ အစားထိုးရွေးချယ်မှု မဟုတ်ပါ။ ဒေသတွင်း NeMo/Large tokenizer လေ့ကျင့်ခန်းများမှာ သီးခြားဖြစ်သည်။ လက်ခံဝန်ဆောင်မှုတစ်ခုကို အနားပေးခြင်းသည် ဒေါင်းလုဒ်လုပ်ထားသော tokenizer ဖိုင်များကို အနားပေးခြင်း မဟုတ်ပါ။

Foundry Local ၏ catalog တွင် `mistral-nemo-12b-instruct`ပါဝင်သည်။ ၂၀၂၆ ခုနှစ် ဒီဇင်ဘာ ၁၁ ရက်တွင်
၎င်း၏ CPU မူကွဲကို ဒေါင်းလုဒ်လုပ်ခဲ့ပြီး၊ အရွယ်အစားမှာ `mistral-nemo-12b-instruct-generic-cpu:1` (ခန့်
7 GB)ဖြစ်သည်။ ထို့နောက် Foundry Local CLI 0.14.0 နှင့် runtime package 2.4.1 တို့ဖြင့် စမ်းသပ်ခဲ့သည်။ ၎င်းသည်
တိုတောင်းသော prompt တစ်ခုကို ဖြေကြားခဲ့ပြီး စကားစုတစ်ခုကို စပိန်ဘာသာသို့ ဘာသာပြန်ပေးခဲ့သည်။ မော်ဒယ်အား function tool တစ်ခု
ပေးထားသည့် request တစ်ခုမှာ server error ဖြင့် မအောင်မြင်ခဲ့သဖြင့် ထို release ရှိ ဤမူကွဲဖြင့် local tool calling ကို အားမကိုးပါနှင့်။ ဤတိုတောင်းသော စစ်ဆေးမှုများသည်
Large နှင့်
Small/တို့၏ နှိုင်းယှဉ်ချက် သို့မဟုတ် retrieval လေ့ကျင့်ခန်းတစ်ခုလုံးကို အတည်ပြုခြင်း မဟုတ်ပါ။
[local လိုက်ဖက်ညီမှုဇယား](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
တွင် ဤစွမ်းဆောင်ရည်နှင့် lifecycle ကန့်သတ်ချက်များကို သီးခြားဖော်ပြထားသည်။

> **မှတ်ချက်:** GitHub Models ကို ၂၀၂၆ ခုနှစ် ဇူလိုင်လကုန်တွင် အနားပေးခဲ့သောကြောင့် ဤသင်ခန်းစာတွင် Microsoft Foundry Models ကို အသုံးပြုထားသည်။ AI မော်ဒယ်များဖြင့် နမူနာပုံစံဖန်တီးရာတွင် အသုံးပြုနိုင်သည့် [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) အကြောင်း အသေးစိတ်ကို ဤနေရာတွင် ကြည့်ပါ။ 


## Mistral Large 3
Mistral Large 3 သည် လက်ရှိတွင် Mistral ၏ အဆင့်မြင့်ဆုံးမော်ဒယ်ဖြစ်ပြီး လုပ်ငန်းသုံးအတွက် ဒီဇိုင်းထုတ်ထားသည်။ Microsoft Foundry တွင် ၎င်းကို အောက်ပါ model ID ဖြင့် ရရှိနိုင်သည် `Mistral-Large-3`.

> **မှတ်ချက်:** ဤသင်ခန်းစာ၏ ယခင်ဗားရှင်းများတွင် Mistral Large 2 ကို အသုံးပြုခဲ့သည် (`Mistral-large-2407`)။ ထိုမော်ဒယ်နှင့် ၎င်း၏နောက်ဆက်ခံမော်ဒယ် `Mistral-large-2411` တို့ကို Microsoft Foundry မှ အနားပေးခဲ့သဖြင့် ယခုနမူနာများတွင် Mistral Large 3 ကို အသုံးပြုထားသည်။

ယခင် Mistral Large ဗားရှင်းများနှင့် နှိုင်းယှဉ်ပါက ဤမော်ဒယ်တွင် အောက်ပါတို့ ပါဝင်သည်။
-  ပိုမိုကြီးမားသော Context Window — token 256k အထိ
-  Apache 2.0 License အောက်ရှိ Open weights၊ sparse Mixture-of-Experts ကို အသုံးပြုထားသည် (MoE) architecture
-  ဘာသာစကားအများအပြားတွင် ကောင်းမွန်သောစွမ်းဆောင်ရည် — အင်္ဂလိပ်၊ ပြင်သစ်၊ ဂျာမန်၊ စပိန်၊ အီတလီ၊ ပေါ်တူဂီ၊ ဒတ်ချ်၊ ရုရှား၊ တရုတ်၊ ဂျပန်၊ ကိုရီးယား၊ အာရဗီနှင့် ဟင်ဒီတို့ ပါဝင်သည်။

ဤလုပ်ဆောင်ချက်များကြောင့် Mistral Large သည် အောက်ပါတို့တွင် ထူးချွန်သည်။ 
- *Retrieval Augmented Generation (RAG)* — ပိုမိုကြီးမားသော context window ကြောင့်
- *Function Calling* — ဤမော်ဒယ်တွင် မူလပါဝင်သော function calling လုပ်ဆောင်ချက်ရှိပြီး ပြင်ပ tools နှင့် APIs များနှင့် ပေါင်းစည်းနိုင်သည်။ ထိုခေါ်ဆိုမှုများကို တစ်ပြိုင်နက်ဖြစ်စေ၊ အစဉ်လိုက်ဖြစ်စေ ပြုလုပ်နိုင်သည်။ 
- *Code Generation* — Python၊ Java၊ TypeScript နှင့် C++ ကုဒ်များ ထုတ်လုပ်ရာတွင် ဤမော်ဒယ်က ထူးချွန်သည်။ 

### Mistral Large 3 ကို အသုံးပြုသည့် RAG နမူနာ 

ဤနမူနာတွင် စာသားစာရွက်စာတမ်းတစ်ခုအပေါ် RAG ပုံစံကို လုပ်ဆောင်ရန် Mistral Large 3 ကို အသုံးပြုထားသည်။ မေးခွန်းကို ကိုရီးယားဘာသာဖြင့် ရေးသားထားပြီး တက္ကသိုလ်မတက်မီ စာရေးသူ၏ လုပ်ဆောင်ချက်များကို မေးမြန်းထားသည်။ 

၎င်းသည် `text-embedding-3-small` (Azure ဗားရှင်း `1`) ကို အသုံးပြု၍ စာရွက်စာတမ်းနှင့် မေးခွန်းနှစ်ခုလုံးအတွက် embeddings များကို ဖန်တီးသည်။ **embedding** ဆိုသည်မှာ စာသား၏ အဓိပ္ပာယ်ကို ကိုယ်စားပြုသည့် ကိန်းဂဏန်းစာရင်းတစ်ခုဖြစ်သည်။ FAISS သည် အလားတူစာပိုဒ်များကို ရှာဖွေရန် ထိုစာရင်းများကို အသုံးပြုသည်။ ၎င်းသည် လက်ခံဝန်ဆောင်မှုပေးထားသော Cohere `embed-v-4-0` ဝန်ဆောင်မှုကို အစားထိုးမည်ဖြစ်ပြီး၊ ၎င်းကို အနားပေးမည့်ရက်မှာ **၂၀၂၇ ခုနှစ် ဇွန်လ ၁ ရက်**, ဖြစ်သည်။ Mistral generation လေ့ကျင့်ခန်းကိုမူ မပြောင်းလဲပါ။

embedding မော်ဒယ်ကို Foundry resource တစ်ခုတည်းတွင် deploy လုပ်ပြီး `AZURE_INFERENCE_EMBEDDINGS_MODEL` ကို ၎င်း၏ deployment အမည်အဖြစ် သတ်မှတ်ပါ။ ပြန်လည်ရယူမှု cell တစ်ခုလုံးကို ပြန်လည်လုပ်ဆောင်၍ **အားလုံးသော** စာရွက်စာတမ်းနှင့် query vector များကို ပြန်လည်ဖန်တီးကာ index ကို ပြန်တည်ဆောက်ပါ။ မော်ဒယ်နှစ်ခုက တန်ဖိုးအရေအတွက်တူညီစွာ ထုတ်ပေးသည့်တိုင် ၎င်းတို့၏ vector များကို အပြန်အလှန်အသုံးပြု၍ မရပါ။ ဤ embedding ပြောင်းလဲမှုသည် Mistral generation ၏ lifecycle အတားအဆီးကို မဖြေရှင်းပေးပါ။

နမူနာများတွင် Microsoft Foundry Models ကို `openai` Python package (`pip install openai`) ဖြင့်၊ Foundry resource ၏ OpenAI နှင့် လိုက်ဖက်သော `/openai/v1/` endpoint မှတစ်ဆင့် ခေါ်ဆိုသည်။ 

Mistral မော်ဒယ်ထံ ပေးပို့သည့် prompt တွင် မေးခွန်းများနှင့် မေးခွန်းနှင့် ဆင်တူသော ပြန်လည်ရယူထားသည့် အပိုင်းများ ပါဝင်သည်။ ထို့နောက် Model သည် သဘာဝဘာသာစကားဖြင့် အဖြေကို ပေးသည်။ 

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

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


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
Mistral Small သည် Mistral မော်ဒယ်မိသားစုဝင် အခြားမော်ဒယ်တစ်ခုဖြစ်ပြီး အဆင့်မြင့်/လုပ်ငန်းသုံးအမျိုးအစားတွင် ပါဝင်သည်။ အမည်အတိုင်းပင် ၎င်းသည် Small Language Model (SLM)တစ်ခုဖြစ်သည်။ Mistral Small ကို အသုံးပြုခြင်း၏ အားသာချက်များမှာ 
- Mistral Large နှင့် NeMo ကဲ့သို့သော Mistral LLM များနှင့် နှိုင်းယှဉ်ပါက ကုန်ကျစရိတ် သက်သာခြင်း — ဈေးနှုန်း ၈၀% လျော့နည်းခြင်း
- Latency နည်းခြင်း — Mistral ၏ LLM များထက် တုံ့ပြန်မှု ပိုမြန်ခြင်း
- ပြောင်းလွယ်ပြင်လွယ်ရှိခြင်း — လိုအပ်သော အရင်းအမြစ်များအပေါ် ကန့်သတ်ချက်နည်းပါးစွာဖြင့် မတူညီသော ပတ်ဝန်းကျင်များတွင် deploy လုပ်နိုင်ခြင်း 


Mistral Small သည် အောက်ပါတို့အတွက် သင့်လျော်သည်။ 
- စာသားအကျဉ်းချုပ်ခြင်း၊ ခံစားချက်ခွဲခြမ်းစိတ်ဖြာခြင်းနှင့် ဘာသာပြန်ခြင်းကဲ့သို့သော စာသားအခြေပြုလုပ်ငန်းများ။ 
- ကုန်ကျစရိတ်သက်သာမှုကြောင့် မကြာခဏ request များပြုလုပ်ရသည့် အက်ပ်များ 
- ပြန်လည်သုံးသပ်ခြင်းနှင့် ကုဒ်အကြံပြုခြင်းကဲ့သို့ latency နည်းသော ကုဒ်လုပ်ငန်းများ 

> **Lifecycle အတားအဆီး:** `mistral-small-2503` ကို ၂၀၂၆ ခုနှစ် အောက်တိုဘာ ၉ ရက်တွင် အနားပေးရန် ကြေညာခဲ့ပြီး **၂၀၂၆ ခုနှစ် အောက်တိုဘာ ၉ ရက်** ၂၀၂၇ ခုနှစ် ဖေဖော်ဝါရီ ၁၅ ရက်တွင် အနားပေးမည်။ **၂၀၂၇ ခုနှစ် ဖေဖော်ဝါရီ ၁၅ ရက်**. ဤလေ့ကျင့်ခန်းအတွက် deployment အသစ်ကို မစတင်ပါနှင့်။ [Foundry မော်ဒယ် အနားပေးမည့်အချိန်ဇယား](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)ကို စစ်ဆေးပါ။ အစားထိုးမော်ဒယ်သည် ဤနှိုင်းယှဉ်မှု၏ Mistral ရည်မှန်းချက်ကို ထိန်းသိမ်းပြီး API စာချုပ်ကို စစ်ဆေးအတည်ပြုထားရမည်။

## Mistral Small နှင့် Mistral Large ကို နှိုင်းယှဉ်ခြင်း 

Mistral Small နှင့် Large တို့၏ latency ကွာခြားချက်ကို ပြသရန် အောက်ပါ cell များကို လုပ်ဆောင်ပါ။ 

တုံ့ပြန်ချိန်တွင် ၃–၅ စက္ကန့်ခန့် ကွာခြားမှုကို တွေ့ရပါမည်။ ထို့အပြင် တူညီသော prompt အတွက် တုံ့ပြန်ချက်အရှည်နှင့် ရေးသားပုံတို့ကိုလည်း သတိပြုပါ။  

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

Mistral NeMo သည် Apache 2.0 License အောက်တွင် ထုတ်ဝေထားသော open model ဖြစ်သည်။ 

၎င်းကို Mistral ၏ ယခင် open source LLM ဖြစ်သော Mistral 7B ၏ အဆင့်မြှင့်တင်ထားသော မော်ဒယ်အဖြစ် သတ်မှတ်ကြသည်။ 

NeMo မော်ဒယ်၏ အခြားလုပ်ဆောင်ချက်အချို့မှာ 

- *ပိုမိုထိရောက်သော tokenization:* ဤမော်ဒယ်သည် ပိုမိုအသုံးများသော tiktoken အစား Tekken tokenizer ကို အသုံးပြုသည်။ ထို့ကြောင့် ဘာသာစကားနှင့် ကုဒ်အမျိုးအစားများ ပိုမိုများပြားသည့်အပေါ် စွမ်းဆောင်ရည် ပိုကောင်းစေသည်။ 

- *Finetuning:* အခြေခံမော်ဒယ်ကို finetuning ပြုလုပ်နိုင်သည်။ ၎င်းကြောင့် finetuning လိုအပ်နိုင်သည့် အသုံးပြုမှုအခြေအနေများအတွက် ပိုမိုပြောင်းလွယ်ပြင်လွယ်ရှိစေသည်။ 

- *Function calling:* Mistral သည် function calling အတွက် NeMo ကို လေ့ကျင့်ပေးထားသောကြောင့် မော်ဒယ်က tool တစ်ခုကို လုပ်ဆောင်ရန် သင့်ကုဒ်ကို တောင်းဆိုနိုင်သည်။ သင့် runtime သည်လည်း tool call များကို ပံ့ပိုးရမည်။ ဤသုံးသပ်မှုတွင် Foundry Local သည် NeMo CPU မူကွဲအတွက် function-tool request ကို ပယ်ချခဲ့သဖြင့် သင့်ကိုယ်ပိုင်စနစ်ကို ဦးစွာ စမ်းသပ်ပါ။


### Tokenizer များကို နှိုင်းယှဉ်ခြင်း 

ဤနမူနာတွင် Mistral NeMo ၏ tokenization ကို Mistral Large နှင့် နှိုင်းယှဉ်လေ့လာပါမည်။ 

နမူနာနှစ်ခုလုံးတွင် တူညီသော prompt ကို အသုံးပြုသည်။ Mistral NeMo တွင် Tekken tokenizer ကို မိတ်ဆက်ခဲ့ပြီး၊ ၎င်းသည် ယခင် Mistral Large ဗားရှင်းများတွင် အသုံးပြုခဲ့သော SentencePiece tokenizer အဟောင်းထက် token နည်းပါးစွာ လိုအပ်သည်။ ယခု Mistral Large 3 တွင်လည်း Tekken ကို အသုံးပြုထားသောကြောင့် နမူနာနှစ်ခုလုံးမှ token အရေအတွက် တူညီစွာ ရရှိမည်ဖြစ်သည်။ 

> **မှတ်ချက်:** Mistral NeMo ကို Microsoft Foundry မော်ဒယ် catalog တွင် မရရှိနိုင်တော့ပါ။ အောက်ပါ tokenizer နမူနာများကို ဒေသတွင်းတွင် `mistral-common` package ကို အသုံးပြု၍ လုပ်ဆောင်သည်။ ၎င်းသည် မော်ဒယ်တစ်ခုစီ၏ tokenizer ဖိုင်ကို Hugging Face မှ ဒေါင်းလုဒ်လုပ်ပေးသောကြောင့် model deployment သို့မဟုတ် API key မလိုအပ်ပါ။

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

## ဤနေရာတွင် သင်ယူမှု မရပ်တန့်ပါ၊ ခရီးစဉ်ကို ဆက်လက်လိုက်ပါ

ဤသင်ခန်းစာကို ပြီးမြောက်ပြီးနောက် ကျွန်ုပ်တို့၏ [Generative AI Learning စုစည်းမှု](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ကို ကြည့်ရှုပြီး Generative AI ဆိုင်ရာ အသိပညာကို ဆက်လက်မြှင့်တင်ပါ။!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->