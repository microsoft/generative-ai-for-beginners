# স্থানীয় সেটআপ 🖥️

**আপনি যদি নিজের ল্যাপটপে সবকিছু চালাতে চান, তাহলে এই নির্দেশিকা অনুসরণ করুন.**   
আপনার সামনে দুটি পথ আছে: **(A) নেটিভ Python + ভার্চুয়াল এনভায়রনমেন্ট** অথবা **(B) Docker-সহ VS Code Dev Container**.  
যেটি আপনার কাছে সহজ মনে হয়, সেটিই বেছে নিন—দুটিই একই পাঠের দিকে নিয়ে যায়।

**স্থানীয় কোড এবং স্থানীয় ইনফারেন্স এক জিনিস নয়.** নিচের বিকল্পগুলো কোর্সের
টুলগুলো আপনার মেশিনে ইনস্টল করে; ক্লাউডের উদাহরণগুলোর জন্য এখনও সংশ্লিষ্ট প্রদানকারীর পরিষেবা প্রয়োজন। ডিভাইসেই
ইনফারেন্স চালাতে নেটিভ পরিবেশ এবং [Foundry Local ডায়াগনস্টিক](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces আপনার ল্যাপটপের loopback ঠিকানায় পৌঁছাতে পারে না, আর কন্টেইনারের
`localhost` ঠিকানাটি হোস্ট মেশিনের নয়, ওই কন্টেইনারের।

## ১. পূর্বশর্ত

| টুল               | সংস্করণ / নোট                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) প্রস্তাবিত; সর্বনিম্ন Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) ৬–৯ ও ১১ নম্বর পাঠের TypeScript নমুনার জন্য |
| **Git**            | সর্বশেষ (Xcode-এর সঙ্গে আসে / Windows-এর জন্য Git / Linux প্যাকেজ ম্যানেজার)                   |
| **VS Code**        | ঐচ্ছিক, তবে সুপারিশ করা হয় <https://code.visualstudio.com>                             |
| **Docker Desktop** | *শুধু* বিকল্প B-এর জন্য। বিনামূল্যে ইনস্টল করুন: <https://docs.docker.com/desktop/>                |

> 💡 **পরামর্শ** – টার্মিনালে টুলগুলো যাচাই করুন:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript নমুনাগুলোর জন্য, নির্ভরতাগুলো ইনস্টল করার আগে `node --version` যাচাই করুন। প্রতিটি নমুনার ডিরেক্টরিতে চালান `npm ci`, `npm run build`, এবং `npm start`। অন্তর্ভুক্ত TypeScript 5 কম্পাইলারটিই রাখুন: নমুনাগুলোতে `ts-node`ব্যবহার করা হয়, যার জন্য এমন কম্পাইলার API দরকার যা TypeScript 7 দেয় না।

Python 3.14-এ Python প্রকল্প থেকে বাগ ও নিরাপত্তা সংশোধন পাওয়া যায়। Python
3.12 এবং 3.13-এ নিরাপত্তা সংশোধন সমর্থিত থাকলেও, নতুন পরিবেশ তৈরির জন্য এগুলো
প্রস্তাবিত সূচনা সংস্করণ নয়। নতুন ইন্টারপ্রেটার বেছে নেওয়ার সময় [Python সংস্করণের অবস্থা](https://devguide.python.org/versions/)
দেখুন।

নতুনতর Python সংস্করণে সব পাঠের প্যাকেজ পাওয়া যাবে ধরে না নিয়ে, প্রস্তাবিত সংস্করণ দিয়ে শুরু করুন।
বিশেষ করে, ২০ নম্বর পাঠে ব্যবহৃত FAISS লাইব্রেরির জন্য আপনার Python সংস্করণ
ও অপারেটিং সিস্টেমের উপযোগী বিল্ড দরকার।

## ২. বিকল্প A – নেটিভ Python (সবচেয়ে দ্রুত)

### ধাপ ১: এই রিপো ক্লোন করুন

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ধাপ ২: ভার্চুয়াল এনভায়রনমেন্ট তৈরি ও সক্রিয় করুন

প্রথমে চালান `python --version` আপনার টার্মিনাল কোন ইন্টারপ্রেটার ব্যবহার করছে তা যাচাই করতে।
আপনি যদি বিদ্যমান পরিবেশ আপগ্রেড করেন, তাহলে পুরোনো পরিবেশটি কপি না করে
নতুন Python ইনস্টলেশন দিয়ে একটি নতুন পরিবেশ তৈরি করুন। ভার্চুয়াল এনভায়রনমেন্ট
এই কোর্সের প্যাকেজগুলোকে অন্য প্রকল্প থেকে আলাদা রাখে।

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ প্রম্পটটি এখন শুরু হওয়ার কথা (.venv)দিয়ে—এর অর্থ, আপনি এনভায়রনমেন্টের ভেতরে আছেন।

### ধাপ ৩: নির্ভরতাগুলো ইনস্টল করুন

```bash
python -m pip install -r requirements.txt
python -m pip check
```

কোনো পাঠের নিজস্ব `requirements.txt`থাকলে, সেই পাঠের জন্য আলাদা ভার্চুয়াল এনভায়রনমেন্ট
তৈরি করুন এবং তার বদলে ওই ফাইলটি ইনস্টল করুন। এতে ওই পাঠের SDK সংস্করণগুলো একসঙ্গে থাকে;
যেমন, ১৭ নম্বর পাঠে আলাদাভাবে নির্দিষ্ট করা Agent Framework স্ট্যাক ব্যবহার করা হয়।

API কী-সংক্রান্ত [৩ নম্বর বিভাগে যান](#3-add-your-api-keys)

## ২. বিকল্প B – VS Code Dev Container (Docker)

আমরা এই রিপো ও কোর্স সেটআপ করেছি একটি [ডেভেলপমেন্ট কন্টেইনারে](https://containers.dev?WT.mc_id=academic-105485-koreyst) যাতে Universal ইমেজের .NET, Node.js এবং Java টুলগুলো থাকে এবং Python 3.14.11 নির্বাচন করা হয়। কনফিগারেশনটি রয়েছে `.devcontainer/devcontainer.json`-এ। নোটবুক খুললে **Python (GenAI কোর্স)** কার্নেলটি নির্বাচন করুন।

>**এটি কেন বেছে নেবেন?**
>Codespaces-এর সঙ্গে অভিন্ন পরিবেশ; নির্ভরতায় কোনো অমিল নেই।

### ধাপ ০: অতিরিক্ত উপকরণ ইনস্টল করুন

Docker Desktop—নিশ্চিত করুন যে ```docker --version``` কাজ করছে।
VS Code Remote – Containers এক্সটেনশন (ID: ms-vscode-remote.remote-containers).

### ধাপ ১: VS Code-এ রিপো খুলুন

File ▸ Open Folder… → generative-ai-for-beginners

VS Code .devcontainer শনাক্ত করে/ এবং একটি প্রম্পট দেখায়।

### ধাপ ২: কন্টেইনারে আবার খুলুন

“Reopen in Container” ক্লিক করুন। Python ও কোর্সের প্যাকেজ ইনস্টল হওয়ার সময় প্রথম বিল্ডে কয়েক মিনিট লাগতে পারে।
টার্মিনাল প্রম্পট দেখা গেলে, আপনি কন্টেইনারের ভেতরে আছেন।

## ২. বিকল্প C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ইনস্টল করার জন্য একটি হালকা ইনস্টলার [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)এবং Python-এর পাশাপাশি কয়েকটি প্যাকেজও ইনস্টল করে।
Conda নিজেই একটি প্যাকেজ ম্যানেজার, যা বিভিন্ন Python [**ভার্চুয়াল এনভায়রনমেন্ট**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) এবং প্যাকেজের মধ্যে সেটআপ ও পরিবর্তন সহজ করে। এর মাধ্যমে এমন প্যাকেজ ইনস্টল করাও সুবিধাজনক, যেগুলো `pip`.

### ধাপ ০: Miniconda ইনস্টল করুন

সেটআপ করতে [MiniConda ইনস্টলেশন নির্দেশিকা](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) অনুসরণ করুন।

```bash
conda --version
```

### ধাপ ১: একটি ভার্চুয়াল এনভায়রনমেন্ট তৈরি করুন

প্রদত্ত `.devcontainer/environment.yml` ফাইলটি রিপোর মূল ডিরেক্টরি থেকে ব্যবহার করুন।

### ধাপ ২: আপনার এনভায়রনমেন্ট ফাইলটি পূরণ করুন

ফাইলটি Conda-র `defaults`
চ্যানেলে উপলভ্য সর্বশেষ Python 3.14 প্যাচ সংস্করণ নির্বাচন করে। Conda প্যাকেজ Python.org-এর রিলিজের পরে আসতে পারে; অবিলম্বে Python 3.14.11 ইন্টারপ্রেটারটি প্রয়োজন হলে বিকল্প A ব্যবহার করুন।
চ্যানেলে উপলভ্য সর্বশেষ Python 3.14 প্যাচ সংস্করণ নির্বাচন করে। Conda প্যাকেজ Python.org-এর রিলিজের পরে আসতে পারে; অবিলম্বে Python 3.14.11 ইন্টারপ্রেটারটি প্রয়োজন হলে বিকল্প A ব্যবহার করুন।

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### ধাপ ৩: আপনার Conda এনভায়রনমেন্ট তৈরি করুন

নিচের কমান্ডগুলো আপনার কমান্ড লাইন/টার্মিনালে

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

কোনো সমস্যায় পড়লে [Conda এনভায়রনমেন্ট নির্দেশিকা](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) দেখুন।

## ২. বিকল্প D – ক্লাসিক Jupyter / Jupyter Lab (আপনার ব্রাউজারে)

> **এটি কার জন্য?**  
> যারা ক্লাসিক Jupyter ইন্টারফেস পছন্দ করেন অথবা VS Code ছাড়া নোটবুক চালাতে চান, তাদের জন্য।  

### ধাপ ১: Jupyter ইনস্টল আছে কি না নিশ্চিত করুন

স্থানীয়ভাবে Jupyter চালু করতে টার্মিনালে যান/কমান্ড লাইন থেকে কোর্স ডিরেক্টরিতে যান এবং চালান:

```bash
jupyter notebook
```

অথবা

```bash
jupyterhub
```

এতে একটি Jupyter ইনস্ট্যান্স চালু হবে এবং সেটিতে প্রবেশের URL কমান্ড লাইন উইন্ডোতে দেখানো হবে।

URL-এ গেলে কোর্সের রূপরেখা দেখতে পাবেন এবং যেকোনো `*.ipynb` ফাইলে যেতে পারবেন। উদাহরণস্বরূপ, `08-building-search-applications/python/oai-solution.ipynb`.

## ৩. আপনার API কী যোগ করুন

যেকোনো ধরনের অ্যাপ্লিকেশন তৈরির সময় আপনার API কী নিরাপদে রাখা গুরুত্বপূর্ণ। সরাসরি কোডে কোনো API কী সংরক্ষণ না করার পরামর্শ দিই। এই তথ্যগুলো পাবলিক রিপোজিটরিতে কমিট করলে নিরাপত্তাজনিত সমস্যা হতে পারে, এমনকি কোনো অসৎ ব্যক্তি ব্যবহার করলে অনাকাঙ্ক্ষিত খরচও হতে পারে।
Python-এর জন্য একটি `.env` ফাইল তৈরি করে তাতে Microsoft Foundry Models-এর পরিচয়পত্র যোগ করার ধাপে ধাপে নির্দেশিকা এখানে দেওয়া হলো:

> **নোট:** এই বিভাগে কী-ভিত্তিক [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) উদাহরণগুলোর কনফিগারেশন করা হয়। আপনার রিসোর্সে API কী নিষ্ক্রিয় থাকলে, শুধু কোর্সের জন্য কী চালু করবেন না: ব্যবহার করুন [কী ছাড়া Lesson 06 সেটআপ](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) অথবা [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)। Foundry Local-এর জন্য ক্লাউড কী লাগে না, তবে মডেলের প্রাথমিক/রানটাইম ডাউনলোডে নেটওয়ার্ক সংযোগ দরকার এবং এর প্রিভিউ সমর্থনের মেয়াদ যাচাই করা হয়নি।

1. **আপনার প্রকল্পের ডিরেক্টরিতে যান**: টার্মিনাল বা কমান্ড প্রম্পট খুলুন এবং যে প্রকল্পের মূল ডিরেক্টরিতে `.env` ফাইলটি তৈরি করতে চান, সেখানে যান।

   ```bash
   cd path/to/your/project
   ```

2. **তৈরি করুন `.env` ফাইল**: আপনার পছন্দের টেক্সট এডিটর ব্যবহার করে `.env`নামে একটি নতুন ফাইল তৈরি করুন। কমান্ড লাইন ব্যবহার করলে, আপনি ব্যবহার করতে পারেন `touch` (Unix-ভিত্তিক সিস্টেমে) অথবা `echo` (Windows-এ):

   Unix-ভিত্তিক সিস্টেম:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **সম্পাদনা করুন `.env` ফাইল**: খুলুন `.env` ফাইলটি কোনো টেক্সট এডিটরে (যেমন, VS Code, Notepad++ অথবা অন্য যেকোনো এডিটরে)। ফাইলে নিচের লাইনগুলো যোগ করুন এবং প্লেসহোল্ডারগুলোর জায়গায় আপনার Microsoft Foundry প্রকল্পের আসল এন্ডপয়েন্ট ও API কী বসান:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ফাইলটি সংরক্ষণ করুন**: পরিবর্তনগুলো সংরক্ষণ করে টেক্সট এডিটর বন্ধ করুন।

5. **ইনস্টল করুন `python-dotenv`**: আগে ইনস্টল না করে থাকলে, `python-dotenv` প্যাকেজটি ইনস্টল করতে হবে, যাতে `.env` ফাইল থেকে পরিবেশের ভেরিয়েবলগুলো আপনার Python অ্যাপ্লিকেশনে লোড করা যায়। এটি ইনস্টল করতে ব্যবহার করুন `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **আপনার Python স্ক্রিপ্টে পরিবেশের ভেরিয়েবল লোড করুন**: আপনার Python স্ক্রিপ্টে, `python-dotenv` প্যাকেজটি ব্যবহার করে `.env` ফাইল থেকে পরিবেশের ভেরিয়েবলগুলো লোড করুন:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

ব্যস, হয়ে গেছে! আপনি সফলভাবে একটি `.env` ফাইল তৈরি করেছেন, Microsoft Foundry Models-এর পরিচয়পত্র যোগ করেছেন এবং সেগুলো আপনার Python অ্যাপ্লিকেশনে লোড করেছেন।

🔐 .env কখনো কমিট করবেন না—এটি ইতিমধ্যে .gitignore-এ আছে।
সম্পূর্ণ প্রদানকারী-সংক্রান্ত নির্দেশনা রয়েছে [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ৪. এরপর কী?

| আমি চাই…          | এখানে যান…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lesson 1 শুরু করুন      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| একটি LLM প্রদানকারী সেটআপ করুন | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হোন | [আমাদের Discord-এ যোগ দিন](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ৫. সমস্যা সমাধান

| লক্ষণ                                   | সমাধান                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python-কে PATH-এ যোগ করুন অথবা ইনস্টল করার পর টার্মিনাল আবার খুলুন            |
| `pip` wheels তৈরি করা যাচ্ছে না (Windows)       | `pip install --upgrade pip setuptools wheel` তারপর আবার চেষ্টা করুন।        |
| `ModuleNotFoundError: dotenv`             | চালান `pip install -r requirements.txt` (env ইনস্টল করা হয়নি).   |
| Docker বিল্ড ব্যর্থ হয় *জায়গা খালি নেই*        | Docker Desktop ▸ *সেটিংস* ▸ *রিসোর্স* → ডিস্কের আকার বাড়ান। |
| VS Code বারবার পুনরায় খোলার প্রম্পট দেখায়         | আপনার একাধিক বিকল্প সক্রিয় থাকতে পারে; একটি বেছে নিন (venv **অথবা** কন্টেইনার)|
| OpenAI 401 / 429 ত্রুটি                   | যাচাই করুন `OPENAI_API_KEY` মান / অনুরোধের হারের সীমা।             |
| Conda অনুরোধ করা Python সংস্করণটি খুঁজে পাচ্ছে না    | নির্বাচিত চ্যানেলে কোন সংস্করণগুলো উপলভ্য তা যাচাই করুন, অথবা Python.org-এর রিলিজের জন্য বিকল্প A ব্যবহার করুন। |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->