# Fejlett promptok létrehozása

[![Fejlett promptok létrehozása](../../../translated_images/hu/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Foglaljuk össze az előző fejezetben tanultakat:

> A prompt _tervezés_ az a folyamat, amelynek során **relevánsabb válaszok felé tereljük a modellt** hasznosabb utasítások vagy kontextus megadásával.

A promptírásnak két lépése is van: a prompt összeállítása releváns kontextus megadásával, valamint a _optimalizálása_, azaz a prompt fokozatos javítása.

Eddigre már megértettük a promptírás alapjait, de mélyebbre kell ásnunk. Ebben a fejezetben a különféle promptok kipróbálásától eljutunk annak megértéséig, hogy miért jobb az egyik prompt a másiknál. Megtanulod, hogyan állíts össze promptokat néhány alapvető technikát követve, amelyek bármely LLM-re alkalmazhatók.

## Bevezetés

Ebben a fejezetben a következő témákat vesszük át:

- Bővítsd a prompttervezéssel kapcsolatos ismereteidet különböző technikák alkalmazásával a promptjaidban.
- Állítsd be a promptokat úgy, hogy változatos kimenetet adjanak.

## Tanulási célok

A lecke elvégzése után képes leszel:

- Olyan prompttervezési technikákat alkalmazni, amelyek javítják a promptok eredményét.
- Változatos vagy determinisztikus promptolást végezni.

## Prompttervezés

A prompttervezés olyan promptok létrehozásának folyamata, amelyek a kívánt eredményt adják. A prompttervezés nem csupán szöveges promptok megírásából áll. Nem mérnöki szakterület, sokkal inkább olyan technikák összessége, amelyeket a kívánt eredmény elérésére alkalmazhatsz.

### Példa egy promptra

Vegyünk egy egyszerű promptot:

> Írj 10 kérdést a földrajzról.

Ezzel a prompttal valójában többféle promptolási technikát is alkalmazol.

Bontsuk ezt részekre.

- **Kontextus**, megadod, hogy a kérdések a „földrajzról” szóljanak.
- **A kimenet korlátozása**, legfeljebb 10 kérdést szeretnél.

### Az egyszerű promptolás korlátai

Lehet, hogy a kívánt eredményt kapod, de az is lehet, hogy nem. A kérdések elkészülnek, de a földrajz tág téma, és a következő okok miatt előfordulhat, hogy nem azt kapod, amit szeretnél:

- **Tág téma**, nem tudhatod, hogy országokról, fővárosokról, folyókról vagy valami másról szólnak-e a kérdések.
- **Formátum**, mi van akkor, ha azt szeretnéd, hogy a kérdések meghatározott formátumúak legyenek?

Amint láthatod, sok mindent figyelembe kell venni a promptok létrehozásakor.

Eddig egy egyszerű promptpéldát láttunk, de a generatív MI sokkal többre képes, és számos munkakörben, illetve iparágban segíthet az embereknek. Nézzünk meg néhány alapvető technikát.

### Promptolási technikák

Először is meg kell értenünk, hogy a promptolás egy _kialakulóban lévő_ tulajdonsága az LLM-nek. Ez azt jelenti, hogy nem a modellbe épített funkcióról van szó, hanem valamiről, amit a modell használata közben fedezünk fel.

Van néhány alapvető technika, amellyel promptokat adhatunk egy LLM-nek. Nézzük meg ezeket.

- **Zero-shot promptolás**, ez a promptolás legalapvetőbb formája. Egyetlen promptból áll, amely a kizárólag a tanítási adataira támaszkodó LLM-től kér választ.
- **Few-shot promptolás**, ez a promptolási típus egy vagy több példával irányítja az LLM-et, amelyekre támaszkodva megalkothatja a választ.
- **Gondolatmenet-lánc**, ez a promptolási típus arra utasítja az LLM-et, hogy bontsa lépésekre a problémát.
- **Generált ismeretek**, a prompt válaszának javításához a prompt mellé generált tényeket vagy ismereteket is megadhatsz.
- **A legegyszerűbbtől a legösszetettebbig**, a gondolatmenet-lánchoz hasonlóan ez a technika is egy probléma lépések sorozatára bontásáról szól, majd arra kéri az LLM-et, hogy ezeket a lépéseket sorrendben hajtsa végre.
- **Önfinomítás**, ennél a technikánál az LLM kimenetét értékeljük, majd arra kérjük, hogy javítsa azt.
- **Maieutikus promptolás**. Itt azt szeretnéd elérni, hogy az LLM helyes választ adjon, ezért arra kéred, hogy magyarázza el a válasz különböző részeit. Ez az önfinomítás egyik formája.

### Zero-shot promptolás

Ez a promptolási módszer nagyon egyszerű: egyetlen promptból áll. Valószínűleg ezt a technikát használod, amikor elkezdesz ismerkedni az LLM-ekkel. Íme egy példa:

- Prompt: „Mi az algebra?”
- Válasz: „Az algebra a matematika egyik ága, amely a matematikai szimbólumokat és az ezek átalakítására vonatkozó szabályokat tanulmányozza.”

### Few-shot promptolás

Ez a promptolási módszer néhány példa megadásával segíti a modellt. Egyetlen, további, feladatspecifikus adatokat tartalmazó promptból áll. Íme egy példa:

- Prompt: „Írj verset Shakespeare stílusában. Íme néhány példa Shakespeare szonettjeire:
  18. szonett: „Hasonlítsalak-e egy nyári naphoz? Te kedvesebb és szelídebb vagy...”
  116. szonett: „Ne álljon akadály az igaz szívek házasságának útjába. Nem szerelem az, amely megváltozik, ha változást lát...”
  132. szonett: „Szeretem szemed, mely, mintha szánna engem, tudja, hogy szíved megvetése kínoz...”
  Most írj szonettet a hold szépségéről.”
- Válasz: „Az égen lágyan ragyog a hold, ezüstös fénye gyengéd bájjal árad...”

A példák megadják az LLM-nek a kívánt kimenet kontextusát, formátumát vagy stílusát. Segítenek a modellnek megérteni az adott feladatot, és pontosabb, relevánsabb válaszokat létrehozni.

### Gondolatmenet-lánc

A gondolatmenet-lánc egy nagyon érdekes technika, amelynek során egy lépéssorozaton vezetjük végig az LLM-et. Az a cél, hogy úgy utasítsuk az LLM-et, hogy megértse, hogyan kell valamit elvégezni. Nézzük meg a következő példát gondolatmenet-lánccal és anélkül:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

Az LLM 5-öt válaszol, ami helytelen. A helyes válasz 1 alma, a számítás alapján (5 -3 -2 + 1 = 1).

Hogyan taníthatjuk meg tehát az LLM-et arra, hogy helyesen végezze el ezt a feladatot?

Próbáljuk ki a gondolatmenet-láncot. Alkalmazása a következőket jelenti:

1. Adjunk az LLM-nek egy hasonló példát.
1. Mutassuk be a számítást és annak helyes elvégzését.
1. Adjuk meg az eredeti promptot.

Így néz ki:

- Prompt: „Lisának 7 almája van, eldob 1 almát, ad 4 almát Bartnak, Bart pedig visszaad egyet:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice-nek 5 almája van, eldob 3 almát, ad 2-t Bobnak, Bob pedig visszaad egyet. Hány almája van Alice-nek?”
  Válasz: 1

Figyeld meg, hogy egy másik példával és a számítás bemutatásával lényegesen hosszabb promptokat írunk, majd megadjuk az eredeti promptot, így jutunk el a helyes, 1-es válaszhoz.

Amint láthatod, a gondolatmenet-lánc nagyon hatékony technika.

### Generált ismeretek

Gyakran előfordul, hogy a promptot a saját céged adatai alapján szeretnéd összeállítani. A prompt egyik része a cégtől származik, a másik pedig maga a téged érdeklő prompt.

Például a biztosítási ágazatban így nézhet ki a prompt:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Fent láthatod, hogyan áll össze a prompt egy sablon segítségével. A sablonban számos változó szerepel, amelyeket a `{{variable}}`jelöl, és amelyeket egy vállalati API-ból származó tényleges értékek helyettesítenek.

Íme egy példa arra, hogyan nézhet ki a prompt, miután a változókat a vállalattól származó tartalommal helyettesítettük:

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

Ha ezt a promptot egy LLM-nek adjuk, a következőhöz hasonló választ kapunk:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Amint láthatod, az életbiztosítást is javasolja, pedig nem kellene. Ez arra utal, hogy optimalizálnunk kell a promptot, és egyértelműbbé kell tennünk, hogy mire terjedhet ki. Némi _próbálkozás és tévedés_, után a következő prompthoz jutunk:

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

Figyeld meg, hogy a _típus_ és a _költség_ hozzáadásával, valamint a _korlátoz_ kulcsszó használatával az LLM jobban megérti, mit szeretnénk.

Most a következő választ kapjuk:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

A példa lényege az volt, hogy bemutassa: bár egy olyan alapvető technikát használunk, mint a _generált ismeretek_, a kívánt eredmény eléréséhez a legtöbb esetben még így is optimalizálnunk kell a promptot.

### A legegyszerűbbtől a legösszetettebbig

A legegyszerűbbtől a legösszetettebbig haladó promptolás lényege, hogy egy nagyobb problémát részproblémákra bontunk. Így segítesz az LLM-nek „meghódítani” a nagyobb problémát. Jó példa erre az adattudomány: megkérheted az LLM-et, hogy bontsa fel a problémát például így:

> Prompt: Hogyan végezzünk adattudományi munkát 5 lépésben?

A MI-asszisztens válasza:

1. Adatok gyűjtése
1. Adatok tisztítása
1. Adatok elemzése
1. Adatok ábrázolása
1. Eredmények bemutatása

### Önfinomítás, az eredmények kritikai értékelése

A generatív MI és az LLM-ek kimenetében nem bízhatsz meg feltétel nélkül. Ellenőrizned kell. Végtére is az LLM csupán azt jeleníti meg, hogy mi a következő legvalószínűbb dolog, amit mondani lehet, nem pedig azt, hogy mi a helyes. Ezért érdemes arra kérni az LLM-et, hogy értékelje saját magát; ez vezet el az önfinomítás technikájához.

A működése a következő lépésekből áll:

1. Kezdeti prompt, amelyben megkérjük az LLM-et egy probléma megoldására
1. Az LLM válaszol
1. Értékeled a választ, és megkéred a MI-t, hogy javítsa tovább
1. Az LLM ismét válaszol, ezúttal figyelembe veszi a kritikát, és javaslatot tesz az általa kidolgozott megoldásokra

Ezt a folyamatot annyiszor ismételheted meg, ahányszor csak szeretnéd.

Íme egy példa a technika alkalmazására:

> Prompt: „Hozz létre egy Python Web API-t products és customers útvonalakkal”

A MI válasza:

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

> Prompt: javasolj 3 javítást a fenti kódhoz

A MI válasza:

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

Amint láthatod, a fenti MI-válasz az elsőként javasolt kódot javítja az első válasz kritikája alapján.

### Maieutikus promptolás

A maieutikus promptolás az önfinomításhoz hasonló technika, de inkább arra kéri az LLM-et, hogy magyarázza el a válaszát. A cél az LLM kimenetének következetlenségeit csökkenteni, hogy biztosítsuk a helyes válaszhoz vezető utat. A követendő munkamenet:

1. Kérd meg az LLM-et, hogy válaszoljon egy kérdésre.
1. Kérd meg az LLM-et, hogy a válasz minden részét magyarázza el részletesebben.
1. Ha következetlenséget találsz, hagyd figyelmen kívül a következetlen részeket.

Ismételd meg a 2. és 3. lépést, amíg végig nem vettél minden részt, és elégedett nem vagy a válasszal.

Íme egy példaprompt:

> prompt: Hogyan készíthetek 5 lépésben egy világjárvány hatásainak enyhítésére szolgáló válságtervet?
> Az LLM válasza:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Öt lépést sorolt fel, de meg tudjuk állapítani, hogy helyesek-e? Kérjük meg az LLM-et, hogy magyarázza el az egyes lépéseket:

> prompt: Magyarázd el részletesebben az első lépést. Milyen kockázatokkal jár részletesen egy világjárvány?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Ekkor meg akarunk győződni arról, hogy az LLM helyesen válaszol-e, ezért megkérjük, hogy részletesebben magyarázza el az első kockázatot, és reméljük, hogy a válasz összhangban lesz a fentivel:

> prompt: Világjárvány esetén mi a legnagyobb kockázat, és miért?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Melyik a két legnagyobb kockázat egy világjárvány esetén?

```text
The two biggest risks are loss of life and loss of business.
```

Ekkor az LLM következetes, és az „életet”, valamint az „üzletet” említi a két legnagyobb kockázatként. Most továbbléphetünk a következő lépésre, és viszonylag magabiztosak lehetünk. Az LLM-ben azonban nem szabad vakon megbíznunk: mindig ellenőrizzük a kimenetet.

## Változtasd a kimenetet

Az LLM-ek természetüknél fogva nem determinisztikusak, vagyis ugyanazt a promptot lefuttatva minden alkalommal eltérő eredményt kaphatsz. Próbáld ki például a következő promptot:

> „Készíts kódot egy Python Web API-hoz”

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

Ugyanazt a promptot ismét lefuttatva egy kissé eltérő választ kapunk:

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

> Problémát jelent tehát a változatos kimenet?

Attól függ, mit szeretnél elérni. Ha konkrét választ szeretnél, akkor igen. Ha megfelel egy változatos kimenet, például „Írj bármilyen 3 kérdést a földrajzról”, akkor nem.

### A kimenet változatossá tétele a hőmérséklettel

Rendben, úgy döntöttünk, hogy korlátozzuk a kimenetet, hogy kiszámíthatóbb, azaz determinisztikusabb legyen. Hogyan tehetjük ezt meg?

A hőmérséklet 0 és 1 közötti érték: 0 esetén a kimenet a leginkább determinisztikus, 1 esetén pedig a legváltozatosabb. Az alapértelmezett érték 0,7. Nézzük meg, mi történik, ha ugyanazt a promptot kétszer futtatjuk 0,1-es hőmérséklettel:

> „Készíts kódot egy Python Web API-hoz”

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

A prompt ismételt futtatásakor ezt az eredményt kapjuk:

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

A két kimenet között csak apró eltérés van. Most próbáljuk meg az ellenkezőjét: állítsuk a hőmérsékletet 0,9-re:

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

és a második próbálkozásnál is 0,9 legyen a hőmérséklet értéke:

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

Amint láthatod, az eredmények aligha lehetnének változatosabbak.

> Vedd figyelembe, hogy más paramétereket is módosíthatsz a kimenet változatosságának szabályozására, például a top-k, a top-p, az ismétlési büntetés, a hosszúsági büntetés és a változatossági büntetés értékét, ezek azonban kívül esnek ennek a tananyagnak a keretein.

## Bevált gyakorlatok

Számos módszert alkalmazhatsz, hogy megpróbáld elérni, amit szeretnél. Ahogy egyre többet használsz promptokat, kialakul a saját stílusod.

Az eddig áttekintett technikák mellett érdemes néhány bevált gyakorlatot is szem előtt tartani, amikor promptot írsz egy LLM-nek.

Íme néhány bevált gyakorlat, amelyet érdemes szem előtt tartani:

- **A kontextus megadása**. A kontextus fontos: minél több részletet adsz meg, például a szakterületről és a témáról, annál jobb.
- Korlátozd a kimenetet. Ha meghatározott számú elemet vagy bizonyos hosszúságot szeretnél, add meg ezt.
- **Add meg, hogy mit és hogyan szeretnél**. Ne felejtsd el megadni, hogy mit szeretnél, és azt is, hogyan valósítsa meg, például: „Készíts egy Python Web API-t products és customers útvonalakkal, és oszd fel 3 fájlra.”
- **Használj sablonokat**. Gyakran előfordul, hogy a vállalatod adataival szeretnéd kiegészíteni a promptokat. Ehhez használj sablonokat. A sablonok változókat tartalmazhatnak, amelyeket tényleges adatokkal helyettesíthetsz.
- **Írj helyesen**. Az LLM-ek helyes választ adhatnak, de ha helyesen írsz, jobb választ kapsz.

## Feladat

A Flask-feladat és a mintamegoldás függőségeinek telepítéséhez lépj a repository gyökerébe.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Indítsd el a kezdőalkalmazást a repository gyökeréből.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Íme egy Python-kód, amely bemutatja, hogyan készíthetsz egyszerű API-t Flask használatával:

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

Használj egy AI-asszisztenst, például a GitHub Copilotot vagy a ChatGPT-t, és alkalmazd a „self-refine” technikát a kód továbbfejlesztéséhez.

## Megoldás

Próbáld megoldani a feladatot úgy, hogy megfelelő promptokat adsz hozzá a kódhoz.

> [!TIP]
> Fogalmazz meg egy promptot, amelyben a továbbfejlesztésére kéred. Érdemes korlátozni, hogy hány fejlesztést végezzen. Azt is megadhatod, hogy milyen szempontból fejlessze tovább, például architektúra, teljesítmény vagy biztonság terén.

[Megoldás](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

A kezdő szerver leállítása után futtasd a megoldást ugyanabban a Python-környezetben.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Ellenőrizd a tudásodat

Miért használnék gondolatmenet-láncolásos promptolást? Mutass 1 helyes és 2 helytelen választ.

1. Azért, hogy megtanítsam az LLM-et egy probléma megoldására.
1. B, Azért, hogy megtanítsam az LLM-et a kódhibák felismerésére.
1. C, Azért, hogy arra utasítsam az LLM-et, hogy különböző megoldásokkal álljon elő.

A: 1, mert a gondolatmenet-láncolás arról szól, hogy lépések sorozatának, valamint hasonló problémáknak és azok megoldási módjának bemutatásával megmutatjuk az LLM-nek, hogyan oldjon meg egy problémát.

## 🚀 Kihívás

A feladatban most a self-refine technikát használtad. Válassz ki egy általad készített programot, és gondold át, milyen fejlesztéseket szeretnél rajta elvégezni. Ezután alkalmazd a self-refine technikát a javasolt módosítások végrehajtására. Mit gondolsz az eredményről: jobb vagy rosszabb lett?

## Szép munka! Folytasd a tanulást

A lecke elvégzése után nézd meg a [Generatív AI tananyaggyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább bővítsd a generatív AI-val kapcsolatos tudásodat!

Lépj tovább a 6. leckére, ahol a prompttervezésről szerzett ismereteinket alkalmazzuk [szöveggeneráló alkalmazások készítésére](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->