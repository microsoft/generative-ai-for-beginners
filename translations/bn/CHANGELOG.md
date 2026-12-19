# পরিবর্তন-তালিকা

Generative AI for Beginners পাঠ্যক্রমের উল্লেখযোগ্য সব পরিবর্তন এই ফাইলে নথিভুক্ত করা হয়েছে।

বিন্যাসটি ভিত্তি করে তৈরি [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)। যেহেতু এটি একটি
সংস্করণযুক্ত সফ্টওয়্যার প্যাকেজের পরিবর্তে শেখার পাঠ্যক্রম, তাই এন্ট্রিগুলো তারিখ অনুযায়ী সাজানো হয়েছে।

## [2026-12-04] — Lesson 17-এ এজেন্ট ডেভেলপমেন্টের হালনাগাদ

### পরিবর্তন

- Lesson 17-এর প্রধান ফ্রেমওয়ার্ক হিসেবে Microsoft Agent Framework নির্ধারণ করা হয়েছে; পুরোনো
  executor এবং গবেষণা-প্রকল্পের টিউটোরিয়ালের বদলে Foundry Models, পরিচালিত এজেন্টের
  জীবনচক্র, টুলের অনুমতি, পর্যবেক্ষণযোগ্যতা এবং শিক্ষা-স্টার্টআপের কর্মপ্রবাহ যুক্ত করা হয়েছে।
- Entra ID, টাইপ করা টুল
  এবং সংরক্ষিত সেশন ব্যবহার করে নির্দিষ্ট সংস্করণের Python 3.11+ নমুনা ও সমতুল্য .NET নমুনা যোগ করা হয়েছে; সাধারণ সেটআপ নির্দেশিকা ও ছবির বিকল্প লেখাও হালনাগাদ করা হয়েছে।
- তৈরি করা অনুবাদ ও ছবির মেটাডেটা কর্মপ্রবাহ পুনরায় চালানোর জন্য চিহ্নিত করা হয়েছে;
  অনূদিত ফাইল অপরিবর্তিত রয়েছে।

## [2026-11-03] — অবসরপ্রাপ্ত Azure AI Inference SDK থেকে স্থানান্তর

### পরিবর্তন

- বিটা `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK-টি
  [2026-08-26 তারিখে অবসরপ্রাপ্ত হয়েছে](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  04, 06, 07, 08, 11 এবং 21 নম্বর পাঠের Microsoft Foundry Models নমুনাগুলো (`githubmodels-*` এবং
  `js-githubmodels`) এখন স্থিতিশীল `openai` SDK ব্যবহার করে Foundry `/openai/v1/` এন্ডপয়েন্টের সঙ্গে কাজ করে:
  `client.responses.create()` এর জন্য `gpt-5-mini`এবং `client.chat.completions.create()` এর
  Llama `temperature` ডেমো এবং 21 নম্বর পাঠের Llama মডেলের জন্য। 11 নম্বর পাঠের JS টুল-কলিং নমুনাটি এখন ব্যবহার করে
  Responses API `function_call` / `function_call_output` আইটেম।
- `AZURE_INFERENCE_ENDPOINT` এখন Foundry রিসোর্সের বেস URL
  (`https://<resource-name>.services.ai.azure.com`; কোনো `/models` সাফিক্স নেই); নমুনাগুলো যোগ করে `/openai/v1/`.
- সরানো হয়েছে `azure-ai-inference` থেকে `requirements.txt`, `pyproject.toml`এবং ডেভ কনটেইনার
  পরিবেশ থেকে, এবং `@azure-rest/ai-inference` / `@azure/core-auth` রুটের
  `js-githubmodels` `package.json` ফাইল থেকে। Python-এর `openai` ন্যূনতম সংস্করণ বাড়িয়ে করা হয়েছে `>=1.66.0` (Responses API).

## [2026-07-16] — কনটেন্ট যাচাই + Lesson 09-এর ছবির সম্পদ

### পরিবর্তন

- **Lesson 10 (লো-কোড AI অ্যাপ):** দুটি অবসরপ্রাপ্ত `docs.microsoft.com/powerapps/...` Dataverse
  লিংক হালনাগাদ করে বর্তমান `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (যাচাইকৃত, সচল).
- **Lesson 17 (AI এজেন্ট):** একটি পুরোনো মডেলের উদাহরণ (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) এবং Agent Framework নমুনার একটি প্লেসহোল্ডার ডিপ্লয়মেন্ট নাম আধুনিক করেছে
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **রুটে `README.md`:** অনুপস্থিত `?WT.mc_id=academic-105485-koreyst` ট্র্যাকিং আইডি যোগ করা হয়েছে
  *Microsoft for Startups* লিংকে।
- **Lesson 09-এর ছবির সম্পদ** নতুন করে তৈরি করা হয়েছে `gpt-image` মডেল দিয়ে: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`এবং
  `images/startup.png` (সম্পাদনার উদাহরণের আগের/ও পরের ছবির জোড়াটি একটি বাস্তব
  `client.images.edit` কলের মাধ্যমে তৈরি মাস্ক ব্যবহার করে বানানো হয়েছে).

### যাচাইকৃত

- 01, 03, 05, 12, 14 এবং 16 নম্বর পাঠের README পরীক্ষা করা হয়েছে — সবই হালনাগাদ (সঠিক Microsoft Foundry
  নামকরণ ও লিংকসহ); কোনো পরিবর্তনের প্রয়োজন হয়নি।
- রিপোজিটরির ভেতরের ৪১টি Markdown ফাইলে সম্পূর্ণ Markdown যাচাইকরণ চালানো হয়েছে (অনুবাদ বাদ দিয়ে) পরীক্ষার জন্য
  অপ্রচলিত ডকুমেন্টেশন পাথ, `/en-us/` Microsoft লোকেল, পুরোনো পণ্য/মডেলের নাম, অনুপস্থিত ট্র্যাকিং
  আইডি এবং ভাঙা আপেক্ষিক লিংক/ও ছবির ক্ষেত্রে। কেবল একটি *Microsoft for Startups* ট্র্যাকিং আইডির ঘাটতিই
  সংশোধনযোগ্য ছিল; অন্য সব সতর্কতা মিথ্যা ইতিবাচক হিসেবে নিশ্চিত হয়েছে (স্বয়ংক্রিয়ভাবে তৈরি অনুবাদ লিংক,
  কমেন্ট করা প্লেসহোল্ডার এবং তৃতীয় পক্ষের `/en/` কাঠামোগত URL).

## [2026-07-15] — Lesson 09 (ছবির অ্যাপ্লিকেশন) GPT Image Models-এর জন্য পুনর্লিখন

### পরিবর্তন

- **Lesson 09, “Building Image Generation Applications” পুনর্লিখন করা হয়েছে"** বর্তমান **`gpt-image`**
  মডেল পরিবারের ভিত্তিতে (ডিফল্ট **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` এছাড়াও সাধারণভাবে উপলভ্য); এর বদলে
  পুরোনো DALL·E 2/3-এর বিষয়বস্তু ব্যবহার করা হয়েছে। প্রধান সংশোধনগুলো:
  - `gpt-image` মডেলগুলো ছবিটি ফেরত দেয় **base64 হিসেবে (`b64_json`)**, URL হিসেবে নয়। সব নমুনা হালনাগাদ করে ব্যবহার করা হয়েছে
    `base64.b64decode(...)` ডাউনলোড করার পরিবর্তে `url` ব্যবহার করে `requests`.
  - ছবির API সংস্করণ বাড়িয়ে করা হয়েছে `2025-04-01-preview`.
  - মনগড়া “temperature” বিভাগটি (ছবির মডেলে `temperature`) এবং
    শুধু DALL·E-2-এ থাকা ছবির **ভ্যারিয়েশন** বিষয়বস্তুর বদলে একটি **ছবি সম্পাদনা** (মাস্ক/ইনপেইন্টিং) বিভাগ যুক্ত করা হয়েছে।
  - হালনাগাদ করা হয়েছে `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`— দুটিই
    অ্যাসাইনমেন্টের নোটবুক (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)এবং .NET `.dib` নোটবুক।

### সরানো হয়েছে

- অপ্রচলিত `python/aoai-app-variation.py` এবং `python/oai-app-variation.py` নমুনাগুলো মুছে ফেলা হয়েছে
  (`images.create_variation` শুধু DALL·E-2-এ চলে এবং এটি সমর্থিত নয় `gpt-image`).
- সরানো temperature-তুলনা বিভাগের সঙ্গে যুক্ত ৪টি অনাথ ছবির সম্পদ মুছে ফেলা হয়েছে
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- অপ্রয়োজনীয় `requests` নির্ভরতা পাঠের Python নমুনা ও requirements থেকে সরানো হয়েছে।

### যাচাইকৃত

- শেষ থেকে শেষ পর্যন্ত পরীক্ষা চালানো হয়েছে `aoai-app.py` ডিপ্লয় করা `gpt-image-1.5` মডেলের বিপরীতে; base64
  ডিকোড/ও সংরক্ষণের প্রক্রিয়ায় PNG তৈরি হয় বলে নিশ্চিত করা হয়েছে। নোটবুকগুলো বৈধ JSON বলে নিশ্চিত করা হয়েছে।

## [2026-07-14] — ডিফল্ট মডেল হালনাগাদ + রিজনিং মডেল-সংক্রান্ত নির্দেশনা

### পরিবর্তন

- **ডিফল্ট চ্যাট মডেল `gpt-4o-mini` → `gpt-5-mini`** পাঠ্যক্রমের চালানো যায় এমন নমুনাজুড়ে
  ডকুমেন্টেশন ও কনফিগারেশনে। মডেলের জীবনচক্রের অবস্থার কারণে এই পরিবর্তন করা হয়েছে: Microsoft Foundry-তে
  `gpt-4o-mini` (2026-10-01 তারিখে অবসর নিচ্ছে) এবং পুরো `gpt-4.1` পরিবার (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`2026-10-14 তারিখে অবসর নিচ্ছে) যেগুলো **অবচয়িত হচ্ছে**, অন্যদিকে **GPT-5 পরিবার
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) সাধারণভাবে উপলভ্য** (2027-02-06 তারিখে অবসর নিচ্ছে)। হালনাগাদ করা হয়েছে:
  - `.env.copy`, `00-course-setup/03-providers.md` (প্রস্তাবিত ডিপ্লয়মেন্ট এবং `az cognitiveservices`
    ডিপ্লয় কমান্ড)এবং 04, 06, 07 ও 15 নম্বর পাঠের README।
  - 06 নম্বর পাঠের Python নমুনা (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) এবং 08 নম্বর পাঠের স্ক্রিপ্ট।
  - TypeScript / 06, 07 ও 11 নম্বর পাঠের JavaScript নমুনা এবং `.dib` এর .NET নোটবুক
    06 ও 07 নম্বর পাঠ।
  - 04, 06, 07 ও 11 নম্বর পাঠের অ্যাসাইনমেন্ট নোটবুক (কোড সেল)সহ, এবং `shared/python/api_utils.py`
    ডকস্ট্রিংয়ের উদাহরণ।
- **রিজনিং মডেলের প্যারামিটার-সংক্রান্ত নির্দেশনা (নতুন).** `gpt-5-mini` একটি *রিজনিং* মডেল: এটি **সমর্থন করে না**
  সমর্থন করে `temperature`/`top_p`; এর পরিবর্তে ব্যবহার করে `max_completion_tokens` (চ্যাট কমপ্লিশন) /
  `max_output_tokens` (Responses API) এর বদলে `max_tokens`। সেই অনুযায়ী:
  - সরানো হয়েছে `temperature`/`top_p`/`max_tokens` যেসব নমুনায় এখন ডিফল্ট হিসেবে ব্যবহৃত হয় `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`এবং 15 নম্বর পাঠের RAG README থেকে).
  - যোগ করা হয়েছে একটি **"রিজনিং মডেল “{{182}}” ব্যবহার করে না `temperature`"** নোট 06 নম্বর পাঠে; এতে ব্যাখ্যা করা হয়েছে যে
    রিজনিং মডেল নিয়ন্ত্রণ করা হয় **প্রম্পট ইঞ্জিনিয়ারিং + রিজনিং কন্ট্রোল দিয়ে** এর পরিবর্তে
    স্যাম্পলিং নিয়ন্ত্রণ; তবে `temperature`/`top_p` নন-রিজনিং মডেলে এখনও প্রযোজ্য
    (GPT-4.x, Mistral, Llama, Phi, ওপেন মডেল).
- **`gpt-5-mini` ফাইন-টিউনিং টিউটোরিয়ালে ব্যবহৃত হয় না (18 নম্বর পাঠে).** শুধু GPT-5 সমর্থন করে
  রিইনফোর্সমেন্ট ফাইন-টিউনিং (RFT); 18 নম্বর পাঠের সুপারভাইজড ফাইন-টিউনিং (SFT) ওয়াকথ্রুতে রাখা হয়েছে
  `gpt-4.1-mini`, যা SFT সমর্থন করে/DPO।
- **Temperature ডেমোতে Llama মডেল ব্যবহার করা হয়েছে.** শেখানোর উদ্দেশ্য বজায় রাখতে `temperature` (কোন রিজনিং মডেলগুলো
  প্রত্যাখ্যান করে)তা দেখাতে, একটি `Llama-3.3-70B-Instruct` মডেল Foundry Models এন্ডপয়েন্টের মাধ্যমে ব্যবহার করা হয়েছে। একটি নতুন
  `AZURE_INFERENCE_CHAT_MODEL` ভেরিয়েবল যোগ করা হয়েছে `.env.copy`; 04 নম্বর পাঠের/06 `githubmodels` নোটবুকগুলো এবং
  সেই `06` `js-githubmodels` নমুনাটি পড়ে (বিকল্প হিসেবে ব্যবহার করে `Llama-3.3-70B-Instruct`) এবং তাদের
  `temperature`/`top_p`/`max_tokens` ডেমো বজায় রাখে।
- **JS / GPT-5-এর জন্য .NET নমুনা হালনাগাদ করা হয়েছে.** সরানো হয়েছে `temperature`/`top_p`/`max_tokens` GPT-5-এর
  নমুনা থেকে (`06` `recipe-app` TypeScript, `06` `.dib` .NET — এতে আরও বাড়ে `MaxOutputTokenCount`
  যাতে রিজনিং আউটপুট কেটে না যায়)। `06` `js-githubmodels` নমুনাটি এখন Llama ব্যবহার করে, যাতে এর
  temperature ডেমো বজায় থাকে। `.dib` নোটে বলা হয়েছে `Azure.AI.Inference` + Llama মডেলই হলো
  দেখানোর উপায় `Temperature` .NET-এ।
- রেখে দেওয়া হয়েছে `gpt-4o-mini` / `gpt-5-mini` যেখানে সেগুলো এখনও সঠিক: `tiktoken` টোকেন এনকোডিং
  তথ্যসূত্র, মডেল ক্যাটালগে উপলভ্যতার তালিকা এবং 02 নম্বর পাঠের স্পিচ মডেল (`gpt-4o-transcribe`).
- 20 নম্বর পাঠের (Mistral) এবং 21 নম্বর পাঠের (Meta) নমুনাগুলোতে রাখা হয়েছে `temperature`/`max_tokens` কারণ সেগুলো লক্ষ্য করে
  Mistral/এবং Llama মডেল, যেগুলো এই প্যারামিটারগুলো সমর্থন করে।

## [2026-07-06] — কনটেন্ট আধুনিকীকরণের হালনাগাদ

2026 সালের জন্য পাঠ্যক্রম নির্ভুল রাখতে ব্যাপক হালনাগাদ: আধুনিক API, বর্তমান পণ্যের নাম এবং
মডেলের নাম, হালনাগাদ প্রদানকারী-সংক্রান্ত নির্দেশনা এবং ডেভেলপার অভিজ্ঞতার নতুন টুল।

### যোগ করা হয়েছে

- **Microsoft Agent Framework** বিভাগটি পাঠ `17-ai-agents` একক চ্যাট এজেন্ট,
  টুল,/ফাংশন কলিং, Azure OpenAI (Microsoft Foundry) কনফিগারেশন এবং বহু-এজেন্ট
  কর্মপ্রবাহ সমন্বয় (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** অফলাইন / ডিভাইসেই চলা প্রদানকারী হিসেবে নথিভুক্ত (Ollama-র পাশাপাশি) এবং
  `00-course-setup/03-providers.md` পাঠে `19-slm`.
- **নিরবচ্ছিন্ন ইন্টিগ্রেশন কর্মপ্রবাহ**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (রক্ষণাবেক্ষণাধীন `shared/`
    মডিউলে বাধ্যতামূলক; পাঠ্যক্রমের বাকি অংশে পরামর্শমূলক); পরামর্শমূলক ESLint পরীক্ষা এবং pytest কাজও যুক্ত করা হয়েছে।
  - `.github/workflows/security.yml` — CodeQL বিশ্লেষণ (Python + JavaScript/TypeScript) এবং
    পুল রিকোয়েস্টে নির্ভরতা পর্যালোচনা।
- **পরীক্ষার স্যুট** এর অধীনে `tests/` — সাধারণ ইউটিলিটি মডিউল কভার করে এমন ৪১টি pytest পরীক্ষা।
- **Azure OpenAI → Responses API মাইগ্রেশন স্কিল** এর অধীনে
  `.github/skills/azure-openai-to-responses/` API মাইগ্রেশনে দিকনির্দেশ দিতে ব্যবহার করা হয়েছে।

### পরিবর্তন

- **Chat Completions API → Responses API** সব Python ও TypeScript চ্যাট নমুনায়
  (`client.responses.create(...)` → `response.output_text`)04, 06, 07, 11 নম্বর পাঠসহ,
  15 ও 18 নম্বর পাঠ এবং সেগুলোর README-তে।
- **GitHub Models → Microsoft Foundry Models** গদ্য, লিংক ও নমুনাজুড়ে। GitHub Models
  ২০২৬ সালের জুলাইয়ের শেষে অবসর নিচ্ছে; নমুনাগুলো এখন Microsoft Foundry মডেল ক্যাটালগ নির্দেশ করে এবং ব্যবহার করে
  সেই `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` এনভায়রনমেন্ট ভেরিয়েবলগুলো।
- **`.env.copy`, `AGENTS.md`, এবং প্রোভাইডার ডকুমেন্টেশন** Azure OpenAI এখন Microsoft Foundry-এর অংশ—এটি প্রতিফলিত করতে হালনাগাদ করা হয়েছে
  এবং ডিফল্ট API সংস্করণ উন্নীত করা হয়েছে `2024-10-21`.
- **TypeScript নমুনাগুলো** (পাঠ 06, 07, 08, 11) অবচিত `@azure/openai`
  বিটা SDK থেকে `openai` প্যাকেজে (চ্যাট অ্যাপগুলো Responses API ব্যবহার করে; সার্চ অ্যাপটি ব্যবহার করে
  embeddings ক্লায়েন্ট).
- **..NET নোটবুকগুলো** (`dotnet/*.dib`) মানসম্মত করা হয়েছে `Azure.AI.OpenAI` **2.1.0**: পাঠ 06 ও 07
  ব্যবহার করে `ChatClient` API, পাঠ 08 ব্যবহার করে `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), এবং
  পাঠ 09 ব্যবহার করে `ImageClient` (`GenerateImage`) সহ `gpt-image-1`, পুরোনোটি প্রতিস্থাপন করে
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` থেকে `1.0.0-beta.9`.
- **পণ্যের নাম আধুনিকীকরণ**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (পাঠ 14, 16, 17) এবং “Bing” → **Microsoft Copilot** (পাঠ 12), যেখানে সেগুলো বোঝাত
  বর্তমান পণ্যগুলোকে।
- **DevContainer** (`.devcontainer/`) এখন Pylance, Black, Ruff, ESLint, Prettier এবং Copilot সরবরাহ করে
  এক্সটেনশনগুলো, সংরক্ষণের সময় ফরম্যাটিং চালু করে এবং ইনস্টল করে `ruff`, `black`, `mypy`, এবং `pytest` যাতে CI
  পরীক্ষাগুলো স্থানীয়ভাবে পুনরায় চালানো যায়।
- **ছবি তৈরি** (পাঠ 09) সুপারিশ করে `gpt-image-1` Azure-এর জন্য (Azure ক্যাটালগ থেকে বাদ পড়েছে
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** সম্পন্ন কাজ প্রতিফলিত করতে হালনাগাদ করা হয়েছে (API মাইগ্রেশন, CI,
  DevContainer, পরীক্ষা) এবং বর্তমান তথ্য (অনুবাদগুলো স্বয়ংক্রিয়ভাবে তৈরি করা হয়
  Azure Co-op Translator দিয়ে; Assistants API-এর পরিবর্তে এখন Responses API ব্যবহৃত হয়).

### সংশোধন করা হয়েছে

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` এখন ফেরত দেয়
  শুধুমাত্র whitespace-যুক্ত ইনপুটের ক্ষেত্রে “খুব ছোট” ত্রুটি না তুলে একটি খালি স্ট্রিং (এর সঙ্গে সামঞ্জস্যপূর্ণ
  `None` ক্ষেত্রটির)। নতুন টেস্ট স্যুটে সমস্যাটি খুঁজে পাওয়া ও পরীক্ষা করা হয়েছে।
- **পাঠ 09-এর ছবির নমুনাগুলো** — বাস্তব ত্রুটিগুলো সংশোধন করা হয়েছে: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  এবং একটি ভেরিয়েবল, যা আড়াল করেছিল `openai` মডিউলটিকে।
- **পাঠ 15-এর RAG নোটবুক** — ক্লায়েন্ট সেটআপ মেরামত করা হয়েছে, সরিয়ে ফেলা `DataFrame.append`
  এর পরিবর্তে ব্যবহার করা হয়েছে `pd.concat`এবং পুরোনো SDK ব্যবহার আধুনিক করা হয়েছে।
- অবচিত / অবসর নেওয়া মডেলের নামগুলো (`gpt-3.5-turbo`, `gpt-35-turbo`) এর পরিবর্তে ব্যবহার করা হয়েছে `gpt-4o-mini`
  সক্রিয় নমুনাগুলোতে; পাঠ 18-এর ঐতিহাসিক fine-tuning আউটপুটগুলো সংরক্ষণ করে টীকা যোগ করা হয়েছে
  পুনর্লিখনের পরিবর্তে।

### অবচিত / বিষয়ক নোট

- **Microsoft Foundry Models-এর নমুনাগুলো** যেগুলো ব্যবহার করে `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` এবং `js-githubmodels` নমুনাগুলো এবং পাঠ 19, 20,
  এবং 21 — Model Inference API-তেই রয়েছে, যা **সমর্থন করে না** Responses API। এগুলো
  ইচ্ছাকৃতভাবেই সেই SDK-তে রাখা হয়েছে।
- `AzureOpenAI()` যেখানে এখনও উপযুক্ত, সেখানে ইচ্ছাকৃতভাবে রাখা হয়েছে (embeddings এবং ছবি তৈরি),
  কারণ এই ওয়ার্কফ্লোগুলো Responses API মাইগ্রেশনের অংশ নয়।
- `text-embedding-ada-002` যেখানে আগে থেকে গণনা করা embedding index সেগুলোর ওপর নির্ভরশীল, সেখানে রেফারেন্সগুলো রাখা হয়েছে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->