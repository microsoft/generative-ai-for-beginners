# البناء باستخدام نماذج Mistral 

## المقدمة 

ستغطي هذه الدرس: 
- استكشاف نماذج Mistral المختلفة 
- فهم حالات الاستخدام والسيناريوهات لكل نموذج 
- استكشاف عينات الشيفرة التي توضح الميزات الفريدة لكل نموذج. 

## نماذج Mistral 

في هذا الدرس، سوف نستكشف 3 نماذج مختلفة من Mistral: 
**Mistral Large**، **Mistral Small** و **Mistral Nemo**. 

يتوفر Mistral Large وMistral Small على [نماذج Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)، وتُحاسَب تكلفتهما حسب الاستخدام على اشتراكك في Azure. لم يعد Mistral NeMo متاحًا على Foundry، لذا يستخدم هذا الدرس أداة تقسيمه إلى رموز فقط، وهي تعمل محليًا دون إجراء استدعاء لواجهة برمجة التطبيقات.

> **ملاحظة:** أُوقِفت GitHub Models في نهاية يوليو 2026، لذا يستخدم هذا الدرس Microsoft Foundry Models. إليك مزيدًا من التفاصيل حول استخدام [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) لإنشاء نماذج أولية باستخدام نماذج الذكاء الاصطناعي. 


## ميسترال الكبير 3
يُعدّ Mistral Large 3 حاليًا النموذج الرائد من Mistral، وقد صُمّم للاستخدام المؤسسي. وهو متاح على Microsoft Foundry بمعرّف النموذج `Mistral-Large-3`.

> **ملاحظة:** استخدمت الإصدارات السابقة من هذا الدرس Mistral Large 2 (`Mistral-large-2407`). أُحيل هذا النموذج وخليفته `Mistral-large-2411` إلى التقاعد من Microsoft Foundry، لذا تستخدم الأمثلة الآن Mistral Large 3.

مقارنةً بالإصدارات السابقة من Mistral Large، يقدّم النموذج
-  نافذة سياق أكبر - تصل إلى 256 ألف رمز
-  أوزان مفتوحة بموجب رخصة Apache 2.0، باستخدام بنية مزيج الخبراء المتناثر (MoE)
-  أداء قوي متعدد اللغات - تشمل اللغات: الإنجليزية، والفرنسية، والألمانية، والإسبانية، والإيطالية، والبرتغالية، والهولندية، والروسية، والصينية، واليابانية، والكورية، والعربية، والهندية.

مع هذه الميزات، يتميز Mistral Large في 
- *التوليد المعزز بالاسترجاع (RAG)* - بسبب نافذة السياق الأكبر
- *استدعاء الوظائف* - هذا النموذج يحتوي على استدعاء وظائف أصلي يسمح بالاندماج مع الأدوات وواجهات برمجة التطبيقات الخارجية. يمكن إجراء هذه الاستدعاءات بالتوازي أو بالتسلسل الواحدة تلو الأخرى. 
- *توليد الشيفرة* - يتميز هذا النموذج في توليد البرمجة بـ Python و Java و TypeScript و C++. 

### مثال RAG باستخدام Mistral Large 3 

في هذا المثال، نستخدم Mistral Large 3 لتطبيق نمط RAG على مستند نصي. كُتب السؤال باللغة الكورية، ويسأل عن أنشطة المؤلف قبل الجامعة. 

يستخدم نموذج Cohere Embed v4 (`embed-v-4-0`) لإنشاء تضمينات للمستند النصي وللسؤال أيضًا. يستخدم هذا المثال حزمة Python ‏faiss كمخزن متجهات. 

تستدعي الأمثلة Microsoft Foundry Models باستخدام `openai` حزمة Python (`pip install openai`) من خلال مورد Foundry المتوافق مع OpenAI `/openai/v1/` نقطة النهاية. 

الحافز المرسل إلى نموذج Mistral يتضمن كلا من الأسئلة والقطع المسترجعة التي تشبه السؤال. ثم يقدم النموذج إجابة بلغة طبيعية. 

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
Mistral Small هو نموذج آخر في عائلة Mistral ضمن فئة النماذج المتميزة / المؤسسية. كما يوحي الاسم، هذا النموذج هو نموذج لغة صغير (SLM). مزايا استخدام Mistral Small هي: 
- توفير التكلفة مقارنة بنماذج LLM من Mistral مثل Mistral Large وNeMo - انخفاض سعر بنسبة 80%
- زمن استجابة منخفض - استجابة أسرع مقارنة بنماذج Mistral LLMs
- مرونة - يمكن نشره عبر بيئات مختلفة مع قيود أقل على الموارد المطلوبة. 


Mistral Small ممتاز لـ: 
- مهام تعتمد على النص مثل التلخيص، وتحليل المشاعر، والترجمة. 
- التطبيقات التي تتطلب طلبات متكررة بسبب كفاءته من حيث التكلفة 
- مهام الشيفرة بزمن استجابة منخفض مثل المراجعة واقتراحات الشيفرة 

> **ملاحظة:** تم إيقاف النموذج الأصلي `Mistral-small` في Microsoft Foundry. تستخدم الأمثلة `mistral-small-2503` (Mistral Small 3.1). يتم إيقاف النماذج بمرور الوقت، لذا راجع [جدول إيقاف نماذج Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) واستخدم أحدث نموذج Mistral Small متاح في كتالوج Foundry لديك إذا تم إيقاف هذا النموذج.

## مقارنة بين Mistral Small و Mistral Large 

لعرض الفروقات في زمن الاستجابة بين Mistral Small و Large، شغل الخلايا أدناه. 

يجب أن ترى فرقًا في أوقات الاستجابة يتراوح بين 3-5 ثوانٍ. لاحظ أيضًا طول الاستجابات والأسلوب على نفس الحافز.  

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

ميسترال نيمو نموذج مفتوح صدر بموجب ترخيص أباتشي 2.0. 

يُنظر إليه كترقية للنموذج المفتوح المصدر السابق من Mistral، Mistral 7B. 

بعض الميزات الأخرى لنموذج NeMo هي: 

- *تشغيل الترميز بشكل أكثر كفاءة:* يستخدم هذا النموذج مشفر Tekken بدلاً من المشفر الشائع الاستخدام tiktoken. هذا يسمح بأداء أفضل عبر لغات وشيفرات أكثر. 

- *التخصيص الدقيق (Finetuning):* النموذج الأساسي متاح للتخصيص الدقيق. هذا يوفر مرونة أكثر لحالات الاستخدام التي قد تحتاج إلى تخصيص. 

- *استدعاء الوظائف الأصلي* - مثل Mistral Large، تم تدريب هذا النموذج على استدعاء الوظائف. هذا يجعله فريدًا كونه واحدًا من أول النماذج مفتوحة المصدر التي تقوم بذلك. 


### مقارنة بين مشفرات النصوص (Tokenizers) 

في هذا المثال، سننظر إلى كيفية تعامل Mistral NeMo مع تشغيل الترميز مقارنة بـ Mistral Large. 

يستخدم كلا المثالين المطالبة نفسها. قدّم Mistral NeMo مُرمِّز Tekken، الذي يحتاج إلى رموز أقل من مُرمِّز SentencePiece الأقدم الذي استخدمته إصدارات Mistral Large السابقة. ويستخدم Mistral Large 3 الآن Tekken أيضًا، لذا يُفترض أن يُرجع كلا المثالين العدد نفسه من الرموز. 

> **ملاحظة:** لم يعد Mistral NeMo متاحًا في كتالوج نماذج Microsoft Foundry. تعمل عينات تقسيم الرموز أدناه محليًا باستخدام الحزمة `mistral-common`، التي تنزّل ملف تقسيم الرموز لكل نموذج من Hugging Face، لذا فهي لا تحتاج إلى نشر نموذج أو مفتاح API.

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

## التعلم لا يتوقف هنا، واصل الرحلة

بعد إنهاء هذا الدرس، اطلع على [مجموعة تعلم الذكاء الاصطناعي التوليدي](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) للاستمرار في رفع مستوى معرفتك بالذكاء الاصطناعي التوليدي!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->