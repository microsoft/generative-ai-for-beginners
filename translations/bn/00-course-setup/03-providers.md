# LLM প্রদানকারী বেছে নেওয়া ও কনফিগার করা 🔑

অ্যাসাইনমেন্টগুলো **হতে** এক বা একাধিক বৃহৎ ভাষা মডেলের (LLM) ডিপ্লয়মেন্টের সঙ্গেও কাজ করার জন্য সেটআপ করা যায়, OpenAI, Azure বা Hugging Face-এর মতো সমর্থিত পরিষেবা প্রদানকারীর মাধ্যমে। এগুলো এমন একটি _হোস্টেড এন্ডপয়েন্ট_ (API) দেয়, যেটিতে সঠিক পরিচয়পত্র দিয়ে প্রোগ্রামগতভাবে প্রবেশ করা যায় (API কী বা টোকেন)। এই কোর্সে আমরা এই প্রদানকারীদের নিয়ে আলোচনা করব:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) মূল GPT সিরিজসহ বিভিন্ন মডেলসহ।
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) যেখানে এন্টারপ্রাইজ ব্যবহারের উপযোগিতার ওপর গুরুত্ব দিয়ে OpenAI মডেল দেওয়া হয়
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft এবং অন্যান্য প্রতিষ্ঠানের মডেলের জন্য; এন্ডপয়েন্টে সমর্থিত হলে Microsoft Entra ID বা রিসোর্স API কী দিয়ে প্রমাণীকরণ করা যায়
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ওপেন-সোর্স মডেল ও ইনফারেন্স সার্ভারের জন্য
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) অথবা [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) যদি আপনি নিজের ডিভাইসে সম্পূর্ণ অফলাইনে মডেল চালাতে চান, কোনো ক্লাউড সাবস্ক্রিপশনের প্রয়োজন ছাড়াই

**এই অনুশীলনগুলোর জন্য আপনাকে নিজের অ্যাকাউন্ট ব্যবহার করতে হবে**. অ্যাসাইনমেন্টগুলো ঐচ্ছিক, তাই আপনার আগ্রহ অনুযায়ী এক, সবকটি—অথবা কোনো প্রদানকারীই নয়—সেটআপ করতে পারেন। সাইন আপ করার কিছু নির্দেশনা:

| সাইন আপ | খরচ | API কী | প্লেগ্রাউন্ড | মন্তব্য |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [মূল্য নির্ধারণ](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [প্রজেক্টভিত্তিক](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [নো-কোড, ওয়েব](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | একাধিক মডেল উপলভ্য |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [মূল্য নির্ধারণ](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK দ্রুত শুরু](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio দ্রুত শুরু](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [অ্যাক্সেসের জন্য আগে আবেদন করতে হবে](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [মূল্য নির্ধারণ](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [প্রজেক্ট সেটআপ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry প্লেগ্রাউন্ড](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure সাবস্ক্রিপশন প্রয়োজন; মডেলের/টুলের খরচ, ট্রায়ালের যোগ্যতা ও কোটা যাচাই করুন |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [মূল্য নির্ধারণ](https://huggingface.co/pricing) | [অ্যাক্সেস টোকেন](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat-এ সীমিত সংখ্যক মডেল রয়েছে](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | বিনামূল্যে (আপনার ডিভাইসে চলে) | প্রয়োজন নেই | [লোকাল CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | সম্পূর্ণ অফলাইন, OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্ট |
| | | | | |

নিচের নির্দেশনাগুলো অনুসরণ করে _কনফিগার_ এই রিপোজিটরিটিকে বিভিন্ন প্রদানকারীর সঙ্গে ব্যবহারের জন্য প্রস্তুত করুন। নির্দিষ্ট কোনো প্রদানকারী প্রয়োজন এমন অ্যাসাইনমেন্টের ফাইলের নামে নিচের ট্যাগগুলোর একটি থাকবে:

- `aoai` - Azure OpenAI এন্ডপয়েন্ট ও কী প্রয়োজন
- `oai` - OpenAI এন্ডপয়েন্ট ও কী প্রয়োজন
- `hf` - Hugging Face টোকেন প্রয়োজন
- `githubmodels` - পুরোনো ফাইলনামের উপসর্গ; স্থানান্তরিত এই নমুনাগুলোর জন্য Microsoft Foundry Models এন্ডপয়েন্ট ও কী প্রয়োজন

আপনি একটি, কোনোটি নয়, অথবা সব প্রদানকারীই কনফিগার করতে পারেন। সংশ্লিষ্ট অ্যাসাইনমেন্টে প্রয়োজনীয় পরিচয়পত্র না থাকলে সেগুলোতে শুধু ত্রুটি দেখাবে।

## তৈরি করুন `.env` ফাইল

আমরা ধরে নিচ্ছি, আপনি ইতিমধ্যে ওপরের নির্দেশনা পড়েছেন, প্রাসঙ্গিক প্রদানকারীর সঙ্গে সাইন আপ করেছেন এবং প্রয়োজনীয় প্রমাণীকরণ পরিচয়পত্র সংগ্রহ করেছেন (API_KEY অথবা টোকেন)। Azure OpenAI-এর ক্ষেত্রে আমরা ধরে নিচ্ছি, Azure OpenAI Service-এ আপনার একটি বৈধ ডিপ্লয়মেন্টও রয়েছে (এন্ডপয়েন্ট) যেখানে চ্যাট কমপ্লিশনের জন্য অন্তত একটি GPT মডেল ডিপ্লয় করা আছে।

পরবর্তী ধাপে আপনার **স্থানীয় এনভায়রনমেন্ট ভেরিয়েবল** নিচের মতো করে কনফিগার করতে হবে:

1. রুট ফোল্ডারে খুঁজুন `.env.copy` ফাইলটিতে এই ধরনের বিষয়বস্তু থাকা উচিত:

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

2. সেই ফাইলটি কপি করুন `.env` নিচের কমান্ডটি ব্যবহার করে। এই ফাইলটি _gitignore-এ যুক্ত করা আছে_, যাতে গোপন তথ্য সুরক্ষিত থাকে।

   ```bash
   cp .env.copy .env
   ```

3. মানগুলো পূরণ করুন (ডান পাশের স্থানধারকগুলো প্রতিস্থাপন করে `=`) পরবর্তী বিভাগে বর্ণিত অনুযায়ী।

4. (বিকল্প) আপনি GitHub Codespaces ব্যবহার করলে, এনভায়রনমেন্ট ভেরিয়েবলগুলো সংরক্ষণ করতে পারেন _Codespaces secrets_ হিসেবে, এই রিপোজিটরির সঙ্গে যুক্ত করে। সে ক্ষেত্রে, স্থানীয় .env ফাইল সেটআপ করার দরকার হবে না। **তবে মনে রাখবেন, এই বিকল্পটি কেবল GitHub Codespaces ব্যবহার করলেই কাজ করে.** এর বদলে Docker Desktop ব্যবহার করলে, আপনাকে .env ফাইল সেটআপ করতেই হবে।

## পূরণ করুন `.env` ফাইলটি

ভেরিয়েবলের নামগুলো কী বোঝায় তা বুঝতে দ্রুত দেখে নেওয়া যাক:

| ভেরিয়েবল  | বিবরণ  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | এটি আপনার প্রোফাইলে সেটআপ করা ব্যবহারকারী অ্যাক্সেস টোকেন |
| OPENAI_API_KEY | Azure-বহির্ভূত OpenAI এন্ডপয়েন্টের জন্য পরিষেবাটি ব্যবহার করতে এটি অনুমোদন কী |
| AZURE_OPENAI_API_KEY | ওই পরিষেবাটি ব্যবহার করার জন্য এটি অনুমোদন কী |
| AZURE_OPENAI_ENDPOINT | এটি Azure OpenAI রিসোর্সের ডিপ্লয় করা এন্ডপয়েন্ট |
| AZURE_OPENAI_DEPLOYMENT | এটি _টেক্সট জেনারেশন_ মডেল ডিপ্লয়মেন্ট এন্ডপয়েন্ট |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | এটি _টেক্সট এমবেডিং_ মডেল ডিপ্লয়মেন্ট এন্ডপয়েন্ট |
| AZURE_INFERENCE_ENDPOINT | এটি আপনার Microsoft Foundry রিসোর্সের বেস এন্ডপয়েন্ট (যেমন `https://<resource-name>.services.ai.azure.com`); Microsoft Foundry Models-এর জন্য এটি ব্যবহৃত হয়। নমুনাগুলো এর সঙ্গে `/openai/v1/` যুক্ত করে |
| AZURE_INFERENCE_CREDENTIAL | এটি আপনার Microsoft Foundry প্রজেক্টের API কী |
| | |

দ্রষ্টব্য: শেষের দুটি Azure OpenAI ভেরিয়েবল চ্যাট কমপ্লিশনের জন্য একটি ডিফল্ট মডেল নির্দেশ করে (টেক্সট জেনারেশন) এবং ভেক্টর সার্চের (এম্বেডিং) যথাক্রমে। সেগুলো সেট করার নির্দেশনা সংশ্লিষ্ট অ্যাসাইনমেন্টে দেওয়া হবে।

## Azure OpenAI কনফিগার করুন: পোর্টাল থেকে

> **দ্রষ্টব্য:** Azure OpenAI Service এখন [Microsoft Foundry-এর অংশ](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)। রিসোর্স ও ডিপ্লয়মেন্ট এখনও Azure Portal-এ দেখা যায়, তবে মডেল ব্যবস্থাপনার দৈনন্দিন কাজ (ডিপ্লয়মেন্ট, প্লেগ্রাউন্ড, মনিটরিং) এখন পুরোনো স্বতন্ত্র "Azure OpenAI Studio"-এর বদলে Foundry পোর্টালে হয়।

Azure OpenAI এন্ডপয়েন্ট ও কী-এর মান পাওয়া যাবে [Azure Portal-এ](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) তাই সেখান থেকেই শুরু করি।

1. যান [Azure Portal-এ](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. ক্লিক করুন **Keys and Endpoint** বিকল্পে, সাইডবারে (বাম পাশের মেনুতে).
1. ক্লিক করুন **Show Keys-এ** — আপনার নিচেরগুলো দেখা উচিত: KEY 1, KEY 2 এবং Endpoint।
1. এর জন্য KEY 1-এর মানটি ব্যবহার করুন AZURE_OPENAI_API_KEY
1. এর জন্য Endpoint-এর মানটি ব্যবহার করুন AZURE_OPENAI_ENDPOINT

এরপর, ডিপ্লয় করা নির্দিষ্ট মডেলগুলোর এন্ডপয়েন্ট দরকার হবে।

1. ক্লিক করুন **Model deployments** বিকল্পে, সাইডবারে (বাম পাশের মেনুতে) Azure OpenAI রিসোর্সের জন্য।
1. গন্তব্য পৃষ্ঠায়, ক্লিক করুন **Go to Microsoft Foundry portal-এ** (অথবা **Manage Deployments-এ**, আপনার রিসোর্সের ধরনের ওপর নির্ভর করে)

এতে আপনাকে Microsoft Foundry পোর্টালে নিয়ে যাবে, যেখানে নিচে বর্ণিত অন্যান্য মানগুলো পাবেন।

## Azure OpenAI কনফিগার করুন: Microsoft Foundry পোর্টাল থেকে

1. যান [Microsoft Foundry পোর্টালে](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **আপনার রিসোর্স থেকে** ওপরে বর্ণিত উপায়ে।
1. ক্লিক করুন **Deployments** ট্যাবে (সাইডবারের বাম দিকে) বর্তমানে ডিপ্লয় করা মডেলগুলো দেখতে।
1. আপনার পছন্দের মডেলটি ডিপ্লয় করা না থাকলে, ব্যবহার করুন **Deploy model** এটি ডিপ্লয় করতে [মডেল ক্যাটালগ থেকে](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. আপনার একটি _টেক্সট-জেনারেশন_ মডেল লাগবে—আমাদের সুপারিশ: **gpt-5-mini**
1. আপনার একটি _টেক্সট-এম্বেডিং_ মডেল লাগবে—আমাদের সুপারিশ **text-embedding-3-small**

এখন এনভায়রনমেন্ট ভেরিয়েবলগুলো আপডেট করে _ডিপ্লয়মেন্টের নাম_ দিয়ে দিন। স্পষ্টভাবে পরিবর্তন না করলে এটি সাধারণত মডেলের নামের মতোই হবে। উদাহরণস্বরূপ, আপনার এমন হতে পারে:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env ফাইল সম্পাদনা শেষে সংরক্ষণ করতে ভুলবেন না**. এখন ফাইলটি বন্ধ করে নোটবুক চালানোর নির্দেশনায় ফিরে যেতে পারেন।

## OpenAI কনফিগার করুন: প্রোফাইল থেকে

আপনার OpenAI API কী পাওয়া যাবে [OpenAI অ্যাকাউন্টে](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)। অ্যাকাউন্ট না থাকলে, একটি অ্যাকাউন্ট খুলে API কী তৈরি করতে পারেন। কী পেয়ে গেলে, সেটি ব্যবহার করে পূরণ করতে পারেন `OPENAI_API_KEY` ভেরিয়েবলটি `.env` ফাইলে।

## Hugging Face কনফিগার করুন: প্রোফাইল থেকে

আপনার Hugging Face টোকেন পাওয়া যাবে প্রোফাইলের [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)বিভাগে। এগুলো প্রকাশ্যে পোস্ট বা শেয়ার করবেন না। এর বদলে, এই প্রজেক্টে ব্যবহারের জন্য একটি নতুন টোকেন তৈরি করে সেটি কপি করুন `.env` ফাইলের `HUGGING_FACE_API_KEY` ভেরিয়েবলটিতে। _দ্রষ্টব্য:_ প্রযুক্তিগতভাবে এটি API কী নয়, তবে প্রমাণীকরণের জন্য ব্যবহৃত হয়। সামঞ্জস্য বজায় রাখতে তাই একই নামকরণের রীতি অনুসরণ করছি।

## Microsoft Foundry Models কনফিগার করুন: পোর্টাল থেকে

> **দ্রষ্টব্য:** Microsoft Foundry Models-এ একাধিক প্রদানকারীর মডেল ক্যাটালগ রয়েছে। ব্যবহার বিনামূল্যের নাও হতে পারে: সাবস্ক্রিপশন বিলিং, মডেলের মূল্য এবং কোটা যাচাই করুন। কোর্সের বিদ্যমান নমুনাগুলো রিসোর্সের `/openai/v1/` এন্ডপয়েন্টের মাধ্যমে স্ট্যান্ডার্ড OpenAI SDK ব্যবহার করে।

1. যান [Microsoft Foundry-তে](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) এবং তৈরি করুন (অথবা খুলুন) একটি Foundry প্রজেক্ট।
1. দেখুন [মডেল ক্যাটালগ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) এবং একটি মডেল ডিপ্লয় করুন, যেমন `gpt-5-mini`.
1. প্রজেক্টের **Overview** পৃষ্ঠায়, কপি করুন **এন্ডপয়েন্ট** এবং **API কী**.
1. কী-এর মানটি ব্যবহার করুন `AZURE_INFERENCE_CREDENTIAL` এবং রিসোর্সের বেস URL ব্যবহার করুন `AZURE_INFERENCE_ENDPOINT` আপনার `.env` ফাইলে—শুধু `https://<resource-name>.services.ai.azure.com`এটি, কোনো `/models` বা `/api/projects/...` প্রত্যয় ছাড়াই। নমুনাগুলো এর সঙ্গে `/openai/v1/` যুক্ত করে এবং `openai` SDK ব্যবহার করে; তাই একই এন্ডপয়েন্ট OpenAI মডেলের জন্যও কাজ করে (যেমন `gpt-5-mini`) এবং ক্যাটালগের অন্যান্য মডেলের জন্যও (যেমন `Llama-3.3-70B-Instruct`).

### পাঠ ১৭: কী-বিহীন এজেন্ট সেটআপ

[পাঠ ১৭](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ব্যবহার করে **প্রজেক্টের
এন্ডপয়েন্ট**, ওপরে উল্লেখিত রিসোর্স বেস URL নয়। এর জন্য Python 3.12+ (অথবা .NET 8
SDK)একটি মডেল ডিপ্লয়মেন্ট এবং **Foundry User** রোলসহ একটি Entra পরিচয় প্রয়োজন
(আগে যার নাম ছিল **Azure AI User**) যথাযথ
স্কোপে। রিসোর্স/এবং ডিপ্লয়মেন্ট তৈরি করতে অতিরিক্ত অনুমতি প্রয়োজন।
অনুসরণ করুন [Foundry রিসোর্সের দ্রুত শুরুর নির্দেশিকা](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

চালান `az login`; আপনার সাবস্ক্রিপশন বেছে নিন, তারপর পাঠ ১৭-এর কপি করুন
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) এতে `.env` ওই পাঠের ডিরেক্টরিতে:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

কোর্সজুড়ে ব্যবহৃত এনভায়রনমেন্টে Agent Framework যোগ না করে পাঠটির নির্দিষ্ট সংস্করণের requirements ইনস্টল করুন। উদাহরণগুলো Python-এ
এবং `AzureCliCredential` ব্যবহার করে .NET-এ
`DefaultAzureCredential` । ডিপ্লয় করা অ্যাপ্লিকেশনের জন্য, একটি ম্যানেজড
পরিচয় স্পষ্টভাবে কনফিগার করুন। কোনো মডেল API কী বা GitHub পরিচয়পত্রের প্রয়োজন নেই।

## অফলাইন / স্থানীয় প্রদানকারী

আপনি যদি কোনো ক্লাউড সাবস্ক্রিপশনই ব্যবহার করতে না চান, তাহলে নিজের ডিভাইসেই সরাসরি সামঞ্জস্যপূর্ণ ওপেন মডেল চালাতে পারেন:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — ডিভাইসে চালানোর জন্য Microsoft-এর রানটাইম। এটি স্বয়ংক্রিয়ভাবে সেরা এক্সিকিউশন প্রদানকারী বেছে নেয় (NPU, GPU অথবা CPU) এবং একটি OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্ট দেয়, তাই সামান্য পরিবর্তনেই এই কোর্সের বেশিরভাগ নমুনা কোড পুনর্ব্যবহার করতে পারবেন। শুরু করতে দেখুন [Foundry Local-এর ডকুমেন্টেশন](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) অথবা ইনস্টল করুন `winget install Microsoft.FoundryLocal` (Windows-এ) / `brew install microsoft/foundrylocal/foundrylocal` (macOS-এ).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — Llama, Phi, Mistral এবং Gemma-এর মতো ওপেন মডেল স্থানীয়ভাবে চালানোর জনপ্রিয় বিকল্প।

দেখুন [পাঠ ১৯: SLM দিয়ে তৈরি করা](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) উভয় বিকল্প ব্যবহার করে হাতে-কলমে উদাহরণের জন্য।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->