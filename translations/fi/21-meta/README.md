# Kehittäminen Meta-perheen malleilla 

## Johdanto 

Tässä oppitunnissa käsitellään seuraavia aiheita: 

- Tutustuminen Meta-perheen kahteen päämalliin – Llama 3.1:een ja Llama 3.2:een – sekä koodiesimerkeissä tällä hetkellä käytettäviin vaihtoehtoihin (Llama 3.3 ja Llama 4) 
- Kunkin mallin käyttötapausten ja tilanteiden ymmärtäminen 
- Koodiesimerkki, joka havainnollistaa kunkin mallin ainutlaatuisia ominaisuuksia 


## Meta-perheen mallit 

Tässä oppitunnissa tutustumme kahteen Meta-perheen eli ”Llama-lauman” malliin: Llama 3.1:een ja Llama 3.2:een. Nykyisissä koodiesimerkeissä käytetään isännöityjä Llama 3.3- ja Llama 4 -palveluita, mutta ne ovat edelleen estyneitä alla kuvatun kuuden kuukauden oppimisjakson ajan.

Näistä malleista on saatavilla eri versioita, ja ne löytyvät [Microsoft Foundry Models -luettelosta](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Huomautus:** GitHub Models poistui käytöstä heinäkuun 2026 lopussa. Lisätietoja [Microsoft Foundry Models -palvelun](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) käyttämisestä tekoälymallien prototypointiin.

> **Elinkaaren aiheuttama esto (tarkistettu 11. joulukuuta 2026):** Alla käytetyt isännöidyt `Llama-3.3-70B-Instruct` ja `Llama-4-Scout-17B-16E-Instruct` -palvelut poistuvat käytöstä **3. helmikuuta 2027**, ennen **11. kesäkuuta 2027** määräpäivää. Niiden generointivaihtoehdot pysyvät ennallaan, sillä vaaditun käyttöajan täyttävää yhteensopivaa Meta-korvaajaa ei ole vahvistettu. Katso [palveluntarjoajien elinkaarikatsaus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Tämä ei tarkoita ladattavien Llama-painojen poistumista käytöstä eikä sitä, että toinen julkaisija olisi tälle Meta-oppitunnille vastaava korvaaja.

Isännöidyn harjoitusympäristön eston poistamiseksi ylläpitäjän on valittava saman julkaisijan isännöintitapa, jonka elinkaari on dokumentoitu: hyväksytty hallitun laskennan käyttöönotto tai erikseen tuettu paikallinen suoritusympäristö. Varmista Llama-lisenssi, kiihdytin- tai paikallisen laitteiston vaatimukset, kustannukset sekä alla käytetyt työkalukutsujen ja kuvasyötteen toimintatavat ennen koodin muuttamista. Tarkistetussa aikataulussa näille isännöidyille palveluille ei ole lueteltu korvaajaa; älä vaihda toisen julkaisijan palveluun äläkä oleta, että painojen lataaminen todistaa isännöidyn harjoitusympäristön toimivan edelleen.

Meta/Llama-merkintää ei löytynyt tätä
tarkastelua varten tarkistetusta Foundry Local -luettelosta. Foundry Local -korvaavaa vaihtoehtoa tai toimivaa paikallista työkalujen ja näkösyötteen/laboratoriota ei väitetä olevan.
Katso [paikallisen yhteensopivuuden matriisi](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Malliversiot (kuten tässä oppitunnissa alun perin käsiteltiin): 
- Llama 3.1 – 70B Instruct (poistunut käytöstä) 
- Llama 3.1 – 405B Instruct (poistunut käytöstä) 
- Llama 3.2 – 11B Vision Instruct (poistunut käytöstä) 
- Llama 3.2 – 90B Vision Instruct (poistunut käytöstä) 

Koodiesimerkeissä tällä hetkellä käytettävissä olevat vaihtoehdot: 
- Llama 3.3 – 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout – 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Huomautus: Edellä käsitellyt Llama 3 -versiot ovat mukana historiallisena taustatietona, eivätkä ne ole enää saatavilla Microsoft Foundry Models -palvelussa.*

## Llama 3.1 

405 miljardilla parametrillaan Llama 3.1 kuuluu avoimen lähdekoodin LLM-mallien luokkaan. 

Malli on päivitys aiempaan Llama 3 -julkaisuun, ja sen ominaisuuksia ovat: 

- Suurempi konteksti-ikkuna – 128 000 tokenia verrattuna 8 000 tokeniin 
- Suurempi tulostokenien enimmäismäärä – 4 096 verrattuna 2 048 tokeniin 
- Parempi monikielinen tuki – koulutustokenien määrän kasvun ansiosta 

Näiden ominaisuuksien ansiosta Llama 3.1 pystyy käsittelemään monimutkaisempia käyttötapauksia generatiivisen tekoälyn sovelluksia rakennettaessa, kuten: 
- Natiivisti tuetut funktiokutsut – kyky kutsua ulkoisia työkaluja ja funktioita LLM-työnkulun ulkopuolelta
- Parempi RAG-suorituskyky – suuremman konteksti-ikkunan ansiosta 
- Synteettisen datan tuottaminen – kyky luoda hyödyllistä dataa esimerkiksi hienosäätöä varten 

### Natiivisti tuetut funktiokutsut 

Llama 3.1:tä on hienosäädetty, jotta se osaisi käyttää funktio- ja työkalukutsuja tehokkaammin. Siinä on myös kaksi sisäänrakennettua työkalua, jotka malli voi päätellä käyttäjän kehotteen perusteella tarpeellisiksi. Nämä työkalut ovat: 

- **Brave Search** – Voidaan käyttää ajantasaisten tietojen, kuten sään, hakemiseen verkkohaulla 
- **Wolfram Alpha** – Voidaan käyttää monimutkaisempiin matemaattisiin laskutoimituksiin, jolloin omia funktioita ei tarvitse kirjoittaa. 

Voit myös luoda omia mukautettuja työkaluja, joita LLM voi kutsua. 

Alla olevassa koodiesimerkissä: 

- Määrittelemme käytettävissä olevat työkalut (brave_search, wolfram_alpha) järjestelmäkehotteessa. 
- Lähetämme käyttäjän kehotteen, jossa kysytään tietyn kaupungin säästä. 
- LLM vastaa Brave Search -työkalukutsulla, joka näyttää tältä `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Huomautus: Tässä esimerkissä tehdään vain työkalukutsu. Jos haluat saada tulokset, sinun on luotava ilmainen tili Brave API -sivulla ja määriteltävä itse funktio.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

Vaikka Llama 3.1 on LLM, sen yksi rajoitus on multimodaalisuuden puute. Se ei siis pysty käyttämään erityyppisiä syötteitä, kuten kuvia kehotteina, eikä tuottamaan niihin perustuvia vastauksia. Tämä kyky on yksi Llama 3.2:n tärkeimmistä ominaisuuksista. Muita ominaisuuksia ovat: 

- Multimodaalisuus – kyky analysoida sekä teksti- että kuvakehotteita 
- Pienet ja keskikokoiset versiot (11B ja 90B) – tämä tarjoaa joustavia käyttöönottovaihtoehtoja, 
- Vain tekstiä käsittelevät versiot (1B ja 3B) – tämä mahdollistaa mallin käyttöönoton reunalaitteissa, / mobiililaitteissa ja tarjoaa pienen viiveen 

Multimodaalinen tuki on merkittävä edistysaskel avoimen lähdekoodin mallien maailmassa. Alla olevassa koodiesimerkissä analysoidaan kuvaa antamalla mallille sekä kuva että tekstikehote. Koska Llama 3.2 90B Vision Instruct on poistunut käytöstä, esimerkissä käytetään `Llama-4-Scout-17B-16E-Instruct`, tällä hetkellä saatavilla olevaa natiivisti multimodaalista vaihtoehtoa. 


### Multimodaalinen tuki (Llama 3.2:n käsite; esimerkissä käytetään `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## Oppiminen ei pääty tähän – jatka matkaa

Kun olet suorittanut tämän oppitunnin, tutustu myös [generatiivisen tekoälyn oppimiskokoelmaamme](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) jatkaaksesi generatiivista tekoälyä koskevan osaamisesi kehittämistä!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->