# AGENTS.md

## প্রকল্পের সারসংক্ষেপ

এই রিপোজিটরিতে জেনারেটিভ AI-এর মৌলিক বিষয় ও অ্যাপ্লিকেশন ডেভেলপমেন্ট শেখানোর জন্য ২১টি পাঠের একটি বিস্তৃত পাঠ্যক্রম রয়েছে। নতুনদের জন্য তৈরি এই কোর্সে প্রাথমিক ধারণা থেকে শুরু করে উৎপাদন-প্রস্তুত অ্যাপ্লিকেশন তৈরি পর্যন্ত সবকিছু শেখানো হয়।

**প্রধান প্রযুক্তি:**
- Python 3.12+ (Python 3.14.11 প্রস্তাবিত) লাইব্রেরিসহ: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js ও লাইব্রেরিসহ JavaScript: `openai` (Azure OpenAI এবং Microsoft Foundry Models, উভয়ই `/openai/v1/` এন্ডপয়েন্টের মাধ্যমে)
- বেটা `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 2026-08-26 তারিখে বন্ধ হয়ে গেছে; এটি ব্যবহার করবেন না—এর বদলে `openai` Foundry `/openai/v1/` এন্ডপয়েন্টের সঙ্গে SDK ব্যবহার করুন
- Azure OpenAI Service, OpenAI API এবং Microsoft Foundry Models (GitHub Models 2026 সালের জুলাইয়ের শেষে বন্ধ হয়ে গেছে)
- ইন্টারেক্টিভ শেখার জন্য Jupyter Notebooks
- সামঞ্জস্যপূর্ণ ডেভেলপমেন্ট পরিবেশের জন্য Dev Containers

**রিপোজিটরির কাঠামো:**
- নম্বরযুক্ত ২১টি পাঠের ডিরেক্টরি (00-21) যেগুলোতে README, কোডের উদাহরণ এবং অ্যাসাইনমেন্ট রয়েছে
- একাধিক বাস্তবায়ন: Python, TypeScript এবং কখনো কখনো .NET-এর উদাহরণ
- ৪০টিরও বেশি ভাষার সংস্করণসহ Translations ডিরেক্টরি
- এর মাধ্যমে কেন্দ্রীভূত কনফিগারেশন `.env` ফাইল (ব্যবহার করুন `.env.copy` টেমপ্লেট হিসেবে)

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

নতুন পরিবেশ তৈরির জন্য Python 3.14.11 ব্যবহার করুন। সর্বনিম্ন সমর্থিত সংস্করণ Python 3.12।
নিজস্ব requirements ফাইল আছে এমন পাঠগুলোর জন্য আলাদা পরিবেশ তৈরি করুন।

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

রিপোজিটরিতে একটি `.devcontainer` কনফিগারেশন রয়েছে, যা GitHub Codespaces অথবা VS Code Dev Containers-এর জন্য ব্যবহার করা যায়:

1. GitHub Codespaces-এ রিপোজিটরি খুলুন অথবা Dev Containers এক্সটেনশনসহ VS Code-এ খুলুন
2. Dev Container স্বয়ংক্রিয়ভাবে যা করবে:
   - থেকে Python নির্ভরতা ইনস্টল করবে `requirements.txt`
   - post-create স্ক্রিপ্ট চালাবে (`.devcontainer/post-create.sh`)
   - Jupyter kernel সেট আপ করবে

## ডেভেলপমেন্ট কর্মপ্রবাহ

### পরিবেশ ভেরিয়েবল

API অ্যাক্সেসের প্রয়োজন এমন সব পাঠে নির্ধারিত পরিবেশ ভেরিয়েবল ব্যবহার করা হয় `.env`:

- `OPENAI_API_KEY` - OpenAI API-এর জন্য
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry-তে Azure OpenAI-এর জন্য (Azure OpenAI Service এখন Microsoft Foundry-এর অংশ: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI এন্ডপয়েন্ট URL (Foundry রিসোর্স এন্ডপয়েন্ট)
- `AZURE_OPENAI_DEPLOYMENT` - Chat completion মডেল ডিপ্লয়মেন্টের নাম (কোর্সের ডিফল্ট: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embeddings মডেল ডিপ্লয়মেন্টের নাম (কোর্সের ডিফল্ট: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API সংস্করণ (ডিফল্ট: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face মডেলের জন্য
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry রিসোর্সের বেস URL (যেমন `https://<resource-name>.services.ai.azure.com`, কোনো `/models` সাফিক্স নেই) মাল্টি-প্রোভাইডার মডেল ক্যাটালগের জন্য; নমুনাগুলো যোগ করে `/openai/v1/` এবং ব্যবহার করে `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API কী (বন্ধ হয়ে যাওয়া `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - নন-রিজনিং মডেল (যেমন `Llama-3.3-70B-Instruct`) ব্যবহৃত `temperature` উদাহরণগুলোতে, কারণ রিজনিং মডেল স্যাম্পলিং নিয়ন্ত্রণ সমর্থন করে না

### মডেল ব্যবহারের নিয়ম (গুরুত্বপূর্ণ)

- **ডিফল্ট চ্যাট মডেল হলো `gpt-5-mini`** - বর্তমান, অবচিত নয় এমন একটি **রিজনিং** মডেল। ২০২৬ সাল অনুযায়ী, তাপমাত্রা নিয়ন্ত্রণ সমর্থনকারী পুরোনো "mini" মডেলগুলো (`gpt-4o-mini`, `gpt-4.1-mini`) হচ্ছে *অবচিত*, তাই পাঠ্যক্রমে GPT-5 পরিবারকে মান হিসেবে ব্যবহার করা হয়েছে।
- **রিজনিং মডেল প্রত্যাখ্যান করে `temperature` এবং `top_p`**, এবং এর বদলে ব্যবহার করে `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) এর পরিবর্তে `max_tokens`. যোগ করবেন **না** যোগ করবেন `temperature`/`top_p`/`max_tokens` যে নমুনাগুলো ব্যবহার করে `gpt-5-mini`.
- **দেখানোর জন্য `temperature`**, নমুনাগুলো ব্যবহার করে একটি **Llama** মডেল (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models এন্ডপয়েন্টের মাধ্যমে (`AZURE_INFERENCE_CHAT_MODEL`). স্যাম্পলিং নিয়ন্ত্রণের বদলে প্রম্পট ইঞ্জিনিয়ারিং ও রিজনিং নিয়ন্ত্রণ ব্যবহার করে রিজনিং মডেলের আচরণ পরিচালনা করুন।
- **ফাইন-টিউনিং (পাঠ ১৮)** রাখে `gpt-4.1-mini`: GPT-5 কেবল reinforcement fine-tuning সমর্থন করে (RFT), supervised fine-tuning নয় (SFT) যা সেখানে দেখানো হয়েছে।
- পাঠ ২০ (Mistral) এবং ২১ (Meta) রাখে `temperature`/`max_tokens` কারণ এগুলো Mistral-কে লক্ষ্য করে/Llama মডেল, যেগুলো এগুলো সমর্থন করে।

### Python-এর উদাহরণ চালানো

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript-এর উদাহরণ চালানো

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks চালানো

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### বিভিন্ন ধরনের পাঠ নিয়ে কাজ করা

- **""Learn" পাঠ**: README.md নথি ও ধারণার ওপর জোর দিন
- **""Build" পাঠ**: Python ও TypeScript-এ কার্যকর কোডের উদাহরণ অন্তর্ভুক্ত করুন
- প্রতিটি পাঠে তত্ত্ব, কোডের ব্যাখ্যা এবং ভিডিও কনটেন্টের লিংকসহ একটি README.md রয়েছে

## কোড স্টাইল নির্দেশিকা

### Python

- ব্যবহার করুন `python-dotenv` পরিবেশ ভেরিয়েবল ব্যবস্থাপনার জন্য
- ইমপোর্ট করুন `openai` API-তে কাজ করার লাইব্রেরি
- ব্যবহার করুন `pylint` লিন্টিংয়ের জন্য (কিছু উদাহরণে সরলতার জন্য `# pylint: disable=all` ব্যবহার করা হয়েছে)
- PEP 8 নামকরণের নিয়ম অনুসরণ করুন
- API পরিচয়পত্র সংরক্ষণ করুন `.env` ফাইলে, কখনো কোডে নয়

### TypeScript

- ব্যবহার করুন `dotenv` পরিবেশ ভেরিয়েবলের জন্য প্যাকেজ
- TypeScript কনফিগারেশন রাখুন `tsconfig.json` প্রতিটি অ্যাপের জন্য
- ব্যবহার করুন `openai` Azure OpenAI এবং Microsoft Foundry Models—উভয়ের জন্যই প্যাকেজ (ক্লায়েন্টকে নির্দেশ করুন `/openai/v1/` এন্ডপয়েন্টে). কল করুন `client.responses.create` এর মতো OpenAI মডেলের জন্য `gpt-5-mini`; ব্যবহার করুন `client.chat.completions.create` নন-OpenAI মডেলের জন্য (যেমন Llama, Mistral) এবং `temperature` ডেমোগুলোর জন্য
- ব্যবহার করুন `nodemon` স্বয়ংক্রিয় রিলোডসহ ডেভেলপমেন্টের জন্য
- চালানোর আগে বিল্ড করুন: `npm run build` তারপর `npm start`

### সাধারণ নিয়মাবলি

- কোডের উদাহরণ সহজ ও শিক্ষামূলক রাখুন
- মূল ধারণাগুলো ব্যাখ্যা করে এমন মন্তব্য যোগ করুন
- প্রতিটি পাঠের কোড স্বয়ংসম্পূর্ণ ও চালানোর উপযোগী হওয়া উচিত
- নামকরণে সামঞ্জস্য রাখুন: `aoai-` Azure OpenAI-এর জন্য প্রিফিক্স, `oai-` OpenAI API-এর জন্য `githubmodels-` Microsoft Foundry Models-এর জন্য (GitHub Models-এর সময় থেকে রাখা পুরোনো প্রিফিক্স)

## নথিপত্র লেখার নির্দেশিকা

### Markdown স্টাইল

- বর্ণনামূলক Markdown লিংক ব্যবহার করুন; লিংকের লেখা বর্গাকার বন্ধনীর মধ্যে এবং URL প্রথম বন্ধনীর মধ্যে রাখুন
- আপেক্ষিক লিংক অবশ্যই শুরু হবে `./` অথবা `../`
- Microsoft ডোমেইনের সব লিংকে অবশ্যই ট্র্যাকিং ID থাকতে হবে: `?WT.mc_id=academic-105485-koreyst`
- তৈরি করা `translations/` ডিরেক্টরির ভেতরের লিংকে ট্র্যাকিং ID দরকার নেই; তবে লক্ষ্য ফাইলগুলো অবশ্যই থাকতে হবে
- URL-এ কোনো দেশ-নির্দিষ্ট লোকেল ব্যবহার করবেন না (এড়িয়ে চলুন `/en-us/`)
- ছবি সংরক্ষণ করুন `./images` ডিরেক্টরিতে, বর্ণনামূলক নামসহ
- ফাইলের নামে ইংরেজি অক্ষর, সংখ্যা ও ড্যাশ ব্যবহার করুন

### অনুবাদ সমর্থন

- রিপোজিটরিতে স্বয়ংক্রিয় GitHub Actions-এর মাধ্যমে ৪০টিরও বেশি ভাষা সমর্থিত
- অনুবাদ সংরক্ষিত থাকে `translations/` ডিরেক্টরিতে
- আংশিক অনুবাদ জমা দেবেন না
- যন্ত্র-অনুবাদ গ্রহণ করা হয় না
- অনূদিত ছবি সংরক্ষিত থাকে `translated_images/` ডিরেক্টরিতে

## পরীক্ষা ও যাচাইকরণ

### জমা দেওয়ার আগে যাচাই

এই রিপোজিটরিতে যাচাইয়ের জন্য GitHub Actions ব্যবহার করা হয়। PR জমা দেওয়ার আগে:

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
   - Python-এর উদাহরণ পরীক্ষা করুন: venv সক্রিয় করে স্ক্রিপ্ট চালান
   - TypeScript-এর উদাহরণ পরীক্ষা করুন: `npm install`, `npm run build`, `npm start`
   - পরিবেশ ভেরিয়েবল সঠিকভাবে কনফিগার করা আছে কি না যাচাই করুন
   - কোডের উদাহরণে API কী কাজ করে কি না পরীক্ষা করুন

3. **কোডের উদাহরণ**:
   - সব কোড ত্রুটি ছাড়া চলে কি না নিশ্চিত করুন
   - প্রযোজ্য ক্ষেত্রে Azure OpenAI এবং OpenAI API—দুটো দিয়েই পরীক্ষা করুন
   - সমর্থিত ক্ষেত্রে উদাহরণগুলো Microsoft Foundry Models-এর সঙ্গে কাজ করে কি না যাচাই করুন

### স্বয়ংক্রিয় পরীক্ষা

রিপোজিটরির মূল ডিরেক্টরি থেকে শেয়ার করা ইউটিলিটি পরীক্ষা এবং বৈজ্ঞানিক নমুনার রিগ্রেশন যাচাই চালান:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

বৈজ্ঞানিক যাচাইয়ে বাস্তব সংখ্যাতাত্ত্বিক লাইব্রেরি ও কৃত্রিম
প্রোভাইডার প্রতিক্রিয়া ব্যবহার করে নোটবুকের কোড চালানো হয়। এগুলো লাইভ মডেলের উপলভ্যতা, পরিচয়পত্র বা
সার্ভিসের আচরণ যাচাই করে না। লাইভ-প্রোভাইডার পরীক্ষা আলাদা রাখুন এবং কখনো সেগুলোর গোপন তথ্য কমিট করবেন না।

## Pull Request নির্দেশিকা

### জমা দেওয়ার আগে

1. প্রযোজ্য ক্ষেত্রে Python ও TypeScript—দুটোতেই কোড পরিবর্তন পরীক্ষা করুন
2. Markdown যাচাই চালান (PR-এ স্বয়ংক্রিয়ভাবে শুরু হয়)
3. সব Microsoft URL-এ ট্র্যাকিং ID আছে কি না নিশ্চিত করুন
4. আপেক্ষিক লিংকগুলো বৈধ কি না পরীক্ষা করুন
5. ছবির রেফারেন্স সঠিকভাবে দেওয়া হয়েছে কি না যাচাই করুন

### PR শিরোনামের বিন্যাস

- বর্ণনামূলক শিরোনাম ব্যবহার করুন: `[Lesson 06] Fix Python example typo` অথবা `Update README for lesson 08`
- প্রযোজ্য ক্ষেত্রে ইস্যু নম্বর উল্লেখ করুন: `Fixes #123`

### PR-এর বিবরণ

- কী পরিবর্তন করা হয়েছে এবং কেন, তা ব্যাখ্যা করুন
- সংশ্লিষ্ট ইস্যুর লিংক দিন
- কোড পরিবর্তনের ক্ষেত্রে কোন উদাহরণগুলো পরীক্ষা করা হয়েছে তা উল্লেখ করুন
- অনুবাদ PR-এর ক্ষেত্রে সম্পূর্ণ অনুবাদের সব ফাইল অন্তর্ভুক্ত করুন

### অবদান রাখার শর্তাবলি

- Microsoft CLA-তে স্বাক্ষর করুন (প্রথম PR জমা দেওয়ার সময় স্বয়ংক্রিয়ভাবে)
- পরিবর্তন করার আগে নিজের অ্যাকাউন্টে রিপোজিটরিটি ফর্ক করুন
- প্রতি যৌক্তিক পরিবর্তনের জন্য একটি PR (সম্পর্কহীন সংশোধন একসঙ্গে মেশাবেন না)
- সম্ভব হলে PR-গুলোকে সীমিত পরিসরের ও ছোট রাখুন

## সাধারণ কর্মপ্রবাহ

### নতুন কোডের উদাহরণ যোগ করা

1. উপযুক্ত পাঠের ডিরেক্টরিতে যান
2. উদাহরণ তৈরি করুন `python/` অথবা `typescript/` সাবডিরেক্টরিতে
3. নামকরণের নিয়ম অনুসরণ করুন: `{provider}-{example-name}.{py|ts|js}`
4. প্রকৃত API পরিচয়পত্র দিয়ে পরীক্ষা করুন
5. পাঠের README-তে নতুন পরিবেশ ভেরিয়েবলের নথি যোগ করুন

### নথিপত্র হালনাগাদ করা

1. পাঠের ডিরেক্টরির README.md সম্পাদনা করুন
2. Markdown নির্দেশিকা অনুসরণ করুন (ট্র্যাকিং ID, আপেক্ষিক লিংক)
3. অনুবাদ হালনাগাদ GitHub Actions-এর মাধ্যমে করা হয় (নিজে সম্পাদনা করবেন না)
4. সব লিংক বৈধ কি না পরীক্ষা করুন

### Dev Containers নিয়ে কাজ করা

1. রিপোজিটরিতে রয়েছে `.devcontainer/devcontainer.json`
2. Post-create স্ক্রিপ্ট স্বয়ংক্রিয়ভাবে Python নির্ভরতা ইনস্টল করে
3. Python ও Jupyter-এর এক্সটেনশন আগে থেকেই কনফিগার করা আছে
4. পরিবেশটি ভিত্তি করে তৈরি `mcr.microsoft.com/devcontainers/universal:2.13`, Python ফিচারে Python 3.14.11 নির্বাচিত

## ডিপ্লয়মেন্ট ও প্রকাশনা

এটি একটি শিক্ষামূলক রিপোজিটরি—এখানে কোনো ডিপ্লয়মেন্ট প্রক্রিয়া নেই। পাঠ্যক্রমটি ব্যবহার করা হয়:

1. **GitHub রিপোজিটরি**: কোড ও নথিতে সরাসরি প্রবেশাধিকার
2. **GitHub Codespaces**: আগে থেকে কনফিগার করা সেটআপসহ তাৎক্ষণিক ডেভেলপমেন্ট পরিবেশ
3. **Microsoft Learn**: কনটেন্টটি আনুষ্ঠানিক শিক্ষামূলক প্ল্যাটফর্মে পুনঃপ্রকাশিত হতে পারে
4. **docsify**: Markdown থেকে তৈরি নথির ওয়েবসাইট (দেখুন `docsifytopdf.js` এবং `package.json`)

### নথির ওয়েবসাইট তৈরি করা

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## সমস্যা সমাধান

### সাধারণ সমস্যা

**Python ইমপোর্ট ত্রুটি**:
- ভার্চুয়াল পরিবেশ সক্রিয় আছে কি না নিশ্চিত করুন
- চালান `pip install -r requirements.txt`
- Python সংস্করণ 3.12 বা তার পরের কি না পরীক্ষা করুন (3.14.11 প্রস্তাবিত)

**TypeScript বিল্ড ত্রুটি**:
- চালান `npm install` নির্দিষ্ট অ্যাপ ডিরেক্টরিতে
- Node.js সংস্করণ সামঞ্জস্যপূর্ণ কি না পরীক্ষা করুন
- মুছে ফেলুন `node_modules` এবং প্রয়োজনে আবার ইনস্টল করুন

**API প্রমাণীকরণ ত্রুটি**:
- যাচাই করুন `.env` ফাইলটি আছে এবং এতে সঠিক মান রয়েছে কি না
- API কী বৈধ এবং মেয়াদোত্তীর্ণ নয় কি না পরীক্ষা করুন
- আপনার অঞ্চলের জন্য এন্ডপয়েন্ট URL সঠিক কি না নিশ্চিত করুন

**পরিবেশ ভেরিয়েবল অনুপস্থিত**:
- কপি করুন `.env.copy` এতে `.env`
- আপনি যে পাঠ নিয়ে কাজ করছেন, তার সব আবশ্যক মান পূরণ করুন
- হালনাগাদের পর অ্যাপ্লিকেশন পুনরায় চালু করুন `.env`

## অতিরিক্ত রিসোর্স

- [কোর্স সেটআপ নির্দেশিকা](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [অবদান রাখার নির্দেশিকা](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [আচরণবিধি](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [নিরাপত্তা নীতি](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [উন্নত কোড নমুনার সংগ্রহ](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## প্রকল্প-নির্দিষ্ট নোট

- এটি একটি **শিক্ষামূলক রিপোজিটরি** যার লক্ষ্য শেখা, উৎপাদন-পর্যায়ের কোড তৈরি নয়
- উদাহরণগুলো ইচ্ছাকৃতভাবে সহজ এবং ধারণা শেখানোর ওপর কেন্দ্রীভূত
- কোডের মান ও শিক্ষামূলক স্বচ্ছতার মধ্যে ভারসাম্য রাখা হয়েছে
- প্রতিটি পাঠ স্বয়ংসম্পূর্ণ এবং আলাদাভাবে সম্পন্ন করা যায়
- রিপোজিটরিতে একাধিক API প্রোভাইডার সমর্থিত: Azure OpenAI, OpenAI, Microsoft Foundry Models এবং Foundry Local ও Ollama-এর মতো অফলাইন প্রোভাইডার
- স্বয়ংক্রিয় অনুবাদ কর্মপ্রবাহের মাধ্যমে বিষয়বস্তু বহুভাষিক
- প্রশ্ন ও সহায়তার জন্য Discord-এ সক্রিয় কমিউনিটি

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->