# Integrointi funktiokutsuihin

[![Integrointi funktiokutsuihin](../../../translated_images/fi/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Olet oppinut jo melko paljon aiemmilla oppitunneilla. Voimme kuitenkin parantaa vielä lisää. Voimme esimerkiksi selvittää, miten voimme saada vastaukset yhdenmukaisemmassa muodossa, jotta niitä olisi helpompi käsitellä myöhemmässä vaiheessa. Haluamme ehkä myös lisätä sovellukseemme tietoja muista lähteistä ja rikastaa sitä entisestään.

Tässä luvussa käsitellään edellä mainittuja ongelmia.

## Johdanto

Tällä oppitunnilla käsitellään seuraavia aiheita:

- Selitetään, mitä funktiokutsu tarkoittaa ja mihin sitä voidaan käyttää.
- Funktion kutsun luominen Azure OpenAI -palvelun avulla.
- Funktion kutsun integrointi sovellukseen.

## Oppimistavoitteet

Tämän oppitunnin päätteeksi osaat:

- Selittää funktiokutsujen käytön tarkoituksen.
- Määrittää funktiokutsun Azure OpenAI -palvelun avulla.
- Suunnitella tehokkaita funktiokutsuja sovelluksesi käyttötapaukseen.

## Skenaario: Chatbotin parantaminen funktioiden avulla

Tällä oppitunnilla haluamme kehittää koulutusalan startup-yrityksellemme ominaisuuden, jonka avulla käyttäjät voivat etsiä teknisiä kursseja chatbotin avulla. Suosittelemme kursseja, jotka vastaavat heidän taitotasoaan, nykyistä tehtävänkuvaansa ja kiinnostuksen kohteena olevaa teknologiaa.

Tämän skenaarion toteuttamiseen käytämme seuraavien yhdistelmää:

- `Azure OpenAI` käyttäjälle tarkoitetun keskustelukokemuksen luomiseen.
- `Microsoft Learn Catalog API` käyttäjien auttamiseen heille sopivien kurssien löytämisessä käyttäjän pyynnön perusteella.
- `Function Calling` käyttäjän kyselyn välittämiseen funktiolle API-pyynnön tekemistä varten.

Aloitetaan tarkastelemalla, miksi haluaisimme ylipäätään käyttää funktiokutsuja:

## Miksi funktiokutsuja käytetään

Ennen funktiokutsujen käyttöönottoa LLM:n vastaukset olivat rakenteettomia ja epäyhtenäisiä. Kehittäjien piti kirjoittaa monimutkaista validointikoodia varmistaakseen, että he pystyivät käsittelemään vastausten kaikki erilaiset muunnelmat. Käyttäjät eivät voineet saada vastauksia kysymyksiin, kuten "Mikä on tämänhetkinen sää Tukholmassa?". Tämä johtui siitä, että mallit rajoittuivat niihin tietoihin, joilla ne oli koulutettu.

Funktiokutsu on Azure OpenAI -palvelun ominaisuus, jolla voidaan ylittää seuraavat rajoitukset:

- **Yhdenmukainen vastausmuoto**. Jos pystymme hallitsemaan vastausmuotoa paremmin, voimme integroida vastauksen helpommin myöhemmässä vaiheessa muihin järjestelmiin.
- **Ulkoiset tiedot**. Mahdollisuus käyttää sovelluksen muista lähteistä peräisin olevia tietoja keskustelussa.

## Ongelman havainnollistaminen skenaarion avulla

> Suosittelemme käyttämään [mukana olevaa muistikirjaa](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst), jos haluat suorittaa alla olevan skenaarion. Voit myös vain seurata mukana, kun havainnollistamme ongelmaa, jonka ratkaisemisessa funktioista voi olla apua.

Tarkastellaan esimerkkiä, joka havainnollistaa vastausmuotoon liittyvää ongelmaa:

Oletetaan, että haluamme luoda opiskelijatiedoista tietokannan, jotta voimme ehdottaa opiskelijoille sopivia kursseja. Alla on kaksi opiskelijakuvausta, joiden sisältämät tiedot ovat hyvin samankaltaisia.

1. Muodostetaan yhteys Azure OpenAI -resurssiimme:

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

   Alla on Python-koodia, jolla yhteys Azure OpenAIhin määritetään. Koska käytämme v1-päätepistettä, meidän tarvitsee määrittää vain `api_key` ja `base_url` (`api_version` ei tarvita).

1. Luodaan kaksi opiskelijakuvausta muuttujien `student_1_description` ja `student_2_description` avulla.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Haluamme lähettää edellä mainitut opiskelijakuvaukset LLM:lle tietojen jäsentämistä varten. Näitä tietoja voidaan myöhemmin käyttää sovelluksessamme ja lähettää API-rajapintaan tai tallentaa tietokantaan.

1. Luodaan kaksi keskenään samanlaista kehotetta, joissa ohjeistamme LLM:ää siitä, mitkä tiedot meitä kiinnostavat:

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

   Edellä mainitut kehotteet ohjeistavat LLM:ää poimimaan tietoja ja palauttamaan vastauksen JSON-muodossa.

1. Kun kehotteet ja yhteys Azure OpenAIhin on määritetty, lähetämme kehotteet LLM:lle käyttämällä `client.responses.create`. Tallennamme kehotteen muuttujaan `input` ja määritämme rooliksi `user`. Näin jäljittelemme chatbotille kirjoitettua käyttäjän viestiä.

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

Nyt voimme lähettää molemmat pyynnöt LLM:lle ja tarkastella saamaamme vastausta etsimällä sen näin: `openai_response1.output_text`.

1. Lopuksi voimme muuntaa vastauksen JSON-muotoon kutsumalla funktiota `json.loads`:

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

   Vaikka kehotteet ovat samat ja kuvaukset samankaltaisia, näemme, että ominaisuuden `Grades` arvot on muotoiltu eri tavoin. Esimerkiksi muotona voi olla `3.7` tai `3.7 GPA`.

   Tämä johtuu siitä, että LLM ottaa syötteekseen kehotteen muodossa olevia rakenteettomia tietoja ja palauttaa niin ikään rakenteettomia tietoja. Tarvitsemme rakenteisen muodon, jotta tiedämme, mitä odottaa tallentaessamme tai käyttäessämme näitä tietoja

Miten siis ratkaisemme muotoiluongelman? Funktiokutsujen avulla voimme varmistaa, että saamamme tiedot ovat rakenteisessa muodossa. Funktiokutsuja käytettäessä LLM ei itse asiassa kutsu tai suorita mitään funktioita. Sen sijaan luomme rakenteen, jota LLM noudattaa vastauksissaan. Tämän jälkeen käytämme rakenteisia vastauksia sen määrittämiseen, mikä funktio sovelluksissamme suoritetaan.

![funktiovirta](../../../translated_images/fi/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Voimme sitten ottaa funktion palauttaman tuloksen ja lähettää sen takaisin LLM:lle. LLM vastaa tämän jälkeen luonnollisella kielellä käyttäjän kyselyyn.

## Funktiokutsujen käyttötapaukset

Funktiokutsuista voi olla sovelluksessasi hyötyä monissa eri käyttötapauksissa, esimerkiksi:

- **Ulkoisten työkalujen kutsuminen**. Chatbotit vastaavat erinomaisesti käyttäjien kysymyksiin. Funktiokutsujen avulla chatbotit voivat käyttää käyttäjien viestejä tiettyjen tehtävien suorittamiseen. Opiskelija voi esimerkiksi pyytää chatbotia: "Lähetä sähköpostia opettajalleni ja kerro, että tarvitsen lisää apua tässä aiheessa." Tällöin voidaan kutsua funktiota `send_email(to: string, body: string)`

- **API- tai tietokantakyselyjen luominen**. Käyttäjät voivat etsiä tietoja luonnollisella kielellä, jolloin kysely tai API-pyyntö muunnetaan muotoiltuun muotoon. Esimerkiksi opettaja voi kysyä: "Ketkä opiskelijoista tekivät viimeisimmän tehtävän?", jolloin voidaan kutsua funktiota nimeltä `get_completed(student_name: string, assignment: int, current_status: string)`

- **Rakenteisten tietojen luominen**. Käyttäjät voivat poimia LLM:n avulla tärkeitä tietoja tekstistä tai CSV-tiedostosta. Opiskelija voi esimerkiksi muuntaa rauhansopimuksia käsittelevän Wikipedia-artikkelin tekoälyn avulla luotaviksi opiskelukorteiksi. Tämä voidaan tehdä funktiolla nimeltä `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Ensimmäisen funktiokutsun luominen

Funktiokutsun luomiseen kuuluu kolme päävaihetta:

1. **Kutsutaan** Responses APIa funktioiden (työkalujen) luettelolla ja käyttäjän viestillä.
2. **Luetaan** mallin vastaus toiminnon suorittamiseksi, eli funktion tai API-kutsun tekemiseksi.
3. **Tehdään** uusi kutsu Responses APIlle funktion vastauksella, jotta näitä tietoja voidaan käyttää käyttäjälle annettavan vastauksen luomiseen.

![LLM-virta](../../../translated_images/fi/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Vaihe 1 – viestien luominen

Ensimmäiseksi luodaan käyttäjän viesti. Sen arvo voidaan määrittää dynaamisesti tekstikentän arvon perusteella, tai voit määrittää arvon tässä. Jos Responses API ei ole sinulle ennestään tuttu, meidän on määritettävä viestin `role` ja `content`.

`role` voi olla joko `system` (sääntöjen luominen), `assistant` (malli) tai `user` (loppukäyttäjä). Funktiokutsuissa määritämme tämän arvoksi `user` ja annamme esimerkkikysymyksen.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Eri roolien avulla LLM:lle tehdään selväksi, puhuuko järjestelmä vai käyttäjä, mikä auttaa rakentamaan keskusteluhistorian, jonka pohjalta LLM voi jatkaa.

### Vaihe 2 – funktioiden luominen

Seuraavaksi määritellään funktio ja sen parametrit. Käytämme tässä yhtä funktiota nimeltä `search_courses`, mutta voit luoda useita funktioita.

> **Tärkeää** : Funktiot sisällytetään LLM:lle lähetettävään järjestelmäviestiin, ja ne kuluttavat osan käytettävissä olevista tokeneista.

Alla luomme funktiot kohteiden taulukkona. Kukin kohde on työkalu Responses API:n litteässä muodossa, ja sillä on ominaisuudet `type`, `name`, `description` ja `parameters`:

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

Tarkastellaan seuraavaksi kutakin funktioinstanssia tarkemmin:

- `name` - Kutsuttavan funktion nimi.
- `description` - Funktion toimintaa kuvaava selite. Tässä on tärkeää olla täsmällinen ja selkeä.
- `parameters` - Luettelo arvoista ja muodosta, jotka haluat mallin tuottavan vastauksessaan. Parametritaulukko koostuu kohteista, joilla on seuraavat ominaisuudet:
  1.  `type` - Tietotyyppi, johon ominaisuuksien arvot tallennetaan.
  1.  `properties` - Luettelo niistä arvoista, joita malli käyttää vastauksessaan.
      1. `name` - Avain on sen ominaisuuden nimi, jota malli käyttää muotoillussa vastauksessaan, esimerkiksi `product`.
      1. `type` - Tämän ominaisuuden tietotyyppi, esimerkiksi `string`.
      1. `description` - Ominaisuuden kuvaus.

Lisäksi käytettävissä on valinnainen ominaisuus `required`, jolla määritetään, onko ominaisuus pakollinen funktion kutsumista varten.

### Vaihe 3 – funktion kutsuminen

Kun funktio on määritetty, se on lisättävä Responses API -kutsuun. Tämä tehdään lisäämällä pyyntöön `tools`. Tässä tapauksessa se on `tools=functions`.

Voit myös määrittää `tool_choice`-arvoksi `auto`. Tällöin LLM saa valita käyttäjän viestin perusteella kutsuttavan funktion sen sijaan, että määrittäisimme sen itse.

Alla on esimerkki koodista, jossa kutsumme funktiota `client.responses.create`. Huomaa, että asetamme arvot `tools=functions` ja `tool_choice="auto"`, jolloin LLM voi itse valita, milloin se kutsuu sille antamiamme funktioita:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Palautuva vastaus sisältää nyt kohteen `function_call` kohdassa `response.output`, kuten tässä:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Tästä näemme, että funktiota `search_courses` kutsuttiin ja mitä argumentteja sille annettiin, kuten JSON-vastauksen ominaisuudessa `arguments` on lueteltu.

LLM pystyi siis päättelemään, mitkä tiedot sopivat funktion argumenteiksi, poimimalla ne Responses API -kutsun parametrille `input` annetusta arvosta. Alla muistutuksena arvo `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kuten näet, arvot `student`, `Azure` ja `beginner` poimittiin arvosta `messages` ja asetettiin funktion syötteeksi. Funktioiden käyttö tällä tavoin on erinomainen keino poimia tietoja kehotteesta, mutta myös antaa LLM:lle rakennetta ja luoda uudelleenkäytettävää toiminnallisuutta.

Seuraavaksi selvitetään, miten voimme käyttää tätä sovelluksessamme.

## Funktiokutsujen integrointi sovellukseen

Kun olemme testanneet LLM:n muotoillun vastauksen, voimme integroida sen sovellukseen.

### Kulun hallinta

Integroidaan tämä sovellukseemme seuraavasti:

1. Kutsutaan ensin OpenAI-palveluita ja poimitaan vastauksesta funktiokutsun kohteet `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Määritetään nyt funktio, joka kutsuu Microsoft Learn -rajapintaa saadakseen kurssiluettelon:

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

   Huomaa, että luomme nyt varsinaisen Python-funktion, joka vastaa muuttujassa `functions` määritettyjä funktionimiä. Teemme myös todellisia ulkoisia API-kutsuja tarvitsemiemme tietojen noutamiseksi. Tässä tapauksessa käytämme Microsoft Learn -rajapintaa koulutusmoduulien etsimiseen.

Olemme siis luoneet `functions`-muuttujat ja niitä vastaavan Python-funktion. Miten kerromme LLM:lle, miten nämä yhdistetään, jotta Python-funktiota kutsutaan?

1. Selvittääksemme, pitääkö Python-funktiota kutsua, tarkistamme LLM:n vastauksesta, sisältääkö se kohteen `function_call`, ja kutsumme siinä ilmoitettua funktiota. Näin voit tehdä tämän tarkistuksen:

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

   Näillä kolmella rivillä poimitaan funktion nimi ja argumentit sekä tehdään kutsu:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Alla on koodin suorittamisen tulos:

   **Tulos**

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

1. Lähetämme nyt päivitetyn viestin `messages` LLM:lle, jotta saamme vastaukseksi luonnollisen kielen vastauksen emmekä JSON-muotoista API-vastausta.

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

   **Tulos**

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

Voit jatkaa Azure OpenAI -toimintokutsujen opiskelua rakentamalla seuraavaa:

- Lisää funktiolle parametreja, jotka voivat auttaa oppijoita löytämään lisää kursseja.
- Luo toinen funktiokutsu, joka kerää oppijalta lisää tietoja, kuten hänen äidinkielensä
- Lisää virheenkäsittely tilanteisiin, joissa funktiokutsu ja/tai API-kutsu ei palauta sopivia kursseja

Vinkki: Katso [Learn API:n viitedokumentaatiosta](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst), miten ja mistä nämä tiedot löytyvät.

## Hienoa työtä! Jatka matkaa

Kun olet suorittanut tämän oppitunnin, tutustu [Generatiivisen tekoälyn oppimiskokoelmaamme](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja syvennä generatiiviseen tekoälyyn liittyvää osaamistasi!

Siirry oppituntiin 12, jossa tutustumme siihen, miten [suunnitellaan tekoälysovellusten käyttökokemus](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->