# Kehittyneiden kehotteiden luominen

[![Kehittyneiden kehotteiden luominen](../../../translated_images/fi/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Kerrataan muutamia edellisen luvun oppeja:

> Kehote _suunnittelu_ on prosessi, jossa **ohjaamme mallia antamaan osuvampia vastauksia** tarjoamalla hyödyllisempiä ohjeita tai kontekstia.

Kehotteiden kirjoittamisessa on myös kaksi vaihetta: kehotteen muodostaminen antamalla olennaista kontekstia sekä _optimointi_, eli kehotteen asteittainen parantaminen.

Tässä vaiheessa ymmärrämme kehotteiden kirjoittamisen perusteet, mutta meidän on syvennettävä osaamistamme. Tässä luvussa siirryt erilaisten kehotteiden kokeilusta ymmärtämään, miksi yksi kehote on toista parempi. Opit muodostamaan kehotteita perustekniikoilla, joita voi soveltaa mihin tahansa suureen kielimalliin eli LLM:ään.

## Johdanto

Tässä luvussa käsitellään seuraavia aiheita:

- Syvennä kehotteiden suunnittelun osaamistasi soveltamalla niihin erilaisia tekniikoita.
- Muokkaa kehotteita tuotoksen vaihtelemiseksi.

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Soveltaa kehotteiden suunnittelun tekniikoita, jotka parantavat niiden tuloksia.
- Luoda kehotteita, jotka tuottavat joko vaihtelevia tai deterministisiä tuloksia.

## Kehotteiden suunnittelu

Kehotteiden suunnittelu on prosessi, jossa luodaan halutun tuloksen tuottavia kehotteita. Siihen kuuluu muutakin kuin tekstikehotteen kirjoittaminen. Kehotteiden suunnittelu ei ole varsinainen insinööritiede, vaan pikemminkin joukko tekniikoita, joita voi soveltaa halutun tuloksen saavuttamiseksi.

### Esimerkki kehotteesta

Otetaan esimerkiksi tällainen yksinkertainen kehote:

> Luo 10 maantieteen kysymystä.

Tässä kehotteessa sovellat itse asiassa useita erilaisia kehotetekniikoita.

Tarkastellaan sitä osissa.

- **Konteksti**, määrität aiheeksi maantieteen.
- **Tuotoksen rajaaminen**, haluat enintään 10 kysymystä.

### Yksinkertaisten kehotteiden rajoitukset

Saatat saada haluamasi tuloksen tai sitten et. Kysymykset kyllä luodaan, mutta maantiede on laaja aihe, etkä välttämättä saa haluamaasi tulosta seuraavista syistä:

- **Laaja aihe**, et tiedä, käsittelevätkö kysymykset maita, pääkaupunkeja, jokia vai jotain muuta.
- **Muoto**, entä jos halusit kysymykset tietyssä muodossa?

Kuten näet, kehotteiden luomisessa on paljon huomioitavaa.

Olemme tähän mennessä nähneet yksinkertaisen esimerkin kehotteesta, mutta generatiivinen tekoäly pystyy paljon enempään ja voi auttaa ihmisiä erilaisissa tehtävissä ja eri aloilla. Tutustutaan seuraavaksi muutamiin perustekniikoihin.

### Kehotetekniikat

Ensin on ymmärrettävä, että kehotteiden käyttö on LLM:n _emergentti_ ominaisuus. Se ei siis ole malliin rakennettu ominaisuus, vaan jotain, jonka havaitsemme mallia käyttäessämme.

LLM:lle voi antaa kehotteita muutamilla perustekniikoilla. Tutustutaan niihin.

- **Kehottaminen ilman esimerkkejä (zero-shot)**, tämä on yksinkertaisin kehotustapa. Siinä pyydetään yhdellä kehotteella vastausta LLM:ltä pelkästään sen koulutusdatan perusteella.
- **Kehottaminen muutaman esimerkin avulla (few-shot)**, tässä tavassa LLM:ää ohjataan antamalla yksi tai useampi esimerkki, joihin se voi tukeutua vastausta luodessaan.
- **Ajatusketju (chain-of-thought)**, tässä tavassa LLM:lle kerrotaan, miten ongelma jaetaan vaiheisiin.
- **Luotu tieto (generated knowledge)**, voit parantaa kehotteeseen saatavaa vastausta antamalla kehotteen lisäksi luotuja faktoja tai tietoa.
- **Helpommasta vaikeampaan (least-to-most)**, ajatusketjun tavoin tässä tekniikassa ongelma jaetaan vaiheisiin, jotka sitten pyydetään suorittamaan järjestyksessä.
- **Itsekorjaus (self-refine)**, tässä tekniikassa LLM:n tuotosta arvioidaan kriittisesti ja sitä pyydetään sitten parantamaan vastaustaan.
- **Maieuttinen kehottaminen**. Tässä tavoitteena on varmistaa, että LLM:n vastaus on oikea, pyytämällä sitä selittämään vastauksen eri osia. Tämä on eräs itsekorjauksen muoto.

### Kehottaminen ilman esimerkkejä

Tämä kehotustapa on hyvin yksinkertainen: se koostuu yhdestä kehotteesta. Käytät luultavasti tätä tekniikkaa aloittaessasi LLM:ien käytön opettelun. Tässä on esimerkki:

- Kehote: ”Mitä algebra on?”
- Vastaus: ”Algebra on matematiikan osa-alue, joka tutkii matemaattisia symboleja ja niiden käsittelysääntöjä.”

### Kehottaminen muutaman esimerkin avulla

Tässä kehotustavassa mallia autetaan antamalla pyynnön mukana muutama esimerkki. Se koostuu yhdestä kehotteesta, joka sisältää tehtävään liittyvää lisätietoa. Tässä on esimerkki:

- Kehote: ”Kirjoita runo Shakespearen tyyliin. Tässä on muutamia esimerkkejä Shakespearen soneteista:
  Sonetti 18: ’Sua kesäpäiväänkö mä vertaisin? Oot ihanampi, yhtä lempeä...’
  Sonetti 116: ’En esteitä mä salli liittohon, mi tosi mielten kesken solmitaan. Ei rakkaus oo rakkautta, kun se muuttuu, muutoksen jos kohtaa...’
  Sonetti 132: ’Sun silmiäs mä rakastan, ne säälien, kun tietävät sun sydämes mua halveksien piinaavan,...’
  Kirjoita nyt sonetti kuun kauneudesta.”
- Vastaus: ”Kuu taivaalla niin hiljaa kimmeltää, ja hopeavalo lempeyttänsä luo,...”

Esimerkit antavat LLM:lle kontekstin sekä osoittavat halutun tuotoksen muodon tai tyylin. Ne auttavat mallia ymmärtämään kyseisen tehtävän ja luomaan tarkempia ja osuvampia vastauksia.

### Ajatusketju

Ajatusketju on kiinnostava tekniikka, jossa LLM ohjataan vaiheiden sarjan läpi. Ajatuksena on ohjeistaa LLM:ää niin, että se ymmärtää, miten tehtävä suoritetaan. Tarkastellaan seuraavaa esimerkkiä ajatusketjun kanssa ja ilman sitä:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM vastaa 5, mikä on väärin. Oikea vastaus on 1 omena laskutoimituksen perusteella (5 -3 -2 + 1 = 1).

Miten siis voimme opettaa LLM:n tekemään tämän oikein?

Kokeillaan ajatusketjua. Sen soveltaminen tarkoittaa seuraavaa:

1. Anna LLM:lle vastaava esimerkki.
1. Näytä laskutoimitus ja miten se lasketaan oikein.
1. Anna alkuperäinen kehote.

Näin se tehdään:

- Kehote: ”Lisalla on 7 omenaa. Hän heittää pois yhden omenan ja antaa 4 omenaa Bartille, joka antaa yhden takaisin:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alicella on 5 omenaa. Hän heittää pois 3 omenaa ja antaa 2 Bobille, joka antaa yhden takaisin. Kuinka monta omenaa Alicella on?”
  Vastaus: 1

Huomaa, että kirjoitamme huomattavasti pidemmän kehotteen, jossa on toinen esimerkki, laskutoimitus ja sitten alkuperäinen kehote, ja päädymme oikeaan vastaukseen 1.

Kuten näet, ajatusketju on erittäin tehokas tekniikka.

### Luotu tieto

Usein kehotetta muodostettaessa halutaan käyttää oman yrityksen tietoja. Osa kehotteesta perustuu yrityksen tietoihin ja toinen osa on varsinainen kehote, johon halutaan vastaus.

Esimerkiksi vakuutusalalla kehote voisi näyttää tältä:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Yllä näet, miten kehote muodostetaan mallipohjan avulla. Mallipohjassa on useita muuttujia, jotka on merkitty tunnuksella `{{variable}}`ja jotka korvataan yrityksen API-rajapinnasta saatavilla todellisilla arvoilla.

Tässä on esimerkki siitä, miltä kehote voisi näyttää, kun muuttujat on korvattu yrityksesi tiedoilla:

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

Tämän kehotteen suorittaminen LLM:llä tuottaa seuraavanlaisen vastauksen:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Kuten näet, se ehdottaa myös henkivakuutusta, vaikka sen ei pitäisi. Tulos osoittaa, että kehotetta on optimoitava selventämällä, mitä se saa sallia. Jonkinlaisen _yrityksen ja erehdyksen_, jälkeen päädymme seuraavaan kehotteeseen:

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

Huomaa, miten sanojen _type_ ja _cost_ lisääminen sekä avainsanan _restrict_ käyttö auttavat LLM:ää ymmärtämään, mitä haluamme.

Nyt saamme seuraavan vastauksen:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Tämän esimerkin tarkoitus oli osoittaa, että vaikka käytämme yksinkertaista tekniikkaa kuten _luotua tietoa_, meidän on useimmiten silti optimoitava kehote halutun tuloksen saamiseksi.

### Helpommasta vaikeampaan

Helpommasta vaikeampaan etenevän kehottamisen ajatuksena on jakaa suurempi ongelma osaongelmiin. Näin autat ohjaamaan LLM:ää suuremman ongelman ratkaisemisessa. Hyvä esimerkki voisi olla datatiede, jossa voit pyytää LLM:ää jakamaan ongelman seuraavasti:

> Kehote: Miten datatiedettä tehdään viidessä vaiheessa?

Tekoälyavustajasi vastaa seuraavasti:

1. Kerää data
1. Puhdista data
1. Analysoi data
1. Visualisoi data
1. Esittele data

### Itsekorjaus: arvioi tuloksia kriittisesti

Generatiivisten tekoälyjen ja LLM:ien tuotoksiin ei voi luottaa sellaisinaan. Ne on tarkistettava. LLM esittää vain sen, mikä on todennäköisimmin seuraava asia sanottavaksi, ei sitä, mikä on oikein. Siksi LLM:ää kannattaa pyytää arvioimaan itseään kriittisesti. Tästä pääsemmekin itsekorjaustekniikkaan.

Tekniikka toimii seuraavasti:

1. Pyydä LLM:ää ratkaisemaan ongelma ensimmäisellä kehotteella
1. LLM vastaa
1. Arvioi vastausta kriittisesti ja pyydä tekoälyä parantamaan sitä
1. LLM vastaa uudelleen, tällä kertaa kritiikin huomioiden ja keksimiään ratkaisuja ehdottaen

Voit toistaa tämän prosessin niin monta kertaa kuin haluat.

Tässä on esimerkki tämän tekniikan käytöstä:

> Kehote: ”Luo Python Web API, jossa on reitit products ja customers”

Tekoälyn vastaus:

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

> Kehote: ehdota kolmea parannusta yllä olevaan koodiin

Tekoälyn vastaus:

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

Kuten näet, yllä oleva tekoälyn vastaus parantaa ensin ehdotettua koodia ensimmäisen vastauksen kriittisen arvioinnin ansiosta.

### Maieuttinen kehottaminen

Maieuttinen kehottaminen muistuttaa itsekorjausta, mutta siinä keskitytään enemmän pyytämään LLM:ää selittämään vastauksiaan. Tavoitteena on vähentää LLM:n tuotoksen epäjohdonmukaisuuksia ja siten varmistaa, että se päätyy oikeaan vastaukseen. Työvaiheet ovat seuraavat:

1. Pyydä LLM:ää vastaamaan kysymykseen.
1. Pyydä LLM:ää selittämään jokainen vastauksen osa perusteellisemmin.
1. Jos vastauksessa on epäjohdonmukaisuuksia, hylkää epäjohdonmukaiset osat.

Toista vaiheet 2 ja 3, kunnes olet käynyt kaikki osat läpi ja olet tyytyväinen vastaukseen.

Tässä on esimerkkikehote:

> kehote: Miten voin laatia viisivaiheisen kriisisuunnitelman pandemian vaikutusten lieventämiseksi?
> LLM:n vastaus:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Se on tunnistanut viisi vaihetta, mutta voimmeko päätellä, onko vastaus oikea? Pyydetään LLM:ää selittämään jokainen vaihe:

> kehote: Selitä ensimmäinen vaihe tarkemmin. Mitä riskejä pandemiaan tarkalleen liittyy?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Tässä vaiheessa haluamme varmistaa, että LLM on oikeassa, joten pyydämme sitä selittämään ensimmäisen riskin tarkemmin ja toivomme, että selitys on johdonmukainen yllä olevan vastauksen kanssa:

> kehote: Mikä on pandemian suurin riski ja miksi?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Mitkä ovat pandemian kaksi suurinta riskiä?

```text
The two biggest risks are loss of life and loss of business.
```

Tässä vaiheessa LLM on johdonmukainen ja mainitsee kaksi suurinta riskiä: ihmishenget ja liiketoiminnan. Voimme nyt jatkaa seuraavaan vaiheeseen melko luottavaisin mielin. LLM:ään ei kuitenkaan pidä luottaa sokeasti, vaan sen tuotos on aina tarkistettava.

## Tuotoksen vaihteleminen

LLM:t ovat luonteeltaan epädeterministisiä, eli saat eri tuloksia joka kerta, kun suoritat saman kehotteen. Kokeile esimerkiksi seuraavaa kehotetta:

> ”Luo koodi Python Web API -rajapinnalle”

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

Saman kehotteen suorittaminen uudelleen tuottaa hieman erilaisen vastauksen:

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

> Onko tuotoksen vaihtelu siis ongelma?

Se riippuu siitä, mitä yrität tehdä. Jos haluat tietyn vastauksen, se on ongelma. Jos vaihteleva tuotos sopii sinulle, kuten kehotteessa ”Luo mitkä tahansa kolme maantieteen kysymystä”, se ei ole ongelma.

### Tuotoksen vaihteleminen lämpötilan avulla

Olemme siis päättäneet, että haluamme rajata tuotosta ennakoitavammaksi eli deterministisemmäksi. Miten se tehdään?

Lämpötila on arvo väliltä 0–1. Arvolla 0 tuotos on deterministisimmillään ja arvolla 1 vaihtelevimmillaan. Oletusarvo on 0,7. Katsotaan, mitä tapahtuu, kun sama kehote suoritetaan kahdesti lämpötilan arvolla 0,1:

> ”Luo koodi Python Web API -rajapinnalle”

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

Kehotteen suorittaminen uudelleen antaa tämän tuloksen:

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

Näiden kahden tuotoksen välillä on vain pieni ero. Tehdään tällä kertaa päinvastoin ja asetetaan lämpötilaksi 0,9:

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

ja toinen yritys lämpötilan arvolla 0,9:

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

Kuten näet, tulokset ovat hyvin erilaisia.

> Huomaa, että tuotosta voi vaihdella myös muilla parametreilla, kuten top-k, top-p, repetition penalty, length penalty ja diversity penalty, mutta ne eivät kuulu tämän opetussuunnitelman piiriin.

## Hyvät käytännöt

Voit soveltaa monia käytäntöjä saadaksesi haluamasi tuloksen. Löydät oman tyylisi, kun laadit yhä enemmän kehotteita.

Käsittelemiemme tekniikoiden lisäksi kehotteita laatiessa kannattaa ottaa huomioon muutamia hyviä käytäntöjä.

Tässä on muutamia hyviä käytäntöjä:

- **Määritä konteksti**. Kontekstilla on merkitystä. Mitä tarkemmin määrität esimerkiksi toimialan ja aiheen, sitä parempi.
- Rajaa tulostetta. Jos haluat tietyn määrän kohteita tai tietyn pituisen vastauksen, määritä se.
- **Määritä sekä mitä että miten**. Muista kertoa sekä mitä haluat että miten haluat sen toteutettavan. Esimerkiksi: "Luo Pythonilla verkkorajapinta, jossa on products- ja customers-reitit, ja jaa se kolmeen tiedostoon."
- **Käytä malleja**. Usein haluat rikastaa kehotteitasi yrityksesi tiedoilla. Käytä siihen malleja. Malleissa voi olla muuttujia, jotka korvaat varsinaisilla tiedoilla.
- **Kirjoita oikein**. LLM:t saattavat antaa oikean vastauksen, mutta kirjoittamalla sanat oikein saat paremman vastauksen.

## Tehtävä

Asenna Flask-tehtävän ja malliratkaisun riippuvuudet repositorion juuresta käsin.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Käynnistä aloitusprojekti repositorion juuresta käsin.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Tässä on Python-koodia, joka näyttää, miten Flaskilla rakennetaan yksinkertainen rajapinta:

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

Käytä GitHub Copilotin tai ChatGPT:n kaltaista tekoälyavustajaa ja paranna koodia "self-refine"-tekniikalla.

## Ratkaisu

Yritä ratkaista tehtävä lisäämällä koodiin sopivia kehotteita.

> [!TIP]
> Muotoile kehote, jossa pyydät sitä tekemään parannuksia. Parannusten määrää kannattaa rajata. Voit myös pyytää parannuksia tietyllä tavalla esimerkiksi arkkitehtuuriin, suorituskykyyn tai tietoturvaan.

[Ratkaisu](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Pysäytettyäsi aloituspalvelimen suorita ratkaisu samassa Python-ympäristössä.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Tietotesti

Miksi käyttäisin ketjuajattelukehotteita? Näytä yksi oikea ja kaksi väärää vastausta.

1. Opettaakseni LLM:lle, miten ongelma ratkaistaan.
1. B: Opettaakseni LLM:ää löytämään koodista virheitä.
1. C: Ohjatakseni LLM:ää keksimään erilaisia ratkaisuja.

A: 1, koska ketjuajattelussa näytetään LLM:lle, miten ongelma ratkaistaan, antamalla sille vaiheittainen ratkaisu sekä samankaltaisia ongelmia ja niiden ratkaisuja.

## 🚀 Haaste

Käytit juuri tehtävässä self-refine-tekniikkaa. Valitse jokin rakentamasi ohjelma ja mieti, mitä parannuksia haluaisit tehdä siihen. Käytä sitten self-refine-tekniikkaa ehdottamiesi muutosten toteuttamiseen. Mitä mieltä olet tuloksesta: oliko se parempi vai huonompi?

## Hienoa työtä! Jatka oppimista

Kun olet suorittanut tämän oppitunnin, tutustu [Generatiivisen tekoälyn oppimiskokoelmaan](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja kehitä edelleen generatiiviseen tekoälyyn liittyvää osaamistasi!

Siirry oppituntiin 6, jossa sovellamme kehotesuunnittelun osaamistamme [rakentamalla tekstinluontisovelluksia](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->