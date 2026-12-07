# LLM প্রদানকারী নির্বাচন ও কনফিগার করা 🔑

অ্যাসাইনমেন্টগুলো **করা যেতে পারে** এক বা একাধিক বৃহৎ ভাষা মডেল (LLM) স্থাপনায় চালানোর জন্য, OpenAI, Azure বা Hugging Face-এর মতো সমর্থিত পরিষেবা প্রদানকারীর মাধ্যমে। এগুলো একটি _হোস্ট করা এন্ডপয়েন্ট_ (API) দেয়, যেখানে সঠিক পরিচয়পত্র ব্যবহার করে প্রোগ্রাম থেকে প্রবেশ করা যায় (API কী বা টোকেন)। এই কোর্সে আমরা যেসব প্রদানকারী নিয়ে আলোচনা করব:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) মূল GPT সিরিজসহ বিভিন্ন মডেল রয়েছে।
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) এন্টারপ্রাইজ ব্যবহারের উপযোগী OpenAI মডেলের জন্য
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft ও অন্যান্য প্রতিষ্ঠানের মডেলের জন্য; এন্ডপয়েন্টে সমর্থিত হলে Microsoft Entra ID অথবা রিসোর্স API কী দিয়ে প্রমাণীকরণ করা যায়
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ওপেন-সোর্স মডেল ও ইনফারেন্স সার্ভারের জন্য
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) অথবা [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) যদি কোনো ক্লাউড সাবস্ক্রিপশন ছাড়াই সম্পূর্ণ অফলাইনে নিজের ডিভাইসে মডেল চালাতে চান

**এই অনুশীলনগুলোর জন্য আপনাকে নিজের অ্যাকাউন্ট ব্যবহার করতে হবে**. অ্যাসাইনমেন্টগুলো ঐচ্ছিক, তাই আপনার আগ্রহ অনুযায়ী এক, সবকটি—অথবা কোনো প্রদানকারীই সেটআপ না করার সিদ্ধান্ত নিতে পারেন। সাইন আপের জন্য কিছু নির্দেশনা:

| সাইন-আপ | খরচ | API কী | প্লেগ্রাউন্ড | মন্তব্য |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [মূল্য নির্ধারণ](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [প্রকল্পভিত্তিক](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [কোড ছাড়া, ওয়েব](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | একাধিক মডেল উপলভ্য |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [মূল্য নির্ধারণ](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK কুইকস্টার্ট](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio কুইকস্টার্ট](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [আগে থেকে প্রবেশাধিকারের জন্য আবেদন করতে হবে](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [মূল্য নির্ধারণ](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [প্রকল্প সেটআপ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure সাবস্ক্রিপশন আবশ্যক; মডেল/টুলের চার্জ, ট্রায়ালের যোগ্যতা ও কোটা যাচাই করুন |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [মূল্য নির্ধারণ](https://huggingface.co/pricing) | [অ্যাক্সেস টোকেন](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat-এ সীমিতসংখ্যক মডেল রয়েছে](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | বিনামূল্যে (আপনার ডিভাইসেই চলে) | প্রয়োজন নেই | [Local CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | সম্পূর্ণ অফলাইন, OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্ট |
| | | | | |

নিচের নির্দেশনা অনুসরণ করে _কনফিগার_ বিভিন্ন প্রদানকারীর সঙ্গে ব্যবহারের জন্য এই রিপোজিটরিটি। নির্দিষ্ট কোনো প্রদানকারী প্রয়োজন এমন অ্যাসাইনমেন্টের ফাইলের নামে নিচের ট্যাগগুলোর একটি থাকবে:

- `aoai` - Azure OpenAI এন্ডপয়েন্ট ও কী প্রয়োজন
- `oai` - OpenAI এন্ডপয়েন্ট ও কী প্রয়োজন
- `hf` - Hugging Face টোকেন প্রয়োজন
- `githubmodels` - পুরোনো ফাইলনামের উপসর্গ; এই স্থানান্তরিত নমুনাগুলোর জন্য Microsoft Foundry Models এন্ডপয়েন্ট ও কী প্রয়োজন

আপনি এক, কোনোটি নয়, অথবা সব প্রদানকারীই কনফিগার করতে পারেন। প্রয়োজনীয় পরিচয়পত্র না থাকলে সংশ্লিষ্ট অ্যাসাইনমেন্টগুলোতে ত্রুটি দেখাবে।

## তৈরি করুন `.env` ফাইল

আমরা ধরে নিচ্ছি, আপনি ইতিমধ্যে ওপরের নির্দেশনা পড়েছেন, প্রাসঙ্গিক প্রদানকারীর কাছে সাইন আপ করেছেন এবং প্রয়োজনীয় প্রমাণীকরণের পরিচয়পত্র সংগ্রহ করেছেন (API_KEY অথবা টোকেন)। Azure OpenAI-এর ক্ষেত্রে আমরা ধরে নিচ্ছি, আপনার কাছে Azure OpenAI Service-এর একটি বৈধ ডিপ্লয়মেন্টও আছে (এন্ডপয়েন্ট) যেখানে চ্যাট কমপ্লিশনের জন্য অন্তত একটি GPT মডেল ডিপ্লয় করা আছে।

পরবর্তী ধাপে আপনার **স্থানীয় পরিবেশ ভেরিয়েবলগুলো** নিচের মতো কনফিগার করতে হবে:

1. রুট ফোল্ডারে `.env.copy` ফাইলটি খুঁজুন; এর বিষয়বস্তু দেখতে এমন হওয়ার কথা:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. ওই ফাইলটি কপি করুন `.env` নিচের কমান্ডটি ব্যবহার করে। এই ফাইলটি _gitignore-এ অন্তর্ভুক্ত_, থাকে, যাতে গোপন তথ্য সুরক্ষিত থাকে।

   ```bash
   cp .env.copy .env
   ```

3. মানগুলো পূরণ করুন (ডান পাশের স্থানধারকগুলো প্রতিস্থাপন করে `=`) পরবর্তী অংশে বর্ণিত পদ্ধতিতে।

4. (বিকল্প) আপনি GitHub Codespaces ব্যবহার করলে পরিবেশ ভেরিয়েবলগুলো সংরক্ষণের বিকল্প হিসেবে _Codespaces secrets_ এই রিপোজিটরির সঙ্গে যুক্ত করে রাখতে পারেন। সে ক্ষেত্রে স্থানীয় .env ফাইল সেটআপ করার দরকার হবে না। **তবে মনে রাখবেন, এই বিকল্পটি কেবল GitHub Codespaces ব্যবহার করলেই কাজ করে.** এর বদলে Docker Desktop ব্যবহার করলে .env ফাইল সেটআপ করতে হবে।

## পূরণ করুন `.env` ফাইল

ভেরিয়েবলগুলোর নাম কী বোঝায়, তা বুঝতে চলুন দ্রুত দেখে নিই:

| ভেরিয়েবল  | বিবরণ  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | এটি আপনার প্রোফাইলে সেটআপ করা ব্যবহারকারী অ্যাক্সেস টোকেন |
| OPENAI_API_KEY | Azure-বহির্ভূত OpenAI এন্ডপয়েন্টের জন্য পরিষেবাটি ব্যবহার করার অনুমোদন কী |
| AZURE_OPENAI_API_KEY | ওই পরিষেবাটি ব্যবহার করার অনুমোদন কী |
| AZURE_OPENAI_ENDPOINT | এটি Azure OpenAI রিসোর্সের ডিপ্লয় করা এন্ডপয়েন্ট |
| AZURE_OPENAI_DEPLOYMENT | এটি _টেক্সট জেনারেশন_ মডেলের ডিপ্লয়মেন্ট এন্ডপয়েন্ট |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | এটি _টেক্সট এমবেডিং_ মডেলের ডিপ্লয়মেন্ট এন্ডপয়েন্ট |
| AZURE_INFERENCE_ENDPOINT | এটি আপনার Microsoft Foundry রিসোর্সের বেস এন্ডপয়েন্ট (যেমন `https://<resource-name>.services.ai.azure.com`); Microsoft Foundry Models-এর জন্য ব্যবহৃত হয়। নমুনাগুলো এর শেষে যোগ করে `/openai/v1/` এটি |
| AZURE_INFERENCE_CREDENTIAL | এটি আপনার Microsoft Foundry প্রকল্পের API কী |
| | |

দ্রষ্টব্য: Azure OpenAI-এর শেষ দুটি ভেরিয়েবল চ্যাট কমপ্লিশনের জন্য একটি ডিফল্ট মডেল নির্দেশ করে (টেক্সট জেনারেশন) এবং ভেক্টর অনুসন্ধানের (এমবেডিং) যথাক্রমে। এগুলো সেট করার নির্দেশনা সংশ্লিষ্ট অ্যাসাইনমেন্টে দেওয়া হবে।

## Azure OpenAI কনফিগার করুন: পোর্টাল থেকে

> **দ্রষ্টব্য:** Azure OpenAI Service এখন [Microsoft Foundry-এর অংশ](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)। রিসোর্স ও ডিপ্লয়মেন্ট এখনও Azure Portal-এ দেখা যায়, তবে দৈনন্দিন মডেল ব্যবস্থাপনা (ডিপ্লয়মেন্ট, প্লেগ্রাউন্ড, মনিটরিং) এখন পুরোনো স্বতন্ত্র “Azure OpenAI Studio”-এর বদলে Foundry পোর্টালে করা হয়।

Azure OpenAI এন্ডপয়েন্ট ও কী-এর মান পাওয়া যাবে [Azure Portal-এ](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) তাই সেখান থেকেই শুরু করা যাক।

1. যান [Azure Portal-এ](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. ক্লিক করুন **Keys and Endpoint** সাইডবারের বিকল্পটিতে (বাম পাশের মেনুতে).
1. ক্লিক করুন **Show Keys-এ** — নিচেরগুলো দেখতে পাওয়ার কথা: KEY 1, KEY 2 এবং Endpoint।
1. এর জন্য KEY 1-এর মান ব্যবহার করুন AZURE_OPENAI_API_KEY
1. এর জন্য Endpoint-এর মান ব্যবহার করুন AZURE_OPENAI_ENDPOINT

এরপর, ডিপ্লয় করা নির্দিষ্ট মডেলগুলোর এন্ডপয়েন্ট দরকার।

1. ক্লিক করুন **Model deployments** সাইডবারের বিকল্পটিতে (বাম পাশের মেনুতে) Azure OpenAI রিসোর্সের জন্য।
1. পরের পাতায় ক্লিক করুন **Go to Microsoft Foundry portal-এ** (অথবা **Manage Deployments-এ**, আপনার রিসোর্সের ধরনের ওপর নির্ভর করে)

এতে আপনি Microsoft Foundry পোর্টালে যাবেন, যেখানে নিচে বর্ণিত অন্যান্য মানগুলো খুঁজে পাবেন।

## Azure OpenAI কনফিগার করুন: Microsoft Foundry পোর্টাল থেকে

1. নেভিগেট করুন [Microsoft Foundry পোর্টালে](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **আপনার রিসোর্স থেকে** ওপরে বর্ণিত পদ্ধতিতে।
1. ক্লিক করুন **Deployments** ট্যাবে (সাইডবারের বাম পাশে) বর্তমানে ডিপ্লয় করা মডেলগুলো দেখতে।
1. আপনার পছন্দের মডেলটি ডিপ্লয় করা না থাকলে ব্যবহার করুন **Deploy model** থেকে সেটি ডিপ্লয় করতে [মডেল ক্যাটালগ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. আপনার একটি _টেক্সট-জেনারেশন_ মডেল লাগবে—আমরা সুপারিশ করি: **gpt-5-mini**
1. আপনার একটি _টেক্সট-এম্বেডিং_ মডেল লাগবে—আমরা সুপারিশ করি **text-embedding-3-small**

এখন পরিবেশ ভেরিয়েবলগুলো হালনাগাদ করুন, যাতে সেগুলোতে থাকে _ডিপ্লয়মেন্টের নাম_ । নামটি স্পষ্টভাবে পরিবর্তন না করলে সাধারণত এটি মডেলের নামের সঙ্গে একই হবে। উদাহরণস্বরূপ, আপনার এমন কিছু থাকতে পারে:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env ফাইলের কাজ শেষ হলে সেটি সংরক্ষণ করতে ভুলবেন না**. এখন ফাইলটি বন্ধ করে নোটবুক চালানোর নির্দেশনায় ফিরে যেতে পারেন।

## OpenAI কনফিগার করুন: প্রোফাইল থেকে

আপনার OpenAI API কী পাওয়া যাবে [OpenAI অ্যাকাউন্টে](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)। অ্যাকাউন্ট না থাকলে সাইন আপ করে একটি API কী তৈরি করতে পারেন। কীটি পেয়ে গেলে, সেটি ব্যবহার করে পূরণ করুন `OPENAI_API_KEY` ফাইলের `.env` ভেরিয়েবলটি।

## Hugging Face কনফিগার করুন: প্রোফাইল থেকে

আপনার Hugging Face টোকেন প্রোফাইলের [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)অংশে পাওয়া যাবে। এগুলো প্রকাশ্যে পোস্ট বা শেয়ার করবেন না। এর বদলে, এই প্রকল্পে ব্যবহারের জন্য একটি নতুন টোকেন তৈরি করুন এবং সেটি কপি করে রাখুন `.env` ফাইলের `HUGGING_FACE_API_KEY` ভেরিয়েবলের অধীনে। _দ্রষ্টব্য:_ প্রযুক্তিগতভাবে এটি API কী নয়, তবে প্রমাণীকরণের জন্য ব্যবহৃত হয়; নামের ধারাবাহিকতা বজায় রাখতে আমরা একই নামকরণ রীতি রেখেছি।

## Microsoft Foundry Models কনফিগার করুন: পোর্টাল থেকে

> **দ্রষ্টব্য:** Microsoft Foundry Models-এ একাধিক প্রদানকারীর মডেল ক্যাটালগ রয়েছে। ব্যবহার সব সময় বিনামূল্যে নয়: সাবস্ক্রিপশন বিলিং, মডেলের মূল্য এবং কোটা যাচাই করুন। কোর্সের বিদ্যমান নমুনাগুলো একটি রিসোর্সের `/openai/v1/` এন্ডপয়েন্টের মাধ্যমে স্ট্যান্ডার্ড OpenAI SDK ব্যবহার করে।

1. যান [Microsoft Foundry-এ](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) এবং তৈরি করুন (অথবা খুলুন) একটি Foundry প্রকল্প।
1. দেখুন [মডেল ক্যাটালগ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) এবং একটি মডেল ডিপ্লয় করুন, যেমন `gpt-5-mini`.
1. প্রকল্পের **Overview** পাতায়, কপি করুন **এন্ডপয়েন্ট** এবং **API কী**.
1. কী-এর মানটি ব্যবহার করুন `AZURE_INFERENCE_CREDENTIAL` এবং রিসোর্সের বেস URL ব্যবহার করুন `AZURE_INFERENCE_ENDPOINT` আপনার `.env` ফাইলে—শুধু `https://<resource-name>.services.ai.azure.com`দিয়ে, কোনো `/models` অথবা `/api/projects/...` প্রত্যয় ছাড়া। নমুনাগুলো এর শেষে যোগ করে `/openai/v1/` এটি এবং ব্যবহার করে `openai` SDK; ফলে OpenAI মডেলের জন্য একই এন্ডপয়েন্ট কাজ করে (যেমন `gpt-5-mini`) এবং ক্যাটালগের অন্যান্য মডেলের জন্যও (যেমন `Llama-3.3-70B-Instruct`).

### পাঠ ১৭: কী ছাড়া এজেন্ট সেটআপ

[পাঠ ১৭](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ব্যবহার করে **প্রকল্পের
এন্ডপয়েন্ট**, ওপরের রিসোর্স বেস URL নয়। এর জন্য Python 3.11+ (অথবা .NET 8
SDK)লাগবে, সঙ্গে একটি মডেল ডিপ্লয়মেন্ট এবং **Foundry User** ভূমিকা-সহ একটি Entra পরিচয়
(আগে যা ছিল **Azure AI User**) এবং
উপযুক্ত পরিসরে। রিসোর্স/ও ডিপ্লয়মেন্ট তৈরি করতে অতিরিক্ত অনুমতি দরকার।
অনুসরণ করুন [Foundry রিসোর্স কুইকস্টার্ট](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

চালান `az login`, আপনার সাবস্ক্রিপশন নির্বাচন করুন, তারপর পাঠ ১৭-এর কপি করুন
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) এখানে `.env` ওই পাঠের ডিরেক্টরিতে:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

কোর্সজুড়ে ব্যবহৃত পরিবেশে Agent Framework যোগ না করে পাঠটির নির্দিষ্ট সংস্করণের প্রয়োজনীয় প্যাকেজ ইনস্টল করুন। উদাহরণগুলোতে Python-এ
এবং `AzureCliCredential` ব্যবহার করা হয়েছে; .NET-এ
`DefaultAzureCredential` । ডিপ্লয় করা অ্যাপ্লিকেশনের জন্য স্পষ্টভাবে একটি পরিচালিত পরিচয় কনফিগার করুন। মডেল API কী বা GitHub পরিচয়পত্রের প্রয়োজন নেই।
পরিচয়

## অফলাইন / স্থানীয় প্রদানকারী

আপনি যদি কোনো ক্লাউড সাবস্ক্রিপশন ব্যবহার করতে না চান, তাহলে নিজের ডিভাইসেই সরাসরি সামঞ্জস্যপূর্ণ ওপেন মডেল চালাতে পারেন:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — Microsoft-এর ডিভাইসেই চলা রানটাইম। এটি স্বয়ংক্রিয়ভাবে সেরা এক্সিকিউশন প্রোভাইডার (NPU, GPU বা CPU) নির্বাচন করে এবং OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্ট দেয়, তাই সামান্য পরিবর্তনেই এই কোর্সের নমুনা কোডের বেশির ভাগ পুনরায় ব্যবহার করতে পারবেন। শুরু করতে দেখুন [Foundry Local-এর ডকুমেন্টেশন](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) অথবা ইনস্টল করুন `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — Llama, Phi, Mistral ও Gemma-র মতো ওপেন মডেল স্থানীয়ভাবে চালানোর একটি জনপ্রিয় বিকল্প।

দেখুন [পাঠ ১৯: SLM দিয়ে তৈরি করা](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) দুটি বিকল্প ব্যবহার করে হাতে-কলমে উদাহরণের জন্য।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->