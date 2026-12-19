# בניית יישומים ליצירת טקסט

[![בניית יישומים ליצירת טקסט](../../../translated_images/he/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור הזה)_

עד כה בתוכנית הלימודים ראיתם שיש מושגי יסוד כמו הנחיות, ואפילו תחום שלם שנקרא „הנדסת הנחיות”. כלים רבים שאפשר ליצור איתם אינטראקציה, כמו ChatGPT,‏ Office 365,‏ Microsoft Power Platform ועוד, תומכים בשימוש בהנחיות כדי להשיג מטרות שונות.

כדי להוסיף חוויה כזאת ליישום, צריך להבין מושגים כמו הנחיות והשלמות, ולבחור ספרייה לעבודה. זה בדיוק מה שתלמדו בפרק הזה.

## מבוא

בפרק הזה תלמדו:

- להכיר את ספריית openai ואת מושגי היסוד שלה.
- לבנות יישום ליצירת טקסט באמצעות openai.
- להבין כיצד להשתמש במושגים כמו הנחיה, טמפרטורה ואסימונים כדי לבנות יישום ליצירת טקסט.

## יעדי הלמידה

בסוף השיעור תוכלו:

- להסביר מהו יישום ליצירת טקסט.
- לבנות יישום ליצירת טקסט באמצעות openai.
- להגדיר את היישום כך שישתמש ביותר או בפחות אסימונים, וגם לשנות את הטמפרטורה כדי לקבל פלט מגוון.

## מהו יישום ליצירת טקסט?

בדרך כלל, כשבונים יישום, יש לו ממשק כלשהו, כמו בדוגמאות הבאות:

- מבוסס פקודות. יישומי מסוף הם יישומים טיפוסיים שבהם מקלידים פקודה והיא מבצעת משימה. לדוגמה, `git` הוא יישום מבוסס פקודות.
- ממשק משתמש (UI). לחלק מהיישומים יש ממשקי משתמש גרפיים (GUIs) שבהם לוחצים על לחצנים, מזינים טקסט, בוחרים אפשרויות ועוד.

### היכולות של יישומי מסוף וממשק משתמש מוגבלות

השוו זאת ליישום מבוסס פקודות שבו מקלידים פקודה:

- **הוא מוגבל**. אי אפשר פשוט להקליד כל פקודה, אלא רק פקודות שהיישום תומך בהן.
- **ספציפי לשפה**. יישומים מסוימים תומכים בשפות רבות, אבל כברירת מחדל היישום נבנה עבור שפה מסוימת, גם אם אפשר להוסיף תמיכה בשפות נוספות.

### היתרונות של יישומים ליצירת טקסט

אז במה שונה יישום ליצירת טקסט?

ביישום ליצירת טקסט יש לכם גמישות רבה יותר, ואתם לא מוגבלים לקבוצת פקודות או לשפת קלט מסוימת. במקום זאת, אפשר להשתמש בשפה טבעית כדי ליצור אינטראקציה עם היישום. יתרון נוסף הוא שאתם כבר עובדים מול מקור נתונים שאומן על מאגר מידע עצום, בעוד שיישום מסורתי עשוי להיות מוגבל למידע שנמצא במסד נתונים.

### מה אפשר לבנות באמצעות יישום ליצירת טקסט?

יש הרבה דברים שאפשר לבנות. לדוגמה:

- **צ'אטבוט**. צ'אטבוט שעונה על שאלות בנושאים כמו החברה שלכם והמוצרים שלה עשוי להתאים במיוחד.
- **כלי עזר**. מודלי שפה גדולים מצטיינים במשימות כמו סיכום טקסט, הפקת תובנות מטקסט, יצירת טקסט כמו קורות חיים ועוד.
- **עוזר קוד**. בהתאם למודל השפה שבו אתם משתמשים, אפשר לבנות עוזר קוד שעוזר לכם לכתוב קוד. לדוגמה, אפשר להשתמש במוצר כמו GitHub Copilot וגם ב-ChatGPT כדי לעזור לכם לכתוב קוד.

## איך מתחילים?

ובכן, צריך למצוא דרך להשתלב עם מודל שפה גדול, ולרוב עושים זאת באחת משתי הדרכים הבאות:

- שימוש ב-API. כאן בונים בקשות אינטרנטיות עם ההנחיה ומקבלים בחזרה טקסט שנוצר.
- שימוש בספרייה. ספריות עוזרות לעטוף את הקריאות ל-API ולהקל על השימוש בהן.

עבור Microsoft Foundry, פעלו לפי ההנחיות בנושא [הגדרת הספק ומחזור החיים](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
לפני הפריסה. הדוגמה של [מתכון Python עצמאי](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
תומכת במפתח משאב מורשה או ב [אימות ללא מפתח באמצעות Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
מעבר האימות הזה חל רק על הסקריפט הזה; המחברות ודוגמאות
TypeScript ממשיכות להשתמש בהגדרה המתועדת שלהן המבוססת על מפתח.

## ספריות/ערכות SDK

יש כמה ספריות מוכרות לעבודה עם מודלי שפה גדולים, כגון:

- **openai**, הספרייה הזאת מקלה על ההתחברות למודל ועל שליחת הנחיות אליו.

יש גם ספריות שפועלות ברמה גבוהה יותר, כגון:

- **Langchain**. Langchain מוכרת ותומכת ב-Python.
- **Semantic Kernel**. Semantic Kernel היא ספרייה של Microsoft התומכת בשפות C#, Python ו-Java.

## היישום הראשון באמצעות openai

נראה כיצד לבנות את היישום הראשון שלנו, אילו ספריות נדרשות, כמה צריך ועוד.

### התקנת openai

יש ספריות רבות לאינטראקציה עם OpenAI או Azure OpenAI. אפשר להשתמש גם בשפות תכנות רבות, כמו C#,‏ Python,‏ JavaScript,‏ Java ועוד. בחרנו להשתמש ב `openai` ספריית Python, ולכן נשתמש ב `pip` כדי להתקין אותה.

```bash
pip install openai
```

### יצירת משאב

עליכם לבצע את השלבים הבאים:

- יצירת חשבון ב-Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- קבלת גישה ל-Azure OpenAI. עברו אל [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ובקשו גישה.

  > [!NOTE]
  > בעת כתיבת הדברים האלה, יש להגיש בקשה לקבלת גישה ל-Azure OpenAI.

- התקנת Python <https://www.python.org/>
- יצירת משאב Azure OpenAI Service. במדריך הזה מוסבר כיצד [ליצור משאב](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### איתור מפתח ה-API ונקודת הקצה

בשלב הזה צריך לומר לספריית `openai` שלכם באיזה מפתח API להשתמש. כדי למצוא את מפתח ה-API, עברו למקטע „Keys and Endpoint” במשאב Azure OpenAI והעתיקו את הערך „Key 1”.

![חלונית המשאב Keys and Endpoint בפורטל Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

כעת, לאחר שהעתקתם את המידע הזה, נגדיר לספריות להשתמש בו.

> [!NOTE]
> מומלץ להפריד את מפתח ה-API מהקוד. אפשר לעשות זאת באמצעות משתני סביבה.
>
> - הגדירו את משתנה הסביבה `OPENAI_API_KEY` למפתח ה-API שלכם.
>   `export OPENAI_API_KEY='sk-...'`

### הגדרת תצורה של Azure

אם אתם משתמשים ב-Azure OpenAI (שכעת נכללת ב-Microsoft Foundry), כך מגדירים את התצורה. אנו משתמשים בלקוח הסטנדרטי של `OpenAI` שמכוון לנקודת הקצה של Azure OpenAI `/openai/v1/` , שתואם ל-Responses API ואינו זקוק ל `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

בקוד שלמעלה אנחנו מגדירים את הפרטים הבאים:

- `api_key`, זהו מפתח ה-API שלכם, שאותו אפשר למצוא בפורטל Azure או בפורטל Microsoft Foundry.
- `base_url`, זוהי נקודת הקצה של משאב Foundry שלכם, שאליה נוסף `/openai/v1/` . נקודת הקצה היציבה v1 פועלת הן עם OpenAI והן עם Azure OpenAI, ללא צורך ב `api_version` בניהול.

> [!NOTE] > `os.environ` קורא משתני סביבה. אפשר להשתמש בו כדי לקרוא משתני סביבה כמו `AZURE_OPENAI_API_KEY` וגם `AZURE_OPENAI_ENDPOINT`. הגדירו את משתני הסביבה האלה במסוף שלכם או באמצעות ספרייה כמו `dotenv`.

## יצירת טקסט

כדי ליצור טקסט, משתמשים ב-Responses API באמצעות המתודה `responses.create` . הנה דוגמה:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

בקוד שלמעלה אנחנו יוצרים תגובה ומעבירים את המודל שבו ברצוננו להשתמש ואת ההנחיה. לאחר מכן אנחנו מדפיסים את הטקסט שנוצר באמצעות `response.output_text`.

### שיחות מרובות תורות

Responses API מתאים הן ליצירת טקסט בתור יחיד והן לצ'אטבוטים מרובי תורות — מעבירים רשימת הודעות אל `input` כדי לבנות שיחה:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

נרחיב על הפונקציונליות הזאת בפרק עתידי.

## תרגיל — יישום ראשון ליצירת טקסט

כעת, לאחר שלמדנו להגדיר ולהגדיר תצורה של openai, הגיע הזמן לבנות את יישום יצירת הטקסט הראשון שלכם. כדי לבנות את היישום, בצעו את השלבים הבאים:

1. צרו סביבה וירטואלית והתקינו את openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > אם אתם משתמשים ב-Windows, הקלידו `venv\Scripts\activate` במקום `source venv/bin/activate`.

   > [!NOTE]
   > אתרו את מפתח Azure OpenAI שלכם באמצעות מעבר אל [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) וחיפוש של `Open AI` ובחרו את `Open AI resource` ולאחר מכן בחרו `Keys and Endpoint` והעתיקו את הערך של `Key 1` .

1. צרו קובץ _app.py_ והוסיפו לו את הקוד הבא:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > אם אתם משתמשים ב-OpenAI הרגיל (ולא ב-Azure), השתמשו ב `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ללא `base_url`) והעבירו שם מודל כמו `gpt-6-luna` במקום שם פריסה. בדקו את [הסקירה של מחזור החיים הספציפי לספק](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); ל-Azure ול-OpenAI ישיר יש לוחות זמנים שונים.

   אתם אמורים לראות פלט דומה לזה:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## סוגים שונים של הנחיות למשימות שונות

כעת ראיתם כיצד ליצור טקסט באמצעות הנחיה. יש לכם אפילו תוכנית פעילה שאפשר לשנות ולהתאים כדי ליצור סוגים שונים של טקסט.

אפשר להשתמש בהנחיות למגוון משימות. לדוגמה:

- **יצירת סוג מסוים של טקסט**. לדוגמה, אפשר ליצור שיר, שאלות לחידון וכדומה.
- **חיפוש מידע**. אפשר להשתמש בהנחיות כדי לחפש מידע, כמו בדוגמה הבאה: „מה המשמעות של CORS בפיתוח אתרים?”.
- **יצירת קוד**. אפשר להשתמש בהנחיות ליצירת קוד, למשל לפיתוח ביטוי רגולרי לאימות כתובות דוא״ל, או אפילו ליצירת תוכנית שלמה, כמו יישום אינטרנט.

## מקרה שימוש מעשי יותר: מחולל מתכונים

דמיינו שיש לכם מרכיבים בבית ואתם רוצים לבשל משהו. לשם כך אתם צריכים מתכון. אפשר למצוא מתכונים באמצעות מנוע חיפוש, או להשתמש במודל שפה גדול.

אפשר לכתוב הנחיה, למשל:

> „הציגו לי 5 מתכונים למנה עם המרכיבים הבאים: עוף, תפוחי אדמה וגזר. עבור כל מתכון, ציינו את כל המרכיבים שבהם נעשה שימוש”

בתגובה להנחיה שלמעלה, ייתכן שתקבלו תשובה דומה לזו:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

התוצאה הזאת מצוינת, ועכשיו אני יודע מה לבשל. בשלב הזה, שיפורים אפשריים יהיו:

- סינון מרכיבים שאיני אוהב או שאני אלרגי אליהם.
- יצירת רשימת קניות למקרה שאין לי את כל המרכיבים בבית.

כדי לטפל במקרים האלה, נוסיף הנחיה נוספת:

> „אנא הסירו מתכונים עם שום, כי אני אלרגי אליו, והחליפו אותו במשהו אחר. בנוסף, אנא הכינו רשימת קניות למתכונים, בהתחשב בכך שכבר יש לי עוף, תפוחי אדמה וגזר בבית.”

כעת יש לכם תוצאה חדשה, כלומר:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

אלה חמשת המתכונים שלכם, ללא שום, ויש לכם גם רשימת קניות שמתחשבת במה שכבר יש לכם בבית.

## תרגיל — בניית מחולל מתכונים

כעת, לאחר שהתנסינו בתרחיש, נכתוב קוד שיממש אותו. לשם כך, בצעו את השלבים הבאים:

1. השתמשו בקובץ _app.py_ הקיים כנקודת התחלה
1. אתרו את המשתנה `prompt` ושנו את הקוד שלו לקוד הבא:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   אם תריצו עכשיו את הקוד, אתם אמורים לראות פלט דומה לזה:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > שימו לב: מודל השפה הגדול שלכם אינו דטרמיניסטי, ולכן ייתכן שתקבלו תוצאות שונות בכל פעם שתריצו את התוכנית.

   מצוין, נראה כיצד אפשר לשפר את הדברים. כדי לשפר אותם, נרצה לוודא שהקוד גמיש, כך שאפשר יהיה לשנות ולהתאים את המרכיבים ואת מספר המתכונים.

1. נשנה את הקוד באופן הבא:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   בהרצת הקוד לבדיקה, התוצאה עשויה להיראות כך:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### שיפור באמצעות הוספת מסנן ורשימת קניות

כעת יש לנו יישום פעיל שמסוגל ליצור מתכונים והוא גמיש, משום שהוא מסתמך על קלט מהמשתמש — הן לגבי מספר המתכונים והן לגבי המרכיבים שבהם נעשה שימוש.

כדי לשפר אותו עוד, נרצה להוסיף את הדברים הבאים:

- **סינון מרכיבים**. נרצה להיות מסוגלים לסנן מרכיבים שאיננו אוהבים או שאנחנו אלרגיים אליהם. כדי לבצע את השינוי הזה, אפשר לערוך את ההנחיה הקיימת ולהוסיף בסופה תנאי סינון, כך:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  למעלה הוספנו `{filter}` בסוף ההנחיה, וגם קלטנו מהמשתמש את ערך הסינון.

  כעת, קלט לדוגמה בהרצת התוכנית עשוי להיראות כך:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  כפי שאתם רואים, כל המתכונים שהכילו חלב סוננו. אבל אם יש לכם אי-סבילות ללקטוז, ייתכן שתרצו לסנן גם מתכונים שמכילים גבינה, ולכן חשוב לנסח זאת בבירור.

- **יצירת רשימת קניות**. נרצה ליצור רשימת קניות שמתחשבת במה שכבר יש לנו בבית.

  כדי לממש את הפונקציונליות הזאת, אפשר לנסות לפתור הכול בהנחיה אחת, או לחלק את המשימה לשתי הנחיות. ננסה את האפשרות השנייה. כאן אנחנו מציעים להוסיף הנחיה נוספת, אבל כדי שזה יעבוד צריך להוסיף את התוצאה של ההנחיה הראשונה כהקשר להנחיה השנייה.

  אתרו את קטע הקוד שמדפיס את התוצאה של ההנחיה הראשונה והוסיפו מתחתיו את הקוד הבא:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  שימו לב לדברים הבאים:

  1. אנחנו בונים הנחיה חדשה על ידי הוספת התוצאה מההנחיה הראשונה להנחיה החדשה:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. אנחנו יוצרים בקשה חדשה, אבל מתחשבים גם במספר האסימונים שביקשנו בהנחיה הראשונה, ולכן הפעם נציין `max_output_tokens` הוא 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     כשמריצים את הקוד הזה, מתקבל הפלט הבא:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## שיפור ההגדרה שלך

עד כה יש לנו קוד שעובד, אבל יש כמה שינויים שכדאי לבצע כדי לשפר עוד את הדברים. הנה כמה דברים שכדאי לעשות:

- **הפרידו סודות מהקוד**, כמו מפתח ה-API. סודות לא שייכים לקוד ויש לאחסן אותם במקום מאובטח. כדי להפריד סודות מהקוד, אפשר להשתמש במשתני סביבה ובספריות כמו `python-dotenv` כדי לטעון אותם מקובץ. כך זה ייראה בקוד:

  1. צרו קובץ `.env` עם התוכן הבא:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > שימו לב, עבור Azure OpenAI ב-Microsoft Foundry, יש להגדיר במקום זאת את משתני הסביבה הבאים:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     בקוד, טוענים את משתני הסביבה כך:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **כמה מילים על אורך הפלט**. כדאי לשקול כמה אסימונים נחוצים כדי ליצור את הטקסט הרצוי. אסימונים עולים כסף, ולכן כשאפשר, כדאי לנסות לחסוך במספר האסימונים שבהם משתמשים. למשל, האם אפשר לנסח את ההנחיה כך שנשתמש בפחות אסימונים?

  כדי לשנות את מספר האסימונים, אפשר להשתמש בפרמטר `max_output_tokens` לדוגמה, אם רוצים להשתמש ב-100 אסימונים, עושים כך:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **ניסויים בטמפרטורה**. עד כה לא הזכרנו את הטמפרטורה, אבל היא משפיעה באופן חשוב על אופן הפעולה של התוכנית שלנו. ככל שערך הטמפרטורה גבוה יותר, כך הפלט אקראי יותר. לעומת זאת, ככל שערך הטמפרטורה נמוך יותר, כך הפלט צפוי יותר. כדאי לחשוב אם רוצים שהפלט יהיה מגוון או לא.

  כדי לשנות את הטמפרטורה, אפשר להשתמש בפרמטר `temperature` לדוגמה, אם רוצים להשתמש בטמפרטורה של 0.5, עושים כך:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > שימו לב, ככל שהערך קרוב יותר ל-1.0, הפלט מגוון יותר.

- **הדגימה תלויה במודל ובהגדרות ההיסק**. הדוגמאות האלה משתמשות ב- `gpt-6-luna` כאשר ההיסק מושבת. מחברות העבודה בנושא `githubmodels-*` טמפרטורה ודוגמת JavaScript משתמשות ב-Chat Completions, ולכן הן מגדירות את `reasoning_effort="none"` ואת `max_completion_tokens` במקום זאת. יש להשאיר את ההגדרה הזו כשמשווים בין טמפרטורות. דוגמאות ישנות יותר של `gpt-5-mini` לא תמכו בבקרות הדגימה האלה, והבחירה הקודמת ב-Llama המתארח תוצא משימוש לפני מועד הבדיקה שלנו. עבור מודל שפועל כשההיסק מופעל, יש להשתמש ב:
  - **הנדסת הנחיות** - הוראות ברורות, דוגמאות ופלט מובנה (ראו את השיעור [04 - הנדסת הנחיות](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ממלאים את התפקיד שמילאו בעבר פרמטרי הדגימה.
  - **בקרות היסק** - פרמטרים כמו רמת מאמץ ההיסק/רמת הפירוט מאזנת בין עומק ההיסק לבין זמן האחזור והעלות.

  עיינו בהנחיות לגבי הפרמטרים של [GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) ובמידע על התמיכה של [Azure בהיסק](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) לפני מעבר בין מודלים. מודל שתומך בהיסק אינו מקבל בהכרח גם פרמטרי דגימה. גם אסימון שמוגדר כתקרה נמוכה כולל אסימוני היסק, ולכן בתרגילים הקצרים האלה ההיסק מושבת כדי להשאיר מקום לפלט גלוי.

## משימה

במשימה הזו תוכלו לבחור מה לבנות.

הנה כמה הצעות:

- שפרו עוד את אפליקציית יצירת המתכונים. שחקו עם ערכי הטמפרטורה ועם ההנחיות כדי לראות מה תוכלו ליצור.
- בנו "חבר ללימודים". האפליקציה אמורה לענות על שאלות בנושא מסוים, למשל Python. תוכלו להשתמש בהנחיות כמו "מהו נושא מסוים ב-Python?", או בהנחיה שמבקשת להציג קוד בנושא מסוים וכדומה.
- בוט היסטוריה: הפיחו חיים בהיסטוריה. הנחו את הבוט לגלם דמות היסטורית מסוימת ושאלו אותו שאלות על חייה ועל התקופה שבה חיה.

## פתרון

### חבר ללימודים

לפניכם הנחיית פתיחה. בדקו כיצד תוכלו להשתמש בה ולשנות אותה לפי טעמכם.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### בוט היסטוריה

הנה כמה הנחיות שאפשר להשתמש בהן:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## בדיקת ידע

מה עושה המושג טמפרטורה?

1. הוא קובע עד כמה הפלט אקראי.
1. הוא קובע מה יהיה אורך התשובה.
1. הוא קובע כמה אסימונים ישמשו.

## 🚀 אתגר

כשאתם עובדים על המשימה, נסו לשנות את הטמפרטורה ולהגדיר אותה ל-0, ל-0.5 ול-1. זכרו ש-0 הוא הערך שהפלט בו מגוון פחות מכול, ו-1 הוא הערך שהפלט בו מגוון יותר מכול. איזה ערך מתאים ביותר לאפליקציה שלכם?

## כל הכבוד! המשיכו ללמוד

לאחר שתסיימו את השיעור הזה, עיינו באוסף שלנו בנושא [למידה של בינה מלאכותית גנרטיבית](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להעמיק את הידע שלכם בבינה מלאכותית גנרטיבית!

עברו לשיעור 7, שבו נלמד כיצד [לבנות יישומי צ'אט](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->