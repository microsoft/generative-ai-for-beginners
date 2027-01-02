# שילוב עם קריאה לפונקציות

[![שילוב עם קריאה לפונקציות](../../../translated_images/he/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

למדתם לא מעט בשיעורים הקודמים. עם זאת, אפשר להשתפר עוד. אפשר לטפל בכמה דברים, למשל לקבל פורמט תגובה עקבי יותר, כדי שיהיה קל יותר להשתמש בתגובה בהמשך. כמו כן, ייתכן שנרצה להוסיף נתונים ממקורות אחרים כדי להעשיר עוד יותר את היישום שלנו.

הבעיות שהוזכרו לעיל הן הנושאים שבהם עוסק הפרק הזה.

## מבוא

בשיעור הזה נעסוק בנושאים הבאים:

- הסבר על קריאה לפונקציות ועל מקרי השימוש שלה.
- יצירת קריאה לפונקציה באמצעות Azure OpenAI.
- שילוב קריאה לפונקציה ביישום.

## מטרות הלמידה

בסוף השיעור הזה תוכלו:

- להסביר את המטרה של שימוש בקריאה לפונקציות.
- להגדיר קריאה לפונקציה באמצעות Azure OpenAI Service.
- לתכנן קריאות יעילות לפונקציות בהתאם לתרחיש השימוש של היישום שלכם.

## תרחיש: שיפור הצ'אטבוט שלנו באמצעות פונקציות

בשיעור הזה נרצה לבנות עבור הסטארט־אפ החינוכי שלנו תכונה שתאפשר למשתמשים להשתמש בצ'אטבוט כדי למצוא קורסים טכנולוגיים. נמליץ על קורסים שמתאימים לרמת המיומנות שלהם, לתפקיד הנוכחי שלהם ולטכנולוגיה שמעניינת אותם.

כדי להשלים את התרחיש הזה, נשתמש בשילוב של:

- `Azure OpenAI` כדי ליצור חוויית צ'אט למשתמש.
- `Microsoft Learn Catalog API` כדי לעזור למשתמשים למצוא קורסים על סמך הבקשה שלהם.
- `Function Calling` כדי להעביר את השאילתה של המשתמש לפונקציה שתבצע את בקשת ה-API.

כדי להתחיל, נבחן מדוע נרצה להשתמש בקריאה לפונקציות מלכתחילה:

## למה להשתמש בקריאה לפונקציות

לפני שהייתה קריאה לפונקציות, התשובות של מודל שפה גדול (LLM) היו בלתי מובנות ולא עקביות. מפתחים נדרשו לכתוב קוד אימות מורכב כדי לוודא שהם מסוגלים לטפל בכל וריאציה של תשובה. משתמשים לא יכלו לקבל תשובות לשאלות כמו "מה מזג האוויר הנוכחי בשטוקהולם?". הסיבה לכך היא שהמודלים הוגבלו לנתונים שעליהם אומנו.

קריאה לפונקציות היא תכונה של Azure OpenAI Service שנועדה להתגבר על המגבלות הבאות:

- **פורמט תגובה עקבי**. אם נוכל לשלוט טוב יותר בפורמט התגובה, נוכל לשלב אותה בקלות רבה יותר בהמשך עם מערכות אחרות.
- **נתונים חיצוניים**. היכולת להשתמש בנתונים ממקורות אחרים של היישום בהקשר של צ'אט.

## המחשת הבעיה באמצעות תרחיש

> אנו ממליצים להשתמש ב- [מחברת הכלולה](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) אם ברצונכם להריץ את התרחיש שלהלן. אפשר גם פשוט לקרוא ולהמשיך, בזמן שאנחנו ממחישים בעיה שפונקציות יכולות לעזור לפתור.

נבחן דוגמה שממחישה את בעיית פורמט התגובה:

נניח שנרצה ליצור מסד נתונים של נתוני תלמידים כדי שנוכל להציע להם את הקורס המתאים. להלן שני תיאורים של תלמידים שדומים מאוד מבחינת הנתונים שהם מכילים.

1. יצירת חיבור למשאב Azure OpenAI שלנו:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   להלן קוד Python להגדרת החיבור שלנו ל-Azure OpenAI. מכיוון שאנו משתמשים בנקודת הקצה v1, עלינו להגדיר רק את `api_key` ואת `base_url` (לא `api_version` נדרש).

1. יצירת שני תיאורי תלמידים באמצעות משתנים `student_1_description` ו- `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   נרצה לשלוח למודל שפה גדול (LLM) את תיאורי התלמידים שלעיל כדי לנתח את הנתונים. בהמשך נוכל להשתמש בנתונים האלה ביישום שלנו, לשלוח אותם ל-API או לאחסן אותם במסד נתונים.

1. ניצור שתי הנחיות זהות שבהן נורה למודל השפה הגדול איזה מידע מעניין אותנו:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   ההנחיות שלעיל מורות למודל השפה הגדול לחלץ מידע ולהחזיר את התשובה בפורמט JSON.

1. לאחר הגדרת ההנחיות והחיבור ל-Azure OpenAI, נשלח כעת את ההנחיות למודל השפה הגדול באמצעות `client.responses.create`. נשמור את ההנחיה ב- `input` משתנה ונקצה לו את התפקיד `user`. כך נדמה הודעה שכותב משתמש לצ'אטבוט.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

כעת נוכל לשלוח למודל השפה הגדול את שתי הבקשות ולבחון את התשובה שמתקבלת, על ידי איתורה כך `openai_response1.output_text`.

1. לבסוף, נוכל להמיר את התשובה לפורמט JSON באמצעות קריאה ל- `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   תשובה 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   תשובה 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   אף שההנחיות זהות והתיאורים דומים, אנו רואים שהערכים של המאפיין `Grades` מעוצבים בצורה שונה, משום שלפעמים הפורמט שמתקבל הוא `3.7` או `3.7 GPA` למשל.

   התוצאה הזאת מתקבלת משום שהמודל מקבל נתונים בלתי מובנים בצורת ההנחיה הכתובה, וגם מחזיר נתונים בלתי מובנים. אנחנו זקוקים לפורמט מובנה כדי לדעת למה לצפות כשמאחסנים את הנתונים האלה או משתמשים בהם

אז איך פותרים את בעיית העיצוב? באמצעות קריאה לפונקציות נוכל לוודא שמתקבלים נתונים מובנים. בעת שימוש בקריאה לפונקציות, המודל לא קורא לפונקציות ולא מריץ אותן בפועל. במקום זאת, אנחנו יוצרים מבנה שעל המודל לפעול לפיו בתשובותיו. לאחר מכן נשתמש בתשובות המובנות האלה כדי לדעת איזו פונקציה להריץ ביישומים שלנו.

![זרימת הפונקציה](../../../translated_images/he/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

לאחר מכן נוכל לקחת את מה שהפונקציה החזירה ולשלוח אותו בחזרה למודל השפה הגדול. המודל יגיב בשפה טבעית כדי לענות לשאילתה של המשתמש.

## מקרי שימוש בקריאה לפונקציות

יש מקרי שימוש רבים שבהם קריאות לפונקציות יכולות לשפר את היישום שלכם, למשל:

- **קריאה לכלים חיצוניים**. צ'אטבוטים מצטיינים במתן תשובות לשאלות של משתמשים. באמצעות קריאה לפונקציות, הצ'אטבוטים יכולים להשתמש בהודעות מהמשתמשים כדי לבצע משימות מסוימות. לדוגמה, תלמיד יכול לבקש מהצ'אטבוט: "שלח אימייל למדריך שלי וכתוב שאני זקוק לעזרה נוספת בנושא הזה". כך ניתן לבצע קריאה לפונקציה כדי `send_email(to: string, body: string)`

- **יצירת שאילתות API או מסד נתונים**. משתמשים יכולים למצוא מידע באמצעות שפה טבעית, שתומר לשאילתה מעוצבת או לבקשת API. לדוגמה, מורה יכול לשאול: "מי התלמידים שהשלימו את המטלה האחרונה?", והדבר עשוי להפעיל פונקציה בשם `get_completed(student_name: string, assignment: int, current_status: string)`

- **יצירת נתונים מובנים**. משתמשים יכולים לקחת קטע טקסט או קובץ CSV ולהשתמש במודל השפה הגדול כדי לחלץ ממנו מידע חשוב. לדוגמה, תלמיד יכול להמיר מאמר מוויקיפדיה על הסכמי שלום לכרטיסיות לימוד שנוצרו באמצעות בינה מלאכותית. אפשר לעשות זאת באמצעות פונקציה שנקראת `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## יצירת קריאה ראשונה לפונקציה

תהליך יצירת קריאה לפונקציה כולל שלושה שלבים עיקריים:

1. **קריאה ל-** Responses API עם רשימת הפונקציות שלכם (כלים) והודעת משתמש.
2. **קריאת** תגובת המודל כדי לבצע פעולה, כלומר להריץ פונקציה או לבצע קריאת API.
3. **ביצוע** קריאה נוספת ל-Responses API עם התגובה מהפונקציה שלכם, כדי להשתמש במידע הזה ליצירת תשובה למשתמש.

![זרימת LLM](../../../translated_images/he/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### שלב 1 - יצירת הודעות

השלב הראשון הוא יצירת הודעת משתמש. אפשר להקצות לה ערך באופן דינמי מתוך שדה קלט של טקסט, או להקצות לה כאן ערך. אם זו הפעם הראשונה שאתם עובדים עם Responses API, עלינו להגדיר את `role` ואת ה- `content` של ההודעה.

ה- `role` יכול להיות `system` (יצירת כללים עבור), `assistant` (המודל) או `user` (משתמש הקצה). לצורך קריאה לפונקציות, נקצה את זה בתור `user` ושאלה לדוגמה.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

הקצאת תפקידים שונים מבהירה למודל השפה הגדול אם הדובר הוא המערכת או המשתמש, וכך נבנה היסטוריית שיחה שהמודל יוכל להסתמך עליה.

### שלב 2 - יצירת פונקציות

לאחר מכן נגדיר פונקציה ואת הפרמטרים שלה. נשתמש כאן בפונקציה אחת בלבד בשם `search_courses` אבל אפשר ליצור כמה פונקציות.

> **חשוב** : הפונקציות נכללות בהודעת המערכת שנשלחת למודל השפה הגדול, והן ייכללו במכסת הטוקנים הזמינה שלכם.

להלן ניצור את הפונקציות כמערך של פריטים. כל פריט הוא כלי בפורמט השטוח של Responses API, עם המאפיינים `type`, `name`, `description` ו- `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

להלן נתאר כל מופע של פונקציה ביתר פירוט:

- `name` - שם הפונקציה שאותה נרצה להפעיל.
- `description` - תיאור של אופן הפעולה של הפונקציה. חשוב לנסח אותו באופן ברור ומדויק.
- `parameters` - רשימה של ערכים ופורמטים שנרצה שהמודל יפיק בתשובתו. מערך הפרמטרים מורכב מפריטים בעלי המאפיינים הבאים:
  1.  `type` - סוג הנתונים שבו יאוחסנו המאפיינים.
  1.  `properties` - רשימת הערכים הספציפיים שבהם המודל ישתמש בתשובתו
      1. `name` - המפתח הוא שם המאפיין שבו המודל ישתמש בתשובה המעוצבת שלו, למשל, `product`.
      1. `type` - סוג הנתונים של המאפיין הזה, למשל, `string`.
      1. `description` - תיאור של המאפיין הספציפי.

יש גם מאפיין אופציונלי `required` - מאפיין חובה שיש להשלים כדי שקריאת הפונקציה תבוצע.

### שלב 3 - ביצוע קריאה לפונקציה

לאחר הגדרת הפונקציה, עלינו לכלול אותה בקריאה ל-Responses API. נעשה זאת על ידי הוספת `tools` לבקשה. במקרה הזה `tools=functions`.

אפשר גם להגדיר את `tool_choice` ל- `auto`. פירוש הדבר הוא שניתן למודל השפה הגדול לבחור איזו פונקציה להפעיל על סמך הודעת המשתמש, במקום שנבחר בעצמנו.

להלן קוד שבו אנו קוראים ל- `client.responses.create`, שימו לב שהגדרנו את `tools=functions` ואת `tool_choice="auto"` וכך נתנו למודל השפה הגדול לבחור מתי לקרוא לפונקציות שסיפקנו לו:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

התגובה שמתקבלת כעת כוללת פריט `function_call` ב- `response.output` שנראה כך:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

כאן אפשר לראות שהפונקציה `search_courses` הופעלה ועם אילו ארגומנטים, כפי שמופיע במאפיין `arguments` בתשובת JSON.

המסקנה היא שהמודל הצליח למצוא את הנתונים שמתאימים לארגומנטים של הפונקציה, כשהוא חילץ אותם מהערך שסופק לפרמטר `input` בקריאת Responses API. להלן תזכורת לערך `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

כפי שאפשר לראות, `student`, `Azure` ו- `beginner` חולץ מתוך `messages` והוגדר כקלט לפונקציה. שימוש בפונקציות בדרך הזאת הוא דרך מצוינת לחלץ מידע מהנחיה, וגם לספק למודל השפה הגדול מבנה ופונקציונליות שאפשר לעשות בה שימוש חוזר.

כעת עלינו לראות כיצד אפשר להשתמש בכך ביישום שלנו.

## שילוב קריאות לפונקציות ביישום

לאחר שבדקנו את התגובה המעוצבת מהמודל, נוכל לשלב אותה ביישום.

### ניהול הזרימה

כדי לשלב זאת ביישום שלנו, נפעל לפי השלבים הבאים:

1. ראשית, נקרא לשירותי OpenAI ונחלץ את פריטי קריאת הפונקציה מהתגובה `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. כעת נגדיר את הפונקציה שתפעיל את Microsoft Learn API כדי לקבל רשימת קורסים:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   שימו לב שכעת אנו יוצרים פונקציית Python אמיתית שמתאימה לשמות הפונקציות שהוצגו במשתנה `functions` . אנו גם מבצעים קריאות API חיצוניות אמיתיות כדי לאחזר את הנתונים הדרושים לנו. במקרה הזה, אנו משתמשים ב-Microsoft Learn API כדי לחפש מודולי הדרכה.

אוקיי, יצרנו משתני `functions` ופונקציית Python מתאימה. איך נסביר למודל השפה הגדול כיצד למפות ביניהם, כך שפונקציית Python שלנו תופעל?

1. כדי לבדוק אם עלינו לקרוא לפונקציית Python, עלינו לבחון את תגובת המודל ולראות אם היא כוללת פריט `function_call` ולקרוא לפונקציה שצוינה. כך תוכלו לבצע את הבדיקה שהוזכרה לעיל:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   שלוש השורות האלה מבטיחות שנחלץ את שם הפונקציה ואת הארגומנטים, ונבצע את הקריאה:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   להלן הפלט שמתקבל מהרצת הקוד שלנו:

   **פלט**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. כעת נשלח למודל השפה הגדול את ההודעה המעודכנת, `messages` כדי לקבל תגובה בשפה טבעית במקום תגובה המעוצבת כ-JSON של API.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **פלט**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## מטלה

כדי להמשיך ללמוד על קריאות לפונקציות ב-Azure OpenAI, תוכלו לבנות:

- פרמטרים נוספים של הפונקציה שעשויים לעזור ללומדים למצוא קורסים נוספים.
- צרו קריאה נוספת לפונקציה שמקבלת מידע נוסף מהלומד, כמו שפת האם שלו
- צרו טיפול בשגיאות כאשר קריאת הפונקציה ו/או קריאת ה-API אינן מחזירות קורסים מתאימים

רמז: עקבו אחר [תיעוד העיון ב-API של Learn](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) כדי לראות כיצד והיכן הנתונים האלה זמינים.

## עבודה נהדרת! המשיכו במסע

לאחר השלמת השיעור הזה, עיינו ב [אוסף הלמידה של בינה מלאכותית יוצרת](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להעמיק את הידע שלכם בבינה מלאכותית יוצרת!

עברו לשיעור 12, שבו נבחן כיצד [לעצב חוויית משתמש ליישומי בינה מלאכותית](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->