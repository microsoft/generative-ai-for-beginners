# Rakentaminen Mistral-malleilla 

## Johdanto 

Tässä oppitunnissa käsitellään: 
- Eri Mistral-mallien tutkimista 
- Kunkin mallin käyttötarkoitusten ja -skenaarioiden ymmärtämistä 
- Koodiesimerkkien tutkimista, jotka osoittavat kunkin mallin ainutlaatuiset ominaisuudet. 

## Mistral-mallit 

Tässä oppitunnissa tutustumme kolmeen eri Mistral-malliin: 
**Mistral Large**, **Mistral Small** ja **Mistral Nemo**. 

Mistral Large ja Mistral Small ovat saatavilla [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) -palvelussa, ja niiden käytöstä laskutetaan käytön mukaan Azure-tililtäsi. Mistral NeMoa ei enää tarjota Foundryssa, joten tässä oppitunnissa käytetään vain sen tokenisaattoria, joka toimii paikallisesti ilman API-kutsua.

> **Huomautus:** GitHub Models poistettiin käytöstä heinäkuun 2026 lopussa, joten tässä oppitunnissa käytetään Microsoft Foundry Modelsia. Tässä on lisätietoja siitä, miten [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst)-palvelua käytetään tekoälymallien prototyyppien luomiseen. 


## Mistral Large 3
Mistral Large 3 on tällä hetkellä Mistralin lippulaivamalli, ja se on suunniteltu yrityskäyttöön. Microsoft Foundryssa se on saatavilla mallin tunnuksella `Mistral-Large-3`.

> **Huomautus:** Tämän oppitunnin aiemmissa versioissa käytettiin Mistral Large 2 (`Mistral-large-2407`). Tämä malli ja sen seuraaja `Mistral-large-2411` on poistettu Microsoft Foundrysta, joten esimerkeissä käytetään nyt Mistral Large 3:a.

Aiempiin Mistral Large -versioihin verrattuna malli tarjoaa
-  Suurempi konteksti-ikkuna – jopa 256 000 tokenia
-  Avoimet painot Apache 2.0 -lisenssillä, käyttäen harvaa asiantuntijasekoitusarkkitehtuuria (MoE)
-  Vahva monikielinen suorituskyky – tuettuja kieliä ovat englanti, ranska, saksa, espanja, italia, portugali, hollanti, venäjä, kiina, japani, korea, arabia ja hindi.

Näiden ominaisuuksien ansiosta Mistral Large loistaa 
- *Hakuun perustuvassa generoinnissa (RAG)* – suuren kontekstikehyksen vuoksi
- *Funktiokutsussa* – tällä mallilla on natiivisti funktiokutsuominaisuus, joka mahdollistaa integraation ulkoisten työkalujen ja rajapintojen kanssa. Näitä kutsuja voidaan suorittaa sekä rinnakkain että peräkkäin. 
- *Koodin generoinnissa* – malli toimii erityisen hyvin Python-, Java-, TypeScript- ja C++ -koodin generoinnissa. 

### RAG-esimerkki käyttäen Mistral Large 3:a 

Tässä esimerkissä käytämme Mistral Large 3:a RAG-mallin suorittamiseen tekstidokumentin pohjalta. Kysymys on kirjoitettu koreaksi, ja siinä kysytään kirjoittajan toiminnasta ennen yliopistoa. 

Se käyttää Cohere Embed v4 -mallia (`embed-v-4-0`) luodakseen upotukset tekstidokumentista ja kysymyksestä. Tässä esimerkissä se käyttää faiss Python -pakettia vektorivarastona. 

Esimerkit kutsuvat Microsoft Foundry Modelsia `openai`-Python-paketin (`pip install openai`) kautta Foundry-resurssin OpenAI-yhteensopivaan `/openai/v1/`-päätepisteeseen. 

Mistral-mallille lähetetty kehotus sisältää sekä kysymykset että kysymystä vastaavat haetut osat. Malli tarjoaa sitten luonnollisen kielen vastauksen. 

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

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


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
Mistral Small on toinen malli Mistralin malliperheessä, joka kuuluu premier/enterprise-kategoriaan. Nimestä voi päätellä, että tämä malli on pieni kielimalli (SLM). Mistral Smallin etuja ovat: 
- Kustannussäästöt verrattuna Mistral LLM:iin, kuten Mistral Large ja NeMo – 80 % hinnanalennus 
- Matala viive – nopeampi vastausaika verrattuna Mistralin LLM-malleihin 
- Joustavuus – voidaan ottaa käyttöön eri ympäristöissä vähemmillä resurssivaatimuksilla. 


Mistral Small sopii erinomaisesti: 
- Tekstipohjaisiin tehtäviin kuten tiivistämiseen, tunneanalyysiin ja käännökseen. 
- Sovelluksiin, joissa tehdään usein pyyntöjä kustannustehokkuuden vuoksi 
- Matalaan viiveeseen liittyviin kooditehtäviin, kuten katselmointiin ja koodiehdotuksiin 

> **Huomautus:** Alkuperäinen `Mistral-small`-malli on poistettu käytöstä Microsoft Foundryssa. Esimerkeissä käytetään mallia `mistral-small-2503` (Mistral Small 3.1). Malleja poistetaan käytöstä ajan mittaan, joten tarkista [Foundry-mallien käytöstäpoistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) ja käytä Foundry-luettelossasi saatavilla olevaa uusinta Mistral Small -mallia, jos tämä malli on poistettu käytöstä.

## Mistral Smallin ja Mistral Largen vertailu 

Erot viiveessä Mistral Smallin ja Largen välillä voi nähdä ajamalla alla olevat solut. 

Ero vastausajoissa on yleensä 3-5 sekuntia. Huomaa myös vastausten pituudet ja tyyli saman kehotteen kohdalla.  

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

Mistral NeMo on avoin malli, joka on julkaistu Apache 2.0 -lisenssillä. 

Sitä pidetään päivityksenä Mistralin aiempaan avoimen lähdekoodin LLM-malliin, Mistral 7B:hen. 

Joitakin muita NeMo-mallin ominaisuuksia ovat: 

- *Tehokkaampi tokenisointi:* Tämä malli käyttää Tekken-tokenisoijaa yleisemmin käytetyn tiktokenin sijaan. Tämä mahdollistaa paremman suorituskyvyn useissa kielissä ja koodissa. 

- *Hienosäätö:* Perusmalli on saatavilla hienosäätöön. Tämä antaa enemmän joustavuutta käyttötapauksiin, joissa hienosäätö voi olla tarpeen. 

- *Natiivinen funktiokutsu* – kuten Mistral Large, tällä mallilla on koulutusta funktiokutsuihin. Tämä tekee siitä ainutlaatuisen yhtenä ensimmäisistä avoimen lähdekoodin malleista, jolla tämä on mahdollista. 


### Tokenisoijien vertailu 

Tässä esimerkissä tarkastelemme, miten Mistral NeMo käsittelee tokenisointia verrattuna Mistral Largeen. 

Molemmat näytteet käyttävät samaa kehotetta. Mistral NeMo esitteli Tekken-tokenoijan, joka tarvitsee vähemmän tokeneita kuin aiempien Mistral Large -versioiden käyttämä vanhempi SentencePiece-tokenoija. Mistral Large 3 käyttää nyt myös Tekkeniä, joten molempien näytteiden pitäisi palauttaa sama määrä tokeneita. 

> **Huomautus:** Mistral NeMo ei ole enää saatavilla Microsoft Foundry -malliluettelossa. Alla olevat tokenisaattoriesimerkit suoritetaan paikallisesti `mistral-common`-paketin avulla. Paketti lataa kunkin mallin tokenisaattoritiedoston Hugging Facesta, joten mallin käyttöönottoa tai API-avainta ei tarvita.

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

## Oppiminen ei lopu tähän, jatka matkaa

Oppitunnin suorittamisen jälkeen tutustu [Generative AI Learning -kokoelmaamme](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) jatkaaksesi Generative AI -tietosi syventämistä!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->