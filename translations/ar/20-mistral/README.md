# البناء باستخدام نماذج Mistral 

## مقدمة 

سيتناول هذا الدرس ما يلي: 
- استكشاف نماذج Mistral المختلفة 
- فهم حالات الاستخدام والسيناريوهات المناسبة لكل نموذج 
- استكشاف أمثلة برمجية توضّح الميزات الفريدة لكل نموذج. 

## نماذج Mistral 

في هذا الدرس، سنستكشف 3 نماذج مختلفة من Mistral: 
**Mistral Large**, **Mistral Small** و **Mistral Nemo**. 

تحتاج تمارين Mistral المستضافة أدناه إلى تحديث دورة حياتها قبل استخدامها طوال فترة المراجعة البالغة ستة أشهر. ووفقًا للتحقق بتاريخ **11 ديسمبر 2026**, `Mistral-Large-3` فهو في مرحلة المعاينة، ولم يُعلن عن موعد لإيقافه، بينما `mistral-small-2503` متوقف بالفعل، وسيُحال إلى التقاعد في **15 فبراير 2027**. راجع [مراجعة دورة حياة موفر الخدمة](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) قبل النشر.

ستظل خيارات نماذج التوليد كما هي إلى أن يتم التحقق من بديل متوافق من Mistral. ويستخدم البديل المقترح لـ Small، `mistralai-mistral-small-4-119b-2603`، موارد الحوسبة المُدارة. ويوثّق [دليل موارد الحوسبة المُدارة](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) صيغة الطلب نفسها، لكن يجب أن تستخدم الطلبات `/openai/v1/` اسم نشر **بدلًا من معرّف النموذج في الكتالوج. ولا تثبت صيغة واجهة API المشتركة هذه سلوك أخذ العينات لهذا النموذج بعينه أو استمرار دعمه حتى**, 11 يونيو 2027 **لإتاحة التمرين المستضاف، يحتاج أحد المسؤولين عن الصيانة إلى نموذج Mistral معتمد**.

وإصدار وقالب تشغيل، وحصة لمسرّع الحوسبة المُدارة، وميزانية للاستدلال، وأدلة على دورة الحياة لمسار الاستضافة هذا. تُحتسب رسوم الحوسبة المُدارة مقابل المسرّعات المخصصة، كما تختلف مسؤوليات تصفية المحتوى فيها عن العرض المستضاف الحالي؛ فلا تخصص موارد لها لمجرد تشغيل اسم النموذج القديم./هو أيضًا في مرحلة المعاينة وفق الجدول الذي تم التحقق منه، لذا فهو ليس بديلًا موثقًا لفترة ستة أشهر. أما تمارين أداة ترميز NeMo `mistral-large-4-latest` Large المحلية/فهي منفصلة: إيقاف عرض مستضاف لا يعني إيقاف ملفات أداة الترميز التي تم تنزيلها.

يتضمن كتالوج Foundry Local `mistral-nemo-12b-instruct`. وفي 11 ديسمبر 2026،
نزّلنا نسخته المخصصة لوحدة المعالجة المركزية، بحجم `mistral-nemo-12b-instruct-generic-cpu:1` (نحو
7 GB)واختبرناها باستخدام Foundry Local CLI 0.14.0 وحزمة وقت التشغيل 2.4.1. وقد
استجابت لمطالبة قصيرة وترجمت عبارة إلى الإسبانية. أما الطلب الذي
أرفق للنموذج أداة دالة فقد أخفق بخطأ من الخادم، لذا لا تعتمد على
استدعاء الأدوات محليًا باستخدام هذه النسخة في ذلك الإصدار. ولا تثبت هذه الفحوصات القصيرة
صحة المقارنة بين Large و/Small أو تمرين الاسترجاع الكامل. وتفصل
[مصفوفة التوافق المحلية](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
هذه القيود المتعلقة بالقدرات ودورة الحياة.

> **ملاحظة:** أُوقفت GitHub Models في نهاية يوليو 2026، لذا يستخدم هذا الدرس Microsoft Foundry Models. إليك مزيدًا من التفاصيل حول استخدام [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) لإنشاء نماذج أولية باستخدام نماذج الذكاء الاصطناعي. 


## Mistral Large 3
يُعد Mistral Large 3 حاليًا النموذج الرائد من Mistral، وقد صُمم للاستخدام المؤسسي. وهو متاح على Microsoft Foundry بمعرّف النموذج `Mistral-Large-3`.

> **ملاحظة:** استخدمت إصدارات سابقة من هذا الدرس Mistral Large 2 (`Mistral-large-2407`). وقد أُوقف هذا النموذج وخليفته `Mistral-large-2411` من Microsoft Foundry، لذا تستخدم الأمثلة الآن Mistral Large 3.

مقارنةً بإصدارات Mistral Large السابقة، يقدم النموذج
-  نافذة سياق أكبر — تصل إلى 256k رمزًا
-  أوزان مفتوحة بموجب ترخيص Apache 2.0، باستخدام بنية خليط خبراء متناثر (MoE) الأوزان
-  أداء قوي متعدد اللغات — تشمل اللغات: الإنجليزية والفرنسية والألمانية والإسبانية والإيطالية والبرتغالية والهولندية والروسية والصينية واليابانية والكورية والعربية والهندية.

وبفضل هذه الميزات، يتفوق Mistral Large في 
- *التوليد المعزز بالاسترجاع (RAG)* — بفضل نافذة السياق الأكبر
- *استدعاء الدوال* — يتضمن هذا النموذج استدعاءً أصليًا للدوال، ما يتيح التكامل مع الأدوات وواجهات API الخارجية. ويمكن إجراء هذه الاستدعاءات بالتوازي أو بالتتابع، واحدًا تلو الآخر. 
- *توليد التعليمات البرمجية* — يتفوق هذا النموذج في توليد التعليمات البرمجية بلغات Python وJava وTypeScript وC++. 

### مثال على RAG باستخدام Mistral Large 3 

في هذا المثال، نستخدم Mistral Large 3 لتنفيذ نمط RAG على مستند نصي. كُتب السؤال بالكورية، ويسأل عن أنشطة المؤلف قبل الالتحاق بالجامعة. 

ويستخدم `text-embedding-3-small` (إصدار Azure `1`) لإنشاء تضمينات للمستند والسؤال. إن **التضمين** قائمة من الأرقام تمثل معنى النص؛ إذ تبحث FAISS في هذه القوائم عن مقاطع متشابهة. وهذا يحل محل عرض Cohere المستضاف `embed-v-4-0` الذي سيتوقف في **1 يونيو 2027**, من دون تغيير تمرين توليد Mistral.

انشر نموذج التضمين في مورد Foundry نفسه، واضبط `AZURE_INFERENCE_EMBEDDINGS_MODEL` على اسم النشر الخاص به. أعد تشغيل خلية الاسترجاع بأكملها لإعادة إنشاء **جميع** متجهات المستند والاستعلام وإعادة بناء الفهرس. حتى عندما ينتج نموذجان العدد نفسه من القيم، لا يمكن استخدام متجهاتهما بالتبادل. ولا يحل هذا التغيير في التضمين مشكلة عائق دورة حياة توليد Mistral.

تستدعي الأمثلة Microsoft Foundry Models باستخدام حزمة `openai` Python (`pip install openai`) عبر نقطة النهاية المتوافقة مع OpenAI الخاصة بمورد Foundry `/openai/v1/` . 

تتضمن المطالبة المرسلة إلى نموذج Mistral الأسئلة والمقاطع المسترجعة المشابهة للسؤال. ثم يقدم النموذج إجابة بلغة طبيعية. 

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
Mistral Small نموذج آخر من عائلة نماذج Mistral ضمن الفئة/المؤسسية المتميزة. وكما يوحي اسمه، فهو نموذج لغوي صغير (SLM). ومن مزايا استخدام Mistral Small أنه: 
- أقل تكلفةً مقارنةً بنماذج Mistral اللغوية الكبيرة مثل Mistral Large وNeMo — إذ ينخفض السعر بنسبة 80%
- منخفض زمن الاستجابة — استجابة أسرع مقارنةً بنماذج Mistral اللغوية الكبيرة
- مرن — يمكن نشره في بيئات مختلفة مع قيود أقل على الموارد المطلوبة. 


يُعد Mistral Small مناسبًا لما يلي: 
- المهام النصية مثل التلخيص وتحليل المشاعر والترجمة. 
- التطبيقات التي تتلقى طلبات متكررة، بفضل فعاليته من حيث التكلفة 
- مهام التعليمات البرمجية منخفضة زمن الاستجابة، مثل المراجعة واقتراحات التعليمات البرمجية 

> **عائق دورة الحياة:** `mistral-small-2503` أُوقف في **9 أكتوبر 2026** وسيُحال إلى التقاعد في **15 فبراير 2027**. لا تبدأ نشرًا جديدًا لهذا التمرين. تحقق من [جدول تقاعد النماذج في Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)؛ إذ يجب أن يحافظ البديل على هدف Mistral لهذه المقارنة وأن يكون عقد واجهة API الخاص به قد خضع للتحقق.

## مقارنة Mistral Small وMistral Large 

لإظهار الفروق في زمن الاستجابة بين Mistral Small وLarge، شغّل الخلايا أدناه. 

من المفترض أن تلاحظ فرقًا في أوقات الاستجابة يتراوح بين 3 و5 ثوانٍ. ولاحظ أيضًا أطوال الاستجابات وأسلوبها عند استخدام المطالبة نفسها.  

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

Mistral NeMo نموذج مفتوح صدر بموجب ترخيص Apache 2.0. 

ويُنظر إليه على أنه ترقية لنموذج Mistral اللغوي الكبير مفتوح المصدر الأقدم، Mistral 7B. 

ومن الميزات الأخرى لنموذج NeMo: 

- *ترميز أكثر كفاءة:* يستخدم هذا النموذج أداة ترميز Tekken بدلًا من tiktoken الأكثر شيوعًا. وهذا يتيح أداءً أفضل مع مزيد من اللغات والتعليمات البرمجية. 

- *الضبط الدقيق:* النموذج الأساسي متاح للضبط الدقيق. وهذا يوفر مرونة أكبر لحالات الاستخدام التي قد تتطلب ضبطًا دقيقًا. 

- *استدعاء الدوال:* درّبت Mistral نموذج NeMo على استدعاء الدوال، ما يعني أن بإمكان النموذج أن يطلب من التعليمات البرمجية تشغيل أداة. ويجب أن تدعم بيئة التشغيل لديك استدعاءات الأدوات أيضًا. وفي هذه المراجعة، رفض Foundry Local طلبًا لاستخدام أداة دالة مع نسخة NeMo المخصصة لوحدة المعالجة المركزية، لذا اختبر إعدادك أولًا.


### مقارنة أدوات الترميز 

في هذا المثال، سنلقي نظرة على كيفية تعامل Mistral NeMo مع الترميز مقارنةً بـ Mistral Large. 

يستخدم كلا المثالين المطالبة نفسها. وقد قدم Mistral NeMo أداة ترميز Tekken، التي تحتاج إلى رموز أقل من أداة ترميز SentencePiece الأقدم المستخدمة في إصدارات Mistral Large السابقة. ويستخدم Mistral Large 3 الآن Tekken أيضًا، لذا من المفترض أن يُظهر المثالان العدد نفسه من الرموز. 

> **ملاحظة:** لم يعد Mistral NeMo متاحًا في كتالوج نماذج Microsoft Foundry. وتُشغّل أمثلة الترميز أدناه محليًا باستخدام الحزمة `mistral-common` التي تنزّل ملف أداة الترميز لكل نموذج من Hugging Face، لذا فهي لا تحتاج إلى نشر نموذج أو مفتاح API.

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

## لا يتوقف التعلم هنا؛ تابع رحلتك

بعد إكمال هذا الدرس، تفقّد [مجموعة تعلم الذكاء الاصطناعي التوليدي](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) لمواصلة تعزيز معارفك في الذكاء الاصطناعي التوليدي!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->