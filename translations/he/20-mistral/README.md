# בנייה באמצעות מודלי Mistral 

## מבוא 

בשיעור הזה נעסוק בנושאים הבאים: 
- בחינת מודלי Mistral השונים 
- הבנת מקרי השימוש והתרחישים המתאימים לכל מודל 
- בחינת דוגמאות קוד שמציגות את התכונות הייחודיות של כל מודל. 

## מודלי Mistral 

בשיעור הזה נבחן שלושה מודלים שונים של Mistral: 
**Mistral Large**, **Mistral Small** ו- **Mistral Nemo**. 

תרגילי Mistral המתארחים להלן זקוקים לעדכון מחזור חיים לפני שאפשר יהיה להשתמש בהם במהלך חלון הסקירה בן ששת החודשים. לפי הבדיקה שנערכה ב- **11 בדצמבר 2026**, `Mistral-Large-3` נמצא בתצוגה מקדימה ללא תאריך פרישה שפורסם, ו- `mistral-small-2503` כבר הוצא משימוש ויפרוש ב- **15 בפברואר 2027**. עיינו ב- [סקירת מחזור החיים של הספק](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) לפני הפריסה.

אפשרויות מודל יצירת הטקסט נותרות ללא שינוי עד לאימות של תחליף תואם ל-Mistral. התחליף המוצע ל-Small, `mistralai-mistral-small-4-119b-2603`, משתמש במחשוב מנוהל. ה- [מדריך המחשוב המנוהל](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) מתעד את אותה `/openai/v1/` תבנית בקשה, אך הבקשות צריכות להשתמש בשם **הפריסה**, ולא במזהה מודל הקטלוג. תבנית ה-API המשותפת הזו אינה מבססת את התנהגות הדגימה של המודל המסוים הזה או את התמיכה בו עד **11 ביוני 2027**.

כדי לאפשר את התרגיל המתארח, מתחזק צריך להשיג מודל Mistral מאושר/גרסה ותבנית סביבת ריצה, מכסת מאיצים למחשוב מנוהל, תקציב להסַקָה וראיות למחזור החיים של נתיב האירוח הזה. החיוב על מחשוב מנוהל מבוסס על המאיצים שהוקצו, והוא כרוך באחריות שונה לסינון תוכן מזו של הצעת האירוח הנוכחית; אל תקצו משאבים רק כדי לגרום לשם המודל הישן לעבוד. `mistral-large-4-latest` גם הוא בתצוגה מקדימה בלוח הזמנים שנבדק, ולכן אינו חלופה מתועדת לשישה חודשים. תרגילי הטוקנייזר המקומיים של NeMo/Large נפרדים: פרישה של הצעת אירוח אינה מבטלת את תוקפם של קובצי טוקנייזר שהורדו.

הקטלוג של Foundry Local כולל את `mistral-nemo-12b-instruct`. ב-11 בדצמבר 2026,
הורדנו את גרסת ה-CPU שלו, `mistral-nemo-12b-instruct-generic-cpu:1` (בגודל של כ-
7 GB), ובדקנו אותה עם Foundry Local CLI 0.14.0 וחבילת סביבת הריצה 2.4.1. היא
השיבה להנחיה קצרה ותרגמה ביטוי לספרדית. בקשה ש-
הציעה למודל כלי פונקציה נכשלה עם שגיאת שרת, לכן אל תסתמכו על
הפעלת כלים מקומית באמצעות גרסה זו במהדורה הזאת. הבדיקות הקצרות האלה אינן
מאמתות את ההשוואה בין Large ל-/Small או את תרגיל האחזור המלא. ה-
[טבלת התאימות המקומית](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
מפרידה בין מגבלות היכולות ומחזור החיים האלה.

> **הערה:** GitHub Models הושבת בסוף יולי 2026, ולכן השיעור הזה משתמש ב-Microsoft Foundry Models. כאן תוכלו למצוא פרטים נוספים על שימוש ב- [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ליצירת אבטיפוס באמצעות מודלי AI. 


## Mistral Large 3
Mistral Large 3 הוא כיום מודל הדגל של Mistral, והוא מיועד לשימוש ארגוני. ב-Microsoft Foundry הוא זמין עם מזהה המודל `Mistral-Large-3`.

> **הערה:** בגרסאות קודמות של השיעור הזה נעשה שימוש ב-Mistral Large 2 (`Mistral-large-2407`). המודל הזה ומחליפו `Mistral-large-2411` הוצאו משימוש ב-Microsoft Foundry, ולכן הדוגמאות משתמשות כעת ב-Mistral Large 3.

בהשוואה לגרסאות קודמות של Mistral Large, המודל מציע
-  חלון הקשר גדול יותר — עד 256k טוקנים
-  משקולות פתוחות ברישיון Apache 2.0, בארכיטקטורת תערובת מומחים דלילה (MoE) ארכיטקטורה
-  ביצועים רב-לשוניים חזקים — השפות כוללות: אנגלית, צרפתית, גרמנית, ספרדית, איטלקית, פורטוגזית, הולנדית, רוסית, סינית, יפנית, קוריאנית, ערבית והינדית.

התכונות האלה הופכות את Mistral Large למצטיין ב- 
- *יצירה מועשרת באחזור (RAG)* — הודות לחלון ההקשר הגדול יותר
- *קריאה לפונקציות* — למודל הזה יש יכולת מובנית לקריאה לפונקציות, שמאפשרת שילוב עם כלים וממשקי API חיצוניים. אפשר לבצע קריאות כאלה במקביל או בזו אחר זו, באופן סדרתי. 
- *יצירת קוד* — המודל מצטיין ביצירת קוד Python, Java, TypeScript ו-C++. 

### דוגמת RAG באמצעות Mistral Large 3 

בדוגמה הזאת נשתמש ב-Mistral Large 3 כדי להפעיל תבנית RAG על מסמך טקסט. השאלה כתובה בקוריאנית ושואלת על הפעילויות של המחבר לפני הלימודים בקולג'. 

היא משתמשת ב- `text-embedding-3-small` (גרסת Azure `1`) כדי ליצור הטמעות הן של המסמך והן של השאלה. הטמעה היא **ייצוג וקטורי** רשימה של מספרים שמייצגת את משמעות הטקסט; FAISS מחפש ברשימות האלה קטעים דומים. כך מוחלפת הצעת השירות המתארח של Cohere `embed-v-4-0` , שתפרוש ב- **1 ביוני 2027**, מבלי לשנות את תרגיל יצירת הטקסט של Mistral.

פרסו את מודל ההטמעות באותו משאב Foundry והגדירו את `AZURE_INFERENCE_EMBEDDINGS_MODEL` לשם הפריסה שלו. הריצו מחדש את תא האחזור כולו כדי ליצור מחדש את **כל** וקטורי המסמך והשאילתה ולבנות מחדש את האינדקס. גם אם שני מודלים מפיקים אותו מספר ערכים, הווקטורים שלהם אינם ניתנים להחלפה. השינוי הזה במודל ההטמעות אינו פותר את חסם מחזור החיים של יצירת הטקסט באמצעות Mistral.

הדוגמאות קוראות ל-Microsoft Foundry Models באמצעות חבילת ה- `openai` Python (`pip install openai`) דרך נקודת הקצה התואמת ל-OpenAI של משאב Foundry `/openai/v1/` . 

ההנחיה שנשלחת למודל Mistral כוללת הן את השאלות והן את הקטעים שאוחזרו ושדומים לשאלה. לאחר מכן המודל מספק תשובה בשפה טבעית. 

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
Mistral Small הוא מודל נוסף ממשפחת המודלים של Mistral בקטגוריית ה-/ארגונית המובילה. כפי שמשתמע משמו, זהו מודל שפה קטן (SLM). היתרונות של השימוש ב-Mistral Small הם: 
- חיסכון בעלויות בהשוואה למודלי LLM של Mistral, כמו Mistral Large ו-NeMo — הפחתה של 80% במחיר
- השהיה נמוכה — תגובה מהירה יותר בהשוואה למודלי ה-LLM של Mistral
- גמישות — אפשר לפרוס אותו בסביבות שונות עם פחות הגבלות על המשאבים הנדרשים. 


Mistral Small מתאים במיוחד ל: 
- משימות מבוססות טקסט, כגון סיכום, ניתוח רגשות ותרגום. 
- יישומים שמגישים בקשות תכופות, בזכות העלות המשתלמת שלו 
- משימות קוד הדורשות השהיה נמוכה, כגון סקירת קוד והצעות לקוד 

> **חסם מחזור חיים:** `mistral-small-2503` הוצא משימוש ב- **9 באוקטובר 2026** ויפרוש ב- **15 בפברואר 2027**. אל תתחילו פריסה חדשה עבור התרגיל הזה. בדקו את [לוח הזמנים לפרישת מודלים ב-Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); תחליף חייב לשמר את מטרת ההשוואה הזו של Mistral ולהיות בעל חוזה API מאומת.

## השוואה בין Mistral Small ל-Mistral Large 

כדי להציג את ההבדלים בהשהיה בין Mistral Small ל-Large, הריצו את התאים שלהלן. 

אמור להיות הבדל של 3–5 שניות בזמני התגובה. שימו לב גם להבדלים באורך התשובות ובסגנונן, עם אותה הנחיה.  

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

הוא נחשב לשדרוג של מודל ה-LLM הקודם בקוד פתוח של Mistral, Mistral 7B. 

תכונות נוספות של מודל NeMo הן: 

- *טוקניזציה יעילה יותר:* המודל הזה משתמש בטוקנייזר Tekken במקום ב-tiktoken הנפוץ יותר. כך מתקבלים ביצועים טובים יותר במגוון רחב יותר של שפות ושל קוד. 

- *כוונון עדין:* המודל הבסיסי זמין לכוונון עדין. כך מתקבלת גמישות רבה יותר עבור מקרי שימוש שעשויים לדרוש כוונון עדין. 

- *קריאה לפונקציות:* Mistral אימנה את NeMo לקריאה לפונקציות, כלומר המודל יכול לבקש מהקוד שלכם להפעיל כלי. גם סביבת הריצה שלכם צריכה לתמוך בקריאות לכלים. בסקירה הזאת, Foundry Local דחה בקשה לכלי פונקציה עבור גרסת ה-CPU של NeMo, לכן בדקו תחילה את ההגדרה שלכם.


### השוואת טוקנייזרים 

בדוגמה הזאת נבחן כיצד Mistral NeMo מטפל בטוקניזציה בהשוואה ל-Mistral Large. 

שתי הדוגמאות משתמשות באותה הנחיה. Mistral NeMo הציג את טוקנייזר Tekken, שדורש פחות טוקנים מטוקנייזר SentencePiece הישן ששימש בגרסאות קודמות של Mistral Large. גם Mistral Large 3 משתמש כעת ב-Tekken, ולכן שתי הדוגמאות אמורות להחזיר אותו מספר טוקנים. 

> **הערה:** Mistral NeMo כבר אינו מוצע בקטלוג המודלים של Microsoft Foundry. דוגמאות הטוקנייזר שלהלן פועלות באופן מקומי באמצעות החבילה `mistral-common` , שמורידה את קובץ הטוקנייזר של כל מודל מ-Hugging Face, ולכן אין צורך לפרוס מודל או להשתמש במפתח API.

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

## הלמידה לא נעצרת כאן — המשיכו במסע

לאחר שתשלימו את השיעור הזה, עיינו באוסף שלנו בנושא [למידה של בינה מלאכותית גנרטיבית](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להעמיק את הידע שלכם בתחום הבינה המלאכותית הגנרטיבית!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->