# ការសង់ជាមួយម៉ូដែល Mistral 

## ការណែនាំ 

មេរៀននេះនឹងគ្របដណ្តប់: 
- ការស្វែងយល់អំពីម៉ូដែល Mistral ផ្សេងៗ 
- ការយល់ដឹងពីករណីប្រើប្រាស់ និងសេណារីយ៉ូនសម្រាប់ម៉ូដែលនីមួយៗ 
- ការស្វែងយល់អំពីឧទាហរណ៍កូដដែលបង្ហាញលក្ខណៈពិសេសខ្លាំងរបស់ម៉ូដែលនីមួយៗ។ 

## ម៉ូដែល Mistral 

ក្នុងមេរៀននេះ យើងនឹងស្វែងយល់ពីម៉ូដែល Mistral 3 តែប៉ុណ្ណោះ៖ 
**Mistral Large**, **Mistral Small** និង **Mistral Nemo**។ 

Mistral Large និង Mistral Small មាននៅលើ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ហើយគិតថ្លៃតាមការប្រើប្រាស់ទៅកាន់ការជាវ Azure របស់អ្នក។ Mistral NeMo លែងត្រូវបានផ្តល់ជូននៅលើ Foundry ទៀតហើយ ដូច្នេះមេរៀននេះប្រើតែ tokenizer របស់វាប៉ុណ្ណោះ ដែលដំណើរការក្នុងម៉ាស៊ីនមូលដ្ឋានដោយមិនចាំបាច់ហៅ API។

> **ចំណាំ៖** GitHub Models ត្រូវបានបញ្ឈប់នៅចុងខែកក្កដា ឆ្នាំ ២០២៦ ដូច្នេះមេរៀននេះប្រើ Microsoft Foundry Models។ នេះជាព័ត៌មានលម្អិតបន្ថែមអំពីការប្រើ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ដើម្បីបង្កើតគំរូសាកល្បងជាមួយគំរូ AI។ 


## Mistral Large 3
Mistral Large 3 បច្ចុប្បន្នជាម៉ូដែលកំពូលរបស់ Mistral ហើយត្រូវបានរចនាឡើងសម្រាប់ការប្រើប្រាស់ក្នុងសហគ្រាស។ នៅលើ Microsoft Foundry វាមានឱ្យប្រើជាមួយលេខសម្គាល់ម៉ូដែល `Mistral-Large-3`។

> **ចំណាំ៖** កំណែមុនៗនៃមេរៀននេះបានប្រើ Mistral Large 2 (`Mistral-large-2407`)។ ម៉ូដែលនោះ និងអ្នកស្នងតំណែងរបស់វា `Mistral-large-2411` ត្រូវបានដកចេញពី Microsoft Foundry ដូច្នេះឥឡូវនេះគំរូប្រើ Mistral Large 3។

បើប្រៀបធៀបនឹងកំណែមុនៗរបស់ Mistral Large ម៉ូដែលនេះផ្តល់ជូន
-  បរិបទបង្អួចធំជាងមុន - រហូតដល់ 256k ថូខិន
-  ទម្ងន់បើកចំហ ក្រោមអាជ្ញាបណ្ណ Apache 2.0 ដោយប្រើស្ថាបត្យកម្ម Mixture-of-Experts (MoE) បែប sparse
-  ដំណើរការពហុភាសាខ្លាំង - ភាសារួមមាន៖ អង់គ្លេស បារាំង អាល្លឺម៉ង់ អេស្ប៉ាញ អ៊ីតាលី ព័រទុយហ្គាល់ ហូឡង់ រុស្ស៊ី ចិន ជប៉ុន កូរ៉េ អារ៉ាប់ និងហិណ្ឌី។

ជាមួយនឹងលក្ខណៈទាំងនេះ Mistral Large លេចធ្លោក្នុង 
- *ការ​បង្កើតឯកសារដោយប្រើការ​ស្វែងរកបន្ថែម (RAG)* - ដោយសារវីនដូបរិបទធំជាង 
- *ការហៅម៉ូឌុល* - ម៉ូដែលនេះមានការហៅមុខងារដែលមានជំនាញធម្មជាតិដែលអាចប្តូរជាមួយឧបករណ៍ក្រៅ និង API។ ការហៅទាំងនេះអាចធ្វើបាននៅក្នុងលំដាប់ស្របពេល ឬតាមរយៈលំដាប់ជាលំដាប់។ 
- *ការបង្កើតកូដ* - ម៉ូដែលនេះលេចធ្លោលើការបង្កើត Python, Java, TypeScript និង C++។ 

### ឧទាហរណ៍ RAG ដោយប្រើ Mistral Large 3 

ក្នុងឧទាហរណ៍នេះ យើងកំពុងប្រើ Mistral Large 3 ដើម្បីដំណើរការលំនាំ RAG លើឯកសារអត្ថបទមួយ។ សំណួរនេះត្រូវបានសរសេរជាភាសាកូរ៉េ ហើយសួរអំពីសកម្មភាពរបស់អ្នកនិពន្ធមុនពេលចូលរៀននៅមហាវិទ្យាល័យ។ 

វាប្រើម៉ូដែល Cohere Embed v4 (`embed-v-4-0`) ដើម្បីបង្កើត embedding សម្រាប់ឯកសារអត្ថបទ និងសំណួរ។ សម្រាប់ឧទាហរណ៍នេះ វាប្រើកញ្ចប់ Python faiss ជាឃ្លាំងផ្ទុកវ៉ិចទ័រ។ 

ឧទាហរណ៍ទាំងនេះហៅប្រើ Microsoft Foundry Models ជាមួយកញ្ចប់ Python `openai` (`pip install openai`) តាមរយៈចំណុចបញ្ចប់ `/openai/v1/` របស់ធនធាន Foundry ដែលឆបគ្នាជាមួយ OpenAI។ 

Prompt ដែលបានផ្ញើទៅម៉ូដែល Mistral រួមមានសំណួរនិងអត្ថបទដែលទាញយកដែលស្រដៀងនឹងសំណួរ។ ម៉ូដែលនោះបញ្ជូនចម្លើយជាភាសាធម្មជាតិ។ 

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
Mistral Small គឺជាម៉ូដែលមួយផ្សេងទៀតនៅក្នុងគ្រួសារម៉ូដែល Mistral ដែលស្ថិតនៅក្រោមប្រភេទ premye/enterprise។ ដូចឈ្មោះ វាជាម៉ូដែលភាសាធំតូច (SLM)។ គុណសម្បត្តិដែលប្រើប្រាស់ Mistral Small គឺ: 
- ការសន្សំថ្លៃប្រាក់ ប្រៀបធៀបនឹង Mistral LLMs ដូចជា Mistral Large និង NeMo - ថ្លៃធ្លាក់ចុះ 80%
- ល្បឿនទទួលប្រតិកម្មទាប - មានចម្លើយលឿនជាង Mistral's LLMs
- មានភាពបត់បែន - អាចដំណើរការបាននៅក្នុងបរិយាកាសផ្សេងៗដោយមានការចង្អុលតិចក្នុងធនធានដែលត្រូវការជាចាំបាច់។ 


Mistral Small ល្អសម្រាប់: 
- ការងារក្នុងលក្ខណៈអត្ថបទ ដូចជាការសង្ខេប វិភាគអារម្មណ៍ និងការបកប្រែ។ 
- កម្មវិធីដែលមានការស្នើសុំជាប្រចាំដោយសារតម្លៃមានប្រសិទ្ធភាព 
- ការងារកូដល្បឿនទាបដូចជា ការពិនិត្យ និងអនុសាសន៍កូដ 

> **ចំណាំ៖** ម៉ូដែល `Mistral-small` ដើមត្រូវបានដកចេញពី Microsoft Foundry ហើយ។ ឧទាហរណ៍ប្រើ `mistral-small-2503` (Mistral Small 3.1)។ ម៉ូដែលត្រូវបានដកចេញតាមពេលវេលា ដូច្នេះសូមពិនិត្យមើល [កាលវិភាគដកម៉ូដែលចេញពី Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) ហើយប្រើ Mistral Small ជំនាន់ថ្មីបំផុតដែលមាននៅក្នុងកាតាឡុក Foundry របស់អ្នក ប្រសិនបើម៉ូដែលនេះត្រូវបានដកចេញហើយ។

## ធៀបបញ្ចូល Mistral Small និង Mistral Large 

ដើម្បីបង្ហាញភាពខុសគ្នានៃល្បឿនរវាង Mistral Small និង Large សូមដំណើរការជួរឈរ​កូដខាងក្រោម។ 

យើងគួរតែឃើញភាពខុសគ្នានៃពេលវេលាឆ្លើយតបក្នុងរយៈពេល 3-5 វិនាទី។ ក៏ដូចជាគួរប្រុងប្រយ័ត្នពីប្រវែងនិងបែបផែនចម្លើយលើ prompt ដូចគ្នា។  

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

Mistral NeMo គឺជាម៉ូដែលបើកចំហដែលបានចេញផ្សាយក្រោមអាជ្ញាប័ណ្ណ Apache 2.0. 

វាត្រូវបានឃើញថាជាការអាប់ដេតទៅម៉ូដែល LLM ប្រភពបើកដែល Mistral បញ្ចេញមុនគេ Mistral 7B។ 

មុខងារផ្សេងទៀតរបស់ម៉ូដែល NeMo មានដូចជា: 

- *ការតភ្ជាប់សញ្ញាអត្ថបទបានប្រសើរ:* ម៉ូដែលនេះប្រើ tokenizer Tekken ជំនួស tiktoken ដែលត្រូវបានប្រើប្រាស់ជាញឹកញាប់។ វាអនុញ្ញាតឱ្យមានមុខងារល្អប្រសើរលើភាសា និងកូដច្រើនជាង។ 

- *ការតំរូវផ្តល់ទិន្នន័យបន្ថែម:* ម៉ូដែលមូលដ្ឋានអាចប្រើសម្រាប់បន្ថែមការបង្ហាត់ឡើងវិញ។ វាអនុញ្ញាតឱ្យមានភាពបត់បែនបន្ថែមសម្រាប់ករណីប្រើប្រាស់ដែលតម្រូវការការបង្ហាត់ឡើងវិញ។ 

- *ការហៅមុខងារផ្ទាល់ខ្លួន* - ដូចជាគំរូ Mistral Large ម៉ូដែលនេះត្រូវបានបង្ហាត់លើការហៅមុខងារ។ វាធ្វើឱ្យវាមានលក្ខណៈពិសេសក្នុងនាមជាម៉ូដែលដែលប្រភពបើកដំបូងៗដែលមានមុខងារនេះ។ 


### ធៀបទៅនឹង Tokenizers 

ក្នុងឧទាហរណ៍នេះ យើងនឹងមើលថា Mistral NeMo រៀបចំ tokenization យ៉ាងដូចម្តេច ប្រៀបធៀបនឹង Mistral Large។ 

សំណាកទាំងពីរប្រើប្រអប់បញ្ចូលដូចគ្នា។ Mistral NeMo បានណែនាំឧបករណ៍បំបែកសញ្ញាសម្គាល់ Tekken ដែលត្រូវការថូខឹនតិចជាងឧបករណ៍បំបែកសញ្ញាសម្គាល់ SentencePiece ចាស់ដែលបានប្រើនៅក្នុងកំណែ Mistral Large មុនៗ។ ឥឡូវនេះ Mistral Large 3 ក៏ប្រើ Tekken ដែរ ដូច្នេះអ្នកគួរតែឃើញថាសំណាកទាំងពីរត្រឡប់ចំនួនថូខឹនដូចគ្នា។ 

> **ចំណាំ៖** Mistral NeMo លែងមាននៅក្នុងកាតាឡុកម៉ូដែល Microsoft Foundry ទៀតហើយ។ គំរូ tokenizer ខាងក្រោមដំណើរការក្នុងមូលដ្ឋានជាមួយកញ្ចប់ `mistral-common` ដែលទាញយកឯកសារ tokenizer របស់ម៉ូដែលនីមួយៗពី Hugging Face ដូច្នេះវាមិនត្រូវការដាក់ឱ្យដំណើរការម៉ូដែល ឬសោ API ទេ។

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

## ការសិក្សាមិនបានបញ្ចប់នៅទីនេះ បន្តផ្លូវកំណត់

បន្ទាប់ពីបញ្ចប់មេរៀននេះ សូមពិនិត្យមើល [កម្រងការសិក្សា Generative AI របស់យើង](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ដើម្បីបន្តបណ្តុះបណ្តាលជំនាញ Generative AI របស់អ្នក!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->