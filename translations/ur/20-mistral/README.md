# Mistral ماڈلز کے ساتھ تعمیر 

## تعارف 

اس سبق میں شامل ہوگا: 
- Mistral کے مختلف ماڈلز کا جائزہ 
- ہر ماڈل کے استعمالات اور منظرناموں کو سمجھنا 
- ایسے کوڈ نمونوں کا جائزہ جو ہر ماڈل کی منفرد خصوصیات دکھاتے ہیں۔ 

## Mistral ماڈلز 

اس سبق میں، ہم Mistral کے 3 مختلف ماڈلز کا جائزہ لیں گے: 
**Mistral Large**, **Mistral Small** اور **Mistral Nemo**. 

ذیل میں دی گئی ہوسٹ کردہ Mistral مشقوں کو چھ ماہ کے جائزے کی مدت میں استعمال کرنے سے پہلے لائف سائیکل کی تازہ کاری درکار ہے۔ جیسا کہ **11 دسمبر 2026**, `Mistral-Large-3` کو جانچا گیا، یہ پیش نظارہ حالت میں ہے اور اس کی ریٹائرمنٹ کی کوئی تاریخ شائع نہیں ہوئی، جبکہ `mistral-small-2503` پہلے ہی فرسودہ قرار دیا جا چکا ہے اور اسے **15 فروری 2027**. پر ریٹائر کیا جائے گا۔ تعیناتی سے پہلے [فراہم کنندہ کے لائف سائیکل کا جائزہ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) دیکھیں۔

مطابقت رکھنے والے Mistral متبادل کی تصدیق ہونے تک جنریشن ماڈل کے انتخاب میں کوئی تبدیلی نہیں ہوگی۔ تجویز کردہ Small متبادل، `mistralai-mistral-small-4-119b-2603`، منظم کمپیوٹ استعمال کرتا ہے۔ [منظم کمپیوٹ گائیڈ](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) اسی `/openai/v1/` درخواست کی ساخت **کی وضاحت کرتی ہے، لیکن درخواستوں میں کیٹلاگ ماڈل ID کے بجائے**, ڈیپلائمنٹ کا نام **استعمال کرنا ضروری ہے۔ API کی یہ مشترکہ ساخت اس مخصوص ماڈل کے سیمپلنگ رویے یا**.

11 جون 2027/تک اس کی معاونت کی ضمانت نہیں دیتی۔ `mistral-large-4-latest` ہوسٹ کردہ مشق کو ممکن بنانے کے لیے، ایک نگران کو منظور شدہ Mistral ماڈل/ورژن اور رن ٹائم ٹیمپلیٹ، منظم کمپیوٹ ایکسلریٹر کوٹا، انفرنس بجٹ، اور اس ہوسٹنگ طریقے کے لائف سائیکل کے شواہد درکار ہیں۔ منظم کمپیوٹ میں مختص ایکسلریٹرز کے حساب سے بل آتا ہے اور موجودہ ہوسٹ کردہ پیشکش کے مقابلے میں مواد کی فلٹرنگ کی ذمہ داریاں مختلف ہیں؛ صرف پرانے ماڈل کا نام چلانے کے لیے اسے فراہم نہ کریں۔

بھی جانچے گئے شیڈول میں پیش نظارہ حالت میں ہے، اس لیے یہ چھ ماہ کا دستاویزی متبادل نہیں ہے۔ مقامی NeMo `mistral-nemo-12b-instruct`Large ٹوکنائزر کی مشقیں اس سے الگ ہیں: کسی ہوسٹ کردہ پیشکش کی ریٹائرمنٹ سے ڈاؤن لوڈ کی گئی ٹوکنائزر فائلیں ریٹائر نہیں ہوتیں۔
Foundry Local کے کیٹلاگ میں `mistral-nemo-12b-instruct-generic-cpu:1` (شامل ہے۔ 11 دسمبر 2026 کو
ہم نے اس کا CPU ورژن، تقریباً)7 GB
ڈاؤن لوڈ کیا اور اسے Foundry Local CLI 0.14.0 اور رن ٹائم پیکیج 2.4.1 کے ساتھ آزمایا۔ اس نے ایک مختصر پرامپٹ کا جواب دیا اور ایک فقرے کا ہسپانوی میں ترجمہ کیا۔ ایسی درخواست جس میں ماڈل کو فنکشن ٹول استعمال کرنے کی پیشکش کی گئی،
سرور کی خرابی سے ناکام ہوگئی، لہٰذا اس ریلیز میں اس ورژن کے ساتھ مقامی ٹول کالنگ پر انحصار نہ کریں۔ یہ مختصر جانچیں
Large اور
Small کے موازنے یا مکمل بازیافت مشق کی توثیق نہیں کرتیں۔/مقامی مطابقت میٹرکس
[صلاحیت اور لائف سائیکل کی ان حدود کو الگ الگ بیان کرتی ہے۔](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
نوٹ

> **GitHub Models جولائی 2026 کے آخر میں ریٹائر کر دیا گیا تھا، اس لیے اس سبق میں Microsoft Foundry Models استعمال کیے گئے ہیں۔ AI ماڈلز کے ساتھ پروٹوٹائپ بنانے کے لیے:** Microsoft Foundry Models [استعمال کرنے کی مزید تفصیلات یہاں ہیں۔](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) Mistral Large 3 


## Mistral Large 3 فی الحال Mistral کا نمایاں ترین ماڈل ہے اور اسے انٹرپرائز استعمال کے لیے ڈیزائن کیا گیا ہے۔ Microsoft Foundry پر یہ ماڈل ID کے ساتھ دستیاب ہے
نوٹ `Mistral-Large-3`.

> **اس سبق کے پہلے کے ورژنز میں Mistral Large 2 استعمال کیا جاتا تھا:** ۔ وہ ماڈل اور اس کا جانشین (`Mistral-large-2407`)Microsoft Foundry سے ریٹائر کر دیے گئے ہیں، اس لیے اب نمونوں میں Mistral Large 3 استعمال ہوتا ہے۔ `Mistral-large-2411` پہلے کے Mistral Large ورژنز کے مقابلے میں، یہ ماڈل پیش کرتا ہے

زیادہ بڑا سیاقی ونڈو — 256k ٹوکن تک
-  Apache 2.0 لائسنس کے تحت اوپن ویٹس، جو Sparse Mixture-of-Experts
-  MoE (آرکیٹیکچر استعمال کرتا ہے) کثیر لسانی کارکردگی مضبوط — زبانوں میں انگریزی، فرانسیسی، جرمن، ہسپانوی، اطالوی، پرتگالی، ڈچ، روسی، چینی، جاپانی، کوریائی، عربی اور ہندی شامل ہیں۔
-  ان خصوصیات کے باعث، Mistral Large ان کاموں میں بہترین ہے

بازیافت سے تقویت یافتہ جنریشن 
- *RAG (— بڑے سیاقی ونڈو کی بدولت)* فنکشن کالنگ
- *— اس ماڈل میں مقامی فنکشن کالنگ موجود ہے، جو بیرونی ٹولز اور APIs کے ساتھ انضمام ممکن بناتی ہے۔ یہ کالز متوازی طور پر بھی کی جا سکتی ہیں یا ایک کے بعد ایک، ترتیب وار بھی۔* کوڈ جنریشن 
- *— یہ ماڈل Python، Java، TypeScript اور C++ کوڈ بنانے میں بہترین ہے۔* Mistral Large 3 کے ساتھ RAG کی مثال 

### اس مثال میں، ہم ایک متنی دستاویز پر RAG پیٹرن چلانے کے لیے Mistral Large 3 استعمال کر رہے ہیں۔ سوال کوریائی زبان میں لکھا گیا ہے اور مصنف کی کالج جانے سے پہلے کی سرگرمیوں کے بارے میں پوچھتا ہے۔ 

یہ استعمال کرتا ہے 

Azure ورژن `text-embedding-3-small` (دستاویز اور سوال دونوں کی ایمبیڈنگز بنانے کے لیے۔ ایک `1`) ایمبیڈنگ **اعداد کی ایک فہرست ہوتی ہے جو متن کے معنی کی نمائندگی کرتی ہے؛ FAISS ان فہرستوں میں ملتے جلتے اقتباسات تلاش کرتا ہے۔ یہ ہوسٹ کردہ Cohere** پیشکش کی جگہ استعمال ہوتا ہے، جو `embed-v-4-0` 1 جون 2027 **کو ریٹائر ہو رہی ہے، اور Mistral جنریشن مشق میں کوئی تبدیلی نہیں کرتا۔**, ایمبیڈنگ ماڈل اسی Foundry ریسورس میں تعینات کریں اور

کو اس کے ڈیپلائمنٹ نام پر سیٹ کریں۔ تمام `AZURE_INFERENCE_EMBEDDINGS_MODEL` دستاویزی اور سوالی ویکٹر دوبارہ بنانے اور انڈیکس ازسرِنو تشکیل دینے کے لیے بازیافت کا پورا سیل دوبارہ چلائیں۔ دو ماڈل یکساں تعداد میں اقدار پیدا کریں تب بھی ان کے ویکٹر ایک دوسرے کے متبادل نہیں ہوتے۔ ایمبیڈنگ میں یہ تبدیلی Mistral جنریشن کے لائف سائیکل کی رکاوٹ دور نہیں کرتی۔ **نمونے Microsoft Foundry Models کو** Python پیکیج

کے ذریعے Foundry ریسورس کے OpenAI سے مطابقت رکھنے والے `openai` اینڈ پوائنٹ (`pip install openai`) کے ساتھ استعمال کرتے ہیں۔ `/openai/v1/` Mistral ماڈل کو بھیجے گئے پرامپٹ میں سوالات اور ان سے ملتے جلتے بازیافت شدہ حصے، دونوں شامل ہوتے ہیں۔ پھر ماڈل فطری زبان میں جواب دیتا ہے۔ 

Mistral Small 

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

## Mistral Small انٹرپرائز کے ممتاز 
زمرے میں Mistral ماڈلز کے خاندان کا ایک اور ماڈل ہے۔ نام سے ظاہر ہے کہ یہ ایک چھوٹا زبان ماڈل/SLM (ہے۔ Mistral Small استعمال کرنے کے فوائد یہ ہیں:)Mistral Large اور NeMo جیسے Mistral LLMs کے مقابلے میں کم خرچ — قیمت میں 80% کمی 
- کم تاخیر — Mistral کے LLMs کے مقابلے میں تیز تر جواب
- لچک دار — مطلوبہ وسائل پر کم پابندیوں کے ساتھ مختلف ماحول میں تعینات کیا جا سکتا ہے۔
- Mistral Small ان کاموں کے لیے بہترین ہے: 


متنی کام، مثلاً خلاصہ سازی، جذبات کا تجزیہ اور ترجمہ۔ 
- لاگت کی کفایت کے باعث ایسی ایپلی کیشنز جن میں بار بار درخواستیں کی جاتی ہیں 
- جائزے اور کوڈ کی تجاویز جیسے کم تاخیر والے کوڈ کے کام 
- لائف سائیکل کی رکاوٹ 

> **کو 9 اکتوبر 2026 کو فرسودہ قرار دیا گیا تھا:** `mistral-small-2503` اور اسے **15 فروری 2027** کو ریٹائر کیا جائے گا۔ اس مشق کے لیے نئی تعیناتی شروع نہ کریں۔ **Foundry ماڈل کی ریٹائرمنٹ کا شیڈول**. دیکھیں؛ متبادل کو اس موازنے کا Mistral مقصد برقرار رکھنا اور اس کے API معاہدے کی تصدیق شدہ ہونا ضروری ہے۔ [Mistral Small اور Mistral Large کا موازنہ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)Mistral Small اور Large کے درمیان تاخیر کا فرق دکھانے کے لیے، ذیل کے سیلز چلائیں۔

## آپ کو جوابی وقت میں 3 سے 5 سیکنڈ کا فرق نظر آنا چاہیے۔ اسی پرامپٹ کے جوابات کی طوالت اور انداز بھی نوٹ کریں۔ 

Mistral NeMo 

Mistral NeMo ایک اوپن ماڈل ہے جو Apache 2.0 لائسنس کے تحت جاری کیا گیا ہے۔  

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

## اسے Mistral کے پہلے اوپن سورس LLM، Mistral 7B کی بہتری سمجھا جاتا ہے۔

NeMo ماڈل کی کچھ دیگر خصوصیات یہ ہیں: 

زیادہ مؤثر ٹوکنائزیشن 

یہ ماڈل عام طور پر استعمال ہونے والے tiktoken کے بجائے Tekken ٹوکنائزر استعمال کرتا ہے۔ اس سے زیادہ زبانوں اور کوڈ میں بہتر کارکردگی حاصل ہوتی ہے۔ 

- *فائن ٹیوننگ:* بنیادی ماڈل فائن ٹیوننگ کے لیے دستیاب ہے۔ اس سے ایسے استعمال کے معاملات میں زیادہ لچک ملتی ہے جہاں فائن ٹیوننگ درکار ہو سکتی ہے۔ 

- *فنکشن کالنگ:* Mistral نے NeMo کو فنکشن کالنگ کے لیے تربیت دی ہے، یعنی ماڈل آپ کے کوڈ سے کسی ٹول کو چلانے کی درخواست کر سکتا ہے۔ آپ کے رن ٹائم کو بھی ٹول کالز کی معاونت کرنا ہوگی۔ اس جائزے میں، Foundry Local نے NeMo کے CPU ورژن کے لیے فنکشن ٹول کی درخواست مسترد کر دی، اس لیے پہلے اپنے سیٹ اپ کی جانچ کریں۔ 

- *ٹوکنائزرز کا موازنہ:* اس نمونے میں، ہم دیکھیں گے کہ Mistral NeMo، Mistral Large کے مقابلے میں ٹوکنائزیشن کیسے کرتا ہے۔


### دونوں نمونے ایک ہی پرامپٹ لیتے ہیں۔ Mistral NeMo میں Tekken ٹوکنائزر متعارف کرایا گیا، جسے Mistral Large کے پہلے ورژنز میں استعمال ہونے والے پرانے SentencePiece ٹوکنائزر کے مقابلے میں کم ٹوکن درکار ہوتے ہیں۔ Mistral Large 3 بھی اب Tekken استعمال کرتا ہے، اس لیے دونوں نمونوں سے یکساں تعداد میں ٹوکن ملنے چاہییں۔ 

نوٹ 

Mistral NeMo اب Microsoft Foundry کے ماڈل کیٹلاگ میں پیش نہیں کیا جاتا۔ ذیل کے ٹوکنائزر نمونے مقامی طور پر 

> **پیکیج:** کے ساتھ چلتے ہیں، جو Hugging Face سے ہر ماڈل کی ٹوکنائزر فائل ڈاؤن لوڈ کرتا ہے؛ اس لیے انہیں ماڈل کی تعیناتی یا API کلید درکار نہیں۔ `mistral-common` سیکھنے کا سفر یہیں ختم نہیں ہوتا، آگے بڑھتے رہیں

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

## یہ سبق مکمل کرنے کے بعد، ہمارا

Generative AI Learning مجموعہ [دیکھیں تاکہ Generative AI کے بارے میں اپنا علم مزید بڑھا سکیں!](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) مزید سیکھنے کے لیے!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->