# ಮಿಸ್ಟ್ರಾಲ್ ಮಾದರಿಗಳೊಂದಿಗೆ ನಿರ್ಮಾಣ 

## ಪರಿಚಯ 

ಈ ಪಾಠದಲ್ಲಿ ನಾವು ಚರ್ಚಿಸುವುದು: 
- ವಿಭಿನ್ನ ಮಿಸ್ಟ್ರಾಲ್ ಮಾದರಿಗಳನ್ನು ಅನ್ವೇಷಿಸುವುದು 
- ಪ್ರತಿ ಮಾದರಿಗಾಗಿ ಬಳಸಲು ಸಾಧ್ಯವಾಗುವ ಸಂದರ್ಭಗಳು ಮತ್ತು ಸನ್ನಿವೇಶಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು 
- ಪ್ರತಿ ಮಾದರಿಯ ವಿಶಿಷ್ಟ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ತೋರಿಸುವ ಸಂಕೇತ ಉದಾಹರಣೆಗಳನ್ನು ಅನ್ವೇಷಿಸುವುದು. 

## ಮಿಸ್ಟ್ರಾಲ್ ಮಾದರಿಗಳು 

ಈ ಪಾಠದಲ್ಲಿ, ನಾವು 3 ವಿಭಿನ್ನ ಮಿಸ್ಟ್ರಾಲ್ ಮಾದರಿಗಳನ್ನು ಅನ್ವೇಷಿಸುವೆವು: 
**ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್**, **ಮಿಸ್ಟ್ರಾಲ್ ಸ್ಮಾಲ್** ಮತ್ತು **ಮಿಸ್ಟ್ರಾಲ್ ನೇಮೊ**. 

ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ ಮತ್ತು ಮಿಸ್ಟ್ರಾಲ್ ಸ್ಮಾಲ್ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ನಲ್ಲಿ ಲಭ್ಯವಿದ್ದು, ನಿಮ್ಮ ಆಜುರ್ ಚಂದಾದಾರಿಕೆಯಲ್ಲಿ ಪಾವತಿಸಬಹುದಾದ ಸೇವೆಯಾಗಿ ಬಿಲ್ ಮಾಡಲಾಗುತ್ತದೆ. ಮಿಸ್ಟ್ರಾಲ್ ನೇಮೊಗಿನ ಎಫ್ಐ ಸಂಗ್ರಹ ಈಗ ಫೌಂಡ್ರಿಯಲ್ಲಿ ಲಭ್ಯವಿಲ್ಲ, ಆದ್ದರಿಂದ ಈ ಪಾಠ ಅದರ ಟೋಕನೈಜರ್ ಅನ್ನು ಮಾತ್ರ ಬಳಕೆ ಮಾಡುತ್ತದೆ, ಇದು ಲೊಕಲ್‌ನಲ್ಲಿ ಎಪಿಐ ಕರೆ ಇಲ್ಲದೆ ಓಡುತ್ತದೆ.

> **ಗಮನಿಸಿ:** ಗಿಥಬ್ ಮಾದರಿಗಳನ್ನು ಜುಲೈ 2026 ಕೊನೆಯಾಗಿ ನಿವೃತ್ತಿ ಮಾಡಲಾಯಿತು, ಆದ್ದರಿಂದ ಈ ಪಾಠ ಮೈಕ್ರೋಸಾಫ್ಟ್ ಫೌಂಡ್ರಿ ಮಾದರಿಗಳನ್ನು ಬಳಕೆಮಾಡುತ್ತದೆ. AI ಮಾದರಿಗಳೊಂದಿಗೆ ಪ್ರೋಟೋಟೈಪ್ ಮಾಡಲು [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ಬಳಕೆ ದಕ್ಷಿಣ ವಿವರಗಳಿವೆ. 


## ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ 3
ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ 3 ಪ್ರಸ್ತುತ ಮಿಸ್ಟ್ರಾಲ್‌ನ ಪ್ರಮುಖ ಮಾದರಿ ಮತ್ತು ಸಂಸ್ಥೆಗಳ ಬಳಕೆಗೆ ವಿನ್ಯಾಸಗೊಳಿಸಲಾಗಿದೆ. ಮೈಕ್ರೋಸಾಫ್ಟ್ ಫೌಂಡ್ರಿಯಲ್ಲಿ ಇದು ಮಾದರಿ ಐಡಿ `Mistral-Large-3` ನಲ್ಲಿ ಲಭ್ಯವಿದೆ.

> **ಗಮನಿಸಿ:** ಈ ಪಾಠದ ಮುಂಚಿನ ಆವೃತ್ತಿಗಳು ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ 2 (`Mistral-large-2407`) ಬಳಸಿ ಬಂದವು. ಆ ಮಾದರಿ ಮತ್ತು ಅದರ ಮುಂದಿನ ಮಾದರಿ `Mistral-large-2411` ಫೌಂಡ್ರಿಯಿಂದ ನಿವೃತ್ತಿ ಮಾಡಲಾದವು, ಆದ್ದರಿಂದ ಈಗಿನ ಉದಾಹರಣೆಗಳು ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ 3 ಬಳಕೆ ಮಾಡುತ್ತವೆ.

ಮೊದಲುಗಿನ ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ ಆವೃತ್ತಿಗಳಿಗಿಂತ, ಈ ಮಾದರಿ ಈ ಗುಣಲಕ್ಷಣಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ
-  ದೊಡ್ಡ ಪಠ್ಯ ಸಂಧರ್ಭ ವಿಂಡೋ - 256k ಟೋಕನ್ಗಳವರೆಗೆ
-  ಆಪಾಚಿ 2.0 ಪರವಾನಿಗೆ ಅಡಿಯಲ್ಲಿ ತೆರೆಯುವ ತೂಕಗಳು, ಸ್ಪಾರ್ಸ್ ಮಿಶ್ರಣ-ನಿಪುಣತೆ (MoE) ವಾಸ್ತುಶಿಲ್ಪ ಬಳಕೆ
-  ಬಲವಾದ ಬಹುಭಾಷಾ ಪ್ರದರ್ಶನ - ಭಾಷೆಗಳು: ಇಂಗ್ಲೀಷ್, ಫ್ರೆಂಚ್, ಜರ್ಮನ್, ಸ್ಪ್ಯಾನಿಷ್, ಇಟಾಲಿಯನ್, ಪೋರ್ತುಗೀಸ್, ಡಚ್, ರಷ್ಯನ್, ಚೈನೀಸ್, ಜಪಾನೀಸ್, ಕೊರಿಯನ್, ಅರೆಬಿಕ್, ಮತ್ತು ಹಿಂದಿ.

ಈ ವೈಶಿಷ್ಟ್ಯಗಳೊಂದಿಗೆ, ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ ಈ ಕಾರ್ಯಗಳಲ್ಲಿ ಅತ್ಯುತ್ತಮವಾಗಿದೆ 
- *ರಿಟ್ರೀವಲ್ ಆಗರ್ಮೆಂಟೆಡ್ ಜನರೆಷನ್ (RAG)* - ದೊಡ್ಡ ಪಠ್ಯ ಸಂಧರ್ಭ ವಿಂಡೋ ಕಾರಣದಿಂದ
- *ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್* - ಈ ಮಾದರಿಯಲ್ಲಿ ನೈಜ ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಇದೆ, ಇದು ಬಾಹ್ಯ ಉಪಕರಣಗಳು ಮತ್ತು ಎಪಿಐಗಳೊಂದಿಗೆ ಸಂಯೋಜಿಸುವುದಕ್ಕೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ. ಈ ಕರೆಗಳನ್ನು ಸರಣಿಯಾಗಿ ಅಥವಾ ಸಮಂತರವಾಗಿ ಮಾಡಬಹುದು. 
- *ಕೋಡ್ ಜನರೆಷನ್* - ಪೈಥಾನ್, ಜಾವಾ, ಟೈಪ್‌ಸ್ಕ್ರಿಪ್ಟ್ ಮತ್ತು C++ ಜನರೆಷನ್‌ನಲ್ಲಿ ಈ ಮಾದರಿ ವಿಶಿಷ್ಟವಾಗಿದೆ. 

### ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ 3 ಬಳಸಿ RAG ಉದಾಹರಣೆ 

ಈ ಉದಾಹರಣೆಯಲ್ಲಿ, ನಾವು ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ 3 ಬಳಸಿ ಪಠ್ಯ ದಾಖಲೆ ಮೇಲೆ RAG ಮಾದರಿಯನ್ನು ಬಳಸುತ್ತಿದ್ದೇವೆ. ಪ್ರಶ್ನೆ ಕೊರಿಯನ್ ಭಾಷೆಯಲ್ಲಿ ಬರೆದಿದ್ದು, ಲೇಖಕ ಕಾಲೇಜಿಗೆ ಹೋಗುವ ಮೊದಲು ಏನು ಮಾಡುತ್ತಿದ್ದರು ಎಂದು ಕೇಳುತ್ತದೆ. 

ಇದು ಪಠ್ಯ ದಾಖಲೆ ಮತ್ತು ಪ್ರಶ್ನೆಯ ಎರಡೂ ಎम्बೆಡ್ಡಿಂಗ್‌ಗಳನ್ನು ಸೃಷ್ಟಿಸಲು Cohere Embed v4 ಮಾದರಿಯನ್ನು (`embed-v-4-0`) ಬಳಸುತ್ತದೆ. ಈ ಮಾದರಿ faiss ಪೈಥಾನ್ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ವೆಕ್ಟರ್ ಸ್ಟೋರ್ ಆಗಿ ಉಪಯೋಗಿಸುತ್ತಿದೆ. 

ಉದಾಹರಣೆಗಳು Microsoft Foundry Models ಅನ್ನು `openai` ಪೈಥಾನ್ ಪ್ಯಾಕೇಜ್ (`pip install openai`) ಮೂಲಕ Foundry ಸಂಪನ್ಮೂಲದ OpenAI-ಅನುಕೂಲಕರ `/openai/v1/` ಎಂಡ್ಪಾಯಿಂಟ್ ಮೂಲಕ ಕರೆ ಮಾಡುತ್ತವೆ. 

ಮಿಸ್ಟ್ರಾಲ್ ಮಾದರಿಗೆ ಕಳುಹಿಸಿದ ಪ್ರಾಂಪ್ಟಿನಲ್ಲಿ ಪ್ರಶ್ನೆಗಳು ಮತ್ತು ಪ್ರಶ್ನೆಯ ಸಮಾನವಾದ ಪುಟಗಳಿಗೆ ಪಡೆದ ಕಡಲೆಗಳೂ ಸೇರಿವೆ. ನಂತರ ಮಾದರಿ ಸಹಜ ಭಾಷೆಯಲ್ಲಿ ಪ್ರತಿಕ್ರಿಯೆ ನೀಡುತ್ತದೆ. 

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

## ಮಿಸ್ಟ್ರಾಲ್ ಸ್ಮಾಲ್ 
ಮಿಸ್ಟ್ರಾಲ್ ಸ್ಮಾಲ್ ಮಿಸ್ಟ್ರಾಲ್ ಕುಟುಂಬದ ಮತ್ತೊಂದು ಮಾದರಿ, ಪ್ರೀಮಿಯರ್/ಎಂಟರ್ಪ್ರائز ವರ್ಗದ ներಗಿರುವುದಾಗಿ. ಹೆಸರಿನಿಂದಲೇ ಸ್ಪಷ್ಟವಾಗುವುದೆಂದರೆ, ಇದು ಸಣ್ಣ ಭಾಷಾ ಮಾದರಿ (SLM). ಮಿಸ್ಟ್ರಾಲ್ ಸ್ಮಾಲ್ ಬಳಕೆಯ ಪ್ರಯೋಜನಗಳು: 
- ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ ಮತ್ತು ನೇಮೊ ಮಾದರಿಗಳಿಗಿಂತ ವೆಚ್ಚ ಸೇಮ್‌ವಿರುವುದು - 80% ಬೆಲೆ ಇಳಿವು
- ಕಡಿಮೆ ನಿರಂತರಿಕ - ಮಿಸ್ಟ್ರಾಲ್ LLMsಗಿಂತ ವೇಗವಾದ ಪ್ರತಿಕ್ರಿಯೆ
- ಲವಚಿಕ - ಬೇಕಾದ ಸಂಪನ್ಮೂಲಗಳಲ್ಲಿ ಕಡಿಮೆ ನಿರ್ಬಂಧಗಳೊಂದಿಗೆ ವಿಭಿನ್ನ ಪರಿಸರಗಳಲ್ಲಿ ನಿಯೋಜಿಸಬಹುದಾದುದು. 


ಮಿಸ್ಟ್ರಾಲ್ ಸ್ಮಾಲ್ ಕೆಳಗಿನ ವೇದಿಕೆಗಳಿಗೆ ಉತ್ತಮ: 
- ಪಠ್ಯ ಆಧಾರಿತ ಕಾರ್ಯಗಳು: ಸಾರಾಂಶ, ಭಾವ ವಿಶ್ಲೇಷಣೆ ಮತ್ತು ಅನುವಾದ. 
- ನಿತ್ಯ ವಿನಂತಿಗಳು ಇರುವ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು, ವೆಚ್ಚದ ಪರಿಗಣನೆಗೆ ಅನುಕೂಲಕರ 
- ಕಡಿಮೆ ನಿರಂತರಿತತೆ ಹೊಂದಿರುವ ಕೋಡ್ ಕಾರ್ಯಗಳು, ವಿಮರ್ಶೆ ಮತ್ತು ಕೋಡ್ ಸಲಹೆಗಳು 

> **ಗಮನಿಸಿ:** ಮೂಲ `Mistral-small` ಮಾದರಿ ಮೈಕ್ರೋಸಾಫ್ಟ್ ಫೌಂಡ್ರಿಯಿಂದ ನಿವೃತ್ತಿ ಮಾಡಲಾಗಿದೆ. ಉದಾಹರಣೆಗಳು `mistral-small-2503` (ಮಿಸ್ಟ್ರಾಲ್ ಸ್ಮಾಲ್ 3.1) ಬಳಕೆ ಮಾಡುತ್ತವೆ. ಮಾದರಿಗಳು ಕಾಲಾನುಕ್ರಮದಲ್ಲಿ ನಿವೃತ್ತಿ ಮಾಡಲಾಗುತ್ತವೆ, ಆದ್ದರಿಂದ [Foundry model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) ಪರಿಶೀಲಿಸಿ, ನಿಮ್ಮ ಫೌಂಡ್ರಿ ಕ್ಯಾಟಲೋಗಿನಲ್ಲಿ ಲಭ್ಯವಿರುವ ಹೊಸತಾದ ಮಿಸ್ಟ್ರಾಲ್ ಸ್ಮಾಲ್ ಅನ್ನು ಬಳಸಿ, ಈ ಮಾದರಿ ನಿವೃತ್ತಿ ಮಾಡಲಾಗಿದೆ ಎಂದಾದರೆ.

## ಮಿಸ್ಟ್ರಾಲ್ ಸ್ಮಾಲ್ ಮತ್ತು ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ ನಡುವಣ ಹೋಲಿಕೆ 

ಮಿಸ್ಟ್ರಾಲ್ ಸ್ಮಾಲ್ ಮತ್ತು ಲಾರ್ಜ್ ನಡುವೆ ನಿರಂತರಿಕ ವ್ಯತ್ಯಾಸಗಳನ್ನು ತೋರಿಸಲು ಕೆಳಗಿನ ಸೆಲ್‌ಗಳನ್ನು ಓಡಿಸಿ. 

3-5 ಸೆಕೆಂಡುಗಳ ಅವಧಿಯಲ್ಲಿ ಪ್ರತಿಕ್ರಿಯೆ ಸಮಯದ ವ್ಯತ್ಯಾಸ ಕಾಣಬಹುದು. ಅದೇ ಪ್ರಾಂಪ್ಟ್ ಮೇಲೆ ಪ್ರತಿಕ್ರಿಯೆಗಳ ಉದ್ದ ಮತ್ತು ಶೈಲಿ ಕೂಡ ಗಮನಿಸಿ.  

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

## ಮಿಸ್ಟ್ರಾಲ್ ನೇಮೊ

ಮಿಸ್ಟ್ರಾಲ್ ನೇಮೊ ಆಪಾಚಿ 2.0 ಪರವಾನಿಗೆ ಅಡಿಯಲ್ಲಿ ಬಿಡುಗಡೆ ಮಾಡಲ್ಪಟ್ಟ ತೆರೆಯುವ ಮಾದರಿ. 

ಇದು ಮಿಸ್ಟ್ರಾಲ್‌ನ ಹಿಂದಿನ ತೆರೆಯುವ ಮೂಲ LLM, ಮಿಸ್ಟ್ರಾಲ್ 7B ಗೆ ಅಪ್‌ಗ್ರೇಡ್ ಆಗಿರುವಂತೆ ಪರಿಗಣಿಸಲಾಗಿದೆ. 

ನೇಮೊ ಮಾದರಿಯ ಕೆಲವು ಮತ್ತಷ್ಟು ವೈಶಿಷ್ಟ್ಯಗಳು: 

- *ಹೆಚ್ಚು ಪರಿಣಾಮಕಾರಿ ಟೋಕನೈಜೇಶನ್:* ಈ ಮಾದರಿ ಸಾಮಾನ್ಯವಾಗಿ ಬಳಕೆಯಲ್ಲಿರುವ ಟಿಕ್ಟೋಕನ್ ಹೋಲಿಕೆ, ಟೆಕ್ಕನ್ ಟೋಕನೈಜರ್ ಬಳಕೆಮಾಡುತ್ತದೆ. ಇದು ಹೆಚ್ಚು ಭಾಷೆಗಳ ಮತ್ತು ಕೋಡಿನ ಮೇಲೆ ಉತ್ತಮ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ. 

- *ಫೈನ್ಟ್ಯೂನಿಂಗ್:* ಮೂಲ ಮಾದರಿ ಫೈನ್ಟ್ಯೂನಿಂಗ್‌ಗಾಗಿ ಲಭ್ಯವಿದೆ. ಇದರಿಂದ ಪ್ರಯೋಜನಗಳಿಗಾಗಿ ಹೆಚ್ಚು ಲವಚಿಕತೆ ಸಿಗುತ್ತದೆ. 

- *ನೈಜ ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್* - ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್‌ನಂತೆ, ಈ ಮಾದರಿಯು ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಮೇಲೆ ತರಬೇತಿ ಪಡೆದಿದೆ. ಇದು ಒಂದು ಮುಂಚೂಣಿಯ ತೆರೆಯುವ ಮೂಲ ಮಾದರಿಯಾಗಿರುವುದಾಗಿ ಅನನ್ಯ ಮಾಡುತ್ತದೆ. 


### ಟೋಕನೈಜರ್ಸ್ ಹೋಲಿಕೆ 

ಈ ಉದಾಹರಣೆಯಲ್ಲಿ, ನಾವು ಮಿಸ್ಟ್ರಾಲ್ ನೇಮೊ ಮismodಿನ್ನೆ ಟೋಕನೈಜೇಶನ್ ಅನ್ನು ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ ಹೋಲಿಕೆ ಹೇಗೆ ನಿರ್ವಹಿಸುತ್ತಿದೆ ಎಂದು ನೋಡೋಣ. 

ಎರಡೂ ಉದಾಹರಣೆಗಳು ಒಂದೇ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ತೆಗೆದುಕೊಳ್ಳುತ್ತವೆ. ಮಿಸ್ಟ್ರಾಲ್ ನೇಮೊ ಟೆಕ್ಕನ್ ಟೋಕನೈಜರ್ ಪರಿಚಯಿಸಿತು, ಇದು ಹಳೆಯ ಸೆಂಟೆನ್ಸ್‌ಪೀಸ್ ಟೋಕನೈಜರ್ ಹೋಲಿಸಿದಾಗ ಕಡಿಮೆ ಟೋಕನ್ಸ್ ಬೇಕಾಗುತ್ತದೆ, ಅದು ಹಿಂದಿನ ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ ಆವೃತ್ತಿಗಳಿಂದ ಬಳಸಲಾಗುತ್ತಿತ್ತು. ಮಿಸ್ಟ್ರಾಲ್ ಲಾರ್ಜ್ 3 ಈಗ ಟೆಕ್ಕನ್ ಬಳಕೆಮಾಡುತ್ತದೆ, ಆದ್ದರಿಂದ ನೀವು ಎರಡೂ ಉದಾಹರಣೆಗಳಲ್ಲಿ ಅದೇ ಸಂಖ್ಯೆಯ ಟೋಕನ್ಗಳನ್ನು ಕಾಣುವಿರಿ. 

> **ಗಮನಿಸಿ:** ಮಿಸ್ಟ್ರಾಲ್ ನೇಮೊ ಮೈಕ್ರೋಸಾಫ್ಟ್ ಫೌಂಡ್ರಿ ಮಾದರಿ ಕ್ಯಾಟಲೋಗ್‌ನಲ್ಲಿ ಈಗ ಲಭ್ಯವಿಲ್ಲ. ಕೆಳಗಿನ ಟೋಕನೈಜರ್ ಮಾದರಿಗಳು `mistral-common` ಪ್ಯಾಕೇಜ್ೊಂದಿಗೆ ಲೊಕಲ್‌ನಲ್ಲಿ ಓಡುತ್ತವೆ, ಇದು ಪ್ರತಿಯೊಂದು ಮಾದರಿಯ ಟೋಕನೈಜರ್ ಫೈಲ್ ಅನ್ನು ಹಗ್ಗಿಂಗ್ ಫೇಸ್‌ನಿಂದ ಡೌನ್ಲೋಡ್ ಮಾಡುತ್ತದೆ, ಆದ್ದರಿಂದ ಅವರಿಗೆ ಮಾದರಿ ನಿಯೋಜನೆ ಅಥವಾ ಎಪಿಐ ಕೀ ಅಗತ್ಯವಿಲ್ಲ.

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

## ಕಲಿಕೆ ಇಲ್ಲಿಯೇ ನಿಲ್ಲುವುದಿಲ್ಲ, ಪ್ರಯಾಣ ಮುಂದುವರಿಸಿ

ಈ ಪಾಠವನ್ನು ಮುಗಿಸಿದ ನಂತರ, ನಮ್ಮ [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ಅನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ನಿಮ್ಮ ಜನರೆಟಿವ್ ಎಐ ಜ್ಞಾನವನ್ನು ಇನ್ನಷ್ಟು ಮೇಲಿನ ಮಟ್ಟಕ್ಕೆ ತರುವುದು!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->