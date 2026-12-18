# תחילת העבודה עם הקורס הזה

אנחנו נרגשים מאוד שתתחילו את הקורס הזה ונראה מה תקבלו השראה לבנות באמצעות בינה מלאכותית גנרטיבית!

כדי להבטיח את הצלחתכם, הדף הזה מפרט את שלבי ההגדרה, הדרישות הטכניות והיכן לקבל עזרה במקרה הצורך.

## שלבי ההגדרה

כדי להתחיל בקורס הזה, עליכם להשלים את השלבים הבאים.

### 1. צרו מזלג למאגר הזה

[צרו מזלג של המאגר כולו](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) לחשבון GitHub שלכם, כדי שתוכלו לשנות קוד ולהשלים את האתגרים. תוכלו גם [לסמן בכוכב (🌟) את המאגר הזה](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) כדי למצוא אותו ומאגרים קשורים ביתר קלות.

### 2. צרו codespace

כדי להימנע מבעיות תלות בעת הרצת הקוד, אנו ממליצים להריץ את הקורס הזה ב [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

במזלג שלכם: **Code -> Codespaces -> New on main**

![תיבת דו־שיח המציגה לחצנים ליצירת codespace](../../../translated_images/he/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 הוסיפו סוד עבור הדוגמאות של OpenAI

1. ⚙️ סמל גלגל השיניים -> לוח הפקודות-> Codespaces : Manage user secret -> הוסיפו סוד חדש.
2. שם OPENAI_API_KEY, הדביקו את המפתח שלכם ולחצו על Save.

עבור [שיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), דלגו על שלב מפתח ה-API הזה. דוגמאות Python ו-.NET שבו משתמשות בכניסה באמצעות Microsoft Entra ID עם פרויקט Foundry. פעלו לפי הוראות ההגדרה של התלויות והסביבה שבשיעור עצמו, כולל Python 3.12 ומעלה (מומלץ להשתמש ב-3.14.11) או ב-.NET 8 SDK ואילך.

### 3. מה הלאה?

| ברצוני…          | לעבור אל…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| להתחיל בשיעור 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| לעבוד במצב לא מקוון        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| להגדיר ספק LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| לפגוש לומדים אחרים | [להצטרף לשרת Discord שלנו](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## פתרון בעיות


| תסמין                                   | פתרון                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| בניית הקונטיינר נתקעה > 10 דקות            | **Codespaces ➜ ”Rebuild Container”**                            |
| `python: command not found`               | המסוף לא התחבר; לחצו על **+** ➜ *bash*                    |
| `401 Unauthorized` מ-OpenAI            | שגוי / פג תוקף `OPENAI_API_KEY`                                |
| ב-VS Code מופיע ”Dev container mounting…”   | רעננו את לשונית הדפדפן — לפעמים Codespaces מאבד את החיבור   |
| חסרה ליבת Notebook                   | תפריט Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   מערכות מבוססות Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ערכו את `.env` הקובץ**: פתחו את `.env` הקובץ בעורך טקסט (למשל VS Code, Notepad++ או כל עורך אחר). הוסיפו לקובץ את השורות הבאות, והחליפו את מצייני המקום בנקודת הקצה ובמפתח האמיתיים שלכם עבור Microsoft Foundry Models (ראו [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) כיצד להשיג אותם):

   > **הערה:** השתמשו ב- [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) עבור מודלים מתארחים. [שיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) משתמש ב-Microsoft Entra ID במקום במפתחות API של מודלים; פעלו לפי הוראות ההגדרה המופיעות בשיעור עצמו.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **שמרו את הקובץ**: שמרו את השינויים וסגרו את עורך הטקסט.

5. **התקינו `python-dotenv`**: אם עדיין לא עשיתם זאת, יהיה עליכם להתקין את `python-dotenv` החבילה לטעינת משתני סביבה מהקובץ `.env` לתוך יישום Python שלכם. תוכלו להתקין אותה באמצעות `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **טעינת משתני סביבה בסקריפט Python שלכם**: בסקריפט Python שלכם, השתמשו בחבילת `python-dotenv` כדי לטעון את משתני הסביבה מהקובץ `.env` :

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

זה הכול! יצרתם בהצלחה קובץ `.env` , הוספתם אליו את פרטי הכניסה שלכם ל-Microsoft Foundry Models וטענתם אותם ליישום Python שלכם.

## איך להריץ מקומית במחשב שלכם

כדי להריץ דוגמאות Python באופן מקומי, [התקינו את Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ופעלו לפי [מדריך ההגדרה המקומית](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). הגרסה המינימלית הנדרשת בקורס היא Python 3.12. לשיעור 17 יש תלויות משלו; החלופה שלו ב-.NET דורשת .NET 8 SDK ואילך.

לאחר מכן, כדי להשתמש במאגר, עליכם לשכפל אותו:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

לאחר שתורידו את כל הקבצים, תוכלו להתחיל!

## שלבים אופציונליים

### התקנת Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) הוא מתקין קל משקל להתקנת [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python וגם כמה חבילות.
Conda היא מנהל חבילות שמקל על ההגדרה והמעבר בין סביבות Python וירטואליות שונות [**וסביבות**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) וחבילות. היא גם שימושית להתקנת חבילות שאינן זמינות דרך `pip`.

תוכלו לפעול לפי [מדריך ההתקנה של MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) כדי להגדיר אותה.

לאחר התקנת Miniconda, עליכם לשכפל את המאגר [של הקורס](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (אם עדיין לא עשיתם זאת)

השתמשו בקובץ `.devcontainer/environment.yml` . הוא בוחר את גרסת Python העדכנית ביותר
מגרסת 3.14 הזמינה בערוץ `defaults` של Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

הגרסאות של Conda עשויות להתפרסם באיחור לעומת Python.org. כדי להשתמש בדיוק בגרסת Python 3.14.11,
פעלו לפי האפשרות של Python מקורי שבמדריך [ההגדרה המקומית](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
לשיעור עם קובץ דרישות משלו, צרו סביבה נפרדת ו
התקינו את הדרישות האלה במקום לערבב חבילות SDK.

לאחר מכן, תוכלו ליצור את סביבת Conda על ידי הרצת הפקודות הבאות בשורת הפקודה/שלכם

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

עיינו במדריך [סביבות Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) אם תיתקלו בבעיות.

### שימוש ב-Visual Studio Code עם תוסף התמיכה ב-Python

אנו ממליצים להשתמש בעורך [Visual Studio Code ((VS Code))](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) יחד עם תוסף התמיכה ב- [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) מותקן עבור הקורס הזה. עם זאת, זוהי המלצה בלבד ולא דרישה מחייבת

> **הערה**: פתיחת מאגר הקורס ב-VS Code מאפשרת לכם להגדיר את הפרויקט בתוך קונטיינר. הסיבה לכך היא תיקיית [מיוחדת `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) הנמצאת במאגר הקורס. עוד על כך בהמשך.

> **הערה**: לאחר שתשכפלו את התיקייה ותפתחו אותה ב-VS Code, תוצע לכם אוטומטית התקנה של תוסף תמיכה ב-Python.

> **הערה**: אם VS Code מציע לפתוח מחדש את המאגר בקונטיינר, דחו את הבקשה כדי להשתמש בגרסת Python שהותקנה באופן מקומי.

### שימוש ב-Jupyter בדפדפן

אפשר גם לעבוד על הפרויקט באמצעות סביבת [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ישירות בדפדפן. גם Jupyter הקלאסי וגם [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) מספקים סביבת פיתוח נוחה למדי, עם תכונות כגון השלמה אוטומטית, הדגשת תחביר ועוד.

כדי להפעיל את Jupyter באופן מקומי, פתחו את המסוף/של שורת הפקודה, עברו לספריית הקורס והפעילו:

```bash
jupyter notebook
```

או

```bash
jupyterhub
```

פעולה זו תפעיל מופע של Jupyter, וכתובת ה-URL לגישה אליו תוצג בחלון שורת הפקודה.

לאחר שתיגשו לכתובת ה-URL, אמורה להופיע בפניכם סקירת הקורס ותוכלו לעבור לכל `*.ipynb` קובץ. לדוגמה, `08-building-search-applications/python/oai-solution.ipynb`.

### הרצה בקונטיינר

חלופה להגדרת הכול במחשב או ב-Codespace היא להשתמש ב [קונטיינר](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). התיקייה המיוחדת `.devcontainer` שנמצאת במאגר הקורס מאפשרת ל-VS Code להגדיר את הפרויקט בתוך קונטיינר. מחוץ ל-Codespaces, לשם כך צריך להתקין את Docker, ולמען האמת, התהליך כרוך במעט עבודה, לכן אנו ממליצים על אפשרות זו רק למי שיש לו ניסיון בעבודה עם קונטיינרים.

אחת הדרכים הטובות ביותר לשמור על מפתחות ה-API שלכם מאובטחים בעת שימוש ב-GitHub Codespaces היא להשתמש ב-Codespace Secrets. פעלו לפי [המדריך לניהול סודות ב-Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) כדי ללמוד עוד בנושא.


## שיעורים ודרישות טכניות

בקורס יש שיעורי ”Learn” שמסבירים מושגים של בינה מלאכותית גנרטיבית, ושיעורי ”Build” הכוללים דוגמאות קוד מעשיות ב- **Python** וב- **TypeScript** כאשר הדבר אפשרי.

בשיעורי התכנות אנו משתמשים ב-Azure OpenAI בתוך Microsoft Foundry. תזדקקו למינוי Azure ולמפתח API. הגישה פתוחה — אין צורך להגיש בקשה — כך שתוכלו [ליצור משאב Microsoft Foundry ולפרוס מודל](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) כדי לקבל את נקודת הקצה והמפתח שלכם.

כל שיעור תכנות כולל גם קובץ `README.md` שבו תוכלו לצפות בקוד ובפלטים בלי להריץ דבר.

## שימוש ראשון בשירות Azure OpenAI

אם זו הפעם הראשונה שאתם עובדים עם שירות Azure OpenAI, פעלו לפי המדריך הזה כדי [ליצור ולפרוס משאב של שירות Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## שימוש ראשון ב-OpenAI API

אם זו הפעם הראשונה שאתם עובדים עם OpenAI API, פעלו לפי המדריך שמסביר כיצד [ליצור את הממשק ולהשתמש בו.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## פגשו לומדים אחרים

יצרנו ערוצים בשרת [Discord הרשמי של קהילת הבינה המלאכותית](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) כדי לפגוש לומדים אחרים. זו דרך נהדרת להכיר יזמים, בונים, סטודנטים ואנשים נוספים בעלי תחומי עניין דומים, שרוצים להתקדם בתחום הבינה המלאכותית הגנרטיבית.

[![הצטרפו לערוץ Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

צוות הפרויקט יהיה גם הוא בשרת Discord הזה כדי לסייע ללומדים.

## תרומה לפרויקט

הקורס הזה הוא יוזמת קוד פתוח. אם אתם מזהים תחומים לשיפור או בעיות, אנא צרו [בקשת משיכה](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) או פתחו [בעיה ב-GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

צוות הפרויקט יעקוב אחר כל התרומות. תרומה לפרויקטים של קוד פתוח היא דרך נהדרת לבנות את הקריירה שלכם בתחום הבינה המלאכותית הגנרטיבית.

ברוב התרומות נדרש להסכים להסכם רישיון לתורמים ((CLA)) המצהיר שיש לכם את הזכות להעניק לנו את הזכויות להשתמש בתרומתכם ושאתם אכן מעניקים אותן. לפרטים, בקרו באתר [האתר של CLA, הסכם רישיון לתורמים](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

חשוב: בעת תרגום טקסט במאגר הזה, הקפידו לא להשתמש בתרגום מכונה. נבדוק את התרגומים באמצעות הקהילה, לכן התנדבו לתרגום רק בשפות שבהן אתם שולטים.

בעת שליחת בקשת משיכה, בוט CLA יקבע אוטומטית אם עליכם לספק CLA ויתייג את בקשת המשיכה בהתאם (למשל, באמצעות תווית או הערה). פשוט פעלו לפי ההוראות שהבוט מספק. יהיה עליכם לעשות זאת פעם אחת בלבד בכל המאגרים המשתמשים ב-CLA שלנו.

הפרויקט הזה אימץ את [כללי ההתנהגות של קוד פתוח של Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). למידע נוסף, קראו את השאלות הנפוצות בנושא כללי ההתנהגות או פנו אל [כתובת הדוא״ל opencode](mailto:opencode@microsoft.com) עם שאלות או הערות נוספות.

## בואו נתחיל

כעת, לאחר שהשלמתם את השלבים הנדרשים כדי להשלים את הקורס הזה, בואו נתחיל ונקבל [מבוא לבינה מלאכותית גנרטיבית ול-LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->