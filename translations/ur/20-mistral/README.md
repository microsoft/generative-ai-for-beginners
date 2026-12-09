# میسٹرال ماڈلز کے ساتھ تعمیر کرنا

## تعارف

یہ سبق درج ذیل موضوعات کا احاطہ کرے گا:
- مختلف میسٹرال ماڈلز کی تلاش
- ہر ماڈل کے استعمال کے کیسز اور منظرناموں کو سمجھنا
- کوڈ نمونوں کا جائزہ لینا جو ہر ماڈل کی منفرد خصوصیات دکھاتے ہیں۔

## میسٹرال ماڈلز

اس سبق میں، ہم 3 مختلف میسٹرال ماڈلز کا جائزہ لیں گے:
**میسٹرال لارجر**, **میسٹرال اسمال**، اور **میسٹرال نیمو**۔

Mistral Large اور Mistral Small، [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) پر دستیاب ہیں، اور ان کا بل آپ کی Azure سبسکرپشن کو استعمال کے مطابق ادا کرنے کی بنیاد پر بھیجا جاتا ہے۔ Mistral NeMo اب Foundry پر پیش نہیں کیا جاتا، اس لیے اس سبق میں صرف اس کا ٹوکنائزر استعمال کیا گیا ہے، جو API کال کے بغیر مقامی طور پر چلتا ہے۔

> **نوٹ:** GitHub Models جولائی 2026 کے آخر میں بند کر دیا گیا، اس لیے اس سبق میں Microsoft Foundry Models استعمال کیے گئے ہیں۔ AI ماڈلز کے ساتھ پروٹوٹائپ بنانے کے لیے [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) کے استعمال کے بارے میں مزید تفصیلات یہاں موجود ہیں۔ 


## میسٹرال لارج 3
Mistral Large 3 اس وقت Mistral کا فلیگ شپ ماڈل ہے اور انٹرپرائز کے استعمال کے لیے ڈیزائن کیا گیا ہے۔ Microsoft Foundry پر یہ ماڈل ID `Mistral-Large-3` کے ساتھ دستیاب ہے۔

> **نوٹ:** اس سبق کے پہلے ورژنز میں Mistral Large 2 (`Mistral-large-2407`) استعمال کیا گیا تھا۔ اس ماڈل اور اس کے جانشین `Mistral-large-2411` کو Microsoft Foundry سے ریٹائر کر دیا گیا ہے، اس لیے اب نمونوں میں Mistral Large 3 استعمال کیا جاتا ہے۔

پہلے کے Mistral Large ورژنز کے مقابلے میں، یہ ماڈل پیش کرتا ہے
-  بڑا سیاق و سباق ونڈو - 256k ٹوکنز تک
-  اپاچی 2.0 لائسنس کے تحت اوپن ویٹس، جو اسپارس مکسچر آف ایکسپرٹس (MoE) آرکیٹیکچر استعمال کرتے ہیں
-  مضبوط کثیر لسانی کارکردگی - زبانوں میں شامل ہیں: انگریزی، فرانسیسی، جرمن، ہسپانوی، اطالوی، پرتگالی، ڈچ، روسی، چینی، جاپانی، کوریائی، عربی، اور ہندی۔

ان خصوصیات کے ساتھ، میسٹرال لارجر درج ذیل میں نمایاں ہے:
- *ریکٹرئیول اگمینٹیڈ جنریشن (RAG)* - بڑے کانٹیکسٹ ونڈو کی وجہ سے
- *فنکشن کالنگ* - اس ماڈل میں نیٹو فنکشن کالنگ ہے جو بیرونی ٹولز اور APIs کے انضمام کی اجازت دیتا ہے۔ یہ کالز متوازی یا ترتیب وار کی جا سکتی ہیں۔
- *کوڈ جنریشن* - یہ ماڈل Python، Java، TypeScript، اور C++ کی تخلیق میں مہارت رکھتا ہے۔

### Mistral Large 3 استعمال کرتے ہوئے RAG کی مثال 

اس مثال میں، ہم ایک متنی دستاویز پر RAG پیٹرن چلانے کے لیے Mistral Large 3 استعمال کر رہے ہیں۔ سوال کوریائی زبان میں لکھا گیا ہے اور مصنف کی کالج سے پہلے کی سرگرمیوں کے بارے میں پوچھتا ہے۔ 

یہ Cohere Embed v4 ماڈل (`embed-v-4-0`) استعمال کرتے ہوئے متن کی دستاویز اور سوال، دونوں کی ایمبیڈنگز بناتا ہے۔ اس مثال میں، یہ faiss Python پیکیج کو ویکٹر اسٹور کے طور پر استعمال کرتا ہے۔ 

یہ نمونے Microsoft Foundry Models کو `openai` پائتھن پیکیج (`pip install openai`) کے ذریعے Foundry ریسورس کے OpenAI-compatible `/openai/v1/` endpoint پر کال کرتے ہیں۔ 

میسٹرال ماڈل کو بھیجے جانے والا پرامپٹ سوالات اور بازیافت کیے گئے ایسے ٹکڑوں پر مشتمل ہوتا ہے جو سوال کے مشابہ ہوتے ہیں۔ ماڈل پھر قدرتی زبان میں جواب فراہم کرتا ہے۔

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

## میسٹرال اسمال
میسٹرال اسمال میسٹرال فیملی کا ایک اور ماڈل ہے جو پریمیئر/انٹرپرائز زمرے میں آتا ہے۔ جیسا کہ نام سے ظاہر ہے، یہ ماڈل ایک چھوٹا زبان ماڈل (SLM) ہے۔ میسٹرال اسمال کے استعمال کے فائدے یہ ہیں کہ یہ:
- میسٹرال کے بڑے LLMs جیسے میسٹرال لارجر اور نی مو کے مقابلے میں قیمت میں بچت - 80٪ کمی
- کم تاخیر - میسٹرال LLMs کے مقابلے میں تیز تر جواب دہی
- لچکدار - مختلف ماحول میں کم وسائل کی پابندیوں کے ساتھ تعینات کیا جا سکتا ہے۔


میسٹرال اسمال کے لیے بہترین ہیں:
- متن پر مبنی کام جیسے خلاصہ سازی، جذبات کا تجزیہ اور ترجمہ۔
- ایسے اطلاقات جہاں بار بار درخواستیں کی جاتی ہیں کیونکہ یہ لاگت کے اعتبار سے مؤثر ہے
- کم تاخیر والے کوڈ کے کام جیسے کوڈ کا جائزہ اور کوڈ تجاویز

> **نوٹ:** اصل `Mistral-small` ماڈل Microsoft Foundry سے ریٹائر ہو چکا ہے۔ نمونوں میں `mistral-small-2503` (Mistral Small 3.1) استعمال کیا گیا ہے۔ ماڈلز وقت کے ساتھ ریٹائر ہوتے رہتے ہیں، اس لیے [Foundry میں ماڈلز کی ریٹائرمنٹ کا شیڈول](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) دیکھیں اور اگر یہ ماڈل ریٹائر ہو چکا ہے تو اپنے Foundry کیٹلاگ میں دستیاب جدید ترین Mistral Small استعمال کریں۔

## میسٹرال اسمال اور میسٹرال لارجر کا موازنہ

میسٹرال اسمال اور لارجر کے درمیان تاخیر کے فرق کو دکھانے کے لیے، نیچے دیے گئے سیلز چلائیں۔

آپ کو ردعمل کے اوقات میں 3-5 سیکنڈ کا فرق نظر آئے گا۔ اسی پرامپٹ پر جواب کی لمبائی اور انداز پر بھی غور کریں۔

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

## میسٹرال نیمو

Mistral NeMo ایک اوپن ماڈل ہے، جو Apache 2.0 لائسنس کے تحت جاری کیا گیا ہے۔ 

اسے میسٹرال کے پہلے اوپن سورس LLM، میسٹرال 7B کی اپ گریڈ کے طور پر دیکھا جاتا ہے۔

نیمو ماڈل کی کچھ دیگر خصوصیات یہ ہیں:

- *زیادہ مؤثر ٹوکنائزیشن:* یہ ماڈل عام طور پر استعمال ہونے والے tiktoken کے بجائے Tekken ٹوکنائزر استعمال کرتا ہے۔ اس سے زیادہ زبانوں اور کوڈ پر بہتر کارکردگی ممکن ہوتی ہے۔

- *فن ٹیوننگ:* بیس ماڈل فن ٹیوننگ کے لیے دستیاب ہے۔ اس سے ایسے استعمال کے معاملات کے لیے زیادہ لچک ملتی ہے جہاں فن ٹیوننگ کی ضرورت ہو سکتی ہے۔

- *نیٹو فنکشن کالنگ* - میسٹرال لارجر کی طرح، اس ماڈل کو فنکشن کالنگ پر تربیت دی گئی ہے۔ یہ اسے پہلی اوپن سورس ماڈلز میں سے ایک بناتا ہے جو یہ خصوصیت رکھتا ہے۔


### ٹوکنائزرز کا موازنہ

اس نمونے میں، ہم دیکھیں گے کہ میسٹرال نیمو میسٹرال لارجر کے مقابلے میں ٹوکنائزیشن کو کیسے ہینڈل کرتا ہے۔

دونوں نمونے ایک ہی پرامپٹ لیتے ہیں۔ Mistral NeMo نے Tekken ٹوکنائزر متعارف کرایا، جسے Mistral Large کے پہلے کے ورژنز میں استعمال ہونے والے پرانے SentencePiece ٹوکنائزر کے مقابلے میں کم ٹوکنز درکار ہوتے ہیں۔ Mistral Large 3 بھی اب Tekken استعمال کرتا ہے، اس لیے آپ کو دونوں نمونوں سے ٹوکنز کی یکساں تعداد ملنی چاہیے۔ 

> **نوٹ:** Mistral NeMo اب Microsoft Foundry ماڈل کیٹلاگ میں دستیاب نہیں ہے۔ نیچے دیے گئے ٹوکنائزر کے نمونے `mistral-common` پیکیج کے ساتھ مقامی طور پر چلتے ہیں، جو ہر ماڈل کی ٹوکنائزر فائل Hugging Face سے ڈاؤن لوڈ کرتا ہے، اس لیے انہیں ماڈل کی تعیناتی یا API key کی ضرورت نہیں ہوتی۔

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

## سیکھنا یہاں ختم نہیں ہوتا، سفر جاری رکھیں

اس سبق کو مکمل کرنے کے بعد، ہمارا [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) دیکھیں تاکہ اپنے جنریٹو AI کے علم کو مزید بڑھا سکیں!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->