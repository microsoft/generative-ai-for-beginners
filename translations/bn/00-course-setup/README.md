# এই কোর্সের সঙ্গে পরিচিতি

আপনি এই কোর্স শুরু করতে যাচ্ছেন এবং জেনারেটিভ এআই দিয়ে কী তৈরি করতে অনুপ্রাণিত হন তা দেখতে আমরা খুবই আনন্দিত!

আপনার সাফল্য নিশ্চিত করতে, এই পাতায় সেটআপের ধাপ, কারিগরি প্রয়োজনীয়তা এবং প্রয়োজন হলে কোথায় সহায়তা পাবেন তা তুলে ধরা হয়েছে।

## সেটআপের ধাপ

এই কোর্স শুরু করতে আপনাকে নিচের ধাপগুলো সম্পন্ন করতে হবে।

প্রথমে বেছে নিন আপনার **মডেল** কোথায় চলবে। আপনার ল্যাপটপে Python চালালেই
পাঠটি স্বয়ংক্রিয়ভাবে অফলাইনে চলে না: ক্লাউডের নমুনাগুলো তখনও অনুরোধ পাঠায়
কনফিগার করা [প্রোভাইডার ও লাইফসাইকেল নির্দেশিকা](./03-providers.md?WT.mc_id=academic-105485-koreyst)
দেখে তারপর মডেল বেছে নিন বা ডেপ্লয়মেন্টের জন্য অর্থ খরচ করুন।

| আপনার লক্ষ্য | শুরুর পথ |
| --- | --- |
| Microsoft Foundry ক্লাউড মডেল ব্যবহার করুন | অনুসরণ করুন [ক্লাউড প্রোভাইডার সেটআপ](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)। প্রতিটি মডেলের জন্য একটি ডেপ্লয়মেন্ট, অনুমোদিত প্রমাণীকরণ পদ্ধতি এবং লাইফসাইকেল যাচাই প্রয়োজন। |
| API key নিষ্ক্রিয় থাকা Foundry রিসোর্স ব্যবহার করুন | ব্যবহার করুন [keyless Lesson 06 Python নমুনা](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) অথবা Lesson 17-এর নিজস্ব সেটআপ। API key-নির্ভর অন্য নমুনাগুলো মানিয়ে নিতে হবে; শুধু CLI-তে সাইন ইন করলে সেগুলোর প্রমাণীকরণ পদ্ধতি বদলায় না। |
| নিজের ডিভাইসে ডাউনলোড করা মডেল পরীক্ষা করুন | অনুসরণ করুন [Foundry Local-এর টেক্সট ডায়াগনস্টিক](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)। এটি ঐচ্ছিক প্রিভিউ যাচাই, ছয় মাসের জন্য অনুমোদিত ক্লাউড ল্যাবের বিকল্প নয়। Codespaces-এর বাইরে, সরাসরি ডিভাইসে এটি চালান। |

### ১. এই Repo ফর্ক করুন

[সম্পূর্ণ রিপোজিটরিটি ফর্ক করুন](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) যাতে কোড পরিবর্তন করতে এবং চ্যালেঞ্জগুলো সম্পন্ন করতে পারেন। এছাড়াও আপনি [স্টার দিতে পারেন (🌟) এই রিপোজিটরিটিকে](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) যাতে এটি ও সংশ্লিষ্ট রিপোজিটরিগুলো সহজে খুঁজে পান।

### ২. একটি codespace তৈরি করুন

কোড চালানোর সময় নির্ভরতা-সংক্রান্ত সমস্যা এড়াতে, আমরা এই কোর্সটি চালানোর জন্য [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

আপনার ফর্কে: **Code -> Codespaces -> New on main**

![একটি codespace তৈরির বোতাম দেখানো ডায়ালগ](../../../translated_images/bn/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### ২.১ OpenAI উদাহরণের জন্য একটি secret যোগ করুন

1. ⚙️ গিয়ার আইকন -> Command Palette-> Codespaces : Manage user secret -> একটি নতুন secret যোগ করুন।
2. নাম OPENAI_API_KEY, আপনার key পেস্ট করে Save করুন।

এর ক্ষেত্রে [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), এই API key-এর ধাপটি বাদ দিন। এর Python ও .NET নমুনাগুলো Foundry project-এ Microsoft Entra ID দিয়ে সাইন ইন করে। Python 3.12+ সহ নির্ভরতা ও পরিবেশ সেটআপের জন্য পাঠটির নিজস্ব নির্দেশনা অনুসরণ করুন (3.14.11 ব্যবহার করার সুপারিশ করা হয়) অথবা .NET 8 SDK বা পরবর্তী সংস্করণ ব্যবহার করুন।

### ৩. এরপর কী?

| আমি চাই…          | যান…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| পাঠ ১ শুরু করতে      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| অফলাইনে কাজ করতে        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| একটি LLM Provider সেটআপ করতে | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হতে | [আমাদের Discord-এ যোগ দিন](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## সমস্যা সমাধান


| সমস্যার লক্ষণ                                   | সমাধান                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| কন্টেইনার বিল্ড আটকে আছে > ১০ মিনিট            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | টার্মিনাল যুক্ত হয়নি; ক্লিক করুন **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI থেকে            | ভুল / মেয়াদোত্তীর্ণ `OPENAI_API_KEY`                                |
| VS Code-এ “Dev container mounting…” দেখাচ্ছে   | ব্রাউজার ট্যাব রিফ্রেশ করুন—কখনও কখনও Codespaces সংযোগ হারিয়ে ফেলে   |
| নোটবুক কার্নেল অনুপস্থিত                   | নোটবুক মেনু ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-ভিত্তিক সিস্টেম:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **সম্পাদনা করুন `.env` ফাইলটি**: খুলুন `.env` ফাইলটি একটি টেক্সট এডিটরে (যেমন VS Code, Notepad++, বা অন্য যেকোনো এডিটর)। ফাইলে নিচের লাইনগুলো যোগ করুন এবং স্থানধারকগুলোর জায়গায় আপনার Microsoft Foundry Models endpoint ও key বসান (দেখুন [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) এগুলো কীভাবে পাবেন):

   > **দ্রষ্টব্য:** ব্যবহার করুন [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) হোস্ট করা মডেলের জন্য। [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) মডেল API key-এর বদলে Microsoft Entra ID ব্যবহার করে; পাঠটির নিজস্ব সেটআপ অনুসরণ করুন।

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ফাইলটি সংরক্ষণ করুন**: পরিবর্তনগুলো সংরক্ষণ করে টেক্সট এডিটর বন্ধ করুন।

5. **ইনস্টল করুন `python-dotenv`**: আগে থেকে ইনস্টল করা না থাকলে, আপনাকে ইনস্টল করতে হবে `python-dotenv` পরিবেশের ভেরিয়েবলগুলো লোড করার প্যাকেজটি `.env` ফাইল থেকে আপনার Python অ্যাপ্লিকেশনে। এটি ইনস্টল করতে পারেন `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **আপনার Python স্ক্রিপ্টে পরিবেশের ভেরিয়েবল লোড করুন**: আপনার Python স্ক্রিপ্টে ব্যবহার করুন `python-dotenv` প্যাকেজটি, যাতে পরিবেশের ভেরিয়েবলগুলো লোড করা যায় `.env` ফাইল থেকে:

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

ব্যস, হয়ে গেছে! আপনি সফলভাবে তৈরি করেছেন `.env` ফাইলটি, Microsoft Foundry Models-এর পরিচয়পত্র যোগ করেছেন এবং সেগুলো আপনার Python অ্যাপ্লিকেশনে লোড করেছেন।

## কম্পিউটারে স্থানীয়ভাবে চালানোর উপায়

স্থানীয়ভাবে Python-এর উদাহরণ চালাতে, [Python 3.14.11 ইনস্টল করুন](https://www.python.org/downloads/release/python-31411/) এবং অনুসরণ করুন [স্থানীয় সেটআপ নির্দেশিকা](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)। কোর্সের ন্যূনতম প্রয়োজন Python 3.12। Lesson 17-এর নির্ভরতা আলাদা; এর .NET বিকল্পের জন্য .NET 8 SDK বা পরবর্তী সংস্করণ প্রয়োজন।

এরপর রিপোজিটরিটি ব্যবহার করতে, আপনাকে ক্লোন করতে হবে:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

সবকিছু চেক আউট হয়ে গেলে, আপনি শুরু করতে পারেন!

## ঐচ্ছিক ধাপ

### Miniconda ইনস্টল করা

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ইনস্টল করার জন্য একটি হালকা ইনস্টলার [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)এবং Python-এর পাশাপাশি কয়েকটি প্যাকেজও।
Conda নিজেই একটি প্যাকেজ ম্যানেজার, যা বিভিন্ন Python পরিবেশ সহজে সেটআপ ও বদল করতে [**ভার্চুয়াল পরিবেশ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) এবং প্যাকেজের মধ্যে সহায়তা করে। এর মাধ্যমে এমন প্যাকেজ ইনস্টল করাও সহজ হয়, যেগুলো পাওয়া যায় না `pip`.

আপনি অনুসরণ করতে পারেন [MiniConda ইনস্টলেশন নির্দেশিকা](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) সেটআপ করার জন্য।

Miniconda ইনস্টল করা হলে, আপনাকে ক্লোন করতে হবে [রিপোজিটরিটি](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (যদি আগে থেকে না করে থাকেন)

প্রদত্ত `.devcontainer/environment.yml` ফাইলটি ব্যবহার করুন। এটি Conda-এর
চ্যানেলে পাওয়া সর্বশেষ Python `defaults` 3.14 প্যাচ সংস্করণ নির্বাচন করে:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-তে Python.org-এর তুলনায় নতুন সংস্করণ পেতে দেরি হতে পারে। Python 3.14.11-এর নির্দিষ্ট সংস্করণটি ব্যবহার করতে,
স্থানীয় Python বিকল্পটি অনুসরণ করুন [স্থানীয় সেটআপ নির্দেশিকায়](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
নিজস্ব requirements ফাইল থাকা পাঠের জন্য আলাদা পরিবেশ তৈরি করুন এবং
SDK-গুলোর স্ট্যাক একসঙ্গে না মিশিয়ে সেই requirements ইনস্টল করুন।

এগুলো সম্পন্ন হলে, নিচের কমান্ডগুলো আপনার কমান্ড লাইনে চালিয়ে Conda পরিবেশ তৈরি করতে পারেন/টার্মিনালে

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

দেখুন [Conda পরিবেশ নির্দেশিকা](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) কোনো সমস্যায় পড়লে।

### Python support extension-সহ Visual Studio Code ব্যবহার

আমরা ব্যবহারের সুপারিশ করি [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) এডিটরটি এবং [Python support extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) এই কোর্সের জন্য ইনস্টল করে নিতে পারেন। তবে এটি নিছক সুপারিশ, বাধ্যতামূলক শর্ত নয়

> **দ্রষ্টব্য**: VS Code-এ কোর্স রিপোজিটরিটি খুললে, আপনি প্রকল্পটি একটি কন্টেইনারের মধ্যে সেটআপ করার বিকল্প পাবেন। কারণ কোর্স রিপোজিটরিতে রয়েছে [বিশেষ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ডিরেক্টরি। এ বিষয়ে পরে আরও বলা হবে।

> **দ্রষ্টব্য**: রিপোজিটরিটি ক্লোন করে VS Code-এ খুললে, এটি স্বয়ংক্রিয়ভাবে Python support extension ইনস্টল করার পরামর্শ দেবে।

> **দ্রষ্টব্য**: VS Code যদি রিপোজিটরিটি কন্টেইনারে আবার খোলার পরামর্শ দেয়, তাহলে সেই অনুরোধ প্রত্যাখ্যান করুন, যাতে স্থানীয়ভাবে ইনস্টল করা Python সংস্করণ ব্যবহার করতে পারেন।

### ব্রাউজারে Jupyter ব্যবহার

আপনি প্রকল্পে কাজ করতে পারেন [Jupyter পরিবেশে](https://jupyter.org?WT.mc_id=academic-105485-koreyst) সরাসরি ব্রাউজারের মধ্যেই। ক্লাসিক Jupyter এবং [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) দুটিতেই স্বয়ংসম্পূর্ণ কোড, কোড হাইলাইটিং ইত্যাদি সুবিধাসহ বেশ স্বাচ্ছন্দ্যময় উন্নয়ন পরিবেশ পাওয়া যায়।

স্থানীয়ভাবে Jupyter চালু করতে, টার্মিনালে যান/কমান্ড লাইনে কোর্সের ডিরেক্টরিতে যান এবং চালান:

```bash
jupyter notebook
```

অথবা

```bash
jupyterhub
```

এতে একটি Jupyter instance চালু হবে এবং সেটিতে প্রবেশের URL কমান্ড লাইন উইন্ডোতে দেখানো হবে।

URL-এ প্রবেশ করলে, কোর্সের রূপরেখা দেখতে পাবেন এবং যেকোনো `*.ipynb` ফাইলে যেতে পারবেন। যেমন, `08-building-search-applications/python/oai-solution.ipynb`.

### কন্টেইনারে চালানো

কম্পিউটার বা Codespace-এ সবকিছু সেটআপ করার বিকল্প হিসেবে আপনি ব্যবহার করতে পারেন [কন্টেইনার](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)। কোর্স রিপোজিটরির বিশেষ `.devcontainer` ফোল্ডারটির সাহায্যে VS Code প্রকল্পটি একটি কন্টেইনারের মধ্যে সেটআপ করতে পারে। Codespaces-এর বাইরে এটি করতে Docker ইনস্টল করতে হবে, আর সত্যি বলতে এতে কিছুটা পরিশ্রম আছে; তাই কন্টেইনার নিয়ে কাজের অভিজ্ঞতা আছে এমন ব্যক্তিদেরই আমরা এটি ব্যবহারের সুপারিশ করি।

GitHub Codespaces ব্যবহার করার সময় API key সুরক্ষিত রাখার অন্যতম সেরা উপায় হলো Codespace Secrets ব্যবহার করা। আরও জানতে অনুসরণ করুন [Codespaces secrets ব্যবস্থাপনা](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) নির্দেশিকাটি।


## পাঠ ও কারিগরি প্রয়োজনীয়তা

এই কোর্সে জেনারেটিভ এআইয়ের ধারণা ব্যাখ্যা করা “Learn” পাঠ এবং হাতে-কলমে কোডের উদাহরণসহ “Build” পাঠ রয়েছে—যেখানে সম্ভব, **Python** ও **TypeScript** —দুই ভাষাতেই।

অনেক কোডিং পাঠে Microsoft Foundry-তে Azure OpenAI ব্যবহার করা হয়। আপনার প্রয়োজন একটি Azure
সাবস্ক্রিপশন, উপযুক্ত মডেল ডেপ্লয়মেন্ট এবং নমুনাটিতে সমর্থিত প্রমাণীকরণ পদ্ধতি।
মডেলের অ্যাক্সেস, অঞ্চল, কোটা ও লাইফসাইকেল ভিন্ন হতে পারে। অনুসরণ করুন
[প্রোভাইডার সেটআপ নির্দেশিকা](./03-providers.md?WT.mc_id=academic-105485-koreyst) এবং
ধরে নেবেন না যে প্রতিটি রিসোর্সে API key ব্যবহার করা যাবে, কিংবা ক্যাটালগের প্রতিটি মডেল ডেপ্লয় করা সম্ভব।

প্রতিটি কোডিং পাঠে আরও রয়েছে একটি `README.md` ফাইল, যেখানে কিছু না চালিয়েই কোড ও আউটপুট দেখা যায়।

## প্রথমবার Azure OpenAI Service ব্যবহার

আপনি যদি প্রথমবার Azure OpenAI service ব্যবহার করেন, তাহলে কীভাবে [Azure OpenAI Service রিসোর্স তৈরি ও ডেপ্লয় করতে হয়, সে বিষয়ে এই নির্দেশিকা অনুসরণ করুন।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## প্রথমবার OpenAI API ব্যবহার

আপনি যদি প্রথমবার OpenAI API ব্যবহার করেন, তাহলে কীভাবে [ইন্টারফেস তৈরি ও ব্যবহার করতে হয়, সে বিষয়ে নির্দেশিকাটি অনুসরণ করুন।](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হোন

আমাদের অফিসিয়াল [AI Community Discord সার্ভারে](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হওয়ার জন্য আমরা চ্যানেল তৈরি করেছি। সমমনা উদ্যোক্তা, নির্মাতা, শিক্ষার্থী এবং জেনারেটিভ এআইয়ে নিজেদের দক্ষতা বাড়াতে আগ্রহী সবার সঙ্গে যোগাযোগের এটি দারুণ উপায়।

[![Discord চ্যানেলে যোগ দিন](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

শিক্ষার্থীদের সহায়তা করতে প্রকল্প দলও এই Discord সার্ভারে থাকবে।

## অবদান রাখুন

এই কোর্সটি একটি ওপেন-সোর্স উদ্যোগ। উন্নতির সুযোগ বা কোনো সমস্যা চোখে পড়লে, অনুগ্রহ করে তৈরি করুন [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) অথবা নথিভুক্ত করুন [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

প্রকল্প দল সব অবদানের অগ্রগতি দেখবে। ওপেন সোর্সে অবদান রাখা জেনারেটিভ এআইয়ে আপনার পেশাজীবন গড়ে তোলার দারুণ উপায়।

অধিকাংশ অবদানের জন্য আপনাকে Contributor License Agreement-এ সম্মতি জানাতে হবে (CLA) এতে ঘোষণা করা হয় যে আপনার অবদান ব্যবহারের অধিকার আপনাকে দেওয়ার ক্ষমতা রয়েছে এবং আপনি সত্যিই আমাদের সেই অধিকার দিচ্ছেন। বিস্তারিত জানতে দেখুন [CLA, Contributor License Agreement ওয়েবসাইট](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

গুরুত্বপূর্ণ: এই রিপোজিটরির লেখা অনুবাদ করার সময় অনুগ্রহ করে মেশিন অনুবাদ ব্যবহার করবেন না। আমরা কমিউনিটির মাধ্যমে অনুবাদ যাচাই করব, তাই কেবল সেই ভাষাতেই অনুবাদে স্বেচ্ছাসেবী হোন যে ভাষায় আপনি দক্ষ।

আপনি Pull Request জমা দিলে, CLA-bot স্বয়ংক্রিয়ভাবে নির্ধারণ করবে আপনার CLA জমা দেওয়া প্রয়োজন কি না এবং PR-টিকে যথাযথভাবে চিহ্নিত করবে (যেমন, লেবেল বা মন্তব্য দিয়ে)। বটের দেওয়া নির্দেশনাগুলো অনুসরণ করলেই হবে। আমাদের CLA ব্যবহার করে এমন সব রিপোজিটরিতে এটি আপনাকে একবারই করতে হবে।

এই প্রকল্পে গৃহীত হয়েছে [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)। আরও জানতে Code of Conduct-এর প্রায়শই জিজ্ঞাসিত প্রশ্নাবলি পড়ুন অথবা যোগাযোগ করুন [Email opencode](mailto:opencode@microsoft.com) অতিরিক্ত কোনো প্রশ্ন বা মতামত থাকলে।

## চলুন শুরু করি

এখন যেহেতু আপনি এই কোর্সটি সম্পন্ন করার জন্য প্রয়োজনীয় ধাপগুলো শেষ করেছেন, চলুন শুরু করা যাক [জেনারেটিভ এআই এবং এলএলএমের পরিচিতি দিয়ে](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->