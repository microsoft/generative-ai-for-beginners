# Mistral మోడళ్లతో నిర్మాణం 

## పరిచయం 

ఈ పాఠంలో ఇవి చర్చిస్తాము: 
- వివిధ Mistral మోడళ్లను పరిశీలించడం 
- ప్రతి మోడల్‌కు సంబంధించిన వినియోగ సందర్భాలు, పరిస్థితులను అర్థం చేసుకోవడం 
- ప్రతి మోడల్‌లోని ప్రత్యేక లక్షణాలను చూపించే కోడ్ నమూనాలను పరిశీలించడం. 

## Mistral మోడళ్లు 

ఈ పాఠంలో, మేము 3 విభిన్న Mistral మోడళ్లను పరిశీలిస్తాము: 
**Mistral Large**, **Mistral Small** మరియు **Mistral Nemo**. 

క్రింద ఉన్న హోస్ట్ చేసిన Mistral అభ్యాసాలను ఆరు నెలల సమీక్ష వ్యవధిలో ఉపయోగించాలంటే, వాటి జీవితచక్రాన్ని నవీకరించాలి. పరిశీలించిన తేదీ **11 డిసెంబర్ 2026**, `Mistral-Large-3` నాటికి ఇది previewలో ఉంది, దాని విరమణ తేదీ ప్రకటించబడలేదు; `mistral-small-2503` ఇది ఇప్పటికే నిలిపివేయబడింది మరియు విరమించబడేది **15 ఫిబ్రవరి 2027**. వినియోగానికి అమలు చేయడానికి ముందు [ప్రొవైడర్ జీవితచక్ర సమీక్షను](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) చూడండి.

అనుకూలమైన Mistral ప్రత్యామ్నాయం ధృవీకరించబడే వరకు జనరేషన్ మోడల్ ఎంపికలు మారవు. సూచించిన Small ప్రత్యామ్నాయం `mistralai-mistral-small-4-119b-2603`, నిర్వహిత కంప్యూట్‌ను ఉపయోగిస్తుంది. ఈ [నిర్వహిత కంప్యూట్ గైడ్](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) అదే `/openai/v1/` అభ్యర్థన ఆకృతిని వివరిస్తుంది, అయితే అభ్యర్థనల్లో తప్పనిసరిగా **డిప్లాయ్‌మెంట్ పేరు**, ఉపయోగించాలి; కేటలాగ్ మోడల్ ID కాదు. ఈ ఉమ్మడి API ఆకృతి, ఈ నిర్దిష్ట మోడల్ యొక్క సాంప్లింగ్ ప్రవర్తనను లేదా **11 జూన్ 2027**.

హోస్ట్ చేసిన అభ్యాసాన్ని తిరిగి ప్రారంభించడానికి, నిర్వహణాధికారి ఆమోదించిన Mistral మోడల్/వెర్షన్, రన్‌టైమ్ టెంప్లేట్, నిర్వహిత కంప్యూట్ యాక్సిలరేటర్ కోటా, ఇన్‌ఫరెన్స్ బడ్జెట్, అలాగే ఆ హోస్టింగ్ మార్గానికి సంబంధించిన జీవితచక్ర ఆధారాలు అవసరం. నిర్వహిత కంప్యూట్ కేటాయించిన యాక్సిలరేటర్లకు బిల్లింగ్ చేస్తుంది; ప్రస్తుత హోస్ట్ చేసిన ఆఫర్‌తో పోలిస్తే కంటెంట్ ఫిల్టరింగ్ బాధ్యతలు కూడా భిన్నంగా ఉంటాయి. పాత మోడల్ పేరును పనిచేయించే ఉద్దేశంతో మాత్రమే దీన్ని ఏర్పాటు చేయవద్దు. `mistral-large-4-latest` పరిశీలించిన షెడ్యూల్‌లో ఇది కూడా previewలో ఉంది, కాబట్టి ఆరు నెలల పాటు అందుబాటులో ఉండే ప్రత్యామ్నాయంగా దీన్ని డాక్యుమెంట్ చేయలేదు. స్థానిక NeMo/Large టోకెనైజర్ అభ్యాసాలు వేరు: హోస్ట్ చేసిన ఆఫర్ విరమించడం వల్ల డౌన్‌లోడ్ చేసిన టోకెనైజర్ ఫైళ్లు విరమించబడవు.

Foundry Local కేటలాగ్‌లో `mistral-nemo-12b-instruct`ఉంది. 11 డిసెంబర్ 2026న,
మేము దాని CPU వేరియంట్‌ను డౌన్‌లోడ్ చేశాము, దాని పరిమాణం `mistral-nemo-12b-instruct-generic-cpu:1` (సుమారు
7 GB), అలాగే Foundry Local CLI 0.14.0 మరియు runtime package 2.4.1తో పరీక్షించాము. ఇది
ఒక చిన్న ప్రాంప్ట్‌కు సమాధానమిచ్చింది, ఒక పదబంధాన్ని స్పానిష్‌లోకి అనువదించింది. మోడల్‌కు ఫంక్షన్ టూల్‌ను
అందించిన అభ్యర్థన సర్వర్ లోపంతో విఫలమైంది. కాబట్టి ఆ విడుదలలో ఈ వేరియంట్‌తో స్థానికంగా టూల్ కాలింగ్‌పై ఆధారపడవద్దు. ఈ చిన్న పరీక్షలు
Large మరియు
Small మధ్య పోలికను లేదా పూర్తి రిట్రీవల్ అభ్యాసాన్ని ధృవీకరించవు. ఈ/పూర్తి రిట్రీవల్ అభ్యాసాన్ని ధృవీకరించవు. ఈ
[స్థానిక అనుకూలత మ్యాట్రిక్స్](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
ఈ సామర్థ్య, జీవితచక్ర పరిమితులను వేరుగా చూపిస్తుంది.

> **గమనిక:** GitHub Models 2026 జూలై చివరలో విరమించబడింది, కాబట్టి ఈ పాఠంలో Microsoft Foundry Models ఉపయోగించబడుతుంది. వీటిని ఉపయోగించి AI మోడళ్లతో ప్రోటోటైప్ చేయడం గురించి మరిన్ని వివరాలు [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) లో చూడండి. 


## Mistral Large 3
Mistral Large 3 ప్రస్తుతం Mistral యొక్క ప్రధాన మోడల్; ఎంటర్‌ప్రైజ్ వినియోగం కోసం రూపొందించబడింది. Microsoft Foundryలో ఇది ఈ మోడల్ IDతో అందుబాటులో ఉంది `Mistral-Large-3`.

> **గమనిక:** ఈ పాఠం యొక్క మునుపటి సంచికల్లో Mistral Large 2 ఉపయోగించబడింది (`Mistral-large-2407`). ఆ మోడల్‌, దాని తర్వాత వచ్చిన మోడల్ `Mistral-large-2411` Microsoft Foundry నుంచి విరమించబడ్డాయి, కాబట్టి నమూనాలు ఇప్పుడు Mistral Large 3ను ఉపయోగిస్తున్నాయి.

మునుపటి Mistral Large సంచికలతో పోలిస్తే, ఈ మోడల్‌లో ఇవి ఉన్నాయి
-  పెద్ద సందర్భ విండో — గరిష్ఠంగా 256k టోకెన్లు
-  Apache 2.0 లైసెన్స్ కింద ఓపెన్ వెయిట్లు; స్పార్స్ Mixture-of-Expertsను ఉపయోగిస్తుంది (MoE) ఆర్కిటెక్చర్
-  బలమైన బహుభాషా పనితీరు — మద్దతు ఉన్న భాషలు: ఇంగ్లీష్, ఫ్రెంచ్, జర్మన్, స్పానిష్, ఇటాలియన్, పోర్చుగీస్, డచ్, రష్యన్, చైనీస్, జపనీస్, కొరియన్, అరబిక్, హిందీ.

ఈ లక్షణాల వల్ల, Mistral Large వీటిలో మెరుగ్గా పనిచేస్తుంది 
- *రిట్రీవల్ ఆగ్మెంటెడ్ జనరేషన్ (RAG)* — పెద్ద సందర్భ విండో కారణంగా
- *ఫంక్షన్ కాలింగ్* — ఈ మోడల్‌లో అంతర్నిర్మిత ఫంక్షన్ కాలింగ్ ఉంది. దీని ద్వారా బాహ్య టూల్స్, APIలతో అనుసంధానం సాధ్యమవుతుంది. ఈ కాల్‌లను సమాంతరంగా లేదా వరుసగా ఒకదాని తర్వాత ఒకటి చేయవచ్చు. 
- *కోడ్ జనరేషన్* — Python, Java, TypeScript, C++ కోడ్ జనరేషన్‌లో ఈ మోడల్ మెరుగ్గా పనిచేస్తుంది. 

### Mistral Large 3తో RAG ఉదాహరణ 

ఈ ఉదాహరణలో, ఒక టెక్స్ట్ డాక్యుమెంట్‌పై RAG పద్ధతిని అమలు చేయడానికి Mistral Large 3ను ఉపయోగిస్తున్నాము. ప్రశ్న కొరియన్‌లో రాయబడింది; కళాశాలకు వెళ్లే ముందు రచయిత చేసిన కార్యకలాపాల గురించి అడుగుతుంది. 

ఇది ఉపయోగిస్తుంది `text-embedding-3-small` (Azure సంచికను `1`) డాక్యుమెంట్, ప్రశ్న రెండింటికీ ఎంబెడ్డింగ్‌లను రూపొందించడానికి. ఒక **ఎంబెడ్డింగ్** అనేది టెక్స్ట్ అర్థాన్ని సూచించే సంఖ్యల జాబితా; FAISS ఈ జాబితాల్లో సారూప్య భాగాలను వెతుకుతుంది. ఇది హోస్ట్ చేసిన Cohere `embed-v-4-0` ఆఫర్‌కు బదులుగా వస్తుంది; అది విరమించబడేది **1 జూన్ 2027**, అయితే Mistral జనరేషన్ అభ్యాసంలో ఎలాంటి మార్పు ఉండదు.

ఎంబెడ్డింగ్ మోడల్‌ను అదే Foundry రిసోర్స్‌లో డిప్లాయ్ చేసి, `AZURE_INFERENCE_EMBEDDINGS_MODEL` ను దాని డిప్లాయ్‌మెంట్ పేరుకు సెట్ చేయండి. మొత్తం రిట్రీవల్ సెల్‌ను మళ్లీ అమలు చేసి **అన్ని** డాక్యుమెంట్, ప్రశ్న వెక్టర్లను మళ్లీ రూపొందించి, ఇండెక్స్‌ను పునర్నిర్మించండి. రెండు మోడళ్లు ఒకే సంఖ్యలో విలువలను రూపొందించినా, వాటి వెక్టర్లను పరస్పరం మార్చి ఉపయోగించలేరు. ఈ ఎంబెడ్డింగ్ మార్పు Mistral జనరేషన్ జీవితచక్ర అడ్డంకిని పరిష్కరించదు.

నమూనాలు Microsoft Foundry Models‌ను `openai` Python ప్యాకేజీ (`pip install openai`) ద్వారా, Foundry రిసోర్స్‌లోని OpenAI-అనుకూల `/openai/v1/` ఎండ్‌పాయింట్‌ను ఉపయోగించి పిలుస్తాయి. 

Mistral మోడల్‌కు పంపే ప్రాంప్ట్‌లో ప్రశ్నలతో పాటు, వాటికి సారూప్యంగా ఉన్న రిట్రీవ్ చేసిన భాగాలూ ఉంటాయి. ఆపై మోడల్ సహజ భాషలో సమాధానం ఇస్తుంది. 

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
Mistral Small అనేది Mistral మోడళ్ల కుటుంబంలోని మరో మోడల్; ఇది ప్రీమియర్/ఎంటర్‌ప్రైజ్ విభాగానికి చెందినది. పేరు సూచించినట్లుగా, ఇది ఒక చిన్న భాషా మోడల్ (SLM). Mistral Smallను ఉపయోగించడం వల్ల కలిగే ప్రయోజనాలు: 
- Mistral Large, NeMo వంటి Mistral LLMలతో పోలిస్తే తక్కువ ఖర్చు — ధర 80% తగ్గుతుంది
- తక్కువ లేటెన్సీ — Mistral LLMలతో పోలిస్తే వేగవంతమైన ప్రతిస్పందన
- అనువైనది — అవసరమైన వనరులపై తక్కువ పరిమితులతో వివిధ పరిసరాల్లో డిప్లాయ్ చేయవచ్చు. 


Mistral Small ఈ పనులకు అనువైనది: 
- సారాంశం, భావ విశ్లేషణ, అనువాదం వంటి టెక్స్ట్ ఆధారిత పనులు. 
- తక్కువ ఖర్చు కారణంగా తరచుగా అభ్యర్థనలు వచ్చే అప్లికేషన్‌లు 
- కోడ్ సమీక్ష, కోడ్ సూచనలు వంటి తక్కువ లేటెన్సీ కోడ్ పనులు 

> **జీవితచక్ర అడ్డంకి:** `mistral-small-2503` ఇది నిలిపివేయబడింది: **9 అక్టోబర్ 2026** మరియు విరమించబడేది **15 ఫిబ్రవరి 2027**. ఈ అభ్యాసం కోసం కొత్త డిప్లాయ్‌మెంట్‌ను ప్రారంభించవద్దు. దీన్ని చూడండి: [Foundry మోడల్ విరమణ షెడ్యూల్](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); ప్రత్యామ్నాయం ఈ పోలికలోని Mistral లక్ష్యాన్ని నిలబెట్టాలి, దాని API ఒప్పందం ధృవీకరించబడి ఉండాలి.

## Mistral Small, Mistral Largeల పోలిక 

Mistral Small, Largeల మధ్య లేటెన్సీ తేడాలను చూపించడానికి, క్రింది సెల్‌లను అమలు చేయండి. 

ప్రతిస్పందన సమయాల్లో 3–5 సెకన్ల తేడాను గమనించాలి. అదే ప్రాంప్ట్‌కు వచ్చిన సమాధానాల పొడవు, శైలిని కూడా గమనించండి.  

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

Mistral NeMo అనేది Apache 2.0 లైసెన్స్ కింద విడుదలైన ఓపెన్ మోడల్. 

ఇది Mistral నుంచి వచ్చిన మునుపటి ఓపెన్ సోర్స్ LLM అయిన Mistral 7Bకు అప్‌గ్రేడ్‌గా పరిగణించబడుతుంది. 

NeMo మోడల్‌లోని మరికొన్ని లక్షణాలు: 

- *మరింత సమర్థవంతమైన టోకెనైజేషన్:* సాధారణంగా ఉపయోగించే tiktokenకు బదులుగా ఈ మోడల్ Tekken టోకెనైజర్‌ను ఉపయోగిస్తుంది. దీనివల్ల మరిన్ని భాషలు, కోడ్‌లలో మెరుగైన పనితీరు లభిస్తుంది. 

- *ఫైన్‌ట్యూనింగ్:* బేస్ మోడల్ ఫైన్‌ట్యూనింగ్ కోసం అందుబాటులో ఉంది. ఫైన్‌ట్యూనింగ్ అవసరమయ్యే వినియోగ సందర్భాల్లో ఇది మరింత సౌలభ్యాన్ని అందిస్తుంది. 

- *ఫంక్షన్ కాలింగ్:* ఫంక్షన్ కాలింగ్ కోసం Mistral NeMoకు శిక్షణ ఇచ్చింది. అంటే, ఒక టూల్‌ను అమలు చేయమని మోడల్ మీ కోడ్‌ను అడగగలదు. మీ రన్‌టైమ్ కూడా టూల్ కాల్‌లకు మద్దతివ్వాలి. ఈ సమీక్షలో, NeMo CPU వేరియంట్‌కు చేసిన ఫంక్షన్-టూల్ అభ్యర్థనను Foundry Local తిరస్కరించింది; కాబట్టి ముందుగా మీ స్వంత సెటప్‌ను పరీక్షించండి.


### టోకెనైజర్‌ల పోలిక 

ఈ నమూనాలో, Mistral Largeతో పోలిస్తే Mistral NeMo టోకెనైజేషన్‌ను ఎలా నిర్వహిస్తుందో పరిశీలిస్తాము. 

రెండు నమూనాలూ ఒకే ప్రాంప్ట్‌ను తీసుకుంటాయి. మునుపటి Mistral Large సంచికలు ఉపయోగించిన పాత SentencePiece టోకెనైజర్‌తో పోలిస్తే, తక్కువ టోకెన్లు అవసరమయ్యే Tekken టోకెనైజర్‌ను Mistral NeMo పరిచయం చేసింది. Mistral Large 3 కూడా ఇప్పుడు Tekkenనే ఉపయోగిస్తుంది, కాబట్టి రెండు నమూనాలూ ఒకే సంఖ్యలో టోకెన్లను అందించాలి. 

> **గమనిక:** Microsoft Foundry మోడల్ కేటలాగ్‌లో Mistral NeMo ఇకపై అందుబాటులో లేదు. క్రింది టోకెనైజర్ నమూనాలు స్థానికంగా ఈ `mistral-common` ప్యాకేజీతో నడుస్తాయి. ఇది ప్రతి మోడల్ టోకెనైజర్ ఫైల్‌ను Hugging Face నుంచి డౌన్‌లోడ్ చేస్తుంది; అందువల్ల మోడల్ డిప్లాయ్‌మెంట్ లేదా API కీ అవసరం లేదు.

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

## నేర్చుకోవడం ఇక్కడితో ఆగదు; మీ ప్రయాణాన్ని కొనసాగించండి

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మా [జనరేటివ్ AI అభ్యాసాల సేకరణను](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) చూసి, మీ జనరేటివ్ AI పరిజ్ఞానాన్ని మరింత పెంచుకోండి!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->