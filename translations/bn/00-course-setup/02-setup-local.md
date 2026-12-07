# স্থানীয় সেটআপ 🖥️

**আপনি যদি নিজের ল্যাপটপে সবকিছু চালাতে চান, তাহলে এই নির্দেশিকা অনুসরণ করুন.**   
আপনার সামনে দুটি পথ আছে: **(ক) নেটিভ Python + ভার্চুয়াল এনভায়রনমেন্ট** অথবা **(খ) Docker-সহ VS Code Dev Container**.  
যেটি আপনার কাছে সহজ মনে হয়, সেটিই বেছে নিন—দুটিই একই পাঠে নিয়ে যাবে।

## ১. পূর্বশর্ত

| টুল               | সংস্করণ / নোট                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (এখান থেকে নিন <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) পাঠ ৬–৯ ও ১১-এর TypeScript নমুনাগুলোর জন্য |
| **Git**            | সর্বশেষ (Xcode-এর সঙ্গে থাকে / Windows-এর জন্য Git / Linux প্যাকেজ ম্যানেজার)                   |
| **VS Code**        | ঐচ্ছিক, তবে সুপারিশকৃত <https://code.visualstudio.com>                             |
| **Docker Desktop** | *শুধু* খ বিকল্পের জন্য। বিনামূল্যে ইনস্টল করুন: <https://docs.docker.com/desktop/>                |

> 💡 **পরামর্শ** – টার্মিনালে টুলগুলো যাচাই করুন:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript নমুনাগুলোর জন্য, নির্ভরতাগুলো ইনস্টল করার আগে `node --version` যাচাই করুন। প্রতিটি নমুনা ডিরেক্টরিতে চালান `npm ci`, `npm run build`এবং `npm start`। সঙ্গে থাকা TypeScript 5 কম্পাইলারটি রাখুন: নমুনাগুলোতে `ts-node`ব্যবহার করা হয়েছে, যার জন্য এমন একটি কম্পাইলার API দরকার, যা TypeScript 7-এ নেই।

## ২. ক বিকল্প – নেটিভ Python (সবচেয়ে দ্রুত)

### ধাপ ১ এই রেপো ক্লোন করুন

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ধাপ ২ ভার্চুয়াল এনভায়রনমেন্ট তৈরি ও সক্রিয় করুন

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ প্রম্পটের শুরুতে এখন (.venv)দেখানোর কথা—এর অর্থ আপনি এনভায়রনমেন্টের ভেতরে আছেন।

### ধাপ ৩ নির্ভরতাগুলো ইনস্টল করুন

```bash
pip install -r requirements.txt
```

৩ নম্বর অংশে যান, যেখানে আছে [API কী](#3-add-your-api-keys)

## ২. খ বিকল্প – VS Code Dev Container (Docker)

আমরা এই রিপোজিটরি ও কোর্সটি সেটআপ করেছি একটি [ডেভেলপমেন্ট কনটেইনার](https://containers.dev?WT.mc_id=academic-105485-koreyst) দিয়ে, যাতে Python3, .NET, Node.js এবং Java ডেভেলপমেন্টের জন্য উপযোগী একটি ইউনিভার্সাল রানটাইম আছে। সংশ্লিষ্ট কনফিগারেশনটি সংজ্ঞায়িত করা হয়েছে `devcontainer.json` ফাইলে, যা এই রিপোজিটরির রুটের `.devcontainer/` ফোল্ডারে রয়েছে।

>**এটি বেছে নেবেন কেন?**
>Codespaces-এর মতোই অভিন্ন এনভায়রনমেন্ট; নির্ভরতার সংস্করণে কোনো অমিল নেই।

### ধাপ ০ অতিরিক্ত জিনিসগুলো ইনস্টল করুন

Docker Desktop—নিশ্চিত করুন যে ```docker --version``` কাজ করছে।
VS Code Remote – Containers এক্সটেনশন (আইডি: ms-vscode-remote.remote-containers).

### ধাপ ১ VS Code-এ রেপো খুলুন

File ▸ Open Folder… → generative-ai-for-beginners

VS Code .devcontainer শনাক্ত করে/ একটি প্রম্পট দেখায়।

### ধাপ ২ কনটেইনারে আবার খুলুন

“Reopen in Container” ক্লিক করুন। Docker ইমেজ তৈরি করবে (প্রথমবার প্রায় ৩ মিনিট).
টার্মিনাল প্রম্পট দেখা গেলে, আপনি কনটেইনারের ভেতরে আছেন।

## ২. গ বিকল্প – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ইনস্টল করার জন্য একটি হালকা ইনস্টলার [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)—Python এবং আরও কয়েকটি প্যাকেজসহ—ইনস্টল করে।
Conda নিজেই একটি প্যাকেজ ম্যানেজার, যা বিভিন্ন Python [**ভার্চুয়াল এনভায়রনমেন্ট**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ও প্যাকেজ সেটআপ এবং সেগুলোর মধ্যে পরিবর্তন করা সহজ করে। এর মাধ্যমে এমন প্যাকেজ ইনস্টল করাও সুবিধাজনক, যেগুলো `pip`.

### ধাপ ০ Miniconda ইনস্টল করুন

অনুসরণ করুন [MiniConda ইনস্টলেশন নির্দেশিকা](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) সেটআপ করার জন্য।

```bash
conda --version
```

### ধাপ ১ একটি ভার্চুয়াল এনভায়রনমেন্ট তৈরি করুন

একটি নতুন এনভায়রনমেন্ট ফাইল তৈরি করুন (*environment.yml*). Codespaces ব্যবহার করে অনুসরণ করলে, এটি তৈরি করুন `.devcontainer` ডিরেক্টরির ভেতরে, এভাবে `.devcontainer/environment.yml`.

### ধাপ ২ আপনার এনভায়রনমেন্ট ফাইল পূরণ করুন

নিচের কোডের অংশটি আপনার  `environment.yml`

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### ধাপ ৩ আপনার Conda এনভায়রনমেন্ট তৈরি করুন

নিচের কমান্ডগুলো আপনার কমান্ড-লাইন/টার্মিনালে

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

দেখুন [Conda এনভায়রনমেন্ট নির্দেশিকা](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) কোনো সমস্যায় পড়লে।

## ২. ঘ বিকল্প – প্রচলিত Jupyter / Jupyter Lab (আপনার ব্রাউজারে)

> **এটি কাদের জন্য?**  
> যারা প্রচলিত Jupyter ইন্টারফেস পছন্দ করেন অথবা VS Code ছাড়া নোটবুক চালাতে চান।  

### ধাপ ১ Jupyter ইনস্টল করা আছে কি না নিশ্চিত করুন

স্থানীয়ভাবে Jupyter চালু করতে, টার্মিনালে/কমান্ড-লাইন খুলে কোর্স ডিরেক্টরিতে যান এবং চালান:

```bash
jupyter notebook
```

অথবা

```bash
jupyterhub
```

এতে একটি Jupyter ইনস্ট্যান্স চালু হবে এবং সেটি ব্যবহারের URL কমান্ড-লাইন উইন্ডোতে দেখানো হবে।

URL-এ গেলে, আপনার কোর্সের সূচিপত্র দেখা উচিত এবং যেকোনো `*.ipynb` ফাইলে যেতে পারবেন। উদাহরণস্বরূপ, `08-building-search-applications/python/oai-solution.ipynb`.

## ৩. আপনার API কী যোগ করুন

যেকোনো ধরনের অ্যাপ্লিকেশন তৈরি করার সময় API কী নিরাপদে রাখা গুরুত্বপূর্ণ। কোনো API কী সরাসরি আপনার কোডে না রাখার পরামর্শ দিই। এই তথ্যগুলো পাবলিক রিপোজিটরিতে কমিট করলে নিরাপত্তাজনিত সমস্যা হতে পারে, এমনকি কোনো অসৎ ব্যক্তি ব্যবহার করলে অনাকাঙ্ক্ষিত খরচও হতে পারে।
এখানে তৈরি করার ধাপে ধাপে নির্দেশিকা দেওয়া হলো `.env` Python-এর জন্য ফাইল এবং আপনার Microsoft Foundry Models ক্রেডেনশিয়াল যোগ করার:

> **নোট:** এই নির্দেশিকায় ব্যবহার করা হয়েছে [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [পাঠ ১৭](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) এতে Python 3.11+ দরকার এবং মডেল API কী-এর বদলে Microsoft Entra ID প্রমাণীকরণ ব্যবহার করা হয়; পাঠটির নিজস্ব সেটআপ অনুসরণ করুন। সম্পূর্ণ অফলাইনে কাজ করতে চান? দেখুন [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **আপনার প্রজেক্ট ডিরেক্টরিতে যান**: টার্মিনাল বা কমান্ড প্রম্পট খুলে আপনার প্রজেক্টের সেই রুট ডিরেক্টরিতে যান, যেখানে আপনি `.env` ফাইলটি তৈরি করতে চান।

   ```bash
   cd path/to/your/project
   ```

2. **তৈরি করুন `.env` ফাইল**: আপনার পছন্দের টেক্সট এডিটর ব্যবহার করে এই নামের একটি নতুন ফাইল তৈরি করুন `.env`. কমান্ড লাইন ব্যবহার করলে, আপনি ব্যবহার করতে পারেন `touch` (Unix-ভিত্তিক সিস্টেমে) অথবা `echo` (Windows-এ):

   Unix-ভিত্তিক সিস্টেম:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **সম্পাদনা করুন `.env` ফাইল**: খুলুন `.env` ফাইলটি টেক্সট এডিটরে (যেমন VS Code, Notepad++ বা অন্য যেকোনো এডিটরে)। ফাইলটিতে নিচের লাইনগুলো যোগ করুন এবং প্লেসহোল্ডারগুলোর জায়গায় আপনার আসল Microsoft Foundry প্রজেক্ট এন্ডপয়েন্ট ও API কী বসান:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ফাইলটি সংরক্ষণ করুন**: পরিবর্তনগুলো সংরক্ষণ করে টেক্সট এডিটর বন্ধ করুন।

5. **ইনস্টল করুন `python-dotenv`**: আগে থেকে ইনস্টল না করা থাকলে, আপনাকে ইনস্টল করতে হবে `python-dotenv` প্যাকেজটি, যাতে `.env` ফাইল থেকে এনভায়রনমেন্ট ভেরিয়েবল আপনার Python অ্যাপ্লিকেশনে লোড করা যায়। এটি ইনস্টল করতে পারেন `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **আপনার Python স্ক্রিপ্টে এনভায়রনমেন্ট ভেরিয়েবল লোড করুন**: আপনার Python স্ক্রিপ্টে ব্যবহার করুন `python-dotenv` প্যাকেজটি, যাতে `.env` ফাইল থেকে এনভায়রনমেন্ট ভেরিয়েবল লোড করা যায়:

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

ব্যস, হয়ে গেছে! আপনি সফলভাবে একটি `.env` ফাইল তৈরি করেছেন, Microsoft Foundry Models-এর ক্রেডেনশিয়াল যোগ করেছেন এবং সেগুলো আপনার Python অ্যাপ্লিকেশনে লোড করেছেন।

🔐 .env কখনো কমিট করবেন না—এটি ইতিমধ্যেই .gitignore-এ আছে।
সম্পূর্ণ প্রোভাইডার নির্দেশিকা আছে [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ৪. এরপর কী?

| আমি চাই…          | যান…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| পাঠ ১ শুরু করুন      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| একটি LLM প্রোভাইডার সেটআপ করুন | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হন | [আমাদের Discord-এ যোগ দিন](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ৫. সমস্যা সমাধান

| সমস্যার লক্ষণ                                   | সমাধান                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python-কে PATH-এ যোগ করুন অথবা ইনস্টল করার পর টার্মিনাল আবার খুলুন            |
| `pip` wheel তৈরি করা যাচ্ছে না (Windows)       | `pip install --upgrade pip setuptools wheel` তারপর আবার চেষ্টা করুন।        |
| `ModuleNotFoundError: dotenv`             | চালান `pip install -r requirements.txt` (env ইনস্টল করা হয়নি).   |
| Docker বিল্ড ব্যর্থ হয় *জায়গা শেষ*        | Docker Desktop ▸ *সেটিংস* ▸ *রিসোর্স* → ডিস্কের আকার বাড়ান। |
| VS Code বারবার আবার খুলতে বলছে         | আপনার একাধিক বিকল্প সক্রিয় থাকতে পারে; একটি বেছে নিন (venv **অথবা** কনটেইনার)|
| OpenAI 401 / 429 ত্রুটি                   | যাচাই করুন `OPENAI_API_KEY` মান / অনুরোধের হারের সীমা।             |
| Conda ব্যবহারে ত্রুটি                        | Microsoft AI লাইব্রেরিগুলো ইনস্টল করুন `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->