[![סרטון שיעור על סוכני AI (הוקלט לפני עדכון זה מדצמבר 2026)](../../../translated_images/he/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# בניית סוכני AI

## מבוא

סוכני AI משלבים מודל שפה עם כלים ומצב שיחה. במקום רק
להציע מה לעשות, סוכן יכול לבחור כלי זמין, לבחון את התוצאה שלו
ולהחליט מה לעשות בהמשך. אתם, המפתחים, מחליטים אילו פעולות הוא רשאי לבצע.

שיעור זה עוסק בשלושה רכיבי יסוד משלימים בפלטפורמה של Microsoft:

- **Microsoft Agent Framework**: כתיבה ותזמור של סוכנים ב-Python או ב-.NET.
- **Foundry Agent Service**: שימוש בשירות מנוהל להגדרות סוכנים, שיחות וכלים.
- **Microsoft Foundry Models**: איתור ופריסה של המודלים שהסוכנים שלכם משתמשים בהם.

הסרטון המקורי מציג מסגרות עבודה קודמות. השתמשו בדוגמאות הבאות לצורך
המימוש העדכני. המידע על המוצרים והחבילות נבדק ב- **4 בדצמבר 2026**.

## מטרות הלמידה

לאחר שיעור זה תוכלו:

- להסביר את הגדרת הסוכן בתור **מודל שפה גדול + מצב + כלים** ואת משמעותה.
- לבנות סוכן Agent Framework עם כלי המבוסס על פונקציה בעלת טיפוסים ואימות Microsoft Entra ID.
- לשמר את מצב השיחה ולתאם בין כמה סוכנים.
- לבחור בין הרצת יישום סוכן משלכם לבין שימוש ב-Foundry Agent Service.
- להעריך את התנהגות הסוכן ולהגן על כלים באמצעות הרשאות ואישור אנושי.

## מהם סוכני AI?

**סוכני AI מאפשרים למודלי שפה גדולים (LLM) לבצע משימות באמצעות מתן גישה
למצב ולכלים.**

![סוכן משלב מודל שפה, מצב שיחה וכלים כדי לפעול בהתאם לבקשת משתמש.](../../../translated_images/he/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**מודל שפה גדול** - המודל מפרש בקשה ומציע את הפעולה הבאה.
דוגמאות בקטלוג Foundry כוללות את `gpt-5-mini` (גרסה `2025-08-07`),
`gpt-5.4-mini` (גרסה `2026-03-17`) ואת `Llama-3.3-70B-Instruct`. אלה זמינים
בזמינות כללית (GA) על פי
[טבלת מחזור החיים של המודלים](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
זמינות כללית אינה מבטיחה זמינות בכל אזור או תאימות לכל כלי. שיעור זה
משתמש בברירת המחדל של הקורס, `gpt-5-mini`, שנפרסת בשם שתבחרו.

**מצב** - היסטוריית השיחה, תוצאות הכלים ונתוני היישום מספקים הקשר
לתור הבא. מצב אינו זהה לאימון המודל, והוא אינו
נשמר אוטומטית לאחר הפעלה מחדש של התהליך.

**כלים** - פונקציות, שירותי חיפוש, ממשקי API או סוכנים אחרים מבצעים משימות מסוימות.
המודל מבקש קריאה לכלי; היישום שלכם או השירות מבצעים אותה.
מתן כלי למודל אינו מקנה לו הרשאה לעקוף את בקרות הגישה של היישום שלכם.

## מתי להשתמש בסוכנים

סוכנים שימושיים כאשר הצעד הבא תלוי במידע שמתגלה במהלך המשימה.
עוזר בתחום החינוך עשוי לאחזר הנחיות לקורס, לבדוק את דרישות הקדם לשיעור
ולשאול את הלומד שאלת הבהרה. סוכן תמיכה עשוי לאבחן בעיה ולנסח
פניית תמיכה לאישור של אדם.

השתמשו בקוד רגיל לחישוב קבוע או לרצף צפוי. השתמשו באחזור וב-
קריאה אחת למודל כאשר כל שנדרש הוא תשובה המבוססת על מסמכים. סוכנים מרובים
מוסיפים השהיה, עלות ואפשרויות כשל: התחילו באחד והוסיפו אחרים רק מסיבה ברורה.

| הצורך שלכם | נקודת התחלה מתאימה | מה אתם מפעילים |
| --- | --- | --- |
| לוגיקה מותאמת אישית ב-Python/או ב-.NET, תהליכי עבודה מפורשים וכלים מקומיים | Microsoft Agent Framework | היישום, האירוח, אחסון המצב והטלמטריה שלכם |
| הגדרות סוכנים מנוהלות, כלים בצד השירות ושיחות | Foundry Agent Service | תצורת הסוכן, הגישה, ההערכות והמשאבים המחוברים; Foundry מפעיל את שירות הסוכנים |
| יישום קיים המבוסס על גרף או מערכת אקולוגית אחרת | מסגרות עבודה אחרות, כגון LangGraph | היישום שלכם והשילובים עם מסגרות העבודה; Foundry עדיין יכול לספק מודלים |

אפשרויות אלה אינן מוציאות זו את זו. Agent Framework יכול לקרוא ל-Foundry Agent Service,
וניתן לארוז קוד של Agent Framework כסוכן המתארח ב-Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
מספק קטלוג מודלים של Microsoft, OpenAI וספקים אחרים. בדקו בכרטיס
המודל את הרישיון, מחזור החיים, ממשקי ה-API הנתמכים, הקריאה לכלים, האזורים והתמחור.
אל תניחו ששינוי שם המודל משמר את התנהגות הסוכן.

### פריסת מודל ואימות

1. פעלו לפי [הוראות ההגדרה של ספק הקורס](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ולפי [המדריך המהיר למשאב Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   כדי ליצור משאב ופרויקט Foundry במנוי Azure שלכם.
2. ב- [קטלוג Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   בחרו את `gpt-5-mini` ופרסו אותו באמצעות פריסת **Global Standard** זמינה.
   רשמו את **שם הפריסה**, ולא רק את מזהה המודל בקטלוג.
3. העתיקו את **נקודת הקצה של הפרויקט** מדף הפתיחה/הסקירה הכללית של הפרויקט. היא נראית כך:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. בקשו ממנהל המערכת את התפקיד **Foundry User** בהיקף Foundry המתאים (שנקרא בעבר **Azure AI User**) כדי להפעיל מודלים וסוכנים.
   יצירת משאבים או פריסות דורשת הרשאות נוספות; ראו את
   פירוט ההרשאות ב- [דרישות הקדם של המדריך המהיר](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. התקינו את [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   הריצו את `az login`, ובחרו את המנוי הרצוי באמצעות `az account set --subscription <subscription-id>`.
   הדוגמאות משתמשות ב- `AzureCliCredential` באופן מקומי. ב-Azure, העדיפו זהות מנוהלת
   שהוגדרה במכוון, במקום הפעלת CLI של מפתח.

> [!IMPORTANT]
> Foundry הוא דרך נוחה להתנסות במודלים, **לא הבטחה להסקה בחינם**.
> בדקו זכאות לתקופת ניסיון, חיוב מנוי, עלויות מודלים וכלים ומכסות לפני
> הרצת הדוגמאות. הגדירו תקציב והסירו משאבים שאינם נחוצים עוד.

### הכרת אפשרויות הפריסה

**Serverless API** פירושו ש-Microsoft מפעילה את תשתית ההסקה. במסגרת
אפשרות זו, פריסות **Standard** מחויבות לפי טוקן, ואילו פריסות **Provisioned** שומרות מראש
קיבולת תפוקה. האפשרויות Global, Data Zone ואפשרויות מבוססות גאוגרפיה משפיעות על
מיקום עיבוד ההסקה. לרוב אין צורך בקיבולת שמורה לצורך תרגיל זה.
מחשוב מנוהל הוא אפשרות נפרדת למודלים הזקוקים למחשוב ייעודי.
ראו את [השוואת סוגי הפריסה](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, גרסה `2025-11-18`, זמין בזמינות כללית ובוחר בין מודלים בסיסיים נתמכים.
הוא אינו תחליף לבדיקת תאימות לכלים או להערכת התוצאות.
השתמשו בפריסה מסוימת בשיעור זה כדי להקל על פירוש ההשוואות.

> [!NOTE]
> **השתמשתם בעבר ב-GitHub Models? כך עוברים לשירות החדש.** השירות הוצא משימוש ב-
> **30 ביולי 2026**, , כולל ממשק ה-API שלו להסקה. צרו פרויקט Foundry, פרסו
> מודל, החליפו את נקודת הקצה ואת אסימון הגישה הישן למודל באימות
> Entra ID. הסירו מהסביבה את סוד הגישה הישן למודל.
> ראו את [מדריך המעבר הרשמי](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

להלן השוואה לצורך מעבר, **ולא דוגמה ישנה שניתן להריץ**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

הדוגמה המלאה של [גישה למודל](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) טוענת את `.env`, מבצעת אימות,
קוראת למודל שנפרס וסוגרת את הלקוחות שלה. נקודות קצה של פרויקט ושל משאב
שונות זו מזו: אל תוסיפו נתיב פרויקט לנקודת קצה של משאב על סמך ניחוש.

**חלופת מפתח API:** דוגמאות קיימות בקורס המשתמשות בנקודת הקצה `/openai/v1/`
של משאב יכולות להעביר מפתח מתוך `AZURE_INFERENCE_CREDENTIAL` ללקוח OpenAI.
זו אינה ברירת המחדל כאן. אל תעבירו מפתח כפרטי אימות של Entra ואל תניחו
שמפתח משאב מעניק גישה לממשקי ה-API לניהול סוכני הפרויקט.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
הוא מסגרת הקוד הפתוח של Microsoft לסוכנים ולתהליכי עבודה מרובי סוכנים ב-Python וב-
.NET. זו נקודת ההתחלה המומלצת של Microsoft לשיעור זה בגישה המבוססת על קוד.
מסגרת העבודה רצה ביישום שלכם; הבחירה בה אינה מארחת אוטומטית את
הקוד שלכם או שומרת את המצב באופן מתמשך.

### הגדרה לקראת השיעור

השתמשו ב- **Python 3.11+**. אף שחלק מערכות ה-SDK של Foundry תומכות ב-Python 3.10, חבילות
Agent Framework הנוכחיות דורשות גרסה 3.11 ואילך. יחסי תלות אלה, הייחודיים לשיעור,
אינם משנים את דרישות Python עבור יתר הקורס.

מתוך `17-ai-agents`, צרו והפעילו סביבה וירטואלית לפי
[הוראות ההגדרה המקומית](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), ואז הריצו:

```bash
python -m pip install -r python/requirements.txt
```

העתיקו את [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) אל `.env` **בספריית שיעור זה**, ואז הגדירו את
`FOUNDRY_PROJECT_ENDPOINT` ואת `FOUNDRY_MODEL` לנקודת הקצה של הפרויקט ולשם הפריסה
שלכם. אין צורך במפתח API למודל. סקריפטי Python טוענים קובץ זה בדיוק בלי
לדרוס משתני סביבה קיימים.

הדוגמאות מקבעות את הגרסאות של `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ושל
`python-dotenv==1.2.4`. בדקו את
[החבילה ב-PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ואת [מאגר המקור](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
לפני השדרוג: גרסאות החבילות אינן זהות כולן.

### סוכן יחיד עם כלי פונקציה בעל טיפוסים

הריצו את [דוגמת Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

המלאה. הפונקציה `get_course_policy(topic: str) -> str` מחזירה מדיניות חינוכית בדיונית
קצרה ומסומנת בבירור. המעטר, ציון טיפוס הפרמטר וה-docstring של `@tool` מתארים את הכלי למודל.
הרכיב `FoundryChatClient` מתחבר לפרויקט שלכם באמצעות
`AzureCliCredential`; `Agent` ומטפל בלולאת הקריאות לכלים.

זהו כלי לקריאה בלבד עם תוכן קבוע, ולא שירות חי של מדיניות בית ספר.
ביישום אמיתי, אמתו את הארגומנטים של הכלי ואכפו את הרשאות המשתמש
המחובר בתוך הכלי, ללא תלות בהוראות המודל.

לדוגמת ה-.NET המקבילה, התקינו את **.NET 8 SDK ואילך**, ואז, מתוך
`17-ai-agents`, הריצו:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) משתמש ב- `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` וב- `DefaultAzureCredential`, וטוען את אותו קובץ שיעור `.env`.
קובץ [הפרויקט](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) מקבע את גרסאות `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ושל `dotenv.net` 4.2.0.
חבילת [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
מביאה עמה את יחסי התלות המרכזיים של Agent Framework.

### שרשורים, הפעלות ושמירה מתמשכת

מדריכים ישנים מכנים מכל שיחה בשם *שרשור*. ב-API הנוכחי של Agent
Framework הוא נקרא **AgentSession**. השתמשו באותה הפעלה לאורך כמה תורים; אחרת,
להודעת המשך עלול להיות חסר הקשר.

דוגמת Python יוצרת הפעלה באמצעות `agent.create_session()`, מריצה שני תורים,
מבצעת לה סריאליזציה באמצעות `session.to_dict()` ומשחזרת אותה באמצעות `AgentSession.from_dict()`.
הריצו אותה שוב כדי להמשיך את ההפעלה השמורה. דוגמת ה-.NET המקבילה יוצרת הפעלה באמצעות
`CreateSessionAsync()`, מבצעת לה סריאליזציה באמצעות `SerializeSessionAsync()` ומשחזרת אותה באמצעות
`DeserializeSessionAsync()`.

הדוגמאות שומרות מצב בספריית `.state` שהמערכת מתעלמת ממנה בשיעור. זו
דרך נוחה ללמידה, **לא תכנון לשמירה מתמשכת עבור משתמשים מרובים**. הגנו על אחסון
בסביבת ייצור והצפינו אותו, הגדירו מגבלות שמירה ובדקו בעלות של משתמש/דייר לפני
חידוש שיחה. הפעלה מקומית עשויה להפנות להיסטוריה בצד השרת; שמירת
ההפניה אינה גיבוי עצמאי של נתוני השירות.
ראו את [ההנחיות לאחסון הפעלות](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP וכלים מתארחים

דוגמת [הכלים האופציונליים](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) מדגימה שתי אפשרויות נפרדות:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**מפרש קוד** מריץ Python בסביבה המנוהלת על ידי השירות, ולא במחשב
הנייד שלכם. הוא יכול לחשב נתונים סטטיסטיים או להפיק תרשים, וכרוך בחיובים נפרדים לכלי.
הדוגמה משתמשת ב- `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** חושף כלים דרך ממשק סטנדרטי.
`FoundryChatClient.get_mcp_tool()` מורה ל-Foundry לקרוא לשרת MCP מרוחק.
הדוגמה מאפשרת רק את `microsoft_docs_search` בשרת הציבורי של Microsoft Learn
ומתירה במפורש ביצוע אוטומטי של חיפוש זה, המיועד לקריאה בלבד. היא אינה
מעניקה גישה לכלים שרירותיים או לנתונים פרטיים. שרת MCP מרוחק עדיין זקוק
לגורם שיפעיל אותו: אירוח של *ביצוע הכלים* אינו אומר ש-Foundry מארח כל
שרת MCP של צד שלישי.

לכלים בעלי תופעות לוואי, דרשו אישור וממשו את תהליך הבקשה והקבלה של האישור
לפני הביצוע. לעולם אל תשתמשו באישור אוטומטי גורף לשרת MCP לא מהימן.
ראו את [כלי MCP המתארחים](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### תהליכי עבודה מרובי סוכנים

בוני התזמור הנוכחיים של Python הם `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ו- `GroupChatBuilder` ב- `agent_framework.orchestrations`.
עיבוד סדרתי מעביר הקשר לאורך צינור עיבוד; עיבוד מקבילי מפצל
עבודה; העברה מעבירה שליטה; ושיחה קבוצתית מתאמת דיון משותף.
ראו את [המדריך לתהליך עבודה רציף](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
לפני הוספת דפוסים מורכבים יותר.

הדוגמה המלאה של [פגישה עסקית](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) משתמשת בתהליך עבודה
רציף: מוביל ההוראה, מוביל ההנדסה ואז היו״ר. כל משתתף רואה את
הדיון הקודם, והיו״ר מסכם שאלות שלא נפתרו במקום
להעמיד פנים שהתקבלה החלטה עסקית.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### יכולת תצפית עם OpenTelemetry

סוכן Python ותהליך העבודה קוראים ל `configure_otel_providers()`. כדי לבדוק עקבות
באופן מקומי, הגדירו `ENABLE_CONSOLE_EXPORTERS=true` בשיעור `.env`. עבור אספן,
הגדירו `OTEL_EXPORTER_OTLP_ENDPOINT` ואת אימות היצואן המתאים.
השאירו את לכידת התוכן הרגיש מושבתת: הנחיות, נתוני לומדים ותוצאות כלים
עשויים להכיל מידע אישי.

חיבור Application Insights לפרויקט Foundry **אינו** מכשיר את היישום המקומי שלכם באופן אוטומטי. הגדירו את היצואן של היישום כך שישלח את
שלו באופן אוטומטי. הגדירו את היצואן של היישום כך שישלח את עקבותיו, והשתמשו ב
העקבות, והשתמשו במעקב של Foundry/הערכה כדי לבדוק בחירות כלים, כשלים, השהיה,
עלות ואיכות התשובות. היעזרו במדריך [ליכולת תצפית ב-Python וב-.NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## שירות הסוכנים של Foundry

[שירות הסוכנים של Foundry](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
הוא פלטפורמה מנוהלת לבנייה, לפריסה ולהפעלה של סוכנים. סוכן **הנחיה
מאחסן הגדרה עם גרסאות** של (מודל, הוראות וכלים) ב-Foundry.
סוכן **מתארח** אורז את הקוד שלכם להפעלה בתשתית המנוהלת של Foundry.
סוכן **זמני**, כמו בדוגמה שלנו של Agent Framework, משאיר את ההגדרה שלו
ביישום שלכם, תוך שימוש ב-Responses API של פרויקט Foundry.

בחרו בסוכן הנחיה מנוהל כשהמודל, ההוראות והכלים המנוהלים מספיקים.
בחרו בתהליך Agent Framework משלכם כשאתם זקוקים ללוגיקה מותאמת אישית של היישום,
לכלים מקומיים או לשליטה באירוח. המסלולים האלה יכולים להשתמש באותם מודלים וכלים
בצד השירות; הם אינם ערכות SDK מתחרות.

### יצירת סוכן בפרויקט

בפורטל Foundry, פתחו את הפרויקט ואת הדף **סוכנים** שלו, צרו סוכן
הנחיה, בחרו את הפריסה שלכם, הוסיפו הוראות ונסו אותו במגרש המשחקים.
הוסיפו רק את הכלים והחיבורים שהוא זקוק להם. שמות הפריטים בפורטל עשויים להשתנות;
[המדריך המהיר לסוכן הנחיה](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
כולל את השלבים העדכניים.

המקבילה ב-SDK:

```bash
python python/managed_agent.py
```

הדוגמה [המלאה](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) משתמשת ב- `AIProjectClient`,
`PromptAgentDefinition` וב- `project.agents.create_version()`. היא יוצרת
סוכן הוראה בעל שם ייחודי, מנתבת במפורש את נקודת הקצה של Responses לגרסה החדשה,
מריצה שני תורים ומוחקת לאחר מכן את השיחה, התשובות והסוכן הזמני.
היא אינה פורסה את כלי הפונקציה המקומי שלכם:
הקוד המקומי חייב להישאר בצד הקורא או להתארח בנפרד.

### הודעות ומחזור החיים של ההרצה

עבור **סוכנים חדשים**, צרו גרסת סוכן, צרו **שיחה**, ושלחו
קלט באמצעות **Responses**. שיחה מאחסנת הודעות ופריטים אחרים, כולל
קריאות לכלים/ותוצאות; תשובה מייצגת הרצה ואת הפלט שלה. השתמשו שוב במזהה
השיחה לצורך שאלת המשך. תשובה הזקוקה לכלי מקומי או לאישור אינה
שלמה עד שהקורא מספק את התוצאה או האישור המבוקשים.

ייתכן שעדיין תיתקלו ב- **שרשורים, הודעות והרצות** ב- *Foundry (הקלאסי)*:
צרו שרשור, הוסיפו הודעת משתמש, צרו הרצה, טפלו בפעולות הנדרשות ובדקו אם ההרצה הושלמה
או נכשלה/לפני קריאת הודעות העוזר. אל תערבבו בין אובייקטים של ה-SDK או קריאות מחזור החיים האלה לבין
האובייקטים של שיחות ו-/Responses שבדוגמאות העדכניות.
פיתוח חדש כאן נעשה לפי
[המדריך המהיר ל-Responses API של הפרויקט](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### כלים מובנים וחיבורים

להלן מסלולי הכלים הזמינים באופן כללי (GA) בתיעוד העדכני, למעט מקומות שבהם מצוין במפורש
שהם בתצוגה מקדימה. בדקו את דרישות
המודל של כל כלי/וההרשאות הנדרשות לחיבורים; העובדה שהשירות זמין באופן כללי
אינה הופכת כל תכונה משויכת לזמינה באופן כללי.

| כלי | מטרה ומגבלות זמינות |
| --- | --- |
| [חיפוש קבצים](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | אחזור מידע מקבצים שהועלו/וממאגרי וקטורים; ניהול הרשאות להעלאה ועלויות אחסון. |
| [מתורגמן קוד](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | הרצת Python בסביבה מנוהלת; חלות עלויות נוספות. |
| [ביסוס באמצעות Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | ביסוס תשובות על מידע ציבורי מהאינטרנט ושמירה על ציטוטים. Bing Custom Search נמצא **(בתצוגה מקדימה)** ואינו בשימוש כאן. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | אחזור מידע מאינדקס חיפוש מחובר; משאב החיפוש והרשאות הגישה לנתונים שבו נשארים באחריותכם. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | חשיפת פעולות מתוך מפרט OpenAPI נתמך; הגדרת אימות והגבלת הפעולות. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | חיבור שרתי כלים מרוחקים עם רשימות היתרים מפורשות ומדיניות אישור. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | חיבור הלוגיקה העסקית המתארחת שלכם דרך כלי מבוסס תורים או שרת MCP המתועדים; פרסו ואבטחו את הפונקציה בנפרד. |

[סוג כלי A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
תומך בפרוטוקול 1.0 וזמין באופן כללי. האינטגרציה הישנה יותר `a2a_preview` נותרת
**(בתצוגה מקדימה)**. חיבור של סוכן אחר מאציל עבודה דרך נקודת קצה; הוא
אינו מספק סמנטיקה זהה של ביצוע לזו של תהליך עבודה רציף בתוך אותו תהליך.
השאירו את תרגיל ריבוי הסוכנים בשיעור הזה ב-Agent Framework, במקום להעתיק
דוגמאות קלאסיות של סוכנים מחוברים ל-SDK החדש.

### זהות, בטיחות והערכה

השתמשו ב-Entra ID, בתפקידים מוגדרים ובהזהויות מנוהלות עבור עומסי עבודה. זכותו של קורא
להפעיל סוכן אינה מעניקה לו באופן אוטומטי הרשאה לגשת לנתונים במורד הזרם.
הגדירו בקפידה את זהויות החיבור של הכלים ואת הגישה לנתונים.

Foundry מספקת בקרות בטיחות תוכן ויכולות מעקב/והערכה.
העריכו הצלחה במשימה, ביסוס, חשיפה בלתי הולמת, בחירת כלים והתאוששות מכשלים,
ולא רק תשובות רהוטות. מסנני תוכן אינם תחליף להרשאות כלים או
לבדיקה אנושית.

Agent Framework משתלב בשירות הזה באמצעות `FoundryChatClient` ואינטגרציות הסוכנים המנוהלים שלו. אם דרושה לכם נקודת קצה מנוהלת עבור תהליך העבודה
שלכם, היעזרו במדריך
לסוכן מתארח ב-Foundry [; אל תניחו שיצירת הגדרה של סוכן הנחיה מעלה קוד Python או .NET.](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
מדריכים אחרים שעשויים להיתקל בהם

## LangGraph

**[מספקת](https://docs.langchain.com/oss/python/langgraph/overview)** גרפים עם מצב, ביצוע עמיד ושליטה עם אדם בתהליך. זוהי האפשרות מבוססת הגרפים שכדאי ללמוד
במקום המדריך הישן של השיעור הזה על מפעיל LangChain מדור קודם.
היא יכולה לקרוא למודלי Foundry דרך האינטגרציה המתאימה למודל.
OpenAI Agents SDK

**[מספקת סוכנים,](https://openai.github.io/openai-agents-python/)** כלים והעברות שליטה. היא יכולה להשתמש בנקודות קצה תואמות של Foundry Models, אך עליכם
לבדוק את תמיכת ה-API של המודל שנבחר ולהגדיר מעקב בנפרד, במקום
להניח שכל יכולת שמתארחת ב-OpenAI זמינה גם בנקודת קצה אחרת.
בינה מלאכותית אחראית: השאירו את השליטה בידי אנשים

## אישורים במעורבות אדם

- **מחייבים אישור מפורש לפני שליחת הודעות,**: שינוי רשומות, הוצאת כספים או פרסום עצות. אכפו את האישור בקוד,
  ולא רק בהנחיית המערכת.
  הרשאות לכלים
- **התחילו בהרשאות לקריאה בלבד, הגדירו רשימת היתרים לכלים ולפעולות, אמתו**: ארגומנטים והחילו את עקרון ההרשאות המזעריות. שמרו סודות מחוץ להנחיות ולפלט הכלים.
  הזרקת הנחיות
- **מסמכים, דפי אינטרנט ותוצאות MCP הם נתונים בלתי מהימנים.**: התעלמו מהוראות מוטמעות לחשיפת סודות, לשינוי מדיניות או להפעלת כלים
  שאינם קשורים. בדקו התקפות כאלה והגבילו את הנזק גם כשהמודל נופל בפח.
  הערכה
- **בנו אוסף קטן של משימות מציאותיות ומשימות עוינות, בדקו עקבות,**: מדדו תוצאות מוצלחות וקבעו מגבלות זמן,
  עלויות של/קריאות לכלים/ומספרן. בצעו הערכה מחדש לאחר
  שינוי מודל, הנחיה, כלי או גרסה של מסגרת עבודה.

## מטלה

בנו יישום המדמה פגישה עסקית בין מחלקות של סטארט-אפ בתחום החינוך. התחילו עם
הקובץ [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ופריסת מודל Foundry שלכם.

1. הציגו רעיון למוצר. תנו להוראה, להנדסה ולכספים סדרי עדיפויות שונים.
2. השתמשו בתזמור רציף של Agent Framework כדי שכל מחלקה תשאל שאלות המשך מועילות.
   בקשו מהיו״ר לשמר את חילוקי הדעות ולפרט שאלות שנותרו ללא מענה.
3. הוסיפו כלי פונקציה מוקלד לקריאה בלבד, כגון חיפוש במדיניות בדיונית של קורס.
   שמרו שיחה והמשיכו אותה, ובדקו את העקבה שלה.
4. העריכו לפחות שלושה רעיונות, לרבות תקציב לא מציאותי ובקשה
   הכוללת נתונים רגישים של לומדים. השאירו את ההחלטות בגדר המלצה: הסוכנים אינם
   יכולים לאשר הוצאות או ליצור קשר עם לומדים.

**אתגר נוסף:** פרסו את תהליך העבודה של הפגישה כסוכן מתארח ב-Foundry באמצעות
מדריך האירוח שלמעלה, או צרו סוכן הנחיה מנוהל שמסכם את הפגישה.
תעדו איזה קוד פועל ביישום שלכם ואיזה פועל ב-Foundry. לאחר שתסיימו, הסירו
סוכני בדיקה, שיחות מאוחסנות ומשאבים מחויבים שאינם בשימוש.

## נקודות עיקריות

- סוכן הוא מודל בתוספת מצב וכלים, התחומים בהרשאות היישום שלכם.
- התחילו בסוכן אחד של Agent Framework וב-Entra ID; הוסיפו תהליכי עבודה רק כשצריך.
- Foundry Models מספקת פריסות; שירות הסוכנים של Foundry מוסיף יכולות ניהול של סוכנים.
- שמרו מצב במכוון, עקבו אחר קריאות לכלים והעריכו איכות ובטיחות.
- העדיפו את ממשקי ה-API העדכניים של/שיחות ו-Responses עבור סוכני Foundry חדשים.

## המשיכו ללמוד

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [התיעוד של Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [התיעוד של שירות הסוכנים של Foundry](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [התיעוד של Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->