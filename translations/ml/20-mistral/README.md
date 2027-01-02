# Mistral മോഡലുകൾ ഉപയോഗിച്ച് നിർമ്മിക്കൽ 

## ആമുഖം 

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്നത്: 
- വ്യത്യസ്ത Mistral മോഡലുകൾ പരിശോധിക്കൽ 
- ഓരോ മോഡലിനുമുള്ള ഉപയോഗസാഹചര്യങ്ങളും പ്രയോഗങ്ങളും മനസ്സിലാക്കൽ 
- ഓരോ മോഡലിന്റെയും സവിശേഷതകൾ കാണിക്കുന്ന കോഡ് സാമ്പിളുകൾ പരിശോധിക്കൽ. 

## Mistral മോഡലുകൾ 

ഈ പാഠത്തിൽ, വ്യത്യസ്തമായ 3 Mistral മോഡലുകൾ നാം പരിശോധിക്കും: 
**Mistral Large**, **Mistral Small** കൂടാതെ **Mistral Nemo**. 

താഴെയുള്ള ഹോസ്റ്റ് ചെയ്ത Mistral അഭ്യാസങ്ങൾ ആറ് മാസത്തെ അവലോകന കാലയളവിലുടനീളം ഉപയോഗിക്കാനാകുന്നതിന് മുമ്പ് അവയുടെ ലൈഫ്‌സൈക്കിൾ പുതുക്കേണ്ടതുണ്ട്. പരിശോധിച്ചപ്പോഴുള്ള തീയതി **2026 ഡിസംബർ 11**, `Mistral-Large-3` റിട്ടയർമെന്റ് തീയതി പ്രസിദ്ധീകരിച്ചിട്ടില്ലാത്ത പ്രിവ്യൂ ഘട്ടത്തിലാണ്, കൂടാതെ `mistral-small-2503` ഇതിനകം ഡിപ്രിക്കേറ്റ് ചെയ്തിട്ടുണ്ട്; റിട്ടയർ ചെയ്യുന്നത് **2027 ഫെബ്രുവരി 15**. വിന്യസിക്കുന്നതിന് മുമ്പ് [പ്രൊവൈഡറുടെ ലൈഫ്‌സൈക്കിൾ അവലോകനം](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) കാണുക.

അനുയോജ്യമായ Mistral പകരക്കാരൻ സ്ഥിരീകരിക്കുന്നതുവരെ ജനറേഷൻ മോഡൽ തിരഞ്ഞെടുപ്പുകൾ മാറ്റമില്ലാതെ തുടരും. നിർദ്ദേശിച്ചിരിക്കുന്ന Small പകരക്കാരൻ, `mistralai-mistral-small-4-119b-2603`, മാനേജ് ചെയ്ത കമ്പ്യൂട്ട് ഉപയോഗിക്കുന്നു. [മാനേജ് ചെയ്ത കമ്പ്യൂട്ട് ഗൈഡ്](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) അതേ `/openai/v1/` റിക്വസ്റ്റ് ഘടന രേഖപ്പെടുത്തുന്നു, എന്നാൽ റിക്വസ്റ്റുകളിൽ **ഡിപ്ലോയ്‌മെന്റ് പേര്**, കാറ്റലോഗ് മോഡൽ ഐഡി അല്ല, ഉപയോഗിക്കണം. ഈ പങ്കിട്ട API ഘടന ഈ പ്രത്യേക മോഡലിന്റെ സാംപ്ലിംഗ് സ്വഭാവമോ പിന്തുണയോ **2027 ജൂൺ 11**.

ഹോസ്റ്റ് ചെയ്ത അഭ്യാസം തടസ്സമില്ലാതെ നടത്താൻ, ഒരു പരിപാലകന് അംഗീകൃതമായ Mistral മോഡൽ/പതിപ്പും റൺടൈം ടെംപ്ലേറ്റും, മാനേജ് ചെയ്ത കമ്പ്യൂട്ട് ആക്സിലറേറ്റർ ക്വാട്ടയും, ഇൻഫറൻസ് ബജറ്റും, ആ ഹോസ്റ്റിംഗ് രീതിക്കുള്ള ലൈഫ്‌സൈക്കിൾ തെളിവുകളും ആവശ്യമാണ്. മാനേജ് ചെയ്ത കമ്പ്യൂട്ട് അനുവദിച്ച ആക്സിലറേറ്ററുകൾക്ക് ബിൽ ഈടാക്കുന്നു; നിലവിലെ ഹോസ്റ്റഡ് ഓഫറിനേക്കാൾ വ്യത്യസ്തമായ ഉള്ളടക്ക ഫിൽട്ടറിംഗ് ഉത്തരവാദിത്തങ്ങളുമുണ്ട്. പഴയ മോഡൽ പേര് പ്രവർത്തിപ്പിക്കാൻ മാത്രമായി ഇത് പ്രൊവിഷൻ ചെയ്യരുത്. `mistral-large-4-latest` പരിശോധിച്ച ഷെഡ്യൂളിൽ ഇതും പ്രിവ്യൂ ഘട്ടത്തിലാണ്, അതിനാൽ രേഖപ്പെടുത്തിയ ആറ് മാസത്തെ പകരമാർഗമല്ല. പ്രാദേശിക NeMo/Large ടോക്കണൈസർ അഭ്യാസങ്ങൾ വേറിട്ടതാണ്: ഹോസ്റ്റ് ചെയ്ത ഓഫർ റിട്ടയർ ചെയ്യുന്നത് ഡൗൺലോഡ് ചെയ്ത ടോക്കണൈസർ ഫയലുകൾ റിട്ടയർ ചെയ്യുന്നതല്ല.

Foundry Local-ന്റെ കാറ്റലോഗിൽ `mistral-nemo-12b-instruct`ഉൾപ്പെടുന്നു. 2026 ഡിസംബർ 11-ന്,
അതിന്റെ CPU വകഭേദം ഞങ്ങൾ ഡൗൺലോഡ് ചെയ്തു, `mistral-nemo-12b-instruct-generic-cpu:1` (ഏകദേശം
7 GB), Foundry Local CLI 0.14.0-യും റൺടൈം പാക്കേജ് 2.4.1-ഉം ഉപയോഗിച്ച് പരീക്ഷിച്ചു. അത്
ഒരു ചെറിയ പ്രോംപ്റ്റിന് മറുപടി നൽകുകയും ഒരു വാക്യം സ്പാനിഷിലേക്ക് വിവർത്തനം ചെയ്യുകയും ചെയ്തു. മോഡലിന് ഒരു ഫംഗ്ഷൻ ടൂൾ
നൽകിയുള്ള റിക്വസ്റ്റ് സെർവർ പിശകോടെ പരാജയപ്പെട്ടു; അതിനാൽ ഈ പതിപ്പിൽ ഈ വകഭേദത്തിന്റെ പ്രാദേശിക ടൂൾ കോളിംഗ് ആശ്രയിക്കരുത്. ഈ ചെറിയ പരിശോധനകൾ
Large-ഉം
Small-ഉം തമ്മിലുള്ള താരതമ്യമോ പൂർണമായ റിട്രീവൽ അഭ്യാസമോ സാധൂകരിക്കുന്നില്ല. ഈ/കഴിവുകളുടെയും ലൈഫ്‌സൈക്കിൾ പരിമിതികളുടെയും വിവരങ്ങൾ
[പ്രാദേശിക അനുയോജ്യതാ പട്ടിക](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
വേർതിരിച്ചാണ് നൽകുന്നത്.

> **കുറിപ്പ്:** GitHub Models 2026 ജൂലൈ അവസാനം റിട്ടയർ ചെയ്തു; അതിനാൽ ഈ പാഠത്തിൽ Microsoft Foundry Models ആണ് ഉപയോഗിക്കുന്നത്. AI മോഡലുകൾ ഉപയോഗിച്ച് പ്രോട്ടോടൈപ്പ് ചെയ്യുന്നതിനെക്കുറിച്ച് കൂടുതൽ വിവരങ്ങൾ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ൽ ലഭ്യമാണ്. 


## Mistral Large 3
Mistral Large 3 നിലവിൽ Mistral-ന്റെ മുൻനിര മോഡലാണ്; എന്റർപ്രൈസ് ഉപയോഗത്തിനായി രൂപകൽപ്പന ചെയ്തതാണ്. Microsoft Foundry-യിൽ ഇത് മോഡൽ ഐഡിയോടെ ലഭ്യമാണ് `Mistral-Large-3`.

> **കുറിപ്പ്:** ഈ പാഠത്തിന്റെ മുൻ പതിപ്പുകളിൽ Mistral Large 2 ആണ് ഉപയോഗിച്ചിരുന്നത് (`Mistral-large-2407`). ആ മോഡലും അതിന്റെ പിൻഗാമിയും `Mistral-large-2411` Microsoft Foundry-യിൽ നിന്ന് റിട്ടയർ ചെയ്തതിനാൽ, സാമ്പിളുകളിൽ ഇപ്പോൾ Mistral Large 3 ആണ് ഉപയോഗിക്കുന്നത്.

മുമ്പത്തെ Mistral Large പതിപ്പുകളുമായി താരതമ്യം ചെയ്യുമ്പോൾ, ഈ മോഡലിൽ
-  കൂടുതൽ വലുപ്പമുള്ള കോൺടെക്സ്റ്റ് വിൻഡോ — 256k ടോക്കണുകൾ വരെ
-  Sparse Mixture-of-Experts ഉപയോഗിക്കുന്ന, Apache 2.0 License പ്രകാരമുള്ള ഓപ്പൺ വെയ്റ്റുകൾ (MoE) ആർക്കിടെക്ചർ
-  ശക്തമായ ബഹുഭാഷാ പ്രകടനം — ഇംഗ്ലീഷ്, ഫ്രഞ്ച്, ജർമ്മൻ, സ്പാനിഷ്, ഇറ്റാലിയൻ, പോർച്ചുഗീസ്, ഡച്ച്, റഷ്യൻ, ചൈനീസ്, ജാപ്പനീസ്, കൊറിയൻ, അറബിക്, ഹിന്ദി എന്നിവയുൾപ്പെടെ ഭാഷകൾ.

ഈ സവിശേഷതകൾ കാരണം Mistral Large മികച്ചതാണ് 
- *റിട്രീവൽ ഓഗ്മെന്റഡ് ജനറേഷൻ (RAG)* — കൂടുതൽ വലുപ്പമുള്ള കോൺടെക്സ്റ്റ് വിൻഡോ കാരണം
- *ഫംഗ്ഷൻ കോളിംഗ്* — ഈ മോഡലിന് അന്തർനിർമ്മിത ഫംഗ്ഷൻ കോളിംഗ് ഉണ്ട്; അതുവഴി ബാഹ്യ ടൂളുകളുമായും API-കളുമായും സംയോജിപ്പിക്കാം. ഈ കോളുകൾ ഒരേസമയം സമാന്തരമായോ, ഒന്നിനു പിന്നാലെ ഒന്നായി ക്രമാനുസൃതമായോ നടത്താം. 
- *കോഡ് ജനറേഷൻ* — Python, Java, TypeScript, C++ എന്നിവയുടെ കോഡ് ജനറേഷനിൽ ഈ മോഡൽ മികച്ചതാണ്. 

### Mistral Large 3 ഉപയോഗിച്ചുള്ള RAG ഉദാഹരണം 

ഈ ഉദാഹരണത്തിൽ, ഒരു ടെക്സ്റ്റ് ഡോക്യുമെന്റിൽ RAG പാറ്റേൺ പ്രവർത്തിപ്പിക്കാൻ Mistral Large 3 ഉപയോഗിക്കുന്നു. ചോദ്യം കൊറിയൻ ഭാഷയിലാണ് എഴുതിയിരിക്കുന്നത്; കോളേജിൽ ചേരുന്നതിന് മുമ്പ് രചയിതാവ് ചെയ്തിരുന്ന പ്രവർത്തനങ്ങളെക്കുറിച്ചാണ് അത് ചോദിക്കുന്നത്. 

ഇത് ഉപയോഗിക്കുന്നത് `text-embedding-3-small` (Azure പതിപ്പാണ് `1`) ഡോക്യുമെന്റിന്റെയും ചോദ്യത്തിന്റെയും എംബെഡിങ്ങുകൾ സൃഷ്ടിക്കാൻ. ഒരു **എംബെഡിംഗ്** എന്നത് ടെക്സ്റ്റിന്റെ അർത്ഥത്തെ പ്രതിനിധീകരിക്കുന്ന സംഖ്യകളുടെ പട്ടികയാണ്; സമാനമായ ഭാഗങ്ങൾ കണ്ടെത്താൻ FAISS ഈ പട്ടികകൾ തിരയുന്നു. ഇത് ഹോസ്റ്റ് ചെയ്ത Cohere ഓഫറിന് പകരമാണ് `embed-v-4-0` ഇത് റിട്ടയർ ചെയ്യുന്നത് **2027 ജൂൺ 1-നാണ്**, എങ്കിലും, Mistral ജനറേഷൻ അഭ്യാസത്തിൽ മാറ്റമുണ്ടാകില്ല.

എംബെഡിംഗ് മോഡൽ അതേ Foundry റിസോഴ്‌സിൽ വിന്യസിച്ച്, `AZURE_INFERENCE_EMBEDDINGS_MODEL` അതിന്റെ ഡിപ്ലോയ്‌മെന്റ് പേരായി സജ്ജമാക്കുക. വീണ്ടും സൃഷ്ടിക്കുന്നതിനായി റിട്രീവൽ സെൽ മുഴുവനായി വീണ്ടും പ്രവർത്തിപ്പിക്കുക **എല്ലാ** ഡോക്യുമെന്റിന്റെയും ക്വറിയുടെയും വെക്ടറുകൾ; കൂടാതെ ഇൻഡക്സ് വീണ്ടും നിർമ്മിക്കുക. രണ്ട് മോഡലുകൾ ഒരേ എണ്ണം മൂല്യങ്ങൾ സൃഷ്ടിച്ചാലും അവയുടെ വെക്ടറുകൾ പരസ്പരം മാറ്റിസ്ഥാപിക്കാനാവില്ല. ഈ എംബെഡിംഗ് മാറ്റം Mistral ജനറേഷന്റെ ലൈഫ്‌സൈക്കിൾ തടസ്സം പരിഹരിക്കുന്നില്ല.

സാമ്പിളുകൾ Microsoft Foundry Models-നെ വിളിക്കുന്നത് `openai` Python പാക്കേജ് (`pip install openai`) Foundry റിസോഴ്‌സിന്റെ OpenAI-അനുയോജ്യമായ `/openai/v1/` എൻഡ്‌പോയിന്റ് വഴിയാണ്. 

Mistral മോഡലിലേക്ക് അയക്കുന്ന പ്രോംപ്റ്റിൽ ചോദ്യങ്ങളും അതിനോട് സാമ്യമുള്ളതായി തിരഞ്ഞെടുത്ത ഭാഗങ്ങളും ഉൾപ്പെടുന്നു. തുടർന്ന് മോഡൽ സ്വാഭാവിക ഭാഷയിൽ മറുപടി നൽകുന്നു. 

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
Mistral Small, Mistral മോഡൽ കുടുംബത്തിലെ മറ്റൊരു മോഡലാണ്; ഇത് പ്രീമിയർ/എന്റർപ്രൈസ് വിഭാഗത്തിൽപ്പെടുന്നു. പേരിൽ നിന്നു വ്യക്തമാകുന്നതുപോലെ, ഇതൊരു ചെറു ഭാഷാ മോഡലാണ് (SLM). Mistral Small ഉപയോഗിക്കുന്നതിന്റെ പ്രയോജനങ്ങൾ: 
- Mistral Large, NeMo പോലുള്ള Mistral LLM-കളെ അപേക്ഷിച്ച് ചെലവ് കുറവ് — വിലയിൽ 80% കുറവ്
- കുറഞ്ഞ ലേറ്റൻസി — Mistral-ന്റെ LLM-കളേക്കാൾ വേഗത്തിലുള്ള പ്രതികരണം
- വഴക്കമുള്ളത് — ആവശ്യമായ റിസോഴ്‌സുകളിൽ കുറച്ച് നിയന്ത്രണങ്ങളോടെ വ്യത്യസ്ത പരിതസ്ഥിതികളിൽ വിന്യസിക്കാം. 


Mistral Small മികച്ചതാണ്: 
- സംഗ്രഹീകരണം, വികാരവിശകലനം, വിവർത്തനം തുടങ്ങിയ ടെക്സ്റ്റ് അധിഷ്ഠിത ജോലികൾക്ക്. 
- ചെലവുകുറവായതിനാൽ പതിവായി റിക്വസ്റ്റുകൾ വരുന്ന ആപ്ലിക്കേഷനുകൾക്ക് 
- അവലോകനം, കോഡ് നിർദ്ദേശങ്ങൾ തുടങ്ങിയ കുറഞ്ഞ ലേറ്റൻസി ആവശ്യമായ കോഡ് ജോലികൾക്ക് 

> **ലൈഫ്‌സൈക്കിൾ തടസ്സം:** `mistral-small-2503` ഇത് ഡിപ്രിക്കേറ്റ് ചെയ്തത് **2026 ഒക്ടോബർ 9-നാണ്** റിട്ടയർ ചെയ്യുന്നത് **2027 ഫെബ്രുവരി 15-നാണ്**. ഈ അഭ്യാസത്തിനായി പുതിയൊരു ഡിപ്ലോയ്‌മെന്റ് ആരംഭിക്കരുത്. പരിശോധിക്കുക [Foundry മോഡൽ റിട്ടയർമെന്റ് ഷെഡ്യൂൾ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); പകരക്കാരൻ ഈ താരതമ്യത്തിന്റെ Mistral ലക്ഷ്യം നിലനിർത്തുകയും സ്ഥിരീകരിച്ച API കരാർ ഉണ്ടായിരിക്കുകയും വേണം.

## Mistral Small-ഉം Mistral Large-ഉം താരതമ്യം ചെയ്യൽ 

Mistral Small-ഉം Large-ഉം തമ്മിലുള്ള ലേറ്റൻസി വ്യത്യാസങ്ങൾ കാണാൻ താഴെയുള്ള സെല്ലുകൾ പ്രവർത്തിപ്പിക്കുക. 

പ്രതികരണ സമയങ്ങളിൽ 3–5 സെക്കൻഡിന്റെ വ്യത്യാസം കാണണം. ഒരേ പ്രോംപ്റ്റിലെ പ്രതികരണങ്ങളുടെ ദൈർഘ്യവും ശൈലിയും ശ്രദ്ധിക്കുക.  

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

Apache 2.0 License പ്രകാരം പുറത്തിറക്കിയ ഒരു ഓപ്പൺ മോഡലാണ് Mistral NeMo. 

Mistral-ന്റെ മുൻ ഓപ്പൺ സോഴ്‌സ് LLM ആയ Mistral 7B-യുടെ നവീകരിച്ച പതിപ്പായി ഇതിനെ കണക്കാക്കുന്നു. 

NeMo മോഡലിന്റെ മറ്റ് ചില സവിശേഷതകൾ: 

- *കൂടുതൽ കാര്യക്ഷമമായ ടോക്കണൈസേഷൻ:* സാധാരണയായി കൂടുതലായി ഉപയോഗിക്കുന്ന tiktoken-ന് പകരം ഈ മോഡൽ Tekken ടോക്കണൈസർ ഉപയോഗിക്കുന്നു. കൂടുതൽ ഭാഷകളിലും കോഡിലും മികച്ച പ്രകടനം സാധ്യമാക്കാൻ ഇത് സഹായിക്കുന്നു. 

- *ഫൈൻ-ട്യൂണിംഗ്:* അടിസ്ഥാന മോഡൽ ഫൈൻ-ട്യൂണിംഗിന് ലഭ്യമാണ്. ഫൈൻ-ട്യൂണിംഗ് ആവശ്യമായേക്കാവുന്ന ഉപയോഗസാഹചര്യങ്ങളിൽ ഇത് കൂടുതൽ വഴക്കം നൽകുന്നു. 

- *ഫംഗ്ഷൻ കോളിംഗ്:* ഫംഗ്ഷൻ കോളിംഗിനായി Mistral NeMo-യെ പരിശീലിപ്പിച്ചിട്ടുണ്ട്; അതായത്, ഒരു ടൂൾ പ്രവർത്തിപ്പിക്കാൻ ഈ മോഡലിന് നിങ്ങളുടെ കോഡിനോട് ആവശ്യപ്പെടാനാകും. നിങ്ങളുടെ റൺടൈമും ടൂൾ കോളുകൾ പിന്തുണയ്ക്കണം. ഈ അവലോകനത്തിൽ, NeMo-യുടെ CPU വകഭേദത്തിനുള്ള ഫംഗ്ഷൻ-ടൂൾ റിക്വസ്റ്റ് Foundry Local നിരസിച്ചു; അതിനാൽ ആദ്യം നിങ്ങളുടെ സ്വന്തം സജ്ജീകരണം പരീക്ഷിക്കുക.


### ടോക്കണൈസറുകൾ താരതമ്യം ചെയ്യൽ 

ഈ സാമ്പിളിൽ, Mistral Large-നെ അപേക്ഷിച്ച് Mistral NeMo ടോക്കണൈസേഷൻ എങ്ങനെ കൈകാര്യം ചെയ്യുന്നു എന്ന് പരിശോധിക്കാം. 

രണ്ട് സാമ്പിളുകളും ഒരേ പ്രോംപ്റ്റാണ് ഉപയോഗിക്കുന്നത്. മുൻ Mistral Large പതിപ്പുകൾ ഉപയോഗിച്ചിരുന്ന പഴയ SentencePiece ടോക്കണൈസറിനേക്കാൾ കുറച്ച് ടോക്കണുകൾ മാത്രം ആവശ്യമായ Tekken ടോക്കണൈസർ Mistral NeMo അവതരിപ്പിച്ചു. Mistral Large 3-ലും ഇപ്പോൾ Tekken ആണ് ഉപയോഗിക്കുന്നത്; അതിനാൽ രണ്ട് സാമ്പിളുകളും ഒരേ എണ്ണം ടോക്കണുകൾ നൽകണം. 

> **കുറിപ്പ്:** Microsoft Foundry മോഡൽ കാറ്റലോഗിൽ Mistral NeMo ഇനി ലഭ്യമല്ല. താഴെയുള്ള ടോക്കണൈസർ സാമ്പിളുകൾ പ്രാദേശികമായി പ്രവർത്തിപ്പിക്കുന്നത് `mistral-common` പാക്കേജാണ്; ഇത് ഓരോ മോഡലിന്റെയും ടോക്കണൈസർ ഫയൽ Hugging Face-ൽ നിന്ന് ഡൗൺലോഡ് ചെയ്യുന്നു. അതിനാൽ മോഡൽ ഡിപ്ലോയ്‌മെന്റോ API കീയോ ആവശ്യമില്ല.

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

## പഠനം ഇവിടെ അവസാനിക്കുന്നില്ല; യാത്ര തുടരുക

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, ഞങ്ങളുടെ [ജനറേറ്റീവ് AI പഠന ശേഖരം](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) പരിശോധിച്ച് ജനറേറ്റീവ് AI-യെക്കുറിച്ചുള്ള നിങ്ങളുടെ അറിവ് ഇനിയും വികസിപ്പിക്കുക!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->