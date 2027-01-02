# Hakuavusteinen generointi (RAG) ja vektoritietokannat

[![Hakuavusteinen generointi (RAG) ja vektoritietokannat](../../../translated_images/fi/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Hakusovelluksia käsittelevässä oppitunnissa opimme lyhyesti, miten omat tiedot voidaan integroida suuriin kielimalleihin (LLM-malleihin). Tällä oppitunnilla perehdymme syvemmin siihen, miten tiedot ankkuroidaan LLM-sovellukseen, prosessin toimintaperiaatteisiin sekä tietojen tallennusmenetelmiin, joihin kuuluvat sekä upotukset että teksti.

> **Video tulossa pian**

## Johdanto

Tällä oppitunnilla käsitellään seuraavia aiheita:

- RAG:n johdanto: mitä se on ja miksi sitä käytetään tekoälyssä (tekoäly).

- Vektoritietokantojen ymmärtäminen ja sellaisen luominen sovellustamme varten.

- Käytännön esimerkki siitä, miten RAG integroidaan sovellukseen.

## Oppimistavoitteet

Oppitunnin suoritettuasi osaat:

- Selittää RAG:n merkityksen tietojen haussa ja käsittelyssä.

- Ottaa käyttöön RAG-sovelluksen ja ankkuroida LLM-mallin omiin tietoihisi

- Integroida RAG:n ja vektoritietokannat tehokkaasti LLM-sovelluksiin.

## Tilanteemme: LLM-malliemme täydentäminen omilla tiedoillamme

Tällä oppitunnilla haluamme lisätä omia muistiinpanojamme koulutuksen startup-yrityksen sovellukseen, jotta chatbot saa lisää tietoa eri aiheista. Muistiinpanojemme avulla oppijat voivat opiskella paremmin ja ymmärtää eri aiheita, mikä helpottaa kokeisiin valmistautumista. Tilanteemme toteutuksessa käytämme seuraavia:

- `Azure OpenAI:` LLM-mallia, jolla luomme chatbotin

- `AI for beginners' lesson on Neural Networks`: nämä ovat tietoja, joihin ankkuroimme LLM-mallimme

- `Azure AI Search` ja `Azure Cosmos DB:` vektoritietokantaa tietojemme tallentamiseen ja hakuindeksin luomiseen

Käyttäjät voivat luoda muistiinpanoistaan harjoituskokeita ja kertausmuistikortteja sekä tiivistää muistiinpanot ytimekkäiksi yhteenvedoiksi. Aloitetaan tarkastelemalla, mitä RAG on ja miten se toimii:

## Hakuavusteinen generointi (RAG)

LLM-pohjainen chatbot käsittelee käyttäjän kehotteita ja luo vastauksia. Se on suunniteltu vuorovaikutteiseksi, ja se keskustelee käyttäjien kanssa monenlaisista aiheista. Sen vastaukset rajoittuvat kuitenkin annettuun kontekstiin ja mallin alkuperäisiin koulutustietoihin. Esimerkiksi GPT-4:n tietojen katkaisupäivä on syyskuu 2021, joten se ei tunne sen jälkeen tapahtuneita asioita. Lisäksi LLM-mallien koulutuksessa käytetyistä tiedoista puuttuvat luottamukselliset tiedot, kuten henkilökohtaiset muistiinpanot tai yrityksen tuoteopas.

### Miten RAG-järjestelmät (hakuavusteinen generointi) toimivat

![Piirros, joka havainnollistaa RAG-järjestelmien toimintaa](../../../translated_images/fi/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Jos haluat ottaa käyttöön muistiinpanoistasi kokeita luovan chatbotin, se tarvitsee yhteyden tietämyskantaan. Tässä RAG tulee avuksi. RAG toimii seuraavasti:

- **Tietämyskanta:** Ennen hakua nämä asiakirjat on syötettävä järjestelmään ja esikäsiteltävä. Yleensä suuret asiakirjat jaetaan pienempiin osiin, muunnetaan tekstin upotuksiksi ja tallennetaan tietokantaan.

- **Käyttäjän kysely:** käyttäjä esittää kysymyksen

- **Haku:** Kun käyttäjä esittää kysymyksen, upotusmalli hakee tietämyskannastamme asiaankuuluvat tiedot, jotka tarjoavat kehotteeseen sisällytettävää lisäkontekstia.

- **Täydennetty generointi:** LLM-malli parantaa vastaustaan haettujen tietojen perusteella. Näin luotu vastaus ei perustu ainoastaan esikoulutettuihin tietoihin, vaan myös lisätyn kontekstin olennaisiin tietoihin. Haettuja tietoja käytetään LLM-mallin vastausten täydentämiseen. Tämän jälkeen LLM-malli vastaa käyttäjän kysymykseen.

![Kaavio RAG-arkkitehtuurista](../../../translated_images/fi/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG yhdistää hakijan ja generaattorin: kysely muunnetaan vektoriksi, sitä verrataan asiakirjahakemistoon asiaankuuluvien tekstiosien löytämiseksi, ja nämä osat annetaan kontekstina LLM-mallille, joka luo vastauksen. Hakija ja generaattori voivat käyttää eri malleja; RAG ei edellytä enkooderi-dekooderi-muuntajaa.

Ehdotetun tutkimusartikkelin mukaan RAG:n toteutukseen on kaksi lähestymistapaa: [Hakuavusteinen generointi tietointensiivisissä (luonnollisen kielen käsittelyn ohjelmistojen) tehtävissä](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) ovat:

- **_RAG-Sequence_** haettuja asiakirjoja käytetään käyttäjän kyselyyn parhaan mahdollisen vastauksen ennustamiseen

- **RAG-Token** asiakirjoja käytetään seuraavan tokenin luomiseen, minkä jälkeen niitä haetaan käyttäjän kysymykseen vastaamiseksi

### Miksi RAG-järjestelmiä kannattaa käyttää? 

- **Tietojen ajantasaisuus:** varmistaa, että tekstivastaukset ovat ajan tasalla. Näin se parantaa suorituskykyä toimialakohtaisissa tehtävissä hyödyntämällä sisäistä tietämyskantaa.

- Vähentää keksittyjä tietoja hyödyntämällä **tarkistettavissa olevia tietoja** tietämyskannassa käyttäjän kyselyjen kontekstina.

- Se on **kustannustehokas** sillä se on taloudellisempi vaihtoehto kuin LLM-mallin hienosäätö

## Tietämyskannan luominen

Sovelluksemme perustuu omiin tietoihimme eli AI for Beginners -opetussuunnitelman Neuroverkot-oppituntiin.

### Vektoritietokannat

Vektoritietokanta on erikoistunut tietokanta, joka on perinteisistä tietokannoista poiketen suunniteltu upotusvektorien tallentamiseen, hallintaan ja hakuun. Se tallentaa asiakirjojen numeerisia esityksiä. Tietojen muuntaminen numeerisiksi upotuksiksi helpottaa tekoälyjärjestelmämme kykyä ymmärtää ja käsitellä niitä.

Koska LLM-mallien syötetokenien määrä on rajallinen, jaamme asiakirjat osiin ennen niiden upottamista. Jos käsittelet suuria asiakirjoja tai pitkiä tekstejä, voit jakaa ne odotettavissa olevien kyselyjen perusteella. Ositus voidaan tehdä virke- tai kappaletasolla. Koska osien merkitys määräytyy niitä ympäröivien sanojen perusteella, voit lisätä osaan kontekstia esimerkiksi liittämällä siihen asiakirjan otsikon tai tekstiä osan edeltä tai sen jälkeen. Voit jakaa tiedot osiin seuraavasti:

Suosittuja vektoritietokantoja ovat esimerkiksi Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant ja DeepLake. Voit luoda Azure Cosmos DB -mallin Azure CLI:n avulla seuraavalla komennolla:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Tekstistä upotuksiksi

Ennen tietojen tallentamista meidän on muunnettava ne vektoriupotuksiksi. Jos käsittelet suuria asiakirjoja tai pitkiä tekstejä, voit jakaa ne osiin odotettavissa olevien kyselyjen perusteella. Osituksen voi tehdä virke- tai kappaletasolla. Koska osien merkitys määräytyy niitä ympäröivien sanojen perusteella, voit lisätä osaan kontekstia esimerkiksi liittämällä siihen asiakirjan otsikon tai tekstiä osan edeltä tai sen jälkeen. Voit jakaa tiedot osiin seuraavasti:

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

Kun teksti on jaettu osiin, voimme upottaa sen eri upotusmalleilla. Käytettäviä malleja ovat esimerkiksi word2vec, OpenAI:n ada-002 ja Azure Computer Vision. Mallin valinta riippuu käytetyistä kielistä, koodattavan sisällön (tekstin/kuvien/äänen)tyypistä, koodattavan syötteen koosta ja upotuksen tulosteen pituudesta.

Esimerkki OpenAI:n `text-embedding-ada-002` mallilla upotetusta tekstistä:
![sanan cat upotus](../../../translated_images/fi/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Haku ja vektorihaku

Kun käyttäjä esittää kysymyksen, hakija muuntaa sen vektoriksi kyselyenkooderin avulla ja etsii sitten asiakirjojen hakuindeksistä syötteeseen liittyviä asiaankuuluvia vektoreita. Lopuksi se muuntaa sekä syötevektorin että asiakirjavektorit tekstiksi ja välittää ne LLM-mallille.

### Haku

Haku tapahtuu, kun järjestelmä etsii nopeasti indeksistä hakuehtoja vastaavia asiakirjoja. Hakijan tavoitteena on löytää asiakirjoja, joita käytetään kontekstin tarjoamiseen ja LLM-mallin ankkuroimiseen tietoihisi.

Tietokannassamme voidaan tehdä hakuja usealla tavalla, esimerkiksi seuraavasti:

- **Avainsanahaku** – käytetään tekstihakuun

- **Vektorihaku** – muuntaa asiakirjat tekstistä vektoriesityksiksi upotusmalleilla, mikä mahdollistaa **semanttisen haun** sanojen merkityksen perusteella. Haussa kysely tehdään niihin asiakirjoihin, joiden vektoriesitykset ovat lähimpänä käyttäjän kysymystä.

- **Yhdistelmähaku** – avainsanahaun ja vektorihaun yhdistelmä.

Haussa haasteeksi voi muodostua se, ettei tietokannassa ole kyselyä muistuttavaa vastausta. Tällöin järjestelmä palauttaa parhaat löytämänsä tiedot. Voit kuitenkin käyttää esimerkiksi relevanssille asetettua enimmäisetäisyyttä tai yhdistelmähakua, jossa yhdistyvät avainsana- ja vektorihaku. Tällä oppitunnilla käytämme yhdistelmähakua, joka yhdistää vektorihaun ja avainsanahaun. Tallennamme tiedot datakehykseen, jonka sarakkeet sisältävät osat ja niiden upotukset.

### Vektorien samankaltaisuus

Hakija etsii tietämyskannasta lähekkäin olevia upotuksia eli lähimpiä naapureita, sillä ne edustavat samankaltaisia tekstejä. Tässä tilanteessa käyttäjän kysely upotetaan ensin ja sitä verrataan samankaltaisiin upotuksiin. Yleisin vektorien samankaltaisuuden mittari on kosinisamankaltaisuus, joka perustuu kahden vektorin väliseen kulmaan.

Muita samankaltaisuuden mittareita ovat euklidinen etäisyys, joka on vektorien päätepisteiden välinen suora viiva, sekä pistetulo, joka mittaa kahden vektorin vastaavien alkioiden tulojen summaa.

### Hakuindeksi

Hakua varten meidän on luotava tietämyskannalle hakuindeksi. Indeksi tallentaa upotukset ja pystyy hakemaan nopeasti samankaltaisimmat osat suurestakin tietokannasta. Voimme luoda indeksin paikallisesti seuraavasti:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Uudelleenjärjestäminen

Kun olet tehnyt kyselyn tietokantaan, tulokset voi olla tarpeen järjestää relevanssin mukaan. Uudelleenjärjestävä LLM-malli parantaa hakutulosten relevanssia koneoppimisen avulla järjestämällä ne merkityksellisimmästä alkaen. Azure AI Search tekee uudelleenjärjestämisen automaattisesti semanttisen uudelleenjärjestäjän avulla. Tässä on esimerkki uudelleenjärjestämisen toiminnasta lähimpien naapureiden avulla:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Valinnainen harjoitus: hylkää kysymykset, joihin ei löydy tukea lähdekatkelmista

Yllä oleva indeksi käyttää oletusarvoisesti euklidista etäisyyttä: **pienemmät etäisyydet ovat parempia**. `kneighbors` se palauttaa silti lähimmät katkelmat, vaikka mikään niistä ei vastaisi kysymykseen. Kokeile asettaa enimmäisetäisyys ennen katkelmien käyttöä:

1. Laadi merkitty kalibrointiaineisto, johon kuuluu useita oppitunnin tietojen avulla vastattavia kysymyksiä, kuten ”Millaisen luokituksen perceptroni tekee?” ja ”Mitä neuroverkkojen viitekehyksiä käsitellään?”, sekä useita kysymyksiä, joihin ei tarkoituksella löydy aineistosta tukea, kuten ”Mikä on Japanin pääkaupunki?” ja ”Miten hapanjuurileipää leivotaan?” Tarkista lähdekatkelmat ja varmista, että merkinnät ovat oikein.
2. Upota kukin kysymys käyttämällä `create_embeddings`, tee kysely `nbrs.kneighbors([query_vector])`ja kirjaa lähin etäisyys (`distances[0][0]`) sen merkinnän yhteyteen. Vertaa etäisyyksiä ja valitse enimmäisarvo näiden merkittyjen esimerkkien perusteella. Tulokset voivat mennä päällekkäin, joten huomioi sekä tuetut kysymykset, jotka hylätään, että kysymykset, joita aineisto ei tue mutta jotka hyväksytään.
3. Testaa valitsemaasi enimmäisarvoa erillisillä tuetuilla ja tukemattomilla kysymyksillä, joita ei käytetty kalibrointiin. Tarkastele haettuja katkelmia ja vertaa päätöksiä merkintöihin. Jos tulokset ovat heikkoja, tarkista kalibrointiaineisto ja arvioi malli uudelleen uusilla testikysymyksillä.
4. Voit laajentaa alla olevaa chatbotia liittämällä kuhunkin palautettuun etäisyyteen sen indeksin ja sisällyttämällä mukaan vain ne osat, joiden etäisyys on **pienempi tai yhtä suuri kuin** asettamasi enimmäisarvo. Jos yksikään osa ei läpäise ehtoa, palauta ennen mallin kutsumista esimerkiksi viesti ”Annetuissa asiakirjoissa ei ole riittävästi näyttöä tähän kysymykseen vastaamiseksi.” Käytä muussa tapauksessa kontekstina vain ehdon läpäisseitä osia.

Etäisyys on heuristinen mittari, ei todiste siitä, että katkelma vastaa kysymykseen. Kalibroi enimmäisarvo uudelleen, jos aineisto tai upotukset muuttuvat. Älä käytä toisesta etäisyys- tai samankaltaisuusmittarista peräisin olevaa kynnysarvoa.

## Kootaan kokonaisuus

Viimeinen vaihe on lisätä LLM-malli mukaan, jotta se voi tuottaa tietoihimme ankkuroituja vastauksia. Voimme toteuttaa sen seuraavasti:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Sovelluksemme arviointi

### Arviointimittarit

- Annettujen vastausten laatu: arvioi, kuulostavatko vastaukset luontevilta, sujuvilta ja ihmismäisiltä

- Tietojen ankkurointi: arvioi, perustuuko vastaus annettuihin asiakirjoihin

- Relevanssi: arvioi, vastaako tulos kysyttyä kysymystä ja liittyykö se siihen

- Sujuvuus: arvioi, ovatko vastaukset kieliopillisesti järkeviä

## RAG:n käyttötapaukset (hakuavusteinen generointi) ja vektoritietokannat

RAG voi parantaa sovellusta monissa eri käyttötapauksissa, kuten seuraavissa:

- Kysymykset ja vastaukset: yrityksen tiedot ankkuroidaan keskusteluun, jossa työntekijät voivat esittää kysymyksiä.

- Suositusjärjestelmät: järjestelmä voi etsiä samankaltaisimpia kohteita, kuten elokuvia, ravintoloita ja monia muita.

- Chatbot-palvelut: voit tallentaa keskusteluhistorian ja mukauttaa keskustelua käyttäjätietojen perusteella.

- Vektoriupotuksiin perustuva kuvahaku, josta on hyötyä kuvantunnistuksessa ja poikkeamien havaitsemisessa.

## Yhteenveto

Tällä oppitunnilla käsiteltiin RAG:n perusteita tietojen lisäämisestä sovellukseen kyselyn käsittelyyn ja vastauksen luomiseen. Semantic Kernelin ja LangChainin kaltaiset kehykset voivat auttaa hakuprosessien järjestämisessä. Jos sovelluksesi tarvitsee agentin, joka valitsee, milloin tietoja haetaan tai muita työkaluja kutsutaan, jatka oppituntiin [Oppitunti 17: Tekoälyagenttien rakentaminen](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), jossa käytetään Microsoft Agent Frameworkia ja Microsoft Foundrya.

## Tehtävä

Voit jatkaa hakuavusteiseen generointiin tutustumista (RAG) rakentamalla seuraavat:

- Rakenna sovellukselle käyttöliittymä valitsemallasi kehyksellä

- Käytä LangChain- tai Semantic Kernel -kehystä ja toteuta sovelluksesi uudelleen.

Onnittelut oppitunnin suorittamisesta 👏.

## Oppiminen jatkuu edelleen – jatka matkaa

Kun olet suorittanut tämän oppitunnin, tutustu [Generatiivisen tekoälyn oppimiskokoelmaan](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja syvennä edelleen generatiivisen tekoälyn osaamistasi!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->