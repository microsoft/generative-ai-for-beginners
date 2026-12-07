# בניית יישומים ליצירת טקסט

[![בניית יישומים ליצירת טקסט](../../../translated_images/he/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור הזה)_

עד כה, לאורך תוכנית הלימודים הזו, ראיתם שיש מושגי יסוד כמו הנחיות, ואפילו תחום שלם שנקרא "הנדסת הנחיות". כלים רבים שאפשר לקיים איתם אינטראקציה, כמו ChatGPT,‏ Office 365,‏ Microsoft Power Platform ועוד, מאפשרים לכם להשתמש בהנחיות כדי להשיג מטרה כלשהי.

כדי להוסיף חוויה כזו ליישום, עליכם להבין מושגים כמו הנחיות והשלמות, ולבחור ספרייה לעבוד איתה. זה בדיוק מה שתלמדו בפרק הזה.

## מבוא

בפרק הזה תלמדו:

- על ספריית openai ועל מושגי היסוד שלה.
- לבנות יישום ליצירת טקסט באמצעות openai.
- להבין כיצד להשתמש במושגים כמו הנחיה, טמפרטורה ואסימונים כדי לבנות יישום ליצירת טקסט.

## מטרות הלמידה

בסוף השיעור הזה תוכלו:

- להסביר מהו יישום ליצירת טקסט.
- לבנות יישום ליצירת טקסט באמצעות openai.
- להגדיר את היישום כך שישתמש ביותר או בפחות אסימונים, וגם לשנות את הטמפרטורה לקבלת פלט מגוון.

## מהו יישום ליצירת טקסט?

בדרך כלל, כשבונים יישום יש לו ממשק מסוג כלשהו, כמו אלה:

- מבוסס פקודות. יישומי מסוף הם יישומים טיפוסיים שבהם מקלידים פקודה והיא מבצעת משימה. לדוגמה, `git` הוא יישום מבוסס פקודות.
- ממשק משתמש (UI). לחלק מהיישומים יש ממשקי משתמש גרפיים (GUIs) שבהם לוחצים על לחצנים, מזינים טקסט, בוחרים אפשרויות ועוד.

### יישומי מסוף וממשק משתמש מוגבלים

השוו זאת ליישום מבוסס פקודות שבו מקלידים פקודה:

- **הוא מוגבל**. אי אפשר פשוט להקליד פקודה כלשהי, אלא רק פקודות שהיישום תומך בהן.
- **ספציפי לשפה**. יש יישומים שתומכים בשפות רבות, אבל כברירת מחדל היישום נבנה עבור שפה מסוימת, גם אם אפשר להוסיף תמיכה בשפות נוספות.

### היתרונות של יישומים ליצירת טקסט

אז במה שונה יישום ליצירת טקסט?

ביישום ליצירת טקסט יש לכם יותר גמישות; אינכם מוגבלים לקבוצה של פקודות או לשפת קלט מסוימת. במקום זאת, אפשר להשתמש בשפה טבעית כדי לקיים אינטראקציה עם היישום. יתרון נוסף הוא שכבר מקיימים אינטראקציה עם מקור נתונים שאומן על מאגר עצום של מידע, בעוד שיישום מסורתי עשוי להיות מוגבל לתוכן של מסד נתונים.

### מה אפשר לבנות בעזרת יישום ליצירת טקסט?

יש הרבה דברים שאפשר לבנות. לדוגמה:

- **צ'אטבוט**. צ'אטבוט שעונה על שאלות בנושאים כמו החברה שלכם והמוצרים שלה עשוי להתאים היטב.
- **עוזר**. מודלי שפה גדולים (LLMs) מצוינים במשימות כמו סיכום טקסט, הפקת תובנות מטקסט, יצירת טקסט כמו קורות חיים ועוד.
- **עוזר קוד**. בהתאם למודל השפה שבו תשתמשו, תוכלו לבנות עוזר קוד שיעזור לכם לכתוב קוד. לדוגמה, תוכלו להשתמש במוצר כמו GitHub Copilot, וכן ב-ChatGPT, כדי לעזור לכם לכתוב קוד.

## איך אפשר להתחיל?

ובכן, עליכם למצוא דרך להשתלב עם LLM, מה שבדרך כלל כרוך באחת משתי הגישות הבאות:

- שימוש ב-API. כאן אתם בונים בקשות אינטרנט עם ההנחיה שלכם ומקבלים בחזרה טקסט שנוצר.
- שימוש בספרייה. ספריות עוזרות לעטוף את הקריאות ל-API ולהקל את השימוש בהן.

## ספריות/ערכות SDK

יש כמה ספריות מוכרות לעבודה עם LLMs, כמו:

- **openai**, הספרייה הזו מקלה על החיבור למודל שלכם ועל שליחת הנחיות.

יש גם ספריות שפועלות ברמה גבוהה יותר, כמו:

- **Langchain**.‏ Langchain מוכרת היטב ותומכת ב-Python.
- **Semantic Kernel**.‏ Semantic Kernel היא ספרייה של Microsoft שתומכת בשפות C#,‏ Python ו-Java.

## היישום הראשון באמצעות openai

בואו נראה כיצד נוכל לבנות את היישום הראשון שלנו, אילו ספריות דרושות לנו, מה נדרש ועוד.

### התקנת openai

יש הרבה ספריות לאינטראקציה עם OpenAI או Azure OpenAI. אפשר להשתמש גם בשפות תכנות רבות, כמו C#,‏ Python,‏ JavaScript,‏ Java ועוד. בחרנו להשתמש בספריית Python של `openai`, ולכן נשתמש ב-`pip` כדי להתקין אותה.

```bash
pip install openai
```

### יצירת משאב

עליכם לבצע את השלבים הבאים:

- יצירת חשבון ב-Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- קבלת גישה ל-Azure OpenAI. עברו אל [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ובקשו גישה.

  > [!NOTE]
  > בעת כתיבת הדברים, יש להגיש בקשה לקבלת גישה ל-Azure OpenAI.

- התקנת Python <https://www.python.org/>
- יצירת משאב Azure OpenAI Service. ראו במדריך הזה כיצד [ליצור משאב](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### איתור מפתח ה-API ונקודת הקצה

בשלב הזה עליכם לומר לספריית `openai` באיזה מפתח API להשתמש. כדי למצוא את מפתח ה-API, עברו למקטע "Keys and Endpoint" של משאב Azure OpenAI והעתיקו את הערך "Key 1".

![חלונית המשאב Keys and Endpoint בפורטל Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

עכשיו, לאחר שהעתקתם את המידע הזה, בואו נגדיר את הספריות להשתמש בו.

> [!NOTE]
> כדאי להפריד את מפתח ה-API מהקוד שלכם. אפשר לעשות זאת באמצעות משתני סביבה.
>
> - הגדירו את משתנה הסביבה `OPENAI_API_KEY` למפתח ה-API שלכם.
>   `export OPENAI_API_KEY='sk-...'`

### הגדרת תצורה ל-Azure

אם אתם משתמשים ב-Azure OpenAI (שכעת הוא חלק מ-Microsoft Foundry), כך מגדירים את התצורה. אנחנו משתמשים בלקוח הסטנדרטי `OpenAI` המכוון לנקודת הקצה `/openai/v1/` של Azure OpenAI, שתואמת ל-Responses API ואינה דורשת `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

למעלה הגדרנו את הדברים הבאים:

- `api_key`, זהו מפתח ה-API שלכם, שאפשר למצוא בפורטל Azure או בפורטל Microsoft Foundry.
- `base_url`, זוהי נקודת הקצה של משאב Foundry שלכם, בתוספת `/openai/v1/`. נקודת הקצה היציבה v1 פועלת גם עם OpenAI וגם עם Azure OpenAI, ללא ניהול של `api_version`.

> [!NOTE] > `os.environ` קורא משתני סביבה. אפשר להשתמש בו כדי לקרוא משתני סביבה כמו `AZURE_OPENAI_API_KEY` ו-`AZURE_OPENAI_ENDPOINT`. הגדירו את משתני הסביבה האלה במסוף שלכם או באמצעות ספרייה כמו `dotenv`.

## יצירת טקסט

כדי ליצור טקסט, משתמשים ב-Responses API דרך המתודה `responses.create`. הנה דוגמה:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

בקוד שלמעלה אנחנו יוצרים תגובה ומעבירים את המודל שבו רוצים להשתמש ואת ההנחיה. לאחר מכן אנחנו מדפיסים את הטקסט שנוצר באמצעות `response.output_text`.

### שיחות מרובות תורות

Responses API מתאים היטב הן ליצירת טקסט בתור יחיד והן לצ'אטבוטים מרובי תורות — מעבירים רשימה של הודעות ב-`input` כדי לבנות שיחה:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

נעסוק בפונקציונליות הזו בהרחבה בפרק הבא.

## תרגיל - יישום יצירת הטקסט הראשון שלכם

עכשיו, לאחר שלמדנו כיצד להגדיר ולהגדיר את openai, הגיע הזמן לבנות את יישום יצירת הטקסט הראשון שלכם. כדי לבנות את היישום, בצעו את השלבים הבאים:

1. צרו סביבה וירטואלית והתקינו את openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > אם אתם משתמשים ב-Windows, הקלידו `venv\Scripts\activate` במקום `source venv/bin/activate`.

   > [!NOTE]
   > אתרו את מפתח Azure OpenAI שלכם באמצעות מעבר אל [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) וחיפוש `Open AI`, בחרו ב-`Open AI resource`, לאחר מכן בחרו ב-`Keys and Endpoint` והעתיקו את הערך `Key 1`.

1. צרו קובץ _app.py_ והכניסו בו את הקוד הבא:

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
   > אם אתם משתמשים ב-OpenAI רגיל (לא Azure), השתמשו ב-`client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ללא `base_url`) והעבירו שם של מודל כמו `gpt-5-mini` במקום שם פריסה.

   אתם אמורים לראות פלט כמו זה:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## סוגי הנחיות שונים למטרות שונות

עכשיו ראיתם כיצד ליצור טקסט באמצעות הנחיה. יש לכם אפילו תוכנית שפועלת, שאפשר לשנות ולהתאים כדי ליצור סוגים שונים של טקסט.

אפשר להשתמש בהנחיות לכל מיני משימות. לדוגמה:

- **יצירת סוג מסוים של טקסט**. לדוגמה, אפשר ליצור שיר, שאלות לחידון וכדומה.
- **חיפוש מידע**. אפשר להשתמש בהנחיות כדי לחפש מידע, כמו בדוגמה הבאה: 'מה המשמעות של CORS בפיתוח אתרים?'.
- **יצירת קוד**. אפשר להשתמש בהנחיות כדי ליצור קוד, למשל לפתח ביטוי רגולרי לאימות כתובות דוא"ל, או ליצור תוכנית שלמה, כמו יישום אינטרנט.

## מקרה שימוש מעשי יותר: מחולל מתכונים

דמיינו שיש לכם מצרכים בבית ואתם רוצים לבשל משהו. לשם כך, אתם צריכים מתכון. דרך אחת למצוא מתכונים היא להשתמש במנוע חיפוש, ואפשר גם להשתמש ב-LLM.

אפשר לכתוב הנחיה כזו:

> "הציגו לי 5 מתכונים למנה עם המרכיבים הבאים: עוף, תפוחי אדמה וגזר. עבור כל מתכון, פרטו את כל המרכיבים שבהם נעשה שימוש"

בהינתן ההנחיה שלמעלה, ייתכן שתקבלו תגובה דומה לזו:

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

התוצאה הזו מצוינת; עכשיו אני יודע מה לבשל. בשלב הזה, השיפורים הבאים עשויים להועיל:

- לסנן מרכיבים שאני לא אוהב או שאני אלרגי אליהם.
- ליצור רשימת קניות, למקרה שאין לי את כל המרכיבים בבית.

עבור המקרים שלמעלה, נוסיף הנחיה נוספת:

> "אנא הסירו מתכונים עם שום, כי אני אלרגי, והחליפו אותו במשהו אחר. בנוסף, אנא צרו רשימת קניות עבור המתכונים, בהתחשב בכך שכבר יש לי בבית עוף, תפוחי אדמה וגזר."

עכשיו יש לכם תוצאה חדשה, כלומר:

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

אלה חמשת המתכונים שלכם, בלי שום, וגם רשימת קניות שמתחשבת במה שכבר יש לכם בבית.

## תרגיל - בניית מחולל מתכונים

עכשיו, לאחר שהרצנו תרחיש לדוגמה, נכתוב קוד שיתאים לתרחיש שהוצג. לשם כך, בצעו את השלבים הבאים:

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

   > הערה, ה-LLM שלכם אינו דטרמיניסטי, ולכן ייתכן שתקבלו תוצאות שונות בכל פעם שתפעילו את התוכנית.

   מצוין, בואו נראה כיצד אפשר לשפר את הדברים. כדי לשפר אותם, אנחנו רוצים לוודא שהקוד גמיש, כך שאפשר יהיה לשנות את המרכיבים ואת מספר המתכונים.

1. נשנה את הקוד כך:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   הרצת הקוד הזה לבדיקה עשויה להיראות כך:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### שיפור באמצעות הוספת מסנן ורשימת קניות

עכשיו יש לנו יישום עובד שמסוגל ליצור מתכונים, והוא גמיש משום שהוא מסתמך על קלט מהמשתמש, הן בנוגע למספר המתכונים והן בנוגע למרכיבים שבהם נעשה שימוש.

כדי לשפר אותו עוד, נרצה להוסיף את הדברים הבאים:

- **סינון מרכיבים**. אנחנו רוצים להיות מסוגלים לסנן מרכיבים שאנחנו לא אוהבים או שאנחנו אלרגיים אליהם. כדי לבצע את השינוי הזה, אפשר לערוך את ההנחיה הקיימת שלנו ולהוסיף בסופה תנאי סינון, כך:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  למעלה, אנחנו מוסיפים את `{filter}` לסוף ההנחיה, וגם קולטים מהמשתמש את ערך הסינון.

  קלט לדוגמה להפעלת התוכנית עשוי להיראות כך:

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

  כפי שאתם רואים, כל המתכונים שמכילים חלב סוננו. אבל אם יש לכם אי-סבילות ללקטוז, ייתכן שתרצו לסנן גם מתכונים שמכילים גבינה, ולכן חשוב להבהיר זאת.

- **יצירת רשימת קניות**. אנחנו רוצים ליצור רשימת קניות שתתחשב במה שכבר יש לנו בבית.

  עבור הפונקציונליות הזו, אפשר לנסות לפתור הכול בהנחיה אחת או לפצל לשתי הנחיות. ננסה את הגישה השנייה. כאן אנחנו מציעים להוסיף הנחיה נוספת, אבל כדי שזה יעבוד, עלינו להוסיף את התוצאה של ההנחיה הראשונה כהקשר להנחיה השנייה.

  אתרו בקוד את החלק שמדפיס את התוצאה מההנחיה הראשונה, והוסיפו את הקוד הבא מתחתיו:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  שימו לב לדברים הבאים:

  1. אנחנו בונים הנחיה חדשה על ידי הוספת התוצאה מההנחיה הראשונה להנחיה החדשה:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. אנחנו שולחים בקשה חדשה, אך מביאים בחשבון גם את מספר האסימונים שביקשנו בהנחיה הראשונה, ולכן הפעם אנחנו מגדירים את `max_output_tokens` ל-1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     בהרצת הקוד הזה, אנחנו מקבלים כעת את הפלט הבא:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## שיפור ההגדרה שלכם

עד כה יש לנו קוד שעובד, אבל יש כמה התאמות שכדאי לבצע כדי לשפר אותו עוד יותר. הנה כמה דברים שכדאי לעשות:

- **הפרדת סודות מהקוד**, כמו מפתח ה-API. סודות לא שייכים לקוד ויש לאחסן אותם במקום מאובטח. כדי להפריד סודות מהקוד, אפשר להשתמש במשתני סביבה ובספריות כמו `python-dotenv` כדי לטעון אותם מקובץ. כך זה ייראה בקוד:

  1. יוצרים קובץ `.env` עם התוכן הבא:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > שימו לב, עבור Azure OpenAI ב-Microsoft Foundry, צריך להגדיר במקום זאת את משתני הסביבה הבאים:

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

- **כמה מילים על אורך הטוקנים**. כדאי להביא בחשבון כמה טוקנים דרושים לנו כדי ליצור את הטקסט הרצוי. טוקנים עולים כסף, ולכן במידת האפשר כדאי לנסות לחסוך במספר הטוקנים שבהם אנו משתמשים. לדוגמה, האם אפשר לנסח את ההנחיה כך שנשתמש בפחות טוקנים?

  כדי לשנות את מספר הטוקנים שבהם משתמשים, אפשר להשתמש בפרמטר `max_output_tokens`. לדוגמה, אם רוצים להשתמש ב-100 טוקנים, עושים כך:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **התנסות בטמפרטורה**. עד כה לא הזכרנו את הטמפרטורה, אך היא גורם חשוב בהקשר של ביצועי התוכנית שלנו. ככל שערך הטמפרטורה גבוה יותר, כך הפלט יהיה אקראי יותר. לעומת זאת, ככל שערך הטמפרטורה נמוך יותר, כך הפלט יהיה צפוי יותר. כדאי לשקול אם רוצים גיוון בפלט.

  כדי לשנות את הטמפרטורה, אפשר להשתמש בפרמטר `temperature`. לדוגמה, אם רוצים להשתמש בטמפרטורה של 0.5, עושים כך:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > שימו לב, ככל שהערך קרוב יותר ל-1.0, כך הפלט מגוון יותר.

- **מודלי חשיבה לא משתמשים ב-`temperature`**. זהו שינוי חשוב ב-2026. המודלים העדכניים שאינם יוצאים משימוש ב-Microsoft Foundry הם **מודלי חשיבה** (משפחת GPT-5, סדרת o) - והם **לא תומכים ב-`temperature` או ב-`top_p`** (וגם לא ב-`max_tokens`; השתמשו ב-`max_output_tokens`). אם שולחים `temperature` אל `gpt-5-mini`, מתקבלת שגיאת "parameter not supported". לכן, כדי לנסות את דוגמת הטמפרטורה שלמעלה, יש להפנות אותה למודל שעדיין תומך בבקרות דגימה - לדוגמה, מודל **Llama** פתוח כמו `Llama-3.3-70B-Instruct` מתוך [קטלוג המודלים של Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), שנקרא באמצעות נקודת הקצה Foundry Models / Azure AI Inference (באותו אופן כמו בדוגמאות של `githubmodels-*`). במודלי חשיבה כמו GPT-5, מכוונים את הפלט בדרך אחרת:
  - **הנדסת הנחיות** - הוראות ברורות, דוגמאות ופלט מובנה (ראו את השיעור [04 - הנדסת הנחיות](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) מחליפים את כפתורי הדגימה ששימשו לכך בעבר.
  - **בקרות חשיבה** - פרמטרים כמו מאמץ חשיבה ורמת פירוט מאזנים בין עומק החשיבה לבין זמן ההשהיה והעלות.

  בקיצור: `temperature`/`top_p` עדיין תקפים במודלים רבים (Llama, Mistral, Phi ומשפחת GPT-4.x - אף על פי ש-GPT-4.x יוצאת משימוש), אבל הכיוון הוא הנדסת הנחיות ובקרות חשיבה במודלי חשיבה כמו GPT-5.

## משימה

במשימה הזאת, אפשר לבחור מה לבנות.

הנה כמה הצעות:

- שפרו עוד את אפליקציית מחולל המתכונים. שחקו עם ערכי הטמפרטורה ועם ההנחיות כדי לראות מה תוכלו ליצור.
- בנו "חבר ללימודים". האפליקציה הזאת אמורה להיות מסוגלת לענות על שאלות בנושא, למשל Python. אפשר ליצור הנחיות כמו "מהו נושא מסוים ב-Python?", או הנחיה שאומרת, הצג לי קוד בנושא מסוים וכדומה.
- בוט היסטוריה: החיו את ההיסטוריה. הנחו את הבוט לגלם דמות היסטורית מסוימת ושאלו אותו שאלות על חייה ועל התקופה שבה חיה.

## פתרון

### חבר ללימודים

הנה הנחיית פתיחה. בדקו איך תוכלו להשתמש בה ולהתאים אותה להעדפותיכם.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### בוט היסטוריה

הנה כמה הנחיות שתוכלו להשתמש בהן:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## בדיקת ידע

מה עושה מושג הטמפרטורה?

1. הוא קובע עד כמה הפלט אקראי.
1. הוא קובע מה יהיה אורך התשובה.
1. הוא קובע בכמה טוקנים משתמשים.

## 🚀 אתגר

כשעובדים על המשימה, נסו לשנות את הטמפרטורה ולהגדיר אותה ל-0, ל-0.5 ול-1. זכרו ש-0 הוא הערך עם הכי פחות גיוון ו-1 הוא הערך עם הכי הרבה. איזה ערך מתאים ביותר לאפליקציה שלכם?

## עבודה נהדרת! המשיכו ללמוד

לאחר שתשלימו את השיעור הזה, בקרו ב[אוסף הלמידה בנושא בינה מלאכותית יוצרת](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להרחיב את הידע שלכם בתחום!

עברו לשיעור 7, שבו נבחן כיצד [לבנות אפליקציות צ'אט](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->