# הגדרה מקומית 🖥️

**השתמשו במדריך הזה אם אתם מעדיפים להריץ הכול במחשב הנייד שלכם.**   
יש לכם שתי אפשרויות: **(א׳) Python מקורי + סביבה וירטואלית** או **(ב׳) מכל Dev Container של VS Code עם Docker**.  
בחרו באפשרות שנוחה לכם יותר — שתיהן מובילות לאותם שיעורים.

## 1. דרישות מקדימות

| כלי               | גרסה / הערות                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) מומלצת; נדרשת לפחות Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) לדוגמאות TypeScript בשיעורים 6–9 ו-11 |
| **Git**            | העדכנית ביותר (כלול עם Xcode / Git for Windows / מנהל החבילות של Linux)                   |
| **VS Code**        | לא חובה, אך מומלץ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *רק* עבור אפשרות ב׳. התקנה בחינם: <https://docs.docker.com/desktop/>                |

> 💡 **טיפ** – ודאו שהכלים זמינים במסוף:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

בדוגמאות TypeScript, בדקו `node --version` לפני התקנת התלויות. בכל תיקיית דוגמה הריצו `npm ci`, `npm run build`, וכן `npm start`. השאירו את מהדר TypeScript 5 הכלול: הדוגמאות משתמשות ב- `ts-node`, שדורש API של מהדר שאינו זמין ב-TypeScript 7.

Python 3.14 מקבלת תיקוני באגים ותיקוני אבטחה מפרויקט Python. Python
3.12 ו-3.13 ממשיכות לקבל תיקוני אבטחה, אך אינן נקודת ההתחלה המומלצת
לסביבה חדשה. בדקו את [סטטוס הגרסאות של Python](https://devguide.python.org/versions/)
בעת בחירת מפרש.

התחילו בגרסה המומלצת במקום להניח שגרסת Python חדשה יותר
כוללת חבילות לכל השיעורים. בפרט, ספריית FAISS שבה משתמשים בשיעור 20
דורשת גרסה שנבנתה עבור גרסת Python ומערכת ההפעלה שלכם.

## 2. אפשרות א׳ – Python מקורי (המהירה ביותר)

### שלב 1: שכפלו את המאגר הזה

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### שלב 2: צרו והפעילו סביבה וירטואלית

תחילה, הריצו `python --version` כדי לבדוק באיזה מפרש משתמש המסוף שלכם.
אם אתם משדרגים סביבה קיימת, צרו סביבה חדשה עם התקנת
Python החדשה במקום להעתיק את הסביבה הישנה. סביבה וירטואלית
מפרידה את החבילות של הקורס הזה מפרויקטים אחרים.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ שורת הפקודה אמורה להתחיל כעת ב- (.venv)— פירוש הדבר שאתם בתוך הסביבה.

### שלב 3: התקינו את התלויות

```bash
python -m pip install -r requirements.txt
python -m pip check
```

אם לשיעור יש קובץ `requirements.txt`משלה, צרו עבורו סביבה וירטואלית נפרדת
והתקינו דווקא את הקובץ הזה. כך נשמרות יחד גרסאות ה-SDK שלו;
לדוגמה, בשיעור 17 נעשה שימוש בערימה נפרדת של Agent Framework עם גרסאות נעולות.

דלגו לסעיף 3 בנושא [מפתחות API](#3-add-your-api-keys)

## 2. אפשרות ב׳ – מכל הפיתוח של VS Code (Docker)

הגדרנו את המאגר ואת הקורס הזה באמצעות [מכל פיתוח](https://containers.dev?WT.mc_id=academic-105485-koreyst) שכולל את כלי .NET, Node.js ו-Java של תמונת Universal ובוחר ב-Python 3.14.11. ההגדרות נמצאות ב- `.devcontainer/devcontainer.json`. בעת פתיחת מחברת, בחרו בליבת **Python (קורס GenAI)** .

>**למה לבחור באפשרות הזו?**
>סביבה זהה ל-Codespaces; ללא סטייה בתלויות.

### שלב 0: התקינו את הרכיבים הנוספים

Docker Desktop – ודאו שהוא ```docker --version``` עובד.
ההרחבה Remote – Containers של VS Code (מזהה: ms-vscode-remote.remote-containers).

### שלב 1: פתחו את המאגר ב-VS Code

קובץ ▸ פתיחת תיקייה… → generative-ai-for-beginners

VS Code מזהה את .devcontainer/ ומציג בקשה.

### שלב 2: פתחו מחדש בתוך המכל

לחצו על „פתיחה מחדש בתוך המכל”. הבנייה הראשונה עשויה להימשך כמה דקות, בזמן ש-Python וחבילות הקורס מותקנות.
כשתופיע שורת הפקודה במסוף, תהיו בתוך המכל.

## 2. אפשרות ג׳ – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) הוא מתקין קל משקל להתקנת [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python וכמה חבילות נוספות.
Conda עצמה היא מנהלת חבילות שמקלה על הגדרה ומעבר בין סביבות Python [**וירטואליות**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) וחבילות שונות. היא גם שימושית להתקנת חבילות שאינן זמינות דרך `pip`.

### שלב 0: התקינו את Miniconda

פעלו לפי [מדריך ההתקנה של MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) כדי להגדיר אותה.

```bash
conda --version
```

### שלב 1: צרו סביבה וירטואלית

השתמשו בקובץ `.devcontainer/environment.yml` הכלול במאגר, מתיקיית השורש שלו.

### שלב 2: מלאו את קובץ הסביבה

הקובץ בוחר בתיקון העדכני ביותר של Python 3.14 הזמין בערוץ `defaults`
של Conda. חבילות Conda עשויות להתעכב ביחס לגרסה שפורסמה באתר Python.org; השתמשו באפשרות א׳
אם דרוש לכם באופן מיידי מפרש Python 3.14.11 מדויק.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### שלב 3: צרו את סביבת Conda

הריצו את הפקודות שלהלן בשורת הפקודה/במסוף

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

עיינו במדריך [לסביבות Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) אם נתקלתם בבעיות.

## 2. אפשרות ד׳ – Jupyter הקלאסי / Jupyter Lab (בדפדפן שלכם)

> **למי זה מיועד?**  
> לכל מי שאוהבים את ממשק Jupyter הקלאסי או רוצים להריץ מחברות בלי VS Code.  

### שלב 1: ודאו ש-Jupyter מותקן

כדי להפעיל את Jupyter באופן מקומי, פתחו את המסוף/נווטו אל תיקיית הקורס והפעילו:

```bash
jupyter notebook
```

או

```bash
jupyterhub
```

פעולה זו תפעיל מופע של Jupyter, וכתובת ה-URL לגישה אליו תוצג בחלון שורת הפקודה.

לאחר שתיכנסו לכתובת ה-URL, תראו את מתווה הקורס ותוכלו לנווט אל כל `*.ipynb` קובץ. לדוגמה, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. הוספת מפתחות ה-API שלכם

חשוב לשמור על בטיחותם ואבטחתם של מפתחות ה-API בעת בניית כל סוג של יישום. אנו ממליצים שלא לשמור מפתחות API ישירות בקוד. התחייבות של פרטים אלה למאגר ציבורי עלולה לגרום לבעיות אבטחה ואף לעלויות בלתי רצויות אם גורם זדוני ישתמש בהם.
הנה מדריך שלב אחר שלב ליצירת קובץ `.env` עבור Python ולהוספת פרטי הכניסה שלכם ל-Microsoft Foundry Models:

> **הערה:** המדריך הזה משתמש ב- [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [בשיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) נעשה שימוש באותה גרסת Python מינימלית ובאימות Microsoft Entra ID במקום במפתחות API של מודל; פעלו לפי הוראות ההגדרה שבשיעור. מעדיפים לעבוד ללא חיבור לרשת? ראו את [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **נווטו אל תיקיית הפרויקט שלכם**: פתחו את המסוף או את שורת הפקודה ונווטו אל תיקיית השורש של הפרויקט, שבה תרצו ליצור את קובץ `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **צרו את `.env` הקובץ**: השתמשו בעורך הטקסט המועדף עליכם כדי ליצור קובץ חדש בשם `.env`. אם אתם משתמשים בשורת הפקודה, תוכלו להשתמש ב- `touch` (במערכות מבוססות Unix) או ב- `echo` (ב-Windows):

   מערכות מבוססות Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ערכו את `.env` הקובץ**: פתחו את קובץ ה- `.env` בעורך טקסט (למשל VS Code, Notepad++ או כל עורך אחר). הוסיפו לקובץ את השורות הבאות והחליפו את מצייני המקום בנקודת הקצה ובמפתח ה-API האמיתיים של פרויקט Microsoft Foundry שלכם:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **שמרו את הקובץ**: שמרו את השינויים וסגרו את עורך הטקסט.

5. **התקנה `python-dotenv`**: אם עדיין לא עשיתם זאת, תצטרכו להתקין את חבילת `python-dotenv` כדי לטעון משתני סביבה מקובץ ה- `.env` אל יישום Python שלכם. תוכלו להתקין אותה באמצעות `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **טעינת משתני סביבה בסקריפט Python שלכם**: בסקריפט Python שלכם, השתמשו בחבילת `python-dotenv` כדי לטעון את משתני הסביבה מקובץ ה- `.env` :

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

זה הכול! יצרתם בהצלחה קובץ `.env` , הוספתם אליו את פרטי הכניסה שלכם ל-Microsoft Foundry Models וטענתם אותם ליישום Python שלכם.

🔐 לעולם אל תבצעו commit לקובץ .env — הוא כבר מופיע ב-.gitignore.
הוראות מלאות לספקים מופיעות ב- [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. מה הלאה?

| אני רוצה…          | מעבר אל…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| להתחיל את שיעור 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| להגדיר ספק LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| להכיר לומדים אחרים | [להצטרף ל-Discord שלנו](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. פתרון בעיות

| תסמין                                   | פתרון                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | הוסיפו את Python ל-PATH או פתחו מחדש את המסוף לאחר ההתקנה            |
| `pip` בניית wheels נכשלת (Windows)       | `pip install --upgrade pip setuptools wheel` ואז נסו שוב.        |
| `ModuleNotFoundError: dotenv`             | הריצו `pip install -r requirements.txt` (הסביבה לא הותקנה).   |
| בניית Docker נכשלת *לא נותר מקום*        | Docker Desktop ▸ *הגדרות* ▸ *משאבים* → הגדילו את שטח הדיסק. |
| VS Code ממשיך לבקש לפתוח מחדש         | ייתכן ששתי האפשרויות פעילות; בחרו באחת מהן (venv **או** מכל)|
| שגיאת OpenAI 401 / שגיאות 429                   | בדקו את `OPENAI_API_KEY` הערך / ומגבלות קצב הבקשות.             |
| Conda לא מצליחה למצוא את גרסת Python המבוקשת    | בדקו אילו גרסאות זמינות בערוץ שנבחר, או השתמשו באפשרות א׳ כדי להתקין את הגרסה מ-Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->