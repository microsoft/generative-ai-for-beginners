# টেক্সট জেনারেশন অ্যাপ তৈরি

[![টেক্সট জেনারেশন অ্যাপ তৈরি](../../../translated_images/bn/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(এই পাঠের ভিডিও দেখতে উপরের ছবিতে ক্লিক করুন)_

এই পাঠ্যক্রমে এ পর্যন্ত আপনি প্রম্পটের মতো মূল ধারণা এবং “প্রম্পট ইঞ্জিনিয়ারিং” নামে একটি সম্পূর্ণ শাস্ত্র সম্পর্কে জেনেছেন। ChatGPT, Office 365, Microsoft Power Platform-সহ অনেক টুলে কোনো কাজ সম্পন্ন করতে প্রম্পট ব্যবহার করা যায়।

অ্যাপে এমন অভিজ্ঞতা যোগ করতে হলে আপনাকে প্রম্পট, কমপ্লিশন-এর মতো ধারণা বুঝতে হবে এবং কাজের জন্য একটি লাইব্রেরি বেছে নিতে হবে। এই অধ্যায়ে ঠিক সেগুলোই শিখবেন।

## ভূমিকা

এই অধ্যায়ে আপনি:

- openai লাইব্রেরি এবং এর মূল ধারণাগুলো সম্পর্কে জানবেন।
- openai ব্যবহার করে একটি টেক্সট জেনারেশন অ্যাপ তৈরি করবেন।
- টেক্সট জেনারেশন অ্যাপ তৈরি করতে prompt, temperature এবং tokens-এর মতো ধারণা কীভাবে ব্যবহার করতে হয় তা বুঝবেন।

## শেখার লক্ষ্য

এই পাঠের শেষে আপনি পারবেন:

- টেক্সট জেনারেশন অ্যাপ কী তা ব্যাখ্যা করতে।
- openai ব্যবহার করে একটি টেক্সট জেনারেশন অ্যাপ তৈরি করতে।
- বিভিন্ন ধরনের আউটপুট পেতে আপনার অ্যাপকে কম বা বেশি tokens ব্যবহার করার জন্য কনফিগার করতে এবং temperature পরিবর্তন করতে।

## টেক্সট জেনারেশন অ্যাপ কী?

সাধারণত কোনো অ্যাপ তৈরি করলে তাতে নিচের মতো কোনো ধরনের ইন্টারফেস থাকে:

- কমান্ড-ভিত্তিক। কনসোল অ্যাপ হলো প্রচলিত অ্যাপ, যেখানে আপনি একটি কমান্ড লিখলে সেটি কোনো কাজ সম্পন্ন করে। উদাহরণস্বরূপ, `git` একটি কমান্ড-ভিত্তিক অ্যাপ।
- ব্যবহারকারী ইন্টারফেস (UI)। কিছু অ্যাপে গ্রাফিক্যাল ইউজার ইন্টারফেস থাকে (GUIs) যেখানে আপনি বোতামে ক্লিক করেন, টেক্সট লেখেন, বিকল্প নির্বাচন করেন এবং আরও অনেক কিছু করেন।

### কনসোল ও UI অ্যাপের সীমাবদ্ধতা আছে

এর সঙ্গে এমন একটি কমান্ড-ভিত্তিক অ্যাপের তুলনা করুন, যেখানে আপনি একটি কমান্ড লেখেন:

- **এটি সীমিত**. আপনি যেকোনো কমান্ড লিখতে পারেন না, কেবল অ্যাপটি যে কমান্ডগুলো সমর্থন করে সেগুলোই লিখতে পারেন।
- **নির্দিষ্ট ভাষাভিত্তিক**. কিছু অ্যাপ অনেক ভাষা সমর্থন করে, কিন্তু ডিফল্টভাবে অ্যাপটি একটি নির্দিষ্ট ভাষার জন্য তৈরি করা হয়—যদিও আপনি পরে আরও ভাষার সমর্থন যোগ করতে পারেন।

### টেক্সট জেনারেশন অ্যাপের সুবিধা

তাহলে টেক্সট জেনারেশন অ্যাপ কীভাবে আলাদা?

টেক্সট জেনারেশন অ্যাপে আপনার স্বাধীনতা বেশি; আপনি নির্দিষ্ট কিছু কমান্ড বা কোনো একটি ইনপুট ভাষার মধ্যে সীমাবদ্ধ নন। বরং অ্যাপটির সঙ্গে যোগাযোগ করতে আপনি স্বাভাবিক ভাষা ব্যবহার করতে পারেন। আরেকটি সুবিধা হলো, আপনি এমন একটি ডেটা উৎসের সঙ্গে যোগাযোগ করছেন, যেটিকে বিপুল পরিমাণ তথ্যের ওপর প্রশিক্ষণ দেওয়া হয়েছে। অন্যদিকে, প্রচলিত অ্যাপের তথ্য হয়তো কেবল ডেটাবেসে থাকা তথ্যের মধ্যেই সীমাবদ্ধ।

### টেক্সট জেনারেশন অ্যাপ দিয়ে কী তৈরি করতে পারি?

আপনি অনেক কিছু তৈরি করতে পারেন। উদাহরণস্বরূপ:

- **চ্যাটবট**. আপনার কোম্পানি ও এর পণ্যের মতো বিষয় সম্পর্কে প্রশ্নের উত্তর দেওয়া চ্যাটবট একটি উপযুক্ত ব্যবহার হতে পারে।
- **সহায়ক টুল**. LLM-গুলো টেক্সটের সারসংক্ষেপ করা, টেক্সট থেকে অন্তর্দৃষ্টি বের করা, জীবনবৃত্তান্তের মতো টেক্সট তৈরি করা—এ ধরনের কাজে বেশ ভালো।
- **কোড সহকারী**. আপনি যে ল্যাঙ্গুয়েজ মডেল ব্যবহার করছেন তার ওপর নির্ভর করে, কোড লিখতে সাহায্য করে এমন একটি কোড সহকারী তৈরি করতে পারেন। উদাহরণস্বরূপ, কোড লেখার সহায়তায় GitHub Copilot-এর মতো পণ্য এবং ChatGPT ব্যবহার করতে পারেন।

## কীভাবে শুরু করব?

এর জন্য আপনাকে LLM-এর সঙ্গে সংযোগ স্থাপনের উপায় খুঁজে বের করতে হবে। সাধারণত এর দুটি পদ্ধতি আছে:

- একটি API ব্যবহার করুন। এখানে আপনি আপনার প্রম্পটসহ ওয়েব অনুরোধ তৈরি করবেন এবং তৈরি হওয়া টেক্সট ফেরত পাবেন।
- একটি লাইব্রেরি ব্যবহার করুন। লাইব্রেরি API কলগুলোকে আড়াল করে এবং সেগুলো ব্যবহার করা সহজ করে।

## লাইব্রেরি/SDK

LLM-এর সঙ্গে কাজ করার জন্য কয়েকটি পরিচিত লাইব্রেরি রয়েছে, যেমন:

- **openai**, এই লাইব্রেরির সাহায্যে আপনার মডেলের সঙ্গে সংযোগ স্থাপন করে প্রম্পট পাঠানো সহজ হয়।

এরপর রয়েছে উচ্চতর স্তরে কাজ করে এমন লাইব্রেরি, যেমন:

- **Langchain**. Langchain বেশ পরিচিত এবং Python সমর্থন করে।
- **Semantic Kernel**. Semantic Kernel হলো Microsoft-এর একটি লাইব্রেরি, যা C#, Python এবং Java ভাষা সমর্থন করে।

## openai দিয়ে প্রথম অ্যাপ

চলুন দেখি, কীভাবে আমাদের প্রথম অ্যাপ তৈরি করা যায়, কোন লাইব্রেরি লাগবে, কতটুকু প্রয়োজন এবং আরও অনেক কিছু।

### openai ইনস্টল করুন

OpenAI বা Azure OpenAI-এর সঙ্গে যোগাযোগ করার জন্য অনেক লাইব্রেরি রয়েছে। C#, Python, JavaScript, Java-সহ আরও অনেক প্রোগ্রামিং ভাষাও ব্যবহার করা যায়। আমরা `openai` Python লাইব্রেরিটি বেছে নিয়েছি, তাই এটি ইনস্টল করতে `pip` ব্যবহার করব।

```bash
pip install openai
```

### একটি রিসোর্স তৈরি করুন

নিচের ধাপগুলো অনুসরণ করুন:

- Azure-এ একটি অ্যাকাউন্ট তৈরি করুন [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI ব্যবহারের অনুমতি নিন। এখানে যান [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) এবং ব্যবহারের অনুমতির জন্য অনুরোধ করুন।

  > [!NOTE]
  > এই লেখা তৈরির সময় Azure OpenAI ব্যবহারের অনুমতির জন্য আবেদন করতে হয়।

- Python ইনস্টল করুন <https://www.python.org/>
- একটি Azure OpenAI Service রিসোর্স তৈরি করুন। কীভাবে রিসোর্স তৈরি করবেন, তা জানতে এই নির্দেশিকা দেখুন [একটি রিসোর্স তৈরি করুন](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API key এবং endpoint খুঁজে বের করুন

এবার আপনার `openai` লাইব্রেরিকে জানাতে হবে কোন API key ব্যবহার করতে হবে। API key খুঁজে পেতে Azure OpenAI রিসোর্সের “Keys and Endpoint” বিভাগে যান এবং “Key 1”-এর মান কপি করুন।

![Azure Portal-এর Keys and Endpoint রিসোর্স পৃষ্ঠা](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

এখন এই তথ্য কপি করা হয়েছে, তাই লাইব্রেরিগুলোকে এটি ব্যবহার করতে বলি।

> [!NOTE]
> আপনার API key কোড থেকে আলাদা রাখা ভালো। পরিবেশ ভেরিয়েবল ব্যবহার করে তা করতে পারেন।
>
> - পরিবেশ ভেরিয়েবলটি সেট করুন `OPENAI_API_KEY` আপনার API key হিসেবে।
>   `export OPENAI_API_KEY='sk-...'`

### Azure কনফিগারেশন সেটআপ

আপনি যদি Azure OpenAI (ব্যবহার করেন, যা এখন Microsoft Foundry-এর অংশ), তাহলে কনফিগারেশন সেটআপ করার পদ্ধতি এখানে দেওয়া হলো। আমরা প্রচলিত `OpenAI` ক্লায়েন্ট ব্যবহার করছি, যা Azure OpenAI `/openai/v1/` endpoint-এর সঙ্গে সংযুক্ত। এটি Responses API-এর সঙ্গে কাজ করে এবং এর জন্য কোনো `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

উপরের কোডে আমরা নিচের বিষয়গুলো সেট করছি:

- `api_key`, এটি Azure Portal বা Microsoft Foundry portal-এ পাওয়া আপনার API key।
- `base_url`, এটি আপনার Foundry রিসোর্সের endpoint, যার সঙ্গে `/openai/v1/` যুক্ত করা হয়েছে। স্থিতিশীল v1 endpoint কোনো `api_version` ম্যানেজমেন্ট ছাড়াই OpenAI ও Azure OpenAI উভয়ের ক্ষেত্রে কাজ করে।

> [!NOTE] > `os.environ` পরিবেশ ভেরিয়েবল পড়ে। এটি ব্যবহার করে আপনি পরিবেশ ভেরিয়েবল পড়তে পারেন, যেমন `AZURE_OPENAI_API_KEY` এবং `AZURE_OPENAI_ENDPOINT`। আপনার টার্মিনালে অথবা `dotenv`.

## টেক্সট তৈরি করুন

টেক্সট তৈরি করতে `responses.create` মেথডের মাধ্যমে Responses API ব্যবহার করতে হয়। এখানে একটি উদাহরণ দেওয়া হলো:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

উপরের কোডে আমরা একটি response তৈরি করি এবং কোন model ব্যবহার করতে চাই ও প্রম্পটটি পাঠাই। এরপর `response.output_text`.

### এর মাধ্যমে তৈরি হওয়া টেক্সট প্রিন্ট করি।

বহু-ধাপের কথোপকথন `input` Responses API এক-ধাপের টেক্সট জেনারেশন এবং বহু-ধাপের চ্যাটবট—উভয়ের জন্যই উপযুক্ত। কথোপকথন তৈরি করতে আপনি

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

এ মেসেজের একটি তালিকা দেবেন:

## এই সুবিধা সম্পর্কে আরও জানবেন পরবর্তী একটি অধ্যায়ে।

অনুশীলন—আপনার প্রথম টেক্সট জেনারেশন অ্যাপ

1. এখন আমরা openai কীভাবে সেটআপ ও কনফিগার করতে হয় তা শিখেছি, তাই আপনার প্রথম টেক্সট জেনারেশন অ্যাপ তৈরি করার সময় হয়েছে। অ্যাপটি তৈরি করতে এই ধাপগুলো অনুসরণ করুন:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > একটি ভার্চুয়াল এনভায়রনমেন্ট তৈরি করে openai ইনস্টল করুন: `venv\Scripts\activate` আপনি Windows ব্যবহার করলে লিখুন `source venv/bin/activate`.

   > [!NOTE]
   > এর পরিবর্তে [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) এখানে গিয়ে আপনার Azure OpenAI key খুঁজুন `Open AI` এবং `Open AI resource` খুঁজে বের করে নির্বাচন করুন `Keys and Endpoint` তারপর নির্বাচন করুন `Key 1` এবং

1. এর মানটি কপি করুন। _একটি_ ফাইল তৈরি করে তাতে নিচের কোড দিন:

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
   > আপনি যদি সাধারণ OpenAI (Azure নয়)ব্যবহার করেন, তাহলে `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ছাড়া `base_url`) এবং deployment name-এর পরিবর্তে `gpt-5-mini` এর মতো একটি model name দিন।

   আপনার নিচের মতো একটি আউটপুট দেখতে পাওয়ার কথা:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## বিভিন্ন কাজের জন্য বিভিন্ন ধরনের প্রম্পট

এখন আপনি প্রম্পট ব্যবহার করে কীভাবে টেক্সট তৈরি করতে হয় তা দেখেছেন। আপনার একটি চালু প্রোগ্রামও আছে, যেটি পরিবর্তন করে বিভিন্ন ধরনের টেক্সট তৈরি করতে পারেন।

প্রম্পট দিয়ে নানা ধরনের কাজ করা যায়। উদাহরণস্বরূপ:

- **একটি নির্দিষ্ট ধরনের টেক্সট তৈরি করুন**. উদাহরণস্বরূপ, আপনি কবিতা বা কুইজের জন্য প্রশ্ন তৈরি করতে পারেন।
- **তথ্য খুঁজুন**. তথ্য খুঁজতে প্রম্পট ব্যবহার করতে পারেন। উদাহরণস্বরূপ: ‘ওয়েব ডেভেলপমেন্টে CORS বলতে কী বোঝায়?’
- **কোড তৈরি করুন**. কোড তৈরির জন্য প্রম্পট ব্যবহার করতে পারেন। উদাহরণস্বরূপ, ইমেইল যাচাই করতে ব্যবহৃত রেগুলার এক্সপ্রেশন তৈরি করা, অথবা একটি ওয়েব অ্যাপের মতো সম্পূর্ণ প্রোগ্রাম তৈরি করা।

## আরও বাস্তবসম্মত ব্যবহার: রেসিপি জেনারেটর

ভাবুন, বাড়িতে আপনার কিছু উপকরণ আছে এবং আপনি সেগুলো দিয়ে কিছু রান্না করতে চান। সে জন্য আপনার একটি রেসিপি দরকার। রেসিপি খুঁজতে সার্চ ইঞ্জিন ব্যবহার করতে পারেন, অথবা LLM-কে দিয়ে খুঁজিয়ে নিতে পারেন।

আপনি এ রকম একটি প্রম্পট লিখতে পারেন:

> “নিচের উপকরণগুলো দিয়ে তৈরি খাবারের ৫টি রেসিপি দেখান: মুরগির মাংস, আলু ও গাজর। প্রতিটি রেসিপিতে ব্যবহৃত সব উপকরণের তালিকা দিন।”

উপরের প্রম্পটের উত্তরে আপনি এ রকম কিছু পেতে পারেন:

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

এই ফলাফলটি দারুণ—এখন আমি জানি কী রান্না করব। এই পর্যায়ে যেসব উন্নতি কাজে লাগতে পারে:

- আমার পছন্দ নয় বা যেগুলোতে আমার অ্যালার্জি আছে, সেসব উপকরণ বাদ দেওয়া।
- বাড়িতে সব উপকরণ না থাকলে কেনাকাটার তালিকা তৈরি করা।

উপরের পরিস্থিতিগুলোর জন্য আরেকটি প্রম্পট যোগ করি:

> “রসুনে আমার অ্যালার্জি আছে, তাই রসুন আছে এমন রেসিপিগুলো বাদ দিয়ে অন্য উপকরণ দিয়ে সেগুলো প্রতিস্থাপন করুন। এছাড়াও, বাড়িতে আগে থেকেই মুরগির মাংস, আলু ও গাজর আছে—এটি বিবেচনায় রেখে রেসিপিগুলোর জন্য একটি কেনাকাটার তালিকা তৈরি করুন।”

এখন আপনি একটি নতুন ফলাফল পাবেন, যেমন:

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

এগুলো আপনার পাঁচটি রেসিপি—এগুলোর কোনোটিতেই রসুন নেই। বাড়িতে আগে থেকেই যা আছে, তা বিবেচনায় রেখে একটি কেনাকাটার তালিকাও পেয়েছেন।

## অনুশীলন—একটি রেসিপি জেনারেটর তৈরি করুন

এখন আমরা একটি পরিস্থিতি পরীক্ষা করে দেখেছি। এবার সেই পরিস্থিতি অনুযায়ী কোড লিখি। এ জন্য নিচের ধাপগুলো অনুসরণ করুন:

1. আগে থেকে থাকা _ফাইলটিকে_ শুরুর ভিত্তি হিসেবে ব্যবহার করুন
1. খুঁজে বের করুন `prompt` ভেরিয়েবলটি এবং এর কোড নিচের মতো পরিবর্তন করুন:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   এখন কোডটি চালালে এ রকম একটি আউটপুট দেখতে পাওয়ার কথা:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > মনে রাখবেন, আপনার LLM নির্ধারিত নয়; তাই প্রতিবার প্রোগ্রাম চালালে ভিন্ন ফলাফল পেতে পারেন।

   দারুণ, এবার দেখি কীভাবে আরও উন্নতি করা যায়। কোডটিকে নমনীয় করতে চাই, যাতে উপকরণ ও রেসিপির সংখ্যা পরিবর্তন করা যায়।

1. চলুন, নিচের মতো করে কোডটি পরিবর্তন করি:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   কোডটি পরীক্ষা করে চালালে এ রকম ফলাফল দেখা যেতে পারে:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ফিল্টার ও কেনাকাটার তালিকা যোগ করে উন্নত করুন

এখন আমাদের একটি কার্যকর অ্যাপ আছে, যা রেসিপি তৈরি করতে পারে এবং নমনীয়ও—কারণ এটি ব্যবহারকারীর ইনপুটের ওপর নির্ভর করে। ব্যবহারকারী রেসিপির সংখ্যা এবং ব্যবহৃত উপকরণ, দুটোই নির্ধারণ করতে পারেন।

এটিকে আরও উন্নত করতে আমরা নিচের সুবিধাগুলো যোগ করতে চাই:

- **উপকরণ বাদ দিন**. আমাদের পছন্দ নয় বা যেগুলোতে অ্যালার্জি আছে, সেসব উপকরণ বাদ দেওয়ার সুবিধা চাই। এই পরিবর্তন আনতে আমরা বিদ্যমান প্রম্পটটি সম্পাদনা করে এর শেষে একটি ফিল্টার শর্ত যোগ করতে পারি, যেমন:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  উপরে আমরা `{filter}` প্রম্পটের শেষে যোগ করেছি এবং ব্যবহারকারীর কাছ থেকে ফিল্টারের মানও নিয়েছি।

  এখন প্রোগ্রামটি চালানোর সময় একটি নমুনা ইনপুট এ রকম হতে পারে:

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

  আপনি দেখতে পাচ্ছেন, দুধ আছে এমন সব রেসিপি বাদ পড়েছে। কিন্তু আপনি যদি ল্যাকটোজ সহ্য করতে না পারেন, তাহলে পনির আছে এমন রেসিপিও বাদ দিতে চাইতে পারেন—তাই বিষয়টি স্পষ্ট করে বলা দরকার।

- **কেনাকাটার তালিকা তৈরি করুন**. বাড়িতে আগে থেকেই যা আছে, তা বিবেচনায় রেখে আমরা একটি কেনাকাটার তালিকা তৈরি করতে চাই।

  এই সুবিধার জন্য, আমরা হয় একটি প্রম্পটেই সবকিছু করার চেষ্টা করতে পারি, নয়তো কাজটি দুটি প্রম্পটে ভাগ করতে পারি। দ্বিতীয় পদ্ধতিটি চেষ্টা করি। এখানে আমরা আরেকটি প্রম্পট যোগ করার পরামর্শ দিচ্ছি। তবে এটি কাজ করাতে হলে, আগের প্রম্পটের ফলাফলকে পরের প্রম্পটের প্রসঙ্গ হিসেবে যোগ করতে হবে।

  কোডে প্রথম প্রম্পটের ফলাফল প্রিন্ট করা হয় যে অংশে, সেটি খুঁজে বের করে তার নিচে এই কোড যোগ করুন:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  নিচের বিষয়গুলো লক্ষ করুন:

  1. প্রথম প্রম্পটের ফলাফল নতুন প্রম্পটে যোগ করে আমরা একটি নতুন প্রম্পট তৈরি করছি:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. আমরা একটি নতুন অনুরোধ করছি, তবে প্রথম প্রম্পটে যত tokens চেয়েছিলাম, সেটিও বিবেচনায় রাখছি। তাই এবার বলছি `max_output_tokens` এর মান 1200।

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     এই কোডটি চালিয়ে দেখলে আমরা এখন নিচের আউটপুট পাব:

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

এখন পর্যন্ত আমাদের কাছে এমন কোড আছে যা কাজ করে, তবে আরও উন্নতির জন্য কিছু পরিবর্তন করা উচিত। আমরা যা করতে পারি:

- **কোড থেকে গোপন তথ্য আলাদা করা**, যেমন API key। গোপন তথ্য কোডে রাখা উচিত নয়; সেগুলো নিরাপদ স্থানে সংরক্ষণ করা উচিত। কোড থেকে গোপন তথ্য আলাদা করতে আমরা environment variable এবং নিচের মতো লাইব্রেরি ব্যবহার করতে পারি `python-dotenv` ফাইল থেকে সেগুলো লোড করার জন্য। কোডে বিষয়টি এমন দেখাবে:

  1. একটি `.env` ফাইল তৈরি করুন যাতে নিচের বিষয়বস্তু থাকবে:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > মনে রাখবেন, Microsoft Foundry-তে Azure OpenAI-এর জন্য এর পরিবর্তে নিচের environment variable-গুলো সেট করতে হবে:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     কোডে environment variable-গুলো এভাবে লোড করবেন:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **টোকেনের দৈর্ঘ্য সম্পর্কে কিছু কথা**. আমাদের কাঙ্ক্ষিত টেক্সট তৈরি করতে কতগুলো টোকেন দরকার, তা বিবেচনা করা উচিত। টোকেনের জন্য অর্থ ব্যয় হয়, তাই সম্ভব হলে টোকেন ব্যবহারে সাশ্রয়ী হওয়ার চেষ্টা করা উচিত। উদাহরণস্বরূপ, আমরা কি প্রম্পটটি এমনভাবে লিখতে পারি যাতে কম টোকেন লাগে?

  ব্যবহৃত টোকেনের সংখ্যা বদলাতে আপনি `max_output_tokens` প্যারামিটার ব্যবহার করতে পারেন। উদাহরণস্বরূপ, ১০০টি টোকেন ব্যবহার করতে চাইলে এভাবে করবেন:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **temperature নিয়ে পরীক্ষা-নিরীক্ষা**. temperature সম্পর্কে আমরা এখনো কিছু বলিনি, তবে এটি আমাদের প্রোগ্রামের কর্মক্ষমতার একটি গুরুত্বপূর্ণ বিষয়। temperature-এর মান যত বেশি হবে, আউটপুট তত বেশি এলোমেলো হবে। বিপরীতে, মান যত কম হবে, আউটপুট তত বেশি অনুমানযোগ্য হবে। আপনার আউটপুটে বৈচিত্র্য চান কি না, তা বিবেচনা করুন।

  temperature বদলাতে আপনি `temperature` প্যারামিটার ব্যবহার করতে পারেন। উদাহরণস্বরূপ, temperature 0.5 ব্যবহার করতে চাইলে এভাবে করবেন:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > মনে রাখবেন, মান 1.0-এর যত কাছাকাছি হবে, আউটপুটে তত বেশি বৈচিত্র্য থাকবে।

- **Reasoning model ব্যবহার করে না `temperature`**. এটি ২০২৬ সালের একটি গুরুত্বপূর্ণ পরিবর্তন। Microsoft Foundry-তে বর্তমানে যেসব model deprecated নয়, সেগুলো হলো **reasoning model** (GPT-5 পরিবার, o-series) - এবং এগুলো **সমর্থন করে না `temperature` বা `top_p`** (এমনকি `max_tokens`-ও নয়; ব্যবহার করুন `max_output_tokens`)। আপনি যদি `temperature` পাঠান `gpt-5-mini` -এ, তাহলে "parameter not supported" ত্রুটি পাবেন। তাই ওপরের temperature উদাহরণটি পরীক্ষা করতে এমন একটি model ব্যবহার করুন যা এখনো sampling control সমর্থন করে - যেমন একটি open **Llama** model, যেমন `Llama-3.3-70B-Instruct` যেটি পাওয়া যায় [Microsoft Foundry model catalog-এ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)এবং যেটিকে Foundry Models / Azure AI Inference endpoint-এর মাধ্যমে কল করা হয় (একইভাবে যেভাবে `githubmodels-*` নমুনাগুলোতে করা হয়)। GPT-5-এর মতো reasoning model-এর আউটপুট ভিন্নভাবে নিয়ন্ত্রণ করতে হয়:
  - **প্রম্পট ইঞ্জিনিয়ারিং** - স্পষ্ট নির্দেশনা, উদাহরণ এবং কাঠামোবদ্ধ আউটপুট (পাঠ দেখুন [04 - প্রম্পট ইঞ্জিনিয়ারিং](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) আগে sampling-এর সেটিংস যে কাজ করত, তা করে।
  - **Reasoning control** - reasoning effort-এর মতো প্যারামিটার/verbosity, reasoning-এর গভীরতা এবং বিলম্ব ও খরচের মধ্যে ভারসাম্য নির্ধারণ করে।

  সংক্ষেপে: `temperature`/`top_p` এখনো অনেক model-এ ব্যবহারযোগ্য (Llama, Mistral, Phi এবং GPT-4.x পরিবার - যদিও GPT-4.x পর্যায়ক্রমে অবলুপ্ত হচ্ছে), তবে GPT-5-এর মতো reasoning model-এর ক্ষেত্রে প্রবণতা হলো প্রম্পট ইঞ্জিনিয়ারিং ও reasoning control ব্যবহার করা।

## অ্যাসাইনমেন্ট

এই অ্যাসাইনমেন্টে আপনি কী তৈরি করবেন তা নিজেই বেছে নিতে পারেন।

এখানে কিছু পরামর্শ দেওয়া হলো:

- রেসিপি জেনারেটর অ্যাপটি আরও উন্নত করতে পরিবর্তন করুন। temperature-এর মান ও প্রম্পট নিয়ে পরীক্ষা করে দেখুন কী তৈরি করতে পারেন।
- একটি "স্টাডি বাডি" তৈরি করুন। এই অ্যাপটি কোনো বিষয় সম্পর্কে প্রশ্নের উত্তর দিতে পারবে, যেমন Python। আপনি "Python-এর একটি নির্দিষ্ট বিষয় কী?"-এর মতো প্রম্পট দিতে পারেন, অথবা কোনো নির্দিষ্ট বিষয়ের কোড দেখাতে বলতে পারেন।
- একটি ইতিহাস বট তৈরি করুন যা ইতিহাসকে জীবন্ত করে তুলবে। বটকে কোনো ঐতিহাসিক চরিত্রের ভূমিকায় অভিনয় করতে নির্দেশ দিন এবং তার জীবন ও সময় সম্পর্কে প্রশ্ন করুন।

## সমাধান

### স্টাডি বাডি

নিচে একটি প্রাথমিক প্রম্পট দেওয়া হলো। দেখুন কীভাবে এটি ব্যবহার করে নিজের পছন্দমতো পরিবর্তন করতে পারেন।

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### ইতিহাস বট

আপনি নিচের প্রম্পটগুলো ব্যবহার করতে পারেন:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## জ্ঞান যাচাই

temperature ধারণাটি কী করে?

1. এটি আউটপুট কতটা এলোমেলো হবে তা নিয়ন্ত্রণ করে।
1. এটি উত্তর কত বড় হবে তা নিয়ন্ত্রণ করে।
1. এটি কতগুলো টোকেন ব্যবহৃত হবে তা নিয়ন্ত্রণ করে।

## 🚀 চ্যালেঞ্জ

অ্যাসাইনমেন্ট করার সময় temperature পরিবর্তন করে দেখুন; এটি 0, 0.5 এবং 1-এ সেট করার চেষ্টা করুন। মনে রাখবেন, 0-এ বৈচিত্র্য সবচেয়ে কম এবং 1-এ সবচেয়ে বেশি। আপনার অ্যাপের জন্য কোন মানটি সবচেয়ে ভালো কাজ করে?

## দারুণ কাজ! শেখা চালিয়ে যান

এই পাঠ শেষ করার পর আমাদের [Generative AI Learning সংগ্রহটি](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) দেখুন এবং Generative AI সম্পর্কে আপনার জ্ঞান আরও বাড়ান!

পাঠ ৭-এ যান, যেখানে আমরা দেখব কীভাবে [চ্যাট অ্যাপ্লিকেশন তৈরি করা যায়](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->