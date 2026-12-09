# মিস্ট্রাল মডেল দিয়ে নির্মাণ করা 

## পরিচিতি 

এই পাঠে আলোচনা করা হবে: 
- বিভিন্ন মিস্ট্রাল মডেল অনুসন্ধান করা 
- প্রতিটি মডেলের ব্যবহারের ক্ষেত্র এবং পরিস্থিতি বোঝা 
- কোড উদাহরণ অনুসন্ধান যা প্রতিটি মডেলের অনন্য বৈশিষ্ট্য প্রদর্শন করে। 

## মিস্ট্রাল মডেলগুলো 

এই পাঠে, আমরা তিনটি ভিন্ন মিস্ট্রাল মডেল অনুসন্ধান করব: 
**মিস্ট্রাল লার্জ**, **মিস্ট্রাল স্মল** এবং **মিস্ট্রাল নেমো**। 

মিস্ট্রাল লার্জ এবং মিস্ট্রাল স্মল পাওয়া যায় [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) এ এবং আপনার Azure সাবস্ক্রিপশন অনুযায়ী পে-অ্যাস-ইউ-গো ভিত্তিতে বিল করা হয়। মিস্ট্রাল নেমো এখন Foundry তে আর দেওয়া হয় না, তাই এই পাঠে শুধুমাত্র এর টোকেনাইজার ব্যবহার করা হয়, যা স্থানীয়ভাবে চলে কোনও API কলের প্রয়োজন ছাড়া।

> **বিঃদ্রঃ:** GitHub Models জুলাই ২০২৬ এর শেষে বন্ধ হয়ে গেছে, তাই এই পাঠ Microsoft Foundry Models ব্যবহার করে। এখানে [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ব্যবহার করে AI মডেল প্রোটোটাইপ করার আরো বিস্তারিত তথ্য আছে। 


## মিস্ট্রাল লার্জ ৩
মিস্ট্রাল লার্জ ৩ বর্তমানে মিস্ট্রালের প্রধান মডেল এবং এটি এন্টারপ্রাইজ ব্যবহারের জন্য ডিজাইন করা হয়েছে। Microsoft Foundry-তে এটি মডেল ID `Mistral-Large-3` দিয়ে পাওয়া যায়।

> **বিঃদ্রঃ:** এই পাঠের পূর্ববর্তী সংস্করণগুলি মিস্ট্রাল লার্জ ২ (`Mistral-large-2407`) ব্যবহার করতো। ওই মডেল এবং এর উত্তরসূরি `Mistral-large-2411` Microsoft Foundry থেকে অবসরপ্রাপ্ত হয়েছে, তাই বর্তমানে উদাহরণগুলো মিস্ট্রাল লার্জ ৩ ব্যবহার করে।

পূর্ববর্তী মিস্ট্রাল লার্জ সংস্করণের তুলনায়, মডেলটি দেয়
- বড় কন্টেক্সট উইন্ডো - সর্বোচ্চ ২৫৬কে টোকেন
- Apache 2.0 লাইসেন্সের অধীনে ওপেন ওয়েটস, যা স্পার্স মিক্সচারের-অফ-এক্সপার্টস (MoE) আর্কিটেকচার ব্যবহার করে
- শক্তিশালী মাল্টিলিঙ্গুয়াল পারফরমেন্স - ভাষাগুলির মধ্যে রয়েছে: ইংরেজি, ফরাসি, জার্মান, স্প্যানিশ, ইতালিয়ান, পর্তুগিজ, ডাচ, রাশিয়ান, চীনা, জাপানি, কোরিয়ান, আরবি, এবং হিন্দি।

এই বৈশিষ্ট্যসমূহের সাথে, মিস্ট্রাল লার্জ বিশেষজ্ঞ
- *রিট্রিভাল অগমেন্টেড জেনারেশন (RAG)* - বড় কন্টেক্সট উইন্ডোর কারণে
- *ফাংশন কলিং* - এই মডেলে নেটিভ ফাংশন কলিং আছে যা বাইরের টুল এবং API এর সাথে ইন্টিগ্রেশন দেয়। এই কলগুলো একসাথে বা ধারাবাহিকভাবে একটির পর একটি করা যায়।
- *কোড জেনারেশন* - এই মডেল পাইথন, জাভা, টাইপস্ক্রিপ্ট এবং C++ জেনারেশনে দক্ষ।

### মিস্ট্রাল লার্জ ৩ ব্যবহার করে RAG উদাহরণ 

এই উদাহরণে, আমরা মিস্ট্রাল লার্জ ৩ ব্যবহার করে একটি টেক্সট ডকুমেন্টে RAG প্যাটার্ন পরিচালনা করছি। প্রশ্নটি কোরিয়ান ভাষায় লেখা হয়েছে এবং লেখকের কলেজ আগের কার্যক্রম সম্পর্কে জানতে চায়।

এটি Cohere Embed v4 মডেল (`embed-v-4-0`) ব্যবহার করে টেক্সট ডকুমেন্ট এবং প্রশ্নের এম্বেডিং তৈরি করে। এই নমুনায় faiss পাইথন প্যাকেজটি ভেক্টর স্টোর হিসেবে ব্যবহৃত হয়।

নমুনাগুলো Microsoft Foundry Models কে `openai` পাইথন প্যাকেজ (`pip install openai`) এর মাধ্যমে Foundry রিসোর্সের OpenAI-সামঞ্জস্যপূর্ণ `/openai/v1/` এন্ডপয়েন্টে কল করে।

মিস্ট্রাল মডেলে প্রম্পটে প্রশ্ন এবং প্রশ্নের সাথে সাদৃশ্যপূর্ণ রিট্রিভড অংশ উভয়ই অন্তর্ভুক্ত থাকে। তারপর মডেলটি একটি প্রাকৃতিক ভাষার উত্তর প্রদান করে।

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

## মিস্ট্রাল স্মল 
মিস্ট্রাল স্মল মিস্ট্রাল পরিবারের আরেকটি মডেল যা প্রিমিয়ার/এন্টারপ্রাইজ ক্যাটেগরির মধ্যে পড়ে। নাম থেকেই বোঝা যায়, এটি একটি ছোট ভাষা মডেল (এসএলএম)। মিস্ট্রাল স্মল ব্যবহারের সুবিধাগুলো হচ্ছে: 
- মিস্ট্রাল লার্জ এবং নেমো মতো বড় LLM এর তুলনায় খরচ সাশ্রয়ী - ৮০% মূল্য হ্রাস
- কম দেরি - মিস্ট্রালের বড় LLM এর তুলনায় দ্রুত সাড়া
- নমনীয় - বিভিন্ন পরিবেশে কম রিসোর্সের প্রয়োজন নিয়ে মোতায়েন করা যায়।


মিস্ট্রাল স্মল উপযুক্ত:
- টেক্সট ভিত্তিক কাজ যেমন সারাংশ সংক্ষেপ, অনুভূতি বিশ্লেষণ এবং অনুবাদ।
- যেখানে বারবার অনুরোধ পাঠানো হয়, তার জন্য খরচের কারণে উপযুক্ত
- নিম্ন বিলম্বতা কোড কাজ যেমন পর্যালোচনা এবং কোড সুপারিশ

> **বিঃদ্রঃ:** মূল `Mistral-small` মডেল Microsoft Foundry থেকে অবসরপ্রাপ্ত। নমুনাগুলো `mistral-small-2503` (মিস্ট্রাল স্মল ৩.১) ব্যবহার করে। মডেলগুলো সময়ের সাথে অবসরপ্রাপ্ত হয়, তাই [Foundry মডেল অবসরপ্রাপ্তির সময়সূচী](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) দেখুন এবং আপনার Foundry ক্যাটালগে পাওয়া সর্বশেষ মিস্ট্রাল স্মল ব্যবহার করুন যদি এটি অবসরপ্রাপ্ত হয়ে থাকে।

## মিস্ট্রাল স্মল ও মিস্ট্রাল লার্জের তুলনা 

মিস্ট্রাল স্মল এবং লার্জের বিলম্বতার পার্থক্য দেখানোর জন্য নিচের কোষগুলো চালান।

একই প্রম্পটে প্রতিক্রিয়ার সময়ের ৩-৫ সেকেন্ডের পার্থক্য দেখবেন। প্রতিক্রিয়ার দৈর্ঘ্য এবং শৈলীও লক্ষ্য করুন।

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

## মিস্ট্রাল নেমো

মিস্ট্রাল নেমো একটি ওপেন মডেল যা Apache 2.0 লাইসেন্সের অধীনে প্রকাশিত।

এটি মিস্ট্রালের আগের ওপেন সোর্স LLM, মিস্ট্রাল 7B এর একটি আপগ্রেড হিসেবে দেখা হয়।

নেমো মডেলের অন্যান্য বৈশিষ্ট্যগুলো হলো:

- *অধিক কার্যকর টোকেনাইজেশন:* এই মডেলটি Tekken টোকেনাইজার ব্যবহার করে যা সাধারণত ব্যবহৃত tiktoken এর থেকে ভালো পারফরমেন্স দেয় ভাষা ও কোড উভয়ের জন্য।

- *ফাইনটিউনিং:* বেস মডেলটি ফাইনটিউনিংয়ের জন্য উপলব্ধ। প্রয়োজন অনুসারে ফাইনটিউনিং করার সুযোগ দেয়।

- *নেটিভ ফাংশন কলিং* - মিস্ট্রাল লার্জের মতো, এই মডেলেও ফাংশন কলিং প্রশিক্ষিত। এটি ওপেন সোর্স মডেলগুলোর মধ্যে প্রথমগুলোর মধ্যেকার একটি যা এমন সক্ষমতা রাখে।


### টোকেনাইজার তুলনা 

এই নমুনায় আমরা দেখব মিস্ট্রাল নেমো কীভাবে টোকেনাইজেশন পরিচালনা করে মিস্ট্রাল লার্জের তুলনায়।

উভয় নমুনা একই প্রম্পট নেয়। মিস্ট্রাল নেমো টেকেন টোকেনাইজার প্রবর্তন করেছে, যা আগের মিস্ট্রাল লার্জ সংস্করণের SentencePiece টোকেনাইজারের চেয়ে কম টোকেন লাগে। মিস্ট্রাল লার্জ ৩ এখন টেকেন ব্যবহার করে, তাই উভয় নমুনার টোকেন সংখ্যা একই হওয়া উচিৎ।

> **বিঃদ্রঃ:** মিস্ট্রাল নেমো এখন Microsoft Foundry মডেল ক্যাটালগে আর পাওয়া যায় না। নিচের টোকেনাইজার নমুনাগুলো স্থানীয়ভাবে `mistral-common` প্যাকেজ দিয়ে চলে, যা Hugging Face থেকে প্রতিটি মডেলের টোকেনাইজার ফাইল ডাউনলোড করে, তাই মডেল মোতায়েন বা API কি প্রয়োজন নেই।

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

## শেখা এখানেই শেষ নয়, যাত্রা চালিয়ে যান

এই পাঠ শেষ করার পর, আমাদের [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) দেখুন আপনার Generative AI জ্ঞান বাড়ানো চালিয়ে যাওয়ার জন্য!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->