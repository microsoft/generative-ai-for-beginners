# Tvorba pokročilých promptů

[![Tvorba pokročilých promptů](../../../translated_images/cs/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Shrňme si některé poznatky z předchozí kapitoly:

> Tvorba _promptů_ je proces, při kterém **vedeme model k relevantnějším odpovědím** pomocí užitečnějších pokynů nebo kontextu.

Psaní promptů má také dva kroky: sestavení promptu poskytnutím relevantního kontextu a _optimalizace_, tedy postupné vylepšování promptu.

Nyní už máme základní představu o tom, jak psát prompty, ale potřebujeme proniknout hlouběji. V této kapitole přejdete od zkoušení různých promptů k pochopení toho, proč je jeden prompt lepší než jiný. Naučíte se sestavovat prompty pomocí základních technik, které lze použít s libovolným LLM.

## Úvod

V této kapitole se budeme věnovat těmto tématům:

- Rozšiřte své znalosti tvorby promptů používáním různých technik ve svých promptech.
- Nastavování promptů tak, aby se měnil výstup.

## Cíle výuky

Po absolvování této lekce budete umět:

- Používat techniky tvorby promptů, které zlepšují jejich výsledky.
- Vytvářet prompty s proměnlivým nebo deterministickým výstupem.

## Tvorba promptů

Tvorba promptů je proces vytváření promptů, které vedou k požadovanému výsledku. Nejde jen o napsání textového promptu. Tvorba promptů není inženýrská disciplína, ale spíše soubor technik, které můžete použít k dosažení požadovaného výsledku.

### Příklad promptu

Vezměme si jednoduchý prompt, jako je tento:

> Vytvoř 10 otázek ze zeměpisu.

V tomto promptu ve skutečnosti používáte několik různých technik tvorby promptů.

Pojďme si to rozebrat.

- **Kontext**, určíte, že se má týkat „zeměpisu“.
- **Omezení výstupu**, chcete nejvýše 10 otázek.

### Omezení jednoduchého promptování

Požadovaný výsledek možná dostanete, možná ne. Otázky se sice vygenerují, ale zeměpis je široké téma a nemusíte dostat to, co chcete, z následujících důvodů:

- **Široké téma**, nevíte, zda se budou týkat zemí, hlavních měst, řek a podobně.
- **Formát**, co když chcete, aby byly otázky naformátovány určitým způsobem?

Jak vidíte, při tvorbě promptů je třeba zvážit mnoho věcí.

Dosud jsme viděli příklad jednoduchého promptu, ale generativní AI toho dokáže mnohem víc a může pomáhat lidem v různých rolích a odvětvích. Pojďme se nyní podívat na několik základních technik.

### Techniky tvorby promptů

Nejprve si musíme uvědomit, že promptování je _emergentní_ vlastností LLM, což znamená, že nejde o funkci zabudovanou do modelu, ale spíše o něco, co objevujeme při jeho používání.

Existuje několik základních technik, které můžeme při tvorbě promptů pro LLM použít. Pojďme si je prohlédnout.

- **Promptování bez příkladů**, jde o nejzákladnější formu promptování. Jeden prompt požaduje odpověď od LLM, která vychází výhradně z jeho trénovacích dat.
- **Promptování s několika příklady**, tento typ promptování model vede tím, že mu poskytne jeden nebo více příkladů, o které se může při tvorbě odpovědi opřít.
- **Řetězec úvah**, tento typ promptování modelu říká, jak rozdělit problém na jednotlivé kroky.
- **Generování znalostí**, chcete-li odpověď na prompt vylepšit, můžete do něj navíc doplnit vygenerovaná fakta nebo znalosti.
- **Od nejjednoduššího ke složitějšímu**, podobně jako u řetězce úvah jde o rozdělení problému do řady kroků a následné zadání, aby byly provedeny v daném pořadí.
- **Vlastní zdokonalování**, tato technika spočívá v kritickém zhodnocení výstupu LLM a následné žádosti, aby jej vylepšil.
- **Májská metoda promptování**. Cílem je zajistit, aby byla odpověď LLM správná, a proto jej žádáte o vysvětlení různých částí odpovědi. Jde o formu vlastního zdokonalování.

### Promptování bez příkladů

Tento styl promptování je velmi jednoduchý a skládá se z jediného promptu. Pravděpodobně ho používáte, když se začínáte seznamovat s LLM. Tady je příklad:

- Prompt: „Co je algebra?“
- Odpověď: „Algebra je odvětví matematiky, které zkoumá matematické symboly a pravidla pro manipulaci s těmito symboly.“

### Promptování s několika příklady

Tento styl promptování modelu pomáhá tím, že spolu se zadáním poskytuje několik příkladů. Skládá se z jediného promptu a dalších dat specifických pro daný úkol. Tady je příklad:

- Prompt: „Napiš báseň ve stylu Shakespeara. Zde je několik příkladů Shakespearových sonetů:
  Sonet 18: ‚Mám tě přirovnat k letnímu dni? Jsi krásnější a mírnější…‘
  Sonet 116: ‚Ať překážky nebrání sňatku duší pravých. Láska není láskou, která se mění, když změnu najde…‘
  Sonet 132: ‚Miluji tvé oči, jež nade mnou se slitují, a vědouc, že tvé srdce mě trápí pohrdáním…‘
  A nyní napiš sonet o kráse měsíce.“
- Odpověď: „Na obloze měsíc tiše září, ve stříbrném světle svou jemnou krásu rozlévá…“

Příklady poskytují LLM kontext, formát nebo styl požadovaného výstupu. Pomáhají modelu porozumět konkrétnímu úkolu a vytvářet přesnější a relevantnější odpovědi.

### Řetězec úvah

Řetězec úvah je velmi zajímavá technika, protože model provádí řadou kroků. Jde o to zadat mu pokyny tak, aby pochopil, jak něco udělat. Podívejme se na následující příklad s řetězcem úvah a bez něj:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM odpoví 5, což je nesprávně. Správná odpověď je 1 jablko, jak ukazuje výpočet (5 -3 -2 + 1 = 1).

Jak tedy můžeme LLM naučit, aby to dělal správně?

Zkusme řetězec úvah. Jeho použití znamená:

1. Ukázat LLM podobný příklad.
1. Ukázat výpočet a vysvětlit, jak jej správně provést.
1. Zadat původní prompt.

Postup je následující:

- Prompt: „Lisa má 7 jablek, jedno jablko zahodí, 4 jablka dá Bartovi a Bart jí jedno vrátí:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice má 5 jablek, 3 jablka zahodí, 2 dá Bobovi a Bob jí jedno vrátí. Kolik jablek má Alice?“
  Odpověď: 1

Všimněte si, že píšeme podstatně delší prompty s dalším příkladem a výpočtem a poté přidáme původní prompt. Výsledkem je správná odpověď 1.

Jak vidíte, řetězec úvah je velmi účinná technika.

### Generování znalostí

Často chcete při sestavování promptu použít data vlastní společnosti. Část promptu by měla pocházet od společnosti a druhou část by měl tvořit samotný prompt, který vás zajímá.

Například pokud pracujete v pojišťovnictví, může váš prompt vypadat takto:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Výše vidíte, jak se prompt sestavuje pomocí šablony. Šablona obsahuje několik proměnných označených `{{variable}}`, které budou nahrazeny skutečnými hodnotami z firemního API.

Takto může prompt vypadat po nahrazení proměnných obsahem z vaší společnosti:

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

Po zpracování tohoto promptu pomocí LLM dostaneme odpověď podobnou této:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Jak vidíte, model navrhuje také životní pojištění, což by dělat neměl. Tento výsledek naznačuje, že je třeba prompt optimalizovat a jasněji určit, co má povolovat. Po několika pokusech metodou _pokusů a omylů_, dospějeme k následujícímu promptu:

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

Všimněte si, že přidáním _typu_ a _ceny_ a také použitím klíčového slova _omezit_ pomáháme LLM pochopit, co chceme.

Nyní dostaneme tuto odpověď:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Cílem tohoto příkladu bylo ukázat, že i když používáme základní techniku, jako je _generování znalostí,_, ve většině případů je stále třeba prompt optimalizovat, abychom dosáhli požadovaného výsledku.

### Od nejjednoduššího ke složitějšímu

Smyslem promptování od nejjednoduššího ke složitějšímu je rozdělit větší problém na dílčí problémy. Tím pomůžete LLM, aby věděl, jak větší problém „zdolat“. Dobrým příkladem může být datová věda, kde můžete LLM požádat, aby problém rozdělil například takto:

> Prompt: Jak provádět datovou vědu v 5 krocích?

AI asistent odpoví:

1. Shromáždit data
1. Vyčistit data
1. Analyzovat data
1. Znázornit data v grafu
1. Prezentovat data

### Vlastní zdokonalování a kritické hodnocení výsledků

Výstupům generativní AI a LLM nemůžete důvěřovat. Musíte je ověřovat. LLM vám koneckonců předkládá to, co je nejpravděpodobnější další věcí k vyslovení, nikoli to, co je správné. Proto je dobré požádat LLM, aby kriticky zhodnotil sám sebe. Tím se dostáváme k technice vlastního zdokonalování.

Postup je následující:

1. Počáteční prompt, který žádá LLM o vyřešení problému
1. LLM odpoví
1. Zhodnotíte odpověď a požádáte AI o její vylepšení
1. LLM odpoví znovu, tentokrát zohlední kritiku a navrhne řešení, ke kterým dospěl

Tento postup můžete opakovat, kolikrát chcete.

Zde je příklad použití této techniky:

> Prompt: „Vytvoř webové API v Pythonu s trasami products a customers“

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

Jak vidíte, výše uvedená odpověď AI vylepšuje první navržený kód díky kritickému zhodnocení první odpovědi.

### Májská metoda promptování

Májská metoda promptování je podobná vlastnímu zdokonalování, ale spočívá spíše v tom, že LLM žádáte, aby vysvětlil své odpovědi. Cílem je omezit nesrovnalosti ve výstupech LLM a zajistit, aby dospěl ke správné odpovědi. Postup je následující:

1. Požádejte LLM, aby odpověděl na otázku
1. U každé části odpovědi požádejte LLM o podrobnější vysvětlení.
1. Pokud se vyskytují nesrovnalosti, rozporné části vyřaďte.

Opakujte kroky 2 a 3, dokud neprojdete všechny části a nebudete s odpovědí spokojeni.

Zde je příklad promptu:

> prompt: Jak mohu v 5 krocích vytvořit krizový plán pro zmírnění dopadů pandemie?
> Odpověď LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Bylo určeno 5 kroků, ale můžeme zjistit, zda jsou správné? Požádejme LLM, aby vysvětlil každý krok:

> prompt: Vysvětli podrobněji první krok. Jaká jsou podrobná rizika pandemie?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Nyní se chceme ujistit, že LLM odpovídá správně, a proto ho požádáme, aby podrobněji vysvětlil první riziko, a doufáme, že vysvětlení bude v souladu s předchozí odpovědí:

> prompt: Které riziko je při pandemii největší a proč?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Jaká jsou dvě největší rizika pandemie?

```text
The two biggest risks are loss of life and loss of business.
```

V tomto bodě je odpověď LLM konzistentní a uvádí jako dvě hlavní rizika „život“ a „podnikání“. Nyní můžeme pokračovat dalším krokem a být si poměrně jistí. Neměli bychom však LLM slepě důvěřovat a jeho výstup bychom měli vždy ověřovat.

## Proměnlivý výstup

LLM jsou ze své podstaty nedeterministické, což znamená, že při každém spuštění stejného promptu dostanete jiný výsledek. Zkuste například následující prompt:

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

Opětovným spuštěním stejného promptu získáme mírně odlišnou odpověď:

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

> Je tedy proměnlivý výstup problém?

Záleží na tom, čeho chcete dosáhnout. Pokud chcete konkrétní odpověď, problém to je. Pokud vám nevadí proměnlivý výstup, například „Vygeneruj libovolné 3 otázky ze zeměpisu“, pak problém nenastává.

### Použití teploty ke změně výstupu

Dobře, rozhodli jsme se tedy omezit výstup, aby byl předvídatelnější, tedy determinističtější. Jak toho dosáhneme?

Teplota je hodnota od 0 do 1, kde 0 znamená nejvyšší determinističnost a 1 největší proměnlivost. Výchozí hodnota je 0,7. Podívejme se, co se stane při dvou spuštěních stejného promptu s teplotou nastavenou na 0,1:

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

Při opětovném spuštění promptu dostaneme tento výsledek:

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

Mezi těmito dvěma výstupy je jen nepatrný rozdíl. Tentokrát zkusme opak: nastavme teplotu na 0,9:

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

Jak vidíte, výsledky se od sebe liší opravdu výrazně.

> Upozorňujeme, že existují i další parametry, které můžete měnit, abyste ovlivnili výstup, například top-k, top-p, penalizace opakování, penalizace délky a penalizace rozmanitosti, ty však přesahují rozsah tohoto kurzu.

## Osvědčené postupy

Existuje mnoho postupů, které můžete použít, abyste dosáhli toho, co chcete. Při čím dál častějším používání promptování si najdete vlastní styl.

Kromě technik, kterým jsme se věnovali, je při zadávání promptů LLM dobré mít na paměti několik osvědčených postupů.

Zde je několik osvědčených postupů, které stojí za zvážení:

- **Upřesněte kontext**. Kontext je důležitý. Čím konkrétněji ho popíšete, například uvedením oboru nebo tématu, tím lépe.
- Omezte rozsah výstupu. Pokud chcete určitý počet položek nebo konkrétní délku, uveďte to.
- **Upřesněte co i jak**. Nezapomeňte uvést, co chcete a jak to chcete. Například: „Vytvoř webové API v Pythonu s trasami products a customers a rozděl ho do 3 souborů.“
- **Používejte šablony**. Často budete chtít obohatit své prompty o data z vaší společnosti. K tomu použijte šablony. Šablony mohou obsahovat proměnné, které nahradíte skutečnými daty.
- **Pište správně**. LLM vám může poskytnout správnou odpověď, ale pokud budete psát správně, dostanete lepší odpověď.

## Zadání

V kořenovém adresáři repozitáře nainstalujte závislosti pro zadání ve Flasku a referenční řešení.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Spusťte výchozí aplikaci z kořenového adresáře repozitáře.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Zde je kód v Pythonu, který ukazuje, jak vytvořit jednoduché API pomocí Flasku:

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

Pomocí asistenta AI, jako je GitHub Copilot nebo ChatGPT, použijte techniku „self-refine“ a vylepšete kód.

## Řešení

Zkuste vyřešit zadání přidáním vhodných promptů do kódu.

> [!TIP]
> Zformulujte prompt, který model požádá o vylepšení. Je dobré omezit počet požadovaných vylepšení. Můžete také požádat o vylepšení konkrétní oblasti, například architektury, výkonu nebo zabezpečení.

[Řešení](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Po zastavení výchozího serveru spusťte řešení ve stejném prostředí Pythonu.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Ověření znalostí

Proč bych měl používat chain-of-thought prompting? Ukaž mi 1 správnou a 2 nesprávné odpovědi.

1. Naučit LLM, jak řešit problém.
1. B, Naučit LLM hledat chyby v kódu.
1. C, Dát LLM pokyn, aby navrhlo různá řešení.

A: 1, protože chain-of-thought spočívá v tom, že LLM ukážeme, jak řešit problém, a to tak, že mu poskytneme řadu kroků a podobné problémy spolu s postupy jejich řešení.

## 🚀 Výzva

V zadání jste právě použili techniku self-refine. Vezměte libovolný program, který jste vytvořili, a zamyslete se nad tím, jaká vylepšení byste v něm chtěli provést. Potom pomocí techniky self-refine navržené změny aplikujte. Jaký je podle vás výsledek — je lepší, nebo horší?

## Skvělá práce! Pokračujte ve vzdělávání

Po dokončení této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále prohlubujte své znalosti generativní AI!

Přejděte k lekci 6, kde své znalosti prompt engineeringu uplatníme při [vytváření aplikací pro generování textu](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->