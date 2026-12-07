# এই কোর্সের শুরু

আপনি এই কোর্স শুরু করবেন এবং জেনারেটিভ এআই দিয়ে কী তৈরি করতে অনুপ্রাণিত হন তা দেখবেন—এ নিয়ে আমরা খুবই আনন্দিত!

আপনার সাফল্য নিশ্চিত করতে, এই পৃষ্ঠায় সেটআপের ধাপ, কারিগরি প্রয়োজনীয়তা এবং প্রয়োজনে কোথায় সাহায্য পাবেন তা তুলে ধরা হয়েছে।

## সেটআপের ধাপ

এই কোর্স শুরু করতে আপনাকে নিচের ধাপগুলো সম্পন্ন করতে হবে।

### ১. এই রিপোজিটরির ফর্ক তৈরি করুন

[এই সম্পূর্ণ রিপোজিটরির ফর্ক তৈরি করুন](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) নিজের GitHub অ্যাকাউন্টে, যাতে কোড পরিবর্তন করতে এবং চ্যালেঞ্জগুলো সম্পন্ন করতে পারেন। আপনি চাইলে [স্টার (🌟) এই রিপোজিটরিটিকে](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) এবং সম্পর্কিত রিপোজিটরিগুলোকে সহজে খুঁজে পেতেও পারেন।

### ২. একটি codespace তৈরি করুন

কোড চালানোর সময় নির্ভরতা-সংক্রান্ত সমস্যা এড়াতে, আমরা এই কোর্সটি চালানোর জন্য [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

আপনার ফর্কে: **কোড -> Codespaces -> main-এ নতুন**

![একটি codespace তৈরির বোতাম দেখানো ডায়ালগ](../../../translated_images/bn/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### ২.১ OpenAI উদাহরণের জন্য একটি সিক্রেট যোগ করুন

1. ⚙️ গিয়ার আইকন -> কমান্ড প্যালেট -> Codespaces: ব্যবহারকারীর সিক্রেট পরিচালনা করুন -> একটি নতুন সিক্রেট যোগ করুন।
2. নাম OPENAI_API_KEY, আপনার কী পেস্ট করুন, তারপর সংরক্ষণ করুন।

এর জন্য [পাঠ ১৭](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), এই API কী-র ধাপটি বাদ দিন। এর Python এবং .NET নমুনাগুলো Foundry প্রজেক্টের মাধ্যমে Microsoft Entra ID সাইন-ইন ব্যবহার করে। Python 3.11+ অথবা .NET 8 SDK বা পরবর্তী সংস্করণসহ, পাঠটির নিজস্ব নির্ভরতা এবং পরিবেশ সেটআপ অনুসরণ করুন।

### ৩. এরপর কী?

| আমি চাই…          | এখানে যান…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| পাঠ ১ শুরু করুন      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| অফলাইনে কাজ করুন        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| একটি LLM প্রদানকারী সেটআপ করুন | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হন | [আমাদের Discord-এ যোগ দিন](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## সমস্যা সমাধান


| উপসর্গ                                   | সমাধান                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| কন্টেইনার বিল্ড আটকে আছে > ১০ মিনিট            | **Codespaces ➜ “কন্টেইনার পুনর্নির্মাণ করুন”**                            |
| `python: command not found`               | টার্মিনাল সংযুক্ত হয়নি; ক্লিক করুন **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI থেকে            | ভুল / মেয়াদোত্তীর্ণ `OPENAI_API_KEY`                                |
| VS Code-এ “Dev container mounting…” দেখাচ্ছে   | ব্রাউজার ট্যাব রিফ্রেশ করুন—মাঝেমধ্যে Codespaces সংযোগ হারায়   |
| নোটবুক কার্নেল নেই                   | নোটবুক মেনু ➜ **কার্নেল ▸ কার্নেল নির্বাচন করুন ▸ Python 3**           |

   Unix-ভিত্তিক সিস্টেম:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **সম্পাদনা করুন `.env` ফাইলটি**: খুলুন `.env` ফাইলটি কোনো টেক্সট এডিটরে (যেমন, VS Code, Notepad++ বা অন্য যেকোনো এডিটর)। নিচের লাইনগুলো ফাইলে যোগ করুন এবং প্লেসহোল্ডারগুলোর জায়গায় আপনার Microsoft Foundry Models এন্ডপয়েন্ট ও কী বসান (কীভাবে এগুলো পেতে হয় তা জানতে দেখুন [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) :):

   > **দ্রষ্টব্য:** ব্যবহার করুন [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) হোস্ট করা মডেলের জন্য। [পাঠ ১৭](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) মডেল API কী-এর পরিবর্তে Microsoft Entra ID ব্যবহার করে; পাঠটির নিজস্ব সেটআপ অনুসরণ করুন।

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ফাইলটি সংরক্ষণ করুন**: পরিবর্তনগুলো সংরক্ষণ করে টেক্সট এডিটর বন্ধ করুন।

5. **ইনস্টল করুন `python-dotenv`**: আগে থেকে ইনস্টল করা না থাকলে, আপনাকে `python-dotenv` প্যাকেজটি ইনস্টল করতে হবে, যাতে `.env` ফাইল থেকে পরিবেশের ভেরিয়েবলগুলো আপনার Python অ্যাপ্লিকেশনে লোড করা যায়। এটি ইনস্টল করতে পারেন `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **আপনার Python স্ক্রিপ্টে পরিবেশের ভেরিয়েবল লোড করুন**: আপনার Python স্ক্রিপ্টে `python-dotenv` প্যাকেজটি ব্যবহার করে `.env` ফাইল থেকে পরিবেশের ভেরিয়েবলগুলো লোড করুন:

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

এই তো!! আপনি সফলভাবে একটি `.env` ফাইল তৈরি করেছেন, এতে Microsoft Foundry Models-এর শংসাপত্র যোগ করেছেন এবং সেগুলো আপনার Python অ্যাপ্লিকেশনে লোড করেছেন।

## নিজের কম্পিউটারে স্থানীয়ভাবে কীভাবে চালাবেন

Python উদাহরণগুলো স্থানীয়ভাবে চালাতে, [Python ইনস্টল করুন](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) এবং আপনার পাঠের প্রয়োজনীয়তাগুলো যাচাই করুন। পাঠ ১৭-এর জন্য Python 3.11+ এবং এর নিজস্ব নির্ভরতাগুলো প্রয়োজন; এর .NET বিকল্পের জন্য .NET 8 SDK বা পরবর্তী সংস্করণ প্রয়োজন।

এরপর রিপোজিটরিটি ব্যবহার করতে, আপনাকে ক্লোন করতে হবে:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

সবকিছু চেকআউট হয়ে গেলে, আপনি শুরু করতে পারেন!

## ঐচ্ছিক ধাপ

### Miniconda ইনস্টল করা

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ইনস্টল করার জন্য একটি হালকা ইনস্টলার [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)এবং Python-সহ কয়েকটি প্যাকেজ।
Conda হলো একটি প্যাকেজ ম্যানেজার, যা বিভিন্ন Python [**ভার্চুয়াল পরিবেশ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ও প্যাকেজের মধ্যে সেটআপ করা এবং পাল্টানো সহজ করে। এর মাধ্যমে এমন প্যাকেজ ইনস্টল করাও সুবিধাজনক, যা `pip`.

পাওয়া যায় না। আপনি [MiniConda ইনস্টলেশন নির্দেশিকা](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) অনুসরণ করে এটি সেটআপ করতে পারেন।

Miniconda ইনস্টল করার পর, আপনাকে [রিপোজিটরিটি](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (আগে ক্লোন না করে থাকলে, ক্লোন করতে হবে)

এরপর একটি ভার্চুয়াল পরিবেশ তৈরি করতে হবে। Conda দিয়ে এটি করতে, একটি নতুন পরিবেশ ফাইল তৈরি করুন (_environment.yml_)। Codespaces ব্যবহার করে অনুসরণ করলে, এটি তৈরি করুন `.devcontainer` ডিরেক্টরির ভেতরে, এভাবে `.devcontainer/environment.yml`.

নিচের কোডের অংশটি দিয়ে পরিবেশ ফাইলটি পূরণ করুন:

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

Conda ব্যবহার করার সময় ত্রুটি হলে, টার্মিনালে নিচের কমান্ডটি চালিয়ে Microsoft AI Libraries ম্যানুয়ালি ইনস্টল করতে পারেন।

```
conda install -c microsoft azure-ai-ml
```

পরিবেশ ফাইলে আমাদের প্রয়োজনীয় নির্ভরতাগুলো নির্দিষ্ট করা আছে। `<environment-name>` আপনার Conda পরিবেশের জন্য যে নামটি ব্যবহার করতে চান তা বোঝায়, আর `<python-version>` আপনি Python-এর যে সংস্করণটি ব্যবহার করতে চান তা বোঝায়। পাঠ ১৭-এর জন্য বেছে নিন `3.11` অথবা পরবর্তী সংস্করণ এবং শুধু এই সাধারণ পরিবেশের ওপর নির্ভর না করে পাঠটির নিজস্ব প্রয়োজনীয়তাগুলো ইনস্টল করুন।

এটি সম্পন্ন হলে, কমান্ড লাইনে নিচের কমান্ডগুলো চালিয়ে Conda পরিবেশ তৈরি করুন/টার্মিনালে

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

দেখুন [Conda পরিবেশ নির্দেশিকা](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) কোনো সমস্যায় পড়লে।

### Python সাপোর্ট এক্সটেনশনসহ Visual Studio Code ব্যবহার

আমরা ব্যবহারের পরামর্শ দিই [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) এডিটরটি, যাতে [Python সাপোর্ট এক্সটেনশন](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) এই কোর্সের জন্য ইনস্টল করা থাকে। তবে এটি কেবল একটি সুপারিশ, বাধ্যতামূলক শর্ত নয়

> **দ্রষ্টব্য**: VS Code-এ কোর্সের রিপোজিটরি খুললে, কন্টেইনারের মধ্যে প্রজেক্ট সেটআপ করার বিকল্প পাবেন। এর কারণ হলো [বিশেষ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ডিরেক্টরিটি, যা কোর্সের রিপোজিটরিতে রয়েছে। এ বিষয়ে পরে আরও বলা হবে।

> **দ্রষ্টব্য**: রিপোজিটরিটি ক্লোন করে VS Code-এ খুললে, এটি স্বয়ংক্রিয়ভাবে একটি Python সাপোর্ট এক্সটেনশন ইনস্টল করার পরামর্শ দেবে।

> **দ্রষ্টব্য**: VS Code যদি রিপোজিটরিটি কন্টেইনারে আবার খুলতে বলে, তাহলে স্থানীয়ভাবে ইনস্টল করা Python সংস্করণ ব্যবহার করতে এই অনুরোধ প্রত্যাখ্যান করুন।

### ব্রাউজারে Jupyter ব্যবহার

আপনি প্রজেক্টে কাজ করতে পারেন [Jupyter পরিবেশে](https://jupyter.org?WT.mc_id=academic-105485-koreyst) সরাসরি আপনার ব্রাউজারে। ক্লাসিক Jupyter এবং [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) দুটিই স্বয়ংক্রিয়ভাবে কোড পূরণ, কোড হাইলাইট করাসহ নানা সুবিধার একটি বেশ ভালো ডেভেলপমেন্ট পরিবেশ দেয়।

স্থানীয়ভাবে Jupyter চালু করতে, টার্মিনালে যান/কমান্ড লাইনে কোর্সের ডিরেক্টরিতে যান এবং চালান:

```bash
jupyter notebook
```

অথবা

```bash
jupyterhub
```

এতে Jupyter ইনস্ট্যান্স চালু হবে এবং সেটিতে প্রবেশের URL কমান্ড লাইন উইন্ডোতে দেখানো হবে।

URL-এ গেলে, কোর্সের রূপরেখা দেখতে পাবেন এবং যেকোনো `*.ipynb` ফাইলে যেতে পারবেন। উদাহরণস্বরূপ, `08-building-search-applications/python/oai-solution.ipynb`.

### কন্টেইনারে চালানো

আপনার কম্পিউটার বা Codespace-এ সবকিছু সেটআপ করার বিকল্প হিসেবে, ব্যবহার করতে পারেন একটি [কন্টেইনার](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)। বিশেষ `.devcontainer` ফোল্ডারটি কোর্সের রিপোজিটরির মধ্যে থাকায় VS Code কন্টেইনারে প্রজেক্ট সেটআপ করতে পারে। Codespaces-এর বাইরে এর জন্য Docker ইনস্টল করতে হবে এবং সত্যি বলতে, এতে কিছুটা কাজ আছে—তাই কন্টেইনার নিয়ে কাজের অভিজ্ঞতা আছে এমন ব্যক্তিদেরই আমরা এটি ব্যবহারের পরামর্শ দিই।

GitHub Codespaces ব্যবহার করার সময় আপনার API কী সুরক্ষিত রাখার অন্যতম সেরা উপায় হলো Codespace Secrets ব্যবহার করা। আরও জানতে অনুসরণ করুন [Codespaces সিক্রেট ব্যবস্থাপনা](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) নির্দেশিকা।


## পাঠ এবং কারিগরি প্রয়োজনীয়তা

এই কোর্সে জেনারেটিভ এআই ধারণা ব্যাখ্যা করে এমন “শিখুন” পাঠ এবং হাতে-কলমে কোডের উদাহরণসহ “তৈরি করুন” পাঠ রয়েছে—যেখানে সম্ভব, উভয় **Python** ও **TypeScript** ভাষাতেই।

কোডিংয়ের পাঠগুলোতে আমরা Microsoft Foundry-তে Azure OpenAI ব্যবহার করি। আপনার একটি Azure সাবস্ক্রিপশন এবং API কী লাগবে। সবার জন্য প্রবেশাধিকার উন্মুক্ত—কোনো আবেদন দরকার নেই—তাই আপনি [একটি Microsoft Foundry রিসোর্স তৈরি করে একটি মডেল ডিপ্লয় করতে](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) পারবেন, যাতে আপনার এন্ডপয়েন্ট এবং কী পাওয়া যায়।

প্রতিটি কোডিং পাঠে একটি `README.md` ফাইলও রয়েছে, যেখানে কিছু না চালিয়েই কোড ও আউটপুট দেখতে পারবেন।

## প্রথমবার Azure OpenAI Service ব্যবহার

Azure OpenAI service-এ এই প্রথম কাজ করলে, কীভাবে [Azure OpenAI Service রিসোর্স তৈরি ও ডিপ্লয় করতে হয়, সে বিষয়ে এই নির্দেশিকা অনুসরণ করুন।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## প্রথমবার OpenAI API ব্যবহার

OpenAI API-তে এই প্রথম কাজ করলে, কীভাবে [ইন্টারফেস তৈরি ও ব্যবহার করতে হয়, সে বিষয়ে নির্দেশিকাটি অনুসরণ করুন।](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হন

আমরা আমাদের অফিসিয়াল [AI Community Discord সার্ভারে](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হওয়ার জন্য চ্যানেল তৈরি করেছি। জেনারেটিভ এআইয়ে দক্ষতা বাড়াতে আগ্রহী সমমনা উদ্যোক্তা, নির্মাতা, শিক্ষার্থী এবং অন্যদের সঙ্গে যোগাযোগ গড়ে তোলার এটি দারুণ উপায়।

[![Discord চ্যানেলে যোগ দিন](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

শিক্ষার্থীদের সাহায্য করতে প্রকল্প দলও এই Discord সার্ভারে থাকবে।

## অবদান রাখুন

এই কোর্সটি একটি ওপেন-সোর্স উদ্যোগ। উন্নতির সুযোগ বা কোনো সমস্যা চোখে পড়লে, অনুগ্রহ করে তৈরি করুন একটি [পুল রিকোয়েস্ট](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) অথবা জানান একটি [GitHub ইস্যু](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

প্রকল্প দল সব অবদানের ওপর নজর রাখবে। ওপেন সোর্সে অবদান রাখা জেনারেটিভ এআইয়ে আপনার ক্যারিয়ার গড়ার একটি অসাধারণ উপায়।

বেশিরভাগ অবদান রাখার জন্য আপনাকে একটি Contributor License Agreement-এ সম্মতি দিতে হবে (CLA) যাতে ঘোষণা করা হয় যে আপনার অবদান ব্যবহারের অধিকার আপনার আছে এবং আপনি সত্যিই আমাদের সেই অধিকার দিচ্ছেন। বিস্তারিত জানতে দেখুন [CLA, Contributor License Agreement-এর ওয়েবসাইট](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

গুরুত্বপূর্ণ: এই রিপোজিটরির লেখা অনুবাদ করার সময় মেশিন অনুবাদ ব্যবহার করবেন না। আমরা কমিউনিটির মাধ্যমে অনুবাদ যাচাই করব, তাই যে ভাষায় আপনি দক্ষ, শুধু সেই ভাষার অনুবাদেই স্বেচ্ছাসেবক হিসেবে অংশ নিন।

আপনি পুল রিকোয়েস্ট জমা দিলে, CLA-বট স্বয়ংক্রিয়ভাবে নির্ধারণ করবে আপনার CLA জমা দেওয়া দরকার কি না এবং সে অনুযায়ী PR-এ চিহ্ন যোগ করবে (যেমন, লেবেল, মন্তব্য)। বটের দেওয়া নির্দেশনা অনুসরণ করুন। আমাদের CLA ব্যবহার করা সব রিপোজিটরির জন্য এটি আপনাকে একবারই করতে হবে।

এই প্রকল্পে গ্রহণ করা হয়েছে [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)। আরও জানতে Code of Conduct FAQ পড়ুন অথবা যোগাযোগ করুন [Email opencode](mailto:opencode@microsoft.com) অতিরিক্ত কোনো প্রশ্ন বা মন্তব্য থাকলে।

## শুরু করা যাক

এই কোর্স সম্পন্ন করার জন্য প্রয়োজনীয় ধাপগুলো শেষ করেছেন। এবার শুরু করা যাক—প্রথমে দেখে নিই [জেনারেটিভ এআই এবং LLM-এর পরিচিতি](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->