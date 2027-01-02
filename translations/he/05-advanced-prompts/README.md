# יצירת הנחיות מתקדמות

[![יצירת הנחיות מתקדמות](../../../translated_images/he/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

בואו נסכם כמה מהדברים שלמדנו בפרק הקודם:

> הנחיה _הנדסה_ היא התהליך שבו אנחנו **מכוונים את המודל לתשובות רלוונטיות יותר** באמצעות מתן הוראות או הקשר מועילים יותר.

יש גם שני שלבים בכתיבת הנחיות: בניית ההנחיה באמצעות מתן הקשר רלוונטי, ו _מיטוב_, האופן שבו משפרים את ההנחיה בהדרגה.

בשלב זה יש לנו הבנה בסיסית של כתיבת הנחיות, אבל עלינו להעמיק יותר. בפרק זה נעבור מהתנסות בהנחיות שונות להבנה של הסיבות לכך שהנחיה אחת טובה מאחרת. תלמדו כיצד לבנות הנחיות באמצעות כמה טכניקות בסיסיות שאפשר ליישם בכל LLM.

## מבוא

בפרק זה נעסוק בנושאים הבאים:

- הרחיבו את הידע שלכם בהנדסת הנחיות באמצעות יישום טכניקות שונות בהנחיות שלכם.
- הגדירו את ההנחיות שלכם כך שיפיקו פלט מגוון.

## יעדי למידה

לאחר השלמת השיעור הזה תוכלו:

- ליישם טכניקות הנדסת הנחיות שמשפרות את התוצאות של ההנחיות שלכם.
- לנסח הנחיות שמפיקות פלט מגוון או דטרמיניסטי.

## הנדסת הנחיות

הנדסת הנחיות היא תהליך יצירת הנחיות שיניבו את התוצאה הרצויה. הנדסת הנחיות כוללת יותר מכתיבת הנחיה טקסטואלית בלבד. היא אינה תחום הנדסי, אלא יותר אוסף של טכניקות שאפשר ליישם כדי להשיג את התוצאה הרצויה.

### דוגמה להנחיה

ניקח הנחיה בסיסית כמו זו:

> צרו 10 שאלות בנושא גאוגרפיה.

בהנחיה הזאת אתם למעשה מיישמים כמה טכניקות שונות של הנחיות.

בואו נפרק את זה.

- **הקשר**, אתם מציינים שהנושא צריך להיות "גאוגרפיה".
- **הגבלת הפלט**, אתם רוצים לקבל לכל היותר 10 שאלות.

### המגבלות של ניסוח הנחיות פשוט

ייתכן שתקבלו את התוצאה הרצויה וייתכן שלא. ייווצרו שאלות, אבל גאוגרפיה היא נושא רחב, וייתכן שלא תקבלו את מה שרציתם מהסיבות הבאות:

- **נושא רחב**, לא ידוע אם השאלות יעסקו במדינות, בבירות, בנהרות וכדומה.
- **פורמט**, ומה אם תרצו שהשאלות יהיו מעוצבות בצורה מסוימת?

כפי שאפשר לראות, יש הרבה דברים שצריך להביא בחשבון כשיוצרים הנחיות.

עד כה ראינו דוגמה פשוטה להנחיה, אבל בינה מלאכותית גנרטיבית מסוגלת לעשות הרבה יותר כדי לסייע לאנשים במגוון תפקידים ותעשיות. כעת נבחן כמה טכניקות בסיסיות.

### טכניקות לניסוח הנחיות

ראשית, עלינו להבין שניסוח הנחיות הוא תכונה _מתהווה_ של LLM, כלומר, זו אינה יכולת המוטמעת במודל, אלא משהו שאנחנו מגלים תוך כדי שימוש במודל.

יש כמה טכניקות בסיסיות שאפשר להשתמש בהן כדי לנסח הנחיות ל-LLM. בואו נבחן אותן.

- **ניסוח הנחיות באפס דוגמאות**, זוהי הצורה הבסיסית ביותר של ניסוח הנחיות. מדובר בהנחיה יחידה המבקשת תשובה מה-LLM, המבוססת אך ורק על נתוני האימון שלו.
- **ניסוח הנחיות במעט דוגמאות**, בניסוח כזה של הנחיות מנחים את ה-LLM באמצעות דוגמה אחת או יותר שעליהן הוא יכול להסתמך כדי ליצור את תשובתו.
- **שרשרת מחשבה**, בסוג כזה של הנחיות אומרים ל-LLM כיצד לפרק בעיה לשלבים.
- **ידע שנוצר**, כדי לשפר את התשובה להנחיה, אפשר להוסיף לה עובדות או ידע שנוצרו.
- **מהפשוט למורכב**, בדומה לשרשרת מחשבה, הטכניקה הזאת עוסקת בפירוק בעיה לסדרת שלבים, ולאחר מכן בבקשה לבצע את השלבים לפי הסדר.
- **שיפור עצמי**, הטכניקה הזאת עוסקת בביקורת על הפלט של ה-LLM ולאחר מכן בבקשה ממנו לשפר אותו.
- **הנחיה מאיוטית**. כאן רוצים לוודא שתשובת ה-LLM נכונה, ולכן מבקשים ממנו להסביר חלקים שונים בתשובה. זוהי צורה של שיפור עצמי.

### ניסוח הנחיות באפס דוגמאות

סגנון ההנחיות הזה פשוט מאוד: הוא מורכב מהנחיה יחידה. זו כנראה הטכניקה שבה אתם משתמשים כשאתם מתחילים ללמוד על LLMs. הנה דוגמה:

- הנחיה: "מהי אלגברה?"
- תשובה: "אלגברה היא ענף במתמטיקה העוסק בסמלים מתמטיים ובכללים לתפעול הסמלים האלה."

### ניסוח הנחיות במעט דוגמאות

סגנון ההנחיות הזה מסייע למודל באמצעות מתן כמה דוגמאות לצד הבקשה. הוא מורכב מהנחיה יחידה הכוללת נתונים נוספים המותאמים למשימה. הנה דוגמה:

- הנחיה: "כתבו שיר בסגנון של שייקספיר. הנה כמה דוגמאות לסונטות שייקספיריות:
  סונטה 18: 'האם אשווה אותך ליום קיץ? את יפה ונעימה ממנו...'
  סונטה 116: 'אל נא יעמדו מכשולים בפני נישואי הנפשות האמיתיות. אהבה אינה אהבה אם היא משתנה כשהשינוי מתגלה...'
  סונטה 132: 'את עינייך אני אוהב, והן, כאילו חומלות עליי, יודעות שלבך מענה אותי בבוז...'
  כעת כתבו סונטה על יופיו של הירח."
- תשובה: "בשמיים הירח זוהר לו ברכות, באור כסוף המרעיף חסד עדין..."

הדוגמאות מספקות ל-LLM הקשר, פורמט או סגנון של הפלט הרצוי. הן עוזרות למודל להבין את המשימה המסוימת ולהפיק תשובות מדויקות ורלוונטיות יותר.

### שרשרת מחשבה

שרשרת מחשבה היא טכניקה מעניינת מאוד, משום שהיא מעבירה את ה-LLM דרך סדרת שלבים. הרעיון הוא להנחות את ה-LLM באופן שיאפשר לו להבין כיצד לבצע דבר מה. בחנו את הדוגמה הבאה, עם שרשרת מחשבה ובלעדיה:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

ה-LLM משיב 5, וזו תשובה שגויה. התשובה הנכונה היא תפוח אחד, לפי החישוב (5 -3 -2 + 1 = 1).

אז איך נוכל ללמד את ה-LLM לעשות זאת נכון?

ננסה שרשרת מחשבה. יישום של שרשרת מחשבה פירושו:

1. לתת ל-LLM דוגמה דומה.
1. להציג את החישוב ולהראות כיצד לחשב נכון.
1. לספק את ההנחיה המקורית.

כך עושים זאת:

- הנחיה: "לליסה יש 7 תפוחים, היא משליכה תפוח אחד, נותנת 4 תפוחים לבארט ובארט מחזיר לה אחד:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  לאליס יש 5 תפוחים, היא משליכה 3 תפוחים, נותנת 2 לבוב ובוב מחזיר לה אחד. כמה תפוחים יש לאליס?"
  תשובה: 1

שימו לב שאנחנו כותבים הנחיות ארוכות בהרבה, הכוללות דוגמה נוספת וחישוב, ואז את ההנחיה המקורית, ומגיעים לתשובה הנכונה: 1.

כפי שאפשר לראות, שרשרת מחשבה היא טכניקה עוצמתית מאוד.

### ידע שנוצר

פעמים רבות, כשאתם רוצים לבנות הנחיה, תרצו לעשות זאת באמצעות הנתונים של החברה שלכם. תרצו שחלק מההנחיה יגיע מהחברה, ואילו החלק האחר יהיה ההנחיה עצמה שמעניינת אתכם.

לדוגמה, כך עשויה להיראות ההנחיה שלכם אם אתם עוסקים בתחום הביטוח:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

למעלה אפשר לראות כיצד ההנחיה נבנית באמצעות תבנית. בתבנית יש כמה משתנים, המסומנים באמצעות `{{variable}}`, שיוחלפו בערכים ממשיים מ-API של החברה.

הנה דוגמה לאופן שבו עשויה להיראות ההנחיה לאחר החלפת המשתנים בתוכן מהחברה שלכם:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
```

הרצת ההנחיה הזאת דרך LLM תפיק תשובה כזאת:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

כפי שאפשר לראות, היא גם מציעה ביטוח חיים, אף שלא הייתה אמורה לעשות זאת. התוצאה הזאת מראה שעלינו למטב את ההנחיה ולנסח אותה באופן ברור יותר לגבי האפשרויות המותרות. לאחר קצת _ניסוי וטעייה_, נגיע להנחיה הבאה:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- type: Car, cheap, cost: 500 USD
- type: Car, expensive, cost: 1100 USD
- type: Home, cheap, cost: 600 USD
- type: Home, expensive, cost: 1200 USD
- type: Life, cheap, cost: 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000 restrict choice to types: Car, Home
```

שימו לב שהוספת _סוג_ ו _עלות_ וגם השימוש במילת המפתח _להגביל_ עוזרים ל-LLM להבין מה אנחנו רוצים.

עכשיו מתקבלת התשובה הבאה:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

מטרת הדוגמה הזאת הייתה להראות שאף על פי שאנחנו משתמשים בטכניקה בסיסית כמו _ידע שנוצר_, ברוב המקרים עדיין צריך למטב את ההנחיה כדי להשיג את התוצאה הרצויה.

### מהפשוט למורכב

הרעיון בניסוח הנחיות מהפשוט למורכב הוא לפרק בעיה גדולה לתת-בעיות. כך עוזרים להנחות את ה-LLM כיצד "להתגבר" על הבעיה הגדולה. דוגמה טובה יכולה להיות בתחום מדעי הנתונים, שבו אפשר לבקש מה-LLM לפרק בעיה כך:

> הנחיה: כיצד לבצע מדעי נתונים ב-5 שלבים?

העוזר מבוסס הבינה המלאכותית שלכם ישיב:

1. איסוף נתונים
1. ניקוי נתונים
1. ניתוח נתונים
1. הצגת נתונים בתרשים
1. הצגת הנתונים

### שיפור עצמי וביקורת על התוצאות

אי אפשר לסמוך על הפלט של מערכות בינה מלאכותית גנרטיבית ושל LLMs. צריך לאמת אותו. אחרי הכול, ה-LLM רק מציג את הדבר הבא שסביר ביותר לומר, ולא את הדבר הנכון. לכן כדאי לבקש מה-LLM לבקר את עצמו, וכך מגיעים לטכניקת השיפור העצמי.

השיטה פועלת לפי השלבים הבאים:

1. הנחיה ראשונית שבה מבקשים מה-LLM לפתור בעיה
1. ה-LLM משיב
1. אתם מבקרים את התשובה ומבקשים מהבינה המלאכותית לשפר אותה
1. ה-LLM משיב שוב, הפעם תוך התחשבות בביקורת ומציע פתרונות שמצא

אפשר לחזור על התהליך הזה כמה פעמים שרוצים.

הנה דוגמה לשימוש בטכניקה הזאת:

> הנחיה: "צרו Web API ב-Python עם הנתיבים products ו-customers"

תשובת הבינה המלאכותית:

```python
import flask
app = Flask(__name__)

@app.route('/products')
def products():
    return 'Products'

@app.route('/customers')
def customers():
    return 'Customers'
```

> הנחיה: הציעו 3 שיפורים לקוד שלמעלה

תשובת הבינה המלאכותית:

```text
Sure, here are three suggestions to improve the code:

Import the correct module: The first line should import Flask instead of flask. The correct import statement should be from flask import Flask.

Add a main function: Add a if __name__ == '__main__': block to the end of the file to run the application when the file is executed.

Use f-strings: Use f-strings to format the return statements in the route functions. For example, return 'Products' can be changed to return f'This is the {request.path} page'.
```

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/products')
def products():
    return f'This is the {request.path} page'

@app.route('/customers')
def customers():
    return f'This is the {request.path} page'

if __name__ == '__main__':
    app.run()
```

כפי שאפשר לראות, התשובה של הבינה המלאכותית משפרת את הקוד שהוצע בתחילה, בזכות הביקורת על התשובה הראשונה.

### הנחיה מאיוטית

הנחיה מאיוטית היא טכניקה הדומה לשיפור עצמי, אבל עיקרה הוא לבקש מה-LLM להסביר את עצמו. המטרה היא לצמצם חוסר עקביות בפלט של ה-LLM, כדי לוודא שהוא מגיע לתשובה הנכונה. כך פועלים:

1. מבקשים מה-LLM לענות על שאלה
1. מבקשים מה-LLM להסביר כל חלק בתשובה ביתר פירוט.
1. אם יש חלקים לא עקביים, מסירים אותם.

חוזרים על שלבים 2 ו-3 עד שבודקים את כל החלקים ומרוצים מהתשובה.

הנה דוגמה להנחיה:

> הנחיה: כיצד אוכל ליצור תוכנית חירום לצמצום ההשפעה של מגפה ב-5 שלבים?
> תשובת ה-LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

זוהו 5 שלבים, אבל האם אפשר לקבוע שהם נכונים? נבקש מה-LLM להסביר כל שלב:

> הנחיה: הסבירו את השלב הראשון ביתר פירוט. מהם הסיכונים של מגפה, בפירוט?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

בשלב הזה נרצה לוודא שה-LLM צודק, ולכן נבקש ממנו להסביר את הסיכון הראשון ביתר פירוט ונקווה שההסבר יהיה עקבי עם התשובה שלמעלה:

> הנחיה: במגפה, מהו הסיכון הגדול ביותר ולמה?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> מהם שני הסיכונים הגדולים ביותר במגפה?

```text
The two biggest risks are loss of life and loss of business.
```

בשלב הזה ה-LLM עקבי ומציין את "החיים" ואת "העסקים" כשני הסיכונים העיקריים. עכשיו אפשר להמשיך לשלב הבא בביטחון יחסי. עם זאת, אין לסמוך בעיוורון על ה-LLM; תמיד צריך לאמת את הפלט.

## גיוון הפלט

מטבעם, LLMs אינם דטרמיניסטיים, כלומר, תקבלו תוצאות שונות בכל פעם שתריצו את אותה ההנחיה. נסו למשל את ההנחיה הבאה:

> "צרו קוד עבור Web API ב-Python"

```python
# Import necessary modules
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result as JSON
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

הרצה חוזרת של אותה ההנחיה מפיקה תשובה מעט שונה:

```python
#import necessary packages
import flask
from flask import request, jsonify

#create the Flask application
app = flask.Flask(__name__)
app.config["DEBUG"] = True

#create a list of books
books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'year_published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

#create an endpoint for the API
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Books API</h1>
<p>A prototype API for retrieving books.</p>'''

#create an endpoint to return all books
@app.route('/api/v1/resources/books/all', methods=['GET'])
def api_all():
    return jsonify(books)

#create an endpoint to return a single book
@app.route('/api/v1/resources/books', methods=['GET'])
def api_id():
    #check if an ID was provided as part of the URL
    #if ID is provided, assign it to a variable
    #if no ID is provided, display an error
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "Error: No id field provided. Please specify an id."

    #create an empty list for our results
    results = []

    #loop through the data and match results that fit the requested ID
    #IDs are unique, but other fields might return many results
    for book in books:
        if book['id'] == id:
            results.append(book)

    #use the jsonify function from Flask to convert our list of
    #Python dictionaries to the JSON format
    return jsonify(results)

app.run()
```

> אז האם פלט מגוון הוא בעיה?

זה תלוי במה שאתם מנסים לעשות. אם אתם רוצים תשובה מסוימת, זו בעיה. אם אתם מסתפקים בפלט מגוון כמו "צרו 3 שאלות כלשהן בנושא גאוגרפיה", זו אינה בעיה.

### שימוש בטמפרטורה לגיוון הפלט

בסדר, החלטנו שאנחנו רוצים להגביל את הפלט ולהפוך אותו לצפוי יותר, כלומר לדטרמיניסטי יותר. איך עושים זאת?

טמפרטורה היא ערך בין 0 ל-1, כאשר 0 הוא הערך הדטרמיניסטי ביותר ו-1 הוא הערך המגוון ביותר. ערך ברירת המחדל הוא 0.7. בואו נראה מה קורה בשתי הרצות של אותה ההנחיה כשהטמפרטורה מוגדרת ל-0.1:

> "צרו קוד עבור Web API ב-Python"

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create an instance of the Flask class
app = flask.Flask(__name__)

#create an endpoint for the API
@app.route('/api/v1/endpoint', methods=['GET'])
def api_endpoint():
    #get the request data
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#function to process the data
def process_data(data):
    #process the data
    result = {'result': 'success'}

    #return the result
    return result

#run the Flask app
if __name__ == '__main__':
    app.run()

```

הרצה נוספת של ההנחיה נותנת לנו את התוצאה הזאת:

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create a Flask app
app = flask.Flask(__name__)

#create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    #get the data from the request
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#define the process_data function
def process_data(data):
    #do something with the data
    result = data + 1

    #return the result
    return result

#run the app
if __name__ == '__main__':
    app.run()

```

יש רק הבדל זעיר בין שני הפלטים האלה. הפעם נעשה את ההפך ונגדיר את הטמפרטורה ל-0.9:

```python
# Import necessary libraries
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

וניסיון שני עם ערך טמפרטורה של 0.9:

```python
import flask
from flask import request, jsonify

# create the Flask app
app = flask.Flask(__name__)
app.config['DEBUG'] = True

# create some test data
books = [
    {'id': 0, 'title': 'A Fire Upon The Deep', 'author': 'Vernor Vinge', 'first_sentence': 'The coldsleep itself was dreamless.', 'year_published': '1992'},
    {'id': 1, 'title': 'The Ones Who Walk Away From Omelas', 'author': 'Ursula K. Le Guin', 'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.', 'published': '1973'},
    {'id': 2, 'title': 'Dhalgren', 'author': 'Samuel R. Delany', 'first_sentence': 'to wound the autumnal city.', 'published': '1975'}
]

# create an endpoint
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to our book API!</h1>'''

@app.route('/api/v1/resources/books

```

כפי שאפשר לראות, התוצאות מגוונות מאוד.

> שימו לב שיש עוד פרמטרים שאפשר לשנות כדי לגוון את הפלט, כמו top-k, top-p, קנס חזרתיות, קנס אורך וקנס גיוון, אבל הם מחוץ לתחום של תוכנית הלימודים הזאת.

## שיטות עבודה מומלצות

ישנן שיטות רבות שאפשר ליישם כדי לנסות להשיג את מבוקשכם. ככל שתשתמשו יותר בהנחיית מודלים, תמצאו את הסגנון שמתאים לכם.

בנוסף לטכניקות שסקרנו, יש כמה שיטות עבודה מומלצות שכדאי להביא בחשבון כשמנחים מודל שפה גדול (LLM).

הנה כמה שיטות עבודה מומלצות שכדאי להביא בחשבון:

- **ציינו את ההקשר**. ההקשר חשוב. ככל שתפרטו יותר, למשל על התחום והנושא, כך התוצאה תהיה טובה יותר.
- הגבילו את הפלט. אם אתם רוצים מספר מסוים של פריטים או אורך מסוים, ציינו זאת.
- **ציינו גם מה וגם איך**. זכרו לציין גם מה אתם רוצים וגם איך אתם רוצים זאת. לדוגמה: "צרו ממשק API לאינטרנט ב-Python עם נתיבים למוצרים וללקוחות, וחלקו אותו ל-3 קבצים".
- **השתמשו בתבניות**. לעיתים קרובות תרצו להעשיר את הפרומפטים שלכם בנתונים מהחברה שלכם. השתמשו לשם כך בתבניות. בתבניות יכולים להיות משתנים שתחליפו בנתונים בפועל.
- **הקפידו על איות נכון**. מודלים גדולים לשפה עשויים לספק לכם תשובה נכונה, אך אם תקפידו על איות נכון, תקבלו תשובה טובה יותר.

## משימה

מתיקיית השורש של המאגר, התקינו את התלויות עבור משימת Flask ופתרון העזר.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

הריצו את קוד ההתחלה מתיקיית השורש של המאגר.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

הנה קוד Python שמדגים כיצד לבנות API פשוט באמצעות Flask:

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name', 'World')
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run()
```

השתמשו בעוזר AI כמו GitHub Copilot או ChatGPT, ויישמו את טכניקת "self-refine" כדי לשפר את הקוד.

## פתרון

נסו לפתור את המשימה על ידי הוספת פרומפטים מתאימים לקוד.

> [!TIP]
> נסחו פרומפט שיבקש לשפר את הקוד. כדאי להגביל את מספר השיפורים. אפשר גם לבקש לשפר אותו בדרך מסוימת, למשל מבחינת ארכיטקטורה, ביצועים, אבטחה ועוד.

[פתרון](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

לאחר עצירת שרת קוד ההתחלה, הריצו את הפתרון באותה סביבת Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## בדיקת ידע

למה להשתמש בהנחיה באמצעות שרשרת מחשבה? הציגו לי תשובה נכונה אחת ושתי תשובות שגויות.

1. כדי ללמד את מודל השפה הגדול כיצד לפתור בעיה.
1. ב׳, כדי ללמד את מודל השפה הגדול למצוא שגיאות בקוד.
1. ג׳, כדי להנחות את מודל השפה הגדול להציע פתרונות שונים.

א׳: 1, כי שרשרת מחשבה נועדה להראות למודל השפה הגדול כיצד לפתור בעיה באמצעות הצגת סדרת שלבים, וכן בעיות דומות והאופן שבו נפתרו.

## 🚀 אתגר

זה עתה השתמשתם בטכניקת self-refine במשימה. בחרו כל תוכנית שבניתם וחשבו אילו שיפורים תרצו להוסיף לה. כעת השתמשו בטכניקת self-refine כדי ליישם את השינויים שהצעתם. מה דעתכם על התוצאה — טובה יותר או גרועה יותר?

## עבודה נהדרת! המשיכו ללמוד

לאחר השלמת השיעור הזה, עיינו באוסף שלנו בנושא [למידה של בינה מלאכותית יוצרת](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להעמיק את הידע שלכם בתחום הבינה המלאכותית היוצרת!

עברו לשיעור 6, שבו ניישם את הידע שלנו בהנדסת פרומפטים באמצעות [בניית אפליקציות ליצירת טקסט](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->