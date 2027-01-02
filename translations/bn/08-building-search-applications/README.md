# একটি সার্চ অ্যাপ্লিকেশন তৈরি

[![জেনারেটিভ AI এবং লার্জ ল্যাঙ্গুয়েজ মডেলের পরিচিতি](../../../translated_images/bn/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _এই পাঠের ভিডিও দেখতে উপরের ছবিতে ক্লিক করুন_

LLM-এর ব্যবহার শুধু চ্যাটবট ও টেক্সট তৈরিতেই সীমাবদ্ধ নয়। Embedding ব্যবহার করে সার্চ অ্যাপ্লিকেশনও তৈরি করা যায়। Embedding হলো ডেটার সংখ্যাসূচক উপস্থাপনা, যা ভেক্টর নামেও পরিচিত। এগুলো ডেটার অর্থভিত্তিক সার্চে ব্যবহার করা যায়।

এই পাঠে আপনি আমাদের শিক্ষা-বিষয়ক স্টার্টআপের জন্য একটি সার্চ অ্যাপ্লিকেশন তৈরি করবেন। আমাদের স্টার্টআপ একটি অলাভজনক প্রতিষ্ঠান, যা উন্নয়নশীল দেশগুলোর শিক্ষার্থীদের বিনামূল্যে শিক্ষা প্রদান করে। স্টার্টআপটির প্রচুর YouTube ভিডিও রয়েছে, যেগুলো থেকে শিক্ষার্থীরা AI সম্পর্কে শিখতে পারে। প্রতিষ্ঠানটি এমন একটি সার্চ অ্যাপ্লিকেশন তৈরি করতে চায়, যার মাধ্যমে শিক্ষার্থীরা প্রশ্ন লিখে YouTube ভিডিও খুঁজতে পারবে।

উদাহরণস্বরূপ, একজন শিক্ষার্থী 'Jupyter Notebook কী?' বা 'Azure ML কী' লিখতে পারে। সার্চ অ্যাপ্লিকেশনটি তখন প্রশ্নের সঙ্গে প্রাসঙ্গিক YouTube ভিডিওর একটি তালিকা দেখাবে। আরও ভালো ব্যাপার হলো, এটি ভিডিওর যে অংশে প্রশ্নের উত্তর রয়েছে, সেই অংশের একটি লিংকও দেবে।

## পরিচিতি

এই পাঠে আমরা আলোচনা করব:

- অর্থভিত্তিক সার্চ বনাম কীওয়ার্ড সার্চ।
- Text Embedding কী।
- একটি Text Embedding Index তৈরি।
- একটি Text Embedding Index-এ সার্চ করা।

## শেখার লক্ষ্য

এই পাঠ শেষ করার পর আপনি পারবেন:

- অর্থভিত্তিক ও কীওয়ার্ড সার্চের পার্থক্য বুঝতে।
- Text Embedding কী তা ব্যাখ্যা করতে।
- ডেটা খোঁজার জন্য Embedding ব্যবহার করে একটি অ্যাপ্লিকেশন তৈরি করতে।

## কেন একটি সার্চ অ্যাপ্লিকেশন তৈরি করবেন?

একটি সার্চ অ্যাপ্লিকেশন তৈরি করলে ডেটা খোঁজার জন্য Embedding কীভাবে ব্যবহার করতে হয় তা বুঝতে পারবেন। পাশাপাশি, শিক্ষার্থীরা দ্রুত তথ্য খুঁজে পেতে ব্যবহার করতে পারে এমন একটি সার্চ অ্যাপ্লিকেশন কীভাবে তৈরি করতে হয়, তাও শিখবেন।

এই পাঠে Microsoft-এর [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube চ্যানেলের ট্রান্সক্রিপ্টগুলোর একটি Embedding Index রয়েছে। AI Show একটি YouTube চ্যানেল, যেখানে AI ও মেশিন লার্নিং সম্পর্কে শেখানো হয়। Embedding Index-এ ২০২৩ সালের অক্টোবর পর্যন্ত প্রতিটি YouTube ট্রান্সক্রিপ্টের Embedding রয়েছে। আমাদের স্টার্টআপের জন্য একটি সার্চ অ্যাপ্লিকেশন তৈরি করতে আপনি এই Embedding Index ব্যবহার করবেন। সার্চ অ্যাপ্লিকেশনটি ভিডিওর যে অংশে প্রশ্নের উত্তর রয়েছে, সেই অংশের একটি লিংক দেয়। শিক্ষার্থীদের জন্য প্রয়োজনীয় তথ্য দ্রুত খুঁজে পাওয়ার এটি একটি দারুণ উপায়।

'আপনি কি Azure ML-এর সঙ্গে rstudio ব্যবহার করতে পারেন?' প্রশ্নটির জন্য একটি অর্থভিত্তিক কোয়েরির উদাহরণ নিচে দেওয়া হলো। YouTube URL-টি দেখুন; এতে একটি টাইমস্ট্যাম্প রয়েছে, যা আপনাকে ভিডিওর যে অংশে প্রশ্নের উত্তর রয়েছে সেখানে নিয়ে যায়।

!['আপনি কি Azure ML-এর সঙ্গে rstudio ব্যবহার করতে পারেন' প্রশ্নের অর্থভিত্তিক কোয়েরি](../../../translated_images/bn/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## অর্থভিত্তিক সার্চ কী?

আপনি হয়তো ভাবছেন, অর্থভিত্তিক সার্চ কী? অর্থভিত্তিক সার্চ হলো এমন একটি সার্চ পদ্ধতি, যা প্রাসঙ্গিক ফলাফল দিতে কোয়েরির শব্দগুলোর অর্থ ব্যবহার করে।

এখানে একটি অর্থভিত্তিক সার্চের উদাহরণ দেওয়া হলো। ধরুন, আপনি একটি গাড়ি কিনতে চাইছেন এবং 'আমার স্বপ্নের গাড়ি' লিখে সার্চ করলেন। অর্থভিত্তিক সার্চ বুঝতে পারে যে আপনি গাড়ি নিয়ে `dreaming` করছেন না, বরং আপনার `ideal` গাড়িটি কিনতে চাইছেন। অর্থভিত্তিক সার্চ আপনার উদ্দেশ্য বুঝে প্রাসঙ্গিক ফলাফল দেয়। এর বিকল্প হলো `keyword search` যা আক্ষরিক অর্থে গাড়ি নিয়ে স্বপ্নের সন্ধান করবে এবং প্রায়ই অপ্রাসঙ্গিক ফলাফল দেবে।

## Text Embedding কী?

[Text embedding](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) হলো টেক্সট উপস্থাপনের একটি পদ্ধতি, যা ব্যবহৃত হয় [প্রাকৃতিক ভাষা প্রক্রিয়াকরণে](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst)। Text embedding হলো টেক্সটের অর্থভিত্তিক সংখ্যাসূচক উপস্থাপনা। মেশিনের জন্য সহজবোধ্য উপায়ে ডেটা উপস্থাপন করতে Embedding ব্যবহার করা হয়। Text embedding তৈরির অনেক মডেল রয়েছে; এই পাঠে আমরা OpenAI Embedding Model ব্যবহার করে embedding তৈরির ওপর মনোযোগ দেব।

একটি উদাহরণ দেখা যাক। ধরুন, AI Show YouTube চ্যানেলের একটি পর্বের ট্রান্সক্রিপ্টে নিচের টেক্সটটি রয়েছে:

```text
Today we are going to learn about Azure Machine Learning.
```

আমরা টেক্সটটি OpenAI Embedding API-তে পাঠাব এবং এটি ১৫৩৬টি সংখ্যা নিয়ে গঠিত নিচের embedding বা ভেক্টরটি ফিরিয়ে দেবে। ভেক্টরের প্রতিটি সংখ্যা টেক্সটের একটি ভিন্ন দিক উপস্থাপন করে। সংক্ষেপে, এখানে ভেক্টরের প্রথম ১০টি সংখ্যা দেওয়া হলো।

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Embedding Index কীভাবে তৈরি করা হয়?

এই পাঠের Embedding Index কয়েকটি Python স্ক্রিপ্ট দিয়ে তৈরি করা হয়েছে। স্ক্রিপ্টগুলোর নির্দেশনাসহ আপনি পাবেন [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) ফাইলে, যা এই পাঠের 'scripts` ফোল্ডারে রয়েছে। এই পাঠ সম্পূর্ণ করতে স্ক্রিপ্টগুলো চালানোর প্রয়োজন নেই, কারণ Embedding Index আপনাকে দেওয়া হয়েছে।

স্ক্রিপ্টগুলো নিম্নলিখিত কাজগুলো করে:

1. প্রতিটি YouTube ভিডিওর ট্রান্সক্রিপ্ট ডাউনলোড করা হয় [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) প্লেলিস্ট থেকে।
2. ব্যবহার করে [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), YouTube ট্রান্সক্রিপ্টের প্রথম ৩ মিনিট থেকে বক্তার নাম বের করার চেষ্টা করা হয়। প্রতিটি ভিডিওর বক্তার নাম Embedding Index-এ সংরক্ষিত হয়, যার নাম `embedding_index_3m.json`.
3. এরপর ট্রান্সক্রিপ্টের টেক্সট ভাগ করা হয় **৩ মিনিটের টেক্সট অংশে**. অংশটির Embedding যেন অসম্পূর্ণ না হয় এবং সার্চের জন্য আরও ভালো প্রসঙ্গ পাওয়া যায়, তা নিশ্চিত করতে পরবর্তী অংশের প্রায় ২০টি শব্দ এতে অন্তর্ভুক্ত করা হয়।
4. এরপর প্রতিটি টেক্সট অংশ OpenAI Chat API-তে পাঠানো হয়, যাতে টেক্সটটি ৬০ শব্দে সংক্ষেপ করা যায়। সারসংক্ষেপটিও Embedding Index-এ সংরক্ষিত হয় `embedding_index_3m.json`.
5. সবশেষে, অংশের টেক্সট OpenAI Embedding API-তে পাঠানো হয়। Embedding API ১৫৩৬টি সংখ্যার একটি ভেক্টর ফেরত দেয়, যা অংশটির অর্থ উপস্থাপন করে। অংশটি OpenAI Embedding ভেক্টরসহ একটি Embedding Index-এ সংরক্ষিত হয় `embedding_index_3m.json`.

### ভেক্টর ডেটাবেস

পাঠটি সহজ রাখার জন্য Embedding Index একটি JSON ফাইলে সংরক্ষিত হয়, যার নাম `embedding_index_3m.json` এবং সেটি একটি Pandas DataFrame-এ লোড করা হয়। তবে বাস্তব ব্যবহারে Embedding Index একটি ভেক্টর ডেটাবেসে সংরক্ষিত হবে, যেমন [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst)—এগুলো মাত্র কয়েকটি উদাহরণ।

## কোসাইন সাদৃশ্য বোঝা

আমরা Text embedding সম্পর্কে শিখেছি। পরবর্তী ধাপে ডেটা খোঁজার জন্য Text embedding কীভাবে ব্যবহার করতে হয় এবং বিশেষ করে কোসাইন সাদৃশ্য ব্যবহার করে একটি নির্দিষ্ট কোয়েরির সঙ্গে সবচেয়ে সাদৃশ্যপূর্ণ embedding কীভাবে খুঁজতে হয়, তা শিখব।

### কোসাইন সাদৃশ্য কী?

কোসাইন সাদৃশ্য দুটি ভেক্টরের মধ্যকার সাদৃশ্যের একটি পরিমাপ; একে আরও বলা হয় `nearest neighbor search`। কোসাইন সাদৃশ্যের ভিত্তিতে সার্চ করতে আপনাকে _ভেক্টরে রূপান্তর করতে_ হবে, _কোয়েরির_ টেক্সটকে OpenAI Embedding API ব্যবহার করে। এরপর হিসাব করুন _কোসাইন সাদৃশ্য_ কোয়েরি ভেক্টর এবং Embedding Index-এর প্রতিটি ভেক্টরের মধ্যে। মনে রাখবেন, প্রতিটি YouTube ট্রান্সক্রিপ্টের টেক্সট অংশের জন্য Embedding Index-এ একটি ভেক্টর রয়েছে। সবশেষে, কোসাইন সাদৃশ্য অনুসারে ফলাফলগুলো সাজান; যেসব টেক্সট অংশের কোসাইন সাদৃশ্য সবচেয়ে বেশি, সেগুলোই কোয়েরির সঙ্গে সবচেয়ে বেশি সাদৃশ্যপূর্ণ।

গাণিতিক দৃষ্টিকোণ থেকে, কোসাইন সাদৃশ্য বহুমাত্রিক স্থানে প্রক্ষেপিত দুটি ভেক্টরের মধ্যকার কোণের কোসাইন পরিমাপ করে। এই পরিমাপ উপকারী, কারণ আকারের কারণে ইউক্লিডীয় দূরত্ব অনুযায়ী দুটি নথি অনেক দূরে থাকলেও তাদের মধ্যকার কোণ ছোট হতে পারে এবং তাই কোসাইন সাদৃশ্য বেশি হতে পারে। কোসাইন সাদৃশ্যের সমীকরণ সম্পর্কে আরও জানতে দেখুন [কোসাইন সাদৃশ্য](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## আপনার প্রথম সার্চ অ্যাপ্লিকেশন তৈরি

এরপর আমরা Embedding ব্যবহার করে একটি সার্চ অ্যাপ্লিকেশন কীভাবে তৈরি করতে হয় তা শিখব। সার্চ অ্যাপ্লিকেশনটি শিক্ষার্থীদের প্রশ্ন লিখে ভিডিও খুঁজতে দেবে। এটি প্রশ্নের সঙ্গে প্রাসঙ্গিক ভিডিওগুলোর একটি তালিকা দেখাবে। পাশাপাশি, ভিডিওর যে অংশে প্রশ্নের উত্তর রয়েছে, সেই অংশের একটি লিংকও দেবে।

এই সমাধানের জন্য Python 3.12 বা তার পরবর্তী সংস্করণ ব্যবহার করুন; নতুন পরিবেশের জন্য Python 3.14.11 সুপারিশ করা হয়। অনুসরণ করুন [স্থানীয় সেটআপ নির্দেশিকা](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) Windows, macOS বা Linux-এ, এবং এই পাঠের প্রয়োজনীয় প্যাকেজগুলো আলাদা পরিবেশে ইনস্টল করুন।

## অ্যাসাইনমেন্ট - শিক্ষার্থীদের সক্ষম করতে একটি সার্চ অ্যাপ্লিকেশন তৈরি

এই পাঠের শুরুতে আমরা আমাদের স্টার্টআপের পরিচয় দিয়েছিলাম। এখন শিক্ষার্থীদের তাদের মূল্যায়নের জন্য একটি সার্চ অ্যাপ্লিকেশন তৈরি করতে সক্ষম করার সময়।

এই অ্যাসাইনমেন্টে আপনি সার্চ অ্যাপ্লিকেশন তৈরিতে ব্যবহারের জন্য Azure OpenAI Services তৈরি করবেন। নিচের Azure OpenAI Services তৈরি করবেন। এই অ্যাসাইনমেন্ট সম্পূর্ণ করতে আপনার একটি Azure সাবস্ক্রিপশন প্রয়োজন হবে।

### Azure Cloud Shell চালু করুন

1. সাইন ইন করুন [Azure portal-এ](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Azure portal-এর ওপরের ডান কোণে Cloud Shell আইকনটি নির্বাচন করুন।
3. পরিবেশের ধরন হিসেবে **Bash** নির্বাচন করুন।

#### একটি রিসোর্স গ্রুপ তৈরি করুন

> এই নির্দেশনাগুলোর জন্য আমরা East US-এ "semantic-video-search" নামের রিসোর্স গ্রুপ ব্যবহার করছি।
> আপনি রিসোর্স গ্রুপের নাম পরিবর্তন করতে পারেন, তবে রিসোর্সগুলোর অবস্থান পরিবর্তন করার সময়
> দেখে নিন [মডেলের প্রাপ্যতার তালিকা](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### একটি Azure OpenAI Service রিসোর্স তৈরি করুন

একটি Azure OpenAI Service রিসোর্স তৈরি করতে Azure Cloud Shell থেকে নিচের কমান্ডটি চালান।

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### এই অ্যাপ্লিকেশনে ব্যবহারের জন্য endpoint এবং key সংগ্রহ করুন

Azure OpenAI Service রিসোর্সের endpoint এবং key পেতে Azure Cloud Shell থেকে নিচের কমান্ডগুলো চালান।

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### OpenAI Embedding মডেল ডিপ্লয় করুন

OpenAI Embedding মডেল ডিপ্লয় করতে Azure Cloud Shell থেকে নিচের কমান্ডটি চালান।

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## সমাধান

খুলুন [সমাধানের নোটবুকটি](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) GitHub Codespaces-এ এবং Jupyter Notebook-এর নির্দেশনা অনুসরণ করুন।

নোটবুকটি চালালে আপনাকে একটি কোয়েরি লিখতে বলা হবে। ইনপুট বক্সটি দেখতে এমন হবে:

![ব্যবহারকারীর কোয়েরি লেখার ইনপুট বক্স](../../../translated_images/bn/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## দারুণ কাজ! শেখা চালিয়ে যান

এই পাঠ শেষ করার পর দেখুন আমাদের [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) এবং জেনারেটিভ AI সম্পর্কে আপনার জ্ঞান আরও বাড়াতে থাকুন!

পাঠ ৯-এ যান, যেখানে আমরা দেখব কীভাবে [ইমেজ জেনারেশন অ্যাপ্লিকেশন তৈরি করা যায়](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->