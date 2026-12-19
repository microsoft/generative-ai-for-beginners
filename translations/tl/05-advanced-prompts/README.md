# Paggawa ng mga advanced na prompt

[![Paggawa ng mga Advanced na Prompt](../../../translated_images/tl/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Balikan natin ang ilang natutuhan sa nakaraang kabanata:

> Ang _pagdidisenyo ng prompt_ ay ang prosesong ginagamit natin upang **gabayan ang modelo tungo sa mas may-kaugnayang mga sagot** sa pamamagitan ng pagbibigay ng mas kapaki-pakinabang na mga tagubilin o konteksto.

Mayroon ding dalawang hakbang sa pagsulat ng mga prompt: pagbuo ng prompt sa pamamagitan ng pagbibigay ng may-kaugnayang konteksto, at _pag-optimize_, kung paano unti-unting pagbutihin ang prompt.

Sa puntong ito, mayroon na tayong pangunahing pag-unawa sa pagsulat ng mga prompt, pero kailangan pa nating pag-aralan ito nang mas malalim. Sa kabanatang ito, lilipat ka mula sa pagsubok ng iba't ibang prompt tungo sa pag-unawa kung bakit mas mahusay ang isang prompt kaysa sa iba. Matututuhan mo kung paano bumuo ng mga prompt gamit ang ilang pangunahing teknik na magagamit sa anumang LLM.

## Panimula

Tatalakayin natin sa kabanatang ito ang mga sumusunod na paksa:

- Palawakin ang kaalaman mo sa pagdidisenyo ng prompt sa pamamagitan ng paggamit ng iba't ibang teknik sa mga prompt mo.
- I-configure ang mga prompt mo upang mag-iba-iba ang output.

## Mga layunin sa pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- Gumamit ng mga teknik sa pagdidisenyo ng prompt na nagpapahusay sa resulta ng mga prompt mo.
- Gumamit ng mga prompt na nagbubunga ng iba't ibang output o ng tiyak na output.

## Pagdidisenyo ng prompt

Ang pagdidisenyo ng prompt ay proseso ng paggawa ng mga prompt na magbibigay ng ninanais na resulta. Higit pa sa basta pagsulat ng text prompt ang pagdidisenyo ng prompt. Hindi ito isang disiplina ng inhinyeriya; sa halip, isa itong hanay ng mga teknik na magagamit mo upang makuha ang ninanais na resulta.

### Halimbawa ng isang prompt

Tingnan natin ang isang payak na prompt na tulad nito:

> Bumuo ng 10 tanong tungkol sa heograpiya.

Sa prompt na ito, gumagamit ka pala ng iba't ibang teknik sa pagdidisenyo ng prompt.

Himayin natin ito.

- **Konteksto**, tinutukoy mong tungkol ito sa "heograpiya".
- **Paglilimita sa output**, ayaw mo ng mahigit sa 10 tanong.

### Mga limitasyon ng payak na pag-prompt

Maaaring makuha o hindi ang ninanais mong resulta. Mabubuo ang mga tanong mo, pero malawak na paksa ang heograpiya at maaaring hindi mo makuha ang gusto mo dahil sa mga sumusunod na dahilan:

- **Malawak na paksa**, hindi mo alam kung tungkol ba ito sa mga bansa, kabisera, ilog, at iba pa.
- **Format**, paano kung gusto mong nakaayos sa isang partikular na paraan ang mga tanong?

Gaya ng nakikita mo, maraming dapat isaalang-alang kapag gumagawa ng mga prompt.

Sa ngayon, nakakita na tayo ng halimbawa ng payak na prompt, pero higit pa rito ang kayang gawin ng generative AI upang makatulong sa mga tao sa iba't ibang tungkulin at industriya. Suriin natin ang ilang pangunahing teknik.

### Mga teknik sa pag-prompt

Una, kailangan nating maunawaan na ang pag-prompt ay isang _umuusbong na_ katangian ng isang LLM. Ibig sabihin, hindi ito feature na nakapaloob sa modelo; sa halip, natutuklasan natin ito habang ginagamit natin ang modelo.

May ilang pangunahing teknik tayong magagamit sa pag-prompt sa isang LLM. Suriin natin ang mga ito.

- **Zero-shot prompting**, ito ang pinakapayak na anyo ng pag-prompt. Isa itong prompt na humihingi ng sagot mula sa LLM batay lamang sa datos na ginamit sa pagsasanay nito.
- **Few-shot prompting**, ginagabayan ng ganitong uri ng pag-prompt ang LLM sa pamamagitan ng pagbibigay ng isa o higit pang halimbawang magagamit nito sa pagbuo ng sagot.
- **Chain-of-thought**, sinasabi ng ganitong uri ng pag-prompt sa LLM kung paano hatiin ang isang problema sa mga hakbang.
- **Generated knowledge**, upang mapahusay ang sagot sa isang prompt, maaari kang magdagdag ng mga nabuong katotohanan o kaalaman sa prompt mo.
- **Mula sa pinakamadali tungo sa pinakamahirap**, tulad ng chain-of-thought, hinahati ng teknik na ito ang isang problema sa magkakasunod na hakbang at pagkatapos ay ipinagagawa ang mga hakbang na ito ayon sa pagkakasunod-sunod.
- **Self-refine**, sinusuri ng teknik na ito ang output ng LLM at pagkatapos ay hinihiling dito na pagbutihin ito.
- **Maieutic prompting**. Ang layunin dito ay matiyak na tama ang sagot ng LLM, kaya hinihiling mo rito na ipaliwanag ang iba't ibang bahagi ng sagot. Isa itong anyo ng self-refine.

### Zero-shot prompting

Napakasimple ng ganitong uri ng pag-prompt; iisang prompt lamang ang ginagamit dito. Malamang na ito ang teknik na ginagamit mo habang nagsisimula kang matuto tungkol sa mga LLM. Narito ang isang halimbawa:

- Prompt: "Ano ang Algebra?"
- Sagot: "Sangay ng matematika ang Algebra na nag-aaral ng mga simbolong matematikal at mga tuntunin sa pagmamanipula sa mga simbolong ito."

### Few-shot prompting

Tinutulungan ng ganitong uri ng pag-prompt ang modelo sa pamamagitan ng pagbibigay ng ilang halimbawa kasama ng kahilingan. Binubuo ito ng iisang prompt na may karagdagang datos na partikular sa gawain. Narito ang isang halimbawa:

- Prompt: "Sumulat ng tula sa estilo ni Shakespeare. Narito ang ilang halimbawa ng mga soneto ni Shakespeare.:
  Soneto 18: 'Ihahambing ba kita sa isang araw ng tag-init? Mas kaibig-ibig at maamo ka...'
  Soneto 116: 'Huwag nawang maging hadlang sa pagsasama ng mga tapat na puso ang anumang balakid. Hindi tunay na pag-ibig ang pag-ibig na nagbabago kapag may pagbabagong naganap...'
  Soneto 132: 'Mahal ko ang mga mata mo, at sila, na tila nahahabag sa akin, ay nakaaalam na pinahihirapan ng iyong puso ang puso ko sa pamamagitan ng paghamak...'
  Ngayon, sumulat ng soneto tungkol sa kagandahan ng buwan."
- Sagot: "Sa kalangitan, marahang kumikinang ang buwan, at ang pilak nitong liwanag ay banayad na biyaya..."

Nagbibigay ang mga halimbawa sa LLM ng konteksto, format, o estilo ng ninanais na output. Tinutulungan ng mga ito ang modelo na maunawaan ang partikular na gawain at makabuo ng mas tumpak at may-kaugnayang mga sagot.

### Chain-of-thought

Napakakawili-wiling teknik ng chain-of-thought dahil ginagabayan nito ang LLM sa magkakasunod na hakbang. Layunin nitong turuan ang LLM sa paraang mauunawaan nito kung paano gawin ang isang bagay. Isaalang-alang ang sumusunod na halimbawa, na mayroon at walang chain-of-thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

5 ang sagot ng LLM, na mali. Ang tamang sagot ay 1 mansanas, batay sa pagkukuwenta (5 -3 -2 + 1 = 1).

Kung gayon, paano natin tuturuan ang LLM na gawin ito nang tama?

Subukan natin ang chain-of-thought. Kabilang sa paggamit ng chain-of-thought ang:

1. Pagbibigay sa LLM ng katulad na halimbawa.
1. Pagpapakita ng pagkukuwenta at kung paano ito gawin nang tama.
1. Pagbibigay ng orihinal na prompt.

Ganito ito gawin:

- Prompt: "May 7 mansanas si Lisa. Itinapon niya ang 1 mansanas, ibinigay niya kay Bart ang 4 na mansanas, at nagsauli si Bart ng isa:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  May 5 mansanas si Alice. Itinapon niya ang 3 mansanas, ibinigay niya kay Bob ang 2, at nagsauli si Bob ng isa. Ilang mansanas na ang mayroon si Alice?"
  Sagot: 1

Pansinin na mas mahaba nang malaki ang mga prompt na isinusulat natin kapag may kasama itong isa pang halimbawa, pagkukuwenta, at pagkatapos ay ang orihinal na prompt. Sa ganitong paraan, nakukuha natin ang tamang sagot na 1.

Gaya ng nakikita mo, napakamabisang teknik ng chain-of-thought.

### Generated knowledge

Madalas, kapag gumagawa ka ng prompt, gusto mong gumamit ng datos mula sa sarili mong kumpanya. Gusto mong mula sa kumpanya ang isang bahagi ng prompt, at ang isa pang bahagi naman ay ang mismong prompt na kailangan mo.

Halimbawa, ganito ang maaaring hitsura ng prompt mo kung nasa negosyo ka ng insurance:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Makikita sa itaas kung paano binuo ang prompt gamit ang isang template. May ilang variable sa template na tinutukoy ng `{{variable}}`, at papalitan ng mga ito ang mga aktuwal na value mula sa API ng kumpanya.

Narito ang isang halimbawa kung ano ang maaaring hitsura ng prompt matapos palitan ang mga variable ng nilalaman mula sa kumpanya mo:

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

Kapag pinatakbo ang prompt na ito sa isang LLM, magbibigay ito ng ganitong sagot:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Gaya ng nakikita mo, iminumungkahi rin nito ang Life insurance, na hindi dapat nitong gawin. Ipinakikita ng resultang ito na kailangan nating i-optimize ang prompt sa pamamagitan ng paglilinaw kung ano ang pinapayagan nito. Pagkatapos ng ilang _pagsubok at pagkakamali_, nakarating tayo sa sumusunod na prompt:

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

Pansinin na ang pagdaragdag ng _uri_ at _gastos_ at paggamit din sa salitang-susi na _limitahan_ ay nakatutulong sa LLM na maunawaan kung ano ang gusto natin.

Ngayon, ganito na ang sagot na nakukuha natin:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Layunin ng halimbawang ito na ipakita na kahit gumagamit tayo ng payak na teknik gaya ng _generated knowledge_, kailangan pa rin nating i-optimize ang prompt sa karamihan ng mga pagkakataon upang makuha ang ninanais na resulta.

### Mula sa pinakamadali tungo sa pinakamahirap

Layunin ng least-to-most prompting na hatiin ang mas malaking problema sa maliliit na problema. Sa ganitong paraan, natutulungan mong gabayan ang LLM kung paano "lupigin" ang mas malaking problema. Halimbawa, sa data science, maaari mong hilingin sa LLM na hatiin ang problema gaya nito:

> Prompt: Paano isasagawa ang data science sa 5 hakbang?

At ganito ang isasagot ng AI assistant mo:

1. Mangolekta ng datos
1. Linisin ang datos
1. Suriin ang datos
1. Gumawa ng grap ng datos
1. Iharap ang datos

### Self-refine: suriin nang mapanuri ang mga resulta

Hindi mapagkakatiwalaan ang output ng generative AI at mga LLM; kailangan mo itong beripikahin. Kung tutuusin, ipinakikita lamang sa iyo ng LLM kung ano ang pinakamalamang na susunod nitong sasabihin, hindi kung ano ang tama. Kaya magandang ideya na hilingin sa LLM na suriin ang sarili nito. Dito pumapasok ang teknik na self-refine.

Ganito ito gumagana: sundin ang mga sumusunod na hakbang:

1. Magbigay ng paunang prompt na humihiling sa LLM na lutasin ang isang problema
1. Sumasagot ang LLM
1. Suriin ang sagot at hilingin sa AI na pagbutihin ito
1. Muling sumasagot ang LLM, sa pagkakataong ito ay isinasaalang-alang ang pagsusuri at nagmumungkahi ng mga solusyong naisip nito

Maaari mong ulitin ang prosesong ito nang maraming beses hangga't gusto mo.

Narito ang isang halimbawang gumagamit ng teknik na ito:

> Prompt: "Gumawa ng Python Web API na may mga route para sa products at customers"

Sagot ng AI:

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

> Prompt: Magmungkahi ng 3 pagpapahusay para sa code sa itaas

Sagot ng AI:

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

Gaya ng nakikita mo, napahusay ng sagot ng AI sa itaas ang unang iminumungkahing code dahil sa pagsusuri nito sa unang sagot.

### Maieutic prompting

Katulad ng self-refine ang maieutic prompting, pero mas nakatuon ito sa paghiling sa LLM na ipaliwanag ang sarili nito. Layunin nitong mabawasan ang mga hindi pagkakatugma sa output ng LLM upang matiyak na makararating ito sa tamang sagot. Narito ang prosesong susundin:

1. Hilingin sa LLM na sagutin ang isang tanong
1. Para sa bawat bahagi ng sagot, hilingin sa LLM na ipaliwanag ito nang mas malalim.
1. Kung may mga hindi pagkakatugma, huwag isama ang mga bahaging hindi magkakatugma.

Ulitin ang mga hakbang 2 at 3 hanggang masuri mo ang lahat ng bahagi at masiyahan ka sa sagot.

Narito ang isang halimbawang prompt:

> prompt: Paano ako makagagawa ng planong pangkrisis upang mabawasan ang epekto ng isang pandemya sa 5 hakbang?
> Sagot ng LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Natukoy nito ang 5 hakbang, pero matitiyak ba nating tama ang mga ito? Hilingin natin sa LLM na ipaliwanag ang bawat hakbang:

> prompt: Ipaliwanag nang mas detalyado ang unang hakbang. Ano ang mga panganib ng pandemya? Ipaliwanag nang detalyado.

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Sa puntong ito, gusto nating matiyak na tama ang LLM, kaya hinihiling natin dito na ipaliwanag nang mas detalyado ang unang panganib at umaasang hindi ito sasalungat sa sagot sa itaas:

> prompt: Sa isang pandemya, ano ang pinakamalaking panganib at bakit?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Ano ang dalawang pinakamalaking panganib sa isang pandemya?

```text
The two biggest risks are loss of life and loss of business.
```

Sa puntong ito, hindi sumasalungat sa sarili ang LLM at binabanggit nito ang "buhay" at "negosyo" bilang dalawang pinakamalaking panganib. Maaari na tayong magpatuloy sa susunod na hakbang nang may sapat na kumpiyansa. Gayunman, hindi tayo dapat basta-basta magtiwala sa LLM; dapat nating palaging beripikahin ang output.

## Pag-ibahin ang output mo

Hindi tiyak ang mga LLM dahil sa likas na katangian ng mga ito, ibig sabihin, magkakaiba ang mga resultang makukuha mo sa bawat pagpapatakbo ng parehong prompt. Subukan, halimbawa, ang sumusunod na prompt:

> "Bumuo ng code para sa isang Python Web API"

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

Bahagyang naiibang sagot ang mabubuo kapag pinatakbo uli ang parehong prompt:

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

> Problema ba kung nag-iiba-iba ang output?

Depende ito sa gusto mong gawin. Problema ito kung partikular na sagot ang gusto mo. Kung ayos lang sa iyo ang pabago-bagong output gaya ng "Bumuo ng kahit anong 3 tanong tungkol sa heograpiya", hindi ito problema.

### Paggamit ng temperature upang pag-ibahin ang output

Sige, napagpasyahan nating limitahan ang output upang maging mas mahuhulaan, o mas tiyak. Paano natin ito gagawin?

Ang temperature ay value sa pagitan ng 0 at 1. Pinakatiyak ang output sa 0, at pinakamalaki naman ang pagkakaiba-iba nito sa 1. Ang default na value ay 0.7. Tingnan natin ang mangyayari sa dalawang pagpapatakbo ng parehong prompt kapag itinakda ang temperature sa 0.1:

> "Bumuo ng code para sa isang Python Web API"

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

Ganito ang kalalabasan kapag pinatakbo uli ang prompt:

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

Napakaliit lamang ng pagkakaiba ng dalawang output na ito. Subukan naman natin ang kabaligtaran: itakda natin ang temperature sa 0.9:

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

at ang ikalawang pagsubok gamit ang 0.9 bilang value ng temperature:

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

Gaya ng nakikita mo, halos hindi na maaaring maging higit na magkakaiba ang mga resulta.

> Tandaan na may iba pang parameter na maaari mong baguhin upang pag-ibahin ang output, gaya ng top-k, top-p, repetition penalty, length penalty, at diversity penalty, pero hindi saklaw ng kurikulum na ito ang mga ito.

## Mahuhusay na kasanayan

Maraming kasanayan ang maaari mong gamitin upang subukang makuha ang gusto mo. Mahahanap mo ang sarili mong estilo habang mas madalas kang gumagamit ng prompting.

Bukod sa mga teknik na natalakay na natin, may ilang mabubuting kasanayang dapat isaalang-alang kapag nagpo-prompt sa isang LLM.

Narito ang ilang mabubuting kasanayang dapat isaalang-alang:

- **Tukuyin ang konteksto**. Mahalaga ang konteksto; kung mas marami kang matutukoy, gaya ng domain, paksa, at iba pa, mas mabuti.
- Limitahan ang output. Kung gusto mo ng partikular na bilang ng mga item o partikular na haba, tukuyin ito.
- **Tukuyin kapwa kung ano at paano**. Tandaang banggitin kapwa kung ano ang gusto mo at kung paano mo ito gusto, halimbawa, "Gumawa ng Python Web API na may mga route na products at customers, at hatiin ito sa 3 file."
- **Gumamit ng mga template**. Madalas, gugustuhin mong dagdagan ng datos mula sa kumpanya mo ang mga prompt mo. Gumamit ng mga template para gawin ito. Maaaring may mga variable ang mga template na papalitan mo ng aktuwal na datos.
- **Tamang pagbaybay**. Maaaring magbigay sa iyo ang mga LLM ng tamang sagot, pero kung tama ang pagbaybay mo, makakakuha ka ng mas mahusay na sagot.

## Gawain

Mula sa ugat ng repository, i-install ang mga dependency para sa gawain sa Flask at sa reference solution.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Patakbuhin ang starter mula sa ugat ng repository.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Narito ang Python code na nagpapakita kung paano gumawa ng simpleng API gamit ang Flask:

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

Gumamit ng AI assistant gaya ng GitHub Copilot o ChatGPT at ilapat ang teknik na "self-refine" upang pagandahin ang code.

## Solusyon

Subukang lutasin ang gawain sa pamamagitan ng pagdaragdag ng mga angkop na prompt sa code.

> [!TIP]
> Bumuo ng prompt para hilingin dito na pagandahin ang code. Magandang ideya na limitahan ang bilang ng mga pagpapahusay. Maaari mo ring hilinging pagandahin ito sa isang partikular na paraan, halimbawa, sa arkitektura, performance, seguridad, at iba pa.

[Solusyon](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Pagkatapos ihinto ang starter server, patakbuhin ang solution gamit ang parehong Python environment.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Pagsusuri ng kaalaman

Bakit ako gagamit ng chain-of-thought prompting? Magpakita sa akin ng 1 tamang sagot at 2 maling sagot.

1. Para ituro sa LLM kung paano lutasin ang isang problema.
1. B, Para turuan ang LLM na maghanap ng mga error sa code.
1. C, Para utusan ang LLM na bumuo ng iba't ibang solusyon.

A: 1, dahil tungkol ang chain-of-thought sa pagpapakita sa LLM kung paano lutasin ang isang problema sa pamamagitan ng pagbibigay dito ng sunod-sunod na hakbang, pati ng mga kahalintulad na problema at kung paano nilutas ang mga ito.

## 🚀 Hamon

Kakagamit mo lang ng teknik na self-refine sa gawain. Pumili ng anumang program na ginawa mo at pag-isipan kung anong mga pagpapahusay ang gusto mong ilapat dito. Pagkatapos, gamitin ang teknik na self-refine para ilapat ang mga iminungkahing pagbabago. Ano sa palagay mo ang naging resulta—mas mabuti o mas masama?

## Mahusay na ginawa!! Ipagpatuloy ang pagkatuto

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng pagkatuto tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang patuloy na palalimin ang kaalaman mo tungkol sa Generative AI!

Pumunta sa Aralin 6, kung saan ilalapat natin ang kaalaman natin sa Prompt Engineering sa pamamagitan ng [pagbuo ng mga app para sa pagbuo ng teksto](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->