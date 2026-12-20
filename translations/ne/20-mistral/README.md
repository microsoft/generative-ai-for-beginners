# Mistral मोडेलहरूसँग निर्माण 

## परिचय 

यस पाठमा यी विषयहरू समेटिनेछन्: 
- विभिन्न Mistral मोडेलहरूको अन्वेषण 
- प्रत्येक मोडेलका प्रयोगका अवस्था र परिदृश्यहरू बुझ्ने 
- प्रत्येक मोडेलका विशिष्ट विशेषताहरू देखाउने कोड नमुनाहरूको अन्वेषण 

## Mistral मोडेलहरू 

यस पाठमा हामी ३ वटा फरक Mistral मोडेलहरू अन्वेषण गर्नेछौँ: 
**Mistral Large**, **Mistral Small** र **Mistral Nemo**. 

तलका होस्ट गरिएका Mistral अभ्यासहरूलाई छ-महिने समीक्षा अवधिभर प्रयोग गर्नुअघि तिनको जीवनचक्र अद्यावधिक गर्न आवश्यक छ। **११ डिसेम्बर २०२६ मा जाँचिएअनुसार**, `Mistral-Large-3` पूर्वावलोकनमा छ र यसको अवकाश मिति प्रकाशित गरिएको छैन, जबकि `mistral-small-2503` पहिल्यै अवमूल्यित भइसकेको छ र अवकाश लिँदैछ **१५ फेब्रुअरी २०२७ मा**. डिप्लोय गर्नुअघि [प्रदायकको जीवनचक्र समीक्षा](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) हेर्नुहोस्।

अनुकूल Mistral प्रतिस्थापनको पुष्टि नभएसम्म जेनेरेसन मोडेलका विकल्पहरू परिवर्तन हुँदैनन्। सुझाइएको Small प्रतिस्थापन `mistralai-mistral-small-4-119b-2603`ले व्यवस्थापित कम्प्युट प्रयोग गर्छ। [व्यवस्थापित कम्प्युटसम्बन्धी मार्गदर्शिकाले](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) उही `/openai/v1/` अनुरोधको ढाँचा वर्णन गर्छ, तर अनुरोधहरूमा क्याटलगको मोडेल ID होइन, **डिप्लोयमेन्टको नाम**, प्रयोग गर्नुपर्छ। API को साझा ढाँचाले मात्र यो विशेष मोडेलको स्याम्पलिङ व्यवहार वा यसको समर्थन **११ जुन २०२७ सम्म**.

होस्ट गरिएको अभ्यासलाई अवरोधमुक्त गर्न, एक अनुरक्षकले स्वीकृत Mistral मोडेल/संस्करण र रनटाइम टेम्प्लेट, व्यवस्थापित-कम्प्युट एक्सेलेरेटर कोटा, इन्फरेन्स बजेट, र त्यस होस्टिङ मार्गका लागि जीवनचक्रसम्बन्धी प्रमाण उपलब्ध गराउनुपर्छ। व्यवस्थापित कम्प्युटले छुट्याइएका एक्सेलेरेटरहरूको शुल्क लिन्छ र हालको होस्ट गरिएको सेवाभन्दा फरक सामग्री-फिल्टरिङ जिम्मेवारीहरू हुन्छन्; पुरानो मोडेलको नाम चलाउनकै लागि यसलाई प्रोभिजन नगर्नुहोस्। `mistral-large-4-latest` पनि जाँचिएको तालिकामा पूर्वावलोकन अवस्थामा छ, त्यसैले यो छ महिनाका लागि दस्तावेजीकृत विकल्प होइन। स्थानीय NeMo/Large टोकनाइजर अभ्यासहरू छुट्टै छन्: होस्ट गरिएको सेवा अवकाशमा जाँदैमा डाउनलोड गरिएका टोकनाइजर फाइलहरू अवकाशमा जाँदैनन्।

Foundry Local को क्याटलगमा `mistral-nemo-12b-instruct`समावेश छ। ११ डिसेम्बर २०२६ मा,
हामीले यसको CPU संस्करण डाउनलोड `mistral-nemo-12b-instruct-generic-cpu:1` (झन्डै
७ GB)गरेर Foundry Local CLI 0.14.0 र runtime package 2.4.1 सँग परीक्षण गर्‍यौँ। यसले
छोटो प्रम्प्टको जवाफ दियो र एउटा वाक्यांशलाई स्पेनी भाषामा अनुवाद गर्‍यो। तर मोडेललाई फङ्सन टुल
प्रयोग गर्न दिएको अनुरोधमा सर्भर त्रुटि आयो, त्यसैले उक्त रिलीजमा यस संस्करणको स्थानीय टुल कलिङमा
भर नपर्नुहोस्। यी छोटा जाँचहरूले Large र
Small बीचको तुलना/वा पूर्ण पुनःप्राप्ति अभ्यासलाई प्रमाणित गर्दैनन्।
[स्थानीय अनुकूलता म्याट्रिक्सले](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
यी क्षमता र जीवनचक्रका सीमाहरूलाई अलग राख्छ।

> **नोट:** GitHub Models जुलाई २०२६ को अन्त्यमा अवकाशमा गयो, त्यसैले यो पाठमा Microsoft Foundry Models प्रयोग गरिन्छ। [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) मार्फत AI मोडेलहरूसँग प्रोटोटाइप बनाउनेबारे थप जानकारी यहाँ छ। 


## Mistral Large 3
Mistral Large 3 हाल Mistral को प्रमुख मोडेल हो र उद्यम प्रयोगका लागि डिजाइन गरिएको हो। Microsoft Foundry मा यो मोडेल ID मार्फत उपलब्ध छ `Mistral-Large-3`.

> **नोट:** यस पाठका अघिल्ला संस्करणहरूमा Mistral Large 2 प्रयोग गरिएको थियो (`Mistral-large-2407`)। त्यो मोडेल र त्यसको उत्तराधिकारी `Mistral-large-2411` लाई Microsoft Foundry बाट अवकाश दिइएको छ, त्यसैले अहिले नमुनाहरूमा Mistral Large 3 प्रयोग गरिन्छ।

अघिल्ला Mistral Large संस्करणहरूको तुलनामा, यो मोडेलमा यी सुविधाहरू छन्:
-  ठूलो सन्दर्भ विन्डो — २५६k टोकनसम्म
-  Sparse Mixture-of-Experts प्रयोग गर्ने Apache 2.0 License अन्तर्गतका खुला वेटहरू (MoE) आर्किटेक्चर
-  बहुभाषिक कार्यसम्पादन उत्कृष्ट — यसले अंग्रेजी, फ्रेन्च, जर्मन, स्पेनी, इटालियन, पोर्चुगिज, डच, रुसी, चिनियाँ, जापानी, कोरियाली, अरबी र हिन्दी भाषाहरू समेट्छ।

यी सुविधाहरूले गर्दा Mistral Large यी कामहरूमा उत्कृष्ट छ: 
- *पुनःप्राप्ति-संवर्धित जेनेरेसन (RAG)* — ठूलो सन्दर्भ विन्डोका कारण
- *फङ्सन कलिङ* — यस मोडेलमा नेटिभ फङ्सन कलिङ छ, जसले बाह्य टुल र API सँग एकीकरण गर्न दिन्छ। यी कलहरू समानान्तर रूपमा वा क्रमशः एकपछि अर्को गरी गर्न सकिन्छ। 
- *कोड जेनेरेसन* — यो मोडेल Python, Java, TypeScript र C++ कोड जेनेरेट गर्नमा उत्कृष्ट छ। 

### Mistral Large 3 प्रयोग गरेर RAG को उदाहरण 

यस उदाहरणमा, पाठ दस्तावेजमा RAG ढाँचा चलाउन हामी Mistral Large 3 प्रयोग गर्छौँ। प्रश्न कोरियाली भाषामा लेखिएको छ र लेखकले कलेज जानुअघि गरेका गतिविधिहरूबारे सोधिएको छ। 

यसले `text-embedding-3-small` (Azure संस्करण `1`) प्रयोग गरेर दस्तावेज र प्रश्न दुवैका एम्बेडिङहरू बनाउँछ। **एम्बेडिङ** भनेको पाठको अर्थ जनाउने सङ्ख्याहरूको सूची हो; FAISS ले समान अंशहरू खोज्न ती सूचीहरू खोज्छ। यसले होस्ट गरिएको Cohere `embed-v-4-0` सेवाको ठाउँ लिन्छ, जुन अवकाशमा जाँदैछ **१ जुन २०२७ मा**, तर Mistral जेनेरेसन अभ्यासमा कुनै परिवर्तन नगरी।

एम्बेडिङ मोडेललाई त्यही Foundry स्रोतमा डिप्लोय गर्नुहोस् र `AZURE_INFERENCE_EMBEDDINGS_MODEL` लाई त्यसको डिप्लोयमेन्ट नाममा सेट गर्नुहोस्। सबै **कागजात र प्रश्नका भेक्टरहरू फेरि बनाउन र इन्डेक्स पुनर्निर्माण गर्न पुनःप्राप्तिको पूरा सेल फेरि चलाउनुहोस्।** दुई मोडेलले समान सङ्ख्याका मानहरू उत्पादन गरे पनि तिनका भेक्टरहरू एकअर्काको सट्टा प्रयोग गर्न मिल्दैनन्। एम्बेडिङमा गरिएको यो परिवर्तनले Mistral जेनेरेसनको जीवनचक्रसम्बन्धी अवरोध समाधान गर्दैन।

नमुनाहरूले Microsoft Foundry Models लाई `openai` Python प्याकेज (`pip install openai`) मार्फत Foundry स्रोतको OpenAI-अनुकूल `/openai/v1/` एन्डपोइन्ट 

प्रयोग गरेर कल गर्छन्। Mistral मोडेललाई पठाइएको प्रम्प्टमा प्रश्नहरू र प्रश्नसँग मिल्ने गरी पुनःप्राप्त गरिएका अंशहरू दुवै हुन्छन्। त्यसपछि मोडेलले प्राकृतिक भाषामा जवाफ दिन्छ। 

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
Mistral Small, Mistral मोडेल परिवारकै अर्को मोडेल हो र प्रिमियर/उद्यम श्रेणीअन्तर्गत पर्छ। नामले जनाएझैँ, यो सानो भाषा मोडेल हो (SLM)। Mistral Small प्रयोग गर्नुका फाइदाहरू: 
- Mistral Large र NeMo जस्ता Mistral LLM को तुलनामा कम लागत — मूल्यमा ८०% कमी
- कम लेटेन्सी — Mistral का LLM भन्दा छिटो जवाफ
- लचिलो — आवश्यक स्रोतमा कम प्रतिबन्धसहित विभिन्न वातावरणमा डिप्लोय गर्न सकिन्छ। 


Mistral Small यी कामका लागि उपयुक्त छ: 
- सारांश बनाउने, भावनाको विश्लेषण गर्ने र अनुवाद गर्ने जस्ता पाठमा आधारित कामहरू। 
- लागत-प्रभावकारिताका कारण बारम्बार अनुरोध गरिने अनुप्रयोगहरू 
- समीक्षा र कोड सुझावजस्ता कम लेटेन्सी चाहिने कोडसम्बन्धी कामहरू 

> **जीवनचक्रसम्बन्धी अवरोध:** `mistral-small-2503` लाई **९ अक्टोबर २०२६ मा** अवमूल्यित गरियो र यो अवकाशमा जाँदैछ **१५ फेब्रुअरी २०२७ मा**. यस अभ्यासका लागि नयाँ डिप्लोयमेन्ट सुरु नगर्नुहोस्। [Foundry मोडेल अवकाश तालिका](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)जाँच्नुहोस्; प्रतिस्थापनले यस तुलनाको Mistral उद्देश्य जोगाउनुपर्छ र यसको API सम्झौता प्रमाणित भएको हुनुपर्छ।

## Mistral Small र Mistral Large को तुलना 

Mistral Small र Large बीचको लेटेन्सीको भिन्नता देखाउन तलका सेलहरू चलाउनुहोस्। 

जवाफ दिने समयबीच ३–५ सेकेन्डको भिन्नता देखिनुपर्छ। उही प्रम्प्टमा जवाफको लम्बाइ र शैली पनि ध्यान दिनुहोस्।  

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

Mistral NeMo Apache 2.0 License अन्तर्गत जारी गरिएको खुला मोडेल हो। 

यसलाई Mistral को अघिल्लो खुला स्रोत LLM, Mistral 7B को सुधारिएको संस्करण मानिन्छ। 

NeMo मोडेलका केही अन्य सुविधाहरू: 

- *अझ प्रभावकारी टोकनाइजेसन:* यो मोडेलले बढी प्रचलित tiktoken को सट्टा Tekken टोकनाइजर प्रयोग गर्छ। यसले धेरै भाषा र कोडमा राम्रो कार्यसम्पादन गर्न मद्दत गर्छ। 

- *फाइनट्युनिङ:* आधार मोडेल फाइनट्युनिङका लागि उपलब्ध छ। यसले फाइनट्युनिङ आवश्यक पर्ने प्रयोगका अवस्थाहरूमा बढी लचिलोपन दिन्छ। 

- *फङ्सन कलिङ:* Mistral ले NeMo लाई फङ्सन कलिङका लागि प्रशिक्षित गरेको हो, जसको अर्थ मोडेलले तपाईंको कोडलाई कुनै टुल चलाउन अनुरोध गर्न सक्छ। तपाईंको रनटाइमले पनि टुल कलहरू समर्थन गर्नुपर्छ। यो समीक्षामा Foundry Local ले NeMo को CPU संस्करणका लागि गरिएको फङ्सन-टुल अनुरोध अस्वीकार गर्‍यो, त्यसैले पहिले आफ्नै सेटअप परीक्षण गर्नुहोस्।


### टोकनाइजरहरूको तुलना 

यस नमुनामा Mistral NeMo ले Mistral Large को तुलनामा टोकनाइजेसन कसरी गर्छ भनेर हेर्नेछौँ। 

दुवै नमुनाले उही प्रम्प्ट लिन्छन्। Mistral NeMo मा Tekken टोकनाइजर प्रस्तुत गरिएको छ, जसलाई अघिल्ला Mistral Large संस्करणहरूले प्रयोग गर्ने पुरानो SentencePiece टोकनाइजरभन्दा कम टोकन चाहिन्छ। Mistral Large 3 ले पनि अहिले Tekken प्रयोग गर्छ, त्यसैले दुवै नमुनाले उति नै सङ्ख्याका टोकन फर्काएको देख्नुपर्छ। 

> **नोट:** Microsoft Foundry मोडेल क्याटलगमा अब Mistral NeMo उपलब्ध छैन। तलका टोकनाइजर नमुनाहरू स्थानीय रूपमा `mistral-common` प्याकेज प्रयोग गरेर चल्छन्। यसले प्रत्येक मोडेलको टोकनाइजर फाइल Hugging Face बाट डाउनलोड गर्छ, त्यसैले मोडेल डिप्लोयमेन्ट वा API key आवश्यक पर्दैन।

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

## सिकाइ यहाँ रोकिन्न, यात्रा जारी राख्नुहोस्

यो पाठ पूरा गरेपछि, हाम्रो [जेनेरेटिभ AI सिकाइ सङ्ग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) हेर्नुहोस् र जेनेरेटिभ AI सम्बन्धी आफ्नो ज्ञान अझ बढाउनुहोस्!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->