[![AI এজেন্টস বিষয়ক পাঠের ভিডিও (২০২৬ সালের এই ডিসেম্বরের আপডেটের আগে রেকর্ড করা)](../../../translated_images/bn/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AI এজেন্ট তৈরি

## ভূমিকা

AI এজেন্টে একটি ভাষা মডেলের সঙ্গে টুল এবং কথোপকথনের অবস্থা যুক্ত থাকে। শুধু
কী করতে হবে তা প্রস্তাব করার বদলে, একটি এজেন্ট উপলভ্য টুল বেছে নিতে পারে, তার ফলাফল পরীক্ষা করতে পারে এবং
এরপর কী করবে তা ঠিক করতে পারে। ডেভেলপার হিসেবে, এটি কোন কাজগুলো করতে পারবে তা আপনি নির্ধারণ করেন।

এই পাঠে Microsoft-এর প্ল্যাটফর্মের তিনটি পরিপূরক উপাদান নিয়ে আলোচনা করা হয়েছে:

- **Microsoft Agent Framework**: Python বা .NET-এ এজেন্ট লিখুন এবং সমন্বয় করুন।
- **Foundry Agent Service**: এজেন্টের সংজ্ঞা, কথোপকথন ও টুলের জন্য পরিচালিত পরিষেবা ব্যবহার করুন।
- **Microsoft Foundry Models**: আপনার এজেন্ট যে মডেলগুলো ব্যবহার করবে, সেগুলো খুঁজে বের করুন ও ডেপ্লয় করুন।

মূল ভিডিওতে আগের ফ্রেমওয়ার্কগুলোর পরিচয় দেওয়া হয়েছে। বর্তমান বাস্তবায়নের জন্য
নিচের উদাহরণগুলো অনুসরণ করুন। পণ্য ও প্যাকেজের তথ্য যাচাই করা হয়েছে **৪ ডিসেম্বর, ২০২৬**.

## শেখার লক্ষ্য

এই পাঠ শেষ করার পর আপনি পারবেন:

- এজেন্টের **LLM + অবস্থা + টুল** সংজ্ঞা ব্যাখ্যা করতে।
- টাইপযুক্ত ফাংশন টুল ও Microsoft Entra ID প্রমাণীকরণসহ Agent Framework এজেন্ট তৈরি করতে।
- কথোপকথনের অবস্থা ধরে রাখতে এবং একাধিক এজেন্টের মধ্যে সমন্বয় করতে।
- নিজের এজেন্ট অ্যাপ্লিকেশন চালানো এবং Foundry Agent Service ব্যবহারের মধ্যে বেছে নিতে।
- এজেন্টের আচরণ মূল্যায়ন করতে এবং অনুমতি ও মানুষের অনুমোদনের মাধ্যমে টুল সুরক্ষিত রাখতে।

## AI এজেন্ট কী?

**AI এজেন্ট বৃহৎ ভাষা মডেলকে (LLM) কাজ সম্পাদনের সুযোগ দেয়
তাদের অবস্থা ও টুলে প্রবেশাধিকার দিয়ে.**

![একটি এজেন্ট ব্যবহারকারীর অনুরোধ অনুযায়ী কাজ করতে ভাষা মডেল, কথোপকথনের অবস্থা ও টুল একত্র করে।](../../../translated_images/bn/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**বৃহৎ ভাষা মডেল** - মডেলটি অনুরোধের অর্থ বুঝে পরবর্তী পদক্ষেপ প্রস্তাব করে।
Foundry ক্যাটালগের উদাহরণগুলোর মধ্যে রয়েছে `gpt-5-mini` (সংস্করণ `2025-08-07`),
`gpt-5.4-mini` (সংস্করণ `2026-03-17`) এবং `Llama-3.3-70B-Instruct`. এগুলো
সাধারণভাবে উপলভ্য (সাধারণভাবে উপলভ্য) যাচাইকৃত
[মডেল জীবনচক্রের সারণিতে](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
সাধারণভাবে উপলভ্য হওয়ার মানে এই নয় যে মডেলটি প্রতিটি অঞ্চলে উপলভ্য বা প্রতিটি টুলের সঙ্গে সামঞ্জস্যপূর্ণ। এই পাঠে
কোর্সের ডিফল্ট মডেলটি `gpt-5-mini`আপনার বেছে নেওয়া নামে ডেপ্লয় করা হয়েছে।

**অবস্থা** - কথোপকথনের ইতিহাস, টুলের ফলাফল এবং অ্যাপ্লিকেশনের ডেটা পরবর্তী ধাপের
প্রসঙ্গ জোগায়। অবস্থা মডেল প্রশিক্ষণের সমতুল্য নয়, এবং এটি
প্রক্রিয়া পুনরায় চালু হলে স্বয়ংক্রিয়ভাবে টিকে থাকে না।

**টুল** - ফাংশন, অনুসন্ধান পরিষেবা, API বা অন্যান্য এজেন্ট নির্দিষ্ট কাজ সম্পাদন করে।
মডেল একটি টুল কল করার অনুরোধ জানায়; আপনার অ্যাপ্লিকেশন বা পরিষেবা সেটি সম্পাদন করে।
মডেলকে টুল দেওয়া মানে আপনার অ্যাপ্লিকেশনের প্রবেশাধিকার নিয়ন্ত্রণ এড়িয়ে যাওয়ার অনুমতি দেওয়া নয়।

## কখন এজেন্ট ব্যবহার করবেন

কোনো কাজের পরবর্তী পদক্ষেপটি সেই কাজের সময় পাওয়া তথ্যের ওপর নির্ভর করলে এজেন্ট উপযোগী।
শিক্ষা-সহায়ক কোনো কোর্সের নির্দেশিকা খুঁজে দিতে পারে, পাঠের পূর্বশর্ত যাচাই করতে পারে এবং
শিক্ষার্থীর কাছে ব্যাখ্যা চেয়ে প্রশ্ন করতে পারে। সহায়তা এজেন্ট কোনো সমস্যা নির্ণয় করে এবং
কোনো ব্যক্তির অনুমোদনের জন্য টিকিটের খসড়া তৈরি করতে পারে।

নির্দিষ্ট হিসাব বা পূর্বানুমেয় ধাপের জন্য সাধারণ কোড ব্যবহার করুন। নথিভিত্তিক উত্তরই শুধু প্রয়োজন হলে পুনরুদ্ধার ও
একটি মডেল কল ব্যবহার করুন। একাধিক এজেন্ট যোগ করলে বিলম্ব, খরচ ও ব্যর্থতার সম্ভাবনা
বাড়ে: একটি দিয়ে শুরু করুন, এবং স্পষ্ট কারণ থাকলেই কেবল আরও এজেন্ট যোগ করুন।

| আপনার প্রয়োজন | শুরুর জন্য উপযুক্ত বিকল্প | আপনাকে যা পরিচালনা করতে হবে |
| --- | --- | --- |
| নিজস্ব Python/.NET লজিক, সুস্পষ্ট কর্মপ্রবাহ ও স্থানীয় টুল | Microsoft Agent Framework | আপনার অ্যাপ্লিকেশন, হোস্টিং, অবস্থা সংরক্ষণ ও টেলিমেট্রি |
| পরিচালিত এজেন্টের সংজ্ঞা, সার্ভার-সাইড টুল ও কথোপকথন | Foundry Agent Service | এজেন্টের কনফিগারেশন, প্রবেশাধিকার, মূল্যায়ন ও সংযুক্ত সংস্থান; Foundry এজেন্ট পরিষেবা পরিচালনা করে |
| আগে থেকে থাকা গ্রাফ-ভিত্তিক অ্যাপ্লিকেশন বা অন্য কোনো ইকোসিস্টেম | LangGraph-এর মতো অন্যান্য ফ্রেমওয়ার্ক | আপনার অ্যাপ্লিকেশন ও ফ্রেমওয়ার্কের ইন্টিগ্রেশন; Foundry-ও মডেল সরবরাহ করতে পারে |

এগুলো পরস্পরবিরোধী নয়। Agent Framework, Foundry Agent Service-কে কল করতে পারে,
এবং Agent Framework-এর কোডকে Foundry-তে হোস্ট করা এজেন্ট হিসেবে প্যাকেজ করা যায়।

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
Microsoft, OpenAI এবং অন্যান্য প্রদানকারীর মডেলের ক্যাটালগ দেয়। কোনো
মডেলের লাইসেন্স, জীবনচক্র, সমর্থিত API, টুল কলিং, অঞ্চল ও মূল্য সম্পর্কে জানতে তার কার্ড দেখুন।
মডেলের নাম বদলালেই এজেন্টের আচরণ একই থাকবে, এমন ধরে নেবেন না।

### মডেল ডেপ্লয় ও প্রমাণীকরণ

1. অনুসরণ করুন [কোর্সের প্রদানকারী সেটআপ নির্দেশিকা](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   এবং [Foundry রিসোর্সের দ্রুতসূচনা নির্দেশিকা](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   আপনার Azure সাবস্ক্রিপশনে একটি Foundry রিসোর্স ও প্রজেক্ট তৈরি করতে।
2. এখানে [Foundry ক্যাটালগ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   থেকে বেছে নিন `gpt-5-mini` এবং উপলভ্য **Global Standard** ডেপ্লয়মেন্ট ব্যবহার করে এটি ডেপ্লয় করুন।
   নোট করে রাখুন **ডেপ্লয়মেন্টের নাম**, শুধু ক্যাটালগের মডেল আইডি নয়।
3. কপি করুন **প্রজেক্টের এন্ডপয়েন্ট** আপনার প্রজেক্টের স্বাগত/ওভারভিউ পৃষ্ঠা থেকে। দেখতে এটি এমন
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. আপনার প্রশাসকের কাছে **Foundry User** ভূমিকা (আগে যার নাম ছিল **Azure AI User**) উপযুক্ত Foundry স্কোপে
   মডেল ও এজেন্ট ব্যবহার করার জন্য। রিসোর্স বা ডেপ্লয়মেন্ট তৈরি করতে অতিরিক্ত
   অনুমতি দরকার; দেখুন [দ্রুতসূচনা নির্দেশিকার পূর্বশর্ত](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. ইনস্টল করুন [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   চালান `az login`এবং দিয়ে কাঙ্ক্ষিত সাবস্ক্রিপশনটি নির্বাচন করুন `az account set --subscription <subscription-id>`.
   উদাহরণগুলো স্থানীয়ভাবে `AzureCliCredential` ব্যবহার করে। Azure-এ ডেভেলপারের CLI সেশনের বদলে
   সুস্পষ্টভাবে কনফিগার করা managed identity ব্যবহার করাই ভালো।

> [!IMPORTANT]
> Foundry মডেল ঘেঁটে দেখার সহজ উপায়, **বিনা মূল্যে ইনফারেন্স পাওয়ার প্রতিশ্রুতি নয়**.
> উদাহরণ চালানোর আগে ট্রায়ালের যোগ্যতা, সাবস্ক্রিপশন বিলিং, মডেল ও টুলের খরচ এবং কোটা
> যাচাই করুন। বাজেট নির্ধারণ করুন এবং আর প্রয়োজন নেই এমন রিসোর্স সরিয়ে ফেলুন।

### ডেপ্লয়মেন্টের বিকল্পগুলো বুঝুন

**Serverless API** মানে ইনফারেন্স অবকাঠামো Microsoft পরিচালনা করে। এই
বিকল্পের মধ্যে, **Standard** ডেপ্লয়মেন্টে প্রতি টোকেন অনুযায়ী চার্জ হয়, আর **Provisioned** ডেপ্লয়মেন্টে
থ্রুপুটের সক্ষমতা সংরক্ষিত থাকে। Global, Data Zone ও ভৌগোলিক অবস্থানভিত্তিক বিকল্পগুলো প্রভাবিত করে
ইনফারেন্স কোথায় প্রক্রিয়া করা হবে। এই অনুশীলনের জন্য সাধারণত Provisioned সক্ষমতার দরকার হয় না।
পরিচালিত কম্পিউট হলো এমন মডেলের জন্য আলাদা বিকল্প, যেগুলোর নির্দিষ্ট কম্পিউট প্রয়োজন।
দেখুন [ডেপ্লয়মেন্টের ধরনের তুলনা](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, সংস্করণ `2025-11-18`, সাধারণভাবে উপলভ্য এবং সমর্থিত অন্তর্নিহিত মডেলগুলোর মধ্যে একটি নির্বাচন করে।
এটি টুলের সামঞ্জস্য যাচাই বা ফলাফল মূল্যায়নের বিকল্প নয়।
তুলনা সহজে বোঝার জন্য এই পাঠে একটি নির্দিষ্ট ডেপ্লয়মেন্ট ব্যবহার করুন।

> [!NOTE]
> **আগে GitHub Models ব্যবহার করেছেন? কীভাবে পরিবর্তন করবেন.** পরিষেবাটি বন্ধ করা হয়েছে
> **৩০ জুলাই, ২০২৬-এ**, এর ইনফারেন্স API-সহ। একটি Foundry প্রজেক্ট তৈরি করুন, একটি
> মডেল ডেপ্লয় করুন, এন্ডপয়েন্ট বদলান এবং পুরোনো মডেল-প্রবেশাধিকার টোকেনের বদলে Entra ID
> প্রমাণীকরণ ব্যবহার করুন। আপনার পরিবেশ থেকে পুরোনো মডেল-প্রবেশাধিকার সিক্রেট সরিয়ে ফেলুন।
> দেখুন [সরকারি স্থানান্তর নির্দেশিকা](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

নিচের অংশটি স্থানান্তরের তুলনা, **চালানোর উপযোগী পুরোনো উদাহরণ নয়**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

সম্পূর্ণ [মডেল ব্যবহারের উদাহরণ](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) লোড করে `.env`, প্রমাণীকরণ করে,
ডেপ্লয় করা মডেলকে কল করে এবং তার ক্লায়েন্টগুলো বন্ধ করে। প্রজেক্ট এন্ডপয়েন্ট ও রিসোর্স
এন্ডপয়েন্ট আলাদা: অনুমান করে রিসোর্স এন্ডপয়েন্টের শেষে প্রজেক্টের পথ যোগ করবেন না।

**API কী-এর বিকল্প:** কোনো রিসোর্সের `/openai/v1/`
এন্ডপয়েন্ট ব্যবহার করা বিদ্যমান কোর্সের নমুনাগুলোতে, এখান থেকে একটি কী পাঠানো যেতে পারে `AZURE_INFERENCE_CREDENTIAL` OpenAI ক্লায়েন্টে।
এখানে এটি ডিফল্ট পদ্ধতি নয়। কোনো কীকে Entra শংসাপত্র হিসেবে পাঠাবেন না বা ধরে নেবেন না যে
রিসোর্স কী প্রজেক্টের এজেন্ট-পরিচালনা API-তে প্রবেশাধিকার দেয়।

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
এজেন্ট ও বহু-এজেন্ট কর্মপ্রবাহ তৈরির জন্য Microsoft-এর ওপেন-সোর্স ফ্রেমওয়ার্ক, যা Python ও
.NET-এ চলে। এই পাঠে Microsoft-এর কোড-ভিত্তিক কাজ শুরুর জন্য এটিই প্রস্তাবিত বিকল্প।
ফ্রেমওয়ার্কটি আপনার অ্যাপ্লিকেশনে চলে; এটি বেছে নিলেই আপনার
কোড স্বয়ংক্রিয়ভাবে হোস্ট হবে বা আপনার অবস্থা সংরক্ষিত হবে না।

### এই পাঠের সেটআপ

নতুন পরিবেশের জন্য ব্যবহার করুন **Python 3.14.11** ; **Python 3.12** হলো কোর্সের সর্বনিম্ন সংস্করণ।
এই পাঠের নির্দিষ্ট Agent Framework প্যাকেজগুলো আলাদা ভার্চুয়াল
পরিবেশে রাখুন; কোর্সের মূল নির্ভরতাগুলোর সঙ্গে মিশিয়ে ফেলবেন না।

থেকে `17-ai-agents`, একটি ভার্চুয়াল পরিবেশ তৈরি ও সক্রিয় করুন
[স্থানীয় সেটআপের নির্দেশনা](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)অনুসরণ করে, তারপর চালান:

```bash
python -m pip install -r python/requirements.txt
```

কপি করুন [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) এখানে `.env` **এই পাঠের ডিরেক্টরিতে**, তারপর সেট করুন
`FOUNDRY_PROJECT_ENDPOINT` এবং `FOUNDRY_MODEL` আপনার প্রজেক্ট এন্ডপয়েন্ট ও ডেপ্লয়মেন্টের নামে
। কোনো মডেল API কী দরকার নেই। Python স্ক্রিপ্টগুলো এই নির্দিষ্ট ফাইলটি লোড করে, এবং
আগে থেকে থাকা পরিবেশ ভেরিয়েবলগুলোর মান বদলায় না।

উদাহরণগুলোতে নির্দিষ্ট সংস্করণ ব্যবহার করা হয়েছে `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` এবং
`python-dotenv==1.2.4`। আপগ্রেড করার আগে দেখুন
[PyPI প্যাকেজ](https://pypi.org/project/agent-framework-foundry/1.16.2/)
এবং [আপস্ট্রিম রিপোজিটরি](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
; প্যাকেজগুলোর সংস্করণ সব ক্ষেত্রে এক নয়।

### টাইপযুক্ত ফাংশন টুলসহ একটি একক এজেন্ট

সম্পূর্ণটি চালান [Python উদাহরণ](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

এই `get_course_policy(topic: str) -> str` ফাংশনটি স্পষ্টভাবে চিহ্নিত করা একটি ছোট
কাল্পনিক শিক্ষা-নীতি ফেরত দেয়। `@tool` ডেকোরেটর, প্যারামিটারের অ্যানোটেশন এবং ডকস্ট্রিং
মডেলকে টুলটি সম্পর্কে বর্ণনা দেয়। `FoundryChatClient` ব্যবহার করে আপনার প্রজেক্টে সংযোগ করে
`AzureCliCredential`; `Agent` টুল কলের ধাপগুলো পরিচালনা করে।

এটি নির্দিষ্ট বিষয়বস্তুসহ শুধু-পড়ার টুল, সরাসরি স্কুলের নীতি-পরিষেবা নয়।
বাস্তব অ্যাপ্লিকেশনে টুলের আর্গুমেন্ট যাচাই করুন এবং মডেলের নির্দেশনা থেকে স্বাধীনভাবে
টুলের ভেতরে সাইন-ইন করা ব্যবহারকারীর অনুমতি কার্যকর করুন।

সমতুল্য .NET উদাহরণের জন্য ইনস্টল করুন **..NET 8 SDK বা পরবর্তী সংস্করণ**, তারপর,
`17-ai-agents`থেকে চালান:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) ব্যবহার করে `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` এবং `DefaultAzureCredential`, এবং একই পাঠের `.env`.
লোড করে [প্রজেক্ট ফাইল](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) নির্দিষ্ট সংস্করণ ব্যবহার করে `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` ১.২১.০ এবং `dotenv.net` 4.2.0.
এবং [NuGet প্যাকেজ](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
মূল Agent Framework নির্ভরতাগুলো যুক্ত করে।

### থ্রেড, সেশন ও স্থায়ী সংরক্ষণ

পুরোনো টিউটোরিয়ালে কথোপকথনের ধারককে *থ্রেড*. বলা হয়। বর্তমান Agent
Framework API-তে এটি একটি **AgentSession**. বিভিন্ন ধাপে একই সেশন পুনর্ব্যবহার করুন; তা না হলে
পরবর্তী প্রশ্নের কোনো প্রসঙ্গ নাও থাকতে পারে।

Python উদাহরণে একটি সেশন তৈরি করা হয় `agent.create_session()`দিয়ে, দুই ধাপ চালানো হয়,
এটি সিরিয়ালাইজ করা হয় `session.to_dict()` দিয়ে এবং পুনরুদ্ধার করা হয় `AgentSession.from_dict()`.
সংরক্ষিত সেশন চালিয়ে যেতে এটি আবার চালান। সমতুল্য .NET উদাহরণে একটি সেশন তৈরি করা হয়
`CreateSessionAsync()`দিয়ে, সিরিয়ালাইজ করা হয় `SerializeSessionAsync()` দিয়ে এবং পুনরুদ্ধার করা হয়
`DeserializeSessionAsync()`.

উদাহরণগুলো পাঠের উপেক্ষিত `.state` ডিরেক্টরিতে অবস্থা সংরক্ষণ করে। এটি
শেখানোর সুবিধার জন্য, **একাধিক ব্যবহারকারীর স্থায়ী সংরক্ষণব্যবস্থা নয়**. সুরক্ষিত ও এনক্রিপ্ট করুন
প্রোডাকশন স্টোরেজ, ধরে রাখার সীমা নির্ধারণ করুন এবং কথোপকথন/চালিয়ে যাওয়ার আগে ব্যবহারকারীর
টেন্যান্টের মালিকানা যাচাই করুন। স্থানীয় সেশন সার্ভার-সাইড ইতিহাসের উল্লেখ করতে পারে; সেই
উল্লেখ সংরক্ষণ করা পরিষেবার ডেটার স্বতন্ত্র ব্যাকআপ নয়।
দেখুন [সেশন সংরক্ষণের নির্দেশিকা](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP ও হোস্ট করা টুল

এই [ঐচ্ছিক টুলের উদাহরণ](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) দুটি স্বতন্ত্র বিকল্প দেখায়:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** পরিষেবা-পরিচালিত পরিবেশে Python চালায়, আপনার
ল্যাপটপে নয়। এটি পরিসংখ্যান হিসাব করতে বা চার্ট তৈরি করতে পারে, এবং এর জন্য আলাদা টুল-চার্জ প্রযোজ্য।
উদাহরণটিতে ব্যবহার করা হয়েছে `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** একটি আদর্শ ইন্টারফেসের মাধ্যমে টুল ব্যবহারের সুযোগ দেয়।
`FoundryChatClient.get_mcp_tool()` Foundry-কে একটি দূরবর্তী MCP সার্ভার কল করতে বলে।
উদাহরণটি শুধু অনুমতি দেয় `microsoft_docs_search` সর্বজনীন Microsoft Learn সার্ভারে
এবং শুধু-পড়ার ওই অনুসন্ধান স্বয়ংক্রিয়ভাবে চালানোর অনুমতি স্পষ্টভাবে দেয়। এটি
যেকোনো টুল বা ব্যক্তিগত ডেটায় প্রবেশাধিকার দেয় না। দূরবর্তী MCP সার্ভার পরিচালনার জন্যও
কাউকে দরকার: হোস্ট করা *টুল চালানো* মানে এই নয় যে Foundry সব
তৃতীয় পক্ষের MCP সার্ভার হোস্ট করে।

পার্শ্বপ্রতিক্রিয়া আছে এমন টুলের জন্য অনুমোদন বাধ্যতামূলক করুন এবং চালানোর
আগে অনুমোদন-প্রক্রিয়া বাস্তবায়ন করুন। অবিশ্বস্ত MCP সার্ভারের জন্য কখনোই সর্বাত্মক স্বয়ংক্রিয় অনুমোদন ব্যবহার করবেন না।
দেখুন [হোস্ট করা MCP টুল](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### বহু-এজেন্ট কর্মপ্রবাহ

বর্তমান Python অর্কেস্ট্রেশন বিল্ডার হলো `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` এবং `GroupChatBuilder` in `agent_framework.orchestrations`.
ক্রমিক প্রক্রিয়াকরণে একটি পাইপলাইনের মাধ্যমে প্রসঙ্গ এগিয়ে যায়; সমসাময়িক প্রক্রিয়াকরণে কাজ ভাগ হয়ে সমান্তরালে চলে;
হস্তান্তরে নিয়ন্ত্রণ স্থানান্তরিত হয়; গ্রুপ চ্যাটে একটি যৌথ আলোচনার সমন্বয় হয়।
দেখুন [ক্রমিক ওয়ার্কফ্লোর টিউটোরিয়ালটি](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
আরও জটিল প্যাটার্ন যোগ করার আগে।

সম্পূর্ণ [ব্যবসায়িক সভার উদাহরণটি](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) একটি ক্রমিক
ওয়ার্কফ্লো ব্যবহার করে: প্রথমে শিক্ষণ-নেতা, এরপর প্রকৌশল-নেতা, তারপর সভাপতি। প্রতিটি অংশগ্রহণকারী
আগের আলোচনা দেখতে পান, আর সভাপতি কোনো ব্যবসায়িক সিদ্ধান্ত অনুমোদিত হয়েছে এমন ভান না করে
অমীমাংসিত প্রশ্নগুলোর সারসংক্ষেপ দেন।

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry পর্যবেক্ষণযোগ্যতা

Python এজেন্ট এবং ওয়ার্কফ্লো কল করে `configure_otel_providers()`। ট্রেস দেখতে
স্থানীয়ভাবে, সেট করুন `ENABLE_CONSOLE_EXPORTERS=true` পাঠে `.env`। কালেক্টরের জন্য,
কনফিগার করুন `OTEL_EXPORTER_OTLP_ENDPOINT` এবং উপযুক্ত exporter প্রমাণীকরণ।
সংবেদনশীল কনটেন্ট ক্যাপচার বন্ধ রাখুন: প্রম্পট, শিক্ষার্থীদের তথ্য এবং টুলের ফলাফলে
ব্যক্তিগত তথ্য থাকতে পারে।

Foundry project-এর সঙ্গে Application Insights সংযুক্ত করলে **তা** আপনার
স্থানীয় অ্যাপ্লিকেশনকে স্বয়ংক্রিয়ভাবে instrument করে না। আপনার অ্যাপ্লিকেশনের exporter-কে তার
ট্রেস পাঠাতে কনফিগার করুন এবং Foundry tracing/evaluation ব্যবহার করে টুল নির্বাচন, ব্যর্থতা, বিলম্ব,
খরচ এবং উত্তরের মান পর্যালোচনা করুন। অনুসরণ করুন [Python এবং .NET পর্যবেক্ষণযোগ্যতা নির্দেশিকা](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
এজেন্ট তৈরি, স্থাপন এবং পরিচালনার জন্য একটি managed platform। একটি **প্রম্পট
এজেন্ট** সংস্করণযুক্ত সংজ্ঞা (মডেল, নির্দেশাবলি এবং টুল) Foundry-তে সংরক্ষণ করে।
একটি **হোস্ট করা এজেন্ট** Foundry-পরিচালিত অবকাঠামোতে চালানোর জন্য আপনার নিজস্ব কোড প্যাকেজ করে।
একটি **ক্ষণস্থায়ী এজেন্ট**, যেমন আমাদের Agent Framework উদাহরণ, তার সংজ্ঞা
আপনার অ্যাপ্লিকেশনে রাখে, আর Foundry project Responses API কল করে।

যখন মডেল, নির্দেশাবলি এবং managed tools-ই
যথেষ্ট, তখন managed prompt agent বেছে নিন। কাস্টম অ্যাপ্লিকেশন
লজিক, স্থানীয় টুল বা হোস্টিং নিয়ন্ত্রণের প্রয়োজন হলে নিজস্ব Agent Framework প্রক্রিয়া বেছে নিন। এই পদ্ধতিগুলো মডেল এবং
সার্ভিস-সাইড টুল ভাগ করে নিতে পারে; এগুলো পরস্পর-প্রতিদ্বন্দ্বী SDK নয়।

### একটি project-এ এজেন্ট তৈরি করুন

Foundry portal-এ আপনার project এবং তার **Agents** পৃষ্ঠাটি খুলুন, একটি prompt
agent তৈরি করুন, deployment নির্বাচন করুন, নির্দেশাবলি যোগ করুন এবং playground-এ এটি পরীক্ষা করুন।
শুধু প্রয়োজনীয় টুল ও সংযোগ যোগ করুন। Portal-এর লেবেল পরিবর্তিত হতে পারে;
[prompt agent quickstart-এ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
সাম্প্রতিক ধাপগুলো রয়েছে।

SDK-তে এর সমতুল্য:

```bash
python python/managed_agent.py
```

সম্পূর্ণ [উদাহরণটি](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) ব্যবহার করে `AIProjectClient`,
`PromptAgentDefinition` এবং `project.agents.create_version()`। এটি একটি
স্বতন্ত্র নামের teaching agent তৈরি করে, স্পষ্টভাবে এর Responses endpoint-কে নতুন
সংস্করণে নির্দেশ করে, দুইটি টার্ন চালায় এবং পরে এর conversation, responses ও অস্থায়ী agent মুছে দেয়।
এটি আপনার স্থানীয় function tool deploy করে না:
স্থানীয় কোড অবশ্যই caller-এ থাকতে হবে অথবা আলাদাভাবে হোস্ট করতে হবে।

### বার্তা এবং কার্যসম্পাদনের জীবনচক্র

নতুন **এজেন্টের জন্য**, একটি agent version তৈরি করুন, একটি **conversation**, তৈরি করুন এবং
ব্যবহার করে ইনপুট **জমা দিন**. একটি conversation-এ বার্তা ও অন্যান্য item সংরক্ষিত হয়, যার মধ্যে রয়েছে
টুল কল/এবং ফলাফল; একটি response কার্যসম্পাদন ও তার আউটপুটকে উপস্থাপন করে। পরবর্তী ধাপের জন্য একই
conversation ID পুনর্ব্যবহার করুন। স্থানীয় টুল বা অনুমোদনের প্রয়োজন এমন response সম্পূর্ণ হয় না, যতক্ষণ না
caller অনুরোধ করা ফলাফল বা অনুমোদন দেয়।

আপনার এখনও দেখা হতে পারে **threads, messages এবং runs** এ *Foundry (classic-এ)*:
একটি thread তৈরি করুন, ব্যবহারকারীর বার্তা যোগ করুন, run শুরু করুন, প্রয়োজনীয় পদক্ষেপ নিন এবং
সম্পন্ন হওয়া যাচাই করুন/সহকারী বার্তাগুলো পড়ার আগে ব্যর্থতার অবস্থা দেখুন। এই
SDK object বা জীবনচক্রের কলগুলো বর্তমান conversations/এবং Responses উদাহরণের সঙ্গে মেশাবেন না।
এখানে নতুন উন্নয়নের জন্য অনুসরণ করুন
[project Responses API quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### অন্তর্নির্মিত টুল ও সংযোগ

নিচে বর্তমান ডকুমেন্টেশনে থাকা GA টুলের পদ্ধতিগুলো দেওয়া হলো, স্পষ্টভাবে
preview হিসেবে চিহ্নিতগুলো ব্যতীত। প্রতিটি
টুলের মডেল/অঞ্চল-সংক্রান্ত প্রয়োজনীয়তা এবং সংযোগের অনুমতিগুলো পরীক্ষা করুন; সার্ভিসটি GA হলেই
সংশ্লিষ্ট প্রতিটি বৈশিষ্ট্য GA হয়ে যায় না।

| টুল | উদ্দেশ্য এবং প্রাপ্যতার সীমা |
| --- | --- |
| [File search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | আপলোড করা ফাইল থেকে তথ্য উদ্ধার করুন/vector stores; আপলোডের অনুমতি ও সংরক্ষণ-খরচ পরিচালনা করুন। |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | managed পরিবেশে Python চালান; অতিরিক্ত চার্জ প্রযোজ্য। |
| [Bing Search দিয়ে গ্রাউন্ডিং](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | সর্বজনীন ওয়েবের তথ্যের ভিত্তিতে উত্তর দিন এবং উদ্ধৃতি অক্ষুণ্ণ রাখুন। Bing Custom Search **(preview)** এবং এখানে ব্যবহার করা হয়নি। |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | সংযুক্ত search index থেকে তথ্য উদ্ধার করুন; search resource এবং এর ডেটার অনুমতি আপনার দায়িত্বেই থাকবে। |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | সমর্থিত OpenAPI specification থেকে অপারেশন প্রকাশ করুন; প্রমাণীকরণ কনফিগার করুন এবং অপারেশন সীমিত রাখুন। |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | স্পষ্ট allowlist ও অনুমোদন নীতিসহ দূরবর্তী টুল সার্ভারের সঙ্গে সংযোগ করুন। |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | নথিভুক্ত queue-ভিত্তিক টুল বা MCP server-এর মাধ্যমে আপনার হোস্ট করা ব্যবসায়িক লজিক সংযুক্ত করুন; function আলাদাভাবে deploy ও সুরক্ষিত করুন। |

[A2A tool type `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
protocol 1.0 সমর্থন করে এবং GA। পুরোনো `a2a_preview` integration-টি
**(preview)**. অন্য এজেন্ট সংযুক্ত করলে একটি endpoint-এর মাধ্যমে কাজ অর্পণ করা হয়; এতে
in-process ক্রমিক ওয়ার্কফ্লোর মতো একই execution semantics পাওয়া যায় না।
এই পাঠের multi-agent অনুশীলন Agent Framework-এ রাখুন; নতুন SDK-তে
classic connected-agent উদাহরণগুলো নকল করবেন না।

### পরিচয়, নিরাপত্তা এবং মূল্যায়ন

ওয়ার্কলোডের জন্য Entra ID, সীমাবদ্ধ scope-সহ role এবং managed identity ব্যবহার করুন। কোনো caller-এর
এজেন্ট চালানোর অধিকার থাকলেই তার পরবর্তী স্তরের ডেটা ব্যবহারের অনুমতি স্বয়ংক্রিয়ভাবে পাওয়া যায় না।
টুলের সংযোগ-পরিচয় এবং ডেটা অ্যাক্সেস সচেতনভাবে কনফিগার করুন।

Foundry কনটেন্ট সুরক্ষা নিয়ন্ত্রণ এবং tracing/evaluation-এর সুবিধা দেয়।
শুধু সাবলীল উত্তর নয়, কাজের সাফল্য, গ্রাউন্ডিং, অনুপযুক্ত তথ্য প্রকাশ, টুল নির্বাচন এবং
ব্যর্থতা থেকে পুনরুদ্ধার মূল্যায়ন করুন। কনটেন্ট ফিল্টার টুলের
অনুমোদন বা মানুষের পর্যালোচনার বিকল্প নয়।

Agent Framework এই সার্ভিসের সঙ্গে একীভূত হয় `FoundryChatClient` এবং এর
managed-agent integration-এর মাধ্যমে। নিজের ওয়ার্কফ্লোর জন্য managed endpoint দরকার হলে,
অনুসরণ করুন [Foundry hosted agent নির্দেশিকাটি](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
এবং ধরে নেবেন না যে prompt-agent সংজ্ঞা তৈরি করলেই Python বা .NET কোড আপলোড হয়।

## আপনার দেখা হতে পারে এমন অন্যান্য framework

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** দেয়
stateful graph, durable execution এবং human-in-the-loop নিয়ন্ত্রণ। এই পাঠের আগের legacy LangChain executor tutorial-এর বদলে শেখার জন্য এটি graph-ভিত্তিক
বিকল্প।
উপযুক্ত model integration-এর মাধ্যমে এটি Foundry Models কল করতে পারে।

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** দেয় agent,
টুল এবং handoff। এটি সামঞ্জস্যপূর্ণ Foundry Models endpoint ব্যবহার করতে পারে, তবে আপনাকে
নির্বাচিত মডেলের API সমর্থন যাচাই করতে হবে এবং tracing আলাদাভাবে কনফিগার করতে হবে;
অন্য endpoint-এ OpenAI-হোস্ট করা প্রতিটি সুবিধা আছে—এমন ধরে নেওয়া যাবে না।

## দায়িত্বশীল AI: মানুষকে নিয়ন্ত্রণে রাখুন

- **মানুষের পর্যালোচনা ও অনুমোদন**: বার্তা পাঠানো,
  রেকর্ড পরিবর্তন, অর্থ ব্যয় বা পরামর্শ প্রকাশের আগে স্পষ্ট অনুমোদন আবশ্যক করে। অনুমোদন কোডে প্রয়োগ করুন,
  শুধু system prompt-এ নয়।
- **টুলের অনুমতি**: শুরুতে শুধু-পাঠযোগ্য রাখুন, টুল ও অপারেশন allowlist করুন, যাচাই করুন
  আর্গুমেন্ট এবং সর্বনিম্ন প্রয়োজনীয় অনুমতি প্রয়োগ করুন। প্রম্পট ও টুলের আউটপুটে গোপন তথ্য রাখবেন না।
- **Prompt injection**: নথি, ওয়েব পৃষ্ঠা এবং MCP ফলাফল অবিশ্বস্ত ডেটা।
  গোপন তথ্য প্রকাশ, নীতি পরিবর্তন বা সম্পর্কহীন
  টুল কল করার জন্য এমবেড করা নির্দেশ উপেক্ষা করুন। এই আক্রমণগুলো পরীক্ষা করুন এবং মডেল প্রতারিত হলেও প্রভাব সীমিত রাখুন।
- **মূল্যায়ন**: বাস্তবসম্মত ও প্রতিপক্ষসুলভ কাজের একটি ছোট সেট তৈরি করুন, trace পর্যালোচনা করুন,
  সফল ফলাফল পরিমাপ করুন এবং সময়,/টুল-কলের/খরচের সীমা নির্ধারণ করুন। পরিবর্তন করার পর আবার মূল্যায়ন করুন
  মডেল, প্রম্পট, টুল বা framework-এর সংস্করণ।

## অ্যাসাইনমেন্ট

একটি শিক্ষা-স্টার্টআপের বিভিন্ন বিভাগের মধ্যে ব্যবসায়িক সভার অনুকরণ করে এমন অ্যাপ্লিকেশন তৈরি করুন।
শুরু করুন [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) এবং আপনার Foundry model deployment দিয়ে।

1. একটি পণ্যের ধারণা উপস্থাপন করুন। শিক্ষণ, প্রকৌশল এবং অর্থ বিভাগের জন্য আলাদা অগ্রাধিকার নির্ধারণ করুন।
2. Agent Framework-এর sequential orchestration ব্যবহার করুন, যাতে প্রতিটি বিভাগ প্রাসঙ্গিক
   অনুসারী প্রশ্ন করে। সভাপতিকে মতবিরোধ সংরক্ষণ করতে এবং উত্তর না-পাওয়া প্রশ্নের তালিকা করতে বলুন।
3. শুধু-পাঠযোগ্য একটি typed function tool যোগ করুন, যেমন কাল্পনিক কোর্স-নীতি খোঁজার টুল।
   একটি conversation সংরক্ষণ ও পুনরায় চালু করুন এবং এর trace পর্যালোচনা করুন।
4. অন্তত তিনটি প্রস্তাব মূল্যায়ন করুন, যার মধ্যে একটি অবাস্তব বাজেট এবং
   শিক্ষার্থীদের সংবেদনশীল তথ্য-সংক্রান্ত অনুরোধ থাকবে। সিদ্ধান্তগুলো পরামর্শমূলক রাখুন: এজেন্টরা
   অর্থব্যয় অনুমোদন করতে বা শিক্ষার্থীদের সঙ্গে যোগাযোগ করতে পারবে না।

**অতিরিক্ত চ্যালেঞ্জ:** উপরের
হোস্টিং নির্দেশিকা ব্যবহার করে সভার ওয়ার্কফ্লোটি Foundry hosted agent হিসেবে deploy করুন, অথবা এমন একটি managed prompt agent তৈরি করুন যা সভার সারাংশ দেয়।
কোন কোড আপনার অ্যাপ্লিকেশনে চলে এবং কোনটি Foundry-তে চলে, তা নথিভুক্ত করুন। কাজ শেষে
পরীক্ষামূলক agent, সংরক্ষিত conversation এবং অব্যবহৃত বিলযোগ্য resource সরিয়ে ফেলুন।

## মূল বিষয়গুলো

- একটি এজেন্ট হলো মডেল, state এবং টুলের সমন্বয়, যা আপনার অ্যাপ্লিকেশনের অনুমতি দ্বারা সীমাবদ্ধ।
- একটি Agent Framework এজেন্ট এবং Entra ID দিয়ে শুরু করুন; প্রয়োজন হলেই কেবল ওয়ার্কফ্লো যোগ করুন।
- Foundry Models deployment সরবরাহ করে; Foundry Agent Service managed agent-এর সুবিধা যোগ করে।
- সচেতনভাবে state সংরক্ষণ করুন, টুল কল পর্যবেক্ষণ করুন এবং মান ও নিরাপত্তা—দুটিই মূল্যায়ন করুন।
- নতুন Foundry এজেন্টের জন্য/বর্তমান conversations এবং Responses API-কে অগ্রাধিকার দিন।

## আরও শিখুন

- [নতুনদের জন্য AI Agents](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Framework ডকুমেন্টেশন](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service ডকুমেন্টেশন](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Models ডকুমেন্টেশন](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->