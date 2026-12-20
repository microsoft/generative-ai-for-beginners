# Meta পরিবারের মডেল দিয়ে নির্মাণ 

## ভূমিকা 

এই পাঠে আলোচনা করা হবে: 

- Meta পরিবারের দুটি প্রধান মডেল—Llama 3.1 ও Llama 3.2—এবং কোডের উদাহরণে ব্যবহৃত বর্তমানে উপলভ্য বিকল্পগুলো পর্যালোচনা করা (Llama 3.3 এবং Llama 4) 
- প্রতিটি মডেলের ব্যবহারক্ষেত্র ও পরিস্থিতি বোঝা 
- প্রতিটি মডেলের অনন্য বৈশিষ্ট্য দেখানোর কোডের উদাহরণ 


## Meta পরিবারের মডেলগুলো 

এই পাঠে আমরা Meta পরিবার বা “Llama Herd”-এর দুটি মডেল—Llama 3.1 ও Llama 3.2—পর্যালোচনা করব। বিদ্যমান কোডের উদাহরণগুলোতে হোস্ট করা Llama 3.3 ও Llama 4-এর অফার ব্যবহার করা হয়েছে, তবে নিচে বর্ণিত ছয় মাসের শেখার সময়সীমায় সেগুলোও অবরুদ্ধ রয়েছে।

এই মডেলগুলো বিভিন্ন সংস্করণে পাওয়া যায় এবং এগুলো রয়েছে [Microsoft Foundry Models ক্যাটালগে](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **দ্রষ্টব্য:** GitHub Models ২০২৬ সালের জুলাইয়ের শেষে বন্ধ হয়ে গেছে। ব্যবহারের আরও বিস্তারিত এখানে রয়েছে [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) AI মডেল দিয়ে প্রোটোটাইপ তৈরি করতে।

> **জীবনচক্রজনিত বাধা (পরীক্ষা করা হয়েছে ১১ ডিসেম্বর ২০২৬-এ):** হোস্ট করা `Llama-3.3-70B-Instruct` এবং `Llama-4-Scout-17B-16E-Instruct` নিচে ব্যবহৃত অফারগুলোর মেয়াদ শেষ হবে **৩ ফেব্রুয়ারি ২০২৭-এ**, এর আগে **১১ জুন ২০২৭** সময়সীমার। প্রয়োজনীয় সময়সীমা পর্যন্ত সমর্থিত—এমন কোনো সামঞ্জস্যপূর্ণ Meta বিকল্প যাচাই করা হয়নি বলে এগুলোর জেনারেশন-সংক্রান্ত পছন্দগুলো অপরিবর্তিত রয়েছে। দেখুন [প্রোভাইডারের জীবনচক্র পর্যালোচনা](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)। এতে ডাউনলোডযোগ্য Llama ওয়েটের মেয়াদ শেষ হয় না, কিংবা এর অর্থও নয় যে অন্য কোনো প্রকাশক এই Meta পাঠের সমতুল্য বিকল্প।

হোস্ট করা ল্যাবটি চালু করতে, কোনো রক্ষণাবেক্ষণকারীকে নথিভুক্ত জীবনচক্রসহ একই প্রকাশকের হোস্টিং পদ্ধতি বেছে নিতে হবে: অনুমোদিত পরিচালিত-কম্পিউট ডিপ্লয়মেন্ট অথবা আলাদাভাবে সমর্থিত স্থানীয় রানটাইম। কোড পরিবর্তনের আগে Llama লাইসেন্স, অ্যাক্সিলারেটর বা স্থানীয় হার্ডওয়্যারের প্রয়োজনীয়তা, খরচ এবং নিচে ব্যবহৃত টুল-কলিং ও ছবির ইনপুটের আচরণ নিশ্চিত করুন। যাচাই করা সময়সূচিতে এই হোস্ট করা অফারগুলোর কোনো বিকল্প তালিকাভুক্ত নেই; অন্য প্রকাশকের পণ্যে পরিবর্তন করবেন না বা ধরে নেবেন না যে ওয়েট ডাউনলোড করলেই হোস্ট করা ল্যাবটি এখনও কাজ করছে।

কোনো Meta/Llama এন্ট্রি এই
পর্যালোচনার জন্য পরীক্ষা করা Foundry Local ক্যাটালগে পাওয়া যায়নি। Foundry Local-এর কোনো বিকল্প বা কার্যকর স্থানীয় টুল/ভিশন ল্যাব থাকার দাবি করা হচ্ছে না।
দেখুন [স্থানীয় সামঞ্জস্যের ম্যাট্রিক্স](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

মডেলের সংস্করণসমূহ (এই পাঠে মূলত যেভাবে আলোচনা করা হয়েছিল): 
- Llama 3.1 - 70B Instruct (বন্ধ) 
- Llama 3.1 - 405B Instruct (বন্ধ) 
- Llama 3.2 - 11B Vision Instruct (বন্ধ) 
- Llama 3.2 - 90B Vision Instruct (বন্ধ) 

কোডের উদাহরণে ব্যবহৃত বর্তমানে উপলভ্য বিকল্পগুলো: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*দ্রষ্টব্য: উপরে আলোচিত Llama 3 সংস্করণগুলো ঐতিহাসিক প্রেক্ষাপটের জন্য রাখা হয়েছে এবং Microsoft Foundry Models-এ আর উপলভ্য নেই.*

## Llama 3.1 

৪০৫ বিলিয়ন প্যারামিটার নিয়ে Llama 3.1 ওপেন-সোর্স LLM শ্রেণিতে পড়ে। 

আগের Llama 3 সংস্করণের তুলনায় এই মডেলটিতে রয়েছে: 

- বৃহত্তর কনটেক্সট উইন্ডো—৮ হাজার টোকেনের পরিবর্তে ১২৮ হাজার টোকেন 
- সর্বোচ্চ আউটপুট টোকেনের সংখ্যা বেশি—২০৪৮-এর পরিবর্তে ৪০৯৬ 
- আরও ভালো বহুভাষিক সমর্থন—প্রশিক্ষণে টোকেনের সংখ্যা বাড়ানোর ফলে 

এসব সুবিধার ফলে GenAI অ্যাপ্লিকেশন তৈরির সময় Llama 3.1 আরও জটিল ব্যবহারক্ষেত্র সামলাতে পারে, যার মধ্যে রয়েছে: 
- নেটিভ ফাংশন কলিং—LLM-এর কর্মপ্রবাহের বাইরে থাকা বাহ্যিক টুল ও ফাংশন কল করার সামর্থ্য
- আরও ভালো RAG পারফরম্যান্স—বৃহত্তর কনটেক্সট উইন্ডোর কারণে 
- সিন্থেটিক ডেটা তৈরি—ফাইন-টিউনিংয়ের মতো কাজের জন্য কার্যকর ডেটা তৈরির সামর্থ্য 

### নেটিভ ফাংশন কলিং 

ফাংশন বা টুল কল আরও কার্যকরভাবে করার জন্য Llama 3.1-কে ফাইন-টিউন করা হয়েছে। এতে আরও দুটি বিল্ট-ইন টুল রয়েছে, যেগুলো ব্যবহারকারীর প্রম্পটের ভিত্তিতে মডেলটি ব্যবহারের প্রয়োজন শনাক্ত করতে পারে। টুল দুটি হলো: 

- **Brave Search** ওয়েব সার্চ করে আবহাওয়ার মতো হালনাগাদ তথ্য পেতে এটি ব্যবহার করা যায় 
- **Wolfram Alpha** আরও জটিল গাণিতিক গণনার কাজে এটি ব্যবহার করা যায়, ফলে নিজের ফাংশন লেখার প্রয়োজন হয় না। 

LLM যে কাস্টম টুলগুলো কল করতে পারে, সেগুলোও আপনি তৈরি করতে পারেন। 

নিচের কোডের উদাহরণে: 

- আমরা উপলভ্য টুলগুলো সংজ্ঞায়িত করি (brave_search, wolfram_alpha) সিস্টেম প্রম্পটে। 
- নির্দিষ্ট কোনো শহরের আবহাওয়া সম্পর্কে জানতে চেয়ে ব্যবহারকারীর একটি প্রম্পট পাঠান। 
- LLM Brave Search টুলে একটি টুল কল দিয়ে উত্তর দেবে, যা দেখতে এমন হবে `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*দ্রষ্টব্য: এই উদাহরণে শুধু টুল কল করা হয়। ফলাফল পেতে চাইলে Brave API পেজে একটি বিনামূল্যের অ্যাকাউন্ট তৈরি করতে হবে এবং ফাংশনটি নিজেই সংজ্ঞায়িত করতে হবে।

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

LLM হওয়া সত্ত্বেও Llama 3.1-এর একটি সীমাবদ্ধতা হলো এর মাল্টিমোডাল সক্ষমতার অভাব। অর্থাৎ, প্রম্পট হিসেবে ছবি-সহ বিভিন্ন ধরনের ইনপুট ব্যবহার করে উত্তর দেওয়ার ক্ষমতা নেই। এই ক্ষমতাই Llama 3.2-এর প্রধান বৈশিষ্ট্যগুলোর একটি। এর অন্যান্য বৈশিষ্ট্যের মধ্যে রয়েছে: 

- মাল্টিমোডাল সক্ষমতা—টেক্সট ও ছবির প্রম্পট উভয়ই বিশ্লেষণ করার ক্ষমতা 
- ছোট থেকে মাঝারি আকারের বিভিন্ন সংস্করণ (11B এবং 90B) —এতে ডিপ্লয়মেন্টের নমনীয় বিকল্প পাওয়া যায়, 
- শুধু টেক্সটের বিভিন্ন সংস্করণ (1B এবং 3B) —এর ফলে মডেলটি এজ ডিভাইসে ডিপ্লয় করা যায় / এবং মোবাইল ডিভাইসে কম ল্যাটেন্সি পাওয়া যায় 

মাল্টিমোডাল সমর্থন ওপেন-সোর্স মডেলের জগতে একটি বড় অগ্রগতি। নিচের কোডের উদাহরণে ছবিটির বিশ্লেষণ পেতে ছবি ও টেক্সট—দুই ধরনের প্রম্পটই দেওয়া হয়। Llama 3.2 90B Vision Instruct বন্ধ হয়ে যাওয়ায়, উদাহরণটিতে ব্যবহার করা হয়েছে `Llama-4-Scout-17B-16E-Instruct`, বর্তমানে উপলভ্য একটি নেটিভ মাল্টিমোডাল বিকল্প। 


### মাল্টিমোডাল সমর্থন (Llama 3.2-এর ধারণা; উদাহরণে ব্যবহৃত হয়েছে `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## শেখা এখানেই শেষ নয়, যাত্রা চালিয়ে যান

এই পাঠ সম্পন্ন করার পর দেখে নিন আমাদের [জেনারেটিভ AI শেখার সংগ্রহ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) আপনার জেনারেটিভ AI জ্ঞান আরও বাড়িয়ে নিতে!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->