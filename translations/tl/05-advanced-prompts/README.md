# Paglikha ng mga Advanced na prompt

[![Paglikha ng mga Advanced na Prompt](../../../translated_images/tl/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Balikan natin ang ilan sa mga natutuhan natin sa nakaraang kabanata:

> Ang _engineering_ ng prompt ay ang proseso kung saan **ginagabayan natin ang modelo tungo sa mga tugong mas may kaugnayan** sa pamamagitan ng pagbibigay ng mas kapaki-pakinabang na mga tagubilin o konteksto.

Mayroon ding dalawang hakbang sa pagsulat ng mga prompt: pagbuo ng prompt sa pamamagitan ng pagbibigay ng kaugnay na konteksto, at _pag-optimize_ nito, o kung paano unti-unting pagandahin ang prompt.

Sa puntong ito, mayroon na tayong batayang pag-unawa kung paano magsulat ng mga prompt, pero kailangan pa nating talaliman ito. Sa kabanatang ito, lilipat ka mula sa pagsubok ng iba't ibang prompt tungo sa pag-unawa kung bakit mas mahusay ang isang prompt kaysa sa iba. Matututuhan mo kung paano bumuo ng mga prompt gamit ang ilang batayang pamamaraan na maaaring ilapat sa anumang LLM.

## Panimula

Tatalakayin natin sa kabanatang ito ang mga sumusunod na paksa:

- Palawakin ang iyong kaalaman sa engineering ng prompt sa pamamagitan ng paglalapat ng iba't ibang pamamaraan sa iyong mga prompt.
- I-configure ang iyong mga prompt upang mag-iba ang output.

## Mga layunin sa pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- Ilapat ang mga pamamaraan sa engineering ng prompt na nagpapahusay sa resulta ng iyong mga prompt.
- Gumawa ng mga prompt na may pabagu-bago o tiyak na resulta.

## Engineering ng prompt

Ang engineering ng prompt ay ang proseso ng paglikha ng mga prompt na magbibigay ng ninanais na resulta. Higit pa sa basta pagsulat ng text prompt ang engineering ng prompt. Hindi ito isang disiplina ng engineering; isa itong hanay ng mga pamamaraan na maaari mong ilapat upang makuha ang ninanais na resulta.

### Halimbawa ng prompt

Tingnan natin ang isang payak na prompt na tulad nito:

> Bumuo ng 10 tanong tungkol sa heograpiya.

Sa prompt na ito, aktuwal kang gumagamit ng iba't ibang pamamaraan sa pagbuo ng prompt.

Himayin natin ito.

- **Konteksto**, tinutukoy mo na dapat itong tungkol sa "heograpiya".
- **Paglilimita sa output**, ayaw mo ng mahigit sa 10 tanong.

### Mga limitasyon ng payak na pag-prompt

Maaari mong makuha o hindi makuha ang ninanais na resulta. Mabubuo ang mga tanong mo, pero malawak na paksa ang heograpiya at maaaring hindi mo makuha ang gusto mo dahil sa mga sumusunod:

- **Malawak na paksa**, hindi mo alam kung tungkol ba ito sa mga bansa, kabisera, ilog, at iba pa.
- **Format**, paano kung gusto mong nakaayos sa isang partikular na paraan ang mga tanong?

Gaya ng nakikita mo, maraming bagay ang dapat isaalang-alang kapag gumagawa ng mga prompt.

Sa ngayon, nakakita na tayo ng halimbawa ng payak na prompt, pero higit pa rito ang kayang gawin ng generative AI upang makatulong sa mga tao sa iba't ibang tungkulin at industriya. Tuklasin naman natin ang ilang batayang pamamaraan.

### Mga pamamaraan sa pag-prompt

Una, kailangan nating maunawaan na ang pag-prompt ay isang _emergent_ na katangian ng isang LLM. Ibig sabihin, hindi ito feature na nakapaloob sa modelo, kundi isang bagay na natutuklasan natin habang ginagamit ang modelo.

May ilang batayang pamamaraan tayong magagamit sa pag-prompt sa isang LLM. Tuklasin natin ang mga ito.

- **Zero-shot prompting**, ito ang pinakapayak na anyo ng pag-prompt. Isa itong prompt na humihingi ng tugon mula sa LLM batay lamang sa datos na ginamit sa pagsasanay dito.
- **Few-shot prompting**, ginagabayan ng ganitong uri ng pag-prompt ang LLM sa pamamagitan ng pagbibigay ng isa o higit pang halimbawang magagamit nito sa pagbuo ng tugon.
- **Chain-of-thought**, sinasabi ng ganitong uri ng pag-prompt sa LLM kung paano hatiin ang isang problema sa mga hakbang.
- **Generated knowledge**, upang mapahusay ang tugon sa isang prompt, maaari kang magdagdag ng mga nalikhang katotohanan o kaalaman sa iyong prompt.
- **Least to most**, tulad ng chain-of-thought, hinahati ng pamamaraang ito ang isang problema sa sunod-sunod na hakbang at pagkatapos ay hinihiling na isagawa ang mga hakbang na ito nang sunuran.
- **Self-refine**, pagpuna sa output ng LLM at pagkatapos ay paghiling dito na pagandahin ito ang ginagawa sa pamamaraang ito.
- **Maieutic prompting**. Tinitiyak mo rito na tama ang sagot ng LLM at hinihiling mo ritong ipaliwanag ang iba't ibang bahagi ng sagot. Isa itong uri ng self-refine.

### Zero-shot prompting

Napakapayak ng ganitong istilo ng pag-prompt; iisa lang itong prompt. Malamang na ito ang pamamaraang ginagamit mo habang nagsisimula kang matuto tungkol sa mga LLM. Narito ang isang halimbawa:

- Prompt: "Ano ang Algebra?"
- Sagot: "Sangay ng matematika ang algebra na nag-aaral sa mga simbolong matematika at sa mga tuntunin sa pagmamanipula sa mga simbolong ito."

### Few-shot prompting

Tinutulungan ng ganitong istilo ng pag-prompt ang modelo sa pamamagitan ng pagbibigay ng ilang halimbawa kasama ng kahilingan. Binubuo ito ng iisang prompt na may karagdagang datos na partikular sa gawain. Narito ang isang halimbawa:

- Prompt: "Sumulat ng tula sa estilo ni Shakespeare. Narito ang ilang halimbawa ng mga soneto ni Shakespeare.:
  Soneto 18: 'Ihahambing ba kita sa araw ng tag-init? Higit kang marikit at banayad...'
  Soneto 116: 'Huwag sanang humadlang sa pagsasama ng dalawang tapat na puso. Hindi pag-ibig ang pag-ibig na nagbabago kapag may nagbago...'
  Soneto 132: 'Mahal ko ang iyong mga mata, at sila, na tila naaawa sa akin, ay alam na ang puso mo'y nagpapahirap sa akin sa pamamagitan ng paghamak,...'
  Ngayon, sumulat ng soneto tungkol sa kagandahan ng buwan."
- Sagot: "Sa kalangitan, marahang kumikinang ang buwan, sa pilak na liwanag na banayad na nagliliwanag,..."

Nagbibigay ang mga halimbawa sa LLM ng konteksto, format, o estilo ng ninanais na output. Tinutulungan ng mga ito ang modelo na maunawaan ang partikular na gawain at makabuo ng mga tugong mas tumpak at may kaugnayan.

### Chain-of-thought

Napakainteresanteng pamamaraan ang chain-of-thought dahil ginagabayan nito ang LLM sa sunod-sunod na mga hakbang. Layunin nitong turuan ang LLM sa paraang mauunawaan nito kung paano gumawa ng isang bagay. Isaalang-alang ang sumusunod na halimbawa, mayroon man o walang chain-of-thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

Sumagot ang LLM ng 5, na mali. Ang tamang sagot ay 1 mansanas, batay sa kalkulasyong ito (5 -3 -2 + 1 = 1).

Kung gayon, paano natin maituturo sa LLM na gawin ito nang tama?

Subukan natin ang chain-of-thought. Kabilang sa paglalapat ng chain-of-thought ang:

1. Pagbibigay sa LLM ng katulad na halimbawa.
1. Pagpapakita ng kalkulasyon at kung paano ito wastong kalkulahin.
1. Pagbibigay ng orihinal na prompt.

Ganito ito:

- Prompt: "May 7 mansanas si Lisa, itinapon niya ang 1 mansanas, ibinigay niya kay Bart ang 4 na mansanas at may ibinalik si Bart na isa:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  May 5 mansanas si Alice, itinapon niya ang 3 mansanas, ibinigay niya kay Bob ang 2 at may ibinalik si Bob na isa. Ilang mansanas ang mayroon si Alice?"
  Sagot: 1

Pansinin na mas mahaba nang husto ang prompt dahil nagdagdag tayo ng isa pang halimbawa, isang kalkulasyon, at pagkatapos ay ang orihinal na prompt; nakuha natin ang tamang sagot na 1.

Gaya ng nakikita mo, napakamakapangyarihang pamamaraan ang chain-of-thought.

### Generated knowledge

Madalas, kapag gusto mong bumuo ng prompt, nais mong gamitin ang sarili mong datos ng kompanya. Gusto mong mula sa kompanya ang isang bahagi ng prompt, at ang isa pang bahagi ay ang mismong prompt na interesado ka.

Halimbawa, ganito ang maaaring maging prompt mo kung nasa negosyo ka ng insurance:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Makikita mo sa itaas kung paano binubuo ang prompt gamit ang isang template. May ilang variable sa template, na tinutukoy ng `{{variable}}`, na papalitan ng mga aktuwal na value mula sa API ng kompanya.

Narito ang halimbawa kung ano ang maaaring hitsura ng prompt kapag napalitan na ang mga variable ng nilalaman mula sa kompanya mo:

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

Magbibigay ng ganitong tugon ang pagpapatakbo ng prompt na ito sa isang LLM:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Gaya ng nakikita mo, iminumungkahi rin nito ang Life insurance, na hindi naman dapat. Ipinapakita ng resultang ito na kailangan nating i-optimize ang prompt at baguhin ito upang mas malinaw na tukuyin kung ano ang pinahihintulutan nito. Pagkatapos ng ilang _pagsubok at pagkakamali_, nabuo natin ang sumusunod na prompt:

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

Pansinin na nakatutulong sa LLM na maunawaan ang gusto natin ang pagdaragdag ng _type_ at _cost_, at paggamit din ng keyword na _restrict_.

Ngayon, ganito na ang makukuha nating tugon:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Layunin ng halimbawang ito na ipakita na kahit gumagamit tayo ng batayang pamamaraan gaya ng _generated knowledge_, kailangan pa rin nating i-optimize ang prompt sa karamihan ng pagkakataon upang makuha ang ninanais na resulta.

### Least-to-most

Ang ideya sa Least-to-most prompting ay hatiin ang mas malaking problema sa maliliit na problema. Sa ganitong paraan, nagagabayan mo ang LLM kung paano "lutasin" ang mas malaking problema. Maaaring maging magandang halimbawa rito ang data science: maaari mong hilingin sa LLM na hatiin ang problema nang ganito:

> Prompt: Paano isagawa ang data science sa 5 hakbang?

Ganito ang maaaring maging sagot ng iyong AI assistant:

1. Mangolekta ng datos
1. Linisin ang datos
1. Suriin ang datos
1. I-plot ang datos
1. Ilahad ang datos

### Self-refine, punahin ang mga resulta

Hindi mo mapagkakatiwalaan ang output ng generative AI at mga LLM. Kailangan mo itong beripikahin. Tutal, inilalahad lang sa iyo ng LLM kung ano ang susunod na malamang na sabihin, hindi kung ano ang tama. Kaya magandang ideya na hilingin sa LLM na punahin ang sarili nito. Dito pumapasok ang pamamaraang self-refine.

Ganito ang proseso; sundin ang mga hakbang na ito:

1. Paunang prompt na humihiling sa LLM na lutasin ang isang problema
1. Sasagot ang LLM
1. Pumuna sa sagot at hilingin sa AI na pagandahin ito
1. Muling sasagot ang LLM, at isasaalang-alang nito sa pagkakataong ito ang puna at magmumungkahi ng mga solusyong naisip nito

Maaari mong ulitin ang prosesong ito nang ilang beses hangga't gusto mo.

Narito ang isang halimbawa ng paggamit sa pamamaraang ito:

> Prompt: "Gumawa ng Python Web API na may mga rutang products at customers"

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

> Prompt: magmungkahi ng 3 pagpapahusay sa code sa itaas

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

Gaya ng nakikita mo, napahusay ng tugon ng AI sa itaas ang unang iminungkahing code dahil sa pagpuna sa unang sagot.

### Maieutic prompting

Katulad ng self-refine ang maieutic prompting, pero mas nakatuon ito sa paghiling sa LLM na ipaliwanag ang sarili nito. Layunin nitong bawasan ang mga hindi pagkakatugma sa output ng LLM upang matiyak na makakarating ito sa tamang sagot. Ganito ang prosesong susundin:

1. Hilingin sa LLM na sagutin ang isang tanong
1. Para sa bawat bahagi ng sagot, hilingin sa LLM na ipaliwanag ito nang mas detalyado.
1. Kung may mga hindi pagkakatugma, alisin ang mga bahaging hindi magkakatugma.

Ulitin ang 2 at 3 hanggang masuri mo ang lahat ng bahagi at masiyahan ka sa sagot.

Narito ang isang halimbawang prompt:

> prompt: Paano ako makakagawa ng planong pangkrisis upang mabawasan ang epekto ng isang pandemya sa 5 hakbang?
> Sagot ng LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Natukoy nito ang 5 hakbang, pero matitiyak ba nating tama ang mga ito? Hilingin natin sa LLM na ipaliwanag ang bawat hakbang:

> prompt: Ipaliwanag nang mas detalyado ang unang hakbang. Ano ang mga panganib na kaugnay ng isang pandemya?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Sa puntong ito, gusto nating matiyak na tama ang LLM, kaya hinihiling natin dito na ipaliwanag nang mas detalyado ang unang panganib at umaasang tugma ito sa sagot sa itaas:

> prompt: Sa isang Pandemya, alin ang pinakamalaking panganib at bakit?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Ano ang dalawang pinakamalaking panganib sa isang pandemya?

```text
The two biggest risks are loss of life and loss of business.
```

Sa puntong ito, magkakatugma ang mga sagot ng LLM at tinutukoy nito ang "buhay" at "negosyo" bilang dalawang pinakamalaking panganib. Maaari na tayong magpatuloy sa susunod na hakbang nang may sapat na kumpiyansa. Gayunpaman, hindi natin dapat basta-bastang pagkatiwalaan ang LLM; dapat nating palaging beripikahin ang output.

## Pag-iba-ibahin ang output mo

Hindi deterministiko ang mga LLM, kaya magkakaiba ang makukuha mong resulta sa bawat pagpapatakbo mo ng iisang prompt. Halimbawa, subukan ang sumusunod na prompt:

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

Bahagyang naiibang tugon ang mabubuo kung patatakbuhin muli ang parehong prompt:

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

> Problema ba kung pabagu-bago ang output?

Depende ito sa sinusubukan mong gawin. Kung gusto mo ng partikular na tugon, problema ito. Kung ayos lang sa iyo ang pabagu-bagong output gaya ng "Bumuo ng anumang 3 tanong tungkol sa heograpiya", hindi ito problema.

### Paggamit ng temperature upang pag-iba-ibahin ang output

Sige, napagpasyahan na nating limitahan ang output upang maging mas mahuhulaan, o mas deterministiko. Paano natin ito gagawin?

Halaga sa pagitan ng 0 at 1 ang temperature, kung saan pinakadeterministiko ang 0 at pinakapabagu-bago naman ang 1. 0.7 ang default na halaga. Tingnan natin ang mangyayari sa dalawang pagpapatakbo ng parehong prompt kapag itinakda ang temperature sa 0.1:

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

Ganito ang magiging resulta kapag pinatakbo muli ang prompt:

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

Napakaliit lang ng pagkakaiba ng dalawang output na ito. Gawin naman natin ang kabaligtaran sa pagkakataong ito: itakda natin ang temperature sa 0.9:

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

at ang pangalawang pagsubok na may halagang 0.9 para sa temperature:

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

Gaya ng nakikita mo, halos wala nang mas pabagu-bago pa sa mga resultang ito.

> Tandaan na may iba pang parameter kang maaaring baguhin upang pag-iba-ibahin ang output, gaya ng top-k, top-p, repetition penalty, length penalty at diversity penalty, pero hindi saklaw ng kurikulum na ito ang mga ito.

## Mabubuting gawain

Maraming kasanayan ang maaari mong gamitin upang subukang makuha ang gusto mo. Mahahanap mo ang sarili mong estilo habang mas madalas kang gumagamit ng prompting.

Bukod sa mga teknik na natalakay na natin, may ilang mabubuting kasanayang dapat isaalang-alang kapag nagpo-prompt sa isang LLM.

Narito ang ilang mabubuting kasanayang dapat isaalang-alang:

- **Tukuyin ang konteksto**. Mahalaga ang konteksto; mas mainam kung mas marami kang matutukoy gaya ng domain, paksa, atbp.
- Limitahan ang output. Kung gusto mo ng partikular na bilang ng mga item o haba, tukuyin ito.
- **Tukuyin kapwa kung ano at paano**. Tandaan na banggitin kapwa kung ano ang gusto mo at kung paano mo ito gusto; halimbawa, "Gumawa ng Python Web API na may mga route para sa mga produkto at customer, at hatiin ito sa 3 file".
- **Gumamit ng mga template**. Kadalasan, gugustuhin mong dagdagan ang mga prompt mo ng datos mula sa kumpanya mo. Gumamit ng mga template para gawin ito. Maaaring magkaroon ng mga variable ang mga template na papalitan mo ng aktuwal na datos.
- **Baybayin nang wasto**. Maaaring magbigay sa iyo ng tamang sagot ang mga LLM, pero kung wasto ang baybay mo, makakakuha ka ng mas mahusay na sagot.

## Takdang-Aralin

Mula sa ugat ng repository, i-install ang mga dependency para sa takdang-aralin sa Flask at sa reference solution.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Patakbuhin ang starter mula sa ugat ng repository.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Narito ang code sa Python na nagpapakita kung paano bumuo ng simpleng API gamit ang Flask:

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

Subukang lutasin ang takdang-aralin sa pamamagitan ng pagdaragdag ng mga angkop na prompt sa code.

> [!TIP]
> Bumuo ng prompt na humihiling dito na pagandahin ang code; magandang ideya na limitahan ang bilang ng mga pagpapahusay. Maaari mo ring hilinging pagandahin ito sa isang partikular na paraan, halimbawa sa arkitektura, performance, seguridad, atbp.

[Solusyon](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Pagkatapos ihinto ang starter server, patakbuhin ang solusyon gamit ang parehong kapaligiran ng Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Pagsusuri ng kaalaman

Bakit ako gagamit ng chain-of-thought prompting? Ipakita sa akin ang 1 tamang sagot at 2 maling sagot.

1. Para turuan ang LLM kung paano lumutas ng problema.
1. B, Para turuan ang LLM na maghanap ng mga error sa code.
1. C, Para utusan ang LLM na bumuo ng iba't ibang solusyon.

A: 1, dahil tungkol ang chain-of-thought sa pagpapakita sa LLM kung paano lumutas ng problema sa pamamagitan ng pagbibigay rito ng sunod-sunod na hakbang, pati ng mga katulad na problema at kung paano nilutas ang mga ito.

## 🚀 Hamon

Ginamit mo lang ang teknik na self-refine sa takdang-aralin. Pumili ng anumang programang binuo mo at pag-isipan kung anong mga pagpapahusay ang gusto mong ilapat dito. Ngayon, gamitin ang teknik na self-refine para ilapat ang mga iminungkahing pagbabago. Ano sa palagay mo ang kinalabasan—mas maganda ba o mas masama?

## Mahusay! Ipagpatuloy ang Pag-aaral

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksyon ng Pag-aaral ng Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang patuloy na palalimin ang kaalaman mo sa Generative AI!

Tumungo sa Aralin 6 kung saan ilalapat natin ang kaalaman natin sa Prompt Engineering sa pamamagitan ng [pagbuo ng mga app para sa pagbuo ng teksto](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->