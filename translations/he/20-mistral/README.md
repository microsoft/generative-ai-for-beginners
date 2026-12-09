# בנייה עם מודלי Mistral 

## מבוא 

בשיעור הזה נעסוק בנושאים הבאים: 
- היכרות עם מודלי Mistral השונים 
- הבנת מקרי השימוש והתרחישים המתאימים לכל מודל 
- בחינת דוגמאות קוד שמציגות את התכונות הייחודיות של כל מודל. 

## מודלי Mistral 

בשיעור הזה נבחן 3 מודלי Mistral שונים: 
**Mistral Large**, **Mistral Small** ו-**Mistral Nemo**. 

Mistral Large ו-Mistral Small זמינים ב-[Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), והחיוב מתבצע לפי שימוש ישירות למנוי Azure שלכם. Mistral NeMo כבר אינו מוצע ב-Foundry, לכן בשיעור הזה נעשה שימוש רק במנגנון האסימונים שלו, שפועל באופן מקומי ללא קריאת API.

> **הערה:** GitHub Models הוצא משימוש בסוף יולי 2026, ולכן בשיעור הזה נעשה שימוש ב-Microsoft Foundry Models. לפניכם פרטים נוספים על השימוש ב-[Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ליצירת אבות טיפוס עם מודלי AI. 


## Mistral Large 3
Mistral Large 3 הוא כיום מודל הדגל של Mistral, והוא מיועד לשימוש ארגוני. ב-Microsoft Foundry הוא זמין עם מזהה המודל `Mistral-Large-3`.

> **הערה:** בגרסאות קודמות של השיעור הזה נעשה שימוש ב-Mistral Large 2 (`Mistral-large-2407`). המודל הזה ויורשו `Mistral-large-2411` הוצאו משימוש ב-Microsoft Foundry, ולכן הדוגמאות משתמשות כעת ב-Mistral Large 3.

בהשוואה לגרסאות קודמות של Mistral Large, המודל מציע
-  חלון הקשר גדול יותר — עד 256k אסימונים
-  משקולות פתוחות תחת רישיון Apache 2.0, תוך שימוש בארכיטקטורת תערובת מומחים דלילה (MoE)
-  ביצועים רב-לשוניים חזקים — השפות כוללות: אנגלית, צרפתית, גרמנית, ספרדית, איטלקית, פורטוגזית, הולנדית, רוסית, סינית, יפנית, קוריאנית, ערבית והינדית.

בזכות התכונות האלה, Mistral Large מצטיין ב-
- *יצירה מועשרת באחזור (RAG)* — הודות לחלון ההקשר הגדול יותר
- *קריאה לפונקציות* — למודל הזה יש יכולת מובנית לקריאה לפונקציות, שמאפשרת שילוב עם כלים חיצוניים וממשקי API. אפשר לבצע את הקריאות האלה במקביל או בזו אחר זו, בסדר עוקב. 
- *יצירת קוד* — המודל מצטיין ביצירת קוד ב-Python, Java, TypeScript ו-C++. 

### דוגמת RAG באמצעות Mistral Large 3 

בדוגמה הזאת, אנחנו משתמשים ב-Mistral Large 3 כדי להפעיל תבנית RAG על מסמך טקסט. השאלה כתובה בקוריאנית ושואלת על הפעילויות של המחבר לפני הקולג'. 

נעשה שימוש במודל Cohere Embed v4 (`embed-v-4-0`) כדי ליצור הטמעות של מסמך הטקסט ושל השאלה. בדוגמה הזאת, נעשה שימוש בחבילת Python בשם faiss לאחסון וקטורים. 

הדוגמאות שולחות קריאות אל Microsoft Foundry Models באמצעות חבילת Python `openai` (`pip install openai`), דרך נקודת הקצה `/openai/v1/` התואמת ל-OpenAI של משאב Foundry. 

ההנחיה שנשלחת למודל Mistral כוללת הן את השאלות והן את המקטעים שאוחזרו ודומים לשאלה. לאחר מכן המודל מספק תשובה בשפה טבעית. 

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
Mistral Small הוא מודל נוסף במשפחת המודלים של Mistral, בקטגוריית הפרימיום/הארגונית. כפי ששמו מרמז, זהו מודל שפה קטן (SLM). היתרונות של השימוש ב-Mistral Small הם: 
- חיסכון בעלויות בהשוואה למודלי LLM של Mistral, כמו Mistral Large ו-NeMo — ירידה של 80% במחיר
- שיהוי נמוך — תגובה מהירה יותר בהשוואה למודלי ה-LLM של Mistral
- גמישות — ניתן לפרוס אותו בסביבות שונות, עם פחות הגבלות על המשאבים הנדרשים. 


Mistral Small מתאים במיוחד ל: 
- משימות מבוססות טקסט, כגון סיכום, ניתוח סנטימנט ותרגום. 
- יישומים שבהם מתבצעות בקשות תכופות, בזכות יעילותו מבחינת עלות 
- משימות קוד עם שיהוי נמוך, כמו סקירת קוד והצעות קוד 

> **הערה:** המודל המקורי `Mistral-small` הוצא משימוש ב-Microsoft Foundry. הדוגמאות משתמשות ב-`mistral-small-2503` (Mistral Small 3.1). מודלים מוצאים משימוש עם הזמן, לכן בדקו את [לוח הזמנים להוצאת מודלים משימוש ב-Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) והשתמשו בגרסה העדכנית ביותר של Mistral Small שזמינה בקטלוג Foundry שלכם, אם המודל הזה הוצא משימוש.

## השוואה בין Mistral Small ל-Mistral Large 

כדי להציג את ההבדלים בשיהוי בין Mistral Small ל-Large, הריצו את התאים שלהלן. 

אתם אמורים לראות הבדל של 3–5 שניות בזמני התגובה. שימו לב גם לאורך התשובות ולסגנון שלהן, באותה הנחיה.  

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

Mistral NeMo הוא מודל פתוח שפורסם תחת רישיון Apache 2.0. 

הוא נחשב לשדרוג של מודל ה-LLM הקודם בקוד פתוח מבית Mistral, Mistral 7B. 

תכונות נוספות של מודל NeMo הן: 

- *מנגנון יעיל יותר לאסימונים:* המודל הזה משתמש במנגנון Tekken במקום ב-tiktoken הנפוץ יותר. הדבר מאפשר ביצועים טובים יותר בשפות רבות יותר ובעבודה עם קוד. 

- *כוונון עדין:* מודל הבסיס זמין לכוונון עדין. הדבר מאפשר גמישות רבה יותר במקרי שימוש שבהם ייתכן שיידרש כוונון עדין. 

- *קריאה מובנית לפונקציות* — כמו Mistral Large, גם המודל הזה אומן לקריאה לפונקציות. בכך הוא ייחודי, שכן הוא אחד ממודלי הקוד הפתוח הראשונים שעשו זאת. 


### השוואה בין מנגנוני אסימונים 

בדוגמה הזאת נבחן כיצד Mistral NeMo מטפל באסימונים בהשוואה ל-Mistral Large. 

שתי הדוגמאות משתמשות באותה הנחיה. Mistral NeMo הציג את מנגנון Tekken, שזקוק לפחות אסימונים ממנגנון SentencePiece הישן יותר, ששימש בגרסאות קודמות של Mistral Large. גם Mistral Large 3 משתמש כעת ב-Tekken, ולכן שתי הדוגמאות אמורות להחזיר את אותו מספר אסימונים. 

> **הערה:** Mistral NeMo כבר אינו מוצע בקטלוג המודלים של Microsoft Foundry. דוגמאות מנגנון האסימונים שלהלן פועלות באופן מקומי עם החבילה `mistral-common`, שמורידה את קובץ מנגנון האסימונים של כל מודל מ-Hugging Face, ולכן אין צורך בפריסת מודל או במפתח API.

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

## הלמידה לא נעצרת כאן, המשיכו במסע

לאחר השלמת השיעור הזה, בקרו באוסף [הלמידה של בינה מלאכותית גנרטיבית](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להעמיק את הידע שלכם בבינה מלאכותית גנרטיבית!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->