# ফাংশন কলিংয়ের সাথে ইন্টিগ্রেশন

[![ফাংশন কলিংয়ের সাথে ইন্টিগ্রেশন](../../../translated_images/bn/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

আপনি ইতিমধ্যেই পূর্ববর্তী পাঠে অনেক কিছু শিখেছেন। তবে, আমরা আরও উন্নতি করতে পারি। কিছু বিষয় আমরা ঠিক করতে পারি যেমন কিভাবে আমরা একটি আরো সঙ্গতিপূর্ণ প্রতিক্রিয়া বিন্যাস পেতে পারি যা প্রতিক্রিয়া ডাউনস্ট্রিমে কাজ করার জন্য সহজতর করবে। এছাড়াও, আমরা আমাদের অ্যাপ্লিকেশনকে আরও সমৃদ্ধ করতে অন্যান্য উৎস থেকে ডেটা যোগ করতে চাইতে পারি।

উপরে উল্লিখিত সমস্যাগুলোই এই অধ্যায়টির লক্ষ্য সমাধান করা।

## পরিচিতি

এই পাঠে আলোচনা করা হবে:

- ফাংশন কলিং কি এবং এর ব্যবহার ক্ষেত্রগুলি ব্যাখ্যা করা।
- Azure OpenAI ব্যবহার করে একটি ফাংশন কল তৈরি করা।
- কিভাবে একটি ফাংশন কলকে একটি অ্যাপ্লিকেশনে ইন্টিগ্রেট করা যায়।

## শিক্ষার লক্ষ্য

এই পাঠ শেষে, আপনি সক্ষম হবেন:

- ফাংশন কলিং ব্যবহারের উদ্দেশ্য ব্যাখ্যা করা।
- Azure OpenAI সার্ভিস ব্যবহার করে ফাংশন কল সেটআপ করা।
- আপনার অ্যাপ্লিকেশনের ব্যবহারের জন্য কার্যকর ফাংশন কল ডিজাইন করা।

## পরিস্থিতি: ফাংশন ব্যবহার করে আমাদের চ্যাটবট উন্নত করা

এই পাঠের জন্য, আমরা একটি শিক্ষা স্টার্টআপের জন্য একটি ফিচার তৈরি করতে চাই যেখানে ব্যবহারকারীরা একটি চ্যাটবট ব্যবহার করে প্রযুক্তিগত কোর্স খুঁজে পাবে। আমরা তাদের দক্ষতা স্তর, বর্তমান ভূমিকা এবং আগ্রহের প্রযুক্তি অনুযায়ী কোর্স সুপারিশ করব।

এই পরিস্থিতি সম্পন্ন করতে, আমরা নিম্নলিখিত সংমিশ্রণ ব্যবহার করব:

- `Azure OpenAI` ব্যবহার করে ব্যবহারকারীর জন্য একটি চ্যাট অভিজ্ঞতা তৈরি করা।
- `Microsoft Learn Catalog API` ব্যবহার করে ব্যবহারকারীর অনুরোধ অনুযায়ী কোর্স খুঁজে পেতে সাহায্য করা।
- `Function Calling` ব্যবহার করে ব্যবহারকারীর প্রশ্নকে একটি ফাংশনে পাঠানো যা API অনুরোধ করবে।

শুরু করার জন্য, চলুন দেখি কেন আমরা প্রথমে ফাংশন কলিং ব্যবহার করতে চাই:

## কেন ফাংশন কলিং

ফাংশন কলিংয়ের আগে, LLM থেকে প্রাপ্ত প্রতিক্রিয়াগুলো ছিল অসংগঠিত এবং অসংগতিপূর্ণ। ডেভেলপারদের জটিল যাচাইকরণ কোড লিখতে হত যাতে তারা প্রতিটি প্রতিক্রিয়ার ভিন্নতা পরিচালনা করতে পারে। ব্যবহারকারীরা যেমন জানতে পারত না "স্টকহোমের বর্তমান আবহাওয়া কী?" কারণ মডেলগুলি ডেটা প্রশিক্ষণের সময়ের মধ্যে সীমাবদ্ধ ছিল।

Azure OpenAI সার্ভিসের একটি ফিচার হল ফাংশন কলিং যা নিম্নলিখিত সীমাবদ্ধতাগুলো কাটিয়ে ওঠার জন্য:

- **সুসংগত প্রতিক্রিয়া বিন্যাস**। যদি আমরা প্রতিক্রিয়ার ফরম্যাট ভালভাবে নিয়ন্ত্রণ করতে পারি তবে সহজেই প্রতিক্রিয়াকে ডাউনস্ট্রিমে অন্যান্য সিস্টেমে ইন্টিগ্রেট করা যায়।
- **বাহ্যিক ডেটা**। একটি চ্যাট প্রেক্ষিতে অ্যাপ্লিকেশনের অন্যান্য উৎস থেকে ডেটা ব্যবহার করার ক্ষমতা।

## পরিস্থিতি দ্বারা সমস্যার চিত্রায়ন

> আমরা আপনাকে পরামর্শ দিব যে আপনি যদি নিচের পরিস্থিতিটি চালাতে চান তবে [সংযোজিত নোটবুক](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ব্যবহার করুন। অথবা আপনি শুধু পড়ে যেতে পারেন কারণ আমরা একটি সমস্যা চিত্রায়ন করছি যেখানে ফাংশন সমস্যার সমাধান করতে সাহায্য করতে পারে।

চলুন একটি উদাহরণ দেখি যা প্রতিক্রিয়ার ফরম্যাট সমস্যাটি চিত্রায়িত করে:

ধরুন আমরা ছাত্রদের ডেটার একটি ডাটাবেস তৈরি করতে চাই যাতে তাদের উপযুক্ত কোর্স সুপারিশ করতে পারি। নিচে দুইটি ছাত্রের বর্ণনা আছে যা ডেটার দিক থেকে খুবই সাদৃশ্যপূর্ণ।

1. আমাদের Azure OpenAI রিসোর্সের সাথে একটি সংযোগ তৈরি করুন:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   নিচে কিছু পাইথন কোড আছে যা Azure OpenAI-এর সাথে সংযোগ কনফিগার করার জন্য। কারণ আমরা v1 এন্ডপয়েন্ট ব্যবহার করছি, শুধুমাত্র `api_key` এবং `base_url` সেট করতে হবে (কোন `api_version` প্রয়োজন নেই)।

1. দুইটি ছাত্র বর্ণনা তৈরি করা হচ্ছে যেগুলো ভেরিয়েবল `student_1_description` এবং `student_2_description` তে রাখা হয়েছে।

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   আমরা উপরের ছাত্র বর্ণনাগুলো LLM-কে পাঠাতে চাই যাতে ডেটা পার্স করা যায়। এই ডেটা পরে আমাদের অ্যাপ্লিকেশনে ব্যবহার করা হবে এবং API-তে পাঠানো বা ডাটাবেসে সংরক্ষণ করা যাবে।

1. চলুন দুইটি একই রকম প্রম্পট তৈরি করি যেখানে আমরা LLM-কে নির্দেশ দিচ্ছি কি তথ্য আমরা আগ্রহী:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   উপরের প্রম্পটগুলি LLM-কে নির্দেশ দেয় তথ্য বের করার জন্য এবং JSON ফরম্যাটে প্রতিক্রিয়া ফেরত দিতে।

1. প্রম্পট এবং Azure OpenAI সংযোগ সেট আপ করার পর, এখন আমরা প্রম্পটগুলো LLM-তে পাঠাবো `client.responses.create` ব্যবহার করে। প্রম্পট `input` ভেরিয়েবলে সংরক্ষণ করি এবং রোল গ্রহন করি `user`। এটি ব্যবহারকারীর বার্তা চ্যাটবটে লেখা হচ্ছে এমন ধারণা তৈরি করে।

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

এখন আমরা উভয় অনুরোধ LLM-এ পাঠাতে পারি এবং প্রতিক্রিয়া বিচার করতে পারি যেভাবে `openai_response1.output_text`।

1. সর্বশেষ, আমরা প্রতিক্রিয়াকে JSON ফরম্যাটে রূপান্তর করতে পারি কল করে `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   প্রতিক্রিয়া ১:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   প্রতিক্রিয়া ২:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   যদিও প্রম্পট একই এবং বর্ণনাগুলো একই রকম, আমরা দেখি `Grades` গুণাবলীর মান আলাদা ফরম্যাটে আছে, যেমন আমরা কখনও কখনও পেতে পারি ফরম্যাট `3.7` অথবা `3.7 GPA` উদাহরণস্বরূপ।

   এই ফলাফল কারণ হল LLM লিখিত প্রম্পট আকারে অসংগঠিত ডেটা নিয়ে অসংগঠিত ডেটা ফিরিয়ে দেয়। আমাদের একটি কাঠামোগত ফরম্যাট থাকা দরকার যাতে আমরা জানি যখন এই ডেটা সংরক্ষণ বা ব্যবহার করব কি আশা করা যায়।

তাহলে ফরম্যাটিং সমস্যাটি কিভাবে সমাধান করব? ফাংশন কলিং ব্যবহার করে আমরা নিশ্চিত করতে পারি যে আমরা কাঠামোগত ডেটা ফিরে পাচ্ছি। ফাংশন কলিং ব্যবহার করার সময়, LLM আসলে কোনো ফাংশন কল বা চালায় না। এর পরিবর্তে, আমরা LLM-এর জন্য একটি কাঠামো তৈরি করি যা এটি তার প্রতিক্রিয়ায় অনুসরণ করবে। তারপর আমরা ঐ কাঠামোগত প্রতিক্রিয়া ব্যবহার করি কোন ফাংশন আমাদের অ্যাপ্লিকেশনে চালাতে হবে তা জানতে।

![function flow](../../../translated_images/bn/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

তারপর আমরা ফাংশন থেকে যা ফেরত পাই তা আবার LLM-এ পাঠাই। LLM ব্যবহারকারীর প্রশ্নের উত্তর দেওয়ার জন্য প্রাকৃতিক ভাষায় প্রতিক্রিয়া দেয়।

## ফাংশন কল ব্যবহারের ব্যবহার ক্ষেত্র

অনেক বিভিন্ন ব্যবহার ক্ষেত্র আছে যেখানে ফাংশন কল আপনার অ্যাপ উন্নত করতে পারে যেমন:

- **বাহ্যিক টুল কলিং**। চ্যাটবট ব্যবহারকারীদের প্রশ্নের উত্তরে ভালো উত্তর দেয়। ফাংশন কলিং ব্যবহার করে চ্যাটবট ব্যবহারকারীদের বার্তা ব্যবহার করে কিছু কাজ সম্পন্ন করতে পারে। উদাহরণস্বরূপ, একজন ছাত্র চ্যাটবটকে বললে "আমার শিক্ষককে একটি ইমেইল পাঠাও বলুন আমি এই বিষয়ে আরও সাহায্য চাই"। এটি `send_email(to: string, body: string)` নামক একটি ফাংশন কল করতে পারে।

- **API বা ডাটাবেস প্রশ্ন তৈরি করা**। ব্যবহারকারীরা প্রাকৃতিক ভাষায় তথ্য খুঁজতে পারে যা একটি ফরম্যাট করা প্রশ্ন বা API অনুরোধে রূপান্তরিত হয়। উদাহরণস্বরূপ, একটি শিক্ষক জিজ্ঞাসা করতে পারেন "গত অ্যাসাইনমেন্ট সম্পন্ন করে কোন ছাত্ররা?" যা `get_completed(student_name: string, assignment: int, current_status: string)` নামক একটি ফাংশন কল করতে পারে।

- **কাঠামোগত ডেটা তৈরি করা**। ব্যবহারকারীরা একটি ব্লক টেক্সট বা CSV নিয়ে LLM এর মাধ্যমে গুরুত্বপূর্ণ তথ্য বের করতে পারে। উদাহরণস্বরূপ, একজন ছাত্র Wikipedia আর্টিকেল থেকে শান্তি চুক্তি সম্পর্কিত তথ্য নিয়ে AI ফ্ল্যাশকার্ড তৈরি করতেও পারে। এটি `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)` নামের একটি ফাংশন ব্যবহার করে করা যেতে পারে।

## আপনার প্রথম ফাংশন কল তৈরি করা

ফাংশন কল তৈরি করার প্রক্রিয়াটি তিনটি প্রধান ধাপ নিয়ে গঠিত:

1. আপনার ফাংশনের (টুল) একটি তালিকা এবং একটি ব্যবহারকারী বার্তা সহ Responses API কল করা।
2. মডেলের প্রতিক্রিয়া পড়ে কোন কর্ম সম্পাদন করতে হবে যেমন একটি ফাংশন বা API কল চালানো।
3. আপনার ফাংশন থেকে প্রাপ্ত প্রতিক্রিয়া সহ Responses API-এ আরেকটি কল করা যাতে ওই তথ্য ব্যবহার করে ব্যবহারকারীকে একটি প্রতিক্রিয়া তৈরি করা যায়।

![LLM Flow](../../../translated_images/bn/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ধাপ ১ - বার্তা তৈরি

প্রথম ধাপ হলো একটি ব্যবহারকারীর বার্তা তৈরি করা। এটি ডাইনামিক্যালি একটি টেক্সট ইনপুট থেকে নেওয়া হতে পারে অথবা আপনি এখানে মান দিতে পারেন। যদি এটি Responses API-এর সাথে আপনার প্রথম কাজ হয়, তাহলে আমাদের বার্তার `role` এবং `content` সংজ্ঞায়িত করতে হবে।

`role` হতে পারে `system` (নিয়ম তৈরি করা), `assistant` (মডেল) অথবা `user` (অন্তিম ব্যবহারকারী)। ফাংশন কলিংয়ের জন্য, আমরা এটি হিসেবে দেব `user` এবং একটি উদাহরণ প্রশ্ন।

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

বিভিন্ন ভূমিকা নির্ধারণ করে LLM-এর কাছে পরিষ্কার হয় এটি সিস্টেম কিছু বলছে নাকি ব্যবহারকারী, যা একটি কথোপকথন ইতিহাস তৈরিতে সাহায্য করে যা LLM অনুসরণ করতে পারে।

### ধাপ ২ - ফাংশন তৈরি

এরপর, আমরা একটি ফাংশন এবং তার প্যারামিটারগুলো সংজ্ঞায়িত করব। এখানে আমরা শুধুমাত্র একটি ফাংশন ব্যবহার করব যেটার নাম `search_courses` কিন্তু আপনি একাধিক ফাংশন তৈরি করতে পারেন।

> **গুরুত্বপূর্ণ** : ফাংশনগুলো সিস্টেম বার্তায় LLM-কে অন্তর্ভুক্ত করা হয় এবং আপনার পাস থাকা টোকেনের মধ্যে গণনা করা হয়।

নিচে, আমরা ফাংশনগুলো একটি আইটেমের অ্যারে হিসেবে তৈরি করছি। প্রতিটি আইটেম হলো Responses API-এর একটি টুল ফরম্যাট, যার গুণাবলি হল `type`, `name`, `description` এবং `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

চলুন প্রতিটি ফাংশনের বিস্তারিতও বর্ণনা করি:

- `name` - ফাংশনের নাম যা আমরা কল করতে চাই।
- `description` - ফাংশনটি কিভাবে কাজ করে তার বর্ণনা। এখানে স্পষ্ট এবং নির্দিষ্ট হওয়া গুরুত্বপূর্ণ।
- `parameters` - সেই মানের তালিকা ও বিন্যাস যা আপনি চান মডেল তার প্রতিক্রিয়ায় তৈরি করুক। প্যারামিটার অ্যারেতে এমন আইটেম থাকে যার গুণাবলি:
  1.  `type` - এই গুণাবলির ডেটা টাইপ কেমন হবে।
  1.  `properties` - মডেল প্রতিক্রিয়ার জন্য ব্যবহার করবে এমন নির্দিষ্ট মানগুলোর তালিকা
      1. `name` - গুণাবলিটির কী নাম যা মডেল তার ফরম্যাট করা প্রতিক্রিয়ায় ব্যবহার করবে, যেমন `product`।
      1. `type` - এই গুণাবলির ডেটা টাইপ, যেমন `string`।
      1. `description` - নির্দিষ্ট গুণাবলির বর্ণনা।

এছাড়াও একটি ঐচ্ছিক গুণাবলি `required` আছে - ফাংশন কল পূরণের জন্য আবশ্যক গুণাবলি।

### ধাপ ৩ - ফাংশন কল করা

ফাংশন সংজ্ঞায়িত করার পর, এখন আমাদের এটা Responses API কল-এ অন্তর্ভুক্ত করতে হবে। আমরা তা করি `tools` অনুরোধে যুক্ত করে। এখানে এটা হলো `tools=functions`।

একটি অপশন আছে যেখানে `tool_choice` কে সেট করে `auto` করা যায়। এর মানে আমরা LLM-কে সিদ্ধান্ত নিতে দেব কোন ফাংশন কল হবে, ব্যবহারকারীর বার্তার ভিত্তিতে, নিজে থেকে এটি অ্যাসাইন না করে।

নিচে কিছু কোড আছে যেখানে আমরা `client.responses.create` কল করছি, লক্ষ্য করুন কিভাবে আমরা সেট করছি `tools=functions` এবং `tool_choice="auto"` এবং এইভাবে LLM-কে চয়েস দিচ্ছি কখন আমাদের দেওয়া ফাংশন কল করতে হবে:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

এখন আসা প্রতিক্রিয়ায় একটি `function_call` আইটেম আছে `response.output` এ যা দেখতে এমন:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

এখানে আমরা দেখতে পাচ্ছি কিভাবে ফাংশন `search_courses` কল হয়েছে এবং কী আর্গুমেন্ট নিয়ে, যা JSON প্রতিক্রিয়ায় `arguments` গুণাবলিতে তালিকাভুক্ত।

উপসংহার হলো LLM সফলভাবে তথ্য খুঁজে পেয়েছে আর্গুমেন্টের জন্য কারণ এটি `input` প্যারামিটারে প্রেরিত মান থেকে ডেটা বের করছে Responses API কল থেকে। নিচে `messages` মানটি স্মরণ করিয়ে দেওয়া হলো:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

যেমন আপনি দেখছেন, `student`, `Azure` এবং `beginner` `messages` থেকে বের করা হয়েছে এবং ফাংশনের ইনপুট হিসেবে সেট করা হয়েছে। এইভাবে ফাংশন ব্যবহার করে তথ্য বের করা একটি চমৎকার উপায়, পাশাপাশি LLM-কে কাঠামোগত ডেটা প্রদান করে পুনঃব্যবহারযোগ্য কার্যকারিতা তৈরি করা যায়।

এখন, আমাদের দেখতে হবে কিভাবে আমরা এটি আমাদের অ্যাপে ব্যবহার করব।

## ফাংশন কলকে অ্যাপ্লিকেশনে ইন্টিগ্রেট করা

আমরা LLM থেকে ফরম্যাটকৃত প্রতিক্রিয়া পরীক্ষা করার পর, এখন এটি একটি অ্যাপ্লিকেশনে ইন্টিগ্রেট করা যাবে।

### ফ্লো পরিচালনা

এটি আমাদের অ্যাপ্লিকেশনে ইন্টিগ্রেট করতে নিচের ধাপগুলো নেয়া যাক:

1. প্রথমে, আমরা OpenAI সার্ভিসসমূহে কল করব এবং প্রতিক্রিয়া থেকে ফাংশন কল আইটেমগুলি বের করব `output`।

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. এখন আমরা ফাংশনটি সংজ্ঞায়িত করব যা Microsoft Learn API কল করে কোর্সের তালিকা পাবে:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   লক্ষ্য করুন কিভাবে আমরা একটি প্রকৃত পাইথন ফাংশন তৈরি করছি যা `functions` ভেরিয়েবলে উল্লেখিত ফাংশন নামের সাথে ম্যাপ করে। আমরা আসল API কল করছি ডেটা আনার জন্য। এখানে Microsoft Learn API ব্যবহার করে ট্রেনিং মডিউলগুলি খুঁজছি।

ঠিক আছে, আমরা `functions` ভেরিয়েবল এবং একটি পাইথন ফাংশন তৈরি করেছি, এখন কিভাবে LLM-কে বলতে হবে এই দুইটি ম্যাপ করা হয় যাতে আমাদের পাইথন ফাংশন কল হয়?

1. দেখতে হবে আমরা কি পাইথন ফাংশন কল করতে চাই কিনা, এজন্য LLM প্রতিক্রিয়া দেখতে হবে এবং দেখতে হবে কোনো `function_call` আইটেম আছে কি না এবং নির্দেশিত ফাংশন কল করতে হবে। নিচে কিভাবে চেক করবেন:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   এই তিনটি লাইন নিশ্চিত করে আমরা ফাংশনের নাম, আর্গুমেন্ট বের করি এবং কল করি:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   নিচে আমাদের কোড চালানোর আউটপুট:

   **আউটপুট**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. এখন আমরা আপডেট করা বার্তা `messages` LLM-এ পাঠাবো যাতে আমরা API JSON ফরম্যাট প্রতিক্রিয়ার বদলে প্রাকৃতিক ভাষায় প্রতিক্রিয়া পেতে পারি।

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **আউটপুট**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## নিয়োগ

Azure OpenAI ফাংশন কলিং শেখা চালিয়ে যেতে আপনি নিম্নলিখিতগুলি তৈরি করতে পারেন:

- ফাংশনের আরও প্যারামিটার যা শিক্ষার্থীদের আরও কোর্স খুঁজে পেতে সাহায্য করতে পারে।
- আরেকটি ফাংশন কল তৈরি করুন যা শিক্ষার্থীর মাতৃভাষা মত আরও তথ্য গ্রহণ করে
- ফাংশন কল এবং/অথবা API কল কোন উপযুক্ত কোর্স না ফেরালে ত্রুটি সংক্রান্ত হ্যান্ডলিং তৈরি করুন

সূত্র: কিভাবে এবং কোথায় এই ডেটা পাওয়া যায় দেখতে [Learn API reference documentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) পৃষ্ঠা অনুসরণ করুন।

## দুর্দান্ত কাজ! যাত্রা চালিয়ে যেতে থাকুন

এই পাঠ শেষ করার পর, আমাদের [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) দেখুন আপনার জেনারেটিভ AI জ্ঞান উন্নত করার জন্য!

লেসন ১২-এ যান, যেখানে আমরা দেখব [AI অ্যাপ্লিকেশনগুলোর জন্য UX ডিজাইন](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) কিভাবে করা হয়!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->