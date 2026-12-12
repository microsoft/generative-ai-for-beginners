# הכנת נתוני תמלול

סקריפטי הכנת נתוני התמלול מורידים תמלולים של סרטוני YouTube ומכינים אותם לשימוש בדוגמה Semantic Search with OpenAI Embeddings and Functions.

סקריפטי הכנת נתוני התמלול נבדקו במהדורות העדכניות ביותר של Windows 11, macOS Ventura ו-Ubuntu 22.04 (ואילך).

## יצירת משאבי Azure OpenAI Service הנדרשים

> [!IMPORTANT]
> אנו ממליצים לעדכן את Azure CLI לגרסה העדכנית ביותר כדי להבטיח תאימות ל-OpenAI
> עיינו ב [תיעוד](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. יצירת קבוצת משאבים

> [!NOTE]
> בהוראות אלה אנו משתמשים בקבוצת המשאבים בשם "semantic-video-search" באזור East US.
> אפשר לשנות את שם קבוצת המשאבים, אך בעת שינוי המיקום של המשאבים, 
> בדקו את [טבלת זמינות המודלים](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. יצירת משאב Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. קבלת נקודת הקצה והמפתחות לשימוש ביישום זה

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. פריסת המודלים הבאים:
   - `text-embedding-3-small` גרסה `1`, בשם `text-embedding-3-small`
   - `gpt-5-mini` בשם `gpt-5-mini`

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-5-mini \
    --model-name gpt-5-mini \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "Standard"
```

## תוכנות נדרשות

- [Python 3.12 ואילך](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); מומלץ להשתמש ב-Python 3.14.11 עבור סביבה חדשה.

## משתני סביבה

כדי להפעיל את סקריפטי הכנת נתוני תמלול YouTube נדרשים משתני הסביבה הבאים.

### ב-Windows

מומלץ להוסיף את המשתנים אל `user` משתני הסביבה.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` עבור [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### ב-Linux וב-macOS

מומלץ להוסיף את פקודות ה-export הבאות אל `~/.bashrc` או `~/.zshrc` קובץ.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## התקנת ספריות Python הנדרשות

סקריפטי הכנת הנתונים כלולים במאגר זה; אין צורך לשכפל מאגר דוגמה נפרד. משורש המאגר, היכנסו לתיקיית scripts וצרו סביבה וירטואלית.

ב-Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב-macOS וב-Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## הפעלת סקריפטי הכנת נתוני תמלול YouTube

הפעילו את הפקודה המתאימה למערכת ההפעלה שלכם מתוך התיקייה `08-building-search-applications/scripts` תיקייה. הסקריפטים קוראים ל-YouTube Data API ול-Azure OpenAI, והדבר עשוי להיות כרוך בחיובים.

### ב-Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### ב-macOS וב-Linux

```bash
./prepare_transcripts_ai_show.sh
```

אינדקס החיפוש לשלוש דקות נכתב אל `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->