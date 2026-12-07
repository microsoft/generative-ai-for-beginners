# পরিবর্তন তালিকা

Generative AI for Beginners পাঠ্যক্রমের সব উল্লেখযোগ্য পরিবর্তন এই ফাইলে নথিভুক্ত করা হয়েছে।

বিন্যাসটি ভিত্তি করে তৈরি [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)-এর ওপর। যেহেতু এটি একটি
সংস্করণভিত্তিক সফটওয়্যার প্যাকেজের বদলে শিক্ষামূলক পাঠ্যক্রম, তাই এন্ট্রিগুলো তারিখ অনুযায়ী সাজানো হয়েছে।

## [2026-12-04] — Lesson 17-এর এজেন্ট ডেভেলপমেন্ট হালনাগাদ

### পরিবর্তিত

- Microsoft Agent Framework-কে Lesson 17-এর প্রধান ফ্রেমওয়ার্ক করা হয়েছে; পুরোনো
  executor ও গবেষণা-প্রকল্পের টিউটোরিয়ালগুলোর বদলে Foundry Models, পরিচালিত এজেন্টের
  জীবনচক্র, টুলের অনুমতি, পর্যবেক্ষণযোগ্যতা এবং একটি শিক্ষা-স্টার্টআপের কর্মপ্রবাহ যোগ করা হয়েছে।
- Entra ID, টাইপযুক্ত টুল
  ও সংরক্ষিত সেশন ব্যবহার করে নির্দিষ্ট সংস্করণে পিন করা Python 3.11+ নমুনা এবং সমতুল্য .NET নমুনা যোগ করা হয়েছে; শেয়ার করা সেটআপ নির্দেশনা ও ছবির বিকল্প পাঠ হালনাগাদ করা হয়েছে।
- কর্মপ্রবাহের মাধ্যমে পুনরায় তৈরির জন্য জেনারেট করা অনুবাদ ও ছবির মেটাডেটা চিহ্নিত করা হয়েছে;
  অনূদিত ফাইলগুলো অপরিবর্তিত রয়েছে।

## [2026-11-03] — অবসরপ্রাপ্ত Azure AI Inference SDK থেকে স্থানান্তর

### পরিবর্তিত

- বিটা `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK
  [2026-08-26 তারিখে অবসরপ্রাপ্ত হয়েছে](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Lesson 04, 06, 07, 08, 11 এবং 21-এর Microsoft Foundry Models নমুনাগুলো (`githubmodels-*` এবং
  `js-githubmodels`) এখন স্থিতিশীল `openai` SDK ব্যবহার করে Foundry `/openai/v1/` এন্ডপয়েন্টের সঙ্গে:
  `client.responses.create()` এর জন্য `gpt-5-mini`, এবং `client.chat.completions.create()` এর জন্য
  Llama `temperature` ডেমো ও lesson 21-এর Llama মডেলগুলোতে। Lesson 11-এর JS টুল-কলিং নমুনা এখন ব্যবহার করে
  Responses API `function_call` / `function_call_output` আইটেম।
- `AZURE_INFERENCE_ENDPOINT` এখন Foundry রিসোর্সের বেস URL
  (`https://<resource-name>.services.ai.azure.com`, কোনো `/models` প্রত্যয় নেই); নমুনাগুলো শেষে যোগ করে `/openai/v1/`.
- সরানো হয়েছে `azure-ai-inference` থেকে `requirements.txt`, `pyproject.toml`, এবং dev container-এর
  পরিবেশ থেকে, এবং `@azure-rest/ai-inference` / `@azure/core-auth` রুট ও
  `js-githubmodels` `package.json` ফাইলগুলো থেকে। Python-এর `openai` ন্যূনতম সংস্করণ বাড়িয়ে করা হয়েছে `>=1.66.0` (Responses API).

## [2026-07-16] — কনটেন্ট যাচাই + Lesson 09-এর ছবির অ্যাসেট

### পরিবর্তিত

- **Lesson 10 (লো-কোড AI অ্যাপ):** দুটি অবসরপ্রাপ্ত `docs.microsoft.com/powerapps/...` Dataverse
  লিংক বর্তমান লিংক দিয়ে হালনাগাদ করা হয়েছে `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (সক্রিয় বলে যাচাই করা হয়েছে).
- **Lesson 17 (AI এজেন্ট):** একটি পুরোনো মডেলের উদাহরণ আধুনিক করা হয়েছে (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) এবং Agent Framework নমুনায় একটি প্লেসহোল্ডার ডিপ্লয়মেন্টের নাম হালনাগাদ করা হয়েছে
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **রুট `README.md`:** অনুপস্থিত `?WT.mc_id=academic-105485-koreyst` ট্র্যাকিং ID যোগ করা হয়েছে
  *Microsoft for Startups* লিংকে।
- **Lesson 09-এর ছবির অ্যাসেট** পুনরায় তৈরি করা হয়েছে `gpt-image` মডেল দিয়ে: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, এবং
  `images/startup.png` (সম্পাদনার উদাহরণের আগের/পরের জোড়াটি তৈরি করা হয়েছে বাস্তব
  `client.images.edit` কলের মাধ্যমে, একটি জেনারেট করা মাস্ক ব্যবহার করে).

### যাচাই করা হয়েছে

- Lesson 01, 03, 05, 12, 14 এবং 16-এর README অডিট করা হয়েছে — সবই হালনাগাদ (সঠিক Microsoft Foundry
  নাম ও লিংক); কোনো পরিবর্তনের প্রয়োজন নেই।
- রিপোজিটরিতে থাকা 41টি Markdown ফাইলের সবগুলোতে পূর্ণ Markdown যাচাই চালানো হয়েছে (অনুবাদ বাদে) যাচাই করা হয়েছে
  অবচলিত ডকুমেন্ট পাথ, `/en-us/` Microsoft লোকেল, পুরোনো পণ্য/মডেলের নাম, অনুপস্থিত ট্র্যাকিং
  ID এবং ভাঙা আপেক্ষিক লিংক/ছবি। শুধু একটি *Microsoft for Startups* ট্র্যাকিং-ID ঘাটতি
  সংশোধনযোগ্য ছিল; বাকি সব চিহ্নিত বিষয় মিথ্যা সতর্কতা বলে নিশ্চিত হয়েছে (স্বয়ংক্রিয়ভাবে তৈরি অনুবাদের লিংক,
  মন্তব্যে রাখা প্লেসহোল্ডার এবং তৃতীয় পক্ষের `/en/` কাঠামোগত URL).

## [2026-07-15] — Lesson 09 (ছবি-ভিত্তিক অ্যাপ্লিকেশন) GPT Image Models-এর জন্য পুনর্লিখন

### পরিবর্তিত

- **Lesson 09 "ছবি জেনারেশনের অ্যাপ্লিকেশন তৈরি"** পুনর্লিখন করা হয়েছে বর্তমান **`gpt-image`**
  মডেল পরিবারের ভিত্তিতে (ডিফল্ট **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` এছাড়াও সাধারণভাবে উপলভ্য), এর মাধ্যমে পুরোনো
  DALL·E 2/3-এর কনটেন্ট প্রতিস্থাপন করা হয়েছে। প্রধান সংশোধনগুলো:
  - `gpt-image` মডেলগুলো ছবি ফেরত দেয় **base64 হিসেবে (`b64_json`)**, URL হিসেবে নয়। সব নমুনা হালনাগাদ করা হয়েছে
    `base64.b64decode(...)` ডাউনলোড করার বদলে `url` ব্যবহার করে `requests`.
  - ইমেজ API সংস্করণ বাড়িয়ে করা হয়েছে `2025-04-01-preview`.
  - বানানো "temperature" বিভাগটি প্রতিস্থাপন করা হয়েছে (ইমেজ মডেল গ্রহণ করে না `temperature`) এবং
    শুধু DALL·E-2-এর জন্য প্রযোজ্য ছবির **ভ্যারিয়েশন** সংক্রান্ত কনটেন্ট প্রতিস্থাপন করে একটি **ছবি সম্পাদনা** (মাস্ক/ইনপেইন্টিং) বিভাগ যোগ করা হয়েছে।
  - হালনাগাদ করা হয়েছে `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, উভয়
    অ্যাসাইনমেন্ট নোটবুক (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), এবং .NET `.dib` নোটবুক।

### সরানো হয়েছে

- অপ্রচলিত `python/aoai-app-variation.py` এবং `python/oai-app-variation.py` নমুনাগুলো মুছে ফেলা হয়েছে
  (`images.create_variation` শুধু DALL·E-2-এর জন্য প্রযোজ্য এবং এটি সমর্থন করে না `gpt-image`).
- সরানো temperature-তুলনা বিভাগের সঙ্গে যুক্ত 4টি অব্যবহৃত ছবির অ্যাসেট মুছে ফেলা হয়েছে
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- অপ্রয়োজনীয় `requests` নির্ভরতা lesson-এর Python নমুনা ও প্রয়োজনীয়তার তালিকা থেকে সরানো হয়েছে।

### যাচাই করা হয়েছে

- চালানো হয়েছে `aoai-app.py` একটি ডিপ্লয় করা `gpt-image-1.5` মডেলের বিরুদ্ধে শুরু থেকে শেষ পর্যন্ত, এবং base64
  ডিকোড/সংরক্ষণের প্রবাহে একটি PNG তৈরি হয় বলে নিশ্চিত করা হয়েছে। নোটবুকগুলো বৈধ JSON বলে নিশ্চিত করা হয়েছে।

## [2026-07-14] — ডিফল্ট মডেল হালনাগাদ + রিজনিং মডেলের নির্দেশনা

### পরিবর্তিত

- **ডিফল্ট চ্যাট মডেল `gpt-4o-mini` → `gpt-5-mini`** পাঠ্যক্রমের চালনাযোগ্য নমুনা,
  ডকুমেন্ট ও কনফিগারেশনজুড়ে পরিবর্তন করা হয়েছে। মডেলের জীবনচক্রের অবস্থার কারণে এটি করা হয়েছে: Microsoft Foundry-তে,
  `gpt-4o-mini` (2026-10-01 তারিখে অবসর নেবে) এবং সম্পূর্ণ `gpt-4.1` পরিবার (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, 2026-10-14 তারিখে অবসর নেবে) অবস্থায় রয়েছে **অবচলিত হচ্ছে**, অন্যদিকে **GPT-5 পরিবার
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) সাধারণভাবে উপলভ্য** (2027-02-06 তারিখে অবসর নেবে)। হালনাগাদ করা হয়েছে:
  - `.env.copy`, `00-course-setup/03-providers.md` (প্রস্তাবিত ডিপ্লয়মেন্ট ও `az cognitiveservices`
    ডিপ্লয় কমান্ড), এবং lesson 04, 06, 07 ও 15-এর README।
  - Lesson 06-এর Python নমুনা (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) এবং lesson 08-এর স্ক্রিপ্ট।
  - TypeScript / Lesson 06, 07 ও 11-এর JavaScript নমুনা এবং `.dib` .NET নোটবুক
    lesson 06 ও 07-এর জন্য।
  - Lesson 04, 06, 07 ও 11-এর অ্যাসাইনমেন্ট নোটবুক (কোড সেল), পাশাপাশি `shared/python/api_utils.py`
    ডকস্ট্রিং উদাহরণ।
- **রিজনিং মডেলের প্যারামিটার নির্দেশনা (নতুন).** `gpt-5-mini` একটি *রিজনিং* মডেল: এটি **করে না**
  সমর্থন `temperature`/`top_p`, এবং ব্যবহার করে `max_completion_tokens` (চ্যাট কমপ্লিশন) /
  `max_output_tokens` (Responses API) এর পরিবর্তে `max_tokens`। সে অনুযায়ী:
  - সরানো হয়েছে `temperature`/`top_p`/`max_tokens` যেসব নমুনায় এখন ডিফল্ট হিসেবে ব্যবহৃত হয় সেগুলো থেকে `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, lesson 15-এর RAG README).
  - একটি **"রিজনিং মডেল ব্যবহার করে না `temperature`"** নোট lesson 06-এ যোগ করা হয়েছে, যাতে ব্যাখ্যা করা হয়েছে যে
    রিজনিং মডেলকে পরিচালনা করা হয় **প্রম্পট ইঞ্জিনিয়ারিং + রিজনিং নিয়ন্ত্রণ দিয়ে** এর পরিবর্তে
    স্যাম্পলিং সেটিংস; অন্যদিকে `temperature`/`top_p` নন-রিজনিং মডেলে বৈধ থাকে
    (GPT-4.x, Mistral, Llama, Phi, ওপেন মডেল).
- **`gpt-5-mini` ফাইন-টিউনিং টিউটোরিয়ালে ব্যবহৃত হয় না (lesson 18).** GPT-5 শুধু সমর্থন করে
  রিইনফোর্সমেন্ট ফাইন-টিউনিং (RFT); lesson 18-এর সুপারভাইজড ফাইন-টিউনিং (SFT) নির্দেশিকায় রাখা হয়েছে
  `gpt-4.1-mini`, যা SFT সমর্থন করে/DPO।
- **Temperature ডেমোতে একটি Llama মডেল ব্যবহার করা হয়.** শেখানো চালিয়ে যেতে `temperature` (যা রিজনিং মডেলগুলো
  প্রত্যাখ্যান করে), একটি `Llama-3.3-70B-Instruct` মডেল Foundry Models এন্ডপয়েন্টের মাধ্যমে ব্যবহার করা হয়। একটি নতুন
  `AZURE_INFERENCE_CHAT_MODEL` ভেরিয়েবল যোগ করা হয়েছে `.env.copy`-এ; lesson 04-এর/06 `githubmodels` নোটবুক এবং
  নিম্নলিখিত `06` `js-githubmodels` নমুনা এটি পড়ে (বিকল্প হিসেবে ব্যবহার করে `Llama-3.3-70B-Instruct`) এবং তাদের
  `temperature`/`top_p`/`max_tokens` ডেমো বজায় রাখে।
- **JS / GPT-5-এর জন্য .NET নমুনা হালনাগাদ.** সরানো হয়েছে `temperature`/`top_p`/`max_tokens` GPT-5-এর
  নমুনা থেকে (`06` `recipe-app` TypeScript, `06` `.dib` .NET - যা আরও বাড়ায় `MaxOutputTokenCount`
  যাতে রিজনিং আউটপুট ছেঁটে না যায়)। `06` `js-githubmodels` নমুনাটি এখন নিজের
  temperature ডেমো বজায় রাখতে Llama ব্যবহার করে। `.dib` উল্লেখ করে যে `Azure.AI.Inference` + একটি Llama মডেল হলো
  প্রদর্শনের উপায় `Temperature` .NET-এ।
- রাখা হয়েছে `gpt-4o-mini` / `gpt-5-mini` যেখানে সেগুলো এখনও সঠিক: `tiktoken` টোকেন-এনকোডিং
  রেফারেন্স, মডেল-ক্যাটালগের প্রাপ্যতার তালিকা এবং lesson 02-এর স্পিচ মডেল (`gpt-4o-transcribe`).
- Lesson 20-এর (Mistral) এবং 21-এর (Meta) নমুনাগুলো বজায় রাখে `temperature`/`max_tokens` কারণ সেগুলোর লক্ষ্য
  Mistral/Llama মডেল, যেগুলো ওই প্যারামিটারগুলো সমর্থন করে।

## [2026-07-06] — কনটেন্ট আধুনিকীকরণ

2026 সালের জন্য পাঠ্যক্রম সঠিক রাখতে ব্যাপক হালনাগাদ: আধুনিক API, বর্তমান পণ্যের নাম ও
মডেলের নাম, হালনাগাদ প্রদানকারী নির্দেশনা এবং ডেভেলপার অভিজ্ঞতার নতুন টুল।

### যোগ করা হয়েছে

- **Microsoft Agent Framework** বিভাগ lesson `17-ai-agents` -এ, যাতে রয়েছে একক চ্যাট এজেন্ট,
  টুল/ফাংশন কলিং, Azure OpenAI (Microsoft Foundry) কনফিগারেশন এবং মাল্টি-এজেন্ট
  ওয়ার্কফ্লো অর্কেস্ট্রেশন (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** অফলাইন / ডিভাইসে চলা প্রদানকারী হিসেবে নথিভুক্ত (Ollama-এর পাশাপাশি) এখানে
  `00-course-setup/03-providers.md` এবং lesson `19-slm`.
- **কন্টিনিউয়াস ইন্টিগ্রেশন ওয়ার্কফ্লো**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (রক্ষণাবেক্ষণ করা `shared/`
    মডিউলে বাধ্যতামূলক, পাঠ্যক্রমের বাকি অংশে পরামর্শমূলক), একটি পরামর্শমূলক ESLint পরীক্ষা এবং একটি pytest জব।
  - `.github/workflows/security.yml` — CodeQL বিশ্লেষণ (Python + JavaScript/TypeScript) এবং
    পুল রিকোয়েস্টে নির্ভরতা পর্যালোচনা।
- **টেস্ট স্যুট** এর অধীনে `tests/` — শেয়ার করা ইউটিলিটি মডিউল যাচাই করে এমন 41টি pytest টেস্ট।
- **Azure OpenAI → Responses API মাইগ্রেশন স্কিল** এর অধীনে
  `.github/skills/azure-openai-to-responses/` API মাইগ্রেশনের নির্দেশনা দিতে ব্যবহৃত।

### পরিবর্তিত

- **Chat Completions API → Responses API** সব Python ও TypeScript চ্যাট নমুনাজুড়ে
  (`client.responses.create(...)` → `response.output_text`), যার মধ্যে রয়েছে lesson 04, 06, 07, 11,
  15 ও 18 এবং সেগুলোর README।
- **GitHub Models → Microsoft Foundry Models** গদ্য, লিংক ও নমুনাজুড়ে। GitHub Models
  ২০২৬ সালের জুলাইয়ের শেষে অবসরে যাবে; নমুনাগুলো এখন Microsoft Foundry মডেল ক্যাটালগ নির্দেশ করে এবং ব্যবহার করে
  এই `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` পরিবেশ ভেরিয়েবলগুলো।
- **`.env.copy`, `AGENTS.md`, এবং প্রদানকারী-সংক্রান্ত ডকুমেন্টেশন** এটি প্রতিফলিত করার জন্য হালনাগাদ করা হয়েছে যে Azure OpenAI এখন Microsoft Foundry-এর অংশ
  এবং ডিফল্ট API সংস্করণ বাড়িয়ে করা হয়েছে `2024-10-21`.
- **TypeScript নমুনাগুলো** (পাঠ 06, 07, 08, 11) অবচিত `@azure/openai`
  বেটা SDK থেকে `openai` প্যাকেজে (চ্যাট অ্যাপগুলো Responses API ব্যবহার করে; সার্চ অ্যাপটি ব্যবহার করে
  embeddings ক্লায়েন্ট).
- **..NET নোটবুকগুলো** (`dotnet/*.dib`) একীভূত করা হয়েছে `Azure.AI.OpenAI` **2.1.0**: পাঠ 06 এবং 07
  ব্যবহার করে `ChatClient` API, পাঠ 08 ব্যবহার করে `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), এবং
  পাঠ 09 ব্যবহার করে `ImageClient` (`GenerateImage`) সহ `gpt-image-1`, পুরোনোটি প্রতিস্থাপন করে
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` থেকে `1.0.0-beta.9`.
- **পণ্যের নাম আধুনিকীকরণ**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (পাঠ 14, 16, 17) এবং "Bing" → **Microsoft Copilot** (পাঠ 12), যেখানে এগুলো নির্দেশ করেছিল
  বর্তমান পণ্যগুলোকে।
- **DevContainer** (`.devcontainer/`) এখন Pylance, Black, Ruff, ESLint, Prettier এবং Copilot সরবরাহ করে
  এক্সটেনশনগুলো, সংরক্ষণের সময় ফরম্যাটিং চালু করে এবং ইনস্টল করে `ruff`, `black`, `mypy`, এবং `pytest` যাতে CI
  পরীক্ষাগুলো স্থানীয়ভাবে পুনরায় চালানো যায়।
- **ছবি তৈরি** (পাঠ 09) সুপারিশ করে `gpt-image-1` Azure-এর জন্য (Azure ক্যাটালগ থেকে সরিয়ে দেওয়ায়
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** সম্পন্ন কাজ প্রতিফলিত করার জন্য হালনাগাদ করা হয়েছে (API স্থানান্তর, CI,
  DevContainer, পরীক্ষা) এবং বর্তমান তথ্য (অনুবাদগুলো স্বয়ংক্রিয়ভাবে তৈরি করা হয়
  Azure Co-op Translator দিয়ে; Assistants API-এর জায়গায় এখন Responses API ব্যবহৃত হয়).

### সংশোধন

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` এখন ফেরত দেয়
  শুধু হোয়াইটস্পেস থাকা ইনপুটের জন্য একটি খালি স্ট্রিং, "খুব ছোট" ত্রুটি না দেখিয়ে (এর সঙ্গে সামঞ্জস্যপূর্ণ
  `None` ক্ষেত্রের). নতুন টেস্ট স্যুটে এটি শনাক্ত করা হয়েছে এবং কভার করা হয়েছে।
- **পাঠ 09-এর ছবির নমুনাগুলো** — প্রকৃত বাগগুলো সংশোধন করা হয়েছে: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  এবং একটি ভেরিয়েবল যা ছায়া ফেলেছিল `openai` মডিউলটিকে।
- **পাঠ 15-এর RAG নোটবুক** — ক্লায়েন্ট সেটআপ মেরামত করা হয়েছে, অপসারিতটি প্রতিস্থাপন করা হয়েছে `DataFrame.append`
  দিয়ে `pd.concat`এবং পুরোনো SDK ব্যবহার আধুনিক করা হয়েছে।
- অবচিত / অবসরপ্রাপ্ত মডেলের নামগুলো (`gpt-3.5-turbo`, `gpt-35-turbo`) প্রতিস্থাপন করা হয়েছে `gpt-4o-mini`
  সক্রিয় নমুনাগুলোতে; পাঠ 18-এর ঐতিহাসিক ফাইন-টিউনিং আউটপুটগুলো সংরক্ষণ করা হয়েছে এবং টীকা যোগ করা হয়েছে
  পুনর্লিখন না করে।

### অবচিত / নোট

- **Microsoft Foundry Models-এর নমুনাগুলো** যেগুলো ব্যবহার করে `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` এবং `js-githubmodels` নমুনাগুলো এবং পাঠ 19, 20,
  ও 21 — এখনও Model Inference API ব্যবহার করে, যা **সমর্থন করে না** Responses API-কে। এগুলো
  ইচ্ছাকৃতভাবে সেই SDK-তেই রাখা হয়েছে।
- `AzureOpenAI()` যেখানে এখনও উপযুক্ত, সেখানে ইচ্ছাকৃতভাবে রাখা হয়েছে (embeddings এবং ছবি তৈরির ক্ষেত্রে),
  কারণ এই কর্মপ্রবাহগুলো Responses API-তে স্থানান্তরের অংশ নয়।
- `text-embedding-ada-002` যেখানে প্রাক্‌গণিত embedding সূচক এগুলোর ওপর নির্ভরশীল, সেখানে উল্লেখগুলো রাখা হয়েছে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->