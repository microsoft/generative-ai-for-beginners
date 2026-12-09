# בניית יישומי חיפוש

[![מבוא לבינה מלאכותית גנרטיבית ולמודלי שפה גדולים](../../../translated_images/he/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _לחצו על התמונה שלמעלה כדי לצפות בסרטון של השיעור הזה_

יש ב-LLMs יותר מאשר צ'אטבוטים ויצירת טקסט. אפשר גם לבנות יישומי חיפוש באמצעות Embeddings. Embeddings הם ייצוגים מספריים של נתונים, המכונים גם וקטורים, וניתן להשתמש בהם לחיפוש סמנטי בנתונים.

בשיעור הזה תבנו יישום חיפוש עבור מיזם החינוך שלנו. המיזם שלנו הוא ארגון ללא מטרות רווח שמספק חינוך חינם לתלמידים במדינות מתפתחות. למיזם שלנו יש מספר רב של סרטוני YouTube שהתלמידים יכולים להשתמש בהם כדי ללמוד על AI. המיזם שלנו רוצה לבנות יישום חיפוש שיאפשר לתלמידים לחפש סרטון YouTube על ידי הקלדת שאלה.

לדוגמה, תלמיד עשוי להקליד 'מהם Jupyter Notebooks?' או 'מה זה Azure ML', ויישום החיפוש יחזיר רשימה של סרטוני YouTube שרלוונטיים לשאלה. יתרה מכך, יישום החיפוש יחזיר קישור למקום בסרטון שבו נמצאת התשובה לשאלה.

## מבוא

בשיעור הזה נעסוק בנושאים הבאים:

- חיפוש סמנטי לעומת חיפוש לפי מילות מפתח.
- מהם Text Embeddings.
- יצירת אינדקס Text Embeddings.
- חיפוש באינדקס Text Embeddings.

## מטרות למידה

לאחר השלמת השיעור הזה, תוכלו:

- להסביר את ההבדל בין חיפוש סמנטי לחיפוש לפי מילות מפתח.
- להסביר מהם Text Embeddings.
- ליצור יישום המשתמש ב-Embeddings כדי לחפש נתונים.

## למה לבנות יישום חיפוש?

יצירת יישום חיפוש תעזור לכם להבין כיצד להשתמש ב-Embeddings כדי לחפש נתונים. תלמדו גם כיצד לבנות יישום חיפוש שתלמידים יוכלו להשתמש בו כדי למצוא מידע במהירות.

השיעור כולל אינדקס Embedding של התמלילים מערוץ YouTube של Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1). AI Show הוא ערוץ YouTube שמלמד על AI ולמידת מכונה. אינדקס ה-Embedding מכיל את ה-Embeddings עבור כל אחד מתמלילי YouTube עד אוקטובר 2023. תשתמשו באינדקס ה-Embedding כדי לבנות יישום חיפוש עבור המיזם שלנו. יישום החיפוש מחזיר קישור למקום בסרטון שבו נמצאת התשובה לשאלה. זו דרך נהדרת לתלמידים למצוא במהירות את המידע הדרוש להם.

להלן דוגמה לשאילתה סמנטית עבור השאלה 'האם אפשר להשתמש ב-rstudio עם azure ml?'. בדקו את כתובת ה-URL של YouTube, ותראו שהיא מכילה חותמת זמן שמובילה אתכם למקום בסרטון שבו נמצאת התשובה לשאלה.

![שאילתה סמנטית עבור השאלה "האם אפשר להשתמש ב-rstudio עם Azure ML"](../../../translated_images/he/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## מהו חיפוש סמנטי?

אתם אולי תוהים עכשיו, מהו חיפוש סמנטי? חיפוש סמנטי הוא טכניקת חיפוש שמשתמשת בסמנטיקה, או במשמעות, של המילים בשאילתה כדי להחזיר תוצאות רלוונטיות.

הנה דוגמה לחיפוש סמנטי. נניח שחיפשתם מכונית לקנייה, אולי תחפשו 'מכונית החלומות שלי'. חיפוש סמנטי מבין שאתם לא `dreaming` על מכונית, אלא מחפשים לקנות את מכונית ה-`ideal` שלכם. חיפוש סמנטי מבין את הכוונה שלכם ומחזיר תוצאות רלוונטיות. החלופה היא `keyword search`, שיחפש פשוטו כמשמעו חלומות על מכוניות ולעיתים קרובות יחזיר תוצאות לא רלוונטיות.

## מהם Text Embeddings?

[Text embeddings](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) הם טכניקה לייצוג טקסט שמשמשת ב-[עיבוד שפה טבעית](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Text embeddings הם ייצוגים סמנטיים מספריים של טקסט. משתמשים ב-Embeddings כדי לייצג נתונים באופן שקל למכונה להבין. ישנם מודלים רבים ליצירת text embeddings. בשיעור הזה נתמקד ביצירת embeddings באמצעות מודל ה-Embedding של OpenAI.

הנה דוגמה. דמיינו שהטקסט הבא מופיע בתמליל מאחד הפרקים בערוץ YouTube של AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

נעביר את הטקסט ל-OpenAI Embedding API והוא יחזיר את ה-embedding הבא, שמורכב מ-1536 מספרים, כלומר וקטור. כל מספר בווקטור מייצג היבט אחר של הטקסט. לשם הקיצור, הנה 10 המספרים הראשונים בווקטור.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## כיצד נוצר אינדקס ה-Embedding?

אינדקס ה-Embedding של השיעור הזה נוצר באמצעות סדרה של סקריפטים ב-Python. את הסקריפטים וההוראות תמצאו בקובץ [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) שבתיקייה 'scripts` של השיעור הזה. אינכם צריכים להריץ את הסקריפטים האלה כדי להשלים את השיעור, כי אינדקס ה-Embedding מסופק לכם.

הסקריפטים מבצעים את הפעולות הבאות:

1. מורידים את התמליל של כל סרטון YouTube ברשימת ההשמעה [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1).
2. באמצעות [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), נעשה ניסיון לחלץ את שם הדובר משלוש הדקות הראשונות של תמליל YouTube. שם הדובר של כל סרטון נשמר באינדקס ה-Embedding בשם `embedding_index_3m.json`.
3. לאחר מכן, טקסט התמליל מחולק ל-**קטעי טקסט בני 3 דקות**. כל קטע כולל כ-20 מילים חופפות מהקטע הבא, כדי להבטיח שה-Embedding של הקטע לא ייקטע וכדי לספק הקשר חיפוש טוב יותר.
4. לאחר מכן, כל קטע טקסט מועבר ל-OpenAI Chat API כדי לסכם את הטקסט ב-60 מילים. הסיכום נשמר גם הוא באינדקס ה-Embedding `embedding_index_3m.json`.
5. לבסוף, טקסט הקטע מועבר ל-OpenAI Embedding API. ה-Embedding API מחזיר וקטור של 1536 מספרים שמייצגים את המשמעות הסמנטית של הקטע. הקטע והווקטור של OpenAI Embedding נשמרים באינדקס Embedding `embedding_index_3m.json`.

### מסדי נתונים וקטוריים

כדי לפשט את השיעור, אינדקס ה-Embedding מאוחסן בקובץ JSON בשם `embedding_index_3m.json` ונטען ל-Pandas DataFrame. עם זאת, בסביבת ייצור, אינדקס ה-Embedding היה מאוחסן במסד נתונים וקטורי כגון [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), אם למנות כמה.

## הבנת דמיון קוסינוס

למדנו על text embeddings. השלב הבא הוא ללמוד כיצד להשתמש ב-text embeddings כדי לחפש נתונים, ובפרט למצוא את ה-embeddings הדומים ביותר לשאילתה נתונה באמצעות דמיון קוסינוס.

### מהו דמיון קוסינוס?

דמיון קוסינוס הוא מדד לדמיון בין שני וקטורים; ייתכן שתשמעו שמכנים אותו גם `nearest neighbor search`. כדי לבצע חיפוש לפי דמיון קוסינוס, עליכם לבצע _vectorize_ לטקסט ה-_query_ באמצעות OpenAI Embedding API. לאחר מכן חשבו את _cosine similarity_ בין וקטור השאילתה לבין כל וקטור באינדקס ה-Embedding. זכרו שבאינדקס ה-Embedding יש וקטור לכל קטע טקסט מתמלילי YouTube. לבסוף, מיינו את התוצאות לפי דמיון קוסינוס, וקטעי הטקסט בעלי דמיון הקוסינוס הגבוה ביותר יהיו הדומים ביותר לשאילתה.

מנקודת מבט מתמטית, דמיון קוסינוס מודד את הקוסינוס של הזווית בין שני וקטורים המוטלים במרחב רב-ממדי. המדידה הזאת מועילה, מכיוון שגם אם שני מסמכים רחוקים זה מזה לפי המרחק האוקלידי בגלל הגודל שלהם, עדיין עשויה להיות ביניהם זווית קטנה יותר ולכן דמיון קוסינוס גבוה יותר. למידע נוסף על משוואות דמיון קוסינוס, ראו [Cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## בניית יישום החיפוש הראשון שלכם

כעת נלמד כיצד לבנות יישום חיפוש באמצעות Embeddings. יישום החיפוש יאפשר לתלמידים לחפש סרטון באמצעות הקלדת שאלה. יישום החיפוש יחזיר רשימה של סרטונים שרלוונטיים לשאלה. יישום החיפוש יחזיר גם קישור למקום בסרטון שבו נמצאת התשובה לשאלה.

הפתרון נבנה ונבדק ב-Windows 11, ב-macOS וב-Ubuntu 22.04 באמצעות Python 3.10 ואילך. אפשר להוריד את Python מאתר [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## משימה - בניית יישום חיפוש שיאפשר לתלמידים

הצגנו את המיזם שלנו בתחילת השיעור. כעת הגיע הזמן לאפשר לתלמידים לבנות יישום חיפוש עבור ההערכות שלהם.

במשימה הזאת תיצרו את שירותי Azure OpenAI שישמשו לבניית יישום החיפוש. תיצרו את שירותי Azure OpenAI הבאים. כדי להשלים את המשימה הזאת תזדקקו למינוי Azure.

### הפעלת Azure Cloud Shell

1. היכנסו אל [פורטל Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. בחרו בסמל Cloud Shell בפינה הימנית העליונה של פורטל Azure.
3. בחרו **Bash** כסוג הסביבה.

#### יצירת קבוצת משאבים

> בהוראות האלה אנחנו משתמשים בקבוצת המשאבים בשם "semantic-video-search" במזרח ארה"ב.
> תוכלו לשנות את שם קבוצת המשאבים, אך אם תשנו את המיקום של המשאבים,
> בדקו את [טבלת זמינות המודלים](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### יצירת משאב Azure OpenAI Service

מתוך Azure Cloud Shell, הריצו את הפקודה הבאה כדי ליצור משאב Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### קבלת נקודת הקצה והמפתחות לשימוש ביישום הזה

מתוך Azure Cloud Shell, הריצו את הפקודות הבאות כדי לקבל את נקודת הקצה והמפתחות עבור משאב Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### פריסת מודל ה-OpenAI Embedding

מתוך Azure Cloud Shell, הריצו את הפקודה הבאה כדי לפרוס את מודל ה-OpenAI Embedding.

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

פתחו את [מחברת הפתרון](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) ב-GitHub Codespaces ופעלו לפי ההוראות במחברת Jupyter.

כשתריצו את המחברת, תתבקשו להזין שאילתה. תיבת הקלט תיראה כך:

![תיבת הקלט שבה המשתמש מזין שאילתה](../../../translated_images/he/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## עבודה נהדרת! המשיכו ללמוד

לאחר השלמת השיעור הזה, בקרו ב[אוסף הלמידה בנושא בינה מלאכותית גנרטיבית](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להעמיק את הידע שלכם בבינה מלאכותית גנרטיבית!

עברו לשיעור 9, שבו נלמד כיצד [לבנות יישומים ליצירת תמונות](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->