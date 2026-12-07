# התקנה מקומית 🖥️

**השתמשו במדריך הזה אם אתם מעדיפים להריץ הכול במחשב הנייד שלכם.**   
יש לכם שתי אפשרויות: **(A) Python מקומי + סביבה וירטואלית** או **(B) מכל פיתוח של VS Code עם Docker**.  
בחרו באפשרות שנראית לכם פשוטה יותר—שתיהן מובילות לאותם שיעורים.

## 1.  דרישות מקדימות

| כלי               | גרסה / הערות                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (הורידו אותו מ־<https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) לדוגמאות TypeScript בשיעורים 6-9 ו־11 |
| **Git**            | העדכנית ביותר (כלולה ב־Xcode / Git for Windows / מנהל החבילות של Linux)                   |
| **VS Code**        | אופציונלי אך מומלץ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *רק* עבור אפשרות B. התקנה בחינם: <https://docs.docker.com/desktop/>                |

> 💡 **טיפ** – ודאו שהכלים מותקנים בטרמינל:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

עבור דוגמאות TypeScript, בדקו את `node --version` לפני התקנת התלויות. בכל תיקיית דוגמה, הריצו `npm ci`, `npm run build` ו־`npm start`. השאירו את מהדר TypeScript 5 הכלול: הדוגמאות משתמשות ב־`ts-node`, שדורש API של מהדר ש־TypeScript 7 אינו מספק.

## 2.  אפשרות A – Python מקומי (המהיר ביותר)

### שלב 1  שכפלו את המאגר הזה

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### שלב 2 צרו והפעילו סביבה וירטואלית

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ כעת שורת הפקודה אמורה להתחיל ב־(.venv)—המשמעות היא שאתם בתוך הסביבה.

### שלב 3 התקינו את התלויות

```bash
pip install -r requirements.txt
```

דלגו לסעיף 3 בנושא [מפתחות API](#3-add-your-api-keys)

## 2. אפשרות B – מכל פיתוח של VS Code (Docker)

הגדרנו את המאגר ואת הקורס הזה עם [מכל פיתוח](https://containers.dev?WT.mc_id=academic-105485-koreyst) הכולל סביבת ריצה אוניברסלית שתומכת בפיתוח ב־Python3, ב־.NET, ב־Node.js וב־Java. התצורה הקשורה לכך מוגדרת בקובץ `devcontainer.json` שנמצא בתיקיית `.devcontainer/` שבשורש המאגר הזה.

>**למה לבחור באפשרות הזאת?**
>סביבה זהה ל־Codespaces; אין סטייה בין התלויות.

### שלב 0 התקינו את התוספות

Docker Desktop – ודאו ש־```docker --version``` פועל.
ההרחבה VS Code Remote – Containers (מזהה: ms-vscode-remote.remote-containers).

### שלב 1 פתחו את המאגר ב־VS Code

קובץ ▸ פתיחת תיקייה…  → generative-ai-for-beginners

VS Code מזהה את .devcontainer/ ומציג בקשה.

### שלב 2 פתחו מחדש בתוך מכל

לחצו על “פתיחה מחדש בתוך מכל”. Docker יבנה את התמונה (≈ 3 דקות בפעם הראשונה).
כששורת הפקודה של הטרמינל מופיעה, אתם בתוך המכל.

## 2.  אפשרות C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) הוא מתקין קל משקל להתקנת [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python וכמה חבילות.
Conda עצמו הוא מנהל חבילות שמקל על הגדרה ומעבר בין [**סביבות וירטואליות**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) וחבילות שונות של Python. הוא גם שימושי להתקנת חבילות שאינן זמינות דרך `pip`.

### שלב 0  התקינו את Miniconda

עקבו אחר [מדריך ההתקנה של MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) כדי להגדיר אותו.

```bash
conda --version
```

### שלב 1 צרו סביבה וירטואלית

צרו קובץ סביבה חדש (*environment.yml*). אם אתם עובדים עם Codespaces, צרו אותו בתיקיית `.devcontainer`, כלומר `.devcontainer/environment.yml`.

### שלב 2  מלאו את קובץ הסביבה

הוסיפו את הקטע הבא ל־`environment.yml`

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### שלב 3 צרו את סביבת Conda

הריצו את הפקודות הבאות בשורת הפקודה/בטרמינל

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

עיינו ב[מדריך סביבות Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) אם נתקלתם בבעיות.

## 2  אפשרות D – Jupyter הקלאסי / Jupyter Lab (בדפדפן)

> **למי זה מתאים?**  
> לכל מי שאוהב את ממשק Jupyter הקלאסי או רוצה להריץ מחברות בלי VS Code.  

### שלב 1  ודאו ש־Jupyter מותקן

כדי להפעיל את Jupyter באופן מקומי, עברו לטרמינל/לשורת הפקודה, נווטו לתיקיית הקורס והריצו:

```bash
jupyter notebook
```

או

```bash
jupyterhub
```

הפעולה תפעיל מופע של Jupyter, וכתובת ה־URL לגישה אליו תוצג בחלון שורת הפקודה.

לאחר שתיכנסו לכתובת ה־URL, תראו את מתווה הקורס ותוכלו לנווט לכל קובץ `*.ipynb`. לדוגמה, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. הוסיפו את מפתחות ה־API שלכם

חשוב לשמור על בטיחות מפתחות ה־API שלכם כשבונים כל סוג של יישום. מומלץ לא לאחסן מפתחות API ישירות בקוד. העלאת הפרטים האלה למאגר ציבורי עלולה ליצור בעיות אבטחה ואף לגרור עלויות לא רצויות אם גורם זדוני ישתמש בהם.
לפניכם מדריך שלב אחר שלב ליצירת קובץ `.env` עבור Python ולהוספת פרטי הכניסה שלכם ל־Microsoft Foundry Models:

> **הערה:** מדריך זה משתמש ב־[Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [שיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) דורש Python 3.11+ ומשתמש באימות Microsoft Entra ID במקום במפתחות API של מודל; פעלו לפי הוראות ההגדרה שבשיעור עצמו. מעדיפים לעבוד באופן מלא במצב לא מקוון? ראו את [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **נווטו לתיקיית הפרויקט שלכם**: פתחו את הטרמינל או את שורת הפקודה ונווטו לתיקיית השורש של הפרויקט, שבה תרצו ליצור את קובץ `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **צרו את קובץ `.env`**: השתמשו בעורך הטקסט המועדף עליכם כדי ליצור קובץ חדש בשם `.env`. אם אתם משתמשים בשורת הפקודה, אפשר להשתמש ב־`touch` (במערכות מבוססות Unix) או ב־`echo` (ב־Windows):

   מערכות מבוססות Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ערכו את קובץ `.env`**: פתחו את קובץ `.env` בעורך טקסט (למשל VS Code, Notepad++ או כל עורך אחר). הוסיפו לקובץ את השורות הבאות והחליפו את מצייני המיקום בנקודת הקצה של פרויקט Microsoft Foundry ובמפתח ה־API שלכם:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **שמרו את הקובץ**: שמרו את השינויים וסגרו את עורך הטקסט.

5. **התקינו את `python-dotenv`**: אם עדיין לא עשיתם זאת, תצטרכו להתקין את החבילה `python-dotenv` כדי לטעון משתני סביבה מקובץ `.env` ליישום Python שלכם. אפשר להתקין אותה באמצעות `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **טענו משתני סביבה בסקריפט Python שלכם**: בסקריפט Python שלכם, השתמשו בחבילה `python-dotenv` כדי לטעון את משתני הסביבה מקובץ `.env`:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

זה הכול! יצרתם בהצלחה קובץ `.env`, הוספתם אליו את פרטי הכניסה שלכם ל־Microsoft Foundry Models וטענתם אותם ליישום Python שלכם.

🔐 לעולם אל תעלו את .env למאגר—הוא כבר מופיע ב־.gitignore.
ההוראות המלאות לכל ספק מופיעות ב־[`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. מה הלאה?

| אני רוצה…          | עברו אל…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| להתחיל את שיעור 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| להגדיר ספק LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| לפגוש לומדים אחרים | [הצטרפו ל־Discord שלנו](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. פתרון בעיות

| תסמין                                   | פתרון                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | הוסיפו את Python ל־PATH או פתחו מחדש את הטרמינל לאחר ההתקנה            |
| `pip` לא מצליח לבנות wheels (Windows)       | `pip install --upgrade pip setuptools wheel` ואז נסו שוב.        |
| `ModuleNotFoundError: dotenv`             | הריצו `pip install -r requirements.txt` (הסביבה לא הותקנה).   |
| בניית Docker נכשלת עם *No space left*        | Docker Desktop ▸ *הגדרות* ▸ *משאבים* → הגדילו את שטח הדיסק. |
| VS Code ממשיך לבקש פתיחה מחדש         | ייתכן ששתי האפשרויות פעילות; בחרו אחת (venv **או** מכל)|
| שגיאות OpenAI 401 / 429                   | בדקו את הערך של `OPENAI_API_KEY` / מגבלות קצב הבקשות.             |
| שגיאות בשימוש ב־Conda                        | התקינו את ספריות Microsoft AI באמצעות `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->