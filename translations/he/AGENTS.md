# AGENTS.md

## סקירת הפרויקט

מאגר זה מכיל תוכנית לימודים מקיפה בת 21 שיעורים המלמדת את יסודות הבינה המלאכותית היוצרת ופיתוח יישומים. הקורס מיועד למתחילים ומכסה הכול, ממושגי יסוד ועד לבניית יישומים מוכנים לסביבת ייצור.

**טכנולוגיות עיקריות:**
- Python 3.9+ עם הספריות: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript עם Node.js והספריות: `openai` (Azure OpenAI ו-Microsoft Foundry Models, שניהם דרך נקודת הקצה `/openai/v1/` של השירות)
- גרסת הבטא של `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK הוצאה משימוש ב-2026-08-26; אין להשתמש בה - השתמשו ב- `openai` SDK מול נקודת הקצה `/openai/v1/` של Foundry במקום זאת
- Azure OpenAI Service, OpenAI API ו-Microsoft Foundry Models (GitHub Models הוצא משימוש בסוף יולי 2026)
- Jupyter Notebooks ללמידה אינטראקטיבית
- Dev Containers לסביבת פיתוח עקבית

**מבנה המאגר:**
- 21 תיקיות שיעורים ממוספרות (00-21) המכילות קובצי README, דוגמאות קוד ומטלות
- מימושים מרובים: דוגמאות ב-Python, ב-TypeScript ולעיתים גם ב-.NET
- תיקיית תרגומים עם גרסאות ביותר מ-40 שפות
- תצורה מרכזית באמצעות הקובץ `.env` הזה (השתמשו ב- `.env.copy` כתבנית)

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

### הגדרת Node.js/TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### הגדרת Dev Container (מומלץ)

המאגר כולל תצורת `.devcontainer` עבור GitHub Codespaces או VS Code Dev Containers:

1. פתחו את המאגר ב-GitHub Codespaces או ב-VS Code עם התוסף Dev Containers
2. Dev Container יבצע באופן אוטומטי את הפעולות הבאות:
   - התקנת תלויות Python מתוך `requirements.txt`
   - הרצת סקריפט לאחר היצירה (`.devcontainer/post-create.sh`)
   - הגדרת ליבת Jupyter

## תהליך העבודה בפיתוח

### משתני סביבה

כל השיעורים הדורשים גישה ל-API משתמשים במשתני סביבה המוגדרים ב- `.env`:

- `OPENAI_API_KEY` - עבור OpenAI API
- `AZURE_OPENAI_API_KEY` - עבור Azure OpenAI ב-Microsoft Foundry (Azure OpenAI Service הוא כעת חלק מ-Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - כתובת URL של נקודת הקצה של Azure OpenAI (נקודת הקצה של משאב Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - שם הפריסה של מודל השלמת שיחה (ברירת המחדל בקורס: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - שם הפריסה של מודל ההטמעות (ברירת המחדל בקורס: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - גרסת API (ברירת מחדל: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - עבור מודלי Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - כתובת ה-URL הבסיסית של משאב Microsoft Foundry (למשל `https://<resource-name>.services.ai.azure.com`, ללא הסיומת `/models` בסוף) עבור קטלוג המודלים מרובי הספקים; הדוגמאות מוסיפות `/openai/v1/` ומשתמשות ב- `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - מפתח API של Microsoft Foundry Models (מחליף את המפתח שהוצא משימוש `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - מודל ללא יכולות הסקה (למשל `Llama-3.3-70B-Instruct`) המשמש בדוגמאות `temperature` משום שמודלי הסקה אינם תומכים בבקרות דגימה

### מוסכמות לגבי מודלים (חשוב)

- **מודל השיחה המוגדר כברירת מחדל הוא `gpt-5-mini`** - מודל עדכני, שלא הוצא משימוש, מסוג **הסקה** נכון ל-2026, דגמי ה-mini הישנים שתומכים בפרמטר temperature (`gpt-4o-mini`, `gpt-4.1-mini`) נמצאים בתהליך *הוצאה משימוש*, ולכן תוכנית הלימודים מתבססת על משפחת GPT-5.
- **מודלי הסקה דוחים את `temperature` ואת `top_p`**, ומשתמשים ב- `max_output_tokens` (Responses API) / `max_completion_tokens` (השלמות שיחה) במקום ב- `max_tokens`. **אין** להוסיף את `temperature`/`top_p`/`max_tokens` לדוגמאות שקוראות ל- `gpt-5-mini`.
- **כדי להדגים את `temperature`**, הדוגמאות משתמשות במודל **Llama** מסוג (`Llama-3.3-70B-Instruct`) דרך נקודת הקצה של Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). יש לכוון מודלי הסקה באמצעות הנדסת הנחיות ובקרות הסקה במקום פרמטרי דגימה.
- **כוונון עדין (שיעור 18)** ממשיך להשתמש ב- `gpt-4.1-mini`: GPT-5 תומך רק בכוונון עדין באמצעות למידת חיזוק (RFT), ולא בכוונון עדין מפוקח (SFT) המוצג שם.
- שיעורים 20 (Mistral) ו-21 (Meta) ממשיכים להשתמש ב- `temperature`/`max_tokens` משום שהם מיועדים למודלי Mistral/Llama, התומכים בהם.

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

- **"שיעורי "למידה"**: מתמקדים בתיעוד README.md ובמושגים
- **"שיעורי "בנייה"**: כוללים דוגמאות קוד עובדות ב-Python וב-TypeScript
- כל שיעור כולל קובץ README.md עם תיאוריה, הסברים על הקוד וקישורים לתוכני וידאו

## הנחיות לסגנון קוד

### Python

- השתמשו ב- `python-dotenv` לניהול משתני סביבה
- ייבאו את הספרייה `openai` לאינטראקציות עם API
- השתמשו ב- `pylint` לבדיקת קוד סטטית (חלק מהדוגמאות כוללות את `# pylint: disable=all` לשם פשטות)
- פעלו לפי מוסכמות השמות של PEP 8
- שמרו פרטי אימות ל-API בקובץ `.env` ולעולם לא בקוד

### TypeScript

- השתמשו בחבילה `dotenv` למשתני סביבה
- תצורת TypeScript נמצאת ב- `tsconfig.json` עבור כל יישום
- השתמשו בחבילה `openai` הן עבור Azure OpenAI והן עבור Microsoft Foundry Models (הגדירו את הלקוח כך שיפנה לנקודת הקצה `/openai/v1/` הזו). קראו ל- `client.responses.create` עבור מודלי OpenAI כגון `gpt-5-mini`; השתמשו ב- `client.chat.completions.create` עבור מודלים שאינם של OpenAI (למשל Llama, Mistral) ועבור ההדגמות של `temperature` אלה
- השתמשו ב- `nodemon` לפיתוח עם טעינה מחדש אוטומטית
- בנו לפני ההרצה: `npm run build` ואז `npm start`

### מוסכמות כלליות

- שמרו על דוגמאות קוד פשוטות ולימודיות
- הוסיפו הערות המסבירות מושגי מפתח
- הקוד של כל שיעור צריך להיות עצמאי וניתן להרצה
- השתמשו בשמות עקביים: הקידומת `aoai-` עבור Azure OpenAI, `oai-` עבור OpenAI API, `githubmodels-` עבור Microsoft Foundry Models (קידומת ישנה שנשמרה מתקופת GitHub Models)

## הנחיות לתיעוד

### סגנון Markdown

- כל כתובות ה-URL חייבות להיות עטופות בפורמט `[text](../../url)` ללא רווחים מיותרים
- קישורים יחסיים חייבים להתחיל ב- `./` או ב- `../`
- כל הקישורים לדומיינים של Microsoft חייבים לכלול מזהה מעקב: `?WT.mc_id=academic-105485-koreyst`
- אין לכלול הגדרות אזוריות ייעודיות למדינה בכתובות URL (הימנעו מ- `/en-us/`)
- תמונות מאוחסנות בתיקייה `./images` עם שמות תיאוריים
- השתמשו באותיות באנגלית, במספרים ובמקפים בשמות קבצים

### תמיכה בתרגום

- המאגר תומך ביותר מ-40 שפות באמצעות תהליכי GitHub Actions אוטומטיים
- התרגומים מאוחסנים בתיקייה `translations/` זו
- אין להגיש תרגומים חלקיים
- תרגומי מכונה אינם מתקבלים
- תמונות מתורגמות מאוחסנות בתיקייה `translated_images/` זו

## בדיקות ואימות

### בדיקות לפני הגשה

מאגר זה משתמש ב-GitHub Actions לצורך אימות. לפני הגשת בקשות משיכה:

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
   - בדקו דוגמאות Python: הפעילו את venv והריצו את הסקריפטים
   - בדקו דוגמאות TypeScript: `npm install`, `npm run build`, `npm start`
   - ודאו שמשתני הסביבה מוגדרים כראוי
   - בדקו שמפתחות ה-API פועלים עם דוגמאות הקוד

3. **דוגמאות קוד**:
   - ודאו שכל הקוד פועל ללא שגיאות
   - בדקו גם עם Azure OpenAI וגם עם OpenAI API במקרים הרלוונטיים
   - ודאו שהדוגמאות פועלות עם Microsoft Foundry Models כאשר יש תמיכה בכך

### אין בדיקות אוטומטיות

זהו מאגר לימודי המתמקד במדריכים ובדוגמאות. אין בדיקות יחידה או בדיקות אינטגרציה להרצה. האימות מתבצע בעיקר באמצעות:
- בדיקה ידנית של דוגמאות קוד
- GitHub Actions לאימות Markdown
- סקירת התוכן הלימודי על ידי הקהילה

## הנחיות לבקשות משיכה

### לפני ההגשה

1. בדקו שינויי קוד גם ב-Python וגם ב-TypeScript במקרים הרלוונטיים
2. הריצו אימות Markdown (מופעל אוטומטית בעת בקשת משיכה)
3. ודאו שמזהי מעקב מופיעים בכל כתובות ה-URL של Microsoft
4. בדקו שקישורים יחסיים תקינים
5. ודאו שההפניות לתמונות נכונות

### פורמט כותרת בקשת המשיכה

- השתמשו בכותרות תיאוריות: `[Lesson 06] Fix Python example typo` או `Update README for lesson 08`
- ציינו מספרי סוגיות במקרים הרלוונטיים: `Fixes #123`

### תיאור בקשת המשיכה

- הסבירו מה השתנה ומדוע
- קשרו לסוגיות קשורות
- בשינויי קוד, ציינו אילו דוגמאות נבדקו
- בבקשות משיכה לתרגום, כללו את כל הקבצים הנדרשים לתרגום מלא

### דרישות לתרומה

- חתמו על הסכם Microsoft CLA (מתבצע אוטומטית בבקשת המשיכה הראשונה)
- צרו מזלג של המאגר בחשבונכם לפני ביצוע שינויים
- בקשת משיכה אחת לכל שינוי לוגי (אין לשלב תיקונים שאינם קשורים זה לזה)
- שמרו על בקשות משיכה ממוקדות וקטנות ככל האפשר

## תהליכי עבודה נפוצים

### הוספת דוגמת קוד חדשה

1. עברו לתיקיית השיעור המתאימה
2. צרו דוגמה בתיקיית המשנה `python/` או `typescript/` המתאימה
3. פעלו לפי מוסכמת השמות: `{provider}-{example-name}.{py|ts|js}`
4. בדקו באמצעות פרטי אימות אמיתיים ל-API
5. תעדו משתני סביבה חדשים בקובץ README של השיעור

### עדכון תיעוד

1. ערכו את README.md בתיקיית השיעור
2. פעלו לפי הנחיות Markdown (מזהי מעקב, קישורים יחסיים)
3. עדכוני תרגומים מטופלים על ידי GitHub Actions (אין לערוך ידנית)
4. בדקו שכל הקישורים תקינים

### עבודה עם Dev Containers

1. המאגר כולל את `.devcontainer/devcontainer.json`
2. הסקריפט שלאחר היצירה מתקין תלויות Python באופן אוטומטי
3. תוספים ל-Python ול-Jupyter מוגדרים מראש
4. הסביבה מבוססת על `mcr.microsoft.com/devcontainers/universal:2.11.2`

## פריסה ופרסום

זהו מאגר לימודי - אין תהליך פריסה. ניתן להשתמש בתוכנית הלימודים באמצעות:

1. **מאגר GitHub**: גישה ישירה לקוד ולתיעוד
2. **GitHub Codespaces**: סביבת פיתוח מיידית עם הגדרות מוכנות מראש
3. **Microsoft Learn**: ייתכן שהתוכן יופץ בפלטפורמת הלמידה הרשמית
4. **docsify**: אתר תיעוד שנבנה מ-Markdown (ראו `docsifytopdf.js` וגם `package.json`)

### בניית אתר התיעוד

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## פתרון בעיות

### בעיות נפוצות

**שגיאות ייבוא ב-Python**:
- ודאו שהסביבה הווירטואלית מופעלת
- הריצו את `pip install -r requirements.txt`
- בדקו שגרסת Python היא 3.9 ומעלה

**שגיאות בנייה ב-TypeScript**:
- הריצו את `npm install` בתיקיית היישום הספציפי
- בדקו שגרסת Node.js תואמת
- נקו את `node_modules` והתקינו מחדש במידת הצורך

**שגיאות אימות API**:
- ודאו שהקובץ `.env` קיים ומכיל ערכים נכונים
- בדקו שמפתחות ה-API תקינים ולא פג תוקפם
- ודאו שכתובות ה-URL של נקודות הקצה נכונות לאזור שלכם

**משתני סביבה חסרים**:
- העתיקו את `.env.copy` אל `.env`
- מלאו את כל הערכים הנדרשים לשיעור שאתם עובדים עליו
- הפעילו מחדש את היישום לאחר עדכון `.env`

## משאבים נוספים

- [מדריך להגדרת הקורס](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [הנחיות לתרומה](./CONTRIBUTING.md)
- [קוד התנהגות](./CODE_OF_CONDUCT.md)
- [מדיניות אבטחה](./SECURITY.md)
- [שרת Discord של Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [אוסף דוגמאות קוד מתקדמות](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## הערות ייחודיות לפרויקט

- זהו **מאגר לימודי** המתמקד בלמידה ולא בקוד לסביבת ייצור
- הדוגמאות פשוטות במכוון ומתמקדות בהוראת מושגים
- איכות הקוד מאוזנת עם בהירות לימודית
- כל שיעור עצמאי וניתן להשלימו בנפרד
- המאגר תומך במספר ספקי API: Azure OpenAI, OpenAI, Microsoft Foundry Models וספקים לא מקוונים כגון Foundry Local ו-Ollama
- התוכן רב-לשוני וכולל תהליכי תרגום אוטומטיים
- קהילה פעילה ב-Discord לשאלות ולתמיכה

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->