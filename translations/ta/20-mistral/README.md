# Mistral மாடல்களுடன் உருவாக்குதல் 

## அறிமுகம் 

இந்தப் பாடத்தில் உள்ளடக்கப்படுபவை: 
- வெவ்வேறு Mistral மாடல்களை ஆராய்தல் 
- ஒவ்வொரு மாடலுக்குமான பயன்பாட்டு நிலைகளையும் சூழல்களையும் புரிந்துகொள்ளுதல் 
- ஒவ்வொரு மாடலின் தனித்துவமான அம்சங்களைக் காட்டும் குறியீட்டு எடுத்துக்காட்டுகளை ஆராய்தல். 

## Mistral மாடல்கள் 

இந்தப் பாடத்தில், 3 வெவ்வேறு Mistral மாடல்களை ஆராய்வோம்: 
**Mistral Large**, **Mistral Small** மற்றும் **Mistral Nemo**. 

கீழே உள்ள ஹோஸ்ட் செய்யப்பட்ட Mistral பயிற்சிகளை, ஆறு மாத மதிப்பாய்வுக் காலம் முழுவதும் பயன்படுத்துவதற்கு முன், அவற்றின் வாழ்க்கைச்சுழற்சி புதுப்பிக்கப்பட வேண்டும். 2026 **டிசம்பர் 11 அன்று**, `Mistral-Large-3` முன்னோட்ட நிலையில் உள்ளது; வெளியீட்டை நிறுத்தும் தேதி அறிவிக்கப்படவில்லை, மேலும் `mistral-small-2503` ஏற்கனவே பயன்பாட்டிலிருந்து நீக்கப்பட்டுள்ளது; இதன் பயன்பாடு நிறுத்தப்படும் தேதி **பிப்ரவரி 15, 2027**. பயன்படுத்துவதற்கு முன் [வழங்குநரின் வாழ்க்கைச்சுழற்சி மதிப்பாய்வைப்](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) பார்க்கவும்.

இணக்கமான Mistral மாற்று உறுதிப்படுத்தப்படும் வரை, உருவாக்க மாடல் தேர்வுகள் மாறாமல் இருக்கும். பரிந்துரைக்கப்படும் Small மாற்றான `mistralai-mistral-small-4-119b-2603`ஆனது, நிர்வகிக்கப்படும் கணிப்பீட்டைப் பயன்படுத்துகிறது. இந்த [நிர்வகிக்கப்படும் கணிப்பீட்டு வழிகாட்டி](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) அதே `/openai/v1/` கோரிக்கை வடிவத்தை ஆவணப்படுத்துகிறது; ஆனால் கோரிக்கைகளில் பட்டியல் மாடல் ID-க்கு பதிலாக ஒரு **பணியமர்த்தல் பெயரைப்**, பயன்படுத்த வேண்டும். பகிரப்பட்ட API வடிவம், இந்தக் குறிப்பிட்ட மாடலின் மாதிரி எடுக்கும் நடத்தை அல்லது ஆதரவு **ஜூன் 11, 2027**.

ஹோஸ்ட் செய்யப்பட்ட பயிற்சியைத் தொடரச் செய்ய, பராமரிப்பாளர் ஒருவர் அங்கீகரிக்கப்பட்ட Mistral மாடல்/பதிப்பையும் இயக்கநேர வார்ப்புருவையும், நிர்வகிக்கப்படும் கணிப்பீட்டுக்கான முடுக்கி ஒதுக்கீட்டையும், ஊகிப்புக் கணிப்பீட்டு நிதியையும், அந்த ஹோஸ்டிங் முறைக்கான வாழ்க்கைச்சுழற்சி ஆதாரத்தையும் வழங்க வேண்டும். நிர்வகிக்கப்படும் கணிப்பீட்டில் ஒதுக்கப்பட்ட முடுக்கிகளுக்குக் கட்டணம் விதிக்கப்படும்; மேலும் தற்போதைய ஹோஸ்ட் செய்யப்பட்ட சேவையைவிட உள்ளடக்க வடிகட்டலுக்கான பொறுப்புகளும் வேறுபடும். பழைய மாடல் பெயரைச் செயல்பட வைப்பதற்காக மட்டும் இதை ஒதுக்க வேண்டாம். `mistral-large-4-latest` குறிப்பிட்ட அட்டவணையில் இதுவும் முன்னோட்ட நிலையிலேயே உள்ளது; எனவே ஆறு மாதங்களுக்கு ஆவணப்படுத்தப்பட்ட மாற்றாக இது இல்லை. உள்ளக NeMo/Large tokenizer பயிற்சிகள் தனித்தவை: ஹோஸ்ட் செய்யப்பட்ட சேவையின் பயன்பாடு நிறுத்தப்படுவது, பதிவிறக்கப்பட்ட tokenizer கோப்புகளின் பயன்பாடு நிறுத்தப்படுவதைக் குறிக்காது.

Foundry Local பட்டியலில் `mistral-nemo-12b-instruct`உள்ளது. 2026 டிசம்பர் 11 அன்று,
அதன் CPU மாறுபாட்டைப் பதிவிறக்கி, `mistral-nemo-12b-instruct-generic-cpu:1` (சுமார்
7 GB)அளவுள்ளதை Foundry Local CLI 0.14.0 மற்றும் runtime package 2.4.1 ஆகியவற்றுடன் சோதித்தோம். அது
ஒரு குறுகிய கட்டளைக்குப் பதிலளித்ததுடன், ஒரு சொற்றொடரை ஸ்பானிஷ் மொழிக்கும் மொழிபெயர்த்தது. மாடலுக்கு ஒரு செயல்பாட்டுக் கருவியை
வழங்கிய கோரிக்கை சேவையகப் பிழையுடன் தோல்வியடைந்தது; எனவே அந்த வெளியீட்டில் இந்த மாறுபாட்டின் உள்ளக கருவி அழைப்பை நம்ப வேண்டாம். இந்தக் குறுகிய சோதனைகள்
Large மற்றும்
Small இடையிலான ஒப்பீட்டையோ முழுமையான மீட்டெடுப்புப் பயிற்சியையோ/சரிபார்க்கவில்லை. இந்த
[உள்ளக இணக்கத்தன்மை அட்டவணை](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
இந்தத் திறன் மற்றும் வாழ்க்கைச்சுழற்சி வரம்புகளைத் தனித்தனியாகக் குறிப்பிடுகிறது.

> **குறிப்பு:** GitHub Models 2026 ஜூலை இறுதியில் பயன்பாட்டிலிருந்து நீக்கப்பட்டது; எனவே இந்தப் பாடம் Microsoft Foundry Models-ஐப் பயன்படுத்துகிறது. செயற்கை நுண்ணறிவு மாடல்களைக் கொண்டு முன்மாதிரி உருவாக்க [Microsoft Foundry Models-ஐ](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) எப்படிப் பயன்படுத்துவது என்பது பற்றிய கூடுதல் விவரங்கள் இங்கே உள்ளன. 


## Mistral Large 3
Mistral Large 3 தற்போது Mistral-இன் முதன்மை மாடலாகும்; நிறுவனப் பயன்பாட்டிற்காக வடிவமைக்கப்பட்டுள்ளது. Microsoft Foundry-இல், மாடல் ID-ஐப் பயன்படுத்தி இது கிடைக்கிறது `Mistral-Large-3`.

> **குறிப்பு:** இந்தப் பாடத்தின் முந்தைய பதிப்புகள் Mistral Large 2-ஐப் பயன்படுத்தின (`Mistral-large-2407`). அந்த மாடலும் அதன் வாரிசும் `Mistral-large-2411` Microsoft Foundry-இலிருந்து பயன்பாட்டிலிருந்து நீக்கப்பட்டுவிட்டன; எனவே இப்போது எடுத்துக்காட்டுகள் Mistral Large 3-ஐப் பயன்படுத்துகின்றன.

முந்தைய Mistral Large பதிப்புகளுடன் ஒப்பிடும்போது, இந்த மாடல் வழங்குபவை:
-  பெரிய சூழல் சாளரம் - 256k டோக்கன்கள் வரை
-  Apache 2.0 License-இன் கீழ் திறந்த எடைகள்; சிதறிய Mixture-of-Experts (MoE) கட்டமைப்பைப் பயன்படுத்துகிறது
-  வலுவான பன்மொழிச் செயல்திறன் - மொழிகளில் ஆங்கிலம், பிரெஞ்சு, ஜெர்மன், ஸ்பானிஷ், இத்தாலியன், போர்ச்சுகீஸ், டச்சு, ரஷ்யன், சீனம், ஜப்பானியம், கொரியன், அரபி, இந்தி ஆகியவை அடங்கும்.

இந்த அம்சங்களால், Mistral Large சிறப்பாகச் செயல்படுபவை: 
- *மீட்டெடுப்புடன் கூடிய உருவாக்கம் (RAG)* - பெரிய சூழல் சாளரத்தின் காரணமாக
- *செயல்பாட்டு அழைப்பு* - இந்த மாடலில் உள்ளமைந்த செயல்பாட்டு அழைப்பு உள்ளது; இது வெளிப்புறக் கருவிகள் மற்றும் API-களுடன் ஒருங்கிணைக்க உதவுகிறது. இந்த அழைப்புகளை இணையாகவோ, ஒன்றன்பின் ஒன்றாக வரிசையாகவோ செய்யலாம். 
- *குறியீடு உருவாக்கம்* - Python, Java, TypeScript மற்றும் C++ குறியீடுகளை உருவாக்குவதில் இந்த மாடல் சிறந்து விளங்குகிறது. 

### Mistral Large 3-ஐப் பயன்படுத்தும் RAG எடுத்துக்காட்டு 

இந்த எடுத்துக்காட்டில், உரை ஆவணத்தில் RAG முறையைச் செயல்படுத்த Mistral Large 3-ஐப் பயன்படுத்துகிறோம். கேள்வி கொரிய மொழியில் எழுதப்பட்டுள்ளது; கல்லூரிக்குச் செல்வதற்கு முன் ஆசிரியர் செய்த செயல்பாடுகள் என்ன என்று கேட்கிறது. 

இது `text-embedding-3-small` (Azure பதிப்பைப் `1`) பயன்படுத்தி ஆவணத்திற்கும் கேள்விக்கும் உட்பொதிவுகளை உருவாக்குகிறது. ஒரு **உட்பொதிவு** என்பது உரையின் பொருளைக் குறிக்கும் எண்களின் பட்டியல்; FAISS அந்தப் பட்டியல்களில் ஒத்த பத்திகளைத் தேடுகிறது. இது ஹோஸ்ட் செய்யப்பட்ட Cohere `embed-v-4-0` சேவைக்குப் பதிலாகப் பயன்படுத்தப்படுகிறது; அந்தச் சேவை நிறுத்தப்படும் தேதி **ஜூன் 1, 2027**, ஆகும்; Mistral உருவாக்கப் பயிற்சியில் எந்த மாற்றமும் செய்யப்படாது.

உட்பொதிவு மாடலை அதே Foundry வளத்தில் பணியமர்த்தி, `AZURE_INFERENCE_EMBEDDINGS_MODEL` அதை அதன் பணியமர்த்தல் பெயராக அமைக்கவும். முழு மீட்டெடுப்பு கலத்தையும் மீண்டும் இயக்கி, **அனைத்து** ஆவண மற்றும் வினவல் திசையன்களையும் மீண்டும் உருவாக்கி, குறியீட்டை மறுகட்டமைக்கவும். இரண்டு மாடல்கள் ஒரே எண்ணிக்கையிலான மதிப்புகளை உருவாக்கினாலும், அவற்றின் திசையன்களை ஒன்றுக்கொன்று மாற்றாகப் பயன்படுத்த முடியாது. இந்த உட்பொதிவு மாற்றம், Mistral உருவாக்கத்தின் வாழ்க்கைச்சுழற்சித் தடையைத் தீர்க்காது.

எடுத்துக்காட்டுகள் Microsoft Foundry Models-ஐ `openai` Python package (`pip install openai`) மூலம், Foundry வளத்தின் OpenAI-உடன் இணக்கமான `/openai/v1/` endpoint-ஐப் பயன்படுத்தி அழைக்கின்றன. 

Mistral மாடலுக்கு அனுப்பப்படும் கட்டளையில், கேள்விகளும் அவற்றுடன் ஒத்த மீட்டெடுக்கப்பட்ட துண்டுகளும் சேர்க்கப்பட்டுள்ளன. பின்னர் மாடல் இயல்பான மொழியில் பதிலை வழங்குகிறது. 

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
Mistral Small என்பது Mistral மாடல் குடும்பத்தின் மற்றொரு மாடல்; இது முதன்மை/நிறுவனப் பிரிவின் கீழ் வருகிறது. பெயர் குறிப்பிடுவது போல, இது ஒரு சிறிய மொழி மாடல் (SLM)ஆகும். Mistral Small-ஐப் பயன்படுத்துவதன் நன்மைகள்: 
- Mistral Large மற்றும் NeMo போன்ற Mistral LLM-களுடன் ஒப்பிடும்போது செலவு குறைவு - விலையில் 80% குறைவு
- குறைந்த தாமதம் - Mistral-இன் LLM-களுடன் ஒப்பிடும்போது விரைவான பதில்
- நெகிழ்வானது - தேவையான வளங்கள் மீது குறைவான கட்டுப்பாடுகளுடன் வெவ்வேறு சூழல்களில் பணியமர்த்தலாம். 


Mistral Small சிறப்பாகப் பயன்படுவது: 
- சுருக்கம், உணர்வு பகுப்பாய்வு மற்றும் மொழிபெயர்ப்பு போன்ற உரை சார்ந்த பணிகளுக்கு. 
- செலவுத் திறன் காரணமாக அடிக்கடி கோரிக்கைகள் வரும் பயன்பாடுகளுக்கு 
- மதிப்பாய்வு மற்றும் குறியீட்டுப் பரிந்துரைகள் போன்ற குறைந்த தாமதக் குறியீட்டுப் பணிகளுக்கு 

> **வாழ்க்கைச்சுழற்சித் தடை:** `mistral-small-2503` பயன்பாட்டிலிருந்து நீக்கப்பட்ட தேதி **அக்டோபர் 9, 2026** மற்றும் பயன்பாடு நிறுத்தப்படும் தேதி **பிப்ரவரி 15, 2027**. இந்தப் பயிற்சிக்காகப் புதிய பணியமர்த்தலைத் தொடங்க வேண்டாம். இதைப் பார்க்கவும்: [Foundry மாடல் பயன்பாடு நிறுத்த அட்டவணை](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); மாற்று மாடல் இந்த ஒப்பீட்டின் Mistral நோக்கத்தைப் பாதுகாத்து, உறுதிப்படுத்தப்பட்ட API ஒப்பந்தத்தைக் கொண்டிருக்க வேண்டும்.

## Mistral Small மற்றும் Mistral Large-ஐ ஒப்பிடுதல் 

Mistral Small மற்றும் Large இடையிலான தாமத வேறுபாடுகளைக் காண, கீழே உள்ள கலங்களை இயக்கவும். 

பதில் நேரங்களில் 3-5 வினாடிகள் வேறுபாடு இருக்க வேண்டும். அதே கட்டளைக்கான பதில்களின் நீளத்தையும் நடையையும் கவனிக்கவும்.  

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

Mistral NeMo என்பது Apache 2.0 License-இன் கீழ் வெளியிடப்பட்ட திறந்த மாடலாகும். 

Mistral-இன் முந்தைய திறந்த மூல LLM-ஆன Mistral 7B-இன் மேம்படுத்தப்பட்ட வடிவமாக இது கருதப்படுகிறது. 

NeMo மாடலின் பிற அம்சங்கள்: 

- *மேலும் திறமையான டோக்கனைசேஷன்:* பொதுவாகப் பயன்படுத்தப்படும் tiktoken-க்குப் பதிலாக இந்த மாடல் Tekken tokenizer-ஐப் பயன்படுத்துகிறது. இதனால் அதிகமான மொழிகளிலும் குறியீட்டிலும் சிறந்த செயல்திறன் கிடைக்கிறது. 

- *நுணுக்கப் பயிற்சி:* அடிப்படை மாடலை நுணுக்கப் பயிற்சிக்குப் பயன்படுத்தலாம். இதனால் நுணுக்கப் பயிற்சி தேவைப்படும் பயன்பாட்டு நிலைகளில் கூடுதல் நெகிழ்வுத்தன்மை கிடைக்கிறது. 

- *செயல்பாட்டு அழைப்பு:* Mistral, செயல்பாட்டு அழைப்புக்காக NeMo-வைப் பயிற்றுவித்தது; இதன் பொருள், ஒரு கருவியை இயக்குமாறு மாடல் உங்கள் குறியீட்டைக் கேட்கலாம். உங்கள் இயக்கநேரமும் கருவி அழைப்புகளை ஆதரிக்க வேண்டும். இந்த மதிப்பாய்வில், NeMo CPU மாறுபாட்டுக்கான செயல்பாட்டுக் கருவி கோரிக்கையை Foundry Local நிராகரித்தது; எனவே உங்கள் அமைப்பை முதலில் சோதிக்கவும்.


### டோக்கனைசர்களை ஒப்பிடுதல் 

இந்த எடுத்துக்காட்டில், Mistral Large-உடன் ஒப்பிடும்போது Mistral NeMo டோக்கனைசேஷனை எவ்வாறு கையாள்கிறது என்பதைப் பார்ப்போம். 

இரண்டு எடுத்துக்காட்டுகளும் ஒரே கட்டளையைப் பயன்படுத்துகின்றன. முந்தைய Mistral Large பதிப்புகளில் பயன்படுத்தப்பட்ட பழைய SentencePiece tokenizer-ஐவிடக் குறைவான டோக்கன்கள் தேவைப்படும் Tekken tokenizer-ஐ Mistral NeMo அறிமுகப்படுத்தியது. Mistral Large 3-லும் இப்போது Tekken பயன்படுத்தப்படுகிறது; எனவே இரண்டு எடுத்துக்காட்டுகளும் ஒரே எண்ணிக்கையிலான டோக்கன்களை வழங்க வேண்டும். 

> **குறிப்பு:** Microsoft Foundry மாடல் பட்டியலில் Mistral NeMo இனி வழங்கப்படுவதில்லை. கீழே உள்ள tokenizer எடுத்துக்காட்டுகள், ஒவ்வொரு மாடலின் tokenizer கோப்பையும் Hugging Face-இலிருந்து பதிவிறக்கும் `mistral-common` package-ஐக் கொண்டு உள்ளகமாக இயங்குகின்றன; எனவே அவற்றுக்கு மாடல் பணியமர்த்தலோ API விசையோ தேவையில்லை.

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

## கற்றல் இத்துடன் முடிவதில்லை; உங்கள் பயணத்தைத் தொடருங்கள்

இந்தப் பாடத்தை முடித்த பிறகு, எங்கள் [உருவாக்கும் AI கற்றல் தொகுப்பைப்](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) பார்த்து, உருவாக்கும் AI பற்றிய உங்கள் அறிவை மேலும் வளர்த்துக்கொள்ளுங்கள்!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->