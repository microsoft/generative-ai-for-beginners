# Mistral মডেল দিয়ে তৈরি করা 

## ভূমিকা 

এই পাঠে আলোচনা করা হবে: 
- বিভিন্ন Mistral মডেল সম্পর্কে জানা 
- প্রতিটি মডেলের ব্যবহারক্ষেত্র ও পরিস্থিতি বোঝা 
- প্রতিটি মডেলের স্বতন্ত্র বৈশিষ্ট্য দেখানো কোডের উদাহরণ দেখা। 

## Mistral মডেলসমূহ 

এই পাঠে আমরা ৩টি ভিন্ন Mistral মডেল দেখব: 
**Mistral Large**, **Mistral Small** এবং **Mistral Nemo**. 

নিচের হোস্ট করা Mistral অনুশীলনগুলো ছয় মাসের পর্যালোচনা-সময়সীমায় ব্যবহার করার আগে সেগুলোর লাইফসাইকেল হালনাগাদ করা দরকার। **১১ ডিসেম্বর ২০২৬ তারিখে যাচাই করার সময়**, `Mistral-Large-3` প্রিভিউ পর্যায়ে রয়েছে, তবে অবসরের কোনো তারিখ প্রকাশ করা হয়নি; আর `mistral-small-2503` ইতিমধ্যেই অবচিত হয়েছে এবং অবসর নেবে **১৫ ফেব্রুয়ারি ২০২৭**. স্থাপন করার আগে [সরবরাহকারীর লাইফসাইকেল পর্যালোচনা](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) দেখুন।

সামঞ্জস্যপূর্ণ Mistral বিকল্প যাচাই না হওয়া পর্যন্ত জেনারেশন মডেলের পছন্দ অপরিবর্তিত থাকবে। Small-এর প্রস্তাবিত বিকল্পটি `mistralai-mistral-small-4-119b-2603`—এটি পরিচালিত কম্পিউট ব্যবহার করে। [পরিচালিত কম্পিউট নির্দেশিকায়](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) একই `/openai/v1/` অনুরোধের কাঠামোর কথা বলা হয়েছে, তবে অনুরোধে অবশ্যই ব্যবহার করতে হবে **স্থাপনার নাম**, ক্যাটালগের মডেল ID নয়। API-এর এই অভিন্ন কাঠামো থেকে এই নির্দিষ্ট মডেলের স্যাম্পলিং আচরণ বা সমর্থন **১১ জুন ২০২৭**.

হোস্ট করা অনুশীলনটি আবার চালু করতে, একজন রক্ষণাবেক্ষণকারীকে একটি অনুমোদিত Mistral মডেল/সংস্করণ ও রানটাইম টেমপ্লেট, পরিচালিত কম্পিউট অ্যাক্সিলারেটরের কোটা, ইনফারেন্সের বাজেট এবং সেই হোস্টিং পদ্ধতির লাইফসাইকেল-সংক্রান্ত প্রমাণ সংগ্রহ করতে হবে। পরিচালিত কম্পিউটে বরাদ্দ করা অ্যাক্সিলারেটরের জন্য বিল করা হয় এবং বর্তমান হোস্ট করা অফারের তুলনায় কনটেন্ট ফিল্টারিংয়ের দায়িত্বও আলাদা; পুরোনো মডেলের নামটি কাজ করানোর জন্য এটি বরাদ্দ করবেন না। `mistral-large-4-latest` যাচাই করা সময়সূচি অনুযায়ী এটিও প্রিভিউ পর্যায়ে রয়েছে, তাই ছয় মাসের জন্য নথিভুক্ত বিকল্প নয়। স্থানীয় NeMo/Large টোকেনাইজারের অনুশীলনগুলো আলাদা: হোস্ট করা অফার অবসর নিলেও ডাউনলোড করা টোকেনাইজার ফাইল অবসর নেয় না।

Foundry Local-এর ক্যাটালগে রয়েছে `mistral-nemo-12b-instruct`। ১১ ডিসেম্বর ২০২৬ তারিখে
আমরা এর CPU সংস্করণটি ডাউনলোড করেছি, যার আকার `mistral-nemo-12b-instruct-generic-cpu:1` (প্রায়
৭ GB)এবং Foundry Local CLI 0.14.0 ও runtime package 2.4.1 দিয়ে পরীক্ষা করেছি। এটি
একটি সংক্ষিপ্ত প্রম্পটের উত্তর দিয়েছে এবং একটি বাক্যাংশ স্প্যানিশে অনুবাদ করেছে। এমন একটি অনুরোধে
মডেলটিকে ফাংশন টুল দেওয়া হলে সার্ভার ত্রুটি দেখা দিয়েছে, তাই এই সংস্করণে
ওই রিলিজে স্থানীয়ভাবে টুল কলিংয়ের ওপর নির্ভর করবেন না। এই সংক্ষিপ্ত পরীক্ষাগুলো
Large ও/Small-এর তুলনা বা সম্পূর্ণ রিট্রিভাল অনুশীলন যাচাই করে না।
[স্থানীয় সামঞ্জস্যের ম্যাট্রিক্সে](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
এই সক্ষমতা ও লাইফসাইকেলের সীমাবদ্ধতাগুলো আলাদাভাবে দেখানো হয়েছে।

> **দ্রষ্টব্য:** GitHub Models ২০২৬ সালের জুলাইয়ের শেষে অবসর নিয়েছে, তাই এই পাঠে Microsoft Foundry Models ব্যবহার করা হয়েছে। AI মডেল নিয়ে প্রোটোটাইপ তৈরি করতে [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ব্যবহারের বিষয়ে আরও বিস্তারিত এখানে রয়েছে। 


## Mistral Large 3
Mistral Large 3 বর্তমানে Mistral-এর ফ্ল্যাগশিপ মডেল এবং এটি এন্টারপ্রাইজ ব্যবহারের জন্য তৈরি। Microsoft Foundry-তে এটি এই মডেল ID-সহ উপলভ্য `Mistral-Large-3`.

> **দ্রষ্টব্য:** এই পাঠের আগের সংস্করণগুলোতে Mistral Large 2 ব্যবহার করা হয়েছিল (`Mistral-large-2407`)। সেই মডেল এবং এর উত্তরসূরি `Mistral-large-2411` Microsoft Foundry থেকে অবসর নিয়েছে, তাই নমুনাগুলোতে এখন Mistral Large 3 ব্যবহার করা হয়।

আগের Mistral Large সংস্করণগুলোর তুলনায় এই মডেলটি দেয়
-  বড় কনটেক্সট উইন্ডো—সর্বোচ্চ 256k টোকেন
-  Apache 2.0 License-এর অধীনে ওপেন ওয়েট, যেখানে sparse Mixture-of-Experts (MoE) আর্কিটেকচার ব্যবহৃত হয়েছে
-  শক্তিশালী বহুভাষিক সক্ষমতা—সমর্থিত ভাষার মধ্যে রয়েছে: ইংরেজি, ফরাসি, জার্মান, স্প্যানিশ, ইতালীয়, পর্তুগিজ, ডাচ, রুশ, চীনা, জাপানি, কোরীয়, আরবি ও হিন্দি।

এই বৈশিষ্ট্যগুলোর কারণে Mistral Large বিশেষভাবে ভালো 
- *Retrieval Augmented Generation (RAG)* —বড় কনটেক্সট উইন্ডোর কারণে
- *Function Calling* —এই মডেলে বিল্ট-ইন ফাংশন কলিং রয়েছে, যা বহিরাগত টুল ও API-এর সঙ্গে সংযোগ করতে দেয়। এই কলগুলো একই সঙ্গে বা একটির পর একটি ধারাবাহিকভাবে করা যায়। 
- *কোড তৈরি* —Python, Java, TypeScript এবং C++ কোড তৈরিতে এই মডেলটি বিশেষভাবে দক্ষ। 

### Mistral Large 3 ব্যবহার করে RAG-এর উদাহরণ 

এই উদাহরণে, একটি টেক্সট নথির ওপর RAG প্যাটার্ন চালাতে আমরা Mistral Large 3 ব্যবহার করছি। প্রশ্নটি কোরীয় ভাষায় লেখা এবং এতে লেখকের কলেজে পড়ার আগের কার্যকলাপ সম্পর্কে জানতে চাওয়া হয়েছে। 

এতে `text-embedding-3-small` (Azure সংস্করণ `1`) ব্যবহার করে নথি ও প্রশ্ন—উভয়েরই embedding তৈরি করা হয়। একটি **embedding** হলো টেক্সটের অর্থ উপস্থাপনকারী সংখ্যার একটি তালিকা; FAISS এই তালিকাগুলোতে মিল থাকা অনুচ্ছেদ খোঁজে। এটি Cohere-এর হোস্ট করা `embed-v-4-0` অফারের বিকল্প, যা অবসর নেবে **১ জুন ২০২৭**, তবে এতে Mistral-এর জেনারেশন অনুশীলনের কোনো পরিবর্তন হয় না।

একই Foundry রিসোর্সে embedding মডেলটি স্থাপন করুন এবং সেট করুন `AZURE_INFERENCE_EMBEDDINGS_MODEL` এর স্থাপনার নামে। সম্পূর্ণ রিট্রিভাল সেলটি আবার চালান, যাতে নতুন করে তৈরি হয় **সব** নথি ও কোয়েরির ভেক্টর এবং ইনডেক্সটি পুনর্নির্মাণ হয়। দুটি মডেল একই সংখ্যক মান তৈরি করলেও তাদের ভেক্টরগুলো পরস্পরের বদলে ব্যবহার করা যায় না। এই embedding পরিবর্তনে Mistral জেনারেশনের লাইফসাইকেল-সংক্রান্ত বাধা দূর হয় না।

নমুনাগুলো Microsoft Foundry Models-কে কল করে `openai` Python প্যাকেজ (`pip install openai`) দিয়ে, যা Foundry রিসোর্সের OpenAI-সামঞ্জস্যপূর্ণ `/openai/v1/` এন্ডপয়েন্ট ব্যবহার করে। 

Mistral মডেলে পাঠানো প্রম্পটে প্রশ্ন এবং প্রশ্নের সঙ্গে মেলে এমন উদ্ধার করা অংশ—দুটিই থাকে। এরপর মডেলটি স্বাভাবিক ভাষায় উত্তর দেয়। 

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
Mistral Small হলো Mistral মডেল পরিবারের আরেকটি মডেল, যা প্রিমিয়ার/এন্টারপ্রাইজ শ্রেণির অন্তর্ভুক্ত। নাম থেকেই বোঝা যায়, এটি একটি ছোট ভাষার মডেল (SLM)। Mistral Small ব্যবহারের সুবিধাগুলো হলো: 
- Mistral Large ও NeMo-এর মতো Mistral LLM-এর তুলনায় সাশ্রয়ী—দাম ৮০% কম
- কম ল্যাটেন্সি—Mistral-এর LLM-গুলোর তুলনায় দ্রুত সাড়া দেয়
- নমনীয়—প্রয়োজনীয় রিসোর্সের ওপর কম সীমাবদ্ধতা নিয়ে বিভিন্ন পরিবেশে স্থাপন করা যায়। 


Mistral Small বিশেষভাবে উপযোগী: 
- সারসংক্ষেপ, অনুভূতি বিশ্লেষণ ও অনুবাদের মতো টেক্সটভিত্তিক কাজের জন্য। 
- সাশ্রয়ী হওয়ায় যেখানে ঘন ঘন অনুরোধ করা হয়, এমন অ্যাপ্লিকেশনের জন্য 
- কোড পর্যালোচনা ও কোডের পরামর্শ দেওয়ার মতো কম ল্যাটেন্সির কোড-সংক্রান্ত কাজের জন্য 

> **লাইফসাইকেল-সংক্রান্ত বাধা:** `mistral-small-2503` অবচিত হয়েছে **৯ অক্টোবর ২০২৬** এবং অবসর নেবে **১৫ ফেব্রুয়ারি ২০২৭**. এই অনুশীলনের জন্য নতুন স্থাপনা শুরু করবেন না। দেখুন [Foundry মডেল অবসরের সময়সূচি](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); বিকল্প মডেলটিকে এই তুলনার Mistral-সংক্রান্ত লক্ষ্য বজায় রাখতে হবে এবং এর API চুক্তি যাচাই করা থাকতে হবে।

## Mistral Small ও Mistral Large-এর তুলনা 

Mistral Small ও Large-এর ল্যাটেন্সির পার্থক্য দেখাতে নিচের সেলগুলো চালান। 

প্রতিক্রিয়ার সময়ে ৩–৫ সেকেন্ডের পার্থক্য দেখা উচিত। একই প্রম্পটে উত্তরের দৈর্ঘ্য ও ধরনও লক্ষ করুন।  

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

Mistral NeMo হলো Apache 2.0 License-এর অধীনে প্রকাশিত একটি ওপেন মডেল। 

এটিকে Mistral-এর আগের ওপেন-সোর্স LLM, Mistral 7B-এর উন্নত সংস্করণ হিসেবে দেখা হয়। 

NeMo মডেলের আরও কিছু বৈশিষ্ট্য হলো: 

- *আরও দক্ষ টোকেনাইজেশন:* সাধারণত ব্যবহৃত tiktoken-এর পরিবর্তে এই মডেল Tekken টোকেনাইজার ব্যবহার করে। এতে আরও বেশি ভাষা ও কোডের ক্ষেত্রে ভালো কর্মক্ষমতা পাওয়া যায়। 

- *ফাইন-টিউনিং:* মূল মডেলটি ফাইন-টিউনিংয়ের জন্য উপলভ্য। যেসব ব্যবহারক্ষেত্রে ফাইন-টিউনিং প্রয়োজন হতে পারে, সেখানে এটি আরও নমনীয়তা দেয়। 

- *ফাংশন কলিং:* Mistral NeMo-কে ফাংশন কলিংয়ের জন্য প্রশিক্ষণ দিয়েছে, অর্থাৎ মডেলটি আপনার কোডকে কোনো টুল চালাতে বলতে পারে। আপনার রানটাইমেও টুল কল সমর্থিত হতে হবে। এই পর্যালোচনায়, Foundry Local NeMo-এর CPU সংস্করণের জন্য ফাংশন-টুলের অনুরোধ প্রত্যাখ্যান করেছে; তাই আগে নিজের সেটআপ পরীক্ষা করে নিন।


### টোকেনাইজারের তুলনা 

এই নমুনায়, Mistral Large-এর তুলনায় Mistral NeMo কীভাবে টোকেনাইজেশন করে তা দেখা হবে। 

দুটি নমুনাতেই একই প্রম্পট ব্যবহার করা হয়েছে। Mistral NeMo-তে Tekken টোকেনাইজার চালু করা হয়েছিল, যা Mistral Large-এর আগের সংস্করণগুলোতে ব্যবহৃত পুরোনো SentencePiece টোকেনাইজারের তুলনায় কম টোকেন ব্যবহার করে। Mistral Large 3-ও এখন Tekken ব্যবহার করে, তাই দুটি নমুনায় একই সংখ্যক টোকেন পাওয়ার কথা। 

> **দ্রষ্টব্য:** Microsoft Foundry মডেল ক্যাটালগে Mistral NeMo আর দেওয়া হয় না। নিচের টোকেনাইজারের নমুনাগুলো স্থানীয়ভাবে চলে এবং `mistral-common` প্যাকেজটি ব্যবহার করে, যা Hugging Face থেকে প্রতিটি মডেলের টোকেনাইজার ফাইল ডাউনলোড করে; তাই মডেল স্থাপন বা API key-এর প্রয়োজন হয় না।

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

## শেখা এখানেই থেমে থাকে না—আপনার যাত্রা চালিয়ে যান

এই পাঠটি শেষ করার পর, দেখে নিন আমাদের [Generative AI Learning সংগ্রহ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) —এবং Generative AI সম্পর্কে আপনার জ্ঞান আরও বাড়িয়ে তুলুন!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->