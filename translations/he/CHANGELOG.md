# יומן שינויים

כל השינויים המשמעותיים בתוכנית הלימודים Generative AI for Beginners מתועדים בקובץ זה.

הפורמט מבוסס על [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). מכיוון שזו
תוכנית לימודים ולא חבילת תוכנה בעלת גרסאות, הרשומות מקובצות לפי תאריך.

## [2026-12-04] — רענון פיתוח הסוכנים בשיעור 17

### שינויים

- Microsoft Agent Framework הוגדר כמסגרת העיקרית בשיעור 17, במקום המדריכים הישנים
  ל-executor ולפרויקט המחקר, והוחלף בתוכן על Foundry Models,
  מחזורי חיים של סוכנים מנוהלים, הרשאות כלים, יכולת תצפית ותהליך עבודה של סטארט-אפ בתחום החינוך.
- נוספו דוגמאות Python 3.11+ עם גרסאות מקובעות ומקבילה ב-.NET המשתמשת ב-Entra ID ובכלים מטיפוסים מוגדרים
  ובסשנים הנשמרים באופן מתמשך; עודכנו הוראות ההגדרה המשותפות והטקסט החלופי לתמונות.
- תרגומים שנוצרו ומטא-נתונים של תמונות סומנו ליצירה מחדש בתהליך העבודה;
  הקבצים המתורגמים נותרו ללא שינוי.

## [2026-11-03] — מעבר מ-Azure AI Inference SDK שיצא משימוש

### שינויים

- גרסת הבטא של `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK
  [יצאה משימוש ב-2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  דוגמאות Microsoft Foundry Models בשיעורים 04, 06, 07, 08, 11 ו-21 (`githubmodels-*` וגם
  `js-githubmodels`) משתמשות כעת ב-SDK היציב `openai` מול נקודת הקצה של Foundry `/openai/v1/` כדלקמן:
  `client.responses.create()` עבור `gpt-5-mini`, וכן `client.chat.completions.create()` עבור
  הדגמות Llama `temperature` ומודלי Llama של שיעור 21. דוגמת קריאת הכלים ב-JS בשיעור 11 משתמשת כעת בפריטי
  Responses API `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` הוא כעת כתובת ה-URL הבסיסית של משאב Foundry
  (`https://<resource-name>.services.ai.azure.com`, ללא הסיומת `/models` בסוף הכתובת); הדוגמאות מוסיפות `/openai/v1/`.
- הוסר `azure-ai-inference` מתוך `requirements.txt`, `pyproject.toml`, ומסביבת מכל הפיתוח
  והוסר `@azure-rest/ai-inference` / `@azure/core-auth` מקובץ השורש ומקובצי
  `js-githubmodels` `package.json` . גרסת המינימום של Python `openai` הועלתה ל- `>=1.66.0` (Responses API).

## [2026-07-16] — אימות תוכן ונכסי תמונות של שיעור 09

### שינויים

- **שיעור 10 (יישומי AI בפיתוח דל-קוד):** עודכנו שני קישורי Dataverse שיצאו משימוש `docs.microsoft.com/powerapps/...` אל
  הקישורים העדכניים `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (אומתו כפעילים).
- **שיעור 17 (סוכני AI):** עודכנה דוגמת מודל מיושנת (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) ושם פריסה ששימש מציין מקום בדוגמת Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **קובץ השורש `README.md`:** נוסף מזהה המעקב החסר `?WT.mc_id=academic-105485-koreyst` לקישור של
  *Microsoft for Startups* .
- **נכסי התמונות של שיעור 09** נוצרו מחדש באמצעות המודל `gpt-image` : `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, וכן
  `images/startup.png` (צמד תמונות הלפני/אחרי של דוגמת העריכה נוצר באמצעות קריאה אמיתית ל-
  `client.images.edit` עם מסכה שנוצרה).

### אימות

- נבדקו קובצי README של שיעורים 01, 03, 05, 12, 14 ו-16 — כולם עדכניים (שמות Microsoft Foundry
  והקישורים נכונים); לא נדרשו שינויים.
- בוצע אימות Markdown מלא בכל 41 קובצי Markdown במאגר (ללא תרגומים) לאיתור
  נתיבי תיעוד שהוצאו משימוש, `/en-us/` הגדרות אזור של Microsoft, שמות מוצר/מודל מיושנים, מזהי מעקב
  חסרים וקישורים יחסיים שבורים/תמונות שבורות. רק היעדר מזהה המעקב היחיד של *Microsoft for Startups* חייב טיפול;
  כל הסימונים האחרים אושרו כהתראות שווא (קישורים לתרגומים שנוצרו אוטומטית,
  מצייני מקום בהערות וכתובות URL מבניות של `/en/` צדדים שלישיים).

## [2026-07-15] — שיעור 09 (יישומי תמונות) נכתב מחדש עבור מודלי GPT Image

### שינויים

- **שיעור 09 "בניית יישומים ליצירת תמונות"** נכתב מחדש סביב משפחת המודלים העדכנית **`gpt-image`**
  של (ברירת המחדל **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` זמינים גם הם לכלל המשתמשים), במקום התוכן הישן של
  DALL·E 2/3. תיקונים עיקריים:
  - `gpt-image` המודלים מחזירים את התמונה כ- **base64 (`b64_json`)**, ולא ככתובת URL. כל הדוגמאות עודכנו לשימוש ב-
    `base64.b64decode(...)` במקום להוריד `url` באמצעות `requests`.
  - גרסת API התמונות עודכנה ל- `2025-04-01-preview`.
  - הסעיף הבדוי על "temperature" הוחלף (מודלי תמונות אינם מקבלים `temperature`) וכן תוכן
    התמונות של DALL·E 2 בלבד בנושא **וריאציות** הוחלף בסעיף **עריכת תמונות** (מסכה/השלמת תמונה) .
  - עודכנו `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, שתי
    מחברות המשימה (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), ומחברת .NET `.dib` .

### הוסרו

- נמחקו הדוגמאות המיושנות `python/aoai-app-variation.py` ו- `python/oai-app-variation.py` של
  (`images.create_variation` נתמך רק ב-DALL·E 2 ואינו נתמך על ידי `gpt-image`).
- נמחקו 4 נכסי תמונות שנותרו ללא שימוש והיו קשורים לסעיף השוואת הטמפרטורות שהוסר
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- הוסרה התלות המיותרת ב- `requests` מדוגמאות Python של השיעור ומהדרישות שלו.

### אימות

- הורץ `aoai-app.py` מקצה לקצה מול מודל `gpt-image-1.5` שנפרס ואומת שתהליך
  הפענוח של base64/השמירה מפיק קובץ PNG. המחברות אומתו כ-JSON תקין.

## [2026-07-14] — עדכון מודל ברירת המחדל והנחיות למודלי הסקה

### שינויים

- **מודל ברירת המחדל לצ'אט `gpt-4o-mini` → `gpt-5-mini`** בכל הדוגמאות הניתנות להרצה,
  התיעוד והתצורה של תוכנית הלימודים. השינוי נבע ממצב מחזור החיים של המודלים: ב-Microsoft Foundry,
  `gpt-4o-mini` (יוצא משימוש ב-2026-10-01) וכל משפחת `gpt-4.1` המודלים (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, יוצאים משימוש ב-2026-10-14) נמצאים **בתהליך הוצאה משימוש**, ואילו משפחת **GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) זמינה לכלל המשתמשים** (יוצא משימוש ב-2027-02-06). עודכנו:
  - `.env.copy`, `00-course-setup/03-providers.md` (פקודות הפריסה המומלצות ופקודות `az cognitiveservices`
    הפריסה), וקובצי README של שיעורים 04, 06, 07 ו-15.
  - דוגמאות Python בשיעור 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) וסקריפטים של שיעור 08.
  - דוגמאות TypeScript / JavaScript בשיעורים 06, 07 ו-11, ומחברות `.dib` .NET של
    שיעורים 06 ו-07.
  - מחברות המשימות בשיעורים 04, 06, 07 ו-11 (תאי קוד), וכן `shared/python/api_utils.py`
    דוגמאות במחרוזות תיעוד.
- **הנחיות לפרמטרים של מודלי הסקה (חדש).** `gpt-5-mini` הוא מודל *הסקה* ולכן הוא **אינו**
  תומך ב- `temperature`/`top_p`, ומשתמש ב- `max_completion_tokens` (השלמות צ'אט) /
  `max_output_tokens` (Responses API) במקום `max_tokens`. בהתאם לכך:
  - הוסרו `temperature`/`top_p`/`max_tokens` מדוגמאות שמשתמשות כעת כברירת מחדל ב- `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, קובץ README של RAG בשיעור 15).
  - נוספה הערה **"מודלי הסקה אינם משתמשים ב- `temperature`"** לשיעור 06, המסבירה כי
    מודלי הסקה מכוונים באמצעות **הנדסת הנחיות ובקרות הסקה** במקום
    פרמטרים של דגימה, בעוד `temperature`/`top_p` נותרים תקפים במודלים שאינם מודלי הסקה
    (GPT-4.x, Mistral, Llama, Phi, מודלים פתוחים).
- **`gpt-5-mini` אינו משמש במדריך לכוונון עדין (שיעור 18).** GPT-5 תומך רק ב-
  כוונון עדין באמצעות למידת חיזוק (RFT); מדריך הכוונון העדין המונחה בשיעור 18 (SFT) ממשיך להשתמש ב-
  `gpt-4.1-mini`, שתומך ב-SFT/DPO.
- **הדגמות הטמפרטורה משתמשות במודל Llama.** כדי להמשיך ללמד את `temperature` (שמודלי הסקה
  דוחים), נעשה שימוש במודל `Llama-3.3-70B-Instruct` דרך נקודת הקצה של Foundry Models. נוסף משתנה
  `AZURE_INFERENCE_CHAT_MODEL` חדש ל- `.env.copy`; המחברות של שיעור 04/06 `githubmodels` ו-
  דוגמת `06` `js-githubmodels` קוראות אותו (עם חזרה ל- `Llama-3.3-70B-Instruct`) ומשמרות את הדגמות
  `temperature`/`top_p`/`max_tokens` שלהן.
- **JS / דוגמאות .NET עודכנו עבור GPT-5.** הוסרו `temperature`/`top_p`/`max_tokens` מדוגמאות GPT-5
  של (`06` `recipe-app` TypeScript, `06` `.dib` .NET — שבהן הוגדל גם `MaxOutputTokenCount`
  כדי שפלט ההסקה לא ייקטע). דוגמת `06` `js-githubmodels` משתמשת כעת ב-Llama כדי לשמר את הדגמת
  הטמפרטורה שלה. ב- `.dib` מצוין כי `Azure.AI.Inference` ומודל Llama הם הדרך
  להדגים את `Temperature` ב-.NET.
- הושארו `gpt-4o-mini` / `gpt-5-mini` במקומות שבהם הם עדיין מדויקים: הפניות `tiktoken` לקידוד טוקנים
  , רשימות זמינות בקטלוג המודלים ומודלי הדיבור של שיעור 02 (`gpt-4o-transcribe`).
- הדוגמאות של שיעור 20 (Mistral) ושיעור 21 (Meta) ממשיכות להשתמש ב- `temperature`/`max_tokens` משום שהן מיועדות למודלי
  Mistral/Llama, שתומכים בפרמטרים האלה.

## [2026-07-06] — רענון ומודרניזציה של התוכן

רענון נרחב לשמירה על דיוק תוכנית הלימודים לשנת 2026: ממשקי API מודרניים, שמות מוצרים
ומודלים עדכניים, הנחיות ספקים מעודכנות וכלים חדשים לשיפור חוויית הפיתוח.

### נוספו

- **Microsoft Agent Framework** סעיף בשיעור `17-ai-agents` העוסק בסוכני צ'אט בודדים,
  כלים/קריאה לפונקציות, תצורת Azure OpenAI (Microsoft Foundry) ותזמור תהליכי עבודה
  מרובי סוכנים (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** תועד כספק הפועל ללא חיבור / על גבי המכשיר (לצד Ollama) ב-
  `00-course-setup/03-providers.md` ובשיעור `19-slm`.
- **תהליכי עבודה לאינטגרציה רציפה**:
  - `.github/workflows/code-quality.yml` — Ruff ו-Black (נאכפים על המודול המתוחזק `shared/`
    , ומספקים המלצות בשאר תוכנית הלימודים), לצד בדיקת ESLint להמלצות ומשימת pytest.
  - `.github/workflows/security.yml` — ניתוח CodeQL (Python ו-JavaScript/TypeScript) וכן
    סקירת תלויות בבקשות מיזוג.
- **חבילת בדיקות** תחת `tests/` — 41 בדיקות pytest המכסות את מודול כלי העזר המשותף.
- **מיומנות למעבר מ-Azure OpenAI ל-Responses API** תחת
  `.github/skills/azure-openai-to-responses/` ששימשה להנחיית המעבר בין ממשקי ה-API.

### שינויים

- **Chat Completions API → Responses API** בכל דוגמאות הצ'אט של Python ו-TypeScript
  (`client.responses.create(...)` → `response.output_text`), כולל שיעורים 04, 06, 07, 11,
  15 ו-18, וכן קובצי README שלהם.
- **GitHub Models → Microsoft Foundry Models** לאורך הטקסט, הקישורים והדוגמאות. GitHub Models
  יוצא משימוש בסוף יולי 2026; הדוגמאות מפנות כעת לקטלוג המודלים של Microsoft Foundry ומשתמשות ב
  ב `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` משתני הסביבה.
- **`.env.copy`, `AGENTS.md`, ותיעוד הספק** עודכן כדי לשקף את העובדה ש-Azure OpenAI הוא כעת חלק מ-
  Microsoft Foundry, וגרסת ברירת המחדל של ה-API הועלתה ל- `2024-10-21`.
- **דוגמאות TypeScript** (בשיעורים 06, 07, 08, 11) הועברו מה-SDK שהוצא משימוש `@azure/openai`
  גרסת בטא ל- `openai` חבילה (אפליקציות הצ'אט משתמשות ב-Responses API; אפליקציית החיפוש משתמשת ב-
  לקוח ה-embeddings).
- **.מחברות ‎.NET** (`dotnet/*.dib`) עברו לתקן אחיד של `Azure.AI.OpenAI` **2.1.0**: השיעורים 06 ו-07
  משתמשים ב- `ChatClient` API, שיעור 08 משתמש ב- `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), ו-
  שיעור 09 משתמש ב- `ImageClient` (`GenerateImage`) עם `gpt-image-1`, במקום ה-
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` מ- `1.0.0-beta.9`.
- **מודרניזציה של שמות מוצרים**: "Azure AI Studio" / "Azure AI Foundry" ← **Microsoft Foundry**
  (השיעורים 14, 16, 17) ו-"Bing" ← **Microsoft Copilot** (שיעור 12), כאשר הם התייחסו ל-
  מוצרים הנוכחיים.
- **DevContainer** (`.devcontainer/`) כולל כעת את Pylance, Black, Ruff, ESLint, Prettier ו-Copilot
  הרחבות, מפעיל עיצוב בעת שמירה ומתקין את `ruff`, `black`, `mypy`, ו- `pytest` כדי שניתן יהיה לשחזר את בדיקות ה-CI
  באופן מקומי.
- **יצירת תמונות** (שיעור 09) ממליץ על `gpt-image-1` עבור Azure (קטלוג Azure הפסיק לכלול את
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** עודכן כדי לשקף את העבודה שהושלמה (העברת ה-API, ה-CI,
  ה-DevContainer והבדיקות) והעובדות העדכניות (התרגומים מופקים אוטומטית באמצעות
  Azure Co-op Translator; ה-Assistants API הוחלף ב-Responses API).

### תוקן

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` מחזיר כעת מחרוזת
  ריקה עבור קלט שמכיל רק רווחים, במקום להעלות שגיאת "קצר מדי" (בהתאם למקרה
  `None` זה). התופעה אותרה ונכללה בחבילת הבדיקות החדשה.
- **דוגמאות התמונות בשיעור 09** — תוקנו בהן באגים אמיתיים: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ומשתנה שהסתיר את ה- `openai` מודול.
- **מחברת ה-RAG בשיעור 15** — תוקנה הגדרת הלקוח, הוחלף ה- `DataFrame.append`
  ב- `pd.concat`, והשימוש ב-SDK הישן חודש.
- שמות מודלים שהוצאו משימוש / והופסקה התמיכה בהם (`gpt-3.5-turbo`, `gpt-35-turbo`) הוחלפו ב- `gpt-4o-mini`
  בדוגמאות הפעילות; פלטי כוונון עדין היסטוריים בשיעור 18 נשמרו וצורפו להם הערות
  במקום לשכתב אותם.

### הוצאו משימוש / הערות

- **דוגמאות של Microsoft Foundry Models** שמשתמשות ב- `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — דוגמאות ה- `githubmodels-*` וה `js-githubmodels` ושיעורים 19, 20
  ו-21 — עדיין משתמשים ב-Model Inference API, שאינו **תומך** ב-Responses API. דוגמאות אלה
  נשארו בכוונה עם אותו SDK.
- `AzureOpenAI()` נשמר בכוונה במקומות שבהם הוא עדיין מתאים (יצירת embeddings ותמונות),
  מכיוון שתהליכי העבודה האלה אינם חלק מהעברת ה-Responses API.
- `text-embedding-ada-002` האזכורים נשמרים כאשר אינדקס embeddings שחושב מראש תלוי בהם.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->