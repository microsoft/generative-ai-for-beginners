# הכנת נתוני תמלול

הסקריפטים להכנת נתוני תמלול מורידים תמלילים של סרטוני YouTube ומכינים אותם לשימוש בדוגמה של חיפוש סמנטי באמצעות הטמעות ופונקציות של OpenAI.

הסקריפטים להכנת נתוני תמלול נבדקו במהדורות העדכניות ביותר של Windows 11, macOS Ventura ו-Ubuntu 22.04 (ומעלה).

## יצירת משאבי Azure OpenAI Service הנדרשים

> [!IMPORTANT]
> מומלץ לעדכן את Azure CLI לגרסה העדכנית ביותר כדי להבטיח תאימות ל-OpenAI
> עיינו ב [תיעוד](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. צרו קבוצת משאבים

> [!NOTE]
> בהוראות האלה נשתמש בקבוצת המשאבים בשם "semantic-video-search" באזור East US.
> אפשר לשנות את שם קבוצת המשאבים, אך כשמשנים את המיקום של המשאבים, 
> בדקו את [טבלת זמינות המודלים](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. צרו משאב של Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. אחזרו את נקודת הקצה ואת המפתחות לשימוש ביישום הזה

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. פרסו את המודלים הבאים:
   - `text-embedding-3-small` גרסה `1`, בשם `text-embedding-3-small`
   - `gpt-6-luna` גרסה `2026-09-22`, בשם `gpt-6-luna`; בדקו תחילה את [סקירת מחזור החיים של הספק](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ואת הזמינות האזורית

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
    --deployment-name gpt-6-luna \
    --model-name gpt-6-luna \
    --model-version "2026-09-22" \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "GlobalStandard"
```

## תוכנות נדרשות

- [Python 3.12 ואילך](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); מומלץ להשתמש ב-Python 3.14.11 בסביבה חדשה.

## משתני סביבה

משתני הסביבה הבאים נדרשים להפעלת הסקריפטים להכנת נתוני תמלול של YouTube.

### ב-Windows

מומלץ להוסיף את המשתנים אל `user` משתני הסביבה.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` עבור [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### ב-Linux וב-macOS

מומלץ להוסיף את פקודות הייצוא הבאות אל `~/.bashrc` או `~/.zshrc` קובץ.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## התקנת ספריות Python הנדרשות

הסקריפטים להכנת הנתונים כלולים במאגר הזה; אין צורך לשכפל מאגר דוגמה נפרד. משורש המאגר, היכנסו לתיקיית הסקריפטים וצרו סביבה וירטואלית.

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

## הפעלת הסקריפטים להכנת נתוני תמלול של YouTube

הפעילו את הפקודה המתאימה למערכת ההפעלה שלכם מתוך תיקיית `08-building-search-applications/scripts` . הסקריפטים משתמשים ב-YouTube Data API וב-Azure OpenAI, והשימוש בהם עשוי להיות כרוך בתשלום.

### ב-Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### ב-macOS וב-Linux

```bash
./prepare_transcripts_ai_show.sh
```

אינדקס החיפוש של שלוש הדקות נכתב אל `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->