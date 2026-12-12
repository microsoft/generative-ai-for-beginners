# בחירת ספק LLM והגדרתו 🔑

ניתן **גם** להגדיר כך שיעבדו מול פריסה אחת או יותר של מודל שפה גדול (LLM) דרך ספק שירות נתמך כמו OpenAI, Azure או Hugging Face. ספקים אלה מספקים _נקודת קצה מתארחת_ (API) שאליה ניתן לגשת באופן תכנותי באמצעות פרטי האימות המתאימים (מפתח API או אסימון). בקורס הזה נדון בספקים הבאים:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) עם מגוון מודלים, כולל סדרת GPT המרכזית.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) עבור מודלים של OpenAI, עם דגש על התאמה לארגונים
 - [מודלים של Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) עבור מודלים של OpenAI, Meta, Mistral, Cohere, Microsoft ועוד, עם אימות באמצעות Microsoft Entra ID או מפתח API של המשאב, בהתאם לתמיכה של נקודת הקצה
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) עבור מודלים בקוד פתוח ושרתי הסקה
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) או [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) אם תעדיפו להריץ מודלים באופן מקומי לגמרי במכשיר שלכם, ללא צורך במינוי ענן

**לתרגילים האלה תצטרכו להשתמש בחשבונות שלכם**. המטלות הן רשות, לכן תוכלו לבחור להגדיר אחד מהספקים, את כולם או אף אחד מהם, בהתאם לתחומי העניין שלכם. הנה כמה הנחיות להרשמה:

| הרשמה | עלות | מפתח API | סביבת ניסוי | הערות |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [תמחור](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [מבוסס פרויקט](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ללא קוד, דרך האינטרנט](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | זמינים מודלים רבים |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [תמחור](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [מדריך התחלה מהירה של SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [מדריך התחלה מהירה של Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [יש להגיש בקשת גישה מראש](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [תמחור](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [הגדרת פרויקט](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [סביבת הניסוי של Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | נדרש מינוי Azure; בדקו את המודל/החיובים על שימוש בכלי, הזכאות לתקופת ניסיון והמכסות |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [תמחור](https://huggingface.co/pricing) | [אסימוני גישה](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [ב-Hugging Chat יש מבחר מוגבל של מודלים](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | חינם (פועל במכשיר שלכם) | לא נדרש | [CLI מקומי/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | נקודת קצה תואמת OpenAI, הפועלת באופן מקומי לחלוטין |
| | | | | |

פעלו לפי ההוראות שלהלן כדי _להגדיר_ את המאגר הזה לשימוש עם ספקים שונים. במטלות שדורשות ספק מסוים יופיע אחד מהתגים האלה בשם הקובץ:

- `aoai` - נדרשים נקודת קצה ומפתח של Azure OpenAI
- `oai` - נדרשים נקודת קצה ומפתח של OpenAI
- `hf` - נדרש אסימון של Hugging Face
- `githubmodels` - קידומת של שם קובץ מדור קודם; הדוגמאות שהועברו דורשות נקודת קצה ומפתח של Microsoft Foundry Models

אפשר להגדיר ספק אחד, אף אחד או את כולם. מטלות קשורות פשוט יציגו שגיאה אם חסרים פרטי אימות.

## יצירת `.env` קובץ

נניח שכבר קראתם את ההנחיות שלמעלה, נרשמתם אצל הספק הרלוונטי וקיבלתם את פרטי האימות הנדרשים (API_KEY או אסימון). במקרה של Azure OpenAI, נניח שיש לכם גם פריסה תקפה של שירות Azure OpenAI (נקודת קצה) שבה נפרס לפחות מודל GPT אחד להשלמת צ'אט.

השלב הבא הוא להגדיר את **משתני הסביבה המקומיים** כדלקמן:

1. חפשו בתיקיית השורש `.env.copy` קובץ שאמור להכיל תוכן דומה לזה:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. העתיקו את הקובץ הזה אל `.env` באמצעות הפקודה שלהלן. הקובץ הזה _מוחרג מ-Git_, כדי לשמור על סודיות הפרטים.

   ```bash
   cp .env.copy .env
   ```

3. מלאו את הערכים (החליפו את מצייני המקום בצד ימין של `=`) כמתואר בסעיף הבא.

4. (אפשרות) אם אתם משתמשים ב-GitHub Codespaces, תוכלו לשמור משתני סביבה בתור _סודות Codespaces_ המשויכים למאגר הזה. במקרה כזה לא תצטרכו להגדיר קובץ .env מקומי. **עם זאת, שימו לב שהאפשרות הזאת פועלת רק אם אתם משתמשים ב-GitHub Codespaces.** אם אתם משתמשים ב-Docker Desktop, עדיין תצטרכו להגדיר את קובץ .env.

## מילוי `.env` הקובץ

נבחן בקצרה את שמות המשתנים כדי להבין מה הם מייצגים:

| משתנה  | תיאור  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | זהו אסימון הגישה למשתמש שהגדרתם בפרופיל שלכם |
| OPENAI_API_KEY | זהו מפתח ההרשאה לשימוש בשירות עבור נקודות קצה של OpenAI שאינן Azure |
| AZURE_OPENAI_API_KEY | זהו מפתח ההרשאה לשימוש בשירות הזה |
| AZURE_OPENAI_ENDPOINT | זוהי נקודת הקצה שנפרסה עבור משאב Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | זוהי פריסת המודל של _יצירת טקסט_ בנקודת הקצה של המודל |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | זוהי פריסת המודל של _הטמעות טקסט_ בנקודת הקצה של המודל |
| AZURE_INFERENCE_ENDPOINT | זוהי נקודת הקצה הבסיסית של משאב Microsoft Foundry שלכם (לדוגמה `https://<resource-name>.services.ai.azure.com`), המשמשת את Microsoft Foundry Models. הדוגמאות מוסיפות לה `/openai/v1/` אותו |
| AZURE_INFERENCE_CREDENTIAL | זהו מפתח ה-API של פרויקט Microsoft Foundry שלכם |
| | |

הערה: שני המשתנים האחרונים של Azure OpenAI מייצגים מודל ברירת מחדל להשלמת צ'אט (יצירת טקסט) ולחיפוש וקטורי (הטמעות) בהתאמה. ההוראות להגדרתם יופיעו במטלות הרלוונטיות.

## הגדרת Azure OpenAI: דרך הפורטל

> **הערה:** שירות Azure OpenAI הוא כעת חלק מ- [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). המשאבים והפריסות עדיין מופיעים בפורטל Azure, אך ניהול המודלים השוטף (פריסות, סביבת ניסוי וניטור) מתבצע כעת בפורטל Foundry במקום ב-Azure OpenAI Studio העצמאי הישן.

את הערכים של נקודת הקצה והמפתח של Azure OpenAI תמצאו ב- [פורטל Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) אז נתחיל שם.

1. עברו אל [פורטל Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. לחצו על האפשרות **מפתחות ונקודת קצה** בסרגל הצד (בתפריט שמשמאל).
1. לחצו על **הצגת מפתחות** — אמורים להופיע הפרטים הבאים: KEY 1, KEY 2 ונקודת קצה.
1. השתמשו בערך KEY 1 עבור AZURE_OPENAI_API_KEY
1. השתמשו בערך של נקודת הקצה עבור AZURE_OPENAI_ENDPOINT

כעת דרושות לנו נקודות הקצה של המודלים הספציפיים שפרסנו.

1. לחצו על האפשרות **פריסות מודלים** בסרגל הצד (בתפריט שמשמאל) עבור משאב Azure OpenAI.
1. בעמוד היעד, לחצו על **מעבר לפורטל Microsoft Foundry** (או **ניהול פריסות**, בהתאם לסוג המשאב שלכם)

כך תגיעו לפורטל Microsoft Foundry, שבו נמצא את שאר הערכים כמתואר בהמשך.

## הגדרת Azure OpenAI: דרך פורטל Microsoft Foundry

1. נווטו אל [פורטל Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **מהמשאב שלכם** כמתואר למעלה.
1. לחצו על הכרטיסייה **פריסות** בלשונית (שבסרגל הצד השמאלי) כדי להציג את המודלים שנפרסו כעת.
1. אם המודל הרצוי לכם לא נפרס, השתמשו באפשרות **פריסת מודל** כדי לפרוס אותו מתוך [קטלוג המודלים](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. תצטרכו מודל ל _יצירת טקסט_ — אנחנו ממליצים על: **gpt-5-mini**
1. תצטרכו מודל ל _הטמעת טקסט_ — אנחנו ממליצים על **text-embedding-3-small**

כעת עדכנו את משתני הסביבה כך שישקפו את _שם הפריסה_ שבו נעשה שימוש. בדרך כלל הוא זהה לשם המודל, אלא אם שיניתם אותו במפורש. לדוגמה, ייתכן שיופיע אצלכם:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**אל תשכחו לשמור את קובץ .env בסיום**. כעת תוכלו לצאת מהקובץ ולחזור להוראות להפעלת המחברת.

## הגדרת OpenAI: דרך הפרופיל

את מפתח ה-API של OpenAI תוכלו למצוא ב- [חשבון OpenAI שלכם](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). אם אין לכם חשבון, תוכלו להירשם וליצור מפתח API. לאחר שיהיה לכם מפתח, תוכלו להשתמש בו כדי למלא את המשתנה `OPENAI_API_KEY` בקובץ `.env` .

## הגדרת Hugging Face: דרך הפרופיל

את האסימון של Hugging Face תוכלו למצוא בפרופיל, תחת [אסימוני גישה](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). אל תפרסמו אותם ואל תשתפו אותם בפומבי. במקום זאת, צרו אסימון חדש לשימוש בפרויקט הזה והעתיקו אותו אל `.env` בקובץ, תחת המשתנה `HUGGING_FACE_API_KEY` . _הערה:_ מבחינה טכנית, זה אינו מפתח API, אך הוא משמש לאימות, ולכן נשמור על מוסכמת השמות הזאת לשם אחידות.

## הגדרת Microsoft Foundry Models: דרך הפורטל

> **הערה:** Microsoft Foundry Models מציע קטלוג מודלים ממספר ספקים. השימוש אינו בהכרח בחינם: בדקו את חיובי המינוי, תמחור המודלים והמכסות. דוגמאות הקורס הקיימות משתמשות ב-SDK התקני של OpenAI דרך נקודת הקצה של המשאב `/openai/v1/` .

1. עברו אל [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) וצורו (או פתחו) פרויקט Foundry.
1. עיינו ב [קטלוג המודלים](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ופרשו מודל, למשל `gpt-5-mini`.
1. בדף **סקירה כללית** של הפרויקט, העתיקו את **נקודת הקצה** ואת **מפתח ה-API**.
1. השתמשו בערך המפתח עבור `AZURE_INFERENCE_CREDENTIAL` ובכתובת הבסיס של המשאב עבור `AZURE_INFERENCE_ENDPOINT` בקובץ `.env` שלכם — רק `https://<resource-name>.services.ai.azure.com`, ללא סיומת כלשהי `/models` או `/api/projects/...` . הדוגמאות מוסיפות לה `/openai/v1/` ומשתמשות ב-SDK של `openai` , כך שאותה נקודת קצה מתאימה למודלים של OpenAI (למשל `gpt-5-mini`) ולמודלים אחרים מהקטלוג (למשל `Llama-3.3-70B-Instruct`).

### שיעור 17: הגדרת סוכן ללא מפתח

[שיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) משתמש ב **נקודת הקצה של הפרויקט
ולא בכתובת הבסיס של המשאב שהוזכרה לעיל. נדרשת גרסת Python 3.12 ומעלה**, או SDK של .NET 8 (או ה-SDK של .NET 8
SDK), פריסת מודל וזהות Entra עם תפקיד **Foundry User** תפקיד
(שנקרא בעבר **Azure AI User**) בהיקף המתאים. יצירת פריסת משאב
היקף מתאים. יצירת פריסת משאב/דורשת הרשאות נוספות.
פעלו לפי מדריך ההתחלה המהירה של [משאב Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

הריצו `az login`, בחרו את המינוי שלכם והעתיקו את
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) של שיעור 17 אל `.env` בספריית השיעור:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

התקינו את התלויות המקובעות של השיעור במקום להוסיף את Agent Framework לסביבת הקורס כולה. הדוגמאות משתמשות ב
ב-Python וב `AzureCliCredential` ב-.NET. עבור יישומים שנפרסו, הגדירו במפורש זהות מנוהלת. אין צורך במפתח API של מודל או בפרטי GitHub.
`DefaultAzureCredential` באופן מפורש זהות מנוהלת. אין צורך במפתח API של מודל או בפרטי GitHub.
אין צורך במפתח API של מודל או בפרטי GitHub.

## לא מקוון / ספקים מקומיים

אם תעדיפו לא להשתמש כלל במינוי ענן, תוכלו להריץ מודלים פתוחים תואמים ישירות במכשיר שלכם:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — סביבת הריצה המקומית של Microsoft. היא בוחרת אוטומטית את ספק ההרצה המתאים ביותר (NPU, GPU או CPU) ומספקת נקודת קצה תואמת OpenAI, כך שתוכלו לעשות שימוש חוזר ברוב קוד הדוגמאות בקורס הזה, עם שינויים מזעריים. היעזרו בתיעוד של [Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) כדי להתחיל, או התקינו באמצעות `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — חלופה פופולרית להרצת מודלים פתוחים כמו Llama, Phi, Mistral ו-Gemma באופן מקומי.

עיינו ב [שיעור 19: בנייה באמצעות SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) לקבלת דוגמאות מעשיות לשימוש בשתי האפשרויות.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->