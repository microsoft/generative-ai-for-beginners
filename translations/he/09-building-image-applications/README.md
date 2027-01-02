# בניית יישומים ליצירת תמונות

[![בניית יישומים ליצירת תמונות](../../../translated_images/he/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

יש ב־LLM יותר מיצירת טקסט. אפשר גם ליצור תמונות מתיאורים טקסטואליים. תמונות כאמצעי ביטוי שימושיות בתחומי הטכנולוגיה הרפואית, האדריכלות, התיירות, פיתוח המשחקים, השיווק ועוד. בשיעור הזה נבחן את הדגמים העדכניים של **GPT Image** ונבנה יישום ליצירת תמונות.

## מבוא

יצירת תמונות מאפשרת להפוך הנחיה בשפה טבעית לתמונה. בשיעור הזה נעבוד עם **`gpt-image`** משפחת המודלים של OpenAI מהדור הנוכחי, הזמינה ב־ **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** ובפלטפורמת OpenAI. מודלים אלה מחליפים את מודלי DALL·E הישנים יותר (DALL·E 2/ו־3, שהם מדור קודם).

לאורך השיעור נשתמש בסטארט־אפ בדיוני בשם **Edu4All**, שבונה כלי למידה. הצוות רוצה ליצור איורים למטלות ולחומרי לימוד.

## מטרות הלמידה

בסוף השיעור תוכלו:

- להסביר מהי יצירת תמונות והיכן היא שימושית.
- להבין את משפחת המודלים של `gpt-image` ואת ההבדלים בינה לבין מודלי DALL·E מדור קודם.
- לבנות יישום ליצירת תמונות ב־Python (וב־TypeScript / וב־.NET).
- לערוך תמונות ולהחיל אמצעי הגנה באמצעות מטא־הנחיות.

## מהי יצירת תמונות?

מודלים ליצירת תמונות יוצרים תמונות מהנחיית טקסט. מודלים מודרניים כגון `gpt-image` מבוססים על טכניקות של שנאים ודיפוזיה: במהלך האימון המודל לומד את הקשר בין טקסט לתמונות, ואז, בהינתן הנחיה, הוא מסיר בהדרגה ״רעש״ מתמונה אקראית כדי ליצור תמונה התואמת לתיאור.

שתי משפחות מוכרות של מודלים ליצירת תמונות הן:

- **`gpt-image` (OpenAI)** — הדור הנוכחי, שבו נשתמש בשיעור הזה. הוא תומך ביצירת תמונות מטקסט ובעריכת תמונות (ובמילוי אזורים באמצעות מסכה).
- **Midjourney** — מודל פופולרי של צד שלישי עם שירות משלו ותהליך עבודה המבוסס על Discord.

> מודלי התמונות הישנים יותר של OpenAI — **DALL·E 2** ו־ **DALL·E 3** — הם מדור קודם. DALL·E 3 אינו זמין עוד לפריסות חדשות, ותכונות כמו `create_variation` היו קיימות רק ב־DALL·E 2. ליישומים חדשים השתמשו במודלי `gpt-image` .

### באיזה מודל `gpt-image` כדאי להשתמש?

**סקירת מחזור חיים, 11 בדצמבר 2026:** הדוגמאות ב־Python וב־TypeScript משתמשות כעת ב־ **`gpt-image-2.5-flare`**, בתבניות הבקשות ליצירה ולעריכה המתוארות בהמשך. Flare היא אפשרות מהירה לשימוש יומיומי ליצירת תמונות; נשתמש באיכות בינונית במקום בהגדרה המרבית והיקרה יותר. המעבר הזה מונע את ההשבתה הישירה של OpenAI, אך הוא `gpt-image-2` אינו מבטיח שלא תהיה הוצאה משימוש עד 11 ביוני 2027 **ואינו מבטיח שלא תהיה הוצאה משימוש עד 11 ביוני 2027**. ל־Azure ול־OpenAI הישירה יש לוחות זמנים שונים.

| מודל | הערות |
| --- | --- |
| **`gpt-image-2.5-flare`** | הבחירה החדשה בדוגמאות. לוח הזמנים הכללי של Azure מציין את גרסה `2026-09-09`, בזמינות כללית, עם מועד פרישה ב־9 בספטמבר 2027; במקביל, בתיעוד Images API מצוין צילום המצב `2026-09-08`. בדקו את גרסת הפריסה ואת ה־SKU המדויקים, ואל תתייחסו לתאריכים האלה כאילו הם בני־החלפה. ב־OpenAI הישירה נעשה שימוש בצילום המצב `gpt-image-2.5-flare-2026-09-08`, ולא הוכרזה השבתה בלוח הזמנים שנבדק; אין בכך הבטחה לשישה חודשים. |
| `gpt-image-2` | הבחירה הקודמת בדוגמאות. גרסת Azure `2026-04-21` תצא משימוש ב־21 באוקטובר 2027. OpenAI הישירה הוציאה אותה משימוש והיא תושבת ב־10 בפברואר 2027. |
| `gpt-image-2.5-sunburst` | אפשרות נוספת של Azure בזמינות כללית, לפי לוח הזמנים. אין צורך בה לתרגיל הזה; לפני מעבר אליה, בדקו את העלות והאיכות שלה. |
| `gpt-image-1.5` | מועד הפרישה של Azure, 16 ביוני 2027, הוא רק חמישה ימים אחרי תאריך הסף, ואינו מבטיח היעדר הוצאה משימוש. OpenAI הישירה השביתה אותה ב־1 בדצמבר 2026. |
| `gpt-image-1-mini` | Azure תוציא אותה משימוש ב־7 באפריל 2027; OpenAI הישירה השביתה אותה ב־1 בדצמבר 2026. היא אינה תחליף לתקופה הזאת. |
| `gpt-image-1` | הצעת התצוגה המקדימה של Azure יצאה משימוש ב־28 באוקטובר 2026. אל תפרסו אותה. |

בתיעוד Azure מופיעה Flare בנקודת הקצה v1 ליצירת תמונות [ליצירה](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) ובנקודת הקצה [לעריכה](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). שתיהן מקבלות `1024x1024`, `quality="medium"` ומחזירות נתוני תמונה בקידוד base64. אל תשלחו את הפרמטר מדור קודם `output_format="png"` ואת הפרמטר `response_format` . כרטיס המודל של [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) מאשר תמיכה ביצירה, בעריכה ובמילוי אזורים עבור צילום המצב הישיר של OpenAI.

לפני הקצאת משאבים, השלימו את [סקירת מחזור החיים של הספק](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), לרבות מועדי הוצאה משימוש ללקוחות חדשים, זמינות באזורים ועלות. תבניות ה־API נבדקו מול התיעוד ובאמצעות בדיקות לא מקוונות, ולא בפריסת תמונות פעילה.

**המעבדה הפעילה עדיין חסומה בתקופת הסקירה הזאת.** לא נמצאה רשומת Flare
בקטלוג האזורי של משאב הבדיקה שנבדק, ולא נפרס מודל תמונות. מדיניות התמונות של OpenAI הישירה מספקת הודעה מוקדמת של שלושה חודשים על פרישה
ולא של שישה חודשים. ההוראות שלהלן משמרות את תרגיל היצירה והעריכה עבור פריסה שאושרה בנפרד; לא נתוני PNG מדומים
ולא יצירת טקסט מקומית ב־Foundry מאמתים את מעבדת התמונות הזאת.
ולא נתוני PNG מדומים
ולא יצירת טקסט מקומית ב־Foundry מאמתים את מעבדת התמונות הזאת.

> **חשוב:** `gpt-image` מודלים מחזירים את התמונה שנוצרה כנתוני **base64** (`b64_json`), ולא ככתובת URL. הקוד שלכם מפענח את מחרוזת ה־base64 לבתים ושומר אותם — אין כתובת URL של תמונה להורדה.

## הגדרה

אפשר להריץ את הדוגמאות מול **Azure OpenAI ב־Microsoft Foundry** (את `aoai-*` הדוגמאות) או את **פלטפורמת OpenAI** (את `oai-*` הדוגמאות).

### 1. יצירת מודל ופריסתו

ב־Azure, בחרו פריסה של `gpt-image-2.5-flare` לאחר בדיקת הגרסה המדויקת, האזור ומחזור החיים שלמעלה. השתמשו במדריך [ליצירת משאב](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) אם עדיין אין לכם משאב תואם. ב־OpenAI הישירה, ודאו שיש לכם גישה ל־ `gpt-image-2.5-flare-2026-09-08`. בקשות תמונה כרוכות בתשלום; הסקריפט ל־OpenAI הישירה שולח בקשה אחת ליצירה ובקשה אחת לעריכה.

### 2. הגדרת `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

את הערכים האלה תוכלו למצוא בדף **הפריסות** של המשאב שלכם ב־ [פורטל Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). שמרו על פריסת התמונות בנפרד מ־ `AZURE_OPENAI_DEPLOYMENT`, שמשמש בשיעורים אחרים ליצירת טקסט. הסקריפטים העצמאיים של Azure ויישום TypeScript עדיין מקבלים את המשתנה הישן כחלופה להגדרות קיימות שמיועדות לתמונות בלבד.

ב־OpenAI הישירה, הגדירו את `OPENAI_API_KEY`. ברירת המחדל של הסקריפט היא צילום המצב המתוארך של Flare; הגדירו את `OPENAI_IMAGE_MODEL` רק אם אתם בוחרים במכוון מודל תמונות תואם אחר שמחזור החיים שלו נבדק.

### 3. התקנת הספריות

צרו `requirements.txt`:

```text
python-dotenv
openai
pillow
```

לאחר מכן צרו סביבה וירטואלית והפעילו אותה, והתקינו את החבילות הבאות:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## בניית היישום

צרו את `app.py` באמצעות הקוד הבא. הוא יוצר תמונה ושומר אותה כקובץ PNG.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

הריצו אותו באמצעות `python app.py`. קובץ PNG יישמר תחת `images/`.

> כל קריאה ל־ `images.generate` יוצרת תמונה אחרת עבור אותה הנחיה — מודלים ליצירת תמונות אינם מקבלים פרמטר `temperature` של (שמשמש לבקרת יצירת טקסט). כדי לקבל גיוון, פשוט קראו שוב ל־API; כדי לצמצם את הגיוון, נסחו הנחיה ספציפית יותר.

## עריכת תמונות

`gpt-image` מודלים יכולים **לערוך** תמונה קיימת: מספקים את התמונה, מסכת **אופציונלית** (המסמנת את האזור שיש לשנות), והנחיה המתארת את השינוי. בדומה ליצירה, תוצאות העריכה מוחזרות כנתוני base64. המסכה חייבת להיות קובץ PNG שגודלו קטן מ־4 MB, ממדיה זהים לממדי תמונת הקלט, ובו פיקסלים שקופים באזור המיועד לשינוי.

הריצו את הדוגמה הזאת מתיקיית השיעור כדי להשתמש בתמונת הטרקלין ובמסכה התואמת שבתוך `images/`. היא משתמשת באותו לקוח ובאותה פריסה כמו דוגמת היצירה. השתמשו ב־ `images.edit`, ולא בפעולת DALL-E שהוצאה משימוש `images.create_variation` .

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/he/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/he/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/he/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## הצבת גבולות באמצעות מטא־הנחיות

אחרי שתוכלו ליצור תמונות, תצטרכו אמצעי הגנה כדי שהיישום שלכם לא יפיק תוכן לא בטוח או כזה שאינו תואם למותג. מטא־הנחיה **היא** טקסט שמוסיפים לפני ההנחיה של המשתמש כדי להגביל את הפלט של המודל.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# pass `prompt` to client.images.generate(...)
```

כל תמונה נוצרת כעת בתוך הגבולות שמציבה המטא־הנחיה. שלבו זאת עם מסנני התוכן המובנים ב־Microsoft Foundry כדי ליצור הגנה רב־שכבתית.

## מטלה — נאפשר לתלמידים

תלמידי Edu4All זקוקים לתמונות עבור המטלות שלהם. בנו יישום שיוצר תמונות של **אנדרטאות** (אתם תבחרו אילו אנדרטאות) המוצבות בהקשרים שונים ויצירתיים — למשל, אתר מפורסם בשעת שקיעה כשילד מביט בו.

נסו בעצמכם, ואז השוו לפתרונות לדוגמה:

- **Python (פתרון) של Azure:** השוו את העבודה שלכם ל־ [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **יישום (Azure) ב־Python:** עיינו בדוגמה המלאה ליצירת תמונות בקובץ [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **יישום (OpenAI) ב־Python:** ראו את הדוגמה ל־OpenAI הישירה בקובץ [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **יישום (Azure) ב־TypeScript:** עיינו בפרויקט ליצירת תמונות [המלא](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET (Azure) מחברת:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) עדיין משתמשת בנתיב ה־SDK הישן שלה. עדיין יש לאמת את חוזה הבקשות של Flare ואת סביבת הריצה שלה; למעבר הזה השתמשו בדוגמת v1 ב־Python או ב־TypeScript.

לתרגול מודרך, עבדו עם המחברות שבתיקיית [Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` עבור Azure או `oai-assignment.ipynb` עבור OpenAI.

## כל הכבוד! המשיכו ללמוד

לאחר שתסיימו את השיעור, בקרו באוסף שלנו בנושא [למידה של בינה מלאכותית יוצרת](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להעמיק את הידע שלכם בבינה מלאכותית יוצרת!

עברו לשיעור 10 כדי להמשיך ללמוד.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->