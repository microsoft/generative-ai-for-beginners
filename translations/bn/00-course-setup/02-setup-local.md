# স্থানীয় সেটআপ 🖥️

**আপনি যদি সবকিছু নিজের ল্যাপটপে চালাতে চান, তাহলে এই নির্দেশিকা অনুসরণ করুন.**   
আপনার সামনে দুটি পথ আছে: **(A) নেটিভ Python + virtual-env** অথবা **(B) Docker-সহ VS Code Dev Container**.  
আপনার কাছে যেটি সহজ মনে হয়, সেটিই বেছে নিন—দুটিই একই পাঠ্যক্রমে নিয়ে যাবে।

## ১. পূর্বশর্ত

| টুল               | সংস্করণ / মন্তব্য                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) প্রস্তাবিত; ন্যূনতম Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) পাঠ ৬–৯ এবং ১১-এর TypeScript নমুনার জন্য |
| **Git**            | সর্বশেষ (Xcode-এর সঙ্গে আসে / Windows-এর জন্য Git / Linux প্যাকেজ ম্যানেজার)                   |
| **VS Code**        | ঐচ্ছিক, তবে প্রস্তাবিত <https://code.visualstudio.com>                             |
| **Docker Desktop** | *শুধুমাত্র* Option B-এর জন্য। বিনামূল্যে ইনস্টল করুন: <https://docs.docker.com/desktop/>                |

> 💡 **পরামর্শ** – টার্মিনালে টুলগুলো যাচাই করুন:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript নমুনাগুলোর জন্য, নির্ভরতা ইনস্টল করার আগে `node --version` যাচাই করুন। প্রতিটি নমুনার ডিরেক্টরিতে চালান `npm ci`, `npm run build`, এবং `npm start`। অন্তর্ভুক্ত TypeScript 5 কম্পাইলারটিই ব্যবহার করুন: নমুনাগুলোতে `ts-node`ব্যবহার করা হয়েছে, যার জন্য এমন একটি compiler API দরকার যা TypeScript 7-এ নেই।

Python 3.14-এ Python প্রকল্প থেকে বাগ সংশোধন ও নিরাপত্তা সংশোধন পাওয়া যায়। Python
3.12 এবং 3.13-এ নিরাপত্তা সংশোধন পাওয়া অব্যাহত থাকলেও, নতুন পরিবেশের জন্য এগুলো
প্রস্তাবিত সূচনা সংস্করণ নয়। বেছে নেওয়ার সময় দেখুন [Python সংস্করণের অবস্থা](https://devguide.python.org/versions/)
ইন্টারপ্রেটার।

প্রতিটি পাঠের জন্য নতুনতর Python সংস্করণে প্যাকেজ পাওয়া যাবে—এমনটা ধরে না নিয়ে প্রস্তাবিত সংস্করণ দিয়ে শুরু করুন।
বিশেষ করে, পাঠ ২০-এ ব্যবহৃত FAISS লাইব্রেরিটির জন্য আপনার Python সংস্করণ ও অপারেটিং সিস্টেমের উপযোগী বিল্ড
প্রয়োজন।

## ২. Option A – নেটিভ Python (সবচেয়ে দ্রুত)

### ধাপ ১: এই রিপো ক্লোন করুন

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ধাপ ২: ভার্চুয়াল পরিবেশ তৈরি ও সক্রিয় করুন

প্রথমে চালান `python --version` আপনার টার্মিনাল কোন ইন্টারপ্রেটার ব্যবহার করছে তা যাচাই করতে।
আগের পরিবেশ আপগ্রেড করলে, পুরোনো পরিবেশটি কপি না করে নতুন Python
ইনস্টলেশন দিয়ে নতুন পরিবেশ তৈরি করুন। ভার্চুয়াল পরিবেশ
এই কোর্সের প্যাকেজগুলোকে অন্য প্রকল্প থেকে আলাদা রাখে।

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ প্রম্পটটি এখন শুরু হওয়ার কথা (.venv)—এর মানে, আপনি এখন পরিবেশটির ভেতরে আছেন।

### ধাপ ৩: নির্ভরতা ইনস্টল করুন

```bash
python -m pip install -r requirements.txt
python -m pip check
```

কোনো পাঠের নিজস্ব `requirements.txt`থাকলে, সেই পাঠের জন্য আলাদা ভার্চুয়াল পরিবেশ তৈরি করুন
এবং তার বদলে ওই ফাইলটি ইনস্টল করুন। এতে SDK সংস্করণগুলো একসঙ্গে থাকে;
উদাহরণস্বরূপ, পাঠ ১৭-তে আলাদাভাবে নির্দিষ্ট করা Agent Framework স্ট্যাক ব্যবহৃত হয়।

API key সম্পর্কে জানতে [৩ নম্বর বিভাগে যান](#3-add-your-api-keys)

## ২. Option B – VS Code Dev Container (Docker)

আমরা এই রিপো ও কোর্সটি সেটআপ করেছি [ডেভেলপমেন্ট কনটেইনার](https://containers.dev?WT.mc_id=academic-105485-koreyst) যাতে Universal image-এর .NET, Node.js ও Java টুলগুলো থাকে এবং Python 3.14.11 নির্বাচন করা হয়। কনফিগারেশনটি রয়েছে `.devcontainer/devcontainer.json`। নোটবুক খোলার সময় নির্বাচন করুন **Python (GenAI course)** কার্নেল।

>**এটি কেন বেছে নেবেন?**
>Codespaces-এর মতোই অভিন্ন পরিবেশ; নির্ভরতায় কোনো অমিল নেই।

### ধাপ ০: অতিরিক্ত উপাদান ইনস্টল করুন

Docker Desktop—নিশ্চিত করুন যে ```docker --version``` কাজ করছে।
VS Code Remote – Containers এক্সটেনশন (ID: ms-vscode-remote.remote-containers).

### ধাপ ১: VS Code-এ রিপো খুলুন

File ▸ Open Folder… → generative-ai-for-beginners

VS Code .devcontainer শনাক্ত করে/ এবং একটি প্রম্পট দেখায়।

### ধাপ ২: কনটেইনারে আবার খুলুন

“Reopen in Container” ক্লিক করুন। Python ও কোর্সের প্যাকেজ ইনস্টল হতে প্রথম বিল্ডে কয়েক মিনিট লাগতে পারে।
টার্মিনাল প্রম্পট দেখা গেলে, আপনি কনটেইনারের ভেতরে আছেন।

## ২. Option C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ইনস্টল করার জন্য একটি হালকা ইনস্টলার [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)এবং Python-এর পাশাপাশি কয়েকটি প্যাকেজও ইনস্টল করে।
Conda নিজেই একটি প্যাকেজ ম্যানেজার, যা বিভিন্ন Python [**ভার্চুয়াল পরিবেশ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ও প্যাকেজের মধ্যে সেটআপ করা ও পরিবর্তন করা সহজ করে তোলে। এটি এমন প্যাকেজ ইনস্টল করতেও কাজে আসে, যেগুলো পাওয়া যায় না `pip`.

### ধাপ ০: Miniconda ইনস্টল করুন

অনুসরণ করুন [MiniConda ইনস্টলেশন নির্দেশিকা](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) সেটআপ করতে।

```bash
conda --version
```

### ধাপ ১: ভার্চুয়াল পরিবেশ তৈরি করুন

রিপোর রুট ডিরেক্টরিতে থাকা `.devcontainer/environment.yml` ফাইলটি ব্যবহার করুন।

### ধাপ ২: আপনার পরিবেশের ফাইল পূরণ করুন

ফাইলটি Conda-এর `defaults`
চ্যানেলে উপলভ্য সর্বশেষ Python 3.14 প্যাচ সংস্করণ নির্বাচন করে। Conda প্যাকেজ Python.org-এর রিলিজের পরে আসতে পারে;
অবিলম্বে Python 3.14.11-এর নির্দিষ্ট ইন্টারপ্রেটারটি দরকার হলে Option A ব্যবহার করুন।

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### ধাপ ৩: আপনার Conda পরিবেশ তৈরি করুন

নিচের কমান্ডগুলো আপনার কমান্ড-লাইন/টার্মিনালে

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

দেখুন [Conda পরিবেশ নির্দেশিকা](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) কোনো সমস্যায় পড়লে।

## ২. Option D – ক্লাসিক Jupyter / Jupyter Lab (আপনার ব্রাউজারে)

> **এটি কাদের জন্য?**  
> যাঁরা ক্লাসিক Jupyter ইন্টারফেস পছন্দ করেন, অথবা VS Code ছাড়া নোটবুক চালাতে চান।  

### ধাপ ১: Jupyter ইনস্টল আছে কি না নিশ্চিত করুন

স্থানীয়ভাবে Jupyter চালু করতে, টার্মিনালে/কমান্ড-লাইনে যান, কোর্স ডিরেক্টরিতে প্রবেশ করুন এবং চালান:

```bash
jupyter notebook
```

অথবা

```bash
jupyterhub
```

এতে একটি Jupyter ইনস্ট্যান্স চালু হবে এবং সেটি ব্যবহারের URL কমান্ড-লাইন উইন্ডোতে দেখানো হবে।

URL-এ গেলে, আপনি কোর্সের সূচিপত্র দেখতে পাবেন এবং যেকোনো `*.ipynb` ফাইলে যেতে পারবেন। উদাহরণস্বরূপ, `08-building-search-applications/python/oai-solution.ipynb`.

## ৩. আপনার API key যোগ করুন

যেকোনো ধরনের অ্যাপ্লিকেশন তৈরির সময় আপনার API key নিরাপদে রাখা গুরুত্বপূর্ণ। আমরা কোনো API key সরাসরি কোডে সংরক্ষণ না করার পরামর্শ দিই। এই তথ্য কোনো পাবলিক রিপোজিটরিতে কমিট করলে নিরাপত্তাজনিত সমস্যা হতে পারে, এমনকি কোনো অসৎ ব্যক্তি ব্যবহার করলে অনাকাঙ্ক্ষিত খরচও হতে পারে।
Python-এর জন্য একটি `.env` ফাইল তৈরি করে তাতে Microsoft Foundry Models-এর শংসাপত্র যোগ করার ধাপে ধাপে নির্দেশিকা এখানে দেওয়া হলো:

> **দ্রষ্টব্য:** এই নির্দেশিকায় ব্যবহৃত হয়েছে [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [পাঠ ১৭](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) -তে একই ন্যূনতম Python সংস্করণ ব্যবহার করা হয় এবং model API key-এর পরিবর্তে Microsoft Entra ID প্রমাণীকরণ ব্যবহৃত হয়; পাঠটির নিজস্ব সেটআপ অনুসরণ করুন। সম্পূর্ণ অফলাইনে কাজ করতে চান? দেখুন [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **আপনার প্রকল্পের ডিরেক্টরিতে যান**: টার্মিনাল বা কমান্ড প্রম্পট খুলে আপনার প্রকল্পের যে রুট ডিরেক্টরিতে `.env` ফাইল তৈরি করতে চান, সেখানে যান।

   ```bash
   cd path/to/your/project
   ```

2. **ফাইলটি তৈরি করুন `.env` ফাইল**: আপনার পছন্দের টেক্সট এডিটর ব্যবহার করে এই নামে একটি নতুন ফাইল তৈরি করুন `.env`। কমান্ড লাইন ব্যবহার করলে, আপনি ব্যবহার করতে পারেন `touch` (Unix-ভিত্তিক সিস্টেমে) অথবা `echo` (Windows-এ):

   Unix-ভিত্তিক সিস্টেম:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ফাইলটি সম্পাদনা করুন `.env` ফাইল**: খুলুন `.env` ফাইলটি একটি টেক্সট এডিটরে (যেমন VS Code, Notepad++ বা অন্য যেকোনো এডিটরে)। ফাইলে নিচের লাইনগুলো যোগ করুন এবং প্লেসহোল্ডারগুলোর বদলে আপনার Microsoft Foundry প্রকল্পের প্রকৃত endpoint ও API key দিন:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ফাইলটি সংরক্ষণ করুন**: পরিবর্তনগুলো সংরক্ষণ করে টেক্সট এডিটর বন্ধ করুন।

5. **ইনস্টল করুন `python-dotenv`**: আগে ইনস্টল না করে থাকলে, পরিবেশের ভেরিয়েবলগুলো `python-dotenv` ফাইল থেকে আপনার Python অ্যাপ্লিকেশনে লোড করতে আপনাকে `.env` প্যাকেজটি ইনস্টল করতে হবে। এটি ইনস্টল করতে পারেন `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **আপনার Python স্ক্রিপ্টে পরিবেশের ভেরিয়েবল লোড করুন**: আপনার Python স্ক্রিপ্টে, `python-dotenv` ফাইল থেকে পরিবেশের ভেরিয়েবলগুলো লোড করতে `.env` প্যাকেজটি ব্যবহার করুন:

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

ব্যস, হয়ে গেল! আপনি সফলভাবে একটি `.env` ফাইল তৈরি করেছেন, এতে Microsoft Foundry Models-এর শংসাপত্র যোগ করেছেন এবং সেগুলো আপনার Python অ্যাপ্লিকেশনে লোড করেছেন।

🔐 কখনো .env কমিট করবেন না—এটি ইতিমধ্যেই .gitignore-এ রয়েছে।
প্রোভাইডার-সংক্রান্ত সম্পূর্ণ নির্দেশনা রয়েছে [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ৪. এরপর কী?

| আমি চাই…          | যান…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| পাঠ ১ শুরু করুন      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| একটি LLM প্রোভাইডার সেটআপ করুন | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হন | [আমাদের Discord-এ যোগ দিন](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ৫. সমস্যা সমাধান

| লক্ষণ                                   | সমাধান                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python-কে PATH-এ যোগ করুন অথবা ইনস্টলেশনের পরে টার্মিনাল আবার খুলুন            |
| `pip` wheels বিল্ড করা যাচ্ছে না (Windows)       | `pip install --upgrade pip setuptools wheel` তারপর আবার চেষ্টা করুন।        |
| `ModuleNotFoundError: dotenv`             | চালান `pip install -r requirements.txt` (পরিবেশটি ইনস্টল করা হয়নি).   |
| Docker বিল্ড ব্যর্থ হয় *ডিস্কে জায়গা নেই*        | Docker Desktop ▸ *সেটিংস* ▸ *রিসোর্স* → ডিস্কের আকার বাড়ান। |
| VS Code বারবার আবার খোলার প্রম্পট দেখায়         | আপনার হয়তো দুটি Option-ই সক্রিয় আছে; যেকোনো একটি বেছে নিন (venv **অথবা** কনটেইনার)|
| OpenAI 401 / 429 ত্রুটি                   | যাচাই করুন `OPENAI_API_KEY` মান / অনুরোধের হারসীমা।             |
| Conda অনুরোধ করা Python সংস্করণটি খুঁজে পাচ্ছে না    | নির্বাচিত চ্যানেলে উপলভ্য সংস্করণগুলো যাচাই করুন, অথবা Python.org-এর রিলিজ পেতে Option A ব্যবহার করুন। |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->