# AGENTS.md

## סקירה כללית של הפרויקט

מאגר זה מכיל תוכנית לימודים מקיפה בת 21 שיעורים, המלמדת את יסודות הבינה המלאכותית היוצרת ופיתוח יישומים. הקורס מיועד למתחילים ומכסה הכול, ממושגים בסיסיים ועד לבניית יישומים המוכנים לסביבת ייצור.

**טכנולוגיות מרכזיות:**
- Python 3.12 ומעלה (מומלץ Python 3.14.11) עם ספריות: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript עם Node.js וספריות: `openai` (מודלים של Azure OpenAI ו-Microsoft Foundry, שניהם באמצעות נקודת הקצה `/openai/v1/` נקודת הקצה)
- גרסת הבטא של `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) ה-SDK הוצא משימוש ב-2026-08-26; אין להשתמש בו — השתמשו ב-SDK של `openai` מול נקודת הקצה של Foundry `/openai/v1/` במקום זאת
- Azure OpenAI Service, ‏OpenAI API ומודלים של Microsoft Foundry (GitHub Models הוצא משימוש בסוף יולי 2026)
- מחברות Jupyter ללמידה אינטראקטיבית
- Dev Containers לסביבת פיתוח אחידה

**מבנה המאגר:**
- 21 ספריות שיעורים ממוספרות (00-21) המכילות קובצי README, דוגמאות קוד ומטלות
- מימושים במספר שפות: Python, ‏TypeScript ולעיתים גם דוגמאות ב-.NET
- ספריית תרגומים עם גרסאות ביותר מ-40 שפות
- תצורה מרכזית באמצעות קובץ `.env` קובץ (השתמשו ב- `.env.copy` כתבנית)

## פקודות הגדרה

### הגדרה ראשונית של המאגר

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### הגדרת סביבת Python

השתמשו ב-Python 3.14.11 עבור סביבות חדשות. הגרסה המינימלית הנתמכת היא Python 3.12.
צרו סביבה נפרדת לשיעורים שיש להם קובץ דרישות משלהם.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/הגדרת TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### הגדרת Dev Container (מומלץ)

המאגר כולל קובץ תצורה של `.devcontainer` עבור GitHub Codespaces או VS Code Dev Containers:

1. פתחו את המאגר ב-GitHub Codespaces או ב-VS Code עם התוסף Dev Containers
2. ה-Dev Container יבצע באופן אוטומטי:
   - התקנת תלויות Python מתוך `requirements.txt`
   - הפעלת סקריפט שלאחר היצירה (`.devcontainer/post-create.sh`)
   - הגדרת ליבת Jupyter

## תהליך פיתוח

### משתני סביבה

כל השיעורים הדורשים גישה ל-API משתמשים במשתני סביבה המוגדרים ב- `.env`:

- `OPENAI_API_KEY` עבור OpenAI API
- `OPENAI_IMAGE_MODEL` עקיפה אופציונלית של תמונת snapshot ישירה מ-OpenAI (ברירת מחדל: `gpt-image-2.5-flare-2026-09-08`; שער מחזור החיים עדיין פתוח)
- `AZURE_OPENAI_API_KEY` עבור Azure OpenAI ב-Microsoft Foundry (Azure OpenAI Service הוא כעת חלק מ-Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` כתובת ה-URL של נקודת הקצה של Azure OpenAI (נקודת הקצה של משאב Foundry)
- `AZURE_OPENAI_DEPLOYMENT` שם פריסת מודל הטקסט (מועמד הקורס: `gpt-6-luna`, גרסת Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` שם פריסת מודל ההטמעות (ברירת המחדל בקורס: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` פריסת תמונות נפרדת לשיעור 09; לעולם אין להשתמש בפריסת הטקסט
- `AZURE_OPENAI_API_VERSION` גרסת API (ברירת מחדל: `2024-10-21`)
- `HUGGING_FACE_API_KEY` עבור מודלים של Hugging Face
- `AZURE_INFERENCE_ENDPOINT` כתובת הבסיס של משאב Microsoft Foundry (לדוגמה, `https://<resource-name>.services.ai.azure.com`, ללא סיומת `/models` סיומת) עבור קטלוג המודלים הרב-ספקי; הדוגמאות מוסיפות `/openai/v1/` ומשתמשות ב-SDK של `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` מפתח API של Microsoft Foundry Models (מחליף את `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` דוגמת המתכון העצמאית ב-Python של שיעור 06 בלבד: `key` (ברירת מחדל) או `entra` באמצעות פרטי האימות של Azure CLI. דוגמאות אחרות המבוססות על מפתח אינן קוראות את המתג הזה.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` הפריסה שבה משתמשים המתכון העצמאי של שיעור 06 ו- `temperature` דוגמאות שבהן ההנמקה מושבתת
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` הפריסה המשמשת להטמעות של מסמכים ושאילתות בשיעור 20

### כללים לשימוש במודלים (חשוב)

- **יש לבחון בנפרד הוצאה משימוש והפסקת שירות.** הסקירה מתאריך **2026-12-11** מכוונת ל- **2027-06-11**. תעדו את הספק, נתיב האירוח, הגרסה המדויקת, סוג הפריסה, שלב מחזור החיים והתאריכים. תווית GA או תאריך חסר אינם ערובה לתמיכה. ראו את [רשימת הבדיקה למחזור החיים של הספק](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **המועמד למעבר של מודל הטקסט הוא `gpt-6-luna`**, המשתמש ב-Responses API. השקת ה-GA המאומתת שלו ב-Azure בתאריך `2026-09-22` בתוספת המדיניות הרגילה של 12 חודשים, קובעת גבול להוצאה משימוש הנגזר מהמדיניות בתאריך `2027-09-22`; מועד הפסקת השירות המתוכנן הוא בנפרד `2028-03-11`. הדבר תומך בחלון הסקירה, אך אינו מעיד שהמעבדות החיות הושלמו. אין להסיק תאריכים ממחרוזות גרסה בלבד. תאריך הפסקת השירות של גרסת הטמעות 1 אינו מבטיח זמינות למינויים חדשים לאורך כל החלון. ל-OpenAI הישיר יש מחזור חיים נפרד.
- **התמיכה בדגימה תלויה במודל.** בשיעורים 04/ו-06 משתמשים בתרגילים ב- `gpt-6-luna` דרך Chat Completions עם `reasoning_effort="none"`, `temperature`/`top_p` ו- `max_completion_tokens`. אל תשלחו `max_tokens` ואל תניחו שמודלי הנמקה אחרים מקבלים הגדרות אלה.
- **יש לוודא שמגבלות פלט קטנות נשארות שימושיות.** תרגילי טקסט פשוטים עם מגבלות אסימונים הדוקות משביתים הנמקה (`reasoning={"effort": "none"}` עבור Responses). בתרגילים הדורשים הנמקה, הקצו תקציב גם לאסימוני הנמקה וגם לפלט הגלוי. שמרו את כל פריטי הפלט של התגובה בעת החזרת תוצאות של פונקציות.
- **שמרו על יעדים חסומים.** תרגיל ה-SFT של שיעור 18 והשיעורים 20/ו-21 ליצירת Mistral/ו-Meta נותרים חסומים במהלך חלון הסקירה. תמיכה בהסקה או RFT אינן תחליף ל-SFT; ספק אחר אינו מעבדה שקולה של Mistral/ו-Meta. שיעור 20 יוצר מחדש את כל וקטורי המסמכים וה-/שאילתות ואת אינדקס FAISS שלהם באמצעות אותה פריסת הטמעות.
- **לתמונות נדרשים פריסה ו-API נפרדים.** מועמד ה-Python של שיעור 09/והמעבר של TypeScript משתמשים ב- `gpt-image-2.5-flare` עם Images API v1, באיכות בינונית ובפלט PNG/ב-base64, ללא גרסת API מתוארכת או `response_format`מדור קודם. מחזור החיים המדויק ואימות התמונות החיות עדיין חסומים; נתיב ‎.NET לא אומת.
- **Foundry Local אינה נקודת קצה בענן שאפשר להחליף בה ישירות.** אבחון הטקסט המאומת של CLI 0.14.0 משתמש ב- `/v1/chat/completions`, ולא ב- `/openai/v1/responses`של הענן. אופק התמיכה בגרסת preview עדיין לא הוכרע. תגובת טקסט שמורה במטמון של Phi אינה מאמתת הטמעות, תמונות, סוכנים מתארחים, SFT, ‏Mistral או Meta. לעולם אין להחיל תאריכי הפסקת שירות של מודלים המתארחים ב-Azure על משקולות שהורדו.
- **שמרו על אבחון מקומי מוגבל.** `19-slm/python/foundrylocal-chat.py` מאתר את היציאה הדינמית של השרת הקיים ואת מזהה המודל השמור במטמון, בלי להפעיל שרת או להוריד מודלים. השתמשו במארח המקורי, ולא בממשק loopback של Codespace או של קונטיינר.

### הפעלת דוגמאות Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### הפעלת דוגמאות TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### הפעלת מחברות Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### עבודה עם סוגי שיעורים שונים

- **"שיעורי "Learn**: התמקדו בתיעוד ובמושגים שב-README.md
- **"שיעורי "Build**: כללו דוגמאות קוד פעילות ב-Python וב-TypeScript
- בכל שיעור יש README.md הכולל תאוריה, הסברים על הקוד וקישורים לתוכן וידאו

## הנחיות לסגנון קוד

### Python

- השתמשו ב- `python-dotenv` לניהול משתני סביבה
- ייבאו את ספריית `openai` לצורך אינטראקציה עם API
- השתמשו ב- `pylint` לבדיקת סגנון קוד (בחלק מהדוגמאות נכלל `# pylint: disable=all` לשם הפשטות)
- הקפידו על מוסכמות השמות של PEP 8
- שמרו פרטי גישה ל-API בקובץ `.env` ולעולם לא בקוד

### TypeScript

- השתמשו בחבילת `dotenv` למשתני סביבה
- הגדירו תצורת TypeScript בקובץ `tsconfig.json` עבור כל יישום
- השתמשו בחבילת `openai` עבור Azure OpenAI ומודלים של Microsoft Foundry (הגדירו את נקודת הקצה של הלקוח ל- `/openai/v1/` נקודת הקצה). השתמשו ב- `client.responses.create` בדוגמאות של טקסט וקריאה לפונקציות באמצעות `gpt-6-luna`; השתמשו ב- `client.chat.completions.create` עבור מודלים ספציפיים לספק והדגמות טמפרטורה שהוגדרו במפורש
- השתמשו ב- `nodemon` לצורכי פיתוח עם טעינה מחדש אוטומטית
- בנו לפני ההרצה: `npm run build` ואז `npm start`

### כללים כלליים

- שמרו על דוגמאות קוד פשוטות ומלמדות
- הוסיפו הערות המסבירות מושגים מרכזיים
- הקוד בכל שיעור צריך להיות עצמאי וניתן להרצה
- הקפידו על שמות אחידים: `aoai-` תחילית עבור Azure OpenAI, ‏ `oai-` עבור OpenAI API, ‏ `githubmodels-` עבור מודלים של Microsoft Foundry (תחילית מדור קודם שנשמרה מתקופת GitHub Models)

## הנחיות לתיעוד

### סגנון Markdown

- השתמשו בקישורי Markdown תיאוריים, עם טקסט הקישור בסוגריים מרובעים והכתובת בסוגריים עגולים
- קישורים יחסיים חייבים להתחיל ב- `./` או `../`
- כל הקישורים לדומיינים של Microsoft חייבים לכלול מזהה מעקב: `?WT.mc_id=academic-105485-koreyst`
- קישורים אל תוך הספרייה שנוצרה `translations/` אינם זקוקים למזהי מעקב; עם זאת, קובצי היעד שלהם חייבים להתקיים
- אין להשתמש בכתובות URL עם אזורים ספציפיים למדינה (הימנעו מ- `/en-us/`)
- תמונות נשמרות בתיקיית `./images` בשמות תיאוריים
- השתמשו בתווים באנגלית, במספרים ובמקפים בשמות קבצים

### תמיכה בתרגום

- המאגר תומך ביותר מ-40 שפות באמצעות GitHub Actions אוטומטיים
- התרגומים נשמרים בספריית `translations/` ספרייה
- אין להגיש תרגומים חלקיים
- תרגומי מכונה אינם מתקבלים
- תמונות מתורגמות נשמרות בספריית `translated_images/` ספרייה

## בדיקות ואימות

### בדיקות לפני הגשה

מאגר זה משתמש ב-GitHub Actions לאימות. לפני הגשת PR:

1. **בדקו קישורי Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **בדיקה ידנית**:
   - בדקו דוגמאות Python: הפעילו את venv והריצו את הסקריפטים
   - בדקו דוגמאות TypeScript: `npm install`, `npm run build`, `npm start`
   - ודאו שמשתני הסביבה מוגדרים כראוי
   - בדקו שמפתחות ה-API פועלים עם דוגמאות הקוד

3. **דוגמאות קוד**:
   - ודאו שכל הקוד פועל ללא שגיאות
   - בדקו עם Azure OpenAI ועם OpenAI API, כשמתאים
   - ודאו שהדוגמאות פועלות עם מודלים של Microsoft Foundry, במקומות שבהם הם נתמכים

### בדיקות אוטומטיות

הריצו את בדיקות כלי העזר המשותפים ואת בדיקות הרגרסיה של הדוגמאות המדעיות משורש המאגר:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

הבדיקות המדעיות מריצות קוד ממחברות באמצעות ספריות מספריות אמיתיות ותגובות סינתטיות של
ספקים. הן אינן מאמתות זמינות של מודלים בזמן אמת, פרטי גישה או את התנהגות
השירות. הריצו בדיקות מול ספקים חיים בנפרד ולעולם אל תכללו בהגשה סודות שלהם.
בדיקות בקשות המודל משתמשות ב-SDK האמיתי של OpenAI ל-Python עם תעבורת HTTP מדומה;
הן מאמתות סריאליזציה של בקשות וטיפול בתגובות, ולא הסקה בשירות מתארח.

## הנחיות לבקשות משיכה

### לפני ההגשה

1. בדקו שינויי קוד גם ב-Python וגם ב-TypeScript, כשמתאים
2. הריצו אימות Markdown (שמופעל אוטומטית בעת פתיחת PR)
3. ודאו שמזהי מעקב מופיעים בכל כתובות ה-URL של Microsoft
4. בדקו שהקישורים היחסיים תקינים
5. ודאו שהתמונות מקושרות כראוי

### תבנית לכותרת PR

- השתמשו בכותרות תיאוריות: `[Lesson 06] Fix Python example typo` או `Update README for lesson 08`
- הפנו למספרי גיליונות, כשמתאים: `Fixes #123`

### תיאור PR

- הסבירו מה השתנה ומדוע
- קשרו לגיליונות קשורים
- בשינויי קוד, ציינו אילו דוגמאות נבדקו
- בבקשות משיכה של תרגום, כללו את כל הקבצים הנדרשים לתרגום מלא

### דרישות לתרומה

- חתמו על הסכם Microsoft CLA (מתבצע אוטומטית ב-PR הראשון)
- צרו fork של המאגר לחשבונכם לפני ביצוע שינויים
- PR אחד לכל שינוי הגיוני (אל תשלבו תיקונים שאינם קשורים זה לזה)
- כשאפשר, שמרו על PR ממוקד וקטן

## תהליכי עבודה נפוצים

### הוספת דוגמת קוד חדשה

1. עברו לספריית השיעור המתאימה
2. צרו דוגמה בתת-הספרייה `python/` או `typescript/` תת-ספרייה
3. פעלו לפי מוסכמת השמות: `{provider}-{example-name}.{py|ts|js}`
4. בדקו באמצעות פרטי גישה אמיתיים ל-API
5. תעדו משתני סביבה חדשים ב-README של השיעור

### עדכון תיעוד

1. ערכו את README.md שבספריית השיעור
2. פעלו לפי הנחיות Markdown (מזהי מעקב וקישורים יחסיים)
3. עדכון התרגומים מטופל באמצעות GitHub Actions (אל תערכו אותם ידנית)
4. בדקו שכל הקישורים תקינים

### עבודה עם Dev Containers

1. המאגר כולל `.devcontainer/devcontainer.json`
2. סקריפט שלאחר היצירה מתקין תלויות Python באופן אוטומטי
3. תוספי Python ו-Jupyter מוגדרים מראש
4. הסביבה מבוססת על `mcr.microsoft.com/devcontainers/universal:2.13`, כאשר Python 3.14.11 נבחר באמצעות תכונת Python

## פריסה ופרסום

זהו מאגר לימודי — אין תהליך פריסה. תוכנית הלימודים נצרכת באמצעות:

1. **מאגר GitHub**: גישה ישירה לקוד ולתיעוד
2. **GitHub Codespaces**: סביבת פיתוח מיידית עם הגדרה מראש
3. **Microsoft Learn**: התוכן עשוי להיות מופץ בפלטפורמת הלמידה הרשמית
4. **docsify**: אתר תיעוד שנבנה מקובצי Markdown (ראו `docsifytopdf.js` ו- `package.json`)

### בניית אתר תיעוד

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## פתרון בעיות

### בעיות נפוצות

**שגיאות ייבוא ב-Python**:
- ודאו שסביבת העבודה הווירטואלית מופעלת
- הריצו `pip install -r requirements.txt`
- ודאו שגרסת Python היא 3.12 ואילך (מומלצת גרסה 3.14.11)

**שגיאות בנייה של TypeScript**:
- הריצו `npm install` בתיקייה של האפליקציה הספציפית
- ודאו שגרסת Node.js תואמת
- נקו את `node_modules` והתקינו מחדש במידת הצורך

**שגיאות אימות API**:
- ודאו ש `.env` הקובץ קיים וערכיו נכונים
- בדקו שמפתחות ה-API תקפים ולא פג תוקפם
- ודאו שכתובות ה-URL של נקודות הקצה נכונות לאזור שלכם

**משתני סביבה חסרים**:
- העתיקו את `.env.copy` אל `.env`
- מלאו את כל הערכים הנדרשים עבור השיעור שבו אתם עובדים
- הפעילו מחדש את האפליקציה לאחר העדכון `.env`

## משאבים נוספים

- [מדריך להגדרת הקורס](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [הנחיות לתרומה לפרויקט](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [קוד התנהגות](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [מדיניות אבטחה](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord של Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [אוסף דוגמאות קוד מתקדמות](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## הערות ספציפיות לפרויקט

- זהו **מאגר לימודי** המתמקד בלמידה ולא בקוד המיועד לסביבת ייצור
- הדוגמאות פשוטות וממוקדות במכוון, ונועדו ללמד מושגים
- איכות הקוד מאוזנת מול בהירות לימודית
- כל שיעור עומד בפני עצמו וניתן להשלים אותו באופן עצמאי
- המאגר תומך בכמה ספקי API: Azure OpenAI, OpenAI, Microsoft Foundry Models וספקים לא מקוונים כגון Foundry Local ו-Ollama
- התוכן זמין בכמה שפות, עם תהליכי עבודה אוטומטיים לתרגום
- קהילה פעילה ב-Discord לשאלות ולקבלת תמיכה

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->