# এই কোর্সটি শুরু করুন

আপনি এই কোর্সটি শুরু করবেন এবং জেনারেটিভ এআই দিয়ে কী তৈরি করতে অনুপ্রাণিত হন তা দেখবেন ভেবে আমরা খুবই আনন্দিত!

আপনার সাফল্য নিশ্চিত করতে, এই পৃষ্ঠায় সেটআপের ধাপ, প্রযুক্তিগত প্রয়োজনীয়তা এবং প্রয়োজনে কোথায় সাহায্য পাবেন তা তুলে ধরা হয়েছে।

## সেটআপের ধাপসমূহ

এই কোর্সটি শুরু করতে আপনাকে নিচের ধাপগুলো সম্পন্ন করতে হবে।

### ১. এই রিপোটি Fork করুন

[সম্পূর্ণ রিপোটি Fork করুন](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) নিজের GitHub অ্যাকাউন্টে, যাতে আপনি কোড পরিবর্তন করতে এবং চ্যালেঞ্জগুলো সম্পন্ন করতে পারেন। আপনি চাইলে [স্টারও দিতে পারেন (🌟) এই রিপোটিকে](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) যাতে এটি এবং সম্পর্কিত রিপোগুলো সহজে খুঁজে পান।

### ২. একটি codespace তৈরি করুন

কোড চালানোর সময় নির্ভরতা-সংক্রান্ত সমস্যা এড়াতে, আমরা এই কোর্সটি চালানোর জন্য [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

আপনার fork-এ: **Code -> Codespaces -> New on main**

![codespace তৈরি করার বোতাম দেখানো ডায়ালগ](../../../translated_images/bn/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### ২.১ OpenAI উদাহরণের জন্য একটি secret যোগ করুন

1. ⚙️ গিয়ার আইকন -> Command Pallete-> Codespaces : Manage user secret -> একটি নতুন secret যোগ করুন।
2. নাম OPENAI_API_KEY, আপনার key পেস্ট করুন, তারপর Save করুন।

এর জন্য [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)এই API key-এর ধাপটি বাদ দিন। এর Python ও .NET নমুনাগুলো Foundry project-এর সঙ্গে Microsoft Entra ID সাইন-ইন ব্যবহার করে। Python 3.12+ সহ lesson-এর নিজস্ব নির্ভরতা ও পরিবেশ সেটআপ অনুসরণ করুন (3.14.11 প্রস্তাবিত) অথবা .NET 8 SDK বা পরবর্তী সংস্করণ।

### ৩. এরপর কী?

| আমি চাই…          | যান…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lesson 1 শুরু করুন      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| অফলাইনে কাজ করুন        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| একটি LLM Provider সেটআপ করুন | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হোন | [আমাদের Discord-এ যোগ দিন](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## সমস্যা সমাধান


| সমস্যার লক্ষণ                                   | সমাধান                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| কনটেইনার বিল্ড আটকে আছে > ১০ মিনিট            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Terminal সংযুক্ত হয়নি; ক্লিক করুন **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI থেকে            | ভুল / মেয়াদোত্তীর্ণ `OPENAI_API_KEY`                                |
| VS Code-এ “Dev container mounting…” দেখায়   | ব্রাউজার ট্যাব রিফ্রেশ করুন—Codespaces-এর সংযোগ মাঝেমধ্যে বিচ্ছিন্ন হয়ে যায়   |
| Notebook kernel অনুপস্থিত                   | Notebook মেনু ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-ভিত্তিক সিস্টেম:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **সম্পাদনা করুন `.env` ফাইলটি**: খুলুন `.env` ফাইলটি একটি টেক্সট এডিটরে (যেমন, VS Code, Notepad++ বা অন্য যেকোনো এডিটর). ফাইলটিতে নিচের লাইনগুলো যোগ করুন এবং প্লেসহোল্ডারগুলোর বদলে আপনার আসল Microsoft Foundry Models endpoint ও key বসান (দেখুন [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) এগুলো কীভাবে পাবেন):

   > **দ্রষ্টব্য:** ব্যবহার করুন [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) হোস্ট করা মডেলের জন্য। [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) মডেলের API key-এর বদলে Microsoft Entra ID ব্যবহার করে; lesson-এ দেওয়া সেটআপ অনুসরণ করুন।

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ফাইলটি সংরক্ষণ করুন**: পরিবর্তনগুলো সংরক্ষণ করে টেক্সট এডিটরটি বন্ধ করুন।

5. **ইনস্টল করুন `python-dotenv`**: আগে থেকে ইনস্টল করা না থাকলে, আপনাকে ইনস্টল করতে হবে `python-dotenv` প্যাকেজটি, যা পরিবেশের ভেরিয়েবলগুলো `.env` ফাইল থেকে আপনার Python অ্যাপ্লিকেশনে লোড করে। এটি ইনস্টল করতে পারেন `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **আপনার Python স্ক্রিপ্টে পরিবেশের ভেরিয়েবল লোড করুন**: আপনার Python স্ক্রিপ্টে ব্যবহার করুন `python-dotenv` প্যাকেজটি, যা পরিবেশের ভেরিয়েবলগুলো `.env` ফাইল থেকে লোড করে:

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

ব্যস, হয়ে গেল! আপনি সফলভাবে তৈরি করেছেন একটি `.env` ফাইল, এতে আপনার Microsoft Foundry Models-এর পরিচয়পত্র যোগ করেছেন এবং সেগুলো আপনার Python অ্যাপ্লিকেশনে লোড করেছেন।

## আপনার কম্পিউটারে স্থানীয়ভাবে কীভাবে চালাবেন

Python-এর উদাহরণগুলো স্থানীয়ভাবে চালাতে, [Python 3.14.11 ইনস্টল করুন](https://www.python.org/downloads/release/python-31411/) এবং [স্থানীয় সেটআপ নির্দেশিকা](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)অনুসরণ করুন। কোর্সের জন্য ন্যূনতম সংস্করণ Python 3.12। Lesson 17-এর নিজস্ব নির্ভরতা রয়েছে; এর .NET বিকল্পের জন্য .NET 8 SDK বা পরবর্তী সংস্করণ প্রয়োজন।

এরপর রিপোজিটরিটি ব্যবহার করতে হলে, আপনাকে এটি clone করতে হবে:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

সবকিছু checkout করা হয়ে গেলে, আপনি শুরু করতে পারেন!

## ঐচ্ছিক ধাপসমূহ

### Miniconda ইনস্টল করা

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ইনস্টল করার জন্য একটি হালকা ইনস্টলার [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python এবং আরও কয়েকটি প্যাকেজ।
Conda নিজেই একটি প্যাকেজ ম্যানেজার, যা বিভিন্ন Python [**ভার্চুয়াল পরিবেশ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ও প্যাকেজ সেটআপ এবং সেগুলোর মধ্যে পরিবর্তন করা সহজ করে। এর মাধ্যমে এমন প্যাকেজ ইনস্টল করাও সুবিধাজনক, যেগুলো পাওয়া যায় না `pip`.

আপনি অনুসরণ করতে পারেন [MiniConda ইনস্টলেশন নির্দেশিকা](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) সেটআপ করার জন্য।

Miniconda ইনস্টল করা হলে, আপনাকে clone করতে হবে [রিপোজিটরিটি](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (আগে না করে থাকলে)

প্রদত্ত `.devcontainer/environment.yml` ফাইলটি ব্যবহার করুন। এটি Conda-এর
চ্যানেলে উপলভ্য সর্বশেষ Python `defaults` 3.14 প্যাচ সংস্করণ নির্বাচন করে:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-তে Python.org-এর তুলনায় নতুন সংস্করণ আসতে দেরি হতে পারে। Python 3.14.11-এর নির্দিষ্ট সংস্করণ ব্যবহার করতে,
এর স্থানীয় Python বিকল্পটি অনুসরণ করুন [স্থানীয় সেটআপ নির্দেশিকায়](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
নিজস্ব requirements ফাইল থাকা কোনো lesson-এর জন্য, আলাদা পরিবেশ তৈরি করুন এবং
SDK স্ট্যাকগুলো একসঙ্গে না মিশিয়ে সেই requirements ইনস্টল করুন।

এ কাজটি হয়ে গেলে, কমান্ড লাইনে নিচের কমান্ডগুলো চালিয়ে আপনার Conda পরিবেশ তৈরি করতে পারেন/টার্মিনালে

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

দেখুন [Conda পরিবেশ নির্দেশিকা](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) কোনো সমস্যায় পড়লে।

### Python support extension-সহ Visual Studio Code ব্যবহার করা

আমরা ব্যবহারের পরামর্শ দিই [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) এডিটরটি, যার সঙ্গে [Python support extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) এই কোর্সের জন্য ইনস্টল করা থাকবে। তবে এটি কেবল একটি সুপারিশ, বাধ্যতামূলক শর্ত নয়

> **দ্রষ্টব্য**: VS Code-এ কোর্স রিপোজিটরিটি খুললে, আপনি প্রজেক্টটি একটি কনটেইনারের মধ্যে সেটআপ করতে পারবেন। এর কারণ হলো [বিশেষ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ডিরেক্টরিটি কোর্স রিপোজিটরির মধ্যে রয়েছে। এ বিষয়ে পরে আরও বলা হবে।

> **দ্রষ্টব্য**: VS Code-এ ডিরেক্টরিটি clone করে খুললে, এটি স্বয়ংক্রিয়ভাবে Python support extension ইনস্টল করার পরামর্শ দেবে।

> **দ্রষ্টব্য**: VS Code যদি রিপোজিটরিটি কনটেইনারে আবার খোলার পরামর্শ দেয়, তাহলে স্থানীয়ভাবে ইনস্টল করা Python সংস্করণ ব্যবহার করতে অনুরোধটি প্রত্যাখ্যান করুন।

### ব্রাউজারে Jupyter ব্যবহার করা

আপনি প্রজেক্টটি নিয়ে কাজ করতে পারেন [Jupyter পরিবেশ](https://jupyter.org?WT.mc_id=academic-105485-koreyst) সরাসরি ব্রাউজারে। ক্লাসিক Jupyter এবং [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) —দুটিই স্বয়ংক্রিয়ভাবে সম্পূর্ণ করা, কোড হাইলাইট করার মতো সুবিধাসহ বেশ চমৎকার ডেভেলপমেন্ট পরিবেশ দেয়।

স্থানীয়ভাবে Jupyter চালু করতে, টার্মিনালে যান/কমান্ড লাইনে কোর্স ডিরেক্টরিতে গিয়ে চালান:

```bash
jupyter notebook
```

অথবা

```bash
jupyterhub
```

এতে একটি Jupyter instance চালু হবে এবং সেটিতে প্রবেশের URL কমান্ড লাইনের উইন্ডোতে দেখানো হবে।

URL-এ গেলে, আপনি কোর্সের সূচিপত্র দেখতে পাবেন এবং যেকোনো `*.ipynb` ফাইলে যেতে পারবেন। উদাহরণস্বরূপ, `08-building-search-applications/python/oai-solution.ipynb`.

### কনটেইনারে চালানো

কম্পিউটার বা Codespace-এ সবকিছু সেটআপ করার বিকল্প হিসেবে, আপনি ব্যবহার করতে পারেন একটি [কনটেইনার](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)। বিশেষ `.devcontainer` ফোল্ডারটি কোর্স রিপোজিটরির মধ্যে থাকায় VS Code প্রজেক্টটি কনটেইনারের মধ্যে সেটআপ করতে পারে। Codespaces-এর বাইরে এটি করতে Docker ইনস্টল করতে হবে; সত্যি বলতে, এতে বেশ কিছু কাজ জড়িত। তাই কনটেইনার ব্যবহারে অভিজ্ঞদের জন্যই আমরা এটি সুপারিশ করি।

GitHub Codespaces ব্যবহার করার সময় আপনার API key সুরক্ষিত রাখার সেরা উপায়গুলোর একটি হলো Codespace Secrets ব্যবহার করা। আরও জানতে অনুসরণ করুন [Codespaces secrets ব্যবস্থাপনা](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) নির্দেশিকাটি।


## পাঠ এবং প্রযুক্তিগত প্রয়োজনীয়তা

কোর্সে রয়েছে জেনারেটিভ এআইয়ের ধারণা ব্যাখ্যা করা “Learn” পাঠ এবং হাতে-কলমে কোডের উদাহরণসহ “Build” পাঠ—দুটিতেই **Python** এবং **TypeScript** যেখানে সম্ভব।

কোডিংয়ের পাঠগুলোতে আমরা Microsoft Foundry-তে Azure OpenAI ব্যবহার করি। আপনার একটি Azure সাবস্ক্রিপশন ও API key লাগবে। অ্যাক্সেস উন্মুক্ত—কোনো আবেদন প্রয়োজন নেই—তাই আপনি [একটি Microsoft Foundry resource তৈরি করে একটি মডেল ডেপ্লয় করতে পারেন](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) আপনার endpoint ও key পেতে।

প্রতিটি কোডিং পাঠে আরও রয়েছে একটি `README.md` ফাইল, যেখানে কিছু না চালিয়েই কোড ও আউটপুট দেখতে পারবেন।

## প্রথমবার Azure OpenAI Service ব্যবহার করা

আপনি যদি প্রথমবার Azure OpenAI service নিয়ে কাজ করেন, তাহলে কীভাবে [Azure OpenAI Service resource তৈরি ও ডেপ্লয় করতে হয়, সে বিষয়ে এই নির্দেশিকাটি অনুসরণ করুন।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## প্রথমবার OpenAI API ব্যবহার করা

আপনি যদি প্রথমবার OpenAI API ব্যবহার করেন, তাহলে কীভাবে [Interface তৈরি ও ব্যবহার করতে হয়, সে বিষয়ে নির্দেশিকাটি অনুসরণ করুন।](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হোন

আমাদের অফিসিয়াল [AI Community Discord server-এ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) অন্য শিক্ষার্থীদের সঙ্গে দেখা করার জন্য আমরা চ্যানেল তৈরি করেছি। সমমনাদের সঙ্গে—উদ্যোক্তা, নির্মাতা, শিক্ষার্থী এবং জেনারেটিভ এআইয়ে দক্ষতা বাড়াতে আগ্রহী যে কারও সঙ্গে—যোগাযোগ গড়ে তোলার এটি দারুণ উপায়।

[![Discord চ্যানেলে যোগ দিন](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

প্রজেক্ট টিমও এই Discord server-এ থাকবে, শিক্ষার্থীদের সাহায্য করার জন্য।

## অবদান রাখুন

এই কোর্সটি একটি ওপেন-সোর্স উদ্যোগ। উন্নতির কোনো ক্ষেত্র বা সমস্যা চোখে পড়লে, অনুগ্রহ করে তৈরি করুন একটি [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) অথবা জানান একটি [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

প্রজেক্ট টিম সব অবদানের অগ্রগতি দেখবে। ওপেন সোর্সে অবদান রাখা জেনারেটিভ এআইয়ে আপনার পেশাজীবন গড়ে তোলার একটি চমৎকার উপায়।

বেশিরভাগ অবদানের জন্য Contributor License Agreement-এ সম্মতি জানাতে হয় (CLA) —যেখানে ঘোষণা করতে হয় যে আপনার অবদানের অধিকার আপনার রয়েছে এবং আপনি আমাদের সেই অবদান ব্যবহারের অধিকার দিচ্ছেন। বিস্তারিত জানতে দেখুন [CLA, Contributor License Agreement ওয়েবসাইট](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

গুরুত্বপূর্ণ: এই রিপোতে লেখা অনুবাদ করার সময়, অনুগ্রহ করে মেশিন অনুবাদ ব্যবহার করবেন না। আমরা কমিউনিটির মাধ্যমে অনুবাদ যাচাই করব, তাই যে ভাষায় আপনি দক্ষ, কেবল সেসব ভাষার অনুবাদে স্বেচ্ছাসেবী হোন।

আপনি pull request জমা দিলে, CLA-bot স্বয়ংক্রিয়ভাবে নির্ধারণ করবে আপনার CLA জমা দেওয়া প্রয়োজন কি না এবং সে অনুযায়ী PR-এ চিহ্ন যোগ করবে (যেমন, label, comment)। বটের দেওয়া নির্দেশনা অনুসরণ করলেই হবে। আমাদের CLA ব্যবহার করা সব রিপোজিটরিতে এটি আপনাকে একবারই করতে হবে।

এই প্রজেক্টে গ্রহণ করা হয়েছে [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)। আরও তথ্যের জন্য Code of Conduct FAQ পড়ুন অথবা যোগাযোগ করুন [Email opencode](mailto:opencode@microsoft.com) অতিরিক্ত প্রশ্ন বা মন্তব্য থাকলে।

## চলুন শুরু করি

এই কোর্সটি সম্পন্ন করার জন্য প্রয়োজনীয় ধাপগুলো শেষ করেছেন; এখন চলুন শুরু করি [জেনারেটিভ এআই ও LLM সম্পর্কে পরিচিতি দিয়ে।](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->