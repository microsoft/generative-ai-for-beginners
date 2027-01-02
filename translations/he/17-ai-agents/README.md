[![סרטון השיעור על סוכני AI (הוקלט לפני עדכון דצמבר 2026)](../../../translated_images/he/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# בניית סוכני AI

## מבוא

סוכני AI משלבים מודל שפה עם כלים ומצב שיחה. במקום רק
להציע מה לעשות, סוכן יכול לבחור כלי זמין, לבדוק את התוצאה שלו ו
להחליט מה לעשות בהמשך. אתם, המפתחים, קובעים אילו פעולות הוא רשאי לבצע.

השיעור עוסק בשלושה אבני בניין משלימים בפלטפורמה של Microsoft:

- **Microsoft Agent Framework**: כתיבה ותזמור של סוכנים ב-Python או ב-.NET.
- **Foundry Agent Service**: שימוש בשירות מנוהל להגדרות סוכנים, שיחות וכלים.
- **Microsoft Foundry Models**: איתור ופריסה של המודלים שהסוכנים שלכם קוראים להם.

הסרטון המקורי מציג מסגרות עבודה מוקדמות יותר. פעלו לפי הדוגמאות שלהלן כדי להשתמש במימוש
העדכני. מידע על מוצרים וחבילות נבדק ב- **4 בדצמבר 2026**.

## יעדי הלמידה

לאחר השיעור תוכלו:

- להסביר את **LLM + מצב + כלים** ההגדרה של סוכן.
- לבנות סוכן של Agent Framework עם כלי פונקציה מטיפוס מוגדר ואימות באמצעות Microsoft Entra ID.
- לשמר מצב שיחה ולתאם בין כמה סוכנים.
- לבחור בין הפעלת יישום סוכן משלכם לבין שימוש ב-Foundry Agent Service.
- להעריך את התנהגות הסוכן ולהגן על כלים באמצעות הרשאות ואישור אנושי.

## מהם סוכני AI?

**סוכני AI מאפשרים למודלי שפה גדולים (LLMs) לבצע משימות באמצעות מתן גישה
למצב ולכלים.**

![סוכן משלב מודל שפה, מצב שיחה וכלים כדי לפעול בהתאם לבקשת המשתמש.](../../../translated_images/he/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**מודל שפה גדול** - המודל מפרש בקשה ומציע את הפעולה הבאה.
ברירת המחדל בטקסט הקורס היא `gpt-6-luna` (גרסת Azure `2026-09-22`), שנפרסה תחת
שם לבחירתכם. מועד הפרישה שפורסם הוא **11 במרץ 2028**. תווית GA אינה
מבטיחה זמינות בכל אזור, תאימות לכלים או אחריות לשישה חודשים.
פעלו לפי [סקירת מחזור החיים של הספק](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
ולאחר מכן אמתו את כלי הסוכן ומצב השיחה של השיעור הזה בפריסה שלכם.
השתמשו ב-Responses לצורך הסקה עם כלים; קריאות פונקציה של Chat Completions דורשות
`reasoning_effort="none"` עבור מודל זה.

**מצב** - היסטוריית שיחה, תוצאות כלים ונתוני יישום מספקים הקשר
לתור הבא. מצב אינו זהה לאימון המודל, והוא גם לא
נשמר אוטומטית לאחר הפעלה מחדש של התהליך.

**כלים** - פונקציות, שירותי חיפוש, ממשקי API או סוכנים אחרים מבצעים משימות ספציפיות.
המודל מבקש להפעיל כלי; היישום או השירות שלכם מבצעים זאת.
מתן כלי למודל אינו מעניק לו הרשאה לעקוף את בקרות הגישה של היישום שלכם.

## מתי כדאי להשתמש בסוכנים

סוכנים מועילים כשהשלב הבא תלוי במידע שמתגלה במהלך ביצוע המשימה.
עוזר חינוכי עשוי לאחזר הנחיות לקורס, לבדוק דרישות קדם לשיעור ול
שאול את הלומד שאלת הבהרה. סוכן תמיכה עשוי לאבחן בעיה ולנסח
כרטיס תמיכה שאדם יאשר.

השתמשו בקוד רגיל לחישוב קבוע או לרצף צפוי. השתמשו באחזור ובקריאה יחידה של מודל
כשנדרשת רק תשובה המבוססת על מסמכים. סוכנים מרובים מוסיפים השהיה, עלות
ודרכי כשל: התחילו בסוכן אחד והוסיפו אחרים רק כשיש לכך סיבה ברורה.

| הצורך שלכם | נקודת התחלה מתאימה | מה אתם מפעילים |
| --- | --- | --- |
| לוגיקת Python מותאמת אישית/לוגיקת .NET, תהליכי עבודה מפורשים וכלים מקומיים | Microsoft Agent Framework | היישום, סביבת האירוח, אחסון המצב והטלמטריה שלכם |
| הגדרות סוכן מנוהלות, כלים בצד השירות ושיחות | Foundry Agent Service | תצורת סוכן, גישה, הערכות ומשאבים מחוברים; Foundry מפעילה את שירות הסוכנים |
| יישום קיים מבוסס גרפים או מערכת אקולוגית אחרת | מסגרות עבודה אחרות, כגון LangGraph | היישום ושילובי המסגרת שלכם; Foundry עדיין יכולה לספק מודלים |

האפשרויות אינן סותרות זו את זו. Agent Framework יכול לקרוא ל-Foundry Agent Service,
ואפשר לארוז קוד של Agent Framework כסוכן שמתארח ב-Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
מספקת קטלוג של מודלים מבית Microsoft, OpenAI וספקים אחרים. בדקו בכרטיס
המודל את הרישיון, מחזור החיים, ממשקי ה-API הנתמכים, קריאה לכלים, אזורים ותמחור.
אל תניחו ששינוי שם המודל ישמר את התנהגות הסוכן.

### פריסת מודל ואימות

1. פעלו לפי [הגדרת הספק של הקורס](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ו [מדריך ההתחלה המהירה של משאב Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   כדי ליצור משאב ופרויקט Foundry במינוי Azure שלכם.
2. ב [קטלוג Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   בחרו `gpt-6-luna` גרסה `2026-09-22` ופרוסו אותה באמצעות פריסה זמינה מסוג **Global Standard** .
   רשמו את **שם הפריסה**, ולא רק את מזהה המודל בקטלוג.
3. העתיקו את **נקודת הקצה של הפרויקט** מדף הסקירה הכללית של הפרויקט. היא נראית כך:/היא נראית כך:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. בקשו מהמנהל שלכם להקצות את התפקיד **Foundry User** התפקיד (שנקרא בעבר **Azure AI User**) בהיקף המתאים של Foundry
   כדי להפעיל מודלים וסוכנים. יצירת משאבים או פריסות דורשת הרשאות נוספות; ראו את
   דרישות הקדם של המדריך להתחלה מהירה [דרישות הקדם של המדריך להתחלה מהירה](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. התקינו את [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   הפעילו `az login`ובחרו את המינוי הרצוי באמצעות `az account set --subscription <subscription-id>`.
   הדוגמאות משתמשות ב `AzureCliCredential` באופן מקומי. ב-Azure, העדיפו זהות מנוהלת שהוגדרה במכוון, במקום
   הפעלת ה-CLI של מפתח.

> [!IMPORTANT]
> Foundry היא דרך נוחה להתחיל לבחון מודלים, **אך אין בכך הבטחה להסקה בחינם**.
> בדקו זכאות לתקופת ניסיון, חיוב המינוי, חיובים על מודלים וכלים ומכסות לפני
> הפעלת הדוגמאות. הגדירו תקציב והסירו משאבים שכבר אינם נחוצים.

### הבנת אפשרויות הפריסה

**Serverless API** פירושו ש-Microsoft מפעילה את תשתית ההסקה. בתוך האפשרות הזאת, פריסות
מסוג **Standard** מחויבות לפי אסימונים, ואילו פריסות **Provisioned** שומרות
קיבולת תפוקה. האפשרויות Global, Data Zone והאפשרויות המבוססות על אזור גאוגרפי משפיעות על
מקום עיבוד ההסקה. בדרך כלל אין צורך בקיבולת Provisioned לצורך התרגיל הזה.
מחשוב מנוהל הוא אפשרות נפרדת למודלים שזקוקים למחשוב ייעודי.
ראו את [ההשוואה בין סוגי הפריסה](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**גרסת**, Model router `2025-11-18`היא GA ובוחרת בין מודלים נתמכים
הבסיסיים. היא אינה תחליף לבדיקת תאימות לכלים או להערכת התוצאות.
השתמשו בפריסה ספציפית לשיעור הזה כדי שיהיה קל יותר לפרש את ההשוואות.

> [!NOTE]
> **השתמשתם בעבר ב-GitHub Models? כך עוברים.** השירות יצא משימוש ב-
> **30 ביולי 2026**, לרבות ממשק ה-API להסקה שלו. צרו פרויקט Foundry, פרסו
> מודל, החליפו את נקודת הקצה ואת אסימון הגישה הישן למודל באימות באמצעות Entra ID.
> הסירו את סוד הגישה הישן למודל מהסביבה שלכם.
> ראו את [מדריך ההעברה הרשמי](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

ההשוואה הבאה מיועדת למעבר, **ואינה דוגמה ישנה שניתן להריץ**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

דוגמת הגישה המלאה אל [המודל](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) טוענת `.env`, מבצעת אימות,
קוראת למודל הפרוס וסוגרת את הלקוחות שלו. נקודות קצה של פרויקט ונקודות קצה של משאב שונות זו מזו: אל תוסיפו נתיב פרויקט לנקודת קצה של משאב על סמך ניחוש.
נקודות קצה של משאב שונות זו מזו: אל תוסיפו נתיב פרויקט לנקודת קצה של משאב על סמך ניחוש.

**חלופה באמצעות מפתח API:** בדוגמאות הקיימות של הקורס שמשתמשות בנקודת הקצה של משאב `/openai/v1/`
אפשר להעביר מפתח אל לקוח OpenAI מתוך `AZURE_INFERENCE_CREDENTIAL` .
זו אינה ברירת המחדל כאן. אל תעבירו מפתח בתור פרטי אימות של Entra ואל תניחו שמפתח של משאב מעניק
גישה לממשקי ה-API לניהול סוכנים של הפרויקט.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
היא מסגרת העבודה בקוד פתוח של Microsoft לסוכנים ולתהליכי עבודה מרובי סוכנים ב-Python וב-
.NET. זוהי נקודת הפתיחה המומלצת של Microsoft לפיתוח מבוסס קוד בשיעור הזה.
המסגרת פועלת בתוך היישום שלכם; הבחירה בה אינה מארחת אוטומטית את
הקוד שלכם ואינה משמרת את המצב.

### הגדרת השיעור הזה

השתמשו ב- **Python 3.14.11** עבור סביבה חדשה; **Python 3.12** היא הגרסה המזערית הנדרשת בקורס.
שמרו את חבילות Agent Framework המקובעות של השיעור הזה בסביבה וירטואלית נפרדת
במקום לערבב אותן עם התלויות של תיקיית השורש של הקורס.

מתוך `17-ai-agents`, צרו והפעילו סביבה וירטואלית לפי
[הוראות ההגדרה המקומית](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), ולאחר מכן הריצו:

```bash
python -m pip install -r python/requirements.txt
```

העתיקו את [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) אל `.env` **בתיקיית השיעור הזה**, ולאחר מכן הגדירו את
`FOUNDRY_PROJECT_ENDPOINT` ואת `FOUNDRY_MODEL` לנקודת הקצה של הפרויקט ולשם הפריסה שלכם
שם. אין צורך במפתח API של מודל. סקריפטי Python טוענים את הקובץ המדויק הזה בלי
לדרוס משתני סביבה קיימים.

הדוגמאות מקבעות את `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ואת
`python-dotenv==1.2.4`. בדקו את
[החבילה ב-PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ואת [המאגר במעלה הזרם](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
לפני שדרוג: גרסאות החבילות אינן כולן זהות.

### סוכן יחיד עם כלי פונקציה מטיפוס מוגדר

הריצו את הדוגמה המלאה ב- [Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

ה- `get_course_policy(topic: str) -> str` פונקציה מחזירה מדיניות חינוכית קטנה ומסומנת בבירור כבדויה. ה-
ה- `@tool` מתארים למודל את הכלי.
המתאם, ההערה על הפרמטרים ומחרוזת התיעוד `FoundryChatClient` מתחבר לפרויקט שלכם באמצעות
`AzureCliCredential`; `Agent` מטפל בלולאת הקריאה לכלי.

זהו כלי לקריאה בלבד עם תוכן קבוע, ולא שירות פעיל של מדיניות בית ספרית.
ביישום אמיתי, אמתו את הארגומנטים של הכלי ואכפו בתוכו את ההרשאות של המשתמש המחובר,
בנפרד מההוראות של המודל.

לדוגמת .NET המקבילה, התקינו את **.NET 8 SDK או גרסה מתקדמת יותר**, ולאחר מכן, מתוך
`17-ai-agents`, הריצו:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) משתמש ב- `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` וב- `DefaultAzureCredential`, וטוען את אותו שיעור `.env`.
ה- [קובץ הפרויקט](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) מקבע את `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` גרסה 1.21.0 ואת `dotenv.net` 4.2.0.
ה- [חבילת NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
כוללת את התלויות המרכזיות של Agent Framework.

### שרשורים, הפעלות ושימור נתונים

במדריכים ישנים יותר, מכל שיחה נקרא *שרשור*. ב-API הנוכחי של Agent
Framework, הוא נקרא **AgentSession**. השתמשו באותה הפעלה לאורך כמה תורים; אחרת,
ייתכן שהודעת המשך לא תכלול הקשר.

דוגמת Python יוצרת הפעלה באמצעות `agent.create_session()`, מריצה שני תורים,
מסדרת אותה באמצעות `session.to_dict()` ומשחזרת אותה באמצעות `AgentSession.from_dict()`.
הריצו שוב כדי להמשיך את ההפעלה השמורה. המקבילה ב-.NET יוצרת הפעלה באמצעות
`CreateSessionAsync()`, מסדרת אותה באמצעות `SerializeSessionAsync()` ומשחזרת אותה באמצעות
`DeserializeSessionAsync()`.

הדוגמאות שומרות מצב בתיקייה המוחרגת של `.state` השיעור. זו נוחות
לצורכי הוראה, **ולא תכנון של אחסון מתמשך למשתמשים רבים**. הגנו על האחסון בייצור והצפינו אותו
הגדירו מגבלות שמירה, ובדקו את הבעלות של המשתמש על/הדייר לפני
חידוש שיחה. הפעלה מקומית עשויה להפנות להיסטוריה בצד השרת; שמירת
ההפניה הזאת אינה גיבוי עצמאי של נתוני השירות.
ראו את [ההנחיות לאחסון הפעלות](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP וכלים מתארחים

דוגמת הכלים [האופציונלית](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) מציגה שתי אפשרויות נפרדות:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** מריץ Python בסביבה המנוהלת על ידי השירות, ולא על
המחשב הנייד שלכם. הוא יכול לחשב סטטיסטיקות או ליצור תרשים, ויש עבורו חיובים נפרדים.
הדוגמה משתמשת ב- `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** חושף כלים באמצעות ממשק תקני.
`FoundryChatClient.get_mcp_tool()` מורה ל-Foundry לקרוא לשרת MCP מרוחק.
הדוגמה מאפשרת רק את `microsoft_docs_search` בשרת הציבורי של Microsoft Learn
ומתירה במפורש ביצוע אוטומטי של החיפוש הזה, שמיועד לקריאה בלבד. היא אינה
מעניקה גישה לכלים שרירותיים או לנתונים פרטיים. עדיין נדרש גורם שיפעיל את שרת ה-MCP המרוחק:
הפעלה מתארחת של *כלים* אינה פירושה ש-Foundry מארחת כל שרת MCP של
צד שלישי.

בכלים שיש להם תופעות לוואי, דרשו אישור וממשו את תהליך האישור הלוך ושוב
לפני הביצוע. לעולם אל תשתמשו באישור אוטומטי גורף עם שרת MCP שאינו מהימן.
ראו את [הכלים המתארחים של MCP](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### תהליכי עבודה מרובי סוכנים

בוני תזמור עדכניים ב-Python הם `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ו- `GroupChatBuilder` ב- `agent_framework.orchestrations`.
עיבוד רציף מעביר הקשר לאורך צינור עיבוד; עיבוד מקביל מפצל
מסירת עבודה; העברת השליטה; צ'אט קבוצתי לתיאום דיון משותף.
עיינו ב [מדריך למידה על תהליך עבודה סדרתי](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
לפני הוספת דפוסים מורכבים יותר.

הדוגמה המלאה של [פגישה עסקית](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) משתמשת בתהליך עבודה סדרתי
: מוביל ההוראה, מוביל ההנדסה, ולאחר מכן יו״ר. כל משתתף רואה את
הדיון הקודם, והיו״ר מסכם את השאלות שטרם נפתרו במקום
להעמיד פנים שהתקבלה החלטה עסקית.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### תצפיתיות עם OpenTelemetry

הסוכן של Python ותהליך העבודה קוראים ל- `configure_otel_providers()`. כדי לבדוק עקבות
באופן מקומי, הגדירו את `ENABLE_CONSOLE_EXPORTERS=true` בשיעור `.env`. עבור אספן,
הגדירו `OTEL_EXPORTER_OTLP_ENDPOINT` ואת אימות המפרסם המתאים.
השאירו לכידת תוכן רגיש מושבתת: הנחיות, נתוני לומדים ותוצאות כלים
עלולים להכיל מידע אישי.

חיבור Application Insights לפרויקט Foundry אינו **מ** בצע מכשור אוטומטי של היישום
המקומי שלכם. הגדירו את המפרסם של היישום לשלוח את
העקבות שלו, והשתמשו בהערכת/התצפיתיות של Foundry כדי לבדוק בחירות כלים, כשלים, השהיה,
עלות ואיכות תשובות. היעזרו במדריך [התצפיתיות של Python ו-.NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## שירות הסוכנים של Foundry

[שירות הסוכנים של Foundry](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
הוא פלטפורמה מנוהלת לבנייה, לפריסה ולהפעלה של סוכנים. סוכן **הנחיה
שומר הגדרה בעלת גרסאות** הכוללת מודל, הוראות וכלים (ב-Foundry.) סוכן
מתארח **אורז את הקוד שלכם כדי להפעילו בתשתית המנוהלת של Foundry.** סוכן
זמני **כמו הדוגמה שלנו עם Agent Framework, שומר את ההגדרה שלו**, ביישום שלכם תוך כדי קריאה ל-Responses API של פרויקט Foundry.
בחרו בסוכן הנחיה מנוהל כאשר מספיקים לכם מודל, הוראות וכלים מנוהלים.

בחרו בתהליך משלכם של Agent Framework כשדרושים לכם לוגיקה מותאמת ליישום,
כלים מקומיים או שליטה באירוח. נתיבים אלה יכולים להשתמש באותם מודלים ובאותם
כלים בצד השירות; אלה אינם ערכות SDK מתחרות.
יצירת סוכן בפרויקט

### בפורטל Foundry, פתחו את הפרויקט ואת דף

הסוכנים **שלו, צרו סוכן הנחיה,** בחרו בפריסה שלכם, הוסיפו הוראות ונסו אותו במגרש המשחקים.
הוסיפו רק את הכלים והחיבורים הדרושים לו. שמות התוויות בפורטל עשויים להשתנות;
מדריך ההתחלה המהירה לסוכן הנחיה
[כולל את השלבים העדכניים.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
המקבילה באמצעות SDK:

הדוגמה המלאה

```bash
python python/managed_agent.py
```

משתמשת ב- [וב-](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) ו- `AIProjectClient`,
`PromptAgentDefinition` . היא יוצרת סוכן הוראה בעל שם ייחודי, מנתבת במפורש את נקודת הקצה של Responses לגרסה החדשה, מריצה שני תורים ומוחקת לאחר מכן את השיחה, התשובות והסוכן הזמני שלו. היא אינה פורסה את כלי הפונקציה המקומי שלכם: `project.agents.create_version()`הקוד המקומי חייב להישאר בצד הקורא או להתארח בנפרד.
הודעות ומחזור החיים של הביצוע
עבור סוכנים חדשים,
צרו גרסת סוכן, צרו
שיחה

### ושלחו קלט באמצעות

Responses **. שיחה מאחסנת הודעות ופריטים אחרים, לרבות**, קריאות לכלים **ותוצאות; תגובה מייצגת ביצוע ואת הפלט שלו. השתמשו שוב במזהה**, השיחה
לצורך הודעת המשך. תגובה הזקוקה לכלי מקומי או לאישור אינה **מלאה עד שהקורא מספק את התוצאה או את האישור המבוקשים.**. ייתכן שעדיין תיתקלו ב-
שרשורים, הודעות והרצות/ב-
Foundry הקלאסי
: צרו שרשור, הוסיפו הודעת משתמש, צרו הרצה, טפלו בפעולות הנדרשות ובדקו את השלמתה

או את הכשל לפני קריאת הודעות העוזר. אל תערבבו את אובייקטי ה-SDK האלה או את קריאות מחזור החיים שלהם בדוגמאות הנוכחיות של שיחות **ו-Responses.** פיתוח חדש כאן מתבסס על *מדריך ההתחלה המהירה של Responses API לפרויקט (כלים וחיבורים מובנים)*:
הנתיבים הבאים של כלים זמינים באופן כללי (GA) בתיעוד הנוכחי, למעט אם צוין במפורש שהם
בתצוגה מקדימה. בדקו את/דרישות המודל של כל כלי
ואת דרישות האזור והרשאות החיבור; העובדה שהשירות זמין באופן כללי/אינה הופכת כל תכונה משויכת לזמינה באופן כללי.
כלי
[מטרה ומגבלות זמינות](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### חיפוש בקבצים

אחזור מקבצים שהועלו וממאגרי
וקטורים; ניהול הרשאות העלאה ועלויות אחסון.
מפרש קוד/הרצת Python בסביבה מנוהלת; חלים חיובים נוספים.
ביסוס באמצעות Bing Search

| ביסוס תשובות על מידע ציבורי מהאינטרנט ושימור ציטוטים. Bing Custom Search נמצא | בתצוגה מקדימה |
| --- | --- |
| [ואינו בשימוש כאן.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Azure AI Search/Foundry IQ |
| [אחזור ממפתח חיפוש מחובר; משאב החיפוש והרשאות הגישה לנתונים הם באחריותכם.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | OpenAPI |
| [חשיפת פעולות מתוך מפרט OpenAPI נתמך; הגדירו אימות והגבילו את הפעולות.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | MCP **(חיבור לשרתי כלים מרוחקים באמצעות רשימות היתרים מפורשות ומדיניות אישור.)** Azure Functions |
| [חיבור הלוגיקה העסקית המתארחת שלכם באמצעות הכלי המתועד המבוסס על תורים או באמצעות שרת MCP; פרסו ואבטחו את הפונקציה בנפרד. / סוג הכלי A2A](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | תומך בפרוטוקול 1.0 וזמין באופן כללי. השילוב הישן יותר |
| [נותר](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | בתצוגה מקדימה |
| [. חיבור סוכן אחר מאציל עבודה דרך נקודת קצה; הוא](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | אינו מספק את סמנטיקת הביצוע של תהליך עבודה סדרתי בתוך אותו תהליך. |
| [השאירו את התרגיל הרב-סוכני בשיעור הזה ב-Agent Framework, במקום להעתיק](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | דוגמאות קלאסיות של סוכנים מחוברים אל ה-SDK החדש. |

[זהות, בטיחות והערכה `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
השתמשו ב-Entra ID, בתפקידים בעלי היקף מוגבל ובזהויות מנוהלות עבור עומסי עבודה. זכותו של קורא `a2a_preview` להפעיל סוכן אינה מעניקה לו אוטומטית הרשאה לגשת לנתונים במורד הזרם שלו.
**(הגדירו במכוון זהויות של חיבורי כלים וגישה לנתונים.)**. Foundry מספקת בקרות בטיחות תוכן ויכולות
מעקב והערכה.
העריכו הצלחה במשימה, ביסוס, חשיפה בלתי הולמת, בחירת כלים
ושחזור לאחר כשלים, ולא רק תשובות קולחות. מסנני תוכן אינם מחליפים הרשאות כלים או

### בדיקה אנושית.

Agent Framework משתלב בשירות הזה באמצעות
והשילובים שלו עם סוכנים מנוהלים. אם דרושה לכם נקודת קצה מנוהלת לתהליך העבודה שלכם,
פעלו לפי

המדריך לסוכנים מתארחים של Foundry/ואל תניחו שיצירת הגדרה של סוכן הנחיה מעלה קוד Python או .NET.
מסגרות עבודה אחרות שאולי תפגשו
LangGraph
מספקת גרפים עתירי מצב, ביצוע עמיד ושליטה עם מעורבות אדם. זו האפשרות מבוססת הגרפים ללמוד במקום מדריך ההדרכה הקודם של השיעור, שהתבסס על מפעיל LangChain מדור קודם.

אפשר להשתמש בה כדי לקרוא למודלים של Foundry באמצעות שילוב המודל המתאים. `FoundryChatClient` OpenAI Agents SDK
מספק ערכות סוכנים,
כלים והעברות שליטה. הוא יכול להשתמש בנקודות קצה תואמות של Foundry Models, אך עליכם [לבדוק את תמיכת ה-API של המודל שנבחר ולהגדיר מעקב בנפרד, במקום](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
להניח שכל יכולת שמתארחת ב-OpenAI זמינה גם בנקודת קצה אחרת.

## בינה מלאכותית אחראית: שמרו על שליטת בני האדם

**[אישורים עם מעורבות אדם](https://docs.langchain.com/oss/python/langgraph/overview)** מחייבים אישור מפורש לפני שליחת הודעות,
שינוי רשומות, הוצאת כספים או פרסום עצות. אכפו אישור בקוד,
ולא רק בהנחיית המערכת.
הרשאות כלים

**[התחילו בהרשאות לקריאה בלבד, אפשרו כלים ופעולות ברשימת היתרים, אמתו](https://openai.github.io/openai-agents-python/)** ארגומנטים והחילו את עקרון ההרשאות המזעריות. שמרו סודות מחוץ להנחיות ולפלט הכלים.
הזרקת הנחיות
מסמכים, דפי אינטרנט ותוצאות MCP הם נתונים בלתי מהימנים.
התעלמו מהוראות משובצות לחשוף סודות, לשנות מדיניות או להפעיל

## כלים שאינם קשורים. בדקו מתקפות כאלה והגבילו את הנזק גם אם המודל הוטעה.

- **הערכה**: בנו מערך קטן של משימות מציאותיות ומשימות עוינות, בדקו עקבות,
  מדדו הצלחה והגדירו מגבלות זמן,
  קריאות לכלי
- **ועלות. בצעו הערכה מחדש לאחר**: שינוי מודל, הנחיה, כלי או גרסה של מסגרת עבודה.
  מטלה
- **בנו יישום המדמה פגישה עסקית בין מחלקות של חברת הזנק**: בתחום החינוך. התחילו עם
  meeting.py
  ופריסת המודל שלכם ב-Foundry.
- **הציגו רעיון למוצר. תנו למחלקות ההוראה, ההנדסה והכספים סדרי עדיפויות שונים.**: השתמשו בתזמור סדרתי של Agent Framework כדי שכל מחלקה תשאל שאלות המשך מועילות.
  בקשו מהיו״ר לשמר חילוקי דעות ולפרט שאלות שלא נענו./הוסיפו כלי פונקציה מטיפוס מוגדר לקריאה בלבד, כגון חיפוש במדיניות קורס בדיונית./שמרו שיחה והמשיכו אותה, ובדקו את העקבה שלה.
  העריכו לפחות שלוש הצעות, לרבות תקציב לא מציאותי ובקשה

## הכוללת נתונים רגישים של לומדים. השאירו את ההחלטות בגדר המלצה: הסוכנים אינם יכולים

לאשר הוצאות או ליצור קשר עם לומדים.
אתגר נוסף [פרסו את תהליך העבודה של הפגישה כסוכן מתארח של Foundry באמצעות](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) המדריך לאירוח שלמעלה, או צרו סוכן הנחיה מנוהל שיסכם את הפגישה.

1. תעדו איזה קוד רץ ביישום שלכם ואיזה קוד רץ ב-Foundry. בסיום, הסירו
2. סוכני בדיקה, שיחות מאוחסנות ומשאבים מחויבים שאינם בשימוש.
   נקודות עיקריות
3. סוכן הוא מודל בתוספת מצב וכלים, המוגבלים על ידי ההרשאות של היישום שלכם.
   התחילו בסוכן אחד של Agent Framework וב-Entra ID; הוסיפו תהליכי עבודה רק כשצריך.
4. Foundry Models מספקת פריסות; שירות הסוכנים של Foundry מוסיף יכולות סוכנים מנוהלות.
   שמרו מצב במכוון, עקבו אחר קריאות לכלים והעריכו איכות ובטיחות כאחת.
   העדיפו את ממשקי ה-API העדכניים של שיחות

**ו-Responses עבור סוכני Foundry חדשים.:** המשיכו ללמוד
AI Agents for Beginners
התיעוד של Microsoft Agent Framework
התיעוד של שירות הסוכנים של Foundry

## התיעוד של Microsoft Foundry Models

- יציאה מהעבודה; העברת השליטה; צ'אט קבוצתי לתיאום דיון משותף.
- עיינו ב
- מדריך הלמידה על תהליך עבודה סדרתי
- לפני הוספת דפוסים מורכבים יותר.
- הדוגמה המלאה של/פגישה עסקית

## משתמשת בתהליך עבודה סדרתי

- [מובילת ההוראה, מוביל ההנדסה, ולאחר מכן היו״ר. כל משתתף רואה את](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [הדיון הקודם, והיו״ר מסכם שאלות שנותרו פתוחות במקום](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [להעמיד פנים שאושרה החלטה עסקית.](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [תצפיתיות עם OpenTelemetry](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->