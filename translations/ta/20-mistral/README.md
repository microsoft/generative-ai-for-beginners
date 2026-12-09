# மிஸ்ரால் மாதிரிகள் மூலம் கட்டுமானம்

## அறிமுகம்

இந்த பாடத்தில் வலம் வரும் பகுதிகள்:
- வெவ்வேறு மிஸ்ரால் மாதிரிகளை ஆராய்தல்
- ஒவ்வொரு மாதிரிக்கும் பயன்பாடுகள் மற்றும் சூழல்நிலைகளை புரிந்துகொள்ளுதல்
- ஒவ்வொரு மாதிரியின் தனிப்பட்ட அம்சங்களை காட்டும் குறியீடு உதாரணங்களை ஆராய்தல்.

## மிஸ்ரால் மாதிரிகள்

இந்த பாடத்தில், நாங்கள் 3 வித்தியாசமான மிஸ்ரால் மாதிரிகளைப் பார்ப்போம்:
**மிஸ்ரால் லார்ஜ்**, **மிஸ்ரால் ஸ்மால்** மற்றும் **மிஸ்ரால் நேமோ**.

மிஸ்ரால் லார்ஜ் மற்றும் மிஸ்ரால் ஸ்மால் [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) இல் கிடைக்கக்கூடியவை மற்றும் உங்கள் Azure சந்தாவுக்கு கட்டணம் செலுத்தும் முறையில் கிடைக்கின்றன. மிஸ்ரால் நேமோ இனி Foundry இல் கிடைக்கவில்லை, எனவே இந்த பாடத்தில் அதன் டோக்கனைசரை மட்டுமே உள்ளூர் முறையில் API அழைப்பு இல்லாமல் பயன்படுத்துகிறோம்.

> **குறிப்பு:** GitHub Models 2026 ஜூலைகால முடிவில் ஓய்வு பெற்றது, எனவே இந்த பாடத்தில் Microsoft Foundry Models பயன்படுத்தப்படுகிறது. AI மாதிரிகளுடன் ஓரமாக உருவாக்க [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) பயன்படுத்துவத 관한 மேலதிக விவரங்கள் இங்கே உள்ளன.


## மிஸ்ரால் லார்ஜ் 3
மிஸ்ரால் லார்ஜ் 3 தற்போது மிஸ்ரால் நிறுவனத்தின் தலைமை மாதிரியாக உள்ளது மற்றும் நிறுவன பயன்பாட்டுக்காக வடிவமைக்கப்பட்டுள்ளது. Microsoft Foundry இல் இது மாதிரி ஐடி `Mistral-Large-3` உடன் கிடைக்கிறது.

> **குறிப்பு:** இந்த பாடத்தின் முன்பைய பதிப்புகள் மிஸ்ரால் லார்ஜ் 2 (`Mistral-large-2407`) பயன்படுத்தியது. அந்த மாதிரி மற்றும் அதன் பின்வரிசை `Mistral-large-2411` Microsoft Foundry இல் ஓய்வு பெற்றன, எனவே இப்போது உதாரணங்கள் மிஸ்ரால் லார்ஜ் 3 பயன்படுத்துகின்றன.

முந்தைய மிஸ்ரால் லார்ஜ் பதிப்புகளுடன் ஒப்பிடும்போது, இந்த மாதிரி வழங்குகிறது
-  பெரிய உள்ளடக்க ஜன்னல் - 256k டோக்கன்கள் வரை
-  அப்பாச்சி 2.0 உரிமத்தில் திறந்த எடைகள், ஸ்பார்ஸ் மிக்சர்-ஆஃப்-எக்ஸ்பெர்ட்ஸ் (MoE) கட்டமைப்பு பயன்படுத்தப்படுகிறது
-  வலுவான பன்மொழி செயல்திறன் - மொழிகள்: அங்கிலம், பிரஞ்சு, ஜெர்மன், ஸ்பானிஷ், இத்தாலிய, போர்ச்சுகீஸ், டச்சு, ரஷிய, சீனம், ஜப்பானிய, கொரியன், அரபு மற்றும் இந்தி.

இந்த அம்சங்களுடன், மிஸ்ரால் லார்ஜ் சிறந்து விளங்குகிறது
- *Retrieval Augmented Generation (RAG)* - பெரிய உள்ளடக்க ஜன்னலுக்காக
- *பணியாளர் அழைப்பு* - இந்த மாதிரிக்கு இயல்பான செயல்பாட்டுக் அழைப்பு உள்ளது, இது வெளிப்படையான கருவிகள் மற்றும் APIகளை ஒருங்கிணைக்க உதவுகிறது. இந்த அழைப்புகளை ஒரே நேரத்தில் அல்லது தொடர்ச்சியாக ஒன்றுக்கொரு முறையாக செய்யலாம்.
- *குறியீடு உருவாக்கம்* - பைதான், ஜாவா, டைப் ஸ்கிரிப்ட் மற்றும் C++ உருவாக்கத்தில் சிறந்தது.

### மிஸ்ரால் லார்ஜ் 3 பயன்படுத்தி RAG உதாரணம்

இந்த உதாரணத்தில், நாம் மிஸ்ரால் லார்ஜ் 3 ஐ ஒரு உரை ஆவணத்தில் RAG முறையை இயக்க பயன்படுத்துகிறோம். கேள்வி கொரிய மொழியில் எழுதப்பட்டு, எழுத்தாளர் கல்லூரிக்கு முன்பு செய்த செயல்கள் பற்றி கேட்கிறது.

இது Cohere Embed v4 மாதிரி (`embed-v-4-0`) பயன்படுத்தி உரை ஆவணத்திற்கும் கேள்விக்கும் உறவுபடுத்தல் உருவாக்குகிறது. இந்த உதாரணத்தில் faiss பைதான் தொகுப்பு ஒரு வெக்டர் ஸ்டோர் ஆக பயன்படுத்தப்படுகிறது.

உதாரணங்கள் Microsoft Foundry மாதிரிகளை `openai` பைதான் தொகுப்பு (`pip install openai`) மூலமாக Foundry வளத்தின் OpenAI-உரிய `/openai/v1/` முடிவோடு அழைக்கின்றன.

மாடலுக்கு அனுப்பப்படும் முன்னோட்டு கேள்விகளோடு கேள்விக்கு ஒத்திருக்கும் பாகங்களும் சேர்க்கப்படுகின்றன. அதன் பிறகு மாதிரி இயற்கை மொழி பதிலை வழங்குகிறது.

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

## மிஸ்ரால் ஸ்மால்
மிஸ்ரால் ஸ்மால் என்பது மிஸ்ரால் குடும்பத்தில் உள்ள மற்றொரு மாதிரியாகும், இது முதன்மை / நிறுவன வகையைச் சேர்ந்தது. பெயரிலிருந்தே விளங்குபதைப் போல, இது ஒரு சிறிய மொழி மாதிரி (SLM). மிஸ்ரால் ஸ்மால் பயன்படுத்துவதன் நன்மைகள்:
- மிஸ்ரால் LLMகளை விட செலவு குறைவு - 80% விலை தள்ளுபடி
- குறைந்த மாறுதன்மை - மிஸ்ரால் LLMகளுடன் ஒப்பிட்டால் விரைவான பதில்
- நெகிழ்வாய் - தேவையான வளங்களின் குறைந்த கட்டுப்பாடுகளுடன் பல்வேறு சூழல்களில் பயன்படுத்தக்கூடியது.


மிஸ்ரால் ஸ்மால் சிறந்தது:
- உரை சார்ந்த பணிகள் மாதிரி சுருக்கம், உணர்வு பகுப்பாய்வு மற்றும் மொழிபெயர்ப்பு.
- செலவுக்கேற்ப அதிக அதிகரிப்பான கோரிக்கைகள் உள்ள பயன்பாடுகள்
- குறைந்த மாறுதன்மை குறியீடு பணிகள் மாதிரி ஆய்வு மற்றும் குறியீடு பரிந்துரைகள்

> **குறிப்பு:** முதல் `Mistral-small` மாதிரி Microsoft Foundry இல் ஓய்வு பெற்றது. உதாரணங்கள் `mistral-small-2503` (மிஸ்ரால் ஸ்மால் 3.1) பயன்படுத்துகின்றன. மாதிரிகள் காலத்துடன் ஓய்வு பெறுகின்றன, எனவே [Foundry மாதிரி ஓய்வு அட்டவணை](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) பரிசீலிக்கவும், கிடைக்கும் புதிய மிஸ்ரால் ஸ்மால் மாதிரியை உங்கள் Foundry பட்டியலில் இருந்து பயன்படுத்தவும்.

## மிஸ்ரால் ஸ்மால் மற்றும் மிஸ்ரால் லார்ஜ் ஒப்பீடு

மிஸ்ரால் ஸ்மால் மற்றும் லார்ஜ் இடையேயான பதில் நேர வேறுபாட்டைக் காண கீழ்க்காணும் செல்களை இயக்கவும்.

பதிலளிக்கும் நேரத்தில் 3-5 விநாடிகள் வேறுபாடு இருக்கும். அதே முன்நிலை மிகவும் பதில் நீளமும் பாணியையும் கவனிக்கவும்.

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

## மிஸ்ரால் நேமோ

மிஸ்ரால் நேமோ என்பது அப்பாச்சி 2.0 உரிமத்துடன் வெளியிடப்பட்ட திறந்த மாதிரி ஆகும்.

இது முந்தைய மிஸ்ரால் 7B திறந்த மூல LLMக்கு மேம்படுத்தல் ஆகக் கருதப்படுகிறது.

நேமோ மாதிரியின் சில மற்ற அம்சங்கள்:

- *மேம்பட்ட டோக்கனைசிங்:* இந்த மாதிரி tiktokenக்கு பதிலாக Tekken டோக்கனைசரை பயன்படுத்துகிறது. இது மொழிகள் மற்றும் குறியீடுகளுக்கு மேம்பட்ட செயல்திறனை வழங்குகிறது.

- *படைப்புத்திறன்:* அடிப்படை மாதிரி படைப்புத்திறனுக்கு கிடைக்கிறது. இதனால் படைப்புத்திறன் தேவையான சூழல்களில் அதிக நெகிழ்வை வழங்குகிறது.

- *இயல்பான செயல்பாடுகளுக்கு அழைப்பு* - மிஸ்ரால் லார்ஜ் மாதிரியே, இந்த மாதிரியும் செயல்பாடுகளுக்கு அழைப்புத் திறன் உள்ளது. இது திறந்த மூல மாதிரிகளில் முதன்மையான ஒன்றாக இருக்க வைக்கிறது.


### டோக்கனைசர்களைப் பொருந்துதல்

இந்த உதாரணத்தில், மிஸ்ரால் நேமோ எப்படி டோக்கனைசிங் செய்கிறது என்பது மிஸ்ரால் லார்ஜுடன் ஒப்பிடப்படுகிறது.

இரு உதாரணங்களும் ஒரே முன்நிலை எடுத்துக்கொள்ளுகின்றன. மிஸ்ரால் நேமோ Tekken டோக்கனைசரை அறிமுகப்படுத்தியது, இது பழைய SentencePiece டோக்கனைசருடன் ஒப்பிடுகையில் குறைவான டோக்கன்களை பயன்படுத்துகிறது. மிஸ்ரால் லார்ஜ் 3 இப்போது Tekken பயன்படுத்துகிறது, ஆகையால் இரு உதாரணங்களும் ஒரே டோக்கன் எண்ணிக்கையை தருவதை நீங்கள் காண முடியும்.

> **குறிப்பு:** மிஸ்ரால் நேமோ இனி Microsoft Foundry மாதிரி பட்டியலில் இல்லை. கீழ்க்காணும் டோக்கனைசர் உதாரணங்கள் `mistral-common` தொகுப்பை பயன்படுத்தி உள்ளூரில் இயங்கின்றன, இது ஒவ்வொரு மாதிரியின் டோக்கனையர் கோப்பை Hugging Face இலிருந்து பதிவிறக்கம் செய்கிறது, எனவே மாதிரி பூட்டி அல்லது API சாவி தேவையில்லை.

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

## கற்றல் இங்கு நிற்காது, பயணத்தை தொடருங்கள்

இந்த பாடத்தை முடித்த பிறகு, நமது [Generative AI கற்றல் தொகுப்பு](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) யைப் பார்த்து உங்கள் Generative AI அறிவை மேலும் மேம்படுத்தவும்!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->