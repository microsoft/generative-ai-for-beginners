# יצירת הנחיות מתקדמות

[![יצירת הנחיות מתקדמות](../../../translated_images/he/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

בואו נסכם כמה דברים שלמדנו בפרק הקודם:

> _הנדסת_ הנחיות היא התהליך שבו אנחנו **מכוונים את המודל לעבר תגובות רלוונטיות יותר** באמצעות מתן הוראות או הקשר מועילים יותר.

יש גם שני שלבים בכתיבת הנחיות: בניית ההנחיה באמצעות מתן הקשר רלוונטי, ו_מיטוב_ — הדרך לשפר בהדרגה את ההנחיה.

בשלב זה יש לנו הבנה בסיסית של אופן כתיבת הנחיות, אבל עלינו להעמיק. בפרק הזה תעברו מניסוי בהנחיות שונות להבנה של הסיבות לכך שהנחיה אחת טובה יותר מאחרת. תלמדו לבנות הנחיות לפי כמה טכניקות בסיסיות שאפשר ליישם בכל LLM.

## מבוא

בפרק הזה נעסוק בנושאים הבאים:

- הרחיבו את הידע שלכם בהנדסת הנחיות באמצעות יישום טכניקות שונות בהנחיות שלכם.
- הגדרת ההנחיות שלכם כך שיניבו פלטים שונים.

## מטרות הלמידה

לאחר השלמת השיעור הזה, תוכלו:

- ליישם טכניקות של הנדסת הנחיות המשפרות את התוצאות של ההנחיות שלכם.
- לנסח הנחיות שמניבות תוצאות מגוונות או דטרמיניסטיות.

## הנדסת הנחיות

הנדסת הנחיות היא תהליך יצירת הנחיות שיניבו את התוצאה הרצויה. הנדסת הנחיות כוללת יותר מסתם כתיבת הנחיה טקסטואלית. הנדסת הנחיות אינה תחום הנדסי, אלא יותר אוסף של טכניקות שאפשר ליישם כדי להשיג את התוצאה הרצויה.

### דוגמה להנחיה

נבחן הנחיה בסיסית כמו זו:

> צור 10 שאלות על גאוגרפיה.

בהנחיה הזאת אתם למעשה מיישמים אוסף של טכניקות שונות לכתיבת הנחיות.

בואו נפרק את זה.

- **הקשר**, אתם מציינים שהנושא צריך להיות "גאוגרפיה".
- **הגבלת הפלט**, אתם רוצים לכל היותר 10 שאלות.

### מגבלות של ניסוח הנחיות פשוט

ייתכן שתקבלו את התוצאה הרצויה וייתכן שלא. תקבלו שאלות שנוצרו, אבל גאוגרפיה היא נושא רחב, וייתכן שלא תקבלו את מה שרציתם, מהסיבות הבאות:

- **נושא רחב**, אין לכם דרך לדעת אם השאלות יהיו על מדינות, ערי בירה, נהרות וכן הלאה.
- **פורמט**, מה אם רציתם שהשאלות יהיו בפורמט מסוים?

כפי שאתם רואים, יש הרבה דברים שצריך להביא בחשבון כשיוצרים הנחיות.

עד כה ראינו דוגמה להנחיה פשוטה, אבל בינה מלאכותית גנרטיבית מסוגלת לעשות הרבה יותר כדי לסייע לאנשים במגוון תפקידים ותעשיות. בואו נבחן כמה טכניקות בסיסיות.

### טכניקות לניסוח הנחיות

ראשית, עלינו להבין שניסוח הנחיות הוא תכונה _מתהווה_ של LLM, כלומר זו אינה תכונה המובנית במודל, אלא משהו שאנחנו מגלים תוך כדי שימוש במודל.

יש כמה טכניקות בסיסיות שבעזרתן אפשר לנסח הנחיות ל-LLM. בואו נבחן אותן.

- **ניסוח הנחיות באפס דוגמאות**, זו הצורה הבסיסית ביותר של ניסוח הנחיות. זוהי הנחיה יחידה המבקשת תגובה מ-LLM על סמך נתוני האימון שלו בלבד.
- **ניסוח הנחיות במעט דוגמאות**, בניסוח מסוג זה מנחים את ה-LLM באמצעות דוגמה אחת או יותר שעליהן הוא יכול להסתמך כדי ליצור את התגובה שלו.
- **שרשרת מחשבה**, בניסוח מסוג זה מסבירים ל-LLM כיצד לפרק בעיה לשלבים.
- **ידע שנוצר**, כדי לשפר את התגובה להנחיה, אפשר להוסיף לה עובדות או ידע שנוצרו.
- **מהפשוט למורכב**, בדומה לשרשרת מחשבה, הטכניקה הזאת עוסקת בפירוק בעיה לסדרה של שלבים, ולאחר מכן בבקשה לבצע אותם לפי הסדר.
- **שיפור עצמי**, הטכניקה הזאת עוסקת בביקורת על הפלט של ה-LLM ולאחר מכן בבקשה ממנו לשפר אותו.
- **ניסוח הנחיות מאיוטי**. כאן רוצים לוודא שהתשובה של ה-LLM נכונה, ומבקשים ממנו להסביר חלקים שונים בתשובה. זוהי צורה של שיפור עצמי.

### ניסוח הנחיות באפס דוגמאות

סגנון ניסוח ההנחיות הזה פשוט מאוד ומורכב מהנחיה יחידה. זו כנראה הטכניקה שבה אתם משתמשים כשאתם מתחילים ללמוד על LLM. הנה דוגמה:

- הנחיה: "מהי אלגברה?"
- תשובה: "אלגברה היא ענף במתמטיקה העוסק בסמלים מתמטיים ובכללים למניפולציה של סמלים אלה."

### ניסוח הנחיות במעט דוגמאות

סגנון ניסוח ההנחיות הזה מסייע למודל באמצעות מתן כמה דוגמאות לצד הבקשה. הוא מורכב מהנחיה יחידה הכוללת נתונים נוספים הספציפיים למשימה. הנה דוגמה:

- הנחיה: "כתוב שיר בסגנון של שייקספיר. הנה כמה דוגמאות לסונטות שייקספיריות:
  סונטה 18: 'האם אדמה אותך ליום קיץ? את חיננית ומתונה ממנו...'
  סונטה 116: 'אל תעמוד בדרכם של לבבות נאמנים שנישאים. אין זו אהבה, אם היא משתנה כשמוצאת שינוי...'
  סונטה 132: 'את עינייך אוהב, והן, כאילו מרחמות עליי, יודעות כי לבך מענה אותי בבוז,...'
  עכשיו, כתוב סונטה על יופיו של הירח."
- תשובה: "בשמיים הירח זוהר ברכות, באור כסוף המרעיף חן עדין,..."

דוגמאות מספקות ל-LLM הקשר, פורמט או סגנון של הפלט הרצוי. הן עוזרות למודל להבין את המשימה הספציפית וליצור תגובות מדויקות ורלוונטיות יותר.

### שרשרת מחשבה

שרשרת מחשבה היא טכניקה מעניינת מאוד, משום שהיא מעבירה את ה-LLM דרך סדרה של שלבים. הרעיון הוא להנחות את ה-LLM כך שיבין איך לבצע פעולה מסוימת. עיינו בדוגמה הבאה, עם שרשרת מחשבה ובלעדיה:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

ה-LLM עונה 5, וזו תשובה שגויה. התשובה הנכונה היא תפוח אחד, לפי החישוב (5 -3 -2 + 1 = 1).

אז איך נלמד את ה-LLM לעשות זאת נכון?

ננסה להשתמש בשרשרת מחשבה. יישום של שרשרת מחשבה פירושו:

1. לתת ל-LLM דוגמה דומה.
1. להציג את החישוב ולהראות איך לחשב אותו נכון.
1. לספק את ההנחיה המקורית.

כך עושים זאת:

- הנחיה: "לליסה יש 7 תפוחים, היא זורקת תפוח אחד, נותנת 4 תפוחים לבארט ובארט מחזיר לה תפוח אחד:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  לאליס יש 5 תפוחים, היא זורקת 3 תפוחים, נותנת 2 לבוב ובוב מחזיר לה תפוח אחד. כמה תפוחים יש לאליס?"
  תשובה: 1

שימו לב שאנחנו כותבים הנחיות ארוכות הרבה יותר, הכוללות דוגמה נוספת וחישוב, ואחריהם את ההנחיה המקורית, וכך מגיעים לתשובה הנכונה: 1.

כפי שאתם רואים, שרשרת מחשבה היא טכניקה יעילה מאוד.

### ידע שנוצר

פעמים רבות, כשרוצים לבנות הנחיה, רוצים לעשות זאת באמצעות הנתונים של החברה שלכם. רוצים שחלק מההנחיה יתבסס על נתוני החברה, ושחלק אחר יהיה ההנחיה עצמה שמעניינת אתכם.

לדוגמה, כך יכולה להיראות ההנחיה שלכם אם אתם עוסקים בתחום הביטוח:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

למעלה אפשר לראות כיצד ההנחיה נבנית באמצעות תבנית. בתבנית יש כמה משתנים, המצוינים באמצעות `{{variable}}`, שיוחלפו בערכים ממשיים מממשק API של החברה.

הנה דוגמה לאופן שבו ההנחיה עשויה להיראות לאחר שהמשתנים הוחלפו בתוכן מהחברה שלכם:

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

הרצת ההנחיה הזאת דרך LLM תניב תגובה כמו זו:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

כפי שאתם רואים, הוא גם מציע ביטוח חיים, שאותו לא היה אמור להציע. התוצאה הזאת מעידה שעלינו למטב את ההנחיה ולנסח אותה באופן ברור יותר בנוגע למה שהיא יכולה לאפשר. לאחר כמה _ניסיונות וטעויות_, הגענו להנחיה הבאה:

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

שימו לב שהוספת _type_ ו-_cost_, וכן השימוש במילת המפתח _restrict_, עוזרים ל-LLM להבין מה אנחנו רוצים.

כעת נקבל את התגובה הבאה:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

מטרת הדוגמה הזאת הייתה להראות שלמרות השימוש בטכניקה בסיסית כמו _ידע שנוצר_, ברוב המקרים עדיין צריך למטב את ההנחיה כדי להשיג את התוצאה הרצויה.

### מהפשוט למורכב

הרעיון בניסוח הנחיות מהפשוט למורכב הוא לפרק בעיה גדולה יותר לבעיות משנה. כך עוזרים להנחות את ה-LLM כיצד "להתגבר" על הבעיה הגדולה. דוגמה טובה לכך יכולה להיות מדעי הנתונים, שבהם אפשר לבקש מה-LLM לחלק בעיה כך:

> הנחיה: איך לבצע מדע נתונים ב-5 שלבים?

והעוזר מבוסס הבינה המלאכותית עונה:

1. איסוף נתונים
1. ניקוי נתונים
1. ניתוח נתונים
1. הצגת נתונים בתרשים
1. הצגת הנתונים

### שיפור עצמי, ביקורת על התוצאות

עם בינה מלאכותית גנרטיבית ו-LLM, אי אפשר לסמוך על הפלט. צריך לאמת אותו. אחרי הכול, ה-LLM רק מציג את הדבר הבא שסביר ביותר שייאמר, ולא את הדבר הנכון. לכן כדאי לבקש מה-LLM לבקר את עצמו, וכך מגיעים לטכניקת השיפור העצמי.

כך היא פועלת: מבצעים את השלבים הבאים:

1. הנחיה ראשונית המבקשת מה-LLM לפתור בעיה
1. ה-LLM עונה
1. אתם מבקרים את התשובה ומבקשים מהבינה המלאכותית לשפר אותה
1. ה-LLM עונה שוב, והפעם מביא בחשבון את הביקורת ומציע פתרונות שהגה

אפשר לחזור על התהליך הזה כמה פעמים שרוצים.

הנה דוגמה לשימוש בטכניקה הזאת:

> הנחיה: "צור Web API ב-Python עם נתיבים למוצרים וללקוחות"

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

> הנחיה: הצע 3 שיפורים לקוד שלמעלה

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

כפי שאתם רואים, התשובה של הבינה המלאכותית למעלה משפרת את הקוד הראשון שהוצע, הודות לביקורת על התשובה הראשונה.

### ניסוח הנחיות מאיוטי

ניסוח הנחיות מאיוטי הוא טכניקה שדומה לשיפור עצמי, אך עיקרה בבקשה מה-LLM להסביר את עצמו. המטרה היא לצמצם חוסר עקביות בפלט של ה-LLM, כדי לוודא שהוא מגיע לתשובה הנכונה. כך פועל התהליך:

1. בקשו מה-LLM לענות על שאלה
1. בקשו מה-LLM להסביר כל חלק בתשובה לעומק רב יותר.
1. אם יש חוסר עקביות, דחו את החלקים הלא עקביים.

חזרו על שלבים 2 ו-3 עד שתעברו על כל החלקים ותהיו מרוצים מהתשובה.

הנה דוגמה להנחיה:

> הנחיה: איך אוכל ליצור תוכנית להתמודדות עם משבר כדי לצמצם את הנזק ממגפה ב-5 שלבים?
> תשובת ה-LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

זוהו 5 שלבים, אבל האם נוכל לקבוע אם הם נכונים? נבקש מה-LLM להסביר כל שלב:

> הנחיה: הסבר את השלב הראשון ביתר פירוט. מהם הסיכונים הכרוכים במגפה, בפירוט?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

בשלב הזה אנחנו רוצים לוודא שה-LLM צודק, ולכן נבקש ממנו להסביר את הסיכון הראשון ביתר פירוט ונקווה שהתשובה תהיה עקבית עם התשובה שלמעלה:

> הנחיה: במגפה, מהו הסיכון הגדול ביותר ומדוע?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> מהם שני הסיכונים הגדולים ביותר במגפה?

```text
The two biggest risks are loss of life and loss of business.
```

בשלב הזה ה-LLM עקבי ומציין את "החיים" ואת "העסקים" כשני הסיכונים העיקריים. כעת אפשר להמשיך לשלב הבא בביטחון סביר. עם זאת, לא כדאי לסמוך על ה-LLM בעיניים עצומות; תמיד צריך לאמת את הפלט.

## גוונו את הפלט

מטבעם, LLMs אינם דטרמיניסטיים, כלומר תקבלו תוצאות שונות בכל פעם שתריצו את אותה ההנחיה. נסו למשל את ההנחיה הבאה:

> "צור קוד עבור Web API ב-Python"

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

הרצה נוספת של אותה הנחיה מניבה תגובה מעט שונה:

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

זה תלוי במה שאתם מנסים לעשות. אם אתם רוצים תגובה מסוימת, זו בעיה. אם אתם מסתפקים בפלט מגוון כמו "צור 3 שאלות כלשהן על גאוגרפיה", זו לא בעיה.

### שימוש בטמפרטורה כדי לגוון את הפלט

בסדר, החלטנו להגביל את הפלט כדי שיהיה צפוי יותר, כלומר דטרמיניסטי יותר. איך עושים זאת?

טמפרטורה היא ערך בין 0 ל-1, כאשר 0 הוא הדטרמיניסטי ביותר ו-1 הוא המגוון ביותר. ערך ברירת המחדל הוא 0.7. נראה מה קורה בשתי הרצות של אותה הנחיה כאשר הטמפרטורה מוגדרת ל-0.1:

> "צור קוד עבור Web API ב-Python"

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

יש הבדל זעיר בלבד בין שני הפלטים האלה. הפעם נעשה את ההפך ונגדיר את הטמפרטורה ל-0.9:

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

והניסיון השני עם ערך טמפרטורה של 0.9:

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

כפי שאתם רואים, התוצאות שונות זו מזו מאוד.

> שימו לב, יש עוד פרמטרים שאפשר לשנות כדי לגוון את הפלט, כמו top-k, top-p, repetition penalty, length penalty ו-diversity penalty, אך הם חורגים מתחום הלימוד הזה.

## שיטות עבודה מומלצות

יש הרבה שיטות שאפשר ליישם כדי לנסות להשיג את מה שרוצים. ככל שתשתמשו יותר ויותר בהנחיות, תמצאו את הסגנון שלכם.

בנוסף לטכניקות שסקרנו, יש כמה שיטות עבודה מומלצות שכדאי להביא בחשבון כשכותבים הנחיות ל-LLM.

הנה כמה שיטות עבודה מומלצות שכדאי להביא בחשבון:

- **ציינו את ההקשר**. ההקשר חשוב; ככל שתוכלו לציין פרטים נוספים, כמו תחום, נושא וכדומה, כך ייטב.
- הגבילו את הפלט. אם אתם רוצים מספר מסוים של פריטים או אורך מסוים, ציינו זאת.
- **ציינו גם מה וגם איך**. זכרו לציין גם מה אתם רוצים וגם איך אתם רוצים זאת. לדוגמה: "צרו Web API ב-Python עם נתיבי products ו-customers, וחלקו אותו ל-3 קבצים".
- **השתמשו בתבניות**. לעיתים קרובות תרצו להעשיר את ההנחיות שלכם בנתונים מהחברה שלכם. השתמשו בתבניות לשם כך. תבניות יכולות לכלול משתנים שאותם מחליפים בנתונים אמיתיים.
- **הקפידו על איות נכון**. מודלי LLM עשויים לספק לכם תשובה נכונה, אבל אם תקפידו על איות נכון, תקבלו תשובה טובה יותר.

## משימה

מתוך תיקיית השורש של המאגר, התקינו את התלויות עבור משימת Flask ואת פתרון הייחוס.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

הפעילו את תוכנית ההתחלה מתוך תיקיית השורש של המאגר.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

הנה קוד Python שמדגים איך לבנות API פשוט באמצעות Flask:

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

השתמשו בעוזר AI כמו GitHub Copilot או ChatGPT והחילו את טכניקת "self-refine" כדי לשפר את הקוד.

## פתרון

נסו לפתור את המשימה על ידי הוספת הנחיות מתאימות לקוד.

> [!TIP]
> נסחו הנחיה שמבקשת ממנו לשפר את הקוד; כדאי להגביל את מספר השיפורים. אפשר גם לבקש ממנו לשפר אותו באופן מסוים, למשל מבחינת ארכיטקטורה, ביצועים, אבטחה וכדומה.

[פתרון](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

לאחר עצירת שרת תוכנית ההתחלה, הריצו את הפתרון באמצעות אותה סביבת Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## בדיקת ידע

למה כדאי להשתמש בהנחיות מסוג chain-of-thought? הציגו תשובה נכונה אחת ו-2 תשובות שגויות.

1. כדי ללמד את ה-LLM איך לפתור בעיה.
1. B, כדי ללמד את ה-LLM למצוא שגיאות בקוד.
1. C, כדי להנחות את ה-LLM להציע פתרונות שונים.

A: 1, כי chain-of-thought עוסק בהצגת הדרך שבה ה-LLM יכול לפתור בעיה, באמצעות סדרת שלבים ובעיות דומות והאופן שבו הן נפתרו.

## 🚀 אתגר

זה עתה השתמשתם בטכניקת self-refine במשימה. בחרו תוכנית כלשהי שבניתם וחשבו אילו שיפורים הייתם רוצים להחיל עליה. כעת השתמשו בטכניקת self-refine כדי להחיל את השינויים שהצעתם. מה חשבתם על התוצאה, טובה יותר או גרועה יותר?

## עבודה נהדרת! המשיכו ללמוד

לאחר שתשלימו את השיעור הזה, בקרו ב[אוסף הלמידה שלנו בנושא בינה מלאכותית יוצרת](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) כדי להמשיך להעמיק את הידע שלכם בבינה מלאכותית יוצרת!

עברו לשיעור 6, שבו ניישם את הידע שלנו בהנדסת הנחיות באמצעות [בניית אפליקציות ליצירת טקסט](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->