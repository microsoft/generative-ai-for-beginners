# Pažangių užklausų kūrimas

[![Pažangių užklausų kūrimas](../../../translated_images/lt/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Apžvelkime keletą pamokų iš ankstesnio skyriaus:

> Užklausų _inžinerija_ yra procesas, kurio metu mes **gairuojame modelį link aktualių atsakymų** suteikdami naudingesnes instrukcijas ar kontekstą.

Užklausų rašyme taip pat yra du žingsniai: užklausos sudarymas pateikiant tinkamą kontekstą ir _optimizavimas_, kaip palaipsniui gerinti užklausą.

Šiuo metu turime pagrindinį supratimą, kaip rašyti užklausas, tačiau turime gilintis toliau. Šiame skyriuje pereisite nuo įvairių užklausų bandymų prie supratimo, kodėl viena užklausa yra geresnė už kitą. Išmoksite kurti užklausas pagal keletą pagrindinių metodų, kuriuos galima taikyti bet kuriam LLM.

## Įvadas

Šiame skyriuje aptarsime šias temas:

- Išplėskite savo užklausų inžinerijos žinias taikydami įvairias technikas.
- Konfigūruokite savo užklausas, kad išvestis kisti.

## Mokymosi tikslai

Baigus pamoką, mokėsite:

- Taikyti užklausų inžinerijos metodus, gerinančius užklausų rezultatus.
- Atlikti užklausas, kurios yra įvairios arba deterministinės.

## Užklausų inžinerija

Užklausų inžinerija yra procesas, kuriuo kuriamos užklausos, suteikiančios pageidaujamą rezultatą. Užklausų inžinerija nėra tik tekstinės užklausos rašymas. Tai ne inžinerijos disciplina, o metodų rinkinys, kurį galite taikyti norėdami gauti norimą rezultatą.

### Užklausos pavyzdys

Pažiūrėkime paprastą užklausą:

> Sugeneruokite 10 klausimų apie geografiją.

Šioje užklausoje iš tikrųjų taikote keletą skirtingų užklausų technikų.

Paaiškinkime tai detaliau.

- **Kontekstas**, nurodote, kad klausimai turėtų būti apie „geografiją“.
- **Išvesties apribojimas**, norite ne daugiau kaip 10 klausimų.

### Paprastų užklausų apribojimai

Gali būti, kad negausite pageidaujamo rezultato. Gaunate klausimus, bet geografija yra plati tema, ir galbūt negausite to, ko norite dėl šių priežasčių:

- **Plati tema**, nežinote, ar bus apie šalis, sostines, upes ir pan.
- **Formatas**, o jei norėjote, kad klausimai būtų tam tikru formatu?

Kaip matote, kuriant užklausas reikia daug ką apsvarstyti.

Iki šiol matėme paprastą užklausos pavyzdį, tačiau generatyvioji dirbtinis intelektas gali žymiai daugiau padėti žmonėms įvairiose profesijose ir pramonės šakose. Toliau aptarsime keletą pagrindinių technikų.

### Užklausų technikos

Pirmiausia turime suprasti, kad užklausų kūrimas yra _iškilęs_ LLM požymis, tai nėra funkcija, įdiegta modelyje, o atrandama naudojant modelį.

Yra keletas pagrindinių metodų, kuriuos galime naudoti užklausoms, pažvelkime į juos.

- **Nulinio šūvio (zero-shot) užklausos**, tai paprasčiausia užklausos forma. Tai viena užklausa, kuri remiasi tik LLM apmokymo duomenimis.
- **Kelias užklausas (few-shot) užklausos**, šis metodas nukreipia LLM pateikdamas vieną ar daugiau pavyzdžių, į kuriuos ji gali remtis generuodama atsakymą.
- **Grandinės mąstymo (chain-of-thought)** užklausos, šis metodas moko LLM, kaip išskaidyti problemą į žingsnius.
- **Sukurta žinių** metodas, siekiant pagerinti užklausos atsakymą, papildomai pateikiate sukurtus faktus ar žinias.
- **Nuo mažiausiai prie daugiausiai (least to most)**, panašiai kaip grandinės mąstymas, ši technika skirta išskaidyti problemą į žingsnių seriją ir pateikti prašymą atlikti žingsnius paeiliui.
- **Savikritika (self-refine)**, ši technika orientuota į LLM atsakymo kritiką ir prašymą ją pagerinti.
- **Maieutinės užklausos (maieutic prompting)**. Čia siekiama užtikrinti, kad LLM atsakymas būtų teisingas, ir prašoma paaiškinti atsakymo dalis. Tai yra savikritikos forma.

### Nulinio šūvio užklausos

Šis užklausų stilius labai paprastas, sudarytas iš vienos užklausos. Tai tikriausiai kažkas, ką naudojate pradėdami mokytis apie LLM. Štai pavyzdys:

- Užklausa: „Kas yra algebra?“
- Atsakymas: „Algebra yra matematikos sritis, tirianti matematinius simbolius ir taisykles, kaip su jais tvarkytis.“

### Kelias užklausas (few-shot) užklausos

Šis užklausų stilius padeda modeliui pateikiant kelis pavyzdžius kartu su užklausa. Tai viena užklausa su papildomais užduoties specifiniais duomenimis. Štai pavyzdys:

- Užklausa: „Parašyk eilėraštį Šekspyro stiliumi. Štai keletas Šekspyro sonetų pavyzdžių:
  Sonetas 18: 'Ar palyginsiu tave su vasaros diena? Tu gražesnė ir santūresnė...'
  Sonetas 116: 'Tegul man netrukdo tikrųjų protų susivienijimas. Meilė nėra meilė, jei ji keičiasi, kai pokytis ją randa...'
  Sonetas 132: 'Tavo akimis žaviuosi, jos man gailestingai nuolat kankina širdį panieka,...'
  Dabar parašyk sonetą apie mėnulio grožį.“
- Atsakymas: „Danguje mėnulis švelniai šviečia, sidabriniu spindesiu apgaubia, ...“

Pavyzdžiai suteikia LLM kontekstą, formatą ar pageidaujamą stilių. Jie padeda modeliui suprasti konkrečią užduotį ir sugeneruoti tikslesnius bei aktualius atsakymus.

### Grandinės mąstymas (Chain-of-thought)

Grandinės mąstymas yra labai įdomi technika, nes ji veda LLM per žingsnių seką. Idėja – suteikti modeliui instrukcijas, kaip ką nors atlikti. Pažiūrėkime pavyzdį su ir be grandinės mąstymo:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM atsako 5, kas yra klaidinga. Teisingas atsakymas yra 1 obuolys, atsižvelgiant į skaičiavimą (5 -3 -2 + 1 = 1).

Tai kaip mokyti LLM atlikti teisingai?

Išbandykime grandinės mąstymą. Taikant grandinės mąstymą reiškia:

1. Duoti LLM panašų pavyzdį.
1. Parodyti skaičiavimą ir kaip jį teisingai atlikti.
1. Pateikti pradinę užklausą.

Štai kaip tai atrodo:

- Užklausa: „Liza turi 7 obuolius, meta 1, duoda 4 Bartui, o Bartas grąžina vieną:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alicija turi 5 obuolius, meta 3, duoda 2 Bobui, o Bobas grąžina vieną, kiek obuolių pasilieka Alicija?“
  Atsakymas: 1

Atkreipkite dėmesį, kaip rašome gerokai ilgesnes užklausas su kitu pavyzdžiu, skaičiavimu ir pradiniu užklausa, kad gautume teisingą atsakymą 1.

Kaip matote, grandinės mąstymas yra itin galinga technika.

### Sukurtos žinios

Dažnai norint sudaryti užklausą, norite naudoti savo įmonės duomenis. Norite, kad užklausos dalis būtų iš įmonės, o kita dalis – pati užklausa, kuria domitės.

Pavyzdžiui, jei dirbate draudimo versle, jūsų užklausa gali atrodyti taip:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Aukščiau matote, kaip užklausa sudaryta naudojant šabloną. Šablone yra keletas kintamųjų, pažymėtų kaip `{{variable}}`, kurie bus pakeisti faktinėmis vertėmis iš įmonės API.

Štai kaip užklausa gali atrodyti, kai kintamieji pakeisti jūsų įmonės turiniu:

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

Užklausą paleidus per LLM bus gautas toks atsakymas:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Kaip matote, atsakymas taip pat siūlo gyvybės draudimą, ko neturėtų būti. Šis rezultatas rodo, kad turime optimizuoti užklausą, aiškiau nurodydami, ką leidžiame. Po kelių _bandymų ir klaidų_ gavome tokią užklausą:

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

Atkreipkite dėmesį, kaip pridėjus _tipą_ ir _kainą_ bei raktinį žodį _apriboti_ padeda LLM suprasti, ko norime.

Dabar gauname tokį atsakymą:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Šio pavyzdžio tikslas buvo parodyti, kad net naudojant bazinę techniką kaip _sukurta žinia_, daugeliu atvejų reikia optimizuoti užklausą, kad gautumėte pageidaujamą rezultatą.

### Nuo mažiausiai prie daugiausiai (Least-to-most)

Idėja su šiuo metodu – išskaidyti didesnę problemą į mažesnes dalis. Taip padedate nukreipti LLM, kaip „įveikti“ didesnę problemą. Geras pavyzdys galėtų būti duomenų mokslas, kai galite paprašyti LLM šią problemą išskaidyti taip:

> Užklausa: Kaip atlikti duomenų mokslą 5 žingsniais?

AI asistentas atsako:

1. Duomenų rinkimas
1. Duomenų valymas
1. Duomenų analizė
1. Duomenų pavaizdavimas
1. Duomenų pristatymas

### Savikritika, atsakymų vertinimas

Naudojant generatyvų DI ir LLM negalima aklai pasitikėti išvestimi. Reikia ją tikrinti. Galiausiai, LLM tiesiog pateikia, kas labiausiai tikėtina būti sakoma toliau, bet ne kas yra teisinga. Todėl gera idėja – paprašyti LLM pats įvertinti savo atsakymą, kas veda prie savikritikos metodo.

Kaip tai veikia:

1. Pradinė užklausa, prašanti LLM spręsti problemą
1. LLM atsakymas
1. Jūs įvertinate atsakymą ir prašote DI patobulinti
1. LLM vėl atsako, šį kartą atsižvelgdamas į kritiką ir siūlydamas sprendimus

Šį procesą galite kartoti tiek kartų, kiek norite.

Štai pavyzdys, kuriame naudojama ši technika:

> Užklausa: „Sukurti Python Web API su maršrutais produktams ir klientams“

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

> Užklausa: pasiūlyk 3 patobulinimus aukščiau pateiktam kodui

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

Kaip matote, aukščiau pateiktas DI atsakymas tobulina pirmą siūlomą kodą dėka savikritikos.

### Maieutinės užklausos

Maieutinės užklausos technika yra panaši į savikritiką, bet labiau orientuota į LLM prašymą paaiškinti save. Tikslas – sumažinti neatitikimus LLM atsakyme, kad būtų užtikrintas teisingas atsakymas. Darbo eiga:

1. Paprašykite LLM atsakyti į klausimą
1. Kiekvienai atsakymo daliai paprašykite LLM ją išsamiau paaiškinti
1. Jei yra neatitikimų, atminkite tas dalis, kurios nesutampa

Kartokite 2 ir 3, kol peržiūrėsite visas dalis ir būsite patenkinti atsakymu.

Štai užklausos pavyzdys:

> užklausa: Kaip sukurti krizės planą pandemijos suvaldymui 5 žingsniais?
> LLM atsakymas:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Išskiriama 5 žingsniai, bet ar galime patikrinti, ar tai teisinga? Paprašykime LLM paaiškinti kiekvieną žingsnį:

> užklausa: Paaiškink pirmą žingsnį išsamiau, kokios yra pandemijos rizikos detaliai?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Šiuo metu norime įsitikinti, kad LLM atsakymas teisingas, todėl paprašome paaiškinti pirmą riziką išsamiau ir tikimės, kad jis sutampa su aukščiau pateiktu atsakymu:

> užklausa: Pandemijos metu, kas yra didžiausia rizika ir kodėl?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Kokios yra dvi didžiausios pandemijos rizikos?

```text
The two biggest risks are loss of life and loss of business.
```

Šiuo metu LLM atsakymai yra nuoseklūs ir mini „gyvybę“ bei „verslą“ kaip dvi didžiausias rizikas. Dabar galime tęsti prie kito žingsnio ir jausti didelį pasitikėjimą. Tačiau nereikėtų aklai pasitikėti LLM, visada reikia tikrinti išvestį.

## Kintama išvestis

LLM pagal prigimtį yra nedeterministiniai, tai reiškia, kad paleidžiant tą pačią užklausą kiekvieną kartą gausite skirtingus rezultatus. Štai pabandykite tokią užklausą:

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

Paleidus tą pačią užklausą dar kartą, pateikiamas šiek tiek kitoks atsakymas:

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

> Ar kintama išvestis yra problema?

Priklauso nuo to, ką norite pasiekti. Jei norite konkretaus atsakymo, tai problema. Jei esate patenkinti įvairiais atsakymais, pvz., „Sugeneruok bet kuriuos 3 klausimus apie geografiją“, tai problema nėra.

### Temperatūros naudojimas išvesties kintamumui reguliuoti

Taigi nusprendėme, kad norime apriboti išvestį, kad ji būtų prognozuojamesnė, tai yra labiau deterministinė. Kaip tai padaryti?

Temperatūra yra reikšmė nuo 0 iki 1, kur 0 yra labiausiai deterministinė, o 1 – labiausiai kintama. Numatytoji reikšmė yra 0,7. Pažiūrėkime, kas nutinka, kai du kartus paleidžiame tą pačią užklausą su temperatūra nustatyta 0,1:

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

Paleidus užklausą dar kartą, gauname tokį rezultatą:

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

Šie du atsakymai skiriasi tik nedaug. Dabar darykime atvirkščiai – nustatykime temperatūrą 0,9:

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

ir antras bandymas, taip pat su temperatūra 0,9:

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

Kaip matote, rezultatai yra žymiai labiau kintantys.

> Žymėtina, kad yra ir daugiau parametrų, kuriuos galima keisti norint reguliuoti išvestį, tokių kaip top-k, top-p, kartojimų bausmė, ilgio bausmė ir įvairumo bausmė, tačiau jie neaptariami šioje pamokoje.

## Gerosios praktikos

Yra daug praktikų, kurias galite taikyti, kad gautumėte tai, ko norite. Naudodamiesi užklausų formavimu vis dažniau, atrasite savo stilių.

Be jau aptartų metodų, yra keletas gerų praktikų, kurias verta apsvarstyti formuojant užklausas LLM.

Štai keletas gerų praktikų, kurias verta laikytis:

- **Nurodykite kontekstą**. Kontekstas svarbus, kuo daugiau galite nurodyti, pvz., domeną, temą ir pan., tuo geriau.
- Ribokite išvestį. Jei norite tam tikro skaičiaus elementų arba tam tikro ilgio, nurodykite tai.
- **Nurodykite ir ką, ir kaip**. Atminkite, kad reikia paminėti tiek ką norite, tiek kaip norite, pavyzdžiui, „Sukurkite Python Web API su maršrutais products ir customers, padalykite į 3 failus“.
- **Naudokite šablonus**. Dažnai norėsite praturtinti savo užklausas duomenimis iš savo įmonės. Tam naudokite šablonus. Šablonuose gali būti kintamųjų, kuriuos pakeičiate tikrais duomenimis.
- **Rašykite taisyklingai**. LLM gali pateikti teisingą atsakymą, tačiau jei rašysite taisyklingai, gausite geresnį atsakymą.

## Užduotis

Iš repozitorijos šaknies įdiekite priklausomybes Flask užduočiai ir etaloniniam sprendimui.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Paleiskite starterį iš repozitorijos šaknies.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Čia pateikiamas Python kodas, parodantis, kaip sukurti paprastą API naudojant Flask:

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

Naudokite dirbtinio intelekto asistentą, pvz., GitHub Copilot ar ChatGPT, ir taikykite "savireflekcijos" būdą, kad pagerintumėte kodą.

## Sprendimas

Bandykite išspręsti užduotį pridėdami tinkamas užklausas prie kodo.

> [!TIP]
> Sukurkite užklausą, kuri prašo patobulinti kodą, verta riboti patobulinimų skaičių. Taip pat galite paprašyti patobulinti tam tikra kryptimi, pavyzdžiui, architektūra, našumu, saugumu ir pan.

[Sprendimas](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Sustabdę starterio serverį, paleiskite sprendimą naudojant tą patį Python aplinką.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Žinių patikrinimas

Kodėl naudotume minties grandinės (chain-of-thought) užklausų formavimą? Parodykite vieną teisingą atsakymą ir du neteisingus.

1. Kad išmokytume LLM, kaip spręsti problemą.
1. B, Kad išmokytume LLM rasti klaidas kode.
1. C, Kad nurodytume LLM sugalvoti skirtingus sprendimus.

A: 1, nes minties grandinė reiškia, kad rodomame LLM, kaip spręsti problemą, pateikiama žingsnių seka ir panašios problemos bei jų sprendimo būdai.

## 🚀 Iššūkis

Jūs ką tik panaudojote savireflekcijos techniką užduotyje. Paimkite bet kurį sukurtą programą ir pagalvokite, kokius patobulinimus norėtumėte taikyti. Dabar panaudokite savireflekciją, kad įgyvendintumėte siūlomus pakeitimus. Koks, jūsų nuomone, buvo rezultatas – geresnis ar blogesnis?

## Puiku! Tęskite mokymąsi

Baigę šią pamoką, apsilankykite mūsų [Generavimo DI mokymosi kolekcijoje](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite savo žinias apie Generatyvų DI!

Pereikite prie 6 pamokos, kur taikysime pažintį su Užklausų inžinerija kurdami [teksto generavimo programas](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->