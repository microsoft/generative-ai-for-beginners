# Tvorba pokročilých promptov

[![Tvorba pokročilých promptov](../../../translated_images/sk/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Zhrňme si niektoré poznatky z predchádzajúcej kapitoly:

> Prompt _inžinierstvo_ je proces, ktorým **nasmerujeme model k relevantnejším odpovediam** tým, že poskytneme užitočnejšie inštrukcie alebo kontext.

Existujú tiež dva kroky pri písaní promptov: konštrukcia promptu, poskytnutím relevantného kontextu, a _optimalizácia_, ako prompt postupne vylepšovať.

V tomto bode už máme základné porozumenie, ako písať prompty, ale musíme ísť do hĺbky. V tejto kapitole prejdete od skúšania rôznych promptov k pochopeniu, prečo je jeden prompt lepší ako druhý. Naučíte sa, ako konštruovať prompty podľa základných techník, ktoré možno použiť na akýkoľvek LLM.

## Úvod

V tejto kapitole pokryjeme nasledujúce témy:

- Rozšírte svoje vedomosti o prompt inžinierstve aplikovaním rôznych techník na svoje prompty.
- Konfigurácia promptov na variabilitu výstupu.

## Ciele učenia

Po dokončení tejto lekcie budete schopní:

- Použiť techniky prompt inžinierstva na zlepšenie výsledku svojich promptov.
- Vykonávať promptovanie, ktoré je buď variabilné, alebo deterministické.

## Prompt inžinierstvo

Prompt inžinierstvo je proces vytvárania promptov, ktoré prinesú želaný výsledok. Prompt inžinierstvo nie je len o písaní textového promptu. Nie je to inžinierska disciplína, skôr súbor techník, ktoré môžete použiť na dosiahnutie požadovaného výsledku.

### Príklad promptu

Zoberme si základný prompt ako tento:

> Vygeneruj 10 otázok o geografii.

V tomto prompte vlastne aplikujete súbor rôznych techník promptovania.

Pozrime sa na to podrobnejšie.

- **Kontext**, špecifikujete, že má byť o "geografii".
- **Obmedzenie výstupu**, chcete maximálne 10 otázok.

### Obmedzenia jednoduchého promptovania

Výsledok nemusí byť vždy použitelný. Otázky budú vygenerované, ale geografii je rozsiahla téma a možno nedostanete to, čo chcete z týchto dôvodov:

- **Rozsiahla téma**, neviete, či pôjde o krajiny, hlavné mestá, rieky atď.
- **Formát**, čo ak chcete, aby boli otázky naformátované určitým spôsobom?

Ako vidíte, pri tvorbe promptov treba zvážiť mnoho vecí.

Doposiaľ sme videli jednoduchý príklad promptu, ale generatívna AI dokáže oveľa viac, aby pomáhala ľuďom v rôznych oblastiach a odvetviach. Poďme si teda prezrieť základné techniky.

### Techniky promptovania

Najprv si musíme uvedomiť, že promptovanie je _emergentnou_ vlastnosťou LLM, čo znamená, že to nie je vlastnosť zabudovaná priamo do modelu, ale niečo, čo objavujeme pri jeho používaní.

Existujú základné techniky, ktoré môžeme použiť na promptovanie LLM. Poďme si ich pozrieť.

- **Zero-shot prompting**, najzákladnejšia forma promptovania. Je to jediný prompt požadujúci odpoveď od LLM založený výlučne na jeho trénovacích dátach.
- **Few-shot prompting**, táto forma promptovania vedie LLM tým, že mu poskytne 1 alebo viac príkladov, na ktoré sa môže spoľahnúť pri generovaní odpovede.
- **Chain-of-thought**, táto technika promptovania ukazuje LLM, ako si rozložiť problém na jednotlivé kroky.
- **Vygenerované znalosti**, na zlepšenie odpovede môžete ku promptu pribaliť vygenerované fakty alebo znalosti.
- **Least to most**, podobné chain-of-thought, táto technika rozkladá problém do série krokov a potom žiada o ich vykonanie v poradí.
- **Self-refine**, táto technika spočíva v kritike výstupu LLM a následnom žiadaní o zlepšenie.
- **Maieutic prompting**. Tu chcete zabezpečiť správnosť odpovede LLM a žiadate ho, aby vysvetlil rôzne časti odpovede. Je to forma self-refine.

### Zero-shot prompting

Tento štýl promptovania je veľmi jednoduchý, pozostáva z jedného promptu. Pravdepodobne túto techniku používate, keď sa začínate učiť o LLM. Príklad:

- Prompt: "Čo je algebra?"
- Odpoveď: "Algebra je odvetvie matematiky, ktoré skúma matematické symboly a pravidlá ich manipulácie."

### Few-shot prompting

Tento štýl promptovania pomáha modelu tým, že poskytuje niekoľko príkladov spolu so žiadosťou. Skladá sa z jedného promptu s dodatočnými dátami špecifickými pre úlohu. Príklad:

- Prompt: "Napíš báseň v štýle Shakespeara. Tu je niekoľko príkladov Shakespearových sonetov.:
  Sonet 18: 'Porovnám ťa s letným dňom? Si krásnejšia a miernejšia...'
  Sonet 116: 'Nech nebránim zväzku pravých duší žiadnej prekážke. Láska nie je láska, ktorá sa mení,...'
  Sonet 132: 'Tvoje oči milujem, a ony, akože soľadia so mnou, poznajú tvoje srdce, ktoré ma trápi s opovrhnutím,...'
  Teraz napíš sonet o kráse mesiaca."
- Odpoveď: "Na oblohe mesiac jemne žiari, v striebornej sile, ktorá vrhá nežnú milosť,..."

Príklady poskytujú LLM kontext, formát alebo štýl požadovaného výstupu. Pomáhajú modelu pochopiť konkrétnu úlohu a generovať presnejšie a relevantnejšie odpovede.

### Chain-of-thought

Chain-of-thought je veľmi zaujímavá technika, pretože vedie LLM cez sériu krokov. Ide o inštrukciu, ako má LLM niečo urobiť. Pozrite sa na nasledujúci príklad, s a bez chain-of-thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM odpovedá 5, čo je nesprávne. Správna odpoveď je 1 jablko podľa výpočtu (5 - 3 - 2 + 1 = 1).

Ako teda naučiť LLM urobiť to správne?

Skúsme chain-of-thought. Použitie chain-of-thought znamená:

1. Dá LLM podobný príklad.
1. Ukáže výpočet a ako ho správne vypočítať.
1. Poskytne pôvodný prompt.

Takto:

- Prompt: "Lisa má 7 jabĺk, hodí jedno preč, dá 4 jablká Bartovi a Bart jedno vráti:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice má 5 jabĺk, hodí 3 preč, dá 2 Bobovi a Bob jedno vráti, koľko jabĺk má Alice?"
  Odpoveď: 1

Všimnite si, že sme napísali podstatne dlhšie prompt s ďalším príkladom, výpočtom a potom pôvodným promptom a dostali správnu odpoveď 1.

Ako vidíte, chain-of-thought je veľmi silná technika.

### Vygenerované znalosti

Často keď chcete vytvoriť prompt, chcete tak urobiť na základe vlastných firemných údajov. Časť promptu pochádza z firmy a druhá časť je samotný prompt, o ktorý máte záujem.

Ako príklad, takto môže vyzerať váš prompt, ak ste v poisťovníctve:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Vyššie vidíte, ako je prompt konštruovaný pomocou šablóny. V šablóne je množstvo premenných, označených `{{variable}}`, ktoré sa nahradia reálnymi hodnotami z firemného API.

Tu je príklad, ako môže prompt vyzerať po nahradení premenných obsahom z vašej firmy:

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

Spustenie tohto promptu cez LLM vygeneruje odpoveď ako táto:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Ako vidíte, navrhuje aj životné poistenie, čo by nemalo. Toto je indikácia, že treba prompt optimalizovať, aby bol jasnejší, čo môže povoliť. Po niekoľkých _pokuse a omyle_ sme dospeli k nasledujúcemu promptu:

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

Všimnite si, že pridaním _type_ a _cost_ a tiež použitím kľúčového slova _restrict_ pomáhame LLM pochopiť, čo chceme.

Teraz dostaneme nasledujúcu odpoveď:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Pointou tohto príkladu bolo ukázať, že aj když používame základnú techniku ako _vygenerované znalosti_, väčšinou je potrebné prompt optimalizovať, aby sme dosiahli želaný výsledok.

### Least-to-most

Idea Least-to-most promptovania je rozložiť väčší problém na podproblémy. Tým pomáhate viesť LLM, ako "dobyť" väčší problém. Dobrou ukážkou môže byť data science, kde môžete LLM požiadať rozdeliť problém takto:

> Prompt: Ako vykonať data science v 5 krokoch?

Asistent AI odpovedá:

1. Zozbierať dáta
1. Vyčistiť dáta
1. Analyzovať dáta
1. Nakresliť dáta
1. Predstaviť dáta

### Self-refine, kritika výsledkov

Pri generatívnych AI a LLM nemôžete výstup slepo dôverovať. Je potrebné ho overiť. LLM len predkladá ďalšiu pravdepodobnú vec na povedanie, nie to, čo je správne. Preto je dobré nechať LLM kritizovať seba samého, čo vedie k technike self-refine.

Princíp je nasledovný:

1. Počiatočný prompt žiada LLM vyriešiť problém
1. LLM odpovedá
1. Vy kritizujete odpoveď a žiadate AI o zlepšenie
1. LLM odpovedá znova, tentokrát zvažuje kritiku a navrhuje riešenia, ktoré vymyslel

Tento proces môžete opakovaťľubovoľne veľa krát.

Tu je príklad použitia tejto techniky:

> Prompt: "Vytvor Python Web API s trasami products a customers"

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

> Prompt: navrhni 3 vylepšenia hore uvedeného kódu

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

Ako vidíte, vyššie uvedená odpoveď AI vylepšuje pôvodný kód vďaka kritike pôvodnej odpovede.

### Maieutic prompting

Maieutic prompting je technika podobná self-refine, ale spočíva viac v žiadaní, aby sa LLM vysvetlil. Cieľ je zredukovať nezrovnalosti v odpovediach LLM a zabezpečiť, aby dospel k správnej odpovedi. Workflow je:

1. Požiadať LLM odpovedať na otázku
1. Ku každej časti odpovede žiadať LLM detailnejšie vysvetlenie
1. Ak sú nezrovnalosti, vynechať nezhodné časti

Opakovať kroky 2 a 3, kým prejdete všetky časti a budete spokojní s odpoveďou.

Príklad promptu:

> prompt: Ako vytvoriť plán krízového riadenia na zmiernenie pandémie v 5 krokoch?
> Odpoveď LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Identifikovalo 5 krokov, ale môžeme určiť, či je to správne? Požiadajme LLM, aby vysvetlil každý krok:

> prompt: Vysvetli prvý krok podrobnejšie, aké sú riziká spojené s pandémiou?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

V tomto bode chceme mať istotu, že LLM hovorí pravdu, preto žiadame o podrobnejšie vysvetlenie prvého rizika a dúfame, že to bude konzistentné s predchádzajúcou odpoveďou:

> prompt: Aké je najväčšie riziko počas pandémie a prečo?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Aké sú dve najväčšie riziká počas pandémie?

```text
The two biggest risks are loss of life and loss of business.
```

LLM je v tomto bode konzistentný a uvádza "život" a "podnikanie" ako dve najväčšie riziká. Môžeme pokračovať k ďalšiemu kroku a mať dosť dôveru. Napriek tomu by sme nemali LLM slepo dôverovať, výstup je vždy treba overiť.

## Variabilita výstupu

LLM sú nedeterministické z podstaty, znamená to, že pri opakovanom spustení rovnakého promptu dostanete rôzne výsledky. Vyskúšajte nasledujúci prompt, napríklad:

> "Generuj kód pre Python Web API"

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

Opätovné spustenie rovnakého promptu vygeneruje mierne odlišnú odpoveď:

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

> Je variabilný výstup problém?

Závisí od toho, čo chcete robiť. Ak chcete konkrétnu odpoveď, problém to je. Ak vám nevadí rôznorodý výstup ako napríklad "Generuj akékoľvek 3 otázky o geografii", potom problém to nie je.

### Použitie teploty na variabilitu výstupu

Rozhodli sme sa teda výstup obmedziť, aby bol predvídateľnejší, teda deterministickejší. Ako to urobiť?

Teplota je hodnota medzi 0 a 1, kde 0 je najdeterministickejšie a 1 najviac variabilné. Predvolená hodnota je 0.7. Pozrime sa, čo sa stane pri dvoch spusteniach rovnakého promptu s teplotou nastavenou na 0.1:

> "Generuj kód pre Python Web API"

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

Opätovné spustenie promptu prináša výsledok:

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

Medzi týmito dvoma výstupmi je len malý rozdiel. Skúsme teraz opak, nastavme teplotu na 0.9:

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

a druhý pokus s teplotou 0.9:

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

Ako vidíte, výsledky mohli byť rôznorodejšie.

> Poznámka, že existuje viac parametrov na úpravu variabilného výstupu, ako top-k, top-p, penalty za opakovanie, penalty za dĺžku a penalty za diverzitu, ale tie sú mimo rozsah tohto kurzu.

## Dobré praktiky

Existuje mnoho praktík, ktoré môžete použiť, aby ste získali to, čo chcete. Vlastný štýl si nájdete, ako budete promptovanie používať čoraz častejšie.

Okrem techník, ktoré sme prebrali, existujú aj niektoré dobré praktiky, na ktoré treba pri promptovaní LLM pamätať.

Tu sú niektoré dobré praktiky, ktoré treba zvážiť:

- **Špecifikujte kontext**. Kontext je dôležitý, čím viac môžete špecifikovať ako doménu, tému atď., tým lepšie.
- Obmedzte výstup. Ak chcete určitý počet položiek alebo konkrétnu dĺžku, uveďte to.
- **Špecifikujte, čo aj ako**. Nezabudnite uviesť, čo chcete a aj ako to chcete, napríklad "Vytvor Python Web API s routami products a customers, rozdeľ ho do 3 súborov".
- **Používajte šablóny**. Často budete chcieť obohatiť svoje prompty o údaje z vašej spoločnosti. Používajte na to šablóny. Šablóny môžu mať premenné, ktoré nahradíte aktuálnymi dátami.
- **Správne hláskujte**. LLM vám môže poskytnúť správnu odpoveď, ale ak správne hláskujete, dostanete lepšiu odpoveď.

## Zadanie

Z koreňa repozitára nainštalujte závislosti pre zadanie Flask a referenčné riešenie.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Spustite starter z koreňa repozitára.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Tu je kód v Pythone, ktorý ukazuje, ako vytvoriť jednoduché API pomocou Flask:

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

Použite AI asistenta ako GitHub Copilot alebo ChatGPT a aplikujte techniku "self-refine" na zlepšenie kódu.

## Riešenie

Pokúste sa vyriešiť zadanie pridaním vhodných promptov do kódu.

> [!TIP]
> Formulujte prompt, aby požiadal o zlepšenie, je dobré obmedziť, koľko zlepšení chcete. Môžete tiež požiadať o zlepšenie v konkrétnom smere, napríklad architektúra, výkon, bezpečnosť atď.

[Riešenie](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Po zastavení starter servera spustite riešenie v rovnakej Python prostredí.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Kontrola vedomostí

Prečo by som mal použiť chain-of-thought prompting? Ukáž mi 1 správnu odpoveď a 2 nesprávne.

1. Aby som naučil LLM, ako vyriešiť problém.
1. B, Aby som naučil LLM hľadať chyby v kóde.
1. C, Aby som inštruoval LLM nájsť rôzne riešenia.

A: 1, pretože chain-of-thought znamená ukázať LLM, ako riešiť problém tým, že mu poskytujete sériu krokov a podobné problémy a ich riešenia.

## 🚀 Výzva

Práve ste v zadaní použili techniku self-refine. Vezmite si akýkoľvek program, ktorý ste vytvorili, a zvážte, aké zlepšenia by ste chceli použiť. Teraz použite techniku self-refine, aby ste navrhnuté zmeny aplikovali. Ako sa vám výsledok zdá, lepší alebo horší?

## Skvelá práca! Pokračujte v učení

Po dokončení tejto lekcie si pozrite našu [kolekciu Generative AI Learning](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby ste pokračovali v zdokonaľovaní svojich znalostí o generatívnej AI!

Prejdite na Lekciu 6, kde uplatníme naše znalosti Prompt Engineering pri [tvorbe aplikácií na generovanie textu](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->