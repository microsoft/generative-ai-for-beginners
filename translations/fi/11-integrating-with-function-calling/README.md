# Integrointi funktiokutsujen avulla

[![Integrointi funktiokutsujen avulla](../../../translated_images/fi/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Olet oppinut jo melko paljon edellisillä oppitunneilla. Voimme kuitenkin parantaa toimintaamme entisestään. Voimme esimerkiksi pyrkiä saamaan vastaukset yhdenmukaisemmassa muodossa, jotta niitä olisi helpompi käsitellä myöhemmin. Voimme myös haluta lisätä sovellukseemme tietoja muista lähteistä.

Tässä luvussa käsitellään edellä mainittuja ongelmia.

## Johdanto

Tällä oppitunnilla käsitellään seuraavia aiheita:

- Selitä, mitä funktiokutsut ovat ja mihin niitä käytetään.
- Funktiokutsun luominen Azure OpenAIlla.
- Funktiokutsun integrointi sovellukseen.

## Oppimistavoitteet

Tämän oppitunnin lopuksi osaat:

- Selittää funktiokutsujen käytön tarkoituksen.
- Määrittää funktiokutsun Azure OpenAI -palvelun avulla.
- Suunnitella tehokkaita funktiokutsuja sovelluksesi käyttötarkoitukseen.

## Tilanne: chatbotin parantaminen funktioiden avulla

Tällä oppitunnilla haluamme rakentaa koulutusalan startup-yrityksellemme ominaisuuden, jonka avulla käyttäjät voivat etsiä teknisiä kursseja chatbotin avulla. Suosittelemme kursseja, jotka sopivat käyttäjän taitotasoon, nykyiseen rooliin ja kiinnostuksen kohteena olevaan teknologiaan.

Tämän tilanteen ratkaisemiseen käytämme seuraavien yhdistelmää:

- `Azure OpenAI` käyttäjän keskustelukokemuksen luomiseen.
- `Microsoft Learn Catalog API` käyttäjien auttamiseen kurssien löytämisessä käyttäjän pyynnön perusteella.
- `Function Calling` käyttäjän kyselyn välittämiseen funktiolle API-pyynnön tekemistä varten.

Aloitetaan tarkastelemalla, miksi funktiokutsuja ylipäätään kannattaa käyttää:

## Miksi funktiokutsuja käytetään

Ennen funktiokutsuja LLM:n vastaukset olivat jäsentämättömiä ja epäyhtenäisiä. Kehittäjien oli kirjoitettava monimutkaista validointikoodia varmistaakseen, että he pystyivät käsittelemään vastausten kaikki muunnelmat. Käyttäjät eivät voineet saada vastauksia esimerkiksi kysymykseen ”Millainen sää Tukholmassa on tällä hetkellä?”. Tämä johtui siitä, että mallien tiedot rajoittuivat niiden koulutuksessa käytettyyn aineistoon.

Funktiokutsut ovat Azure OpenAI -palvelun ominaisuus, jolla voidaan ratkaista seuraavat rajoitukset:

- **Yhdenmukainen vastausmuoto**. Jos pystymme hallitsemaan vastausmuotoa paremmin, vastauksen integrointi myöhemmin muihin järjestelmiin on helpompaa.
- **Ulkoiset tiedot**. Mahdollisuus käyttää keskustelussa sovelluksen muiden lähteiden tietoja.

## Ongelman havainnollistaminen esimerkin avulla

> Suosittelemme käyttämään [mukana toimitettua muistikirjaa](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) jos haluat suorittaa alla olevan esimerkin. Voit myös vain seurata mukana, kun havainnollistamme ongelmaa, jonka ratkaisemisessa funktiot voivat auttaa.

Tarkastellaan esimerkkiä, joka havainnollistaa vastausmuotoon liittyvää ongelmaa:

Oletetaan, että haluamme luoda opiskelijatietokannan, jotta voimme ehdottaa heille sopivia kursseja. Alla on kaksi kuvausta opiskelijoista, joiden sisältämät tiedot ovat hyvin samankaltaisia.

1. Muodosta yhteys Azure OpenAI -resurssiimme:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   Alla on Python-koodia Azure OpenAI -yhteyden määrittämiseen. Koska käytämme v1-päätepistettä, meidän tarvitsee määrittää vain `api_key` ja `base_url` (ei `api_version` vaadita).

1. Kahden opiskelijakuvauksen luominen muuttujien avulla `student_1_description` ja `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Haluamme lähettää yllä olevat opiskelijakuvaukset LLM:lle tietojen jäsentämistä varten. Näitä tietoja voidaan myöhemmin käyttää sovelluksessamme, lähettää API:lle tai tallentaa tietokantaan.

1. Luodaan kaksi samanlaista kehotetta, joissa ohjeistamme LLM:ää siitä, mistä tiedoista olemme kiinnostuneita:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   Yllä olevat kehotteet ohjeistavat LLM:ää poimimaan tietoja ja palauttamaan vastauksen JSON-muodossa.

1. Kun kehotteet ja yhteys Azure OpenAIhin on määritetty, lähetämme kehotteet LLM:lle käyttämällä `client.responses.create`. Tallennamme kehotteen muuttujaan `input` ja määritämme rooliksi `user`. Näin jäljitellään tilannetta, jossa käyttäjä kirjoittaa viestin chatbotille.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

Nyt voimme lähettää molemmat pyynnöt LLM:lle ja tarkastella saamaamme vastausta hakemalla sen näin `openai_response1.output_text`.

1. Lopuksi voimme muuntaa vastauksen JSON-muotoon kutsumalla `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Vastaus 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Vastaus 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Vaikka kehotteet ovat samat ja kuvaukset samankaltaisia, huomaamme, että `Grades` ominaisuuden arvot on muotoiltu eri tavoin, sillä saatamme saada esimerkiksi muodon `3.7` tai `3.7 GPA` .

   Tämä johtuu siitä, että LLM ottaa syötteenä kirjoitetun kehotteen jäsentämätöntä dataa ja palauttaa myös jäsentämätöntä dataa. Tarvitsemme jäsennellyn muodon, jotta tiedämme, mitä odottaa tallentaessamme tai käyttäessämme näitä tietoja

Miten siis ratkaistaan muotoiluun liittyvä ongelma? Funktiokutsujen avulla voimme varmistaa, että saamme takaisin jäsenneltyä dataa. Funktiokutsuja käytettäessä LLM ei varsinaisesti kutsu tai suorita funktioita. Sen sijaan luomme rakenteen, jota LLM noudattaa vastauksissaan. Käytämme sitten näitä jäsenneltyjä vastauksia sen määrittämiseen, mitä funktiota sovelluksissamme suoritetaan.

![funktion kulku](../../../translated_images/fi/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Voimme sitten ottaa funktion palauttaman tuloksen ja lähettää sen takaisin LLM:lle. LLM vastaa sen jälkeen luonnollisella kielellä käyttäjän kysymykseen.

## Funktiokutsujen käyttötapaukset

Funktiokutsuista voi olla hyötyä sovelluksessasi monissa eri käyttötapauksissa, kuten seuraavissa:

- **Ulkoisten työkalujen kutsuminen**. Chatbotit vastaavat erinomaisesti käyttäjien kysymyksiin. Funktiokutsujen avulla chatbotit voivat suorittaa tiettyjä tehtäviä käyttäjien viestien perusteella. Opiskelija voi esimerkiksi pyytää chatbotia: ”Lähetä opettajalleni sähköposti, jossa sanon tarvitsevani lisää apua tässä aiheessa.” Tämä voi käynnistää funktion kutsun, joka `send_email(to: string, body: string)`

- **API- tai tietokantakyselyjen luominen**. Käyttäjät voivat etsiä tietoja luonnollisella kielellä, joka muunnetaan muotoilluksi kyselyksi tai API-pyynnöksi. Opettaja voi esimerkiksi kysyä: ”Ketkä opiskelijoista tekivät viimeisimmän tehtävän?”, jolloin voidaan kutsua funktiota nimeltä `get_completed(student_name: string, assignment: int, current_status: string)`

- **Jäsennellyn datan luominen**. Käyttäjät voivat antaa tekstilohkon tai CSV-tiedoston ja pyytää LLM:ää poimimaan siitä tärkeät tiedot. Opiskelija voi esimerkiksi luoda tekoälyn avulla muistikortteja Wikipedian rauhansopimuksia käsittelevästä artikkelista. Tämä voidaan tehdä funktiolla nimeltä `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Ensimmäisen funktiokutsun luominen

Funktiokutsun luomiseen kuuluu kolme päävaihetta:

1. **Kutsutaan** Responses API:a toimintojen luettelon kanssa (työkaluja) ja käyttäjäviestiä.
2. **Luetaan** mallin vastausta toiminnon suorittamiseksi eli funktion tai API-kutsun tekemiseksi.
3. **Tehdään** toinen kutsu Responses API:in funktion vastauksen kanssa, jotta näitä tietoja voidaan käyttää käyttäjälle annettavan vastauksen luomiseen.

![LLM:n kulku](../../../translated_images/fi/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Vaihe 1 – viestien luominen

Ensimmäinen vaihe on käyttäjäviestin luominen. Voit määrittää sen dynaamisesti tekstisyötteen arvon perusteella tai asettaa tähän arvon itse. Jos käytät Responses API:a ensimmäistä kertaa, meidän on määritettävä `role` ja viestin `content` viestin

Rooli `role` voi olla joko `system` (sääntöjen luominen), `assistant` (mallille) tai `user` (loppukäyttäjä). Funktiokutsuja varten määritämme rooliksi `user` ja esimerkiksi kysymyksen.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Eri roolien määrittäminen selventää LLM:lle, sanooko jotain järjestelmä vai käyttäjä. Näin muodostuu keskusteluhistoria, johon LLM voi perustaa toimintansa.

### Vaihe 2 – funktioiden luominen

Seuraavaksi määritämme funktion ja sen parametrit. Käytämme tässä vain yhtä funktiota, jonka nimi on `search_courses` mutta voit luoda useita funktioita.

> **Tärkeää** : Funktiot sisältyvät LLM:n järjestelmäviestiin, ja ne kuluttavat käytettävissäsi olevia tokeneita.

Alla luomme funktiot alkiotaulukkona. Kukin alkio on työkalu Responses API:n litteässä muodossa, ja sen ominaisuuksia ovat `type`, `name`, `description` ja `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

Kuvaillaan kukin funktioinstanssi tarkemmin alla:

- `name` - Kutsuttavan funktion nimi.
- `description` - Kuvaus funktion toiminnasta. Tässä on tärkeää olla täsmällinen ja selkeä.
- `parameters` - Luettelo arvoista ja niiden muodoista, jotka haluat mallin tuottavan vastauksessaan. Parametritaulukko koostuu alkioista, joilla on seuraavat ominaisuudet:
  1.  `type` - Ominaisuuksien tietotyyppi.
  1.  `properties` - Luettelo tarkoista arvoista, joita malli käyttää vastauksessaan
      1. `name` - Avain on sen ominaisuuden nimi, jota malli käyttää muotoillussa vastauksessaan, esimerkiksi `product`.
      1. `type` - Tämän ominaisuuden tietotyyppi, esimerkiksi `string`.
      1. `description` - Kuvaus kyseisestä ominaisuudesta.

Lisäksi käytettävissä on valinnainen ominaisuus `required` - pakollinen ominaisuus, jotta funktiokutsu voidaan suorittaa loppuun.

### Vaihe 3 – funktiokutsun tekeminen

Kun funktio on määritetty, meidän on lisättävä se Responses API -kutsuun. Teemme tämän lisäämällä `tools` pyyntöön. Tässä tapauksessa `tools=functions`.

Voimme myös asettaa `tool_choice` arvoksi `auto`. Näin annamme LLM:n päättää käyttäjäviestin perusteella, mitä funktiota kutsutaan, sen sijaan että valitsisimme sen itse.

Alla olevassa koodissa kutsumme `client.responses.create`, ja huomaa, miten asetamme `tools=functions` ja `tool_choice="auto"` Näin LLM voi itse valita, milloin se kutsuu sille tarjoamiamme funktioita:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Palautettu vastaus sisältää nyt `function_call` -alkion kohteessa `response.output` esimerkiksi näin:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Tässä näemme, miten funktio `search_courses` kutsuttiin ja millä argumenteilla, jotka on lueteltu JSON-vastauksen `arguments` ominaisuudessa.

LLM pystyi päättelemään, mitkä tiedot sopivat funktion argumentteihin, poimimalla ne sille `input` Responses API -kutsussa annetun parametrin arvosta. Alla on muistutuksena `messages` arvo:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kuten näet, `student`, `Azure` ja `beginner` poimittiin kohteesta `messages` ja asetettiin funktion syötteeksi. Funktioiden käyttäminen tällä tavalla on hyvä tapa poimia tietoja kehotteesta, mutta samalla se tarjoaa LLM:lle rakenteen ja uudelleenkäytettävää toiminnallisuutta.

Seuraavaksi tarkastelemme, miten voimme käyttää tätä sovelluksessamme.

## Funktiokutsujen integrointi sovellukseen

Kun olemme testanneet LLM:n muotoillun vastauksen, voimme integroida sen sovellukseen.

### Kulun hallinta

Integroidaan tämä sovellukseemme seuraavien vaiheiden avulla:

1. Tehdään ensin kutsu OpenAI-palveluihin ja poimitaan funktiokutsuosiot vastauksesta `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Määrittelemme nyt funktion, joka kutsuu Microsoft Learn -API:a saadakseen luettelon kursseista:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   Huomaa, että luomme nyt varsinaisen Python-funktion, joka vastaa muuttujassa `functions` esiteltyjä funktionimiä. Teemme myös oikeita ulkoisia API-kutsuja tarvitsemiemme tietojen hakemiseksi. Tässä tapauksessa etsimme koulutusmoduuleja Microsoft Learn -API:n avulla.

Okei, loimme `functions` muuttujat ja niitä vastaavan Python-funktion. Miten kerromme LLM:lle, miten nämä yhdistetään, jotta Python-funktiomme kutsutaan?

1. Selvittääksemme, tarvitseeko meidän kutsua Python-funktiota, meidän on tarkasteltava LLM:n vastausta ja tarkistettava, sisältääkö se `function_call` -alkion, ja kutsuttava siinä osoitettua funktiota. Alla näet, miten mainittu tarkistus tehdään:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   Näiden kolmen rivin avulla poimimme funktion nimen ja argumentit sekä teemme kutsun:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Alla on ohjelmamme suorituksen tuloste:

   **Tuloste**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. Lähetämme nyt päivitetyn viestin, `messages` LLM:lle, jotta saamme luonnollisen kielen vastauksen API:n JSON-muotoisen vastauksen sijaan.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **Tuloste**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Tehtävä

Voit jatkaa Azure OpenAI -funktionkutsujen opiskelua rakentamalla seuraavia:

- Lisää funktion parametreja, jotka voivat auttaa oppijoita löytämään lisää kursseja.
- Luo toinen funktiokutsu, joka pyytää oppijalta lisätietoja, kuten hänen äidinkieltään
- Luo virheenkäsittely tilanteisiin, joissa funktiokutsu ja/tai API-kutsu ei palauta sopivia kursseja

Vihje: tutustu [Learn API -rajapinnan viitedokumentaatioon](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) sivulta, niin näet, miten ja missä nämä tiedot ovat saatavilla.

## Hienoa työtä! Jatka matkaa

Kun olet suorittanut tämän oppitunnin, tutustu [generatiivisen tekoälyn oppimiskokoelmaamme](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) jatkaaksesi generatiivisen tekoälyn osaamisesi kehittämistä!

Siirry oppitunnille 12, jossa tarkastelemme, miten [suunnitella tekoälysovellusten käyttökokemus](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->