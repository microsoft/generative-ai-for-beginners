# Pažangių raginimų kūrimas

[![Pažangių raginimų kūrimas](../../../translated_images/lt/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Apžvelkime keletą ankstesniame skyriuje įgytų žinių:

> Raginimų _inžinerija_ – tai procesas, kurio metu mes **nukreipiame modelį į aktualesnius atsakymus** pateikdami naudingesnes instrukcijas arba kontekstą.

Raginimų rašymas taip pat apima du etapus: raginimo kūrimą pateikiant aktualų kontekstą ir _optimizavimą_, siekiant palaipsniui jį tobulinti.

Šiuo metu jau turime pagrindinį supratimą, kaip rašyti raginimus, tačiau turime įsigilinti labiau. Šiame skyriuje pereisite nuo įvairių raginimų išbandymo prie supratimo, kodėl vienas raginimas yra geresnis už kitą. Išmoksite kurti raginimus taikydami keletą pagrindinių metodų, kuriuos galima pritaikyti bet kuriam LLM.

## Įvadas

Šiame skyriuje aptarsime šias temas:

- Išplėskite savo žinias apie raginimų inžineriją, taikydami įvairius metodus savo raginimams.
- Konfigūruokite raginimus, kad jų rezultatai skirtųsi.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Taikyti raginimų inžinerijos metodus, kurie pagerina raginimų rezultatus.
- Kurti įvairius arba deterministinius raginimus.

## Raginimų inžinerija

Raginimų inžinerija – tai raginimų kūrimo procesas, kuriuo siekiama norimo rezultato. Raginimų inžinerija apima daugiau nei vien tekstinio raginimo parašymą. Tai ne inžinerijos disciplina, o veikiau metodų rinkinys, kurį galite taikyti norimam rezultatui pasiekti.

### Raginimo pavyzdys

Paimkime tokį paprastą raginimą:

> Sugeneruok 10 geografijos klausimų.

Šiame raginime iš tikrųjų taikote kelis skirtingus raginimų metodus.

Išskaidykime jį.

- **Kontekstas**, nurodote, kad klausimai turi būti apie „geografiją“.
- **Rezultato apribojimas**, norite ne daugiau kaip 10 klausimų.

### Paprasto raginimo apribojimai

Norimo rezultato galite ir negauti. Klausimai bus sugeneruoti, tačiau geografija yra plati tema, todėl dėl toliau nurodytų priežasčių galite gauti ne tai, ko tikitės:

- **Plati tema**, nežinote, ar klausimai bus apie šalis, sostines, upes ir panašiai.
- **Formatas**, o jei norėtumėte, kad klausimai būtų pateikti tam tikru formatu?

Kaip matote, kuriant raginimus reikia atsižvelgti į daugybę dalykų.

Iki šiol nagrinėjome paprasto raginimo pavyzdį, tačiau generatyvinis DI gali pasiūlyti kur kas daugiau ir padėti įvairių sričių bei profesijų žmonėms. Toliau aptarkime kelis pagrindinius metodus.

### Raginimų kūrimo metodai

Pirmiausia turime suprasti, kad raginimų kūrimas yra _emergentinė_ LLM savybė. Tai reiškia, kad ji nėra įdiegta į modelį kaip funkcija, o veikiau ją atrandame naudodami modelį.

Yra keletas pagrindinių metodų, kuriuos galime taikyti kurdami LLM raginimus. Panagrinėkime juos.

- **Raginimas be pavyzdžių**, tai pats paprasčiausias raginimo būdas. Pateikiamas vienas raginimas, į kurį LLM atsako remdamasis vien savo mokymo duomenimis.
- **Raginimas su keliais pavyzdžiais**, taikant šį raginimo būdą, LLM nukreipiamas pateikiant vieną ar daugiau pavyzdžių, kuriais jis gali remtis generuodamas atsakymą.
- **Minčių grandinė**, taikant šį raginimo būdą, LLM nurodoma, kaip suskaidyti problemą į atskirus žingsnius.
- **Sugeneruotos žinios**, norėdami pagerinti raginimo atsakymą, prie raginimo galite papildomai pateikti sugeneruotų faktų ar žinių.
- **Nuo paprasčiausio prie sudėtingiausio**, kaip ir taikant minčių grandinės metodą, problema suskaidoma į kelis žingsnius, o tada prašoma juos atlikti eilės tvarka.
- **Savęs tobulinimas**, taikant šį metodą, LLM rezultatas kritikuojamas, o tada prašoma jį patobulinti.
- **Maieutinis raginimas**. Šiuo atveju norite įsitikinti, kad LLM atsakymas teisingas, todėl prašote paaiškinti įvairias atsakymo dalis. Tai savęs tobulinimo metodas.

### Raginimas be pavyzdžių

Šis raginimo būdas labai paprastas – jį sudaro vienas raginimas. Tikriausiai šį metodą naudojate pradėdami mokytis apie LLM. Štai pavyzdys:

- Raginimas: „Kas yra algebra?“
- Atsakymas: „Algebra yra matematikos šaka, nagrinėjanti matematinius simbolius ir jų pertvarkymo taisykles.“

### Raginimas su keliais pavyzdžiais

Šis raginimo būdas padeda modeliui, nes kartu su užklausa pateikiami keli pavyzdžiai. Jį sudaro vienas raginimas ir papildomi, konkrečiai užduočiai skirti duomenys. Štai pavyzdys:

- Raginimas: „Parašyk eilėraštį Šekspyro stiliumi. Štai keli Šekspyro sonetų pavyzdžiai:
  18-asis sonetas: „Ar galėčiau palyginti tave su vasaros diena? Tu gražesnė ir švelnesnė...“
  116-asis sonetas: „Tegul kliūtys netrukdo dviejų sielų santuokai. Meilė nėra meilė, jei ji pasikeičia, kai pati permainą pamato...“
  132-asis sonetas: „Myliu tavo akis, kurios manęs gailėdamos, žinodamos tavo širdį, kankina mane panieka...“
  O dabar parašyk sonetą apie mėnulio grožį.“
- Atsakymas: „Danguje mėnulis švelniai spindi, sidabrine šviesa skleisdamas savo švelnią graciją...“

Pavyzdžiai suteikia LLM norimo rezultato kontekstą, formatą arba stilių. Jie padeda modeliui suprasti konkrečią užduotį ir pateikti tikslesnius bei aktualesnius atsakymus.

### Minčių grandinė

Minčių grandinė – labai įdomus metodas, nes LLM nuosekliai vedamas per kelis žingsnius. Idėja – taip instruktuoti LLM, kad jis suprastų, kaip ką nors atlikti. Panagrinėkite šį pavyzdį – su minčių grandine ir be jos:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM atsako 5, tačiau tai neteisinga. Teisingas atsakymas yra 1 obuolys, kaip rodo skaičiavimas (5 -3 -2 + 1 = 1).

Taigi, kaip išmokyti LLM tai atlikti teisingai?

Pabandykime minčių grandinės metodą. Jį taikydami:

1. Pateikite LLM panašų pavyzdį.
1. Parodykite skaičiavimą ir paaiškinkite, kaip teisingai apskaičiuoti.
1. Pateikite pradinį raginimą.

Štai kaip:

- Raginimas: „Lisa turi 7 obuolius, vieną išmeta, 4 obuolius atiduoda Bartui, o Bartas vieną grąžina:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alisa turi 5 obuolius, 3 išmeta, 2 atiduoda Bobui, o Bobas vieną grąžina. Kiek obuolių turi Alisa?“
  Atsakymas: 1

Atkreipkite dėmesį, kad raginimus gerokai praplečiame: pateikiame kitą pavyzdį, skaičiavimą ir tada pradinį raginimą – taip gauname teisingą atsakymą 1.

Kaip matote, minčių grandinė yra labai veiksmingas metodas.

### Sugeneruotos žinios

Dažnai norėdami sudaryti raginimą norite naudoti savo įmonės duomenis. Dalis raginimo turėtų būti paremta įmonės duomenimis, o kita dalis – pats jus dominantis raginimas.

Pavyzdžiui, jei dirbate draudimo srityje, jūsų raginimas galėtų atrodyti taip:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Aukščiau matote, kaip raginimas sudaromas naudojant šabloną. Šablone yra keli kintamieji, žymimi `{{variable}}`, kuriuos pakeis tikrosios reikšmės iš įmonės API.

Štai pavyzdys, kaip raginimas galėtų atrodyti, kai kintamieji pakeičiami jūsų įmonės turiniu:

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

Pateikus šį raginimą LLM, būtų gautas toks atsakymas:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Kaip matote, jame taip pat siūlomas gyvybės draudimas, nors taip neturėtų būti. Šis rezultatas rodo, kad reikia optimizuoti raginimą ir aiškiau nurodyti, ką jis gali leisti. Po kelių _bandymų ir klaidų_, gauname tokį raginimą:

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

Atkreipkite dėmesį, kaip pridėjus žodžius _tipas_ ir _kaina_ taip pat panaudojus raktinį žodį _apriboti_ padedama LLM suprasti, ko norime.

Dabar gauname tokį atsakymą:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Šio pavyzdžio tikslas buvo parodyti, kad net ir taikydami tokį paprastą metodą kaip _sugeneruotos žinios,_, dažniausiai vis tiek turime optimizuoti raginimą, kad gautume norimą rezultatą.

### Nuo paprasčiausio prie sudėtingiausio

Taikant raginimo metodą „nuo paprasčiausio prie sudėtingiausio“, didelė problema suskaidoma į mažesnes. Taip padedate LLM suprasti, kaip „įveikti“ didesnę problemą. Puikus pavyzdys galėtų būti duomenų mokslas: galite paprašyti LLM suskaidyti problemą taip:

> Raginimas: Kaip atlikti duomenų mokslo užduotį 5 žingsniais?

DI asistentas galėtų atsakyti:

1. Surinkti duomenis
1. Išvalyti duomenis
1. Išanalizuoti duomenis
1. Pavaizduoti duomenis
1. Pristatyti duomenis

### Savęs tobulinimas: rezultatų kritika

Generatyviniu DI ir LLM negalima aklai pasitikėti. Reikia patikrinti jų rezultatus. Juk LLM tik pateikia tikėtiniausią kitą pasakytiną dalyką, o ne tai, kas yra teisinga. Todėl verta paprašyti LLM sukritikuoti savo atsakymą – taip pereiname prie savęs tobulinimo metodo.

Šis metodas veikia taip: atliekami šie žingsniai:

1. Pradinis raginimas, kuriuo LLM prašoma išspręsti problemą
1. LLM atsako
1. Sukritikuojate atsakymą ir prašote DI jį patobulinti
1. LLM atsako dar kartą, šįkart atsižvelgdamas į kritiką ir pasiūlydamas savo sugalvotus sprendimus

Šį procesą galite kartoti tiek kartų, kiek norite.

Štai šio metodo pavyzdys:

> Raginimas: „Sukurk Python Web API su products ir customers maršrutais“

DI atsakymas:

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

> Raginimas: pasiūlyk 3 pirmiau pateikto kodo patobulinimus

DI atsakymas:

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

Kaip matote, dėl pirmojo atsakymo kritikos DI patobulino pirmiau pasiūlytą kodą.

### Maieutinis raginimas

Maieutinis raginimas panašus į savęs tobulinimo metodą, tačiau juo LLM prašoma paaiškinti savo atsakymą. Tikslas – sumažinti LLM rezultatų nenuoseklumą ir užtikrinti, kad jis pateiktų teisingą atsakymą. Reikia atlikti šiuos veiksmus:

1. Paprašykite LLM atsakyti į klausimą.
1. Paprašykite LLM išsamiau paaiškinti kiekvieną atsakymo dalį.
1. Jei yra nenuoseklių dalių, jas atmeskite.

Kartokite 2 ir 3 žingsnius, kol išnagrinėsite visas dalis ir būsite patenkinti atsakymu.

Štai raginimo pavyzdys:

> raginimas: Kaip 5 žingsniais parengti pandemijos valdymo planą?
> LLM atsakymas:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Nurodyti 5 žingsniai, bet ar galime nustatyti, ar jie teisingi? Paprašykime LLM paaiškinti kiekvieną žingsnį:

> raginimas: Išsamiau paaiškink pirmąjį žingsnį. Kokia pandemijos keliama rizika?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Šiuo metu norime įsitikinti, kad LLM neklysta, todėl prašome išsamiau paaiškinti pirmąją riziką ir tikimės, kad paaiškinimas neprieštaraus pirmiau pateiktam atsakymui:

> raginimas: Kokia rizika pandemijos metu yra didžiausia ir kodėl?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Kokios dvi didžiausios rizikos kyla pandemijos metu?

```text
The two biggest risks are loss of life and loss of business.
```

Šiuo metu LLM atsakymai yra nuoseklūs – didžiausiomis rizikomis jis įvardija „gyvybę“ ir „verslą“. Dabar galime pereiti prie kito žingsnio ir jaustis pakankamai užtikrinti. Vis dėlto neturėtume aklai pasitikėti LLM – jo rezultatus visada reikia patikrinti.

## Įvairinkite rezultatus

LLM iš prigimties nėra deterministiniai, todėl kiekvieną kartą paleidę tą patį raginimą gausite skirtingus rezultatus. Pavyzdžiui, išbandykite šį raginimą:

> „Sugeneruok Python Web API kodą“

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

Pakartotinai pateikus tą patį raginimą, gaunamas šiek tiek kitoks atsakymas:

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

> Ar įvairūs rezultatai yra problema?

Tai priklauso nuo to, ką norite padaryti. Jei norite konkretaus atsakymo, tai problema. Jei jums tinka įvairūs rezultatai, pavyzdžiui, „Sugeneruok bet kokius 3 geografijos klausimus“, tai nėra problema.

### Rezultatų įvairinimas naudojant temperatūrą

Gerai, nusprendėme apriboti rezultatus, kad jie būtų labiau nuspėjami, t. y. deterministiškesni. Kaip tai padaryti?

Temperatūra yra reikšmė nuo 0 iki 1: 0 reiškia didžiausią determinizmą, o 1 – didžiausią įvairovę. Numatytoji reikšmė yra 0,7. Pažiūrėkime, kas nutinka du kartus paleidus tą patį raginimą, kai temperatūra nustatyta į 0,1:

> „Sugeneruok Python Web API kodą“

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

Dar kartą paleidus raginimą gaunamas toks rezultatas:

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

Šie du rezultatai skiriasi tik labai nežymiai. Šį kartą padarykime priešingai ir nustatykime temperatūrą į 0,9:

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

o antruoju bandymu temperatūros reikšmę nustatykime į 0,9:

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

Kaip matote, rezultatai skiriasi itin smarkiai.

> Atkreipkite dėmesį, kad rezultatus galima įvairinti ir kitais parametrais, pavyzdžiui, top-k, top-p, pasikartojimų bauda, ilgio bauda ir įvairovės bauda, tačiau šie parametrai nepatenka į šios mokymo programos apimtį.

## Geroji praktika

Yra daug metodų, kuriuos galite taikyti, kad pabandytumėte gauti tai, ko norite. Kuo dažniau kursite promptus, tuo labiau atrasite savo stilių.

Be aptartų metodų, pateikiame keletą gerųjų praktikų, į kurias verta atsižvelgti kuriant promptus LLM.

Štai keletas gerųjų praktikų, į kurias verta atsižvelgti:

- **Nurodykite kontekstą**. Kontekstas svarbus: kuo daugiau jo nurodysite, pavyzdžiui, sritį, temą ir pan., tuo geriau.
- Apribokite išvestį. Jei norite konkretaus elementų skaičiaus arba konkretaus ilgio, tai nurodykite.
- **Nurodykite ir ką, ir kaip**. Nepamirškite nurodyti ir ko norite, ir kaip norite tai gauti, pavyzdžiui: „Sukurk Python žiniatinklio API su produktų ir klientų maršrutais, padalyk ją į 3 failus.“
- **Naudokite šablonus**. Dažnai norėsite papildyti promptus savo įmonės duomenimis. Tam naudokite šablonus. Šablonuose gali būti kintamųjų, kuriuos pakeisite tikraisiais duomenimis.
- **Rašykite taisyklingai**. LLM gali pateikti teisingą atsakymą, tačiau jei rašysite taisyklingai, atsakymas bus geresnis.

## Užduotis

Iš saugyklos šakninio katalogo įdiekite Flask užduoties ir pavyzdinio sprendimo priklausomybes.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Paleiskite pradinį projektą iš saugyklos šakninio katalogo.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Štai Python kodas, parodantis, kaip sukurti paprastą API naudojant Flask:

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

Pasitelkite DI asistentą, pvz., GitHub Copilot arba ChatGPT, ir pritaikykite „self-refine“ techniką kodui patobulinti.

## Sprendimas

Pabandykite išspręsti užduotį, įtraukdami į kodą tinkamus promptus.

> [!TIP]
> Suformuluokite promptą, prašydami patobulinti kodą; verta apriboti patobulinimų skaičių. Taip pat galite paprašyti patobulinti jį tam tikru aspektu, pavyzdžiui, architektūros, našumo, saugumo ir kt.

[Sprendimas](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Sustabdę pradinį serverį, paleiskite sprendimą toje pačioje Python aplinkoje.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Žinių patikrinimas

Kodėl verta naudoti grandininio mąstymo promptų kūrimo metodą? Parodykite 1 teisingą ir 2 neteisingus atsakymus.

1. Išmokyti LLM, kaip išspręsti problemą.
1. B, Išmokyti LLM rasti klaidų kode.
1. C, Nurodyti LLM sugalvoti skirtingus sprendimus.

A: 1, nes grandininis mąstymas reiškia, kad LLM parodoma, kaip išspręsti problemą, pateikiant jam veiksmų seką ir panašias problemas bei jų sprendimo būdus.

## 🚀 Iššūkis

Ką tik užduotyje pritaikėte „self-refine“ techniką. Paimkite bet kurią savo sukurtą programą ir pagalvokite, ką joje norėtumėte patobulinti. Tada pritaikykite pasiūlytus pakeitimus naudodami „self-refine“ techniką. Kaip manote, ar rezultatas buvo geresnis, ar blogesnis?

## Puikus darbas! Tęskite mokymąsi

Baigę šią pamoką, peržiūrėkite mūsų [Generatyvinio DI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite savo generatyvinio DI žinias!

Pereikite prie 6-osios pamokos, kurioje pritaikysime promptų inžinerijos žinias [kurdami teksto generavimo programas](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->