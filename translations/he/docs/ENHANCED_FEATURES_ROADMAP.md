# מפת דרכים לתכונות ושיפורים מתקדמים

מסמך זה מציג שיפורים מומלצים לתוכנית הלימודים Generative AI for Beginners, בהתבסס על סקירת קוד מקיפה וניתוח של שיטות עבודה מומלצות בתעשייה.

## תקציר מנהלים

בסיס הקוד נותח מבחינת אבטחה, איכות הקוד ויעילותו החינוכית. מסמך זה מציג המלצות לתיקונים מיידיים, לשיפורים בטווח הקרוב ולשדרוגים עתידיים.

---

## 1. שיפורי אבטחה (עדיפות: קריטית)

### 1.1 תיקונים מיידיים (הושלם)

| בעיה | קבצים מושפעים | מצב |
|-------|----------------|--------|
| SECRET_KEY שהוגדרו בקוד SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | תוקן |
| חסרה בדיקת תקינות של משתני סביבה | קובצי JS מרובים/קובצי TS | תוקן |
| קריאות לא בטוחות לפונקציות | `11-integrating-with-function-calling/js-githubmodels/app.js` | תוקן |
| דליפות של ידיות קבצים | `08-building-search-applications/scripts/` | תוקן |
| חסרות מגבלות זמן לבקשות | `09-building-image-applications/python/` | תוקן |

### 1.2 תכונות אבטחה נוספות מומלצות

1. **דוגמאות להגבלת קצב**
   - הוסיפו קוד לדוגמה שמציג כיצד להחיל הגבלת קצב על קריאות API
   - הציגו דפוסים של השהיה מעריכית בין ניסיונות חוזרים

2. **רוטציה של מפתחות API**
   - הוסיפו תיעוד בנושא שיטות עבודה מומלצות לרוטציה של מפתחות API
   - כללו דוגמאות לשימוש ב-Azure Key Vault או בשירותים דומים

3. **שילוב בטיחות תוכן**
   - הוסיפו דוגמאות לשימוש ב-Azure Content Safety API
   - הציגו דפוסי פיקוח על קלט/ופלט

---

## 2. שיפורים באיכות הקוד

### 2.1 נוספו קובצי תצורה

| קובץ | מטרה |
|------|---------|
| `.eslintrc.json` | כללי lint ל-JavaScript/ול-TypeScript |
| `.prettierrc` | תקני עיצוב קוד |
| `pyproject.toml` | תצורת כלי Python (Black, Ruff, mypy) |

### 2.2 נוצרו כלי עזר משותפים

מודול `shared/python/` חדש הכולל:
- `env_utils.py` - טיפול במשתני סביבה
- `input_validation.py` - אימות נתונים וניקוי שלהם
- `api_utils.py` - מעטפות בטוחות לבקשות API

### 2.3 שיפורים מומלצים בקוד

1. **כיסוי רמזי טיפוסים**
   - הוסיפו רמזי טיפוסים לכל קובצי Python
   - הפעילו מצב TypeScript קפדני בכל פרויקטי TS

2. **תקני תיעוד**
   - הוסיפו מחרוזות תיעוד לכל הפונקציות ב-Python
   - הוסיפו הערות JSDoc לכל הפונקציות ב-JavaScript/וב-TypeScript

3. **מסגרת בדיקות**
   - הוסיפו תצורת pytest ובדיקות לדוגמה _(הושלמה: תצורת pytest ב- `pyproject.toml`; בדיקות לדוגמה לכלי העזר המשותפים ב- [`tests/`](../../../tests) מופעלות ב-CI)_
   - הוסיפו תצורת Jest ל-JavaScript/ול-TypeScript

---

## 3. שיפורים חינוכיים

### 3.1 נושאים חדשים לשיעורים

1. **אבטחה ביישומי AI** (שיעור 22 מוצע)
   - מתקפות הזרקת הנחיות והגנות מפניהן
   - ניהול מפתחות API
   - פיקוח על תוכן
   - הגבלת קצב ומניעת שימוש לרעה

2. **פריסה בסביבת ייצור** (שיעור 23 מוצע)
   - הכלה באמצעות Docker
   - צינורות CI/ו-CD
   - ניטור ורישום לוגים
   - ניהול עלויות

3. **טכניקות RAG מתקדמות** (שיעור 24 מוצע)
   - חיפוש היברידי (מילות מפתח + סמנטי)
   - אסטרטגיות לדירוג מחדש
   - RAG רב-מודאלי
   - מדדי הערכה

### 3.2 שיפורים לשיעורים קיימים

| שיעור | שיפור מומלץ |
|--------|------------------------|
| 06 - יצירת טקסט | הוסיפו דוגמאות לתגובות בזרימה |
| 07 - יישומי צ'אט | הוסיפו דפוסים לזיכרון שיחה |
| 08 - יישומי חיפוש | הוסיפו השוואה בין מסדי נתונים וקטוריים |
| 09 - יצירת תמונות | הוסיפו דוגמאות לעריכת תמונות/וליצירת וריאציות |
| 11 - קריאה לפונקציות | הוסיפו קריאה מקבילית לפונקציות |
| 15 - RAG | הוסיפו השוואה בין אסטרטגיות לחלוקה למקטעים |
| 17 - סוכני AI | הוסיפו תזמור של כמה סוכנים |

---

## 4. מודרניזציה של API

### 4.1 דפוסי API שהוצאו משימוש (ההעברה הושלמה)

כל הדוגמאות ב-Python וב-TypeScript **צ'אט** הועברו מ-Chat Completions API אל **Responses API** (`client.responses.create(...)` → `response.output_text`).

| הדפוס הישן | הדפוס החדש | מצב |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (צ'אט) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | הושלם |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | הושלם |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` חבילה `client.responses.create()` → `response.output_text` | הושלם |
| `df.append()` (pandas) | `pd.concat()` | הושלם |

> **הערה:** גרסת הבטא של `azure-ai-inference` / `@azure-rest/ai-inference` ה-SDK (`client.complete()`) הוצאה משימוש ב-2026-08-26. דוגמאות Microsoft Foundry Models משתמשות כעת ב- `openai` SDK מול נקודת הקצה של Foundry `/openai/v1/` : `client.responses.create()` עבור מודלים של OpenAI כגון `gpt-5-mini`, וב- `client.chat.completions.create()` עבור מודלים שאינם של OpenAI (למשל Llama) וכן ב- `temperature` הדגמות. `AzureOpenAI()` נשאר בכוונה במקומות שבהם הוא עדיין תקף (הטמעות ויצירת תמונות).

### 4.2 תכונות API חדשות להצגה

1. **פלטים מובְנים** (OpenAI)
   - מצב JSON
   - קריאה לפונקציות עם סכמות קפדניות

2. **יכולות ראייה**
   - ניתוח תמונות באמצעות GPT-4o (vision)
   - הנחיות רב-מודאליות

3. **כלים מובנים של Responses API** (מחליף את Assistants API הישן)
   - מפרש קוד
   - חיפוש בקבצים
   - חיפוש באינטרנט וכלים מותאמים אישית

---

## 5. שיפורי תשתית

### 5.1 CI/ושיפורי CD

מומש ב- [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting ל-Python/עיצוב קוד (Ruff + Black) נאכף **על** מודול כלי העזר המתוחזק ומופעל במצב מייעץ `shared/` מודול כלי העזר ובכל שאר תוכנית הלימודים **כהמלצה בלבד** וכן הרצה מייעצת של ESLint עבור JavaScript/ו-TypeScript. קו הבסיס לדוגמה היה:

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

### 5.2 סריקות אבטחה

מומש ב- [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): ניתוח CodeQL ל-Python ול-JavaScript/ול-TypeScript (בעת דחיפה, בקשת משיכה ולפי לוח זמנים שבועי) וכן סקירת תלות בבקשות משיכה. קו הבסיס לדוגמה היה:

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

מומש ב- [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) וב- [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): המכולה כוללת כעת את ההרחבות Pylance, מעצב הקוד Black,‏ Ruff,‏ ESLint,‏ Prettier ו-Copilot, ומאפשרת עיצוב בשמירה בהתאם להגדרות Black/ו-Prettier של המאגר, ומתקינה את כלי הפיתוח (`ruff`, `black`, `mypy`, `pytest`) כך שאפשר [לשחזר את תהליך העבודה של איכות הקוד](../../../.github/workflows/code-quality.yml) באופן מקומי. תמונת הבסיס `mcr.microsoft.com/devcontainers/universal` כבר כוללת את Python ואת Node, ולכן אין צורך בתכונות נוספות. קו הבסיס לדוגמה היה:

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

### 6.2 סביבת משחק אינטראקטיבית

שקלו להוסיף:
- מחברות Jupyter עם מפתחות API שהוזנו מראש (באמצעות סביבה)
- הדגמות Gradio/ו-Streamlit ללומדים חזותיים
- חידונים אינטראקטיביים להערכת ידע

---

## 7. תמיכה בריבוי שפות

### 7.1 כיסוי השפות הנוכחי

| טכנולוגיה | שיעורים מכוסים | מצב |
|------------|-----------------|--------|
| Python | הכול | הושלם |
| TypeScript | 06-09, 11 | חלקי |
| JavaScript | 06-08, 11 | חלקי |
| .NET/C# | חלקם | חלקי |

### 7.2 תוספות מומלצות

1. **Go** - כלי AI/ולמידת מכונה נמצאים בצמיחה
2. **Rust** - יישומים קריטיים לביצועים
3. **Java/ו-Kotlin** - יישומים ארגוניים

---

## 8. אופטימיזציות ביצועים

### 8.1 אופטימיזציות ברמת הקוד

1. **דפוסי Async/ו-Await**
   - הוסיפו דוגמאות async לעיבוד באצווה
   - הציגו קריאות API מקבילות

2. **אסטרטגיות מטמון**
   - הוסיפו דוגמאות לשמירת הטמעות במטמון
   - הציגו דפוסים לשמירת תגובות במטמון

3. **אופטימיזציה של אסימונים**
   - הוסיפו דוגמאות לשימוש ב-tiktoken
   - הציגו טכניקות לדחיסת הנחיות

### 8.2 דוגמאות לאופטימיזציית עלויות

הוסיפו דוגמאות שמציגות:
- בחירת מודל בהתאם למורכבות המשימה
- הנדסת הנחיות לשימוש יעיל באסימונים
- עיבוד באצווה לפעולות בכמות גדולה

---

## 9. נגישות ובינאום

### 9.1 מצב התרגומים הנוכחי

כל התרגומים **הושלמו** ונוצרו באופן אוטומטי באמצעות [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), שיוצר ומסנכרן יותר מ-50 גרסאות שפה של תוכנית הלימודים עם המקור באנגלית. התוכן המתורגם נמצא תחת `translations/` ותמונות שעברו התאמה לשפה נמצאות תחת `translated_images/`; הרשימה המלאה של השפות הזמינות מתפרסמת בראש קובץ ה-README של המאגר.

| היבט | מצב |
|--------|--------|
| כיסוי התרגום | הושלם — יותר מ-50 שפות, כל השיעורים |
| שיטת התרגום | אוטומטית באמצעות [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| מסונכרן עם המקור באנגלית | כן — נוצר מחדש באופן אוטומטי |

### 9.2 שיפורי נגישות

1. הוסיפו טקסט חלופי לכל התמונות
2. ודאו שבדוגמאות קוד מופיע סימון תחביר מתאים
3. הוסיפו תמלולים לכל תוכן הווידאו
4. ודאו שניגודיות הצבעים עומדת בהנחיות WCAG

---

## 10. עדיפות המימוש

### שלב 1: מיידי (שבוע 1–2)
- [x] תקנו בעיות אבטחה קריטיות
- [x] הוסיפו תצורה לאיכות הקוד
- [x] צרו כלי עזר משותפים
- [x] תעדו הנחיות אבטחה

### שלב 2: טווח קצר (שבוע 3–4)
- [x] עדכנו דפוסי API שהוצאו משימוש (Chat Completions → Responses API,‏ Python + TypeScript)
- [ ] הוסיפו רמזי טיפוסים לכל קובצי Python (הושלם עבור `shared/` המודול המתוחזק; דוגמאות השיעורים נשארות פשוטות)
- [x] הוסיפו תהליכי עבודה של CI/ו-CD לאיכות הקוד
- [x] צרו תהליך עבודה לסריקות אבטחה

### שלב 3: טווח בינוני (חודשים 2–3)
- [ ] הוסיפו שיעור אבטחה חדש
- [ ] הוסיפו שיעור על פריסה בסביבת ייצור
- [x] שפרו את הגדרת DevContainer
- [ ] הוסיפו הדגמות אינטראקטיביות

### שלב 4: טווח ארוך (חודש 4 ואילך)
- [ ] הוסיפו שיעור RAG מתקדם
- [ ] הרחיבו את כיסוי השפות
- [ ] הוסיפו חבילת בדיקות מקיפה
- [ ] צרו תוכנית הסמכה

---

## סיכום

מפת דרכים זו מציגה גישה מובנית לשיפור תוכנית הלימודים Generative AI for Beginners. טיפול בסוגיות אבטחה, מודרניזציה של ממשקי API והוספת תוכן חינוכי יסייעו לקורס להכין טוב יותר את התלמידים לפיתוח יישומי AI בעולם האמיתי.

לשאלות או לתרומות, פתחו issue במאגר GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->