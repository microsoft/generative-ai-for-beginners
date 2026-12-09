# תחילת העבודה עם הקורס הזה

אנחנו נרגשים מאוד שתתחילו את הקורס ותראו מה תקבלו השראה לבנות באמצעות בינה מלאכותית גנרטיבית!

כדי להבטיח את הצלחתכם, דף זה מפרט את שלבי ההתקנה, הדרישות הטכניות והיכן לקבל עזרה במקרה הצורך.

## שלבי התקנה

כדי להתחיל ללמוד את הקורס, עליכם להשלים את השלבים הבאים.

### 1. צרו Fork למאגר הזה

בצעו [Fork לכל המאגר הזה](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) לחשבון GitHub שלכם כדי שתוכלו לשנות קוד ולהשלים את האתגרים. תוכלו גם [לסמן את המאגר הזה בכוכב (🌟)](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) כדי למצוא אותו ומאגרים קשורים בקלות רבה יותר.

### 2. יצירת codespace

כדי להימנע מבעיות בתלויות בעת הרצת הקוד, מומלץ להריץ את הקורס הזה בתוך [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

ב-Fork שלכם: **Code -> Codespaces -> New on main**

![תיבת דו-שיח המציגה לחצנים ליצירת codespace](../../../translated_images/he/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 הוספת סוד עבור דוגמאות OpenAI

1. ⚙️ סמל גלגל השיניים -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. תנו לו את השם OPENAI_API_KEY, הדביקו את המפתח שלכם ושמרו.

עבור [שיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), דלגו על שלב מפתח ה-API הזה. דוגמאות Python ו-.NET שלו משתמשות בכניסה באמצעות Microsoft Entra ID עם פרויקט Foundry. פעלו לפי הוראות התלויות והגדרת הסביבה של השיעור עצמו, כולל Python 3.11 ומעלה או ערכת הפיתוח של .NET 8 ומעלה.

### 3.  מה הלאה?

| אני רוצה…          | עברו אל…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| להתחיל את שיעור 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| לעבוד במצב לא מקוון        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| להגדיר ספק LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| לפגוש לומדים אחרים | [הצטרפו ל-Discord שלנו](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## פתרון בעיות


| תסמין                                   | פתרון                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| בניית המכולה תקועה במשך יותר מ-10 דקות            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | המסוף לא התחבר; לחצו על **+** ➜ *bash*                    |
| `401 Unauthorized` מ-OpenAI            | `OPENAI_API_KEY` שגוי / שפג תוקפו                                |
| VS Code מציג “Dev container mounting…”   | רעננו את לשונית הדפדפן—לפעמים Codespaces מאבד את החיבור   |
| ליבת Notebook חסרה                   | תפריט Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   מערכות מבוססות Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **עריכת קובץ `.env`**: פתחו את הקובץ `.env` בעורך טקסט (למשל VS Code, Notepad++ או כל עורך אחר). הוסיפו לקובץ את השורות הבאות והחליפו את מצייני המיקום בנקודת הקצה ובמפתח שלכם עבור Microsoft Foundry Models (ראו [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) לקבלת הוראות):

   > **הערה:** השתמשו ב-[Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) עבור מודלים מתארחים. [שיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) משתמש ב-Microsoft Entra ID במקום במפתחות API של מודלים; פעלו לפי הוראות ההתקנה שבשיעור עצמו.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **שמירת הקובץ**: שמרו את השינויים וסגרו את עורך הטקסט.

5. **התקנת `python-dotenv`**: אם עדיין לא עשיתם זאת, תצטרכו להתקין את החבילה `python-dotenv` כדי לטעון משתני סביבה מקובץ `.env` ליישום Python שלכם. תוכלו להתקין אותה באמצעות `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **טעינת משתני סביבה בסקריפט Python שלכם**: בסקריפט Python שלכם, השתמשו בחבילה `python-dotenv` כדי לטעון את משתני הסביבה מקובץ `.env`:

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

זהו! יצרתם בהצלחה קובץ `.env`, הוספתם אליו את פרטי הכניסה שלכם ל-Microsoft Foundry Models וטענתם אותם ליישום Python שלכם.

## כיצד להריץ באופן מקומי במחשב שלכם

כדי להריץ דוגמאות Python באופן מקומי, [התקינו את Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) ובדקו את הדרישות עבור השיעור שלכם. שיעור 17 דורש Python 3.11 ומעלה ואת התלויות שלו; החלופה שלו ב-.NET דורשת את ערכת הפיתוח של .NET 8 ומעלה.

לאחר מכן, כדי להשתמש במאגר, עליכם לשכפל אותו:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

אחרי שתשלימו את כל ההכנות, תוכלו להתחיל!

## שלבים אופציונליים

### התקנת Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) הוא מתקין קל משקל להתקנת [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python וכן כמה חבילות.
Conda הוא מנהל חבילות שמקל על הגדרה ומעבר בין [**סביבות וירטואליות**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) וחבילות שונות של Python. הוא גם שימושי להתקנת חבילות שאינן זמינות באמצעות `pip`.

תוכלו לעקוב אחר [מדריך ההתקנה של MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) כדי להגדיר אותו.

לאחר התקנת Miniconda, עליכם לשכפל את [המאגר](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (אם עדיין לא עשיתם זאת)

לאחר מכן, עליכם ליצור סביבה וירטואלית. כדי לעשות זאת באמצעות Conda, צרו קובץ סביבה חדש (_environment.yml_). אם אתם עוקבים אחר ההוראות באמצעות Codespaces, צרו אותו בתוך הספרייה `.devcontainer`, כלומר `.devcontainer/environment.yml`.

מלאו את קובץ הסביבה בקטע הקוד הבא:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

אם נתקלתם בשגיאות בעת השימוש ב-conda, תוכלו להתקין את ספריות Microsoft AI באופן ידני באמצעות הפקודה הבאה במסוף.

```
conda install -c microsoft azure-ai-ml
```

קובץ הסביבה מציין את התלויות הדרושות לנו. `<environment-name>` מתייחס לשם שבו תרצו להשתמש עבור סביבת Conda שלכם, ו-`<python-version>` היא גרסת Python שבה תרצו להשתמש. עבור שיעור 17, בחרו ב-`3.11` או בגרסה מאוחרת יותר והתקינו את הדרישות הייחודיות לשיעור במקום להסתמך רק על הסביבה הכללית הזו.

לאחר שהשלמתם זאת, תוכלו ליצור את סביבת Conda שלכם על ידי הרצת הפקודות הבאות בשורת הפקודה/במסוף

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

עיינו ב-[מדריך סביבות Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) אם נתקלתם בבעיות.

### שימוש ב-Visual Studio Code עם תוסף התמיכה ב-Python

מומלץ להשתמש בעורך [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) עם [תוסף התמיכה ב-Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) מותקן עבור הקורס הזה. עם זאת, זו המלצה בלבד ולא דרישה מחייבת

> **הערה**: פתיחת מאגר הקורס ב-VS Code מאפשרת לכם להגדיר את הפרויקט בתוך מכולה. זאת בזכות הספרייה [`.devcontainer` המיוחדת](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) שנמצאת במאגר הקורס. עוד על כך בהמשך.

> **הערה**: לאחר שתשכפלו את הספרייה ותפתחו אותה ב-VS Code, תופיע באופן אוטומטי הצעה להתקין תוסף תמיכה ב-Python.

> **הערה**: אם VS Code מציע לפתוח מחדש את המאגר בתוך מכולה, דחו את הבקשה כדי להשתמש בגרסת Python המותקנת באופן מקומי.

### שימוש ב-Jupyter בדפדפן

תוכלו לעבוד על הפרויקט גם באמצעות [סביבת Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ישירות בדפדפן. גם Jupyter הקלאסי וגם [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) מספקים סביבת פיתוח נוחה למדי עם תכונות כגון השלמה אוטומטית, הדגשת קוד ועוד.

כדי להפעיל את Jupyter באופן מקומי, פתחו את המסוף/שורת הפקודה, נווטו לספריית הקורס והריצו:

```bash
jupyter notebook
```

או

```bash
jupyterhub
```

פעולה זו תפעיל מופע של Jupyter, וכתובת ה-URL לגישה אליו תופיע בחלון שורת הפקודה.

לאחר שתיגשו לכתובת ה-URL, תראו את מתווה הקורס ותוכלו לנווט לכל קובץ `*.ipynb`. לדוגמה, `08-building-search-applications/python/oai-solution.ipynb`.

### הרצה במכולה

חלופה להגדרת כל הדברים במחשב או ב-Codespace שלכם היא להשתמש ב-[מכולה](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). התיקייה המיוחדת `.devcontainer` שבמאגר הקורס מאפשרת ל-VS Code להגדיר את הפרויקט בתוך מכולה. מחוץ ל-Codespaces, הדבר מחייב התקנת Docker, ולמען האמת, נדרשת לכך מעט עבודה, ולכן אנו ממליצים על אפשרות זו רק למי שיש להם ניסיון בעבודה עם מכולות.

אחת הדרכים הטובות ביותר לשמור על אבטחת מפתחות ה-API שלכם בעת שימוש ב-GitHub Codespaces היא להשתמש בסודות Codespace. קראו את המדריך [ניהול סודות ב-Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) כדי ללמוד עוד.


## שיעורים ודרישות טכניות

הקורס כולל שיעורי "לימוד" שמסבירים מושגים של בינה מלאכותית גנרטיבית, ושיעורי "בנייה" עם דוגמאות קוד מעשיות ב-**Python** וב-**TypeScript**, היכן שניתן.

בשיעורי התכנות אנו משתמשים ב-Azure OpenAI בתוך Microsoft Foundry. תצטרכו מינוי Azure ומפתח API. הגישה פתוחה — אין צורך להגיש בקשה — ולכן תוכלו [ליצור משאב Microsoft Foundry ולפרוס מודל](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) כדי לקבל את נקודת הקצה והמפתח שלכם.

כל שיעור תכנות כולל גם קובץ `README.md` שבו תוכלו לצפות בקוד ובפלטים בלי להריץ דבר.

## שימוש ראשון בשירות Azure OpenAI

אם זו הפעם הראשונה שאתם עובדים עם שירות Azure OpenAI, עקבו אחר המדריך הזה כדי [ליצור ולפרוס משאב של שירות Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## שימוש ראשון ב-API של OpenAI

אם זו הפעם הראשונה שאתם עובדים עם ה-API של OpenAI, עקבו אחר המדריך שמסביר כיצד [ליצור ולהשתמש בממשק.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## פגשו לומדים אחרים

יצרנו ערוצים בשרת [Discord הרשמי של קהילת ה-AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) שלנו, שבהם תוכלו לפגוש לומדים אחרים. זו דרך נהדרת ליצור קשרים עם יזמים, בונים, סטודנטים ואנשים נוספים בעלי תחומי עניין דומים, שרוצים להתקדם בתחום הבינה המלאכותית הגנרטיבית.

[![הצטרפו לערוץ Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

צוות הפרויקט יהיה גם בשרת Discord הזה כדי לעזור ללומדים.

## תרומה

הקורס הזה הוא יוזמת קוד פתוח. אם מצאתם תחומים לשיפור או בעיות, אנא צרו [בקשת משיכה](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) או דווחו על [בעיה ב-GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

צוות הפרויקט יעקוב אחר כל התרומות. תרומה לפרויקטים בקוד פתוח היא דרך נהדרת לבנות את הקריירה שלכם בתחום הבינה המלאכותית הגנרטיבית.

רוב התרומות מחייבות אתכם להסכים להסכם רישיון לתורמים (CLA), המצהיר שיש לכם את הזכות להעניק לנו את הזכויות להשתמש בתרומה שלכם, ושאתם אכן מעניקים אותן. לפרטים, בקרו באתר [CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

חשוב: בעת תרגום טקסט במאגר הזה, אנא הקפידו שלא להשתמש בתרגום מכונה. נוודא את התרגומים בעזרת הקהילה, לכן התנדבו לתרגם רק לשפות שבהן אתם שולטים.

כשתגישו בקשת משיכה, CLA-bot יקבע באופן אוטומטי אם עליכם לספק CLA ויעדכן את בקשת המשיכה בהתאם (למשל, באמצעות תווית או תגובה). פשוט עקבו אחר ההוראות שהבוט מספק. תצטרכו לעשות זאת רק פעם אחת בכל המאגרים המשתמשים ב-CLA שלנו.

הפרויקט הזה אימץ את [קוד ההתנהגות של Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). למידע נוסף, קראו את השאלות הנפוצות בנושא קוד ההתנהגות או פנו אל [Email opencode](mailto:opencode@microsoft.com) בכל שאלה או הערה נוספת.

## בואו נתחיל

כעת, לאחר שהשלמתם את השלבים הדרושים לקורס, בואו נתחיל עם [מבוא לבינה מלאכותית גנרטיבית ול-LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->