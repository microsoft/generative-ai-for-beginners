# Haladó promptok létrehozása

[![Haladó promptok létrehozása](../../../translated_images/hu/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Foglaljuk össze az előző fejezet néhány tanulságát:

> A prompt _tervezése_ az a folyamat, amelynek során hasznosabb utasítások vagy kontextus megadásával **a relevánsabb válaszok felé tereljük a modellt**.

A promptok megírásának két lépése van: a prompt összeállítása releváns kontextus megadásával, valamint az _optimalizálás_, vagyis a prompt fokozatos továbbfejlesztése.

Eddigre már van némi alapvető ismeretünk arról, hogyan írjunk promptokat, de mélyebbre kell ásnunk. Ebben a fejezetben a különféle promptok kipróbálásától eljutunk annak megértéséig, hogy miért jobb az egyik prompt a másiknál. Megtanulod, hogyan állíts össze promptokat néhány alapvető technikával, amelyek bármely LLM-re alkalmazhatók.

## Bevezetés

Ebben a fejezetben a következő témákkal foglalkozunk:

- Bővítsd a prompttervezéssel kapcsolatos ismereteidet különböző technikák alkalmazásával a promptjaidban.
- Állítsd be a promptjaidat úgy, hogy változatos kimenetet adjanak.

## Tanulási célok

A lecke elvégzése után képes leszel:

- Olyan prompttervezési technikákat alkalmazni, amelyek javítják a promptjaid eredményét.
- Változatos vagy determinisztikus promptolást végezni.

## Prompttervezés

A prompttervezés olyan promptok létrehozásának folyamata, amelyek a kívánt eredményt adják. A prompttervezés többről szól, mint egy szöveges prompt megírásáról. A prompttervezés nem mérnöki tudományág, inkább olyan technikák összessége, amelyeket a kívánt eredmény eléréséhez alkalmazhatsz.

### Példa egy promptra

Vegyünk egy ilyen egyszerű promptot:

> Készíts 10 kérdést földrajzból.

Ezzel a prompttal valójában több különböző prompttechnikát alkalmazol.

Bontsuk ezt részekre.

- **Kontextus**, megadod, hogy a kérdések a „földrajzról” szóljanak.
- **A kimenet korlátozása**, legfeljebb 10 kérdést szeretnél.

### Az egyszerű promptolás korlátai

Lehet, hogy elérjük a kívánt eredményt, de az is lehet, hogy nem. A kérdéseket megkapod, de a földrajz tág téma, és a következő okok miatt nem biztos, hogy azt kapod, amit szeretnél:

- **Tág téma**, nem tudod, hogy az országokról, fővárosokról, folyókról vagy másról fognak-e szólni a kérdések.
- **Formátum**, mi van, ha azt szeretnéd, hogy a kérdések egy bizonyos formátumban jelenjenek meg?

Amint láthatod, sok mindent kell figyelembe venni a promptok létrehozásakor.

Eddig egy egyszerű prompt példáját láttuk, de a generatív MI ennél sokkal többre képes, és különféle szerepkörökben és iparágakban dolgozó embereknek segíthet. Nézzünk meg néhány alapvető technikát.

### Promptolási technikák

Először is meg kell értenünk, hogy a promptolás az LLM egy _emergens_ tulajdonsága. Ez azt jelenti, hogy nem a modellbe épített funkció, hanem valami, amit a modell használata során fedezünk fel.

Néhány alapvető technikával promptolhatunk egy LLM-et. Nézzük meg őket.

- **Zero-shot promptolás**, ez a promptolás legegyszerűbb formája. Egyetlen promptból áll, amely a kizárólag a tanítóadatokon alapuló választ kér az LLM-től.
- **Few-shot promptolás**, ez a promptolási típus egy vagy több példa megadásával irányítja az LLM-et, amelyekre támaszkodva megalkothatja a válaszát.
- **Gondolatmenet-lánc**, ez a promptolási típus megmondja az LLM-nek, hogyan bontson egy problémát lépésekre.
- **Generált tudás**, a prompt válaszának javításához a prompt mellett generált tényeket vagy ismereteket is megadhatsz.
- **Az egyszerűbbtől a bonyolultabb felé**, a gondolatmenet-lánchoz hasonlóan ez a technika egy probléma lépések sorozatára bontásáról szól, majd ezeknek a lépéseknek a sorrendben történő végrehajtását kéri.
- **Önfinomítás**, ez a technika az LLM kimenetének bírálatáról és a továbbfejlesztés kéréséről szól.
- **Maieutikus promptolás**. Ennek során azt szeretnénk biztosítani, hogy az LLM helyesen válaszoljon, ezért arra kérjük, hogy magyarázza el a válasz különböző részeit. Ez az önfinomítás egyik formája.

### Zero-shot promptolás

Ez a promptolási módszer nagyon egyszerű, egyetlen promptból áll. Valószínűleg ezt a technikát használod, amikor elkezdesz ismerkedni az LLM-ekkel. Íme egy példa:

- Prompt: „Mi az algebra?”
- Válasz: „Az algebra a matematika egyik ága, amely a matematikai szimbólumokat és az ezek átalakítására vonatkozó szabályokat tanulmányozza.”

### Few-shot promptolás

Ez a promptolási módszer néhány példa megadásával segíti a modellt a kérés teljesítésében. Egyetlen, további, feladatspecifikus adatokat tartalmazó promptból áll. Íme egy példa:

- Prompt: „Írj egy verset Shakespeare stílusában. Íme néhány példa Shakespeare szonettjeire:
  18. szonett: „Hasonlítsalak egy nyári naphoz? Te bájosabb vagy, szelídebb...”
  116. szonett: „Ne álljon semmi akadály az igaz szívek frigye elé. Nem szerelem az, amely változik, ha változást lát...”
  132. szonett: „Szeretlek, szemed, mely rám szánakozva néz, s tudja, hogy szíved megvetése kínoz engem,...”
  Most írj egy szonettet a hold szépségéről.”
- Válasz: „Az égbolton a hold szelíden ragyog, ezüstös fénye gyengéd bájjal árad,...”

A példák megadják az LLM-nek a kívánt kimenet kontextusát, formátumát vagy stílusát. Segítenek a modellnek megérteni a konkrét feladatot, és pontosabb, relevánsabb válaszokat generálni.

### Gondolatmenet-lánc

A gondolatmenet-lánc nagyon érdekes technika, mivel lépések sorozatán vezeti végig az LLM-et. Az a cél, hogy úgy adjunk utasítást az LLM-nek, hogy megértse, hogyan kell elvégeznie valamit. Nézzük meg a következő példát gondolatmenet-lánccal és anélkül:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

Az LLM válasza 5, ami helytelen. A helyes válasz 1 alma, a számítás alapján (5 -3 -2 + 1 = 1).

Hogyan taníthatjuk meg tehát az LLM-nek, hogy helyesen végezze el ezt?

Próbáljuk meg a gondolatmenet-láncot. Ennek alkalmazása a következőket jelenti:

1. Adjunk az LLM-nek egy hasonló példát.
1. Mutassuk be a számítást, és azt, hogyan kell helyesen elvégezni.
1. Adjuk meg az eredeti promptot.

Így néz ki:

- Prompt: „Lisának 7 almája van, eldob 1 almát, ad 4 almát Bartnak, Bart pedig visszaad neki egyet:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alicenek 5 almája van, eldob 3 almát, 2-t ad Bobnak, Bob pedig visszaad neki egyet. Hány almája van Alicenek?”
  Válasz: 1

Figyeld meg, hogy egy másik példával, egy számítással és az eredeti prompttal jóval hosszabb promptot írunk, így jutunk el a helyes, 1-es válaszhoz.

Amint láthatod, a gondolatmenet-lánc nagyon hatékony technika.

### Generált tudás

Gyakran előfordul, hogy a promptot a saját vállalatod adataival szeretnéd összeállítani. A prompt egyik részét a vállalattól származó adatokból szeretnéd kialakítani, a másik részének pedig annak a tényleges promptnak kell lennie, amelyre kíváncsi vagy.

Például, ha a biztosítási ágazatban dolgozol, a promptod így nézhet ki:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Fent láthatod, hogyan épül fel a prompt egy sablon segítségével. A sablonban számos változó található, amelyeket a `{{variable}}` jelöl, és amelyeket egy vállalati API tényleges értékekkel helyettesít.

Íme egy példa arra, hogyan nézhet ki a prompt, miután a változókat a vállalatod tartalmával helyettesítettük:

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

Ha ezt a promptot lefuttatjuk egy LLM-en, a következőhöz hasonló választ kapunk:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Amint láthatod, az életbiztosítást is javasolja, pedig nem kellene. Ez az eredmény arra utal, hogy optimalizálnunk kell a promptot, egyértelműbbé téve, hogy mit engedélyezhet. Némi _próbálkozás és tévedés_ után a következő promptig jutunk:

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

Figyeld meg, hogy a _típus_ és a _költség_ hozzáadása, valamint a _korlátoz_ kulcsszó használata hogyan segít megértetni az LLM-mel, hogy mit szeretnénk.

Most a következő választ kapjuk:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Ezzel a példával azt szerettük volna megmutatni, hogy még ha olyan alapvető technikát használunk is, mint a _generált tudás_, a kívánt eredmény eléréséhez a legtöbb esetben akkor is optimalizálnunk kell a promptot.

### Az egyszerűbbtől a bonyolultabb felé

Az egyszerűbbtől a bonyolultabb felé haladó promptolás lényege, hogy egy nagyobb problémát részproblémákra bontsunk. Így segítünk az LLM-nek „legyőzni” a nagyobb problémát. Jó példa erre az adattudomány: megkérheted az LLM-et, hogy a következő módon bontson fel egy problémát:

> Prompt: Hogyan végezhető el az adattudomány 5 lépésben?

Az MI-asszisztensed a következő választ adja:

1. Adatok gyűjtése
1. Adatok tisztítása
1. Adatok elemzése
1. Adatok ábrázolása
1. Eredmények bemutatása

### Önfinomítás: az eredmények bírálata

A generatív MI és az LLM-ek kimenetében nem bízhatsz meg vakon. Ellenőrizned kell. Végül is az LLM csak azt mondja el, mi a következő legvalószínűbb dolog, amit mondhat, nem pedig azt, hogy mi a helyes. Ezért jó ötlet megkérni az LLM-et, hogy bírálja el saját magát; ez vezet el minket az önfinomítás technikájához.

A következő lépésekből áll:

1. Kezdeti prompt, amelyben arra kérjük az LLM-et, hogy oldjon meg egy problémát
1. Az LLM válaszol
1. Te bírálod a választ, és megkéred az MI-t, hogy javítsa tovább
1. Az LLM újra válaszol, ezúttal figyelembe veszi a kritikát, és javaslatokat tesz az általa kidolgozott megoldásokra

Ezt a folyamatot annyiszor ismételheted meg, ahányszor szeretnéd.

Íme egy példa ennek a technikának az alkalmazására:

> Prompt: „Hozz létre egy Python Web API-t termékekhez és ügyfelekhez tartozó útvonalakkal”

MI-válasz:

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

> Prompt: javasolj 3 fejlesztést a fenti kódhoz

MI-válasz:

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

Amint láthatod, a fenti MI-válasz az elsőként javasolt kódot fejleszti tovább, az első válasz bírálatának köszönhetően.

### Maieutikus promptolás

A maieutikus promptolás az önfinomításhoz hasonló technika, de inkább arról szól, hogy megkérjük az LLM-et, magyarázza meg a válaszát. Célja az LLM kimenetében lévő ellentmondások csökkentése, hogy biztosítsuk a helyes válasz elérését. A követendő munkafolyamat:

1. Kérjük meg az LLM-et, hogy válaszoljon egy kérdésre
1. A válasz minden egyes részéről kérjük meg az LLM-et, hogy magyarázza el részletesebben.
1. Ha ellentmondásokat találunk, hagyjuk figyelmen kívül az ellentmondó részeket.

Ismételjük meg a 2. és 3. lépést, amíg végig nem vettük az összes részt, és elégedettek nem vagyunk a válasszal.

Íme egy példa a promptra:

> prompt: Hogyan készíthetek 5 lépésben tervet egy világjárvány kezelésére?
> LLM-válasz:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Azonosított 5 lépést, de meg tudjuk állapítani, hogy ezek helyesek-e? Kérjük meg az LLM-et, hogy magyarázza el az egyes lépéseket:

> prompt: Magyarázd el részletesebben az első lépést. Milyen kockázatokkal jár részletesen egy világjárvány?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Ezen a ponton meg akarunk bizonyosodni arról, hogy az LLM helyesen válaszolt, ezért megkérjük, hogy részletesebben magyarázza el az első kockázatot, és reméljük, hogy a magyarázat összhangban lesz a fenti válasszal:

> prompt: Világjárvány esetén melyik a legnagyobb kockázat, és miért?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Mi a két legnagyobb kockázat egy világjárvány esetén?

```text
The two biggest risks are loss of life and loss of business.
```

Ezen a ponton az LLM következetes, és az „életet” és az „üzleti tevékenységet” említi a két legnagyobb kockázatként. Most továbbléphetünk a következő lépésre, viszonylag biztosak lehetünk a válaszban. Az LLM-ben azonban nem szabad vakon megbíznunk, a kimenetét mindig ellenőriznünk kell.

## Változtasd a kimenetet

Az LLM-ek természetüknél fogva nem determinisztikusak, vagyis ugyanannak a promptnak minden egyes futtatásakor más eredményt kapsz. Próbáld ki például a következő promptot:

> „Generálj kódot egy Python Web API-hoz”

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

Ugyanennek a promptnak az újbóli futtatása kissé eltérő választ eredményez:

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

Attól függ, hogy mit szeretnél elérni. Ha konkrét választ szeretnél, akkor igen. Ha megfelel a változatos kimenet, például a „Generálj bármilyen 3 kérdést földrajzból” kérésnél, akkor nem jelent problémát.

### A kimenet változtatása a hőmérséklet segítségével

Rendben, úgy döntöttünk, hogy korlátozzuk a kimenetet, hogy kiszámíthatóbb, azaz determinisztikusabb legyen. Hogyan tehetjük ezt meg?

A hőmérséklet egy 0 és 1 közötti érték, ahol a 0 a leginkább determinisztikus, az 1 pedig a legváltozatosabb kimenetet adja. Az alapértelmezett érték 0,7. Nézzük meg, mi történik, ha ugyanazt a promptot kétszer futtatjuk 0,1-es hőmérséklet-beállítással:

> „Generálj kódot egy Python Web API-hoz”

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

A prompt újbóli futtatása a következő eredményt adja:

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

Alig van különbség a két kimenet között. Most tegyük az ellenkezőjét: állítsuk a hőmérsékletet 0,9-re:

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

és a második próbálkozásnál is állítsuk a hőmérsékletet 0,9-re:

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

> Megjegyzés: a kimenet változatosságát több más paraméterrel is módosíthatod, például a top-k, top-p, ismétlési büntetés, hosszúsági büntetés és változatossági büntetés beállításával, de ezek kívül esnek ennek a tananyagnak a keretein.

## Bevált gyakorlatok

Számos gyakorlatot alkalmazhatsz, hogy megpróbáld elérni, amit szeretnél. Ahogy egyre többet promptolsz, kialakul a saját stílusod.

Az általunk bemutatott technikákon kívül néhány bevált gyakorlatot is érdemes figyelembe venni, amikor egy LLM-nek adsz promptot.

Íme néhány bevált gyakorlat:

- **Határozd meg a kontextust**. A kontextus fontos: minél több részletet adsz meg, például a szakterületről, a témáról stb., annál jobb.
- Korlátozd a kimenetet. Ha meghatározott számú elemet vagy konkrét hosszúságot szeretnél, add meg.
- **Határozd meg, hogy mit és hogyan szeretnél**. Ne felejtsd el megadni, hogy mit szeretnél, és azt is, hogyan, például: „Készíts egy Python Web API-t products és customers útvonalakkal, és oszd fel 3 fájlra”.
- **Használj sablonokat**. Gyakran szeretnéd majd a vállalatod adataival kiegészíteni a promptjaidat. Ehhez használj sablonokat. A sablonok olyan változókat tartalmazhatnak, amelyeket tényleges adatokkal helyettesítesz.
- **Írj helyesen**. Az LLM-ek helyes választ adhatnak, de ha helyesen írsz, jobb választ kapsz.

## Feladat

A repository gyökeréből telepítsd a Flask-feladathoz és a referencia-megoldáshoz szükséges függőségeket.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Futtasd az induló alkalmazást a repository gyökeréből.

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

Használj egy olyan MI-asszisztenst, mint a GitHub Copilot vagy a ChatGPT, és alkalmazd az „önfinomítás” technikát a kód továbbfejlesztéséhez.

## Megoldás

Próbáld meg megoldani a feladatot úgy, hogy megfelelő promptokat adsz a kódhoz.

> [!TIP]
> Fogalmazz meg egy promptot, amely a kód továbbfejlesztésére kéri az asszisztenst; érdemes korlátozni a fejlesztések számát. Azt is kérheted, hogy egy bizonyos szempontból fejlessze tovább, például az architektúra, a teljesítmény vagy a biztonság terén.

[Megoldás](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Az induló szerver leállítása után futtasd a megoldást ugyanazzal a Python-környezettel.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Tudásfelmérő

Miért használnék gondolatmenet-lánc alapú promptolást? Mutass 1 helyes és 2 helytelen választ.

1. Hogy megtanítsam az LLM-nek, hogyan oldjon meg egy problémát.
1. B, Hogy megtanítsam az LLM-nek, hogyan találjon hibákat a kódban.
1. C, Hogy arra utasítsam az LLM-et, hogy többféle megoldást találjon ki.

A: 1, mert a gondolatmenet-lánc lényege, hogy lépések sorozatával megmutassuk az LLM-nek, hogyan oldjon meg egy problémát, valamint hasonló problémákat és azok megoldását.

## 🚀 Kihívás

A feladat során éppen az önfinomítás technikáját használtad. Válassz egy általad készített programot, és gondold át, milyen fejlesztéseket szeretnél rajta elvégezni. Ezután alkalmazd az önfinomítás technikáját a javasolt módosítások végrehajtásához. Mit gondolsz az eredményről: jobb vagy rosszabb lett?

## Szép munka! Folytasd a tanulást

A lecke befejezése után nézd meg [a generatív MI-t bemutató tananyaggyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), hogy tovább bővítsd a generatív MI-vel kapcsolatos ismereteidet!

Lépj tovább a 6. leckére, ahol a prompttervezéssel kapcsolatos tudásunkat [szöveggeneráló alkalmazások készítésére](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst) használjuk.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->