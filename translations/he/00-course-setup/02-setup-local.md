# התקנה מקומית 🖥️

**השתמשו במדריך הזה אם אתם מעדיפים להריץ הכול במחשב הנייד שלכם.**   
יש שתי אפשרויות: **(א׳) Python מקורי + סביבה וירטואלית** או **(ב׳) מכל Dev Container של VS Code עם Docker**.  
בחרו באפשרות שנוחה לכם יותר — שתיהן מובילות לאותם שיעורים.

**קוד מקומי והרצה מקומית של מודלים הם דברים שונים.** האפשרויות שלהלן מתקינות את כלי הקורס
במחשב שלכם; דוגמאות בענן עדיין דורשות את הספק שלהן. להרצת מודלים
במכשיר, השתמשו בסביבה המקורית ובאמצעות [כלי האבחון של Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
ל-Codespaces אין גישה לכתובת ה-loopback של המחשב הנייד שלכם, וכתובת ה-loopback של מכל
`localhost` מתייחסת למכל הזה, ולא למחשב המארח.

## 1. דרישות מוקדמות

| כלי               | גרסה / הערות                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) מומלץ; Python 3.12 היא הגרסה המינימלית |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) לדוגמאות TypeScript בשיעורים 6–9 ו-11 |
| **Git**            | העדכנית ביותר (מגיע עם Xcode / Git for Windows / מנהל החבילות של Linux)                   |
| **VS Code**        | אופציונלי, אך מומלץ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *רק* לאפשרות ב׳. התקנה בחינם: <https://docs.docker.com/desktop/>                |

> 💡 **טיפ** – בדקו את הכלים במסוף:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

עבור דוגמאות TypeScript, בדקו את `node --version` לפני התקנת התלויות. בכל ספריית דוגמה, הריצו `npm ci`, `npm run build`, וגם `npm start`. השאירו את מהדר TypeScript 5 שכלול בפרויקט: הדוגמאות משתמשות ב- `ts-node`, שדורש API של מהדר ש-TypeScript 7 אינו מספק.

Python 3.14 מקבלת תיקוני באגים ותיקוני אבטחה מפרויקט Python. Python
3.12 ו-3.13 עדיין נתמכות עם תיקוני אבטחה, אך אינן נקודת ההתחלה המומלצת
לסביבה חדשה. בדקו את [מצב הגרסאות של Python](https://devguide.python.org/versions/)
בעת בחירת מפרש.

התחילו בגרסה המומלצת במקום להניח שגרסת Python חדשה יותר
כוללת חבילות לכל שיעור. בפרט, ספריית FAISS שבה נעשה שימוש בשיעור 20
דורשת גרסה שנבנתה עבור גרסת Python ומערכת ההפעלה שלכם.

## 2. אפשרות א׳ – Python מקורי (המהירה ביותר)

### שלב 1: שכפלו את המאגר הזה

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### שלב 2: צרו והפעילו סביבה וירטואלית

ראשית, הריצו `python --version` כדי לבדוק באיזה מפרש משתמש המסוף שלכם.
אם אתם משדרגים סביבה קיימת, צרו סביבה חדשה עם התקנת Python
החדשה במקום להעתיק את הסביבה הישנה. סביבה וירטואלית
שומרת את החבילות של הקורס הזה בנפרד מחבילות של פרויקטים אחרים.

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

אם לשיעור יש קובץ `requirements.txt`משלו, צרו עבורו סביבה וירטואלית נפרדת
והתקינו את הקובץ הזה במקום זאת. כך גרסאות ה-SDK שלו נשמרות יחד;
לדוגמה, שיעור 17 משתמש בערימה של Agent Framework עם גרסאות נעולות בנפרד.

דלגו לסעיף 3 בנושא [מפתחות API](#3-add-your-api-keys)

## 2. אפשרות ב׳ – מכל Dev Container של VS Code (Docker)

הגדרנו את המאגר ואת הקורס הזה באמצעות [מכל פיתוח](https://containers.dev?WT.mc_id=academic-105485-koreyst) שכולל את כלי .NET, Node.js ו-Java של תמונת Universal ובוחר ב-Python 3.14.11. ההגדרות נמצאות בקובץ `.devcontainer/devcontainer.json`. בעת פתיחת מחברת, בחרו בליבת **Python (של קורס GenAI)** .

>**למה לבחור באפשרות הזו?**
>סביבה זהה ל-Codespaces; ללא סטייה בתלויות.

### שלב 0: התקינו את הרכיבים הנוספים

Docker Desktop – ודאו ש- ```docker --version``` פועל.
תוסף VS Code Remote – Containers (מזהה: ms-vscode-remote.remote-containers).

### שלב 1: פתחו את המאגר ב-VS Code

File ▸ Open Folder… → generative-ai-for-beginners

VS Code מזהה את .devcontainer/ ומציג הודעה.

### שלב 2: פתחו מחדש בתוך המכל

לחצו על “Reopen in Container”. הבנייה הראשונה עשויה להימשך כמה דקות, בזמן ש-Python וחבילות הקורס מותקנות.
כשתופיע שורת הפקודה במסוף, תהיו בתוך המכל.

## 2. אפשרות ג׳ – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) הוא מתקין קל משקל להתקנת [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst),‏ Python וכמה חבילות.
Conda היא עצמה מנהלת חבילות, שמקלה על ההגדרה והמעבר בין סביבות Python שונות [**וירטואליות**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) וחבילות. היא גם שימושית להתקנת חבילות שאינן זמינות דרך `pip`.

### שלב 0: התקינו את Miniconda

פעלו לפי [מדריך ההתקנה של MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) כדי להגדיר אותה.

```bash
conda --version
```

### שלב 1: צרו סביבה וירטואלית

השתמשו בקובץ `.devcontainer/environment.yml` המסופק בשורש המאגר.

### שלב 2: מלאו את קובץ הסביבה

הקובץ בוחר בתיקון העדכני ביותר של Python 3.14 הזמין בערוץ `defaults`
של Conda. חבילות Conda עשויות להתפרסם מאוחר יותר מגרסה באתר Python.org; השתמשו באפשרות א׳
אם אתם זקוקים מיד למפרש המדויק Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### שלב 3: צרו את סביבת Conda שלכם

הריצו את הפקודות שלהלן בשורת הפקודה/במסוף

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

עיינו במדריך [סביבות Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) אם נתקלתם בבעיות.

## 2. אפשרות ד׳ – Jupyter קלאסי / Jupyter Lab (בדפדפן שלכם)

> **למי זה מתאים?**  
> לכל מי שאוהב את ממשק Jupyter הקלאסי או רוצה להריץ מחברות בלי VS Code.  

### שלב 1: ודאו ש-Jupyter מותקן

כדי להפעיל את Jupyter באופן מקומי, פתחו את המסוף/בשורת הפקודה, נווטו לספריית הקורס והפעילו:

```bash
jupyter notebook
```

או

```bash
jupyterhub
```

פעולה זו תפעיל מופע של Jupyter, וכתובת ה-URL לגישה אליו תוצג בחלון שורת הפקודה.

לאחר שתיכנסו לכתובת ה-URL, אמורים להופיע מתווה הקורס ותוכלו לנווט לכל `*.ipynb` קובץ. לדוגמה, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. הוסיפו את מפתחות ה-API שלכם

חשוב לשמור על מפתחות ה-API שלכם בטוחים ומאובטחים בעת בניית כל סוג של יישום. אנו ממליצים לא לשמור מפתחות API ישירות בקוד. העלאת הפרטים האלה למאגר ציבורי עלולה לגרום לבעיות אבטחה ואף לעלויות לא רצויות אם גורם זדוני יעשה בהם שימוש.
להלן מדריך שלב אחר שלב ליצירת קובץ `.env` עבור Python ולהוספת פרטי הכניסה שלכם ל-Microsoft Foundry Models:

> **הערה:** סעיף זה מגדיר דוגמאות מבוססות מפתח עבור [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) . אם המשאב שלכם משבית מפתחות API, אל תפעילו מפתחות רק עבור הקורס: השתמשו בהגדרה של [שיעור 06 ללא מפתח](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) או [שיעור 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local אינו זקוק למפתח ענן, אך להורדות ראשוניות של מודלים/נדרש חיבור לרשת, ואופק התמיכה בגרסת התצוגה המקדימה שלו עדיין לא אומת.

1. **נווטו לספריית הפרויקט שלכם**: פתחו את המסוף או את שורת הפקודה ונווטו לספריית השורש של הפרויקט, שבה תרצו ליצור את הקובץ `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **צרו את הקובץ `.env` ‎**: השתמשו בעורך הטקסט המועדף עליכם כדי ליצור קובץ חדש בשם `.env`. אם אתם משתמשים בשורת הפקודה, תוכלו להשתמש ב- `touch` (במערכות מבוססות Unix) או ב- `echo` (ב-Windows):

   מערכות מבוססות Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ערכו את הקובץ `.env` ‎**: פתחו את הקובץ `.env` בעורך טקסט (למשל, VS Code, Notepad++ או כל עורך אחר). הוסיפו לקובץ את השורות הבאות, והחליפו את מצייני המיקום בנקודת הקצה ובמפתח ה-API של פרויקט Microsoft Foundry שלכם:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **שמרו את הקובץ**: שמרו את השינויים וסגרו את עורך הטקסט.

5. **התקינו `python-dotenv`**: אם עדיין לא עשיתם זאת, יהיה עליכם להתקין את חבילת `python-dotenv` כדי לטעון משתני סביבה מהקובץ `.env` ליישום Python שלכם. תוכלו להתקין אותה באמצעות `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **טעינת משתני סביבה בסקריפט Python שלכם**: בסקריפט Python שלכם, השתמשו בחבילת `python-dotenv` כדי לטעון את משתני הסביבה מהקובץ `.env` :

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

זה הכול! יצרתם בהצלחה קובץ `.env` , הוספתם את פרטי הכניסה שלכם ל-Microsoft Foundry Models וטענתם אותם ליישום Python שלכם.

🔐 לעולם אל תעלו את ‎.env למאגר — הוא כבר מופיע ב-.gitignore.
ההוראות המלאות לכל ספק נמצאות ב- [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. מה הלאה?

| אני רוצה…          | לעבור אל…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| להתחיל את שיעור 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| להגדיר ספק LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| לפגוש לומדים אחרים | [הצטרפו ל-Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. פתרון בעיות

| תסמין                                   | פתרון                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | הוסיפו את Python ל-PATH או פתחו מחדש את המסוף לאחר ההתקנה            |
| `pip` לא ניתן לבנות wheels (Windows)       | `pip install --upgrade pip setuptools wheel` ואז נסו שוב.        |
| `ModuleNotFoundError: dotenv`             | הריצו `pip install -r requirements.txt` (הסביבה לא הותקנה).   |
| בניית Docker נכשלת *לא נותר מקום*        | Docker Desktop ▸ *הגדרות* ▸ *משאבים* → הגדילו את שטח הדיסק. |
| VS Code ממשיך לבקש לפתוח מחדש         | ייתכן ששתי האפשרויות פעילות; בחרו אחת (סביבה וירטואלית **או** מכל)|
| שגיאת 401 של OpenAI / שגיאות 429                   | בדקו את `OPENAI_API_KEY` הערך / ואת מגבלות קצב הבקשות.             |
| Conda לא מוצאת את גרסת Python המבוקשת    | בדקו אילו גרסאות זמינות בערוץ שנבחר, או השתמשו באפשרות א׳ עבור גרסת Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->