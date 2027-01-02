# תחילת העבודה עם הקורס הזה

אנחנו נרגשים מאוד שתתחילו את הקורס הזה ונראה מה תקבלו השראה לבנות בעזרת בינה מלאכותית יוצרת!

כדי להבטיח את הצלחתכם, בעמוד הזה מפורטים שלבי ההגדרה, הדרישות הטכניות והדרכים לקבלת עזרה בעת הצורך.

## שלבי ההגדרה

כדי להתחיל ללמוד בקורס הזה, עליכם לבצע את השלבים הבאים.

תחילה בחרו היכן **המודל שלכם** יפעל. הרצת Python במחשב הנייד שלכם אינה
הופכת שיעור למצב לא מקוון באופן אוטומטי: דוגמאות בענן עדיין שולחות בקשות אל
הספק שהוגדר עבורן. עיינו במדריך בנושא [ספקים ומחזור החיים](./03-providers.md?WT.mc_id=academic-105485-koreyst)
לפני שתבחרו מודל או תשלמו עבור פריסה.

| המטרה שלכם | נקודת התחלה |
| --- | --- |
| להשתמש במודלים בענן של Microsoft Foundry | פעלו לפי מדריך [ההגדרה של ספק הענן](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). כל מודל זקוק לפריסה, לשיטת אימות מותרת ולבדיקה של מחזור החיים. |
| להשתמש במשאב Foundry שבו מפתחות API מושבתים | השתמשו בדוגמת [Python ללא מפתח בשיעור 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) או בהגדרה הייעודית של שיעור 17. דוגמאות אחרות המבוססות על מפתחות דורשות התאמה; כניסה ל-CLI לבדה אינה משנה את שיטת האימות שלהן. |
| לבדוק מודל שהורדתם במכשיר שלכם | פעלו לפי [אבחון הטקסט של Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). זוהי בדיקת תצוגה מקדימה אופציונלית, ולא תחליף שאושר לשימוש במשך שישה חודשים במעבדות הענן. הריצו אותה באופן מקומי, מחוץ ל-Codespaces. |

### 1. צרו Fork למאגר הזה

[צרו Fork לכל המאגר הזה](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) לחשבון GitHub שלכם כדי שתוכלו לשנות כל קוד ולהשלים את האתגרים. תוכלו גם [לסמן בכוכב (🌟) את המאגר הזה](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) כדי למצוא אותו ומאגרים קשורים בקלות רבה יותר.

### 2. צרו Codespace

כדי למנוע בעיות בתלויות בעת הרצת הקוד, מומלץ להריץ את הקורס הזה בתוך [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

ב-Fork שלכם: **Code -> Codespaces -> New on main**

![תיבת דו-שיח המציגה לחצנים ליצירת Codespace](../../../translated_images/he/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 הוסיפו סוד עבור דוגמאות OpenAI

1. ⚙️ סמל גלגל השיניים -> Command Pallete-> Codespaces : Manage user secret -> הוסיפו סוד חדש.
2. שם OPENAI_API_KEY, הדביקו את המפתח ולחצו על Save.

עבור [שיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), דלגו על שלב מפתח ה-API הזה. דוגמאות Python ו-.NET שבו משתמשות בכניסה באמצעות Microsoft Entra ID עם פרויקט Foundry. פעלו לפי הוראות ההגדרה של התלויות והסביבה המופיעות בשיעור, כולל Python 3.12 ואילך (מומלץ להשתמש ב-3.14.11) או ב-.NET 8 SDK ואילך.

### 3. מה הלאה?

| אני רוצה…          | עבור אל…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| להתחיל את שיעור 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| לעבוד במצב לא מקוון        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| להגדיר ספק LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| לפגוש לומדים אחרים | [הצטרפו ל-Discord שלנו](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## פתרון בעיות


| תסמין                                   | תיקון                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| בניית המכולה נתקעה > 10 דקות            | **Codespaces ➜ „Rebuild Container”**                            |
| `python: command not found`               | המסוף לא התחבר; לחצו על **+** ➜ *bash*                    |
| `401 Unauthorized` מ-OpenAI            | שגוי / פג תוקף `OPENAI_API_KEY`                                |
| ב-VS Code מופיעה ההודעה „Dev container mounting…”   | רעננו את לשונית הדפדפן — לפעמים Codespaces מאבד את החיבור   |
| חסרה ליבת Notebook                   | תפריט Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   מערכות מבוססות Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ערכו את `.env` הקובץ**: פתחו את `.env` הקובץ בעורך טקסט (לדוגמה, VS Code, Notepad++ או כל עורך אחר). הוסיפו לקובץ את השורות הבאות והחליפו את מצייני המיקום בנקודת הקצה ובמפתח שלכם עבור Microsoft Foundry Models (ראו [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) כיצד להשיג אותם):

   > **הערה:** השתמשו ב- [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) עבור מודלים מתארחים. [שיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) משתמש ב-Microsoft Entra ID ולא במפתחות API של מודלים; פעלו לפי הוראות ההגדרה הייעודיות לשיעור.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **שמרו את הקובץ**: שמרו את השינויים וסגרו את עורך הטקסט.

5. **התקינו `python-dotenv`**: אם עדיין לא עשיתם זאת, יהיה עליכם להתקין את `python-dotenv` החבילה כדי לטעון משתני סביבה מתוך `.env` הקובץ אל יישום Python שלכם. תוכלו להתקין אותה באמצעות `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **טעינת משתני סביבה בסקריפט Python שלכם**: בסקריפט Python שלכם, השתמשו בחבילת `python-dotenv` כדי לטעון את משתני הסביבה מתוך `.env` הקובץ:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

וזהו! יצרתם בהצלחה קובץ `.env` , הוספתם אליו את פרטי הכניסה שלכם ל-Microsoft Foundry Models וטענתם אותם אל יישום Python שלכם.

## כיצד להריץ באופן מקומי במחשב שלכם

כדי להריץ דוגמאות Python באופן מקומי, [התקינו את Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ופעלו לפי [מדריך ההגדרה המקומית](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). הגרסה המינימלית הנדרשת בקורס היא Python 3.12. לשיעור 17 יש תלויות משלו; לחלופת .NET שלו נדרש .NET 8 SDK ואילך.

כדי להשתמש במאגר, עליכם לשכפל אותו:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

לאחר שתורידו את כל הקבצים, תוכלו להתחיל!

## שלבים אופציונליים

### התקנת Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) הוא מתקין קל משקל להתקנת [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python וכן כמה חבילות.
Conda הוא מנהל חבילות שמקל על הגדרה ומעבר בין סביבות Python [**וירטואליות**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) וחבילות שונות. הוא גם שימושי להתקנת חבילות שאינן זמינות דרך `pip`.

תוכלו להיעזר ב [מדריך ההתקנה של MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) כדי להגדיר אותו.

לאחר התקנת Miniconda, עליכם לשכפל את [המאגר](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (אם עדיין לא עשיתם זאת)

השתמשו בקובץ `.devcontainer/environment.yml` המצורף. הוא בוחר את גרסת Python העדכנית ביותר
מסדרת התיקונים 3.14 הזמינה בערוץ `defaults` של Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

הגרסאות של Conda עשויות להתעדכן באיחור לעומת Python.org. כדי להשתמש בגרסה המדויקת Python 3.14.11,
פעלו לפי אפשרות Python המקומית שב [מדריך ההגדרה המקומית](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
עבור שיעור עם קובץ דרישות משלו, צרו סביבה נפרדת ו
התקינו בה את הדרישות האלה במקום לערבב בין חבילות SDK.

לאחר מכן תוכלו ליצור את סביבת Conda ולהריץ את הפקודות הבאות בשורת הפקודה שלכם/במסוף

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

עיינו ב [מדריך לסביבות Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) אם נתקלתם בבעיות.

### שימוש ב-Visual Studio Code עם תוסף התמיכה ב-Python

מומלץ להשתמש בעורך [Visual Studio Code ((VS Code))](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ולהתקין בו את [תוסף התמיכה ב-Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) עבור הקורס הזה. עם זאת, זוהי המלצה בלבד ולא דרישה מחייבת

> **הערה**: כשפותחים את מאגר הקורס ב-VS Code, ניתן להגדיר את הפרויקט בתוך מכולה. זאת בזכות ספריית [מיוחדת `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) שנמצאת במאגר הקורס. מידע נוסף בהמשך.

> **הערה**: לאחר שתשכפלו את הספרייה ותפתחו אותה ב-VS Code, תופיע אוטומטית הצעה להתקין תוסף תמיכה ב-Python.

> **הערה**: אם VS Code מציע לפתוח מחדש את המאגר בתוך מכולה, דחו את הבקשה כדי להשתמש בגרסת Python המותקנת באופן מקומי.

### שימוש ב-Jupyter בדפדפן

אפשר גם לעבוד על הפרויקט באמצעות סביבת [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ישירות בדפדפן. גם Jupyter הקלאסי וגם [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) מספקים סביבת פיתוח נוחה למדי, הכוללת תכונות כגון השלמה אוטומטית, הדגשת קוד ועוד.

כדי להפעיל את Jupyter באופן מקומי, פתחו את המסוף/של שורת הפקודה, עברו לתיקיית הקורס והפעילו:

```bash
jupyter notebook
```

או

```bash
jupyterhub
```

פעולה זו תפעיל מופע של Jupyter, וכתובת ה-URL לגישה אליו תופיע בחלון שורת הפקודה.

לאחר שתיכנסו לכתובת ה-URL, תראו את מתווה הקורס ותוכלו לנווט לכל `*.ipynb` קובץ. לדוגמה, `08-building-search-applications/python/oai-solution.ipynb`.

### הרצה במכולה

אפשרות אחרת להגדרת הכול במחשב או ב-Codespace היא להשתמש ב [מכולה](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). הספרייה המיוחדת `.devcontainer` שבמאגר הקורס מאפשרת ל-VS Code להגדיר את הפרויקט בתוך מכולה. מחוץ ל-Codespaces תידרשו להתקין Docker, ולמען האמת, מדובר במעט עבודה, לכן אנו ממליצים על כך רק למי שיש לו ניסיון בעבודה עם מכולות.

אחת הדרכים הטובות ביותר לשמור על אבטחת מפתחות ה-API שלכם בעת שימוש ב-GitHub Codespaces היא להשתמש בסודות של Codespaces. פעלו לפי מדריך [ניהול הסודות של Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) כדי ללמוד עוד בנושא.


## שיעורים ודרישות טכניות

בקורס יש שיעורי „למידה” שמסבירים מושגים של בינה מלאכותית יוצרת, ושיעורי „בנייה” הכוללים דוגמאות קוד מעשיות ב- **Python** וב- **TypeScript** כאשר הדבר אפשרי.

בשיעורי תכנות רבים נעשה שימוש ב-Azure OpenAI ב-Microsoft Foundry. תזדקקו למנוי Azure,
לפריסת מודל מתאימה ולשיטת האימות שבה תומכת
הדוגמה. הגישה למודלים, האזור, המכסה ומחזור החיים משתנים. פעלו לפי מדריך
[ההגדרה של הספק](./03-providers.md?WT.mc_id=academic-105485-koreyst) ואל
תניחו שכל משאב מאפשר שימוש במפתחות API או שניתן לפרוס כל מודל בקטלוג.

כל שיעור תכנות כולל גם קובץ `README.md` שבו תוכלו לעיין בקוד ובפלטים בלי להריץ דבר.

## שימוש ראשון בשירות Azure OpenAI

אם זו הפעם הראשונה שאתם עובדים עם שירות Azure OpenAI, פעלו לפי המדריך הזה כדי [ליצור ולפרוס משאב של שירות Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## שימוש ראשון ב-OpenAI API

אם זו הפעם הראשונה שאתם עובדים עם OpenAI API, פעלו לפי המדריך כדי [ליצור ממשק ולהשתמש בו.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## פגשו לומדים אחרים

יצרנו ערוצים בשרת ה- [Discord הרשמי של קהילת AI שלנו](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) כדי להיפגש עם לומדים אחרים. זו דרך נהדרת ליצור קשרים עם יזמים בעלי תחומי עניין דומים, בונים, סטודנטים וכל מי שרוצה להתקדם בתחום הבינה המלאכותית היוצרת.

[![הצטרפו לערוץ Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

צוות הפרויקט יהיה גם הוא בשרת Discord הזה כדי לעזור ללומדים.

## תרומה לפרויקט

הקורס הזה הוא יוזמת קוד פתוח. אם הבחנתם בתחומים הטעונים שיפור או בבעיות, צרו [בקשת משיכה](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) או פתחו [בעיה ב-GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

צוות הפרויקט יעקוב אחר כל התרומות. תרומה לקוד פתוח היא דרך נהדרת לפתח את הקריירה שלכם בתחום הבינה המלאכותית היוצרת.

ברוב התרומות נדרש להסכים להסכם רישיון לתורמים ((CLA)) המצהיר שיש לכם הזכות להעניק לנו את הזכויות להשתמש בתרומה שלכם, ושאכן אתם מעניקים אותן. לפרטים, בקרו באתר [CLA, אתר הסכם רישיון לתורמים](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

חשוב: בעת תרגום טקסט במאגר הזה, הקפידו שלא להשתמש בתרגום מכונה. נבדוק את התרגומים בסיוע הקהילה, לכן התנדבו לתרגם רק לשפות שאתם שולטים בהן.

בעת הגשת בקשת משיכה, בוט CLA יקבע אוטומטית אם עליכם לספק CLA ויעדכן בהתאם את בקשת המשיכה (לדוגמה, תווית או תגובה). פשוט פעלו לפי ההוראות שהבוט מספק. תצטרכו לעשות זאת פעם אחת בלבד בכל המאגרים המשתמשים ב-CLA שלנו.

הפרויקט הזה אימץ את [קוד ההתנהגות של Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). למידע נוסף, קראו את השאלות הנפוצות בנושא קוד ההתנהגות או פנו אל [שליחת הודעת דוא״ל ל-opencode](mailto:opencode@microsoft.com) אם יש לכם שאלות או הערות נוספות.

## בואו נתחיל

כעת, לאחר שהשלמת את השלבים הדרושים להשלמת הקורס הזה, בואו נתחיל עם [מבוא לבינה מלאכותית יוצרת ולמודלי שפה גדולים](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->