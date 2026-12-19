# בניית יישומי חיפוש

[![מבוא לבינה מלאכותית יוצרת ולמודלי שפה גדולים](../../../translated_images/he/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _לחצו על התמונה שלמעלה כדי לצפות בסרטון של השיעור הזה_

מודלי שפה גדולים הם הרבה יותר מצ'אטבוטים ומיצירת טקסט. אפשר גם לבנות יישומי חיפוש באמצעות Embeddings. Embeddings הם ייצוגים מספריים של נתונים, המכונים גם וקטורים, ואפשר להשתמש בהם לחיפוש סמנטי בנתונים.

בשיעור הזה תבנו יישום חיפוש עבור הסטארטאפ החינוכי שלנו. הסטארטאפ שלנו הוא ארגון ללא מטרות רווח שמספק חינוך חינם לתלמידים במדינות מתפתחות. לסטארטאפ שלנו יש מספר רב של סרטוני YouTube שהתלמידים יכולים להיעזר בהם כדי ללמוד על בינה מלאכותית. הסטארטאפ שלנו רוצה לבנות יישום חיפוש שיאפשר לתלמידים לחפש סרטון YouTube באמצעות הקלדת שאלה.

לדוגמה, תלמיד עשוי להקליד 'מהן מחברות Jupyter?' או 'מה זה Azure ML', ויישום החיפוש יחזיר רשימה של סרטוני YouTube שרלוונטיים לשאלה. יתרה מזאת, יישום החיפוש יחזיר קישור לנקודה בסרטון שבה נמצאת התשובה לשאלה.

## מבוא

בשיעור הזה נעסוק בנושאים הבאים:

- חיפוש סמנטי לעומת חיפוש לפי מילות מפתח.
- מהם Embeddings של טקסט.
- יצירת אינדקס של Embeddings של טקסט.
- חיפוש באינדקס של Embeddings של טקסט.

## מטרות הלמידה

לאחר השלמת השיעור הזה תוכלו:

- להבחין בין חיפוש סמנטי לחיפוש לפי מילות מפתח.
- להסביר מהם Embeddings של טקסט.
- ליצור יישום שמשתמש ב-Embeddings לחיפוש בנתונים.

## למה לבנות יישום חיפוש?

יצירת יישום חיפוש תעזור לכם להבין כיצד להשתמש ב-Embeddings כדי לחפש בנתונים. תלמדו גם כיצד לבנות יישום חיפוש שיוכל לשמש תלמידים למציאת מידע במהירות.

השיעור כולל אינדקס Embedding של תמלילי סרטוני YouTube מערוץ [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) של YouTube. AI Show הוא ערוץ YouTube שמלמד על בינה מלאכותית ולמידת מכונה. אינדקס ה-Embedding מכיל את ה-Embeddings של כל תמלילי סרטוני YouTube עד אוקטובר 2023. תשתמשו באינדקס ה-Embedding כדי לבנות יישום חיפוש עבור הסטארטאפ שלנו. יישום החיפוש מחזיר קישור לנקודה בסרטון שבה נמצאת התשובה לשאלה. זוהי דרך מצוינת לתלמידים למצוא במהירות את המידע הדרוש להם.

הנה דוגמה לשאילתה סמנטית עבור השאלה 'האם אפשר להשתמש ב-rstudio עם azure ml?'. בדקו את כתובת ה-YouTube ותראו שהיא מכילה חותמת זמן שמובילה אתכם לנקודה בסרטון שבה נמצאת התשובה לשאלה.

![שאילתה סמנטית עבור השאלה "האם אפשר להשתמש ב-rstudio עם Azure ML"](../../../translated_images/he/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## מהו חיפוש סמנטי?

אולי אתם תוהים עכשיו, מהו חיפוש סמנטי? חיפוש סמנטי הוא שיטת חיפוש שמשתמשת בסמנטיקה, או במשמעות, של המילים בשאילתה כדי להחזיר תוצאות רלוונטיות.

הנה דוגמה לחיפוש סמנטי. נניח שאתם רוצים לקנות מכונית. אולי תחפשו 'מכונית החלומות שלי'; חיפוש סמנטי מבין שאתם לא `dreaming` מחפשים מכונית, אלא רוצים לקנות את המכונית `ideal` שלכם. חיפוש סמנטי מבין את הכוונה שלכם ומחזיר תוצאות רלוונטיות. החלופה היא `keyword search` חיפוש מילולי אחר חלומות על מכוניות, שלעתים קרובות מחזיר תוצאות לא רלוונטיות.

## מהם Embeddings של טקסט?

[Embeddings של טקסט](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) הם שיטת ייצוג טקסט שמשמשת ב- [עיבוד שפה טבעית](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Embeddings של טקסט הם ייצוגים מספריים סמנטיים של טקסט. משתמשים ב-Embeddings כדי לייצג נתונים באופן שמכונה יכולה להבין בקלות. יש מודלים רבים ליצירת Embeddings של טקסט; בשיעור הזה נתמקד ביצירת Embeddings באמצעות מודל ה-Embedding של OpenAI.

הנה דוגמה: דמיינו שהטקסט הבא מופיע בתמליל של אחד הפרקים בערוץ YouTube של AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

נעביר את הטקסט ל-OpenAI Embedding API, והוא יחזיר את ה-Embedding הבא, המורכב מ-1536 מספרים, כלומר וקטור. כל מספר בווקטור מייצג היבט אחר של הטקסט. לשם הקיצור, הנה 10 המספרים הראשונים בווקטור.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## איך נוצר אינדקס ה-Embedding?

אינדקס ה-Embedding של השיעור הזה נוצר באמצעות סדרה של סקריפטים ב-Python. את הסקריפטים וההוראות תמצאו ב- [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) בתיקיית 'scripts` של השיעור הזה. אין צורך להריץ את הסקריפטים האלה כדי להשלים את השיעור, כי אינדקס ה-Embedding מסופק לכם.

הסקריפטים מבצעים את הפעולות הבאות:

1. התמליל של כל סרטון YouTube ברשימת ההשמעה של [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) מורד.
2. באמצעות [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), נעשה ניסיון לחלץ את שם הדובר מתוך שלוש הדקות הראשונות של תמליל YouTube. שם הדובר של כל סרטון נשמר באינדקס ה-Embedding בשם `embedding_index_3m.json`.
3. לאחר מכן, טקסט התמליל מחולק למקטעים של **3 דקות**. המקטע כולל כ-20 מילים חופפות מהמקטע הבא, כדי לוודא שה-Embedding של המקטע אינו נקטע ולספק הקשר טוב יותר לחיפוש.
4. לאחר מכן, כל מקטע טקסט נשלח ל-OpenAI Chat API כדי לסכם אותו ב-60 מילים. הסיכום נשמר גם הוא באינדקס ה-Embedding `embedding_index_3m.json`.
5. לבסוף, טקסט המקטע נשלח ל-OpenAI Embedding API. ה-Embedding API מחזיר וקטור של 1536 מספרים שמייצגים את המשמעות הסמנטית של המקטע. המקטע והווקטור של OpenAI Embedding נשמרים באינדקס Embedding `embedding_index_3m.json`.

### מסדי נתונים וקטוריים

לשם פשטות השיעור, אינדקס ה-Embedding נשמר בקובץ JSON בשם `embedding_index_3m.json` ונטען לתוך Pandas DataFrame. עם זאת, בסביבת ייצור, אינדקס ה-Embedding יישמר במסד נתונים וקטורי כגון [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), אם למנות כמה דוגמאות.

## הבנת דמיון קוסינוס

למדנו על Embeddings של טקסט. השלב הבא הוא ללמוד כיצד להשתמש בהם כדי לחפש בנתונים, ובפרט למצוא את ה-Embeddings הדומים ביותר לשאילתה נתונה באמצעות דמיון קוסינוס.

### מהו דמיון קוסינוס?

דמיון קוסינוס הוא מדד לדמיון בין שני וקטורים. ייתכן שתשמעו גם את המונח `nearest neighbor search`. כדי לבצע חיפוש באמצעות דמיון קוסינוס, צריך _לייצג כווקטור_ את _טקסט השאילתה_ באמצעות OpenAI Embedding API. לאחר מכן, חשבו את _דמיון הקוסינוס_ בין וקטור השאילתה לבין כל וקטור באינדקס ה-Embedding. זכרו, באינדקס ה-Embedding יש וקטור לכל מקטע טקסט מתמלילי סרטוני YouTube. לבסוף, מיינו את התוצאות לפי דמיון קוסינוס, ומקטעי הטקסט בעלי דמיון הקוסינוס הגבוה ביותר הם הדומים ביותר לשאילתה.

מבחינה מתמטית, דמיון קוסינוס מודד את הקוסינוס של הזווית בין שני וקטורים המוטלים במרחב רב-ממדי. מדד זה מועיל משום שגם אם המרחק האוקלידי בין שני מסמכים גדול בגלל גודלם, עדיין יכולה להיות ביניהם זווית קטנה יותר ולכן דמיון הקוסינוס שלהם יהיה גבוה יותר. למידע נוסף על משוואות של דמיון קוסינוס, ראו [דמיון קוסינוס](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## בניית יישום החיפוש הראשון שלכם

כעת נלמד כיצד לבנות יישום חיפוש באמצעות Embeddings. היישום יאפשר לתלמידים לחפש סרטון באמצעות הקלדת שאלה. הוא יחזיר רשימה של סרטונים שרלוונטיים לשאלה, וכן קישור לנקודה בסרטון שבה נמצאת התשובה לשאלה.

השתמשו ב-Python 3.12 ואילך לפתרון הזה; מומלץ להשתמש ב-Python 3.14.11 עבור סביבה חדשה. פעלו לפי [מדריך ההתקנה המקומית](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) ב-Windows,‏ macOS או Linux, והתקינו את הדרישות של השיעור הזה בסביבה נפרדת.

## משימה — בניית יישום חיפוש שיאפשר לתלמידים

הצגנו את הסטארטאפ שלנו בתחילת השיעור. עכשיו הגיע הזמן לאפשר לתלמידים לבנות יישום חיפוש עבור ההערכות שלהם.

במשימה הזאת תיצרו את שירותי Azure OpenAI שישמשו לבניית יישום החיפוש. תיצרו את שירותי Azure OpenAI הבאים. כדי להשלים את המשימה הזאת תצטרכו מינוי Azure.

### הפעלת Azure Cloud Shell

1. היכנסו אל [פורטל Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. בחרו בסמל Cloud Shell בפינה הימנית העליונה של פורטל Azure.
3. בחרו באפשרות **Bash** כסוג הסביבה.

#### יצירת קבוצת משאבים

> בהוראות האלה אנו משתמשים בקבוצת המשאבים בשם "semantic-video-search" באזור East US.
> אפשר לשנות את שם קבוצת המשאבים, אבל אם משנים את המיקום של המשאבים,
> בדקו את [טבלת זמינות המודלים](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### יצירת משאב Azure OpenAI Service

ב-Azure Cloud Shell, הריצו את הפקודה הבאה כדי ליצור משאב Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### קבלת נקודת הקצה והמפתחות לשימוש ביישום הזה

ב-Azure Cloud Shell, הריצו את הפקודות הבאות כדי לקבל את נקודת הקצה והמפתחות של משאב Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### פריסת מודל ה-Embedding של OpenAI

ב-Azure Cloud Shell, הריצו את הפקודה הבאה כדי לפרוס את מודל ה-Embedding של OpenAI.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## פתרון

פתחו את [מחברת הפתרון](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) ב-GitHub Codespaces ופעלו לפי ההוראות שבמחברת Jupyter.

בעת הרצת המחברת תתבקשו להזין שאילתה. תיבת הקלט תיראה כך:

![תיבת קלט שבה המשתמש מזין שאילתה](../../../translated_images/he/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## עבודה טובה! המשיכו ללמוד

לאחר השלמת השיעור הזה, עיינו ב [אוסף הלמידה בנושא בינה מלאכותית יוצרת](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להעמיק את הידע שלכם בבינה מלאכותית יוצרת!

עברו לשיעור 9, שבו נלמד כיצד [לבנות יישומים ליצירת תמונות](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->