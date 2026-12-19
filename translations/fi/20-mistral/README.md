# Rakentaminen Mistral-malleilla 

## Johdanto 

Tässä oppitunnissa käsitellään seuraavia aiheita: 
- Tutustuminen eri Mistral-malleihin 
- Eri mallien käyttötarkoitusten ja tilanteiden ymmärtäminen 
- Tutustuminen koodiesimerkkeihin, jotka havainnollistavat kunkin mallin ainutlaatuisia ominaisuuksia. 

## Mistral-mallit 

Tässä oppitunnissa tutustumme kolmeen eri Mistral-malliin: 
**Mistral Large**, **Mistral Small** ja **Mistral Nemo**. 

Alla olevat isännöidyt Mistral-harjoitukset edellyttävät elinkaaripäivitystä, ennen kuin niitä voidaan käyttää kuuden kuukauden tarkastelujakson aikana. Tarkistuksen mukaan päivänä **11. joulukuuta 2026**, `Mistral-Large-3` on esiversio, jolle ei ole julkaistu käytöstäpoistopäivää, ja `mistral-small-2503` on jo vanhentunut ja poistuu käytöstä **15. helmikuuta 2027**. Katso [palveluntarjoajan elinkaaritarkastelu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ennen käyttöönottoa.

Generointimallien valinnat pysyvät ennallaan, kunnes yhteensopiva Mistral-korvaaja on varmennettu. Ehdotettu Small-korvaaja `mistralai-mistral-small-4-119b-2603`, käyttää hallittua laskentaa. Ohje [hallittuun laskentaan](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) kuvaa saman `/openai/v1/` pyyntömuodon, mutta pyynnöissä on käytettävä **käyttöönoton nimeä**, eikä luettelon mallin tunnusta. Yhteinen API-muoto ei osoita tämän nimenomaisen mallin näytteenottokäyttäytymistä eikä tukea päivämäärään **11. kesäkuuta 2027**.

Isännöidyn harjoituksen käynnistämiseksi ylläpitäjä tarvitsee hyväksytyn Mistral-mallin/version ja ajonaikaisen mallipohjan, hallitun laskennan kiihdytinkiintiön, päättelybudjetin sekä elinkaaritiedot kyseistä isännöintitapaa varten. Hallitusta laskennasta laskutetaan varatuista kiihdyttimistä, ja siihen liittyvät sisällönsuodatuksen vastuut poikkeavat nykyisestä isännöidystä palvelusta. Älä ota sitä käyttöön vain siksi, että saisit vanhan mallinimen toimimaan. `mistral-large-4-latest` on myös tarkistetun aikataulun mukaan esiversio, joten se ei ole dokumentoitu kuuden kuukauden vaihtoehto. Paikalliset NeMo-mallin/Large-tokenisaattoriharjoitukset ovat erillisiä: isännöidyn palvelun poistuminen käytöstä ei poista ladattuja tokenisaattoritiedostoja käytöstä.

Foundry Localin luettelo sisältää mallin `mistral-nemo-12b-instruct`. 11. joulukuuta 2026
latasimme sen suoritinversion `mistral-nemo-12b-instruct-generic-cpu:1` (noin
7 Gt), ja testasimme sitä Foundry Local CLI 0.14.0:lla ja ajonaikaisella paketilla 2.4.1. Se
vastasi lyhyeen kehotteeseen ja käänsi ilmauksen espanjaksi. Pyyntö, jossa
mallille tarjottiin toimintotyökalua, epäonnistui palvelinvirheeseen, joten älä luota
paikalliseen työkalukutsuun tällä versiolla kyseisessä julkaisussa. Nämä lyhyet testit eivät
vahvista Large- ja/Small-mallien vertailua eivätkä koko hakuharjoitusta. Paikallinen
[yhteensopivuusmatriisi](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
pitää nämä kyvykkyys- ja elinkaarirajoitukset erillään.

> **Huomautus:** GitHub Models poistettiin käytöstä heinäkuun 2026 lopussa, joten tässä oppitunnissa käytetään Microsoft Foundry Modelsia. Lisätietoja Microsoft Foundry Modelsin käytöstä [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) tekoälymallien prototyyppien luomiseen. 


## Mistral Large 3
Mistral Large 3 on tällä hetkellä Mistralin lippulaivamalli, joka on suunniteltu yrityskäyttöön. Microsoft Foundryssa se on saatavilla mallin tunnuksella `Mistral-Large-3`.

> **Huomautus:** Tämän oppitunnin aiemmissa versioissa käytettiin Mistral Large 2 -mallia (`Mistral-large-2407`). Kyseinen malli ja sen seuraaja `Mistral-large-2411` on poistettu Microsoft Foundrysta, joten esimerkeissä käytetään nyt Mistral Large 3:a.

Aiempiin Mistral Large -versioihin verrattuna malli tarjoaa seuraavat ominaisuudet:
-  Suurempi konteksti-ikkuna – jopa 256 ktokenia
-  Avoimet painot Apache 2.0 -lisenssillä, käytössä harva Mixture-of-Experts (MoE) -arkkitehtuuri
-  Vahva monikielinen suorituskyky – tuettuja kieliä ovat englanti, ranska, saksa, espanja, italia, portugali, hollanti, venäjä, kiina, japani, korea, arabia ja hindi.

Näiden ominaisuuksien ansiosta Mistral Large soveltuu erinomaisesti seuraaviin: 
- *Hakuun perustuva täydennetty generointi (RAG)* – suuremman konteksti-ikkunan ansiosta
- *Funktiokutsut* – mallissa on natiivi funktiokutsujen tuki, joka mahdollistaa integroinnin ulkoisiin työkaluihin ja rajapintoihin. Kutsuja voidaan tehdä rinnakkain tai peräkkäin. 
- *Koodin generointi* – malli soveltuu erinomaisesti Python-, Java-, TypeScript- ja C++-koodin generointiin. 

### RAG-esimerkki Mistral Large 3:lla 

Tässä esimerkissä käytämme Mistral Large 3:a RAG-mallin suorittamiseen tekstidokumentille. Kysymys on kirjoitettu koreaksi, ja siinä kysytään kirjoittajan toiminnasta ennen yliopistoa. 

Siinä käytetään `text-embedding-3-small` (Azure-versiota `1`) dokumentin ja kysymyksen upotusten luomiseen. Upotus **upotusvektori** on tekstin merkitystä kuvaava lukujen luettelo; FAISS etsii luetteloista samankaltaisia tekstikatkelmia. Tämä korvaa Coheren isännöidyn `embed-v-4-0` palvelun, joka poistuu käytöstä **1. kesäkuuta 2027**, muuttamatta Mistral-generointiharjoitusta.

Ota upotusmalli käyttöön samassa Foundry-resurssissa ja aseta `AZURE_INFERENCE_EMBEDDINGS_MODEL` sen käyttöönoton nimeksi. Suorita koko hakusolu uudelleen, jotta voit luoda **kaikki** dokumentin ja kyselyn vektorit uudelleen ja rakentaa indeksin uudelleen. Vaikka kaksi mallia tuottaisi saman määrän arvoja, niiden vektorit eivät ole keskenään vaihdettavissa. Tämä upotusmallin vaihto ei ratkaise Mistral-generointimallin elinkaariongelmaa.

Esimerkeissä Microsoft Foundry Modelsia kutsutaan `openai` Python-paketin (`pip install openai`) avulla Foundry-resurssin OpenAI-yhteensopivan `/openai/v1/` päätepisteen kautta. 

Mistral-mallille lähetetty kehote sisältää sekä kysymykset että niitä vastaavat haetut tekstikatkelmat. Malli tuottaa sitten luonnolliskielisen vastauksen. 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Mistral Small on toinen Mistral-malliperheen malleista, ja se kuuluu huippuluokan/yrityskategoriaan. Nimensä mukaisesti tämä malli on pieni kielimalli (SLM). Mistral Smallin käytön etuja ovat: 
- Edullisempi kuin Mistral Large- ja NeMo-mallien kaltaiset Mistralin LLM-mallit – hinta laskee 80 %
- Pieni viive – vastaa nopeammin kuin Mistralin LLM-mallit
- Joustava – voidaan ottaa käyttöön eri ympäristöissä, ja resurssivaatimukset ovat vähäisemmät. 


Mistral Small sopii erinomaisesti seuraaviin käyttötarkoituksiin: 
- Tekstipohjaiset tehtävät, kuten tiivistäminen, mielipideanalyysi ja kääntäminen. 
- Sovellukset, joissa tehdään usein pyyntöjä kustannustehokkuuden ansiosta 
- Pienen viiveen kooditehtävät, kuten koodin tarkistus ja koodiehdotukset 

> **Elinkaariongelma:** `mistral-small-2503` vanhentui päivänä **9. lokakuuta 2026** ja poistuu käytöstä päivänä **15. helmikuuta 2027**. Älä aloita uutta käyttöönottoa tätä harjoitusta varten. Tarkista [Foundry-mallien käytöstäpoistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); korvaajan on säilytettävä tämän vertailun Mistral-tavoite, ja sen API-sopimus on varmennettava.

## Mistral Small- ja Mistral Large -mallien vertailu 

Voit havainnollistaa Mistral Small- ja Large-mallien viive-eroja suorittamalla alla olevat solut. 

Vastausajoissa pitäisi näkyä 3–5 sekunnin ero. Huomaa myös vastausten pituudet ja tyyli samalla kehotteella.  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Mistral NeMo on avoin malli, joka julkaistiin Apache 2.0 -lisenssillä. 

Sitä pidetään päivityksenä Mistralin aiempaan avoimen lähdekoodin LLM-malliin Mistral 7B:hen. 

NeMo-mallin muita ominaisuuksia ovat: 

- *Tehokkaampi tokenisointi:* Malli käyttää Tekken-tokenisaattoria yleisemmin käytetyn tiktokenin sijaan. Tämä parantaa suorituskykyä useilla kielillä ja koodissa. 

- *Hienosäätö:* Perusmallia voidaan hienosäätää. Tämä lisää joustavuutta käyttötapauksissa, joissa hienosäätö voi olla tarpeen. 

- *Funktiokutsut:* Mistral koulutti NeMon funktiokutsuja varten, mikä tarkoittaa, että malli voi pyytää koodiasi suorittamaan työkalun. Myös ajonaikaisen ympäristösi on tuettava työkalukutsuja. Tässä tarkastelussa Foundry Local hylkäsi NeMon suoritinversion toimintotyökalupyynnön, joten testaa ensin oma kokoonpanosi.


### Tokenisaattorien vertailu 

Tässä esimerkissä tarkastelemme, miten Mistral NeMo käsittelee tokenisointia Mistral Largeen verrattuna. 

Molemmissa esimerkeissä käytetään samaa kehotetta. Mistral NeMo toi käyttöön Tekken-tokenisaattorin, joka tarvitsee vähemmän tokeneita kuin aiempien Mistral Large -versioiden käyttämä vanhempi SentencePiece-tokenisaattori. Mistral Large 3 käyttää nyt myös Tekkeniä, joten molempien esimerkkien pitäisi palauttaa sama määrä tokeneita. 

> **Huomautus:** Mistral NeMo ei ole enää saatavilla Microsoft Foundryn malliluettelossa. Alla olevat tokenisaattoriesimerkit suoritetaan paikallisesti käyttäen `mistral-common` pakettia, joka lataa kunkin mallin tokenisaattoritiedoston Hugging Facesta, joten ne eivät tarvitse mallin käyttöönottoa tai API-avainta.

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## Oppiminen ei pääty tähän – jatka matkaa

Kun olet suorittanut tämän oppitunnin, tutustu myös [Generatiivisen tekoälyn oppimiskokoelmaan](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja jatka generatiivisen tekoälyn osaamisesi kehittämistä!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->