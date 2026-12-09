# মেটা পরিবারের মডেল দিয়ে নির্মাণ 

## পরিচয় 

এই পাঠে নিম্নলিখিত বিষয়গুলি কভার করা হবে: 

- দুটি প্রধান মেটা পরিবারের মডেলগুলি অন্বেষণ - Llama 3.1 এবং Llama 3.2, সাথে বর্তমানে কোড নমুনায় ব্যবহৃত বিকল্পগুলি (Llama 3.3 এবং Llama 4)
- প্রতিটি মডেলের ব্যবহারের ক্ষেত্র এবং পরিস্থিতি বোঝা
- প্রতিটি মডেলের অনন্য বৈশিষ্ট্য দেখাতে কোড নমুনা 


## মেটা পরিবারের মডেলসমূহ 

এই পাঠে, আমরা মেটা পরিবারের বা "লামা হার্ড" থেকে ২টি মডেল অন্বেষণ করব - লামা ৩.১ এবং লামা ৩.২। চালানো যায় এমন কোড উদাহরণগুলোতে লামা ৩.৩ এবং লামা ৪ ব্যবহৃত হয়েছে, যা বর্তমানে Microsoft Foundry Models ক্যাটালগে উপলব্ধ বিকল্প।

এই মডেলগুলি বিভিন্ন বৈচিত্র্যে আসে এবং [Microsoft Foundry Models catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) এ উপলব্ধ।

> **মন্তব্য:** GitHub Models জুলাই ২০২৬ এর শেষে অবসান করা হয়েছে। AI মডেল দিয়ে প্রোটোটাইপ করার জন্য [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ব্যবহার করার বিষয়ে আরও বিস্তারিত এখানে রয়েছে।

> **নোট:** এই পাঠটি যেগুলি নির্দিষ্ট মডেল সংস্করণগুলোর বিরুদ্ধে মূলত লেখা হয়েছিল (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) সেগুলি বর্তমানে Microsoft Foundry Models ক্যাটালগ থেকে অবসরপ্রাপ্ত হয়েছে। নীচের কোড উদাহরণগুলো Microsoft Foundry Models ক্যাটালগে বর্তমানে উপলব্ধ বিকল্প হিসেবে `Llama-3.3-70B-Instruct` এবং `Llama-4-Scout-17B-16E-Instruct` ব্যবহার করে, তাই সেগুলো আজও চলমান।

মডেল ভেরিয়েন্টস (প্রাথমিকভাবে এই পাঠে আলোচনা করা হয়েছে): 
- লামা ৩.১ - ৭০বি ইনস্ট্রাক্ট (অবসরপ্রাপ্ত) 
- লামা ৩.১ - ৪০৫বি ইনস্ট্রাক্ট (অবসরপ্রাপ্ত) 
- লামা ৩.২ - ১১বি ভিশন ইনস্ট্রাক্ট (অবসরপ্রাপ্ত) 
- লামা ৩.২ - ৯০বি ভিশন ইনস্ট্রাক্ট (অবসরপ্রাপ্ত) 

বর্তমানে কোড উদাহরণগুলিতে ব্যবহৃত উপলব্ধ বিকল্পগুলি: 
- লামা ৩.৩ - ৭০বি ইনস্ট্রাক্ট (`Llama-3.3-70B-Instruct`) 
- লামা ৪ স্কাউট - ১৭বি ১৬ই ইনস্ট্রাক্ট (`Llama-4-Scout-17B-16E-Instruct`) 

*নোট: উপরোক্ত আলোচনা করা লামা ৩ ভেরিয়েন্টগুলি ঐতিহাসিক প্রেক্ষাপটের জন্য সংরক্ষিত হয়েছে এবং আর মাইক্রোসফট ফাউন্ডরি মডেলগুলিতে পাওয়া যায় না।*

## Llama 3.1 

৪০৫ বিলিয়ন প্যারামিটার সহ, Llama 3.1 ওপেন সোর্স LLM বিভাগে পড়ে। 

মডেলটি পূর্বের Llama 3 রিলিজের আপগ্রেড যা প্রদান করে: 

- বড় কনটেক্সট উইন্ডো - ৮ক থেকে ১২৮কে টোকেন 
- বেশি সর্বোচ্চ আউটপুট টোকেন - ২০৪৮ থেকে ৪০৯৬ 
- উন্নত বহুভাষিক সহায়তা - প্রশিক্ষণ টোকেন বৃদ্ধির কারণে 

এরা Llama 3.1-কে জেনারেটিভ AI অ্যাপ্লিকেশন নির্মাণে আরও জটিল ব্যবহারের ক্ষেত্রে সক্ষম করে যেমন: 
- নেটিভ ফাংশন কলিং - LLM ওয়ার্কফ্লোর বাইরে বাহ্যিক টুল এবং ফাংশন কল করার ক্ষমতা 
- ভালো RAG পারফরম্যান্স - উচ্চতর কনটেক্সট উইন্ডোর কারণে 
- সিন্থেটিক ডেটা জেনারেশন - যেসকল কাজে যেমন ফাইন-টিউনিং এর জন্য কার্যকর ডেটা তৈরি করার ক্ষমতা 

### নেটিভ ফাংশন কলিং 

Llama 3.1 ফাংশন বা টুল কল করার ক্ষেত্রে আরও কার্যকর হতে ফাইন-টিউন করা হয়েছে। এতে দুটি বিল্ট-ইন টুল রয়েছে যা মডেল ব্যবহারকারীর প্রম্পট অনুযায়ী ব্যবহার করার জন্য সনাক্ত করতে পারে। এই টুলগুলি হল: 

- **Brave Search** - ওয়েব সার্চ করে আবহাওয়া মতো আপ-টু-ডেট তথ্য পাওয়ার জন্য ব্যবহার করা যেতে পারে 
- **Wolfram Alpha** - জটিল গাণিতিক হিসাবের জন্য ব্যবহার করা যায়, তাই নিজস্ব ফাংশন লেখার প্রয়োজন নেই। 

আপনি আপনার নিজের কাস্টম টুলও তৈরি করতে পারেন যা LLM কল করতে পারে। 

নিচের কোড উদাহরণে: 

- আমরা সিস্টেম প্রম্পটে উপলব্ধ টুলগুলি (brave_search, wolfram_alpha) সংজ্ঞায়িত করেছি। 
- এমন একটি ইউজার প্রম্পট পাঠানো হয়েছে যা একটি শহরের আবহাওয়া সম্পর্কে জিজ্ঞাসা করে। 
- LLM Brave Search টুলের একটি টুল কল দিয়ে প্রতিক্রিয়া দেবে যা এরকম দেখাবে `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*টীকাঃ এই উদাহরণ শুধুমাত্র টুল কল করে, যদি আপনি ফলাফল পেতে চান তবে Brave API পেজে একটি ফ্রি অ্যাকাউন্ট তৈরি করে ফাংশন নিজেই সংজ্ঞায়িত করতে হবে।*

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

Llama 3.1 একটি LLM হলেও, এর একটি সীমাবদ্ধতা হল এর মাল্টিমোডালিটির অভাব, অর্থাৎ বিভিন্ন ধরনের ইনপুট যেমন ছবি প্রম্পট হিসেবে ব্যবহার করা এবং প্রতিক্রিয়া প্রদান করার অক্ষমতা। এই ক্ষমতা Llama 3.2-এর প্রধান বৈশিষ্ট্যগুলোর একটি। এই বৈশিষ্ট্যগুলোর মধ্যে রয়েছে: 

- মাল্টিমোডালিটি - পাঠ্য ও ছবি উভয় প্রম্পট মূল্যায়ন করার ক্ষমতা 
- ছোট থেকে মাঝারি আকারের বৈচিত্র্য (১১বি এবং ৯০বি) - যা নমনীয় স্থাপন বিকল্প প্রদান করে, 
- শুধুমাত্র পাঠ্য বৈচিত্র্য (১বি এবং ৩বি) - মডেলকে এজ/মোবাইল ডিভাইসে স্থাপন এবং কম বিলম্ব সক্ষম করে 

মাল্টিমোডাল সাপোর্ট ওপেন সোর্স মডেলগুলির জগতে একটি বড় পদক্ষেপ প্রতিনিধিত্ব করে। নিচের কোড উদাহরণটি একটি ছবি এবং টেক্সট প্রম্পট উভয়ই নিয়ে ছবিটির বিশ্লেষণ প্রদান করে। যেহেতু Llama 3.2 90B Vision Instruct অবসরপ্রাপ্ত হয়েছে, উদাহরণটিতে `Llama-4-Scout-17B-16E-Instruct` ব্যবহার করা হয়েছে, যা বর্তমানে উপলব্ধ একটি নেটিভ মাল্টিমোডাল বিকল্প। 


### মাল্টিমোডাল সমর্থন (লমা ৩.২ ধারণা; উদাহরণে ব্যবহার হয়েছে `Llama-4-Scout-17B-16E-Instruct`)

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

## শেখা এখানেই থেমে থাকে না, যাত্রা চালিয়ে যান

এই পাঠ শেষ করার পর, আমাদের [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) দেখুন এবং আপনার Generative AI জ্ঞানে আরও উন্নতি করুন!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->