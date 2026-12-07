# בנייה עם מודלי משפחת Meta 

## מבוא 

השיעור הזה יעסוק בנושאים הבאים: 

- היכרות עם שני המודלים העיקריים ממשפחת Meta — Llama 3.1 ו-Llama 3.2 — וכן עם החלופות הזמינות כעת ומשמשות בדוגמאות הקוד (Llama 3.3 ו-Llama 4) 
- הבנת מקרי השימוש והתרחישים המתאימים לכל מודל 
- דוגמת קוד המציגה את התכונות הייחודיות של כל מודל 


## משפחת המודלים של Meta 

בשיעור הזה נסקור שני מודלים ממשפחת Meta, או "עדר הלאמות" — Llama 3.1 ו-Llama 3.2. דוגמאות הקוד הניתנות להרצה משתמשות ב-Llama 3.3 וב-Llama 4, שזמינים כעת כחלופות בקטלוג Microsoft Foundry Models.

המודלים האלה זמינים בגרסאות שונות ונמצאים ב[קטלוג Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **הערה:** התמיכה ב-GitHub Models הסתיימה בסוף יולי 2026. פרטים נוספים על שימוש ב-[Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) לצורך יצירת אב־טיפוס עם מודלי AI.

> **הערה:** גרסאות המודלים המסוימות שעליהן נכתב השיעור במקור (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) הוסרו מאז מקטלוג Microsoft Foundry Models. דוגמאות הקוד שלהלן משתמשות ב-`Llama-3.3-70B-Instruct` וב-`Llama-4-Scout-17B-16E-Instruct` כחלופות הזמינות כעת בקטלוג Microsoft Foundry Models, ולכן הן עדיין פועלות כיום.

גרסאות המודלים (כפי שהוצגו במקור בשיעור הזה): 
- Llama 3.1 - 70B Instruct (הוסר) 
- Llama 3.1 - 405B Instruct (הוסר) 
- Llama 3.2 - 11B Vision Instruct (הוסר) 
- Llama 3.2 - 90B Vision Instruct (הוסר) 

חלופות הזמינות כעת ומשמשות בדוגמאות הקוד: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*הערה: גרסאות Llama 3 שנדונו לעיל נשמרות לצורך הקשר היסטורי, ואינן זמינות עוד ב-Microsoft Foundry Models.*

## Llama 3.1 

עם 405 מיליארד פרמטרים, Llama 3.1 משתייך לקטגוריית מודלי השפה הגדולים בקוד פתוח. 

המודל משדרג את הגרסה הקודמת, Llama 3, באמצעות: 

- חלון הקשר גדול יותר — 128k טוקנים לעומת 8k טוקנים 
- מספר מרבי גדול יותר של טוקני פלט — 4096 לעומת 2048 
- תמיכה משופרת בריבוי שפות — הודות לגידול במספר הטוקנים ששימשו לאימון 

יכולות אלה מאפשרות ל-Llama 3.1 להתמודד עם מקרי שימוש מורכבים יותר בפיתוח יישומי GenAI, ובהם: 
- קריאה מובנית לפונקציות — היכולת לקרוא לכלים ולפונקציות חיצוניים מחוץ לתהליך העבודה של ה-LLM
- ביצועי RAG טובים יותר — הודות לחלון ההקשר הגדול יותר 
- יצירת נתונים סינתטיים — היכולת ליצור נתונים איכותיים למשימות כגון כוונון עדין 

### קריאה מובנית לפונקציות 

Llama 3.1 עבר כוונון עדין כדי לשפר את יכולתו לקרוא לפונקציות או לכלים. יש לו גם שני כלים מובנים שהמודל יכול לזהות כנחוצים לשימוש על סמך ההנחיה מהמשתמש. הכלים האלה הם: 

- **Brave Search** — ניתן להשתמש בו כדי לקבל מידע עדכני, כגון מזג האוויר, באמצעות חיפוש באינטרנט 
- **Wolfram Alpha** — ניתן להשתמש בו לביצוע חישובים מתמטיים מורכבים יותר, וכך אין צורך לכתוב פונקציות משלכם. 

אפשר גם ליצור כלים מותאמים אישית משלכם שה-LLM יכול לקרוא להם. 

בדוגמת הקוד שלהלן: 

- נגדיר את הכלים הזמינים (brave_search, wolfram_alpha) בהנחיית המערכת. 
- נשלח הנחיה מהמשתמש ששואלת על מזג האוויר בעיר מסוימת. 
- ה-LLM ישיב בקריאה לכלי Brave Search, שתיראה כך: `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*הערה: הדוגמה הזאת רק מבצעת את הקריאה לכלי. אם ברצונכם לקבל את התוצאות, תצטרכו ליצור חשבון חינמי בדף ה-API של Brave ולהגדיר את הפונקציה עצמה.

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

אף שהוא LLM, אחת המגבלות של Llama 3.1 היא היעדר יכולות מולטימודליות. כלומר, אין לו יכולת להשתמש בסוגי קלט שונים, כגון תמונות, כהנחיות ולספק תגובות בהתאם. היכולת הזאת היא אחת התכונות העיקריות של Llama 3.2. תכונות נוספות כוללות: 

- מולטימודליות — יכולת לנתח הנחיות המבוססות הן על טקסט והן על תמונות 
- גרסאות קטנות עד בינוניות (11B ו-90B) — מספקות אפשרויות פריסה גמישות, 
- גרסאות המבוססות על טקסט בלבד (1B ו-3B) — מאפשרות לפרוס את המודל במכשירי קצה ובמכשירים ניידים, ומספקות זמן השהיה נמוך 

התמיכה בקלט מולטימודלי היא צעד משמעותי בעולם המודלים בקוד פתוח. דוגמת הקוד שלהלן מקבלת תמונה והנחיית טקסט כדי לנתח את התמונה. מכיוון ש-Llama 3.2 90B Vision Instruct הוסר, הדוגמה משתמשת ב-`Llama-4-Scout-17B-16E-Instruct`, חלופה מולטימודלית מובנית שזמינה כיום. 


### תמיכה מולטימודלית (הרעיון של Llama 3.2; הדוגמה משתמשת ב-`Llama-4-Scout-17B-16E-Instruct`)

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

## הלמידה לא נעצרת כאן — המשיכו במסע

לאחר שתשלימו את השיעור הזה, בקרו ב[אוסף הלמידה בנושא בינה מלאכותית יוצרת](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להרחיב את הידע שלכם בתחום הבינה המלאכותית היוצרת!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->