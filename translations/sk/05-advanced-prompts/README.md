# Tvorba pokročilých promptov

[![Tvorba pokročilých promptov](../../../translated_images/sk/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Zopakujme si niekoľko poznatkov z predchádzajúcej kapitoly:

> Promptové _inžinierstvo_ je proces, ktorým **usmerňujeme model k relevantnejším odpovediam** poskytovaním užitočnejších pokynov alebo kontextu.

Pri písaní promptov postupujeme v dvoch krokoch: zostavenie promptu poskytnutím relevantného kontextu a _optimalizácia_, postupné vylepšovanie promptu.

V tejto chvíli už máme základné vedomosti o písaní promptov, ale potrebujeme ísť hlbšie. V tejto kapitole prejdete od skúšania rôznych promptov k pochopeniu toho, prečo je jeden prompt lepší než iný. Naučíte sa zostavovať prompty pomocou niekoľkých základných techník, ktoré možno použiť pri práci s ľubovoľným LLM.

## Úvod

V tejto kapitole sa budeme venovať týmto témam:

- Rozšírte si vedomosti o promptovom inžinierstve použitím rôznych techník vo svojich promptoch.
- Konfigurácia promptov na zmenu výstupu.

## Ciele vzdelávania

Po dokončení tejto lekcie budete vedieť:

- Používať techniky promptového inžinierstva, ktoré zlepšujú výsledky vašich promptov.
- Vytvárať prompty s variabilnými alebo deterministickými výsledkami.

## Promptové inžinierstvo

Promptové inžinierstvo je proces tvorby promptov, ktoré vedú k požadovanému výsledku. Zahŕňa viac než len napísanie textového promptu. Nejde o inžiniersku disciplínu, ale skôr o súbor techník, ktoré môžete použiť na dosiahnutie požadovaného výsledku.

### Príklad promptu

Vezmime si takýto jednoduchý prompt:

> Vytvor 10 otázok z geografie.

V tomto prompte v skutočnosti používate súbor rôznych techník tvorby promptov.

Rozoberme si to.

- **Kontext**, uvádzate, že sa má týkať „geografie“.
- **Obmedzenie výstupu**, chcete najviac 10 otázok.

### Obmedzenia jednoduchého promptovania

Požadovaný výsledok nemusíte dostať. Otázky síce získate, ale geografia je široká téma a z nasledujúcich dôvodov nemusíte dostať to, čo chcete:

- **Široká téma**, neviete, či sa budú týkať krajín, hlavných miest, riek a podobne.
- **Formát**, čo ak chcete, aby boli otázky naformátované určitým spôsobom?

Ako vidíte, pri tvorbe promptov treba zvážiť veľa vecí.

Doteraz sme videli príklad jednoduchého promptu, no generatívna AI dokáže ľuďom v rôznych profesiách a odvetviach pomôcť oveľa viac. Teraz preskúmame niekoľko základných techník.

### Techniky tvorby promptov

Najskôr si musíme uvedomiť, že promptovanie je _emergentná_ vlastnosť LLM. To znamená, že nejde o funkciu zabudovanú do modelu, ale o niečo, čo objavujeme pri jeho používaní.

Pri zadávaní promptov LLM môžeme využiť niekoľko základných techník. Pozrime sa na ne.

- **Promptovanie bez príkladov**, ide o najzákladnejšiu formu promptovania. Modelu LLM zadáte jediný prompt a požiadate ho o odpoveď, pričom vychádza výlučne z tréningových údajov.
- **Promptovanie s niekoľkými príkladmi**, tento typ promptovania usmerňuje LLM poskytnutím jedného alebo viacerých príkladov, o ktoré sa môže oprieť pri tvorbe odpovede.
- **Reťazec uvažovania**, tento typ promptovania modelu LLM vysvetľuje, ako rozdeliť problém na jednotlivé kroky.
- **Generovanie znalostí**, ak chcete zlepšiť odpoveď na prompt, môžete doň navyše zahrnúť vygenerované fakty alebo znalosti.
- **Od jednoduchého k zložitému**, podobne ako pri reťazci uvažovania sa problém rozdelí na sériu krokov a potom sa model požiada, aby ich vykonal v danom poradí.
- **Samokorekcia**, pri tejto technike model LLM skritizuje svoj výstup a potom ho požiada o vylepšenie.
- **Majeutické promptovanie**. Cieľom je overiť správnosť odpovede LLM a požiadať ho o vysvetlenie jej rôznych častí. Ide o formu samokorekcie.

### Promptovanie bez príkladov

Tento spôsob promptovania je veľmi jednoduchý a pozostáva z jediného promptu. Pravdepodobne ho používate práve teraz, keď sa začínate učiť o LLM. Tu je príklad:

- Prompt: „Čo je algebra?“
- Odpoveď: „Algebra je odvetvie matematiky, ktoré skúma matematické symboly a pravidlá manipulácie s týmito symbolmi.“

### Promptovanie s niekoľkými príkladmi

Tento spôsob promptovania pomáha modelu tým, že spolu so žiadosťou poskytuje niekoľko príkladov. Pozostáva z jediného promptu s dodatočnými údajmi špecifickými pre danú úlohu. Tu je príklad:

- Prompt: „Napíš báseň v štýle Shakespeara. Tu je niekoľko príkladov Shakespearových sonetov:
  Sonet 18: ‚Mám ťa prirovnať k letnému dňu? Si krajšia a miernejšia…‘
  Sonet 116: ‚Nech mi nič nebráni v spojení dvoch verných sŕdc. Láska nie je láskou, ak sa mení, keď nastane zmena…‘
  Sonet 132: ‚Milujem tvoje oči, ktoré ma ľutujú; vedia, že tvoje srdce ma trápi svojím pohŕdaním…‘
  Teraz napíš sonet o kráse mesiaca.“
- Odpoveď: „Na oblohe mesiac nežne žiari a jeho strieborné svetlo šíri pôvab…“

Príklady poskytujú LLM kontext, formát alebo štýl požadovaného výstupu. Pomáhajú modelu porozumieť konkrétnej úlohe a vytvárať presnejšie a relevantnejšie odpovede.

### Reťazec uvažovania

Reťazec uvažovania je veľmi zaujímavá technika, pri ktorej model LLM prevedieme sériou krokov. Ide o to, aby sme modelu zadali pokyny tak, že pochopí, ako niečo urobiť. Pozrime sa na nasledujúci príklad s reťazcom uvažovania a bez neho:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM odpovie číslom 5, čo je nesprávne. Správna odpoveď je 1 jablko, ako vyplýva z výpočtu (5 -3 -2 + 1 = 1).

Ako teda môžeme LLM naučiť, aby to urobil správne?

Skúsme reťazec uvažovania. Jeho použitie znamená:

1. Dať LLM podobný príklad.
1. Ukázať výpočet a vysvetliť, ako ho správne vykonať.
1. Zadať pôvodný prompt.

Postup je takýto:

- Prompt: „Lisa má 7 jabĺk, jedno zahodí, 4 jablká dá Bartovi a Bart jej jedno vráti:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice má 5 jabĺk, 3 zahodí, 2 dá Bobovi a Bob jej jedno vráti. Koľko jabĺk má Alice?“
  Odpoveď: 1

Všimnite si, že píšeme podstatne dlhšie prompty: uvedieme ďalší príklad a výpočet, potom pôvodný prompt a napokon dospejeme k správnej odpovedi 1.

Ako vidíte, reťazec uvažovania je veľmi účinná technika.

### Generovanie znalostí

Pri zostavovaní promptu možno budete chcieť využiť údaje vlastnej spoločnosti. Časť promptu by mala vychádzať z údajov spoločnosti a druhú časť by mal tvoriť samotný prompt, ktorý vás zaujíma.

Ak napríklad pôsobíte v oblasti poisťovníctva, váš prompt môže vyzerať takto:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Vyššie vidíte, ako sa prompt zostavuje pomocou šablóny. V šablóne je niekoľko premenných označených ako `{{variable}}`, ktoré sa nahradia skutočnými hodnotami z rozhrania API spoločnosti.

Tu je príklad, ako by prompt mohol vyzerať po nahradení premenných obsahom z vašej spoločnosti:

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

Po odoslaní tohto promptu do LLM dostaneme odpoveď, ako je táto:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Ako vidíte, odporúča aj životné poistenie, hoci by nemalo. Tento výsledok naznačuje, že prompt treba optimalizovať a spresniť, čo môže model povoliť. Po niekoľkých pokusoch _metódou pokusov a omylov_, dospeli sme k nasledujúcemu promptu:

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

Všimnite si, že pridaním slov _typ_ a _cena_ a použitím kľúčového slova _obmedziť_ model LLM lepšie pochopí, čo chceme.

Teraz dostaneme nasledujúcu odpoveď:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Tento príklad mal ukázať, že aj keď používame základnú techniku, ako je _generovanie znalostí,_, vo väčšine prípadov stále musíme prompt optimalizovať, aby sme dosiahli požadovaný výsledok.

### Od jednoduchého k zložitému

Pri promptovaní od jednoduchého k zložitému ide o rozdelenie väčšieho problému na menšie podproblémy. Tým pomáhate usmerniť LLM, ako „zdolať“ väčší problém. Dobrým príkladom môže byť dátová veda, kde môžete požiadať LLM, aby problém rozdelil napríklad takto:

> Prompt: Ako postupovať pri dátovej vede v 5 krokoch?

Váš asistent AI odpovie:

1. Zhromaždiť údaje
1. Vyčistiť údaje
1. Analyzovať údaje
1. Vykresliť údaje
1. Prezentovať údaje

### Samokorekcia a kritické zhodnotenie výsledkov

Výstupom generatívnej AI a LLM nemôžete dôverovať bezvýhradne. Musíte ho overiť. LLM totiž iba predkladá to, čo je najpravdepodobnejšie ďalšie, nie to, čo je správne. Preto je dobré požiadať LLM, aby skritizoval vlastnú odpoveď. Tak sa dostávame k technike samokorekcie.

Postupujte podľa týchto krokov:

1. Úvodný prompt, v ktorom požiadate LLM o vyriešenie problému
1. LLM odpovie
1. Skritizujete odpoveď a požiadate AI, aby ju vylepšila
1. LLM odpovie znova, tentoraz zohľadní kritiku a navrhne riešenia, ku ktorým dospel

Tento postup môžete opakovať, koľkokrát chcete.

Tu je príklad použitia tejto techniky:

> Prompt: „Vytvor webové API v Pythone s trasami products a customers“

Odpoveď AI:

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

> Prompt: Navrhni 3 vylepšenia vyššie uvedeného kódu

Odpoveď AI:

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

Ako vidíte, vyššie uvedená odpoveď AI vylepšuje prvý navrhnutý kód vďaka kritickému zhodnoteniu prvej odpovede.

### Majeutické promptovanie

Majeutické promptovanie je podobné samokorekcii, ale jeho podstatou je požiadať LLM, aby vysvetlil svoje odpovede. Cieľom je obmedziť rozpory vo výstupe LLM a zabezpečiť, aby dospel k správnej odpovedi. Postup je takýto:

1. Požiadajte LLM, aby odpovedal na otázku
1. Pri každej časti odpovede požiadajte LLM o podrobnejšie vysvetlenie.
1. Ak sa vyskytnú rozpory, vynechajte časti, ktoré si odporujú.

Opakujte kroky 2 a 3, kým neprejdete všetky časti a nebudete s odpoveďou spokojní.

Tu je príklad promptu:

> prompt: Ako môžem v 5 krokoch vytvoriť krízový plán na zmiernenie dosahov pandémie?
> Odpoveď LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Model určil 5 krokov, ale môžeme zistiť, či sú správne? Požiadajme LLM, aby každý krok vysvetlil:

> prompt: Vysvetli podrobnejšie prvý krok. Aké sú konkrétne riziká pandémie?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

V tejto chvíli sa chceme uistiť, že LLM odpovedá správne, preto ho požiadame, aby podrobnejšie vysvetlil prvé riziko. Dúfame, že jeho odpoveď bude v súlade s predchádzajúcou:

> prompt: Ktoré riziko je počas pandémie najväčšie a prečo?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Ktoré dve riziká sú počas pandémie najväčšie?

```text
The two biggest risks are loss of life and loss of business.
```

V tejto chvíli je odpoveď LLM konzistentná a ako dve najväčšie riziká uvádza „život“ a „podnikanie“. Teraz môžeme pokračovať ďalším krokom a cítiť sa pomerne isto. LLM by sme však nemali dôverovať naslepo — jeho výstup musíme vždy overiť.

## Zmena výstupu

LLM sú zo svojej podstaty nedeterministické, čo znamená, že pri každom spustení toho istého promptu dostanete iný výsledok. Skúste napríklad tento prompt:

> „Vygeneruj kód pre webové API v Pythone“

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

Opätovné spustenie toho istého promptu vygeneruje mierne odlišnú odpoveď:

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

> Je teda variabilita výstupu problém?

Záleží na tom, čo chcete dosiahnuť. Ak chcete konkrétnu odpoveď, je to problém. Ak vám vyhovuje variabilný výstup, napríklad „Vygeneruj ľubovoľné 3 otázky z geografie“, problém to nie je.

### Použitie teploty na zmenu výstupu

Dobre, rozhodli sme sa, že chceme obmedziť výstup, aby bol predvídateľnejší, teda deterministickejší. Ako to dosiahneme?

Teplota je hodnota od 0 do 1, pričom 0 znamená najvyššiu mieru deterministickosti a 1 najväčšiu variabilitu. Predvolená hodnota je 0,7. Pozrime sa, čo sa stane pri dvoch spusteniach toho istého promptu s teplotou nastavenou na 0,1:

> „Vygeneruj kód pre webové API v Pythone“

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

Opätovné spustenie promptu prinesie tento výsledok:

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

Medzi týmito dvoma výstupmi je len nepatrný rozdiel. Tentoraz urobme opak a nastavme teplotu na 0,9:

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

a druhý pokus s hodnotou teploty 0,9:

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

Ako vidíte, výsledky sa od seba líšia naozaj výrazne.

> Upozorňujeme, že existujú aj ďalšie parametre, ktorými možno meniť výstup, napríklad top-k, top-p, penalizácia opakovania, penalizácia dĺžky a penalizácia rozmanitosti, tie však presahujú rámec tohto učebného programu.

## Odporúčané postupy

Existuje mnoho postupov, ktoré môžete uplatniť, aby ste dosiahli to, čo chcete. Čím viac budete pracovať s promptami, tým viac si osvojíte vlastný štýl.

Okrem techník, ktorým sme sa venovali, existuje niekoľko osvedčených postupov, ktoré treba pri zadávaní promptov pre LLM zvážiť.

Tu je niekoľko osvedčených postupov, ktoré treba zvážiť:

- **Uveďte kontext**. Kontext je dôležitý. Čím viac informácií, napríklad o oblasti, téme a podobne, uvediete, tým lepšie.
- Obmedzte výstup. Ak chcete konkrétny počet položiek alebo určitú dĺžku, uveďte to.
- **Uveďte, čo chcete aj ako to chcete**. Nezabudnite uviesť, čo chcete aj ako to chcete, napríklad: „Vytvor webové API v Pythone s trasami products a customers a rozdeľ ho do 3 súborov.“
- **Používajte šablóny**. Často budete chcieť obohatiť svoje prompty o údaje z vašej spoločnosti. Použite na to šablóny. Šablóny môžu obsahovať premenné, ktoré nahradíte skutočnými údajmi.
- **Píšte správne**. LLM vám môže poskytnúť správnu odpoveď, ale ak budete písať správne, dostanete lepšiu odpoveď.

## Zadanie

V koreňovom priečinku repozitára nainštalujte závislosti pre zadanie vo Flasku a referenčné riešenie.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Spustite štartovací projekt z koreňového priečinka repozitára.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Tu je kód v Pythone, ktorý ukazuje, ako vytvoriť jednoduché API pomocou Flasku:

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

Použite asistenta s umelou inteligenciou, napríklad GitHub Copilot alebo ChatGPT, a vylepšite kód pomocou techniky „self-refine“.

## Riešenie

Pokúste sa vyriešiť zadanie pridaním vhodných promptov do kódu.

> [!TIP]
> Vytvorte prompt, v ktorom požiadate o vylepšenie. Je dobré obmedziť počet požadovaných vylepšení. Môžete tiež požiadať o vylepšenie určitým spôsobom, napríklad z hľadiska architektúry, výkonu či zabezpečenia.

[Riešenie](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Po zastavení štartovacieho servera spustite riešenie v rovnakom prostredí Pythonu.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Overenie znalostí

Prečo by som mal používať zadávanie promptov pomocou reťazca uvažovania? Ukážte mi 1 správnu odpoveď a 2 nesprávne odpovede.

1. Naučiť LLM, ako vyriešiť problém.
1. B, Naučiť LLM hľadať chyby v kóde.
1. C, Inštruovať LLM, aby navrhlo rôzne riešenia.

A: 1, pretože reťazec uvažovania spočíva v tom, že LLM ukážete, ako vyriešiť problém, a to tak, že mu poskytnete sériu krokov, podobné problémy a spôsob ich riešenia.

## 🚀 Výzva

V zadaní ste práve použili techniku self-refine. Vyberte ľubovoľný program, ktorý ste vytvorili, a zamyslite sa nad tým, aké vylepšenia by ste v ňom chceli urobiť. Potom pomocou techniky self-refine navrhnuté zmeny vykonajte. Čo si myslíte o výsledku? Je lepší alebo horší?

## Výborne! Pokračujte v učení

Po dokončení tejto lekcie si pozrite našu [kolekciu kurzov o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a ďalej rozvíjajte svoje znalosti generatívnej AI!

Prejdite na lekciu 6, v ktorej využijeme naše znalosti prompt engineeringu a budeme [vytvárať aplikácie na generovanie textu](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->