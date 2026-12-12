[![סרטון השיעור על סוכני AI (הוקלט לפני העדכון הזה מדצמבר 2026)](../../../translated_images/he/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# בניית סוכני AI

## מבוא

סוכני AI משלבים מודל שפה עם כלים ומצב שיחה. במקום רק
להציע מה לעשות, סוכן יכול לבחור כלי זמין, לבדוק את התוצאה שלו ו
להחליט מה לעשות בהמשך. אתם, המפתחים, קובעים אילו פעולות הוא רשאי לבצע.

השיעור הזה עוסק בשלושה אבני בניין משלימים בפלטפורמה של Microsoft:

- **Microsoft Agent Framework**: כתיבה ותזמור של סוכנים ב-Python או ב-.NET.
- **Foundry Agent Service**: שימוש בשירות מנוהל להגדרות סוכנים, שיחות וכלים.
- **Microsoft Foundry Models**: גילוי ופריסה של המודלים שהסוכנים שלכם קוראים להם.

הסרטון המקורי מציג מסגרות עבודה קודמות. עקבו אחר הדוגמאות שלהלן כדי לראות את
המימוש הנוכחי. פרטי המוצרים והחבילות נבדקו ב- **4 בדצמבר 2026**.

## יעדי למידה

לאחר השלמת השיעור תוכלו:

- להסביר את **LLM + state + tools** ההגדרה של סוכן.
- לבנות סוכן Agent Framework עם כלי פונקציה מטיפוס מוגדר ואימות באמצעות Microsoft Entra ID.
- לשמר את מצב השיחה ולתאם בין כמה סוכנים.
- לבחור בין הפעלת יישום סוכן משלכם לבין שימוש ב-Foundry Agent Service.
- להעריך התנהגות של סוכנים ולהגן על כלים באמצעות הרשאות ואישור אנושי.

## מהם סוכני AI?

**סוכני AI מאפשרים למודלי שפה גדולים (LLMs) לבצע משימות באמצעות מתן גישה
למצב ולכלים.**

![סוכן משלב מודל שפה, מצב שיחה וכלים כדי לפעול בהתאם לבקשת המשתמש.](../../../translated_images/he/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**מודל שפה גדול** - המודל מפרש בקשה ומציע את הפעולה הבאה.
דוגמאות בקטלוג של Foundry כוללות את `gpt-5-mini` (גרסה `2025-08-07`),
`gpt-5.4-mini` (גרסה `2026-03-17`) ו- `Llama-3.3-70B-Instruct`. אלה
זמינים באופן כללי (GA) בטבלת מחזור חיי המודלים שנבדקה
[טבלת מחזור חיי המודלים](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
זמינות כללית לא פירושה שהמודל זמין בכל אזור או תואם לכל כלי. השיעור הזה
משתמש בברירת המחדל של הקורס, `gpt-5-mini`, שנפרס תחת שם שתבחרו.

**מצב** - היסטוריית שיחה, תוצאות כלים ונתוני יישום מספקים הקשר
לסבב הבא. מצב אינו זהה לאימון המודל, והוא אינו
נשמר אוטומטית לאחר הפעלה מחדש של התהליך.

**כלים** - פונקציות, שירותי חיפוש, ממשקי API או סוכנים אחרים מבצעים משימות ספציפיות.
המודל מבקש הפעלת כלי; היישום או השירות שלכם מבצעים אותה.
מתן כלי למודל אינו מעניק לו הרשאה לעקוף את בקרות הגישה של היישום שלכם.

## מתי כדאי להשתמש בסוכנים

סוכנים שימושיים כאשר השלב הבא תלוי במידע שמתגלה במהלך משימה.
עוזר לימודי עשוי לאחזר הנחיות קורס, לבדוק דרישות מקדימות לשיעור ו
לשאול את הלומד שאלת הבהרה. סוכן תמיכה עשוי לאבחן בעיה ולנסח
כרטיס תמיכה לאישור של אדם.

השתמשו בקוד רגיל לחישוב קבוע או לרצף צפוי. השתמשו באחזור ובקריאה יחידה למודל
כשנדרשת רק תשובה המבוססת על מסמכים. ריבוי סוכנים מוסיף השהיה, עלות
ודרכי כשל: התחילו בסוכן אחד והוסיפו עוד רק כשיש לכך סיבה ברורה.

| הצורך שלכם | נקודת התחלה מתאימה | מה אתם מתפעלים |
| --- | --- | --- |
| לוגיקת Python מותאמת אישית/או .NET, תהליכי עבודה מפורשים וכלים מקומיים | Microsoft Agent Framework | היישום, האירוח, אחסון המצב והטלמטריה שלכם |
| הגדרות סוכנים מנוהלות, כלים בצד השירות ושיחות | Foundry Agent Service | תצורת הסוכן, גישה, הערכות ומשאבים מחוברים; Foundry מתפעלת את שירות הסוכנים |
| יישום קיים המבוסס על גרף או מערכת אקולוגית אחרת | מסגרות עבודה אחרות, כגון LangGraph | היישום ושילובי המסגרת שלכם; Foundry עדיין יכולה לספק מודלים |

האפשרויות האלה אינן מוציאות זו את זו. Agent Framework יכול לקרוא ל-Foundry Agent Service,
ואפשר לארוז קוד Agent Framework כסוכן המתארח ב-Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
מספק קטלוג של מודלים מבית Microsoft, OpenAI וספקים אחרים. בדקו בכרטיס של
המודל את הרישיון, מחזור החיים, ממשקי ה-API הנתמכים, קריאה לכלים, אזורים ותמחור.
אל תניחו שהחלפת שם המודל תשמר את התנהגות הסוכן.

### פריסת מודל ואימות

1. פעלו לפי [הגדרת ספק הקורס](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ו- [המדריך לתחילת העבודה עם משאב Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   כדי ליצור משאב ופרויקט של Foundry במינוי Azure שלכם.
2. ב [קטלוג Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   בחרו את `gpt-5-mini` ופרוסו אותו באמצעות פריסת **Global Standard** .
   רשמו את **שם הפריסה**, ולא רק את מזהה המודל בקטלוג.
3. העתיקו את **נקודת הקצה של הפרויקט** מדף הסקירה הכללית של הפרויקט. היא נראית כך:/מעמוד הסקירה הכללית של הפרויקט. היא נראית כך:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. בקשו מהמנהל שלכם את התפקיד **Foundry User** (משתמש Foundry) (שנקרא בעבר **Azure AI User**) בהיקף המתאים של Foundry
   כדי להפעיל מודלים וסוכנים. יצירת משאבים או פריסות דורשת הרשאות נוספות;
   ראו את [דרישות המקדימות של המדריך לתחילת העבודה](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. התקינו את [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   הפעילו `az login`, ובחרו את המינוי הרצוי באמצעות `az account set --subscription <subscription-id>`.
   הדוגמאות משתמשות ב- `AzureCliCredential` באופן מקומי. ב-Azure, העדיפו זהות מנוהלת שהוגדרה במכוון
   במקום הפעלת CLI של מפתח.

> [!IMPORTANT]
> Foundry היא דרך פשוטה להתנסות במודלים, **אך אין בכך הבטחה שהסקת המודל תהיה בחינם**.
> בדקו את הזכאות לתקופת ניסיון, חיוב המינוי, עלויות המודלים והכלים והמכסות לפני
> הרצת הדוגמאות. הגדירו תקציב והסירו משאבים שכבר אין לכם צורך בהם.

### הבנת אפשרויות הפריסה

**Serverless API** פירושו ש-Microsoft מפעילה את תשתית ההסקה. בתוך האפשרות הזאת,
פריסות **Standard** מחויבות לפי אסימון, ואילו פריסות **Provisioned** שומרות
קיבולת תפוקה. בחירות גלובליות, של אזורי נתונים ושל אזורים גאוגרפיים משפיעות על
המקום שבו ההסקה מתבצעת. לרוב אין צורך בקיבולת Provisioned לתרגיל הזה.
מחשוב מנוהל הוא אפשרות נפרדת עבור מודלים שזקוקים למחשוב ייעודי.
ראו את [השוואת סוגי הפריסה](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, בגרסה `2025-11-18`, זמין באופן כללי ובוחר בין מודלים נתמכים
שנמצאים מתחתיו. הוא אינו מחליף בדיקת תאימות לכלים או הערכת תוצאות.
השתמשו בשיעור הזה בפריסה ספציפית כדי שיהיה קל יותר לפרש את ההשוואות.

> [!NOTE]
> **השתמשתם בעבר ב-GitHub Models? כך עוברים.** השירות הוצא משימוש ב-
> **30 ביולי 2026**, כולל ממשק ה-API להסקה שלו. צרו פרויקט Foundry, פרסו
> מודל, החליפו את נקודת הקצה והחליפו את אסימון הגישה הישן למודל באימות Entra ID.
> הסירו את הסוד הישן לגישה למודל מהסביבה שלכם.
> ראו את [מדריך ההעברה הרשמי](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

ההשוואה הבאה מציגה מעבר, **ולא דוגמה ישנה שאפשר להריץ**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

הדוגמה המלאה של [גישה למודל](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) טוענת `.env`, מבצעת אימות,
קוראת למודל שנפרס וסוגרת את הלקוחות שלו. נקודות קצה של פרויקטים ונקודות קצה של משאבים שונות זו מזו: אל תוסיפו נתיב פרויקט לנקודת קצה של משאב בניחוש.
נקודות קצה של משאבים שונות מנקודות קצה של פרויקטים: אל תוסיפו נתיב פרויקט לנקודת קצה של משאב בניחוש.

**חלופת מפתח API:** בדוגמאות קיימות של הקורס, באמצעות `/openai/v1/`
נקודת הקצה של משאב, אפשר להעביר מפתח מ- `AZURE_INFERENCE_CREDENTIAL` ללקוח OpenAI.
זו אינה ברירת המחדל כאן. אל תעבירו מפתח כפרטי אימות של Entra ואל תניחו שמפתח משאב מעניק גישה לממשקי ה-API לניהול סוכנים של הפרויקט.
ואל תניחו שמפתח משאב מעניק גישה לממשקי ה-API לניהול סוכנים של הפרויקט.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
היא מסגרת העבודה בקוד פתוח של Microsoft לסוכנים ולתהליכי עבודה מרובי סוכנים ב-Python וב-
.NET. זוהי נקודת ההתחלה המומלצת בשיעור הזה לפיתוח Microsoft המבוסס על קוד.
המסגרת פועלת ביישום שלכם; הבחירה בה אינה מארחת אוטומטית את
הקוד שלכם או מתמידה את המצב שלכם.

### הגדרת השיעור הזה

השתמשו ב- **Python 3.14.11** עבור סביבה חדשה; **Python 3.12** היא גרסת המינימום של הקורס.
השאירו את חבילות Agent Framework המקובעות של השיעור הזה בסביבה וירטואלית
נפרדת, במקום לערבב אותן עם התלויות של הקורס בשורש הפרויקט.

מתוך `17-ai-agents`, צרו והפעילו סביבה וירטואלית בהתאם ל-
[הוראות ההתקנה המקומית](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), ואז הריצו:

```bash
python -m pip install -r python/requirements.txt
```

העתיקו את [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) אל `.env` **בתיקיית השיעור הזה**, ואז הגדירו את
`FOUNDRY_PROJECT_ENDPOINT` ואת `FOUNDRY_MODEL` לנקודת הקצה של הפרויקט ולשם הפריסה שלכם
שם. אין צורך במפתח API של מודל. סקריפטי Python טוענים את הקובץ המדויק הזה בלי
לדרוס משתני סביבה קיימים.

הדוגמאות מקבעות את הגרסאות `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ו-
`python-dotenv==1.2.4`. בדקו את
[החבילה ב-PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ואת [המאגר המקורי](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
לפני שדרוג: גרסאות החבילות אינן זהות כולן.

### סוכן יחיד עם כלי פונקציה מטיפוס מוגדר

הריצו את הדוגמה המלאה של [Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

ה- `get_course_policy(topic: str) -> str` פונקציה מחזירה מדיניות חינוך בדיונית, קטנה ומתויגת בבירור. ה-
מתאר לצורך המודל את הכלי באמצעות דקורטור, הערת טיפוס של פרמטר ומחרוזת תיעוד. `@tool` הדקורטור, הערת הטיפוס ומחרוזת התיעוד
מתארים את הכלי למודל. `FoundryChatClient` מתחבר לפרויקט שלכם באמצעות
`AzureCliCredential`; `Agent` מטפל בלולאת קריאות הכלים.

זהו כלי לקריאה בלבד בעל תוכן קבוע, ולא שירות מדיניות בית ספרי חי.
ביישום אמיתי, אמתו את הארגומנטים של הכלי ואכפו בתוך הכלי את
ההרשאות של המשתמש המחובר, בלי תלות בהוראות המודל.

עבור דוגמת .NET המקבילה, התקינו את **.NET 8 SDK או גרסה חדשה יותר**, ואז, מתוך
`17-ai-agents`, הריצו:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) משתמש ב- `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` וב- `DefaultAzureCredential`, וטוען את אותו שיעור `.env`.
ה- [קובץ הפרויקט](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) נועל את הגרסאות `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ו- `dotenv.net` 4.2.0.
ה- [חבילת NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
כוללת את התלויות של Agent Framework הבסיסי.

### שרשורים, הפעלות והתמדה

במדריכים ישנים קוראים למכל שיחה *thread*. בממשק ה-API הנוכחי של Agent
Framework הוא נקרא **AgentSession**. השתמשו שוב באותה הפעלה בין תורות; אחרת
ייתכן שלשאלת המשך לא יהיה הקשר.

דוגמת Python יוצרת הפעלה באמצעות `agent.create_session()`, מריצה שני תורות,
ממירה אותה לסדרה באמצעות `session.to_dict()` ומשחזרת אותה באמצעות `AgentSession.from_dict()`.
הריצו שוב כדי להמשיך את ההפעלה השמורה. המקבילה ב-.NET יוצרת הפעלה באמצעות
`CreateSessionAsync()`, ממירה אותה לסדרה באמצעות `SerializeSessionAsync()` ומשחזרת אותה באמצעות
`DeserializeSessionAsync()`.

הדוגמאות שומרות את המצב בתיקיית `.state` של השיעור, שמוחרגת ממעקב. זו
נוחות לימודית, **ולא תכנון התמדה לריבוי משתמשים**. הגנו ואבטחו באמצעות הצפנה
את אחסון הייצור, הגדירו מגבלות שמירה ובדקו את שיוך המשתמש/לדייר לפני
המשך השיחה. הפעלה מקומית עשויה להפנות להיסטוריה בצד השרת; שמירת
ההפניה הזו אינה גיבוי עצמאי של נתוני השירות.
ראו את [ההנחיות לאחסון הפעלות](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP וכלים מתארחים

דוגמת הכלים [האופציונלית](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) מדגימה שתי אפשרויות נפרדות:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** מריץ Python בסביבה שמנוהלת על ידי השירות, ולא על
המחשב הנייד שלכם. הוא יכול לחשב סטטיסטיקות או להפיק תרשים, ויש לו חיובי כלי נפרדים.
הדוגמה משתמשת ב- `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** חושף כלים באמצעות ממשק תקני.
`FoundryChatClient.get_mcp_tool()` מורה ל-Foundry לקרוא לשרת MCP מרוחק.
הדוגמה מאפשרת רק את `microsoft_docs_search` בשרת הציבורי של Microsoft Learn
ומתירה במפורש הפעלה אוטומטית של החיפוש הזה לקריאה בלבד. היא אינה
מעניקה גישה לכלים שרירותיים או לנתונים פרטיים. מישהו עדיין צריך לתפעל שרת MCP מרוחק:
הפעלת כלים מתארחים של *כלים* אינה פירושה ש-Foundry מארחת כל
שרת MCP של צד שלישי.

עבור כלים בעלי השפעות חיצוניות, דרשו אישור וממשו את תהליך האישור הלוך ושוב
לפני ביצוע הפעולה. לעולם אל תאשרו אוטומטית כל פעולה בשרת MCP שאינו מהימן.
ראו את [הכלים המתארחים של MCP](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### תהליכי עבודה מרובי סוכנים

בוני התזמור העדכניים של Python הם `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ו- `GroupChatBuilder` ב- `agent_framework.orchestrations`.
עיבוד רציף מעביר הקשר לאורך צינור; עיבוד מקביל מפצל את העבודה; העברה מעבירה את השליטה; צ'אט קבוצתי מתאם דיון משותף.
עיבוד מקביל מפצל את העבודה; העברה מעבירה את השליטה; צ'אט קבוצתי מתאם דיון משותף.
ראו את ה־ [מדריך ההדרכה לזרימת עבודה סדרתית](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
לפני הוספת דפוסים מורכבים יותר.

הדוגמה המלאה של [פגישה עסקית](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) משתמשת בזרימת עבודה
סדרתית: מוביל ההוראה, מוביל ההנדסה, ואז היושב ראש. כל משתתף רואה את
הדיון הקודם, והיושב ראש מסכם שאלות לא פתורות במקום
להעמיד פנים שהתקבלה החלטה עסקית.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### יכולת התצפית של OpenTelemetry

סוכן Python וזרימת העבודה קוראים ל־ `configure_otel_providers()`. כדי לבדוק עקבות
באופן מקומי, הגדירו את `ENABLE_CONSOLE_EXPORTERS=true` בשיעור `.env`. עבור collector,
הגדירו את `OTEL_EXPORTER_OTLP_ENDPOINT` ואת אימות ה־exporter המתאים.
השאירו לכידת תוכן רגיש מושבתת: הנחיות, נתוני לומדים ותוצאות כלים
עשויים לכלול מידע אישי.

חיבור Application Insights לפרויקט Foundry **אינו** מכשיר את היישום המקומי שלכם באופן אוטומטי. הגדירו את ה־exporter של היישום כדי לשלוח את
עקבותיו, והשתמשו בהערכת עקבות של Foundry
כדי לבדוק את בחירת הכלים, כשלים, זמן השהיה,/עלות ואיכות התשובות. פעלו לפי המדריך
לתצפית ב־Python וב־.NET [.](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## שירות הסוכנים של Foundry

[שירות הסוכנים של Foundry](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
הוא פלטפורמה מנוהלת לבנייה, לפריסה ולתפעול של סוכנים. סוכן **הנחיה
מאחסן הגדרה מתומללת** של מודל, הוראות וכלים (ב־Foundry.) סוכן
מתארח **אורז את הקוד שלכם כדי להריץ אותו בתשתית שמנוהלת בידי Foundry.** סוכן
זמני **כמו בדוגמה שלנו ל־Agent Framework, שומר את ההגדרה שלו**, ביישום שלכם, ובו בזמן קורא ל־Responses API של פרויקט Foundry.
בחרו סוכן הנחיה מנוהל כאשר מספיקים מודל, הוראות וכלים מנוהלים. בחרו בתהליך משלכם של Agent Framework כאשר דרושים לכם

לוגיקה מותאמת אישית של היישום, כלים מקומיים או שליטה באירוח. הנתיבים האלה יכולים לחלוק מודלים וכלים
בצד השירות; הם אינם ערכות SDK מתחרות.
בפורטל Foundry, פתחו את הפרויקט ואת דף
הסוכנים

### שלו, צרו סוכן הנחיה, בחרו את הפריסה שלכם, הוסיפו הוראות ונסו אותו במגרש המשחקים.

הוסיפו רק את הכלים והחיבורים הדרושים לו. שמות התוויות בפורטל עשויים להשתנות; מדריך ההתחלה המהירה של **סוכן ההנחיה** כולל את השלבים העדכניים.
המקבילה ב־SDK:
הדוגמה המלאה
[משתמשת ב־](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
וב־

. היא יוצרת סוכן הוראה בשם ייחודי, מנתבת במפורש את נקודת הקצה של Responses לגרסה החדשה, מריצה שני תורים ומוחקת לאחר מכן את השיחה, התשובות והסוכן הזמני. היא אינה פורסה את כלי הפונקציה המקומי שלכם:

```bash
python python/managed_agent.py
```

הקוד המקומי חייב להישאר אצל גורם שקורא לשירות או להתארח בנפרד. [הודעות ומחזור החיים של ההרצה](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) עבור `AIProjectClient`,
`PromptAgentDefinition` סוכנים חדשים `project.agents.create_version()`צרו גרסת סוכן, צרו
שיחה
ושלחו קלט באמצעות
Responses
שיחה מאחסנת הודעות ופריטים אחרים, כולל

### קריאות לכלים

ותוצאות; תשובה מייצגת הרצה ואת הפלט שלה. השתמשו שוב במזהה השיחה לצורך שאלת המשך. תשובה שזקוקה לכלי מקומי או לאישור אינה **מושלמת עד שהגורם הקורא מספק את התוצאה או האישור המבוקשים.**, ייתכן שעדיין תיתקלו ב־ **שרשורים, הודעות והרצות**, ב־
Foundry **הקלאסי**. : צרו שרשור, הוסיפו הודעת משתמש, צרו הרצה, טפלו בפעולות הנדרשות ובדקו השלמה
או כשל לפני קריאת הודעות העוזר. אל תערבבו בין אובייקטי ה־SDK האלה או קריאות מחזור החיים שלהם לבין דוגמאות השיחות וה־Responses הנוכחיות./פיתוח חדש כאן נעשה לפי
מדריך ההתחלה המהירה של Project Responses API
.

כלים מובנים וחיבורים **הנתיבים הבאים לכלים זמינים באופן כללי (GA) בתיעוד הנוכחי, למעט במקומות שמסומנים במפורש כגרסת תצוגה מקדימה. בדקו את דרישות המודל של כל** כלי *ואת דרישות האזור והרשאות החיבור; העובדה שהשירות זמין באופן כללי (אינה הופכת כל תכונה משויכת לזמינה באופן כללי.)*:
כלי
מטרה ומגבלת זמינות/חיפוש קבצים
אחזור מתוך קבצים שהועלו/ומאגרי וקטורים; נהלו הרשאות להעלאה ועלויות אחסון.
מתורגמן קוד
[הרצת Python בסביבה מנוהלת; חלות עלויות נוספות.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### עיגון באמצעות Bing Search

עיגון תשובות במידע ציבורי מהאינטרנט ושמירה על הפניות למקורות. Bing Custom Search נמצא בגרסת
תצוגה מקדימה
ואינו בשימוש כאן./Azure AI Search
Foundry IQ

| אחזור מתוך אינדקס חיפוש מחובר; משאב החיפוש והרשאות הגישה לנתונים שלו נשארים באחריותכם. | OpenAPI |
| --- | --- |
| [חשיפת פעולות ממפרט OpenAPI נתמך; הגדירו אימות והגבילו פעולות.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | MCP/חיבור לשרתי כלים מרוחקים באמצעות רשימות היתרים מפורשות ומדיניות אישור. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | חיבור הלוגיקה העסקית המתארחת שלכם באמצעות הכלי המתועד המבוסס על תורים או שרת MCP; פרסו ואבטחו את הפונקציה בנפרד. |
| [סוג הכלי A2A](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | תומך בפרוטוקול 1.0 וזמין באופן כללי. האינטגרציה הישנה יותר **(נשארת)** בתצוגה מקדימה |
| [. חיבור סוכן אחר מאציל עבודה דרך נקודת קצה; הוא / אינו מספק את אותה סמנטיקה של ביצוע כמו זרימת עבודה סדרתית בתוך אותו תהליך.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | השאירו את התרגיל הרב־סוכני בשיעור הזה ב־Agent Framework במקום להעתיק |
| [דוגמאות קלאסיות של סוכנים מחוברים ל־SDK החדש.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | זהות, בטיחות והערכה |
| [השתמשו ב־Entra ID, בתפקידים בעלי היקף מוגדר ובזהויות מנוהלות עבור עומסי עבודה. זכותו של גורם קורא](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | להפעיל סוכן אינה מעניקה אוטומטית הרשאה לגשת לנתונים במורד הזרם שלו. |
| [הגדירו בקפידה את זהויות חיבורי הכלים ואת הגישה לנתונים.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Foundry מספקת בקרות בטיחות תוכן ויכולות של מעקב אחר עקבות |

[והערכה. `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
העריכו הצלחה במשימה, עיגון, חשיפה בלתי הולמת, בחירת כלים והתאוששות מכשלים, ולא רק תשובות רהוטות. מסנני תוכן אינם מחליפים הרשאות לכלים או בדיקה אנושית. `a2a_preview` Agent Framework משתלב עם השירות הזה באמצעות
**(והאינטגרציות שלו לסוכנים מנוהלים. אם דרושה לכם נקודת קצה מנוהלת עבור זרימת העבודה שלכם,)**. פעלו לפי המדריך
לסוכן מתארח ב־Foundry
אל תניחו שיצירת הגדרה של סוכן הנחיה מעלה קוד Python או .NET.
מסגרות אחרות שעשויות להיתקל בהן

### LangGraph

מספקת
גרפים בעלי מצב, ביצוע עמיד ושליטה עם אדם בתהליך. זוהי האפשרות מבוססת הגרפים שכדאי ללמוד במקום מדריך ההדרכה הקודם של השיעור, שהתבסס על מבצע LangChain מדור קודם.
היא יכולה לקרוא ל־Foundry Models באמצעות שילוב המודלים המתאים.

OpenAI Agents SDK/מספקת סוכנים,
כלים והעברות שליטה. היא יכולה להשתמש בנקודות קצה תואמות של Foundry Models, אך עליכם לבדוק את תמיכת ה־API של המודל שנבחר ולהגדיר מעקב אחר עקבות בנפרד, במקום להניח שכל יכולת שמתארחת ב־OpenAI קיימת גם בנקודת קצה אחרת.
בינה מלאכותית אחראית: השאירו את השליטה בידי אנשים
אישורים במעורבות אדם

מחייבים אישור מפורש לפני שליחת הודעות, `FoundryChatClient` שינוי רשומות, הוצאת כספים או פרסום עצות. אכפו אישור בקוד,
ולא רק בהנחיית המערכת.
הרשאות לכלים [התחילו בהרשאות לקריאה בלבד, הגדירו כלים ופעולות ברשימת היתרים, אמתו](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
ארגומנטים והחילו את עקרון ההרשאות המזעריות. השאירו סודות מחוץ להנחיות ולפלט הכלים.

## הזרקת הנחיות

**[מסמכים, דפי אינטרנט ותוצאות MCP הם נתונים שאינם מהימנים.](https://docs.langchain.com/oss/python/langgraph/overview)** התעלמו מהוראות מוטמעות לחשיפת סודות, לשינוי מדיניות או לקריאה לכלים שאינם קשורים. בדקו את המתקפות האלה והגבילו את השפעתן גם אם המודל הוטעה.
הערכה
בנו קבוצה קטנה של משימות מציאותיות ועוינות, בדקו עקבות,
מדדו הצלחות והגדירו מגבלות זמן,

**[קריאות לכלים ועלויות. העריכו מחדש לאחר](https://openai.github.io/openai-agents-python/)** שינוי מודל, הנחיה, כלי או גרסה של מסגרת עבודה.
מטלה
בנו יישום שמדמה פגישה עסקית בין מחלקות של חברת הזנק בתחום
החינוך. התחילו בקובץ

## meeting.py

- **ובפריסת המודל שלכם ב־Foundry.**: הציגו רעיון למוצר. תנו למורים, למהנדסים ולאנשי הכספים סדרי עדיפויות שונים.
  השתמשו בתזמור סדרתי של Agent Framework כדי שכל מחלקה תשאל שאלות המשך מועילות. בקשו מהיושב ראש לשמר חילוקי דעות ולציין שאלות שנותרו ללא מענה.
  הוסיפו כלי פונקציה מוקלד לקריאה בלבד, למשל חיפוש במדיניות קורס בדיונית.
- **שמרו שיחה וחדשו אותה, ובדקו את העקבות שלה.**: העריכו לפחות שלוש הצעות, כולל תקציב בלתי מציאותי ובקשה
  הכוללת נתונים רגישים של לומדים. השאירו את ההחלטות בגדר המלצה: הסוכנים אינם יכולים
- **לאשר הוצאות או ליצור קשר עם לומדים.**: יעד מאתגר
  פרסו את זרימת העבודה של הפגישה כסוכן מתארח ב־Foundry בעזרת
  מדריך האירוח שלמעלה, או צרו סוכן הנחיה מנוהל שמסכם את הפגישה.
- **תעדו איזה קוד פועל ביישום שלכם ואיזה פועל ב־Foundry. הסירו**: סוכני בדיקה, שיחות שמורות ומשאבים מחויבים שאינם בשימוש לאחר שתסיימו.
  נקודות עיקריות/סוכן הוא מודל בתוספת מצב וכלים, המוגבלים על ידי הרשאות היישום שלכם./התחילו בסוכן Agent Framework אחד וב־Entra ID; הוסיפו זרימות עבודה רק כשצריך.
  Foundry Models מספק פריסות; Foundry Agent Service מוסיף יכולות של סוכנים מנוהלים.

## שמרו מצב במכוון, עקבו אחר קריאות לכלים והעריכו איכות ובטיחות כאחד.

העדיפו את ממשקי ה־API העדכניים של
Conversations [ו־](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) Responses עבור סוכני Foundry חדשים.

1. המשיכו ללמוד
2. AI Agents for Beginners
   התיעוד של Microsoft Agent Framework
3. התיעוד של Foundry Agent Service
   התיעוד של Microsoft Foundry Models
4. ראו את
   המדריך להדרכה בנושא זרימת עבודה סדרתית
   לפני הוספת דפוסים מורכבים יותר.

**הדוגמה המלאה של:** פגישה עסקית
משתמשת בזרימת עבודה
סדרתית: מוביל ההוראה, מוביל ההנדסה, ואז היושב ראש. כל משתתף רואה את
הדיון הקודם, והיושב ראש מסכם שאלות לא פתורות במקום

## להעמיד פנים שהתקבלה החלטה עסקית.

- יכולת התצפית של OpenTelemetry
- סוכן Python וזרימת העבודה קוראים ל־
- . כדי לבדוק עקבות
- באופן מקומי, הגדירו את
- בשיעור/. עבור collector,

## הגדירו את

- [ואת אימות ה־exporter המתאים.](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [השאירו לכידת תוכן רגיש מושבתת: הנחיות, נתוני לומדים ותוצאות כלים](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [עשויים לכלול מידע אישי.](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [חיבור Application Insights לפרויקט Foundry אינו מכשיר את היישום המקומי שלכם באופן אוטומטי.](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->