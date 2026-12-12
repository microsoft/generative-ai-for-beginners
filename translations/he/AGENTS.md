# AGENTS.md

## סקירה כללית של הפרויקט

מאגר זה מכיל תוכנית לימודים מקיפה בת 21 שיעורים, המלמדת את יסודות הבינה המלאכותית היוצרת ואת פיתוח היישומים שלה. הקורס מיועד למתחילים ומכסה הכול, ממושגי יסוד ועד לבניית יישומים מוכנים לסביבת ייצור.

**טכנולוגיות מרכזיות:**
- Python 3.12+ (מומלץ Python 3.14.11) עם ספריות: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript עם Node.js והספריות: `openai` (Azure OpenAI ו-Microsoft Foundry Models, שניהם דרך נקודת הקצה `/openai/v1/` של)
- גרסת הבטא של `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) ה-SDK הוצא משימוש ב-2026-08-26; אין להשתמש בו — השתמשו ב-SDK של `openai` מול נקודת הקצה של Foundry `/openai/v1/` במקום זאת
- Azure OpenAI Service, OpenAI API ו-Microsoft Foundry Models (GitHub Models הוצא משימוש בסוף יולי 2026)
- מחברות Jupyter ללמידה אינטראקטיבית
- Dev Containers לסביבת פיתוח עקבית

**מבנה המאגר:**
- 21 ספריות שיעורים ממוספרות (00-21) המכילות קובצי README, דוגמאות קוד ומטלות
- מימושים מרובים: דוגמאות ב-Python, ב-TypeScript ולעיתים גם ב-.NET
- ספריית תרגומים עם גרסאות ביותר מ-40 שפות
- תצורה מרכזית דרך קובץ `.env` הקובץ (השתמשו ב- `.env.copy` כתבנית)

## פקודות התקנה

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

השתמשו ב-Python 3.14.11 ליצירת סביבות חדשות. הגרסה המינימלית הנתמכת היא Python 3.12.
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

### הגדרת/Node.js ו-TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### הגדרת Dev Container (מומלץ)

המאגר כולל תצורת `.devcontainer` עבור GitHub Codespaces או VS Code Dev Containers:

1. פתחו את המאגר ב-GitHub Codespaces או ב-VS Code עם ההרחבה Dev Containers
2. ה-Dev Container יבצע אוטומטית את הפעולות הבאות:
   - התקנת התלויות של Python מתוך `requirements.txt`
   - הפעלת סקריפט שלאחר היצירה (`.devcontainer/post-create.sh`)
   - הגדרת ליבת Jupyter

## תהליך העבודה לפיתוח

### משתני סביבה

כל השיעורים שדורשים גישה ל-API משתמשים במשתני סביבה שמוגדרים ב- `.env`:

- `OPENAI_API_KEY` - עבור OpenAI API
- `AZURE_OPENAI_API_KEY` - עבור Azure OpenAI ב-Microsoft Foundry (Azure OpenAI Service הוא כעת חלק מ-Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - כתובת URL של נקודת הקצה של Azure OpenAI (נקודת הקצה של משאב Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - שם הפריסה של מודל השלמת הצ'אט (ברירת המחדל של הקורס: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - שם הפריסה של מודל ההטמעות (ברירת המחדל של הקורס: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - גרסת API (ברירת מחדל: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - עבור מודלים של Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - כתובת הבסיס של משאב Microsoft Foundry (לדוגמה, `https://<resource-name>.services.ai.azure.com`, ללא סיומת `/models` סיומת) עבור קטלוג המודלים הרב-ספקי; הדוגמאות מוסיפות `/openai/v1/` ומשתמשות ב-SDK של `openai` ה-SDK
- `AZURE_INFERENCE_CREDENTIAL` - מפתח API של Microsoft Foundry Models (מחליף את המפתח שהוצא משימוש של `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - מודל שאינו משתמש בהנמקה (לדוגמה, `Llama-3.3-70B-Instruct`) המשמש בדוגמאות `temperature` שכן מודלים של הנמקה אינם תומכים בבקרות דגימה

### מוסכמות מודלים (חשוב)

- **מודל הצ'אט המוגדר כברירת מחדל הוא `gpt-5-mini`** - מודל עדכני שאינו מיושן, עם יכולת **הנמקה** נכון ל-2026, דגמי ה-"mini" הוותיקים יותר שתומכים בטמפרטורה (`gpt-4o-mini`, `gpt-4.1-mini`) נמצאים בתהליך *הוצאה משימוש*, ולכן תוכנית הלימודים מתבססת על משפחת GPT-5.
- **מודלים של הנמקה אינם מקבלים את הפרמטרים `temperature` ו- `top_p`**, ומשתמשים ב- `max_output_tokens` (Responses API) / `max_completion_tokens` (השלמות צ'אט) במקום `max_tokens`. אל **תוסיפו** את `temperature`/`top_p`/`max_tokens` לדוגמאות שקוראות ל- `gpt-5-mini`.
- **כדי להדגים את `temperature`**, הדוגמאות משתמשות במודל **Llama** דרך נקודת הקצה של Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) מודל (`AZURE_INFERENCE_CHAT_MODEL`). יש להנחות מודלים של הנמקה באמצעות הנדסת פרומפטים ובקרות הנמקה, ולא באמצעות כוונוני דגימה.
- **כוונון עדין (שיעור 18)** משאיר את `gpt-4.1-mini`: GPT-5 תומך רק בכוונון עדין באמצעות חיזוק (RFT), ולא בכוונון עדין מפוקח (SFT) שמוצג שם.
- שיעורים 20 (Mistral) ו-21 (Meta) משאירים את `temperature`/`max_tokens` מכיוון שהם מיועדים למודלים של Mistral/ו-Llama, שתומכים בהם.

### הרצת דוגמאות Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### הרצת דוגמאות TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### הרצת מחברות Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### עבודה עם סוגי שיעורים שונים

- **"שיעורי "לימוד"**: מתמקדים בתיעוד README.md ובמושגים
- **"שיעורי "בנייה"**: כוללים דוגמאות קוד פעילות ב-Python וב-TypeScript
- בכל שיעור יש קובץ README.md עם תאוריה, הסברים על הקוד וקישורים לתוכן וידאו

## הנחיות לסגנון קוד

### Python

- השתמשו ב- `python-dotenv` לניהול משתני סביבה
- ייבאו את ספריית `openai` לאינטראקציות עם API
- השתמשו ב- `pylint` לבדיקת סגנון הקוד (בחלק מהדוגמאות נכללת `# pylint: disable=all` לשם הפשטות)
- פעלו לפי מוסכמות השמות של PEP 8
- שמרו פרטי גישה ל-API ב- `.env` קובץ, לעולם לא בקוד

### TypeScript

- השתמשו בחבילת `dotenv` למשתני סביבה
- הגדירו את TypeScript בקובץ `tsconfig.json` של כל יישום
- השתמשו בחבילת `openai` גם עבור Azure OpenAI וגם עבור Microsoft Foundry Models (הפנו את הלקוח אל נקודת הקצה של `/openai/v1/` של). קראו ל- `client.responses.create` עבור מודלים של OpenAI כגון `gpt-5-mini`; השתמשו ב- `client.chat.completions.create` עבור מודלים שאינם של OpenAI (למשל Llama, Mistral) וכן עבור ההדגמות של `temperature` ההדגמות
- השתמשו ב- `nodemon` לפיתוח עם טעינה מחדש אוטומטית
- בנו לפני ההרצה: `npm run build` ואז `npm start`

### מוסכמות כלליות

- שמרו על דוגמאות קוד פשוטות ומלמדות
- הוסיפו הערות שמסבירות מושגים מרכזיים
- הקוד של כל שיעור צריך להיות עצמאי וניתן להרצה
- השתמשו במוסכמות שמות עקביות: `aoai-` תחילית עבור Azure OpenAI, `oai-` עבור OpenAI API, `githubmodels-` עבור Microsoft Foundry Models (תחילית מדור קודם שנשמרה מתקופת GitHub Models)

## הנחיות לתיעוד

### סגנון Markdown

- השתמשו בקישורי Markdown תיאוריים, עם טקסט הקישור בסוגריים מרובעים וכתובת ה-URL בסוגריים עגולים
- קישורים יחסיים חייבים להתחיל ב- `./` או ב- `../`
- כל הקישורים לדומיינים של Microsoft חייבים לכלול מזהה מעקב: `?WT.mc_id=academic-105485-koreyst`
- קישורים אל ספריית `translations/` שנוצרת אינם זקוקים למזהי מעקב; עם זאת, קובצי היעד שלהם חייבים להתקיים
- אין לכלול כתובות URL עם אזורים מקומיים ספציפיים למדינה (יש להימנע מ- `/en-us/`)
- תמונות שמורות בתיקיית `./images` עם שמות תיאוריים
- השתמשו בתווים באנגלית, במספרים ובמקפים בשמות קבצים

### תמיכה בתרגום

- המאגר תומך ביותר מ-40 שפות באמצעות GitHub Actions אוטומטיות
- התרגומים נשמרים בספריית `translations/` הספרייה
- אין לשלוח תרגומים חלקיים
- תרגומי מכונה אינם מתקבלים
- תמונות מתורגמות נשמרות בספריית `translated_images/` הספרייה

## בדיקות ואימות

### בדיקות לפני הגשה

מאגר זה משתמש ב-GitHub Actions לאימות. לפני הגשת PR:

1. **בדיקת קישורי Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **בדיקה ידנית**:
   - בדקו דוגמאות Python: הפעילו את venv והריצו סקריפטים
   - בדקו דוגמאות TypeScript: `npm install`, `npm run build`, `npm start`
   - ודאו שמשתני הסביבה מוגדרים כראוי
   - בדקו שמפתחות ה-API פועלים עם דוגמאות הקוד

3. **דוגמאות קוד**:
   - ודאו שכל הקוד רץ ללא שגיאות
   - בדקו עם Azure OpenAI ועם OpenAI API, לפי העניין
   - ודאו שהדוגמאות פועלות עם Microsoft Foundry Models, היכן שיש תמיכה

### בדיקות אוטומטיות

הריצו את בדיקות כלי השירות המשותפים ואת בדיקות הרגרסיה של הדוגמאות המדעיות משורש המאגר:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

הבדיקות המדעיות מריצות קוד ממחברות עם ספריות מספריות אמיתיות ותגובות סינתטיות של
ספקים. הן אינן מאמתות זמינות של מודלים בזמן אמת, פרטי גישה או התנהגות של
שירותים. יש להשאיר בדיקות מול ספקים בזמן אמת בנפרד ולעולם לא להכניס את הסודות שלהן למאגר.

## הנחיות לבקשות משיכה

### לפני ההגשה

1. בדקו שינויים בקוד גם ב-Python וגם ב-TypeScript, לפי העניין
2. הריצו אימות Markdown (מופעל אוטומטית בעת פתיחת PR)
3. ודאו שמזהי מעקב מופיעים בכל כתובות ה-URL של Microsoft
4. בדקו שהקישורים היחסיים תקינים
5. ודאו שהתמונות מקושרות כראוי

### מבנה כותרת PR

- השתמשו בכותרות תיאוריות: `[Lesson 06] Fix Python example typo` או `Update README for lesson 08`
- ציינו מספרי גיליונות, אם רלוונטי: `Fixes #123`

### תיאור PR

- הסבירו מה השתנה ומדוע
- קשרו לגיליונות קשורים
- בשינויים בקוד, ציינו אילו דוגמאות נבדקו
- בבקשות משיכה של תרגומים, כללו את כל הקבצים לתרגום מלא

### דרישות לתרומה

- חתמו על הסכם Microsoft CLA (אוטומטי בעת ה-PR הראשון)
- צרו מזלג של המאגר לחשבונכם לפני ביצוע שינויים
- PR אחד לכל שינוי לוגי (אל תשלבו תיקונים שאינם קשורים זה לזה)
- ככל האפשר, הקפידו שה-PR יהיו ממוקדים וקטנים

## תהליכי עבודה נפוצים

### הוספת דוגמת קוד חדשה

1. נווטו לספריית השיעור המתאימה
2. צרו דוגמה בתת-הספרייה `python/` או `typescript/` תת-הספרייה
3. פעלו לפי מוסכמת השמות: `{provider}-{example-name}.{py|ts|js}`
4. בדקו באמצעות פרטי גישה תקפים ל-API
5. תעדו ב-README של השיעור כל משתנה סביבה חדש

### עדכון התיעוד

1. ערכו את README.md בספריית השיעור
2. פעלו לפי הנחיות Markdown (מזהי מעקב, קישורים יחסיים)
3. עדכוני תרגומים מטופלים באמצעות GitHub Actions (אין לערוך אותם ידנית)
4. בדקו שכל הקישורים תקינים

### עבודה עם Dev Containers

1. המאגר כולל את `.devcontainer/devcontainer.json`
2. סקריפט שלאחר היצירה מתקין אוטומטית תלויות של Python
3. ההרחבות של Python ושל Jupyter מוגדרות מראש
4. הסביבה מבוססת על `mcr.microsoft.com/devcontainers/universal:2.13`, כאשר Python 3.14.11 נבחר באמצעות התכונה של Python

## פריסה ופרסום

זהו מאגר לימודי — אין תהליך פריסה. תוכנית הלימודים נצרכת באמצעות:

1. **מאגר GitHub**: גישה ישירה לקוד ולתיעוד
2. **GitHub Codespaces**: סביבת פיתוח מיידית עם הגדרה מוגדרת מראש
3. **Microsoft Learn**: אפשר להפיץ את התוכן בפלטפורמת הלמידה הרשמית
4. **docsify**: אתר תיעוד שנבנה מקובצי Markdown (ראו `docsifytopdf.js` וגם `package.json`)

### בניית אתר התיעוד

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## פתרון בעיות

### בעיות נפוצות

**שגיאות ייבוא ב-Python**:
- ודאו שסביבת העבודה הווירטואלית מופעלת
- הריצו את `pip install -r requirements.txt`
- בדקו שגרסת Python היא 3.12 ואילך (מומלץ 3.14.11)

**שגיאות בנייה ב-TypeScript**:
- הריצו את `npm install` בספריית היישום המתאימה
- בדקו שגרסת Node.js תואמת
- נקו את `node_modules` והתקינו מחדש במידת הצורך

**שגיאות אימות API**:
- ודאו שקובץ `.env` קיים ושהערכים בו נכונים
- בדקו שמפתחות ה-API תקפים ולא פגי תוקף
- ודאו שכתובות ה-URL של נקודות הקצה נכונות עבור האזור שלכם

**משתני סביבה חסרים**:
- העתיקו את `.env.copy` אל `.env`
- מלאו את כל הערכים הנדרשים עבור השיעור שעליו אתם עובדים
- הפעילו מחדש את היישום לאחר עדכון `.env`

## משאבים נוספים

- [מדריך להגדרת הקורס](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [הנחיות לתרומה](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [קוד התנהגות](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [מדיניות אבטחה](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord של Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [אוסף דוגמאות קוד מתקדמות](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## הערות ייחודיות לפרויקט

- זהו מאגר **לימודי** שמתמקד בלמידה, ולא בקוד לסביבת ייצור
- הדוגמאות פשוטות בכוונה ומתמקדות בהוראת מושגים
- איכות הקוד מאוזנת מול בהירות לימודית
- כל שיעור עצמאי וניתן להשלים אותו בנפרד
- המאגר תומך בספקי API מרובים: Azure OpenAI, OpenAI, Microsoft Foundry Models וספקים לא מקוונים כגון Foundry Local ו-Ollama
- התוכן רב־לשוני עם תהליכי עבודה אוטומטיים לתרגום
- קהילה פעילה ב-Discord לשאלות ולתמיכה

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->