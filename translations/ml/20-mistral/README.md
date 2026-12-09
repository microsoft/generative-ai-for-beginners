# മിസ്‌ട്രൽ മോഡലുകളുമായി നിർമ്മിക്കുന്നു

## പരിചയം

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്നു:
- വിവിധ മിസ്‌ട്രൽ മോഡലുകൾ അന്വേഷിക്കുക
- ഓരോ മോഡലിന്റെയും ഉപയോഗകേസുകളും സാഹചര്യങ്ങളും മനസിലാക്കുക
- ഓരോ മോഡലിന്റെയും വ്യത്യസ്ത ഫീച്ചറുകൾ കാണിക്കുന്ന കോഡ് കാരാനാംശങ്ങൾ പരിശോധിക്കുക.

## മിസ്‌ട്രൽ മോഡലുകൾ

ഈ പാഠത്തിൽ, നാം 3 വിവിധ മിസ്‌ട്രൽ മോഡലുകൾ പരിചയപ്പെടുന്നു:
**മിസ്‌ട്രൽ ലാർജ്**, **മിസ്‌ട്രൽ സ്മോൾ**, **മിസ്‌ട്രൽ നീമോ**.

Mistral Large, Mistral Small എന്നിവ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)ൽ ലഭ്യമാണ്, കൂടാതെ നിങ്ങളുടെ Azure സബ്സ്ക്രിപ്‌ഷനിലേക്ക് pay-as-you-go അടിസ്ഥാനത്തിൽ ബിൽ ചെയ്യപ്പെടുന്നു. Mistral NeMo ഇനി Foundry ൽ നൽകാറില്ല, അതുകൊണ്ട് ഈ പാഠം അതിന്റെ ടോക്കനൈസർ മാത്രമാണ് ഉപയോഗിക്കുന്നത്, അത് API കോൾ നടത്താതെ പ്രാദേശികമായി പ്രവർത്തിക്കുന്നു.

> **കുറിപ്പ്:** GitHub മോഡലുകൾ 2026 ജൂലൈ അവസാനം വിരമിച്ചു, അതുകൊണ്ട് ഈ പാഠത്തിൽ Microsoft Foundry മോഡലുകൾ ഉപയോഗിക്കുന്നു. AI മോഡലുകളുമായി പ്രോട്ടോടൈപ്പ് ചെയ്‌തുകൊള്ളുന്നതിന് [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ഉപയോഗിക്കുന്നതിന്റെ കൂടുതൽ വിശദാംശങ്ങൾ ഇവിടെ ലഭ്യമാണ്. 


## മിസ്ട്രാൾ ലാർജ് 3
Mistral Large 3 നിലവിൽ Mistral ന്റെ റിലീസ് മോഡലാണ്‌, എന്റർപ്രൈസ് ഉപയോഗത്തിനായി രൂപകല്‍പ്പന ചെയ്‌തിരിക്കുന്നു. Microsoft Foundry-യിൽ ഇത് മോഡൽ ID `Mistral-Large-3` എന്ന പേരിൽ ലഭ്യമാണ്.

> **കുറിപ്പ്:** ഈ പാഠത്തിന്റെ മുന്‍ പതിപ്പുകള്‍ Mistral Large 2 (`Mistral-large-2407`) ഉപയോഗിച്ചു. ആ മോഡലും അതിന്റെ അവതരണമായ `Mistral-large-2411`-ഉം Microsoft Foundry-ലൂടെ വിരമിച്ചിട്ടുണ്ടല്ലോ, അതുകൊണ്ടുതന്നെ സാമ്പിളുകള്‍ ഇപ്പോള്‍ Mistral Large 3 ഉപയോഗിക്കുന്നു.

പൂർവകാല മിസ്ട്രാൾ ലാർജ് പതിപ്പുകളുമായി താരതമ്യം ചെയ്തപ്പോൾ, മോഡൽ നൽകുന്നത്
-  വലിയ പ്രമേയ വിൻഡോ - 256k ടോകണുകൾ വരെ
-  ആಪാച്ചെ 2.0 ലൈസൻസിന്റെ കീഴിലുള്ള തുറന്ന വെയ്റ്റുകൾ, സ്പാർസ് മിക്‌സ്ചർ-ആഫ്-എക്സ്പർട്സ് (MoE) ആർക്കിടെക്ചർ ഉപയോഗിച്ച്
-  ശക്തമായ ബഹുഭാഷാ പ്രകടനം - ഇംഗ്ലീഷ്, ഫ്രഞ്ച്, ജർമ്മൻ, സ്പാനിഷ്, ഇറ്റാലിയൻ, പോർച്ചുഗീസ്, ഡച്ച്, റഷ്യൻ, ചൈനീസ്, ജാപ്പനീസ്, കൊറിയൻ, അറബിക്, ഹിന്ദി ഉൾപ്പെടെ ഭാഷകൾ.

ഈ ഫീച്ചറുകളുടെ സഹായത്തോടെ മിസ്‌ട്രൽ ലാർജ് മികച്ച ഉൽപ്പന്നങ്ങൾക്കായി:
- *രീറ്റ്രീവൽ ഓഗ്മെന്റഡ് ജനറേഷൻ (RAG)* - വലുതായ കോൺടക്‌സ്‌റ്റ് വിൻഡോ കാരണം
- *ഫംക്ഷൻ കോൾ* - ഈ മോഡലിന് നറേറ്റീവ് ഫംക്ഷൻ കോൾ കഴിവുണ്ട്, ഇത് ബാഹ്യ ടൂളുകളുമായി ഇന്റഗ്രേഷൻ അനുവദിക്കുന്നു. ഈ കോൾകൾ ഒരേസമയം അല്ലെങ്കിൽ പരമ്പരയായി നടത്താം.
- *കോഡ് ജനറേഷൻ* - പൈത്തൺ, ജാവ, ടൈപ്പ്‌സ്‌ക്രിപ്റ്റ്, C++ കോഡ് ജനറേഷൻ ഈ മോഡലിൽ അത്യുത്തമമാണ്.

### മിസ്റ്റ്രാൽ ലാർജ് 3 ഉപയോഗിച്ചുള്ള RAG ഉദാഹരണം 

ഈ ഉദാഹരണത്തിൽ, നാം Mistral Large 3 ഉപയോഗിച്ച് ഒരു ടെക്സ്റ്റ് ഡോക്യൂമენტിനെ RAG പാറ്റേൺ വഴി പ്രവർത്തിച്ചുകൊണ്ട് കാണിക്കുന്നു. ചോദ്യം കൊറിയൻ ഭാഷയിൽ എഴുതപ്പെട്ടിരിക്കുന്നു, അത് എഴുത്തുകാരന്റെ കോളേജിനു മുമ്പുള്ള പ്രവർത്തനങ്ങളെക്കുറിച്ചു ചോദിക്കുന്നു. 

ഇത് പാഠ്യരൂപ രേഖയുടെ കൂടാതെ ചോദ്യത്തിന്റെയും ഇരുമ്പുകൾ സൃഷ്ടിക്കാൻ Cohere Embed v4 മോഡൽ (`embed-v-4-0`) ഉപയോഗിക്കുന്നു. ഈ സാമ്പിളിന്, ഇത് വെക്ടർ സ്റ്റോറായി faiss Python പാക്കേജ് ഉപയോഗിക്കുന്നു. 

സാമ്പിളുകള്‍ Microsoft Foundry മോഡലുകളെ `openai` Python പാക്കേജ് (`pip install openai`) ഉപയോഗിച്ച് Foundry റിസോഴ്സിന്റെ OpenAI-സമന്വയത്തിനുള്ള `/openai/v1/` എന്റ്ഫേസ് വഴി കോള์ ചെയ്യുന്നു. 

മിസ്‌ട്രൽ മോഡലിന് അയക്കുന്ന പ്രോംപ്റ്റിൽ ചോദ്യങ്ങൾക്കും അവയ്ക്ക് സമാനമായ തിരിച്ചറിയപ്പെട്ട ഭാഗങ്ങളും ഉൾപ്പെടുന്നു. മോഡൽ പിന്നീട് സ്വാഭാവിക ഭാഷ പ്രതികരണം നൽകും.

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

## മിസ്‌ട്രൽ സ്മോൾ
മിസ്‌ട്രൽ സ്മോൾ, മിസ്‌ട്രൽ‌ പരിവാരത്തിലെ മറ്റൊരു പ്രീമിയർ/എന്റർപ്രൈസ് സ്റ്റാറ്റസിലുള്ള മോഡലാണ്. പേര് സൂചിപ്പിക്കുന്ന പോലെ, ഇത് ഒരു ചെറിയ ഭാഷാ മോഡലാണ് (SLM). മിസ്‌ട്രൽ സ്മോൾ ഉപയോഗിക്കുന്നതിന്റെ ആനുകൂല്യങ്ങൾ:
- മിസ്‌ട്രൽ ലാർജ്, നീമോ പോലുള്ള LLM-കളെ അപേക്ഷിച്ച് ചെലവ് ലാഭം - 80% വില താഴ്ച്ച
- കുറഞ്ഞ ലാറ്റൻസി - മിസ്‌ട്രൽ LLM-കളെക്കാൾ വേഗതയാർന്ന പ്രതികരണം
- കൂടുതൽ സാന്ദ്രതയുള്ള - കുറഞ്ഞ കൂടുതൽ റിസോഴ്‌സുകൾ ആവശ്യപ്പെട്ട് വിവിധ പരിസ്ഥിതികളിൽ വിന്യസിക്കാൻ കഴിയും


മിസ്‌ട്രൽ സ്മോൾ അനുയോജ്യമാണ്:
- സംഗ്രഹം, സന്റിമെന്റ് അനാലിസിസ്, ഭാഷാ പരിഭാഷ പോലുള്ള സ്വരൂപ കോണ്ടക്സ് പ്രവർത്തനങ്ങൾക്ക്
- നിരന്തരം അപേക്ഷകൾ വരുമ്പോൾ കുറഞ്ഞ ചെലവ് മൂലം ഉപയോഗിക്കാൻ
- നിരവധി ലാറ്റൻസി ആവശ്യമായ കോഡ് അകലനം, നിരീക്ഷണം, നിർദേശം

> **കുറിപ്പ്:** ആദിത്യമായ `Mistral-small` മോഡൽ മൈക്രോസോഫ്റ്റ് ഫൗണ്ടറിയിൽ നിന്ന് റിട്ടയർ ചെയ്തിട്ടുണ്ട്. സാമ്പിൾസുകൾ `mistral-small-2503` (മിസ്റ്റ്രാൽ സ്മാൾ 3.1) ഉപയോഗിക്കുന്നു. മോഡലുകൾ കാലാനുസൃതമായി റിട്ടയർ ചെയ്യപ്പെടുന്നതിനാൽ, [ഫൗണ്ടറി മോഡൽ റിട്ടയർമെന്റ് ഷെഡ്യൂൾ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) പരിശോധിച്ച്, റിട്ടയർ ചെയ്തിട്ടുണ്ടെങ്കിൽ നിങ്ങളുടെ ഫൗണ്ടറി കാറ്റലോഗിലെ ഏറ്റവും പുതിയ മിസ്റ്റ്രാൽ സ്മാൾ ഉപയോഗിക്കുക.

## മിസ്‌ട്രൽ സ്മോൾക്കും മിസ്‌ട്രൽ ലാർജിനും ഇടയിലുള്ള താരതമ്യം

മിസ്‌ട്രൽ സ്മോൾക്കും മിസ്‌ട്രൽ ലാർജിനും ഇടയിലുള്ള ലാറ്റൻസി വ്യത്യാസം കാണിക്കാൻ താഴെയുള്ള സെല്ലുകൾ പ്രവർത്തിപ്പിക്കുക.

സമാനമായ പ്രോംപ്റ്റിൽ പ്രതികരണ സമയങ്ങളിൽ 3-5 സെക്കന്റ് വ്യത്യാസം കാണാം. കൂടാതെ പ്രതികരണ ദൈർഘ്യവും ശൈലിയും ശ്രദ്ധിക്കുക.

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

## മിസ്‌ട്രൽ നീമോ

Mistral NeMo ഒരു ഓപ്പൺ മോഡലാണ്, Apache 2.0 ലൈസൻസിന കീഴിൽ റിലീസ് ചെയ്തത്. 

മിസ്‌ട്രൽ നീമോ ആദ്യം പുറത്തുവന്ന മിസ്‌ട്രൽ ഓപ്പൺ സോഴ്സ് LLM ആയ മിസ്‌ട്രൽ 7B ന് ഒരു അപ്‌ഗ്രേഡായി കണക്കാക്കപ്പെടുന്നു.

നീമോ മോഡലിന്റെ മറ്റു ചില ഫീച്ചറുകൾ:

- *കൂടുതൽ കാര്യക്ഷമമായ ടോക്കണൈസേഷൻ:*  ഈ മോഡലിൽ പ്രചാരത്തിലായ ടിക്ടോക്കൻ പോലെ പകരം ടെക്കൻ ടോക്കണൈസർ ഉപയോഗിക്കുന്നു. ഇത് കൂടുതൽ ഭാഷകളും കോഡും മികച്ച പ്രകടനം നൽകാൻ സഹായിക്കുന്നു.

- *ഫൈനിട്യൂണിംഗ്:* അടിസ്ഥാന മോഡൽ ഫൈനിട്യൂണിംഗിന് ലഭ്യമാണ്. ഫൈനിട്യൂണിംഗ് ആവശ്യമായ ഉപയോഗകേസുകളിൽ കൂടുതൽ സൗകര്യം നൽകുന്നു.

- *നറേറ്റീവ് ഫംക്ഷൻ കോൾ* - മിസ്‌ട്രൽ ലാർജിന്റെ പോലെ, ഈ മോഡലും ഫംക്ഷൻ കോൾക്ക് പരിശീലനം നൽകിയിട്ടുണ്ട്. ഇത് ഓപ്പൺ സോഴ്സ് മോഡലുകളിൽ ഒന്നാമത്തെ മോഡലുകളിലൊന്നായി പ്രത്യേകം ശ്രദ്ധിക്കപ്പെടുന്നു.


### ടോക്കണൈസറുകള്ക്ക് ഇടയിലുള്ള താരതമ്യം

ഈ സാമ്പിളിൽ, മിസ്‌ട്രൽ നീമോ മിസ്‌ട്രൽ ലാർജുമായി താരതമ്യം ചെയ്യുമ്പോൾ ടോക്കണൈസിംഗ് എങ്ങനെ കൈകാര്യം ചെയ്യുന്നു എന്നു നോക്കാം.

രണ്ട് സാമ്പിളുകളും ഒരേ പ്രാമ്പ്റ്റ് സ്വീകരിക്കുന്നു. Mistral NeMo Tekken ടോക്കൺൈസർ അവതരിപ്പിച്ചു, ഇത് മുൻപ് ഉള്ള Mistral Large പതിപ്പുകൾ ഉപയോഗിച്ച SentencePiece ടോക്കൺൈസറിനെക്കാൾ കുറവ് ടോക്കണുകൾ ആവശ്യമാണ്. ഇപ്പോൾ Mistral Large 3-ഉം Tekken ഉപയോഗിക്കുന്നു, അതിനാൽ രണ്ട് സാമ്പിളുകളും ഒരേ അളവിൽ ടോക്കണുകൾ നൽകുമെന്ന് കാണാം. 

> **കുറിപ്പ്:** Microsoft Foundry മോഡൽ കാറ്റലോഗിൽ Mistral NeMo ഇനി ലഭ്യമല്ല. താഴെ കാണിച്ചിട്ടുള്ള tokenizer സാമ്പിളുകൾ `mistral-common` പാക്കേജ് ഉപയോഗിച്ച് ലോക്കലിൽ പ്രവർത്തിക്കുന്നു, അത് ഓരോ മോഡലിന്റെയും tokenizer ഫയൽ Hugging Face-ൽ നിന്ന് ഡൗൺലോഡ് ചെയ്യുന്നു, അതിനാൽ മോഡൽ വിന്യസിക്കൽ അല്ലെങ്കിൽ API കീ ആവശ്യമില്ല.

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

## പഠനം ഇവിടെ അവസാനിക്കാൻ അല്ല, യാത്ര തുടരുമ്

ഈ പാഠം പൂർത്തിയാക്കിയതിനു ശേഷം, ഞങ്ങളുടെ [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) കാണുക, നിങ്ങളുടെ ജെനെറേറ്റീവ് AI അറിവു ഉയർത്താൻ തുടരണormalize‍ഡ്!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->