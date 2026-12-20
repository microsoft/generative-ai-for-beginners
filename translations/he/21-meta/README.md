# בנייה עם מודלי משפחת Meta 

## מבוא 

בשיעור הזה נעסוק בנושאים הבאים: 

- היכרות עם שני מודלי Meta העיקריים — Llama 3.1 ו-Llama 3.2 — וכן עם החלופות הזמינות כעת שבהן נעשה שימוש בדוגמאות הקוד (Llama 3.3 ו-Llama 4) 
- הבנת מקרי השימוש והתרחישים המתאימים לכל מודל 
- דוגמת קוד המדגימה את התכונות הייחודיות של כל מודל 


## משפחת המודלים של Meta 

בשיעור הזה נבחן שני מודלים ממשפחת Meta, או "עדר Llama" — Llama 3.1 ו-Llama 3.2. דוגמאות הקוד הקיימות משתמשות בהצעות האירוח של Llama 3.3 ו-Llama 4, אך הן נותרות חסומות במהלך חלון הלמידה בן ששת החודשים המתואר בהמשך.

המודלים האלה זמינים בגרסאות שונות ונכללים בקטלוג [המודלים של Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **הערה:** GitHub Models הוצא משימוש בסוף יולי 2026. פרטים נוספים על שימוש ב [מודלים של Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ליצירת אב־טיפוס עם מודלי AI.

> **חסם מחזור חיים (נבדק ב-11 בדצמבר 2026):** ההצעות המתארחות `Llama-3.3-70B-Instruct` ו- `Llama-4-Scout-17B-16E-Instruct` שבהן נעשה שימוש בהמשך יוצאו משימוש ב- **3 בפברואר 2027**, לפני מועד הסיום ב- **11 ביוני 2027** האפשרויות ליצירת תוכן שלהן נותרות ללא שינוי, משום שלא אומתה חלופה תואמת של Meta עם אופק הזמן הנדרש. ראו את [סקירת מחזור החיים של הספק](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). אין פירוש הדבר שמשקלי Llama הניתנים להורדה יוצאים משימוש, או שמוציא לאור אחר מהווה חלופה שקולה לשיעור הזה של Meta.

כדי להסיר את החסימה מהמעבדה המתארחת, על מתחזק לבחור נתיב אירוח של אותו מוציא לאור, עם מחזור חיים מתועד: פריסה מאושרת במחשוב מנוהל או סביבת ריצה מקומית הנתמכת בנפרד. לפני שינוי הקוד, יש לאמת את רישיון Llama, את דרישות המאיץ או החומרה המקומית, את העלות ואת ההתנהגויות של קריאות לכלים וקלט תמונה שבהן נעשה שימוש בהמשך. בלוח הזמנים שנבדק לא מופיעה חלופה להצעות האירוח האלה; אין לעבור למוציא לאור אחר או להניח שהורדת משקלים מוכיחה שהמעבדה המתארחת עדיין פועלת.

לא נמצאה/רשומת Llama של Meta בקטלוג Foundry Local שנבדק עבור
הסקירה הזו. לא נטען שקיימת חלופה ב-Foundry Local או מעבדת כלים מקומית/ותמונות פעילה.
ראו את [מטריצת התאימות המקומית](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

גרסאות המודל (כפי שהוצגו במקור בשיעור הזה): 
- Llama 3.1 - 70B Instruct (הוצא משימוש) 
- Llama 3.1 - 405B Instruct (הוצא משימוש) 
- Llama 3.2 - 11B Vision Instruct (הוצא משימוש) 
- Llama 3.2 - 90B Vision Instruct (הוצא משימוש) 

החלופות הזמינות כעת שבהן נעשה שימוש בדוגמאות הקוד: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*הערה: גרסאות Llama 3 שנדונו לעיל נשמרות לצורך הקשר היסטורי ואינן זמינות עוד ב-Microsoft Foundry Models.*

## Llama 3.1 

עם 405 מיליארד פרמטרים, Llama 3.1 נכלל בקטגוריית מודלי השפה הגדולים בקוד פתוח. 

המודל משדרג את הגרסה הקודמת, Llama 3, באמצעות: 

- חלון הקשר גדול יותר — 128k אסימונים לעומת 8k אסימונים 
- מספר מרבי גדול יותר של אסימוני פלט — 4096 לעומת 2048 
- תמיכה רב-לשונית משופרת — הודות להגדלת מספר אסימוני האימון 

השיפורים האלה מאפשרים ל-Llama 3.1 להתמודד עם מקרי שימוש מורכבים יותר בבניית יישומי GenAI, ובהם: 
- קריאה מובנית לפונקציות — היכולת לקרוא לכלים ולפונקציות חיצוניים מחוץ לתהליך העבודה של מודל השפה הגדול
- ביצועי RAG משופרים — הודות לחלון ההקשר הגדול יותר 
- יצירת נתונים סינתטיים — היכולת ליצור נתונים יעילים למשימות כגון כוונון עדין 

### קריאה מובנית לפונקציות 

Llama 3.1 כוונן כך שיהיה יעיל יותר בביצוע קריאות לפונקציות או לכלים. בנוסף, יש בו שני כלים מובנים שהמודל יכול לזהות כנחוצים לשימוש, בהתאם להנחיית המשתמש. הכלים הם: 

- **Brave Search** - אפשר להשתמש בו כדי לקבל מידע עדכני, כמו מזג האוויר, באמצעות חיפוש באינטרנט 
- **Wolfram Alpha** - אפשר להשתמש בו לביצוע חישובים מתמטיים מורכבים יותר, כך שאין צורך לכתוב פונקציות משלכם. 

אפשר גם ליצור כלים מותאמים אישית משלכם שמודל השפה הגדול יוכל לקרוא להם. 

בדוגמת הקוד שלהלן: 

- מגדירים את הכלים הזמינים (brave_search, wolfram_alpha) בהנחיית המערכת. 
- שולחים הנחיית משתמש ששואלת על מזג האוויר בעיר מסוימת. 
- מודל השפה הגדול ישיב בקריאה לכלי Brave Search, שתיראה כך `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*הערה: הדוגמה הזו רק מבצעת את הקריאה לכלי. אם תרצו לקבל את התוצאות, תצטרכו ליצור חשבון בחינם בדף ה-API של Brave ולהגדיר את הפונקציה עצמה.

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

למרות היותו מודל שפה גדול, אחת המגבלות של Llama 3.1 היא היעדר יכולת רב-מודאלית. כלומר, חוסר היכולת להשתמש בסוגי קלט שונים, כגון תמונות, כהנחיות ולספק תגובות. יכולת זו היא אחת התכונות העיקריות של Llama 3.2. התכונות כוללות גם: 

- רב-מודאליות — יכולת לנתח הנחיות של טקסט ותמונה כאחד 
- גרסאות בגדלים קטנים עד בינוניים (11B ו-90B) - הדבר מאפשר אפשרויות פריסה גמישות, 
- גרסאות של טקסט בלבד (1B ו-3B) - כך ניתן לפרוס את המודל במכשירי קצה / ובמכשירים ניידים, ולהשיג זמן השהיה קצר 

התמיכה הרב-מודאלית היא צעד משמעותי בעולם המודלים בקוד פתוח. דוגמת הקוד שלהלן מקבלת תמונה והנחיית טקסט כדי לנתח את התמונה. מכיוון ש-Llama 3.2 90B Vision Instruct הוצא משימוש, בדוגמה נעשה שימוש ב- `Llama-4-Scout-17B-16E-Instruct`, חלופה רב-מודאלית מקורית שזמינה כעת. 


### תמיכה רב-מודאלית (הרעיון של Llama 3.2; הדוגמה משתמשת ב- `Llama-4-Scout-17B-16E-Instruct`)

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

לאחר השלמת השיעור הזה, עיינו באוסף שלנו בנושא [למידה של בינה מלאכותית יוצרת](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להעמיק את הידע שלכם בתחום הבינה המלאכותית היוצרת!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->