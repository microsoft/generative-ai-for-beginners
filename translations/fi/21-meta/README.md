# Rakentaminen Meta Family -malleilla

## Johdanto

Tässä oppitunnissa käsitellään:

- Meta-perheen kahden päämallin – Llama 3.1:n ja Llama 3.2:n – sekä koodiesimerkeissä käytettyjen tällä hetkellä saatavilla olevien vaihtoehtojen (Llama 3.3 ja Llama 4) tarkastelu 
- Kunkin mallin käyttötapausten ja skenaarioiden ymmärtäminen 
- Koodiesimerkki, joka esittelee kunkin mallin ainutlaatuiset ominaisuudet 


## Meta Family -mallit

Tässä oppitunnissa tutustumme kahteen Meta-perheen eli ”Llama Herd” -malliin: Llama 3.1:een ja Llama 3.2:een. Suoritettavissa koodiesimerkeissä käytetään Llama 3.3:a ja Llama 4:ää, jotka ovat tällä hetkellä saatavilla olevia vaihtoehtoja Microsoft Foundry Models -luettelossa.

Nämä mallit ovat saatavilla eri versioina [Microsoft Foundry Models -katalogissa](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Huomautus:** GitHub Models poistettiin käytöstä heinäkuun 2026 lopussa. Lue lisää [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) -palvelun käyttämisestä tekoälymallien prototypointiin.

> **Huomautus:** Tämän oppitunnin alkuperäisessä versiossa käytetyt tietyt malliversiot (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) on sittemmin poistettu Microsoft Foundry Models -luettelosta. Alla olevissa koodiesimerkeissä käytetään tällä hetkellä Microsoft Foundry Models -luettelossa saatavilla olevia vaihtoehtoja `Llama-3.3-70B-Instruct` ja `Llama-4-Scout-17B-16E-Instruct`, joten ne toimivat edelleen.

Malliversiot (kuten tässä oppitunnissa alun perin käsiteltiin): 
- Llama 3.1 - 70B Instruct (poistettu käytöstä) 
- Llama 3.1 - 405B Instruct (poistettu käytöstä) 
- Llama 3.2 - 11B Vision Instruct (poistettu käytöstä) 
- Llama 3.2 - 90B Vision Instruct (poistettu käytöstä) 

Tällä hetkellä saatavilla olevat vaihtoehdot, joita käytetään koodiesimerkeissä: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Huomautus: Edellä käsitellyt Llama 3 -versiot säilytetään historiallisena taustatietona, eivätkä ne ole enää saatavilla Microsoft Foundry Modelsissa.*

## Llama 3.1

405 miljardilla parametrillaan Llama 3.1 kuuluu avoimen lähdekoodin LLM-kategoriaan.

Malli on päivitys aiempaan Llama 3 -versioon ja tarjoaa:

- Suuremman konteksti-ikkunan - 128k tokenia vs 8k tokenia
- Suuremman maksimiulostettujen tokenien määrän - 4096 vs 2048
- Parempi monikielinen tuki - johtuen koulutustokeneiden lisääntymisestä

Nämä ominaisuudet antavat Llama 3.1:lle kyvyn käsitellä monimutkaisempia käyttötapauksia GenAI-sovelluksissa, mukaan lukien:
- Natiivitoimintojen kutsuminen - mahdollisuus kutsua ulkoisia työkaluja ja toimintoja LLM-työnkulun ulkopuolella
- Parempi RAG-suorituskyky - johtuen suuremmasta konteksti-ikkunasta
- Syntetisen datan generointi - kyky luoda tehokasta dataa tehtäviin, kuten hienosäätöön

### Natiivitoimintojen kutsuminen

Llama 3.1 on hienosäädetty toimimaan tehokkaammin toimintojen tai työkalujen kutsumisessa. Sillä on myös kaksi sisäänrakennettua työkalua, jotka malli voi tunnistaa käyttäjän kehotteen perusteella tarvittaviksi. Nämä työkalut ovat:

- **Brave Search** - Voidaan käyttää saadakseen ajantasaisia tietoja, kuten sää, tekemällä verkkohaku
- **Wolfram Alpha** - Voidaan käyttää monimutkaisempiin matemaattisiin laskuihin, joten omien funktioiden kirjoittaminen ei ole tarpeen

Voit myös luoda omia räätälöityjä työkaluja, joita LLM voi kutsua.

Seuraavassa koodiesimerkissä:

- Määritämme käytettävissä olevat työkalut (brave_search, wolfram_alpha) järjestelmän kehotteessa.
- Lähetetään käyttäjän kehotus, joka kysyy säätä tietyssä kaupungissa.
- LLM vastaa kutsumalla Brave Search -työkalua, joka näyttää tältä `<|python_tag|>brave_search.call(query="Stockholm weather")`

*Huom: Tämä esimerkki tekee vain työkalukutsun; jos haluat saada tulokset, sinun täytyy luoda ilmainen tili Brave API -sivulla ja määritellä itse funktio.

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

Vaikka Llama 3.1 on LLM, sen rajallisuus on multimodaalisuuden puute. Eli kyvyttömyys käyttää erilaisia syötetyyppejä, kuten kuvia kehotteina ja antaa vastauksia. Tämä kyky on yksi Llama 3.2:n pääominaisuuksista. Näihin ominaisuuksiin kuuluu myös:

- Multimodaalisuus - kykenee arvioimaan sekä teksti- että kuvatulosteita
- Pienet ja keskisuuret kokovaihtoehdot (11B ja 90B) - tarjoaa joustavia käyttöönotto vaihtoehtoja,
- Vain tekstiversiot (1B ja 3B) - mahdollistaa mallin käyttöönoton reunalaitteissa/mobiililaitteissa ja tarjoaa pienen viiveen

Multimodaalinen tuki on suuri askel avoimen lähdekoodin mallien maailmassa. Alla oleva koodiesimerkki käyttää sekä kuvaa että tekstikehotetta kuvan analysointiin. Koska Llama 3.2 90B Vision Instruct on poistettu käytöstä, esimerkissä käytetään mallia `Llama-4-Scout-17B-16E-Instruct`, joka on tällä hetkellä saatavilla oleva natiivisti multimodaalinen vaihtoehto. 


### Multimodaalinen tuki (Llama 3.2 -konsepti; esimerkissä käytetään `Llama-4-Scout-17B-16E-Instruct`)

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

## Oppiminen ei lopu tähän, jatka matkaa

Oppitunnin suorittamisen jälkeen tutustu [Generative AI Learning -kokoelmaamme](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) jatkaaksesi generatiivisen tekoälyn osaamisesi kehittämistä!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->