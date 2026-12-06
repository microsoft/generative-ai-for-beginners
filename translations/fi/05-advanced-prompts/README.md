# Edistyneiden kehotteiden luominen

[![Edistyneiden kehotteiden luominen](../../../translated_images/fi/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Kerrataan joitakin edellisen luvun oppeja:

> Kehotteiden _suunnittelu_ on prosessi, jossa **ohjaamme mallia kohti osuvampia vastauksia** antamalla hyödyllisempiä ohjeita tai kontekstia.

Kehotteiden kirjoittamisessa on myös kaksi vaihetta: kehotteen muodostaminen antamalla olennaista kontekstia ja _optimointi_ eli kehotteen asteittainen parantaminen.

Tässä vaiheessa ymmärrämme jo perusteet siitä, miten kehotteita kirjoitetaan, mutta meidän on syvennettävä osaamistamme. Tässä luvussa siirryt erilaisten kehotteiden kokeilemisesta siihen, että ymmärrät, miksi jokin kehote on toista parempi. Opit muodostamaan kehotteita joidenkin perustekniikoiden avulla, joita voidaan soveltaa mihin tahansa LLM:ään.

## Johdanto

Tässä luvussa käsittelemme seuraavia aiheita:

- Syvennät kehotteiden suunnittelun osaamistasi soveltamalla kehotteisiisi erilaisia tekniikoita.
- Kehotteiden määrittäminen tulosteen muuntelemiseksi.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

- Soveltaa kehotteiden suunnittelutekniikoita, jotka parantavat kehotteidesi tuloksia.
- Muodostaa kehotteita, joiden tuloste on joko vaihteleva tai deterministinen.

## Kehotteiden suunnittelu

Kehotteiden suunnittelu on prosessi, jossa luodaan halutun tuloksen tuottavia kehotteita. Kehotteiden suunnittelussa on kyse muustakin kuin pelkän tekstikehotteen kirjoittamisesta. Kehotteiden suunnittelu ei ole insinööritieteen ala, vaan pikemminkin joukko tekniikoita, joita voit soveltaa halutun tuloksen saavuttamiseksi.

### Esimerkki kehotteesta

Otetaan esimerkiksi tällainen yksinkertainen kehote:

> Luo 10 maantietoon liittyvää kysymystä.

Tässä kehotteessa sovellat itse asiassa useita erilaisia kehotetekniikoita.

Jaetaan tämä osiin.

- **Konteksti**: määrität, että aiheena on ”maantieto”.
- **Tulosteen rajaaminen**: haluat enintään 10 kysymystä.

### Yksinkertaisten kehotteiden rajoitukset

Saatat saada halutun tuloksen tai sitten et. Kysymykset kyllä luodaan, mutta maantieto on laaja aihe, joten et välttämättä saa sitä, mitä haluat, seuraavista syistä:

- **Laaja aihe**: et tiedä, käsitelläänkö maita, pääkaupunkeja, jokia ja niin edelleen.
- **Muoto**: entä jos haluat kysymykset tietyssä muodossa?

Kuten huomaat, kehotteita luotaessa on otettava huomioon monia asioita.

Olemme tähän mennessä nähneet esimerkin yksinkertaisesta kehotteesta, mutta generatiivinen tekoäly voi auttaa huomattavasti monenlaisissa tehtävissä ja eri toimialoilla. Tutustutaan seuraavaksi joihinkin perustekniikoihin.

### Kehotetekniikat

Ensiksi on ymmärrettävä, että kehottaminen on LLM:n _emergentti_ ominaisuus. Se ei siis ole malliin sisäänrakennettu ominaisuus, vaan jotain, jonka havaitsemme mallia käyttäessämme.

LLM:n kehottamiseen voidaan käyttää joitakin perustekniikoita. Tutustutaan niihin.

- **Nollanäytekehotus**: tämä on kehottamisen yksinkertaisin muoto. Se on yksi kehotus, jossa LLM:ltä pyydetään vastausta pelkästään sen koulutusdatan perusteella.
- **Muutaman esimerkin kehotus**: tällaisessa kehotuksessa LLM:ää ohjataan antamalla sille vähintään yksi esimerkki, jonka avulla se voi muodostaa vastauksensa.
- **Ajatusketju**: tällaisessa kehotuksessa LLM:lle kerrotaan, miten ongelma jaetaan vaiheisiin.
- **Luotu tieto**: kehotteen vastausta voi parantaa lisäämällä kehotteeseen luotuja faktoja tai tietoa.
- **Yksinkertaisimmasta monimutkaisimpaan**: ajatusketjun tavoin tässä tekniikassa ongelma jaetaan useisiin vaiheisiin, jotka pyydetään sitten suorittamaan järjestyksessä.
- **Itsearviointi**: tässä tekniikassa LLM:n tulosta arvioidaan kriittisesti ja sitä pyydetään sitten parantamaan vastaustaan.
- **Maieuttinen kehottaminen**. Tässä tavoitteena on varmistaa, että LLM:n vastaus on oikein, ja pyytää sitä selittämään vastauksen eri osia. Tämä on itsearvioinnin muoto.

### Nollanäytekehotus

Tämä kehottamistapa on hyvin yksinkertainen: se koostuu yhdestä kehotteesta. Käytät luultavasti juuri tätä tekniikkaa, kun alat tutustua LLM:iin. Tässä on esimerkki:

- Kehote: ”Mitä algebra on?”
- Vastaus: ”Algebra on matematiikan osa-alue, jossa tutkitaan matemaattisia symboleja ja niiden käsittelysääntöjä.”

### Muutaman esimerkin kehotus

Tämä kehottamistapa auttaa mallia antamalla sille pyynnön yhteydessä muutaman esimerkin. Se koostuu yhdestä kehotteesta, johon lisätään tehtäväkohtaista tietoa. Tässä on esimerkki:

- Kehote: ”Kirjoita runo Shakespearen tyyliin. Tässä on muutama esimerkki Shakespearen soneteista:
  Sonetti 18: ’Vertaisinko sua kesäpäivään? Oot ihanampi ja lempeämpi...’
  Sonetti 116: ’Älköön tosi mielten liittoon tulko estettä. Rakkaus ei ole rakkautta, jos se muuttuu muutoksen myötä...’
  Sonetti 132: ’Silmiäsi rakastan, ne sääliään osoittaen, tietäen, että sydämesi minua halveksuen piinaa,...’
  Kirjoita nyt sonetti kuun kauneudesta.”
- Vastaus: ”Taivaalla kuu lempeästi loistaa, hopeanhohteellaan suloutta luo,...”

Esimerkit antavat LLM:lle kontekstin ja ohjaavat halutun tulosteen muotoa tai tyyliä. Ne auttavat mallia ymmärtämään tietyn tehtävän ja tuottamaan täsmällisempiä ja osuvampia vastauksia.

### Ajatusketju

Ajatusketju on erittäin mielenkiintoinen tekniikka, sillä siinä LLM ohjataan etenemään useiden vaiheiden kautta. Tarkoituksena on antaa LLM:lle sellaiset ohjeet, että se ymmärtää, miten jokin asia tehdään. Tarkastellaan seuraavaa esimerkkiä ajatusketjun kanssa ja ilman sitä:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM vastaa 5, mikä on väärin. Oikea vastaus on 1 omena laskutoimituksen perusteella (5 -3 -2 + 1 = 1).

Miten voimme siis opettaa LLM:n tekemään tämän oikein?

Kokeillaan ajatusketjua. Ajatusketjun soveltaminen tarkoittaa, että:

1. Annetaan LLM:lle samankaltainen esimerkki.
1. Näytetään laskutoimitus ja kerrotaan, miten se lasketaan oikein.
1. Annetaan alkuperäinen kehote.

Näin se tehdään:

- Kehote: ”Lisalla on 7 omenaa. Hän heittää yhden omenan pois, antaa 4 omenaa Bartille, ja Bart antaa yhden takaisin:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alicella on 5 omenaa. Hän heittää 3 omenaa pois, antaa 2 Bobille, ja Bob antaa yhden takaisin. Kuinka monta omenaa Alicella on?”
  Vastaus: 1

Huomaa, että kirjoitamme huomattavasti pidemmän kehotteen, jossa on toinen esimerkki ja laskutoimitus, ja annamme vasta sen jälkeen alkuperäisen kehotteen. Näin saamme oikean vastauksen 1.

Kuten huomaat, ajatusketju on erittäin tehokas tekniikka.

### Luotu tieto

Usein kehotetta muodostettaessa halutaan käyttää oman yrityksen tietoja. Osa kehotteesta halutaan muodostaa yrityksen tiedoista ja toisen osan pitäisi olla varsinainen kehote, josta ollaan kiinnostuneita.

Esimerkiksi vakuutusalalla kehotteesi voisi näyttää tältä:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Yllä näet, miten kehote muodostetaan mallin avulla. Mallissa on useita muuttujia, jotka merkitään muodossa `{{variable}}` ja korvataan yrityksen API:sta saaduilla todellisilla arvoilla.

Tässä on esimerkki siitä, miltä kehote voisi näyttää, kun muuttujat on korvattu yrityksesi sisällöllä:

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

Kun tämä kehote annetaan LLM:lle, se tuottaa esimerkiksi seuraavanlaisen vastauksen:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Kuten huomaat, se ehdottaa myös henkivakuutusta, vaikka sen ei pitäisi. Tämä tulos osoittaa, että kehotetta on optimoitava ja muutettava selkeämmäksi sen suhteen, mitä se saa ehdottaa. Muutaman _kokeilun ja erehdyksen_ jälkeen päädymme seuraavaan kehotteeseen:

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

Huomaa, että sanojen _tyyppi_ ja _hinta_ lisääminen sekä avainsanan _rajoita_ käyttäminen auttavat LLM:ää ymmärtämään, mitä haluamme.

Nyt saamme seuraavan vastauksen:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Tämän esimerkin tarkoituksena oli osoittaa, että vaikka käytämme perustekniikkaa, kuten _luotua tietoa_, kehotetta on useimmiten silti optimoitava, jotta saavutetaan haluttu tulos.

### Yksinkertaisimmasta monimutkaisimpaan

Yksinkertaisimmasta monimutkaisimpaan etenevän kehottamisen ideana on jakaa suurempi ongelma osaongelmiin. Näin autat ohjaamaan LLM:ää siinä, miten se voi ”valloittaa” suuremman ongelman. Hyvä esimerkki voisi liittyä datatieteeseen: voit pyytää LLM:ää jakamaan ongelman esimerkiksi näin:

> Kehote: Miten datatiedettä tehdään viidessä vaiheessa?

Tekoälyavustajasi voi vastata näin:

1. Kerää dataa
1. Siivoa dataa
1. Analysoi dataa
1. Esitä data kaavioina
1. Esittele data

### Itsearviointi: tulosten kriittinen arviointi

Generatiivisen tekoälyn ja LLM:ien tuottamiin tuloksiin ei voi luottaa sokeasti. Ne täytyy tarkistaa. LLM nimittäin vain esittää todennäköisimmän seuraavan asian, jota voisi sanoa, ei välttämättä oikeaa vastausta. Siksi on hyvä pyytää LLM:ää arvioimaan omaa vastaustaan kriittisesti. Tämä johtaa itsearviointitekniikkaan.

Se toimii seuraavasti:

1. Alkuperäinen kehote, jossa LLM:ää pyydetään ratkaisemaan ongelma
1. LLM vastaa
1. Arvioit vastausta kriittisesti ja pyydät tekoälyä parantamaan sitä
1. LLM vastaa uudelleen, tällä kertaa ottaen huomioon kritiikin ja ehdottaen keksimiään ratkaisuja

Voit toistaa tätä prosessia niin monta kertaa kuin haluat.

Tässä on esimerkki tämän tekniikan käytöstä:

> Kehote: ”Luo Pythonin Web API, jossa on tuotteiden ja asiakkaiden reitit”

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

Kuten huomaat, tekoälyn yllä oleva vastaus parantaa ensimmäistä ehdotettua koodia, koska ensimmäistä vastausta arvioitiin kriittisesti.

### Maieuttinen kehottaminen

Maieuttinen kehottaminen muistuttaa itsearviointia, mutta siinä pyydetään LLM:ää selittämään itseään. Tavoitteena on vähentää ristiriitaisuuksia LLM:n tulosteessa ja varmistaa, että se päätyy oikeaan vastaukseen. Työskentely etenee näin:

1. Pyydä LLM:ää vastaamaan kysymykseen.
1. Pyydä LLM:ää selittämään vastauksen jokaista osaa tarkemmin.
1. Jos osissa on ristiriitaisuuksia, hylkää ristiriitaiset osat.

Toista vaiheet 2 ja 3, kunnes olet käynyt läpi kaikki osat ja olet tyytyväinen vastaukseen.

Tässä on esimerkkikehote:

> kehote: Miten voin luoda viisi vaihetta sisältävän kriisisuunnitelman pandemian vaikutusten lieventämiseksi?
> LLM:n vastaus:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Se tunnisti viisi vaihetta, mutta voimmeko varmistaa, että ne ovat oikein? Pyydetään LLM:ää selittämään jokainen vaihe:

> kehote: Selitä ensimmäinen vaihe tarkemmin. Mitä riskejä pandemiaan liittyy?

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

Tässä vaiheessa LLM:n vastaukset ovat johdonmukaisia, ja se mainitsee ”elämän” ja ”liiketoiminnan” kahtena suurimpana riskinä. Voimme nyt siirtyä seuraavaan vaiheeseen melko luottavaisin mielin. Emme kuitenkaan saa luottaa LLM:ään sokeasti, vaan tulosteet on aina tarkistettava.

## Tulosteen muunteleminen

LLM:t ovat luonteeltaan epädeterministisiä, joten saat erilaisen tuloksen joka kerta, kun suoritat saman kehotteen. Kokeile esimerkiksi seuraavaa kehotetta:

> ”Luo koodia Pythonin Web API:a varten”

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

> Onko tulosteen vaihtelu siis ongelma?

Se riippuu siitä, mitä yrität tehdä. Jos haluat tietynlaisen vastauksen, se on ongelma. Jos sinulle käy, että tuloste vaihtelee, kuten kehotteessa ”Luo mitkä tahansa kolme maantietoon liittyvää kysymystä”, se ei ole ongelma.

### Lämpötilan käyttäminen tulosteen muuntelemiseen

Selvä, olemme siis päättäneet rajata tulosteen ennustettavammaksi eli deterministisemmäksi. Miten teemme sen?

Lämpötila on arvo väliltä 0–1, jossa 0 tarkoittaa suurinta deterministisyyttä ja 1 suurinta vaihtelua. Oletusarvo on 0.7. Katsotaan, mitä tapahtuu, kun sama kehote suoritetaan kahdesti lämpötila-arvolla 0.1:

> ”Luo koodia Pythonin Web API:a varten”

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

Kun suoritat kehotteen uudelleen, saat tämän tuloksen:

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

Näiden kahden tulosteen välillä on vain pieni ero. Tehdään tällä kertaa päinvastoin ja asetetaan lämpötilaksi 0.9:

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

ja toinen yritys lämpötila-arvolla 0.9:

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

Kuten huomaat, tulokset ovat mahdollisimman erilaisia.

> Huomaa, että tulosteen muuntelemiseen voi vaihtaa muitakin parametreja, kuten top-k, top-p, repetition penalty, length penalty ja diversity penalty, mutta ne eivät kuulu tämän oppimateriaalin aihepiiriin.

## Hyvät käytännöt

Voit soveltaa monia käytäntöjä saadaksesi haluamasi tuloksen. Löydät oman tyylisi, kun käytät kehotteita yhä enemmän.

Esittelemiemme tekniikoiden lisäksi on hyviä käytäntöjä, jotka kannattaa ottaa huomioon, kun laadit kehotteita kielimallille.

Tässä on joitakin hyviä käytäntöjä, jotka kannattaa ottaa huomioon:

- **Määrittele konteksti**. Konteksti on tärkeä: mitä tarkemmin määrittelet esimerkiksi toimialan ja aiheen, sitä parempi.
- Rajaa tulostetta. Jos haluat tietyn määrän kohteita tai tietyn pituisen vastauksen, määrittele se.
- **Määrittele sekä mitä että miten**. Muista mainita sekä mitä haluat että miten haluat sen toteutettavan. Esimerkiksi: "Luo Pythonilla verkkosovellusrajapinta, jossa on tuotteiden ja asiakkaiden reitit, ja jaa se kolmeen tiedostoon".
- **Käytä malleja**. Usein haluat rikastaa kehotteitasi yrityksesi tiedoilla. Käytä malleja tähän. Malleissa voi olla muuttujia, jotka korvaat varsinaisilla tiedoilla.
- **Kirjoita oikein**. Kielimallit saattavat antaa sinulle oikean vastauksen, mutta jos kirjoitat oikein, saat paremman vastauksen.

## Tehtävä

Asenna Flask-tehtävän ja malliratkaisun riippuvuudet repositorion juuresta käsin.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Suorita aloitusversio repositorion juuresta käsin.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Tässä on Python-koodia, joka näyttää, miten Flaskilla luodaan yksinkertainen rajapinta:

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

Käytä tekoälyavustajaa, kuten GitHub Copilotia tai ChatGPT:tä, ja sovella koodin parantamiseen "self-refine"-tekniikkaa.

## Ratkaisu

Yritä ratkaista tehtävä lisäämällä koodiin sopivia kehotteita.

> [!TIP]
> Muotoile kehote niin, että pyydät sitä parantamaan koodia. Parannusten määrää kannattaa rajata. Voit myös pyytää parantamaan sitä tietyllä tavalla, esimerkiksi arkkitehtuurin, suorituskyvyn tai tietoturvan osalta.

[Ratkaisu](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Pysäytettyäsi aloituspalvelimen suorita ratkaisu samassa Python-ympäristössä.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Tietotesti

Miksi käyttäisin ajatusketjukehotetta? Näytä minulle 1 oikea vastaus ja 2 väärää vastausta.

1. Opettaakseni kielimallille, miten ongelma ratkaistaan.
1. B, Opettaakseni kielimallin löytämään virheitä koodista.
1. C, Ohjatakseni kielimallia keksimään erilaisia ratkaisuja.

A: 1, koska ajatusketjussa on kyse siitä, että kielimallille näytetään, miten ongelma ratkaistaan antamalla sille useita vaiheita sekä vastaavia ongelmia ja esimerkkejä niiden ratkaisemisesta.

## 🚀 Haaste

Käytit juuri tehtävässä self-refine-tekniikkaa. Valitse jokin rakentamasi ohjelma ja pohdi, mitä parannuksia haluaisit tehdä siihen. Sovella sitten ehdottamiasi muutoksia self-refine-tekniikalla. Mitä mieltä olit tuloksesta: oliko se parempi vai huonompi?

## Hienoa työtä! Jatka oppimistasi

Suoritettuasi tämän oppitunnin tutustu [Generatiivisen tekoälyn oppimiskokoelmaamme](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja jatka generatiivista tekoälyä koskevan osaamisesi kehittämistä!

Siirry oppitunnille 6, jossa sovellamme kehotesuunnittelun osaamistamme [rakentamalla tekstintuotantosovelluksia](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->