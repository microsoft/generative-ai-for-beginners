# בחירה והגדרה של ספק LLM 🔑

מטלות **עשויות** להיות מוגדרות גם לעבודה מול פריסה אחת או יותר של מודל שפה גדול (LLM) באמצעות ספק שירות נתמך כמו OpenAI, Azure או Hugging Face. ספקים אלה מספקים _נקודת קצה מתארחת_ (API) שאפשר לגשת אליה באופן תכנותי באמצעות פרטי הכניסה המתאימים (מפתח API או אסימון). בקורס זה נדון בספקים הבאים:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) עם מגוון מודלים, כולל סדרת GPT המרכזית.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) עבור מודלים של OpenAI, בדגש על מוכנות ארגונית
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) עבור מודלים של OpenAI, Meta, Mistral, Cohere, Microsoft ועוד, עם אימות באמצעות Microsoft Entra ID או מפתח API של משאב, בהתאם לתמיכת נקודת הקצה
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) עבור מודלים בקוד פתוח ושרתי הסקה
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) או [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) להסקה במכשיר לאחר ההורדות הראשוניות, בכפוף לבדיקות נפרדות של תמיכת סביבת/המודל

**לתרגילים אלה תצטרכו להשתמש בחשבונות שלכם**. המטלות הן רשות, לכן תוכלו לבחור להגדיר אחד מהספקים, את כולם או אף אחד מהם, בהתאם לתחומי העניין שלכם. כמה הנחיות להרשמה:

| הרשמה | עלות | מפתח API | מגרש משחקים | הערות |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [תמחור](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [מבוסס פרויקט](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ללא קוד, אינטרנט](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | זמינים מספר מודלים |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [תמחור](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [מדריך מהיר ל-SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [מדריך מהיר ל-Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [יש להגיש בקשת גישה מראש](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [תמחור](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [הגדרת פרויקט](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [מגרש המשחקים של Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | נדרש מינוי Azure; בדקו את חיובי/הכלים של המודל, זכאות לתקופת ניסיון ומכסות |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [תמחור](https://huggingface.co/pricing) | [אסימוני גישה](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [ב-Hugging Chat יש מבחר מוגבל של מודלים](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | פועל במכשיר שלכם; נדרשים/אחסון | לא נדרש | [CLI מקומי](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | תצוגה מקדימה; הסקה לא מקוונת לאחר ההורדות, ללא התאמה מלאה ל-API בענן |
| | | | | |

פעלו לפי ההנחיות שלהלן כדי _להגדיר_ את המאגר הזה לשימוש עם ספקים שונים. מטלות שדורשות ספק מסוים יסומנו באחת מהתוויות האלה בשם הקובץ:

- `aoai` - נדרשים נקודת קצה ומפתח של Azure OpenAI
- `oai` - נדרשים נקודת קצה ומפתח של OpenAI
- `hf` - נדרש אסימון של Hugging Face
- `githubmodels` - קידומת שם קובץ מדור קודם; הדוגמאות האלה משתמשות ב-Microsoft Foundry Models. ברובן נדרש מפתח; גם סקריפט המתכון העצמאי ב-Python של שיעור 06 תומך ב-Entra ID.

אפשר להגדיר ספק אחד, אף אחד או את כולם. מטלות קשורות פשוט יציגו שגיאה אם פרטי הכניסה חסרים.

## סקירת מחזור החיים של המודלים

לפני הפריסה, בדקו שהמודל שבחרתם יישאר זמין למשך הזמן הדרוש לכם. **הוצאה משימוש** עלולה למנוע מלומדים חדשים לפרוס מודל, גם אם פריסות קיימות עדיין פועלות; **הפסקת שירות** מפסיקה את ההסקה. הסקירה הזו נבדקה ב- **11 בדצמבר 2026** עבור תקופת למידה שמסתיימת ב- **11 ביוני 2027**.

האפשרויות שלהלן מבוססות על מידע שפורסם כעת, ולא על הבטחה שהספקים לא יפרסמו הודעות חדשות. ל-Azure ול-OpenAI ישירות יש לוחות זמנים שונים. בדקו את גרסת המודל המדויקת **הגרסה**, שירות האירוח, האזור וסוג הפריסה (האופן שבו Azure מגישה את המודל שלכם ומחייבת בגינו), במקום להסתמך על שם המודל בלבד.

| נתיב לדוגמה | בחירה או מגבלה קיימת | תוצאת הסקירה |
| --- | --- | --- |
| Azure/טקסט של Foundry,‏ Responses API | `gpt-6-luna`, גרסה `2026-09-22` | **עומד בחלון מחזור החיים של המדיניות הרגילה; בדיקות הטקסט החיות והמוגבלות עברו בהצלחה.** השקת הזמינות הכללית שאומתה ב- **22 בספטמבר 2026** ובתוספת מדיניות Azure של שנים עשר חודשים, מתקבל **מועד גבול להוצאה משימוש הנגזר מהמדיניות: 22 בספטמבר 2027**. בנפרד, הפסקת השירות המתוכננת היא ב- **11 במרץ 2028**, הדבר מאושר בלוח הזמנים וב-Models API. שני התאריכים מאוחרים ממועד החיתוך של הסקירה; תאריכי מחזור החיים אינם מאמתים מעבדה שלמה. ראו את היקף בדיקת העשן שלהלן. |
| תרגילי Temperature, שיעורים 04/06 | `gpt-6-luna` דרך Chat Completions | הגדירו `reasoning_effort="none"` והשתמשו ב- `max_completion_tokens`. בקרות הדגימה נשארות חלק מהתרגיל; אין זה כלל גורף לכל מודלי ההסקה. |
| טקסט ישיר של OpenAI,‏ Responses API | `gpt-6-luna` | פעיל, ללא הודעה על השבתה בלוח הזמנים שנבדק; הדבר לבדו **אינו מאשר שלא תהיה הוצאה משימוש במשך שישה חודשים**. OpenAI ישירות `gpt-5-mini` יושבת ב- **11 בדצמבר 2026**, בניגוד ללוח הזמנים של Azure. |
| הטמעות של Azure, לרבות שיעור 20 | `text-embedding-3-small`, גרסה `1` | זמין כעת באופן כללי; הפסקת השירות מתוכננת ב- **9 בפברואר 2028** תומכת בחלון ההסקה עבור מינויים שפורסים את המודל כל עוד הם זכאים לכך. **הזמינות למינויים חדשים לאורך תקופת הלמידה עדיין לא אומתה.** תאריך הפסקת שירות מאוחר יותר אינו מאריך את הגישה ללקוחות חדשים. השתמשו בפריסה אחת ובממדים תואמים עבור מסמכים ושאילתות; בנו מחדש כל וקטור ואינדקס שמורים בעת החלפת המודל. |
| יצירת תמונות, שיעור 09 | Python/TypeScript: `gpt-image-2.5-flare` דרך Images API v1 | **נחסם עבור חלון מחזור החיים המחמיר; אפשרית רק העברה לא מקוונת.** לוח הזמנים של Azure מציין את גרסה `2026-09-09` ואת הפסקת השירות ב- **9 בספטמבר 2027**, בעוד שבתיעוד ה-API מצוין צילום מצב `2026-09-08`; אלה אינם פריטים בני החלפה. לא נמצאה רשומת Flare בקטלוג האזורי של המשאב שנבדק. ב-OpenAI ישירות מצוין צילום מצב `gpt-image-2.5-flare-2026-09-08` ללא הודעה על השבתה, אך למודלי תמונות יש תקופת הודעה מינימלית של שלושה חודשים בלבד לפני הפסקת שירות. נתיב ה-SDK של .NET עדיין לא אומת. |
| אימון SFT, שיעור 18 | תרגיל `gpt-4.1-mini` קיים | **נחסם.** OpenAI ישירות סוגרת את אפשרות הכוונון העדין בשירות עצמי ב- **15 בדצמבר 2026**. ב-Azure מצוין שהפסקת האימון לא תתרחש לפני **14 באפריל 2027** (לקוחות קיימים) והפסקת השירות של פריסה שעברה כוונון עדין ב- **14 באוקטובר 2027**; אלה התחייבויות שונות. מודל להסקה בלבד אינו תחליף ל-SFT. |
| יצירה באמצעות Mistral, שיעור 20 | תרגילי Mistral Small/Large הקיימים | **נחסם.** `mistral-small-2503` הוצא משימוש והפסקת השירות שלו תהיה ב- **15 בפברואר 2027**. `Mistral-Large-3` נמצא בתצוגה מקדימה ללא תאריך הפסקת שירות שפורסם. התחליף המוצע של Small משתמש במשאבי מחשוב מנוהלים ואינו תחליף ישיר שאומת. |
| הסקה מתארחת של Meta, שיעור 21 | הצעות Llama 3.3/4 הקיימות | **נחסם.** הצעות האירוח האלה יפסיקו לפעול ב- **3 בפברואר 2027**. החלפת Meta במפרסם אחר תשנה את מטרת השיעור. |
| דוגמאות אחרות מקטלוג השירותים המתארחים | משפחת Phi-4; הטמעות Cohere v3 | **אינן חלופות לתקופה הזו.** הצעות Phi-4 המתארחות יפסיקו לפעול ב- **17 בינואר 2027**; הצעות הטמעה של Cohere v3 יפסיקו לפעול ב- **15 בפברואר 2027**. תאריכים אלה אינם חלים על משקולות שהורדו למחשב מקומי. |
| מודלים שהורדו/קובצי tokenizer, שיעור 19 וחלקים מקומיים של 20/21 | משקולות מודל וקובצי tokenizer מקומיים | הפסקת השירות של הצעה מתארחת אינה **מפסיקה** את ההורדות האלה. בדקו בנפרד את הרישיון, החומרה וסביבת ההרצה המקומית; זמינות ההורדות בהמשך אינה מאושרת כאן. |
| אבחון של Foundry Local, שיעור 19 | CLI `0.14.0`, במטמון `Phi-4-mini-instruct-generic-cpu:5` | בקשות טקסט דרך CLI ו-OpenAI SDK החזירו תגובות לא ריקות. **אישור תמיכה למשך שישה חודשים עדיין חסום:** ה-CLI/REST API נמצא בתצוגה מקדימה והתיעוד שלו מתיר שינויים שעלולים לשבור תאימות ללא הודעה. זו ראיה לכך שנתיב הטקסט פועל כיום, ולא הבטחה לגבי מחזור החיים או אימות של השיעור המלא. |

לשם השוואה, גרסת Azure `gpt-5-mini` גרסה `2025-08-07` זמינה כעת באופן כללי, עם
הפסקת הסקה מתוכננת ב- **13 ביולי 2027**. תאריך זה מאוחר ממועד החיתוך,
אך אינו קובע מתי מתחילה הוצאה משימוש עבור לקוחות חדשים. OpenAI ישירות
הודיעה על הוצאה משימוש של `gpt-5-mini` / `gpt-5-mini-2025-08-07` ב- **11 ביוני 2026**
ומציינת שההשבתה תהיה ב- **11 בדצמבר 2026**. אי אפשר להחליף לוח זמנים אחד
באחר. למודלים הפעילים לשימוש כללי של OpenAI יש תקופת הודעה מינימלית של שישה חודשים לפני הפסקת שירות
בכפוף לחריגים של תאימות ובטיחות; אין זו הבטחה/שלא תוכרז הוצאה משימוש.
בדיקת הקריאה הראשונית, לקריאה בלבד, לא מצאה פריסות מודלים. לאחר אישור נפרד,

עברו 7 בקשות טקסט ו-4 בקשות הטמעה
**בבדיקות חיות ומוגבלות, תוך שימוש זמני בפריסות** של Azure
ו- `gpt-6-luna` ב- `text-embedding-3-small` בדיקת עשן **היא** בדיקה קטנה ומוגבלת בזמן של התנהגות נבחרת, ולא הרצה מלאה של שיעור. שתי
הפריסות הזמניות נמחקו לאחר הבדיקה.
הבדיקות הפעילו את מתכון שיעור 06 ללא מפתח, עוזרים נבחרים משיעור 04, השוואת ההטמעות של שיעור 08 ובדיקות גישוש קטנות ל-API של צ'אט

פונקציות.
הן/אינן
מאמתות את כל הנתיבים בדוגמה, מחברות שלמות, דוגמאות TypeScript **או את הקורס המלא. בדיקות העוזרים במחברות השתמשו בלקוח Entra ID** שסופק על ידי סביבת הרצת הבדיקות, ולא בתאי ההגדרה המבוססים על מפתח. הגדרות
מבוססות מפתח אינן תואמות למשאבים שבהם מפתחות API מושבתים, אלא אם הותאמו בנפרד.
בעת שיתוף
תוצאות, שמרו על פרטיות פרטי החשבון, המשאב ונקודת הקצה האמיתיים.
השתמשו יחד בלוח הזמנים של
הפסקת השירות של Foundry

במדיניות מחזור החיים [, ובמועדי ההוצאה משימוש של](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [OpenAI ישירות](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst). מדיניות Azure הרגילה מתחילה הוצאה משימוש לאחר 12 חודשים והפסקת שירות לאחר 18 חודשים, בכפוף לחריגים ספציפיים למפרסם. אל תחשבו תאריך מדויק להוצאה משימוש על סמך מחרוזת גרסת מודל ואל תניחו שתאריך הפסקת שירות מאוחר יותר מאריך את הגישה ללקוחות חדשים. [עבור Azure Luna,](https://developers.openai.com/api/docs/deprecations) הודעת ההשקה הרשמית של הזמינות הכללית

קובעת [22 בספטמבר 2026](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) באופן בלתי תלוי במחרוזת הגרסה. הוספת שנים עשר החודשים של המדיניות נותנת **22 בספטמבר 2027** זהו מועד גבול הנגזר מהמדיניות, ולא תאריך נפרד שפורסם להוצאה משימוש של המודל המסוים. השאירו את תאריך הפסקת השירות המתוכנן, **11 במרץ 2028**. בנפרד, במקום לחשב אותו מחדש. התחייבויות המדיניות הרגילה מספקות ראיות תכנון מספיקות לסקירה הזו; הן אינן מבטלות מגבלות קיבולת אזוריות או הפסקות שירות חריגות מטעמי אבטחה. **Azure מגדירה לקוח קיים ברמת** המינוי וגרסת המודל המדויקת

: המינוי הזה חייב לפרוס את הגרסה לפני כן. מינוי חדש באותו דייר אינו מקבל גישה בירושה. הדבר חשוב להטמעות: פריסת הגרסה שזכאית לכך כעת תומכת בהמשך השימוש עד להפסקת השירות המתוכננת, אך אינה קובעת מתי מינוי חדש של לומד עתידי יוכל לפרוס אותה לראשונה. **בדקו את הפריסה שלכם** בדקו את

• **ואת כל מק"ט ב-**: ב- `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` Models API `deprecationDate` . המיפוי של [מדיניות מחזור החיים המלאה ל-API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)מגדיר במפורש את [כזמינה באופן כללי, את](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) ככזו שהוצאה משימוש אך עדיין משרתת לקוחות קיימים, ואת `GenerallyAvailable` ככזו שהשירות שלה הופסק. קראו את הסטטוס ואת התאריכים יחד: `Deprecating` הוא גבול הפסקת ההסקה, ולא תחילת ההוצאה משימוש עבור לקוחות חדשים. השוו ללוח הזמנים העדכני והבחינו בין תאריכים שפורסמו, מועדים שנגזרו מהמדיניות ותאריכים שעדיין לא הוכרעו. `Deprecated` בדקו את הבקשה `deprecation.inference` ודאו
• **תמיכה ב-Responses**: בפרמטרים של חשיבה ודגימה [, וכן את](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [הנחיות ההעברה ל-GPT-6](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst). בדוגמאות הקצרות והמוגבלות באסימונים שלנו, החשיבה מושבתת כדי שהתקציב הקטן יפיק טקסט גלוי. אל תחליפו את [ב-](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)נסו דוגמה קטנה `max_tokens` בדקו הנחיות מייצגות, קריאות לפונקציות, הטמעות ופלטי תמונה בפריסה שלכם לפני הרצת שיעור שלם. בדיקות תחביר מקומיות או בקשות מדומות אינן יכולות להוכיח זמינות שירות, איכות תשובות או עלות. ב- `max_output_tokens`.
• **כרטיס המודל GPT-6 Luna**: הוא מתואר כאפשרות חסכונית; בדקו את המחירים והמכסות בפועל אצל הספק שלכם. [שמרו על פרטיות ההגדרות](https://developers.openai.com/api/docs/models/gpt-6-luna) הכניסו מפתחות ונקודות קצה אמיתיים רק לקובץ ה-ignored שלכם
• **בתמונות מסך ובפלטים של מחברות, שתפו ערכי מצייני מקום. בדקו שוב את תאריכי מחזור החיים לפני כל הפעלה של הקורס ועקבו אחר הודעות הספק.**: צרו את הקובץ `.env`קובץ

## צור `.env` קובץ

אנו מניחים שכבר קראת את ההנחיות שלמעלה, נרשמת אצל הספק הרלוונטי וקיבלת את פרטי האימות הנדרשים (API_KEY או אסימון). במקרה של Azure OpenAI, אנו מניחים שיש לך גם פריסה תקפה של Azure OpenAI Service (נקודת קצה) עם לפחות מודל GPT אחד שנפרס להשלמת צ'אט.

השלב הבא הוא להגדיר את **משתני הסביבה המקומיים** כך:

1. חפש בתיקיית השורש `.env.copy` קובץ שאמור להכיל תוכן דומה לזה:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. העתק את הקובץ הזה אל `.env` באמצעות הפקודה שלהלן. הקובץ הזה _מוחרג מ-Git_, וכך נשמרים הסודות מאובטחים.

   ```bash
   cp .env.copy .env
   ```

3. מלא את הערכים (החלף את מצייני המקום שבצד הימני של `=`) כמתואר בסעיף הבא.

4. (אפשרות) אם אתה משתמש ב-GitHub Codespaces, אפשר לשמור משתני סביבה בתור _סודות של Codespaces_ המשויכים למאגר הזה. במקרה כזה, לא תצטרך להגדיר קובץ .env מקומי. **עם זאת, שים לב שהאפשרות הזאת פועלת רק אם משתמשים ב-GitHub Codespaces.** עדיין תצטרך להגדיר את קובץ .env אם אתה משתמש ב-Docker Desktop במקום זאת.

## אכלס את הקובץ `.env` file

נבחן בקצרה את שמות המשתנים כדי להבין למה הם משמשים:

| משתנה  | תיאור  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | זהו אסימון הגישה של המשתמש שהגדרת בפרופיל שלך |
| OPENAI_API_KEY | זהו מפתח ההרשאה לשימוש בשירות עבור נקודות קצה שאינן Azure OpenAI |
| OPENAI_IMAGE_MODEL | עקיפה אופציונלית של תמונת מצב עבור סקריפט OpenAI הישיר; בדוק את מחזור החיים שלה בנפרד מזה של Azure |
| AZURE_OPENAI_API_KEY | זהו מפתח ההרשאה לשימוש בשירות הזה |
| AZURE_OPENAI_ENDPOINT | זוהי נקודת הקצה שנפרסה עבור משאב Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | זוהי נקודת הקצה של פריסת מודל _ליצירת טקסט_ שלך |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | זוהי נקודת הקצה של פריסת מודל _להטמעת טקסט_ שלך |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | זהו שם הפריסה הנפרד של _יצירת תמונות_ שבו נעשה שימוש בשיעור 09 |
| AZURE_INFERENCE_ENDPOINT | זוהי נקודת הקצה הבסיסית של משאב Microsoft Foundry שלך (לדוגמה, `https://<resource-name>.services.ai.azure.com`), המשמשת עבור Microsoft Foundry Models. הדוגמאות מוסיפות לה `/openai/v1/` את |
| AZURE_INFERENCE_CREDENTIAL | מפתח API של המשאב עבור דוגמאות Microsoft Foundry המבוססות על מפתח, רק במקרים שבהם הדבר מותר |
| AZURE_INFERENCE_AUTH | רק דוגמת Python העצמאית של שיעור 06 קוראת את מתג האופציה הזה: `key` (ברירת מחדל) או `entra`. הוא אינו משנה מחברות או אפליקציות אחרות. |
| AZURE_INFERENCE_CHAT_MODEL | שם הפריסה לתרגילי temperature ולסקריפט המתכון העצמאי של שיעור 06, המשתמש ב- `gpt-6-luna` כשהנמקה מושבתת |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | שם הפריסה להטמעות בשיעור 20; השתמש באותו מודל עבור מסמכים ושאילתות |
| | |

הערה: משתני הפריסה של Azure OpenAI מפרידים בין מודלי טקסט, הטמעות ותמונות. בעת הגדרתם, פעל לפי הנחיות המודל ומחזור החיים של כל אחד מהם; פריסת טקסט אינה יכולה ליצור תמונות.

## הגדרת Azure OpenAI: דרך הפורטל

> **הערה:** Azure OpenAI Service הוא כעת חלק מ- [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). המשאבים והפריסות עדיין מופיעים ב-Azure Portal, אך ניהול המודלים השוטף (הפריסות, סביבת המשחק והניטור) מתבצע כעת בפורטל Foundry במקום ב-"Azure OpenAI Studio" העצמאי הישן.

את ערכי נקודת הקצה והמפתח של Azure OpenAI אפשר למצוא ב- [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) אז נתחיל שם.

1. עבור אל [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. לחץ על האפשרות **Keys and Endpoint** בסרגל הצד (שבתפריט משמאל).
1. לחץ על **Show Keys** - אמורים להופיע הפרטים הבאים: KEY 1, KEY 2 ו-Endpoint.
1. השתמש בערך KEY 1 עבור AZURE_OPENAI_API_KEY
1. השתמש בערך Endpoint עבור AZURE_OPENAI_ENDPOINT

כעת נצטרך את נקודות הקצה של המודלים הספציפיים שפרסנו.

1. לחץ על האפשרות **Model deployments** בסרגל הצד (שבתפריט משמאל) עבור משאב Azure OpenAI.
1. בדף היעד, לחץ על **Go to Microsoft Foundry portal** (או על **Manage Deployments**, בהתאם לסוג המשאב שלך)

פעולה זו תעביר אותך לפורטל Microsoft Foundry, שבו נמצא את שאר הערכים כמתואר להלן.

## הגדרת Azure OpenAI: דרך פורטל Microsoft Foundry

1. נווט אל [פורטל Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **מתוך המשאב שלך** כמתואר לעיל.
1. לחץ על הכרטיסייה **Deployments** שבסרגל הצד (משמאל) כדי לצפות במודלים שנפרסו כעת.
1. אם המודל הרצוי אינו פרוס, השתמש באפשרות **Deploy model** כדי לפרוס אותו מתוך [קטלוג המודלים](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. תזדקק למודל _ליצירת טקסט_ - השתמש ב- **gpt-6-luna**, בגרסה **2026-09-22**, לאחר השלמת הבדיקות הנדרשות של מחזור החיים לעיל.
1. תזדקק למודל _להטמעת טקסט_ - ההמלצה שלנו היא להשתמש ב- **text-embedding-3-small**

כעת עדכן את משתני הסביבה כך שישקפו את _שם הפריסה_ שבו נעשה שימוש. בדרך כלל זה יהיה זהה לשם המודל, אלא אם שינית אותו במפורש. לדוגמה, ייתכן שיהיו לך:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**אל תשכח לשמור את קובץ .env בסיום**. כעת אפשר לצאת מהקובץ ולחזור להוראות להפעלת המחברת.

## הגדרת OpenAI: דרך הפרופיל

את מפתח ה-API של OpenAI אפשר למצוא ב- [חשבון OpenAI שלך](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). אם עדיין אין לך חשבון, אפשר להירשם וליצור מפתח API. לאחר קבלת המפתח, אפשר להשתמש בו כדי למלא את המשתנה `OPENAI_API_KEY` בקובץ `.env` .

## הגדרת Hugging Face: דרך הפרופיל

את האסימון של Hugging Face אפשר למצוא בפרופיל שלך תחת [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). אל תפרסם או תשתף אותם בפומבי. במקום זאת, צור אסימון חדש לשימוש בפרויקט הזה והעתק אותו לקובץ `.env` תחת המשתנה `HUGGING_FACE_API_KEY` . _הערה:_ מבחינה טכנית, זה אינו מפתח API אלא אמצעי לאימות, אך אנו שומרים על מוסכמת השמות הזאת לשם עקביות.

## הגדרת Microsoft Foundry Models: דרך הפורטל

> **הערה:** Microsoft Foundry Models מציע קטלוג מודלים של כמה ספקים. השימוש אינו בהכרח בחינם: בדוק את חיובי המינוי, תמחור המודלים והמכסות. דוגמאות הקורס הקיימות משתמשות ב-SDK הרגיל של OpenAI דרך נקודת הקצה של משאב `/openai/v1/` .

1. עבור אל [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) וצור (או פתח) פרויקט Foundry.
1. עיין ב- [קטלוג המודלים](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ופרוס את `gpt-6-luna` הגרסה `2026-09-22` באזור ובסוג פריסה נתמכים.
1. העתק את **כתובת ה-URL הבסיסית של המשאב** עבור `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, ללא `/models` או `/api/projects/...`.
1. בדוגמה המבוססת על מפתח, קבל את מפתח המשאב רק אם הארגון שלך מתיר אימות מקומי באמצעות/מפתח, והגדר את `AZURE_INFERENCE_CREDENTIAL`. אם מפתחות מושבתים, השתמש בדוגמה נטולת המפתח שלהלן במקום לשנות את הגדרות האבטחה של המשאב. הדוגמאות מוסיפות `/openai/v1/`; כל מודל עדיין זקוק לפריסה משלו ולבדיקת תאימות.

### שיעור 06: יצירת טקסט ללא מפתח

דוגמת המתכון [העצמאית](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
תומכת ב- **Microsoft Entra ID**, המשתמש בזהות שאיתה נכנסת למערכת במקום במפתח מודל
שמור. כך תרגיל המתכון נשאר שמיש במשאב שבו מפתחות
מושבתים. דוגמאות אחרות `githubmodels-*` עדיין דורשות את המפתחות המתועדים שלהן;
מתג זה אינו מעביר אותן בשקט לשיטת אימות אחרת.

השתמש בזהות שיש לה הרשאה להפעיל את המודל, כגון **Cognitive Services
OpenAI User** בהיקף המשאב המתאים, ופעל לפי
[דוגמת הבקשה ללא מפתח](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
התחבר באמצעות `az login` במידת הצורך ובחר את המינוי שלך. מנהל מערכת
חייב לטפל בהרשאות חסרות; דוגמה זו אינה יוצרת תפקידים, משאבים או
פריסות.

בקובץ המוחרג ממעקב של המאגר `.env`, הגדר:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

הערך הראשון בוחר את שיטת האימות. השני הוא כתובת המשאב, לא
כתובת הפרויקט. השלישי הוא שם **של פריסה קיימת**, שעשוי להיות שונה
משם המודל בקטלוג. `AZURE_INFERENCE_CREDENTIAL` מתעלמים מ- במצב Entra.

צור את סביבת Python הנפרדת של שיעור 06, המתוארת במדריך ההגדרה המקומית
ואז הפעל את הפקודות האלה משורש המאגר:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

הדוגמה משתמשת ב- `AzureCliCredential` ובספק אסימונים מתחדש עבור ה-
`https://cognitiveservices.azure.com/.default` scope. היא שולחת בקשת
Responses אחת, הכרוכה בחיוב, עם תקציב פלט מוגבל. השאר את ברירת המחדל המבוססת על מפתח כש
משתמשים בהגדרת מפתח קיימת ומותרת. אפשרויות אימות לא תקינות נכשלות
במפורש במקום לעבור לשימוש בזהות אחרת.

### שיעור 17: הגדרת סוכן ללא מפתח

[שיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) משתמש בנקודת הקצה של **הפרויקט
ולא בכתובת הבסיס של המשאב שלעיל. הוא דורש Python 3.12+**, או את ה-SDK של .NET 8 (או
SDK), פריסת מודל וזהות Entra עם תפקיד **Foundry User** בעוד ש-
(בעבר **Azure AI User**) נדרש ב-
ההיקף המתאים. יצירת פריסת/משאב דורשת הרשאות נוספות.
פעל לפי [מדריך ההתחלה המהירה של משאב Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

הפעל `az login`, בחר את המינוי שלך, ואז העתק את
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) של שיעור 17 אל `.env` בתיקיית השיעור:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

התקן את התלויות הנעולות של השיעור במקום להוסיף את Agent Framework לסביבת
הקורס כולה. הדוגמאות משתמשות ב- `AzureCliCredential` ב-Python וב-
`DefaultAzureCredential` ב-.NET. עבור יישומים שנפרסו, הגדר זהות
מנוהלת במפורש. אין צורך במפתח API של מודל או בפרטי גישה של GitHub.

## לא מקוונים / ספקים מקומיים

הסקה במכשיר פירושה שהמודל מעבד את ההנחיה במחשב שלך, במקום
לשלוח אותה למשאב ענן. הדבר עשוי להיות שימושי להתנסות במודלי שפה קטנים,
אך התקנת סביבת ריצה מקומית אינה הופכת כל מטלת קורס
לתואמת לה.

התחל ב- [אבחון הטקסט של שיעור 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
במחשב המקומי שלך. Foundry Local זקוק לגישה לאינטרנט כדי להוריד בתחילה מודלים וספקי
ביצוע. ה- [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
וה- [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
עדיין נמצאים בתצוגה מקדימה; לא נקבעה תקופת תמיכה של שישה חודשים.

| יעד הקורס | מצב Foundry Local בסקירה זו |
| --- | --- |
| יצירת טקסט בסיסית והנחיה פשוטה | אבחון טקסט של Phi ששמור במטמון עבר דרך CLI ו-OpenAI Chat Completions; הנתיב האופציונלי נמצא בתצוגה מקדימה בלבד. |
| השוואות temperature בשיעורים 04/06 | תגובה מקומית יחידה אינה תרגיל השוואה או אימות של איכות המודל. נתיב הדגימה בענן GPT-6 נותר נפרד. |
| הטמעות ו-RAG בשיעורים 07/08/15/20 | לא אומתו באופן מקומי. בדוק מודל הטמעה בפועל וחשב מחדש את כל הווקטורים השמורים; תמיכה ביצירת טקסט אינה מספיקה. |
| יצירת תמונות/ועריכתן בשיעור 09 | לא אומתה מעבדת יצירת תמונות מקומית מקבילה. קלט תמונה במודל ראייה אינו פלט תמונה. |
| כלי פונקציות וסוכנים מתארחים בשיעורים 11/17 | לא אומתו באופן מקומי. סימון בקטלוג כ- `supportsToolCalling` אינו מוכיח שקריאות לכלים פועלות. בסקירה זו, ל- `mistral-nemo-12b-instruct-generic-cpu:1` היה הסימון הזה, אך Foundry Local החזיר שגיאת שרת כאשר הבקשה כללה כלי פונקציה. לא עברה אף בדיקה של לולאת כלים מקומית, שירות מתארח או ניהול מצב. |
| SFT בשיעור 18 | אינו מסופק באבחון הטקסט המקומי; אל תחליף אימון בהסקה. |
| יצירת טקסט של Mistral בשיעור 20 | הווריאנט `mistral-nemo-12b-instruct-generic-cpu:1` שהורד (בנפח של כ-7 GB) ענה על הנחיה קצרה אחת ועל תרגום אחד לספרדית. בקשת כלי הפונקציות שלו נכשלה. בדיקות אלה אינן יכולות לאשר את תרגיל ההשוואה של Large/ו-Small או את תרגיל RAG. |
| כלי Meta/וחזון בשיעור 21 | לא הוחזרה בקטלוג המקומי שנבדק רשומה של Meta/Llama. לא נטען שקיים תחליף של Foundry Local. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) היא סביבת ריצה מקומית נפרדת
שנדונה בשיעור 19. לתמיכה במודלים ולמחזור החיים שלה דרושות בדיקות משלהם
; היא אינה חלופה מאושרת אוטומטית למעבדות Foundry חסומות.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->