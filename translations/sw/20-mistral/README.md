# Kutengeneza kwa kutumia Miundo ya Mistral 

## Utangulizi 

Somo hili litashughulikia: 
- Kuchunguza Miundo tofauti ya Mistral 
- Kuelewa matumizi na hali zinazofaa kwa kila modeli 
- Kuchunguza sampuli za msimbo zinazoonyesha vipengele vya kipekee vya kila modeli. 

## Miundo ya Mistral 

Katika somo hili, tutachunguza miundo 3 tofauti ya Mistral: 
**Mistral Large**, **Mistral Small** na **Mistral Nemo**. 

Mazoezi ya Mistral yanayopangishwa hapa chini yanahitaji kusasishwa kwa mzunguko wa maisha kabla ya kutumika katika kipindi chote cha ukaguzi cha miezi sita. Kama ilivyokaguliwa tarehe **11 Desemba 2026**, `Mistral-Large-3` iko katika toleo la onyesho la kukagua bila tarehe iliyochapishwa ya kustaafishwa, na `mistral-small-2503` tayari imeacha kutumika na itastaafishwa tarehe **15 Februari 2027**. Tazama [ukaguzi wa mzunguko wa maisha wa mtoa huduma](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) kabla ya kusambaza.

Chaguo za modeli ya uzalishaji hazijabadilika hadi mbadala inayooana ya Mistral ithibitishwe. Mbadala wa Small unaopendekezwa, `mistralai-mistral-small-4-119b-2603`, hutumia kompyuta inayodhibitiwa. Mwongozo wa [kompyuta inayodhibitiwa](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) unaeleza muundo huohuo wa `/openai/v1/` ombi, lakini maombi lazima yatumie **jina la usambazaji**, badala ya Kitambulisho cha modeli kwenye katalogi. Muundo huo wa API unaoshirikiwa hauthibitishi tabia ya sampuli za modeli hii mahususi au usaidizi wake hadi **11 Juni 2027**.

Ili kufungua zoezi linalopangishwa, msimamizi anahitaji toleo la modeli ya Mistral lililoidhinishwa/na kiolezo cha wakati wa utekelezaji, mgao wa vichapuzi vya kompyuta inayodhibitiwa, bajeti ya uelekezaji hitimisho na ushahidi wa mzunguko wa maisha wa njia hiyo ya upangishaji. Kompyuta inayodhibitiwa hutoza gharama kwa vichapuzi vilivyotengewa na ina majukumu tofauti ya uchujaji wa maudhui ikilinganishwa na toleo la sasa linalopangishwa; usiitenge kwa madhumuni ya kufanya jina la zamani la modeli lifanye kazi tu. `mistral-large-4-latest` pia iko katika toleo la onyesho la kukagua kulingana na ratiba iliyokaguliwa, kwa hiyo si mbadala uliothibitishwa kwa kipindi cha miezi sita. Mazoezi ya tokenizer ya NeMo ya/Large ni tofauti: kustaafishwa kwa huduma inayopangishwa hakumaanishi kuwa faili za tokenizer zilizopakuliwa zitaondolewa.

Katalogi ya Foundry Local inajumuisha `mistral-nemo-12b-instruct`. Tarehe 11 Desemba 2026,
tulipakua toleo lake la CPU, lenye ukubwa wa `mistral-nemo-12b-instruct-generic-cpu:1` (takribani
GB 7), na kulijaribu kwa Foundry Local CLI 0.14.0 na kifurushi cha wakati wa utekelezaji 2.4.1. Lili
jibu kidokezo kifupi na kutafsiri kifungu kwenda Kihispania. Ombi lililompa modeli zana ya utendaji
lilifeli na kutoa hitilafu ya seva, kwa hiyo usitegemee matumizi ya zana za ndani katika toleo hili katika toleo hilo. Majaribio haya mafupi haya
thibitishi ulinganisho wa Large na
Small/au zoezi kamili la urejeshaji. Jedwali la
[uoanifu wa ndani](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
hutenganisha mipaka hii ya uwezo na mzunguko wa maisha.

> **Dokezo:** GitHub Models ilistaafishwa mwishoni mwa Julai 2026, kwa hiyo somo hili linatumia Microsoft Foundry Models. Haya hapa maelezo zaidi kuhusu kutumia [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) kutengeneza mifano ya awali kwa modeli za AI. 


## Mistral Large 3
Mistral Large 3 kwa sasa ndiyo modeli bora zaidi ya Mistral na imeundwa kwa matumizi ya biashara. Kwenye Microsoft Foundry inapatikana kwa kutumia Kitambulisho cha modeli `Mistral-Large-3`.

> **Dokezo:** Matoleo ya awali ya somo hili yalitumia Mistral Large 2 (`Mistral-large-2407`). Modeli hiyo pamoja na mrithi wake `Mistral-large-2411` yameondolewa kwenye Microsoft Foundry, kwa hiyo sampuli sasa zinatumia Mistral Large 3.

Ikilinganishwa na matoleo ya awali ya Mistral Large, modeli hii ina
-  Dirisha kubwa zaidi la muktadha - hadi tokeni 256k
-  Uzani wazi chini ya Leseni ya Apache 2.0, ikitumia usanifu wa Mchanganyiko wa Wataalamu wenye uchache (MoE) unaotumia usanifu
-  Utendaji mzuri katika lugha nyingi - lugha zinazojumuishwa ni: Kiingereza, Kifaransa, Kijerumani, Kihispania, Kiitaliano, Kireno, Kiholanzi, Kirusi, Kichina, Kijapani, Kikorea, Kiarabu na Kihindi.

Kwa vipengele hivi, Mistral Large hufanya vyema katika 
- *Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG)* - kutokana na dirisha kubwa zaidi la muktadha
- *Utendaji wa Kazi* - modeli hii ina utendaji wa asili wa kazi unaowezesha kuunganishwa na zana na API za nje. Miito hii inaweza kufanywa sambamba au mmoja baada ya mwingine kwa mpangilio wa mfuatano. 
- *Uzalishaji wa Msimbo* - modeli hii hufanya vyema katika uzalishaji wa Python, Java, TypeScript na C++. 

### Mfano wa RAG kwa kutumia Mistral Large 3 

Katika mfano huu, tunatumia Mistral Large 3 kutekeleza muundo wa RAG kwenye hati ya maandishi. Swali limeandikwa kwa Kikorea na linauliza kuhusu shughuli za mwandishi kabla ya chuo kikuu. 

Inatumia `text-embedding-3-small` (toleo la Azure `1`) kuunda embedding za hati na swali. An **embedding** ni orodha ya nambari zinazowakilisha maana ya maandishi; FAISS hutafuta orodha hizo ili kupata vifungu vinavyofanana. Hii inachukua nafasi ya huduma ya Cohere inayopangishwa `embed-v-4-0` ambayo itastaafishwa **1 Juni 2027**, bila kubadilisha zoezi la uzalishaji la Mistral.

Sambaza modeli ya embedding katika rasilimali iyo hiyo ya Foundry na uweke `AZURE_INFERENCE_EMBEDDINGS_MODEL` kuwa jina lake la usambazaji. Tekeleza upya kisanduku kizima cha urejeshaji ili kuzalisha upya **vektori zote za** hati na hoja na kujenga upya faharasa. Hata modeli mbili zikizalisha idadi sawa ya thamani, vektori zake haziwezi kutumika badala ya nyingine. Mabadiliko haya ya embedding hayatatui kizuizi cha mzunguko wa maisha cha uzalishaji wa Mistral.

Sampuli huita Microsoft Foundry Models kwa kutumia kifurushi cha `openai` Python (`pip install openai`) kupitia endpoint inayooana na OpenAI ya rasilimali ya Foundry. `/openai/v1/` endpoint. 

Kidokezo kinachotumwa kwa modeli ya Mistral kinajumuisha maswali na vipande vilivyorejeshwa vinavyofanana na swali. Kisha Modeli hutoa jibu kwa lugha ya kawaida. 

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
Mistral Small ni modeli nyingine katika familia ya modeli za Mistral, katika kitengo cha/biashara cha kiwango cha juu. Kama jina linavyodokeza, modeli hii ni Modeli Ndogo ya Lugha (SLM). Faida za kutumia Mistral Small ni kwamba: 
- Huokoa gharama ikilinganishwa na LLM za Mistral kama Mistral Large na NeMo - punguzo la bei la 80%
- Muda mfupi wa kusubiri - majibu ya haraka ikilinganishwa na LLM za Mistral
- Inabadilika - inaweza kusambazwa katika mazingira tofauti bila vikwazo vingi kuhusu rasilimali zinazohitajika. 


Mistral Small inafaa kwa: 
- Kazi zinazotegemea maandishi kama vile muhtasari, uchanganuzi wa hisia na tafsiri. 
- Programu zinazopokea maombi ya mara kwa mara kutokana na ufanisi wake wa gharama 
- Kazi za msimbo zinazohitaji muda mfupi wa kusubiri, kama vile ukaguzi na mapendekezo ya msimbo 

> **Kizuizi cha mzunguko wa maisha:** `mistral-small-2503` iliondolewa tarehe **9 Oktoba 2026** na itastaafishwa tarehe **15 Februari 2027**. Usianzishe usambazaji mpya kwa zoezi hili. Angalia [ratiba ya kustaafishwa kwa modeli za Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); mbadala lazima udumishe lengo la Mistral la ulinganisho huu na uwe na mkataba wa API uliothibitishwa.

## Kulinganisha Mistral Small na Mistral Large 

Ili kuonyesha tofauti za muda wa kusubiri kati ya Mistral Small na Large, endesha visanduku vilivyo hapa chini. 

Unapaswa kuona tofauti katika muda wa majibu wa sekunde 3-5. Pia zingatia urefu na mtindo wa majibu kwa kutumia kidokezo hicho hicho.  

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

Mistral NeMo ni modeli huria iliyotolewa chini ya Leseni ya Apache 2.0. 

Inachukuliwa kuwa toleo lililoboreshwa la LLM huria ya awali kutoka Mistral, Mistral 7B. 

Vipengele vingine vya modeli ya NeMo ni: 

- *Uwekaji tokeni wenye ufanisi zaidi:* Modeli hii hutumia tokenizer ya Tekken badala ya tiktoken inayotumiwa zaidi. Hii huwezesha utendaji bora katika lugha na msimbo mwingi zaidi. 

- *Urekebishaji wa kina:* Modeli ya msingi inapatikana kwa urekebishaji wa kina. Hii huongeza unyumbufu kwa hali za matumizi zinazoweza kuhitaji urekebishaji wa kina. 

- *Utendaji wa kuita kazi:* Mistral iliifunza NeMo kutumia utendaji wa kuita kazi, kumaanisha kuwa modeli inaweza kuiomba misimbo yako itekeleze zana. Mazingira yako ya wakati wa utekelezaji lazima yaunge mkono miito ya zana pia. Katika ukaguzi huu, Foundry Local ilikataa ombi la zana ya utendaji kwa toleo la NeMo la CPU, kwa hiyo jaribu usanidi wako kwanza.


### Kulinganisha Tokenizer 

Katika sampuli hii, tutaangalia jinsi Mistral NeMo inavyoshughulikia uwekaji tokeni ikilinganishwa na Mistral Large. 

Sampuli zote mbili hutumia kidokezo kilekile. Mistral NeMo ilianzisha tokenizer ya Tekken, inayohitaji tokeni chache kuliko tokenizer ya zamani ya SentencePiece iliyotumiwa na matoleo ya awali ya Mistral Large. Mistral Large 3 sasa pia hutumia Tekken, kwa hiyo sampuli zote mbili zinapaswa kurudisha idadi sawa ya tokeni. 

> **Dokezo:** Mistral NeMo haitolewi tena katika katalogi ya modeli za Microsoft Foundry. Sampuli za tokenizer zilizo hapa chini huendeshwa ndani kwa kutumia `mistral-common` kifurushi, ambacho hupakua faili ya tokenizer ya kila modeli kutoka Hugging Face, kwa hiyo hazihitaji usambazaji wa modeli au ufunguo wa API.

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

## Kujifunza hakuishii hapa, endelea na safari

Baada ya kukamilisha somo hili, angalia [mkusanyiko wetu wa Kujifunza AI Zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kuongeza maarifa yako kuhusu AI Zalishi!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->