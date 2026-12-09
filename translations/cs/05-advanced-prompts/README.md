# Tvorba pokročilých promptů

[![Tvorba pokročilých promptů](../../../translated_images/cs/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Pojďme si zopakovat, co jsme se naučili v předchozí kapitole:

> Prompt _engineering_ je proces, při kterém **vedeme model k relevantnějším odpovědím** tím, že mu poskytujeme užitečnější pokyny nebo kontext.

Při psaní promptů jsou také dva kroky: sestavení promptu poskytnutím relevantního kontextu a jeho _optimalizace_, tedy postupné vylepšování promptu.

V tuto chvíli máme základní představu o tom, jak psát prompty, ale potřebujeme se do tématu ponořit hlouběji. V této kapitole přejdete od zkoušení různých promptů k pochopení toho, proč je jeden prompt lepší než jiný. Naučíte se sestavovat prompty pomocí několika základních technik, které lze použít u jakéhokoli LLM.

## Úvod

V této kapitole se budeme věnovat následujícím tématům:

- Rozšíříte své znalosti prompt engineeringu tím, že na své prompty použijete různé techniky.
- Nastavíte své prompty tak, aby se měnil výstup.

## Cíle lekce

Po dokončení této lekce budete umět:

- Používat techniky prompt engineeringu, které zlepšují výsledky vašich promptů.
- Vytvářet prompty s variabilními nebo deterministickými výsledky.

## Prompt engineering

Prompt engineering je proces vytváření promptů, které povedou k požadovanému výsledku. Prompt engineering ale není jen psaní textového promptu. Nejde o technickou disciplínu, ale spíše o soubor technik, které můžete použít k dosažení požadovaného výsledku.

### Příklad promptu

Vezměme si jednoduchý prompt, jako je tento:

> Vygeneruj 10 otázek ze zeměpisu.

V tomto promptu ve skutečnosti používáte několik různých technik tvorby promptů.

Pojďme si to rozebrat.

- **Kontext**, určíte, že se má prompt týkat „zeměpisu“.
- **Omezení výstupu**, chcete nejvýše 10 otázek.

### Omezení jednoduchého promptu

Požadovaný výsledek můžete, ale také nemusíte dostat. Otázky se vygenerují, ale zeměpis je rozsáhlé téma a kvůli následujícím důvodům nemusíte dostat to, co chcete:

- **Rozsáhlé téma**, nevíte, jestli se otázky budou týkat zemí, hlavních měst, řek a podobně.
- **Formát**, co když chcete, aby byly otázky naformátované určitým způsobem?

Jak vidíte, při vytváření promptů je potřeba zvážit mnoho věcí.

Zatím jsme viděli příklad jednoduchého promptu, generativní AI toho ale dokáže mnohem více a může pomáhat lidem v různých profesích a odvětvích. Pojďme se nyní podívat na několik základních technik.

### Techniky tvorby promptů

Nejdříve je třeba pochopit, že tvorba promptů je _emergentní_ vlastností LLM, což znamená, že nejde o funkci zabudovanou do modelu, ale o něco, co objevujeme při jeho používání.

K zadávání promptů LLM můžeme použít několik základních technik. Pojďme se na ně podívat.

- **Zero-shot prompting**, jde o nejzákladnější formu tvorby promptů. Je to jediný prompt, který požaduje odpověď od LLM výhradně na základě jeho trénovacích dat.
- **Few-shot prompting**, tento typ promptu vede LLM tím, že mu poskytuje jeden nebo více příkladů, o které se může opřít při generování odpovědi.
- **Řetězec úvah**, tento typ promptu říká LLM, jak rozdělit problém na jednotlivé kroky.
- **Generované znalosti**, chcete-li zlepšit odpověď na prompt, můžete kromě samotného promptu poskytnout také vygenerovaná fakta nebo znalosti.
- **Od nejjednoduššího k nejsložitějšímu**, stejně jako u řetězce úvah jde při této technice o rozdělení problému do série kroků a následné zadání těchto kroků v pořadí.
- **Sebezlepšování**, tato technika spočívá v kritickém zhodnocení výstupu LLM a následné žádosti, aby jej vylepšilo.
- **Maiéutické zadávání promptů**. Cílem je zajistit, aby byla odpověď LLM správná, a požádat ho o vysvětlení různých částí odpovědi. Jde o formu sebezlepšování.

### Zero-shot prompting

Tento způsob tvorby promptů je velmi jednoduchý a sestává z jediného promptu. Tuto techniku pravděpodobně používáte, když se začínáte učit o LLM. Zde je příklad:

- Prompt: „Co je algebra?“
- Odpověď: „Algebra je odvětví matematiky, které zkoumá matematické symboly a pravidla pro manipulaci s těmito symboly.“

### Few-shot prompting

Tento způsob tvorby promptů pomáhá modelu tím, že mu spolu s požadavkem poskytuje několik příkladů. Sestává z jediného promptu s dalšími daty specifickými pro daný úkol. Zde je příklad:

- Prompt: „Napiš báseň ve stylu Shakespeara. Zde je několik příkladů Shakespearových sonetů.:
  Sonet 18: ‚Mám tě snad přirovnat k letnímu dni? Ty jsi krásnější a mírnější...‘
  Sonet 116: ‚Ať nesmím pravým srdcím překážet v sňatku. Láska není láska, jež se mění, když změnu najde...‘
  Sonet 132: ‚Tvým očím lásku vzdávám, že nade mnou se slitují, však tvé srdce mě trápí pohrdáním,...‘
  Nyní napiš sonet o kráse měsíce.“
- Odpověď: „Na obloze měsíc tiše září, ve stříbrném světle s jemným půvabem,...“

Příklady poskytují LLM kontext, formát nebo styl požadovaného výstupu. Pomáhají modelu pochopit konkrétní úkol a generovat přesnější a relevantnější odpovědi.

### Řetězec úvah

Řetězec úvah je velmi zajímavá technika, protože LLM provádí sérií kroků. Jde o to instruovat LLM tak, aby pochopilo, jak něco udělat. Podívejte se na následující příklad s řetězcem úvah a bez něj:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM odpoví 5, což je nesprávně. Správná odpověď je 1 jablko, jak vyplývá z výpočtu (5 -3 -2 + 1 = 1).

Jak tedy můžeme LLM naučit, aby to provedlo správně?

Zkusme použít řetězec úvah. Použití řetězce úvah znamená:

1. Poskytnout LLM podobný příklad.
1. Ukázat výpočet a správný způsob jeho provedení.
1. Zadat původní prompt.

Postup je následující:

- Prompt: „Lisa má 7 jablek, jedno jablko zahodí, 4 jablka dá Bartovi a Bart jí jedno vrátí:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice má 5 jablek, 3 jablka zahodí, 2 dá Bobovi a Bob jí jedno vrátí. Kolik jablek má Alice?“
  Odpověď: 1

Všimněte si, že píšeme podstatně delší prompty s dalším příkladem, výpočtem a původním promptem, a docházíme ke správné odpovědi 1.

Jak vidíte, řetězec úvah je velmi účinná technika.

### Generované znalosti

Když chcete sestavit prompt, často k tomu chcete použít vlastní firemní data. Chcete, aby část promptu pocházela od vaší společnosti a druhou část tvořil vlastní prompt, který vás zajímá.

Příklad toho, jak může prompt vypadat, pokud působíte v pojišťovnictví:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Výše vidíte, jak se prompt sestavuje pomocí šablony. Šablona obsahuje několik proměnných označených pomocí `{{variable}}`, které budou nahrazeny skutečnými hodnotami z firemního API.

Zde je příklad toho, jak může prompt vypadat po nahrazení proměnných obsahem z vaší společnosti:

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

Po zpracování tohoto promptu pomocí LLM získáme odpověď, jako je tato:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Jak vidíte, navrhuje také životní pojištění, které by navrhovat nemělo. Tento výsledek naznačuje, že je potřeba prompt optimalizovat a upravit tak, aby jasněji určoval, co může obsahovat. Po několika pokusech a omylech dojdeme k následujícímu promptu:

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

Všimněte si, že přidání slov _typ_ a _cena_ a také použití klíčového slova _omezit_ pomáhá LLM pochopit, co chceme.

Nyní dostaneme následující odpověď:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Smyslem tohoto příkladu bylo ukázat, že i když používáme základní techniku, jako jsou _generované znalosti_, ve většině případů je stále potřeba prompt optimalizovat, abychom dosáhli požadovaného výsledku.

### Od nejjednoduššího k nejsložitějšímu

Principem zadávání promptů od nejjednoduššího k nejsložitějšímu je rozdělit větší problém na dílčí problémy. Tím pomáháte LLM „zdolat“ větší problém. Dobrým příkladem může být datová věda, kde můžete požádat LLM, aby problém rozdělilo například takto:

> Prompt: Jak provádět datovou vědu v 5 krocích?

Váš asistent AI odpoví:

1. Shromážděte data
1. Vyčistěte data
1. Analyzujte data
1. Vykreslete data
1. Prezentujte data

### Sebezlepšování: kritické zhodnocení výsledků

Výstupům generativní AI a LLM nelze důvěřovat. Je potřeba je ověřovat. LLM vám koneckonců pouze předkládá to, co je nejpravděpodobnější další věc, kterou říct, nikoli to, co je správné. Proto je dobré požádat LLM, aby kriticky zhodnotilo samo sebe. Tím se dostáváme k technice sebezlepšování.

Funguje to tak, že postupujete podle následujících kroků:

1. Úvodní prompt žádající LLM o vyřešení problému
1. LLM odpoví
1. Odpověď kriticky zhodnotíte a požádáte AI o její vylepšení
1. LLM odpoví znovu, tentokrát zohlední kritiku a navrhne řešení, na která přišlo

Tento proces můžete opakovat, kolikrát chcete.

Zde je příklad použití této techniky:

> Prompt: „Vytvoř webové API v Pythonu s routami pro produkty a zákazníky“

Odpověď AI:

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

> Prompt: navrhni 3 vylepšení výše uvedeného kódu

Odpověď AI:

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

Jak vidíte, uvedená odpověď AI vylepšuje první navržený kód díky kritickému zhodnocení první odpovědi.

### Maiéutické zadávání promptů

Maiéutické zadávání promptů je technika podobná sebezlepšování, ale jde spíše o to požádat LLM, aby vysvětlilo samo sebe. Cílem je omezit nesrovnalosti ve výstupu LLM a zajistit tak, že dospěje ke správné odpovědi. Postup je následující:

1. Požádejte LLM o odpověď na otázku
1. U každé části odpovědi požádejte LLM o podrobnější vysvětlení.
1. Pokud se objeví nesrovnalosti, vyřaďte části, které nejsou konzistentní.

Opakujte kroky 2 a 3, dokud neprojdete všechny části a nebudete s odpovědí spokojeni.

Zde je příklad promptu:

> prompt: Jak mohu v 5 krocích vytvořit krizový plán ke zmírnění dopadů pandemie?
> Odpověď LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Určilo 5 kroků, ale můžeme ověřit, jestli jsou správné? Požádejme LLM, aby vysvětlilo každý krok:

> prompt: Vysvětli podrobněji první krok. Jaká jsou podrobná rizika pandemie?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

V tuto chvíli se chceme ujistit, že má LLM pravdu, a proto ho požádáme o podrobnější vysvětlení prvního rizika a doufáme, že bude v souladu s výše uvedenou odpovědí:

> prompt: Které riziko je při pandemii největší a proč?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Jaká jsou dvě největší rizika pandemie?

```text
The two biggest risks are loss of life and loss of business.
```

V tuto chvíli je LLM konzistentní a uvádí jako dvě největší rizika „život“ a „podnikání“. Nyní můžeme pokračovat dalším krokem s poměrně velkou jistotou. LLM bychom ale neměli slepě důvěřovat; jeho výstup bychom měli vždy ověřovat.

## Změna výstupu

LLM jsou ze své podstaty nedeterministické, což znamená, že při každém použití stejného promptu dostanete jiné výsledky. Zkuste například následující prompt:

> „Vygeneruj kód pro webové API v Pythonu“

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

Opětovné spuštění stejného promptu vygeneruje mírně odlišnou odpověď:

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

> Je tedy variabilní výstup problém?

Záleží na tom, čeho chcete dosáhnout. Pokud chcete konkrétní odpověď, problém to je. Pokud vám variabilní výstup nevadí, například „Vygeneruj libovolné 3 otázky ze zeměpisu“, problém to není.

### Změna výstupu pomocí parametru temperature

Dobře, rozhodli jsme se omezit výstup, aby byl předvídatelnější, tedy determinističtější. Jak toho dosáhneme?

Parametr temperature má hodnotu od 0 do 1, kde 0 je nejvíce deterministická hodnota a 1 nejvíce variabilní. Výchozí hodnota je 0,7. Podívejme se, co se stane při dvou spuštěních stejného promptu s hodnotou temperature nastavenou na 0,1:

> „Vygeneruj kód pro webové API v Pythonu“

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

Opětovné spuštění promptu nám poskytne následující výsledek:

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

Mezi těmito dvěma výstupy je jen drobný rozdíl. Tentokrát udělejme opak a nastavme hodnotu temperature na 0,9:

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

a druhý pokus s hodnotou temperature 0,9:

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

Jak vidíte, výsledky se od sebe liší víc, než je možné.

> Poznámka: Výstup lze měnit i pomocí dalších parametrů, jako jsou top-k, top-p, repetition penalty, length penalty a diversity penalty, ty však nespadají do rozsahu tohoto kurikula.

## Dobrá praxe

Existuje mnoho postupů, které můžete použít, abyste dosáhli toho, co chcete. Čím více budete promptování používat, tím lépe si osvojíte vlastní styl.

Kromě technik, které jsme probrali, existují také osvědčené postupy, které je dobré při zadávání promptů LLM zvážit.

Zde je několik osvědčených postupů, které stojí za zvážení:

- **Upřesněte kontext**. Kontext je důležitý; čím přesněji jej popíšete, například oblastí, tématem apod., tím lépe.
- Omezte výstup. Pokud chcete určitý počet položek nebo konkrétní délku, uveďte to.
- **Upřesněte, co i jak**. Nezapomeňte uvést, co chcete a jak to chcete, například „Vytvořte webové API v Pythonu s cestami products a customers a rozdělte ho do 3 souborů“.
- **Používejte šablony**. Často budete chtít obohatit své prompty o data z vaší společnosti. K tomu použijte šablony. Šablony mohou obsahovat proměnné, které nahradíte skutečnými daty.
- **Pište správně**. LLM vám mohou poskytnout správnou odpověď, ale pokud budete psát správně, dostanete lepší odpověď.

## Zadání

V kořenovém adresáři repozitáře nainstalujte závislosti pro zadání ve Flasku a referenční řešení.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Spusťte startovací aplikaci z kořenového adresáře repozitáře.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Zde je ukázka kódu v Pythonu, která předvádí, jak vytvořit jednoduché API pomocí Flasku:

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

Použijte asistenta s umělou inteligencí, například GitHub Copilot nebo ChatGPT, a vylepšete kód pomocí techniky „self-refine“.

## Řešení

Pokuste se vyřešit zadání přidáním vhodných promptů do kódu.

> [!TIP]
> Formulujte prompt, který požádá o vylepšení. Je dobré omezit počet vylepšení. Můžete také požádat o vylepšení určitým způsobem, například z hlediska architektury, výkonu, zabezpečení apod.

[Řešení](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Po zastavení startovacího serveru spusťte řešení ve stejném prostředí Pythonu.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Ověření znalostí

Proč bych měl používat promptování metodou řetězce myšlenek? Ukažte mi 1 správnou odpověď a 2 nesprávné odpovědi.

1. Naučit LLM, jak vyřešit problém.
1. B, Naučit LLM hledat chyby v kódu.
1. C, Pokynout LLM, aby navrhl různá řešení.

A: 1, protože metoda řetězce myšlenek spočívá v tom, že LLM ukážeme, jak vyřešit problém, tím, že mu poskytneme řadu kroků a podobné problémy spolu s popisem jejich řešení.

## 🚀 Výzva

V zadání jste právě použili techniku self-refine. Vezměte libovolný program, který jste vytvořili, a zamyslete se, jaká vylepšení byste v něm chtěli provést. Nyní pomocí techniky self-refine navržené změny aplikujte. Jaký byl podle vás výsledek, lepší, nebo horší?

## Skvělá práce! Pokračujte v učení

Po dokončení této lekce navštivte naši [kolekci vzdělávacích materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozvíjejte své znalosti generativní AI!

Přejděte k lekci 6, kde uplatníme naše znalosti prompt engineeringu při [vytváření aplikací pro generování textu](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->