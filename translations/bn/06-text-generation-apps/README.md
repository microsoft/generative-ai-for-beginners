# টেক্সট জেনারেশন অ্যাপ্লিকেশন তৈরি

[![টেক্সট জেনারেশন অ্যাপ্লিকেশন তৈরি](../../../translated_images/bn/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(এই পাঠের ভিডিও দেখতে উপরের ছবিতে ক্লিক করুন)_

এই পাঠ্যক্রমে আপনি এ পর্যন্ত দেখেছেন যে প্রম্পটের মতো মৌলিক ধারণা এবং এমনকি "প্রম্পট ইঞ্জিনিয়ারিং" নামে একটি সম্পূর্ণ শাখাও রয়েছে। ChatGPT, Office 365, Microsoft Power Platform এবং আরও অনেক টুল আপনাকে কোনো কাজ সম্পন্ন করতে প্রম্পট ব্যবহার করার সুবিধা দেয়।

কোনো অ্যাপে এমন অভিজ্ঞতা যোগ করতে হলে আপনাকে প্রম্পট, কমপ্লিশনের মতো ধারণা বুঝতে হবে এবং কাজের জন্য একটি লাইব্রেরি বেছে নিতে হবে। এই অধ্যায়ে আপনি ঠিক সেটিই শিখবেন।

## ভূমিকা

এই অধ্যায়ে আপনি:

- openai লাইব্রেরি এবং এর মূল ধারণাগুলো সম্পর্কে জানবেন।
- openai ব্যবহার করে একটি টেক্সট জেনারেশন অ্যাপ তৈরি করবেন।
- টেক্সট জেনারেশন অ্যাপ তৈরি করতে প্রম্পট, টেম্পারেচার এবং টোকেনের মতো ধারণা কীভাবে ব্যবহার করতে হয়, তা বুঝবেন।

## শিক্ষার লক্ষ্য

এই পাঠ শেষে আপনি পারবেন:

- টেক্সট জেনারেশন অ্যাপ কী, তা ব্যাখ্যা করতে।
- openai ব্যবহার করে একটি টেক্সট জেনারেশন অ্যাপ তৈরি করতে।
- বৈচিত্র্যময় আউটপুটের জন্য আপনার অ্যাপে বেশি বা কম টোকেন ব্যবহার এবং টেম্পারেচার পরিবর্তনের সেটিং করতে।

## টেক্সট জেনারেশন অ্যাপ কী?

সাধারণত কোনো অ্যাপ তৈরি করলে তাতে নিচের মতো কোনো ধরনের ইন্টারফেস থাকে:

- কমান্ডভিত্তিক। কনসোল অ্যাপ হলো এমন সাধারণ অ্যাপ যেখানে আপনি একটি কমান্ড টাইপ করলে সেটি একটি কাজ সম্পন্ন করে। উদাহরণস্বরূপ, `git` একটি কমান্ডভিত্তিক অ্যাপ।
- ইউজার ইন্টারফেস (UI)। কিছু অ্যাপে গ্রাফিক্যাল ইউজার ইন্টারফেস (GUI) থাকে, যেখানে আপনি বোতামে ক্লিক করতে, টেক্সট লিখতে, বিকল্প বেছে নিতে এবং আরও অনেক কিছু করতে পারেন।

### কনসোল ও UI অ্যাপের সীমাবদ্ধতা

এটিকে এমন একটি কমান্ডভিত্তিক অ্যাপের সঙ্গে তুলনা করুন যেখানে আপনি একটি কমান্ড টাইপ করেন:

- **এটি সীমিত**. আপনি যেকোনো কমান্ড টাইপ করতে পারবেন না, শুধু অ্যাপটি যেগুলো সমর্থন করে সেগুলোই পারবেন।
- **ভাষাভিত্তিক**. কিছু অ্যাপ অনেক ভাষা সমর্থন করে, তবে ডিফল্টভাবে অ্যাপটি একটি নির্দিষ্ট ভাষার জন্য তৈরি হয়, যদিও আপনি আরও ভাষার সমর্থন যোগ করতে পারেন।

### টেক্সট জেনারেশন অ্যাপের সুবিধা

তাহলে একটি টেক্সট জেনারেশন অ্যাপ কীভাবে আলাদা?

টেক্সট জেনারেশন অ্যাপে আপনি বেশি নমনীয়তা পান; আপনি নির্দিষ্ট কিছু কমান্ড বা কোনো নির্দিষ্ট ইনপুট ভাষায় সীমাবদ্ধ নন। বরং অ্যাপের সঙ্গে যোগাযোগ করতে স্বাভাবিক ভাষা ব্যবহার করতে পারেন। আরেকটি সুবিধা হলো, আপনি এমন একটি ডেটা উৎসের সঙ্গে কাজ করছেন যা বিপুল পরিমাণ তথ্য দিয়ে প্রশিক্ষিত, অথচ একটি প্রচলিত অ্যাপ ডেটাবেসে থাকা তথ্যেই সীমাবদ্ধ থাকতে পারে।

### টেক্সট জেনারেশন অ্যাপ দিয়ে আমি কী তৈরি করতে পারি?

আপনি অনেক কিছু তৈরি করতে পারেন। যেমন:

- **একটি চ্যাটবট**. আপনার কোম্পানি ও তার পণ্যের মতো বিষয় নিয়ে প্রশ্নের উত্তর দেওয়া একটি চ্যাটবট ভালো বিকল্প হতে পারে।
- **সহায়ক**. টেক্সটের সারাংশ তৈরি, টেক্সট থেকে অন্তর্দৃষ্টি পাওয়া, জীবনবৃত্তান্তের মতো টেক্সট তৈরি করা এবং আরও নানা কাজে LLM অত্যন্ত কার্যকর।
- **কোড সহকারী**. আপনি কোন ভাষা মডেল ব্যবহার করছেন তার ওপর নির্ভর করে, কোড লিখতে সাহায্য করে এমন একটি কোড সহকারী তৈরি করতে পারেন। উদাহরণস্বরূপ, কোড লিখতে সহায়তার জন্য GitHub Copilot-এর মতো পণ্যের পাশাপাশি ChatGPT ব্যবহার করতে পারেন।

## আমি কীভাবে শুরু করব?

আপনাকে একটি LLM-এর সঙ্গে সংযোগ করার উপায় খুঁজতে হবে, যার জন্য সাধারণত নিচের দুটি পদ্ধতি ব্যবহৃত হয়:

- একটি API ব্যবহার করুন। এখানে আপনি প্রম্পট দিয়ে ওয়েব রিকোয়েস্ট তৈরি করেন এবং জেনারেট করা টেক্সট ফেরত পান।
- একটি লাইব্রেরি ব্যবহার করুন। লাইব্রেরিগুলো API কলগুলোকে আবৃত করে এবং সেগুলো ব্যবহার সহজ করে।

Microsoft Foundry-এর ক্ষেত্রে ডিপ্লয় করার আগে অনুসরণ করুন [প্রোভাইডার ও লাইফসাইকেল সেটআপ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
। [স্বতন্ত্র Python রেসিপি নমুনাটি](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
অনুমোদিত রিসোর্স কী অথবা [কীবিহীন Microsoft Entra ID প্রমাণীকরণ সমর্থন করে](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
প্রমাণীকরণের এই পরিবর্তন শুধু এই স্ক্রিপ্টের ক্ষেত্রে প্রযোজ্য; নোটবুক এবং
TypeScript উদাহরণগুলোতে নথিভুক্ত কী-ভিত্তিক সেটআপই বহাল থাকে।

## লাইব্রেরি/SDK

LLM নিয়ে কাজ করার জন্য কয়েকটি সুপরিচিত লাইব্রেরি রয়েছে, যেমন:

- **openai**, এই লাইব্রেরি আপনার মডেলের সঙ্গে সংযোগ করা এবং প্রম্পট পাঠানো সহজ করে।

এ ছাড়া আরও উচ্চ স্তরে কাজ করে এমন লাইব্রেরি রয়েছে, যেমন:

- **Langchain**. Langchain সুপরিচিত এবং Python সমর্থন করে।
- **Semantic Kernel**. Semantic Kernel হলো Microsoft-এর একটি লাইব্রেরি, যা C#, Python এবং Java ভাষা সমর্থন করে।

## openai ব্যবহার করে প্রথম অ্যাপ

চলুন দেখি কীভাবে আমাদের প্রথম অ্যাপ তৈরি করতে পারি, কোন লাইব্রেরিগুলো প্রয়োজন, কতটা কাজ করতে হবে ইত্যাদি।

### openai ইনস্টল করুন

OpenAI বা Azure OpenAI-এর সঙ্গে কাজ করার জন্য অনেক লাইব্রেরি রয়েছে। C#, Python, JavaScript, Java এবং আরও অনেক প্রোগ্রামিং ভাষাও ব্যবহার করা যায়। আমরা বেছে নিয়েছি `openai` Python লাইব্রেরি, তাই এটি ইনস্টল করতে ব্যবহার করব `pip` ।

```bash
pip install openai
```

### একটি রিসোর্স তৈরি করুন

আপনাকে নিচের ধাপগুলো সম্পন্ন করতে হবে:

- Azure-এ একটি অ্যাকাউন্ট তৈরি করুন [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI-তে অ্যাক্সেস পান। যান [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) এবং অ্যাক্সেসের জন্য অনুরোধ করুন।

  > [!NOTE]
  > লেখার সময় Azure OpenAI-তে অ্যাক্সেসের জন্য আবেদন করতে হয়।

- Python ইনস্টল করুন <https://www.python.org/>
- একটি Azure OpenAI Service রিসোর্স তৈরি করুন। কীভাবে [একটি রিসোর্স তৈরি করতে হয়](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API কী ও এন্ডপয়েন্ট খুঁজে বের করুন

এখন আপনার `openai` লাইব্রেরিকে কোন API কী ব্যবহার করতে হবে তা জানাতে হবে। আপনার API কী খুঁজতে Azure OpenAI রিসোর্সের "Keys and Endpoint" বিভাগে যান এবং "Key 1"-এর মান কপি করুন।

![Azure Portal-এ Keys and Endpoint রিসোর্স ব্লেড](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

এখন এই তথ্য কপি করা হয়েছে, চলুন লাইব্রেরিগুলোকে এটি ব্যবহার করতে নির্দেশ দিই।

> [!NOTE]
> আপনার API কী কোড থেকে আলাদা রাখা ভালো। এনভায়রনমেন্ট ভেরিয়েবল ব্যবহার করে এটি করতে পারেন।
>
> - এনভায়রনমেন্ট ভেরিয়েবল সেট করুন `OPENAI_API_KEY` আপনার API কী-তে।
>   `export OPENAI_API_KEY='sk-...'`

### Azure কনফিগারেশন সেটআপ

আপনি যদি Azure OpenAI ব্যবহার করেন (এখন Microsoft Foundry-এর অংশ), তাহলে এভাবে কনফিগারেশন সেট আপ করবেন। আমরা স্ট্যান্ডার্ড `OpenAI` ক্লায়েন্টকে Azure OpenAI-এর `/openai/v1/` এন্ডপয়েন্টে নির্দেশ করে ব্যবহার করি, যা Responses API-এর সঙ্গে কাজ করে এবং প্রয়োজন হয় না `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

উপরে আমরা নিচের বিষয়গুলো সেট করছি:

- `api_key`, এটি আপনার API কী, যা Azure Portal বা Microsoft Foundry পোর্টালে পাওয়া যায়।
- `base_url`, এটি আপনার Foundry রিসোর্সের এন্ডপয়েন্ট, যার শেষে `/openai/v1/` যোগ করা হয়েছে। স্থিতিশীল v1 এন্ডপয়েন্ট OpenAI এবং Azure OpenAI উভয়ের সঙ্গেই কাজ করে, যার জন্য প্রয়োজন নেই `api_version` ব্যবস্থাপনার।

> [!NOTE] > `os.environ` এনভায়রনমেন্ট ভেরিয়েবল পড়ে। আপনি এটি ব্যবহার করে এমন এনভায়রনমেন্ট ভেরিয়েবল পড়তে পারেন, যেমন `AZURE_OPENAI_API_KEY` এবং `AZURE_OPENAI_ENDPOINT`। এই এনভায়রনমেন্ট ভেরিয়েবলগুলো আপনার টার্মিনালে অথবা এমন একটি লাইব্রেরি ব্যবহার করে সেট করুন, যেমন `dotenv`.

## টেক্সট জেনারেট করুন

টেক্সট জেনারেট করার উপায় হলো Responses API ব্যবহার করা, `responses.create` মেথডের মাধ্যমে। এখানে একটি উদাহরণ:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

উপরের কোডে আমরা একটি রেসপন্স তৈরি করি এবং যে মডেলটি ব্যবহার করতে চাই সেটি ও প্রম্পট পাঠাই। এরপর জেনারেট করা টেক্সট প্রিন্ট করি এর মাধ্যমে: `response.output_text`.

### একাধিক টার্নের কথোপকথন

Responses API একক টার্নে টেক্সট জেনারেশন এবং একাধিক টার্নের চ্যাটবট উভয়ের জন্যই উপযোগী—আপনি মেসেজের একটি তালিকা দেন `input` এ, একটি কথোপকথন গড়ে তুলতে:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

পরবর্তী একটি অধ্যায়ে এই কার্যকারিতা সম্পর্কে আরও জানা যাবে।

## অনুশীলন - আপনার প্রথম টেক্সট জেনারেশন অ্যাপ

এখন আমরা openai কীভাবে সেট আপ ও কনফিগার করতে হয় তা শিখেছি, তাই আপনার প্রথম টেক্সট জেনারেশন অ্যাপ তৈরির সময় এসেছে। অ্যাপ তৈরি করতে এই ধাপগুলো অনুসরণ করুন:

1. একটি ভার্চুয়াল এনভায়রনমেন্ট তৈরি করুন এবং openai ইনস্টল করুন:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > আপনি Windows ব্যবহার করলে টাইপ করুন `venv\Scripts\activate` এর পরিবর্তে `source venv/bin/activate`.

   > [!NOTE]
   > আপনার Azure OpenAI কী খুঁজতে যান [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) এবং অনুসন্ধান করুন `Open AI` এবং নির্বাচন করুন `Open AI resource` তারপর নির্বাচন করুন `Keys and Endpoint` এবং কপি করুন `Key 1` এর মান।

1. একটি _app.py_ ফাইল তৈরি করুন এবং তাতে নিচের কোডটি দিন:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > আপনি যদি সরাসরি OpenAI ব্যবহার করেন (Azure নয়), ব্যবহার করুন `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ছাড়া `base_url`) এবং ডিপ্লয়মেন্ট নামের বদলে এমন একটি মডেলের নাম দিন, যেমন `gpt-6-luna` । দেখুন [প্রোভাইডার-নির্দিষ্ট লাইফসাইকেল পর্যালোচনা](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure এবং সরাসরি OpenAI-এর সময়সূচি ভিন্ন।

   আপনার নিচের মতো একটি আউটপুট দেখতে পাওয়ার কথা:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## বিভিন্ন কাজের জন্য বিভিন্ন ধরনের প্রম্পট

এখন আপনি দেখেছেন কীভাবে প্রম্পট ব্যবহার করে টেক্সট জেনারেট করতে হয়। এমনকি আপনার একটি চালু প্রোগ্রামও রয়েছে, যা বিভিন্ন ধরনের টেক্সট জেনারেট করতে পরিবর্তন করতে পারেন।

প্রম্পট নানা ধরনের কাজে ব্যবহার করা যায়। যেমন:

- **নির্দিষ্ট ধরনের টেক্সট জেনারেট করা**. উদাহরণস্বরূপ, আপনি কবিতা, কুইজের প্রশ্ন ইত্যাদি জেনারেট করতে পারেন।
- **তথ্য খোঁজা**. আপনি তথ্য খুঁজতে প্রম্পট ব্যবহার করতে পারেন, যেমন: 'ওয়েব ডেভেলপমেন্টে CORS-এর অর্থ কী?'।
- **কোড জেনারেট করা**. আপনি কোড জেনারেট করতে প্রম্পট ব্যবহার করতে পারেন, যেমন ইমেইল যাচাইয়ের জন্য একটি রেগুলার এক্সপ্রেশন তৈরি করা কিংবা একটি ওয়েব অ্যাপের মতো সম্পূর্ণ প্রোগ্রামই জেনারেট করা।

## আরও ব্যবহারিক একটি প্রয়োগ: রেসিপি জেনারেটর

ধরুন আপনার বাড়িতে কিছু উপকরণ আছে এবং আপনি কিছু রান্না করতে চান। সে জন্য আপনার একটি রেসিপি দরকার। রেসিপি খুঁজতে আপনি সার্চ ইঞ্জিন ব্যবহার করতে পারেন অথবা একটি LLM ব্যবহার করতে পারেন।

আপনি এভাবে একটি প্রম্পট লিখতে পারেন:

> "নিচের উপকরণগুলো দিয়ে তৈরি খাবারের ৫টি রেসিপি দেখাও: মুরগির মাংস, আলু এবং গাজর। প্রতিটি রেসিপিতে ব্যবহৃত সব উপকরণের তালিকা দাও"

উপরের প্রম্পট দিলে আপনি এমন একটি উত্তর পেতে পারেন:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

এই ফলাফলটি ভালো, আমি জানি কী রান্না করব। এখন যে উন্নতিগুলো কাজে আসতে পারে:

- আমার অপছন্দের বা অ্যালার্জি আছে এমন উপকরণ বাদ দেওয়া।
- বাড়িতে সব উপকরণ না থাকলে কেনাকাটার একটি তালিকা তৈরি করা।

উপরের ক্ষেত্রগুলোর জন্য চলুন আরেকটি প্রম্পট যোগ করি:

> "আমার অ্যালার্জি থাকায় অনুগ্রহ করে রসুনযুক্ত রেসিপিগুলো বাদ দিয়ে অন্য কিছু দিয়ে সেগুলো প্রতিস্থাপন করো। এ ছাড়া, আমার বাড়িতে মুরগির মাংস, আলু ও গাজর আগে থেকেই আছে বিবেচনা করে রেসিপিগুলোর জন্য একটি কেনাকাটার তালিকা তৈরি করো।"

এখন আপনি একটি নতুন ফলাফল পেয়েছেন, যথা:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

এগুলো আপনার পাঁচটি রেসিপি, যেগুলোতে রসুনের উল্লেখ নেই। পাশাপাশি বাড়িতে আগে থেকে কী আছে তা বিবেচনা করে একটি কেনাকাটার তালিকাও পেয়েছেন।

## অনুশীলন - একটি রেসিপি জেনারেটর তৈরি করুন

এখন আমরা একটি পরিস্থিতি দেখেছি, চলুন দেখানো পরিস্থিতি অনুযায়ী কোড লিখি। তা করতে এই ধাপগুলো অনুসরণ করুন:

1. বিদ্যমান _app.py_ ফাইলটি শুরুর ভিত্তি হিসেবে ব্যবহার করুন
1. খুঁজে বের করুন `prompt` ভেরিয়েবলটি এবং এর কোড নিচের মতো পরিবর্তন করুন:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   এখন কোড চালালে আপনি এমন একটি আউটপুট দেখতে পাবেন:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > নোট: আপনার LLM অনির্ধারণমূলক, তাই প্রতিবার প্রোগ্রাম চালানোর সময় ভিন্ন ফলাফল পেতে পারেন।

   দারুণ, চলুন দেখি কীভাবে আরও উন্নতি করা যায়। উন্নতির জন্য কোডটি নমনীয় হতে হবে, যাতে উপকরণ ও রেসিপির সংখ্যা উন্নত ও পরিবর্তন করা যায়।

1. চলুন নিচের মতো করে কোড পরিবর্তন করি:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   পরীক্ষার জন্য কোড চালালে এমন দেখা যেতে পারে:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ফিল্টার ও কেনাকাটার তালিকা যোগ করে উন্নতি করুন

এখন আমাদের একটি কার্যকর অ্যাপ রয়েছে যা রেসিপি তৈরি করতে পারে এবং এটি নমনীয়, কারণ এটি রেসিপির সংখ্যা ও ব্যবহৃত উপকরণ উভয়ের জন্য ব্যবহারকারীর ইনপুটের ওপর নির্ভর করে।

এটিকে আরও উন্নত করতে আমরা নিচের বিষয়গুলো যোগ করতে চাই:

- **উপকরণ বাদ দেওয়া**. আমরা অপছন্দের বা অ্যালার্জি আছে এমন উপকরণ বাদ দিতে চাই। এই পরিবর্তনের জন্য বিদ্যমান প্রম্পটটি সম্পাদনা করে এর শেষে এভাবে একটি ফিল্টার শর্ত যোগ করতে পারি:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  উপরে আমরা যোগ করি `{filter}` প্রম্পটের শেষে এবং ব্যবহারকারীর কাছ থেকে ফিল্টারের মানও সংগ্রহ করি।

  এখন প্রোগ্রাম চালানোর একটি উদাহরণ ইনপুট এমন হতে পারে:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  আপনি দেখতে পাচ্ছেন, দুধযুক্ত সব রেসিপি বাদ দেওয়া হয়েছে। তবে আপনার ল্যাকটোজ অসহিষ্ণুতা থাকলে পনিরযুক্ত রেসিপিও বাদ দিতে চাইতে পারেন, তাই স্পষ্টভাবে বলা প্রয়োজন।

- **একটি কেনাকাটার তালিকা তৈরি করা**. বাড়িতে আগে থেকে কী আছে তা বিবেচনা করে আমরা একটি কেনাকাটার তালিকা তৈরি করতে চাই।

  এই কার্যকারিতার জন্য আমরা হয় একটি প্রম্পটেই সব সমাধান করার চেষ্টা করতে পারি, নয়তো দুটি প্রম্পটে ভাগ করতে পারি। চলুন দ্বিতীয় পদ্ধতিটি চেষ্টা করি। এখানে আমরা আরেকটি প্রম্পট যোগ করার পরামর্শ দিচ্ছি, তবে সেটি কাজ করার জন্য প্রথম প্রম্পটের ফলাফল দ্বিতীয় প্রম্পটে প্রসঙ্গ হিসেবে যোগ করতে হবে।

  কোডে প্রথম প্রম্পটের ফলাফল প্রিন্ট করে এমন অংশটি খুঁজে বের করুন এবং তার নিচে নিম্নলিখিত কোড যোগ করুন:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  নিচের বিষয়গুলো লক্ষ করুন:

  1. প্রথম প্রম্পট থেকে পাওয়া ফলাফলটি নতুন প্রম্পটে যোগ করে আমরা একটি নতুন প্রম্পট তৈরি করছি:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. আমরা একটি নতুন অনুরোধ তৈরি করি, তবে প্রথম প্রম্পটে কতগুলো টোকেন চেয়েছিলাম সেটিও বিবেচনায় রাখি। তাই এবার বলি `max_output_tokens` হলো ১২০০।

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     এই কোডটি চালিয়ে দেখলে, এখন আমরা নিচের আউটপুটটি পাই:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## আপনার সেটআপ উন্নত করুন

এ পর্যন্ত আমাদের কাছে এমন কোড আছে যা কাজ করে, তবে আরও উন্নতির জন্য কিছু পরিবর্তন করা উচিত। আমাদের যা করা উচিত:

- **গোপন তথ্য কোড থেকে আলাদা রাখুন**, যেমন API কী। গোপন তথ্য কোডে রাখা উচিত নয়; সেগুলো নিরাপদ স্থানে সংরক্ষণ করতে হবে। গোপন তথ্য কোড থেকে আলাদা রাখতে আমরা এনভায়রনমেন্ট ভেরিয়েবল এবং `python-dotenv` এর মতো লাইব্রেরি ব্যবহার করে ফাইল থেকে সেগুলো লোড করতে পারি। কোডে এটি দেখতে এমন হবে:

  1. একটি `.env` ফাইল তৈরি করে তাতে নিচের বিষয়বস্তু যোগ করুন:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > মনে রাখবেন, Microsoft Foundry-তে Azure OpenAI ব্যবহার করলে এর বদলে নিচের এনভায়রনমেন্ট ভেরিয়েবলগুলো সেট করতে হবে:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     কোডে এনভায়রনমেন্ট ভেরিয়েবলগুলো এভাবে লোড করবেন:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **টোকেনের দৈর্ঘ্য সম্পর্কে কিছু কথা**. আমরা যে লেখাটি তৈরি করতে চাই, তার জন্য কতগুলো টোকেন দরকার তা বিবেচনা করা উচিত। টোকেনের জন্য অর্থ খরচ হয়, তাই সম্ভব হলে ব্যবহৃত টোকেনের সংখ্যা সাশ্রয়ী রাখার চেষ্টা করা উচিত। উদাহরণস্বরূপ, কম টোকেন ব্যবহার করার মতো করে কি আমরা প্রম্পটটি লিখতে পারি?

  ব্যবহৃত টোকেনের সংখ্যা পরিবর্তন করতে, আপনি `max_output_tokens` প্যারামিটারটি ব্যবহার করতে পারেন। উদাহরণস্বরূপ, আপনি যদি ১০০টি টোকেন ব্যবহার করতে চান, তাহলে এভাবে করবেন:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **টেম্পারেচার নিয়ে পরীক্ষা-নিরীক্ষা**. এ পর্যন্ত আমরা টেম্পারেচার নিয়ে কথা বলিনি, তবে আমাদের প্রোগ্রাম কীভাবে কাজ করে তা বোঝার জন্য এটি একটি গুরুত্বপূর্ণ বিষয়। টেম্পারেচারের মান যত বেশি হবে, আউটপুট তত বেশি এলোমেলো হবে। বিপরীতে, টেম্পারেচারের মান যত কম হবে, আউটপুট তত বেশি অনুমানযোগ্য হবে। আপনার আউটপুটে বৈচিত্র্য চান কি না, তা ভেবে দেখুন।

  টেম্পারেচার পরিবর্তন করতে, আপনি `temperature` প্যারামিটারটি ব্যবহার করতে পারেন। উদাহরণস্বরূপ, আপনি যদি ০.৫ টেম্পারেচার ব্যবহার করতে চান, তাহলে এভাবে করবেন:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > মনে রাখবেন, মান ১.০-এর যত কাছাকাছি হবে, আউটপুটে বৈচিত্র্য তত বেশি হবে।

- **স্যাম্পলিং মডেল ও রিজনিং সেটিংয়ের ওপর নির্ভরশীল**. এই উদাহরণগুলোতে ব্যবহার করা হয়েছে `gpt-6-luna` রিজনিং বন্ধ রেখে। `githubmodels-*` টেম্পারেচার নোটবুক ও JavaScript নমুনায় Chat Completions ব্যবহার করা হয়েছে, তাই সেগুলো সেট করে `reasoning_effort="none"` এবং `max_completion_tokens` এর বদলে। টেম্পারেচার তুলনা করার সময় এই সেটিংটি রাখুন। আগের `gpt-5-mini` নমুনাগুলোতে এই স্যাম্পলিং নিয়ন্ত্রণের সুবিধা ছিল না, আর আগের হোস্ট করা Llama বিকল্পটি আমাদের পর্যালোচনার সময়সীমার আগেই অবসর নেবে। রিজনিং চালু থাকা কোনো মডেল ব্যবহার করলে, ব্যবহার করুন:
  - **প্রম্পট ইঞ্জিনিয়ারিং** - স্পষ্ট নির্দেশনা, উদাহরণ এবং সুসংগঠিত আউটপুট (পাঠটি দেখুন [০৪ - প্রম্পট ইঞ্জিনিয়ারিং](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) স্যাম্পলিং নিয়ন্ত্রণগুলোর কাজ করে।
  - **রিজনিং নিয়ন্ত্রণ** - রিজনিংয়ের প্রচেষ্টার মতো প্যারামিটারগুলো/রিজনিংয়ের গভীরতার সঙ্গে ল্যাটেন্সি ও খরচের ভারসাম্য রাখে।

  দেখুন [GPT-6 প্যারামিটার নির্দেশিকা](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) এবং [Azure-এর রিজনিং সমর্থন](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) মডেল পরিবর্তন করার আগে। রিজনিং-সক্ষম মডেল মানেই যে সেটি স্যাম্পলিং নিয়ন্ত্রণ গ্রহণ করবে, তা নয়। টোকেনের ছোট সীমার মধ্যেও রিজনিং টোকেন অন্তর্ভুক্ত থাকে, তাই দৃশ্যমান আউটপুটের জন্য জায়গা রাখতে এই সংক্ষিপ্ত অনুশীলনগুলোতে রিজনিং বন্ধ রাখা হয়েছে।

## অ্যাসাইনমেন্ট

এই অ্যাসাইনমেন্টে আপনি কী তৈরি করবেন, তা বেছে নিতে পারেন।

কয়েকটি পরামর্শ:

- রেসিপি জেনারেটর অ্যাপটি আরও উন্নত করতে পরিবর্তন করুন। টেম্পারেচারের বিভিন্ন মান এবং প্রম্পট নিয়ে পরীক্ষা করে দেখুন, কী তৈরি করতে পারেন।
- একটি “স্টাডি বাডি” তৈরি করুন। এই অ্যাপটি কোনো বিষয় সম্পর্কে প্রশ্নের উত্তর দিতে পারবে—যেমন Python। আপনি এমন প্রম্পট দিতে পারেন: “Python-এ একটি নির্দিষ্ট বিষয় কী?”, অথবা কোনো নির্দিষ্ট বিষয়ের কোড দেখানোর প্রম্পট দিতে পারেন।
- ইতিহাসের বট: ইতিহাসকে জীবন্ত করে তুলুন। বটটিকে কোনো ঐতিহাসিক চরিত্রের ভূমিকায় অভিনয় করতে বলুন এবং তার জীবন ও সময়কাল সম্পর্কে প্রশ্ন করুন।

## সমাধান

### স্টাডি বাডি

নিচে একটি প্রাথমিক প্রম্পট দেওয়া হলো। এটি কীভাবে ব্যবহার করে নিজের পছন্দমতো পরিবর্তন করা যায়, তা দেখুন।

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### ইতিহাসের বট

ব্যবহার করতে পারেন এমন কয়েকটি প্রম্পট এখানে দেওয়া হলো:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## জ্ঞান যাচাই

টেম্পারেচার ধারণাটি কী কাজ করে?

1. এটি আউটপুট কতটা এলোমেলো হবে তা নিয়ন্ত্রণ করে।
1. এটি উত্তরের আকার কত বড় হবে তা নিয়ন্ত্রণ করে।
1. কতগুলো টোকেন ব্যবহার হবে তা নিয়ন্ত্রণ করে।

## 🚀 চ্যালেঞ্জ

অ্যাসাইনমেন্টটি করার সময় টেম্পারেচারের মান বদলে দেখুন—০, ০.৫ এবং ১ সেট করে পরীক্ষা করুন। মনে রাখবেন, ০-তে বৈচিত্র্য সবচেয়ে কম, আর ১-এ সবচেয়ে বেশি। আপনার অ্যাপের জন্য কোন মানটি সবচেয়ে ভালো কাজ করে?

## দারুণ কাজ! আপনার শেখা চালিয়ে যান

এই পাঠটি শেষ করার পর, দেখে নিন আমাদের [জেনারেটিভ এআই শেখার সংগ্রহ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) জেনারেটিভ এআই সম্পর্কে আপনার জ্ঞান আরও বাড়াতে!

পাঠ ৭-এ যান। সেখানে আমরা দেখব কীভাবে [চ্যাট অ্যাপ্লিকেশন তৈরি করতে হয়](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->