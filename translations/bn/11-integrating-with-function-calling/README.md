# ফাংশন কলিংয়ের সঙ্গে একীভূতকরণ

[![ফাংশন কলিংয়ের সঙ্গে একীভূতকরণ](../../../translated_images/bn/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

আগের পাঠগুলোতে আপনি এ পর্যন্ত বেশ কিছু শিখেছেন। তবে আমরা আরও উন্নতি করতে পারি। কিছু বিষয়ের সমাধান করা সম্ভব—যেমন, কীভাবে আরও সামঞ্জস্যপূর্ণ প্রতিক্রিয়া বিন্যাস পাওয়া যায়, যাতে পরবর্তী ধাপে প্রতিক্রিয়াটি নিয়ে কাজ করা সহজ হয়। এছাড়া, আমাদের অ্যাপ্লিকেশনকে আরও সমৃদ্ধ করতে অন্যান্য উৎস থেকে ডেটা যোগ করতে চাইতে পারি।

উপরে উল্লেখিত সমস্যাগুলোর সমাধান নিয়েই এই অধ্যায়ে আলোচনা করা হবে।

## ভূমিকা

এই পাঠে আলোচনা করা হবে:

- ফাংশন কলিং কী এবং এর ব্যবহারক্ষেত্রগুলো ব্যাখ্যা করা।
- Azure OpenAI ব্যবহার করে একটি ফাংশন কল তৈরি করা।
- একটি অ্যাপ্লিকেশনে ফাংশন কল একীভূত করা।

## শেখার লক্ষ্য

এই পাঠের শেষে আপনি পারবেন:

- ফাংশন কলিং ব্যবহারের উদ্দেশ্য ব্যাখ্যা করতে।
- Azure OpenAI Service ব্যবহার করে ফাংশন কল সেটআপ করতে।
- আপনার অ্যাপ্লিকেশনের ব্যবহারক্ষেত্রের জন্য কার্যকর ফাংশন কল ডিজাইন করতে।

## পরিস্থিতি: ফাংশন ব্যবহার করে আমাদের চ্যাটবটের উন্নতি

এই পাঠে আমরা আমাদের শিক্ষা-উদ্যোগের জন্য এমন একটি ফিচার তৈরি করতে চাই, যার মাধ্যমে ব্যবহারকারীরা চ্যাটবট ব্যবহার করে প্রযুক্তিগত কোর্স খুঁজে পেতে পারবেন। ব্যবহারকারীর দক্ষতার স্তর, বর্তমান ভূমিকা এবং আগ্রহের প্রযুক্তির সঙ্গে মানানসই কোর্স আমরা সুপারিশ করব।

এই পরিস্থিতিটি সম্পন্ন করতে আমরা একসঙ্গে ব্যবহার করব:

- `Azure OpenAI` ব্যবহারকারীর জন্য একটি চ্যাট অভিজ্ঞতা তৈরি করতে।
- `Microsoft Learn Catalog API` ব্যবহারকারীর অনুরোধের ভিত্তিতে কোর্স খুঁজে পেতে সাহায্য করতে।
- `Function Calling` ব্যবহারকারীর প্রশ্ন নিয়ে API অনুরোধ করার জন্য তা একটি ফাংশনে পাঠাতে।

শুরু করার জন্য, প্রথমেই দেখে নেওয়া যাক কেন আমরা ফাংশন কলিং ব্যবহার করতে চাই:

## ফাংশন কলিং কেন

ফাংশন কলিংয়ের আগে, LLM-এর প্রতিক্রিয়াগুলো ছিল অসংগঠিত ও অসামঞ্জস্যপূর্ণ। প্রতিক্রিয়ার প্রতিটি ধরন সামলানো যাবে কি না নিশ্চিত করতে ডেভেলপারদের জটিল যাচাইকরণ কোড লিখতে হতো। ব্যবহারকারীরা “স্টকহোমে এখনকার আবহাওয়া কেমন?”-এর মতো প্রশ্নের উত্তর পেতেন না। কারণ মডেলগুলো প্রশিক্ষণের সময় পর্যন্ত থাকা ডেটার মধ্যেই সীমাবদ্ধ ছিল।

নিচের সীমাবদ্ধতাগুলো কাটিয়ে ওঠার জন্য Azure OpenAI Service-এ ফাংশন কলিং ফিচার রয়েছে:

- **সামঞ্জস্যপূর্ণ প্রতিক্রিয়া বিন্যাস**. প্রতিক্রিয়ার বিন্যাস আরও ভালোভাবে নিয়ন্ত্রণ করতে পারলে, পরবর্তী ধাপে অন্যান্য সিস্টেমে প্রতিক্রিয়াটি আরও সহজে একীভূত করা যায়।
- **বাহ্যিক ডেটা**. চ্যাটের প্রসঙ্গে অ্যাপ্লিকেশনের অন্যান্য উৎস থেকে ডেটা ব্যবহার করার সক্ষমতা।

## একটি পরিস্থিতির মাধ্যমে সমস্যাটি তুলে ধরা

> আমরা আপনাকে ব্যবহার করার পরামর্শ দিচ্ছি [অন্তর্ভুক্ত নোটবুকটি](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) নিচের পরিস্থিতিটি চালাতে চাইলে। আমরা যে সমস্যাটি তুলে ধরছি, তা সমাধানে ফাংশন কীভাবে সাহায্য করতে পারে তা বোঝার জন্য আপনি পাশাপাশি শুধু পড়েও যেতে পারেন।

প্রতিক্রিয়ার বিন্যাসজনিত সমস্যাটি বোঝায়—এমন একটি উদাহরণ দেখা যাক:

ধরা যাক, শিক্ষার্থীদের জন্য সঠিক কোর্স সুপারিশ করতে আমরা তাদের ডেটার একটি ডেটাবেস তৈরি করতে চাই। নিচে দুজন শিক্ষার্থীর বিবরণ দেওয়া হয়েছে, যেগুলোর ডেটা প্রায় একই রকম।

1. আমাদের Azure OpenAI রিসোর্সের সঙ্গে সংযোগ তৈরি করুন:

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

   নিচে Azure OpenAI-তে সংযোগ কনফিগার করার কিছু Python কোড দেওয়া হয়েছে। যেহেতু আমরা v1 এন্ডপয়েন্ট ব্যবহার করি, তাই শুধু সেট করলেই হবে `api_key` এবং `base_url` (কোনো `api_version` প্রয়োজন নেই).

1. ভেরিয়েবল ব্যবহার করে দুজন শিক্ষার্থীর বিবরণ তৈরি করা `student_1_description` এবং `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   আমরা উপরের শিক্ষার্থীদের বিবরণগুলো একটি LLM-এ পাঠিয়ে ডেটা পার্স করতে চাই। পরে এই ডেটা আমাদের অ্যাপ্লিকেশনে ব্যবহার করে API-তে পাঠানো বা ডেটাবেসে সংরক্ষণ করা যাবে।

1. চলুন, দুটি অভিন্ন প্রম্পট তৈরি করি, যেখানে LLM-কে জানানো হবে আমরা কোন তথ্যগুলো চাই:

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

   উপরের প্রম্পটগুলো LLM-কে তথ্য বের করে JSON বিন্যাসে প্রতিক্রিয়া ফেরত দিতে নির্দেশ দেয়।

1. প্রম্পট ও Azure OpenAI-তে সংযোগ সেটআপ করার পর, এখন আমরা ব্যবহার করে LLM-এ প্রম্পট পাঠাব `client.responses.create`। আমরা প্রম্পটটি সংরক্ষণ করি `input` ভেরিয়েবলে এবং ভূমিকা নির্ধারণ করি `user`। এর মাধ্যমে চ্যাটবটে ব্যবহারকারীর লেখা বার্তার অনুকরণ করা হয়।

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

এখন আমরা দুটি অনুরোধই LLM-এ পাঠাতে পারি এবং এভাবে খুঁজে পাওয়া প্রতিক্রিয়াটি পরীক্ষা করতে পারি `openai_response1.output_text`.

1. সবশেষে, কল করে প্রতিক্রিয়াটিকে JSON বিন্যাসে রূপান্তর করতে পারি `json.loads`:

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

   প্রম্পট একই এবং বিবরণগুলোও কাছাকাছি হলেও, আমরা দেখতে পাচ্ছি যে `Grades` প্রপার্টির মানগুলো ভিন্নভাবে বিন্যস্ত হয়েছে; কারণ কখনো কখনো আমরা বিন্যাসটি পেতে পারি `3.7` অথবা `3.7 GPA` —যেমন।

   এর কারণ, LLM লিখিত প্রম্পটের অসংগঠিত ডেটা গ্রহণ করে এবং অসংগঠিত ডেটাই ফেরত দেয়। ডেটা সংরক্ষণ বা ব্যবহার করার সময় কী আশা করতে হবে তা জানার জন্য আমাদের একটি কাঠামোবদ্ধ বিন্যাস দরকার।

তাহলে বিন্যাসজনিত সমস্যার সমাধান কীভাবে করব? ফাংশন কলিং ব্যবহার করে আমরা নিশ্চিত করতে পারি যে কাঠামোবদ্ধ ডেটা ফেরত পাব। ফাংশন কলিংয়ের সময় LLM আসলে কোনো ফাংশন কল বা চালায় না। এর বদলে, আমরা LLM-কে তার প্রতিক্রিয়ার জন্য অনুসরণ করার মতো একটি কাঠামো তৈরি করে দিই। এরপর সেই কাঠামোবদ্ধ প্রতিক্রিয়া ব্যবহার করে আমাদের অ্যাপ্লিকেশনে কোন ফাংশন চালাতে হবে তা নির্ধারণ করি।

![ফাংশন প্রবাহ](../../../translated_images/bn/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

এরপর ফাংশন থেকে ফেরত পাওয়া তথ্য LLM-এ পাঠাতে পারি। তারপর LLM ব্যবহারকারীর প্রশ্নের উত্তর দিতে স্বাভাবিক ভাষায় প্রতিক্রিয়া জানাবে।

## ফাংশন কলের ব্যবহারক্ষেত্র

অনেক ধরনের ব্যবহারক্ষেত্রে ফাংশন কল আপনার অ্যাপের উন্নতি করতে পারে, যেমন:

- **বাহ্যিক টুল কল করা**. চ্যাটবট ব্যবহারকারীদের প্রশ্নের উত্তর দিতে বেশ ভালো। ফাংশন কলিং ব্যবহার করে চ্যাটবটগুলো ব্যবহারকারীর বার্তা দিয়ে নির্দিষ্ট কাজ সম্পন্ন করতে পারে। উদাহরণস্বরূপ, একজন শিক্ষার্থী চ্যাটবটকে বলতে পারে, “আমার এই বিষয়ে আরও সহায়তা দরকার—এ কথা জানিয়ে আমার প্রশিক্ষককে একটি ইমেইল পাঠাও।” এর মাধ্যমে একটি ফাংশন কল করা যেতে পারে `send_email(to: string, body: string)`

- **API বা ডেটাবেস কোয়েরি তৈরি করা**. ব্যবহারকারীরা স্বাভাবিক ভাষায় তথ্য চাইতে পারেন, যা রূপান্তরিত হয়ে বিন্যস্ত কোয়েরি বা API অনুরোধে পরিণত হয়। যেমন, কোনো শিক্ষক জানতে চাইতে পারেন, “সর্বশেষ অ্যাসাইনমেন্টটি কোন শিক্ষার্থীরা সম্পন্ন করেছে?”—এতে নামের একটি ফাংশন কল করা যেতে পারে `get_completed(student_name: string, assignment: int, current_status: string)`

- **কাঠামোবদ্ধ ডেটা তৈরি করা**. ব্যবহারকারীরা একটি পাঠ্যাংশ বা CSV থেকে গুরুত্বপূর্ণ তথ্য বের করতে LLM ব্যবহার করতে পারেন। উদাহরণস্বরূপ, একজন শিক্ষার্থী শান্তিচুক্তি বিষয়ে Wikipedia-র একটি নিবন্ধ থেকে AI ফ্ল্যাশকার্ড তৈরি করতে পারেন। নামের একটি ফাংশন ব্যবহার করে এটি করা যায় `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## আপনার প্রথম ফাংশন কল তৈরি করা

একটি ফাংশন কল তৈরি করার প্রক্রিয়ায় ৩টি প্রধান ধাপ রয়েছে:

1. **কল করা** আপনার ফাংশনগুলোর তালিকাসহ Responses API (টুল) এবং একটি ব্যবহারকারীর বার্তা।
2. **পড়া** কোনো কাজ সম্পাদন করতে মডেলের প্রতিক্রিয়া—যেমন একটি ফাংশন বা API কল চালানো।
3. **করা** আপনার ফাংশনের প্রতিক্রিয়াসহ Responses API-তে আরেকটি কল, যাতে সেই তথ্য ব্যবহার করে ব্যবহারকারীকে উত্তর দেওয়া যায়।

![LLM প্রবাহ](../../../translated_images/bn/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ধাপ ১ - বার্তা তৈরি করা

প্রথম ধাপ হলো একটি ব্যবহারকারীর বার্তা তৈরি করা। কোনো টেক্সট ইনপুটের মান নিয়ে এটি গতিশীলভাবে নির্ধারণ করা যায়, অথবা এখানে একটি মান দিতে পারেন। Responses API নিয়ে কাজ করার অভিজ্ঞতা এই প্রথম হলে, আমাদের সংজ্ঞায়িত করতে হবে `role` এবং `content` বার্তার।

বার্তার `role` হতে পারে `system` (নিয়ম তৈরি করা), `assistant` (মডেলের জন্য) অথবা `user` (শেষ ব্যবহারকারীর)। ফাংশন কলিংয়ের ক্ষেত্রে, আমরা এটি নির্ধারণ করব `user` এবং একটি উদাহরণ প্রশ্ন হিসেবে।

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ভিন্ন ভিন্ন ভূমিকা নির্ধারণ করলে LLM বুঝতে পারে কোনো কথা সিস্টেম বলছে, নাকি ব্যবহারকারী—এতে কথোপকথনের ইতিহাস তৈরি হয়, যার ওপর ভিত্তি করে LLM পরবর্তী উত্তর দিতে পারে।

### ধাপ ২ - ফাংশন তৈরি করা

এরপর আমরা একটি ফাংশন ও সেই ফাংশনের প্যারামিটার নির্ধারণ করব। এখানে আমরা শুধু একটি ফাংশন ব্যবহার করব, যার নাম `search_courses` তবে আপনি একাধিক ফাংশন তৈরি করতে পারেন।

> **গুরুত্বপূর্ণ** : ফাংশনগুলো LLM-কে পাঠানো সিস্টেম বার্তায় অন্তর্ভুক্ত থাকে এবং আপনার হাতে থাকা উপলভ্য টোকেনের সংখ্যার মধ্যেও গণ্য হয়।

নিচে আমরা ফাংশনগুলোকে আইটেমের একটি অ্যারে হিসেবে তৈরি করেছি। প্রতিটি আইটেম হলো flat Responses API ফরম্যাটের একটি টুল, যার প্রপার্টি রয়েছে `type`, `name`, `description` এবং `parameters`:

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

নিচে প্রতিটি ফাংশন ইনস্ট্যান্সের বর্ণনা আরও বিস্তারিতভাবে দেওয়া হলো:

- `name` - যে ফাংশনটি কল করতে চাই, তার নাম।
- `description` - ফাংশনটি কীভাবে কাজ করে তার বর্ণনা। এখানে নির্দিষ্ট ও স্পষ্ট হওয়া জরুরি।
- `parameters` - মডেলকে প্রতিক্রিয়ায় যে মানগুলো তৈরি করতে বলবেন, সেগুলোর তালিকা ও বিন্যাস। প্যারামিটারের অ্যারেতে আইটেম থাকে, যেগুলোর প্রপার্টি হলো:
  1.  `type` - প্রপার্টিগুলোর ডেটা টাইপ এখানে সংরক্ষিত হবে।
  1.  `properties` - মডেল তার প্রতিক্রিয়ায় যে নির্দিষ্ট মানগুলো ব্যবহার করবে, সেগুলোর তালিকা
      1. `name` - কী হলো সেই প্রপার্টির নাম, যা মডেল তার বিন্যস্ত প্রতিক্রিয়ায় ব্যবহার করবে; যেমন, `product`.
      1. `type` - এই প্রপার্টির ডেটা টাইপ; যেমন, `string`.
      1. `description` - নির্দিষ্ট প্রপার্টিটির বর্ণনা।

এছাড়াও একটি ঐচ্ছিক প্রপার্টি রয়েছে `required` - ফাংশন কল সম্পন্ন করার জন্য required প্রপার্টি।

### ধাপ ৩ - ফাংশন কল করা

ফাংশন সংজ্ঞায়িত করার পর, এখন সেটিকে Responses API-তে করা কলে অন্তর্ভুক্ত করতে হবে। আমরা এটি করি অনুরোধে যোগ করে `tools` । এক্ষেত্রে `tools=functions`.

এটি নির্ধারণ করার একটি বিকল্পও রয়েছে `tool_choice` -এ `auto`। এর মানে হলো, আমরা নিজেরা কোন ফাংশন কল হবে তা নির্ধারণ না করে ব্যবহারকারীর বার্তার ভিত্তিতে LLM-কে সিদ্ধান্ত নিতে দেব।

নিচে কিছু কোড আছে, যেখানে আমরা কল করি `client.responses.create`—লক্ষ্য করুন, আমরা কীভাবে নির্ধারণ করেছি `tools=functions` এবং `tool_choice="auto"` এর ফলে LLM-কে দেওয়া ফাংশনগুলো কখন কল করবে, সে বিষয়ে সিদ্ধান্ত নেওয়ার সুযোগ দেওয়া হয়েছে:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

এখন ফেরত আসা প্রতিক্রিয়ায় একটি `function_call` আইটেম অন্তর্ভুক্ত রয়েছে `response.output` যার চেহারা এমন:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

এখানে দেখা যাচ্ছে, ফাংশনটি `search_courses` কল করা হয়েছে এবং কোন আর্গুমেন্ট দিয়ে তা করা হয়েছে—যা JSON প্রতিক্রিয়ার `arguments` প্রপার্টিতে তালিকাভুক্ত আছে।

LLM-এর উপসংহার হলো, ফাংশনের আর্গুমেন্টের সঙ্গে মেলে এমন ডেটা পাওয়া গেছে; এটি Responses API কলে দেওয়া `input` প্যারামিটারের মান থেকে তথ্য বের করার সময় এটি করেছে। নিচে `messages` মানটি আবার দেখানো হলো:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

আপনি দেখতে পাচ্ছেন, `student`, `Azure` এবং `beginner` থেকে বের করা হয়েছে `messages` এবং ফাংশনে ইনপুট হিসেবে সেট করা হয়েছে। এভাবে ফাংশন ব্যবহার করলে প্রম্পট থেকে তথ্য বের করা যায়, পাশাপাশি LLM-কে কাঠামো দেওয়া এবং পুনর্ব্যবহারযোগ্য কার্যকারিতা পাওয়াও সম্ভব।

এরপর, আমাদের অ্যাপে এটি কীভাবে ব্যবহার করা যায় তা দেখতে হবে।

## অ্যাপ্লিকেশনে ফাংশন কল একীভূত করা

LLM থেকে পাওয়া বিন্যস্ত প্রতিক্রিয়া পরীক্ষা করার পর, এখন আমরা এটিকে একটি অ্যাপ্লিকেশনে একীভূত করতে পারি।

### প্রবাহ পরিচালনা করা

আমাদের অ্যাপ্লিকেশনে এটি একীভূত করতে, চলুন নিচের ধাপগুলো অনুসরণ করি:

1. প্রথমে, OpenAI পরিষেবাগুলোতে কল করি এবং প্রতিক্রিয়া থেকে ফাংশন কলের আইটেমগুলো বের করি `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. এখন Microsoft Learn API-তে কল করে কোর্সের তালিকা পাওয়ার জন্য ফাংশনটি সংজ্ঞায়িত করব:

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

   লক্ষ্য করুন, এখন আমরা একটি আসল Python ফাংশন তৈরি করছি, যা `functions` ভেরিয়েবলে দেওয়া ফাংশনের নামগুলোর সঙ্গে মিলে যায়। প্রয়োজনীয় ডেটা আনতে আমরা বাস্তব বাহ্যিক API কলও করছি। এক্ষেত্রে, প্রশিক্ষণ মডিউল খুঁজতে আমরা Microsoft Learn API ব্যবহার করছি।

আচ্ছা, আমরা তৈরি করেছি `functions` ভেরিয়েবল এবং সেই অনুযায়ী একটি Python ফাংশন। এখন কীভাবে LLM-কে জানাব যে এ দুটিকে কীভাবে একে অপরের সঙ্গে যুক্ত করতে হবে, যাতে আমাদের Python ফাংশনটি কল হয়?

1. আমাদের Python ফাংশন কল করতে হবে কি না তা বুঝতে, LLM-এর প্রতিক্রিয়া দেখে এর মধ্যে কোনো `function_call` আইটেম আছে কি না যাচাই করতে হবে এবং নির্দেশিত ফাংশনটি কল করতে হবে। নিচে উল্লেখ করা যাচাইটি কীভাবে করবেন তা দেখানো হলো:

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

   এই তিনটি লাইন ফাংশনের নাম ও আর্গুমেন্ট বের করে এবং ফাংশনটি কল করে:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   নিচে আমাদের কোড চালানোর পরের আউটপুট দেওয়া হলো:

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

1. এখন আমরা হালনাগাদ করা বার্তাটি পাঠাব, `messages` যাতে API-এর JSON বিন্যাসে প্রতিক্রিয়ার বদলে LLM থেকে স্বাভাবিক ভাষায় প্রতিক্রিয়া পেতে পারি।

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

## অ্যাসাইনমেন্ট

Azure OpenAI Function Calling সম্পর্কে আপনার শেখা চালিয়ে যেতে আপনি তৈরি করতে পারেন:

- ফাংশনের আরও কিছু প্যারামিটার, যা শিক্ষার্থীদের আরও কোর্স খুঁজে পেতে সাহায্য করতে পারে।
- শিক্ষার্থীর মাতৃভাষার মতো আরও তথ্য গ্রহণ করে—এমন আরেকটি ফাংশন কল তৈরি করুন
- ফাংশন কল এবং/অথবা API কল উপযুক্ত কোনো কোর্স না দিলে ত্রুটি সামলানোর ব্যবস্থা তৈরি করুন

ইঙ্গিত: অনুসরণ করুন [Learn API রেফারেন্স ডকুমেন্টেশনের](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) পাতাটি, যেখানে এই ডেটা কীভাবে এবং কোথায় পাওয়া যায় তা দেখানো হয়েছে।

## দারুণ কাজ! যাত্রা চালিয়ে যান

এই পাঠটি শেষ করার পর, দেখে নিন আমাদের [জেনারেটিভ AI শেখার সংগ্রহ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) জেনারেটিভ AI সম্পর্কে আপনার জ্ঞান আরও বাড়িয়ে নিতে!

১২তম পাঠে যান, যেখানে আমরা দেখব কীভাবে [AI অ্যাপ্লিকেশনের জন্য UX ডিজাইন করতে হয়](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->