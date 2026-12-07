# הכנת נתוני תמלול

סקריפטים להכנת נתוני התמלול מורידים תמלילים של סרטוני YouTube ומכינים אותם לשימוש בדוגמה של חיפוש סמנטי באמצעות הטמעות ופונקציות של OpenAI.

סקריפטים להכנת נתוני התמלול נבדקו בגרסאות האחרונות של Windows 11, macOS Ventura ו-Ubuntu 22.04 (ומעלה).

## יצירת משאבי Azure OpenAI Service הדרושים

> [!IMPORTANT]
> מומלץ לעדכן את Azure CLI לגרסה העדכנית ביותר כדי להבטיח תאימות ל-OpenAI
> ראו [תיעוד](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. צרו קבוצת משאבים

> [!NOTE]
> בהוראות האלה אנחנו משתמשים בקבוצת המשאבים בשם "semantic-video-search" באזור East US.
> אפשר לשנות את שם קבוצת המשאבים, אך בעת שינוי המיקום של המשאבים,
> בדקו את [טבלת זמינות המודלים](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. צרו משאב Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. אחזרו את נקודת הקצה והמפתחות לשימוש ביישום הזה

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. פרסו את המודלים הבאים:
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

## תוכנות דרושות

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) ומעלה

## משתני סביבה

משתני הסביבה הבאים דרושים להפעלת סקריפטים להכנת נתוני תמלול של YouTube.

### ב-Windows

מומלץ להוסיף את המשתנים למשתני הסביבה של `user`.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` עבור [USER] > `New`.

```text
AZURE_OPENAI_API_KEY  \<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT \<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME \<your Azure OpenAI Service model deployment name>
GOOGLE_DEVELOPER_API_KEY = \<your Google developer API key>
```

<!-- You can add the environment variables to your PowerShell profile.

```powershell
$env:AZURE_OPENAI_API_KEY = "<your Azure OpenAI Service API key>"
$env:AZURE_OPENAI_ENDPOINT = "<your Azure OpenAI Service endpoint>"
$env:AZURE_OPENAI_MODEL_DEPLOYMENT_NAME = "<your Azure OpenAI Service model deployment name>"
$env:GOOGLE_DEVELOPER_API_KEY = "<your Google developer API key>"
``` -->

### ב-Linux וב-macOS

מומלץ להוסיף את הפקודות הבאות לקובץ `~/.bashrc` או `~/.zshrc`.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## התקנת ספריות Python הדרושות

1. התקינו את [לקוח git](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) אם הוא עדיין לא מותקן.
1. בחלון `Terminal`, שכפלו את הדוגמה לתיקיית המאגר המועדפת עליכם.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. נווטו לתיקייה `data_prep`.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. צרו סביבה וירטואלית של Python.

    ב-Windows:

    ```powershell
    python -m venv .venv
    ```

    ב-macOS וב-Linux:

    ```bash
    python3 -m venv .venv
    ```

1. הפעילו את הסביבה הווירטואלית של Python.

   ב-Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   ב-macOS וב-Linux:

   ```bash
   source .venv/bin/activate
   ```

1. התקינו את הספריות הדרושות.

   ב-Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   ב-macOS וב-Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## הפעלת סקריפטים להכנת נתוני תמלול של YouTube

### ב-Windows

```powershell
.\transcripts_prepare.ps1
```

### ב-macOS וב-Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->