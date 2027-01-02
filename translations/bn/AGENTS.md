# AGENTS.md

## প্রকল্পের সংক্ষিপ্ত পরিচিতি

এই রিপোজিটরিতে জেনারেটিভ এআই-এর মৌলিক বিষয় ও অ্যাপ্লিকেশন ডেভেলপমেন্ট শেখানোর ২১টি পাঠের একটি পূর্ণাঙ্গ পাঠ্যক্রম রয়েছে। কোর্সটি নতুনদের জন্য তৈরি এবং মৌলিক ধারণা থেকে শুরু করে উৎপাদন-উপযোগী অ্যাপ্লিকেশন তৈরি পর্যন্ত সবকিছু অন্তর্ভুক্ত করে।

**প্রধান প্রযুক্তি:**
- Python 3.12+ (Python 3.14.11 ব্যবহারের পরামর্শ দেওয়া হয়) লাইব্রেরিসহ: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/লাইব্রেরিসহ Node.js-এ JavaScript: `openai` (Azure OpenAI ও Microsoft Foundry Models—উভয়ই `/openai/v1/` এন্ডপয়েন্টের মাধ্যমে)
- বিটা `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK-টি 2026-08-26 তারিখে অবসরপ্রাপ্ত হয়েছে; এটি ব্যবহার করবেন না—এর পরিবর্তে `openai` Foundry `/openai/v1/` এন্ডপয়েন্টের বিপরীতে SDK ব্যবহার করুন
- Azure OpenAI Service, OpenAI API এবং Microsoft Foundry Models (GitHub Models 2026 সালের জুলাইয়ের শেষে অবসরপ্রাপ্ত হয়েছে)
- ইন্টারঅ্যাকটিভ শেখার জন্য Jupyter Notebooks
- সামঞ্জস্যপূর্ণ ডেভেলপমেন্ট পরিবেশের জন্য Dev Containers

**রিপোজিটরির কাঠামো:**
- ২১টি নম্বরযুক্ত পাঠের ডিরেক্টরি (00-21) যেগুলোতে README, কোডের উদাহরণ এবং অ্যাসাইনমেন্ট রয়েছে
- একাধিক বাস্তবায়ন: Python, TypeScript এবং কখনো কখনো .NET-এর উদাহরণ
- ৪০টিরও বেশি ভাষার সংস্করণসহ অনুবাদ ডিরেক্টরি
- কেন্দ্রীভূত কনফিগারেশন `.env` ফাইলের মাধ্যমে (ব্যবহার করুন `.env.copy` টেমপ্লেট হিসেবে)

## সেটআপ কমান্ড

### রিপোজিটরির প্রাথমিক সেটআপ

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python পরিবেশ সেটআপ

নতুন পরিবেশের জন্য Python 3.14.11 ব্যবহার করুন। Python 3.12 হলো সমর্থিত সর্বনিম্ন সংস্করণ।
নিজস্ব requirements ফাইল থাকা পাঠগুলোর জন্য আলাদা পরিবেশ তৈরি করুন।

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScript সেটআপ

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container সেটআপ (প্রস্তাবিত)

রিপোজিটরিতে রয়েছে `.devcontainer` GitHub Codespaces বা VS Code Dev Containers-এর জন্য কনফিগারেশন:

1. রিপোজিটরিটি GitHub Codespaces-এ খুলুন, অথবা Dev Containers এক্সটেনশনসহ VS Code-এ খুলুন
2. Dev Container স্বয়ংক্রিয়ভাবে:
   - থেকে Python নির্ভরতা ইনস্টল করবে `requirements.txt`
   - post-create স্ক্রিপ্ট চালাবে (`.devcontainer/post-create.sh`)
   - Jupyter kernel সেট আপ করবে

## ডেভেলপমেন্ট কর্মপ্রবাহ

### পরিবেশ ভেরিয়েবল

API অ্যাক্সেস প্রয়োজন এমন সব পাঠে এখানে নির্ধারিত পরিবেশ ভেরিয়েবল ব্যবহার করা হয় `.env`:

- `OPENAI_API_KEY` - OpenAI API-এর জন্য
- `OPENAI_IMAGE_MODEL` - ঐচ্ছিক সরাসরি OpenAI image snapshot override (ডিফল্ট: `gpt-image-2.5-flare-2026-09-08`; lifecycle gate খোলা থাকবে)
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry-তে Azure OpenAI-এর জন্য (Azure OpenAI Service এখন Microsoft Foundry-এর অংশ: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI endpoint URL (Foundry রিসোর্সের endpoint)
- `AZURE_OPENAI_DEPLOYMENT` - Text model deployment-এর নাম (কোর্সের প্রার্থী: `gpt-6-luna`Azure সংস্করণ `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embeddings model deployment-এর নাম (কোর্সের ডিফল্ট: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - পাঠ 09-এর জন্য আলাদা image deployment; text deployment কখনো ব্যবহার করবেন না
- `AZURE_OPENAI_API_VERSION` - API সংস্করণ (ডিফল্ট: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face মডেলের জন্য
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry রিসোর্সের base URL (যেমন `https://<resource-name>.services.ai.azure.com`, কোনো `/models` suffix ছাড়া) মাল্টি-প্রোভাইডার মডেল ক্যাটালগের জন্য; নমুনাগুলো যোগ করে `/openai/v1/` এবং ব্যবহার করে `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API key (অবসরপ্রাপ্তটিকে প্রতিস্থাপন করে `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - শুধু স্বতন্ত্র পাঠ 06-এর Python recipe নমুনার জন্য: `key` (ডিফল্ট) অথবা `entra` Azure CLI credentials ব্যবহার করে। অন্যান্য key-ভিত্তিক নমুনা এই সুইচটি পড়ে না।
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` স্বতন্ত্র পাঠ 06 recipe-তে ব্যবহৃত deployment এবং `temperature` reasoning নিষ্ক্রিয় থাকা উদাহরণ
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` পাঠ 20-এ document ও query—উভয় embeddings-এর জন্য ব্যবহৃত deployment

### মডেল ব্যবহারের রীতি (গুরুত্বপূর্ণ)

- **অবচয় ও অবসরপ্রাপ্ত হওয়ার বিষয়টি আলাদাভাবে পর্যালোচনা করুন.** যে তারিখের পর্যালোচনা **2026-12-11** লক্ষ্য নির্ধারণ করে **2027-06-11**. প্রোভাইডার, হোস্টিংয়ের পথ, সুনির্দিষ্ট সংস্করণ, deployment-এর ধরন, lifecycle পর্যায় ও তারিখ নথিবদ্ধ করুন। GA লেবেল থাকা বা তারিখ না থাকা—কোনোটিই সমর্থনের নিশ্চয়তা নয়। দেখুন [প্রোভাইডারের lifecycle যাচাইতালিকা](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **টেক্সট মাইগ্রেশনের প্রার্থী হলো `gpt-6-luna`**, Responses API ব্যবহার করে। এর Azure GA উদ্বোধনের যাচাইকৃত তারিখ `2026-09-22` এবং প্রচলিত বারো মাসের নীতি অনুসারে, নীতিভিত্তিক অবচয়ের সীমা `2027-09-22`; নির্ধারিত অবসরপ্রাপ্তির তারিখ আলাদা করে `2028-03-11`। এটি পর্যালোচনার সময়সীমাকে সমর্থন করে, লাইভ-ল্যাব সম্পন্ন হওয়াকে নয়। শুধু সংস্করণের স্ট্রিং দেখে তারিখ অনুমান করবেন না। Embedding version 1-এর অবসরপ্রাপ্তির তারিখ থেকে পুরো সময়সীমাজুড়ে নতুন সাবস্ক্রিপশনে এর প্রাপ্যতা নিশ্চিত হয় না। Direct OpenAI-এর lifecycle আলাদা।
- **স্যাম্পলিং সমর্থন মডেলভেদে আলাদা.** পাঠ 04/06-এর অনুশীলনে ব্যবহার করা হয় `gpt-6-luna` Chat Completions-এর মাধ্যমে `reasoning_effort="none"`, `temperature`/`top_p` এবং `max_completion_tokens`। পাঠাবেন না `max_tokens` অথবা ধরে নেবেন না যে অন্য reasoning মডেলগুলো এই সেটিংস গ্রহণ করে।
- **ছোট আউটপুট বাজেট ব্যবহারযোগ্য রাখুন.** কঠোর token সীমাসহ সাধারণ টেক্সট অনুশীলনে reasoning নিষ্ক্রিয় করুন (`reasoning={"effort": "none"}` Responses-এর জন্য)। reasoning প্রয়োজন এমন অনুশীলনে reasoning token এবং দৃশ্যমান আউটপুট—উভয়ের জন্যই বাজেট রাখুন। function result ফেরত দেওয়ার সময় প্রতিক্রিয়ার সব output item অক্ষত রাখুন।
- **অবরুদ্ধ উদ্দেশ্যগুলো অক্ষুণ্ণ রাখুন.** পাঠ 18-এর SFT অনুশীলন এবং পাঠ 20 ও/21-এর Mistral/Meta generation পর্যালোচনার সময়সীমায় অবরুদ্ধ থাকবে। Inference সমর্থন বা RFT, SFT-এর বিকল্প নয়; অন্য কোনো প্রকাশকের মডেলও সমতুল্য Mistral/Meta ল্যাব নয়। পাঠ 20-এ সব document/query vector এবং এর FAISS index একই embedding deployment দিয়ে নতুন করে তৈরি করা হয়।
- **Images-এর জন্য আলাদা deployment ও API ব্যবহৃত হয়.** পাঠ 09-এর প্রার্থী Python/TypeScript মাইগ্রেশনে ব্যবহার করা হয় `gpt-image-2.5-flare` v1 Images API, medium quality এবং PNG/base64 আউটপুটসহ, তারিখযুক্ত API সংস্করণ বা পুরোনো `response_format`ছাড়া। সুনির্দিষ্ট lifecycle এবং লাইভ-ইমেজ যাচাই এখনো অবরুদ্ধ; .NET পথটি যাচাই করা হয়নি।
- **Foundry Local সরাসরি ব্যবহারযোগ্য ক্লাউড endpoint নয়.** যাচাইকৃত CLI 0.14.0 টেক্সট ডায়াগনস্টিকে ব্যবহার করা হয় `/v1/chat/completions`ক্লাউডের `/openai/v1/responses`নয়। এর preview সমর্থনের সময়সীমা অনির্ধারিত। ক্যাশ করা Phi টেক্সট প্রতিক্রিয়া embeddings, images, hosted agents, SFT, Mistral বা Meta-র বৈধতা নিশ্চিত করে না। ডাউনলোড করা weights-এর ক্ষেত্রে Azure-এ হোস্ট করা মডেলের অবসরপ্রাপ্তির তারিখ কখনো প্রয়োগ করবেন না।
- **স্থানীয় ডায়াগনস্টিকের পরিধি সীমিত রাখুন.** `19-slm/python/foundrylocal-chat.py` কোনো সার্ভার চালু না করে বা মডেল ডাউনলোড না করে বিদ্যমান সার্ভারের dynamic port এবং ক্যাশ করা model ID খুঁজে বের করে। Codespace বা container-এর loopback interface নয়, native host ব্যবহার করুন।

### Python উদাহরণ চালানো

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript উদাহরণ চালানো

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebook চালানো

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### বিভিন্ন ধরনের পাঠ নিয়ে কাজ করা

- **"Learn" পাঠ**: README.md-এর নথিপত্র ও ধারণার ওপর গুরুত্ব দিন
- **"Build" পাঠ**: Python ও TypeScript-এ কার্যকর কোডের উদাহরণ অন্তর্ভুক্ত করুন
- প্রতিটি পাঠের README.md-তে তত্ত্ব, কোডের ব্যাখ্যা এবং ভিডিও বিষয়বস্তুর লিংক রয়েছে

## কোড স্টাইল নির্দেশিকা

### Python

- ব্যবহার করুন `python-dotenv` পরিবেশ ভেরিয়েবল পরিচালনার জন্য
- ইমপোর্ট করুন `openai` API ইন্টারঅ্যাকশনের জন্য লাইব্রেরি
- ব্যবহার করুন `pylint` linting-এর জন্য (কিছু উদাহরণে রয়েছে `# pylint: disable=all` সহজতার জন্য)
- PEP 8 নামকরণের রীতি অনুসরণ করুন
- API credentials সংরক্ষণ করুন `.env` ফাইলে; কখনো কোডে নয়

### TypeScript

- ব্যবহার করুন `dotenv` পরিবেশ ভেরিয়েবলের জন্য package
- TypeScript কনফিগারেশন রাখুন `tsconfig.json` প্রতিটি অ্যাপের জন্য
- ব্যবহার করুন `openai` Azure OpenAI ও Microsoft Foundry Models-এর জন্য package (ক্লায়েন্টকে নির্দেশ করুন `/openai/v1/` endpoint-এ)কল করুন `client.responses.create` ব্যবহার করে text ও function-calling নমুনার জন্য `gpt-6-luna`ব্যবহার করুন `client.chat.completions.create` প্রোভাইডার-নির্দিষ্ট মডেল এবং স্পষ্টভাবে কনফিগার করা temperature ডেমোর জন্য
- ব্যবহার করুন `nodemon` auto-reload-সহ ডেভেলপমেন্টের জন্য
- চালানোর আগে build করুন: `npm run build` তারপর `npm start`

### সাধারণ রীতি

- কোডের উদাহরণ সরল ও শিক্ষামূলক রাখুন
- গুরুত্বপূর্ণ ধারণাগুলো ব্যাখ্যা করে এমন মন্তব্য যোগ করুন
- প্রতিটি পাঠের কোড স্বয়ংসম্পূর্ণ ও চালানোর উপযোগী হওয়া উচিত
- নামকরণে সামঞ্জস্য রাখুন: `aoai-` Azure OpenAI-এর জন্য prefix, `oai-` OpenAI API-এর জন্য `githubmodels-` এবং Microsoft Foundry Models-এর জন্য (GitHub Models যুগ থেকে রাখা পুরোনো prefix)

## নথিপত্র লেখার নির্দেশিকা

### Markdown স্টাইল

- বর্ণনামূলক Markdown লিংক ব্যবহার করুন; লিংকের লেখা বর্গাকার বন্ধনীর মধ্যে এবং URL প্রথম বন্ধনীর মধ্যে রাখুন
- আপেক্ষিক লিংক অবশ্যই শুরু হবে `./` অথবা দিয়ে `../`
- Microsoft ডোমেইনের সব লিংকে অবশ্যই tracking ID থাকতে হবে: `?WT.mc_id=academic-105485-koreyst`
- তৈরি করা `translations/` ডিরেক্টরির লিংকে tracking ID প্রয়োজন নেই; তবে লক্ষ্য ফাইলগুলো অবশ্যই থাকতে হবে
- URL-এ কোনো দেশ-নির্দিষ্ট locale ব্যবহার করবেন না (এড়িয়ে চলুন `/en-us/`)
- Images সংরক্ষণ করা হয় `./images` ডিরেক্টরিতে, বর্ণনামূলক নামসহ
- ফাইলের নামে ইংরেজি অক্ষর, সংখ্যা ও হাইফেন ব্যবহার করুন

### অনুবাদ সমর্থন

- স্বয়ংক্রিয় GitHub Actions-এর মাধ্যমে রিপোজিটরিতে ৪০টিরও বেশি ভাষা সমর্থিত
- অনুবাদ সংরক্ষিত থাকে `translations/` ডিরেক্টরিতে
- আংশিক অনুবাদ জমা দেবেন না
- যন্ত্র-অনুবাদ গ্রহণ করা হয় না
- অনূদিত images সংরক্ষিত থাকে `translated_images/` ডিরেক্টরিতে

## পরীক্ষা ও যাচাই

### জমা দেওয়ার আগে যাচাই

এই রিপোজিটরি যাচাইয়ের জন্য GitHub Actions ব্যবহার করে। PR জমা দেওয়ার আগে:

1. **Markdown লিংক পরীক্ষা করুন**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **ম্যানুয়াল পরীক্ষা**:
   - Python উদাহরণ পরীক্ষা করুন: venv সক্রিয় করে স্ক্রিপ্ট চালান
   - TypeScript উদাহরণ পরীক্ষা করুন: `npm install`, `npm run build`, `npm start`
   - পরিবেশ ভেরিয়েবল সঠিকভাবে কনফিগার করা আছে কি না যাচাই করুন
   - কোডের উদাহরণে API key কাজ করছে কি না পরীক্ষা করুন

3. **কোডের উদাহরণ**:
   - সব কোড ত্রুটি ছাড়া চলে কি না নিশ্চিত করুন
   - প্রযোজ্য ক্ষেত্রে Azure OpenAI ও OpenAI API—উভয় দিয়েই পরীক্ষা করুন
   - সমর্থিত ক্ষেত্রে Microsoft Foundry Models দিয়ে উদাহরণ কাজ করে কি না যাচাই করুন

### স্বয়ংক্রিয় পরীক্ষা

রিপোজিটরির root থেকে শেয়ার করা utility পরীক্ষা ও বৈজ্ঞানিক নমুনার regression যাচাই চালান:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

বৈজ্ঞানিক যাচাইগুলো বাস্তব numerical library এবং কৃত্রিম
provider প্রতিক্রিয়া ব্যবহার করে notebook-এর কোড চালায়। এগুলো লাইভ মডেলের প্রাপ্যতা, credentials বা
সার্ভিসের আচরণ যাচাই করে না। লাইভ-প্রোভাইডারের যাচাই আলাদা রাখুন এবং কখনো সিক্রেট commit করবেন না।
মডেল-অনুরোধ পরীক্ষায় mock HTTP transport-সহ প্রকৃত Python OpenAI SDK ব্যবহার করা হয়;
এগুলো অনুরোধের serialization এবং প্রতিক্রিয়া ব্যবস্থাপনা যাচাই করে, hosted inference নয়।

## Pull Request নির্দেশিকা

### জমা দেওয়ার আগে

1. প্রযোজ্য ক্ষেত্রে Python ও TypeScript—উভয় ভাষায় কোড পরিবর্তন পরীক্ষা করুন
2. Markdown যাচাই চালান (PR জমা দিলে স্বয়ংক্রিয়ভাবে শুরু হয়)
3. সব Microsoft URL-এ tracking ID আছে কি না নিশ্চিত করুন
4. আপেক্ষিক লিংকগুলো বৈধ কি না পরীক্ষা করুন
5. Images সঠিকভাবে উল্লেখ করা হয়েছে কি না যাচাই করুন

### PR শিরোনামের বিন্যাস

- বর্ণনামূলক শিরোনাম ব্যবহার করুন: `[Lesson 06] Fix Python example typo` অথবা `Update README for lesson 08`
- প্রযোজ্য ক্ষেত্রে issue নম্বর উল্লেখ করুন: `Fixes #123`

### PR-এর বিবরণ

- কী পরিবর্তন করা হয়েছে এবং কেন, তা ব্যাখ্যা করুন
- সংশ্লিষ্ট issue-তে লিংক দিন
- কোড পরিবর্তনের ক্ষেত্রে কোন উদাহরণগুলো পরীক্ষা করা হয়েছে তা উল্লেখ করুন
- অনুবাদ PR-এ সম্পূর্ণ অনুবাদের সব ফাইল অন্তর্ভুক্ত করুন

### অবদান রাখার শর্তাবলি

- Microsoft CLA-তে স্বাক্ষর করুন (প্রথম PR জমা দেওয়ার সময় স্বয়ংক্রিয়ভাবে হয়)
- পরিবর্তন করার আগে রিপোজিটরিটি নিজের অ্যাকাউন্টে fork করুন
- প্রতিটি যৌক্তিক পরিবর্তনের জন্য একটি PR (সম্পর্কহীন সংশোধন একসঙ্গে মেশাবেন না)
- সম্ভব হলে PR-গুলো নির্দিষ্ট বিষয়কেন্দ্রিক ও ছোট রাখুন

## সাধারণ কর্মপ্রবাহ

### নতুন কোডের উদাহরণ যোগ করা

1. উপযুক্ত পাঠের ডিরেক্টরিতে যান
2. এখানে উদাহরণ তৈরি করুন `python/` অথবা `typescript/` সাবডিরেক্টরিতে
3. নামকরণের রীতি অনুসরণ করুন: `{provider}-{example-name}.{py|ts|js}`
4. প্রকৃত API credentials দিয়ে পরীক্ষা করুন
5. পাঠের README-তে নতুন পরিবেশ ভেরিয়েবল নথিভুক্ত করুন

### নথিপত্র হালনাগাদ করা

1. পাঠের ডিরেক্টরিতে README.md সম্পাদনা করুন
2. Markdown নির্দেশিকা অনুসরণ করুন (tracking ID এবং আপেক্ষিক লিংক)
3. অনুবাদ হালনাগাদ GitHub Actions-এর মাধ্যমে পরিচালিত হয় (নিজে সম্পাদনা করবেন না)
4. সব লিংক বৈধ কি না পরীক্ষা করুন

### Dev Containers নিয়ে কাজ করা

1. রিপোজিটরিতে রয়েছে `.devcontainer/devcontainer.json`
2. Post-create স্ক্রিপ্ট স্বয়ংক্রিয়ভাবে Python নির্ভরতা ইনস্টল করে
3. Python ও Jupyter-এর এক্সটেনশন আগে থেকেই কনফিগার করা আছে
4. পরিবেশটি ভিত্তি করে তৈরি `mcr.microsoft.com/devcontainers/universal:2.13`এর ওপর, Python feature-এ Python 3.14.11 নির্বাচিত আছে

## ডিপ্লয় ও প্রকাশ

এটি একটি শেখার রিপোজিটরি—এখানে কোনো ডিপ্লয়মেন্ট প্রক্রিয়া নেই। পাঠ্যক্রমটি ব্যবহার করা হয়:

1. **GitHub রিপোজিটরি**: কোড ও নথিপত্রে সরাসরি প্রবেশাধিকার
2. **GitHub Codespaces**: আগে থেকে কনফিগার করা সেটআপসহ তাৎক্ষণিক ডেভেলপমেন্ট পরিবেশ
3. **Microsoft Learn**: কনটেন্টটি Microsoft-এর অফিসিয়াল লার্নিং প্ল্যাটফর্মে পুনঃপ্রকাশিত হতে পারে
4. **docsify**: Markdown থেকে তৈরি ডকুমেন্টেশন সাইট (দেখুন `docsifytopdf.js` এবং `package.json`)

### ডকুমেন্টেশন সাইট তৈরি করা

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## সমস্যা সমাধান

### সাধারণ সমস্যা

**Python ইমপোর্ট ত্রুটি**:
- ভার্চুয়াল এনভায়রনমেন্ট সক্রিয় আছে কি না নিশ্চিত করুন
- চালান `pip install -r requirements.txt`
- Python-এর সংস্করণ 3.12 বা তার পরেরটি কি না যাচাই করুন (3.14.11 সুপারিশ করা হয়)

**TypeScript বিল্ড ত্রুটি**:
- চালান `npm install` নির্দিষ্ট অ্যাপ ডিরেক্টরিতে
- Node.js-এর সংস্করণটি সামঞ্জস্যপূর্ণ কি না যাচাই করুন
- মুছে ফেলুন `node_modules` এবং প্রয়োজনে পুনরায় ইনস্টল করুন

**API প্রমাণীকরণ ত্রুটি**:
- নিশ্চিত করুন `.env` ফাইলটি আছে এবং এতে সঠিক মান রয়েছে
- API কী-গুলো বৈধ এবং মেয়াদোত্তীর্ণ নয় কি না যাচাই করুন
- আপনার অঞ্চলের জন্য এন্ডপয়েন্ট URL-গুলো সঠিক কি না নিশ্চিত করুন

**পরিবেশ ভেরিয়েবল অনুপস্থিত**:
- কপি করুন `.env.copy` এ `.env`
- আপনি যে পাঠে কাজ করছেন, তার জন্য প্রয়োজনীয় সব মান পূরণ করুন
- আপডেট করার পর আপনার অ্যাপ্লিকেশন পুনরায় চালু করুন `.env`

## অতিরিক্ত রিসোর্স

- [কোর্স সেটআপ নির্দেশিকা](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [অবদান রাখার নির্দেশিকা](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [আচরণবিধি](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [নিরাপত্তা নীতি](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [উন্নত কোড নমুনার সংগ্রহ](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## প্রকল্প-নির্দিষ্ট নোট

- এটি একটি **শিক্ষামূলক রিপোজিটরি** যা প্রোডাকশন কোডের বদলে শেখার ওপর গুরুত্ব দেয়
- উদাহরণগুলো ইচ্ছাকৃতভাবে সরল রাখা হয়েছে এবং ধারণা শেখানোর ওপর গুরুত্ব দেওয়া হয়েছে
- কোডের মান ও শিক্ষামূলক স্পষ্টতার মধ্যে ভারসাম্য রাখা হয়েছে
- প্রতিটি পাঠ স্বয়ংসম্পূর্ণ এবং আলাদাভাবে সম্পন্ন করা যায়
- এই রিপোজিটরিতে একাধিক API প্রদানকারী সমর্থিত: Azure OpenAI, OpenAI, Microsoft Foundry Models এবং Foundry Local ও Ollama-র মতো অফলাইন প্রদানকারী
- স্বয়ংক্রিয় অনুবাদ কর্মপ্রবাহের মাধ্যমে কনটেন্ট বহুভাষিক করা হয়েছে
- প্রশ্ন ও সহায়তার জন্য Discord-এ সক্রিয় কমিউনিটি রয়েছে

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->