# יומן שינויים

כל השינויים הבולטים בתוכנית הלימודים Generative AI for Beginners מתועדים בקובץ זה.

הפורמט מבוסס על [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). מכיוון שזו
תוכנית לימודים ולא חבילת תוכנה עם גרסאות, הרשומות מקובצות לפי תאריך.

## [2026-12-04] — רענון פיתוח סוכנים בשיעור 17

### שינויים

- הפכנו את Microsoft Agent Framework למסגרת העבודה העיקרית בשיעור 17, במקום
  מדריכים ישנים על executor ועל פרויקט מחקר, עם Foundry Models, מחזורי חיים של
  סוכנים מנוהלים, הרשאות לכלים, יכולת תצפית ותהליך עבודה של סטארט-אפ בתחום החינוך.
- הוספנו דוגמאות מקובעות ל-Python 3.11+ ומקבילה ל-.NET המשתמשות ב-Entra ID, בכלים מטיפוסים מוגדרים
  ובהפעלות שנשמרות; עדכנו את הנחיות ההגדרה המשותפות ואת הטקסט החלופי של התמונות.
- סימנו תרגומים שנוצרו אוטומטית ואת המטא-נתונים של התמונות לצורך יצירה מחדש בתהליך העבודה;
  קובצי התרגום נותרו ללא שינוי.

## [2026-11-03] — מעבר משימוש ב-Azure AI Inference SDK שהוצא משימוש

### שינויים

- גרסת הבטא של `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) ה-SDK הוצאה משימוש ב-
  [הוצאה משימוש ב-2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  דוגמאות Microsoft Foundry Models בשיעורים 04, 06, 07, 08, 11 ו-21 (`githubmodels-*` וכן
  `js-githubmodels`) משתמשות כעת בגרסה היציבה של `openai` ה-SDK מול נקודת הקצה של Foundry `/openai/v1/` :
  `client.responses.create()` עבור `gpt-5-mini`, וכן `client.chat.completions.create()` עבור
  Llama `temperature` ההדגמות ודגמי Llama של שיעור 21. דוגמת קריאה לכלים ב-JS בשיעור 11 משתמשת כעת ב-
  Responses API `function_call` / `function_call_output` פריטים.
- `AZURE_INFERENCE_ENDPOINT` היא כעת כתובת ה-URL הבסיסית של משאב Foundry
  (`https://<resource-name>.services.ai.azure.com`, ללא `/models` סיומת); הדוגמאות מוסיפות `/openai/v1/`.
- הסרנו את `azure-ai-inference` מ- `requirements.txt`, `pyproject.toml`, ואת קונטיינר הפיתוח מ-
  הסביבה, ואת `@azure-rest/ai-inference` / `@azure/core-auth` מהקבצים בשורש ומ-
  `js-githubmodels` `package.json` העלינו את רף גרסת Python ל- `openai` ל- `>=1.66.0` (Responses API).

## [2026-07-16] — אימות תוכן ונכסי תמונה לשיעור 09

### שינויים

- **שיעור 10 (אפליקציות AI ללא קוד):** עודכנו שני קישורים שהוצאו משימוש ל- `docs.microsoft.com/powerapps/...` Dataverse
  לקישורים העדכניים והמאומתים של `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (הפעילים).
- **שיעור 17 (סוכני AI):** המודרניזציה של דוגמת מודל מיושנת (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) ושם פריסה זמני בדוגמת Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **בשורש `README.md`:** הוספנו את מזהה המעקב החסר לקישור של `?WT.mc_id=academic-105485-koreyst` מעקב
  *Microsoft for Startups* .
- **נכסי התמונה של שיעור 09** נוצרו מחדש באמצעות ה- `gpt-image` מודל: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, וכן
  `images/startup.png` (דוגמת העריכה, זוג התמונות של לפני/ואחרי נוצר באמצעות קריאה אמיתית ל-
  `client.images.edit` עם מסכה שנוצרה).

### אומת

- בדקנו את קובצי ה-README של השיעורים 01, 03, 05, 12, 14 ו-16 — כולם מעודכנים (לשמות ולקישורים הנכונים של Microsoft Foundry
  ולקישורים); לא נדרשו שינויים.
- הרצנו אימות Markdown מלא בכל 41 קובצי ה-Markdown שבמאגר (למעט תרגומים) לאיתור
  נתיבי תיעוד שהוצאו משימוש, `/en-us/` אזורים של Microsoft, שמות מוצרים ומודלים מיושנים,/מזהי מעקב חסרים
  וקישורים יחסיים שבורים/לתמונות. רק הפער היחיד במזהה המעקב של *Microsoft for Startups* דרש טיפול; כל שאר ההתראות אושרו כחיוביות שגויות
  — כל היתר היו חיוביים שגויים מאומתים (קישורי תרגום שנוצרו אוטומטית,
  מצייני מקום שהושבתו כהערות, וכתובות URL מבניות של צד שלישי `/en/` מבניות).

## [2026-07-15] — שיעור 09 (אפליקציות תמונה) כתיבה מחדש עבור מודלי GPT Image

### שינויים

- **כתבנו מחדש את שיעור 09, "בניית אפליקציות ליצירת תמונות"** סביב משפחת המודלים העדכנית **`gpt-image`**
  משפחת המודלים (ברירת המחדל **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` זמינה גם באופן כללי), והחלפנו את התוכן הישן על
  DALL·E 2/ו-3. התיקונים העיקריים:
  - `gpt-image` המודלים מחזירים את התמונה בתור **base64 (`b64_json`)**, ולא כתובת URL. עדכנו את כל הדוגמאות כך שישתמשו ב-
    `base64.b64decode(...)` במקום להוריד `url` עם `requests`.
  - העלינו את גרסת ה-API של התמונות ל- `2025-04-01-preview`.
  - החלפנו את הקטע המומצא על "temperature" (מודלי תמונות לא מקבלים `temperature`) ואת תוכן התמונות הייחודי ל-
    DALL·E-2: תמונות **וריאציות** בקטע בנושא **עריכת תמונות** (מסכה/השלמת אזורים בתמונה) .
  - עדכנו את `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, את שתי מחברות התרגילים
    מחברות המטלות (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)ואת מחברת .NET `.dib` .

### הסרנו

- מחקנו את `python/aoai-app-variation.py` ואת `python/oai-app-variation.py` הדוגמאות
  (`images.create_variation` הן ייחודיות ל-DALL·E-2 ואינן נתמכות על ידי `gpt-image`).
- מחקנו 4 נכסי תמונה יתומים שהיו קשורים לקטע שהוסר על השוואת temperature
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- הסרנו את התלות המיותרת ב- `requests` מדוגמאות ה-Python של השיעור ומקובץ requirements.

### אומת

- הרצנו `aoai-app.py` מקצה לקצה מול מודל שנפרס ואישרנו שזרימת הפענוח של base64 `gpt-image-1.5` פענוח ה-
  שמירה/יוצרת קובץ PNG. אושר שהמחברות הן JSON תקין.

## [2026-07-14] — עדכון מודל ברירת המחדל והנחיות למודלי חשיבה

### שינויים

- **מודל הצ'אט המוגדר כברירת מחדל `gpt-4o-mini` → `gpt-5-mini`** בדוגמאות ההפעלה של תוכנית הלימודים,
  בתיעוד ובהגדרות. הסיבה לכך היא מצב מחזור החיים של המודלים: ב-Microsoft Foundry,
  `gpt-4o-mini` (יוצא משימוש ב-2026-10-01) וכל משפחת ה- `gpt-4.1` משפחה (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`יוצאת משימוש ב-2026-10-14) הם **בתהליך הוצאה משימוש**, בעוד ש- **משפחת GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) זמינה באופן כללי** (יוצאת משימוש ב-2027-02-06). עודכנו:
  - `.env.copy`, `00-course-setup/03-providers.md` (הפריסה המומלצת ופקודות `az cognitiveservices`
    הפריסה), וכן קובצי ה-README של השיעורים 04, 06, 07 ו-15.
  - דוגמאות Python בשיעור 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) וסקריפטים בשיעור 08.
  - TypeScript / דוגמאות JavaScript בשיעורים 06, 07 ו-11, ומחברות `.dib` .NET עבור
    השיעורים 06 ו-07.
  - מחברות המטלות בשיעורים 04, 06, 07 ו-11 (תאי קוד), וכן `shared/python/api_utils.py`
    דוגמאות במחרוזות תיעוד.
- **הנחיות לפרמטרים של מודלי חשיבה (חדש).** `gpt-5-mini` הוא מודל *חשיבה* : הוא אינו **תומך**
  ב- `temperature`/`top_p`, ומשתמש ב- `max_completion_tokens` (השלמות צ'אט) /
  `max_output_tokens` (Responses API) במקום ב- `max_tokens`. בהתאם לכך:
  - הסרנו את `temperature`/`top_p`/`max_tokens` מהדוגמאות שמשתמשות כעת כברירת מחדל ב- `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, ומקובץ ה-README של RAG בשיעור 15).
  - הוספנו הערה בנושא **"מודלי חשיבה אינם משתמשים ב- `temperature`"** לשיעור 06, המסבירה כי
    מודלי חשיבה מונחים באמצעות **הנדסת פרומפטים ובקרות חשיבה** ולא באמצעות
    פרמטרי דגימה, בעוד ש- `temperature`/`top_p` עדיין תקפים במודלים שאינם מודלי חשיבה
    (GPT-4.x, Mistral, Llama, Phi ומודלים פתוחים).
- **`gpt-5-mini` אינו משמש במדריך לכוונון עדין (שיעור 18).** GPT-5 תומך רק בכוונון עדין באמצעות
  למידת חיזוק (RFT); מדריך הכוונון העדין המפוקח של שיעור 18 (SFT) משאיר את
  `gpt-4.1-mini`, שתומך ב-SFT/DPO.
- **הדגמות Temperature משתמשות במודל Llama.** כדי להמשיך ללמד `temperature` (אילו מודלי חשיבה
  דוחים), נעשה שימוש במודל `Llama-3.3-70B-Instruct` דרך נקודת הקצה של Foundry Models. הוספנו משתנה חדש של
  `AZURE_INFERENCE_CHAT_MODEL` ל- `.env.copy`; המחברות של שיעור 04 ו-/06 `githubmodels` דוגמאות
  ה- `06` `js-githubmodels` קוראת אותו (עם חזרה ל- `Llama-3.3-70B-Instruct`) ושומרות על הדגמות ה-
  `temperature`/`top_p`/`max_tokens` .
- **JS / דוגמאות .NET עודכנו ל-GPT-5.** הסרנו את `temperature`/`top_p`/`max_tokens` מדוגמאות GPT-5
  דוגמאות (`06` `recipe-app` TypeScript, `06` `.dib` .NET — דבר שמעלה גם את `MaxOutputTokenCount`
  כדי שפלט החשיבה לא ייקטע). דוגמת ה- `06` `js-githubmodels` משתמשת כעת ב-Llama כדי לשמור על הדגמת ה-
  temperature. ה- `.dib` מציין כי `Azure.AI.Inference` + מודל Llama הם הדרך להציג
  הדגמה של `Temperature` ב-.NET.
- השארנו `gpt-4o-mini` / `gpt-5-mini` במקומם, במקומות שבהם הם עדיין מדויקים: `tiktoken` הפניות לקידוד אסימונים
  רשימות הזמינות בקטלוג המודלים ומודלי הדיבור בשיעור 02 (`gpt-4o-transcribe`).
- שיעור 20 בנושא (Mistral) ושיעור 21 בנושא (Meta) משאירים את `temperature`/`max_tokens` מכיוון שהם מיועדים ל-
  מודלי Mistral/ו-Llama, התומכים בפרמטרים האלה.

## [2026-07-06] — רענון ועדכון תוכן

רענון מקיף כדי להבטיח שתוכנית הלימודים תהיה מדויקת לשנת 2026: ממשקי API מודרניים, שמות עדכניים של מוצרים ו-
מודלים, הנחיות מעודכנות לספקים וכלים חדשים לשיפור חוויית המפתחים.

### נוסף

- **Microsoft Agent Framework** קטע בשיעור `17-ai-agents` העוסק בסוכני צ'אט יחידים,
  כלים/קריאה לפונקציות, Azure OpenAI (Microsoft Foundry) הגדרות ותזמור של תהליכי עבודה מרובי סוכנים
  תזמור תהליכי עבודה (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** תועד כספק שפועל במצב לא מקוון / ובמכשיר המקומי (לצד Ollama) ב-
  `00-course-setup/03-providers.md` ובשיעור `19-slm`.
- **תהליכי אינטגרציה רציפה**:
  - `.github/workflows/code-quality.yml` — Ruff ו-Black (הוחלו על `shared/`
    המודול המתוחזק, כהמלצה בשאר תוכנית הלימודים), בדיקת ESLint מומלצת ומשימת pytest.
  - `.github/workflows/security.yml` — ניתוח CodeQL (Python ו-JavaScript/TypeScript) ו-
    סקירת תלויות בבקשות משיכה.
- **חבילת בדיקות** תחת `tests/` — 41 בדיקות pytest המכסות את מודול כלי העזר המשותף.
- **מיומנות להעברה של Azure OpenAI ל-Responses API** תחת
  `.github/skills/azure-openai-to-responses/` שימשה להנחיית העברת ה-API.

### שינויים

- **העברה מ-Chat Completions API ל-Responses API** בכל דוגמאות הצ'אט ב-Python וב-TypeScript
  (`client.responses.create(...)` → `response.output_text`), לרבות בשיעורים 04, 06, 07, 11,
  15 ו-18, וכן בקובצי ה-README שלהם.
- **GitHub Models → Microsoft Foundry Models** לאורך הטקסט, בקישורים ובדוגמאות. GitHub Models
  יפרוש בסוף יולי 2026; הדוגמאות מצביעות כעת על קטלוג המודלים של Microsoft Foundry ומשתמשות ב
  ב `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` משתני הסביבה.
- **`.env.copy`, `AGENTS.md`, ומסמכי הספק** עודכנו כדי לשקף ש-Azure OpenAI הוא כעת חלק מ
  Microsoft Foundry, וגרסת ה-API המוגדרת כברירת מחדל הועלתה ל- `2024-10-21`.
- **דוגמאות TypeScript** (שיעורים 06, 07, 08, 11) הועברו מה-SDK המיושן `@azure/openai`
  אל ה `openai` חבילה (אפליקציות הצ'אט משתמשות ב-Responses API; אפליקציית החיפוש משתמשת ב
  לקוח embeddings).
- **.מחברות NET.** (`dotnet/*.dib`) תוקננו ל `Azure.AI.OpenAI` **2.1.0**: שיעורים 06 ו-07
  משתמשים ב `ChatClient` API, שיעור 08 משתמש ב `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), ו
  שיעור 09 משתמש ב `ImageClient` (`GenerateImage`) עם `gpt-image-1`, במקום ה-
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` מ- `1.0.0-beta.9`.
- **מודרניזציה של שמות המוצרים**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (שיעורים 14, 16, 17) ו-"Bing" → **Microsoft Copilot** (שיעור 12), במקומות שבהם אלה התייחסו ל
  מוצרים הנוכחיים.
- **DevContainer** (`.devcontainer/`) כולל כעת את Pylance, Black, Ruff, ESLint, Prettier ו-Copilot
  הרחבות, מפעיל עיצוב בעת שמירה ומתקין את `ruff`, `black`, `mypy`, ו `pytest` כך שבדיקות ה-CI
  ניתנות לשחזור מקומי.
- **יצירת תמונות** (שיעור 09) ממליץ על `gpt-image-1` עבור Azure (הקטלוג של Azure הסיר את
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** עודכן כדי לשקף עבודה שהושלמה (העברת ה-API, CI,
  DevContainer, בדיקות) ועובדות עדכניות (התרגומים מופקים אוטומטית באמצעות
  Azure Co-op Translator; Assistants API הוחלף ב-Responses API).

### תיקונים

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` מחזירה כעת
  מחרוזת ריקה עבור קלט שמכיל רק רווחים, במקום להעלות שגיאת "קצר מדי" (בהתאם ל
  `None` מקרה). אותר ונכלל בחבילת הבדיקות החדשה.
- **דוגמאות התמונות של שיעור 09** — תוקנו באגים אמיתיים: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ומשתנה שהסתיר את `openai` המודול.
- **מחברת RAG של שיעור 15** — תוקנה הגדרת הלקוח, הוחלף ה- `DataFrame.append`
  ב- `pd.concat`, והשימוש ב-SDK הישן עבר מודרניזציה.
- שהוצאו משימוש / שמות מודלים שפרשו (`gpt-3.5-turbo`, `gpt-35-turbo`) הוחלפו ב- `gpt-4o-mini`
  בדוגמאות הפעילות; פלטי fine-tuning היסטוריים בשיעור 18 נשמרו ותויגו
  במקום שייכתבו מחדש.

### מיושנות / הערות

- **דוגמאות Microsoft Foundry Models** שמשתמשות ב- `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — ה `githubmodels-*` ו `js-githubmodels` הדוגמאות והשיעורים 19, 20,
  ו-21 — נשארים ב-Model Inference API, שאינו **תומך** ב-Responses API. אלה
  נשארו בכוונה עם אותו SDK.
- `AzureOpenAI()` נשמר בכוונה במקום שבו הוא עדיין מתאים (embeddings ויצירת תמונות),
  מכיוון שתהליכי העבודה האלה אינם חלק מההעברה ל-Responses API.
- `text-embedding-ada-002` הפניות נשמרות כאשר אינדקס embeddings שחושב מראש תלוי בהן.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->