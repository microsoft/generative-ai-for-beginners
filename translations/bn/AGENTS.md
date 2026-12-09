# AGENTS.md

## প্রকল্পের সংক্ষিপ্ত বিবরণ

এই রিপোজিটরিতে জেনারেটিভ AI-এর মৌলিক বিষয় ও অ্যাপ্লিকেশন ডেভেলপমেন্ট শেখানোর ২১টি পাঠের একটি পূর্ণাঙ্গ পাঠ্যক্রম রয়েছে। কোর্সটি নতুনদের জন্য তৈরি এবং প্রাথমিক ধারণা থেকে শুরু করে প্রোডাকশন-প্রস্তুত অ্যাপ্লিকেশন তৈরি পর্যন্ত সবকিছু শেখায়।

**প্রধান প্রযুক্তি:**
- লাইব্রেরিসহ Python 3.9+: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js ও লাইব্রেরিসহ JavaScript: `openai` (Azure OpenAI এবং Microsoft Foundry Models—উভয়ই `/openai/v1/` এন্ডপয়েন্টের মাধ্যমে)
- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 2026-08-26 তারিখে বন্ধ করে দেওয়া হয়েছে; এটি ব্যবহার করবেন না—এর পরিবর্তে Foundry `openai` SDK ব্যবহার করুন `/openai/v1/` এন্ডপয়েন্টে
- Azure OpenAI Service, OpenAI API এবং Microsoft Foundry Models (GitHub Models 2026 সালের জুলাইয়ের শেষে বন্ধ করে দেওয়া হয়েছে)
- ইন্টারেক্টিভ শেখার জন্য Jupyter Notebooks
- একইরকম ডেভেলপমেন্ট পরিবেশের জন্য Dev Containers

**রিপোজিটরির কাঠামো:**
- ২১টি নম্বরযুক্ত পাঠের ডিরেক্টরি (00-21) যেগুলোতে README, কোডের উদাহরণ এবং অ্যাসাইনমেন্ট রয়েছে
- একাধিক ইমপ্লিমেন্টেশন: Python, TypeScript এবং কখনো কখনো .NET-এর উদাহরণ
- ৪০টিরও বেশি ভাষার সংস্করণসহ অনুবাদ ডিরেক্টরি
- মধ্যবর্তী কনফিগারেশন `.env` ফাইলের মাধ্যমে (ব্যবহার করুন `.env.copy` টেমপ্লেট হিসেবে)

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

1. GitHub Codespaces-এ বা Dev Containers এক্সটেনশনসহ VS Code-এ রিপোজিটরিটি খুলুন
2. Dev Container স্বয়ংক্রিয়ভাবে:
   - এখান থেকে Python নির্ভরশীলতাগুলো ইনস্টল করবে `requirements.txt`
   - post-create স্ক্রিপ্ট চালাবে (`.devcontainer/post-create.sh`)
   - Jupyter kernel সেটআপ করবে

## ডেভেলপমেন্ট কর্মপ্রবাহ

### পরিবেশ ভেরিয়েবল

API অ্যাক্সেসের প্রয়োজন এমন সব পাঠে সংজ্ঞায়িত পরিবেশ ভেরিয়েবল ব্যবহার করা হয় `.env`:

- `OPENAI_API_KEY` - OpenAI API-এর জন্য
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry-তে Azure OpenAI-এর জন্য (Azure OpenAI Service এখন Microsoft Foundry-এর অংশ: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI এন্ডপয়েন্ট URL (Foundry রিসোর্স এন্ডপয়েন্ট)
- `AZURE_OPENAI_DEPLOYMENT` - Chat completion মডেল ডিপ্লয়মেন্টের নাম (কোর্সের ডিফল্ট: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embeddings মডেল ডিপ্লয়মেন্টের নাম (কোর্সের ডিফল্ট: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API সংস্করণ (ডিফল্ট: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face মডেলগুলোর জন্য
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry রিসোর্সের বেস URL (যেমন `https://<resource-name>.services.ai.azure.com`, কোনো `/models` সাফিক্স ছাড়া) মাল্টি-প্রোভাইডার মডেল ক্যাটালগের জন্য; নমুনাগুলো যোগ করে `/openai/v1/` এবং ব্যবহার করে `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API কী (বন্ধ হয়ে যাওয়া এটি প্রতিস্থাপন করে `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - নন-রিজনিং মডেল (যেমন `Llama-3.3-70B-Instruct`) যা ব্যবহার করা হয় `temperature` নমুনাগুলোতে, কারণ রিজনিং মডেলগুলো স্যাম্পলিং কন্ট্রোল সমর্থন করে না

### মডেল ব্যবহারের নিয়ম (গুরুত্বপূর্ণ)

- **ডিফল্ট চ্যাট মডেল হলো `gpt-5-mini`** - বর্তমান, অবচিত নয় এমন একটি **রিজনিং** মডেল। ২০২৬ সাল অনুযায়ী, তাপমাত্রা-নিয়ন্ত্রণ সমর্থনকারী পুরোনো "mini" মডেলগুলো (`gpt-4o-mini`, `gpt-4.1-mini`) হচ্ছে *অবচিত*, তাই পাঠ্যক্রমে GPT-5 পরিবারকে মান হিসেবে ধরা হয়েছে।
- **রিজনিং মডেলগুলো প্রত্যাখ্যান করে `temperature` এবং `top_p`**, এবং ব্যবহার করে `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) এর পরিবর্তে `max_tokens`নমুনাগুলোতে **কখনোই** যোগ করবেন না `temperature`/`top_p`/`max_tokens` যে নমুনাগুলো ব্যবহার করে `gpt-5-mini`.
- **দেখানোর জন্য `temperature`**, নমুনাগুলোতে ব্যবহার করা হয়েছে **Llama** মডেল (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models এন্ডপয়েন্টের মাধ্যমে (`AZURE_INFERENCE_CHAT_MODEL`)স্যাম্পলিং নিয়ন্ত্রণের পরিবর্তে prompt engineering ও reasoning controls দিয়ে রিজনিং মডেলের আচরণ পরিচালনা করুন।
- **ফাইন-টিউনিং (পাঠ ১৮)** রাখে `gpt-4.1-mini`: GPT-5 কেবল reinforcement fine-tuning সমর্থন করে (RFT)না যে supervised fine-tuning (SFT) সেখানে দেখানো হয়েছে।
- পাঠ ২০ (Mistral) এবং ২১ (Meta) রাখে `temperature`/`max_tokens` কারণ এগুলো লক্ষ্য করে Mistral/Llama মডেল, যেগুলো এটি সমর্থন করে।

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

### Jupyter Notebooks চালানো

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### বিভিন্ন ধরনের পাঠ নিয়ে কাজ করা

- **"Learn" পাঠ**: README.md ডকুমেন্টেশন ও ধারণার ওপর গুরুত্ব দেয়
- **"Build" পাঠ**: Python ও TypeScript-এ কার্যকর কোডের উদাহরণ অন্তর্ভুক্ত করে
- প্রতিটি পাঠে তত্ত্ব, কোডের ব্যাখ্যা এবং ভিডিও কনটেন্টের লিংকসহ একটি README.md থাকে

## কোড স্টাইল নির্দেশিকা

### Python

- ব্যবহার করুন `python-dotenv` পরিবেশ ভেরিয়েবল পরিচালনার জন্য
- ইমপোর্ট করুন `openai` API-এর সঙ্গে যোগাযোগের জন্য লাইব্রেরি
- ব্যবহার করুন `pylint` লিন্টিংয়ের জন্য (কিছু উদাহরণে সহজতার জন্য `# pylint: disable=all` অন্তর্ভুক্ত করা হয়েছে)
- PEP 8 নামকরণের রীতি অনুসরণ করুন
- API ক্রেডেনশিয়াল রাখুন `.env` ফাইলে, কখনো কোডে নয়

### TypeScript

- ব্যবহার করুন `dotenv` পরিবেশ ভেরিয়েবলের জন্য package
- প্রতিটি অ্যাপের জন্য `tsconfig.json` ফাইলে TypeScript কনফিগারেশন
- ব্যবহার করুন `openai` Azure OpenAI এবং Microsoft Foundry Models—উভয়ের জন্য package (ক্লায়েন্টকে নির্দেশ করুন `/openai/v1/` এন্ডপয়েন্টে)কল করুন `client.responses.create` এর মতো OpenAI মডেলের জন্য `gpt-5-mini`; ব্যবহার করুন `client.chat.completions.create` নন-OpenAI মডেলের জন্য (যেমন Llama, Mistral) এবং `temperature` ডেমোগুলোর জন্য
- ব্যবহার করুন `nodemon` স্বয়ংক্রিয় রিলোডসহ ডেভেলপমেন্টের জন্য
- চালানোর আগে বিল্ড করুন: `npm run build` তারপর `npm start`

### সাধারণ নিয়মাবলি

- কোডের উদাহরণ সহজ ও শিক্ষামূলক রাখুন
- মূল ধারণাগুলো ব্যাখ্যা করে এমন মন্তব্য অন্তর্ভুক্ত করুন
- প্রতিটি পাঠের কোড স্বয়ংসম্পূর্ণ ও চালানোর উপযোগী হওয়া উচিত
- একই নামকরণের রীতি অনুসরণ করুন: `aoai-` Azure OpenAI-এর জন্য প্রিফিক্স, `oai-` OpenAI API-এর জন্য `githubmodels-` Microsoft Foundry Models-এর জন্য (GitHub Models-এর সময় থেকে রাখা পুরোনো প্রিফিক্স)

## ডকুমেন্টেশন নির্দেশিকা

### Markdown স্টাইল

- সব URL অবশ্যই মোড়ানো থাকবে `[text](../../url)` ফরম্যাটে, অতিরিক্ত স্পেস ছাড়া
- আপেক্ষিক লিংক শুরু হতে হবে `./` অথবা `../`
- Microsoft ডোমেইনের সব লিংকে অবশ্যই ট্র্যাকিং ID থাকতে হবে: `?WT.mc_id=academic-105485-koreyst`
- URL-এ কোনো দেশ-নির্দিষ্ট লোকেল ব্যবহার করবেন না (এড়িয়ে চলুন `/en-us/`)
- ছবিগুলো সংরক্ষিত থাকে `./images` বর্ণনামূলক নামসহ ফোল্ডারে
- ফাইলের নামে ইংরেজি অক্ষর, সংখ্যা ও হাইফেন ব্যবহার করুন

### অনুবাদে সহায়তা

- স্বয়ংক্রিয় GitHub Actions-এর মাধ্যমে রিপোজিটরিটি ৪০টিরও বেশি ভাষা সমর্থন করে
- অনুবাদ সংরক্ষিত থাকে `translations/` ডিরেক্টরিতে
- আংশিক অনুবাদ জমা দেবেন না
- যন্ত্র-অনুবাদ গ্রহণ করা হয় না
- অনূদিত ছবি সংরক্ষিত থাকে `translated_images/` ডিরেক্টরিতে

## পরীক্ষা ও যাচাই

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
   - Python উদাহরণ পরীক্ষা করুন: venv সক্রিয় করে স্ক্রিপ্ট চালান
   - TypeScript উদাহরণ পরীক্ষা করুন: `npm install`, `npm run build`, `npm start`
   - পরিবেশ ভেরিয়েবল সঠিকভাবে কনফিগার করা আছে কি না যাচাই করুন
   - কোডের উদাহরণগুলোর সঙ্গে API কী কাজ করে কি না পরীক্ষা করুন

3. **কোডের উদাহরণ**:
   - সব কোড ত্রুটি ছাড়া চলে কি না নিশ্চিত করুন
   - প্রযোজ্য ক্ষেত্রে Azure OpenAI ও OpenAI API—উভয় দিয়ে পরীক্ষা করুন
   - সমর্থিত ক্ষেত্রে Microsoft Foundry Models-এর সঙ্গে উদাহরণগুলো কাজ করে কি না যাচাই করুন

### স্বয়ংক্রিয় পরীক্ষা নেই

এটি টিউটোরিয়াল ও উদাহরণকেন্দ্রিক একটি শিক্ষামূলক রিপোজিটরি। চালানোর জন্য কোনো ইউনিট টেস্ট বা ইন্টিগ্রেশন টেস্ট নেই। যাচাই মূলত করা হয়:
- কোডের উদাহরণ ম্যানুয়ালি পরীক্ষা করে
- Markdown যাচাইয়ের জন্য GitHub Actions দিয়ে
- শিক্ষামূলক কনটেন্ট কমিউনিটির মাধ্যমে পর্যালোচনা করে

## Pull Request নির্দেশিকা

### জমা দেওয়ার আগে

1. প্রযোজ্য ক্ষেত্রে Python ও TypeScript—উভয় ভাষায় কোডের পরিবর্তন পরীক্ষা করুন
2. Markdown যাচাই চালান (PR-এ স্বয়ংক্রিয়ভাবে শুরু হয়)
3. সব Microsoft URL-এ ট্র্যাকিং ID আছে কি না নিশ্চিত করুন
4. আপেক্ষিক লিংকগুলো সঠিক কি না পরীক্ষা করুন
5. ছবিগুলো সঠিকভাবে উল্লেখ করা হয়েছে কি না যাচাই করুন

### PR শিরোনামের ফরম্যাট

- বর্ণনামূলক শিরোনাম ব্যবহার করুন: `[Lesson 06] Fix Python example typo` অথবা `Update README for lesson 08`
- প্রযোজ্য ক্ষেত্রে ইস্যু নম্বর উল্লেখ করুন: `Fixes #123`

### PR-এর বিবরণ

- কী পরিবর্তন করা হয়েছে এবং কেন, তা ব্যাখ্যা করুন
- সংশ্লিষ্ট ইস্যুর লিংক দিন
- কোডের পরিবর্তনের ক্ষেত্রে, কোন উদাহরণগুলো পরীক্ষা করা হয়েছে তা উল্লেখ করুন
- অনুবাদের PR-এর ক্ষেত্রে, সম্পূর্ণ অনুবাদের সব ফাইল অন্তর্ভুক্ত করুন

### অবদান রাখার শর্তাবলি

- Microsoft CLA-তে স্বাক্ষর করুন (প্রথম PR-এ স্বয়ংক্রিয়ভাবে সম্পন্ন হয়)
- পরিবর্তন করার আগে নিজের অ্যাকাউন্টে রিপোজিটরিটি fork করুন
- প্রতিটি যৌক্তিক পরিবর্তনের জন্য একটি PR (সম্পর্কহীন সংশোধন একসঙ্গে করবেন না)
- সম্ভব হলে PR-কে নির্দিষ্ট বিষয়ে সীমাবদ্ধ ও ছোট রাখুন

## সাধারণ কর্মপ্রবাহ

### নতুন কোডের উদাহরণ যোগ করা

1. উপযুক্ত পাঠের ডিরেক্টরিতে যান
2. এখানে উদাহরণ তৈরি করুন `python/` অথবা `typescript/` সাবডিরেক্টরিতে
3. নামকরণের রীতি অনুসরণ করুন: `{provider}-{example-name}.{py|ts|js}`
4. আসল API ক্রেডেনশিয়াল দিয়ে পরীক্ষা করুন
5. পাঠের README-তে নতুন পরিবেশ ভেরিয়েবলের বিবরণ দিন

### ডকুমেন্টেশন হালনাগাদ করা

1. পাঠের ডিরেক্টরিতে README.md সম্পাদনা করুন
2. Markdown নির্দেশিকা অনুসরণ করুন (ট্র্যাকিং ID, আপেক্ষিক লিংক)
3. অনুবাদ হালনাগাদ GitHub Actions-এর মাধ্যমে পরিচালিত হয় (নিজে সম্পাদনা করবেন না)
4. সব লিংক সঠিক কি না পরীক্ষা করুন

### Dev Containers নিয়ে কাজ করা

1. রিপোজিটরিতে রয়েছে `.devcontainer/devcontainer.json`
2. post-create স্ক্রিপ্ট স্বয়ংক্রিয়ভাবে Python নির্ভরশীলতা ইনস্টল করে
3. Python ও Jupyter-এর এক্সটেনশন আগে থেকেই কনফিগার করা আছে
4. পরিবেশটি ভিত্তি করে তৈরি `mcr.microsoft.com/devcontainers/universal:2.11.2`

## ডিপ্লয়মেন্ট ও প্রকাশনা

এটি একটি শেখার রিপোজিটরি—এখানে ডিপ্লয়মেন্ট প্রক্রিয়া নেই। পাঠ্যক্রমটি ব্যবহার করা হয়:

1. **GitHub রিপোজিটরি**: কোড ও ডকুমেন্টেশনে সরাসরি প্রবেশাধিকার
2. **GitHub Codespaces**: আগে থেকে কনফিগার করা সেটআপসহ তাৎক্ষণিক ডেভেলপমেন্ট পরিবেশ
3. **Microsoft Learn**: কনটেন্টটি আনুষ্ঠানিক শেখার প্ল্যাটফর্মে পুনঃপ্রকাশিত হতে পারে
4. **docsify**: Markdown থেকে তৈরি ডকুমেন্টেশন সাইট (দেখুন `docsifytopdf.js` এবং `package.json`)

### ডকুমেন্টেশন সাইট তৈরি করা

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## সমস্যা সমাধান

### সাধারণ সমস্যা

**Python ইমপোর্ট ত্রুটি**:
- ভার্চুয়াল পরিবেশ সক্রিয় আছে কি না নিশ্চিত করুন
- চালান `pip install -r requirements.txt`
- Python সংস্করণ 3.9 বা তার বেশি কি না পরীক্ষা করুন

**TypeScript বিল্ড ত্রুটি**:
- চালান `npm install` নির্দিষ্ট অ্যাপ ডিরেক্টরিতে
- Node.js সংস্করণটি সামঞ্জস্যপূর্ণ কি না পরীক্ষা করুন
- মুছে ফেলুন `node_modules` এবং প্রয়োজন হলে পুনরায় ইনস্টল করুন

**API প্রমাণীকরণ ত্রুটি**:
- যাচাই করুন `.env` ফাইলটি আছে এবং সঠিক মান রয়েছে
- API কী বৈধ ও মেয়াদোত্তীর্ণ নয় কি না পরীক্ষা করুন
- আপনার অঞ্চলের জন্য এন্ডপয়েন্ট URL সঠিক কি না নিশ্চিত করুন

**পরিবেশ ভেরিয়েবল অনুপস্থিত**:
- কপি করুন `.env.copy` এখানে `.env`
- আপনি যে পাঠ নিয়ে কাজ করছেন তার সব প্রয়োজনীয় মান পূরণ করুন
- হালনাগাদের পর আপনার অ্যাপ্লিকেশন পুনরায় চালু করুন `.env`

## অতিরিক্ত রিসোর্স

- [কোর্স সেটআপ নির্দেশিকা](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [অবদান রাখার নির্দেশিকা](./CONTRIBUTING.md)
- [আচরণবিধি](./CODE_OF_CONDUCT.md)
- [নিরাপত্তা নীতি](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [উন্নত কোডের উদাহরণের সংগ্রহ](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## প্রকল্প-নির্দিষ্ট নোট

- এটি একটি **শিক্ষামূলক রিপোজিটরি** যার লক্ষ্য শেখা, প্রোডাকশন কোড নয়
- ধারণা শেখানোর দিকে মনোযোগ দিয়ে উদাহরণগুলো ইচ্ছাকৃতভাবে সহজ রাখা হয়েছে
- কোডের মান ও শিক্ষামূলক স্পষ্টতার মধ্যে ভারসাম্য রাখা হয়েছে
- প্রতিটি পাঠ স্বয়ংসম্পূর্ণ এবং আলাদাভাবে সম্পন্ন করা যায়
- রিপোজিটরিটি একাধিক API প্রোভাইডার সমর্থন করে: Azure OpenAI, OpenAI, Microsoft Foundry Models এবং Foundry Local ও Ollama-এর মতো অফলাইন প্রোভাইডার
- স্বয়ংক্রিয় অনুবাদ কর্মপ্রবাহের মাধ্যমে কনটেন্ট একাধিক ভাষায় উপলভ্য
- প্রশ্ন ও সহায়তার জন্য Discord-এ সক্রিয় কমিউনিটি

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->