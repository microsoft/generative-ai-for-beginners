# מפת דרכים לתכונות משופרות ולשיפורים

מסמך זה מתאר שיפורים מומלצים ותוספות לתוכנית הלימודים Generative AI for Beginners, על סמך סקירת קוד מקיפה וניתוח של שיטות העבודה המומלצות בתעשייה.

## תקציר מנהלים

בסיס הקוד נותח מבחינת אבטחה, איכות קוד ויעילות לימודית. מסמך זה כולל המלצות לתיקונים מיידיים, לשיפורים בטווח הקרוב ולשיפורים עתידיים.

---

## 1. שיפורי אבטחה (עדיפות: קריטית)

### 1.1 תיקונים מיידיים (הושלמו)

| בעיה | קבצים מושפעים | מצב |
|-------|----------------|--------|
| SECRET_KEY קשיח בקוד | `05-advanced-prompts/python/aoai-solution.py` | תוקן |
| חסרה בדיקת תקינות של env | כמה קובצי JS/TS | תוקן |
| קריאות לא בטוחות לפונקציות | `11-integrating-with-function-calling/js-githubmodels/app.js` | תוקן |
| דליפות של מזהי קבצים | `08-building-search-applications/scripts/` | תוקן |
| חסרים זמני קצוב לבקשות | `09-building-image-applications/python/` | תוקן |

### 1.2 תכונות אבטחה נוספות מומלצות

1. **דוגמאות להגבלת קצב**
   - הוסיפו קוד לדוגמה שמראה כיצד להטמיע הגבלת קצב לקריאות API
   - הדגימו תבניות של השהיה מעריכית

2. **רוטציה של מפתחות API**
   - הוסיפו תיעוד של שיטות עבודה מומלצות לרוטציה של מפתחות API
   - כללו דוגמאות לשימוש ב-Azure Key Vault או בשירותים דומים

3. **שילוב בטיחות תוכן**
   - הוסיפו דוגמאות לשימוש ב-Azure Content Safety API
   - הדגימו תבניות לניהול תוכן קלט ופלט

---

## 2. שיפורים באיכות הקוד

### 2.1 נוספו קובצי תצורה

| קובץ | מטרה |
|------|---------|
| `.eslintrc.json` | כללי linting ל-JavaScript/TypeScript |
| `.prettierrc` | תקני עיצוב קוד |
| `pyproject.toml` | תצורת כלים ל-Python (Black, Ruff, mypy) |

### 2.2 נוצרו כלי עזר משותפים

מודול `shared/python/` חדש ובו:
- `env_utils.py` - טיפול במשתני סביבה
- `input_validation.py` - אימות קלט וטיהורו
- `api_utils.py` - עטיפות בטוחות לבקשות API

### 2.3 שיפורים מומלצים בקוד

1. **כיסוי ברמזי טיפוסים**
   - הוסיפו רמזי טיפוסים לכל קובצי Python
   - הפעילו מצב TypeScript מחמיר בכל פרויקטי TS

2. **תקני תיעוד**
   - הוסיפו docstrings לכל פונקציות Python
   - הוסיפו הערות JSDoc לכל פונקציות JavaScript/TypeScript

3. **מסגרת בדיקות**
   - הוסיפו תצורת pytest ובדיקות לדוגמה _(בוצע: תצורת pytest ב-`pyproject.toml`; בדיקות לדוגמה לכלי העזר המשותפים ב-[`tests/`](../../../tests) רצות ב-CI)_
   - הוסיפו תצורת Jest ל-JavaScript/TypeScript

---

## 3. שיפורים לימודיים

### 3.1 נושאים לשיעורים חדשים

1. **אבטחה ביישומי AI** (שיעור 22 מוצע)
   - מתקפות הזרקת פרומפט ודרכי הגנה מפניהן
   - ניהול מפתחות API
   - ניהול תוכן
   - הגבלת קצב ומניעת שימוש לרעה

2. **פריסה בסביבת ייצור** (שיעור 23 מוצע)
   - יצירת קונטיינרים באמצעות Docker
   - צינורות CI/CD
   - ניטור ורישום ביומנים
   - ניהול עלויות

3. **טכניקות RAG מתקדמות** (שיעור 24 מוצע)
   - חיפוש היברידי (מילות מפתח + סמנטי)
   - אסטרטגיות לדירוג מחדש
   - RAG רב-מודאלי
   - מדדי הערכה

### 3.2 שיפורים בשיעורים קיימים

| שיעור | שיפור מומלץ |
|--------|------------------------|
| 06 - יצירת טקסט | הוסיפו דוגמאות לתגובות בזרימה |
| 07 - יישומי צ'אט | הוסיפו תבניות לשמירת זיכרון שיחה |
| 08 - יישומי חיפוש | הוסיפו השוואה בין מסדי נתונים וקטוריים |
| 09 - יצירת תמונות | הוסיפו דוגמאות לעריכת תמונות וליצירת וריאציות |
| 11 - קריאה לפונקציות | הוסיפו קריאה מקבילה לפונקציות |
| 15 - RAG | הוסיפו השוואה בין אסטרטגיות לחלוקה למקטעים |
| 17 - סוכני AI | הוסיפו תזמור של כמה סוכנים |

---

## 4. מודרניזציה של API

### 4.1 תבניות API שהוצאו משימוש (ההעברה הושלמה)

כל הדוגמאות של **צ'אט** ב-Python וב-TypeScript הועברו מ-Chat Completions API ל-**Responses API** (`client.responses.create(...)` → `response.output_text`).

| תבנית ישנה | תבנית חדשה | מצב |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (צ'אט) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | הושלם |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | הושלם |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | חבילת `openai` `client.responses.create()` → `response.output_text` | הושלם |
| `df.append()` (pandas) | `pd.concat()` | הושלם |

> **הערה:** ערכת ה-SDK הבטא `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) יצאה משימוש ב-2026-08-26. הדוגמאות של Microsoft Foundry Models משתמשות כעת בערכת ה-SDK `openai` מול נקודת הקצה `/openai/v1/` של Foundry: `client.responses.create()` למודלים של OpenAI כגון `gpt-5-mini`, ו-`client.chat.completions.create()` למודלים שאינם של OpenAI (למשל Llama) ולהדגמות `temperature`. `AzureOpenAI()` נשמר בכוונה במקום שבו הוא עדיין תקף (הטמעות ויצירת תמונות).

### 4.2 תכונות API חדשות להדגמה

1. **פלטים מובְנים** (OpenAI)
   - מצב JSON
   - קריאה לפונקציות עם סכמות מחמירות

2. **יכולות ראייה**
   - ניתוח תמונות באמצעות GPT-4o (ראייה)
   - פרומפטים רב-מודאליים

3. **כלים מובנים של Responses API** (מחליף את Assistants API הישן)
   - מפרש קוד
   - חיפוש בקבצים
   - חיפוש באינטרנט וכלים מותאמים אישית

---

## 5. שיפורים בתשתית

### 5.1 שיפורים ב-CI/CD

הוטמע ב-[`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): בדיקות linting ועיצוב קוד ל-Python (Ruff + Black) **נאכפות** על מודול כלי העזר `shared/` המתוחזק, ופועלות **כהמלצה בלבד** על שאר תוכנית הלימודים, לצד הפעלה מייעצת של ESLint עבור JavaScript/TypeScript. קו הבסיס להמחשה היה:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 סריקת אבטחה

הוטמע ב-[`.github/workflows/security.yml`](../../../.github/workflows/security.yml): ניתוח CodeQL עבור Python ו-JavaScript/TypeScript (בעת push, pull request ובהפעלה שבועית), לצד סקירת תלויות ב-pull requests. קו הבסיס להמחשה היה:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. שיפורים בחוויית המפתחים

### 6.1 שיפורים ב-DevContainer

הוטמע ב-[`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) וב-[`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): המכולה כוללת כעת את Pylance, את מעצב הקוד Black, את Ruff, את ESLint, את Prettier ואת הרחבות Copilot, מאפשרת עיצוב בעת שמירה בהתאם לתצורת Black/Prettier של המאגר, ומתקינה את כלי המפתחים (`ruff`, `black`, `mypy`, `pytest`) כדי שאפשר יהיה לשחזר מקומית את [תהליך העבודה של איכות הקוד](../../../.github/workflows/code-quality.yml). תמונת הבסיס `mcr.microsoft.com/devcontainers/universal` כבר כוללת את Python ואת Node, ולכן אין צורך בתכונות נוספות. קו הבסיס להמחשה היה:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 סביבת תרגול אינטראקטיבית

כדאי לשקול להוסיף:
- מחברות Jupyter עם מפתחות API שמולאו מראש (באמצעות הסביבה)
- הדגמות Gradio/Streamlit ללומדים חזותיים
- חידונים אינטראקטיביים להערכת ידע

---

## 7. תמיכה בריבוי שפות

### 7.1 כיסוי השפות הנוכחי

| טכנולוגיה | שיעורים מכוסים | מצב |
|------------|-----------------|--------|
| Python | הכול | הושלם |
| TypeScript | 06-09, 11 | חלקי |
| JavaScript | 06-08, 11 | חלקי |
| .NET/C# | חלק מהשיעורים | חלקי |

### 7.2 תוספות מומלצות

1. **Go** - צוברת פופולריות בכלי AI/ML
2. **Rust** - יישומים רגישים לביצועים
3. **Java/Kotlin** - יישומים ארגוניים

---

## 8. מיטוב ביצועים

### 8.1 מיטובים ברמת הקוד

1. **תבניות Async/Await**
   - הוסיפו דוגמאות אסינכרוניות לעיבוד באצווה
   - הדגימו קריאות API מקבילות

2. **אסטרטגיות מטמון**
   - הוסיפו דוגמאות לשמירת הטמעות במטמון
   - הדגימו תבניות לשמירת תגובות במטמון

3. **מיטוב אסימונים**
   - הוסיפו דוגמאות לשימוש ב-tiktoken
   - הדגימו טכניקות לדחיסת פרומפטים

### 8.2 דוגמאות למיטוב עלויות

הוסיפו דוגמאות המדגימות:
- בחירת מודל בהתאם למורכבות המשימה
- הנדסת פרומפטים ליעילות בשימוש באסימונים
- עיבוד באצווה לפעולות בכמויות גדולות

---

## 9. נגישות ובינאום

### 9.1 מצב התרגומים הנוכחי

כל התרגומים **הושלמו** ונוצרו אוטומטית באמצעות [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), שמפיק ומסנכרן יותר מ-50 גרסאות בשפות שונות של תוכנית הלימודים עם המקור באנגלית. התוכן המתורגם נמצא תחת `translations/` והתמונות שעברו התאמה לשפה נמצאות תחת `translated_images/`; הרשימה המלאה של השפות הזמינות מפורסמת בראש קובץ ה-README של המאגר.

| היבט | מצב |
|--------|--------|
| היקף התרגום | הושלם — יותר מ-50 שפות, כל השיעורים |
| שיטת התרגום | אוטומטית באמצעות [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| סנכרון עם המקור באנגלית | כן — נוצר מחדש באופן אוטומטי |

### 9.2 שיפורי נגישות

1. הוסיפו טקסט חלופי לכל התמונות
2. ודאו שדוגמאות הקוד כוללות הדגשת תחביר מתאימה
3. הוסיפו תמלולים לכל תוכני הווידאו
4. ודאו שניגודיות הצבעים עומדת בהנחיות WCAG

---

## 10. עדיפות ליישום

### שלב 1: מיידי (שבוע 1-2)
- [x] תיקון בעיות אבטחה קריטיות
- [x] הוספת תצורה לאיכות הקוד
- [x] יצירת כלי עזר משותפים
- [x] תיעוד הנחיות אבטחה

### שלב 2: טווח קצר (שבוע 3-4)
- [x] עדכון תבניות API שהוצאו משימוש (Chat Completions → Responses API, Python + TypeScript)
- [ ] הוספת רמזי טיפוסים לכל קובצי Python (הושלם עבור מודול `shared/` המתוחזק; דוגמאות השיעורים נשארו פשוטות)
- [x] הוספת תהליכי CI/CD לאיכות הקוד
- [x] יצירת תהליך עבודה לסריקת אבטחה

### שלב 3: טווח בינוני (חודשים 2-3)
- [ ] הוספת שיעור אבטחה חדש
- [ ] הוספת שיעור על פריסה בסביבת ייצור
- [x] שיפור ההגדרה של DevContainer
- [ ] הוספת הדגמות אינטראקטיביות

### שלב 4: טווח ארוך (חודש 4 ומעלה)
- [ ] הוספת שיעור RAG מתקדם
- [ ] הרחבת הכיסוי לשפות נוספות
- [ ] הוספת חבילת בדיקות מקיפה
- [ ] יצירת תוכנית הסמכה

---

## סיכום

מפת דרכים זו מציגה גישה מובנית לשיפור תוכנית הלימודים Generative AI for Beginners. טיפול בבעיות אבטחה, מודרניזציה של ממשקי API והוספת תוכן לימודי יכינו טוב יותר את התלמידים לפיתוח יישומי AI בעולם האמיתי.

לשאלות או לתרומות, פתחו issue במאגר GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->