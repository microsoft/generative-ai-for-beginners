# ইমেজ জেনারেশন অ্যাপ্লিকেশন তৈরি

[![ইমেজ জেনারেশন অ্যাপ্লিকেশন তৈরি](../../../translated_images/bn/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLMs শুধুমাত্র টেক্সট জেনারেশন নয়। আপনি টেক্সট বর্ণনা থেকে চিত্রও তৈরি করতে পারেন। চিত্র একটি মাধ্যম হিসেবে মেডটেক, আর্কিটেকচার, পর্যটন, গেম ডেভেলপমেন্ট, মার্কেটিং এবং আরও অনেক ক্ষেত্রে ব্যবহারযোগ্য। এই পাঠে আমরা আজকের **GPT Image** মডেলগুলি দেখি এবং একটি চিত্র জেনারেশন অ্যাপ তৈরি করি।

## পরিচিতি

ইমেজ জেনারেশন আপনাকে একটি প্রাকৃতিক-ভাষার প্রম্পট থেকে একটি ছবি তৈরি করতে দেয়। এই পাঠে আমরা OpenAI-এর **`gpt-image`** পরিবারের মডেলগুলি নিয়ে কাজ করি - যা বর্তমানে **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** এবং OpenAI প্ল্যাটফর্মে উপলব্ধ ইমেজ মডেলগুলির বর্তমান প্রজন্ম। এই মডেলগুলি পুরানো DALL·E মডেল (DALL·E 2/3 হল লিগ্যাসি) গুলোর স্থান নিচ্ছে।

পুরো পাঠজুড়ে আমরা একটি কাল্পনিক স্টার্টআপ, **Edu4All**, এর গল্প বলব, যেটি শেখার সরঞ্জাম তৈরি করে। টিমটি অ্যাসাইনমেন্ট এবং স্টাডি ম্যাটিরিয়ালের জন্য চিত্র তৈরি করতে চায়।

## শেখার লক্ষ্যসমূহ

এই পাঠ শেষ হলে আপনি পারবেন:

- ব্যাখ্যা করতে কি ইমেজ জেনারেশন এবং কোথায় এটি উপকারি।
- `gpt-image` মডেল পরিবার বুঝতে এবং কীভাবে এটি লিগ্যাসি DALL·E মডেল থেকে পৃথক।
- পাইথন (এবং টাইপস্ক্রিপ্ট / .NET) ব্যবহার করে একটি ইমেজ জেনারেশন অ্যাপ তৈরি করা।
- চিত্র সম্পাদনা করা এবং মেটাপ্রম্পট ব্যবহার করে সেফটি গার্ডরেইল প্রয়োগ করা।

## ইমেজ জেনারেশন কী?

ইমেজ জেনারেশন মডেলগুলি একটি টেক্সট প্রম্পট থেকে চিত্র তৈরি করে। আধুনিক মডেল যেমন `gpt-image` ট্রান্সফরমার + ডিফিউশন প্রযুক্তির ওপর নির্মিত: মডেলটি প্রশিক্ষণের সময় টেক্সট এবং চিত্রের মধ্যকার সম্পর্ক শিখে, পরে একটি প্রম্পট পেলে ধাপে ধাপে এলোমেলো শব্দকে একটি বর্ণনার সাথে মিলানো চিত্রে "ডিনয়েজ" করে।

দুটি সুপরিচিত ইমেজ মডেল পরিবার হল:

- **`gpt-image` (OpenAI)** - বর্তমান প্রজন্ম, যেটি এই পাঠে ব্যবহৃত। এটি টেক্সট-টু-ইমেজ জেনারেশন এবং চিত্র সম্পাদনা (মাস্ক দিয়ে ইনপেইন্টিং) সমর্থন করে।
- **Midjourney** - একটি জনপ্রিয় তৃতীয় পক্ষের মডেল যার নিজস্ব সার্ভিস এবং Discord ভিত্তিক ওয়ার্কফ্লো আছে।

> পুরানো OpenAI ইমেজ মডেল - **DALL·E 2** এবং **DALL·E 3** - হল লিগ্যাসি। DALL·E 3 নতুন ডিপ্লয়মেন্টের জন্য আর উপলব্ধ নয়, এবং `create_variation` ফিচারটি শুধুমাত্র DALL·E 2 তে ছিল। নতুন অ্যাপ্লিকেশনের জন্য `gpt-image` মডেল ব্যবহার করুন।

### কোন `gpt-image` মডেলটি ব্যবহার করব?

**জীবনচক্র পর্যালোচনা, ১১ ডিসেম্বর ২০২৬:** Python ও TypeScript-এর নমুনাগুলো এখন ব্যবহার করে **`gpt-image-2.5-flare`**, নিচে বর্ণিত জেনারেশন ও সম্পাদনার অনুরোধের ফরম্যাটসহ। Flare হলো দ্রুত, দৈনন্দিন ব্যবহারের জন্য ছবির বিকল্প; বেশি ব্যয়বহুল সর্বোচ্চ সেটিংয়ের বদলে আমরা মাঝারি মান ব্যবহার করি। এই মাইগ্রেশন সরাসরি OpenAI `gpt-image-2` বন্ধ হওয়ার ঝুঁকি দূর করে, তবে এটি **১১ জুন ২০২৭ পর্যন্ত ডিপ্রিকেশন হবে না—এমন নিশ্চয়তা দেয় না**. Azure এবং সরাসরি OpenAI-এর সময়সূচি আলাদা।

| মডেল | নোট |
| --- | --- |
| **`gpt-image-2.5-flare`** | নতুন নমুনা পছন্দ। Azure-এর সাধারণ সময়সূচিতে সংস্করণ `2026-09-09`, GA, অবসরের তারিখ 9 September 2027; এর Images API রেফারেন্সে স্ন্যাপশট `2026-09-08`। বিনিময়যোগ্য ধরে না নিয়ে সুনির্দিষ্ট ডেপ্লয়মেন্ট সংস্করণ ও SKU যাচাই করুন। Direct OpenAI স্ন্যাপশট `gpt-image-2.5-flare-2026-09-08`, যাচাই করা সময়সূচিতে বন্ধ হওয়ার কোনো ঘোষণা নেই; তবে এটি ছয় মাসের নিশ্চয়তা নয়। |
| `gpt-image-2` | পূর্ববর্তী নমুনা পছন্দ। Azure সংস্করণ `2026-04-21` 21 October 2027-এ অবসর নেবে। Direct OpenAI এটিকে অবচিত ঘোষণা করেছে এবং 10 February 2027-এ বন্ধ করে দেবে। |
| `gpt-image-2.5-sunburst` | সময়সূচিতে Azure-এর আরেকটি GA বিকল্প। এই অনুশীলনের জন্য এটি প্রয়োজন নেই; পরিবর্তন করার আগে এর খরচ ও গুণমান মূল্যায়ন করুন। |
| `gpt-image-1.5` | Azure-এ অবসরের তারিখ 16 June 2027, যা কাট-অফের মাত্র পাঁচ দিন পর—এটি অবচিত হবে না, এমন নিশ্চয়তা নয়। Direct OpenAI এটি 1 December 2026-এ বন্ধ করেছে। |
| `gpt-image-1-mini` | Azure এটি 7 April 2027-এ অবসর দেবে; Direct OpenAI এটি 1 December 2026-এ বন্ধ করেছে। এই সময়সীমার জন্য এটি বিকল্প নয়। |
| `gpt-image-1` | Azure-এর প্রিভিউ অফারটি 28 October 2026-এ অবসর নিয়েছে। এটি ডেপ্লয় করবেন না। |

Azure-এর নথিতে v1-এ Flare-এর [জেনারেশন এন্ডপয়েন্ট](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) এবং [এডিটিং এন্ডপয়েন্ট](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). উভয়ই গ্রহণ করে `1024x1024`, `quality="medium"` এবং `output_format="png"` এবং base64 image data ফেরত দেয়। পুরোনো `response_format` প্যারামিটার। [OpenAI মডেল কার্ড](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) সরাসরি OpenAI snapshot-এর ক্ষেত্রে জেনারেশন, সম্পাদনা এবং ইনপেইন্টিং সমর্থনের বিষয়টি নিশ্চিত করে।

প্রভিশনিংয়ের আগে সম্পন্ন করুন [প্রোভাইডারের জীবনচক্র পর্যালোচনা](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), যার মধ্যে রয়েছে নতুন গ্রাহকদের জন্য অবসানের তারিখ, আঞ্চলিক প্রাপ্যতা ও খরচ। API ফরম্যাটগুলো ডকুমেন্টেশন এবং অফলাইন পরীক্ষার সঙ্গে মিলিয়ে যাচাই করা হয়েছে, লাইভ ইমেজ ডিপ্লয়মেন্টের মাধ্যমে নয়।

**এই পর্যালোচনা সময়সীমায় লাইভ ল্যাবটি এখনও আটকে আছে.** কোনো Flare এন্ট্রি
পরীক্ষিত টেস্ট রিসোর্সের আঞ্চলিক ক্যাটালগে পাওয়া যায়নি, এবং কোনো ইমেজ মডেল
ডিপ্লয় করা হয়নি। OpenAI-এর সরাসরি ইমেজ নীতিতে অবসরের নোটিশের জন্য ন্যূনতম তিন মাসের
সময়সীমা দেওয়া আছে, ছয় মাস নয়। নিচের নির্দেশনাগুলো আলাদাভাবে অনুমোদিত ডিপ্লয়মেন্টের জন্য জেনারেশন ও
এডিটিং অনুশীলনটি বজায় রাখে; মক PNG বাইট
বা Foundry Local-এর টেক্সট জেনারেশন—কোনোটিই এই ইমেজ ল্যাব যাচাই করে না।

> **গুরুত্বপূর্ণ:** `gpt-image` মডেলগুলি তৈরি করা চিত্র **base64** (`b64_json`) ফর্ম্যাটে ফেরত দেয়, URL নয়। আপনার কোড base64 স্ট্রিংকে বাইটে ডিকোড করে সংরক্ষণ করে - ডাউনলোডের জন্য কোনো ইমেজ URL নাই।

## সেটআপ

আপনি উদাহরণগুলো চালাতে পারেন **Microsoft Foundry এর Azure OpenAI**-র বিরুদ্ধে ( `aoai-*` উদাহরণ) অথবা **OpenAI প্ল্যাটফর্ম**-এ ( `oai-*` উদাহরণ)।

### 1. মডেল তৈরি ও ডিপ্লয় করুন

Azure-এর জন্য, একটি `gpt-image-2.5-flare` ডেপ্লয়মেন্ট নির্বাচন করুন; উপরে সঠিক সংস্করণ, অঞ্চল ও জীবনচক্র যাচাই করে নিন। আপনার কাছে সামঞ্জস্যপূর্ণ রিসোর্স আগে থেকে না থাকলে নির্দেশিকাটি ব্যবহার করুন [একটি রিসোর্স তৈরি করার নির্দেশিকা](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) । সরাসরি OpenAI-এর ক্ষেত্রে, অ্যাক্সেস নিশ্চিত করুন `gpt-image-2.5-flare-2026-09-08`। ছবি তৈরির অনুরোধে খরচ হয়; সরাসরি OpenAI স্ক্রিপ্টটি একটি জেনারেশন অনুরোধ এবং একটি সম্পাদনা অনুরোধ করে।

### 2. আপনার `.env` কনফিগার করুন

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

এই মানগুলো খুঁজে নিন **ডেপ্লয়মেন্টস** আপনার রিসোর্সের [Foundry পোর্টাল](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)। ইমেজ ডেপ্লয়মেন্টটিকে আলাদা রাখুন `AZURE_OPENAI_DEPLOYMENT`, যা অন্যান্য পাঠে টেক্সটের জন্য ব্যবহৃত হয়। স্বতন্ত্র Azure স্ক্রিপ্টগুলো এবং TypeScript অ্যাপটি এখনও বিদ্যমান শুধু-ইমেজ সেটআপের জন্য পুরোনো ভেরিয়েবলটিকে fallback হিসেবে গ্রহণ করে।

সরাসরি OpenAI ব্যবহারের জন্য, সেট করুন `OPENAI_API_KEY`. স্ক্রিপ্টটি তারিখযুক্ত Flare স্ন্যাপশটকে ডিফল্ট হিসেবে ব্যবহার করে; সেট করুন `OPENAI_IMAGE_MODEL` শুধুমাত্র তখনই, যখন ইচ্ছাকৃতভাবে অন্য একটি সামঞ্জস্যপূর্ণ, লাইফসাইকেল-পর্যালোচিত ইমেজ মডেল বেছে নেওয়া হয়।

### 3. লাইব্রেরি ইনস্টল করুন

একটি `requirements.txt` তৈরি করুন:

```text
python-dotenv
openai
pillow
```

তারপর একটি ভার্চুয়াল এনভায়রনমেন্ট তৈরি ও সক্রিয় করুন এবং ইনস্টল করুন:

```bash
python3 -m venv venv
source venv/bin/activate        # উইন্ডোজ: venv\Scripts\activate
pip install -r requirements.txt
```

## অ্যাপ তৈরি করুন

নিচের কোড সহ `app.py` তৈরি করুন। এটি একটিচিত্র তৈরি করে PNG হিসেবে সংরক্ষণ করে।

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

`python app.py` দিয়ে চালান। `images/` ফোল্ডারের মধ্যে একটি PNG ফাইল পাবেন।

> `images.generate` প্রতিটি কল একই প্রম্পটের জন্য ভিন্ন চিত্র তৈরি করে - ইমেজ মডেলগুলোতে `temperature` প্যারামিটার নেই (এটি টেক্সট জেনারেশন নিয়ন্ত্রণ)। ভিন্নতা পেতে আবার API কল করুন; কমাতে চাইলে আপনার প্রম্পট নির্দিষ্ট করুন।

## চিত্র সম্পাদনা

`gpt-image` মডেল পারে **সম্পাদনা করতে** একটি বিদ্যমান ছবি: ছবিটি দিন, ঐচ্ছিক একটি **মাস্ক** (যা পরিবর্তনের এলাকাটি চিহ্নিত করে), এবং পরিবর্তনটি বর্ণনা করে এমন একটি প্রম্পট। জেনারেশনের মতো, সম্পাদনার ফলও base64 হিসেবে ফেরত দেওয়া হয়। একটি মাস্ক অবশ্যই 4 MB-এর কম আকারের PNG হতে হবে, ইনপুট ছবির সমান মাত্রার হতে হবে এবং পরিবর্তন করার এলাকার জন্য স্বচ্ছ পিক্সেল ব্যবহার করতে হবে।

লাউঞ্জের ছবি এবং তার সঙ্গে মেলা মাস্ক ব্যবহার করতে এই উদাহরণটি lesson directory থেকে চালান `images/`এটি জেনারেশন উদাহরণের একই ক্লায়েন্ট ও ডিপ্লয়মেন্ট ব্যবহার করে। ব্যবহার করুন `images.edit`, বন্ধ হয়ে যাওয়া DALL-E নয় `images.create_variation` অপারেশনটি।

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/bn/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/bn/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/bn/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## মেটাপ্রম্পট দিয়ে সীমানা নির্ধারণ

চিত্র জেনারেট করতে পারার পর, আপনাকে গার্ডরেইল লাগবে যেন আপনার অ্যাপ নিরাপদ বা অবৈধ বিষয়বস্তু তৈরি না করে। একটি **মেটাপ্রম্পট** হলো এমন টেক্সট যা আপনি ব্যবহারকারীর প্রম্পটের আগে যুক্ত করেন মডেলের আউটপুট সীমাবদ্ধ করতে।

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt` কে client.images.generate(...) এ পাঠান
```

এখন প্রতিটি চিত্র মেটাপ্রম্পট দ্বারা নির্ধারিত সীমার মধ্যে তৈরি হয়। এটি Microsoft Foundry তে বিল্ট-ইন কনটেন্ট ফিল্টারগুলোর সাথে মিলিয়ে ডিফেন্স ইন ডেপথ গঠন করে।

## অ্যাসাইনমেন্ট - শিক্ষার্থীদের সক্রিয় করা যাক

Edu4All শিক্ষার্থীরা তাদের মূল্যায়নের জন্য চিত্র প্রয়োজন। এমন একটি অ্যাপ তৈরি করুন যা **স্মৃতিস্তম্ভ** এর (কোন স্মৃতিস্তম্ভ হবে তা আপনি নির্ধারণ করবেন) চিত্র তৈরি করে, বিভিন্ন সৃজনশীল প্রেক্ষাপটে স্থাপন করে - উদাহরণস্বরূপ, একটি বিখ্যাত ল্যান্ডমার্ক সূর্যাস্তে আর একটি শিশু তাকিয়ে আছে।

নিজে চেষ্টা করুন, তারপর রেফারেন্স সমাধানগুলোর সঙ্গে তুলনা করুন:

- **Python (Azure) সমাধান:** আপনার কাজের সঙ্গে তুলনা করুন [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) অ্যাপ:** সম্পূর্ণ জেনারেশন উদাহরণটি দেখুন [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) অ্যাপ:** সরাসরি OpenAI উদাহরণটি দেখুন [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) অ্যাপ:** দেখুন [ছবি তৈরির প্রকল্পটি](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) নোটবুক:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) এটিতে SDK-এর পুরোনো পথটিই রয়ে গেছে। এর Flare অনুরোধ চুক্তি এবং রানটাইমের এখনও যাচাই করা প্রয়োজন; এই মাইগ্রেশনের জন্য Python বা TypeScript v1 উদাহরণ ব্যবহার করুন।

নির্দেশিত অনুশীলনের জন্য, নোটবুকগুলো অনুসরণ করুন [Python ফোল্ডারে](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure-এর জন্য অথবা `oai-assignment.ipynb` OpenAI-এর জন্য।

## অসাধারণ কাজ! আপনার শিখন চালিয়ে যান

এই পাঠ শেষ করার পর, আমাদের [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) দেখুন আপনার Generative AI জ্ঞান উন্নত করার জন্য!

পরবর্তী পাঠ 10 এর জন্য এগিয়ে যান।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->