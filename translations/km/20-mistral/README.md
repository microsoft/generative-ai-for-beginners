# ការបង្កើតជាមួយម៉ូដែល Mistral 

## សេចក្តីផ្តើម 

មេរៀននេះនឹងគ្របដណ្តប់លើ៖ 
- ស្វែងយល់អំពីម៉ូដែល Mistral ផ្សេងៗ 
- ស្វែងយល់ពីការប្រើប្រាស់ និងស្ថានភាពសម្រាប់ម៉ូដែលនីមួយៗ 
- ស្វែងយល់ពីគំរូកូដដែលបង្ហាញពីលក្ខណៈពិសេសរបស់ម៉ូដែលនីមួយៗ។ 

## ម៉ូដែល Mistral 

ក្នុងមេរៀននេះ យើងនឹងស្វែងយល់ពីម៉ូដែល Mistral ចំនួន 3 ផ្សេងគ្នា៖ 
**Mistral Large**, **Mistral Small** និង **Mistral Nemo**. 

លំហាត់ Mistral ដែលបង្ហោះខាងក្រោមត្រូវការធ្វើបច្ចុប្បន្នភាពវដ្តជីវិត មុនពេលអាចប្រើវាក្នុងរយៈពេលពិនិត្យប្រាំមួយខែបាន។ តាមការត្រួតពិនិត្យនៅ **11 ខែធ្នូ ឆ្នាំ 2026**, `Mistral-Large-3` គឺជាកំណែសាកល្បង ដោយមិនទាន់មានកាលបរិច្ឆេទបញ្ចប់ការផ្តល់ជូនដែលបានប្រកាសទេ ហើយ `mistral-small-2503` ត្រូវបានបញ្ឈប់ការគាំទ្ររួចហើយ និងនឹងបញ្ចប់ការផ្តល់ជូននៅ **15 ខែកុម្ភៈ ឆ្នាំ 2027**. សូមមើល [ការពិនិត្យវដ្តជីវិតរបស់អ្នកផ្តល់សេវា](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) មុនពេលដាក់ឱ្យប្រើប្រាស់។

ជម្រើសម៉ូដែលបង្កើតអត្ថបទនៅតែដដែល រហូតទាល់តែបានផ្ទៀងផ្ទាត់ថាមានម៉ូដែល Mistral ជំនួសដែលអាចប្រើជាមួយគ្នាបាន។ ម៉ូដែល Small ដែលបានស្នើជំនួស `mistralai-mistral-small-4-119b-2603`, ប្រើធនធានគណនាដែលគ្រប់គ្រង។ [មគ្គុទ្ទេសក៍ធនធានគណនាដែលគ្រប់គ្រង](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) រៀបរាប់ពីទម្រង់សំណើដូចគ្នា `/openai/v1/` ប៉ុន្តែ សំណើត្រូវប្រើ **ឈ្មោះការដាក់ឱ្យប្រើប្រាស់**, មិនមែន ID ម៉ូដែលក្នុងកាតាឡុកទេ។ ទម្រង់ API ដូចគ្នានោះ មិនបញ្ជាក់ពីឥរិយាបថនៃការយកគំរូ ឬការគាំទ្ររបស់ម៉ូដែលជាក់លាក់នេះរហូតដល់ **11 ខែមិថុនា ឆ្នាំ 2027**.

ដើម្បីអាចប្រើលំហាត់ដែលបង្ហោះបាន អ្នកថែទាំត្រូវមានកំណែម៉ូដែល Mistral ដែលបានអនុម័ត/និងគំរូ runtime, កូតា accelerator សម្រាប់ managed compute, ថវិកាសម្រាប់ការសន្និដ្ឋាន និងភស្តុតាងអំពីវដ្តជីវិតសម្រាប់វិធីបង្ហោះនោះ។ Managed compute គិតថ្លៃតាម accelerator ដែលបានបម្រុងទុក ហើយមានការទទួលខុសត្រូវខុសគ្នាលើការច្រោះមាតិកា បើធៀបនឹងការផ្តល់ជូនដែលបង្ហោះនាពេលបច្ចុប្បន្ន។ កុំបង្កើតធនធានវា គ្រាន់តែដើម្បីឱ្យឈ្មោះម៉ូដែលចាស់ដំណើរការបាន។ `mistral-large-4-latest` ក៏ជាកំណែសាកល្បងដែរ តាមកាលវិភាគដែលបានពិនិត្យ ដូច្នេះវាមិនមែនជាជម្រើសជំនួសដែលមានឯកសារបញ្ជាក់សម្រាប់រយៈពេលប្រាំមួយខែទេ។ លំហាត់ tokenizer ក្នុងស្រុករបស់ NeMo/Large គឺដាច់ដោយឡែកពីគ្នា៖ ការបញ្ចប់ការផ្តល់ជូនដែលបង្ហោះ មិនមែនជាការបញ្ចប់ការផ្តល់ជូនឯកសារ tokenizer ដែលបានទាញយកនោះទេ។

កាតាឡុករបស់ Foundry Local មាន `mistral-nemo-12b-instruct`. នៅថ្ងៃទី 11 ខែធ្នូ ឆ្នាំ 2026
យើងបានទាញយកកំណែ CPU របស់វា ដែលមានទំហំ `mistral-nemo-12b-instruct-generic-cpu:1` (ប្រហែល
7 GB), ហើយបានសាកល្បងវាជាមួយ Foundry Local CLI 0.14.0 និងកញ្ចប់ runtime 2.4.1។ វា
បានឆ្លើយតបនឹងប្រអប់បញ្ចូលខ្លីមួយ និងបានបកប្រែឃ្លាមួយទៅជាភាសាអេស្ប៉ាញ។ សំណើដែល
បានផ្តល់ឧបករណ៍មុខងារមួយដល់ម៉ូដែល បានបរាជ័យដោយមានកំហុសម៉ាស៊ីនមេ ដូច្នេះកុំទុកចិត្តលើ
ការហៅឧបករណ៍ក្នុងស្រុកជាមួយកំណែនេះ ក្នុងការចេញផ្សាយនោះ។ ការត្រួតពិនិត្យខ្លីៗទាំងនេះមិនបាន
ផ្ទៀងផ្ទាត់ការប្រៀបធៀប Large/និង Small ឬលំហាត់ទាញយកព័ត៌មានពេញលេញទេ។
[ម៉ាទ្រីសភាពឆបគ្នាក្នុងស្រុក](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
រក្សាដែនកំណត់សមត្ថភាព និងវដ្តជីវិតទាំងនេះឱ្យដាច់ពីគ្នា។

> **ចំណាំ:** GitHub Models ត្រូវបានបញ្ឈប់នៅចុងខែកក្កដា ឆ្នាំ 2026 ដូច្នេះមេរៀននេះប្រើ Microsoft Foundry Models។ នេះជាព័ត៌មានលម្អិតបន្ថែមអំពីការប្រើប្រាស់ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ដើម្បីបង្កើតគំរូសាកល្បងជាមួយម៉ូដែល AI។ 


## Mistral Large 3
បច្ចុប្បន្ន Mistral Large 3 គឺជាម៉ូដែលកំពូលរបស់ Mistral ដែលត្រូវបានរចនាឡើងសម្រាប់ការប្រើប្រាស់ក្នុងសហគ្រាស។ នៅលើ Microsoft Foundry វាអាចប្រើបានជាមួយ ID ម៉ូដែល `Mistral-Large-3`.

> **ចំណាំ:** មុននេះ មេរៀនកំណែចាស់ៗបានប្រើ Mistral Large 2 (`Mistral-large-2407`). ម៉ូដែលនោះ និងម៉ូដែលបន្តពីវា `Mistral-large-2411` ត្រូវបានបញ្ឈប់ការផ្តល់ជូនពី Microsoft Foundry ដូច្នេះឥឡូវនេះគំរូប្រើ Mistral Large 3។

បើប្រៀបធៀបនឹងម៉ូដែល Mistral Large ជំនាន់មុន ម៉ូដែលនេះមាន
-  បង្អួចបរិបទធំជាងមុន — ដល់ទៅ 256k token
-  ទម្ងន់ម៉ូដែលបើកចំហ ក្រោមអាជ្ញាបណ្ណ Apache 2.0 ដោយប្រើ Mixture-of-Experts បែប sparse (MoE) ស្ថាបត្យកម្ម
-  សមត្ថភាពពហុភាសាខ្លាំង — ភាសារួមមាន៖ អង់គ្លេស បារាំង អាល្លឺម៉ង់ អេស្ប៉ាញ អ៊ីតាលី ព័រទុយហ្គាល់ ហូឡង់ រុស្ស៊ី ចិន ជប៉ុន កូរ៉េ អារ៉ាប់ និងហិណ្ឌី។

ជាមួយលក្ខណៈពិសេសទាំងនេះ Mistral Large ពូកែខាង 
- *ការបង្កើតដែលបន្ថែមព័ត៌មានតាមរយៈការទាញយក (RAG)* — ដោយសារបង្អួចបរិបទធំជាងមុន
- *ការហៅមុខងារ* — ម៉ូដែលនេះមានមុខងារហៅមុខងារដើម ដែលអនុញ្ញាតឱ្យរួមបញ្ចូលជាមួយឧបករណ៍ និង API ខាងក្រៅ។ ការហៅទាំងនេះអាចធ្វើស្របគ្នា ឬធ្វើម្តងមួយតាមលំដាប់។ 
- *ការបង្កើតកូដ* — ម៉ូដែលនេះពូកែបង្កើតកូដ Python, Java, TypeScript និង C++។ 

### ឧទាហរណ៍ RAG ដោយប្រើ Mistral Large 3 

ក្នុងឧទាហរណ៍នេះ យើងប្រើ Mistral Large 3 ដើម្បីដំណើរការលំនាំ RAG លើឯកសារអត្ថបទមួយ។ សំណួរត្រូវបានសរសេរជាភាសាកូរ៉េ ហើយសួរអំពីសកម្មភាពរបស់អ្នកនិពន្ធមុនពេលចូលមហាវិទ្យាល័យ។ 

វាប្រើ `text-embedding-3-small` (កំណែ Azure `1`) ដើម្បីបង្កើត embeddings សម្រាប់ទាំងឯកសារ និងសំណួរ។ **embedding** គឺជាបញ្ជីលេខដែលតំណាងឱ្យអត្ថន័យនៃអត្ថបទ។ FAISS ស្វែងរកក្នុងបញ្ជីទាំងនោះ ដើម្បីរកអត្ថបទដែលស្រដៀងគ្នា។ វាជំនួសការផ្តល់ជូន Cohere ដែលបង្ហោះ `embed-v-4-0` ដែលនឹងបញ្ចប់ការផ្តល់ជូននៅ **1 ខែមិថុនា ឆ្នាំ 2027**, ដោយមិនផ្លាស់ប្តូរលំហាត់បង្កើតអត្ថបទរបស់ Mistral។

ដាក់ឱ្យប្រើប្រាស់ម៉ូដែល embedding ក្នុងធនធាន Foundry ដូចគ្នា ហើយកំណត់ `AZURE_INFERENCE_EMBEDDINGS_MODEL` ឱ្យទៅជាឈ្មោះការដាក់ឱ្យប្រើប្រាស់របស់វា។ ដំណើរការក្រឡា retrieval ទាំងមូលឡើងវិញ ដើម្បីបង្កើត **ទាំងអស់** នូវវ៉ិចទ័រឯកសារ និងសំណួរជាថ្មី ហើយស្ថាបនាលិបិក្រមឡើងវិញ។ ទោះបីម៉ូដែលពីរបង្កើតចំនួនតម្លៃដូចគ្នាក៏ដោយ វ៉ិចទ័ររបស់វាមិនអាចប្រើជំនួសគ្នាបានទេ។ ការផ្លាស់ប្តូរ embedding នេះមិនដោះស្រាយបញ្ហារាំងស្ទះវដ្តជីវិតនៃការបង្កើតអត្ថបទរបស់ Mistral ទេ។

គំរូនេះហៅ Microsoft Foundry Models ដោយប្រើ `openai` កញ្ចប់ Python (`pip install openai`) តាមរយៈ endpoint ដែលឆបគ្នាជាមួយ OpenAI របស់ធនធាន Foundry `/openai/v1/` . 

ប្រអប់បញ្ចូលដែលបានផ្ញើទៅម៉ូដែល Mistral មានទាំងសំណួរ និងផ្នែកអត្ថបទដែលបានទាញយកមក ដែលស្រដៀងនឹងសំណួរ។ បន្ទាប់មក ម៉ូដែលផ្តល់ចម្លើយជាភាសាធម្មជាតិ។ 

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
Mistral Small គឺជាម៉ូដែលមួយទៀតក្នុងចំណោមម៉ូដែលគ្រួសារ Mistral ដែលស្ថិតក្នុងប្រភេទ/សហគ្រាសកម្រិតខ្ពស់។ ដូចដែលឈ្មោះបង្ហាញ ម៉ូដែលនេះជាម៉ូដែលភាសាតូច (SLM). គុណសម្បត្តិនៃការប្រើ Mistral Small គឺ៖ 
- សន្សំសំចៃថ្លៃដើម បើប្រៀបធៀបនឹង LLM របស់ Mistral ដូចជា Mistral Large និង NeMo — តម្លៃថយចុះ 80%
- ភាពយឺតយ៉ាវទាប — ឆ្លើយតបលឿនជាង LLM របស់ Mistral
- បត់បែនបាន — អាចដាក់ឱ្យប្រើប្រាស់ក្នុងបរិស្ថានផ្សេងៗ ដោយមានការរឹតបន្តឹងតិចជាងមុនលើធនធានដែលត្រូវការ។ 


Mistral Small ស័ក្តិសមសម្រាប់៖ 
- កិច្ចការផ្អែកលើអត្ថបទ ដូចជា ការសង្ខេប ការវិភាគមនោសញ្ចេតនា និងការបកប្រែ។ 
- កម្មវិធីដែលមានសំណើញឹកញាប់ ដោយសារប្រសិទ្ធភាពចំណាយរបស់វា 
- កិច្ចការកូដដែលត្រូវការភាពយឺតយ៉ាវទាប ដូចជា ការពិនិត្យ និងការផ្តល់យោបល់លើកូដ 

> **បញ្ហារាំងស្ទះវដ្តជីវិត:** `mistral-small-2503` ត្រូវបានបញ្ឈប់ការគាំទ្រនៅ **9 ខែតុលា ឆ្នាំ 2026** ហើយនឹងបញ្ចប់ការផ្តល់ជូននៅ **15 ខែកុម្ភៈ ឆ្នាំ 2027**. កុំចាប់ផ្តើមការដាក់ឱ្យប្រើប្រាស់ថ្មីសម្រាប់លំហាត់នេះ។ សូមពិនិត្យ [កាលវិភាគបញ្ឈប់ការផ្តល់ជូនម៉ូដែល Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)។ ម៉ូដែលជំនួសត្រូវរក្សាគោលបំណង Mistral នៃការប្រៀបធៀបនេះ និងមានកិច្ចសន្យា API ដែលបានផ្ទៀងផ្ទាត់។

## ការប្រៀបធៀប Mistral Small និង Mistral Large 

ដើម្បីបង្ហាញភាពខុសគ្នានៃភាពយឺតយ៉ាវរវាង Mistral Small និង Large សូមដំណើរការក្រឡាខាងក្រោម។ 

អ្នកគួរតែឃើញភាពខុសគ្នានៃពេលវេលាឆ្លើយតបប្រហែល 3-5 វិនាទី។ សូមកត់សម្គាល់ប្រវែង និងរចនាប័ទ្មនៃចម្លើយផងដែរ ដោយប្រើប្រអប់បញ្ចូលដូចគ្នា។  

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

Mistral NeMo គឺជាម៉ូដែលបើកចំហដែលចេញផ្សាយក្រោមអាជ្ញាបណ្ណ Apache 2.0។ 

គេមើលឃើញថាវាជាការធ្វើឱ្យប្រសើរឡើងពី LLM ប្រភពបើកចំហមុនរបស់ Mistral គឺ Mistral 7B។ 

លក្ខណៈពិសេសផ្សេងទៀតរបស់ម៉ូដែល NeMo មានដូចជា៖ 

- *ការបំបែកជា token ប្រកបដោយប្រសិទ្ធភាពជាងមុន:* ម៉ូដែលនេះប្រើ tokenizer Tekken ជំនួស tiktoken ដែលប្រើជាទូទៅជាង។ វាធ្វើឱ្យដំណើរការកាន់តែប្រសើរលើភាសា និងកូដកាន់តែច្រើន។ 

- *ការកែសម្រួលបន្ថែម:* ម៉ូដែលមូលដ្ឋានអាចយកទៅកែសម្រួលបន្ថែមបាន។ វាផ្តល់ភាពបត់បែនកាន់តែច្រើនសម្រាប់ករណីប្រើប្រាស់ដែលអាចត្រូវការការកែសម្រួលបន្ថែម។ 

- *ការហៅមុខងារ:* Mistral បានបណ្តុះបណ្តាល NeMo សម្រាប់ការហៅមុខងារ ដែលមានន័យថាម៉ូដែលអាចស្នើឱ្យកូដរបស់អ្នកដំណើរការឧបករណ៍មួយ។ Runtime របស់អ្នកក៏ត្រូវតែគាំទ្រការហៅឧបករណ៍ដែរ។ ក្នុងការពិនិត្យនេះ Foundry Local បានបដិសេធសំណើឧបករណ៍មុខងារសម្រាប់កំណែ CPU របស់ NeMo ដូច្នេះសូមសាកល្បងការរៀបចំរបស់អ្នកជាមុន។


### ការប្រៀបធៀប Tokenizer 

ក្នុងគំរូនេះ យើងនឹងពិនិត្យមើលរបៀបដែល Mistral NeMo បំបែកជា token បើប្រៀបធៀបនឹង Mistral Large។ 

គំរូទាំងពីរប្រើប្រអប់បញ្ចូលដូចគ្នា។ Mistral NeMo បានណែនាំ tokenizer Tekken ដែលត្រូវការចំនួន token តិចជាង tokenizer SentencePiece ចាស់ដែលប្រើដោយកំណែ Mistral Large មុនៗ។ ឥឡូវនេះ Mistral Large 3 ក៏ប្រើ Tekken ដែរ ដូច្នេះអ្នកគួរតែឃើញថាគំរូទាំងពីរត្រឡប់ចំនួន token ដូចគ្នា។ 

> **ចំណាំ:** Mistral NeMo លែងមានផ្តល់ជូនក្នុងកាតាឡុកម៉ូដែល Microsoft Foundry ទៀតហើយ។ គំរូ tokenizer ខាងក្រោមដំណើរការក្នុងស្រុកដោយប្រើ `mistral-common` កញ្ចប់នេះ ដែលទាញយកឯកសារ tokenizer របស់ម៉ូដែលនីមួយៗពី Hugging Face ដូច្នេះមិនចាំបាច់មានការដាក់ឱ្យប្រើប្រាស់ម៉ូដែល ឬសោ API ទេ។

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

## ការរៀនសូត្រមិនបញ្ចប់ត្រឹមនេះទេ សូមបន្តដំណើររបស់អ្នក

បន្ទាប់ពីបញ្ចប់មេរៀននេះ សូមចូលមើល [បណ្ដុំសិក្សា Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ដើម្បីបន្តពង្រឹងចំណេះដឹងរបស់អ្នកអំពី Generative AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->