# בחירה והגדרה של ספק LLM 🔑

ניתן **גם** להגדיר את המטלות כך שיעבדו מול פריסה אחת או יותר של מודל שפה גדול (LLM) באמצעות ספק שירות נתמך כגון OpenAI, Azure או Hugging Face. ספקים אלה מספקים _נקודת קצה מתארחת_ (API) שניתן לגשת אליה באופן תכנותי באמצעות פרטי האימות המתאימים (מפתח API או אסימון). בקורס זה נדון בספקים הבאים:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) עם מגוון מודלים, כולל סדרת GPT המרכזית.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) למודלים של OpenAI, תוך התמקדות בהתאמה לארגונים
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) למודלים של OpenAI, Meta, Mistral, Cohere, Microsoft ואחרים, עם אימות באמצעות Microsoft Entra ID או מפתח API של המשאב, בהתאם לתמיכת נקודת הקצה
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) למודלים בקוד פתוח ולשרת הסקה
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) או [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) אם אתם מעדיפים להריץ מודלים ללא חיבור לרשת, ישירות במכשיר שלכם וללא צורך במנוי ענן

**לצורך התרגילים האלה תצטרכו להשתמש בחשבונות שלכם**. המטלות הן רשות, ולכן תוכלו לבחור להגדיר ספק אחד, את כולם או אף אחד מהם, בהתאם לתחומי העניין שלכם. הנחיות להרשמה:

| הרשמה | עלות | מפתח API | סביבת התנסות | הערות |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [תמחור](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [מבוסס פרויקט](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ללא קוד, באינטרנט](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | זמינים מודלים רבים |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [תמחור](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [מדריך התחלה מהירה ל-SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [מדריך התחלה מהירה ל-Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [יש להגיש בקשה לגישה מראש](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [תמחור](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [הגדרת פרויקט](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [סביבת ההתנסות של Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | נדרש מנוי Azure; בדקו את חיובי המודל/והכלים, את הזכאות לתקופת ניסיון ואת המכסות |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [תמחור](https://huggingface.co/pricing) | [אסימוני גישה](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [מבחר המודלים ב-Hugging Chat מוגבל](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | בחינם (פועל במכשיר שלכם) | לא נדרש | [CLI מקומי/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | ללא חיבור לרשת, נקודת קצה תואמת OpenAI |
| | | | | |

פעלו לפי ההנחיות שלהלן כדי _להגדיר_ את המאגר הזה לשימוש עם ספקים שונים. מטלות שדורשות ספק מסוים יכילו אחת מהתגיות האלה בשם הקובץ שלהן:

- `aoai` - דורש נקודת קצה ומפתח של Azure OpenAI
- `oai` - דורש נקודת קצה ומפתח של OpenAI
- `hf` - דורש אסימון של Hugging Face
- `githubmodels` - קידומת ישנה של שם קובץ; דוגמאות אלה, שהועברו, דורשות נקודת קצה ומפתח של Microsoft Foundry Models

ניתן להגדיר ספק אחד, אף ספק או את כל הספקים. המטלות הקשורות פשוט יחזירו שגיאה אם פרטי האימות חסרים.

## יצירת קובץ `.env` הקובץ

אנו מניחים שכבר קראתם את ההנחיות לעיל, נרשמתם אצל הספק הרלוונטי והשגתם את פרטי האימות הנדרשים (API_KEY או אסימון). במקרה של Azure OpenAI, אנו מניחים שיש לכם גם פריסה תקפה של שירות Azure OpenAI (נקודת קצה) עם מודל GPT אחד לפחות שנפרס להשלמת שיחות.

השלב הבא הוא להגדיר את **משתני הסביבה המקומיים** שלכם באופן הבא:

1. חפשו בתיקיית השורש קובץ `.env.copy` שתוכנו אמור להיראות כך:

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

2. העתיקו את הקובץ אל `.env` באמצעות הפקודה שלהלן. הקובץ הזה _מוחרג באמצעות gitignore_, וכך סודות נשארים מוגנים.

   ```bash
   cp .env.copy .env
   ```

3. מלאו את הערכים (החליפו את מצייני המקום בצד ימין של `=`) כמתואר בסעיף הבא.

4. (אפשרות) אם אתם משתמשים ב-GitHub Codespaces, תוכלו לשמור משתני סביבה בתור _סודות Codespaces_ המשויכים למאגר הזה. במקרה כזה לא תצטרכו להגדיר קובץ .env מקומי. **עם זאת, שימו לב שאפשרות זו פועלת רק אם אתם משתמשים ב-GitHub Codespaces.** אם אתם משתמשים ב-Docker Desktop במקום זאת, עדיין תצטרכו להגדיר את הקובץ .env.

## מילוי קובץ `.env` הקובץ

נעבור בקצרה על שמות המשתנים כדי להבין מה הם מייצגים:

| משתנה  | תיאור  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | זהו אסימון הגישה למשתמש שהגדרתם בפרופיל שלכם |
| OPENAI_API_KEY | זהו מפתח ההרשאה לשימוש בשירות עבור נקודות קצה של OpenAI שאינן ב-Azure |
| AZURE_OPENAI_API_KEY | זהו מפתח ההרשאה לשימוש בשירות הזה |
| AZURE_OPENAI_ENDPOINT | זוהי נקודת הקצה שנפרסה עבור משאב Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | זוהי נקודת הקצה של פריסת המודל ל _יצירת טקסט_ המשמשת לפריסת המודל |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | זוהי נקודת הקצה של פריסת המודל ל _הטמעות טקסט_ המשמשת לפריסת המודל |
| AZURE_INFERENCE_ENDPOINT | זוהי נקודת הקצה הבסיסית של משאב Microsoft Foundry שלכם (לדוגמה `https://<resource-name>.services.ai.azure.com`), המשמשת ל-Microsoft Foundry Models. הדוגמאות מוסיפות `/openai/v1/` אליה |
| AZURE_INFERENCE_CREDENTIAL | זהו מפתח ה-API של פרויקט Microsoft Foundry שלכם |
| | |

הערה: שני משתני Azure OpenAI האחרונים מייצגים מודל ברירת מחדל להשלמת שיחות (יצירת טקסט) ולחיפוש וקטורי (הטמעות) בהתאמה. הוראות להגדרתם יופיעו במטלות הרלוונטיות.

## הגדרת Azure OpenAI: מהפורטל

> **הערה:** שירות Azure OpenAI הוא כעת חלק מ- [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). המשאבים והפריסות עדיין מופיעים ב-Azure Portal, אך הניהול השוטף של המודלים (פריסות, סביבת התנסות וניטור) מתבצע כעת בפורטל Foundry במקום ב-"Azure OpenAI Studio" העצמאי הישן.

את ערכי נקודת הקצה והמפתח של Azure OpenAI ניתן למצוא ב- [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) ולכן נתחיל שם.

1. עברו אל [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. לחצו על האפשרות **Keys and Endpoint** בסרגל הצד (התפריט משמאל).
1. לחצו על **Show Keys** - אמורים להופיע הערכים הבאים: KEY 1, KEY 2 ו-Endpoint.
1. השתמשו בערך KEY 1 עבור AZURE_OPENAI_API_KEY
1. השתמשו בערך Endpoint עבור AZURE_OPENAI_ENDPOINT

כעת נצטרך את נקודות הקצה של המודלים הספציפיים שפרסנו.

1. לחצו על האפשרות **Model deployments** בסרגל הצד (התפריט השמאלי) של משאב Azure OpenAI.
1. בדף היעד, לחצו על **Go to Microsoft Foundry portal** (או **Manage Deployments**, בהתאם לסוג המשאב שלכם)

פעולה זו תעביר אתכם לפורטל Microsoft Foundry, שבו נמצא את שאר הערכים כמתואר להלן.

## הגדרת Azure OpenAI: מפורטל Microsoft Foundry

1. עברו אל [פורטל Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **מתוך המשאב שלכם** כמתואר לעיל.
1. לחצו על הכרטיסייה **Deployments** הנמצאת (בסרגל הצד השמאלי) כדי להציג את המודלים הפרוסים כעת.
1. אם המודל הרצוי אינו פרוס, השתמשו ב- **Deploy model** כדי לפרוס אותו מתוך [קטלוג המודלים](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. תצטרכו מודל _ליצירת טקסט_ - אנו ממליצים על: **gpt-5-mini**
1. תצטרכו מודל _להטמעת טקסט_ - אנו ממליצים על **text-embedding-3-small**

כעת עדכנו את משתני הסביבה כך שישקפו את _שם הפריסה_ שבו השתמשתם. בדרך כלל הוא יהיה זהה לשם המודל, אלא אם שיניתם אותו במפורש. לדוגמה, ייתכן שיהיה לכם:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**אל תשכחו לשמור את הקובץ .env בסיום**. כעת תוכלו לצאת מהקובץ ולחזור להוראות להרצת המחברת.

## הגדרת OpenAI: מהפרופיל

את מפתח ה-API של OpenAI תוכלו למצוא ב- [חשבון OpenAI שלכם](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). אם אין לכם חשבון, תוכלו להירשם וליצור מפתח API. לאחר השגת המפתח תוכלו להשתמש בו כדי למלא את המשתנה `OPENAI_API_KEY` בקובץ `.env` הרלוונטי.

## הגדרת Hugging Face: מהפרופיל

את האסימון של Hugging Face תוכלו למצוא בפרופיל שלכם תחת [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). אל תפרסמו ואל תשתפו אותו בפומבי. במקום זאת, צרו אסימון חדש לשימוש בפרויקט הזה והעתיקו אותו לקובץ `.env` תחת המשתנה `HUGGING_FACE_API_KEY` המתאים. _הערה::_ מבחינה טכנית זה אינו מפתח API, אך הוא משמש לאימות, ולכן אנו שומרים על אותה מוסכמת שמות לשם עקביות.

## הגדרת Microsoft Foundry Models: מהפורטל

> **הערה:** Microsoft Foundry Models מציע קטלוג מודלים ממגוון ספקים. השימוש אינו בהכרח חינמי: בדקו את חיוב המנוי, מחירי המודלים והמכסות. דוגמאות הקורס הקיימות משתמשות ב-SDK הסטנדרטי של OpenAI דרך נקודת הקצה `/openai/v1/` של המשאב.

1. עברו אל [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) וצרו (או פתחו) פרויקט Foundry.
1. עיינו ב [קטלוג המודלים](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ופרסו מודל, לדוגמה `gpt-5-mini`.
1. בדף **Overview** של הפרויקט, העתיקו את **נקודת הקצה** ואת **מפתח ה-API**.
1. השתמשו בערך המפתח עבור `AZURE_INFERENCE_CREDENTIAL` ובכתובת הבסיס של המשאב עבור `AZURE_INFERENCE_ENDPOINT` בקובץ `.env` שלכם - רק `https://<resource-name>.services.ai.azure.com`, ללא סיומת `/models` או `/api/projects/...` כלשהי. הדוגמאות מוסיפות `/openai/v1/` אליה ומשתמשות ב-SDK `openai` ולכן אותה נקודת קצה פועלת עם מודלים של OpenAI (לדוגמה `gpt-5-mini`) ועם מודלים אחרים מהקטלוג (לדוגמה `Llama-3.3-70B-Instruct`).

### שיעור 17: הגדרת סוכן ללא מפתח

[שיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) משתמש בנקודת הקצה מסוג **פרויקט
ולא בנקודת קצה אחרת**, ולא בכתובת הבסיס של המשאב המופיעה לעיל. הוא דורש Python 3.11+ (או את SDK של .NET 8
המתאים), פריסת מודל וזהות Entra עם התפקיד **Foundry User** בתחום ההרשאה
(בעבר **Azure AI User**) המתאים.
יצירת משאב/או פריסה דורשת הרשאות נוספות.
פעלו לפי [מדריך ההתחלה המהירה למשאב Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

הריצו את `az login`, בחרו את המנוי שלכם, ואז העתיקו את קובץ שיעור 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) אל `.env` בתיקיית השיעור:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

התקינו את הדרישות המקובעות של השיעור במקום להוסיף את Agent Framework ל
סביבה הכלל-קורסית. הדוגמאות משתמשות ב- `AzureCliCredential` ב-Python וב-
`DefaultAzureCredential` ב-.NET. עבור יישומים פרוסים, הגדירו זהות מנוהלת
במפורש. אין צורך במפתח API של מודל או בפרטי אימות של GitHub.

## ללא חיבור לרשת / ספקים מקומיים

אם אתם מעדיפים לא להשתמש כלל במנוי ענן, תוכלו להריץ מודלים פתוחים תואמים ישירות במכשיר שלכם:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - סביבת הריצה של Microsoft למכשירים מקומיים. היא בוחרת אוטומטית את ספק הביצוע המתאים ביותר (NPU, GPU או CPU) וחושפת נקודת קצה תואמת OpenAI, כך שתוכלו להשתמש שוב ברוב הקוד לדוגמה בקורס הזה עם שינויים מזעריים. עיינו ב [תיעוד של Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) כדי להתחיל, או התקינו באמצעות `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - חלופה פופולרית להרצה מקומית של מודלים פתוחים כגון Llama, Phi, Mistral ו-Gemma.

עיינו ב [שיעור 19: בנייה באמצעות SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) לדוגמאות מעשיות המשתמשות בשתי האפשרויות.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->